# TorBox 托管的 Usenet {#torbox-hosted-usenet}

`type: torbox_nzb`

使用 TorBox Pro 套餐时，Usenet 的部分由 TorBox 替你完成。zurg 会把其 watch 目录中的 `.nzb` 文件提交到你的 TorBox 账户。TorBox 会抓取每个发布、进行修复，并像处理其他 TorBox 下载一样提供服务。zurg 会把 TorBox 抓取到的内容和其他内容一起列在挂载点中。这种方式不需要新闻服务器账户，也不会在你的机器上解码任何 Usenet 文章。

这与 [TorBox 新闻服务器](torbox-news-server.md)不是一回事。后者是 `nzb` 后端使用的登录信息，它由后端自己读取文章，相关内容见 [Usenet](usenet.md)。它也不是 `torbox` 条目。那个条目列出的是你的种子，相关内容见 [TorBox](torbox.md) 页面。

## 你需要准备 {#what-you-need}

- **一个 TorBox Pro 套餐。** 较低的套餐不支持 NZB。
- **你的 TorBox API 密钥**，从 [torbox.app/settings](https://torbox.app/settings) 获取。
  它和 `torbox` 条目使用的是同一个密钥。
- **最新的 zurg nightly 版本。** Nightly 版本需要有效的赞助。
- **普通主机。** zurg+rex Android（也就是在手机上运行的 Plex 服务器）没有 `torbox_nzb` 后端。在 Android 设备上，请改用 DMM 的 TorBox Cast 或 Kodi 插件来播放 TorBox 托管的 NZB。

## 配置它 {#configure-it}

该条目接受 `token`，没有 `nntp` 块。`watchlist` 不能在它上面设置，因为 NZB 账户无法添加种子。

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

在全新的容器安装中，请先把你的密钥保存到 `~/zurg/secrets/torbox`，然后再运行安装程序读取它。

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

如果已经有 `config.yml` 的安装，你也可以在 `http://localhost:9999/config/` 的 Dashboard 中使用 **Add provider**，然后选择 `torbox_nzb`。无论哪种方式，都要重启 zurg。

```bash
docker compose restart zurg
```

## NZB 是如何进入的 {#how-nzbs-get-in}

以下所有进入 `nzb` 条目的内容，都是用同样的方式进入的。DMM 的 TorBox 操作是唯一绕过 zurg 的途径。

- **监视目录。** 把文件放进配置文件旁边的 `nzbs/` 目录（宿主机上是 `~/zurg/nzbs/`，容器里是 `/config/nzbs/`）。zurg 会把它提交到 TorBox。
- **Sonarr 和 Radarr**，通过 zurg 的 SABnzbd 兼容接口。参见 [Sonarr and Radarr for Usenet](../guides/sonarr-radarr.md)。
- **自动获取。** Newznab 索引器、DMM Wanted 和观看列表都会把内容抓取到这里。参见 [Acquisition](../guides/acquisition.md)。
- **DMM 的 TorBox 操作**作用于 Usenet 结果时，会直接把 NZB 发送给 TorBox。发布列表也会出现在 zurg 中，但 zurg 不保存该 NZB，所以一旦 TorBox 丢弃了它，修复按钮就无法重新获取。

如果 TorBox 无法获取某个帖子，它会向 Sonarr 或 Radarr 报告下载失败。客户端会把该发布加入黑名单，然后重新搜索。

## 与 `nzb` 的区别 {#what-differs-from-nzb}

- **没有新闻服务器账户。** 这里不需要设置连接数,也不用考虑各服务商的保留时长。能否获取某个帖子,取决于 TorBox 自己的缓存。
- **这里不解码任何文章。** TorBox 会获取整个发布内容。文章获取、PAR2 修复、文章缓存和文章检查都不适用,但解码后压缩包的磁盘缓存仍然适用。一次抓取是否完成,以 TorBox 是否已获取为准。
- **30 天缓存。** 如果别人已经在 TorBox 上获取过某个发布内容,它会立即可用。TorBox 会在缓存后 30 天删除该发布内容。仪表板上的修复按钮会再次提交其 NZB 来重新获取,所以请把文件保存在 `nzbs/` 中。zurg 不会自动重新提交,因为 TorBox 把无人值守的重复下载视为滥用。
- **你自己的下载会保留。** 自 2026 年 12 月 28 日的夜间版本起,从 `nzbs/` 中删除某个发布内容或其 NZB,也会同时删除 zurg 在 TorBox 上提交的那次下载。如果在此之前账户中已有同一 NZB 的下载,它会保留,并从那时起被标记为它本来的样子。zurg 会在每次提交前列出账户及其队列,以区分这两类下载。如果无法区分,只有在该下载失败或过期后才会删除它;能正常工作的下载会保留,并继续占用其名额或在账户中的位置,直到你在 TorBox 上手动删除。旧版 zurg 提交的 NZB,以及在 TorBox 队列中等待后才开始的下载,也都是这种情况。日志会列出每一个被保留的下载。
- **每个进行中的 NZB 占用一个名额。** TorBox 仍在获取的提交 会占用你套餐中的一个活跃名额。同一个 key 上的 `torbox` 条目,其种子也使用同一批名额。
- **每小时 60 次提交。** TorBox 每个 key 每小时最多接受这么多个新 NZB。如果积压量很大,比如首次启动时 `nzbs/` 里有大量文件,需要数小时才能处理完。

## 只取 TorBox 中已有的内容 {#taking-only-what-torbox-already-holds}

`cached_only` 默认关闭，此时 TorBox 会抓取它收到的每个 NZB。开启 `cached_only: true` 后，每个 NZB 都会带着 TorBox 的 `add_only_if_cached` 参数提交，因此 TorBox 只会接收它已经缓存的资源，TorBox 列出文件后即可直接使用。如果没有命中缓存，TorBox 不会创建任何东西：不会下载，不会进入队列，也不占用任何名额。该资源会显示为失败，并附带提示："not cached: TorBox does not have this NZB cached and cached_only is on"。Sonarr 和 Radarr 会在 SABnzbd 历史记录中看到这次下载失败，于是把它加入黑名单并重新搜索。获取流程会转向下一个资源，并且不会把这次未命中的情况告诉 DMM。你自己放进 `nzbs/` 文件夹的 NZB 如果未命中，同样会显示为失败。未命中的 NZB 在文件变化或 zurg 重启之前不会被再次提交，因为每次提交仍会消耗每小时 60 次提交额度中的一次。仪表盘上的修复按钮总是不带该参数提交，因为它的作用就是让 TorBox 重新抓取该资源。

## 每个实例一个 NZB 账户 {#one-nzb-account-per-instance}

一个实例只能使用一个 `nzb` 条目或一个 `torbox_nzb` 条目，两者不能同时用。两个都用的话，会把 `nzbs/` 里的每个文件都列出来。要同时运行两种，就给另一种单独开一个实例，并使用它自己的工作目录。两个实例都设置了 `dmm_api_key` 的话，[在其中一个实例上关闭 `dmm-wanted` 源](../guides/dmm-wanted.md#two-zurgs-on-one-key)，否则每个 Wanted 标题都会被抓取两次。这两种实例都可以和你的 debrid 账户并存。

zurg 的 Stremio 插件会把它选中的资源发送到该实例所绑定的 NZB 账户。使用 `torbox_nzb` 时，如果 TorBox 已经缓存了某个资源，并且此时没有其他 NZB 请求在排队，那么它会在插件的等待时间内开始播放。如果资源还没有缓存，就必须先在 TorBox 上下载完成，这通常比播放器的等待时间更长。

## 检查是否生效 {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

只有一个账号时，它自己的文件夹会从挂载的根目录列表中省略，
因此挂载点会在 `__all__` 下显示相同的文件。目录名称跟随条目的名称，默认为其类型。
