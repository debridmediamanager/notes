# Windows，二进制文件，从零开始 {#windows-the-binary-from-scratch}

## 一行命令方式 {#one-line-option}

从 PowerShell 运行可选的赞助者初始化脚本。它会通过 UAC 安装 WinFsp，下载 zurg，并运行
provider 选择器和诊断工具：

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

它使用 GitHub 浏览器登录，并安装到 `$HOME\zurg`。已有的二进制文件和配置会保留。如果你想走手动方式，请继续
往下看。

不需要 Docker，也不需要 WSL：只要一个文件夹里放 zurg `.exe`，一个只需写一次的 `config.yml`，然后在资源管理器中使用 `Z:` 盘符即可。
本页分两轮完整介绍整个流程：先是 **RealDebrid 搭配 qBittorrent 端点**，然后完全重置，再用 **Usenet 搭配 SABnzbd 端点**。之所以这样安排，是因为这两种安装是大家最常做的，而且它们分别用到了 zurg 的不同部分。

下面的内容都是在一次实际安装中记录的：Windows 11 Pro 23H2（build 22631）、PowerShell 5.1、WinFsp 2.0.23075、zurg `2026.08.30.0459-nightly-73-g5b4c9790`，以及一个 Real-Debrid 账户和一个 Usenet 新闻服务账户。用户名已更改。API 密钥和库中条目数量仅作示例，其中的任何凭据同样只是示例。

## 你需要准备 {#what-you-need}

- **zurg.exe** — 从[赞助者发布页](https://github.com/debridmediamanager/zurg/releases)下载。在 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 上成为赞助者，以便为你的 GitHub 账号开通访问权限。本页假设你已经下载好了它。
- **WinFsp** — zurg 通过 rclone 挂载资源库，而在 Windows 上 rclone 需要 WinFsp 才能使用盘符。可以静默安装，也可以从[安装程序](https://github.com/winfsp/winfsp/releases)手动安装：

  ```powershell
  $url = "https://github.com/winfsp/winfsp/releases/download/v2.1/winfsp-2.1.25156.msi"
  Invoke-WebRequest -Uri $url -OutFile "$env:TEMP\winfsp.msi" -UseBasicParsing
  Start-Process msiexec.exe -ArgumentList "/i", "$env:TEMP\winfsp.msi", "/qn", "/norestart" -Wait
  ```

- **一个账号** — 第一步需要一个 Real-Debrid API token，第二步需要一个新闻服务器。

就这些了。内置安装程序会下载 rclone，如果你的 PATH 中还没有 ffprobe，也会一并下载。

## 推荐：让 zurg 自动完成设置 {#recommended-let-zurg-finish-the-setup}

制作一个文件夹，把 `zurg.exe` 放进去，然后在 PowerShell 中运行安装程序：

```powershell
New-Item -ItemType Directory -Force "$HOME\zurg" | Out-Null
Set-Location "$HOME\zurg"
# Copy the downloaded zurg.exe here, then:
.\zurg.exe setup
.\zurg.exe doctor
```

`setup` 会询问要配置哪些提供商。请按优先顺序选择一个或多个：Real-Debrid、TorBox、AllDebrid、Usenet、Premiumize、Debrid-Link 和 Offcloud。它只会索取所选提供商的凭据。之后它会：

1. 创建并验证 `config.yml`。
2. 将其 ACL 限制为你的用户、SYSTEM 和 Administrators。
3. 下载 `bin\rclone.exe`；如果 PATH 中已经有 ffprobe，则不再下载 `bin\ffprobe.exe`（此时 `config.yml` 中会写着 `ffprobe_binary: ffprobe`）。
4. 在 `Z:` 上启用 rclone 挂载。
5. 将 `\Zurg\zurg` 注册为交互式登录任务，并在桌面用户登录时启动它。

需要时可以选择其他未使用的盘符：

```powershell
.\zurg.exe setup --mount-path "Y:"
```

安装程序可以安全地重复运行。它会更新生成的任务，但不会替换已存在的 `config.yml`。

之所以使用交互式任务，是有意为之。WinFsp 驱动器挂载属于创建它的 Windows 登录会话。普通的 Windows 服务运行在会话 0 中，其驱动器对桌面上的 Plex 和资源管理器不可见。此安装程序的行为已于 2026 年 9 月 4 日在 Windows 11 上验证。

从 nightly 2026.12.10 开始，只要 zurg 停止（例如关闭了它的窗口），任务还会在 5 分钟内将其重新启动。`.\zurg.exe service stop` 会关闭此行为，直到你执行 `.\zurg.exe service start`；如果要为旧版本创建的任务添加此功能，请再次运行 `.\zurg.exe setup`。

下面的演练会先说明安装程序背后的文件和配置，然后搭建 Real-Debrid 和 Usenet 下载客户端的设置。当你想自己组装这些部分时，手动首次运行和计划任务的步骤会很有用。

## 1. 手动首次运行：zurg 会建立自己的目录 {#1-manual-first-run-zurg-builds-its-own-home}

创建一个文件夹，把可执行文件放进去，然后在没有配置文件的情况下运行一次：

```powershell
PS C:\Users\you> mkdir C:\Users\you\zurg
PS C:\Users\you\zurg> .\zurg.exe
```

zurg 会生成一个与提供商无关的默认配置，告诉你接下来该做什么，然后退出：

```
INFO  setup  Config file not found, creating default from config.simple.yml
INFO  zurg   Default config created at config.yml
INFO  zurg   Run zurg setup to choose provider(s), or add a providers block to config.yml, then rerun zurg.
```

运行 `.\zurg.exe setup` 来选择提供商并下载辅助程序。setup 完成后，文件夹结构如下：

```
C:\Users\you\zurg\
├── bin\                rclone.exe, and ffprobe.exe unless ffprobe was on your PATH
├── data\               library cache, keys, the __magic__ table
├── dump\
├── logs\               zurg.log, rclone.log
├── nzbs\               the Usenet watch directory (second pass)
├── strm\
├── config.yml
└── zurg.exe
```

生成的 `config.yml` 一开始提供商列表是空的，还有两个目录过滤器。setup 会根据你的选择填充这个列表。下面的手动示例会用每个教程对应的配置替换它。

## 2. RealDebrid 步骤 {#2-the-realdebrid-pass}

### 配置文件 {#the-config}

用下面的内容覆盖 `config.yml`：包含 Real-Debrid token、开启 qBittorrent 端点，并把挂载盘符设为 `Z:`：

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

qbittorrent:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv-sonarr, radarr]
```

以下是三个 Windows 相关的注意事项：

- **`--links` 是可选的，但建议保留。** zurg 把资料库作为 rclone union 提供，它由本地和远程两部分组成。驱动器出现时，WinFsp 会立即询问挂载根目录是不是符号链接。如果不加这个参数，rclone 会对这次探测回复 `ERROR : symlinks not supported without the --links flag: /`，但仍然会正常挂载。我在 2026-08-31 做过测试，使用 zurg `2026.08.31.0443-nightly`，分别配合 rclone 1.74.2 和 1.75.0。无论有没有这个参数，驱动器、union 的两部分以及 `__magic__` 写入的表现都完全一样。加上参数后，同样的探测会记录 `NOTICE: union root '': Symlinks support enabled`。而且如果你以后在 `data\local` 下放真正的符号链接，rclone 也能正确处理。保留它，日志会更干净。
- **`mount_path: "Z:"`** 这里是盘符，不是 POSIX 路径。任何空闲的盘符都可以用。
- **如果你想让 Sonarr 或 Radarr 从这台机器导入文件，请保留 `magic.enabled: true`。** 导入实际上是在 `__magic__` 里做一次重命名。没有它的话，每次导入都会变成完整下载。下面的 Usenet 部分也是同样的道理。

### 启动并查看日志 {#start-it-and-read-the-log}

以普通方式启动 zurg，在该文件夹中打开一个 PowerShell 窗口：

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

它首先会执行 Real-Debrid 的网络测试：对每个下载地区的测试链接进行解除限制，并测量延迟，大约需要二十秒。随后会出现比较重要的日志行：

```
INFO  network_test  Network test completed!
INFO  zurg          Provider realdebrid ready (type=realdebrid)
INFO  router        __magic__ serves sidecar files from data\local\__magic__
INFO  router.qbittorrent  qBittorrent API on /api/v2 and /qbittorrent/api/v2, save path Z:/__magic__/__all__, categories tv-sonarr, radarr
INFO  router.qbittorrent  qBittorrent: generated an API key in data/qbittorrent-apikey — paste it into Sonarr or Radarr's API Key field, or pin one as qbittorrent.api_key in config.yml
INFO  zurg          Starting server on http://[::]:9999
INFO  rclone        rclone started with mount Z:, union local C:\Users\you\zurg\data\local
```

日志中不会显示密钥本身。密钥保存在 `data\qbittorrent-apikey` 中。接着开始遍历资料库。首次启动会读取账户上的所有种子，账户较大时需要一段时间。遍历时会与账户上的其他操作共用服务商的 API 配额。**遍历期间，`__magic__` 会回复 *Library is still loading*，这是正常现象，不是故障。**

你可能会看到一条警告，它已知且不影响运行：

| 警告 | 含义 |
|---|---|
| `Debug logging is enabled` | 生成的默认配置日志较详细。添加 `log_level: INFO` 即可减少日志输出。 |

![zurg 在 PowerShell 窗口中运行](../../assets/windows-setup/20-console-rd.webp)

### 仪表板 {#the-dashboard}

`http://localhost:9999/` — 库的大小随着遍历进行不断增长，还有流量和内存。**Quick Links** 就是整个界面：Torrent Manager、Config、Directories、Magic、Logs。

![Windows 上的 zurg 仪表盘](../../assets/windows-setup/10-dashboard-home.webp)

**Config** 是首次运行后所有设置的所在。providers 区块显示唯一的账户：

![带有 Real-Debrid 行的 providers 区块](../../assets/windows-setup/12-config-providers.webp)

download-client 区块——和你在 `config.yml` 里设置的是同一批开关，可以在这里编辑，每次修改都会标上 **Restart Required**，这句话是字面意思：两个端点都只在启动时注册一次路由。

![开启了 qBittorrent 端点的 __magic__ 和 download clients 区块](../../assets/windows-setup/13-config-magic-qbittorrent.webp)

还有挂载区块，显示盘符和 rclone 的监管状态：

![配置了 Z: 的 rclone 挂载区块](../../assets/windows-setup/14-config-rclone.webp)

### Z: 盘 {#the-z-drive}

当 zurg 运行时，`Z:` 会在资源管理器里显示为一个 PB 级别的文件系统：

![资源管理器中的 Z: 盘](../../assets/windows-setup/21-explorer-z.webp)

**但前提是 zurg 运行在资源管理器能看到的地方。这也是这套设置里唯一一条真正属于 Windows 特有的规则。** 盘符挂载属于创建它的*登录会话*。如果你从 SSH 连接或服务里启动 zurg，挂载会存在、也能正常工作，但你的桌面看不到它。这不是 WinFsp 或 rclone 的 bug，而是 Windows 限定盘符作用范围的方式。[最后一节](#keeping-it-running-the-session-rules)给出了可行的方法，即交互式计划任务，并说明了测试其他方案的结果。

### 验证 qBittorrent 端点 {#prove-the-qbittorrent-endpoint}

在任意 PowerShell 中，所有平台的探测命令都一样：

```powershell
PS> $KEY = Get-Content data\qbittorrent-apikey
PS> Invoke-WebRequest "http://localhost:9999/api/v2/app/webapiVersion"

# the healthy unauthenticated answer is a 403 — "the API is here, log in"
PS> Invoke-RestMethod "http://localhost:9999/api/v2/app/version" -Headers @{ Authorization = "Bearer $KEY" }
v5.0.4
PS> (Invoke-RestMethod "http://localhost:9999/api/v2/app/preferences" -Headers @{ Authorization = "Bearer $KEY" }).save_path
Z:/__magic__/__all__
```

添加种子也一样。`.torrent` 文件用 `curl.exe -F` 上传（Windows PowerShell 里的普通 `curl` 其实是 `Invoke-WebRequest`，没有 `-F` 参数），或者让任何客户端替你完成：

```
INFO  router.qbittorrent  qBittorrent: added op1176 (dc98af37…) to realdebrid as W7FRRMVJWUOMS
```

这次安装抓取的发布版本在账户里没有缓存，所以 \*arr 风格的队列显示真正在下载。进度在大约六分钟内从 2% 涨到 10%、50%、75%，再到 99%，速率由 Real-Debrid 报告。然后出现了：

```
INFO  router.qbittorrent  qBittorrent: op1176 (dc98af37…) finished on realdebrid
```

之后种子显示已完成，并有一个可供导入的文件夹：

```
"content_path": "Z:/__magic__/__all__/[NanakoRaws] One Piece S01E1176 (THK TV 1080p HEVC AAC)"
```

通过 `Z:` 读取文件，几毫秒就读到了一兆字节。rclone 的 VFS 预读在供应商前面做缓冲，所以热读取接近本地磁盘速度，文章数据则在后台继续流入。

有一种拒绝情况值得了解。这次安装最先尝试的发布版本名称里带有 `…WEBRip…`，而 Real-Debrid 会直接屏蔽某些发布名称。zurg 知道这些规律，会在占用添加名额之前就拒绝：

```
WARN  router.qbittorrent  qBittorrent: realdebrid will not take op1176: it refuses that name outright, so the next account is tried
```

换一个命名不同的发布版本，就能正常添加。[种子使用教程](../guides/sonarr-radarr-torrents.md)深入介绍了整个接口，包括超时、仅缓存模式和失败语义。客户端设置与教程中的一致，只是有两点 Windows 注意事项：如果 \*arr 和 zurg 运行在同一台机器上，**Host** 填 `localhost`；并且 \*arr 必须与 zurg 运行在同一个登录会话中，才能看到 `Z:`。详见[会话规则](#keeping-it-running-the-session-rules)。

## 3. 重置 {#3-reset}

把安装从 Real-Debrid 切换到 Usenet，需要先清空一次。先停止 zurg，再删除第一次安装时生成的所有内容，但保留可执行文件和 `bin\`，这样辅助程序就不用重新下载。

```powershell
PS> cd C:\Users\you\zurg
PS> .\zurg.exe service uninstall      # removes the task setup made; or Unregister-ScheduledTask zurg for the manual one, or close the console window
PS> taskkill /IM zurg.exe /F ; taskkill /IM rclone.exe /F
PS> Get-ChildItem -Exclude zurg.exe, bin | Remove-Item -Recurse -Force
PS> Get-ChildItem

bin
zurg.exe
```

那条 `Get-ChildItem -Exclude … | Remove-Item` 就是整个重置操作。它会删除 `config.yml`、`data\`、`logs\`、`nzbs\` 等所有内容。留下来的，正是全新安装所需要的东西。

## 4. Usenet 步骤 {#4-the-usenet-pass}

### 配置文件 {#the-config-1}

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.usenet.com
      port: 563
      tls: true
      username: YOUR_NEWS_USERNAME
      password: YOUR_NEWS_PASSWORD
      connections: 8

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

sabnzbd:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv, movies]
```

和之前的结构相同，只是服务商不同：这里用的是新闻账号而不是 debrid token，并且使用 SABnzbd 端点而不是 qBittorrent 端点：

对于串流来说，八个连接已经足够；账号套餐本身会注明连接数上限。

### 启动 {#start-it}

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

与第一次运行相比，差别一目了然：没有扫描过程。NZB 库一开始是空的，在你放入 NZB 之前，没有任何东西需要从别处获取，所以启动时只需要做网络测试、输出端点信息，以及连接新闻服务器：

```
INFO  nzb       NZB articles are kept in memory for the life of the process (nzb_segments: resident)
INFO  zurg      Provider nzb ready (type=nzb)
INFO  router    __magic__ serves sidecar files from data\local\__magic__
INFO  router.sabnzbd  SABnzbd API on /api and /sabnzbd/api, completed directory Z:/__magic__/__all__, categories tv, movies
INFO  router.sabnzbd  SABnzbd: generated an API key in data/sabnzbd-apikey — paste it into Sonarr or Radarr, or pin one as sabnzbd.api_key in config.yml
INFO  zurg      Starting server on http://[::]:9999
INFO  rclone    rclone started with mount Z:, union local C:\Users\you\zurg\data\local
INFO  zurg      Usenet account nzb connected: nntps://news.example.com:563 (8 connections)
```

zurg 一启动就会连接新闻服务器，并保持连接处于活跃状态，包括 TLS。SABnzbd 密钥会保存到 `data\sabnzbd-apikey`。

![zurg 在 PowerShell 窗口中提供 Usenet 服务](../../assets/windows-setup/50-console-usenet.webp)

现在仪表盘显示的是一个空库，这是正常的：

![带有 Usenet 提供方的仪表盘，在下方 NZB 添加后显示一个条目](../../assets/windows-setup/40-dashboard-usenet.webp)

providers 配置块包含新闻账户，download-client 配置块现在显示了 SABnzbd 的部分：

![带有 nzb 行的 providers 配置块](../../assets/windows-setup/41-config-providers-nzb.webp)

![__magic__ 和 download clients 配置块，SABnzbd 端点已开启](../../assets/windows-setup/42-config-magic-sabnzbd.webp)

### 放入一个 NZB 文件 {#drop-an-nzb-in}

`nzbs\` 目录是唯一的入口。把一个 NZB 放进去，不管是从哪个索引站下载的，zurg 都会自动处理：

```powershell
PS> Copy-Item .\lanterns.nzb C:\Users\you\zurg\nzbs\
```

```
INFO  nzb  Loaded NZB lanterns.nzb: 8 files
```

看到这一行，就说明 NZB 解析成功了。发布内容会以文件夹的形式出现在挂载点的 `__magic__\__all__` 下面。Usenet 发布的文件名由发布者随意起，所以里面的文件可能长这样：`J8AZfuVQCD4yPpRIF566Bv0xKoEpYa3M.mkv`。外层文件夹用的是 NZB 的名字，里面的文件用的是发布者起的名字：

![File Explorer 中库文件夹内的情况，显示发布文件夹](../../assets/windows-setup/51-explorer-magic-lanterns.webp)

到这一步还没有下载任何东西，直到有程序去读取文件才会开始下载。第一次读取某一集（162 MB）时，zurg 只会抓取覆盖所请求范围的那些文章，做 yEnc 解码后返回结果。之后的读取会很快，因为 VFS 已经提前读取了周围的数据。一个 60 GB 的 remux 文件，在 Usenet 或 debrid 上都不会占用你的本地磁盘空间。

SABnzbd 接口和以前一样，可以用同样的方式探测：

```powershell
PS> $KEY = Get-Content data\sabnzbd-apikey
PS> Invoke-RestMethod "http://localhost:9999/api?mode=version&apikey=$KEY&output=json"
{"version":"4.5.1"}
PS> (Invoke-RestMethod "http://localhost:9999/api?mode=get_config&apikey=$KEY&output=json").config.misc.complete_dir
Z:/__magic__/__all__
```

密钥错误时，zurg 会在响应体里返回拒绝信息，HTTP 状态码仍然是 200。这是 SABnzbd 本身的行为，zurg 也照着做：

```powershell
PS> Invoke-RestMethod "http://localhost:9999/api?mode=queue&apikey=wrong&output=json"
{"status":false,"error":"API Key Incorrect"}
```

客户端这边（Sonarr、Radarr、分类、`Z:\__magic__` 下的根文件夹等）可以参考[Usenet 图文教程](../guides/sonarr-radarr.md)，里面有分步说明。其中的每个路径都只需把 `/mnt/zurg/__magic__` 替换成 `Z:\__magic__` 即可。[Usenet 指南](../guides/usenet.md)则介绍了账号分组、保留时长和修复相关内容。

## 保持运行：会话规则 {#keeping-it-running-the-session-rules}

一个盘符归属于挂载它的登录会话。实际情况下，以本页面所截取的那台机器为例：

| zurg 的启动方式 | 挂载结果 |
|---|---|
| 你手动打开的 PowerShell 窗口 | 桌面上出现 `Z:` |
| SSH（`ssh you@machine … zurg.exe`） | 可以正常提供服务，但**桌面上看不到**——SSH 登录会话不是你的桌面会话 |
| 通过 SSH 执行 `Invoke-CimMethod Win32_Process Create` | 同上，新进程会继承调用者的登录会话 |
| PsExec `-i 1` | 进程运行在交互式会话中，但处于自己的**独立登录会话**，挂载结果对桌面依然不可见 |
| **交互式计划任务** | **桌面上出现 `Z:`** |

`zurg setup` 会自动创建可用的交互式任务。请在 zurg 目录下执行以下命令进行管理：

```powershell
.\zurg.exe service status
.\zurg.exe service restart
.\zurg.exe service stop
.\zurg.exe service start
.\zurg.exe service uninstall
```

停止和重启操作会先通知 zurg 优雅关闭，让它的 rclone 子进程释放盘符。`uninstall` 会删除该任务，但保留二进制文件、配置、数据、日志和缓存。

如果想手动实现，可以创建一个以你的身份运行、且仅在你登录时才运行的计划任务：

```powershell
$wdir = "C:\Users\you\zurg"
Set-Content "$wdir\start-zurg.cmd" "@echo off`ncd /d $wdir`nzurg.exe --config config.yml"

$action    = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c $wdir\start-zurg.cmd"
$trigger   = New-ScheduledTaskTrigger -Once -At (Get-Date).AddSeconds(5)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive
$settings  = New-ScheduledTaskSettingsSet -Priority 4 -AllowStartIfOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName "zurg" -Action $action -Trigger $trigger `
  -Principal $principal -Settings $settings -Force
Start-ScheduledTask -TaskName "zurg"
```

把触发器换成**登录触发器**（`New-ScheduledTaskTrigger -AtLogOn`），而不是 `-Once`，这样重启后任务会自动恢复。`ExecutionTimeLimit ([TimeSpan]::Zero)` 很重要，否则任务计划程序会在 72 小时后强制结束该任务。

在这台机器上实测发现的两个坑：

- **使用 `-NoExit` 的控制台会卡住任务槽。** 如果启动器在 zurg 停止后仍保留窗口，计划任务程序会认为该任务仍在运行，之后每次 `Start-ScheduledTask` 都会被拒绝，并返回 `0x800710E0`。再次启动前请先执行 `Stop-ScheduledTask zurg`，或者像上面那样直接运行二进制文件，这样 zurg 结束时任务也随之结束。
- **在某个窗口里执行 `Get-PSDrive` 看不到盘符，并不代表挂载失效。** 该盘符只对*同一登录会话*中的进程可见，也就是你桌面上的应用，而不是你碰巧打开的每一个 PowerShell 窗口。如果某个窗口里没有 `Z:`，先确认该窗口所属的会话来源，再判断挂载是否已失效。

如果根本不需要资源管理器，比如在无显示器的服务器上，或者客户端只通过 HTTP 访问，那么这些都无关紧要：你想怎么运行 zurg 都行，直接把客户端指向 `http://localhost:9999/dav/` 或相应端点即可。会话规则只约束盘符本身。

### 提高较早任务的优先级 {#raise-the-priority-of-an-older-task}

`-Priority 4` 会让 zurg 和它的 rclone 以普通程序的优先级运行。没有它的话，Windows 会给任务低优先级，并优先回收它的内存，这时 PC 上明明还有空闲内存，播放却可能卡住。从旧版本页面创建的任务，或者由早于 nightly 2026.12.25 的 zurg 通过 `zurg setup` 创建的任务，都没有这个设置。更新 zurg 不会改变已有的任务。请在管理员身份运行的 PowerShell 中设置一次：

```powershell
Get-ScheduledTask zurg | ForEach-Object { $_.Settings.Priority = 4; Set-ScheduledTask -InputObject $_ }
```

下次 zurg 启动时生效，所以请在没有播放时重启 zurg。

## 从其他机器访问 zurg {#reaching-zurg-from-another-machine}

这台电脑上的程序通过 `localhost` 访问 zurg。Windows 防火墙会挡住网络上其他设备的访问，除非你放行。如果 Sonarr、Radarr、媒体服务器或其他电脑上的浏览器要访问 zurg，请以管理员身份在 PowerShell 中运行下面这条命令一次（如果你在 `config.yml` 里改过 `port:`，就用你改的那个端口号）：

```powershell
New-NetFirewallRule -DisplayName zurg -Protocol TCP -LocalPort 9999
```

然后另一台设备就用这台电脑的 IPv4 地址代替 `localhost`，这个地址可以通过 `ipconfig` 查看。

如果还是连不上，就找找有没有阻止 zurg 的规则。在 Windows 弹出允许 zurg.exe 的提示时点了 Cancel，就会生成一条阻止规则，而阻止规则的优先级高于上面那条放行规则。下面这条命令会以管理员身份删除 `$HOME\zurg` 里 `zurg.exe` 的这些规则（如果你的 zurg 放在别的位置，请修改路径）：

```powershell
Get-NetFirewallApplicationFilter -Program "$HOME\zurg\zurg.exe" | Get-NetFirewallRule | Where-Object Action -eq Block | Remove-NetFirewallRule
```

## 保持缓存小巧 {#keeping-the-cache-small}

挂载会保存它读取过的内容。对于播放到结尾的电影，就是整个文件，保存在 zurg 文件夹里的 `data\rclone-cache` 下（如果你用的是一键安装，则是 `$HOME\zurg\data\rclone-cache`）。播放结束后缓存会保留，默认最多增长到 20G，当磁盘剩余空间只剩 30G 时，就会停止缓存（需要 rclone 1.64 或更高版本）。

不要指望 72 小时的过期时间来清理它。Plex 的计划任务每晚都会读取缓存文件，这会重置文件的时间，所以缓存永远不会过期。真正起作用的是大小上限。

要修改这两个限制，请在 `config.yml` 中同时设置。`rclone_extra_args` 是一个列表，所以把新行添加到你已有的 `--links` 下面，而不要再写一个新的 `rclone_extra_args:`：

```yaml
rclone_extra_args:
  - "--links"
  - "--vfs-cache-max-size"
  - "50G"
  - "--vfs-cache-min-free-space"
  - "20G"
```

`--vfs-cache-min-free-space` 会让 rclone 在磁盘剩余空间降到所设的值时停止缓存。然后重启 zurg：

```powershell
.\zurg.exe service restart
```

重启之后，rclone 会把缓存削减到新的上限。如果想立即清空缓存，先停止 zurg：

```powershell
.\zurg.exe service stop
Remove-Item -Recurse -Force .\data\rclone-cache\vfs\*, .\data\rclone-cache\vfsMeta\* -ErrorAction SilentlyContinue
.\zurg.exe service start
```

要查看缓存实际占用多少空间，打开 `rclone-cache` 文件夹的属性，读取 **占用空间**。部分下载的文件是稀疏文件，所以 **大小** 显示的数字会远大于磁盘上实际占用的空间。

更多细节见 [挂载使用的磁盘空间](../reference/config.md#disk-the-mount-uses)。

## 库变化时运行脚本 {#running-a-script-when-the-library-changes}

`on_library_update` 在 Windows 上通过 PowerShell 运行。每个变更的路径都是 `$args` 中的一个元素，路径中的空格也不会影响。把它们原样传下去时，请使用 `@args`：

```yaml
on_library_update: '& C:\zurg\my_update.ps1 @args'
```

在 `my_update.ps1` 中，`$args[0]` 就是第一个路径。zurg 本身已经会刷新 Plex、Jellyfin 和 Emby，所以只有在需要处理其他内容时才需要这样做，例如运行 filebot。旧的示例 `plex_update.ps1 --% "$args"` 会把 `$args` 这段文本整体传过去，并且每个路径都会在空格处被拆开。请把它替换为上面那一行。

## 更新 zurg {#updating-zurg}

赞助者版本会自我替换:

```powershell
cd $HOME\zurg
.\zurg.exe update
.\zurg.exe service restart
```

`update` 会获取最新的 nightly 版本,在替换任何文件之前检查下载内容报告的版本是否符合预期,然后把正在运行的 `zurg.exe` 移到一边,这样 Windows 才会让新文件放进来。如果已安装的版本已经是最新的,它会告诉你并且不做任何改动。重启时会运行新版本。

对于太旧、不支持该命令的版本,安装程序会完成同样的工作:

```powershell
$env:ZURG_INSTALL_MODE = "update"; irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

## 出现问题时 {#when-something-is-wrong}

以 `zurg` 文件夹（`cd $HOME\zurg`）中运行 `.\zurg.exe doctor`。它会检查安装情况，并为每个部分输出一行 `PASS`、`WARN` 或 `FAIL`。下表的内容是在 Windows 11 Pro、PowerShell 5.1 以及 zurg `2026.11.14.1134-nightly` 版本上于 2026 年 11 月 14 日检查的。

| 你看到的内容 | 应该怎么做 |
|---|---|
| 运行安装命令后立即出现 `iex : The property 'OSArchitecture' cannot be found on this object.` | 这是安装程序的一个 bug，已于 2026 年 9 月 12 日修复。重新运行同一条命令。如果你在那之前保存过 `install.ps1` 的副本，请重新下载。 |
| 安装程序停止并显示 `zurg doctor found a failed check.` | 安装程序最后会运行 `zurg doctor`，而其中有一项检查失败了。上方那行 `FAIL` 会指出是哪一项；下面的表格涵盖了这些情况。修复后，在 `$HOME\zurg` 中再次运行 `.\zurg.exe doctor`。它最多会等待两分钟，让 zurg 启动并挂载 `Z:`。 |
| `FAIL mount`，并显示 `drive Z: is already in use on this computer so rclone cannot mount there. Pick a drive letter nothing else uses` | `Z:` 已被其他东西占用：可能是 USB 磁盘、网络驱动器，或者你在 zurg 替你完成设置之前自己配置过的 rclone。用 `.\zurg.exe setup --mount-path "Y:"` 给 zurg 指定一个空闲的盘符，然后运行 `.\zurg.exe service restart`。设置过程会保留你的账户和设置，只会更改挂载的驱动器。 |
| `WARN service user service is installed but not running`，随后 `FAIL HTTP` 并显示 `No connection could be made because the target machine actively refused it.` | zurg 没有在运行。它会在你登录 Windows 时启动。登录到桌面，然后运行 `.\zurg.exe service start`。 |
| 运行 `.\zurg.exe service start` 后出现 `Error: service zurg is not installed` | zurg 的计划任务缺失，通常是因为 zurg 是手动启动的。在 zurg 文件夹中运行 `.\zurg.exe setup`。它会保留你的 `config.yml`，添加计划任务并启动 zurg。 |
| 出现 `Error: config ./config.yml is not valid YAML: yaml: unmarshal errors:` 以及 `mapping key "enable_repair" already defined at line 38` | `config.yml` 中这个设置出现了两次。用 `notepad config.yml` 打开文件，删除错误信息中指出的两行之一，保存，然后运行 `.\zurg.exe service restart`。 |
| 你在资源管理器中打不开 `Z:`，或者它不存在 | 会话规则：见[上文](#keeping-it-running-the-session-rules)。挂载很可能是正常的；先在浏览器中访问 `http://localhost:9999/http/` 检查。如果 `doctor` 显示 `FAIL mount`，上面的行会说明原因。 |
| `dir Z:\` 显示 `Cannot find drive. A drive with the name 'Z' does not exist.` | 这个 PowerShell 看不到该驱动器。使用 **以管理员身份运行** 打开的窗口看不到 `Z:`，SSH 会话也一样：它们都运行在与你的桌面会话不同的环境中，而 `Z:` 存在于桌面会话里。请使用普通的 PowerShell 窗口，或者资源管理器。 |
| `symlinks not supported without the --links flag` | `rclone_extra_args` 中缺少 `--links`。这只是表面问题：驱动器启动时，WinFsp 会对挂载根目录做一次符号链接探测，rclone 回应这次探测时给出这条提示。挂载本身不受影响，不加这个参数也能正常工作；加上该参数即可消除这行提示。 |
| `Z:` 下有 `movies` 和 `shows` 但它们是空的，或者在 `__magic__` 或 `/http/` 下显示 `Library is still loading` | 第一次运行 Real-Debrid 时会遍历整个账户。请耐心等待。如果账户很大，可能需要将近一个小时。完成后，`curl.exe http://localhost:9999/ready` 会输出 `ready`。NZB 库从来不会显示这个提示，它一开始就是空的。 |
| `realdebrid will not take <name>: it refuses that name outright` | Real-Debrid 会屏蔽一些发布名称（如 `WEBRip` 等）。换一个名称不同的发布版本即可；这不是设置的问题。 |
| 添加时失败，显示 `could not read back id=…` 或速率限制相关文字 | 账户的 API 额度已经用完。第一次遍历库时可能会耗尽额度，同一个 token 上运行第二个 zurg 也可能导致这种情况。请等遍历完成。不要在多个实例之间共用同一个 token。 |
| 任务启动被拒绝，错误码 `0x800710E0` | 任务仍显示为“正在运行”，是因为某个启动器窗口没有退出。运行 `Stop-ScheduledTask zurg`，然后再启动。 |
| `data\rclone-cache` 持续增长 | 这是挂载的播放缓存，默认上限为 20G。参见[保持缓存较小](#keeping-the-cache-small)。 |

仍然无法解决？请到 [Discord](https://discord.com/invite/7u4YjMThXP) 的 **zurg-support** 论坛提问。[获取帮助](../../guides/remote-help.md)中说明了需要提供哪些信息。

## 通过 SSH 使用 PowerShell（适合远程管理的用户） {#powershell-over-ssh-for-the-remote-minded}

Windows PowerShell 处理一些 POSIX 写法时会出错，SSH 也会吃掉引号。`&&` 不是分隔符，`2>/dev/null` 不是重定向，行内 `-Command` 里的 `$_.Property` 也会被弄坏。稍微复杂一点的东西，就把它写进 `.ps1` 文件，复制过去，然后运行 `powershell -ExecutionPolicy Bypass -File C:\path\script.ps1`。本页面上的整套环境就是这样跑起来的。

## 另请参阅 {#see-also}

- [Linux](linux.md)、[Docker](docker.md) 和 [macOS](macos.md) —— 在其他平台上的相同安装方式
- [Sonarr 和 Radarr 用于种子](../guides/sonarr-radarr-torrents.md) —— 从头到尾讲解 qBittorrent 端点，包括客户端设置
- [Sonarr & Radarr](../guides/sonarr-radarr.md) —— SABnzbd 端点，同上
- [Usenet](../guides/usenet.md) —— 新闻服务器账户、保留期、修复，以及 `nzb` 后端的详细说明
- [`__magic__`](../guides/magic.md) —— 两个端点都会导入的目录
