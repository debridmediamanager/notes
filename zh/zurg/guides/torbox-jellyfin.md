# 使用 TorBox 配合 Jellyfin 的最佳方法是什么？ {#whats-the-best-way-to-use-torbox-with-jellyfin}

如果你只在 Jellyfin 12 里观看,请使用 [TB zurg 插件](#way-2-the-tb-zurg-plugin)。它直接运行在 Jellyfin 内部,不需要 rclone、挂载文件夹或单独的 zurg 服务。如果 Plex、Infuse 或 arr 应用也需要读取同样的文件,请选择 [zurg 的挂载文件夹](#way-1-zurgs-folder)。

两种方式都需要 [DMM 赞助](../../guides/sponsorship.md) 和付费的 TorBox 套餐。**TorBox Essential 就够用了。** 挂载方式需要使用 zurg 的赞助者每晚构建版本。免费的公开构建版本只支持 Real-Debrid。

| | zurg 文件夹 | TB zurg 插件 |
|---|---|---|
| 运行的内容 | zurg 与 Jellyfin 并存 | 只有 Jellyfin |
| 其他应用能否读取资源库(Plex、Infuse、Sonarr 和 Radarr) | 能 | 不能 |
| 新的 TorBox 下载何时进入 Jellyfin | zurg 检测到变化并通知 Jellyfin 之后 | 下次同步时,每六小时一次 |
| 需要 | Jellyfin 与 zurg 在同一台机器上 | Jellyfin 12 |

## 插件能在我的 TorBox 库之外找到电影吗？ {#can-the-plugin-find-a-movie-outside-my-torbox-library}

插件会同步你的库。要添加一部电影,先在 [DMM](../../dmm/torbox.md) 中搜索,在已缓存的版本上选择 **Instant TB**,然后确认它出现在 TorBox 中。之后在 Jellyfin 中运行 **Sync TorBox library**,或等待下一次自动同步。如果使用了挂载的文件夹,zurg 可以在文件夹发生变化时通知 Jellyfin。

## 我能在没有本地下载的 Fire TV Stick 上使用 TorBox 吗？ {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

对于在 Fire TV Stick 上使用 Jellyfin 应用的家庭,请把服务器放在电脑或 NAS 上。例如,如果你在 ZimaOS 上通过 Docker 运行 Jellyfin 12,就把 TB zurg 安装到 Jellyfin 里。将 **Server URL** 设置为电视用来访问 Jellyfin 的地址。电视只需要安装 Jellyfin 应用。

完整的影片保存在 TorBox 中。插件会通过你的服务器把视频传输到电视,所以服务器必须保持开机。还需要为 Jellyfin 的数据库、海报图、缓存以及可能的临时转码文件预留磁盘空间。

先用你平时的音轨和字幕试播一部电影。播放时,查看 [Jellyfin 控制台中的播放模式](https://jellyfin.org/docs/general/post-install/transcoding/)。**Direct Play** 表示 Jellyfin 可以原样发送该文件。如果显示为转码,可以试着关闭字幕,再播放同一段场景。较旧的电视棒可能需要不同的[视频、音频或字幕格式](https://jellyfin.org/docs/general/clients/codec-support/)。仅仅因为某个版本已缓存,并不能保证能播放 4K HDR。

## 方法一：zurg 的文件夹 {#way-1-zurgs-folder}

### 你需要准备 {#what-you-need}

- **赞助**：在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上赞助。这样你的 GitHub 账号就能访问 zurg 的 nightly 版本。
- **一个付费的 TorBox 套餐**，以及来自 [torbox.app/settings](https://torbox.app/settings) 的 API 密钥。
- **Jellyfin 与 zurg 装在同一台机器上**，因为 Jellyfin 是直接从 zurg 的文件夹里读取文件的。

### 1. 安装 zurg {#1-install-zurg}

每个设置页面都以一行安装命令开头。当它提示 `Choose one or more providers in priority order:` 时,输入 `2` 选择 TorBox,然后粘贴你的 API key。

| 你的电脑 | 安装方式 | 你的库显示在 |
|---|---|---|
| Linux | [在 Linux 上安装 zurg](../setup/linux.md) | `/mnt/zurg/movies` 和 `/mnt/zurg/shows` |
| Windows | [在 Windows 上安装 zurg](../setup/windows.md) | `Z:\movies` 和 `Z:\shows` |
| Mac | [在 macOS 上安装 zurg](../setup/macos.md) | `/Volumes/Zurg/movies` 和 `/Volumes/Zurg/shows` |
| 使用 Docker 的 Linux | [在 Docker 中安装 zurg](../setup/docker.md) | `/zurg_mnt/zurg/movies` 和 `/zurg_mnt/zurg/shows` |

在浏览器中打开 `http://localhost:9999/ready`。zurg 读取完你的 TorBox 库后,页面会显示 `ready`。然后文件夹就会开始填充。

### 2. 在 Jellyfin 中添加文件夹 {#2-add-the-folders-in-jellyfin}

在 Jellyfin 中打开 **Dashboard**,然后进入 **Libraries**,点击 **Add Media Library**:

1. 将 **Content type** 设为 **Movies**。
2. 在 **Folders** 旁边点击 **+**,然后选择上表中 zurg 的 `movies` 文件夹。
3. 点击 **OK**。

对 **Shows** 和 `shows` 文件夹重复同样的操作。Jellyfin 会扫描这两个库,并自动补全海报和标题。

### 在 Docker 中 Jellyfin 应该使用哪个路径？ {#which-path-should-jellyfin-use-in-docker}

在 Linux 上两个服务都用 Docker 运行时,[zurg 的 Docker 部署](../setup/docker.md)会挂载到 `/zurg_mnt/zurg`。请把**上一级目录**加入 Jellyfin 现有的 Compose 卷中,这样挂载内容才会出现在容器里。

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

假设 Compose 服务名为 `jellyfin`,应用修改后请检查 Jellyfin 能看到什么。

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

媒体库请使用这两个路径。如果宿主机能看到文件而容器里看不到,请先检查上一级目录的[挂载传播](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation)设置,然后再重新扫描。zurg 容器通过 `rshared` 共享挂载,Jellyfin 通过 `rslave` 接收。如果你是直接在宿主机上安装的 zurg,请改用表格中对应的宿主机路径。

### 3. 让 zurg 通知 Jellyfin 有新内容 {#3-let-zurg-tell-jellyfin-about-new-things}

1. 打开 zurg 的控制面板 `http://localhost:9999/config/`。在 **Jellyfin** 旁边点击 **Connect to Jellyfin**。
2. 输入 Jellyfin 的地址，例如 `http://192.168.1.10:8096`，然后点击 **Check Server**。zurg 会显示你的服务器名称和 `QuickConnect is enabled`。
3. 点击 **Start QuickConnect**。zurg 会显示一个六位数的代码。
4. 在 Jellyfin 里点击右上角的头像，然后点击 **Quick Connect**。输入代码，再点击 **Authorize**。Jellyfin 会提示 `You have successfully authenticated your device!`
5. 回到 zurg，**Jellyfin** 那一行现在会显示 **Connected**。

从这以后，每当某个文件夹有变化，zurg 都会让 Jellyfin 扫描它。你通过 [DMM](../../dmm/torbox.md) 或其他方式添加到 TorBox 的电影，一两分钟后就会出现在 Jellyfin 里。

## 方法二：TB zurg 插件 {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

在 YouTube 上观看,可选[英语](https://youtu.be/TUP29DolBig)或[巴西葡萄牙语](https://youtu.be/Xzyi15sDje4)。

### 你需要准备 {#what-you-need-1}

- **赞助**，以及你的 DMM API 密钥。在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 赞助后，把密钥粘贴到 DMM 的 **Settings** 中。
- **付费的 TorBox 套餐**，以及来自 [torbox.app/settings](https://torbox.app/settings) 的 API 密钥。
- **Jellyfin 12**。

### 1. 添加 DMM 的插件仓库 {#1-add-dmms-plugin-repository}

1. 打开 DMM 的 [Jellyfin 页面](https://debridmediamanager.com/jellyfin)，复制 **Repository URL**。它里面包含你的 DMM API key。
2. 在 Jellyfin 中打开 **Dashboard**，然后进入 **Plugins**，点击 **Manage Repositories**。
3. 点击 **New Repository**。名称填 `zurg for Jellyfin`，粘贴刚才的 URL，然后保存。

### 2. 安装 TB zurg {#2-install-tb-zurg}

在 **Plugins** 页面中点击 **Available**，打开 **TB zurg** 并安装它。然后重启 Jellyfin。

### 3. 连接到 TorBox {#3-connect-it-to-torbox}

1. 在 **Plugins** 页面打开 **TB zurg**。
2. 把你的 TorBox 密钥粘贴到 **API key** 中。
3. 将 **Server URL** 设置为你的各个应用能访问 Jellyfin 的地址，例如 `http://192.168.1.10:8096`。不要用 `localhost`：每个条目都会指向这里，所以你的电视和手机也必须能访问它。
4. 点击 **Save**。

### 4. 运行首次同步 {#4-run-the-first-sync}

打开 **Dashboard**，然后进入 **Scheduled Tasks**，运行 **Sync TorBox library**。它会创建 **TorBox Movies** 和 **TorBox Shows** 两个媒体库，并把内容填进去。一个大约 550 个种子的库只用了不到两分钟。之后，这个同步任务会每六小时自动运行一次。

这个插件会通过你的 Jellyfin 服务器传输每个文件，因为 TorBox 的下载链接里带着你的 API key。你的 key 永远不会传到播放器那边。

## 出现问题时 {#when-something-is-wrong}

| 你看到的内容 | 该怎么做 |
|---|---|
| zurg 日志:`YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` 和 `Account torbox refused zurg (the account's plan does not include API access)` | 这个密钥用的是 TorBox 的免费套餐,或者你的付费套餐已经到期。请到 TorBox 上续费。zurg 会自己重新请求。 |
| Jellyfin 的媒体库是空的 | zurg 还在读取你的 TorBox 库。等 `http://localhost:9999/ready` 显示 `ready` 后,在 **Dashboard**、**Libraries** 下点击 **Scan All Libraries**。 |
| zurg 日志:`No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin 看到的 zurg 文件夹路径和 zurg 自己的不一样。使用 Docker 运行 Jellyfin 时常会出现这种情况。按第 2 步的做法,把该文件夹以相同的路径挂载到 Jellyfin 的容器中。 |
| zurg 日志:`Jellyfin server is busy` | Jellyfin 正在扫描中,无需处理。扫描结束后 zurg 会再次尝试。 |
| Jellyfin 提示 `Unknown Quick Connect code` | 验证码输错了,或者已经过期。请在 zurg 中重新点击 **Start QuickConnect**,然后使用新的验证码。 |
| 新下载的 TorBox 内容没有出现在 **TorBox Movies** 中 | 插件每六小时同步一次。在 **Scheduled Tasks** 下运行 **Sync TorBox library**,即可立即同步。 |

### 为什么 Jellyfin 扫描时会出现 429？ {#why-do-i-see-a-429-during-a-jellyfin-scan}

先检查返回错误的主机。TorBox API 请求、文件流和发往你自己服务器的请求,可能在不同的环节失败。不要在求助帖里贴出 API 密钥或完整的下载链接。

遇到 TorBox 速率限制时,等待重试间隔过去即可。使用同一个 API 密钥的其他客户端会共享这份额度。在限制生效期间重复执行完整扫描,只会增加请求数。请查看 [TorBox 限制](../providers/torbox-limits.md) 和 [Jellyfin 的扫描设置](jellyfin.md)。章节和 trickplay 图片提取即使没有人在观看,也会读取视频。

TorBox 本身是不是宕机了?请查看 [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me)。仍然无法解决的话,请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **zurg-support** 论坛提问。[获取帮助](../../guides/remote-help.md) 中说明了求助时应提供哪些信息。

## 常见问题 {#questions}

### 免费的 zurg 支持 TorBox 吗？ {#is-torbox-in-the-free-zurg}

不对。免费公开版的 zurg 只支持 Real-Debrid。TorBox 目前在赞助者的 nightly 构建版中提供，TB zurg 插件也是。[赞助的权益](../../guides/sponsorship.md)一文列出了其他内容。

### 我需要哪个 TorBox 套餐？ {#which-torbox-plan-do-i-need}

任何付费套餐都可以。zurg 和插件只是读取你的库，所以套餐的同时下载数量限制对它们没有影响。[TorBox 与 zurg](../providers/torbox.md) 页面有详细说明。

### 会有东西下载到我的磁盘上吗？ {#does-anything-download-to-my-disk}

无论哪种设置，都不需要在本地保存每部电影的完整副本。Jellyfin 仍然会占用一些空间存放元数据，播放时也可能写入临时文件。

### 可以同时使用 TorBox 和 Real-Debrid 吗？ {#can-i-use-torbox-and-real-debrid-together}

是的。zurg 会把所有账号都放进同一个 `movies` 和 `shows` 文件夹里。使用插件时，每个服务装一个。**RD zurg** 是 Real-Debrid 对应的那个。

### Plex 呢？ {#what-about-plex}

同样的 zurg 文件夹也能在 Plex Media Server 中使用：参见 [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md)，并在安装程序中输入 `2` 选择 TorBox。如果没有 Plex 服务器，rex 也能把库显示在每个 Plex 应用中：参见 [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md)。
