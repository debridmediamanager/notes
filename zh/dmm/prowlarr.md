# 如何在 Prowlarr 中获取已缓存的 debrid 结果? {#how-do-i-get-cached-debrid-results-in-prowlarr}

在 Prowlarr 中添加 **Generic Torznab**。对于 Real-Debrid,把 `https://debridmediamanager.com/api/torznab/rd/cached` 粘贴到 **Url** 中,再把你的 DMM API key 粘贴到 **API Key** 中。结尾的 `/cached` 会把这个订阅源限制为 DMM 已记录为已缓存的资源。

Prowlarr 负责在 Sonarr 和 Radarr 中管理索引器。如果你只使用一个应用,可以[直接添加 DMM](sonarr-radarr-indexer.md)。无论哪种方式,抓取资源时都要使用单独的下载客户端,例如 [zurg](../zurg/guides/sonarr-radarr-torrents.md)。

## 观看设置教程 {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

在 YouTube 上观看,可选 [英语](https://youtu.be/Kol1vlQkDk4) 或 [巴西葡萄牙语](https://youtu.be/chyWrwBz2yg)。

## 1. 添加订阅源 {#1-add-the-feed}

1. 从 [Torznab 页面](https://debridmediamanager.com/torznab) 获取你的 DMM API 密钥。你需要有效的 [赞助](../guides/sponsorship.md)。
2. 在 Prowlarr 中打开 **Indexers**，点击 **Add Indexer**，搜索 **Generic Torznab**，然后选择 torrent 结果。

![Prowlarr 的 Add Indexer 窗口，筛选为一行 Generic Torznab](../assets/prowlarr/pick.webp)

3. 给这个 feed 起一个容易辨认的名字，比如 `DMM RD cached`。保持 **Enable** 开启。第一次测试时，同步配置文件使用 **Standard**，**Tags** 先留空。
4. 选择一个 URL。如果能看到 **API Path**，保持 `/api` 不变。Prowlarr 会把这个路径附加到 URL 后面。

| Provider | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

使用 TorBox 时，请先在 DMM 的 Torznab 页面上点击 **Link a provider key**。Prowlarr 中的字段仍然填写你的 DMM 密钥。[其他服务商和 feed 选项](sonarr-radarr-indexer.md#which-feed)

![Generic Torznab 设置，包含示例名称、Real-Debrid feed 和占位密钥](../assets/prowlarr/feed.webp)

5. 输入密钥，点击 **Test**，测试成功后保存。截图中使用的是占位符。请不要把你的真实密钥放进截图。
6. 在 **Search** 中搜索一个标题，并检查每个结果来自哪个 indexer。其他已启用的 indexer 仍可能返回未缓存的 release。如果你预期的数量不同，请[比较两个 DMM feed](torznab-comparison.md)。

## 2. 连接 Sonarr 和 Radarr {#2-connect-sonarr-and-radarr}

打开 **Settings** → **Apps**。如果某个应用已经连接,就去检查它的设置,而不要重复添加。否则在 **Applications** 下按 **+**,然后选择应用。

| 字段 | 填写内容 |
|---|---|
| Prowlarr Server | 其他应用用来访问 Prowlarr 的地址 |
| Sonarr Server 或 Radarr Server | Prowlarr 用来访问该应用的地址 |
| API Key | 接收方应用自己的密钥,位于 **Settings** → **General** |

在一个共享的 Docker 网络中,如果服务名分别是 `prowlarr`、`sonarr` 和 `radarr`,我们使用的是 `http://prowlarr:9696`、`http://sonarr:8989` 和 `http://radarr:7878`。请使用你自己网络中的名称和内部端口。如果各应用运行在独立的容器里,`localhost` 指向的是发起请求的那个容器自身。

在全新安装的应用中,我们使用了 **Full Sync**。它会让 Prowlarr 覆盖你在 Sonarr 或 Radarr 里对索引器所做的修改。在修改已有的安装之前,请先查看 [Prowlarr 的同步选项](https://wiki.servarr.com/prowlarr/quick-start-guide)。每个应用都要测试并保存。

![Prowlarr 在 Applications 下显示 Sonarr 和 Radarr,均使用 Full Sync](../assets/prowlarr/apps.webp)

## 3. 检查两端 {#3-check-both-ends}

在 Prowlarr 中点击 **Sync App Indexers**。在 Sonarr 和 Radarr 中打开 **Settings** → **Indexers**。找到 `DMM RD cached (Prowlarr)` 并测试这个索引器。Prowlarr 的测试通过只能说明第一次连接是通的,不能说明其他都没问题。

如果找不到这一项,请检查应用的连接设置,以及应用和索引器上的标签。如果这一项测试通过,但下载完成的内容一直停留在队列中,请[检查导入路径](../guides/sonarr-stuck-importing.md)。

**测试时间为 2026 年 12 月 12 日。** Prowlarr 2.5.2.5491 搜索 *Sintel* 返回了五条结果,每条都显示 100 个做种者。Radarr 通过 Prowlarr 找到了同样的五条结果。同步后的订阅源在 Sonarr 4.0.20.3014 和 Radarr 6.3.0.10514 中都测试通过。测试使用的是实时的 Real-Debrid 订阅源,通过一个本地中继提供测试密钥。两个地址都返回了各自的 Torznab 能力信息。我们没有执行 TorBox 搜索,也没有提交下载。
