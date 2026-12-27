# rex 与你自己的应用 {#rex-with-your-own-app}

[rex](https://rex.debridmediamanager.com/zh/) 是一个面向官方 Plex 应用的媒体服务器，本身不保存任何文件。官方 Plex 应用会把它当作普通的 Plex 服务器来识别。另一个程序（本页称之为 **你的应用**）负责告诉 rex 你的库里有哪些文件，并提供这些文件。按下播放时，rex 直接从你的应用串流文件，不会先下载。

本页从零开始，一步一步教你播放第一部电影。本页不假设你用的是哪个应用，只说明 rex 对应用的具体要求，方便你检查自己的应用是否符合，或者自己开发一个。每一步都会说明它是做什么的、为什么重要，以及在进入下一步之前你应该看到什么。

开始之前，有四点需要了解：

- **你的应用负责提供文件。** 默认情况下，rex 通过 HTTP 或 HTTPS 从你的应用获取视频，方式和浏览器下载文件一样。rex 不保存任何文件，也不需要为媒体文件准备磁盘或挂载点。
- **你的应用告诉 rex 它有什么。** 它通过 rex 的 feed API 把文件列表发给 rex，之后的每一次变化也都会发送。rex 从不自己列目录，也不扫描任何内容。
- **你的应用决定每个文件是什么。** 它需要说明文件是电影还是剧集，属于哪个作品（通过 IMDb 和 TMDB 编号），如果是剧集，还要给出季和集的编号。rex 从不根据文件名进行猜测。
- **Plex 负责提供描述信息。** rex 加入 Plex 账户之后，会根据这些编号，显示 Plex 自身元数据中对应的名称、海报、简介和剧集名称。对于 Plex 的任何刮削器都不认识的内容，由你的应用自己提供名称，详见 [编写 rex 插件](addons.md)。

rex 个人使用免费（PolyForm Noncommercial 许可），无需赞助等级，也无需账户即可下载。详见 [rex.debridmediamanager.com](https://rex.debridmediamanager.com/zh/)。如果你只有手机或电视盒子，可以参考 [rex 安卓版](android.md)，在上面运行 rex 及其插件。对于赞助用户，[zurg+rex](../zurg/guides/android.md)（手机上的 Plex 服务器）还能把你的 debrid 和 Usenet 库接入 rex。

## 开始之前 {#before-you-start}

| 你需要的 | 原因 |
|---|---|
| rex 的每日构建版 2026.10.25 或更新版本 | 第 1 步会下载最新版本 |
| 一台保持开机的机器：Linux（Ubuntu 22.04 或更新版本）、macOS 或 Windows（64 位） | rex 是一个服务器：你的 Plex 应用在你按下播放时会连接到它。命令因系统而异的步骤会为每个系统提供一个标签页。[Docker](#run-rex-in-docker) 在下文，适用于 Linux |
| 1 GB 内存 | 在有 4,062 部电影和 656 部剧集（34,678 集）的库中，rex 启动时占用不到 500 MB，浏览库时约占用 730 MB。转换视频需要更多内存，还需要更多 CPU 核心或显卡 |
| 一个能完成 [应用必须做到的事](#what-your-app-must-do) 中所列功能的应用 | 你的库就是从这里来的 |
| 你的应用从这台机器、你的家庭网络或 Tailscale 推送数据 | rex 只接受来自这些地方的数据推送（[保持端口私密](#keep-the-port-private)）。位于种子盒或云服务器上的应用无法向 rex 推送，除非该服务器在你的 tailnet 中；文件本身可以从 rex 能访问到的任何地方提供 |
| 文件存放在这台机器的磁盘上？需要一个通过 HTTP 提供并推送这些文件的服务 | rex 从不直接读取磁盘。[第 2 步](#step-2-see-it-work-by-hand) 会手动为一个文件演示这一过程；其他文件请继续使用 Plex 管理 |
| Usenet？需要一个能读取它的源，例如 zurg | rex 从不与 Usenet 提供商通信。zurg 是能做到这一点的源：参见 [rex 与 zurg](with-zurg.md) |
| 专为 rex 新建的 Plex 账户 | rex 会在[添加到 Plex 账户](#step-3-add-it-to-a-plex-account)后从 Plex 获取所有标题、海报、简介和分集名称。在此之前，标题会保留文件名，且没有海报 |

## 你的应用需要做什么 {#what-your-app-must-do}

把这份清单交给开发你应用的人。rex 自己的 API 参考文档见 [docs/feed-api.md](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md)。

| 你的应用必须 | 做法 | 如果不这样做 |
|---|---|---|
| 通过 HTTP 提供每个文件 | `GET <address>/<path>` 返回该文件。`Range` 请求能让拖动进度更快;会跟随重定向。允许使用 Basic 认证或 bearer 令牌 | 什么都播放不了:rex 会记录 502 |
| 向 rex 注册 | `PUT /rex/sources/<name>`(名称只能包含字母、数字、`-` 和 `_`),请求体为 `{"url": ...}`;如果有登录信息,则加上 `"user"` 和 `"password"` 或 `"bearer"`,但绝不能放在 url 里。每次启动时都要再注册一次 | rex 没有可读取的来源 |
| 发送它拥有的每一个文件 | `POST /rex/feed/<name>/items`,每次请求发送几百个文件 | rex 会一直是空的 |
| 发送每个文件的 ffprobe 输出 | ffprobe 的 `-show_format -show_streams` JSON,完整地放在 `media_info` 中 | 该文件会被**暂存**:已保存但不显示,因为 Plex 应用没有它就拒绝播放该文件 |
| 说明每个文件是什么 | `kind`(`movie`、`episode` 或 `extra`)和 `ids`:电影的或**剧集**的 `imdb` 或 `tmdb`(二者任选其一即可),绝不能用单集的。对于单集,`season` 和 `episode` 放在条目本身上(与 `kind` 同级,不要放在 `ids` 里),编号采用 TMDB 的方式;如果一个文件包含多集,则用 `episode_end` | 该文件无法匹配:电影会以文件名作为标题,剧集会以发布名作为剧名,并按文件顺序编号 |
| 让每个文件的 `id` 永远保持不变 | 即使文件被重命名也要如此 | 重命名后的文件会变成新的标题,并丢失观看历史 |
| 实时发送变更 | 新增或修改的文件使用相同的 `POST`,被删除的文件使用 `DELETE /rex/feed/<name>/items` | 媒体库会变得过时 |
| 不时发送完整的媒体库 | `PUT /rex/feed/<name>/snapshot`。快照中未列出的内容,rex 会将其删除 | 你的应用已丢失记录的文件会残留在 rex 中 |
| 接受对文件的 WebDAV `DELETE` 请求 | 当有人在 Plex 应用中删除某个标题时,rex 会先请求你的应用删除该文件 | 该标题会保留,Plex 应用会提示无法删除 |

## 第 1 步：安装 rex {#step-1-install-rex}

**做什么。** 把 rex 下载到 `~/rex`(Windows 上是 `$HOME\rex`),并将其作为服务启动,同时完成后续步骤需要的所有设置。之后的步骤不需要重启;只有下面可选章节中的部分操作需要重启。

**为什么重要。** rex 是你的 Plex 应用所连接的对象。首次启动时会创建 `rex.db`,其中保存你的媒体库、应用发送的所有内容以及观看历史。

在 Linux 上,你也可以运行 rex 的 Docker 镜像,参见[在 Docker 中运行 rex](#run-rex-in-docker)。

+++ Linux 和 macOS
```bash
mkdir -p ~/rex && cd ~/rex
TAG=$(curl -fsSL 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1' | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -1)
P=$(uname -s | tr A-Z a-z)-$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/')
curl -fL "https://github.com/debridmediamanager/rex/releases/download/$TAG/rex-$TAG-$P.tar.gz" | tar xz --strip-components=1
```
+++ Windows
在 PowerShell 中:

```powershell
New-Item -ItemType Directory -Force $HOME\rex | Out-Null; cd $HOME\rex
$tag = (Invoke-RestMethod 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1')[0].tag_name
curl.exe -fLO "https://github.com/debridmediamanager/rex/releases/download/$tag/rex-$tag-windows-amd64.zip"
tar -xf "rex-$tag-windows-amd64.zip" --strip-components=1; Remove-Item "rex-$tag-windows-amd64.zip"
```
+++

这会为你的机器下载 rex 的最新版本,通常是每夜构建版。

查找 rex 的局域网 IP,即它在你家庭网络上的地址。在 Linux 上,`hostname -I` 会输出多个地址:选择你家庭网络上的那个,不要选以 `172.17.`(Docker)或 `100.`(Tailscale)开头的。在 macOS 上,`ipconfig getifaddr en0` 会输出它(如果没有输出,就用 `en1`)。在 Windows 上,`ipconfig` 会在你的 Wi-Fi 或以太网适配器下以 **IPv4 Address** 列出它。**本页在所有地方都写作 `192.168.1.20`:请把你自己的地址填在它的位置。** Plex 应用、你的应用以及你自己的命令都通过该地址访问 rex。

**Plex Media Server 与 rex 运行在同一台机器上?** 在下面的启动命令末尾加上 `--port 32500`,并把命令或设置中所有 `32400` 的地方都换成 `32500`,包括 Windows 防火墙规则。Plex 已经占用了 32400 端口以及应用用来查找服务器的端口,rex 使用其他端口时会把这些端口留给 Plex。这样你的应用中会列出两个以机器名称命名的服务器:rex 是与你共享的那个,旁边会显示新账户的名称。等 rex 加入 Plex 账户([第 3 步](#step-3-add-it-to-a-plex-account))之后,你可以重命名它:以该账户登录 Plex,打开 rex 的 **Settings**,进入 **General**,修改 **Friendly name** 并保存,然后按下面的方法重启 rex。重启后 Plex 应用会显示新名称。

现在把它设置为服务:

+++ Linux
创建 `~/.config/systemd/user/rex.service`:

```bash
mkdir -p ~/.config/systemd/user
nano ~/.config/systemd/user/rex.service
```

```ini
[Unit]
Description=rex
After=network-online.target

[Service]
WorkingDirectory=%h/rex
EnvironmentFile=-%h/rex/rex.env
ExecStart=%h/rex/rex
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now rex
sudo loginctl enable-linger "$USER"
journalctl --user -u rex -f
```

rex 的**启动命令**就是 `ExecStart` 那一行,密钥写在 `~/rex/rex.env` 中,每行一个 `NAME=value`。修改后执行 `systemctl --user daemon-reload && systemctl --user restart rex` 重启 rex。`journalctl --user -u rex -f` 可查看它的日志。`loginctl enable-linger` 可以让 rex 在你注销后继续运行。
+++ macOS
`run.sh` 会在其所在文件夹中启动 rex,而 LaunchAgent 会在你登录时启动 `run.sh`:

```bash
cp ~/rex/examples/run.sh.example ~/rex/run.sh
mkdir -p ~/Library/LaunchAgents
cat > ~/Library/LaunchAgents/com.rex.plist <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.rex</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$HOME/rex/run.sh</string></array>
  <key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$HOME/rex/rex.log</string>
  <key>StandardErrorPath</key><string>$HOME/rex/rex.log</string>
</dict></plist>
PLIST
launchctl load ~/Library/LaunchAgents/com.rex.plist
tail -F ~/rex/rex.log
```

rex 的**启动命令**是 `~/rex/run.sh` 的最后一行,密钥写在 `~/rex/rex.env` 中,每行一个 `NAME=value`。修改后执行 `launchctl kickstart -k gui/$(id -u)/com.rex` 重启 rex。`tail -f ~/rex/rex.log` 可查看它的日志。

只要你登录了这台 Mac,rex 就会运行。如果希望 Mac 重启后自动运行,请开启自动登录(**System Settings**、**Users & Groups**)。如果开启了 macOS 防火墙,请在 macOS 询问时允许 rex,或在防火墙的 **Options** 中添加 `~/rex/rex`。
+++ Windows
以**管理员身份**打开 PowerShell,用 `cd $HOME\rex` 进入 rex 的文件夹。先创建 `run.cmd`,它会在 rex 所在文件夹中启动 rex,并把日志写入 `rex.log`。记事本会提示你创建该文件:

```powershell
notepad run.cmd
```

```bat
@echo off
cd /d "%~dp0"
rex.exe 2>> rex.log
```

保存文件。然后在 Windows 防火墙中允许你的网络访问 rex 的端口以及两个发现端口,并让 Windows 在开机时后台运行 rex,无论是否登录:

```powershell
New-NetFirewallRule -DisplayName rex -Protocol TCP -LocalPort 32400
New-NetFirewallRule -DisplayName "rex discovery" -Protocol UDP -LocalPort 32410,32414
$boot = New-ScheduledTaskTrigger -AtStartup; $boot.Delay = 'PT1M'
$watch = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -Priority 4 -ExecutionTimeLimit 0 -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType S4U
Register-ScheduledTask rex -Action (New-ScheduledTaskAction -Execute "$HOME\rex\run.cmd") -Trigger $boot, $watch -Principal $principal -Settings $settings
Start-ScheduledTask rex; Start-Sleep 3
Get-Content rex.log -Wait
```

rex 的**启动命令**是 `run.cmd` 中的 `rex.exe` 那一行,密钥写在它上方,每行一个 `set NAME=value`。修改后,在以管理员身份运行的 PowerShell 中执行 `Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex` 即可重启 rex。`Get-Content $HOME\rex\rex.log -Wait` 可查看它的日志。

如果你是在 PowerShell 中手动启动的 rex,那么它的日志只会出现在该窗口中,不会生成 `rex.log`,而且重启后也没有任务会自动启动它。rex 会把数据库和认领信息保存在它启动时所在的文件夹中,因此从其他文件夹启动的 rex 会被视为一个新的、未认领的服务器。请按 Ctrl+C 停止它,然后用相同的参数从 rex 的文件夹重新启动;更好的做法是设置上面的任务。

rex 无窗口运行,所以不会因误关窗口而停止:Windows 会在开机一分钟后启动它,无论是否有人登录;如果它意外停止,第二个触发器会在 5 分钟内再次启动它。如果你之前设置的是那个在登录时以窗口形式启动 rex 的旧任务,请先删除它。在以管理员身份运行的 PowerShell 中执行 `Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex`,然后再运行上面的代码块。

`-Priority 4` 会让 rex 以普通程序的优先级运行。如果没有它,Windows 会给任务较低的优先级,并优先回收它的内存,这时即使 PC 上还有可用内存,Plex 也可能卡顿。由旧版本本页创建的任务没有这个设置。请在以管理员身份运行的 PowerShell 中设置一次。第二行会重启 rex:

```powershell
$t = Get-ScheduledTask rex; $t.Settings.Priority = 4; Set-ScheduledTask -InputObject $t
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

在 PowerShell 中,本页提到 `curl` 的地方请输入 `curl.exe`:Windows PowerShell 自带的 `curl` 是另一个命令。
+++

**你应该看到什么。** 前几行日志中会有:

```
INFO    seeded rex.db: an empty library named yourhost, machine=...
INFO    no source yet: a source registers itself once pointed at this server (PUT /rex/sources/{name}, docs/feed-api.md)
INFO    claim state: unclaimed
INFO    rex on http://192.168.1.20:32400  machine=...  items=0  parts=proxy
```

rex 会以机器名称为自己命名,你的 Plex 应用会显示这个名称。`no source yet` 是正常的:目前还没有应用注册。请保持日志窗口打开。

## 第 2 步：手动验证它能工作 {#step-2-see-it-work-by-hand}

**作用。** 用一个临时文件服务器和两条 `curl` 命令，替你的应用扮演一次角色，只处理一部电影。

**为什么重要。** 它能在应用介入之前，先证明 rex 在这台机器上能正常工作。如果这一步成功，而你的应用不行，那问题就出在应用上。如果你的应用已经配置好了，可以跳过这一步。

你需要 `ffprobe`、一个小型网页服务器和一个视频文件。先用名称 `test` 把文件所在的文件夹注册到 rex 里，然后把文件发给 rex，并告诉它这是电影 Sintel（IMDb `tt1727587`，TMDB `45745`），同时附上 ffprobe 的输出。

+++ Linux and macOS
安装 `ffprobe` 和 `jq`（Linux 上运行 `sudo apt install -y ffmpeg jq`，macOS 上运行 `brew install ffmpeg jq`）。把文件放到一个小型网页服务器能够提供访问的位置：

```bash
mkdir -p ~/rex-test/movies/Sintel.2010
cp /path/to/any-video.mkv ~/rex-test/movies/Sintel.2010/Sintel.2010.mkv
cd ~/rex-test
python3 -m http.server 8099 --bind 127.0.0.1 &
```

用 rex 注册这个文件夹：

```bash
curl -s -X PUT http://192.168.1.20:32400/rex/sources/test \
  -H 'Content-Type: application/json' -d '{"url": "http://127.0.0.1:8099"}'
```

把文件发给 rex：

```bash
P=movies/Sintel.2010/Sintel.2010.mkv
jq -n --arg p "$P" \
  --argjson probe "$(ffprobe -v quiet -print_format json -show_format -show_streams "$P")" \
  '{items: [{id: $p, path: $p, kind: "movie", ids: {imdb: "tt1727587", tmdb: 45745}, media_info: $probe}]}' \
| curl -s -X POST http://192.168.1.20:32400/rex/feed/test/items \
    -H 'Content-Type: application/json' --data-binary @-
```
+++ Windows
用 `winget install Gyan.FFmpeg` 和 `winget install Python.Python.3.13` 安装 `ffprobe` 和 Python，然后打开一个新的 PowerShell 窗口。把文件放到一个小型网页服务器能够提供访问的位置：

```powershell
New-Item -ItemType Directory -Force $HOME\rex-test\movies\Sintel.2010 | Out-Null
Copy-Item C:\path\to\any-video.mkv $HOME\rex-test\movies\Sintel.2010\Sintel.2010.mkv
cd $HOME\rex-test
$server = Start-Process py '-m http.server 8099 --bind 127.0.0.1' -WindowStyle Hidden -PassThru
```

用 rex 注册这个文件夹：

```powershell
Invoke-RestMethod -Method Put http://192.168.1.20:32400/rex/sources/test -ContentType application/json -Body '{"url": "http://127.0.0.1:8099"}'
```

把文件发给 rex：

```powershell
$p = 'movies/Sintel.2010/Sintel.2010.mkv'
$probe = ffprobe -v quiet -print_format json -show_format -show_streams $p | Out-String | ConvertFrom-Json
$item = @{ id = $p; path = $p; kind = 'movie'; ids = @{ imdb = 'tt1727587'; tmdb = 45745 }; media_info = $probe }
Invoke-RestMethod -Method Post http://192.168.1.20:32400/rex/feed/test/items -ContentType application/json -Body (ConvertTo-Json @{ items = @($item) } -Depth 20)
```

PowerShell 会把 rex 的回复显示为列表，而不是 JSON。
+++

**你应该看到什么。** 回复是 `{"created":1,"updated":0,"held":0,"unchanged":0}`，rex 的日志会打印：

```
INFO    FEED identified "Sintel.2010" -> movie tmdb:45745 (placed)
INFO    FEED test upsert: 1 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

Sintel 现在出现在 **Movies** 里，并从这个小型网页服务器播放。在 [第 3 步](#step-3-add-it-to-a-plex-account) 之前，没有任何 Plex 应用能打开 rex，所以这一步只检查数据源本身。

**清理。** 继续之前请先清理：删除测试数据源会同时删除它发送过的所有内容。第一次请求会返回一个 `confirm` 路径；在五分钟内向该路径发送 `DELETE` 请求。

+++ Linux and macOS
```bash
curl -s -X DELETE http://192.168.1.20:32400/rex/sources/test
curl -s -X DELETE "http://192.168.1.20:32400/rex/sources/test/confirm/<code from the answer>"
kill %1
```
+++ Windows
```powershell
Invoke-RestMethod -Method Delete http://192.168.1.20:32400/rex/sources/test
Invoke-RestMethod -Method Delete "http://192.168.1.20:32400/rex/sources/test/confirm/<code from the answer>"
Stop-Process -InputObject $server
```
+++

**如果没有成功。**

- `"held":1`：缺少 `media_info`，或者它里面没有任何流。请检查 `ffprobe` 是否为该文件输出了 JSON。
- 回复中出现 `rejected`：文件的扩展名不是视频格式、是样片、缺少 `id` 或 `path`、路径格式不正确，或者另一个 `id` 已经占用了该路径。回复和 rex 的日志会分别说明原因。
- `404 no such source`：说明之前没有先执行 `PUT /rex/sources/test`。

## 第 3 步：添加到 Plex 账号 {#step-3-add-it-to-a-plex-account}

**具体作用。** 把 rex 注册到一个 Plex 账号上，就像注册一台真正的 Plex Media Server 一样，并把它共享给你自己的账号。

**为什么重要。** rex 从 Plex 自身的元数据中获取每个影片的名称、海报、简介和剧集名称，而且只有在 rex 绑定到某个账号之后，它才能向 Plex 请求这些信息。你的应用在绑定之前发送的内容，会在绑定完成后立即被命名，而 Fix Match 在此之前没有任何可选项。绑定还会去掉"unclaimed"提示，并且是[在家庭网络之外使用 rex](#use-it-outside-your-home-optional)所必需的。

**为此请使用一个新的 Plex 账号，不要用你自己的。** rex 不是 Plex 官方出品的，Plex 可能会对注册了它的账号采取措施。请让你的真实账号（包括观看历史、好友和任何 Plex Pass）远离这件事：在 [plex.tv](https://www.plex.tv) 上新建一个免费账号，使用一个你没在其他地方用过的邮箱地址，在这个账号上注册 rex，然后把 rex 共享给你自己的账号。这样你就能以自己的身份登录观看，就像观看朋友的服务器一样。在完成这一步之前，rex 不会播放任何内容。

### 在新账号上注册 rex {#register-rex-on-the-fresh-account}

1. 用**全新的账号**登录 [plex.tv](https://www.plex.tv)，打开 [plex.tv/claim](https://www.plex.tv/claim) 并复制验证码。验证码大约五分钟后过期。
2. 在 rex 所在的机器上（Windows 上使用 `curl.exe`）：

   ```bash
   curl -X POST "http://192.168.1.20:32400/myplex/claim?token=claim-xxxxxxxxxxxx"
   curl -s http://192.168.1.20:32400/identity
   ```

**正常情况下你会看到的结果。** 第二条命令会显示 `claimed="1"`，并且 rex 的文件夹里会出现 `claim_state.json`。请备份这个文件：没有它，rex 就得重新绑定，而只要该文件还在，rex 就会拒绝再次绑定。之后影片会带着名称和海报显示出来，无需重启。

**如果不是这样。**

- 第一条命令返回 `409` 和 `rex: already claimed`：rex 已经绑定了某个 Plex 账号。
- 它返回 `500 Internal Server Error`，并且 rex 记录了 `claim exchange failed`：验证码已过期或已被使用。请到 [plex.tv/claim](https://www.plex.tv/claim) 重新获取一个。

### 与你自己的账号共享 {#share-it-with-your-own-account}

1. 仍然登录着新账户，打开 [app.plex.tv](https://app.plex.tv)，然后点击 **Settings**（扳手图标）、**Manage Library Access**，再点击 **Grant Library Access**。
2. 输入你自己账户的用户名或邮箱，选择 rex 服务器以及两个媒体库 **Movies** 和 **TV Shows**，然后发送邀请。
3. 退出登录，以**你自己的身份**登录，然后接受邀请。邀请会通过邮件发送，也会出现在 app.plex.tv 中。

![app.plex.tv 设置中的 Manage Library Access，以及 Grant Library Access 按钮](../assets/rex/20-plex-manage-library-access.webp)

![Grant Library Access 对话框，rex 服务器的 Movies 和 TV Shows 已勾选](../assets/rex/21-plex-grant-library-access.webp)

**你应该看到的效果。** 以你自己的身份登录后，Plex 应用会在你自己的服务器旁边列出 rex 服务器，并显示两个媒体库。你在 rex 上的观看记录属于你自己，会与新账户的记录分开保存。如果家里还有其他人需要访问，也用同样的方法共享即可。

## 第 4 步：连接你的应用 {#step-4-connect-your-app}

**作用。** 让你的应用指向 rex。你的应用会先注册，然后发送整个库，之后每次变化都会实时发送。

**为什么重要。** 这是两者之间唯一的连接。rex 没有针对你的应用的设置：是你的应用去找 rex，而不是反过来。

把 rex 的地址 `http://192.168.1.20:32400` 填入你的应用。具体怎么填，取决于你的应用。

**你应该看到什么。** rex 的日志会在你的应用注册时使用的名称下打印：

```
INFO    SOURCES myapp registered at http://192.168.1.20:8080
INFO    SOURCES PUT /rex/sources/myapp -> 200
INFO    FEED myapp upsert: 0 created, 0 updated, 200 held, 0 unchanged, 0 rejected
INFO    FEED identified "Some.Movie.2019.1080p" -> movie tmdb:12345 (placed)
INFO    FEED myapp upsert: 180 created, 0 updated, 20 held, 0 unchanged, 0 rejected
```

rex 会从 `registered at` 那一行的地址读取每个文件，所以你的应用必须能在该地址被访问；只有地址变化时，rex 才会再次记录这一行。`held` 文件正在等待 ffprobe 输出，你的应用一发送结果，它们就会出现。随时都可以检查 rex 已从你的应用收到了哪些内容（在 Windows 上使用 `curl.exe`，不要加 `| head -c 600`）：

```bash
curl -s http://192.168.1.20:32400/rex/sources                # the apps that registered, and their addresses
curl -s http://192.168.1.20:32400/rex/feed/myapp/items | head -c 600   # what is shown
curl -s http://192.168.1.20:32400/rex/feed/myapp/held  | head -c 600   # what waits for ffprobe output
```

**如果没有。**

- rex 日志里完全没有内容：你的应用没有连到 rex。检查你填写的地址，以及两台机器之间 rex 的端口是否开放。
- 文件到了，但没有 `identified` 行：你的应用没有发送 `kind` 和 `ids`（held 文件和内容未变的重复发送也不会打印这些）。在此之前，这些标题都不会被匹配；你仍然可以用那个新账户登录的 Plex 应用，通过 **Fix Match** 手动修正。与 rex 共享的你自己的账户会被拒绝。
- 标题出现了，但无法播放：rex 无法访问你的应用在 `registered at` 中的地址。[出问题时怎么办](#when-something-is-wrong)表格中的 `upstream failed` 一行会帮你检查这一点。

## 第 5 步：观看内容 {#step-5-watch-something}

**作用。** 在 Plex 应用中打开 rex，与打开任何 Plex 服务器的方式相同。

**为什么重要。** 这是整个设置的重点，也证明了最后一环：你观看时 rex 能从你的应用中读取文件。

在**同一家庭网络**中的手机、电视或电脑上打开 Plex 应用。rex 会以该机器的名称出现，并带有 **Movies** 和 **TV Shows**。选择一部电影并按下播放。

![Plex 应用的侧边栏显示 rex 服务器的 Movies 和 TV Shows，旁边是电影网格](../assets/rex/10-plex-server-libraries.webp)

在家中无需其他设置：Plex 应用会通过 Plex 自带的本地发现功能找到 rex，并通过你的网络连接。这要求设备与 rex 位于同一网络（不能是访客 Wi-Fi 或单独的 VLAN）。发现功能使用 UDP 端口 32410 和 32414，因此运行 rex 的机器上的防火墙必须允许这些端口（在 Windows 上，第 1 步中的防火墙规则已经完成这一点）。rex 使用端口 32400 时会应答发现请求。如果因为 Plex 与 rex 运行在同一台机器上而将 rex 改到了 32500，发现功能则交由该 Plex 处理，应用会通过与 rex 共享的 Plex 账户找到它（[与你自己的账户共享](#share-it-with-your-own-account)）。在家中，网页浏览器中的 app.plex.tv 也可以使用，通过 [rex-direct](#rex-direct) 在 rex 被认领后分配的 HTTPS 地址访问（需要 rex nightly 2026.11.02 或更新版本）。首次使用时，Chrome 会询问 app.plex.tv 是否可以访问本地网络上的设备：请允许。`http://192.168.1.20:32400/web` 并不是 Plex Web：rex 没有自己的网页应用，该页面只显示 rex 是否已被认领以及在哪里观看。

**你应该看到的。** 与任何 Plex 服务器一样显示海报、标题和年份。几秒钟内开始播放。

你可能会遇到以下两种情况：

- **"yourhost server is unclaimed and not secure"。** Plex 应用对任何未绑定 Plex 账户的服务器都会显示这条信息，在绑定之前 rex 无法播放任何内容。请完成[第 3 步](#step-3-add-it-to-a-plex-account)。
- **"This server is not powerful enough to convert video"。** 如果每个设备上的每个标题都失败，请在按下播放后立即查看 rex 的日志：如果其中出现 `upstream failed` 或 `502`，说明 rex 无法连接到你的应用，FFmpeg 也无法解决这个问题。[故障排查](#when-something-is-wrong)表中的 `upstream failed` 一行说明了应如何处理。如果只有部分文件失败，通常只在网页浏览器中出现，说明设备无法直接播放这些文件，常见原因是 AC3 或 DTS 音轨。电视和手机上的 Plex 应用大多可以直接播放文件。若要在所有设备上播放所有内容，请设置[视频转码](#converting-video-optional)。

**删除会在你的应用中执行。** 使用新账户登录后，在 Plex 应用中对某个标题点击 **Delete**，rex 会要求你的应用删除该文件，见[你的应用必须做什么](#what-your-app-must-do)。与 rex 共享的其他账户无法删除。若要关闭删除功能：在 app.plex.tv 中以新账户登录，打开 **Settings**，进入 rex 服务器的 **Library**，点击 **Show Advanced**，取消勾选 **Allow media deletion** 并保存。

![rex 服务器的 Library 设置，展开了 Show Advanced，Allow media deletion 被框选](../assets/rex/32-plex-allow-media-deletion.webp)

你的应用移除的文件会像在 Plex 中一样进入资料库的回收站：文件保留但不可用，并保留观看记录，如果你的应用再次发送该文件，它会恢复原样。在资料库上点击 **Empty Trash** 可永久删除，而 **Empty trash automatically after every scan**（在 Settings、Library 中，默认关闭）会自动执行此操作。

每个文件会根据你的应用发送的 `kind` 归入 **Movies** 或 **TV Shows**。没有 `kind` 的文件则根据其第一级文件夹决定：`shows` 归入 TV Shows，其他归入 Movies。

若要为某个文件夹单独建立资料库，你的应用可以在注册时在 `directories` 中指定文件路径的第一级文件夹以及资料库的名称：`{"url": ..., "directories": [{"name": "anime", "shows": "Anime", "movies": "Anime Movies"}]}`，只填写其中一个名称也可以。rex 会在应用注册时创建这些资料库，并将该文件夹中已有的内容原样移入，包括观看记录、Fix Match 和编辑内容。格式错误的条目会被跳过，并在返回结果的 `ignored` 中列出原因。你可以在 Plex 应用中随意重命名这些资料库。如果删除某个资料库，它会保持删除状态，其文件会回到 Movies 或 TV Shows，直到你用 **Add Library** 重新添加，其文件夹列表会显示你的应用的文件夹。[来源声明的资料库](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md#libraries-a-source-declares)中有详细规则。

**备份** rex 文件夹中的 `rex.db`（它包含你的资料库、观看记录以及你应用的登录信息，请妥善保管）、`claim_state.json`，以及在 rex-direct 为 rex 分配名称后生成的 `rex-direct.json`（其证书密钥）：

+++ Linux 和 macOS
```bash
sudo apt install -y sqlite3    # once, on Linux; macOS has it
mkdir -p ~/rex-backup
sqlite3 ~/rex/rex.db ".backup $HOME/rex-backup/rex.db"
cp ~/rex/*.json ~/rex-backup/
```
+++ Windows
Windows 上没有 `sqlite3`，因此请以管理员身份打开 PowerShell，先暂时停止 rex，并禁用其计划任务以免复制过程中 rex 重新启动，然后复制 `rex.db` 以及同目录下以相同前缀开头的两个文件：

```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
New-Item -ItemType Directory -Force $HOME\rex-backup | Out-Null
Copy-Item $HOME\rex\rex.db*, $HOME\rex\*.json $HOME\rex-backup
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++

在 Docker 中，这些文件位于 `~/rex/config`，且仅 root 可读。请在容器内备份：`docker exec rex sqlite3 /config/rex.db ".backup /config/rex.db.bak"`，然后执行 `mkdir -p ~/rex-backup && sudo cp ~/rex/config/rex.db.bak ~/rex/config/*.json ~/rex-backup/`。

[恢复备份](#restore-a-backup)会将它们放回原处。

至此你已完成设置。以下各节均为可选内容。

## 在家庭网络之外使用（可选） {#use-it-outside-your-home-optional}

**作用。** 为 rex 提供一个 HTTPS 地址，让外出时的 Plex 应用可以连接，并将该地址告知 plex.tv。

**为何重要。** 外出时，app.plex.tv 只能连接 HTTPS 地址，其他 Plex 应用也优先使用 HTTPS。真正的 Plex 服务器可以回退到 Plex 的中继，但 rex 不能，因此需要你自行选择它的访问方式。rex 必须先[绑定](#step-3-add-it-to-a-plex-account)到 Plex 账户。如果代理面向互联网，必须屏蔽 `/rex/`，参见[保持端口私有](#keep-the-port-private)。

**Plex Pass。** 外出时，Plex Web 无需任何一方账户拥有 Plex Pass 或 Remote Watch Pass 即可播放。其他 Plex 应用的外出播放尚未经过测试。

在默认的代理模式下，家庭宽带的**上传**速度会限制外出时的播放速度。粗略估计，20 Mbit/s 的上传带宽可以支撑一路 1080p WEB-DL，但无法支撑 remux 版本。

| 你的情况 | 推荐方式 | 原因 |
|---|---|---|
| 路由器有公网 IP，并且可以做端口转发 | **[rex-direct](#rex-direct)**（最简单） | 默认开启：只需一条端口转发。DMM 会为 rex 分配一个域名和证书，并让域名始终指向你家的公网 IP |
| 你可以在观看设备上安装 Tailscale | **[Tailscale serve](#tailscale-serve)**（最佳） | 路由器上无需开放任何端口，任何网络环境下都能用。证书会自动续期，tailnet 之外的人无法访问 rex |
| 设备上没有 Tailscale（比如朋友家的电视、酒店），而路由器有公网 IP | **[Caddy](#caddy)**，使用你自己的域名，或免费的 `sslip.io` 域名 | 直连，中间没有任何第三方，证书免费且自动续期。需要转发 443 端口 |
| 宽带没有公网 IPv4（CGNAT 或 DS-Lite，有线电视、移动网络和部分光纤运营商较常见），但有 IPv6 | **[通过 IPv6 使用 rex-direct](#rex-direct-over-ipv6)** | 无需端口转发，也无需租用服务器：只需在 IPv6 上放行 32400 端口。观看设备也需要 IPv6，大多数移动网络都支持 |
| 宽带完全没有公网 IP，或者你观看的网络没有 IPv6，并且设备上没有 Tailscale | **[小型 VPS](#a-small-vps)** | rex 没有中继，也不会提供中继。你租用的 VPS 拥有公网 IP，隧道把所有流量转发到 rex，带宽为 VPS 的全部带宽 |

不推荐：

- **Cloudflare Tunnel。** 在一次代理测试中，隧道丢弃了第一个 `Range` 请求头，导致 rex 发送了整个文件。启用[直接下载](direct-download.md)后，播放器可以跟随提供商链接绕过隧道播放视频。转码以及没有重定向的文件仍会经过 rex 和隧道。在 `redirect-only` 模式下，这些播放会失败。在所有模式下，播放器获取海报和媒体库详情时仍会经过隧道访问 rex。
- **Tailscale Funnel、ngrok 及其他托管隧道。** 它们会限制带宽或每月流量，一部电影很快就会用完。Tailscale Funnel 还会公开 rex 的全部内容，包括 feed API，这意味着互联网上的任何人都可以向你的媒体库添加或删除内容。
- **在没有 rex-direct 或自有证书的情况下转发 32400 端口。** Plex 应用只会拿到明文 HTTP 地址，而 app.plex.tv 会拒绝连接。

### rex-direct

rex-direct 是 DMM 对 plex.direct 的替代方案,默认已开启。在你的路由器上,把 32400(TCP)端口转发到运行 rex 的机器即可。无需做其他设置,也不需要重启。

这个端口的转发只开这一个。路由器放行的其他端口，尤其是 Windows 远程桌面（RDP，端口 3389），同样会暴露在整个互联网上。想远程访问的话，请改用 Tailscale 或其他 VPN。

一旦认领成功,DMM 会为 rex 分配两个域名:`<hash>.rex-direct.debridmediamanager.com`(指向你家的公网 IP)和 `lan.<hash>.rex-direct.debridmediamanager.com`(指向 rex 的局域网 IP),并为这两个域名签发证书。第一张证书需要等几分钟;rex 的日志会显示正在签发,然后在 `rex-direct:` 行中列出每个域名。家庭公网 IP 变化和证书续期都会自动处理。同一个 Plex 账号最多可以持有十个 rex-direct 域名。在家里时,包括 app.plex.tv 在内的 Plex 应用都可以使用 `lan.` 域名,它直接通过你的网络访问 rex,因此端口转发只用于外出时。在 app.plex.tv 中,Chrome 询问时请允许访问本地网络上的设备,否则它会退回到公网域名,而公网域名需要端口转发。[你应该看到什么](#what-you-should-see) 一节说明了如何检查这两个域名。

如果你的路由器把另一个外部端口转发给 rex，请按照[第 1 步](#step-1-install-rex)中对应你系统的说明添加键 `REX_DIRECT_PORT=<that port>`，然后重启 rex。端口转发并不会开放 feed API：参见[保持端口私密](#keep-the-port-private)。

### 通过 IPv6 使用 rex-direct {#rex-direct-over-ipv6}

对于没有公网 IPv4（CGNAT 或 DS-Lite），但有 IPv6 的网络连接。DMM 通过 IPv6 地址连上 rex 并确认是同一台服务器后，会把 rex 的 rex-direct 域名也指向这个地址。你需要 rex nightly 2026.11.08 或更新版本，并且在 Docker 中使用主机网络模式（host networking）。

IPv6 没有端口转发，也没有端口映射：rex 在内外必须使用同一个端口，所以不要设置 `REX_DIRECT_PORT`。在路由器的防火墙中，允许通过 IPv6 访问 rex 所在机器的 32400 端口的入站 TCP 连接。rex 会在启动（或被认领）一分钟后公布它的 IPv6 地址，之后每 6 小时公布一次，所以请在启动 rex 之前添加这条规则，或者添加后重启 rex。大约一分钟后，它的日志会同时显示两个地址：

```
rex-direct: https://<hash>.rex-direct.debridmediamanager.com:32400 -> <IPv4> and <IPv6>
```

如果几分钟内都没有出现包含 `and <IPv6>` 的日志行，说明 DMM 无法通过 IPv6 连到 rex。请检查防火墙规则，并确认 Docker 中的 rex 使用的是主机网络模式。在 Windows 上，rex 公布的是 Windows 的临时 IPv6 地址，而 Windows 大约每天会替换一次。请在管理员 PowerShell 中运行 `netsh interface ipv6 set privacy state=disabled` 关闭临时地址，然后重启 rex，让它改用固定地址。该日志行中的 `<IPv4>` 是运营商的共享地址，无法连到 rex，所以你要观看内容的设备也需要支持 IPv6。大多数移动网络都支持 IPv6；如果是只有 IPv4 的酒店或办公室网络，就无法通过这种方式连接 rex。

### Tailscale serve

在 rex 所在的机器和你用来观看的设备上安装 [Tailscale](https://tailscale.com/download)，并登录同一个账号。然后在 rex 所在的机器上执行：

```bash
sudo tailscale serve --bg 32400
```

在 Windows 上，以管理员身份在 PowerShell 中运行，不要加 `sudo`。在 macOS 上，使用 Tailscale 应用的[命令行工具](https://tailscale.com/kb/1080/cli)，同样不要加 `sudo`。

命令会输出一个地址，例如 `https://myhost.tailnet.ts.net`。把它交给 rex，方法是：在 [第 1 步](#step-1-install-rex) 中 rex 的启动命令末尾加上 `--announce-url https://myhost.tailnet.ts.net:443`（注意地址后面要加 `:443`），然后重启 rex。

你 tailnet 里的所有人都可以访问 rex 的 feed API，包括你共享这台机器的人。只和你信任的人共享这台机器。

### Caddy

你需要在路由器上把 443 端口转发到运行 rex 的机器，并为你家的 IP 地址准备一个域名：

- **自己的域名：** 添加一条 `A` 记录，比如 `rex.example.com`，指向你家的 IP。
- **没有域名：** 用你公网 IP 的数字组成 `1-2-3-4.sslip.io`（`curl -s ifconfig.me` 可以显示你的公网 IP）。如果你的 IP 变了，就更新这个域名。

安装 [Caddy](https://caddyserver.com/docs/install)，并把下面这个 Caddyfile 放进去（Linux 软件包使用 `/etc/caddy/Caddyfile`；macOS 和 Windows 上，请在一个单独的文件夹里新建名为 `Caddyfile` 的文件，然后在该文件夹中运行 `caddy run`，它会读取这个文件）：

```
rex.example.com {
	respond /rex/* 403
	reverse_proxy 192.168.1.20:32400
}
```

`respond /rex/* 403` 会让 feed API 不对外网开放，你的应用仍然可以直接访问 rex。然后重新加载 Caddy（Linux 软件包执行 `sudo systemctl reload caddy`）。在 macOS 和 Windows 上，请改为在其文件夹中启动 `caddy run`，并像[步骤 1](#step-1-install-rex) 保持 rex 运行那样让它保持运行；在 Windows 上，还要像步骤 1 为 32400 端口做的那样，在防火墙中放行 TCP 443 端口。最后，在 rex 的启动命令末尾加上 `--announce-url https://rex.example.com:443`，然后重启 rex。

### 小型 VPS {#a-small-vps}

对于完全没有公网 IP 的情况，或者在没有 IPv6 的网络里观看：这时 VPS 要承载所有经过 rex 的流量，替代 [通过 IPv6 使用 rex-direct](#rex-direct-over-ipv6)。rex 没有中继功能，也不会增加中继功能，所以你租用的服务器要替代你的路由器：它拥有公网 IP，由 rex 所在机器通过隧道把全部流量转发给 rex。任何带公网 IPv4 的 VPS 都可以用，每月几欧元即可。**请选择月流量足够覆盖你在外观看用量的套餐：** 每个字节都要经过它，流量上限小的套餐会很快用完。

你需要 VPS 的 IP（下文以 `1.2.3.4` 表示）、该机器上开放的 443、80 和 7000 端口，以及一个用于隧道的长随机字符串（`openssl rand -hex 32`）。

**在 VPS 上**，安装 [frp](https://github.com/fatedier/frp/releases)（`frps` 程序）和 [Caddy](https://caddyserver.com/docs/install)。创建 `frps.toml`：

```toml
bindPort = 7000
auth.token = "your-long-random-string"
proxyBindAddr = "127.0.0.1"
```

`proxyBindAddr` 会把隧道的一端绑定在 VPS 的回环地址上，因此互联网只能通过 Caddy 访问 rex。创建 `/etc/caddy/Caddyfile`，把 VPS 的 IP 对应到 `1-2-3-4.sslip.io`（这是一个免费域名，始终指向该 IP），或者使用你自己指向该 IP 的域名：

```
1-2-3-4.sslip.io {
	respond /rex/* 403
	reverse_proxy 127.0.0.1:32400
}
```

`respond /rex/* 403` 可以让 feed API 不暴露在互联网上。把 `frps -c frps.toml` 设置为服务并启动，然后运行 `sudo systemctl reload caddy`。

**在 rex 所在机器上**，同样安装 frp（`frpc` 程序），并创建 `frpc.toml`：

```toml
serverAddr = "1.2.3.4"
serverPort = 7000
auth.token = "your-long-random-string"

[[proxies]]
name = "rex"
type = "tcp"
localIP = "192.168.1.20"
localPort = 32400
remotePort = 32400
```

把它设置为服务运行：在 Linux 上，例如创建 `~/.config/systemd/user/frpc.service`，其中 `ExecStart=%h/frp/frpc -c %h/frp/frpc.toml`，并设置 `Restart=always`；在 macOS 和 Windows 上，则按照[第 1 步](#step-1-install-rex)启动 rex 的方式，运行 `frpc -c frpc.toml`。然后，在 rex 的启动命令末尾加上 `--announce-url https://1-2-3-4.sslip.io:443`，添加配置项 `REX_DIRECT_URL=off`（在 CGNAT 后面，rex-direct 域名的 IPv4 无法连到 rex，所以 plex.tv 不应该列出它），然后重启 rex。这样，家里的 app.plex.tv 也会经过 VPS；家里其他 Plex 应用仍然直接连接 rex。

### 你应该看到什么 {#what-you-should-see}

```bash
curl -s https://lan.<hash>.rex-direct.debridmediamanager.com:32400/identity
```

会返回一个简短的 XML 页面，里面有 rex 的 `machineIdentifier`，这是在家里电脑上的情况。如果地址或证书不对，`curl` 什么也不显示。请使用你自己的地址：rex 启动时会在日志里打印，例如 `rex-direct: https://lan.<hash>.rex-direct.debridmediamanager.com:32400 -> 192.168.1.20 (LAN)`（如果设置了 `REX_DIRECT_URL=off`，就不会有这一行）。在手机上关掉 Wi-Fi，然后用浏览器打开你的外网地址，并在末尾加上 `/identity`。如果用的是 rex-direct，外网地址就是 rex 日志里另一行 `rex-direct:` 输出的地址。如果用的是 Tailscale serve，地址是 `https://myhost.tailnet.ts.net`，但手机需要开启 Tailscale 才能打开。正常情况下会显示一个简短的 XML 页面，并且没有证书警告。

如果手机打不开，可能的原因有：端口没有转发（或者[通过 IPv6](#rex-direct-over-ipv6) 没有放行）；你的网络位于没有 IPv6 的 CGNAT 后面；rex 只能通过 IPv6 访问，而手机的网络没有 IPv6；或者 rex-direct 的证书还在签发中（这时 rex 的日志会有相应提示）。

rex 的日志会列出它对外宣告的地址：

```
INFO    heartbeat every 600s for machine ... -> https://myhost.tailnet.ts.net:443,http://192.168.1.20:32400
```

rex 每次启动都会打印这些。如果之后出现 `heartbeat failed` 或 `announced but NOT visible`，说明有问题。否则服务器会把这些地址列在 plex.tv 上，离家在外的 Plex 应用会选择它能访问的那一个。如果 rex 日志显示 `waiting for a claim`，请先完成[第 3 步](#step-3-add-it-to-a-plex-account)。

## 从另一台 Plex 服务器导入观看记录（可选） {#your-watch-history-from-another-plex-server-optional}

看过别的 Plex 服务器吗？你的媒体库进入 rex 后，[导入观看记录](import-watched.md)可以把你在那边看过的内容、看到的位置和星级评分都复制过来，每个人的记录分别导入。

## 视频转码（可选） {#converting-video-optional}

**功能说明。** 让 rex 像 Plex 一样转换设备无法播放的内容。

**为什么重要。** 没有它的话,设备无法直接播放某个文件时会出现 "This server is not powerful enough to convert video"。网页浏览器最常遇到这个问题,例如 AC3 或 DTS 音轨。如果每个影片在每台设备上都失败,那原因是另外一个,请看[第 5 步](#step-5-watch-something)。

请安装 **jellyfin-ffmpeg** 8,而不是系统自带的 `ffmpeg`。它是 rex 测试时使用的版本,也是唯一能转换所有 Dolby Vision 文件、在显卡上做 HDR 色调映射并在那里绘制字幕的版本。其他 FFmpeg 可以转换普通视频,rex 的日志会说明它缺少什么(Ubuntu 22.04 自带的版本也会出现几秒的跳转偏差)。rex 会自动找到它。

+++ Linux
该软件包会安装到 `/usr/lib/jellyfin-ffmpeg`,与其他 FFmpeg 并存。第一行命令会为你的系统选择对应的版本:提供 Ubuntu 22.04、24.04 和 26.04,以及 Debian 12 和 13 的版本,支持 amd64 或 arm64。其他系统上 `curl` 会报错并停止。

```bash
DEB=jellyfin-ffmpeg8_8.1.3-1-$(. /etc/os-release; echo "$VERSION_CODENAME")_$(dpkg --print-architecture).deb
curl -fLO "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/$DEB"
sudo apt install -y "./$DEB" && rm "$DEB"
systemctl --user restart rex
```

在其他 Linux 上,把 jellyfin-ffmpeg 的便携版解压到 `~/rex/ffmpeg`(rex 会在这里查找),然后重启 rex。它使用你系统自带的显卡驱动,所以在较旧的系统上只能用处理器转换。只要有软件包,就优先使用软件包。

```bash
B=$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
```

如果你使用的是 Intel 或 AMD 显卡,还要运行 `sudo usermod -aG render "$USER"`,然后重启,让服务获得该用户组;在 LXC 中,需要把 GPU 直通进去。显卡能让转换变快;没有显卡时 rex 会使用处理器。如果没有 Intel 或 AMD 显卡,rex 还会尝试 NVIDIA 显卡的编码器。在 Intel 平台上,运行 `sudo apt install intel-opencl-icd` 后,显卡也能转换 HDR 和 Dolby Vision。在小型 Intel 设备上,4K 转换速度大约接近实时。没有它的话,这些内容会由处理器转换,而低功耗 Intel 处理器无法实时完成 4K 转换。
+++ macOS
便携版需要放到 `~/rex/ffmpeg`,rex 会在这里查找:

```bash
B=$( [ "$(uname -m)" = arm64 ] && echo macarm64 || echo mac64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
launchctl kickstart -k gui/$(id -u)/com.rex
```

在 Mac 上,rex 始终使用处理器转换,因为它无法使用 Mac 的显卡。
+++ Windows
便携版需要放到 rex 文件夹中的 `ffmpeg` 文件夹里,rex 会在这里查找:

```powershell
cd $HOME\rex
curl.exe -fLO https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Expand-Archive jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip ffmpeg
Remove-Item jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

在 Windows 上,如果有 NVIDIA 显卡,rex 会使用其编码器转换;否则使用处理器转换。
+++

**你应该看到什么。** rex 的日志中会有一行 `transcoder:`,说明找到的 FFmpeg 和硬件(`hardware none` 表示使用处理器);启动时如果显示 `transcoder off`,说明没有找到任何 FFmpeg。之前失败的文件现在可以播放了,日志会显示转换的内容,例如 `video=copy h264 audio=ac3->aac`。

关于转换后文件中的字幕:图形字幕会被烧录进画面,你上传的字幕会一起带过来。Plex 的 Android 和 iOS 应用还会把文本字幕保留为一个字幕轨,其他应用则会把它绘制到画面里。转换后的离线下载仍然不包含文本字幕。

## 字幕 {#subtitles}

**功能说明。** 在 Plex 应用中搜索字幕时，一旦 rex 认领成功，就能从 Plex 自带的提供方找到字幕。rex 会把你选中的字幕和文件对照检查，如果字幕时间偏晚，或者是为其他帧率制作的，它会修正时间轴。当你的 Plex 账户设置为显示字幕，而某个影片没有你所用语言的字幕时，rex 会在播放开始前最多花 3 秒寻找字幕。

**为什么重要。** Plex 自带的第一条搜索结果，往往与文件不同步。

![Plex 应用中的字幕搜索对话框，列出了《Sintel》的英文结果](../assets/rex/51-plex-search-subtitles.webp)

无需任何设置。如果文件自带文本字幕，rex 会用它来检查字幕。没有文本字幕的文件，则会在你按下播放时根据声音进行检查。这需要先设置[视频转换（可选）](#converting-video-optional)，并且会读取文件中六段、每段 90 秒的内容。

**你应该看到什么。** rex 的日志中，每检查一条字幕都会有一行 `SUBTITLE measured`；当它修正了某条字幕时，会出现 `SUBTITLE applied ... corrected by`。

## 电影和剧集功能 {#movie-and-tv-capabilities}

[rex 的安装指南](https://github.com/debridmediamanager/rex/blob/main/docs/setup.md#movie-and-tv-capabilities)里有下载、片头和片尾检测、进度条缩略图，以及 rex 提供的其他 Plex 服务器功能和对应设置。音乐和直播电视来自会提供它们的来源（[rex 的限制](https://github.com/debridmediamanager/rex#limits)），比如直播频道可以用 [rex-live-sports](https://github.com/debridmediamanager/rex-live-sports)。没有 DVR，所以不会录制任何内容。照片只能来自会提供图片的来源（[feed API](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md#photos)），比如 zurg 提供的漫画。Plex Web 能显示这些照片，但 Plex for Android 不显示照片库。

共享的 debrid 播放请保持默认的代理模式。Real-Debrid 会记录每个下载者的公网 IP。同一账号多个 IP 下载，即使下载成功，也会收到共享警告。TorBox 的下载链接包含完整的 API 密钥，所以如果重定向，每个客户端和共享用户账号都能访问，包括删除文件。在让应用直接从服务商下载之前，请先阅读[重定向风险和设置](direct-download.md#before-you-start)。

## 在 Docker 中运行 rex {#run-rex-in-docker}

这些步骤适用于 Linux 机器。在 macOS 和 Windows 上，Docker Desktop 会把容器运行在虚拟机里，因此 host 网络模式、局域网发现和显卡都无法像在 Linux 上那样工作。这种情况请改用上面的步骤。

新建一个文件夹，比如 `~/rex`，并在里面放一个这样的 `compose.yml`：

```yaml
services:
  rex:
    image: ghcr.io/debridmediamanager/rex:nightly
    container_name: rex
    restart: unless-stopped
    network_mode: host
    volumes:
      - ./config:/config
```

- 用的是 Intel 或 AMD 显卡？加上 `devices: ["/dev/dri:/dev/dri"]`，这样 rex 就能用它来转换视频。
- `network_mode: host` 能让你网络里的 Plex 应用自己找到 rex，也能让 rex 以本机的方式访问你的应用所注册的地址。
- `./config` 里会保存 `rex.db`，之后还会有 `claim_state.json`。它们只有 root 用户可以读取，因为 `rex.db` 存着你应用的登录信息。
- 同一台机器上还运行着 Plex Media Server？加上 `command: --port 32500`，然后在所有命令或设置里把 `32400` 都换成 `32500`。

```bash
docker compose up -d
docker compose logs -f rex
```

你应该会看到和[第 1 步](#step-1-install-rex)一样的输出。然后像上面那样做第 2 到第 5 步。如果你的应用也运行在容器里，它必须注册一个机器本身能访问到的地址，而不是只有其他容器能看到的地址。

更新时运行 `docker compose pull && docker compose up -d` 就行。镜像里已经包含 jellyfin-ffmpeg，所以要[转换视频](#converting-video-optional)，只需要把显卡交给容器就好。HTTPS 的配置和上面一样：Tailscale、Caddy 和 frp 都运行在机器本身上，`--announce-url ...` 则写进 compose 文件的 `command:` 里。

## 保持端口私有 {#keep-the-port-private}

rex 的 feed API 不需要密码。它只响应来自本机、家庭网络（10.x、172.16-31.x、192.168.x、169.254.x 以及私有 IPv6 地址）和 Tailscale（100.64-127.x）的请求。对其他所有人，它的表现就像这个 API 不存在一样。因此，为 [rex-direct](#rex-direct) 转发 rex 的端口，或者通过 IPv6 放行它，都不会把它暴露到公网。如果路由器把外部访问者的请求转换成它自己的地址再发给 rex，这些人就会被当成本地访问，feed 也就对互联网开放了。所以你的应用必须从上述网络之一发起推送。在家用路由器后面时，IPv6 地址位于家庭网络范围内的设备也算数，因此解析到 rex IPv6 地址的主机名在家里可以正常使用。在 VPS 上，请用私有网络中的地址来指向 rex。rex 所在机器上的代理对 rex 来说看起来是本地的，所以在任何面向互联网的代理中，都要像 [Caddy](#caddy) 示例那样屏蔽 `/rex/*`。

## 更新 {#updating}

rex 从不自动更新。请重新运行[第 1 步](#step-1-install-rex)中的下载代码块（它会替换程序和 `data/`，并保留 `rex.db`、你的密钥、`claim_state.json` 和 `rex-direct.json`），然后按第 1 步所示重新启动 rex。在 Windows 上，请以管理员身份打开 PowerShell，在下载代码块之前运行 `Disable-ScheduledTask rex; Stop-Process -Name rex`，因为 Windows 不允许替换正在运行的 `rex.exe`，而计划任务会再次启动 rex。下载完成后运行 `Enable-ScheduledTask rex; Start-ScheduledTask rex`。如果 rex 随后因 `unrecognized arguments` 退出，请从 rex 的启动命令中删除它提示的那些参数：rex 已经不再支持这些参数了。

## 之后：恢复、迁移、移除 {#later-restore-move-remove}

### 恢复备份 {#restore-a-backup}

停止 rex，删除它旁边的 `rex.db`、`rex.db-wal` 和 `rex.db-shm`，然后把备份文件放进 rex 的文件夹，再启动 rex。如果保留旧的 `rex.db-wal`，恢复就会被撤销。

+++ Linux
```bash
systemctl --user stop rex
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
systemctl --user start rex
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
launchctl load ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
Remove-Item $HOME\rex\rex.db*
Copy-Item $HOME\rex-backup\* $HOME\rex
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++ Docker
```bash
cd ~/rex && docker compose down
sudo rm -f config/rex.db config/rex.db-wal config/rex.db-shm
sudo cp ~/rex-backup/rex.db.bak config/rex.db && sudo cp ~/rex-backup/*.json config/
docker compose up -d
```
+++

### 将 rex 迁移到另一台机器 {#move-rex-to-another-machine}

备份方法同 [step 5](#step-5-watch-something)，然后按 [移除 rex](#remove-rex) 第一个代码块的做法，在旧机器上永久停止 rex。在新机器上，先执行 [step 1](#step-1-install-rex)，但在把 rex 设为服务之前，先把备份中的文件复制到 rex 的文件夹里。对你的 Plex 应用来说，它还是同一台服务器，仍然已认领并已共享。然后：

- 按照 [step 4](#step-4-connect-your-app) 的方法，把你的应用改成新机器的局域网 IP。
- 把路由器的端口转发改到新机器上；如果用的是 IPv6 防火墙规则，则要在 rex 在新机器上启动之前完成修改。rex-direct 这个名称保持不变，会自动跟随新的公网 IP。Tailscale serve 和 Caddy 需要在新机器上重新设置。

### 将 rex 迁移到另一个 Plex 账号 {#move-rex-to-another-plex-account}

如果 rex 所绑定的账号丢失或被封禁，或者你想让 rex 换到另一个账号上，请注册一个全新的账号，停止 rex，删除 rex 文件夹里的 `claim_state.json`，然后启动 rex，重新执行[第 3 步](#step-3-add-it-to-a-plex-account)：先认领，再重新分享给所有人。如果你还能登录旧账号，也请在那里把 rex 移除：打开 app.plex.tv，进入 **Settings**、**Authorized Devices**，按 **Servers** 筛选，然后把 rex 删掉。这两步就是解除认领的全部操作。rex 没有登出功能：Plex 的登出请求（`DELETE /myplex/account`）会返回 200，但 rex 仍然保持认领状态。资料库、Fix Match、编辑内容以及 rex-direct 的名称都会保留，每个人的观看历史会在 rex 重新分享到其账号后恢复。

### 我该运行哪个 rex？ {#which-rex-do-i-run}

rex 没有 version 命令。nightly 的日期写在下载的文件名里（`2026.10.30.0040-nightly`），程序文件的修改时间也是同一个日期：Linux/macOS 用 `ls -l ~/rex/rex`，Windows 用 `(Get-Item $HOME\rex\rex.exe).LastWriteTime`。你的应用里显示的 Plex 版本不是 rex 的版本：rex 特意上报当前 Plex Media Server 的版本，所以应用会把它当作最新版，**Check for Updates** 也总是显示已是最新。

### 移除 rex {#remove-rex}

永久停止 rex 的运行:

+++ Linux
```bash
systemctl --user disable --now rex && rm ~/.config/systemd/user/rex.service
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist && rm ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
在以管理员身份运行的 PowerShell 中:

```powershell
Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex
Remove-NetFirewallRule -DisplayName rex, "rex discovery"
```
+++ Docker
```bash
cd ~/rex && docker compose down
```
+++

然后停止你的应用继续向 rex 推送。在 app.plex.tv 上用新账号登录，打开 **Settings**，再打开 **Authorized Devices**，按 **Servers** 筛选，然后移除 rex。删除路由器上的端口转发（或 IPv6 防火墙规则），并删除 rex 的文件夹。

### 获取帮助 {#getting-help}

在 DMM [Discord](https://discord.com/invite/7u4YjMThXP) 的 **rex-support** 论坛提问。[获取帮助](../guides/remote-help.md) 里写了需要附上哪些信息，以及赞助者如何获得远程帮助。

## 出现问题时 {#when-something-is-wrong}

**在 Discord 中求助。** 请在那里发布支持代码，不要直接贴 rex 的日志：支持帖子是公开的，日志里可能有令牌。`rex support` 会把 rex 的日志，以及从 rex 所在机器看到的你的应用的状态，发送到 DMM 的支持服务器，其中的令牌和密码会被隐藏，然后打印出代码。只有 DMM 的支持人员能打开它，并且它会在 7 天后被删除。该命令在 2026-12-06 起的 rex nightly 版本以及 0.6.0 之后的第一个正式版中可用。如果是更旧的 rex，它会回复不认识该命令：请先更新 rex。

```bash
cd ~/rex && ./rex support                                          # macOS
journalctl --user -u rex -n 20000 | ~/rex/rex support --log -      # Linux
docker logs rex 2>&1 | docker exec -i rex /rex/rex support --log - # Docker
```

```powershell
cd $HOME\rex; .\rex.exe support
```

| 你看到的情况 | 该怎么做 |
|---|---|
| `/rex/sources` 一直显示 `{"size":0}` | 你的应用还没有注册。检查它拿到的地址，以及它能否访问 rex 的端口 |
| 推送时返回 `404 no such source` | 你的应用在注册之前就推送了。它必须先执行 `PUT /rex/sources/<name>` |
| rex 的日志显示 `held ... no media_info yet` | 你的应用发送文件时没有附带 ffprobe 的输出。等它送达后就会出现 |
| 标题显示为文件名，没有海报 | rex 还没有绑定到 Plex 账号。请执行[第 3 步](#step-3-add-it-to-a-plex-account)。如果你的应用在 rex 被认领之前就发送了库，那么认领完成后它们会自动命名 |
| 某个标题被归到了错误的剧集下，或者电影显示为文件名 | 你的应用没有为它发送 `kind` 和 `ids`，或者发送的值不对。请在你的应用里修正，或者在用新账号登录的 Plex 应用中使用 **Fix Match**；Fix Match 的设置会保留 |
| 在所有设备上，每个标题都失败，常常提示"This server is not powerful enough to convert video"，并且你在按下播放后，rex 的日志里紧接着出现 `upstream failed` 或 `502`（如果已设置 FFmpeg，则是 `TRANSCODE ... exited`，连接被拒绝或超时） | rex 无法在它注册的地址上连接到你的应用，FFmpeg 解决不了这个问题。`curl -s http://192.168.1.20:32400/rex/sources` 会显示你的应用的 `url` 就是这个地址。在 rex 所在机器上对它执行 `curl -I`：任何 HTTP 回复都可以，包括 `401`；如果是 `Failed to connect`，说明 rex 在那里无法连接到你的应用。你的应用必须注册一个 rex 所在机器能访问的地址：`172.` 开头的地址是容器自己的地址，只有同一台 Linux 机器上的 rex 才能访问。较新的版本会直接告诉你：rex 会记录 `SOURCES <name>: cannot reach ... from this machine` |
| rex 的日志显示 `upstream failed: no source ... configured` | rex 没有你的应用的注册信息。让应用重新注册：重启它 |
| rex 的日志显示 `part ... is unavailable upstream` | 你的应用对该文件返回了 404：它现在没有这个文件 |
| 无法播放，出现 401 或 403 | 你的应用拒绝了它自己的登录。让它用当前的登录信息重新注册 |
| 快照返回 409 `would remove more than half` | 这是 rex 的保护机制，用于拦截发送了不完整库的应用。如果确实需要删除，你的应用必须从第 0 部分开始重新发送整个快照，并在最后一部分加上 `"force": true`。只重发最后一部分会被拒绝；把它当作一个全新的快照并带上 `force` 发送，则会删除之前各部分中列出的所有内容 |
| 在 Plex 应用中删除失败，rex 的日志显示 `DELETE refused by the source` | 你的应用不接受对该文件的 `DELETE` 请求。请改在你的应用中删除 |
| 只有部分文件出现"This server is not powerful enough to convert video"，通常只在网页浏览器中出现 | 该设备无法直接播放此文件。可以试试电视或手机上的 Plex 应用，或者设置[视频转码](#converting-video-optional) |
| 杜比视界文件播放失败，rex 的日志显示 `DoVi (Profile 5) color space is not supported` | rex 没有安装 FFmpeg，或者安装的不是 jellyfin-ffmpeg。请按照[视频转码](#converting-video-optional)的说明安装 jellyfin-ffmpeg，并保持 **Enable HDR tone mapping**（Settings, Transcoder）处于开启状态 |
| rex 退出，并提示 `cannot bind ...:32400 (another rex or Plex on this port? ...)` | 端口被其他程序占用。如果本机运行着 Plex Media Server：按[第 1 步](#step-1-install-rex)的说明使用 `--port 32500`。如果是另一个 rex（例如你手动启动的那个）：请停止它 |
| 家里的某台设备无法连接，并且 rex 的 `heartbeat ... ->` 行中没有 `http://192.168.1.20:32400` | rex 会公布它访问互联网所用网络的内网地址；如果处于 VPN 或 Tailscale 出口节点之后，那就不是你的家庭网络。请在 rex 的启动命令（[第 1 步](#step-1-install-rex)）末尾加上 `--announce-url http://192.168.1.20:32400`，然后重启 rex |
| 在家里，app.plex.tv 无法连接到 rex，并且[你应该看到的内容](#what-you-should-see)中的 `lan.` 地址也无响应 | 部分路由器和 DNS 过滤器会屏蔽指向内网地址的公共域名（DNS 重绑定保护）。请在这些设备上允许 `rex-direct.debridmediamanager.com`，就像 Plex 用户需要允许 `plex.direct` 一样 |
| 在 Windows 上，另一台机器无法连接到 rex，尽管第 1 步中的防火墙规则已经存在 | 如果你曾在 Windows 询问是否允许 rex 时点了**取消**，Windows 会保存一条阻止 rex 的规则，而该规则优先于端口规则。请以管理员身份在 PowerShell 中删除它：<code>Get-NetFirewallApplicationFilter -Program "$HOME\rex\rex.exe" &#124; Get-NetFirewallRule &#124; Where-Object Action -eq Block &#124; Remove-NetFirewallRule</code>（如果 rex 安装在其他位置，请使用其自己的路径） |
| 离开家后，rex 不在 Plex 应用中显示 | 尚未认领，或者设备无法访问该 HTTPS 地址（[IPv6 上的 rex-direct](#rex-direct-over-ipv6) 需要该设备所在网络支持 IPv6） |
| rex 退出，并提示 `argument --announce-url: '...' is not an http:// or https:// address` | `--announce-url` 只需填写地址本身，例如 `https://myhost.tailnet.ts.net:443`：不要加方括号、引号或链接格式 |
| 你注销后 rex 停止运行 | 在 Linux 上，运行 `sudo loginctl enable-linger "$USER"`（第 1 步）。在 macOS 上，按第 1 步设置的 rex 只在你登录期间运行。在 Windows 上，无论是否有人登录，它都会运行 |
