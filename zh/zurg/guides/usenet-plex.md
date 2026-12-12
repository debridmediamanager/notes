# 如何在 Plex 中不下载直接串流 Usenet？ {#how-can-i-stream-usenet-in-plex-without-downloading}

使用 **zurg**。把 NZB 文件放进 zurg 的 `nzbs` 文件夹。一两秒内,该资源就会出现在 zurg 的 `movies` 或 `shows` 文件夹里。Plex 像读取本地磁盘文件一样读取它。按下播放时,zurg 只从你的 Usenet 提供商那里获取该段影片所需的数据块。无需等待整个文件下载完成。你不需要 SABnzbd 或 NZBGet 之类的下载器,一个 60 GB 的资源也不需要占用 60 GB 的磁盘空间。Usenet 功能已加入 zurg 的每日构建版本,面向 [DMM 赞助者](../../guides/sponsorship.md)开放。

除了 zurg,你还需要两样东西。一个 **Usenet 提供商**账户,用来存放文件。还有 **NZB**,用来告诉程序每个资源在哪里。DMM 的 **Usenet** 标签页可以为任何电影或剧集查找 NZB,所以索引站不是必需的。刚接触这些内容?[Usenet 新手指南](../../guides/usenet-for-beginners.md)会解释各个组成部分。

没有 Usenet 账户?DMM 的 **Usenet** 标签页还可以把某个资源 **Send** 到你的 Real-Debrid 账户。之后它的播放方式与 Real-Debrid 库中的其他内容一样,可以通过 [zurg 的免费版本](mount-real-debrid.md)或[在 Plex 中](../../guides/real-debrid-plex.md)播放。

如需了解首次读取、跳转和持续速度的表现,可以查看[对比 NZBDav 及其他 Usenet 读取工具](../../guides/nzbdav-alternatives.md)。

## 观看设置教程 {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

在 YouTube 上观看,可选择[英文](https://youtu.be/VMk6CyNWWF0)或[巴西葡萄牙语](https://youtu.be/Xk5gSjRNwxk)版本。

## 你需要准备 {#what-you-need}

- **赞助**：在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上赞助。这样你的 GitHub 账号就能访问 zurg 的 nightly 版本。
- **一个 Usenet 服务商账号**：需要服务器地址、用户名、密码，以及你的套餐允许的连接数。
- **与 zurg 位于同一台机器上的 Plex Media Server**：因为 Plex 是从 zurg 的文件夹里读取文件的。

## 1. 用你的 Usenet 账号安装 zurg {#1-install-zurg-with-your-usenet-account}

[Linux](../setup/linux.md)、[Windows](../setup/windows.md)、[macOS](../setup/macos.md) 或 [Docker](../setup/docker.md)，每个设置页面都以一行安装命令开头。当它询问 `Choose one or more providers in priority order:` 时，输入 `4` 选择 **Usenet (NZB)**。接着它会依次询问：

| 询问内容 | 你输入 |
|---|---|
| `Usenet server host:` | 你的服务商的服务器地址，例如 `news.example.com` |
| `Usenet username:` | 你的 Usenet 用户名 |
| `Usenet password` | 你的密码。输入时会隐藏显示。 |
| `Usenet port [563]:` | 直接按 Enter。`563` 是加密端口。 |
| `Usenet connections [8]:` | 你的套餐允许的连接数。zurg 会按这个数量读取，所以设得太低，播放会变慢。 |

如果你已经在 zurg 里设置了 debrid 账号，就把两个都输入，例如 `1,4`，表示同时使用 Real-Debrid 和 Usenet。两者都会放进同一个 `movies` 和 `shows` 文件夹里。

zurg 启动时会检查你的 Usenet 账号。如果无法登录，日志会显示 `Cannot reach the news server for nzb:` 以及具体原因。

## 2. 添加一个 NZB {#2-add-an-nzb}

1. 在 [DMM](https://debridmediamanager.com) 上打开一部电影或剧集，然后点击 **Usenet** 标签页。
2. 点击某一行末尾的文件图标，它会保存一个以发布版本命名的 NZB 文件。
3. 把这个文件复制到 zurg 文件夹里的 `nzbs` 文件夹中。如果使用 Docker，`nzbs` 文件夹位于 compose 文件旁边。

zurg 的日志会显示 `Loaded NZB <name>: <n> files`，该发布版本会出现在 `movies` 或 `shows` 下。

请把 NZB 文件直接放在 `nzbs` 里。zurg 会跳过子文件夹和 `.nzb.gz` 文件。关于命名和特殊发布版本的更多信息，请看 [Add NZB files](usenet.md#3-add-nzb-files)。

## 3. 在 Plex 中添加文件夹 {#3-add-the-folders-in-plex}

添加 zurg 的 `movies` 文件夹到 Plex 作为 **Movies** 库，`shows` 文件夹作为 **TV Shows** 库，并让 zurg 在有新资源时通知 Plex。[Real-Debrid 库接入 Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) 里有这两个步骤。Usenet 的操作步骤相同。

## 4. 让 Sonarr 和 Radarr 抓取它（可选） {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg 充当 SABnzbd。** Sonarr 和 Radarr 把 NZB 发给它，然后直接导入这个版本，无需下载任何内容。参见 [Sonarr 和 Radarr 的 Usenet 设置](sonarr-radarr.md)。
- **DMM 充当索引器。** DMM 的 Newznab 接口使用你的 DMM API 密钥，为 Sonarr、Radarr 和 Prowlarr 在 Usenet 中搜索。参见 [Sonarr 和 Radarr 应该使用哪个索引器](../../dmm/sonarr-radarr-indexer.md)。
- **或者让 zurg 自己搜索。** 在 zurg 的配置中填入你的 DMM API 密钥后，zurg 会获取你在 DMM 中点击 **Want** 的内容。参见 [DMM Wanted 列表](dmm-wanted.md)。

## 出现问题时 {#when-something-is-wrong}

| 你看到的 | 该怎么做 |
|---|---|
| zurg 日志：`Cannot reach the news server for nzb: ...` | zurg 无法登录你的服务商。检查服务器地址、用户名和密码。端口 `563` 对应 TLS，端口 `119` 则不加密。 |
| zurg 日志：`Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | NZB 已经读取，但 zurg 连不上服务商，无法播放。按上一行的方法修复账号。 |
| 服务商拒绝连接，例如 `502 Too many connections` | zurg 的连接数设得比你的套餐允许的高，或者有其他应用在用同一个账号。把 `config.yml` 里的 `connections` 调低到套餐允许的数值。 |
| 复制文件后没有 `Loaded NZB` 日志 | 文件在子文件夹里，以 `.nzb.gz` 结尾，或者不在 zurg 的 `nzbs` 文件夹里。把它直接移到 `nzbs` 里。 |
| 某个资源显示成一串随机字母和数字的名字 | zurg 会以 NZB 文件的文件名来命名资源。把 `.nzb` 文件重命名为资源名称即可。DMM 的 Usenet 标签页会自动用正确的名字保存。 |
| 播放卡顿，或者某段静音 | 服务商上缺了该资源的一部分。如果帖子带有修复文件，zurg 会重新拼出这些部分。使用第二家服务商能解决大部分问题：见[第二个新闻服务器](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks)。 |
| Plex 找不到任何内容 | 检查资源是否在 zurg 的 `movies` 或 `shows` 文件夹里，然后在 Plex 中点击 **Scan Library Files**。 |

完整的表格见 [Usenet 与 zurg](usenet.md#troubleshooting)。还是没解决？请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **zurg-support** 论坛提问。[获取帮助](../../guides/remote-help.md)里说明了需要提供哪些信息。

## 常见问题 {#questions}

### 需要 SABnzbd 或 NZBGet 吗？ {#do-i-need-sabnzbd-or-nzbget}

不对。zurg 会直接从你的服务商播放该版本。对于 Sonarr 和 Radarr，zurg 会自己扮演成一个 SABnzbd。

### 需要多少硬盘空间？ {#how-much-disk-does-it-need}

很少。zurg 会保留一小块最近读取过的数据缓存，默认是 512 MB。它从来不会存整个发布版本。

### 需要索引器（indexer）吗？ {#do-i-need-an-indexer}

起步时不需要。DMM 的 **Usenet** 标签页能为任何电影或剧集找到 NZB。你自己的任何 Newznab 索引器也能用。

### 能在 Jellyfin、Emby 或 Infuse 中使用吗？ {#does-it-work-in-jellyfin-emby-or-infuse}

是的。它们读取的是同一个 `movies` 和 `shows` 文件夹。如果只用 Jellyfin,可以[设置 NZB zurg 插件](usenet-jellyfin.md),无需挂载。

### 没有 Plex 服务器也能观看吗？ {#can-i-watch-it-without-a-plex-server}

是的，用 rex 就可以。每个 Plex 应用都会把它当作 Plex 服务器来识别，而 zurg 会把你的 Usenet 库发送过去。参见 [在电视上通过 Plex 观看你的 debrid 库](../../rex/debrid-plex-tv.md)。
