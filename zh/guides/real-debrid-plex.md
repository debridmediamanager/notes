# Plex 中使用 Real-Debrid，可选是否配合 rclone {#real-debrid-in-plex-with-or-without-rclone}

**还在用 Plex Media Server？** 用 zurg 和 rclone。你的 Real-Debrid 库会以两个文件夹出现，分别是 `movies` 和 `shows`。在 Plex 里把它们和本地文件夹一起添加。播放时文件从 Real-Debrid 流式读取。[免费公开版](../zurg/guides/mount-real-debrid.md)支持这种设置。下面的步骤使用赞助者 nightly 版本，其中包含 rclone。

**想用 Plex 应用但不想装 rclone？** [搭配 zurg 运行 rex](../rex/with-zurg.md)。Plex 应用会连接 rex 来读取这个库。本地文件仍然可以继续用 Plex Media Server。rex 个人使用免费，可以从[任何兼容的源](../rex/any-source.md)读取库。把 zurg 作为源需要赞助者权限。

**没有单独的电脑？** [适用于 Android 的 zurg+rex](../zurg/guides/android.md)可以在兼容的 Android 设备上运行。观看时它需要保持运行。选择硬件前，请先查看 [TV 设置和播放器要求](../rex/debrid-plex-tv.md)。

要迁移现有的库？请先[与 plex_debrid 并行测试](plex-debrid-migration.md)。如果用的是树莓派和 Shield，请[确认由哪台设备托管 Plex](raspberry-pi-shield.md)。

## 你需要准备 {#what-you-need}

- **赞助。** zurg 的 nightly 版本只提供给赞助者。在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上赞助后，你的 GitHub 账号就能访问下载。[赞助能获得什么](sponsorship.md) 里有其他内容。
- **一个 Real-Debrid 高级账号**，以及它的 API 令牌：[你的 Real-Debrid API 令牌](real-debrid-api-token.md) 说明了去哪里找它。
- **与 zurg 在同一台电脑上的 Plex Media Server。** Plex 从 zurg 的文件夹里读取文件，所以它必须能看到这些文件。之后，任何 Plex 应用都可以观看。
- **一台保持开机的电脑**：Windows 10 或 11、Linux、Mac，或者装有 Docker 的 Linux 机器。

## 1. 安装 zurg {#1-install-zurg}

每个安装页面都以一行安装命令开始。当它显示 `Choose one or more providers in priority order:` 时，输入 `1` 选择 Real-Debrid，然后粘贴你的 token。

| 你的电脑 | 安装方式 | 你的媒体库会出现在 |
|---|---|---|
| Windows | [Windows 上的 zurg](../zurg/setup/windows.md) | `Z:\movies` 和 `Z:\shows` |
| Linux | [Linux 上的 zurg](../zurg/setup/linux.md) | `/mnt/zurg/movies` 和 `/mnt/zurg/shows` |
| Mac | [macOS 上的 zurg](../zurg/setup/macos.md) | `/Volumes/Zurg/movies` 和 `/Volumes/Zurg/shows` |
| 带 Docker 的 Linux | [一个 Docker Compose 文件](../zurg/guides/docker-compose.md)，它会在 zurg 旁边运行 Plex Media Server | `/zurg_mnt/zurg/movies` 和 `/zurg_mnt/zurg/shows` |

安装程序最后会运行 `zurg doctor`，输出一列 `PASS` 行。

## 2. 检查文件夹 {#2-check-the-folders}

打开 zurg 的驱动器或文件夹。你应该能看到 `movies`、`shows`、`__all__`、`__downloads__`、`__unplayable__` 和 `version.txt`。

第一次启动时，zurg 会读取你整个 Real-Debrid 账户。在这完成之前，这些文件夹会一直是空的。要确认的话，在浏览器中打开 `http://localhost:9999/ready`：等你的媒体库加载完成后，页面会显示 `ready`。

## 3. 在 Plex 中添加文件夹 {#3-add-the-folders-in-plex}

在 Plex Web 中，点击侧边栏里服务器名称旁边的 **Add Library** 按钮：

1. 选择 **Movies**，然后点击 **Next**。
2. 点击 **Browse for media folder**，选择上表中 zurg 的 `movies` 文件夹，例如 Windows 上的 `Z:\movies`。
3. 点击 **Add Library**。

对 **TV Shows** 和 `shows` 文件夹重复同样的操作。之后 Plex 会扫描这两个库，并自动补全海报和标题。

## 4. 让 zurg 通知 Plex 有新内容 {#4-let-zurg-tell-plex-about-new-things}

Plex 不会察觉到 Real-Debrid 账户里新增了内容,zurg 可以告诉它。打开 zurg 的仪表盘 `http://localhost:9999/config/`,进入 **Media Server Integration**,然后点击 **Login with Plex**。登录 Plex 并选择你的服务器。

![The Media Server Integration section of zurg's dashboard, with the Login with Plex button](../assets/real-debrid-plex/01-zurg-login-with-plex.webp)

之后 zurg 会在每个有变化的文件夹上请求 Plex 进行扫描。它还会关闭几项对流媒体库有风险的 Plex 设置,例如 **Empty trash automatically after every scan**:[推荐的 Plex 设置](../zurg/guides/plex.md#recommended-plex-settings) 列出了这些设置。

## 出现问题时 {#when-something-is-wrong}

| 你看到的情况 | 你该怎么做 |
|---|---|
| Plex 找不到任何东西，或者 zurg 的文件夹是空的 | zurg 还在读取你的账户。等到 `http://localhost:9999/ready` 显示 `ready`，然后在 Plex 里重新扫描。 |
| 在 Windows 上没有 `Z:` 盘，或者 Plex 找不到 `Z:\movies` | `Z:` 属于你的 Windows 桌面会话，zurg 的安装程序会在你登录时在那里启动 zurg。以管理员身份打开的 PowerShell 也看不到它。[Windows 出问题时](../zurg/setup/windows.md#when-something-is-wrong)列出了每种情况的处理方法。 |
| 在 Linux 上，Plex 看到的是空文件夹，或者打不开它，并且 `./zurg doctor` 提示 `user_allow_other is not enabled in /etc/fuse.conf; the mount will be visible only to the zurg service user` | Plex 和 zurg 用的不是同一个用户。用 <code>echo user_allow_other &#124; sudo tee -a /etc/fuse.conf</code> 允许其他用户访问，然后在 zurg 的文件夹里运行 `./zurg service restart`。 |
| 在 Docker 里，zurg 重启后 Plex 的媒体库变空，并且 `docker exec plex ls /zurg_mnt/zurg` 提示 `Transport endpoint is not connected` | 用 `rslave` 把 zurg 的文件夹挂载给 Plex 的容器：`/zurg_mnt:/zurg_mnt:rslave`。[一个 Docker Compose 文件示例](../zurg/guides/docker-compose.md)里有这一项。 |
| zurg 的文件夹里出现了新内容，但 Plex 里没有 | 执行第 4 步。在那之前，先在 Plex 里对该媒体库点击 **Scan Library Files**。 |
| zurg 提示 `bad_token` | Real-Debrid 令牌不对，或者被截断了。[你的 Real-Debrid API 令牌](real-debrid-api-token.md#when-something-is-wrong)里有解决办法。 |
| 你的磁盘被占满了 | zurg 会保存一份你播放过的内容的缓存，默认最多 256G。按照[控制缓存大小](../zurg/setup/windows.md#keeping-the-cache-small)（Windows）或[挂载点使用的磁盘](../zurg/setup/linux.md#disk-the-mount-uses)（Linux）中的说明进行限制。 |

还是解决不了？到 [Discord](https://discord.com/invite/7u4YjMThXP) 上的 **zurg-support** 论坛提问。[获取帮助](remote-help.md)里写了需要附上哪些信息。

## 常见问题 {#questions}

### 有没有教程可以设置 DMM、zurg 和 rclone 以便在 Plex 中串流？ {#is-there-a-guide-to-set-up-dmm-zurg-and-rclone-to-stream-in-plex}

本页面。你不需要自己设置 rclone，zurg 的安装程序会下载它，并由 zurg 运行。DMM 用来查找资源并把它们添加到你的 Real-Debrid 账户中（[DMM 是什么以及如何使用](../dmm/index.md)）。之后 zurg 会在它的文件夹中显示这些内容，Plex 再把它们识别出来。

### 电影会下载到我的电脑上吗？ {#do-the-movies-download-to-my-computer}

不对。Plex 在你点击播放时，会通过 zurg 从 Real-Debrid 读取每个文件。zurg 会缓存已播放过的内容，缓存可能会变得很大，具体请看上面的磁盘一行。

### 可以不用 Plex Media Server 吗？ {#can-i-skip-plex-media-server}

是的，可以配合 rex 使用。[rex 与 zurg](../rex/with-zurg.md) 会把你的 zurg 库显示在 Plex 应用中，不需要 Plex Media Server，也不需要挂载。你也可以两者一起运行：[一个 Docker Compose 文件](../zurg/guides/docker-compose.md) 就能在同一台机器上运行 zurg、Plex Media Server 和 rex。

### 它也支持 TorBox 或 Usenet 吗？ {#does-it-work-with-torbox-or-usenet-too}

是的。zurg 的安装程序同样支持 TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud 和 Usenet，并且它们都会放进同一个 `movies` 和 `shows` 文件夹里。[提供商](../zurg/providers/index.md) 页面里有每个服务的说明。关于 Usenet，请参阅 [在 Plex 中串流 Usenet](../zurg/guides/usenet-plex.md)。

### 有免费的方法吗？ {#is-there-a-free-way}

是的，针对 Real-Debrid。zurg 的公开版本是免费的，它可以[把 Real-Debrid 挂载成一个驱动器](../zurg/guides/mount-real-debrid.md)，Plex 以同样的方式读取它。
