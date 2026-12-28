# 赞助能给你带来什么 {#what-a-sponsorship-gives-you}

免费使用 DMM 和 rex。赞助可以让它们保持免费，并支付托管和开发费用，zurg 也包含在内。本页列出了所有权益，以及在哪里设置。

在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上赞助。登录后即可看到你的 DMM API key。点击 **Open DMM with this key**，即可在当前浏览器中关联它。在其他要求填写该 key 的服务中添加同一个 key。请妥善保管，它的作用和密码一样。

权益跟随赞助状态。赞助结束后，DMM 会在下一次请求时停止这些权益。你已安装的 Jellyfin 和 Emby 插件仍可继续使用，但新的下载和更新会停止。Gatekeeper 会在下一次检查时撤销 zurg 访问权限和 Discord 角色。**Reset key** 会让所有地方的旧 key 同时失效。

## zurg

| 你能获得的内容 | 位置 |
|---|---|
| 包含所有提供商和 Usenet 的每夜构建版，以及 Docker 镜像 | 接受 GitHub 邀请后，见 [zurg 设置](../zurg/setup/index.md) |
| 运行 zurg+rex Android 应用，在手机上运行 Plex 服务器（zurg 2.0 赞助者权限；应用本身可免费下载） | 接受 GitHub 邀请后，见 [Android 指南](../zurg/guides/android.md) |
| 完整的 zurg 源代码 | GitHub 上的私有仓库 |
| 每个以 rex 和 Plex 命名的版本 | [zurg 配置](../zurg/reference/config.md)中的 `dmm_api_key` |
| 无需读取文件即可获取 DMM 的媒体详情，并在添加版本前进行语言检查 | 除 `dmm_api_key` 外无需其他配置 |
| 启用后自动整理好的 `__magic__` 文件夹 | [\_\_magic\_\_](../zurg/guides/magic.md) |
| 由 zurg 获取你的 DMM Wanted 列表 | [DMM Wanted 列表](../zurg/guides/dmm-wanted.md) |
| 当你没有自己的索引器时，搜索 DMM 的 Usenet 和种子索引器 | `dmm_api_key`，加上 Usenet 提供商或可添加种子的 debrid 账户 |
| 按每部作品的原始语言挑选版本 | [音频和字幕语言](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language)中的 `original` |
| 没有任何索引器收录的 Wanted 列表中的电影，从其官方 YouTube 上传内容中串流播放 | [从 YouTube 串流电影](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

`dmm_api_key` 相关功能需要 zurg 每夜版本。免费的公开版本不包含这些功能。

## DMM

| 你能得到什么 | 在哪里 |
|---|---|
| 一个由 zurg 抓取的 Wanted 列表，会自动获取新剧集和升级版本。可以从 DMM、Kodi、Trakt、MDBList、TMDB 和 Simkl 列表，或 Radarr、Sonarr 备份中填充它 | [DMM Wanted 列表](../zurg/guides/dmm-wanted.md) |
| 来自 Seerr、Overseerr 或 Jellyseerr 的请求会进入你的 Wanted 列表 | [通过 DMM 使用 Seerr](../dmm/seerr.md) |
| 在 DMM 上的电影或剧集页面中，点一下即可把任意 Easynews 结果发送到你的 zurg | DMM 上电影或剧集页面中的 Easynews 结果 |
| 把 DMM 当作 Usenet 的 Newznab 索引器 | DMM 的 [Newznab 页面](https://debridmediamanager.com/newznab) |
| 把 DMM 当作 Torznab 索引器使用，仅提供缓存资源的订阅源，支持 Real-Debrid、AllDebrid、Debrid-Link、TorBox、Premiumize 和 Offcloud | DMM 的 [Torznab 页面](https://debridmediamanager.com/torznab)。TorBox、Premiumize 和 Offcloud 还需要绑定的服务密钥 |
| 七个用于 debrid 和 Usenet 库的 Jellyfin 插件，以及六个用于 debrid 库的 Emby 插件，无需挂载任何内容 | DMM 的 [Jellyfin](https://debridmediamanager.com/jellyfin) 和 [Emby](https://debridmediamanager.com/emby) 页面 |
| 在 Stremio Cast 和 Kodi 中，每个标题可以看到十个其他流，而不是五个 | Real-Debrid、TorBox 和 AllDebrid 在 DMM Settings 中设置；其他服务商在各自的 Cast 页面中设置 |
| NZB 上传会优先处理，每天有 2 TB 的 Usenet 额度，而不是 300 GB | DMM 的 Usenet 标签页 |
| Sonarr 和 Radarr 享有相同的优先级和额度 | 在 API Key 中，将你的 DMM API 密钥放在 Real-Debrid 令牌之后，具体如 DMM 的 [SABnzbd 页面](https://debridmediamanager.com/sabnzbd) 所示。Password 留空 |
| 一次可以向 Real-Debrid 同时上传三个种子文件，而不是一个 | DMM 搜索结果和库中的上传按钮 |
| 把内容添加到 DMM Wanted，并在 Kodi 中生成一个 Wanted 文件夹 | 在 DMM 的 [Kodi 页面](https://debridmediamanager.com/kodi) 上配对 Kodi |
| 用于获取发布名称、缓存检查、媒体详情和元数据的 DMM API | [API 文档](https://debridmediamanager.com/api-docs) |

## rex

rex 免费使用，不需要赞助，Android 上也一样：[rex 安卓版](../rex/android.md) 可以在手机或电视盒子上运行 rex 及其插件。赞助者还能使用 zurg+rex（见上方表格），它可以把你的 debrid 和 Usenet 库连接到设备上的 rex。拿到密钥后，[rex-stremio](../rex/stremio.md) 会添加 DMM 已经有探测结果的种子的 debrid 流，几秒钟就能完成，不必逐个探测。把密钥粘贴到 rex-stremio 的 **DMM** 字段中。除非你关闭它，否则它会与 DMM 共享种子文件的探测结果。

## 帮助 {#help}

| 你能得到什么 | 位置 |
|---|---|
| 在你自己的终端里免费获得 zurg 和 rex 的远程帮助，你可以在一旁看着整个操作过程 | [获取帮助](remote-help.md) |
| Discord 上的 Sponsor 角色 | 在 gatekeeper 上连接 Discord |

## 免费也能获得 {#earn-it-without-paying}

在 DMM 的[请求板](https://debridmediamanager.com/requests)上完成请求。每完成 10 个请求可获得 7 天的 DMM 权益。同一个人每天只有一次完成会计入。在请求板上关联免费 gatekeeper 账户的密钥,即可领取这些时长。

获得的时长只会开通上文提到的 DMM 表格,不会开通 zurg 每夜版、源代码、Discord 身份组、远程帮助或 Android 应用。这些需要付费赞助。`dmm_api_key` 相关功能还需要每夜版。

遇到问题?请到 [Discord](https://discord.com/invite/7u4YjMThXP) 上的 **dmm-support** 论坛提问。
