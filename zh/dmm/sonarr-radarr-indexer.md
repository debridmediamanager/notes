# 我在 Sonarr 和 Radarr 里该为 debrid 用哪个 indexer？ {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

**DMM 的 Torznab 源**配合 **zurg** 作为下载客户端来使用。源里列出的是你的 debrid 服务已经缓存好的资源。Sonarr 或 Radarr 抓取其中一个,zurg 再把它放进你的 debrid 账户。几秒钟后,剧集或电影就会被导入。没有任何下载过程,抓取也不会因为某个种子没有做种者而等待。至于 Usenet,DMM 的 **Newznab 源**做的是同样的事。这两个源都面向 [DMM 赞助者](../guides/sponsorship.md)开放,并且需要你的 DMM API key。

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

1. 在 Sonarr 或 Radarr 中打开 **Settings**，然后点 **Indexers**，再按 **+**。
2. 选择 **Torznab**。
3. 填写：
   - **Name**：`DMM`
   - **URL**：上表中对应你服务的订阅地址
   - **API Path**：`/api`
   - **API Key**：你的 DMM API key
4. 按 **Test**。出现绿色对勾表示 DMM 已响应。然后按 **Save**。

如果使用 Usenet，第 2 步选择 **Newznab**，URL 填 `https://debridmediamanager.com/api/newznab`。其余步骤相同。

**改用 Prowlarr？** 打开 **Indexers**，按 **Add Indexer**，选择 **Generic Torznab**。按同样的方式填写 **Url**、**API Path** 和 **API Key**，按 **Test** 后保存。之后 Prowlarr 会自行把订阅源提供给 Sonarr 和 Radarr。

## 把 zurg 添加为下载客户端 {#add-zurg-as-the-download-client}

索引器负责找资源。zurg 负责把资源放进你的 debrid 账户,并让 Sonarr 和 Radarr 无需复制就能导入。

- 种子(Torrents):[Sonarr 和 Radarr 使用种子](../zurg/guides/sonarr-radarr-torrents.md)。zurg 会模拟成 qBittorrent。
- Usenet:[Sonarr 和 Radarr 使用 Usenet](../zurg/guides/sonarr-radarr.md)。zurg 会模拟成 SABnzbd。

两者都设置好之后,从 Real-Debrid feed 抓取的资源在发送 10 秒后就已经出现在 Radarr 的库中了。

## 出现问题时 {#when-something-is-wrong}

| 你看到的情况 | 解决办法 |
|---|---|
| **Test** says `Invalid API Key` | DMM API key 有误或被截断。请从 DMM 的 [Torznab 页面](https://debridmediamanager.com/torznab) 或 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 重新复制一次。如果赞助已过期，DMM 也会拒绝该密钥，请在 gatekeeper 上续费。 |
| TorBox、Premiumize 或 Offcloud 的 feed 显示 `Invalid API Key`，但其他 feed 的密钥可以正常使用 | 该服务的密钥尚未绑定。DMM 会返回 `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.`。请在 [Torznab 页面](https://debridmediamanager.com/torznab) 的 **Link a provider key** 下完成绑定。 |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL 以 `/api` 结尾。Sonarr 和 Radarr 会自己添加 **API Path**。请从 URL 中删除 `/api`。 |
| 搜索没有结果 | DMM 在你的服务上还没有该标题的缓存资源。可以尝试去掉 URL 中的 `/cached` 再试，或者直接在 [DMM](https://debridmediamanager.com) 上搜索该标题。 |
| 抓取失败或始终无法导入 | 问题出在下载客户端。请参阅 [Sonarr 和 Radarr 的 torrent 设置](../zurg/guides/sonarr-radarr-torrents.md) 中的故障排除内容。 |

还是解决不了？请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **dmm-support** 论坛提问。[获取帮助](../guides/remote-help.md) 中写明了需要提供哪些信息。

## 常见问题 {#questions}

### 我需要 Prowlarr 吗？ {#do-i-need-prowlarr}

不。直接把订阅源加到 Sonarr 和 Radarr 里。Prowlarr 只是省得你输两遍而已。

### 我还需要其他 indexer 吗？ {#do-i-need-other-indexers}

不是现在就做。之后你可以在 DMM 旁边添加自己的 torrent 索引器。它们的资源会和 DMM 的一样，经过 zurg 处理。

### Seerr 能和这个一起用吗？ {#does-seerr-work-with-this}

可以。Seerr、Overseerr 和 Jellyseerr 也可以用 DMM 代替 Sonarr 和 Radarr。请参阅 [通过 DMM 使用 Seerr](seerr.md)。

### DMM 有免费的 indexer 吗？ {#is-there-a-free-indexer-from-dmm}

订阅源是赞助者的专属福利。没有的话，可以直接在 [DMM](https://debridmediamanager.com) 上搜索，然后把资源添加到你的 debrid 账户。如果用的是 Real-Debrid，zurg 的免费公开版本随后可以[把它们挂载为一个驱动器](../zurg/guides/mount-real-debrid.md)，供 Plex 使用。
