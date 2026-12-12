# 我在 Sonarr 和 Radarr 里该为 debrid 用哪个 indexer？ {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

**DMM 作为索引器**,**zurg 作为下载客户端**。DMM 负责搜索资源,zurg 接收抓取请求,将其添加到你的服务商,并让文件可供导入。这两项功能都需要[赞助](../guides/sponsorship.md)。

例如,Radarr 使用 `/rd/cached` 搜索时,会返回 DMM 记录为已在 Real-Debrid 上缓存的资源。使用 `/rd` 时,你还能看到未缓存的资源。缓存命中只反映搜索时 DMM 所掌握的情况,服务商仍然需要接受这次抓取请求。

## 用哪个 feed {#which-feed}

每个订阅源都是一个 URL。把对应你服务的那个填到 Sonarr、Radarr 或 Prowlarr 里：

| 你的服务 | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Real-Debrid、AllDebrid 和 Debrid-Link 的数据源来自 DMM 自己的记录。TorBox、Premiumize 和 Offcloud 需要先关联你在该服务上的密钥:在 DMM 的 [Torznab 页面](https://debridmediamanager.com/torznab) 上点击 **Link a provider key**。

每个已缓存的版本都显示 **100 个做种者**。URL 中去掉 `/cached`，就能拿到 DMM 知道的所有版本，已缓存的排在前面。未缓存的版本需要先在你的 debrid 服务上下载，然后才能播放。DMM 的 [Torznab 页面](https://debridmediamanager.com/torznab)列出了更多组合方式。

## 你需要准备 {#what-you-need}

- **赞助。** 在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上赞助。这样你就能拿到 DMM API 密钥。同一个 64 位字符的密钥也能用于 Torznab 和 Newznab。
- **把 zurg 当作下载客户端。** zurg 对 Sonarr 和 Radarr 的应答方式是：处理种子时像 qBittorrent，处理 Usenet 时像 SABnzbd。这两项功能都在 zurg 的每日构建版中，同一份赞助即可获得。

## 把 feed 添加到 Sonarr 或 Radarr {#add-the-feed-to-sonarr-or-radarr}

1. 在 Sonarr 或 Radarr 中打开 **Settings**，然后点击 **Indexers**，再按 **+**。
2. 选择 **Torznab**。
3. 填写：
   - **Name**：`DMM`
   - **URL**：上表中对应你服务的订阅地址
   - **API Path**：`/api`
   - **API Key**：你的 DMM API key
4. 按 **Test**。出现绿色对勾表示 DMM 已正常响应。然后按 **Save**。

如果使用 Usenet，第 2 步改选 **Newznab**，URL 填写 `https://debridmediamanager.com/api/newznab`。其余步骤相同。

**在使用 Prowlarr？** [添加订阅源并连接各个应用](prowlarr.md)。同步完成后，在 Sonarr 和 Radarr 中测试该条目。如果某些结果似乎缺失，请[比较完整订阅与缓存订阅](torznab-comparison.md)。

## 把 zurg 添加为下载客户端 {#add-zurg-as-the-download-client}

索引器负责找资源。zurg 负责把资源放进你的 debrid 账户,并让 Sonarr 和 Radarr 无需复制就能导入。

- 种子(Torrents):[Sonarr 和 Radarr 使用种子](../zurg/guides/sonarr-radarr-torrents.md)。zurg 会模拟成 qBittorrent。
- Usenet:[Sonarr 和 Radarr 使用 Usenet](../zurg/guides/sonarr-radarr.md)。zurg 会模拟成 SABnzbd。

两者都设置好之后,从 Real-Debrid feed 抓取的资源在发送 10 秒后就已经出现在 Radarr 的库中了。

## 请求停在哪里了？ {#where-did-the-request-stop}

1. **搜索。** 在发出请求的应用中检查索引器历史记录。DMM 的 Torznab `429` 表示已达到请求上限。[Torznab 限制](https://debridmediamanager.com/torznab)通常为每个赞助每分钟 20 次搜索。Sonarr 和 Radarr 共用一个密钥时，两者共享同一个配额。暂停重复搜索，等待时间窗口过去后再重试单个标题。
2. **缓存。** 如果搜索成功但结果为空，对比同一标题带和不带 `/cached` 的结果。如果结果只出现在更宽泛的源中，说明缓存过滤器排除了它。如果两者都为空，请检查标题、提供商和其他过滤条件。
3. **抓取。** 如果资源已出现但客户端拒绝接收，请对比请求发出时的下载客户端历史记录和 zurg 日志。在修改索引器设置之前，先确认是哪个服务报告了错误。
4. **导入。** 如果客户端已完成下载，请查看 Sonarr 或 Radarr 队列中报告的路径。负责导入的进程需要能够看到并读取该路径。在 Docker 中，请检查导入容器内的路径。如果 Sonarr 显示 [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md)，请对比两个路径。参见[种子导入教程](../zurg/guides/sonarr-radarr-torrents.md)。

## 出现问题时 {#when-something-is-wrong}

| 你看到的 | 该怎么做 |
|---|---|
| **Test** 显示 `Invalid API Key` | DMM 的 API key 不对，或者被截断了。请从 DMM 的 [Torznab 页面](https://debridmediamanager.com/torznab) 或 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 重新复制一次。DMM 也会拒绝赞助已过期的 key，请到 gatekeeper 续费。 |
| TorBox、Premiumize 或 Offcloud 源报 `Invalid API Key`，但其他源的 key 正常 | 该服务的 key 没有关联。DMM 会返回 `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.`。请到 [Torznab 页面](https://debridmediamanager.com/torznab) 的 **Link a provider key** 下面关联它。 |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL 末尾是 `/api`。Sonarr 和 Radarr 会自己添加 **API Path**。请从 URL 中删除 `/api`。 |

还是解决不了？请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **dmm-support** 论坛提问。[获取帮助](../guides/remote-help.md) 里写了需要提供哪些信息。

## 常见问题 {#questions}

### 我需要 Prowlarr 吗？ {#do-i-need-prowlarr}

不。直接把订阅源加到 Sonarr 和 Radarr 里。Prowlarr 只是省得你输两遍而已。

### 我还需要其他 indexer 吗？ {#do-i-need-other-indexers}

不是现在就做。之后你可以在 DMM 旁边添加自己的 torrent 索引器。它们的资源会和 DMM 的一样，经过 zurg 处理。

### Seerr 能和这个一起用吗？ {#does-seerr-work-with-this}

可以。Seerr、Overseerr 和 Jellyseerr 也可以用 DMM 代替 Sonarr 和 Radarr。请参阅 [通过 DMM 使用 Seerr](seerr.md)。

### DMM 有免费的 indexer 吗？ {#is-there-a-free-indexer-from-dmm}

订阅源是赞助者的专属福利。没有的话，可以直接在 [DMM](https://debridmediamanager.com) 上搜索，然后把资源添加到你的 debrid 账户。如果用的是 Real-Debrid，zurg 的免费公开版本随后可以[把它们挂载为一个驱动器](../zurg/guides/mount-real-debrid.md)，供 Plex 使用。
