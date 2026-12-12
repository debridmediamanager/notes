# 使用 TorBox 配合 Jellyfin 的最佳方法是什么？ {#whats-the-best-way-to-use-torbox-with-jellyfin}

使用 **zurg**。它会把你的 TorBox 库显示为一个文件夹，里面有 `movies` 和 `shows` 两个子文件夹。把这两个文件夹在 Jellyfin 中添加为媒体库。这样你 TorBox 账户中的所有内容都能在每个 Jellyfin 应用中播放。按下播放时直接从 TorBox 串流，无需先下载。zurg 还会在有新内容到达时通知 Jellyfin，因此你无需手动扫描。

只使用 Jellyfin？**TB zurg** 插件则直接把你的 TorBox 库接入 Jellyfin，无需文件夹，也无需在旁边运行 zurg。

[DMM 赞助](../../guides/sponsorship.md) 包含这两者。TorBox 包含在 zurg 的每夜构建版中，不在免费的公开版本里。插件从 DMM 安装。两者都需要付费的 TorBox 套餐，因为 TorBox 的免费套餐没有 API 访问权限。

**想找一个还没添加的标题？** 插件显示的是你的 TorBox 库。要查找新资源，请在 [DMM](../../dmm/torbox.md) 中搜索，在已缓存的资源上选择 **Instant TB**，并确认它出现在 TorBox 中。然后在 Jellyfin 中运行 **Sync TorBox library**，或等待下一次同步。如果使用挂载的文件夹，zurg 可以在文件夹变化时通知 Jellyfin。

| | zurg 的文件夹 | TB zurg 插件 |
|---|---|---|
| 运行内容 | 与 Jellyfin 并行运行的 zurg | 仅 Jellyfin |
| 其他应用能否读取该库（Plex、Infuse、Sonarr 和 Radarr） | 能 | 不能 |
| 新的 TorBox 下载何时进入 Jellyfin | zurg 立即通知 Jellyfin | 在下一次同步时，每六小时一次 |
| 需要 | Jellyfin 与 zurg 在同一台机器上 | Jellyfin 12 |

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

在 Jellyfin 中打开 **Dashboard**，然后进入 **Libraries**，按下 **Add Media Library**：

1. 将 **Content type** 设为 **Movies**。
2. 在 **Folders** 旁边按下 **+**，然后选择上方表格中 zurg 的 `movies` 文件夹。
3. 按下 **OK**。

对 **Shows** 和 `shows` 文件夹重复同样的操作。Jellyfin 会扫描这两个库，并自动补全海报和标题。

**Jellyfin 运行在 Docker 中？** 请为它的容器挂载 zurg 的文件夹，路径要与 zurg 使用的路径相同，并加上 `rslave`。例如 `/mnt/zurg:/mnt/zurg:ro,rslave`。之后 zurg 在请求扫描时就能找到对应的 Jellyfin 库。

### 3. 让 zurg 通知 Jellyfin 有新内容 {#3-let-zurg-tell-jellyfin-about-new-things}

1. 打开 zurg 的控制面板 `http://localhost:9999/config/`。在 **Jellyfin** 旁边点击 **Connect to Jellyfin**。
2. 输入 Jellyfin 的地址，例如 `http://192.168.1.10:8096`，然后点击 **Check Server**。zurg 会显示你的服务器名称和 `QuickConnect is enabled`。
3. 点击 **Start QuickConnect**。zurg 会显示一个六位数的代码。
4. 在 Jellyfin 里点击右上角的头像，然后点击 **Quick Connect**。输入代码，再点击 **Authorize**。Jellyfin 会提示 `You have successfully authenticated your device!`
5. 回到 zurg，**Jellyfin** 那一行现在会显示 **Connected**。

从这以后，每当某个文件夹有变化，zurg 都会让 Jellyfin 扫描它。你通过 [DMM](../../dmm/torbox.md) 或其他方式添加到 TorBox 的电影，一两分钟后就会出现在 Jellyfin 里。

## 方法二：TB zurg 插件 {#way-2-the-tb-zurg-plugin}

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
| zurg 日志:`YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` 以及 `Account torbox refused zurg (the account's plan does not include API access)` | 这个密钥用的是 TorBox 的免费套餐,或者你的付费套餐已经到期。请到 TorBox 上续费。zurg 会自己重新尝试。 |
| Jellyfin 的媒体库是空的 | zurg 还在读取你的 TorBox 库。等到 `http://localhost:9999/ready` 显示 `ready`,然后在 **Dashboard**、**Libraries** 下按 **Scan All Libraries**。 |
| zurg 日志:`No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin 看到的 zurg 文件夹路径和 zurg 自己的不一样。使用 Docker 运行 Jellyfin 时常会出现这种情况。请按第 2 步的做法,让 Jellyfin 的容器把这个文件夹挂载到相同的路径。 |
| zurg 日志:`Jellyfin server is busy` | Jellyfin 正在扫描中。无需处理。扫描结束后 zurg 会再次尝试。 |
| Jellyfin 提示 `Unknown Quick Connect code` | 验证码输错了,或者已经过期。请在 zurg 中重新按 **Start QuickConnect**,然后使用新的验证码。 |
| 新的 TorBox 下载没有出现在 **TorBox Movies** 中 | 插件每六小时同步一次。若想立即同步,请在 **Scheduled Tasks** 下运行 **Sync TorBox library**。 |

如果扫描恰好与 `429` 同时出现,请检查是哪个服务返回的。如果是 TorBox,在开始下一次扫描之前,请先查看 [服务商限制](../providers/torbox-limits.md) 和 [Jellyfin 的后台扫描设置](jellyfin.md)。

TorBox 本身是不是宕机了?可以查看 [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me)。仍然无法解决?请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **zurg-support** 论坛提问。[获取帮助](../../guides/remote-help.md) 中说明了需要提供哪些信息。

## 常见问题 {#questions}

### 免费的 zurg 支持 TorBox 吗？ {#is-torbox-in-the-free-zurg}

不对。免费公开版的 zurg 只支持 Real-Debrid。TorBox 目前在赞助者的 nightly 构建版中提供，TB zurg 插件也是。[赞助的权益](../../guides/sponsorship.md)一文列出了其他内容。

### 我需要哪个 TorBox 套餐？ {#which-torbox-plan-do-i-need}

任何付费套餐都可以。zurg 和插件只是读取你的库，所以套餐的同时下载数量限制对它们没有影响。[TorBox 与 zurg](../providers/torbox.md) 页面有详细说明。

### 会有东西下载到我的磁盘上吗？ {#does-anything-download-to-my-disk}

不对。Jellyfin 在播放时会通过 zurg 或插件从 TorBox 读取每个文件。

### 可以同时使用 TorBox 和 Real-Debrid 吗？ {#can-i-use-torbox-and-real-debrid-together}

是的。zurg 会把所有账号都放进同一个 `movies` 和 `shows` 文件夹里。使用插件时，每个服务装一个。**RD zurg** 是 Real-Debrid 对应的那个。

### Plex 呢？ {#what-about-plex}

同样的 zurg 文件夹也能在 Plex Media Server 中使用：参见 [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md)，并在安装程序中输入 `2` 选择 TorBox。如果没有 Plex 服务器，rex 也能把库显示在每个 Plex 应用中：参见 [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md)。
