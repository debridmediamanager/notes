# zurg 配置文档 {#zurg-configuration-documentation}

此文档详细介绍了 zurg 所有可用的配置选项。请在 `config.yml` 文件中设置这些选项。

> **提示：** 大多数设置都可以通过 `http://localhost:9999/config/` 的 **Dashboard** 进行配置。网页界面让你无需直接编辑配置文件，就能更方便地查看和修改设置。

## 从旧的 `providers` 配置迁移 {#migrating-from-a-pre-providers-config}

如果你的配置文件是在支持多账号之前写的，它仍然可以启动。顶层的 `token:`、`download_tokens:` 和 `strm_link_token:` 会被当作它们唯一能表示的东西来读取，也就是一个 Real-Debrid 账号。启动时会警告这些键已被弃用。你只需要把它们移到某个 `providers` 条目下面，什么时候改都行。这是配置文件唯一需要的改动，其他键没有被重命名、改类型或删除。

不过，这并不是唯一的变化。有一些指令名称和值都没变，但决定的事情已经有点不同了，因为读取它们的代码改了位置。这些内容都收集在下面的 [升级后还有哪些变化](#what-else-changes-when-you-upgrade) 中。如果你会按压缩包、标签或发布时间进行过滤，值得读一读。

### 需要做的唯一改动 {#the-one-change-to-make}

以前，一个 Real-Debrid 账号要用三个顶层键来配置。现在这三个键都放进了同一个 `providers` 条目里。

修改前：

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

修改后：

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

把键移过去之后，记得删掉旧的键。如果它们和已经配置了 Real-Debrid 的 `providers` 块放在一起，会被忽略，启动时还会发出警告，这样两者就不会悄悄地对哪个 token 生效产生分歧。文件里的其他内容都不用改，其他键的名字和含义都没变；如果你的配置里唯一的凭据是 `token:`，那只需要做这一处修改。

这一步不是必须的。没有迁移的配置仍然能启动：这三个键会被当作一个名为 `realdebrid` 的 Real-Debrid 账号来读取，启动时会列出它读取了哪些键，以及应该改写成什么。这些键已被弃用，但不再受支持，新的账号功能只能通过 `providers` 条目来使用。

`TOKEN` / `RD_TOKEN` 环境变量仍然可用，首次运行时仍会自动创建配置文件。

### 现在可以做到的新功能 {#what-became-possible-that-you-may-want}

以下内容都不是必需的。这些是 `providers` 配置块带来的功能：

| 现已支持 | 位置 |
|---|---|
| TorBox、AllDebrid 和 Usenet 后端，可与 Real-Debrid 并用，也可替代它 | [账户](#accounts) |
| 同一服务可配置多个账户，通过 `name` 区分 | [账户](#accounts) |
| 使用 `disabled: true` 可暂停某个账户，且不会删除其凭据 | [账户](#accounts) |
| 使用 `watchlist: true` 选择新的种子添加请求优先尝试哪个账户 | [账户](#accounts) |
| `provider:` / `not_provider:` 目录过滤器，以及每个账户的目录 | [目录](#7-directories--filters) |
| 使用 `rd_cdn_host_preference` 和 `tb_cdn_host_preference` 为每个服务选择 CDN | [CDN 与主机选择](#cdn--host-selection) |

还有两个小改动值得了解：

- `cdn_host_preference` 仍然可用，并且仍然指 Real-Debrid。它现在是 `rd_cdn_host_preference` 的别名，两者都设置时以后者为准。
- Dashboard 认证流程获得的 Plex 凭据现在会写回 `config.yml`，保存为 `plex_server_url` 和 `plex_token`。以前它们保存在 `data/plex.json` 中。

### 手动迁移还是用面板迁移 {#migrating-by-hand-vs-by-dashboard}

仪表盘可以替你完成这一步。未迁移的配置也能正常加载，因此可以打开服务商编辑器，它会列出你顶层键所对应的 Real-Debrid 账户。保存任意一个账户后，这些顶层键就会被移入磁盘上的 `providers` 块。手动编辑文件并重启也能达到同样的效果；如果配置根本无法加载，这就是唯一的办法。

有一点仪表盘不再接受：`POST /config` 以前支持把 `token`、`download_tokens` 和 `strm_link_token` 作为顶层键提交，现在会返回 `400 Unknown config option`。凭据改为按账户单独编辑。如果有脚本在处理这三个字段，需要相应更新。

### 升级时还有哪些变化 {#what-else-changes-when-you-upgrade}

以下每条指令的名称、类型和值都保持不变。变化的是读取它们的代码，所以同一份配置可能产生不同的结果。这里的内容无需修改，仅供你了解可能出现的情况；如果你不同意其中的做法，再去调整即可。

**每个过滤条目中的所有条件必须同时满足。** 以前这些条件按固定顺序检查，第一个成立的条件就决定该条目是否匹配，而且 `has_episodes` 会单独决定条目结果，因此同一条目中的 `has_episodes` 与 `tags_match_any` 会不分标签地归类所有剧集。现在，包含多个条件的条目需要全部满足。如果某个目录原本依赖于两个条件中任一成立即可匹配，请将它们拆成两个条目，或放在 `or:` 下。带有 `id` 的条目仍然由 `id` 决定，并且在 `provider` 与 `not_provider` 之后进行判断。

**筛选器现在可以看到压缩包内部。** `any_file_inside_regex`、`any_file_inside_contains`、`any_file_inside_size_gte`/`_lte`、它们的 `not_` 形式、`has_episodes` 和 `is_music`,以前只针对压缩包本身进行判断:一个名为 `Show.part01.rar` 的条目,大小与分卷相同。现在 zurg 列出压缩包后,这些筛选器改为针对其内容进行判断:真实的文件名、真实的文件大小,并且刻意*不*使用压缩包自身的大小,因为压缩包的大小会盖过其中的所有文件。以前被识别为一个超大文件的整季合集,现在可以匹配 `has_episodes`;`any_file_inside_regex: /\.mkv$/i` 以前不匹配的内容现在会匹配,而 `any_file_inside_not_regex` 以前能通过的内容现在会被排除。另外,如果一个版本的所有文件都是 `.rar`/`.r00`/`.par2`,它现在会进入筛选器处理,而以前会直接被归入 `__unplayable__`。

这个功能是逐个发布版本生效的，而不是一次性全部生效。它只作用于 zurg 已经列出的压缩包，由旧版解析器写入的列表会被丢弃，所以一个发布版本要等到有人打开它时才会移动。如果你的某个目录依赖旧的解析方式，请用 `regex`/`not_regex` 针对压缩包名称来设置，这两个选项仍然会匹配发布版本的名称。

**标签过滤器不再匹配未能探测的版本。** `zurg_*` 标签来自 ffprobe。当无法探测任何信息时，所有层级表都会落到最底层，而该版本仍会被打上 `zurg_sdr`、`zurg_very_low_video_bitrate`、`zurg_very_low_audio_bitrate` 和 `zurg_0to20mins_duration` 标签，这等于描述了一个没有人测量过的文件。现在不再生成这四个标签。如果过滤器中使用了其中任何一个，对于无法探测的版本，其含义就会改变：`has_tag`、`tags_match_all` 和 `tags_match_any` 将不再匹配它们；而值得留意的方向是，`not_has_tag`、`tags_missing_all` 和 `tags_missing_any` **开始**匹配它们。使用其他层级的过滤器不受影响。

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` 会读取重复项的更早时间戳。** 当同一个版本出现多次时，该条目现在会报告最早的添加时间，而不是最先看到的那个时间。这样，一个旧版本的第二个副本就不会再让它看起来像是刚添加的。之前被 `recent` 类目录保留的版本，现在可能会被移除。

**挂载点会缓存目录列表 12 小时。** `check_for_changes_every_secs` 以前用于设置 rclone 的 `--dir-cache-time`,因此默认每 15 秒列表就会过期。现在列表会保留 12 小时,每当库发生变化时 zurg 会显式清除受影响的条目,这样媒体服务器扫描时缓存能保持有效。如需恢复原来的行为,请直接覆盖该设置:`rclone_extra_args` 的优先级高于任何内置参数,但远程控制、union 和 WebDAV 相关的参数除外,这些参数它会拒绝:

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**每个账户都有一个 `__<account>__` 目录。** 它由 `providers` 配置块生成,而不是由 `directories` 生成。它包含该账户持有的全部内容,不受目录过滤器影响,并且读取时固定指向该账户。`directories` 无法隐藏它。配置了多个账户时,它会列在挂载点根目录下。2026.10.24.0551 之前的 nightly 版本在只有一个账户时也会在根目录列出该账户的文件夹;从这个 nightly 版本开始,挂载根目录的列表中不再显示它,因为 `__all__` 与它的内容相同。直接的 HTTP 和 WebDAV 路径(例如 `/http/__realdebrid__/`)仍然可以访问。但通过挂载访问时,它也不再能解析。如果某个媒体库或脚本使用了 `__<name>__`,请改为指向 `__all__`。

**两个同名的发布版本现在会分别显示为两个条目。** 以前它们会被合并成一个，悄悄地把其中一个发布版本的文件并入另一个。不保留原始名称的那个条目会在名称后加上其 info hash 的六个字符，例如 `Movie.2024 {a1b2c3}`。`regex`、`not_regex`、`contains` 和 `not_contains` 匹配的就是这个带后缀的字符串，因此使用锚定（^ 或 $）的正则表达式将无法匹配到它。另外，因重复基础文件名而区分开的条目，会在升级时统一改名一次：从账户生成的文件 ID 改为基于路径生成的标签。

**`.strm` 文件的形式会改变。** 启用 `serve_strm_files` 后,挂载点提供的每个 `.strm` 都会改变内容和报告的大小。URL 现在指向库中的条目,而不再是某个账户的链接,因此可以故障转移,并能在修复后继续使用。媒体服务器会看到每个 `.strm` 都发生了变化。启用 `save_strm_files` 后,zurg 首次启动时会按原有文件名就地重写已写入的文件,媒体服务器会在下一次扫描时获取新的 URL。新形式使用 `data/strm_secret` 中的密钥签名。如果该文件无法写入,zurg 会记录一条警告并照常启动,但链接会在下次重启后失效,这一点值得留意,不要忽视。

**`load_dumped_torrents` 无法加载升级前的 `dump/`。** 缓存的种子现在会记录其所属账户，没有该标记的会被跳过。主缓存会在下次刷新时从账户重新导入；而 `dump/` 背后没有账户，因此加载后会是空的，并在日志中输出警告。如果你需要这些数据，请从正在运行的实例重新导出。

**当 `restrict_repair_to_cached` 和 `only_full_torrent_repair` 都为 false 时，修复的方式会有所不同。** 两个配置项设为 `true` 时保持不变。都关闭的时候（默认设置）就不再使用按文件和批量两种策略，而是改为一次重新添加，并指明出问题的文件。目标相同，但对账户发出的请求方式不一样。

**小的改动。** `ignore_renames` 现在也决定磁盘上 `.zurgtorrent` 文件的名称(加载时会自动迁移)。`retries_until_failed` 现在限制 Real-Debrid 公平使用策略下的重试次数,之前是无限重试。`auto_analyze_new_torrents: false` 和缺失 `ffprobe_binary` 不再跳过缓存清理,之前缓存清理会和分析一起被跳过。如果大小过滤器排除了压缩包的第一个分卷,现在会直接隐藏整个压缩包,而不是回退到后面的分卷。未经身份验证的静态资源范围从 `/static/css/*` 扩大到 `/static/*`;没有任何原本受保护的路由变成公开。

## Windows 配置 {#windows-configuration}

在 Windows 上运行 zurg 时,路径的写法需要有所不同:

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Windows 下的要点:**
- 所有路径都要用引号括起来
- 对于 `mount_path`:使用盘符,例如 `P:\`(在 YAML 中要写成转义后的 `P:\\`),或者写成 `P:/`
- 对于可执行文件路径:正斜杠 `/` 可用,并且能避免转义问题
- 可执行文件要带上 `.exe` 扩展名

## 1. 基础设置（先做这一步） {#1-essentials-setup-first}

这些是让服务器跑起来必须完成的事项。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `zurg` | string | *(必填)* | 配置版本标识符。必须设置为 `v1`;其他任何值(包括缺少该键)都会导致加载失败。 |
| `providers` | list | *(必填)* | 你的 debrid 和 Usenet 账户,每个账户一项。参见下方的 [账户](#accounts)。旧的顶层 `token`、`download_tokens` 和 `strm_link_token` 键已弃用:它们仍可加载,并作为单个 Real-Debrid 账户使用,启动时会给出警告。如果 `providers` 块中已经配置了 Real-Debrid,则以它为准,多余的键会被忽略。 |
| `mount_path` | string | 取决于操作系统 | 你的 rclone 挂载点所在的文件系统路径。Zurg 用它告诉媒体服务器(Plex、Jellyfin、Emby)去哪里找文件。当 `rclone_enabled` 为 true 时,它也用作挂载点。默认值为 `/mnt/zurg`(Linux)、`/Volumes/Zurg`(macOS)或 `Z:`(Windows)。Docker 用户应将其设置为 `/zurg_mnt/zurg`,并配合 `/zurg_mnt:/zurg_mnt:rshared` 卷挂载(参见 [docker.md](../setup/docker.md))。如果媒体服务器看到的挂载路径不同,例如 Plex 在 Docker 中且挂载点为 `/zurg`,而 zurg 挂载在 `/mnt/zurg`,请参见 [媒体服务器看到的挂载路径不同](#media-server-sees-the-mount-at-another-path)。 |
| `base_url` | string | `""` | 你的 zurg 实例可从外部访问的 URL。它会嵌入到 STRM 文件中,以便媒体服务器能够串流内容。如果未设置,通过 WebDAV 提供的 `.strm` 文件会使用读取方向 zurg 请求时所用的地址;写入磁盘的文件(`save_strm_files`)则会写成 `localhost`,这在其他设备上无法使用。请使用你的 Tailscale IP、局域网 IP 或经过反向代理的域名。示例:`http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### 账户 {#accounts}

每个 `providers` 条目对应一个账号。可以同时运行任意数量的账号，例如 Real-Debrid、TorBox、AllDebrid、Premiumize、Debrid-Link 和 Offcloud 一起使用，或者同一个服务上运行多个账号。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `type` | string | *（必填）* | 该账号使用的后端：`realdebrid`、`torbox`、`alldebrid`、`premiumize`、`debridlink`、`offcloud`、`nzb` 或 `torbox_nzb`（[TorBox 托管 Usenet](../providers/torbox-nzb.md)）。 |
| `name` | string | `type` 的值 | 用于区分同类型的不同账号。它会被 `provider` 过滤器、[按账号目录](#per-account-directories)、缓存路径和仪表盘使用。各条目的名称必须唯一，并且 `e` 为 STRM 链接路由保留。 |
| `token` | string | *（必填）* | 账号的 API token 或 key。Real-Debrid 的 token 可在 http://real-debrid.com/?id=20475782 获取，TorBox 的可在 https://torbox.app/settings 获取，AllDebrid 的可在 https://alldebrid.com/apikeys?uid=1kk5i 获取。`nzb` 不使用此项，它通过 `nntp` 进行认证。首次运行时，可通过 `TOKEN` 或 `RD_TOKEN` 环境变量提供 Real-Debrid token，以自动创建配置。 |
| `download_tokens` | list | `[]` | **Real-Debrid 和 AllDebrid：** 同一服务的备用 API token，当当前 token 的带宽配额用尽时使用。它们使用本条目的目录（包括[本地目录](#local-debrid-catalogs)），但不会导入额外账号的种子库。**TorBox：** 可以填写，但账号轮换不会重新映射账号专属的种子/文件 ID；如需不同账号，请使用单独的 provider 条目。`nzb` 不使用此项。Premiumize、Debrid-Link 和 Offcloud 需要单独的账号条目，因为它们存储的文件 ID 属于列出该文件的账号。 |
| `strm_link_token` | string | `""` | 一个单独的 API token，用于解析到达 `/strm/` 端点的读取请求，这样播放器打开 `.strm` 文件时不会消耗实时挂载串流所用的 token。未设置时回退到 `token`。**Real-Debrid 和 AllDebrid**：这两个后端会轮换凭据，因此只有在它们上面，为 `.strm` 流量单独指定一个 key 才有意义。在 `torbox` 和 `nzb` 条目上可以设置但不会生效。Premiumize、Debrid-Link 和 Offcloud 在此处只接受账号自身的 `token`。 |
| `disabled` | bool | `false` | 保留账号在配置中，但不加载它。如果所有条目都被禁用，加载会失败。 |
| `watchlist` | bool | `false` | 标记为新种子添加时优先尝试的账号。这包括下载客户端端点，以及 acquisition 的 Torznab 索引器。最多只能有一个条目设置此项，且不能用于 `nzb` 或 `torbox_nzb` 条目。如果都未设置，则使用第一个可以添加种子的账号。acquisition 获取的 NZB 会交给 Usenet 后端，而不会交给此账号。参见 [关注列表](#watchlist)。 |
| `add_torrents` | bool | `true` | 此账号是否接收新种子。这些种子包括交给下载客户端端点的，以及 acquisition 从 Torznab 索引器获取的。如果是归档账号，或配额已被占用的账号，请设为 `false`：它会继续提供和读取其库内容，但不会再添加任何新内容。**`providers:` 列表的顺序就是接收添加的账号的尝试顺序**，因此这个键与该顺序需要结合起来理解；标记为 `watchlist: true` 的账号无论位于何处都会优先尝试。同一条目中，`false` 不能与 `watchlist: true` 同时使用。在 `nzb` 或 `torbox_nzb` 条目上，此键会被忽略并在启动时给出警告，因为这些条目从不会收到种子。参见 [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see)。 |
| `cached_only` | bool | `false` | **仅适用于 `torbox_nzb`。** 每个 NZB 提交时都带上 TorBox 的 `add_only_if_cached`，因此 TorBox 只接收它已经缓存的版本。未命中时不会在账号上留下任何内容，任务会以失败状态列出并附带原因，并且仍计入每小时 60 次提交的额度。关闭时，TorBox 会获取你提供的任何内容。在其他类型上设置会被忽略并在启动时给出警告；种子抓取请使用 [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see)。参见 [TorBox 托管 Usenet](../providers/torbox-nzb.md)。 |
| `warm_connections` | int | `1` | 对于此账号正在使用的**每个主机**，保持多少个已拨号并完成握手的连接，这样读取时就不必再建立连接。上限为 4。`-1` 表示不保留任何连接。在 `nzb` 条目上会被忽略，因为其下限按账号设置，位于 [`nntp.warm_connections`](../guides/usenet.md)。参见 [预热连接](#warm-connections)。 |
| `library` | block | *（无）* | 将此账号的目录保存在本地 `.zurgtorrent` 文件中，而不是保存在账号上，或将其已完成的版本迁移到此类目录中。参见 [本地 debrid 目录](#local-debrid-catalogs)。 |
| `nntp` | block | *（`nzb` 必填）* | 新闻服务器凭据。类型为 `nzb` 时必填，对其他所有类型都会被忽略。 |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### 当账户拒绝其密钥时 {#when-an-account-refuses-its-key}

如果某个服务拒绝了某个账户的密钥,其他账户会在没有它的情况下继续加载并提供服务。这包括已被撤销或输错的 Real-Debrid 令牌、已被删除的 AllDebrid 密钥,以及免费套餐的 TorBox 账户,因为这类账户无法通过 API 列出其种子(参见 [TorBox 限制](../providers/torbox-limits.md#account-limits))。zurg 会记录一次日志,格式为 `Account <name> refused zurg (<reason>)`,该账户在仪表盘上的卡片会显示 `Refused:` 及其原因。`/stats` 中的 `user_infos[].refused` 也包含相同的原因。

该账户的资源仍保留在库中,保持原样,但无法播放。zurg 不会删除或修复任何内容,因此媒体服务器不会看到它们消失。zurg 每 10 分钟重新向该账户请求一次。一旦对方响应,zurg 会重新列出该账户,并记录 `Account <name> accepts zurg's key again`。

TorBox 的 `download_tokens` 设置不提供 RD 和 AD 锁定链接所支持的跨账户播放回退。其解析器会更换 API 密钥,同时保留现有源中的种子/文件 ID。为每个 TorBox 账户单独配置 provider 条目,可以让各账户的 ID 和目录相互独立。对于本地库,请把可移植的清单放在每个条目自己的源目录中。

#### TorBox 做种 {#torbox-seeding}

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `tb_seed_torrents` | string | `never` | zurg 添加到 TorBox 账户的种子是否做种。`never` 会对每次添加都关闭做种。`auto` 将选择权交给你 TorBox 账户上的做种设置。`always` 会对每次添加都开启做种。它适用于配置中的每个 TorBox 账户，并在修改后立即对下一次添加生效。填写其他任何值都会导致 zurg 无法启动。 |

```yaml
tb_seed_torrents: never
```

除非你确实需要，否则保持 `never`。这个选项是为那些会统计分享率的私有 tracker 准备的。通过 [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) 端点抓取的 `.torrent` 文件版本会按此设置添加，所以在 `always`（或者账户设置为做种时的 `auto`）下，TorBox 会把它重新上传回 tracker 的种子群。把它导入 Sonarr 或 Radarr 并不能阻止这一点：下载完成后客户端删除了文件，但它仍会留在账户里做种。

**做种中的种子会在做种期间一直占用你套餐的一个活动名额。** TorBox 把正在做种的种子和正在下载的种子同样计入。套餐允许同时 3、5 或 10 个（Essential、Standard、Pro），做种时间最长分别为 24 小时、14 天或 30 天。一旦所有名额都被做种种子占满，该账户上的新抓取和修复就会卡住，直到有名额空出来，也就是某个种子的做种时间到期，或你在 TorBox 上将其删除。做种还会计入 TorBox 的公平使用限制中的上传量。设为 `never` 则不会出现这些情况，这也是它作为默认值的原因。

`auto` 完全不向 TorBox 发送做种偏好，因此以你账户的做种设置为准。如果没人改过该设置，那就是 TorBox 自带的 Auto。`always` 和 `never` 只会覆盖 zurg 添加的种子所用的账户设置，账户上的其他内容保持不变。

#### Usenet 账户 {#usenet-accounts}

`nzb` 类型属于 Usenet，而不是 debrid 服务：放进 `nzbs/` 目录的 `.nzb` 文件会在库中变成种子，读取时则从你的新闻服务器获取文章并按需解码。只支持启用一个 `nzb` 条目，因为两个条目会扫描同一个目录。额外的新闻服务器应放在该条目的 `nntp.servers` 下，它们服务的是同一个库，而不是第二份副本。与 [`torbox_nzb`](../providers/torbox-nzb.md) 条目并存的 `nzb` 条目会被拒绝，原因相同；请把这类条目放在单独的实例中运行，并为其配置独立的工作目录。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `host` | string | *(必填)* | 新闻服务器的主机名，例如 `news.example.com`。 |
| `port` | int | 使用 TLS 时为 `563`，否则为 `119` | 新闻服务器的端口。 |
| `tls` | bool | `false` | 使用 TLS 包装连接。 |
| `username` | string | `""` | 账户用户名。 |
| `password` | string | `""` | 账户密码。 |
| `connections` | int | `8` | 账户允许的并发连接数。Zurg 会按这个数量读取。单个连接只能占到套餐吞吐量的一小部分，所以流媒体播放会占满这个连接数，而不是一次只获取一篇文章。超过套餐允许的数量会导致连接被拒绝，因此请设置为实际数值。 |
| `pipeline_depth` | int | `4` | 单个连接上 zurg 一次请求的文章数。上限为 8。如果服务器无法同时处理多条命令，请设为 `1`。当批次持续中断时，zurg 会自行降到 1 并给出警告。 |
| `warm_connections` | int | `4` | `connections` 中保持打开、空闲且已登录的连接数，这样读取时就不必等待重新拨号。数量永远不超过 `connections`。`-1` 表示不保留任何连接，适用于按连接时长计费的套餐，或不喜欢空闲客户端的服务器。参见 [预热连接](#warm-connections)。 |
| `socket_receive_buffer_kb` | int | 未设置 | 将每个连接的内核接收缓冲区固定为这么多 KiB。请保持未设置。固定后的缓冲区不再由内核调优。在 Linux 上，这会把接收窗口限制在约 64 KiB，在有任何延迟的链路上会损失账户的大部分吞吐量。它只适用于从不自动调优或上限设置过低的内核。 |
| `cache_size_mb` | int | `512` | 内存中保存的已解码文章数据量。该上限在所有正在读取的文件之间共享，而不是每个文件单独计算。 |
| `priority`、`backup`、`backbone` | | | 该账户与 `servers` 下其他账户的协作方式。其含义与[此处](#more-than-one-news-server)相同。 |
| `servers` | list | `[]` | 逐篇文章进行回退的其他新闻账户。参见[多个新闻服务器](#more-than-one-news-server)。 |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### 使用多个新闻服务器 {#more-than-one-news-server}

保留期按提供商分别计算:一个服务器已经过期的文章,很常见的情况是另一个服务器上仍然有。如果没有第二个账号,恢复一篇失效文章的唯一办法是 PAR2,而这需要读取**整个发布**——所以有没有第二个服务器,区别就在于"只抓一篇文章"还是"把所有内容重读一遍"。

上面的配置键描述的是第一个账号。`servers` 下的任何条目都是额外的账号,按 `priority` 决定请求顺序:相同数字的账号共享负载;数字较大的账号,只有在数字较小的账号无法提供文章时才会被询问;`backup` 账号排在最后。已有的单服务器配置无需修改,照常工作。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `name` | string | `host` 的值 | 在日志中标识该账号。 |
| `host`、`port`、`tls`、`username`、`password`、`connections`、`pipeline_depth`、`warm_connections`、`socket_receive_buffer_kb` | | | 同上。每个账号有自己的连接配额。流水线和接收缓冲区按账号单独设置,因为对它们的承受能力取决于具体服务器。 |
| `priority` | int | `0` | 询问顺序,数字从小到大。优先级相同的账号组成一个池:每个请求随机分配给其中一个账号,权重为各账号的空闲连接数,因此稳定流量会按各自 `connections` 的比例分配;速度慢、占用连接时间更长的账号,分到的请求也更少。某个账号没有的文章会转而询问其他账号。如果某个账号接受登录,但连续几个请求都超时,就会被暂停一分钟,之后两分钟,最长半小时,期间由其他账号提供服务;暂停结束后,会以一次一个请求的方式重新尝试,直到它能正常响应。暂停期间,其他账号回复"缺少该文章"不会被视为最终结论。如果某个账号在同一发布中连续拒绝八篇文章,那么该发布剩余的文章会把它排到最后再询问。仪表盘的流量卡片和每小时一条的日志会显示各账号的占比以及是否处于暂停状态。分散负载会比"先填满一个账号"多出几次登录:每个账号各自保持并补充自己的预热连接,因此同时发起 N 个读取时,两个账号合计会打开约 2N 个连接,而不是单个账号的 N 个。当某个账号开始被暂停时,zurg 会记录一条警告;该账号恢复响应时,会记录一条信息。 |
| `backup` | bool | `false` | 将账号标记为块流量(按量计费)账号,只有在所有主账号都返回*文章不存在*、返回的副本校验和不通过、超时或无法连接之后,才会询问备用账号。仅仅是主账号**繁忙**并不足以触发备用账号:zurg 会等待主账号,而不是为了一个无限流量账号就能提供的内容消耗计费流量。 |
| `backbone` | string | `""` | 该账号所对应的文章存储池。使用同一 backbone 的两个账号持有相同的文章,因此一旦其中一个表示缺少某篇文章,或发送的文章校验失败,另一个就会被跳过,而不会再询问同样的问题。 |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

用于判断某个发布是否需要修复的检查,会在认定某篇文章缺失之前询问所有账号。因此,如果某个提供商有缺失的文章但另一个提供商仍能提供,该发布不会触发 PAR2 重建。

有一个顶层键控制修复操作留下的内容:

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `par2_patch_cache_mb` | int | `512` | PAR2 修复重建出的字节可以占用 `data/par2/` 的最大空间。这些字节是读取器无法再次向新闻服务器请求的唯一内容——承载它们的文章已经不存在了——因此保留它们意味着重启后不必为了找回那几兆数据而重新读取整个发布。只存储失效文章的片段,每个受损发布通常只有个位数兆字节;超出预算时,按最近最少使用的顺序丢弃整个发布。设为负值会关闭持久化,修复数据只保留在内存中,直到进程结束。 |

另外两个选项控制已解析 NZB 在内存中的开销:

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `nzb_segments` | string | Linux/macOS/BSD 上为 `mmap`,Windows 上为 `resident` | 已解析 NZB 的文章列表如何保留。**需要重启。** `mmap` 会把列表写入 `data/nzb-index/<id>.bin`,并按需映射该文件,使数据位于页缓存中,而不是 zurg 的堆内存里。`reparse` 会在发布稳定后释放这些列表,并在读取或修复需要时从磁盘重新读取 NZB,不占用任何磁盘空间。`resident` 会在进程生命周期内将所有列表都保留在内存中——这是**之前的行为**,也是所有早期版本的做法。无法识别的值会使用默认值,并在启动警告中指出;无论如何,启动时都会记录实际生效的模式。 |
| `nzb_segments_idle_secs` | int | `120` | 在惰性模式下,发布的文章列表在最后一次读取之后保留多长时间。**需要重启。** 清理任务每 30 秒运行一次,因此 10 秒是它能够保证的最短时间窗口,也是仪表盘设定的下限。在 `resident` 模式下会被忽略,因为该模式从不释放任何内容。`0` 表示使用默认值。 |

这里的权衡值得直说,因为它与通常的"内存换速度"并不相同。无论哪种模式,列表操作——例如刷新媒体库、指纹检查,或 *arr 询问某个任务是否已经完成——都不会读取任何文章:文件名、大小和文章数量直接从条目本身得出。惰性模式的代价在于:对于超过 `nzb_segments_idle_secs` 没有被访问过的发布,首次读取会更慢;而它们节省的,是文章列表在其余时间占用的堆内存。在一个包含 60 个文件、30,000 个片段的发布上测得(Apple M3 Pro):

| | 已稳定时每个发布的堆内存 | 空闲发布的首次读取 | 读取路径上每篇文章的开销 |
|---|---|---|---|
| `resident` | 1.74 MB(58 B/片段) | — | 6 ns |
| `reparse` | 21.3 kB(0.71 B/片段) | 39 ms | 52 ns |
| `mmap` | 16.6 kB(0.55 B/片段) | 0.27 ms | 63 ns |

`mmap` 重新加载的时间中,有三分之二花在对刚映射的索引做校验上——映射本身只需 0.08 ms——而这笔开销是值得的:没有它,区域中单个错误的字节就会被当作一个从未发布过的消息 ID 提供出去,新闻服务器会将其判定为失效文章,而上层的每一层都会把它当作发布本身的损坏。

在一个真实的媒体库上——2,636 个 NZB,2,760 万个片段,同一个二进制文件在同一批语料上运行三次,扫描后保持空闲:

| | 常驻内存集 | 活动堆内存 | 空闲 CPU | 冷打开,p50 | 磁盘上的索引 |
|---|---|---|---|---|---|
| `resident` | 2,921 MB | 2,677 MB | 23 % | 806 ms | — |
| `reparse` | 1,188 MB | 987 MB | 31 % | 1,018 ms | — |
| `mmap` | **1,135 MB** | **921 MB** | 23 % | **694 ms** | 1,456 MB |

温打开、流式吞吐量和启动时间几乎没有差别。在存在真正内存映射的平台上,`mmap` 是默认值,因为除了磁盘占用之外,它在各项指标上都更优——包括冷打开,因为映射一个已写入的区域只是一次系统调用,而重新解析 NZB 则需要处理数兆字节的 XML。它每篇文章约占用 55 字节磁盘空间,并在扫描时对每个发布额外写入一次;NZB 变化时会重写索引,NZB 删除时会一并删除索引。如果运行环境的 `data/` 不允许增长,请选择 `reparse`。Windows 上没有内存映射——索引会被读入堆内存,也就是常驻内存*加上*重新加载的开销——因此该平台的默认值仍为 `resident`,而值得选择的惰性模式是 `reparse`。

## 2. 媒体服务器集成 {#2-media-server-integration}

把 zurg 连接到你的媒体服务器，这样库更新、元数据匹配和观看列表监控都能自动完成。

### Premiumize、Debrid-Link 和 Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

这些后端支持浏览库、流式读取和重定向读取、STRM、磁力链接添加、`.torrent` 上传以及删除。每个账户还会在自己的 `__<name>__` 目录下显示。你可以通过仪表板或 `zurg setup` 添加账户。无人值守设置支持 `--premiumize-token-file`、`--debridlink-token-file` 和 `--offcloud-token-file`，也支持环境变量 `PREMIUMIZE_TOKEN`、`DEBRIDLINK_TOKEN` 和 `OFFCLOUD_TOKEN`。

Premiumize 会挂载已完成的传输，以及清空传输列表后仍保留的云端文件。嵌套文件夹会保留其路径。通过 zurg 提供的哈希会保存到 `data/premiumize/<account>/sources.json`，因此即使重启或清空已完成的传输，跨账户的哈希匹配也不会丢失。没有记录哈希的导入云端内容仍然可以流式播放，但无法通过哈希修复，也无法通过哈希与其他账户匹配。通过 zurg 删除 Premiumize 传输时，也会删除该传输所拥有的文件。云存储和 fair-use 配额仍然是账户自身的限制。

Debrid-Link 会分页列出种子箱内容，并通过文件 ID 解析每个文件。它已停用的缓存端点不再使用；仅缓存的添加操作只能从添加请求的响应中确定是否命中。每日添加次数和流量配额的失败会被报告为账户限制。后端在收到 flood 拒绝后会暂停。

Offcloud 通过云端 explore 端点解析文件句柄。文件大小会与交付服务器进行核对。在能够明确匹配的情况下，缓存的种子元数据会提供文件夹路径。如果文件列表存在歧义，则会报告为错误。格式错误的磁力链接会在提交前被拒绝。

交付 URL 会在缓存过期或读取使其失效时刷新。请将生成的 URL 和 STRM 访问保持私密；服务提供商的配额归提供字节流的账户所有。这三个后端每个账户条目只使用一个凭据，不会在其他账户的文件 ID 之间轮换。

### 媒体服务器在另一个路径上看到挂载 {#media-server-sees-the-mount-at-another-path}

用 zurg 发出扫描时，会先用媒体服务器看到的路径来标明哪个文件夹发生了变化。zurg 会根据 `mount_path` 构造它，即 `/mnt/zurg/movies/<release>` 这样的形式，然后把扫描请求发送给这样一个媒体库：该路径以这个媒体库的文件夹开头。如果没有任何媒体库的文件夹与之匹配，原因通常是服务器运行在容器里，看到的挂载点路径不一样。这时 zurg 会取该 release 的顶层目录（即 `movies`），并查找唯一一个以 `/movies` 结尾的媒体库文件夹，比如 `/zurg/movies`。扫描请求随后会发送给这个媒体库，路径也会改写到该文件夹下，变成 `/zurg/movies/<release>`。这套逻辑对 Plex、Jellyfin 和 Emby 都一样，不需要任何设置。

如果有两个媒体库文件夹都以同一个目录结尾，比如 `/zurg/movies` 和 `/zurg4k/movies`，zurg 不会自己猜测该选哪一个。它会记录一条警告，同时写出这两个文件夹，并且不会为该目录发送任何扫描。遇到这种情况，你可以给这些文件夹起不同的名字；或者把媒体库挂载到容器内与 `mount_path` 相同的路径上，这样就会优先匹配，问题也就解决了。

### Plex 集成 {#plex-integration}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `plex_server_url` | string | `""` | 你的 Plex 服务器地址。进行 Plex 匹配和扫描时必需。Watchlist 只需要 `plex_token`。示例:`http://localhost:32400`。在仪表盘中登录 Plex 时,会为你选择的服务器写入此项。如果在那里选择的是 rex,则 `rex_url` 也会一并写入;当 rex 作为 Plex 服务器时,zurg 不会执行 Plex 匹配、剧集季修复、Plex 备份或回收站清理,因为 rex 不保存 Plex 数据库,每个标题的信息都从 zurg 获取(见 [plex.md](../guides/plex.md#when-the-plex-server-is-rex))。 |
| `plex_token` | string | `""` | 你的 Plex 身份验证令牌。需与 `plex_server_url` 一起设置。 |
| `plex_scan_check_url` | string | `plex_server_url` 的值 | zurg 在重启挂载前,会向该 Plex 服务器查询是否正在进行库扫描。扫描期间它会等待。如果挂载在扫描过程中消失,Plex 会把它看不到的内容全部移入回收站。请在没有自身 Plex 集成的实例上设置此项。通常每个提供方对应一个实例。若在那里设置 `plex_server_url`,也会启动 Plex 匹配。 |
| `plex_scan_check_token` | string | `plex_token` 的值 | `plex_scan_check_url` 使用的令牌。 |
| `plex_match_every_mins` | int | `1440` | zurg 多久(以分钟为单位)扫描一次 Plex 库,将种子与 Plex 条目进行匹配。这样就能显示哪些种子对应哪些 Plex 媒体等功能。最小值为 1;填 `0` 时使用默认值。需要设置 `mount_path`。 |
| `plex_watchlist_enabled` | bool | `false` | `watchlist.enabled` 的旧写法(见 [关注列表](#watchlist));仍然有效。 |
| `plex_watchlist_check_every_secs` | int | — | `watchlist.check_every_secs` 的旧写法;当该配置块未设置时仍然生效。 |
| `watchlist_quality` | string | `"best"` | `watchlist.quality` 的旧写法;当该配置块未设置时仍然生效。 |
| `plex_settings_policy` | string | `"guard"` | zurg 可以在多大范围内修正对 debrid 挂载至关重要的 Plex 设置。可选值为 `off`(不做任何改动)、`warn`(报告所有问题,不做修改)、`guard`(只修正错误值会导致媒体库丢失的设置,其余只报告)或 `enforce`(还会修正那些让 Plex 为没人看到的结果去解码整个文件的设置)。凡是背后有可见功能的设置(跳过片头、跳过片尾、拖动预览缩略图、章节图片、音量均衡、声音分析),都只会报告,不会修改。参见 [Plex 设置](../guides/plex.md#recommended-plex-settings)。 |
| `plex_settings_ignore` | list | — | zurg 无论策略如何都不会改动的 Plex 偏好设置 ID,不区分大小写匹配。按单项设置而非按层级排除,因此排除其中一项不会影响同层级的其他项。ID 与 zurg 已知的任何设置都不匹配时,启动时会报告,且不做任何改动。仪表盘中的 **Let Plex Empty Its Own Trash** 开关会把 `autoEmptyTrash` 写入此列表。参见 [排除单项设置](../guides/plex.md#opting-out-of-one-setting)。 |

> **注意:** 最好通过仪表盘(Web UI)的登录流程配置 Plex;该流程会把 `plex_server_url` 和 `plex_token` 写回 `config.yml`。上述配置项仍可用于手动配置。

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg 可以为 [rex](../../rex/with-zurg.md) 提供内容。rex 是一个媒体服务器，供官方 Plex 应用使用，它会读取 zurg 中的每一个文件。

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | 从此 zurg 构建其库的 rex 的 URL，例如 `http://192.168.1.20:32400`。在仪表板的 Plex 登录中选择一个 rex 时，它会将此项设置为 rex 获取源的地址（其局域网或 Tailscale 地址，使用纯 HTTP），并且内容推送会在不重启的情况下开始；如果你想为 rex 提供内容而无需登录 Plex，可以手动设置。随后 zurg 会将其库推送到 rex：配置目录中的每个视频文件，使用 `rex_music` 配置的目录中的每个音频文件，以及使用 `rex_photos` 配置的目录中的漫画书，每个文件都包含其路径、大小、IMDb id 以及 ffprobe 读取的媒体详细信息。推送时机是库加载完成后、每隔 `rex_snapshot_every_hours` 一次，以及每当有版本被添加、分析、重命名、移动或删除时。rex 在 ffprobe 分析文件之前无法播放该文件，因此设置 `rex_url` 会强制开启 `auto_analyze_new_torrents`，无论该键如何设置；库加载完成后会分析库中的其余内容，之后每天分析一次。每次探测都会从持有该版本的账户读取，因此请保持目录范围较窄，并且如果你不希望从不观看的库消耗你的流量，请不要使用 `tags_*` 过滤器（只要使用其中任何一个，账户上的每个版本都会被分析）。刷新时还会在将新版本归档之前，通过 `dmm_api_key` 查找其 IMDb id（有关版本如何归档，请参阅 `dmm_api_key`）。\*arr 或 Bazarr 在 `__magic__` 中写入到视频旁边的字幕会随视频一起发送到 rex（参阅 [magic.md](../guides/magic.md)）。zurg 会告诉 rex 从哪里读取文件：其 WebDAV 地址为 `http://<address>:<port>/dav`，若已设置则附带 `username` 和 `password`。若 `host` 是单个地址，则地址即为 `host`。否则，地址是 zurg 连接 rex 时所使用的出口地址。在容器内，这是容器自身的地址，只有当 rex 与其运行在同一台 Linux 机器上时才能访问。在 Windows 或 macOS 上使用 Docker Desktop 时，请改为原生安装 zurg。在 Linux 上，如果 rex 运行在另一台机器上，请为 zurg 容器设置 `network_mode: host`。zurg 会记录 `rex reads zurg's files from <url>`，并在 rex 报告无法访问该地址时发出警告（需包含该检查的 rex nightly 版）。无法连接的 rex 会被重试，之后会被推送整个库；不会阻塞任何操作。当 `plex_server_url` 为同一个 rex 时，不会发送 Plex 扫描。每次快照之后以及每十分钟，zurg 会读取你在 rex 中为其版本所做的 Fix Matches，并将每个结果保存为该版本手动设置的 id，除非你之后在管理页面上设置了其他值；DMM 随后会据此归档该版本。若要为某个目录在 rex 中设置独立的库，请在其上设置 [`rex_shows`、`rex_movies`、`rex_music` 或 `rex_photos`](#directory-options)。如果你不运行 rex，请将 `rex_url` 留空。 |
| `rex_feed_token` | string | `""` | 仅适用于使用 `REX_FEED_TOKEN` 启动的 rex：相同的令牌，zurg 会在每次推送时发送它。对于未使用令牌启动的 rex，请将其留空。 |
| `rex_source` | string | `"zurg"` | rex 识别此 zurg 时使用的源名称。为每个向同一 rex 提供内容的 zurg 指定各自的名称。 |
| `rex_snapshot_every_hours` | int | `6` | 整个库重新推送到 rex 的频率，用于修复漏推送留下的问题。默认值适用于所有设置。 |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### 关注列表 {#watchlist}

把内容加入 Plex 观看列表后,zurg 就会去获取它。每个新的观看列表条目都会在你的索引器上搜索。Newznab 索引器返回 NZB,它会像 Sonarr 抓取或 Stremio 播放那样进入 Usenet 后端。三者共用同一套命名规则,因此能找到彼此抓取的内容,避免重复下载。Torznab 索引器返回种子,只有当对应的 debrid 账户已经缓存了该资源时,才会把它添加到 debrid 账户中。`prefer` 决定在同一分辨率的多个版本之间先尝试哪一类。电影只对应一个版本。剧集则按季获取,季包优先于单集。如果没有人发布某一季的季包,就回退到搜索结果中各集的单集资源,每集取最佳版本。只有在检查完对应版本并且 `remove_after_grab` 允许的情况下,条目才会从观看列表中移除。失败的条目会保留在列表中,并在 5、10、15 分钟后重试,然后是 1 小时后,之后重试间隔越来越长。如果某个标题连续失败两周,它会被暂停,直到你在获取页面中手动恢复。参见[持久化与恢复](../guides/acquisition.md#persistence-and-recovery)。

它需要一个 `plex_token` 和至少一个索引器。如果没有自己的列表,它会借用 Stremio 插件的列表。监控器通过 Plex 的云服务通信,所以不需要 `plex_server_url`。NZB 需要同一实例上的 `nzb` 或 `torbox_nzb` 提供程序。种子需要一个能接收它们的 debrid 账户。两者中满足其一即可。

每个选项都在配置页面的 **Plex Watchlist** 下，包括 indexer 列表。仪表盘写入的是这个配置块，而不是旧的扁平键。在这里把监控关掉时，`plex_watchlist_enabled` 也会一并清除，因为它会和开关做 OR 运算。`remove_after_grab` 和 `only_new_items` 需要重启才能生效。如果 `acquisition.sources` 中有 `type: plex_watchlist` 的条目，它会替代这个配置块中的开关、`check_every_secs`、`remove_after_grab` 和 `only_new_items`，即使该条目已禁用也是如此。所以如果有这个条目，就直接在条目上设置这些值。如果条目中省略它们，就会使用默认值，而不是这里的设置。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `enabled` | bool | `false` | 启动监控器。旧的 `plex_watchlist_enabled` 键仍然有效。 |
| `check_every_secs` | int | `60` | 多久去 Plex 的云服务轮询一次 watchlist。 |
| `indexers` | list | `[]` | 要搜索的索引器,每个都包含 `name`、`url`、`api_key`,以及可选的 `api_path` 和 `type`。`type: torznab` 表示种子索引器。不写则为 `newznab`。没有 `url` 或没有 `api_key` 的条目不会被搜索。在 `acquisition.indexers` 中,不需要密钥的 Torznab 索引器(例如 Zilean)可以不填 `api_key`,zurg 会在启动时列出它不搜索的条目。结构与 `stremio.indexers` 相同,当此列表为空时会整体借用 `stremio.indexers`。 |
| `prefer` | string | `"usenet"` | 当 NZB 和同分辨率的种子都可以用时,先尝试哪一种。分辨率优先,所以 2160p 的种子会排在 1080p 的 NZB 前面。`usenet` 表示先试 NZB,`torrents` 表示先试种子,`best` 则完全由排名决定。参见 [Newznab 和 Torznab](../guides/acquisition.md#newznab-and-torznab)。 |
| `max_size_gb` | int | `0` | 对于电影和单集,超过此大小的版本会被丢弃;对于季包,平均每集超过此大小的会被丢弃。`0` 表示不限制,所以 `best` 会选择完整光盘的 remux。zurg 还会在 NZB 本身再次检查大小,因此索引器没有给出大小或给错大小的帖子同样受此限制。索引器没有给出大小的种子则会被接受。 |
| `max_season_size_gb` | int | `0` | 对季包所含的每一季设置上限,按它标明的季数计算。`0` 表示不限制:只有在写了 `max_size_gb` 时,季包才按每集大小受限,因此长篇季的 remux 仍会计入。 |
| `quality` | string | `"best"` | 哪个版本胜出:`best`(先看分辨率,再看大小)、`4k`、`1080p`、`720p`(优先该分辨率,不行则退回 best)或 `smallest`。旧的 `watchlist_quality` 键仍然有效。这里只接受一个值;只有 `acquisition.quality` 接受列表(参见[获取来源](#acquisition-sources))。 |
| `remove_after_grab` | bool | `true` | zurg 为某个标题抓取的版本检查完毕后,将其从你的 Plex watchlist 中移除。如果该标题的版本已经在库中,则保留。Plex 不会保留已移除条目的记录,因此如果你想保留这份列表,请设为 `false`。 |
| `only_new_items` | bool | `true` | 首次运行时保留 watchlist 上已有的内容,只抓取之后新增的条目。设为 `false` 则会连已有列表一起处理。此设置对每个来源仅在其首次运行时生效一次。 |

`exclude_words` 在此代码块中没有副本。要让 `DV`、`HDR10+` 之类的词不被 watchlist 抓取，可以添加一个只包含 `exclude_words` 的 `acquisition:` 块，或者在仪表盘的配置页面中设置 **Exclude Words**，它会写入该块（`POST /config` 的键为 `acquisition_exclude_words`；`prefer_words` 对应 `acquisition_prefer_words`）。上面的所有设置仍然生效。参见 [按名称排除版本](../guides/acquisition.md#excluding-releases-by-name)。

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### 获取来源 {#acquisition-sources}

`acquisition.sources` 列出 zurg 为之获取内容的服务，每个都排在 [acquisition sources](../guides/acquisition.md) 中所述的共享队列上。搜索设置（`indexers`、`quality`、`prefer`、`max_size_gb`、`max_season_size_gb`）与 `sources` 并列位于 `acquisition:` 块中，未设置时回退到上方的 `watchlist:` 块。只有 `acquisition.quality` 还接受分辨率列表，例如 `[1080p, 4k]`：此时 DMM Wanted 列表上的每部电影和每集剧集都会在每个分辨率上各保留一份，而其他所有来源都取列表中最高的分辨率作为唯一的 `quality`。参见 [a copy at each of several resolutions](../guides/acquisition.md#a-copy-at-each-of-several-resolutions)。

该块还接受 `concurrency`（默认 `8`，取值 `1` 到 `200`），即同时搜索、检查和放置的标题数量，以及 `indexer_concurrency`（默认 `3`，取值 `1` 到 `16`），即同时发往单个索引器的调用数量；当索引器密钥被共用时，应将后者保持在较低水平。

`pause_while_streaming`（布尔值，默认 `false`）在 zurg 正在提供某部电影或剧集时，或在最后一次读取后的十秒内，不启动任何新的获取任务。已在运行的任务会继续完成。**需要重启。**参见 [pausing downloads while you watch](../guides/acquisition.md#pausing-downloads-while-you-watch)。

`best_first` 仅属于 `acquisition:` 块，默认关闭。开启后，`radarr` 或 `sonarr` 来源的首次抓取会遵循质量配置文件的偏好顺序：最佳的允许分辨率优先。达到或超过截止线的版本都算作截止线。当某个版本失败时，zurg 会沿配置文件向下移动。关闭时，电影会取允许版本中校验成本最低的那个；剧集则取 `quality` 排名最靠前的那个。升级过程随后再朝截止线推进。最佳版本更常是大型压缩包集，因此第一个文件往往到达得更晚。参见 [taking the profile's best first](../guides/acquisition.md#taking-the-profiles-best-first)。

`upgrades` 仅属于 `acquisition:` 块，默认开启；设为 `upgrades: false` 即可关闭。DMM Wanted 列表上的电影，如果其版本声明的分辨率低于 `quality` 所指向的分辨率，会保留在列表中，待有更好的版本发布时，zurg 会再去获取。若旧副本是 zurg 获取的（种子来自 zurg 添加到的账户，NZB 来自监视目录），则会被删除；若它原本就是你自己的，则保留。参见 [DMM Wanted 列表](../guides/acquisition.md#dmm-wanted-list)。

`exclude_dv_only`（布尔值，默认 `false`）会跳过[没有 HDR 标签的杜比视界版本](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr)。若要允许混合版本，请从 `exclude_words` 中移除 DV。

`exclude_disc_images`（布尔值，默认 `false`）会根据版本名称跳过[完整光盘](../guides/acquisition.md#excluding-full-discs)，并在抓取后检查所选文件。

`exclude_words`（列表，默认为空）同样存在，没有 watchlist 回退。版本名称中含有这些词之一的版本，无论来自哪个来源都不会被获取。匹配以整词为单位且不区分大小写，因此 `DV` 不会匹配 `DVDRip`。`DV`、`DoVi` 和 `Dolby Vision` 视为同一个词，`HDR10+` 与 `HDR10Plus` 也视为同一个词。`HDR10` 与 `HDR10+` 则是不同的词。不含任何字母或数字的条目会在启动时被拒绝。完整规则以及它们如何与 Radarr 和 Sonarr 配置文件结合，参见 [excluding releases by name](../guides/acquisition.md#excluding-releases-by-name)。

`require_words`（列表，默认为空）则相反：自动抓取只会接受版本名称中至少含有其中一个词的版本，匹配方式相同。若只想要 remux，可设置 `require_words: [REMUX]`。它还会关闭电影的 stream 回退。仪表板上的 **Require Words** 会从下一次搜索起生效，无需重启。参见 [requiring words in release names](../guides/acquisition.md#requiring-words-in-release-names)。

`prefer_words`（列表，默认为空）与之并列，匹配方式相同，同样没有 watchlist 回退。版本名称中含有这些词之一（例如某个发布组）的版本，会排在同一分辨率的版本之首，先按第一个词、再按第二个词排序。它永远不会越过分辨率的优先级；若没有任何版本含有这些词，zurg 仍会取它原本会取的版本。参见 [preferring releases by name](../guides/acquisition.md#preferring-releases-by-name)。

`rank_groups`（布尔值，默认 `true`）会根据其发布组版本通常的质量，按 [TRaSH Guides](https://trash-guides.info/) 的分级对同一分辨率的版本排序：Tier 01 的发布组排在最前，TRaSH 列为低质量的发布组排在最后。它排在 `prefer_words` 之后；对于 Usenet，则排在更便宜的下载之后；并且永远不会把版本排到更好的分辨率之前。`check_streams`（布尔值，默认 `true`）会读取版本的 stream，并在其内容与名称相矛盾时将其剔除，例如名称标注 HDR 但画面是 8 位，或名称标注无损音频但实际只有 AC-3。将其中任一项设为 `false` 即可关闭该项。`rank_groups` 在 `quality: smallest` 时不生效，对于 `radarr` 和 `sonarr` 来源也不生效，因为它们的配置文件自己负责排序；`check_streams` 则适用于所有来源。参见 [ranking releases by group](../guides/acquisition.md#ranking-releases-by-group) 和 [releases that are not what their names say](../guides/acquisition.md#releases-that-are-not-what-their-names-say)。

`report_history`（布尔值，默认 `true`）会把每个 wanted 标题的处理情况告知 DMM 的 Wanted 列表：zurg 取走的每个版本、它获取或尝试过并因某种原因放弃的每个版本及其原因，以及对于剧集，它拥有和缺少哪些已播出的集。上报的内容包括版本名称、大小、发布日期、种子哈希，以及每个 NZB 的 SHA-256，绝不包括索引器名称、链接、账户名称或路径。`upload_nzbs`（布尔值，默认 `true`）会在 DMM 请求时，把 zurg 从你的某个索引器获取的 NZB 发送给 DMM，发送前会去除除文件、其 article 和密码以外的所有内容。参见 [what zurg tells DMM](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title)。

`youtube`（默认关闭）可以为 DMM Wanted 列表中没有任何索引器收录的电影，从其制片公司自己的 YouTube 上传内容进行串流。配置项包括：`cookies`（已登录账户的 cookies 文件，必填）、`ytdlp_binary`（默认 `yt-dlp`）、`js_runtime`（默认 `node`）、`channels`（频道 ID；默认为菲律宾制片公司的频道）以及 `searches_per_hour`（默认 20）。在启动时读取。参见 [streaming a film from YouTube](../guides/acquisition.md#streaming-a-film-from-youtube)。

将 `acquisition.max_nzb_age_days` 设为一个正的天数，即可在获取前跳过超出你保留期限的 Usenet 帖子。默认值（`0`）表示不设限制。没有已知发布日期的种子和 NZB 仍然符合条件。

`audio_languages` 和 `subtitle_languages`（列表，默认为空）同样存在，没有 watchlist 回退。只有当某个版本含有列出语言之一的音轨或字幕轨时才会被获取，判断依据是其 stream 而非名称，且列表中靠前的语言优先。可以填写 ISO 639 代码（`en`、`eng`、`de`、`ger`），对于特定配音可加子标签（`es-419` 拉美西班牙语、`es-ES` 卡斯蒂利亚西班牙语、`pt-BR`、`fr-CA`、`yue` 粤语、`zh-Hant` 繁体中文），或填写 `original`，表示 TMDB 所记载的作品原始语言，此项需要 `dmm_api_key`。`audio_or_subtitles: true`（默认 false）表示只要满足音频或字幕之一即可，而不必两者都满足。默认情况下，未知语言会被放行。设置 `strict_languages: true` 则要求抓取后每个已探测的主视频都必须确认匹配；若无法探测视频，则拒绝该次抓取。参见 [choosing by audio and subtitle language](../guides/acquisition.md#choosing-by-audio-and-subtitle-language)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `name` | string | 必填 | 字母、数字、`_` 和 `-`，且唯一。用于标识该来源已保存的队列，因此请保持稳定。 |
| `type` | string | 必填 | `plex_watchlist`、`dmm`、`seerr`、`radarr` 或 `sonarr`。`dmm` 即你的 [DMM Wanted 列表](../guides/acquisition.md#dmm-wanted-list)，使用 `dmm_api_key` 读取，只要设置了该密钥就会以 `dmm-wanted` 的名称添加；若要关闭，请写入 `enabled: false`。最多只能有一个。 |
| `enabled` | bool | `false` | 已禁用的来源会保留在文件中，但不会被轮询。已禁用的 `radarr` 或 `sonarr` 来源仍会被只读地读取，供管理页面的[重复视图](../guides/acquisition.md#finding-duplicate-releases)使用；若同时设置了其 `url` 和 `api_key`，zurg 会向它询问它如何从 zurg 的下载客户端端点导入，而不会做其他事情；参见 [checking an \*arr that only uses zurg as its download client](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client)。 |
| `check_every_secs` | int | `60` | 轮询该来源的频率。 |
| `url` | string | | `seerr`、`radarr` 和 `sonarr`：服务的 HTTP(S) 基础 URL，不含凭据、查询参数或片段。可接受带 URL 基础路径（URL base）的地址，以及末尾的 `/api/v1`（Seerr）或 `/api/v3`（Radarr、Sonarr）。 |
| `api_key` | string | | `seerr`、`radarr` 和 `sonarr`：服务的 API 密钥。以请求头发送，绝不出现在 URL 中，并会在共享的日志和配置中被隐去。 |
| `library_path` | string | `mount_path` + `/__magic__` | 仅 `radarr` 和 `sonarr`：\*arr 看到 zurg `__magic__` 目录的位置，例如将 zurg 挂载在 `/data/zurg` 的容器应填写 `/data/zurg/__magic__`。位于其下的电影或剧集文件夹会被放到 `__magic__` 内相同的相对路径下；位于其他位置的文件夹则会被跳过。必须是绝对路径；Windows 路径如 `Z:\__magic__` 也可接受。zurg 还会将它与 \*arr 看到的 zurg 下载客户端下载文件夹的位置进行比较，并在布局会导致导入变成复制时给出提示；参见 [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)。 |
| `remove_after_grab` | bool | `true` | 仅 `plex_watchlist`；对 `seerr`、`radarr` 和 `sonarr` 无效。 |
| `only_new_items` | bool | `true` | 仅 `plex_watchlist`；对 `seerr`、`radarr` 和 `sonarr` 无效，因为它们的 wanted 条目始终需要处理。 |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Plex 库维护（仅限同一主机） {#plex-library-maintenance-same-host-only}

这些功能需要 Plex 与 zurg 安装在同一台机器上,因为它们会直接读取 Plex 的数据库文件。`plex_server_url` 常常指向另一台主机或容器,而且没有任何 HTTP 接口能交出这个文件,所以它们由一个明确的路径驱动,在你设置路径之前保持关闭。

zurg 只通过只读句柄**读取**这个数据库。它从不写入数据库,也从不停止 Plex。它唯一创建的文件是位于自己 `data/plex-backups/` 目录中的快照,绝不会写到 Plex 的目录里。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `plex_database_path` | string | `""` | `com.plexapp.plugins.library.db` 的完整路径。留空则关闭本节的所有功能。当 Plex 服务器是 rex 时,zurg 不会创建快照,也不会运行回收站清理,因为 rex 没有这样的数据库。 |
| `plex_sqlite_binary` | string | Plex 的默认安装位置:Linux 为 `/usr/lib/plexmediaserver/Plex SQLite`,macOS 为 `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite`,Windows 为 `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` | Plex 自带一个定制版的 SQLite。标准的 `sqlite3` 可能无法打开这个数据库,甚至会损坏它。 |
| `plex_backups_keep` | int | `5` | 保留的快照数量。每个快照都与整个数据库一样大。显式设为 `0` 时只观察,从不创建快照。 |
| `plex_backups_every_mins` | int | `15` | 两次快照之间的最短间隔,避免一个反复崩溃重启的 zurg 每次重启都复制数据库。 |
| `plex_trash_sweep_every_mins` | int | 未设置(见下方说明) | 多久清理一次 Plex 中那些文件已从挂载点消失的条目。保持未设置时由 zurg 自行决定:当没有其他程序在清空 Plex 的回收站时,每 60 分钟运行一次删除;当 Plex 自己仍在清空时,则让位不执行。显式设为 `0` 会关闭 zurg 自己的删除,把回收站交给你自行处理(仪表盘中,未设置显示为空的 **Auto** 字段,`0` 则显示为 `0`);负值会完全关闭清理,包括修复部分。`0` **不会**把 Plex 自身的回收站清空权交还给 Plex,那由 `plex_settings_ignore` 以及仪表盘中的 **Let Plex Empty Its Own Trash** 开关控制。参见 [谁来清空回收站](../guides/plex.md#who-empties-the-trash)。 |
| `plex_trash_sweep_max_items` | int | `50` | 一次清理最多可删除的条目数。超过此数量时,清理会中止,且不删除任何内容。 |
| `plex_trash_sweep_max_percent` | int | `10` | 一次清理从某个 Plex 库中最多可删除的比例,以该库中电影和剧集(包括已在回收站中的)的百分比计算,向上取整,因此拥有两个或更多条目的库至少可以删除一个。超出配额的库,或其中所有条目都可删除的库(包括只有一个条目的库),本次清理会保留其全部条目,其他库则正常执行。 |
| `plex_trash_sweep_min_age_days` | int | `14` | 条目在可被清理之前保留红色回收站图标的时长,这是针对 zurg 没有判定结果的条目的后备规则。zurg 确知已永久失效的版本会立即删除,不必等待;仍在修复中的版本无论时长如何都会保留。显式设为 `0` 时,在其他保护条件满足后立即删除。 |

**为什么要做快照**:Plex 本身已经每晚自动备份,但危险在于 Plex 正在扫描时挂载点被扰乱,这可能在几秒内清空整个库。每晚的备份在那一刻可能已经过时 24 小时;而在 zurg 触碰挂载点之前刚刚拍下的快照,只是几秒钟前的状态。

#### 回收站清理永远不会删除的内容 {#what-the-trash-sweep-will-never-remove}

Plex 的回收站并不是一份可以放心删除的清单，它只是一份候选名单，其中很大一部分是错的：

- **仍然有文件的条目。** 只要一部电影的某个版本消失，Plex 就会把整部电影标记为已删除，因此回收站里的条目经常还有能正常播放的版本。清理程序会改为删除那个幻影版本，这样条目就会连同合集、海报、观看状态和 `added_at` 一起从回收站里恢复出来。如果这一修复因任何原因失败，该条目会**被保留**，它会留在你的库里，并带着回收站图标。它永远不会被删除。
- **剧集或季的分集仍然存在的剧集或季。** 这些条目本身没有任何文件，所以挂载点的任何状况都不能成为删除它们的理由。
- **在删除前，清理程序没有逐个确认其文件已丢失的任何条目。**

删除是逐个条目进行的，而不是使用 Plex 自带的 `emptyTrash`。`emptyTrash` 是针对整个媒体库分区的，它会把上面所有这些条目一并清掉，而这恰恰是清理程序绝对不能做的事。

#### 不在 zurg 挂载上的媒体库 {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` 是整个 Plex 服务器共用的一个设置,所以为 zurg 挂载点关掉它,也会让服务器上其他所有资料库停止清空回收站,包括本地磁盘或 NAS 上的资料库。逐项清理无法接管这些资料库:zurg 无法保证另一块磁盘上的文件是否真的已经删除。

因此,只要清理程序会删除条目(`plex_trash_sweep_every_mins` 未设置且 zurg 保持 `autoEmptyTrash` 关闭,或设置为大于 `0`),每一轮都会对每个回收站里有内容、且**不在 `mount_path` 上、上方或下方任何位置**的资料库分区,调用 Plex 自带的 **Empty Trash**。这样就把这些分区在 zurg 出现之前由 `autoEmptyTrash` 负责的清空工作还给它们。这一步与清理的其他部分遵循相同的保护条件:Plex 正在扫描时不执行(执行前会再次确认),并且只在数据库快照之后进行。遇到以下情况,该分区本轮会被跳过:

- 它的某个文件夹无法列出,或列出结果为空,这通常就是磁盘没有挂载的表现;
- 回收站里某个条目仍有一个可以读取的文件,或是 zurg 无法读取的文件;
- 它的某个文件夹位于另一个 zurg 实例的挂载点上(该文件夹或其上层存在 `version.txt`),由那个实例自行保护。

对于另一块磁盘上的条目,zurg 绝不会根据自己的文件检查结果逐个删除。**混合分区**指的是既有位置在 zurg 挂载点上、又有位置在其他地方的分区,它仍交由逐项清理处理,因此其他磁盘上的条目会留在回收站里。请为该磁盘单独建一个资料库,或手动清空回收站。`plex_trash_sweep_max_items`、`plex_trash_sweep_max_percent` 和 `plex_trash_sweep_min_age_days` 只适用于逐项清理;Plex 自带的 Empty Trash 会一次清空整个分区的回收站,并且没有时间限制。zurg 会按 Plex 保存的路径读取每个文件夹,因此如果 Plex 运行在容器中,而容器内看到的路径与 zurg 不同,这些分区将被跳过。只会清空电影和剧集分区。

#### zurg 已经知道文件是否会回来 {#zurg-already-knows-whether-it-is-coming-back}

对于每个缺失的文件，清理程序会先询问 zurg 自己的修复状态，然后才去看时间限制。

| zurg 的判定 | 清理程序的处理 |
|---|---|
| 文件仍然可以读取（过滤器把它从挂载中隐藏了） | 回退到时间窗口 |
| 已损坏，且修复尚未放弃 | **保留该条目**，无论修复需要多长时间 |
| 已损坏，且原因永久无法修复（infringing、invalid、not allowed 等） | **立即删除**，等待也无法让它恢复 |
| 没有判定结果，即种子已完全离开账户，或路径无法解析 | 回退到时间窗口 |

一个包含多个版本的条目会作为整体来判断：只要有一个版本仍在修复中，就保留整个条目；只有当所有版本都确定失效时，该条目才会被视为失效。查询失败绝不能作为删除的理由。zurg 无法确认的任何内容，都照旧交由下面的时间窗口处理。

#### 回收站图标代表状态，所以删除要等待 {#the-trash-icon-is-a-status-so-removal-waits}

Plex 有三种状态，其中只有中间那种会以问题的形式显示出来：

| 状态 | 你看到的内容 |
|---|---|
| 正常 | 一个正常的条目，可以播放 |
| **已回收（Trashed）** | 条目**仍在你的库中，也仍被计数**，显示为灰色，并带有**红色垃圾桶图标**，无法播放 |
| 已清除（Purged） | 什么都没有，条目已从 Plex 中彻底删除 |

垃圾桶图标是你唯一能看到内容已丢失的提示。而清除条目会连这个提示一起去掉：条目不再明显损坏，而是直接消失。因此，zurg 没有判定结果的条目会保留在库中，直到它带着这个图标满 `plex_trash_sweep_min_age_days` 天。这段时间就是你发现它并重新获取的机会；过了这段时间仍然损坏的，才是值得清理的垃圾。

它还是上限和挂载探测之外的第三道安全防线。挂载的临时故障通常会在这段时间结束前自行恢复。

宽限期**只针对删除**。修复会把一个可播放的条目放回库中，所以无论如何都会在下一次扫描时进行，不必等待。否则，一个已经正常工作的条目会无缘无故地继续带着垃圾桶图标。

以上这些状态都不会影响文件。文件早已从挂载点消失，这正是产生墓碑记录的原因。而且，你的 debrid 账户中的任何内容都不会被删除。

#### 何时拒绝运行 {#when-it-refuses-to-run}

- zurg 没有管理 rclone（`rclone_enabled: false`）——它无法为一个不归它管的挂载点作证，所以"文件不见了"并不说明什么。
- rclone 没有在运行，或者挂载点读不出数据。探测会打开并读取一个文件，而不是调用 `stat`，因为 `stat` 的结果来自 rclone 的目录缓存，即使读取早已失效，它仍然会成功。
- Plex 正在扫描。扫描进行中时，它仍在判断哪些文件缺失。
- 会超出上限。这一点最重要：**挂载点返回空结果但仍可读取，会通过所有其他检查**，并让整个库看起来像被删光了。超过 `plex_trash_sweep_max_items` 会直接中止整次清理，一个文件都不删。如果某个库中可删除条目超过 `plex_trash_sweep_max_percent` 所占的份额，或者其中每个条目都可删除，那么本次清理会保留该库的所有条目，同时继续清理其他库。无论哪种情况，日志都会写明原因。

在删除任何内容之前会先拍摄一次快照，快照失败则会中止清理。

> **关闭此功能：** 设置 `plex_trash_sweep_every_mins: 0`（删除该键并不等同于此，此时 zurg 会根据 Plex 是否自行清空回收站来决定）。修改后需要重启 zurg。这只会关闭 zurg 的删除操作。如果想让 Plex 重新自行清空回收站，请使用仪表板上的 **Let Plex Empty Its Own Trash** 开关，或者把 `autoEmptyTrash` 列入 `plex_settings_ignore`。

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

这个路径是 Linux 安装包保存数据库的位置。在 macOS 和 Windows 上请写出完整路径，因为 zurg 不会展开 `~` 或 `%LOCALAPPDATA%`。`plex_sqlite_binary` 已默认为各系统上 Plex 的安装位置。

| Plex 所在系统 | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

在 YAML 中，Windows 路径请用单引号括起来，这样其中的反斜杠会保持原样。

> **相关的 Plex 设置（不在 zurg 内）：** 请关闭 Plex 的 *Settings → Library → Empty trash automatically after every scan*。Plex 默认开启此项，但在 zurg 挂载点上并不安全：如果一次扫描遇到暂时不可读的挂载点，它会永久删除该库，而不是把内容放入回收站，等挂载点恢复后内容本可以再次出现。在默认的 `guard` 策略下，zurg 会自行关闭此项，并在仪表板和日志中说明。如果你的文件会在库文件夹之间移动，需要恢复这项清理，可以在配置页面打开 **Let Plex Empty Its Own Trash** 开关把它交还给 Plex，风险自负。

### 其他集成 {#other-integrations}

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `jellyfin_server_url` | string | `""` | 你的 Jellyfin 服务器地址。开启后,zurg 检测到变化时会通知它刷新媒体库。示例:`http://localhost:8096` |
| `jellyfin_token` | string | `""` | 用于身份验证的 Jellyfin API 令牌。 |
| `emby_server_url` | string | `""` | 你的 Emby 服务器地址。开启后,zurg 检测到变化时会通知它刷新媒体库。示例:`http://localhost:8096` |
| `emby_token` | string | `""` | 用于身份验证的 Emby API 令牌。 |
| `dmm_api_key` | string | `""` | 你的 DMM API 密钥,赞助后 [gatekeeper](https://gatekeeper.debridmediamanager.com/) 会显示给你。zurg 用它为没有 IMDb id(或只有 OpenSubtitles 的未找到标记)的版本补上 IMDb id,按证据从最精确到最不精确依次尝试:[acquisition](../guides/acquisition.md) 抓取该版本时对应的标题(同时保留它的 TMDB 和 TVDB id)、版本名中的 `imdb-tt…` 标签(这两项即使没有密钥也会读取)、DMM 对该版本精确哈希的映射(每个请求 500 个哈希),然后是 DMM 对版本名的识别(即其媒体库页面使用的结果,每个请求 500 个名称)。Usenet 版本仅通过名称识别。DMM 无法识别名称的版本保持空 id,以便 Plex 匹配器仍可补全。zurg 自行设置的 id(不是手动设置,也不是来自抓取)每周与 DMM 对该版本精确哈希的映射比对一次(在启动时以及每十分钟的放置流程中进行)。如果 DMM 给出的答案指向另一个标题,并且 DMM 的放置结果显示该答案可靠,则采用它:DMM 给出该答案的标题并将其放置为本身,且旧 id 也放置为同一标题(单集的 id 放置为其所属剧集),或者版本名称放置为该答案且与旧 id 同类,同时旧 id 放置为其本身,并且两者并非相隔一年的同名标题。否则保留该 id,因此版本不会被误移到同名的翻拍、重启版或电影上,也不会从剧集 id 变为某一篇章(arc)的 id,或从电影 id 变为剧集 id。DMM 的映射会参考其用户的保留和丢弃判定,因此最初猜错的 id 会在 DMM 掌握更多信息后被纠正。acquisition 抓取的版本也会仅凭名称向 DMM 查询:如果 DMM 给出的标题与抓取时所用的标题不同,且两者既不都是电影,也不是同名标题,zurg 会为该版本分配 DMM 给出的 id,并按该标题放置。使用赞助密钥时,分析过程还会向 DMM 请求其他 zurg 已为该版本哈希共享的媒体详情,对路径和大小都匹配的每个文件直接采用这些详情,而不再用 ffprobe 下载分析。只有使用赞助密钥时,zurg 才会共享并复用 Usenet 文件和压缩包成员的探测结果。它会发送原始基础文件名、精确解码后的大小、流信息和内容键,但不发送播放 URL 和自定义名称。内容键对于种子压缩包是种子信息哈希,对于 Usenet 则是第一篇文章 Message-ID 的哈希。Usenet 压缩包使用第一卷的内容键。DMM 会为每个内容键和大小保留第一个结果。zurg 每个请求最多批量发送 100 个探测,每分钟最多发送六个请求。设置了 `rex_url` 或 `magic.placement` 后,zurg 还会请求 DMM 为每个版本进行放置,每个请求 100 个版本:包括它是电影还是剧集、电影或剧集的 IMDb 和 TMDB id(剧集还包括 TVDB id)、每个视频对应的 TMDB 季和集,以及单集的 TMDB id,并在 DMM 知道的情况下附带其 TVDB id(TVDB 没有时则为其 IMDb id),rex 正是靠这些在 Plex 中找到对应剧集。Torrent Manager 会显示每个版本的放置情况,并提供"Place again"按钮;未放置的版本会列在其"Unplaced"筛选下,其中的 **Hold 5s: Place N Visible Again** 会在后台一次性重新对所有显示的版本发起放置请求。该处和仪表盘上的进度条会在放置流程运行时统计已放置、未放置和等待中的版本数。设置了 `rex_url` 后,zurg 会随每个文件把放置信息发送给 rex,这样 rex 就能按 TMDB 的结果归档剧集,而不必从文件名中读取编号。刷新时新增的版本会在归档前先完成放置,并在同一分钟内等待其 id 返回;每个放置请求最多等待 10 秒,若版本很大则按每个文件 25 毫秒计算,以免数百集中的某一集被提前中断。启动时会放置媒体库中的其余版本,此后每十分钟 zurg 会放置发生变化的版本,包括新增版本:例如某个版本被匹配到了其他 id,或其账户对其进行了重命名,或其中包含 DMM 未曾查询过的文件(比如你重命名过的文件)。DMM 无法识别名称的版本,或无法为其中视频编号的版本,会在一天后再次查询。视频位于压缩包内的版本,会由压缩包成员进行放置:在正在运行的解析器列出压缩包集合之前,未显示视频的版本不会被查询,并保留其现有放置结果;在 Usenet 上,zurg 会在后台列出此类集合,包括旧版解析器列出但未识别出视频的集合。两者(`rex_url` 和 `magic.placement`)都未设置时,则不进行放置,Torrent Manager 的放置列会明确说明这一点。如果没有此密钥,或 DMM 拒绝了它,zurg 会根据版本名称自行放置:标题通过 DMM 的公开标题搜索获得,每个标题搜索一次,每秒最多一次搜索;剧集的季和集则从文件名(`S01E02`、`1x02`)中读取。它找到的标题比 DMM 少,并且按文件名给出的编号处理剧集,而不是按 TMDB 的编号,因此对于动画和长篇剧集会有差异。你设置为版本 External ID 的 IMDb id 会直接作为标题使用,而不再进行搜索。没有年份、集数或画质信息来结束标题的名称不会被搜索,放置失败的名称也不会被再次搜索。被拒绝的密钥会在一天后重试;DMM 接受后,DMM 会重新放置这些版本。普通的种子快照,以及 Plex 匹配器找到的哈希与 IMDb id 对,无论是否有此密钥都会发送给 DMM;如已配置密钥,则会一并附上。该密钥还会读取你的 [DMM Wanted 列表](../guides/acquisition.md#dmm-wanted-list) 并获取其中的内容;当任何地方都未配置索引器时,acquisition 会搜索 DMM 自有的 Usenet 和种子索引器。 |

对于视频文件名各自带有年份且没有明确集数标记的电影合集,rex 放置时会根据每部电影自己的文件名来识别,而不是把合集中第一部电影的 ID 套给所有文件。现有的整版本放置结果会由常规放置流程重新检查;无需删除或重新添加种子。如果没有赞助密钥,每部电影使用与普通电影相同的精确标题/年份搜索,因此搜索结果中找不到的电影会保持未识别状态,而不会借用其他电影的 ID。

完整的蓝光光盘翻录若作为一部电影放置(即包含 `BDMV/STREAM` 文件夹及其中的 `.m2ts` 流),会以该电影的身份发送给 rex 一次:当某个流承载了版本视频的至少一半时,(与 `__movies__` 的归档方式一致),该流即为电影本身,其余流则作为其附加内容(`kind: extra`,`extra_type: other`),这样 rex 只显示一部电影,并将它们作为片段展示,而不是每个流一行。若光盘将电影切分为许多短片段、一包多部电影,或一部电影分为两到三个部分,则仍按原方式处理。

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. 播放与文件结构 {#3-playback--file-structure}

控制你的媒体服务器能看到哪些文件，以及内容如何进行流式传输。

### 流媒体模式 {#streaming-mode}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `disable_stream_proxy` | bool | `false` | 设为 true 时,**挂载**读取会重定向到账户自身的下载 URL,而不是经由 zurg 代理。客户端必须能直接访问提供商。**TorBox 的 URL 包含完整的 API 密钥:只对你愿意把该密钥交给的客户端开启。**对于本地拼接的数据(例如 Usenet)此项无效。 |
| `redirect_providers` | list | `[]` | 与上面相同的重定向,但仅针对列出的提供商。每个条目可以是提供商类型(`torbox`、`realdebrid`、`alldebrid`、`premiumize`、`debridlink`、`offcloud`)或账户的 `name`,其余提供商仍走代理。Real-Debrid 会标记同时从多个地址打开链接的账户,因此共享挂载可以代理 Real-Debrid,同时把 TorBox 链接交给客户端。TorBox 链接携带账户的 API 密钥,因此收到重定向的客户端会拿到该密钥;只把 TorBox 链接交给你愿意提供密钥的客户端。按类型指定时会覆盖该类型的所有账户,没有 `name` 的账户以其类型命名,因此 `[realdebrid]` 会重定向所有 Real-Debrid 账户。`disable_stream_proxy: true` 无论如何都会重定向所有提供商,本地提供的后端永远不会被重定向。与 `disable_stream_proxy` 一样,它只影响挂载读取:`.strm` 始终返回提供商自己的链接,因此通过 `.strm` 文件提供的库不会受其影响(参见[`disable_stream_proxy` 的作用范围与例外](#what-disable_stream_proxy-does-and-does-not-reach))。 |
| `serve_strm_files` | bool | `false` | 设为 true 时,zurg 在 WebDAV 挂载中用 `.strm` 文件代替实际的视频文件。Jellyfin、Emby 和 Kodi 通过读取 `.strm` 文件获取流媒体 URL。Plex 的电影和剧集库根本不会播放 `.strm` 文件,因此为 Plex 请保持关闭,并让其库指向挂载的视频文件,最好是 `__magic__/__movies__` 和 `__magic__/__shows__`,[`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) 会把文件整理成 Plex 能识别的名称。**重要:**开启后,实际的视频文件会被隐藏,并替换为 `.strm` 条目。 |
| `save_strm_files` | bool | `false` | 设为 true 时,zurg 会把 `.strm` 文件写入与 zurg 可执行文件同目录下的 `strm/` 目录。适用于希望在磁盘上保留 STRM 文件的场景(例如手动导入媒体服务器)。文件内的 URL 使用 `base_url`。只有播放器能打开的文件才会生成 `.strm`,即识别出的视频和音频,加上 `addl_playable_extensions` 指定的扩展名,因此字幕、海报、NFO 和 PAR2 分卷不会被导出。旧版本写入的此类文件会在下次遍历发布内容时被删除。如果 `base_url` 变更,或旧版本写入的 `.strm` 中的 URL 与当前不符,该文件会在下次启动时原地重写;在仪表盘中修改 `base_url` 时则会立即重写。已经匹配的文件不会被改动,因此媒体服务器不会在每次扫描时重新读取整个文件夹。 |
| `strm_placed_names` | bool | `false` | 与 `save_strm_files`、`magic.placement` 和赞助者的 `dmm_api_key` 一起使用时,还会为 [`__magic__` 按标题整理的](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)每个发布内容保存一个 `.strm`,使用其被整理后的名称,并在旁边附带 `.nfo`:`strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` 以及 `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm`(启用 `magic.anime` 时还有 `__anime__`)。Jellyfin 或 Emby 的电影库请指向 `strm/__magic__/__movies__`,剧集库指向 `strm/__magic__/__shows__`,而不是整个 `strm/`,因为后者还包含每个以原始名称保存的发布内容。每个 `.strm` 保存的 URL 与按发布名称保存的那个相同,并且目录结构跟随整理后的文件夹:重新整理的标题会移动,更好的发布内容会接管名称,通过挂载删除的文件或其发布内容已离开库的文件会失去对应的 `.strm`,空文件夹也会被删除。未被整理的内容只保留在按发布名称命名的文件夹中。媒体服务器保存在这里的文件(海报、它自己的 `.nfo`)不会被改动。关闭此项,或 `magic.placement` 或该键不存在时,该目录树会在下次启动时被删除。同一部电影或剧集的两个发布内容只对应一个 `.strm`,即较好的那个发布内容,与 `__magic__` 中的规则一致。 |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**共享 debrid 播放时,请保持挂载读取为代理(默认设置)。** Real-Debrid 会追踪每个下载者的公网 IP;即使下载成功,同一账户从多个 IP 使用也会触发共享警告。请让该账户的所有使用都保持在同一个公网 IP 上,包括服务器探测和转换,而不仅仅是播放器的下载。TorBox 下载 URL 在 `?token=` 中包含完整的 API 密钥,因此重定向会让每个客户端和共享用户都获得账户访问权限,包括删除权限;播放器日志和浏览器历史记录可能会保留该密钥。不要把 TorBox 链接交给不受信任的客户端。

这些风险同时适用于 `disable_stream_proxy: true` 的挂载重定向和 `/strm/` 重定向。保持 `disable_stream_proxy: false` **并不会**让 `.strm` 播放变为代理,也不会让远程共享变得安全。

#### `disable_stream_proxy` 的作用范围与不作用的范围 {#what-disable_stream_proxy-does-and-does-not-reach}

它控制的是挂载(mount),不会影响任何后端上的 `/strm/` 端点:

| 读取途径 | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| 挂载,proxy 开启(默认) | 经 zurg 代理 | 经代理 |
| 挂载,proxy 关闭 | `302` 跳转到账户的 URL | 经代理,因为不存在可跳转的 URL |
| `.strm` 文件,无论哪个设置 | `307` 跳转到账户的 URL | 经代理 |

播放器打开 `.strm` 时,并不与 zurg 建立会话,因此该端点只能把一个播放器自己能够获取的 URL 交给它。开启 proxy 并不会让这类流量重新经过 zurg。值得注意的后果是:通过 `.strm` 文件发起的读取不会有带宽统计、流播放中途切换到其他账户的故障转移,也没有失效链接检测,而挂载读取这些都有。因此,一个主要通过 `.strm` 提供的库,无论如何设置,`disable_stream_proxy` 几乎都不会产生影响。

`serve_strm_files` 和 `disable_stream_proxy` 是相互独立的,旧版本的这一页说法有误。`.strm` 在任何串流决策之前就会以文本形式提供,因此两者可以同时开启。不过,在 `serve_strm_files` 开启的情况下,每次播放都会走 `/strm/` 端点,也就是上表中 `disable_stream_proxy` 不起作用的那一行。

读取挂载的 `.strm` 时,zurg 会先检查生成的文件名。例如,即使同一文件夹中还有 `Interview 2.mkv`,`Interview.strm` 也会打开 `Interview.mkv`。使用完整媒体文件名或较短前缀的旧链接,只要能唯一对应一个文件,仍然有效。如果两个文件生成了相同的链接名称,请在打开链接之前为其中一个设置不同的名称。

### 文件过滤与检测 {#file-filtering--detection}

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | zurg 除了内置的视频/音频格式外，还会把这些扩展名的文件当作可播放的媒体。仪表盘会自动统一扩展名的点号、引号和大小写。如果你想让 `m3u` 或 `cbz` 之类的文件可见并可选择，就把它们加进来。 |
| `force_select_playable_files` | bool | `false` | 设为 true 时，zurg 会自动选中种子里所有可播放的文件，即使一开始没有选中。内置视频扩展名和 `addl_playable_extensions` 都适用。如果种子里有你想访问但没被选中的视频文件，这个选项很有用。 |
| `delete_torrent_if_extensions_found` | list | `[]` | 只要种子里有任何一个文件的扩展名在这个列表里，整个种子都会从 RD 删除。适合用来自动清理含有不需要内容的种子，比如 `.rar` 压缩包（不包括 RD 解压出来的）或 `.zipx` 文件。 |
| `stream_compressed_archives` | bool | `true` | 读取压缩包里的文件时，边读边解码并播放。解码器只会在内存中保留一个有限的窗口。设为 `false` 则和旧版本一样，拒绝处理压缩包。 |

内置的可播放格式有 `.avi`、`.flv`、`.m2ts`、`.m4v`、`.mkv`、`.mov`、`.mp4`、`.mpg`、`.mpeg`、`.ts`、`.webm`、`.wmv`、`.mp3`、`.flac`、`.m4a` 和 `.m4b`。

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### 元数据与命名 {#metadata--naming}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `retain_folder_name_extension` | bool | `false` | **已弃用，之后会移除。** 设为 true 时，文件夹名就是账户里的 `Name`，原样保留，包括扩展名。而不是用 `OriginalName`，并去掉末尾的 `.mp4` 和 `.mkv`。它只对 `Name` 包含 `OriginalName` 作为子串的情况生效，其他情况下仍然会去掉。`retain_rd_torrent_name` 会先被检查，并完全覆盖它。 |
| `retain_rd_torrent_name` | bool | `false` | **已弃用，之后会移除。** 设为 true 时，文件夹名是账户的 `Name`（Real-Debrid 的 `filename`）。设为 false 时用 `OriginalName`（`original_filename`），也就是种子本身声明的名字。这点对只选了一个文件的种子包很重要：Real-Debrid 会把 `filename` 缩成那个文件自己的 basename，而 `original_filename` 仍然是种子包的名字，所以 **`false` 得到的是种子包的名字，`true` 得到的是单个文件的名字**。 |
| `ignore_renames` | bool | `false` | 设为 true 时，zurg 会忽略种子中的所有重命名元数据，直接使用原始文件名。如果重命名的文件导致媒体服务器匹配出问题，就开启这个选项。不是已弃用的选项。 |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

两个已弃用的开关都以 `Name` 作为库的索引键，而这个字段会被账户在 zurg 底下改写；默认值则以种子声明的名字作为索引键，账户不会动它。无论设置哪一个，启动时都会记录一条警告。如果实例前面接的是 Sonarr 或 Radarr（即有 `sabnzbd:` 或 `qbittorrent:` 块），那么只有默认值才是正确的，因为访问密钥在导入后变动，会导致这个版本丢失。本版本的行为没有变化：没有人的文件夹名会变动。`docs/naming.txt` 是完整的命名规则。

### 挂载写入 {#mount-writes}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `dav_allow_rename` | bool | `true` | 为 false 时，通过挂载点发起的 WebDAV MOVE 会被拒绝并返回 403。默认开启：重命名种子或文件正是可写挂载的用途，而且不会丢失任何内容。 |

**通过挂载点发起的 WebDAV DELETE 始终会被执行，没有对应的配置项。** 它会从库中删除文件；一旦没有任何文件剩下，还会把该资源从持有它的每个 debrid 账户中删除。在把写入程序指向挂载点之前，先想清楚代价：rclone 会把被覆盖的文件以 DELETE 加 PUT 的方式刷新，所以任何原地重写文件的操作（比如 `.nfo` 写入程序、trickplay 处理、\*arr 重命名，或者一次误操作的 `touch`）都会删除内容而不是替换它；而且挂载使用的是 rclone 自己的凭据，认证无法区分这两种操作。只有 PUT 那一步被拒绝，才能阻止这个序列悄无声息地完成。`mount_read_only: true` 才是真正阻止删除请求到达 zurg 的方法。

被拒绝的写入会返回 **403**，并在 `logs/zurg.log` 中记录允许该写入的配置项，所以写入停止工作的客户端，原因会记录在那里。

还有一个需要知道的后续影响：程序通过 FUSE 挂载写入时，rclone 的 VFS 缓存会保留修改后的副本，并按退避策略重试被拒绝的上传。在该缓存条目被丢弃之前，挂载点显示的仍是本地修改过的文件，而服务器端的文件始终没有变化。`mount_read_only: true` 可以完全避免这个问题，它会在内核层直接让写入失败，rclone 不会缓存任何内容。

```yaml
dav_allow_rename: true
```

另见 `mount_read_only`，它会让内核在写入到达 zurg 之前就将其拒绝。

### 目录列表缓存 {#directory-listing-cache}

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | 设为 true 时，每次请求都会从头重新渲染每个目录列表。建议保持关闭：开启后，对 `__all__` 发起的 `PROPFIND Depth:1` 每次都要把整个库重新渲染一遍。实测 6,120 个 release 需要 59 毫秒，2,636 个 Usenet release 需要 121 毫秒，`__magic__/__all__` 需要 148 毫秒。而媒体服务器扫描时，会一遍遍地请求同一个列表。 |

```yaml
disable_listing_cache: false
```

缓存会保存每个顶层目录最近一次的渲染结果，每种挂载方式（`/dav`、`/infuse`、`/http`）各存一份，并一直返回这份结果，直到库发生变化。什么算变化并不是猜的：正是那些本来就会让 rclone 丢弃自己缓存的同一列表的事件，比如添加、删除、重命名、重新归档 release，或者文件损坏、恢复正常。rclone 会把这些列表保存 **十二小时**。所以这里提供的列表，绝不会比挂载当前提供的那份更旧。另外还有一个硬性的 60 秒上限，作为双重保险。

`__magic__/__all__` 是镜像，也是命名空间里唯一值得缓存的列表，因为它上面的根目录只有镜像和少数几行。它还会记录存储布局，所以 \*arr 导入时只会让这一个列表失效，其他目录的渲染结果保持不变。`__downloads__` 和 `Depth: 0` 请求完全不缓存。

响应中会带上 `X-Zurg-Listing: hit` 或 `miss` 响应头，所以正在运行的安装可以直接测量效果：

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`，一个可以自行整理的目录 {#__magic__-a-directory-you-can-organise}

每个其他目录都是一个已保存的筛选器——某个版本位于 `movies` 中，是因为它符合电影筛选条件——因此库中没有可以让你"放置"内容的地方。`__magic__` 是例外：`__magic__/__all__` 是 `__all__` 的精确副本，它旁边的根目录归你所有，任何内容都可以从镜像移动到命名空间中的其他任何位置。移动会重写 `data/magic.journal` 中的一行，并压缩到 `data/magic.json` 中；不会移动任何字节，也不会重命名任何种子，而且这些行以版本的内容哈希为键，因此重建该版本的修复操作不会丢失你放置内容的位置。正是这一点让 Radarr 和 Sonarr 能够通过重命名而不是复制来导入。

完整说明，包括哪些内容在修复后保留，以及每种拒绝的含义，请参阅 [docs/magic.md](../guides/magic.md)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `magic.enabled` | bool | `false` | 是否提供 `__magic__` 服务。默认关闭：它是一个可写的目录树，如果 \*arr 指向了错误的根文件夹，可能会重新整理库。在没有移动任何内容的情况下，它自己的 `__all__` 与库的 `__all__` 读起来完全一样。 |
| `magic.placement` | bool | `false` | 配合赞助者的 `dmm_api_key` 使用时，会将 Sonarr 和 Radarr 未处理的每个版本，按 DMM 将其归类的方式放入 `__movies__` 和 `__shows__`，作为其自身的放置项，这会将其从 `__all__` 中移出（参见 [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)）。默认关闭，因此读取 `__all__` 的工具仍能找到它的版本。关闭后，下次启动时 zurg 归档的每个版本都会被收回，并重新列入 `__all__`；由 \*arr 或客户端放置的内容保持不变。需要重启。 |
| `magic.anime` | bool | `false` | 配合 `magic.placement` 使用时，会将 DMM 归类为动画的剧集（TMDB 将其列为动画、日语、日本出品）放入 `__anime__` 而非 `__shows__`，以便媒体服务器将其保留在独立的库中（参见 [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)）。电影（包括动画电影）仍保留在 `__movies__` 中。开启或关闭此选项会在 `__shows__` 和 `__anime__` 之间移动这些剧集，因而也会在媒体服务器的库之间移动。若在未启用 `magic.enabled` 和 `magic.placement` 的情况下设置，则不会产生任何作用，zurg 会在启动时提示。需要重启。 |
| `magic.allow_delete` | bool | `false` | 为 true 时，对 `__magic__` 下**文件**的 DELETE 操作同时也会删除内容，与对挂载点本身的 DELETE 操作一致。默认关闭时，删除只是隐藏：该条目离开 `__magic__`，但仍保留在 `__all__` 和每个筛选目录中。无论此选项如何设置，版本文件夹和目录都不会删除内容——Sonarr 会在每次导入后删除任务文件夹。删除视频或压缩包内的条目时，一旦 `__magic__` 下没有任何内容再使用其中任何部分，也会删除其整个版本。 |
| `magic.sidecar_max_mb` | int | `32` | 客户端可以 `PUT` 到 `__magic__` 中的、除视频或音频文件以外的单个文件的最大大小。超出时写入会被以 **413** 拒绝。无论大小，媒体文件都会被接收：这是 \*arr 通过复制进行导入，拒绝它会丢失文件（见下文）。 |
| `magic.sidecar_budget_mb` | int | `2048` | 整个附属文件目录树可以增长到的最大大小。超出时写入会被以 **507 Insufficient Storage** 拒绝，这一点 413 无法表达：删除某些内容后，同一请求即可成功。该总量在启动时通过遍历目录树来计算，因此重启不会把额度还给一个已经写满的目录树；并且在任何拒绝之前会再次计算——该目录树即 zurg 自身挂载所写入的同一个 `data/local` 目录，因此如果有文件在 zurg 背后被从那里删除，就不能继续为它计费。设为零或负数时使用默认值；无法设置为不限制。 |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` 在此不适用，挂载点中不受门控的删除路径也不适用。那些路径覆盖的是重命名和销毁 debrid 账户所持有内容的路由；`__magic__` 下的写入不会触及任何账户。`mount_read_only: true` 仍会在内核层面覆盖所有设置。

有两点值得注意。筛选目录按设计保持不变，因此你在 `__magic__` 内移动的版本仍会以其原名出现在 `recent` 和 `movies` 中——媒体服务器请指向 `__magic__` **或**筛选目录，不要两者都指向。另外，任何新写入挂载点的内容（如 `.nfo`、字幕、海报）都会保存在 zurg 自己的 `data/local` 中，并合并到列表中，这就是为什么版本旁边的附属文件能够直接生效。

#### 附属文件，以及两个上限的用途 {#sidecar-files-and-what-the-two-caps-are-for}

嵌入式挂载是一个 union,它的第一个上游是 `data/local`。因此,当程序在挂载点上新建文件时,rclone 会直接写入那里,zurg 根本不会收到请求。这棵树没有任何上限,除非 [`union_writable: server`](#rclone-settings) 调换了 union 的顺序。这种情况下,创建请求会以 `PUT` 的形式到达 zurg:在 `__magic__` 之外一律拒绝,在 `__magic__` 之内则受两个上限约束,但媒体文件除外。大于 `sidecar_max_mb` 的视频或音频文件会被直接接受,并且不计入 `sidecar_budget_mb`;更小的则只需放进该预算即可。之所以要这样设计,是因为 rclone 已经告诉 \*arr 文件复制成功了。如果上传被拒绝,文件仍停留在写缓存中,重启后就会丢失,而 \*arr 会因此删除对应的剧集。对于库中已有文件的副本,只要它大于 `sidecar_max_mb`,几分钟内就会被重新转换为一次放置操作,但有[一些例外](../guides/magic.md#copies-an-arr-made-instead-of-moving)。默认顺序下也是如此。`zurg doctor` 的[磁盘检查](cli.md#zurg-doctor)会对其余情况发出警告。

在默认顺序下,这两个上限针对的是另一类客户端:直接挂载 `/dav` 且前面没有 union 的客户端。这类客户端会向 zurg 发送 `PUT`,zurg 会把请求体写入 `data/local/__magic__/<path>`,也就是 union 所提供的那个目录。这样两个视图显示的是同一个目录,而不是两个。如果没有边界,这就成了一个可通过 WebDAV 访问的通用文件存储。`sidecar_max_mb` 和 `sidecar_budget_mb` 正是为了防止这种情况而设的,媒体文件不在此限。

根据 `__magic__` 的性质,有两条规则,客户端可能会看到以下拒绝响应:

- **镜像属于库本身。** `__magic__/__all__` 以及其中直接包含的各个 release 文件夹都是计算生成的,因此针对它们的 `MOVE`、`MKCOL` 或 `DELETE` 会返回 **403**。在那里新增一行,等于为一个本已有地址的 release 再多开一个地址。更深一层是 release 自己的文件夹,在那里写入与其他任何位置一样正常。\*arr 把 `.nfo` 放在它导入的文件旁边时,就是写在这里。
- **库所应答的路径不能被覆盖。** release 文件夹、其中的条目,以及移动操作已经放置过内容的路径,都是根据库渲染出来的。因此,对其中任何一个执行的真实文件 `PUT` 或 `MOVE` 都会返回 **403**。这也包括 release 文件夹内、而该 release 本身并不包含的名称:文件夹的列表属于这个 release,放进去的文件不会被任何列表显示。
- **放置操作绝不会销毁真实文件。** 如果把库中的内容移动到一个已被 sidecar 占用的路径上,即使设置了 `Overwrite: T`,请求也会被拒绝,而不是覆盖它。反方向的情况也是如此:真实文件组成的目录不能被重命名到库所应答的路径上,否则它的文件会落进一个只列出该 release、却不包含它们的文件夹里。

对 sidecar 执行 `DELETE` 会真正删除它。这是 `__magic__` 中唯一一个删除并非墓碑标记的地方。墓碑会隐藏库在别处仍然持有的条目,而 sidecar 的字节只存在于 `data/local` 中,别无副本。

#### `__magic__` 页面 {#the-__magic__-page}

仪表盘为该命名空间提供了一个单独的页面，地址是 `/magic/`。只要配置或启用了 `__magic__`，仪表盘的快速链接里就会出现它的入口。这张表只能在这里看到，其中两种状态也只能通过这里处理。

页面会显示存储的行数，其中占位（placement）、墓碑（tombstone）和目录分开统计；日志（journal）和快照（snapshot）在磁盘上占用的空间；sidecar 目录用掉了 `sidecar_budget_mb` 的多少；以及整个 `data/local` 的大小。最后这个数字最需要留意：如果客户端是复制而不是移动文件，字节就会落到这里。如果 `data/local` 涨到了几个 GB，说明有东西导入的方式反了。各行按发布（release）分组显示。表格特别大时，页面会截断显示并注明截掉了多少行，但上面的计数始终针对整张表。

存储行列表只显示前一千行。而 \*arr 每次导入都会留下一个墓碑，所以在整理过的媒体库里，大多数行都排在这一千行之后。在 stored rows 和 dangling 页面上有一个搜索框，可以按发布名称、挂载点上的路径或哈希找到某个发布，并列出关于它存储的所有行及其按钮。不要把 `data/magic.json` 当作绕过这个问题的办法：zurg 停止时会从内存重新写出这个文件，所以如果你在 zurg 运行期间手动从中删掉一行，它还会回来。

三个按钮都通过同一个操作实现：让一行不再存在。

- **Reset** 一个占位，文件或文件夹就会回到媒体库原本安排的位置。
- **Unhide** 一个墓碑，该条目会重新出现在 `__magic__` 中。隐藏它时没有销毁任何东西。如果某个发布在 `__all__` 里，却从未出现在 `__magic__/__all__` 中，那它就有一个发布级墓碑。行以发布的哈希为键，所以一个离开账户后又回来的发布会保留它的墓碑。如果先在 zurg 里删除它（通过管理页面、`DELETE` 请求，或 `magic.allow_delete`），墓碑就会被清除。搜索到它，然后 unhide 对应的那一行。
- **Delete** 一个 **dangling** 行，也就是其发布、或发布内的某个文件已经不在媒体库中的行。这样的行解析不到任何东西，所以无法通过挂载点列出、移动或删除。之所以保留而不是直接丢弃，是因为修复操作恢复该发布时，会恢复你当初放置它的位置。在这个页面出现之前，没有办法清理这类行；**Clear all dangling rows** 可以一次性清掉所有这类行。

Sidecar 文件同样会列出，其中**已经没有任何东西负责的**会单独列出并计数。它们相当于 sidecar 版本的 dangling 行：例如某个发布已离开媒体库之后，留在它旁边的 `.nfo` 或海报；又或者是在一个占位已被遗忘的文件夹里的文件。它们仍然会被提供访问，因为真实文件是 `__magic__` 路径解析的最后一步，而且它上面的任何东西都不再占用这个名字。被移除的只是它们被放在那里的理由。zurg 从不自动清理这些文件：留在已删除发布旁边的文件仍然属于你，而恢复该发布的修复操作会重新为该文件夹建立归属。如果你是通过挂载点（而不是通过 zurg）自己为 sidecar 建的目录，在这里也会以同样的方式显示，因为这样做同样不会留下任何行。

在页面上删除 sidecar 会真正删除文件，效果和通过挂载点发出 `DELETE` 一样。每个按钮都会更新挂载点为相关路径缓存的内容，因为在关闭轮询时，挂载点会将目录列表缓存 12 小时。

如果启用了 SABnzbd 端点，页面还会列出它接收到的任务：客户端识别每个任务所用的 id、分类、该发布是否已进入媒体库，以及到达后要导入的文件夹。Sonarr 和 Radarr 会自行移除它们自己的任务。对于状态为 Failed 或 Stuck、而它们永远不会移除的任务，可以在此页面清除。这种情况发生在 zurg 已经不再是它们的下载客户端时。参见 [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side)。

`magic:` 和 `sabnzbd:` 两个配置块都可以在 [配置页面](#sabnzbd-the-download-client-sonarr-and-radarr-see) 中完整编辑，并且都标注了 **Restart Required**，这一标注的意思是字面上的：提供 `__magic__` 的路由和 SABnzbd 端点都是在启动时根据这些值一次性注册的。开启其中任何一项都会写入 `config.yml`，但不会改变正在响应请求的这次运行。`__magic__` 页面也会明确说明这一点，而不是直接显示一个空的命名空间。

### `sabnzbd`，即 Sonarr 和 Radarr 看到的下载客户端 {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg 可以模拟成一个 SABnzbd 来应答 Sonarr 和 Radarr。它们把 NZB 交给 zurg,zurg 会把文件写入 `nzbs/`,交给 Usenet 后端处理。版本进入库之后,任务会报告 **Completed**,并给出一个位于 `__magic__/__all__` 下的任务文件夹,供导入使用。导入时无需下载任何东西:*arr 在挂载内把文件重命名,这一步对应 `__magic__` 表中的一行记录。

要让它真正可用,需要两部分同时配置:一个用来读取 NZB 的 `nzb` 或 `torbox_nzb` provider,以及用来提供导入位置的 `magic.enabled`。它默认关闭,需要时再手动开启。完整的设置方法,包括在 \*arr 中该填写什么,见 [docs/sabnzbd.md](../guides/sonarr-radarr.md)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | 在 `/api` 和 `/sabnzbd/api` 注册端点。关闭时,这两个路由都不存在。 |
| `sabnzbd.api_key` | string | 自动生成 | 端点唯一的访问控制。只有 `version` 和 `auth` 两个调用不需要它,因为它们不涉及任何私密信息。Sonarr 和 Radarr 不发送 basic auth,所以这些路由不经过 basic auth,由 API key 代替它起作用。如果在启用该模块时留空,zurg 会自动生成一个,并保存在 `data/sabnzbd-apikey` 中,以便重启后保持不变。这个 key 不会写入日志,需要时请从该文件读取。 |
| `sabnzbd.cors_origins` | list | 无 | 允许读取端点响应的浏览器扩展,需填写完整的精确来源:`chrome-extension://<id>` 或 `moz-extension://<uuid>`。用于 NZB Unity,它从自身的扩展来源调用该端点。网站地址、`*` 和通配符会被忽略,并在启动时给出警告。哪些调用需要 API key 不会因此改变。参见 [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity)。 |
| `sabnzbd.categories` | list | `[tv, movies]` | 上报给客户端的分类。它们全部指向同一个目录,这个选项只是为了避免客户端提示找不到某个分类。请添加你在 \*arr 中配置过的任何分类。`*` 始终会被一并上报。 |
| `sabnzbd.history_limit` | int | `60` | Sonarr 和 Radarr 读取的历史记录条数。超出该数量的已完成任务会留在队列中,直到有空位出现:客户端清除一条记录,或者在有任务等待时,某条记录已超过十分钟仍未被清除。如果你调高了客户端的 `DownloadClientHistoryLimit`,请与之保持一致。设为 `0` 则使用它们的默认值 60。 |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | 上报给客户端的已完成目录。它必须是 **\*arr** 所看到的路径。如果 \*arr 运行在容器中,并且把库挂载在别的位置,这个路径就和 zurg 自身的不同。它还必须与根文件夹位于同一个卷中,否则每次导入都会变成复制。参见 [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)。 |
| `sabnzbd.import_dropped_nzbs` | bool | 对 `acquisition.sources` 中配置的每个 \*arr 默认开启 | 你手动复制到 `nzbs/` 中的 NZB,如果是剧集就交给 Sonarr,如果是电影就交给 Radarr,从而无需 Manual Import 即可完成导入。如果不设置,当配置了 Sonarr 源时(已启用,或仅关闭但填有 URL 和 API key),对 Sonarr 默认开启;Radarr 同理。`true` 为两者都开启,`false` 为两者都关闭。首次开启时已经位于 `nzbs/` 中的 NZB 不会被处理,zurg 也绝不会删除你放入的 NZB。参见 [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand)。 |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

API key 是认证的全部依据,因此请像对待 zurg 端口的其他部分一样对待这个端点:只在可信网络中使用,或放在可信的防护之后。这里不能使用 basic auth,因为客户端从不发送它,而 401 会以"unable to connect"报告给用户,而不是认证失败。

### `qbittorrent`，即 Sonarr 和 Radarr 看到的种子下载客户端 {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg 可以模拟 qBittorrent 来应答 Sonarr 和 Radarr。它们把磁力链接或 `.torrent` 交给 zurg，zurg 再把 info hash 添加到 debrid 账户中。当该版本进入库后，种子会显示 **finished**，并在 `__magic__/__all__` 下生成一个可供导入的文件夹。导入时无需下载任何内容。\*arr 会在挂载点内重命名文件，这一变更体现为 `__magic__` 表中的一行记录。

要让它真正好用，需要两个条件。一是能添加种子的账户，用于读取磁力链接；二是 `magic.enabled`，它为 \*arr 提供导入的来源。该功能默认关闭，需要时再开启。完整的设置说明（包括在 \*arr 中应填写的内容）请参阅 [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | 在 `/api/v2` 和 `/qbittorrent/api/v2` 注册端点。关闭时，这两个路由都不存在。 |
| `qbittorrent.api_key` | string | 自动生成 | 端点的访问控制，与仪表盘的 `username` 和 `password`（如已设置）并存。客户端在其 **API Key** 字段已填写时以 bearer token 形式发送，未填写时则在 `auth/login` 中将其作为密码使用。如果启用该模块但此项为空，zurg 会自动生成一个密钥，并保存在 `data/qbittorrent-apikey` 中，以便重启后保留。密钥不会写入日志；请从该文件读取。 |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | 向客户端报告的分类，即 \*arr 默认附带的两个分类。它们都指向同一目录，因此设置此项只是为了避免客户端提示找不到分类。 |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | 向客户端报告的保存路径，也是它们导入时所用的每个文件夹的父目录。它必须是 **\*arr 所看到的**路径，而不一定是 zurg 自身的路径，例如当 \*arr 运行在容器中，且库挂载在其他位置时。它必须与根文件夹位于同一卷中，否则每次导入都会变成复制；参见 [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)。如果同时运行两个端点，请将 `sabnzbd.complete_dir` 设置为相同的值。 |
| `qbittorrent.cached_only` | bool | `true` | 仅当账户已持有相应内容时才接受抓取，否则在添加过程中直接拒绝，这是 Sonarr 和 Radarr 会据此采取行动的唯一一种拒绝。`false` 则允许未缓存的抓取进行下载。若未设置此项，但写入了 `download_timeout_mins`，则沿用旧规则：`0` 表示仅缓存模式，其他任何值都表示下载。参见 [超时与仅缓存模式](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode)。 |
| `qbittorrent.download_timeout_mins` | int | `15` | 仅在 `cached_only: false` 时生效。抓取在无任何进展（阶段不变且进度不上升）的情况下可持续的时间。超时后，该账户将被放弃，并尝试下一个支持种子的账户。负数表示永不放弃。 |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

15 分钟是实测得出的数值，而非随意设定。AllDebrid 会将正常的任务放入自己的队列中，此时所有计数器都为零，且尚未传输任何字节。两次测试中，分别停留了 580 秒和 622 秒。相关记录见 [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md)。

一次抓取会被分配到哪个账户，由 [`add_torrents`](#accounts) 以及 `providers:` 列表的顺序决定。若某次抓取超时，或某个账户将其放弃，则在尝试下一个账户之前，会先将其从该账户中删除。只有 zurg 为该次抓取自行添加、且始终未完成的实例，才会成为删除的候选对象。此端点响应的其他任何调用，都不会从 debrid 账户中删除任何内容。

端点会自行检查每一次调用。API 密钥可以打开它；若已设置，仪表盘的 `username` 和 `password`，或通过二者登录后建立的会话，同样可以打开它。请像对待 zurg 端口上的其他部分那样对待此端点：将其置于可信网络中，或放在可信的防护之后。zurg 自身的 basic-auth 提示并不位于它前面，因为客户端会把 401 视为硬性认证失败，从而不再重试。

### `arr`，即 Seerr 发送请求的 Radarr 和 Sonarr {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg 可以作为一个精简版的 Radarr 和 Sonarr 回应 Seerr，地址分别是 `/arr/radarr`、`/arr/radarr-4k`、`/arr/sonarr` 和 `/arr/sonarr-4k`。Seerr 发来的请求会按服务器或请求本身的质量配置文件排入获取队列。它可以与 `type: seerr` 源并存，也可以代替它使用。设置方法见 [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr)。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `arr.enabled` | bool | `false` | 注册 `/arr/*`。关闭时，不存在任何路由。 |
| `arr.api_key` | string | 自动生成 | 这是端点唯一的访问控制，与 `sabnzbd` 和 `qbittorrent` 一样。留空时，zurg 会自动生成一个密钥，并保存在 `data/arr-apikey` 中。密钥本身永远不会写入日志。 |
| `arr.on_delete` | string | `unwatch` | 在 Seerr 中删除媒体时的处理方式。`unwatch` 会让 zurg 停止获取该标题，但已放入的内容保留不动。目前不接受其他值。 |
| `arr.import_from_seerr` | object | 无 | 指定一个 Seerr 的 `url` 和 `api_key`。首次启动时，会把其中所有已批准且未完成的请求排入队列一次。如果没有设置 `dmm_api_key`，只要该项存在，就会持续通过它查找剧集的 TMDB id 和集数。 |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### `stremio` 插件 {#the-stremio-addon}

zurg 可以作为一个 Stremio 插件使用,它会搜索你自己配置的 Newznab 索引器,并通过 Usenet 后端播放。它需要一个 NZB 账户(`nzb` 或 [`torbox_nzb`](../providers/torbox-nzb.md))以及至少一个索引器。使用 `torbox_nzb` 时,如果没有其他 NZB 投递正在等待,TorBox 已经缓存好的版本会在插件的等待时间内开始播放;尚未缓存的版本则需要先在 TorBox 上下载完成,通常比播放器的等待时间还要长。如果设置了 `cached_only: true`,这类未缓存的版本会被直接拒绝。该插件默认关闭,需要时再开启。设置方法以及一次播放的具体过程,请参阅 [stremio.md](../guides/stremio.md)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `stremio.enabled` | bool | `false` | 在 `/stremio/` 下注册插件路由。关闭时这些路由返回 404。 |
| `stremio.token` | string | 自动生成 | 作为路径段,控制所有插件路由的访问。它就是全部的授权依据。留空时 zurg 会自动生成一个,并保存在 `data/stremio-token` 中。 |
| `stremio.indexers` | list | `[]` | 要搜索的 Newznab 端点。每一项需要 `name`、`url`、`api_key`,可选 `api_path`。`type: torznab` 的条目会被跳过,因为该插件只支持 Usenet 播放。 |
| `stremio.max_results` | int | `10` | 排序后每个清晰度保留的版本数量。上限按清晰度分别计算。每个档位会保留从最大版本到最小版本之间的一批结果。`0` 表示使用默认值。 |
| `stremio.search_limit` | int | `100` | 每次搜索时向每个索引器请求的版本数量。其他所有限制都是在这些结果中做选择,因此它决定了整个回答的上限。`0` 表示使用默认值。 |
| `stremio.max_size_gb` | int | `0` | 在排序前丢弃大于该值的版本,适用于无法播放 remux 的播放器。`0`(默认)表示不丢弃任何版本。没有标明大小的版本会保留。 |
| `stremio.cache_hours` | int | `24` | 包含五个或以上结果的完整回答,会保存在 `data/stremio-cache` 中并在此时间内直接返回,超时后才会重新询问索引器。结果较少的回答保存时间更短。空回答永远不会被缓存。`0` 表示使用默认值。 |

### `mcp`，供 AI 代理使用的端点 {#mcp-the-endpoint-for-ai-agents}

zurg 可以通过 Model Context Protocol 响应 AI 代理,访问路径为 `/mcp`。它能读取媒体库、分析某个版本为什么无法播放,并进行修复。该功能默认关闭,需要主动启用,并受 `username` 和 `password` 保护。配置块在启动时读取。连接客户端的方法、工具集以及需要确认的操作,请参阅 [mcp.md](mcp.md)。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `mcp.enabled` | bool | `false` | 提供 `/mcp`。关闭时返回 404。 |
| `mcp.toolsets` | list | `[library, releases, repair]` | 提供的[工具组](mcp.md#toolsets)。`all` 会启用全部工具组,名称前加 `-` 则排除该组,例如 `[all, -config, -system]`。未知名称会被忽略,并在启动时给出警告。 |
| `mcp.read_only` | bool | `false` | 无论 `toolsets` 如何设置,都隐藏所有会修改数据的工具。 |
| `mcp.allow_unauthenticated` | bool | `false` | 在未设置 `username` 的情况下提供 `/mcp`。若不开启此项,zurg 会拒绝提供服务,因为这些工具会删除 release,而任何能访问该端口的人都可以调用它们。 |
| `mcp.allow_lifecycle` | bool | `false` | 提供用于停止 zurg、控制其服务或重启挂载的工具。 |
| `mcp.page_limit` | int | `50` | 调用方未指定数量限制时,列表返回的条目数。上限为 500。 |
| `mcp.max_result_kb` | int | `256` | 单个结果的最大大小。超出时会截断,并注明已截断。 |
| `mcp.session_timeout_mins` | int | `30` | 关闭空闲达到此时长的会话。填负数则会一直保持,直到 zurg 停止。 |

```yaml
mcp:
  enabled: true
```

### 媒体分析 {#media-analysis}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `auto_analyze_new_torrents` | bool | `false` | 设为 true 时,zurg 会对每个新添加的种子自动运行 ffprobe,提取媒体元数据(分辨率、编解码器、时长、音频/字幕轨道)。这些元数据用于基于标签的目录过滤器,例如 `zurg_4k`、`zurg_aud_eng` 以及时长分级。如果你不使用基于标签的过滤器,或者想降低新增内容时的 CPU 占用,可以关闭它。只要设置了 `rex_url`,此功能就会一直开启。 |
| `ffprobe_binary` | string | `"ffprobe"` | ffprobe 可执行文件的路径。只有当 ffprobe 不在系统 PATH 中时才需要设置。用于媒体分析。 |
| `analysis_workers` | int | `1` | 分析全部内容时,同时探测的发布项数量。这包括仪表板上的 Analyze & Tag Library,以及设置了 `rex_url` 后用于探测尚未探测内容的任务。每个工作线程会在内存中保存一个发布项的探测结果,在 Usenet 上还会占用一个新闻服务器读取连接。工作线程越多,大型库完成得越快,但占用的内存和连接也越多。设为零或更小的值时使用默认值。设置了 `dmm_api_key` 后,无论此处如何设置,分析任务向 DMM 请求已存储的探测结果时,每个发布项之间至少间隔 3 秒。 |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. 健康检查与修复（自动化） {#4-health--repairs-automation}

"一劳永逸"部分。控制 zurg 如何通过自动检测和修复损坏的种子来保持你的媒体库健康。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | 启用自动种子修复。未设置时视为启用。当某个种子变得不可用(例如从 RD 缓存中被移除)时,zurg 会尝试找到并添加替代种子。在 AllDebrid 上,它还会重启因无做种者或 tracker 错误等可以通过再次尝试解决的原因而失败的磁力链接,而不是让其保持失败状态。**重要:** 只应有一个 zurg 实例启用修复功能,以免产生冲突。当此选项与 `delete_error_torrents` 均关闭时,zurg 会让失败的种子保持其在账户中的原样,仅记录日志。 |
| `repair_every_mins` | int | `60` | zurg 扫描需要修复的损坏种子的频率(以分钟为单位)。值越小,问题发现得越快,但 API 使用量也会增加。 |
| `repair_timeout_mins` | int | `30` | 等待修复操作完成的最长时间(以分钟为单位)。如果修复耗时超过此值,该种子会被标记为损坏,并在下一个修复周期之前被跳过。 |
| `stalled_download_mins` | int | `10` | 下载中的种子被视为停滞之前的最短分钟数。实际阈值为 `max(GB_downloaded, stalled_download_mins)`,因此大文件下载会自动获得更多时间。对于速度慢或做种者少的种子(例如公共 tracker),请增大此值,以便它们有足够时间完成下载。 |
| `restrict_repair_to_cached` | bool | `false` | 设为 true 时,zurg 只会使用 Real-Debrid 上已缓存的种子进行修复。这意味着修复速度更快(无需等待下载),但如果不存在已缓存的替代种子,修复可能失败。设为 false 时,zurg 可以添加需要时间下载的未缓存种子。 |
| `only_full_torrent_repair` | bool | `false` | 设为 true 时,修复会按种子原本的文件选择整体重新插入,否则放弃。如果第一步失败,该种子会被立即标记为损坏,跳过原本会接着尝试的压缩包和逐文件修复策略。 |
| `check_for_changes_every_secs` | int | `15` | zurg 轮询 Real-Debrid 以检测媒体库变化(新增种子、移除种子、状态变化)的频率(以秒为单位)。值越小,媒体服务器中的更新越快,但 API 调用也越多。 |
| `library_resync_every_mins` | int | `10` | 变化检查从完整列表重建而非廉价探测的频率。它是一个安全网,用于捕捉探测可能遗漏的偏差。它并不是 zurg 轮询的频率。Real-Debrid 走自己的路径,会忽略此选项。 |
| `library_detail` | string | `resident` | `resident` 将文件详情保存在内存中。`lazy` 会释放空闲的详情。`auto` 仅在持续的内存压力下才释放空闲详情。所有 provider 共享此实例级策略。需要重启。参见 [库详情](#library-detail)。 |
| `library_detail_idle_secs` | int | `300` | `lazy` 或 `auto` 释放某个表之前,该表无详情读取的最短时间。清理任务每 30 秒运行一次。`resident` 会忽略此选项;零值或无效值按 300 处理。需要重启。 |
| `downloads_every_mins` | int | `720` | zurg 重新获取你的 RD 下载(解除限制的链接、文件存储链接)并挂载它们的频率(以分钟为单位)。这些是来自 RD 的非种子下载。 |
| `delete_error_torrents` | bool | `false` | 设为 true 时,zurg 会自动从 RD 中删除处于错误状态的种子(例如无法下载的失效种子)。这样能保持你的 RD 库整洁,但种子会被永久移除。在 AllDebrid 上,即使关闭了修复功能,可以通过再次尝试解决的失败磁力链接也会被重启而不是删除,只有重启无效时才会删除。Real-Debrid 上处于错误状态但仍为每个选中文件保留链接的种子会被保留,并在其链接播放时加入媒体库;只有在链接无法播放时才会删除。 |
| `on_library_update` | string | `""` | zurg 检测到媒体库变化时执行的 shell 命令。每个变化的目录路径都会作为参数传入。常用于触发 Plex/Jellyfin 对特定文件夹进行媒体库扫描,以加快更新。它在 `/bin/sh` 中运行(路径为 `"$@"`),在 Windows 上则在 PowerShell 中运行(路径为 `$args`,参见 [Windows](../setup/windows.md#running-a-script-when-the-library-changes))。 |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### 跨账户修复 {#repairing-across-accounts}

其他所有修复策略都是把一个版本重新添加回它原来所在的账户，只要该账户还能提供这些内容，这样做就是对的。但有一种情况下这样做是错的。

各个服务都有各自独立的缓存。Real-Debrid 已经清除的版本，或者它只看文件名就拒绝的版本，可能正好在 AllDebrid 上处于缓存中，而且信息哈希相同。版本本身没有问题，只是那个账户出了问题。

所以，当一个版本被所有持有它的账户放弃后，zurg 会把它提供给配置中*没有*持有它的其他账户，顺序按照你 `providers` 配置块中的出现顺序。第一个已经缓存了它的账户会接收它，zurg 会把这个账户列出来，然后这个版本就会像其他多账户版本一样获得第二份副本：拥有自己的文件 ID、自己的链接，并在两个账户之间进行读取故障转移。该条目的失败判定会在存在可修复副本后自动清除。

这里没有设置项。添加第二个账户本身就是决定，zurg 已经会列出它、从它提供服务，并把读取故障转移到它；询问它某个第一个账户无法提供的版本，也只是同一套机制的延伸。它和其他修复一样遵循 `enable_repair`。

版本上的修复按钮也会这样做，而且顺序正确：它会先像以前一样重试持有该版本的账户，只有这次尝试失败时，才会把版本提供给其他账户。即使修复扫描被完全关闭，这条路径仍然有效。

防止它变成无限添加循环的，是这种提供方式本身的形态，而不是某个开关：

- **账户只会收到它本来就已持有的内容。** 这次提供是一次添加，如果该账户没有在十五秒内完成，就会被撤回并删除。如果某个账户需要从 swarm 去获取该版本，它会保持原样，不会消耗任何传输额度。这是修复，不是重新下载。`restrict_repair_to_cached` 不会控制这一点，代码中也从不读取它：该配置项针对的是账户修复自己的副本，而这条路径无论它如何设置，都只限于缓存内容。
- **只针对没有任何账户能提供的版本。** 能正常播放的版本不会被复制，修复还没有放弃的版本也不会。
- **对于拒绝提供的账户，询问会越来越少。** 出现一次未命中后，等待时间从一天开始，每多一次未命中就翻一倍，最长约两周。如果一个版本只是这周缺少缓存，几天内就会再次被找到；如果它已经永久消失，就会固定变成每两周问一次。如果没有这种递减，始终开启就意味着每个失效版本在每个账户上每天都要添加一次，而且永远如此。
- **每次扫描最多处理十个版本**，因此添加第二个账户后的第一次扫描会在几个小时内逐步处理积压，而不是一次性集中爆发。

如果某个账户已经持有该版本的副本，即使那份副本已经损坏，也不会再收到同一版本的第二个实例：修复自己的策略负责管理这个账户。在 Real-Debrid 上，重复添加根本不会真正下载。键不是 bittorrent 信息哈希的版本（Usenet 后端就是用这种方式标识自己的版本）则永远不会提供给任何账户。

这是 zurg 唯一一处会在未被请求的情况下，向内容会过期的账户添加内容的地方。修复本身不会定时把版本重新添加到这类账户上，因为重新获取服务已经主动移除的内容，正是这些服务所称的滥用行为。缓存提供与此不同：不会获取任何内容，也不会消耗额度，而且被声明的内容本来就已经在服务的缓存里，因为是别人把它放进去的。

### 库详情 {#library-detail}

**`library_detail: resident` 仍然是默认值。** 你可以在仪表盘的配置页面或 `config.yml` 中选择模式和空闲时间。这两个设置都要重启 zurg 后才会生效，保存它们不会让正在运行的库部分切换。该策略适用于实例中的每个提供方。

| 模式 | 行为 | 取舍 |
|---|---|---|
| `resident` | 把每个版本的文件详情都保存在内存中。 | 访问可预测，不需要重新加载详情；占用的内存最多。 |
| `lazy` | 在 `library_detail_idle_secs` 时间内未被使用后，释放其详情。 | 即使内存充足，也能减少空闲时的内存占用；访问冷数据时需要重新加载。 |
| `auto` | 内存充足时保留详情；持续承压时，释放最久未使用的空闲详情表。 | 能根据运行状况调整；需要额外的压力监控，重新加载的延迟也不太好预测。 |

在每种模式下，名称、大小、重命名和可见性都可以用于列表显示。打开或修复文件时，会按需重建已释放的详情。压力结束后，`auto` 不会主动重新加载整个库：详情会随着使用逐步回到内存中，并一直保留，直到压力和空闲时间窗口again允许再次释放。

#### 自动压力检测 {#automatic-pressure-detection}

`auto` 每 30 秒采样一次。至少相隔 30 秒的两次读数，若都达到已测得预算的 **90%** 或以上，就开始驱逐，每次扫描最多驱逐 **128 个空闲表**，分批进行。驱逐会持续到用量降到 **80%** 或以下，然后至少暂停一分钟，再考虑新的一轮。短暂的峰值不会触发驱逐。配置的空闲窗口始终生效。

决定以最紧张的那个读数为准：

- **主机内存：** 总内存减去可用内存，其中包含操作系统对可回收缓存的估计。文件系统缓存被占满本身并不代表内存不足。
- **Linux 容器和服务限制：** cgroup v2 的 `memory.max` 和 `memory.high`，或 v1 的 `memory.limit_in_bytes`，并加上每个可见祖先 cgroup 自身的用量。冷文件缓存会被扣除。容器限制会在运行时重新读取；私有 cgroup 命名空间可能会隐藏可见根节点以上的限制。
- **显式的运行时预算：** 一个正数的 `memory_limit_mb`（单位 MiB），会与 Go 管理的内存进行比较。若设置了 `GOMEMLIMIT`，则以它为准；`GOMEMLIMIT=off` 会关闭这一特定信号。主机和容器的内存压力仍然适用。由 Usenet 缓存推导出的 Go 自动上限会被忽略，因为它会随存活堆增长而升高，并不能衡量可用内存。

不需要额外的预算即可启用 `auto`：

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

如果没有可用的测量值，自动驱逐会暂停。这是一种渐进式的内存优化，**不是硬性内存上限**：活动文件、未保存的更改、恢复快照和其他缓存都可能占用大量内存，而突发的内存分配速度可能超过清理器的速度。`memory_limit_mb` 仍然只是一个软性的垃圾回收限制；如果把它设得低于实际存活数据量，可能会导致过度的垃圾回收。

#### 数据完整性与成本 {#data-integrity-and-cost}

驱逐时会保留一份**压缩的恢复快照**，同时也保留现有的 `data/*.zurgtorrent` 转储文件。磁盘重新加载的数据必须与该快照一致。如果转储文件丢失、损坏或被替换，zurg 会恢复快照并让该发布保持驻留，然后重试保存恢复后的数据。`auto` 模式在内存压力结束后，也会用单独的、有上限的保存流程重试空闲的脏表。文件写入和状态变更会立即恢复所有权，包括流通过指针在驱逐期间进行的写入。保存失败时，变更会保持驻留并标记为脏数据；重叠的写入不会被较早的保存确认。只有保存成功，变更才能在进程退出后保留下来。

在搭载 Apple Silicon 芯片的 Mac 上，使用 Go 1.26.4 进行测量。每种形态使用 500 个发布，经过转换和持久化路径，包括恢复快照。

| 形态 | 驻留每条目字节数 | 惰性每条目字节数 | 降幅 | 平均重建耗时 |
|---|---:|---:|---:|---:|
| Real-Debrid 电影，3 个文件 | 3,662 | 2,845 | 22% | 88 µs |
| Real-Debrid 整季合集，24 个文件 | 15,670 | 7,366 | 53% | 371 µs |
| TorBox，2 个文件 | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid，1 个文件 | 2,580 | 2,516 | 2% | 55 µs |
| RAR 分卷集，7 卷 | 5,343 | 3,303 | 38% | 109 µs |

这些是每个发布保留的堆内存数据，而不是整个进程的 RSS。重建时读取的是最近写入的本地文件；冷存储或远程存储可能耗时更长。想要稳定的空闲回收就选 `lazy`，只在内存压力下回收就选 `auto`。当可预测的访问比节省内存更重要时，保留 `resident`。小型发布节省的内存很少，而恢复快照是有意花费内存来保护数据的。这些测量数据描述的是 `lazy` 和 `auto` 两种模式下被驱逐的条目；自动模式在任意时刻可能保留更多条目。

## 5. 网络与连接（技术） {#5-network--connectivity-technical}

基础设置，用于控制 zurg 如何绑定端口、进行身份验证以及连接网络。

### 服务器绑定 {#server-binding}

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `host` | string | `"[::]"` | 要绑定的网络接口。`[::]` 表示监听所有接口（IPv4 和 IPv6）。如果只用 IPv4，就填 `0.0.0.0`；如果想把访问限制在某一个接口上，就填那个接口的具体 IP。 |
| `port` | string | `"9999"` | zurg 监听的端口。设置了 `PORT` 环境变量后会覆盖这个值，在容器化部署时很方便。 |

```yaml
host: "[::]"
port: 9999
```

### 预热连接 {#warm-connections}

开启到 debrid 服务的连接代价很高,而实际使用它几乎没有额外开销。2026-08-29 在一台实时主机上测得,新建一条到 Real-Debrid 下载主机的连接,需要一次 TCP 往返,再加 68–85 毫秒的 TLS 握手,然后才会请求到文件的第一个字节。zurg 的 HTTP 传输层在读取真正需要之前不会打开任何连接,而闲置的连接会在 90 秒后被丢弃。在资料库不繁忙的情况下,一段安静时间之后的第一次读取,就要在观众自己的路径上承担这部分开销。

预热下限把这部分开销移到了观众的路径之外:每个账户会提前拨号并完成握手保持一定数量的连接,因此读取到来时,传输层手边就已经有可用的连接。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `warm_connections` | int | *(未设置)* | 对所有未设置自身值的账户生效的下限。未设置时,每个后端保持其默认值:debrid 账户每个主机 1 条,news 账户每个账户 4 条。`-1` 表示在所有地方关闭预热。账户自身的 `warm_connections` 始终优先,包括优先于全局的 `-1`。 |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**这项功能能带来多少收益取决于主机,而对 debrid 服务来说,收益比听起来要小。** 这些服务会最先清理没有发送任何数据的连接,而且清理得很快。2026-08-29 在实时主机上计时,保持一条静默连接并等待对方断开:

| 主机 | 静默连接 | 处理过一次请求之后 |
|---|---|---|
| Real-Debrid 下载主机 | 30 秒后关闭 | 立即关闭 |
| `api.alldebrid.com` | 15 秒后关闭 | 4 分钟后仍然保持打开 |
| `api.torbox.app` | 15 秒后关闭 | 4 分钟后仍然保持打开 |
| `api.real-debrid.com` | 4 秒后关闭 | 5 秒后关闭 |

因此,预热下限主要对下载主机有价值,对其他主机帮助不大。Real-Debrid 的 API 则完全无法预热:除非通过制造流量来保持连接存活(zurg 不会这样做),否则任何下限都赶不上 4 秒的断开。与其假设,**下限会自行测量**:它会在自己的连接存活到 15 秒时将其淘汰,并检查每条连接在被淘汰时是否仍然可用。如果某个主机总是在读取可以使用连接之前就将其关闭,下限就会放弃该主机,其读取仍然像以前一样临时拨号。这不需要任何配置。在资料库空闲时下限没有被读取,也不会被误判为失效。

调高之前还有两点值得了解:

- **debrid 账户的下限按主机计算,news 账户的下限按账户计算。** debrid 账户会访问很多主机,包括一个 API 主机名,以及每个链接对应的下载主机。在生成链接之前,无法知道具体是哪些主机,因此保持预热的是该账户实际使用过的主机。同时最多保持 16 个主机,闲置超过 10 分钟的主机会被淘汰。news 账户只对应一个主机,即配置中指定的那个,并在套餐允许的时间内一直保持会话。这也是它的下限能稳定发挥作用的原因。参见 [Usenet](../guides/usenet.md)。
- **预热连接是真实的连接,会计入服务商管控的每主机上限**:Real-Debrid 和 AllDebrid 为 32,TorBox 为 20。因此 debrid 下限的上限被限制为 4。下限如果设得很大,就会把大量名额浪费在不承载任何数据的套接字上,而只设为 4 则基本不影响这个上限。

对于 debrid 账户,如果设置了 `proxy`,下限会被关闭。HTTP 或 SOCKS 代理会让 zurg 连接代理而不是目标主机,此时远端没有值得保持打开的连接。

### 身份验证与代理 {#authentication--proxy}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `username` | string | `""` | HTTP 基本认证用户名。设置后,仪表板、WebDAV 和 zurg 自己的 API 都需要它和 `password`。SABnzbd、qBittorrent、`/arr`、Stremio、`/strm/` 以及 NZB 共享路由不在此范围内,它们各自使用自己的密钥或令牌;`version.txt` 和 `/ready` 对健康检查保持开放。留空则禁用认证。 |
| `password` | string | `""` | HTTP 基本认证密码。必须与 `username` 一起设置。 |
| `frame_ancestors` | list | `[]` | 允许在框架中显示 zurg 页面的地址,适用于 Homarr 或 Organizr 等仪表板。zurg 已经允许其自身主机的任意端口以及同一域名下的其他主机,所以当 zurg 位于 `zurg.example.com` 或 `192.168.1.20:9999` 时,位于 `home.example.com` 或 `192.168.1.20:7575` 的仪表板无需在此配置。如果仪表板位于其他地址,或位于没有公共域名的其他名称下(`nas.lan` 不覆盖 `home.lan`),请添加为 `https://home.example.org` 或 `http://home.lan:7575`。浏览器对 IPv6 地址没有此规则的任何形式:如果仪表板位于 IPv6 地址(例如 `http://[fd00::1]:7575`),请改用主机名同时打开仪表板和 zurg。`*` 会允许所有站点,这会让恶意页面把 zurg 隐藏在它自己的按钮下面。如果 zurg 位于反向代理之后,而该代理既不传递 `Host` 也不传递 `X-Forwarded-Host`,zurg 就不知道自己的地址,所以即使在同一域名下,也要在此添加仪表板的地址。需要重启。 |
| `proxy` | string | `""` | 通过代理将 zurg 发往debrid 服务的请求路由出去。新闻服务器连接、Plex Watchlist 和更新检查保持直连。支持 `http://`、`https://` 和 `socks5://` 协议。使用其他任何值时 zurg 将无法启动。如果你的 ISP 屏蔽或限速 Real-Debrid 流量,这个选项会有用。示例:`socks5://user:pass@host:port`。此键为空时使用 `PROXY` 环境变量。 |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Rclone 设置 {#rclone-settings}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `rclone_enabled` | bool | `false` | 设为 true 时,zurg 会自动管理 rclone 挂载。这样就不用再单独运行 rclone 了——zurg 会启动 rclone 进程、监控它,并在需要时重启。挂载点使用 `mount_path`。 |
| `rclone_binary` | string | `"rclone"` | rclone 可执行文件的路径。只有当 rclone 不在系统 PATH 中时才需要设置。 |
| `rclone_extra_args` | list | `[]` | 额外传给 rclone mount 命令的命令行参数。可用来覆盖 zurg 针对基准测试优化的 VFS 默认值(见下表)。每一项是一个参数字符串。RC 设置以及 `--union-*`/`--webdav-*` 后端参数会被拒绝:这些由 zurg 自己构造,如果用户参数覆盖它们,会使 `union_writable` 失去对挂载状态的描述作用。`--metadata-mapper` 以及所有以 `-command` 结尾的参数也会被拒绝,因为它们会让 rclone 运行某个程序;如果 rclone 配置是加密的,请在 zurg 的环境变量中设置 `RCLONE_CONFIG_PASS`,而不要使用 `--password-command`。 |
| `mount_read_only` | bool | `false` | 设为 true 时,挂载会带上 rclone 的 `--read-only` 参数启动,这样内核会在写操作到达 zurg 之前就拒绝它。目前没有其他机制可以拦截挂载上的 DELETE 请求,所以这是唯一能拒绝它的方式——不过它不能覆盖直接访问 WebDAV 端点的客户端;同时,它还能防止误写入挂载的本地 union 上游。如需对单个参数覆盖,可使用 `rclone_extra_args: ["--read-only=false"]`。 |
| `rclone_cache_reclaim` | bool | `true` | zurg 是否删除先前挂载配置遗留下来的 VFS 缓存目录树。rclone 会以远程名称命名缓存,而这个名称由 union 上游计算哈希得出,上游中包含 `data/local` 的绝对路径——因此移动 zurg 目录或切换 `union_writable` 都会改变缓存名称,使旧目录树残留在任何上限都不统计、任何清理程序都不会访问的位置。挂载启动时,zurg 会询问正在运行的 rclone 当前生效的是哪个目录树,并删除其余的目录树,同时记录释放的空间;只有当生效目录树的位置与 rclone 报告的一致时才会执行,并且当 `rclone_extra_args` 设置了 `--cache-dir` 时会完全跳过此清理。若 `rclone_enabled: false`,则会在启动时删除 `data/rclone-cache`,因为此时没有挂载会读取它。设为 `false` 可保留所有残留的目录树。参见 [挂载使用的磁盘](#disk-the-mount-uses)。 |
| `union_writable` | string | `"local"` | 嵌入式挂载的 union 中,新建文件写入哪一侧。`local`(默认)会将文件直接写入本地上游(`data/local`),zurg 不会察觉。`server` 会将 WebDAV 上游排在首位,使创建请求到达 zurg:除 `__magic__` 之外的位置会被拒绝,允许的位置会写入其中的 `data/local/__magic__`,并且除视频或音频文件外都有大小上限。被拒绝的写入永远不会落到磁盘上——rclone 的 VFS 缓存会先接受它,然后按退避策略重试上传,因此它受缓存上限约束,并可在 `logs/rclone.log` 中看到;而本地优先的顺序则会让无限量的字节写入 `data/local`。切换到 `server` 只会改变*新*建文件的去向,不影响其他内容:本地优先顺序已经写入 `data/local` 的内容会保留,直到你手动删除。zurg 在启动时输出的日志会注明当前生效的模式(`new files go to zurg over WebDAV (union_writable: server)`),因此应以该日志为准进行确认,而不是根据 `data/local` 路径是否存在来判断——无论哪种顺序,该路径都属于 union 的一部分。 |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### 基于基准测试的默认值 {#benchmark-optimized-defaults}

Zurg 使用经过基准测试的 rclone VFS 设置,针对串流性能做了优化:

| 设置 | 默认值 | 原因 |
|------|--------|------|
| `--buffer-size` | 256M | 更大的缓冲区,让串流更流畅 |
| `--vfs-read-chunk-size` | 32M | 全新读取时的加速阶段。第一个分块按此大小获取,之后逐步翻倍。之前设为 4M 时,从冷偏移量开始的读取大部分时间都低于线路速率。这是请求大小,并不会强制传输。当读取端停止读取时,rclone 仍会停止拉取数据。 |
| `--vfs-read-chunk-size-limit` | 512M | 上面的翻倍在此停止。分块默认已开启,因此这是翻倍所能达到的上限,而不是通过覆盖来开启的选项。 |
| `--vfs-read-ahead` | 128M | 在缓冲区与带宽效率之间取得平衡 |
| `--max-read-ahead` | 1M | 较小的 FUSE 内核缓冲区可减少小数据量读取。Windows 上不会传递此参数。 |
| `--vfs-read-wait` | 5ms | 关键设置:数值更高会造成严重的卡顿 |
| `--vfs-cache-mode` | full | 完整缓存,性能最佳。但当播放器通过共享读取挂载点时,这种取舍并不总是最合适,详见[缓存何时得不偿失](#when-the-cache-costs-more-than-it-buys)。 |
| `--vfs-cache-max-size` | 20G | 磁盘上 VFS 缓存的硬性上限。这不是配置键,请通过 `rclone_extra_args` 覆盖。 |
| `--vfs-cache-min-free-space` | 30G,需 rclone 1.64+ | 在缓存磁盘写满之前停止缓存。较旧的 rclone 没有此参数,遇到未知参数时会拒绝启动,因此 zurg 在 1.64 以下版本不传递该参数,并会在日志中说明。 |
| `--vfs-cache-max-age` | 72h | 未被访问的缓存文件保留的时长。关键词是"未被访问",而媒体服务器很少会让任何文件处于未被访问的状态,详见[挂载点占用的磁盘](#disk-the-mount-uses)。 |
| `--vfs-cache-poll-interval` | 1m | 让缓存更新及时响应 |
| `--vfs-fast-fingerprint` | 开启,需 rclone 1.59+ | 无需对文件进行哈希即可识别文件。1.59 以下版本出于同样的原因不启用该参数,并会在日志中记录一行说明。 |
| `--dir-cache-time` | 12h | 目录列表可保留数小时;当库发生变化时,zurg 会通过 RC API 清除受影响的条目,使媒体服务器扫描保持快速 |
| `--attr-timeout` | 60s | 库中的文件是不可变的,状态变化时会显式清除受影响的条目。此值有上限,确保过期的文件大小不会超出一次扫描周期。 |
| `--poll-interval` | 0 | 变化轮询由 zurg 负责,而非 rclone |
| `--timeout` | 5m | IO 空闲超时 |
| `--no-modtime` / `--no-checksum` | 开启 | 这两项对 debrid 库都没有意义,而且请求它们会产生额外的请求开销 |
| `--async-read` | rclone 默认(开启),不传递 | Zurg 不会在命令行中添加此参数,rclone 默认其值为 true,因此挂载点以异步方式读取,本页所有数据都是在此方式下测得的。某个调优字段曾声称可以关闭它,但实际上它只是追加了不带值的参数,而该参数设置的正是它原本已有的默认值。要真正关闭,请使用:`rclone_extra_args: ["--async-read=false"]`。 |
| `--low-level-retries` | 3 | rclone 的 VFS 下载器每次打开文件时已会重启失败的读取十次,而每次重启又会被后端 pacer 重试这么多次。若使用 rclone 默认的 10,那么对于 zurg 故意返回 503 的文件,每次打开就会产生 100 次请求。 |
| `--retries` | 1 | 整条命令的重试预算;对于永不退出的挂载,它只会放大启动失败的影响 |
| `--vfs-handle-caching` | 0,需 rclone 1.74+ | rclone 1.74 开始在文件最后一次关闭后,将其下载器保持存活五秒。这样一来,访问一个文件的代价是链路能承载的五秒数据量,而不是实际读取的数据量:在 50 MB/s 的服务器上测得,一次 1 MiB 的读取拉取了 245-250 MiB,而不是 3-6 MiB;扫描二十个文件时,从 80 MiB 增至 4.2 GiB。这段保留期是为 `serve nfs` 设计的,而 zurg 从不运行它。较旧的 rclone 没有此参数,遇到未知参数时会拒绝启动,因此 zurg 会先询问二进制文件的版本号,在 1.74 以下版本不传递此参数。 |
| `--log-file-max-size`、`--log-file-max-backups` | 10M 和 20,需 rclone 1.71+ | 否则 rclone 会一直追加写入 `logs/rclone.log`,而 zurg 自身的日志轮转从不处理它:某次安装的该文件曾增长到 8.6 GB。rclone 会将其轮转为 `rclone-<time>.log` 文件,保留 20 个(大小向上取整到整 MiB)。较旧的 rclone 没有此参数,因此 zurg 会先询问二进制文件的版本号,在 1.71 以下版本不传递此参数。无论版本如何,在 rclone 启动前,超过 10 MiB 的 `rclone.log` 都会被截断,只保留最后 1 MiB。这样就能清空那些在轮转前或在不支持轮转的旧版 rclone 下增长的日志。 |
| `--log-level` | NOTICE | rclone 自身的详细程度,始终传递 |
| `--cache-dir` | `data/rclone-cache` | 相对于工作目录解析 |
| `--log-file` | `logs/rclone.log` | 相对于工作目录解析 |

`--vfs-cache-max-size`、`--vfs-cache-min-free-space`、`--low-level-retries`、`--retries`、`--vfs-handle-caching`、`--log-file-max-size`、`--log-file-max-backups`、`--log-level`、`--cache-dir` 和 `--log-file` 是 `internal/rclone/manager.go` 中的常量;其余各行均来自 `internal/rclone/tuning.go` 中的 `tuneVFSOptions`,包括 `--vfs-cache-max-age` 和 `--vfs-cache-poll-interval`,尽管它们的名字看起来并不像。

### 挂载所用的磁盘 {#disk-the-mount-uses}

`--vfs-cache-mode full` 表示通过挂载点读取的文件会被**完整**下载到 `data/rclone-cache`,并且在播放结束后仍保留在那里。它不是一个播放结束就清空的临时缓冲区。如果放任不管,缓存会一直增长到 `--vfs-cache-max-size`(默认 **20G**)并停留在那里。

本应限制缓存大小的有两个参数,但实际上只有一个起作用:

- `--vfs-cache-max-size`(20G)才是真正的上限。把它调高,但不要超过 `data/` 所在磁盘可用空间的一半。在 2026-11-03 之前它被设为 256G,在典型的系统盘上这意味着会把磁盘一直填到见底。
- `--vfs-cache-max-age`(72h)会清除三天内无人访问的文件。rclone 是根据它在 `data/rclone-cache/vfsMeta/` 中自己的记录来计算的,而不是文件系统的 atime,并且**任何读取媒体库的操作都会刷新这个时间**。启用了计划任务的 Plex 服务器会在夜间维护时段读取每一个缓存文件,因此在 2026-09-09,一个缓存了 362 个文件的实例中,每个文件的 ATime 都是当天早上。几个月来没有任何文件因过期被清除,而且以后也永远不会。不要依赖按时间清除,应该依赖大小上限。

通过 `rclone_extra_args` 修改上限:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space`(默认 30G)会在磁盘接近占满时停止缓存。如果磁盘与其他程序共用,请把它保持在远大于零的值。

zurg 也会自行监控这一指标。每分钟它会读取一次存放其 `data` 目录的磁盘的剩余空间,如果你把缓存移到了别处,还会读取 `--cache-dir` 所指向的磁盘。剩余空间低于 10 GiB 时,它会记录一次警告,并在仪表盘上显示横幅,直到空间恢复;`zurg doctor` 也会给出同样的提示。这个阈值低于 rclone 自身 30G 的下限:低于该值时 rclone 已经尽量释放了缓存,因此仍在占用磁盘的是其他东西。若 `rclone_enabled: false` 或 `serve_strm_files: true`,则不会有视频写入该磁盘,此时 zurg 只会在剩余空间低于 2 GiB 时发出警告,即其自身媒体库状态和缓存所需的空间。横幅还会列出 `data/local` 中任何大于 `magic.sidecar_max_mb` 且 zurg 无法将其还原为放置操作的文件(参见 [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving))。zurg 不会自行删除这些文件;横幅上每个文件旁边都有一个 Delete 按钮,还有一个用于全部删除的按钮。

要手动回收缓存,请先停止 zurg,然后清空这两个目录:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

使用 `du -sh data/rclone-cache` 测量大小。未完整下载的条目是稀疏文件,因此按表观字节数计算的大小会远远大于磁盘实际占用的空间。

#### 缓存何时弊大于利 {#when-the-cache-costs-more-than-it-buys}

`full` 是同一主机上媒体服务器的正确默认值：它只需读取一次文件，之后的所有读取都在本地完成。但对于通过文件共享读取挂载点的硬件播放器来说，它不一定适用。

在 `full` 模式下，读取的数据必须先写入磁盘，才能交给读取方。而且取回的是整个文件，而不是正在观看的那一部分。如果前面还有一层共享，那么一块磁盘既要给播放器提供数据，又要同时被 rclone 写入。有用户报告（2026-08-30），Zidoo 播放器读取 Windows 共享时，每部影片都会卡顿，直到关闭缓存后才恢复流畅。上面的机制只是对这份报告的合理推测，并非我们在这里测量得出的结论。因此，当直接读取的客户端在挂载点上卡顿，而同一主机上的媒体服务器播放正常时，可以先尝试这一点：

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

这样做也有实际代价。没有本地副本时，拖动进度会重新从提供商读取数据，第二次播放会再次下载整个文件，而且重启后什么都不会保留。另外，这也会改变挂载点接受写入的方式。因此，如果某台主机上的 \*arr 会通过挂载点导入文件，就不要改动默认设置，详见 [qbittorrent.md](../guides/sonarr-radarr-torrents.md)。

#### 移动后残留的缓存 {#caches-stranded-by-a-move}

rclone 会以缓存的远程端命名缓存目录，而这个名字包含该远程端配置的哈希值。Zurg 的远程端是一个 union，其上游内嵌了 `data/local` 的绝对路径，因此配置一变，名字也会跟着变：

| Union 上游 | 缓存目录 |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local`（`union_writable: server`） | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:`（zurg 被移动） | `vfs/zurg{Psid2}` |

rclone 只统计它正在使用的那个目录。挂在旧名字下的目录不计入任何上限，也不会被任何清理程序访问，更不会被删除。因此，移动 zurg 目录，或者外接硬盘以新挂载点回来，都会留下一整份缓存。多次移动之后，设了 256G 上限的安装可能会占用好几 TB。

Zurg 会在挂载启动时回收这些目录：它向正在运行的 rclone 询问当前在用的是哪个目录，然后删除其余的目录，并记录释放了多少空间。只有当当前在用的目录确实位于 rclone 所报告的磁盘位置时，它才会执行回收。如果 `rclone_extra_args` 里设置了 `--cache-dir`，则整个回收步骤都会跳过，因为你指定的目录可能与另一个 zurg 共用。当 `rclone_enabled: false` 时，整个 `data/rclone-cache` 都不会被使用，因此 zurg 会在启动时按同样的两条规则将其删除。若要关闭此功能并保留所有缓存，请设置 `rclone_cache_reclaim: false`。

平台还会额外添加四个参数，均仅适用于 Linux：`--allow-non-empty` 始终添加；`--allow-other` 仅在 zurg 以 root 身份运行或 `/etc/fuse.conf` 中设置了 `user_allow_other` 时添加（否则 zurg 会发出警告，并以其当前用户身份挂载）；`--uid` 和 `--gid` 仅在能够读取当前运行用户的 ID 时添加。`--max-read-ahead` 在除 Windows 以外的所有平台上都会传入；只要设置了 [`mount_read_only`](#rclone-settings)，就会传入 `--read-only`。

缓冲区和读取等待的数值是在 600 Mbps 带宽下通过基准测试确定的，冷缓存吞吐量约为 533 Mbps，首字节时间（TTFB）约为 235 ms。读取块大小是之后在一台约 70 MB/s 的主机上重新测量的。采用成对交替测试，把 Real-Debrid 的读取块从 4M 调到 32M 后，中位吞吐量从 49.1 MB/s 提升到 56.5 MB/s；在 TorBox 上也呈现相同的趋势。

**覆盖默认值**：使用 `rclone_extra_args`：
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

RC 相关参数（`--rc`、`--rc-addr`，以及其他以 `rc-` 开头的参数）会被拒绝。Zurg 自己会运行 rclone 的远程控制接口，用于在库发生变化时使 VFS 缓存失效。

### User Agent 与网络 {#user-agent--network}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `user_agent` | string | Chrome UA | 供提供方、索引器、ffprobe 及外发集成共用的 HTTP User-Agent。留空则恢复为通用的浏览器默认值；填写的自定义值会按原样发送。需要重启。参见 [外发请求标识](outbound-identity.md)。 |
| `omit_user_agent` | boolean | `false` | 不发送 HTTP User-Agent，会覆盖 `user_agent`。GitHub 和 TorBox 的 API/CDN 请求仍会使用已配置或默认的 agent，因为这些节点可能会拒绝不带它的请求。需要重启。 |
| `outbound_client_name` | string | `"Media Client"` | 在支持的情况下，供媒体服务器集成使用的产品或客户端名称。留空则恢复默认值。需要重启。 |
| `outbound_client_id` | string | `"media-client"` | Plex 客户端标识符，包括在支持的情况下供媒体服务器集成使用的登录信息。留空则恢复默认值。需要重启。 |
| `outbound_client_version` | string | `"1.0"` | 在支持的情况下，供媒体服务器集成使用的客户端版本。留空则恢复默认值。需要重启。 |
| `outbound_device_name` | string | `"Media Client"` | 在支持的情况下，供媒体服务器集成使用的设备名称。留空则恢复默认值。需要重启。 |
| `outbound_device_id` | string | `"media-client"` | 在支持的情况下，供媒体服务器集成使用的 Jellyfin/Emby 设备标识符。留空则恢复默认值。需要重启。 |
| `outbound_platform` | string | `"Desktop"` | 在支持的情况下，供媒体服务器集成使用的 Plex 平台。留空则恢复默认值。需要重启。 |
| `force_ipv6` | bool | `false` | 强制 zurg 的所有网络测试和主机选择都使用 IPv6。如果你的网络访问 RD 服务器时 IPv6 连接更好（例如某些运营商会限速 IPv4 但不限速 IPv6），可以启用此项。 |
| `unrestrict_ip` | string | `""` | 解除限制下载链接时传给 RD 的 IP 地址。在多网络环境中很有用，比如你希望下载链接按照指定 IP（例如 VPN 出口 IP）生成，而不是按运行 zurg 的机器的 IP 生成。 |
| `dns_servers` | list | `[]`（系统 DNS） | 用于解析 RD 主机名的自定义 DNS 服务器。如果系统 DNS 速度慢、不稳定，或被运营商屏蔽，此项会有帮助。留空则使用系统解析器。必须包含端口号（例如 `1.1.1.1:53`）。 |
| `network_test_every_mins` | int | `1440` | zurg 多久（以分钟为单位）重新运行一次网络延迟测试，以找出最快的 RD 下载服务器。此项无法禁用，值 `<= 0` 会被视为 `1440`。结果会缓存到 `data/network_test_results.json` 和 `data/network_test_timestamp`；重启时，如果缓存足够新，则跳过网络测试。 |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### 公共 NZB 分享 {#public-nzb-sharing}

NZB 分享是接收者要去获取的一个 URL，所以只有当他们能访问这台主机时它才有用。而躲在家庭 NAT 后面的 zurg 无法保证这一点。这两个配置项会把该 URL 改为通过 [zrok](https://zrok.io) 服务转发：zurg 主动向外连接到该服务，并通过这条连接提供分享。因此**不会打开本地端口**，本机也不会多出任何新的监听服务。隧道里只传输两个带令牌校验的分享路由，从不传输控制面板，也从不传输媒体库。

两个值都为空，并且 `data/zrok` 下没有已启用的环境时，分享保持在本机已有的网络上，不会连接到任何地方，这是默认行为。注意后半句：一旦某个环境*已经*启用，即使 `zrok_account_token` 为空，也不再意味着仅限本地。因为启用这一步会打开公开分享，而且这个设置会被保存下来。要关闭公开分享，需要删除 `data/zrok`。

无论哪种方式，创建、提供和撤销分享的操作都一样。路径中的分享令牌就是本地 URL 和公开 URL 的授权凭证。

公开 URL 在重启后依然有效：zurg 会查找服务端已有的分享并重新关联，而不是重新创建。但重新启用后就保留不了了：新环境会得到新的分享，旧 URL 将失效。删除 `data/zrok` 时会这样，如果保存在其中的身份丢失或无法读取，也会这样，因为重新启用是唯一的恢复方式。

手动删除 `data/zrok` 并不会把该环境及其下的分享从 zrok 账户中注销。负责释放它们的身份文件已经被你删掉了，所以如果这些残留会造成困扰，请到 zrok 控制台手动清理。这也不是临时关闭分享的方法：正在运行的 zurg 仍保持着它已经在提供服务的连接，所以旧 URL 会一直可用，直到进程重启。zurg 在替换环境时会自行释放旧环境。如果它无法连接服务来完成释放，或者在磁盘上找到了无法读取的文件，它会拒绝替换。因为在这种情况下覆盖启用，会让每次重启都丢弃一个仍在运行的环境。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `zrok_account_token` | string | `""` | 用于开启公开分享的 zrok 启用令牌。托管服务可以在 [myzrok.io](https://myzrok.io) 免费获取；如果你自建了控制器，则从自己的控制器获取。**仅限首次启用**需要它：启用时会兑换一次该令牌，并把它与环境身份一起保存到 `data/zrok` 下，之后每次调用都使用这份保存的副本进行认证。所以之后可以把密钥从 `config.yml` 中移除，下次重启时公开分享仍会正常启动。需要注意这对密钥意味着什么：把密钥从配置中删掉，并不会把令牌从主机上移除。以下两种情况建议仍然保留它：一是启用*失败*（比如令牌被拒绝，或无法连接服务）时，这并不算完成启用，重试时需要这个密钥；二是之后的*重新*启用也需要它，所以如果实例已经移除了密钥，又丢失了 `data/zrok` 下的身份，它无法自行恢复。轮换后的令牌会从这里读取，并应用到已保存的环境上，身份和公开 URL 都保持不变。 |
| `zrok_api_endpoint` | string | `""` | 要连接的 zrok 服务，适用于自建部署；留空则使用 SDK 的默认值 `https://api-v2.zrok.io`（托管服务）。**仅在启用时**读取。一旦 `data/zrok` 中保存了已启用的环境，其中保存的端点就优先生效。因此，要让已启用的 zurg 改用另一个服务，需要删除 `data/zrok` 后重新启用。身份属于签发它的那个服务，所以这样处理本身也是正确的。它不能替代 `zrok_account_token`：首次启用时，仍然需要这里指定的服务所签发的令牌。在同一时刻，SDK 自带的环境变量 `ZROK2_API_ENDPOINT` 优先级高于此配置项。 |

对于自建服务，可达性有两个不同的方向，而只有其中一个由你控制：**这台 zurg** 需要访问控制器 API，只要是 tailnet 地址就够了；而**你的接收者**需要访问服务的前端。因此，如果服务只能在你自己的 tailnet 中访问，它生成的分享 URL 也只有你的 tailnet 能打开。

自建服务还有两点需要对齐。分享 URL 是服务为其前端公布的地址。如果只写裸主机名而不带协议，系统会默认使用 `https`。所以如果前端提供的是纯 HTTP，要么在前面加上 TLS，要么让公布的 URL 自带协议和端口。另外，分享是在 zrok SDK 解析出的命名空间中创建的，默认是 `public`，除非 SDK 自己的 `ZROK2_DEFAULT_NAMESPACE` 另有指定。zurg 不会固定这两项。如果服务的命名空间叫别的名字，就需要通过该环境变量告诉 zurg。

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. 性能与调优（高级） {#6-performance--tuning-advanced}

除非在调试或针对你所在的网络环境做优化，否则很少需要改动这些设置。

### 持久化读取缓存 {#persistent-read-caches}

两个字节缓存在重启后会保留。两者都在整个实例内共享，各自有以 MiB 为单位的磁盘预算。更改在重启后生效。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | 解码后的 Usenet 文章保存在 `data/bytecache/articles/` 中：客户端读取的每个文件的前 8 MiB 和后 8 MiB，每个文件的首尾文章，以及压缩包的头部和索引。扫描或列表操作在重启后再次读取的就是这些内容。播放、跳转和复制在这两者之间读取的内容保存在内存中，从不写入磁盘。`0` 表示关闭。 |
| `archive_decoded_disk_cache_mb` | int | `512` | 解压后的压缩包块保存在 `data/bytecache/decoded/` 中。向后跳转或重启后，不必从条目开头重新解压。另有一份同等大小的预算用于 `data/bytecache/decoded-tails/`，该目录会在某个条目被访问后，保存压缩条目的最后 8 MiB。`0` 表示两者都关闭。 |

预算填满时，最久未使用的记录会先被清除。[persistent-caches.md](../internals/persistent-caches.md) 列出了所有在重启后保留的缓存。

### 内存上限 {#memory-ceiling}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `memory_limit_mb` | int | `0` | zurg 的 Go 运行时所用内存的软上限，单位为 MiB。设为 `0` 或不设置时，如果有 `nzb` 条目，则会根据其 `cache_size_mb` 以及为重建 PAR2 数据保留的内存（不是 `par2_patch_cache_mb`，那是磁盘）加上 256 MiB 自动算出上限，并随资料库的变化而上下浮动；如果没有 `nzb` 条目，则没有上限。你手动设置的数值会按原样使用，不会自动调整，所以要设得比 zurg 实际占用的内存高，否则它会把时间都花在垃圾回收上。设为 `-1` 可关闭上限。`GOMEMLIMIT` 环境变量优先级高于以上所有设置。需要重启生效。 |

### CDN 与主机选择 {#cdn--host-selection}

> **相关:** 用于确定最快主机的网络延迟测试会定期运行,周期由 [`network_test_every_mins`](#user-agent--network) 决定(默认值:每 1440 分钟,即 24 小时)。

| 选项 | 类型 | 默认值 | 说明 |
|--------|------|---------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | 控制 zurg 优先使用哪些 RD 下载服务器。`auto` 使用 RD 提供的任何主机。`force_cloudflare` 会把主机改写为其 `.cloud` 对应域名,通过 Cloudflare 访问同一台机器,适用于直连 IP 被屏蔽的情况。`force_numbered` 直接使用 RD 的编号主机。`force_location_<location>`(例如 `force_location_syd`、`force_location_fra`)则通过指定国家的服务器进行路由。 |
| `cdn_host_preference` | string | — | `rd_cdn_host_preference` 的旧版别名,仅为兼容性保留,且只适用于 Real-Debrid。两者同时设置时,以明确指定的那个为准。 |
| `tb_cdn_host_preference` | string | `"auto"` | TorBox CDN 区域。`auto` 保持 TorBox 自行选择;`force_location_<region>` 则让下载从该区域提供。只有当前公布了分发节点的区域才能被强制指定,仪表盘的选择列表也只列出这些区域。没有回退到旧版键——它的值是 Real-Debrid 的位置代码,在这里没有意义。 |
| `number_of_hosts` | int | `0`(全部) | 将 zurg 限制为最快的 N 个下载主机。对可用主机进行测速后,zurg 只使用前 N 个。设为 `0` 则使用所有可用主机。像 `3` 这样的值会减少连接分散,同时确保你始终使用最快的服务器。 |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` 与 `force_location_*` 互斥。** RD 只为其编号主机发布 `.cloud` 对应域名——2026-08-09 的测量显示,全部 25 个编号子域名都有对应域名,而 22 个国家专用子域名一个都没有。因此,在 RD 账户设置中启用了 Cloudflare 的账户,总会被分配到编号主机,任何位置偏好都无法生效。Zurg 会在启动时通过它解除限制的链接检测到这一点,跳过注定无法成功的地理探测,如果仍配置了位置偏好,会记录原因。

> **关于 `force_location_*` 验证的说明:** 使用 `force_location_nyk` 这类地理位置偏好时,RD 的 `/rest/1.0/downloads` API 端点会把下载 URL 规范化为编号服务器(例如 `128-4.download.real-debrid.com`),即使实际的解除限制响应返回的是地理服务器(例如 `nyk7-4.download.real-debrid.com`)。下载代码本身会嵌入编号服务器(例如代码 `...4128` 对应服务器 `128-4`)。要验证地理路由是否生效,请查看 zurg 的日志或原始的解除限制响应——**不要**依赖 RD 的 downloads API。

### 速率限制 {#rate-limits}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `api_rate_limit_per_minute` | int | `250` | 每分钟发给每个 debrid 账户的最大 API 调用次数;Real-Debrid 的种子列表有它自己的限制,见下方。各个服务都有自己的限制,这个设置能避免 zurg 被暂时封禁。只有在你确定账户允许的情况下才提高它。AllDebrid 每分钟的请求数永远不会超过 500。 |
| `torrents_rate_limit_per_minute` | int | `75` | 专门用于获取种子列表的 `/torrents` 接口,每分钟发给 RD API 的最大调用次数。之所以单独设置,是因为获取种子列表是最频繁的 API 调用,并且有它自己的速率规律。 |
| `fetch_torrents_page_size` | int | `5000` | 同步 RD 库时每页获取的种子数量。5000 也是 Real-Debrid 允许的最大值,更大的值会被截到这个数。数值越小,调用次数越多,每次返回的数据也越少。 |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### 链接验证 {#link-verification}

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | 控制 zurg 如何验证下载链接是否仍然有效。为 false 时,zurg 使用 `HEAD` 请求(很轻量,不传输数据)。为 true 时,使用 `Range` 头(`GET bytes=0-0`),只下载 1 个字节。如果你的网络或 RD 服务器对 HEAD 请求响应不正常,导致链接被误判为失效,就开启这个选项。 |

```yaml
use_range_verification: false
```

### 超时与重试 {#timeouts--retries}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `api_timeout_secs` | int | `60` | 等待 debrid API 调用响应以及连接新闻服务器的最长秒数。如果你的网络较慢、调用经常超时,可以调大这个值。 |
| `download_timeout_secs` | int | `15` | 链接检查和测速时,等待下载主机响应的最长秒数;新闻服务器在登录或发送文章时可以保持沉默的最长时间也是这个值。从 debrid 主机播放的内容不受此限制。 |
| `retries_until_failed` | int | `2` | API 调用失败后,放弃并标记为失败之前的重试次数。值越大,越能扛住 RD 的临时故障,但失败的判定也会变慢。 |
| `retry_503_errors` | bool | `false` | 设为 true 时,遇到 RD 返回 503(Service Unavailable)响应的请求会被重试。RD 在维护或过载时会返回 503。如果你经常遇到 503 错误,而且它们很快就会自行恢复,可以开启这个选项。 |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### 下载与调试 {#downloads--debugging}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `get_downloads_limit` | int | `1000` | 从每个 Real-Debrid、AllDebrid 和 TorBox 账户保留的下载条目（非种子）数量上限，按最新优先。`-1` 表示不限制（全部获取），`0` 表示一个都不保留，正数则设定上限（Real-Debrid 按每页 250 条计）。如果你使用该服务的直链解锁功能，并希望这些文件在 zurg 中可见，这个选项会很有用。zurg 会把列表保存在内存中，列表大小会随账户使用时间增长，所以只有当你确实需要 `__downloads__` 中最新一千条之前的托管下载时，才设为 `-1`。如果不写这个键，则默认为 `1000`；明确设为 `0` 时会被当作"不缓存任何内容"，并在启动时输出警告，因为这通常是 `0` 改变含义之前写下的旧配置。 |
| `load_dumped_torrents` | bool | `false` | 为 true 时，启动时会从 `dump/` 文件夹及其子文件夹加载种子数据。这是一种恢复机制：如果 zurg 之前转储过种子状态（例如崩溃时），开启此项可以恢复该状态，而无需重新从 RD 获取全部数据。 |
| `log_requests` | bool | `false` | 为 true 时，会为每个下载请求记录详细统计信息（文件路径、响应时间、传输字节数）。便于排查串流问题或了解访问模式。日志量很大，生产环境中请关闭。 |
| `log_level` | string | `DEBUG` | 日志详细程度：`DEBUG`、`INFO`、`WARN`、`ERROR` 或 `FATAL`。在仪表盘中修改后立即生效，无需重启，并会同时调整所有组件的日志级别。它会覆盖 `LOG_LEVEL` 环境变量，因此即使容器里已写死了某个环境变量，仪表盘的控制仍然有效；如果不写这个键，则把选择权交还给 `LOG_LEVEL`。无法识别的级别值会在启动时被忽略并输出警告，不会导致启动失败。 |
| `disable_update_check` | bool | `false` | 启动时，zurg 最多每天向 GitHub 查询一次最新的公开发布版本，如果发布时间晚于你的构建版本，就会输出一行日志。设为 `true` 则停止查询。 |
| `traffic_alert_gb` | int | `0` | 当某个 debrid 账户在一天内通过 zurg 传输的流量超过此 GiB 数时发出警告（每天在 CET 时间 00:05 重置，与 Real-Debrid 的额度周期一致）。警告会列出本小时用量最大的文件以及读取它们的客户端，这样在库扫描或客户端拉取整个文件时，你能在发生的同时看到。无论是否设置此警报，zurg 都会在每个整点输出本小时最大文件的汇总，并且对任何单次读取达到 1 GiB 或以上的情况各输出一行。`0` 表示关闭此警报。 |
| `traffic_alert_webhook` | string | — | 流量警报同时发送到的 Discord webhook。请妥善保管：任何拿到该 URL 的人都可以向该频道发消息。 |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### 向支持团队发送日志 {#sending-logs-to-support}

**Export Logs**（仪表盘上的）和 `zurg support` 会把脱敏后的日志和配置发送到 DMM 的支持服务器 `logs.debridmediamanager.com`，并给你一个代码，用来粘贴到支持帖子里。没有对应的设置项。如果无法连接该服务器，或者服务器拒绝上传，文件就会改传到公共粘贴站点，按以下顺序依次尝试：`paste.c-net.org`、`temp.sh`、`0x0.st`。如果你的防火墙只允许 zurg 访问部分主机，请放行 `logs.debridmediamanager.com`。

如果某个主机返回 403，说明它把这台机器拒之门外了，zurg 会在接下来的 24 小时内跳过它，`logs.debridmediamanager.com` 也包括在内。仪表盘上的 **Download Logs** 会给你同样经过脱敏的文件，但不会把它们发送到任何地方。

### 环境变量 {#environment-variables}

`config.yml` 保存设置。还会读取以下变量:

| 变量 | 作用 |
|----------|--------------|
| `TOKEN` 或 `RD_TOKEN`、`MOUNT_PATH` | zurg 创建 `config.yml` 时,用来填写 Real-Debrid token 和挂载路径。文件存在后会被忽略。 |
| `PORT` | 覆盖 `port`。 |
| `PROXY` | 当 `proxy` 为空时使用。 |
| `LOG_LEVEL` | 当 `log_level` 为空时使用。 |
| `GOMEMLIMIT` | 覆盖 `memory_limit_mb`。 |
| `GITHUB_TOKEN` 或 `GH_TOKEN` | 当 GitHub CLI 没有登录时,用来在执行 `zurg update` 时登录 GitHub。详见 [cli.md](cli.md)。 |
| `OPENSUBTITLES_API_KEY` | 启动时,通过文件哈希在 OpenSubtitles 上查找仍没有 IMDb id 的资源的 IMDb id。 |

## 7. 目录与过滤器 {#7-directories--filters}

定义虚拟目录，根据灵活的过滤规则整理你的种子。每个目录都会在挂载中显示为一个文件夹，并且只显示符合其过滤条件的种子。

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### 在 Shows 中查找提供方文件 {#find-a-provider-file-in-shows}

使用 zurg 常用的仪表盘身份验证来完成这个只读请求。

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

提供完整的 40 位十六进制种子哈希、已配置的账户名称（`provider`，区分大小写），以及该账户的数字 `file_id`。TorBox 的文件编号可能从零开始。在合并的发布版本中，两个账户可能对不同的文件使用相同的编号。

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

按返回值原样使用 `path`，它已经为 WebDAV 转义。它会跟随当前发布版本和文件的重命名、目录过滤器以及 `serve_strm_files`。此请求只查看名为 `shows` 的目录。它读取本地库，不会打开文件，也不会联系任何提供商。它不检查播放是否可用。

格式错误的请求返回 400。账户、发布版本或可见文件不存在时返回 404；没有直接文件映射的虚拟压缩包也返回 404。如果有多个条目匹配该 ID，或共享同一个可见名称，请求返回 409。

### 目录选项 {#directory-options}

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `group` | string | 目录自身的名称 | 共享同一个 group 的目录会为每个种子竞争:种子会进入第一个过滤器匹配的目录,同一组中的其他目录都不会再收录它。不同 group 的目录各自拥有一份副本。在某个发布的管理页面上点击 **Assign**,会把它也添加到该目录中,同时也会加入同一个 group;点击 **Unassign** 则将其移除。 |
| `group_order` | int | `0`(视为 `1`) | 组内优先级,数值越小越优先。优先级相同时按目录名排序。 |
| `filters` | list | `[]` | 决定哪些内容属于此目录的规则。只要种子匹配列表中的**任意**一条规则,它就属于该目录。列表为空或不存在时,会匹配所有种子。 |
| `only_show_the_biggest_file` | bool | `false` | 每个种子只显示最大的文件,隐藏样本、额外内容和配套文件。 |
| `only_show_files_with_size_lte` | int | `0`(关闭) | 隐藏大于该字节数的文件。 |
| `only_show_files_with_size_gte` | int | `0`(关闭) | 隐藏小于该字节数的文件。 |
| `rex_shows` | string | `""`(无) | 与 `rex_url` 配合使用:rex 中用于显示该目录剧集的电视剧库名称。 |
| `rex_movies` | string | `""`(无) | 与 `rex_url` 配合使用:rex 中用于显示该目录电影的电影库名称;rex 无法判断为剧集的文件也会放在这里。 |
| `rex_music` | string | `""`(无) | 与 `rex_url` 配合使用:rex 中用于显示该目录音频文件(`.flac`、`.mp3`、`.m4a`、`.m4b`)的音乐库名称,有声书也包括在内。未设置时,任何音频文件都不会交给 rex。 |
| `rex_photos` | string | `""`(无) | 与 `rex_url` 配合使用:rex 中用于显示该目录漫画(`.cbz`、`.cbr`)的照片库名称。每本漫画都是一个以页面组成的相册,Plex 网页版可以逐页翻阅,并以幻灯片形式播放。Plex for Android 不显示照片库。漫画文件仍保留在挂载点上。 |

在 zurg 中被明确强制设为可见的文件,会忽略上述三个可见性选项。

对于电影合集,保持 `only_show_the_biggest_file: false` 即可展示每一部电影。将其设为 `true` 会有意隐藏较小的电影以及额外内容,而 rex 的数据源也会遵循该目录相同的可见性规则。如果合集在 `__all__` 中看起来完整,但在某个已配置的目录中却不完整,请先检查这些可见性选项以及过滤器和 group 优先级,再考虑修改剧集识别逻辑。即使种子已被正确识别为电影合集,基于标签的目录仍可能优先于 `movies`。

在某个目录上设置 `rex_music`,即可将其音频显示在同名的音乐库中:每个文件都是一条曲目,名称取自其自身的标签(标题、专辑、专辑艺术家、日期、曲目和碟片编号);没有标题的文件显示为"Track N",而不是文件名。`.m4b` 有声书会保留其章节。目前尚无识别音乐的功能,因此曲目只显示其标签中的信息。在 rex 中,若要让有声书播放器从上次停止的位置继续播放,请在该库的高级设置中开启"Store track progress"。

在某个目录上设置 `rex_shows` 和/或 `rex_movies`,即可让它在 rex 中拥有独立的库;其他目录仍保留在"Movies"和"TV Shows"中。只设置其中一项的目录,其余文件仍保留在"Movies"或"TV Shows"中。修改后请重启 zurg;rex 随后会把它已显示的文件移入新库,观看记录也会一并迁移。如果你在 Plex 中删除了某个库,它将保持删除状态,其文件会回到"Movies"和"TV Shows",直到你通过 Add Library 重新添加它。zurg 在启动时会对空白标题或包含 `/` 的目录名发出警告,并将其排除在外;当 rex 无法创建库时,zurg 会记录一次 rex 给出的原因。

对于漫画,请在其过滤器能选中漫画的目录上设置 `rex_photos`。zurg 会在后台一次性读取每本漫画的页面列表,并在读取完成后将页面发送给 rex;如果 Real-Debrid 将一本漫画与其他内容打包在同一个压缩包中,zurg 也会从中读取。相册的命名方式与发布文件夹和漫画文件相同,包括 `.cbz` 后缀。

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### 过滤条件 {#filter-conditions}

| 条件 | 类型 | 说明 |
|-----------|------|-------------|
| `id` | string | 种子的 ID。具有决定性:同一条目中的其他内容都不会被考虑。 |
| `regex` | string | 种子名称匹配该模式。 |
| `not_regex` | string | 种子名称不匹配该模式。 |
| `contains` | string | 种子名称包含该文本(不区分大小写)。 |
| `contains_strict` | string | 种子名称包含该文本(区分大小写)。 |
| `not_contains` | string | 种子名称不包含该文本(不区分大小写)。 |
| `not_contains_strict` | string | 种子名称不包含该文本(区分大小写)。 |
| `size_gte` | int | 种子总大小至少为该字节数。 |
| `size_lte` | int | 种子总大小至多为该字节数。 |
| `any_file_inside_regex` | string | 种子内有某个文件匹配该模式。 |
| `any_file_inside_not_regex` | string | 种子内有某个文件不匹配该模式。 |
| `any_file_inside_contains` | string | 有某个文件包含该文本(不区分大小写)。 |
| `any_file_inside_contains_strict` | string | 有某个文件包含该文本(区分大小写)。 |
| `any_file_inside_not_contains` | string | 有某个文件不包含该文本(不区分大小写)。 |
| `any_file_inside_not_contains_strict` | string | 有某个文件不包含该文本(区分大小写)。 |
| `any_file_inside_size_gte` | int | 某个文件至少为该字节数。 |
| `any_file_inside_size_lte` | int | 某个文件至多为该字节数。 |
| `added_within_hours` | int | 种子添加于该小时数之内。超出该时限后一分钟内,它就会离开目录。 |
| `added_within_days` | int | 种子添加于该天数之内。它同样会以这种方式离开目录。 |
| `added_after` | string | 种子添加于该日期当天或之后。格式为 `YYYY-MM-DD` 或 `YYYY-MM-DD HH:MM`。 |
| `added_before` | string | 种子添加于该日期之前,格式相同。与 `added_after` 搭配使用时,两个条件都必须成立。 |
| `has_episodes` | bool | 剧集检测:种子或文件名中的季/集标记或 CRC 哈希,种子名称中单独的季号(`S03`)、集号(`E06`)或 `1x02` 形式的编号,或一连串编号文件。若最大文件至少是第二大文件的 5 倍,则会被判定为带附加内容的电影并被拒绝;同样被拒绝的还有电影合集:各视频名称中标注的年份互不相同(方括号内的年份优先于上传者标签中的年份),或者有 2 至 10 个视频大小为 8 GB 或以上且文件名中没有年份。 |
| `is_music` | bool | 某个文件以 `.m3u`、`.mp3`、`.flac`、`.m4a` 或 `.m4b` 结尾。 |
| `has_tag` | string | 种子带有该标签。起门控作用:若没有该标签,条目中的其他内容都无法匹配。 |
| `not_has_tag` | string | 种子不带该标签,并以相同方式进行门控。 |
| `tags_match_all` | list | 列出的每个标签都存在(不区分大小写)。 |
| `tags_match_any` | list | 列出的标签至少存在一个。 |
| `tags_missing_all` | list | 列出的标签一个都不存在。 |
| `tags_missing_any` | list | 列出的标签至少有一个不存在。 |
| `provider` | string | 该版本由此账户持有,账户名称即 providers 块中的 `name`。这是门控而非匹配:与其他条件组合使用时,两者都必须成立。单独使用时,会把整个账户放入目录。 |
| `not_provider` | string | 持有该版本的账户都不是此账户。同样以门控方式工作。 |
| `and` | list | 每个嵌套条件都必须匹配。 |
| `or` | list | 至少一个嵌套条件必须匹配。 |

标签来自媒体分析,完整列表请参阅 [tags.md](tags.md)。

模式的写法为 `/expression/flags`,其中 flags 可以是以下任意组合:`i`(不区分大小写)、`m`(多行)、`s`(点号匹配换行符)和 `x`(扩展语法)。不含斜杠的值会被当作普通的 Go 正则表达式来编译。

同一个过滤条目中的每个条件都必须成立:在同一条目中写 `has_episodes: true` 和 `tags_match_any: [zurg_aud_cze]`,只会匹配带捷克语音频的剧集。若其中任一条件满足即可,请写成单独的条目,或使用 `or:` 块。例外是 `id`:带有 `id` 的条目会匹配该种子,无论其他条件如何(`provider` 和 `not_provider` 除外),因此应为它单独设置一个条目。显式的 `and:` 块与单个条目的含义相同,在内容较长时读起来更清晰:

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### 每账户目录 {#per-account-directories}

除了 `__all__` 之外,每个已配置的账户还会有一个以其命名的目录,例如 `__realdebrid__`、`__torbox__`、`__alldebrid__`、`__nzb__`。这些目录不需要配置,账户存在时就会出现,账户删除后随之消失。

如果只配置了一个账户,它的目录内容与 `__all__` 完全相同,因此不会出现在挂载点的顶层列表中。否则扫描器或 `find` 遍历挂载点时会把整个库读两遍。在 rclone 挂载上,它现在根本不会出现,所以请把媒体库指向 `__all__`。直接通过 WebDAV 和 HTTP 访问该路径仍然有效。

每个账户目录都包含该账户持有的全部内容。与过滤目录不同,它还决定读取请求走哪里。同一个版本如果被两个账户持有,在库中只算一个条目。如果没有这项设置,每份副本都会从 `providers` 配置块中排在最前面的账户读取:

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

这个固定设置是排除其他账户,而不只是优先选择指定账户。不存在静默切换:如果 TorBox 无法提供该文件,在 `__torbox__` 下的读取会失败,而不会悄悄返回 Real-Debrid 的数据。挂载点其他位置的读取不受影响,仍会正常切换。

由于不同账户持有的内容并不完全相同,会产生两个结果:

- 目录只列出该账户实际持有的文件。如果 Real-Debrid 完整拥有某个版本,而 TorBox 只下载了其中一部分,`__torbox__` 就只显示那一部分。
- 失效状态按账户单独判断。某个文件在 Real-Debrid 上已失效、但在 TorBox 上健康,那么在 `__realdebrid__` 下会返回 404,在 `__torbox__` 下可以播放,而挂载点的其他部分仍会提供它。

目录以账户的 `name` 命名,`name` 默认为其 `type`。同一服务上的两个账户需要不同的名字(如 `rd-main`、`rd-backup`),并各自获得一个目录。Usenet 后端默认为 `nzb`,因此显示为 `__nzb__`;如果你更想浏览 `__usenet__`,请在该 provider 条目上设置 `name: usenet`。

之后也可以重命名账户。zurg 会看到相同的版本列在新名字下,并把它们移到那里。旧目录会随旧名字一起消失。如果媒体服务器正在读取该目录,请先把它指向新目录,再进行重命名。

由于同一个版本既会出现在持有它的每个账户目录中,也会出现在你的过滤目录中,请只让媒体服务器指向挂载点的某一部分,而不是全部,否则它会多次扫描同一内容。

如果账户的名字与 zurg 已在使用的目录名冲突(`all`、`unplayable`、`dump`、`downloads`),该账户将不会获得独立目录,zurg 会在启动时记录一条警告,而不会接管已有的目录。

### 本地 debrid 目录库 {#local-debrid-catalogs}

每个 debrid 提供商条目都可以选择性地包含一个 `library` 块：

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` 默认为 `provider`。设为 `local` 时，由可移植的 `.zurgtorrent` 文件决定库成员关系，播放则使用该账户的凭据。`path` 默认为 `torrents/<resolved-account-name>`，并且必须位于 `torrents/` 之下。zurg 不会自动创建该文件夹：请自行创建，这样未挂载的共享目录会被等待，而不会被当作空库。同一个源目录不能同时属于两个已启用的账户。NZB 提供商则保留其现有的 `nzbs/` 库。

在此示例中，两个 RD 令牌都使用 `torrents/rd-local/` 中的同一份目录。第二个令牌不需要提供商条目或目录，其 torrent 库也不会被导入。`download_tokens` 保持其带宽回退行为，它不会强制所有下载都走第二个令牌。相反，两个独立的 local 提供商条目会各自拥有两个不同的目录，即使两者都是 Real-Debrid。凭据保留在配置中，绝不会导出到可移植文件里。

离线导出、从 `dump/` 迁移、共享语义以及播放限制，请参阅[可移植库](../guides/local-libraries.md)。

#### 将在线账户卸载到本地库 {#offloading-an-online-account-into-a-local-library}

自有内容库的 Real-Debrid 或 AllDebrid 账户（没有 `source`，或 `source: provider`）可以把已完成的发布内容移入本地库，并从账户中删除，这样就会释放它们占用的槽位：

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| 键 | 默认值 | 含义 |
|---|---|---|
| `library.offload_to` | 无 | 要移入的目标，即同类型且已启用的 `source: local` 条目的名称。只有 `realdebrid` 和 `alldebrid` 账户接受它，因为只有这两类的链接在 torrent 被删除后仍然有效。它不能指向账户本身。 |
| `library.offload_after_mins` | `30` | 发布内容必须在账户上保持完整多久才会被自动移入。从 zurg 首次看到它完整时开始计算，因此重启后会重新开始等待。需要设置 `offload_to`。 |

只有当以下条件都满足时，发布内容才会被移动：每个文件都有另一个账户可以兑换的链接；没有任何修复或下载任务正在处理它；qBittorrent 接口中没有 Sonarr 或 Radarr 任务仍在列出它；并且移动后能保留其文件夹名称和所在的每一层目录。它的文件夹保持原位，也不会启动媒体服务器扫描。仪表板中的发布页面可以手动移动单个发布内容，无论是否设置 `offload_to`。关于步骤顺序、某一步失败时会发生什么，以及共享 token 上的本地播放如何受到保护，请参阅[便携式库](../guides/local-libraries.md#offload-an-online-account-into-a-local-library)。
