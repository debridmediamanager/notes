# 获取来源 {#acquisition-sources}

Plex 观看列表、你的 [DMM Wanted 列表](#dmm-wanted-list)、[Seerr](https://github.com/seerr-team/seerr)、
[Radarr](https://radarr.video) 和 [Sonarr](https://sonarr.tv) 共用同一个获取引擎。它负责跟踪进度、
重试和确认。Newznab 的结果会变成 NZB，供 zurg 的 Usenet 后端使用。Torznab 的结果会变成
info hash，供 debrid 账户使用。参见 [Newznab 和 Torznab](#newznab-and-torznab)。

引擎只有在检查过之后才会确认一次抓取。NZB 必须能够到达新闻服务器。在 `torbox_nzb` 账户上，则改由 TorBox 去获取。种子必须出现在库中并且带有文件。参见 [验证抓取](#verifying-a-grab)。

zurg 抓取到的发布会保留它所对应标题的 ID，也就是 Plex 用来匹配标题的每一个 ID：IMDb、TMDB，以及剧集的 TVDB。之后不会再根据名称重新识别它。这些 ID 会替换 DMM 或发布名称给它的任何 ID，但绝不会替换你手动设置的 ID。如果某个发布在 zurg 选中它之前就已经在你的库中，它可能是为别的内容添加的，因此只有在它没有 ID，或者已有的 ID 与之相同时，才会采用这些 ID。设置 [`rex_url`](../reference/config.md#rex) 后，抓取的电影会按这些 ID 作为该电影发送给 rex，即使 DMM 无法为它定位也一样。剧集的集数仍然按 DMM 的定位来编号，但会带上该剧的 ID。zurg 启动时，还会对已保存任务抓取过的每个发布做同样的处理，从而修复那些在此改动之前丢失了 ID 的发布。

## 配置 {#configuration}

```yaml
acquisition:
  quality: best
  prefer: usenet          # usenet (default), torrents, or best
  best_first: false       # true makes Radarr and Sonarr take the profile's best quality first
  max_nzb_age_days: 0     # skip Usenet posts older than this many days; 0, the default, takes any age
  max_size_gb: 0          # a cap on a film or episode, and each episode of a season pack; 0, the default, is none
  max_season_size_gb: 0   # a cap on each season a pack holds; 0, the default, is none
  exclude_words: [DV, HDR10+]  # never take a release whose name says these
  require_words: [REMUX]       # take only releases whose name says one of these
  prefer_words: [FraMeSToR]    # take a release whose name says these first, within its resolution
  rank_groups: true       # default; then the better release groups first, by TRaSH Guides' tiers
  check_streams: true     # default; set aside a release whose streams contradict its name
  upgrades: true          # default; swap a DMM wanted film for a better release when one comes out
  report_history: true    # default; tell DMM's wanted list what was taken and turned down
  upload_nzbs: true       # default; send DMM an NZB it asks for, anonymized
  audio_languages: [original]  # take only releases with this audio (any one), read from the streams
  subtitle_languages: [en]     # and with these subtitles
  audio_or_subtitles: false    # true: either list is enough
  strict_languages: false      # true: refuse a release whose languages cannot be confirmed
  concurrency: 8          # titles worked on at once (default 8, at most 200)
  indexer_concurrency: 3  # calls to one indexer at once (default 3, at most 16)
  pause_while_streaming: false  # true holds new downloads while zurg is streaming
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
      # type: newznab      # default, a Usenet indexer
    - name: my-trackers
      url: https://prowlarr.example
      api_key: YOUR_PROWLARR_API_KEY
      type: torznab        # a torrent indexer, handed to a debrid account
    - name: zilean
      url: http://zilean:8181/torznab
      type: torznab        # no api_key: Zilean takes none, and is asked without one
  sources:
    - name: plex-watchlist
      type: plex_watchlist
      enabled: true
      check_every_secs: 60
      remove_after_grab: true   # default; false keeps the watchlist intact
      only_new_items: true      # default; false works through the existing list
    - name: requests
      type: seerr
      enabled: true
      url: http://seerr:5055
      api_key: YOUR_SEERR_API_KEY
      check_every_secs: 60
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Radarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Sonarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
```

在运行 zurg 的实例上使用这些设置，需要配置 `nzb` 提供方或 `torbox_nzb` 账户（TorBox Pro），或者一个支持种子的 debrid 账户，也可以两者都配。来自 Newznab 索引器的 NZB 会保存到 `nzbs/` 目录中。`torbox_nzb` 账户没有可供核对的新闻服务器，因此这类下载是否完成，取决于 TorBox 是否已成功获取它。来自 Torznab 索引器的种子会被添加到 debrid 账户中，但只有当该账户已经缓存了这些种子时才会添加。如果两种账户都没有配置，这些来源就不会启动，获取页面会说明原因。Plex 需要现有的 `plex_token`。Seerr 需要它的基础 URL 和 API 密钥，这与 zurg 中的任何 Plex 设置相互独立。支持 URL 子路径，也支持以 `/api/v1` 结尾的 URL。Radarr 需要它的基础 URL（像 `/radarr` 这样的 URL base 以及结尾的 `/api/v3` 都可以）、来自 **Settings > General** 的 API 密钥，以及当它看到的 zurg 挂载路径与 zurg 不同时所需的 `library_path`，详见 [Radarr 的行为](#radarr-behavior)。Sonarr 使用同样的三项设置，详见 [Sonarr 的行为](#sonarr-behavior)。

这些设置都会在 zurg 启动时读取，与配置块中的其他内容一样。`indexer_concurrency` 同时限制搜索和 NZB 下载，因为索引器是按密钥而不是按端点计量的。索引器密钥常常被多个应用共用，经过在同时服务其他应用的密钥上的测试，每个密钥同时三个请求是较为安全的数值。

请保持名称和 Seerr URL 不变，它们用于标识已保存的队列。轮换 Seerr 密钥不会丢失队列。添加来源或修改其 URL 或凭据后需要重启。现有的 `watchlist:` 和 `plex_watchlist_enabled` 设置会通过自动生成的 `plex-watchlist` 适配器继续生效。一个显式的 `plex_watchlist` 来源（即使是禁用状态）会覆盖旧的启用开关。配置的 Plex 账户只能被一个 Plex 来源使用。共享的搜索设置会回退到 `watchlist:` 及其已有的默认值；未指定的索引器会回退到 watchlist/Stremio 的索引器。

## 按名称排除版本 {#excluding-releases-by-name}

```yaml
acquisition:
  exclude_words: [DV, HDR10+]
```

`exclude_words` 列出的是任何获取到的版本名称里都不能出现的词。
用它来让不支持杜比视界或 HDR10+ 的播放器不接收这些版本，同时仍然可以获取 4K。它对所有来源一视同仁：Plex 观看列表、Seerr、Radarr 和 Sonarr 都适用。它对 Usenet 和 torrent 的搜索结果同样适用。被它排除的版本永远不会被获取、保存、添加到 debrid 账户，也不会交给 Radarr 或 Sonarr。不设置它就不会排除任何内容。zurg 和 `config.yml` 中的其他配置一样，在启动时读取它。

## 保留 HDR 的 Dolby Vision 版本 {#keeping-dolby-vision-releases-with-hdr}

如果你的播放器需要 HDR 回退，请按需在 config.yml 中设置以下选项，然后重启 zurg。两者默认都为 false。

```yaml
acquisition:
  exclude_dv_only: true
  exclude_disc_images: false
```

使用 `exclude_dv_only` 时，标注为 DV、DoVi 或 Dolby Vision 的版本，其名称中还需同时带有 HDR、HDR10、HDR10+ 或 HDR10Plus 标签。`DV.HDR10` 和 `HDR.DV` 可以通过，而只有 `DV.HYBRID` 则不行。这项检查会同时查看索引器标题和账户上的种子名称。标签并不能保证实际视频能在你的设备上播放。

如果你想保留 hybrid 版本，就把 DV 从 `exclude_words` 中去掉。明确排除的规则依然生效，因此 `exclude_words: [DV]` 会同时拒绝两种版本。

## 排除完整光盘 {#excluding-full-discs}

在 config.yml 中设置 `acquisition.exclude_disc_images: true`，即可在自动获取时跳过整盘光盘镜像。默认值为 false。修改后需要重启 zurg。

搜索时会检查发布名称中是否包含 BDMV、ISO、BD25、BD50、BD66、BD100，或 COMPLETE BLURAY、COMPLETE UHD BLURAY。名称中带有 x264、x265、REMUX、BDRip 或 BluRayRip 的发布仍然可以被获取。抓取完成后，即使索引站缩短了标题，zurg 也会检查所选文件中是否有 ISO 镜像，或 BDMV、VIDEO_TS 文件夹。走到这一步才发现光盘，说明已经用掉了一次抓取。仅有独立的传输流文件，或仅有 BluRay 标签，不算作光盘。

## 要求发布名称中包含特定词语 {#requiring-words-in-release-names}

```yaml
acquisition:
  require_words: [REMUX]
```

当设置了 `require_words` 后,zurg 只会获取名称中至少包含以下一个词或短语的版本。只写一个条目(例如 `REMUX`)即可只获取 remux 版本。词语的匹配方式与 `exclude_words` 相同:全词匹配,不区分大小写。不设置该项则不做任何要求。

它会检查来自所有来源的自动种子和 Usenet 搜索结果的名称,其他过滤条件仍然生效。如果没有版本匹配,该标题会保留在 Wanted 列表中,zurg 之后会再次搜索。它还会关闭电影的流媒体回退功能。你在 DMM 中手动选择的版本即使不含这些词也会被获取。

在仪表盘的配置页面将其设为 **Require Words** 即可,从下一次搜索开始生效。如果手动修改了 `config.yml`,请重启 zurg。

## 观看时暂停下载 {#pausing-downloads-while-you-watch}

```yaml
acquisition:
  pause_while_streaming: true
```

如果新下载影响播放，请开启此选项。开启后，zurg 在播放电影或剧集期间，以及最后一次读取后的十秒内，都不会启动新的获取任务。[获取页面](#watching-it-work)中，排队的标题旁会显示 **waiting for streaming to stop**。等待不计为失败的尝试。

此选项默认关闭，同时适用于 Usenet 和 torrent。更改后需重启 zurg。已在运行的任务会继续完成。你自己添加到 zurg 的 NZB 和 torrent 仍会正常处理。在 DMM 中通过 **Send to zurg** 选中的版本，也会像其他任务一样等待。读取文件的库扫描同样可能让队列暂停等待。若重定向后的播放直接连接到你的 debrid 服务商，zurg 无法检测到这类播放，因此不会暂停任何任务。

## 按名称优先版本 {#preferring-releases-by-name}

```yaml
acquisition:
  prefer_words: [FraMeSToR, CiNEPHiLES]
```

`prefer_words` 列出一些单词（例如发布组名），用来把某个单词所在的发布排在同一分辨率的其他发布之前。匹配方式与 `exclude_words` 相同：按整词匹配，不区分大小写。列表有先后顺序：含第一个单词的发布排在含第二个单词的发布之前，依此类推。这只是优先级，不是过滤条件。如果没有任何发布含有这些单词，zurg 会按照没有这些单词时的做法来选择。

优先的发布永远不会越过分辨率的限制。使用 `quality: best` 时，任何发布组的 2160p 发布仍排在优先的 1080p 发布之前；使用 `quality: 1080p` 时，优先的 2160p 发布不会排在 1080p 发布之前。如果优先的发布组在更高分辨率下没有发布，仍会升级到更高分辨率。

它适用于所有来源，对 Usenet 和种子结果同样生效。使用 `radarr` 或 `sonarr` 来源时，配置文件仍须接受优先的发布。当 Radarr 或 Sonarr 将 zurg 用作下载客户端时，由它们自行选择发布，`prefer_words` 在这种情况下不起作用。不配置该项即表示不设任何优先。

无论来自哪个来源，如果电影发布名称中的年份与该电影的年份相差超过一年，该发布都不会被选用。有些索引器会把某些帖子归到另一部电影的 IMDb id 下：例如，一个索引器把 The Aswang Chronicles (2012) 归到了它 2014 年的续集名下。名称中没有年份的发布不会因此被拒绝。对于 DMM 的 Wanted 列表（它会发送电影的所有已知标题，包括原名、别名和译名），如果发布名称中没有完整包含其中任意一个标题，该发布同样会被拒绝：有个索引器把 Przesluchanie (1982) 归到了 An Affair (1982) 名下，而 `Rocky.2015` 并不是 *Rocky Horror Show Live*。名称可以在标题的副标题开始处结束，即冒号之后或带空格的破折号之后，因此 `Diana.2021` 就是 *Diana: The Musical*。带重音符号和变音符号的字母两种写法都能匹配，因此 `Les.Miserables` 和 `Verwuenscht.nochmal` 都算数。

名称的匹配方式如下：

- **只匹配整词。** 名称按由字母和数字组成的单词来读取。点号、空格、破折号、下划线、方括号和圆括号都用来分隔单词。大小写不影响结果。`DV` 会排除 `Avengers.Infinity.War.2018.DV.2160p.WEB.H265-RVKD` 和 `Mortal_Kombat_II_2026_COMPLETE_BLURAY_2160p_DV_HDR_TrueHD`。它不会排除 `DVDRip`、`DVD9`、`Come and See DvD 1`，也不会排除 *Adventures* 这类标题，因为它们都不包含 DV 这个单词。
- **短语按顺序匹配。** `Dolby Vision` 或 `DV HDR` 会匹配这些单词按此顺序相邻出现的情况，无论中间用什么符号分隔。
- **末尾的 `+` 属于单词的一部分。** `HDR10+` 是独立的单词。排除 `HDR10` 不影响 HDR10+ 发布，排除 `HDR10+` 也不影响普通的 HDR10 发布。要同时排除两者，就把两个都列出来。两个单词之间的 `+` 起分隔作用，例如 `DD+7.1` 或 `DV+HDR10`。
- **两类写法视为同一个单词。** 列表中的任意一种写法，都会排除该族中的所有写法。

  | 可写入的任一写法 | 排除包含以下任一写法的名称 |
  |---|---|
  | `DV`、`DoVi`、`Dolby Vision`、`DolbyVision` | `DV`、`DoVi`、`Dolby.Vision`、`Dolby-Vision`、`Dolby Vision`、`DolbyVision` |
  | `HDR10+`、`HDR10Plus` | `HDR10+`、`HDR10Plus` |

  其他写法不做别名处理。`HDR` 会排除包含 HDR 这个单词的名称，但不会排除 `HDR10`、`HDR10+` 或 `HDRip`。`WEB-DL` 会匹配 `WEB-DL`、`WEB.DL` 和 `WEB DL`，但不匹配 `WEBDL`。
- **只读取发布名称。** 即索引器在下载任何内容之前返回的标题。文件内部的内容不会被读取。如果一个杜比视界发布的名称中没有说明这一点，它不会被排除。

排除某个单词不会影响分辨率。即使排除了 `DV`，带普通 HDR 或 HDR10 的 2160p 发布仍会被选用，`quality: 4k` 仍会把 2160p 排在最前。被排除的发布视为未找到。电影或剧集搜索会持续翻阅每个索引器的结果页，直到找到十个可用的发布、索引器没有更多结果，或已读取十页为止。季搜索只读取一页，对于该页中没有可用发布的剧集，会单独搜索。如果某个标题的所有发布都被排除，它会以"no eligible releases"失败，与所有发布都超过 `max_size_gb` 的情况一样，之后会再次尝试。Seerr 的 4K 请求只接受 2160p 发布，因此当所有 2160p 发布都被排除时，它会等待。

### 排除规则与 Radarr 或 Sonarr 配置文件 {#exclusions-and-radarr-or-sonarr-profiles}

使用 `radarr` 或 `sonarr` 源时，先执行排除规则。被排除的发布版本永远不会交给 Radarr 或 Sonarr 的解析器。任何自定义格式分数都无法把它救回来，它也不算是配置文件的拒绝。其他所有发布版本都会按照 [Radarr 行为](#radarr-behavior) 和 [Sonarr 行为](#sonarr-behavior) 中的描述，由配置文件来判断。一个发布版本必须同时通过这两关。如果某个自定义格式给 Dolby Vision 的分数低于配置文件的最低分，它在 *arr 内部起的作用相同，保留它也没有坏处。

升级遵循同样的规则。如果能把文件提升到配置文件截止线的唯一发布版本都被排除了，文件就会停留在截止线以下，zurg 的升级流程会继续查找，但不会取走任何东西。这种情况出现在自定义格式给 Dolby Vision 打了很高的分，而截止分数又需要它的时候。解决办法是降低截止分数，或者从自定义格式中去掉这个分数。

当 Radarr 或 Sonarr 通过 `sabnzbd:` 或 `qbittorrent:` 配置块把 zurg 用作下载客户端时，它们会自己搜索索引器并亲自挑选发布版本。`exclude_words` 在这种情况下不起作用。请在 *arr 中排除相同的词：使用分数低于配置文件最低分的自定义格式，或者在发布配置文件中使用 **Must Not Contain**。

## 按发布组对版本排序 {#ranking-releases-by-group}

```yaml
acquisition:
  rank_groups: true   # the default
```

在同一分辨率的版本中,zurg 会优先选择更好的发布组。它使用 [TRaSH Guides](https://trash-guides.info/) 的分级,也就是许多 Radarr 和 Sonarr 配置所用的同一套列表:

| 顺序 | 发布组 |
|---|---|
| 第 1 | Tier 01(Remux、UHD Bluray、HD Bluray 或 WEB) |
| 第 2 | Tier 02 |
| 第 3 | Tier 03 |
| 第 4 | TRaSH 未排名的发布组 |
| 最后 | TRaSH 列为低质量(LQ)的发布组、劣质双音轨发布组,以及添加了原片没有的 Dolby Vision 或 HDR10+ 的发布组 |

优先级的先后顺序保持不变:

- **分辨率优先。** 使用 `quality: best` 时,Tier 01 的 1080p 版本绝不会排在 2160p 版本之前。
- **`prefer_words` 优先。** 你指定的发布组排在 Tier 01 发布组之前。
- **更便宜的 Usenet 下载优先。** 单文件的帖子仍排在 Tier 01 的压缩包组之前,只有在成本相同的帖子之间,分级才起作用。低质量发布组的帖子在其分辨率内依然排在最后。
- **不会丢弃任何内容。** 如果某个标题只有低质量版本,它仍会获得一个版本。

`quality: smallest` 以体积为准,因此不启用此功能。`radarr` 和 `sonarr` 来源也不启用,因为它们的配置文件自行给版本排序。设置 `rank_groups: false` 即可关闭此功能。

TRaSH 的列表与发布名称末尾的发布组进行匹配,匹配方式与 Radarr 和 Sonarr 相同。在来自真实媒体库的 19,816 个发布名称上,zurg 与 Radarr 的结果一致率为 99.6%,与 Sonarr 的一致率为 99.8%。其余大多是 Radarr 和 Sonarr 无法识别发布组的名称,例如以 `.REMUX.FraMeSToR` 结尾、没有连字符的名称,zurg 仍能识别出 FraMeSToR。

## 名称与实际内容不符的版本 {#releases-that-are-not-what-their-names-say}

```yaml
acquisition:
  check_streams: true   # the default
```

zurg 会用 ffprobe 读取一个资源的各路流（视频和音频），如果流的内容和它的名字对不上，就把它搁置。它只拒绝那些比名字所说的更差的资源：

| 名字上写的 | 当资源包含以下内容时搁置 |
|---|---|
| 2160p | 画面低于 3000x1600 |
| 1080p | 画面低于 1600x900 |
| HDR、HDR10、HDR10+、DV 或 Dolby Vision | 8 位画面，或 SDR 画面 |
| TrueHD、DTS-HD MA 或 DTS:X | 只有有损音频，例如 AC-3 或普通 DTS |
| Atmos | 既没有 TrueHD 也没有 E-AC-3 音频 |

它不会拒绝以下情况：

- **换了名字但同样好的资源。** 名为 DTS-HD MA、实际含 TrueHD 的 remux 会被保留。
- **无法读取的内容。** 很多探测结果不包含色彩传输特性，而 ffprobe 4.4 之前的版本也不会列出 Dolby Vision。探测结果中缺失的信息，不会成为拒绝资源的理由，只有探测结果中实际存在且与名字相矛盾的内容才会。
- **评论音轨。** 它们不算影片本身的音频。
- **光盘。** BDMV 文件夹、ISO 和 `.m2ts` 文件是逐个片段进行探测的，而且往往是花絮，所以不对它们做判断。
- **个别坏掉的剧集。** 只有当每一集都与名字相矛盾时，整季合集才会被拒绝。

这项检查与[语言检查](#how-a-release-is-judged)在相同的两个时间点运行：添加种子之前，使用 DMM 已经持有的探测结果（需要 `dmm_api_key`）；以及任何抓取完成之后，使用它自己的探测结果。被搁置的资源会被当作失效的帖子处理：它会被移除，接着尝试下一个候选，仪表板还会说明原因，例如"名字上写的是 HDR 或 Dolby Vision，但画面是 8 位的"。在 DMM 有探测数据的真实片库中的 6,905 个资源里，这项检查搁置了 2 个。如需关闭，请设置 `check_streams: false`。

## 按音频和字幕语言选择 {#choosing-by-audio-and-subtitle-language}

```yaml
acquisition:
  audio_languages: [original]   # or [de], [de, en], ...
  subtitle_languages: [en]
```

`audio_languages` 只会保留至少有一条列出语言音轨的资源，`subtitle_languages` 只保留至少有一条列出语言字幕的资源。哪个不写，哪个就不做任何筛选。两个设置对所有来源都生效。

每个列表同时也是一个优先顺序：语言排在前面的种子会排在只有后面语言的种子前面。`[de, original]` 有德语配音就选德语配音，没有就选原声。

zurg 是从资源的流里读语言的，不看资源名。大多数资源名里并不写语言，《寄生虫》的资源几乎没有一个写了 KOREAN。语言代码写 ISO 639 的两位或三位字母就行：`en`、`eng`、`de`、`deu` 和 `ger` 都能用。`german` 这种名字会在启动时被拒绝。

有些语言的配音或字幕会有区别，这时可以用代码指定具体版本：

| 写法 | 含义 |
|---|---|
| `es-419`, `es-ES` | 拉丁美洲西班牙语（Latino）或卡斯蒂利亚西班牙语 |
| `pt-BR`, `pt-PT` | 巴西葡萄牙语或欧洲葡萄牙语 |
| `fr-CA`, `fr-FR` | 魁北克法语（VFQ）或法国法语（VFF、VFI） |
| `nl-BE` | 佛兰德语 |
| `yue`, `cmn` | 粤语或普通话 |
| `zh-Hant`, `zh-Hans` | 繁体或简体中文字幕（`zh-TW` 和 `zh-HK` 按繁体处理，`zh-CN` 按简体处理；粤语音频请写 `yue`） |
| `nb`, `nn` | 挪威语书面语（Bokmål）或新挪威语（Nynorsk） |

只写基础代码时会包含该语言的所有版本：`es` 同时包含 Latino 和卡斯蒂利亚，`zh` 同时包含粤语和普通话，`no` 同时包含 Bokmål 和 Nynorsk。语言后面如果跟着 zurg 无法识别的部分，例如 `es-latam`，会在启动时被拒绝。zurg 是通过音轨的标题判断它属于哪个版本的，因为流里的信息 zurg 读不出来。标题里可能写着 "Latino"、"Spanish (Latin American)"、"Castellano"、"French (Canada)"、"VFQ"、"Portuguese (Brazilian)"、"Chinese (Cantonese)" 或 "繁体中字"。如果音轨标题什么版本都没写，它不会因此被拒绝。资源名在有标注时可以用来判断，比如 `Dual-Lat`、`[Castellano]`、`MULTi.VFQ`、`VF2`、`PT-BR` 或 `[ES-LA]`。资源名永远不会拒绝任何东西，而且音轨标题的优先级比资源名高。以 `[es-419, es]` 为例，zurg 按顺序选择：标题为 Latino 的音轨；资源名为 Latino 且音轨没有标题的；没有标题的音轨；资源名为 Castellano 且音轨没有标题的；最后是标题为 Castellano 的音轨。如果你的家里是拉丁美洲人，可以这样设置：

```yaml
acquisition:
  audio_languages: [es-419, es]  # Latino first, then Castilian
  subtitle_languages: [es]
  audio_or_subtitles: true       # or any audio with Spanish subtitles
```

`audio_or_subtitles: true` 表示只要资源有音频或字幕之一就保留，不需要两者都有。有音频的资源会排在只有字幕的资源前面。

`original` 指作品制作时使用的语言，以 TMDB 的记录为准：《寄生虫》是韩语，《坠落的审判》是法语。zurg 会向 DMM 查询这个信息，所以需要设置 `dmm_api_key`。没有这个 key 的话，`original` 不会做任何筛选。

### 版本如何被评判 {#how-a-release-is-judged}

- **在添加种子之前。** DMM 会保存任一 zurg 实例分析过的每个资源的 ffprobe 数据。设置 `dmm_api_key` 后，zurg 只需一次调用，就能读取所有种子结果的这些数据。如果某个种子的音轨里没有所需语言，它就永远不会被添加。有所需语言的种子会排在完全未知的种子前面。2026 年 10 月 25 日对五部电影的测量显示，对于 Real-Debrid 已缓存的种子，DMM 大约有三分之一保存了这些数据。
- **抓取之后。** 每次抓取（无论是种子还是 Usenet）进入库之后，都会被探测一次：有 DMM 数据就用 DMM 的，没有就用 ffprobe。如果抓取到的资源音轨里没有所需语言，它会像失效的帖子一样被放到一边。它会从 debrid 账户中移除，或从监视目录中删除，下一个候选资源会立即被尝试。仪表盘会说明原因，例如"它没有英语音轨，只有法语"。
- **升级时保留语言。** 当 DMM 的 Wanted 列表把某部电影升级到更高分辨率时，新资源必须包含至少与被替换版本同样靠前的语言（按你的列表顺序）。拉丁美洲 1080p 版本不会被换成西班牙（卡斯蒂利亚）语的 2160p 版本。
- **语言未知的资源会被接受**，除非开启了 `strict_languages`。不会因为无法读取某些信息就拒绝一个资源。这包括没有标记的音轨、标记为 `und` 或 `mul` 的音轨、只能通过压缩包访问的资源，或者一分钟内没有完成探测的情况。zurg 会记录日志，说明它是按原样接受的。
- 设置 `acquisition.strict_languages: true`，可以要求抓取后必须匹配语言。未探测的媒体文件可能会因为时长未知而阻止整个合集。每个主视频都必须确认每个所请求的语言列表，或者在设置 `audio_or_subtitles: true` 时满足任一列表。与匹配音轨并存的未标记音轨没有问题。如果没有可用的视频探测结果，或者无法确认所需语言，zurg 会删除该抓取结果并尝试下一个候选资源。探测失败时，这可能会拒绝一些实际上可以播放的资源。如果没有语言列表，该设置不起作用。若要单独跳过光盘镜像，请设置 `acquisition.exclude_disc_images: true`。

评论音轨和音频描述音轨不算作电影的音频，评论字幕也不算作电影的字幕。这也包括仅在标题中标注为评论的音轨，例如《寄生虫》中的"Commentary by Bong Joon Ho"。标题中带有 forced（forzados、forcés）、signs 或 songs 的字幕轨道不算作字幕。仅有 forced 标志并不会排除某个音轨：外语电影的 remux 版本会把完整的英语字幕标记为 forced，以便播放器显示它们。

只判断资源的主视频文件，即长度至少为最长文件五分之一的文件。附加内容的配音通常比电影少。在季度合集中，每一集都必须具有所需语言。

因语言问题被放到一边的资源会在 30 天内一直被搁置，与失效的帖子一样，即使你之后更改了语言设置也是如此。

## DMM Wanted 列表 {#dmm-wanted-list}

DMM 赞助者可以在 debridmediamanager.com 的页面上点击 **Want** 按钮，把电影和剧集加入 Wanted 列表，列表可在 `/wanted` 查看。只要设置了 `dmm_api_key`，zurg 就会读取这个列表，无需做其他配置。不需要挂载任何东西，也不涉及 Sonarr 或 Radarr。这个源名为 `dmm-wanted`，每 60 秒轮询一次。

- **会获取什么。** 电影只获取一次，之后如果有升级版本（见下文）才再次获取；当 `quality` 是列表时，则按每个分辨率各获取一份（见下文）。剧集会获取所选季中已播出的集数；如果整部剧都在列表中，则获取每一季的已播出集数。新播出的集数也会陆续获取。DMM 会为每个标题提供 IMDb、TMDB 和 TVDB ID、年份，以及剧集目前已播出的集数（编号与 TMDB 的编号方式相同）。特别篇从不列出。仍在播出的季会以零散集数的形式获取，因为还没有整季的合集可用。
- **何时搜索。** 电影会在它登陆家庭影院时开始搜索：如果 TMDB 知道它最早的数字版、实体版或电视发行日期，DMM 会发送该日期，zurg 等到当天为止，之后每两分钟搜索一次，持续六小时，然后每十分钟搜索一次，直到发行后两天。这与[新剧集](#sonarr-behavior)的处理方式相同。从不使用影院上映日期：WEB-DL 通常在数字版发行时才上线。剧集的最新一集也按同样方式定日期，如果 DMM 知道播出时间，则精确到小时。没有日期的标题按普通的重试规则处理，重试间隔最长一周，列表中的内容也绝不会[暂停](#persistence-and-recovery)。等待下次尝试的电影，如果 DMM 在下次轮询时发现有新的 Usenet 帖子提到它，就会在那时搜索。
- **下载到哪里。** 与其他任何源相同：来自 Newznab 索引器的 NZB 会交给本实例的 Usenet 后端，来自 Torznab 索引器的种子则会放到已缓存该内容的 debrid 账户上，具体取决于 `prefer` 优先选择哪一个。`quality`、`max_size_gb`（对于季合集，按每集计算）、`exclude_words` 和[语言](#choosing-by-audio-and-subtitle-language)设置都会生效；如果你写了 `max_season_size_gb`，它也会生效。
- **索引器。** 如果在 `acquisition:`、`watchlist:` 或 `stremio:` 下没有写任何索引器，这个密钥会同时搜索 DMM 自己的索引器：它的 Usenet 索引器，以及 DMM 知道已在 Real-Debrid 或 AllDebrid 上缓存的种子（`/api/torznab/cached`）。只要你写了任何索引器，这两者都会被替换。
- **确认。** zurg 检查过某部电影的下载后，会通知 DMM，这部电影就会从 zurg 读取的列表中移除，除非它还在等待升级或等待它的另一份副本（见下文）。`/wanted` 会显示移除的时间。剧集会一直留在列表中，并持续被跟踪，直到你在 DMM 上将其删除。删除某个标题后，zurg 就会停止处理它。
- **升级。** 如果电影的发行名称标明的分辨率低于 `quality` 所要求的（`best` 和 `4k` 为 2160p，`1080p` 为 1080p，`720p` 为 720p），它会留在列表中。当出现分辨率更高的发行版本时，只要它标明的分辨率高于 zurg 现有的副本，zurg 就会获取，直到拥有 `quality` 所要求分辨率的那一份。更好的副本通过检查后，旧副本会被删除，但前提是它是由 zurg 获取的，并且从 2026-10-30 的夜间构建版本开始生效：种子来自 zurg 为其添加的账户，NZB 来自监视目录。如果旧副本原本就是你自己的，则保留；如果其中任何内容已被放到 `__magic__` 下（例如由 Radarr 导入），同样保留。发行名称未标明分辨率的版本永远不会被升级，`quality: smallest` 也不会升级任何内容。在出现更好的发行版本之前，大约每周搜索一次这部电影，并且它永远不会被[暂停](#persistence-and-recovery)。此功能默认开启；在 `acquisition:` 块中设置 `upgrades: false` 即可关闭。
- **每个分辨率各一份副本。** 当 `quality` 写成列表时，例如 `[1080p, 4k]`，每部电影和每一集都会按列表中的每个分辨率各保留一份副本。参见[多个分辨率各保留一份副本](#a-copy-at-each-of-several-resolutions)。
- **没有下载账户时。** 如果实例没有 `nzb` 提供方、没有 `torbox_nzb` 账户（TorBox Pro），也没有支持种子的 debrid 账户，它就不会读取这个列表。

**同一个密钥上运行两个 zurg 时，两者都会获取每个标题。** 它们读取的是同一个列表，因此请只在其中一个上运行 Wanted 列表，并在其他实例上将其设为禁用：

```yaml
acquisition:
  sources:
    - name: dmm-wanted
      type: dmm
      enabled: false
```

赞助过期或密钥被重置后，列表会停止工作。zurg 会记录一条警告，说明 DMM 拒绝了 `dmm_api_key`，并在一小时后再次请求，或在你设置新密钥后立即请求。已经获取的内容会保留在你的媒体库中。

### zurg 向 DMM 报告的 Wanted 标题信息 {#what-zurg-tells-dmm-about-a-wanted-title}

zurg 会为每个标题保存一份获取历史，不论来源是哪里：它取过并确认的每个 release，它抓取或尝试过但拒绝的每个 release 及其原因，每次没有找到任何内容的检查，以及之后被替换或删除的每个 release。每个标题最近的五条显示在其阶段下的[获取页面](#watching-it-work)上，最近的十条则在 `/acquisition/status.json` 中以 `history` 形式提供。每个标题保留最新的 100 条事件。同一个 release 因同一原因被拒绝，无论遇到多少次，都只算一条事件；一个标题每隔半小时以相同方式失败，也只保留一条对应事件。

对于 Wanted 列表，zurg 会把这份历史发送给 DMM，并在 `/wanted` 页面中展示。

```yaml
acquisition:
  report_history: true   # the default
  upload_nzbs: true      # the default
```

每条事件发送的内容包括：事件发生的时间、release 的名称、大小、发布日期和分辨率、季和集、种子的 info hash 或 NZB 的 SHA-256、以代码形式给出的原因，以及部分原因附带的一句详细说明。对于剧集，还会发送 zurg 已拥有哪些已播出的集、缺少哪些集。只有当 zurg 为某一集取得了 release 并通过检查，或者它的搜索所对应的 release 已经在库中时，这一集才算已拥有。如果你自己添加了一个 zurg 搜索无法匹配的 release，这一集不计入已拥有：zurg 仍会继续寻找它，在 zurg 取得某个 release 之前，DMM 会将其显示为缺失。zurg 绝不会发送索引器的名称、NZB 链接、账户名称、库 ID 或路径。设置 `report_history: false` 则不发送任何内容，历史记录仅保留在获取页面上。

DMM 会把赞助者的 zurg 取得并确认的 release 作为提示提供给其他赞助者的 zurg，但不会透露这些 release 原属于谁：

- 其他人**取得**的 release，会作为该标题的又一个候选。在相同分辨率的 release 中，zurg 会优先尝试它，并且和处理搜索结果一样，受 `quality`、`max_size_gb`、`exclude_words`、语言规则以及获取后检查的约束。它绝不会在未经查看的情况下被直接取用，这一点与你从 DMM 自行发送的 release 不同。
- 两个或更多赞助者的 zurg **拒绝**的 release，若其性质如此（不是该影片、没有视频、是样本、或文章已失效），则会被跳过。zurg 自己不会把这样的 release 报告为被拒绝，因为它并未检查过该 release。

当 zurg 从你自己的某个索引器取得一个 NZB 时，DMM 可能会请求该文件，以便将该 release 提供给其他赞助者。此时 zurg 会上传一份匿名化的副本：保留文件的主题（subject）、文章的大小、编号和消息 ID，以及 NZB 中若有的密码。在此之前，索引器写入下载内容的所有信息都会被移除：其他所有 meta 标签、注释、发布者、日期和新闻组，因为有些索引器会为每个账户设置不同的这些内容。zurg 报告的 SHA-256 即为该副本的哈希值。DMM 自己提供的 NZB 绝不会被回传，匿名化之后超过 8 MB 的 NZB 也不会上传。设置 `upload_nzbs: false` 则不上传任何文件，但仍会报告历史。

较旧版本的 DMM，或你自行托管的 DMM，没有这些端点。此时 zurg 会在六小时后重试，并像以前一样进行获取。DMM 会跳过它无法读取的事件并保存其余部分；zurg 会记录被跳过的内容，且不会再次发送。

### 每种分辨率各保留一份副本 {#a-copy-at-each-of-several-resolutions}

为 `quality` 写成列表，可以让 DMM Wanted 列表中的每部电影、每一集剧集都在每个分辨率下保留一份副本。例如，1080p 的电视可以直接播放 1080p 版本，而不必转码 4K 文件：

```yaml
acquisition:
  quality: [1080p, 4k]
```

每份副本选择的是不超过其自身分辨率的最佳版本，绝不会选择高于它的版本。1080p 副本不会选择 2160p 版本，也不会选择文件名中未标明分辨率的版本，因为那样的版本可能是任何规格。4K 副本只有在无法选择任何标明了分辨率的版本时，才会选择这类未标明分辨率的版本，并且会一直保留它，因为未标明分辨率的版本从不会被升级。每份副本各自升级，最高升级到各自的分辨率。如果两份副本会选择同一个版本，它们就共用一份副本，只有当两者都不再持有该版本时，这份副本才会被删除：

| 已发布的版本 | 1080p 副本 | 4K 副本 | 你的库中 |
|---|---|---|---|
| 720p | 720p | 同一个 720p | 720p |
| + 1080p | 升级为 1080p | 升级为 1080p | 1080p |
| + 2160p | 保持不变 | 升级为 2160p | 1080p 和 2160p |

仅以 2160p 发布的电影会立即获得其 4K 副本；等到出现 1080p 或更低分辨率的版本时，再获得其 1080p 副本。在此之前，它大约每周搜索一次，且不会被搁置。只有当每份副本都持有一个它认为不能更好的版本后，这部电影才会从 zurg 读取的列表中移除。

- **列表可以写什么。** 从 `4k`（或 `2160p`）、`1080p` 和 `720p` 中选取两个或更多，每个只写一次，顺序和大小写不限。写其他内容时 zurg 会拒绝启动，并提示 `acquisition.quality lists resolutions, each once: 4k, 1080p or 720p`。只有一个值的列表会被当作该值处理，因此 `[1080p]` 等同于 `quality: 1080p`，只保留一份副本；这里应写 `4k`，因为 `[2160p]` 会被拒绝。
- **只能写在 `acquisition:` 块中。** `watchlist:` 下的 `quality` 只能是一个值；在那里写列表会导致 zurg 无法启动。配置页面上的画质设置只编辑 `watchlist.quality`，如果已经写了 `acquisition.quality`，它就不起作用。
- **剧集**会按每个分辨率分别跟踪：每份副本各自获取不超过其分辨率的整季合集和剧集，并且会为每份副本各自查找新剧集。只有当某一季没有更高分辨率的单集发布时，副本才会获取该季合集，且上限为自身分辨率：4K 副本会获取 2160p 单集，而不会获取 1080p 合集。单集不会被升级，因此如果某集在获取时只有 720p 版本，那么两份副本中它都会保持为 720p。你从 DMM 发送的剧集只获取一次，而不是每个分辨率各获取一次。这一行为从 2026-11-08 的每夜构建版开始生效；在此之前，剧集只保留一份副本，分辨率为列表中的最高值。
- **仅适用于 DMM Wanted 列表。** 其他所有来源仍然只获取一份副本，选择方式就像 `quality` 只写了列表中最高的那个分辨率：对它们而言，`[1080p, 4k]` 等同于 `quality: 4k`，`[720p, 1080p]` 等同于 `quality: 1080p`，而后者在没有 1080p 版本时仍会选择 2160p 版本。
- **设置 `upgrades: false` 时**，每份副本保留它获取到的第一个版本。如果当前只有 720p 版本，两份副本都会永久保持为这个 720p 版本。
- **在你写入列表之前获取的电影和剧集**（对于剧集，指 2026-11-08 每夜构建版之前获取的）会被重新获取，每个分辨率各一份副本。如果某份副本的最佳版本已在你的库中，就直接使用它。zurg 不会删除之前获取的副本：如果新副本要替代它，请自行删除旧的。
- **改回单一值**时，现有副本保持原样。
- **电影首份副本入库后，`/wanted` 会显示为已获取**，并列出 zurg 获取的第一个版本。它不会显示仍在等待哪个分辨率。在你写入列表之前获取的电影，可能仍然显示当时等待的分辨率为"waiting for"。

### 从 YouTube 串流一部电影 {#streaming-a-film-from-youtube}

许多想看的电影，索引器里都找不到，但它们在 YouTube 上，由制作它的电影公司整部上传。设置 `acquisition.youtube` 后，zurg 会直接从这个上传版本串流这部电影，而不是留着不去获取。什么都不会下载。

```yaml
acquisition:
  youtube:
    cookies: /home/you/zurg/youtube-cookies.txt   # required: a signed-in account's cookies (Netscape format)
    # ytdlp_binary: yt-dlp                        # default; the standalone build
    # js_runtime: node                            # default; yt-dlp needs one to read YouTube's player
    # channels: [UC1D36wr10qyCfisHulZ5G8Q]       # the channel ids uploads are taken from
    # searches_per_hour: 20                       # default; films looked for on YouTube in an hour
```

- **何时。** 只针对 DMM Wanted 列表上的电影，并且只有在索引器返回的内容都无法使用时才会启用：没有任何资源能通过 `quality`、`max_size_gb`、`exclude_words` 以及标题和年份检查，或者所有资源都被确认已失效（且每个索引器都有回应）。剧集和升级永远不走这条路，设置了 `audio_languages` 或 `subtitle_languages` 时也不走，因为无法读取上传视频的语言。只有 Wanted 列表会使用串流：如果 Plex 观看列表也想要这部电影，那么即使有串流，也不算解决，因为 Plex 无法播放它，观看列表会继续寻找资源。
- **频率。** 每小时最多查找 `searches_per_hour` 部电影（默认 20 部：1,820 部电影需要四天），一次一部。YouTube 没有的电影，会在一天后再次查询，重启后也一样。
- **选用哪个上传。** zurg 会用标题和年份在 YouTube 上搜索，如果 DMM 提供了原片名，也会搜原片名。只有同时满足以下条件的上传才会被采用：来自 `channels` 中的某个频道；时长至少为电影片长的 90%，如果 DMM 不知道片长则至少为一小时；标题以电影标题开头（例如 `'Separada' FULL MOVIE | ...`），没有写其他年份，并且不是预告片、先导片、片段或 `Part N`。在符合条件的上传中，zurg 选择最长的，其次是观看次数最多的，然后检查 YouTube 能否同时串流出画面和声音。
- **频道。** 默认列表是菲律宾电影公司自己的频道：ABS-CBN Star Cinema、Regal Entertainment、VIVA Films、SOLAR WATCH NOW、OctoArts Films、CineMo 和 Cinema One。在 2026-10-31 的一份 Wanted 列表中随机抽取的 100 部未获取电影里，65 部有完整长度的上传，其中 33 部来自这些频道；其余的是转载（每一部迪士尼电影都是），而对于新片，则是标题写着 "full movie" 的骗局。写入 `channels` 会替换整个列表。频道 ID 是其地址中的 `UC...` 部分，或者运行 `yt-dlp --print channel_id <a video's page>` 输出的结果。
- **你会得到什么。** 电影会被命名为 `Title.Year.1080p.YouTube.WEB-DL`，DMM 会被告知已获取（`youtube:<video id>`）。rex 会将它作为 HLS 项目放入你的电影库，通过 zurg 读取。Jellyfin 和 Kodi 得到的是 `__magic__/__movies__/Title (Year) {tmdb-N}/Title (Year) {tmdb-N}.strm`（需开启 `__magic__`）。`.strm` 中的地址是 zurg 自己的地址，来自 [`base_url`](../reference/config.md)，不需要登录。两种地址都指向 zurg 提供的播放列表，其中每个分段的地址也都在 zurg 上，由 zurg 自己从 YouTube 获取。zurg 使用 yt-dlp 解析串流，并保留到其过期前一小时。分段地址有效期为一天；稍后回来的播放器会重新读取播放列表。
- **升级。** 只要 `upgrades` 开启，已串流的电影就会留在 Wanted 列表上。此后出现的任何该电影的资源，无论分辨率如何，都会替换串流：一旦新资源通过检查，串流、它的 `.strm` 和 rex 项目都会被删除。

限制：

- **Plex 无法播放。** 它不是挂载点上的文件。请使用 rex、Jellyfin 或 Kodi。
- **必须提供 cookies。** 没有已登录账号的 cookies，YouTube 提供的地址大多只有分开的视频和音频，或者根本没有，所以 zurg 会关闭备用方案启动，并说明原因。请从已登录 YouTube 的浏览器导出 cookies，最好与 zurg 在同一网络中。在该浏览器中退出登录会使 cookies 失效。
- **每个字节都经过 zurg。** 不会重定向到 YouTube：rex 会在其转码器发出的每个请求中附带其来源的登录信息（包括被重定向的请求），而 YouTube 会将串流与解析它的地址绑定。因此，任何能连接到 zurg 的播放器都能播放它，流量也全部由 zurg 承载。

## 将 Seerr 当作 Radarr 和 Sonarr {#seerr-as-a-radarr-and-sonarr}

zurg 可以模拟成一个简易的 Radarr 和 Sonarr,这样 Seerr 就能像发给任何 *arr 那样把请求发给它。它可以和下面基于轮询的 `type: seerr` 源一起使用,也可以单独使用。

```yaml
arr:
  enabled: true
  api_key: ""          # empty: generated and kept in data/arr-apikey
  on_delete: unwatch   # the only value for now: a delete stops zurg acquiring
  import_from_seerr:   # optional; see below
    url: http://seerr:5055
    api_key: "…"
```

其余内容仍然放在 `acquisition:` 下:索引器、`prefer`、`max_size_gb`、`max_season_size_gb`、排除规则。必须有可搜索的来源:`acquisition.indexers`;如果它为空,则使用 `watchlist:` 的索引器;再不行就用 Stremio 插件的索引器;如果设置了 `dmm_api_key`,最后用 DMM 自带的索引器。`acquisition.sources` 可以为空。

### 设置 Seerr {#setting-up-seerr}

在 Seerr 中，进入 **Settings → Services**，添加一个 Radarr 服务器和一个 Sonarr 服务器，填入 zurg 的 host 和 port、API key（`arr.api_key`，或者 `data/arr-apikey` 里的那个），并在下面选一个作为 **URL Base**。密钥文件只有运行 zurg 的那个用户可以读取；在 Docker 镜像中，用 `docker exec zurg cat /config/data/arr-apikey` 来读取。每个服务器都使用同一个密钥，所以新的密钥需要粘贴到所有服务器里。

| URL Base | 接收的内容 |
| --- | --- |
| `/arr/radarr` | 电影，低于 2160p |
| `/arr/radarr-4k` | 电影，仅 2160p（勾选 **4K Server**） |
| `/arr/sonarr` | 剧集，低于 2160p |
| `/arr/sonarr-4k` | 剧集，仅 2160p（勾选 **4K Server**） |

Seerr 的添加请求不会说明某个服务器是不是它的 4K 服务器，所以由路径来决定：不带 `-4k` 的路径不接收 2160p 的发布版本，带 `-4k` 的路径只接收 2160p。只有 1080p 可用时，4K 请求会一直等待。同一部影片的 1080p 请求和 4K 请求是两次独立的抓取。如果希望用户看到 **Request in 4K**，也要添加 4K 服务器。

质量配置文件对应 `quality` 的取值（`best`、`4k`、`1080p`、`720p`、`smallest`）。服务器上设置的，或者请求时选择的配置文件，会替换该请求的 `acquisition.quality`，并且只在该路径所接收的范围内对发布版本进行排序。根文件夹是占位符 `/zurg`；发布内容最终放到哪里由 zurg 决定。

与 SABnzbd 和 qBittorrent 的端点一样，`/arr/*` 不经过 basic auth，只通过 API key 进行验证，而这正是 Seerr 发送的全部内容。

### Seerr 能看到的内容 {#what-seerr-sees}

- **请求添加失败。** zurg 无法处理的请求（缺少 TMDB 或 TVDB ID、未知的配置、没有受监控的季、特别篇）会返回错误，因此 Seerr 会将其标记为失败，它的 **Retry** 按钮可以正常使用。
- **进度。** Seerr 每分钟读取一次 `/queue`。每个未完成的任务都会显示其阶段（`queued`、`searching`、`checking`、`retrying`、`parked` 等）作为状态，并在消息中说明它为什么在等待：例如，4K 请求如果没有 2160p 的版本，就会在这里提示。zurg 不下载任何内容，因此没有百分比：size 和 size left 都是 0。一部剧集会为每个请求的季生成一个条目。
- **剧集包含第 1 到 100 季。** 在 Seerr 查询时，zurg 还不知道一部剧集有哪些季，而当查询结果中没有列出它的任何一季时，Seerr 会让请求失败（`Sonarr does not have seasons …`）。因此，无论是否设置了 `dmm_api_key`、是否能连接到 Seerr，每部剧集在查询结果和添加之后都会列出第 1 到 100 季，并且只监控 Seerr 请求的那些季。其他季不会被搜索。第 100 季以上的季，或第 0 季（特别篇），无法被请求。
- **可用性**仍然由 Seerr 自己的媒体服务器扫描来决定。
- **删除。** 在 Seerr 中删除媒体后，zurg 会停止获取它。zurg 已经放入库中的内容会保留在库里。

Seerr 添加的内容保存在 `data/arr.json` 中。

### 与轮询源并存 {#beside-the-polling-source}

`arr:` 端点和 `type: seerr` 源可以同时运行。两者都看到同一个请求时,该请求只会被抓取一次:arr 路径选择的版本与轮询源相同(4K 或非 4K),两者共享同一份回执。

`arr:` 和 `type: seerr` 各自都是完整的独立选项:可以只用其中一个,也可以两个都用。两者读取的是同一批请求,所以请选其一。两者同时开启时 zurg 会在启动时发出警告,而 `import_from_seerr` 可以把未完成的请求迁移到 arr。

Seerr 只会向 Sonarr 发送剧集的 TVDB id 和标题,而 zurg 通过 TMDB id 来识别剧集,并根据已播出的剧集构建每一季。arr 会查询这两个 id,只查一次,并把 TMDB id 保存在 `data/arr.json` 中:

1. 设置了 `dmm_api_key` 时,通过 DMM 的元数据查询:按标题搜索,并取出 ids 中带有 TVDB id 的那个结果。如果 TMDB 对某部剧集的命名不同,在这里就找不到它。
2. 否则,或者 DMM 没有返回结果时,从 zurg 已知的各个 Seerr 中查询(即 `type: seerr` 源或 `import_from_seerr`)。

两者都没有的话,剧集会保留 TVDB 键和整季目标。此时其他想要同一季的源(例如 Plex 的 watchlist)可能会再次抓取它。

### 从轮询源迁移 {#moving-from-the-polling-source}

要停止轮询，只通过 `/arr` 接收请求：

1. 添加 `arr:` 配置块，并将 `import_from_seerr` 指向同一个 Seerr，然后按上面的说明在 Seerr 中添加服务器。
2. 启动 zurg。它会将已批准且未完成的请求加入队列（只执行一次），并记录数量。Seerr 自己无法重新发送这些请求：它的重试只处理失败的请求，而在没有配置任何 *arr 时批准的请求从未被标记为失败。
3. 删除 `type: seerr` 源。如果没有 `dmm_api_key`，请保留 `import_from_seerr`：之后剧集的 TMDB id 和集数都是在这里查询的。导入本身只运行一次。

无法导入的请求会被记录到日志中，并在下次启动时再次尝试导入，直到所有请求都成功为止。

## Seerr 的行为 {#seerr-behavior}

适配器遵循 seerr-team/seerr 的[请求路由](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/routes/request.ts)、[状态定义](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/constants/media.ts)和[API 约定](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/seerr-api.yml)。

- 用 `X-Api-Key` 轮询所有页的已批准请求。某一页失败时，会保留之前的队列，并暂停该来源的工作。
- 获取前会再次检查批准状态。Pending、declined、failed、completed、removed 和已经可用的请求都不会触发抓取。
- 通过 Seerr 解析 ID。电视剧的获取只限于已批准的请求季，以及这些季中已知已播出的剧集。只有部分剧集的季会保持 pending。
- 4K 和非 4K 分开处理。1080p 的版本无法满足 4K 的请求。
- 成功获取后，每 30 分钟重新检查一次未完结的请求，找出请求季中新播出的剧集。未公布的剧集只有在出现在 Seerr 的元数据中后才会变成待办任务。
- 所有已知剧集都播出后，优先使用合集包。仍在播出的季使用单集。不支持特别篇（season 0）。如果批准的请求包含 season 0，就完全不会获取，并且会一直失败，直到它被 parked（暂停）为止。
- 不会对请求状态或可用性做任何写入。Seerr 的媒体服务器扫描会报告实际的可用性，并通知请求者。保存 NZB 并不能证明它已被索引或可播放，所以引擎会先检查，然后才把某一季计为已获取。

请把 Seerr 的媒体库扫描配置为包含本实例所服务的媒体库。如果 Sonarr/Radarr 已经在获取同样的请求，请先关闭这个重叠的工作流，再启用本适配器。适配器不会模拟 *arr 服务器，也不会改变 Seerr 的服务设置。轮询机制负责重启后的恢复，因此不需要 webhook。

## Radarr 的行为 {#radarr-behavior}

Radarr 保存片单，并管理媒体库。zurg 负责搜索和下载。Radarr 从不搜索，也从不抓取资源：zurg 读取 Radarr 想要的内容，从自己的索引器中挑选一个资源，用新闻服务器（`torbox_nzb` 账户下使用 TorBox 的获取功能）或持有该资源的 debrid 账户进行检查，然后把视频放进 `__magic__` 里对应电影的文件夹，并让 Radarr 只重新扫描这一部电影。没有任何内容被复制：视频只是 zurg 媒体库中的一个文件，Radarr 在它的文件夹里看到的就是这个文件。

### 设置 Radarr {#setting-up-radarr}

1. **根文件夹位于 `__magic__` 内，再下一级。** 例如
   `/mnt/zurg/__magic__/movies`（macOS 上为 `/Volumes/Zurg/__magic__/movies`，
   Windows 上为 `Z:\__magic__\movies`）。不能是 `__magic__` 本身，也不能是
   `__magic__/__all__`，后者会列出库中的每个版本。文件夹位置不在这里的电影会被跳过，
   并在 zurg 的日志中记录一条警告。在 Windows 上，只有当 Radarr 与 zurg 运行在同一个登录会话中时，
   Radarr 才能看到 `Z:`，所以不要把它作为 Windows 服务运行：参见
   [会话规则](../setup/windows.md#keeping-it-running-the-session-rules)。
2. **导入列表，并关闭添加时搜索。** 随你怎么添加电影（手动添加、列表，或让 Seerr 指向 Radarr）。
   添加时保持 **Search for Movie** 关闭，因为搜索工作由 zurg 完成。
3. **不需要索引器，也不需要下载客户端。** 如果 Radarr 已经配置了它们，
   它可能会和 zurg 一起抓取资源，所以对于由 zurg 管理的电影，请关闭其索引器的自动搜索（或直接删除这些索引器）。
4. **`library_path` 是 Radarr 看到 `__magic__` 的路径。** 如果 Radarr 与 zurg 运行在同一台机器上，
   并且能看到 zurg 挂载的位置，就不用填写它：默认值为 zurg 的 `mount_path` 加上 `/__magic__`。
   如果 Radarr 运行在容器中，而容器挂载 zurg 的位置不同，就把它设置为该路径，
   例如 `/data/zurg/__magic__`。这样，位于 `/data/zurg/__magic__/movies/Heat (1995)` 的电影就会被放到
   zurg 的 `__magic__` 中的 `movies/Heat (1995)`。Windows 路径如 `Z:\__magic__` 同样适用。
   Radarr 容器的方案仅适用于 Linux 主机：macOS 和 Windows 上的 Docker Desktop 会在虚拟机中运行容器，
   将 zurg 的挂载传入其中的做法未经测试，因此在这些系统上请原生运行 Radarr。

   如果 Radarr 还会从 zurg 的 [SABnzbd](sonarr-radarr.md) 或
   [qBittorrent](sonarr-radarr-torrents.md) 端点接收抓取任务，它必须通过与根文件夹相同的卷，
   在 `library_path/__all__` 处看到它们的下载文件夹，否则从中导入的每个文件都会变成整个文件的副本。
   zurg 会询问 Radarr 它在哪里看到这两者，当两者无法共享挂载时，会在抓取页面、日志以及 `zurg doctor` 中说明此情况；
   参见 [下载文件夹与根文件夹使用同一个卷](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)。

### zurg 向 Radarr 请求什么 {#what-zurg-asks-radarr-for}

每次轮询都会读取 Radarr 的电影列表，并处理每一部符合以下条件的电影：已设为监控，已到最低可用性（minimum availability）所要求的时间，并且没有文件，或者文件质量低于其质量配置文件的截止线，且该配置文件允许升级。"低于截止线"指低于截止质量，或低于截止自定义格式分数，计算方式与 Radarr 相同。尚未上映的影片（比如几个月后才上映的电影）会一直等到 Radarr 表示它已可用。

zurg 即将检查的每个候选资源，都会交给 Radarr 自己的解析器（`/api/v3/parse`）处理，并按该电影的质量配置文件进行判断。因此，zurg 接受的资源就是 Radarr 也会接受的资源：

- **必须是同一部电影。** Radarr 必须把标题匹配到同一部电影。索引器的 ID 搜索会返回其他影片（搜索 *Psycho* 时返回了 *Ed Gein: The Real Psycho*），而无法匹配到任何电影的标题会被拒绝。标题中的年份与电影年份相差超过一年的，同样会被拒绝。
- **先应用配置文件的允许列表和最低分数。** 解析出的质量必须被该配置文件允许，自定义格式分数必须达到配置文件的最低要求，并且大小必须符合 **Settings > Quality** 中该质量对于这部电影片长的限制。
- **资源语言必须符合配置文件的设定。** 默认选项 **Original** 下，Radarr 必须把标题识别为影片本身的语言，因此某部英文电影的纯法语资源会被拒绝。标题中没有写明语言的，视为原始语言。配置文件指定了某种语言时，要求该语言；选择 **Any** 则接受所有语言。首次获取文件和升级时都适用这一规则。
- **升级会逐步朝截止线推进。** 没有文件的电影，会接受任何通过上述检查的资源。一旦它有了低于截止线的文件，就只接受更好的资源：文件质量低于截止质量时，接受配置文件排序中更高的质量；文件分数低于截止分数时，接受自定义格式分数更高（且至少高出配置文件的升级步长）的资源。更低的质量永远不会被接受。同一质量的 PROPER 和 REPACK 资源不算升级。

配置文件会作为允许列表应用于 zurg 即将获取的资源：正确的电影、允许的质量、最低分数、语言和大小限制。默认情况下，zurg 不会用配置文件的优先顺序在允许的资源中挑选。它会取第一个允许且检查成本最低的资源，并优先尝试网络资源（WEB-DL、WEBRip），然后是蓝光资源，最后才是其他资源，因为网络资源最常以单个视频文件的形式发布。如果配置文件偏好比到手的资源更好的质量，并且允许升级，那么 Radarr 会把电影的文件视为低于截止线，zurg 的升级流程会在电影有了文件之后寻找更好的资源。首个文件会很快到手，配置文件的优先顺序则通过升级来实现。如果希望首次获取也遵循配置文件的顺序，请设置 `best_first: true`。参见[让首次获取遵循配置文件的最优先顺序](#taking-the-profiles-best-first)。

当通过电影的 IMDb 或 TMDB ID 搜索完全没有结果时，zurg 会像 Radarr 一样，改用标题和年份重新搜索。很多帖子，尤其是小型纪录片，在索引中根本没有 ID。每个结果是否为该电影由 Radarr 的解析器决定，同名的其他影片同样会被拒绝。

只有当 zurg 即将检查某个资源时才会询问 Radarr，并且一次只询问一个资源，因此只含单个文件的资源会产生一到三次询问。直接帖子保存后就不再询问。如果标题中写明的分辨率在配置文件中没有对应的允许质量（例如 HD-1080p 配置文件收到 2160p 资源），该资源会被直接拒绝，无需询问 Radarr。标题中没有写明分辨率，或写明了多个分辨率的，始终会交给 Radarr 判断；配置文件允许的质量名称中不带分辨率（SDTV、DVD、Unknown、Raw-HD、BR-DISK）时，所有标题也都会交给 Radarr 判断。zurg 对同一个 Radarr 同时最多发出八个请求。

如果无法连接到 Radarr，则不会做出任何决定：电影会等到下一次轮询，并且不会因为 Radarr 没有响应而排除任何资源。

### 放置文件 {#placing-the-file}

一个资源检查通过后，zurg 会把它的视频放进电影的文件夹，方式和 Radarr 导入时一样，也就是移动到 `__magic__` 里面。什么都不会被复制或下载。

- **放进去的是最大的那个视频。** 也就是资源里（包括压缩包里面的内容）最大的 `.mkv`、`.mp4`、`.m4v`、`.avi`、`.mov` 或 `.ts` 文件。从单个压缩包里提供的资源，就以压缩包里的内容为准。如果一组 RAR 旁边还有散放的文件，比如一个带样片和 `.nfo` 的发布帖，那么它会被当作资源文件夹来浏览，视频从这个文件夹里取出放进去。样片、花絮、字幕和 `.nfo` 文件都留在 `__magic__/__all__` 里。文件保留它在资源中的原名，除非这个名字看不出是哪部电影（没有年份，也没有片名中的任何词），这时它会改成资源的名字，这样 Radarr 才能读出画质。
  - **样片永远不会被放进去。** 被识别为样片的视频（`sample-…`、`….sample.mkv`，或者放在 `Sample/` 文件夹里的）会被排除，不管它多大，除非资源本身的名字也带有 sample。如果片名里只是含有这个词的电影（比如 `Sample.Size.2019`、`Death.Proof.2007`），资源名里也会带着这个词，这种情况下只有当视频不到资源总大小的五分之一时才会被排除。如果资源里唯一的视频就是样片，包括只有样片的帖子，这个资源会被搁置，然后尝试下一个候选，这样升级就不会用一段一分钟的短片替换你原来的文件。
- **无法读取的文件会在移动前被拒绝。** 这是通过挂载进行 Sonarr 或 Radarr 导入时会做的检查。新闻服务器已经不再保存其文章的资源，或者压缩包永远无法打开，这类资源会像失效的帖子一样被搁置，然后尝试下一个候选。如果资源现在暂时读不了，比如所在账号正在冷却期，它会稍后再试。
- **Radarr 每部电影只保留一个文件，所以升级会替换旧文件。** 新视频放进文件夹后，zurg 库里放进去的其他视频都会从文件夹中隐藏。这里的隐藏和通过挂载删除一样，是打上墓碑标记：旧资源仍然保留在 `__all__` 里，账号上也仍然保留。你自己放进文件夹的真实文件不会被动。旧文件会在新文件放好之后才处理，所以如果放置失败，电影仍然保留原来的文件。
- **之后 Radarr 会重新扫描。** zurg 会告诉挂载哪些文件夹发生了变化，这样重新扫描时就不会读到挂载还记着是空的那个文件夹，然后 zurg 会请求 Radarr 只重新扫描这一部电影。

Radarr 源需要 `__magic__`（`magic.enabled`）。没有它的话，该源不会启动，日志和获取页面上都会说明这一点。

### Radarr 显示什么 {#what-radarr-shows}

**Activity** 保持为空：没有队列条目，也没有 grab 或 import 事件，因为 Radarr 并没有抓取任何东西。zurg 请求重新扫描之后，电影就直接有了文件，它的画质和自定义格式是 Radarr 对该文件的判断。zurg 的日志会记录它完成的每一部电影。

`only_new_items` 和 `remove_after_grab` 对 Radarr 来源不起作用。Radarr 想要的电影就相当于待办任务，跟 Seerr 已批准的请求一样，什么时候不再需要某部电影由 Radarr 决定。请保持来源的 `name` 不变：它用来标识已保存的队列，而 URL 和 key 可以随意修改。

## Sonarr 的行为 {#sonarr-behavior}

Sonarr 的工作方式和 Radarr 一样。Sonarr 负责维护清单，并管理媒体库。
zurg 负责搜索和下载。Sonarr 从不搜索，也从不抓取。zurg 会读取 Sonarr 缺失的剧集，并从它自己的索引器中挑选一个版本。它会通过新闻服务器（使用 `torbox_nzb` 账户时为 TorBox 的 fetch）或持有该文件的 debrid 账户来校验这个版本，然后把每集的视频放进 `__magic__` 里对应剧集的季文件夹中。接着，它会请 Sonarr 只重新扫描这一部剧集。整个过程不会复制任何文件。

### 设置 Sonarr {#setting-up-sonarr}

1. **根文件夹位于 `__magic__` 内，且只深一级。** 例如
   `/mnt/zurg/__magic__/tv`（macOS 上为 `/Volumes/Zurg/__magic__/tv`，Windows 上为 `Z:\__magic__\tv`）。文件夹不在该位置的剧集会被跳过，并在 zurg 的日志中输出一条警告。
   在 Windows 上，Sonarr 必须和 zurg 运行在同一个登录会话中，Radarr 也是如此。
2. **添加时关闭搜索。** 随意添加剧集即可，但请保持 **Start search for missing episodes** 关闭，因为搜索工作由 zurg 完成。
3. **不需要索引器，也不需要下载客户端。** 如果 Sonarr 已经配置了它们，它可能会与 zurg 一起抓取资源，因此请为 zurg 负责管理的剧集关闭其索引器的自动搜索。
4. **`library_path` 是 Sonarr 看到 `__magic__` 的路径。** 它的工作方式与 Radarr 完全相同，包括检查 Sonarr 能否通过同一个卷访问 zurg 的下载文件夹和根文件夹。如果 Sonarr 看到的挂载位置与 zurg 的挂载位置相同，则省略此项即可。

### zurg 向 Sonarr 请求什么 {#what-zurg-asks-sonarr-for}

每次轮询都会读取 Sonarr 的缺失剧集。这些是属于被监控剧集、自身也被监控、已经播出且还没有文件的单集。zurg 会按季把它们分组，把每一季当作一项任务来处理。

- **已经播完的整季可能会以季包的形式获取。** 当一季的每一集都缺失，且没有任何一集还没播出时，zurg 会先尝试季包。否则，这一季缺失的剧集会从该季的搜索结果中逐集获取。如果某一季已经有部分文件，就永远不会使用季包，否则文件夹里会出现这些剧集的第二份副本。
- **新播出的剧集是新任务。** 下周的剧集播出后，这一季会带着这一集重新出现在列表里。zurg 不会重新搜索它已经拥有的剧集。
- **新剧集会在几分钟内再次搜索。** 它的发布通常在播出后一小时内上传，所以刚播出时立即搜索往往找不到。剧集播出后的六小时内，zurg 每两分钟重试一次；之后每十分钟重试一次，直到播出两天后为止。再之后，它会像处理其他任务一样逐步退避（见[持久化与恢复](#persistence-and-recovery)）。在 debrid 账户上，发布还必须已经在该账户中缓存，因为 zurg 只会添加账户已经持有的内容。
- **被删除的剧集会重新获取。** 当 Sonarr 列出一个 zurg 已经获取过的剧集时，zurg 会检查该季的文件夹。如果这一集的视频已经不在那里，就会重新搜索。如果视频还在，说明 Sonarr 还没有重新扫描，因此不会进行搜索。
- **升级按文件判断。** 当画质配置文件允许升级时，低于截止线的剧集文件就算作可升级。"低于截止线"指低于截止画质，或低于截止自定义格式分数。Sonarr 自己的 Cutoff Unmet 列表只统计画质。在 Sonarr 4.0.20 上，画质已达到截止画质、但得分为 0（截止分数为 40）的文件不会出现在该列表中。zurg 两项都会统计，与 Sonarr 自己的升级规则一致。一个文件包含两集时，对这两集来说算作同一次升级。
- **每日节目的剧集按播出日期查找。** 这类发布以日期命名（`The.Daily.Show.2026.11.03.Min.Jin.Lee...`），索引器不会按集数查找，因此每个缺失的剧集还会以"剧名加日期"的文本形式搜索，即 `The Daily Show 2026.11.03`。Sonarr 的解析器会把日期转换回对应的剧集（S31E124），处理按季编号的标题时也是如此。
- **动画的剧集按作品自身的集数查找。** 字幕组发布使用从第一集开始的连续编号（`[SubsPlease] Jujutsu Kaisen - 30` 是第二季的第六集），因此每个缺失的剧集还会以"剧名加该编号"的文本形式搜索，即 `JUJUTSU KAISEN 30`。跨越整季编号的批量包（`(25-47)`）算作该季的季包。Sonarr 的解析器会结合该季的场景名称（`Jujutsu Kaisen 2nd Season`、`Jujutsu Kaisen S2`）把编号映射到剧集，因此无论标题用哪种编号，都会被判定为正确的剧集。无法匹配到任何剧集的发布（例如使用了 Sonarr 不认识的场景名称）会像其他发布一样被拒绝。
- **特别篇为第 0 季。** Sonarr 中被监控的特别篇会像其他季一样列出，并以季号 `00` 请求（请求季号 `0` 时索引器会返回另一季的内容）。只有标明 `S00Exx` 的发布才能匹配：仅用标题命名的特别篇会解析为空，Sonarr 也是如此。它们会被放入 Sonarr 的 **Specials Folder Format** 所指定的文件夹。

每个候选发布都会交给 Sonarr 自己的解析器（`/api/v3/parse`），并按剧集的画质配置文件进行判断。zurg 接受的内容，就是 Sonarr 也会接受的内容。

- **必须是该剧集的该季。** Sonarr 必须把标题匹配到同一部剧集。无法匹配到任何剧集的标题会被拒绝，除非该剧集不使用场景编号，并且 Sonarr 自己的剧集查找首先通过标题中的名称找到了这部剧集（例如外语标题）。
- **季包必须是整季。** 不完整的季包会被拒绝。写成范围的季包（如 `Season 1 E01-E07`）只要范围就是整季，就会被接受。包含多季的季包会分别对其中的每一季计算（见[多季季包](#packs-of-several-seasons)）。Sonarr 会把 `S01-S05` 只读作第 1 季，而且从不说明范围在哪里结束，因此 zurg 会从标题中读取范围。Sonarr 仍然必须把它匹配到该剧集，并将其识别为完整的多季季包。它的大小则按所包含的每一季的时长来判断。
- **剧集必须只包含这一集。** 包含两集的发布会被拒绝，不能用作单集。
- **配置文件的规则与 Radarr 相同。** 画质必须被允许。自定义格式分数必须达到配置文件的最低要求。大小必须符合 **Settings > Quality** 中该画质的限制，并按发布所含剧集的时长计算。升级必须按 Sonarr 的规则超过当前文件。Sonarr 的配置文件没有语言设置，因此语言只能通过自定义格式的分数体现，这与 Sonarr 中的做法一致。

在允许的发布中，哪一个优先，与 Radarr 的处理方式不同。季包会先于零散剧集尝试，因为一次获取季包就能拿到多集，而零散剧集需要多次获取。在 Sonarr 允许的发布中，zurg 会选择其 `quality` 设置排在第一位的那个。设为 `best` 时，先比较分辨率，再比较大小，也就是按季包中每集的内容量来排序。因此，即使同一搜索结果中每一集都有 2160p 版本，一个已经播完的整季只要有 1080p 季包，就会先用该季包来补全。之后的升级流程会逐集替换这些文件。超过 `max_size_gb`（每集）或你设置的 `max_season_size_gb`（每季）的季包，永远不会成为候选。`best_first: true` 会同时改变这两点。参见[优先采用配置文件的最佳项](#taking-the-profiles-best-first)。

如果标题中的分辨率在配置文件里没有允许的画质，该发布会在不询问 Sonarr 的情况下直接被拒绝。zurg 对同一个 Sonarr 同时最多发起八个请求。如果无法连接 Sonarr，则不做任何决定：该季等待下一次轮询，且不会放弃任何发布。

### 放置文件 {#placing-the-files}

一个版本检查过之后，每一集的视频会放进季文件夹。这就是该季已有文件所在的文件夹。如果某季还没有任何文件，则使用 Sonarr 的 **Season Folder Format** 所定义的文件夹，例如 `Season 1`。设置为不使用季文件夹的剧集，文件会放进剧集文件夹。

- **每一集都有自己的视频。** 视频通过文件名中的集数来查找，包括版本压缩包内的文件。一个合集会放置它所对应的每一集。样片和 `.nfo` 文件保留在 `__magic__/__all__` 中，样片永远不会被当作某一集放置。
- **缺少某一集的合集会在移动任何文件之前被拒绝。** 它会像失效的帖子一样被搁置，然后尝试下一个合集或零散的单集。
- **文件名里找不到集数的零散单集，会拿到该版本中最大的视频。** 经过混淆的帖子经常是这种情况。
- **动画或每日节目的视频会放在剧集和集数之下。** 重新扫描时只看文件名，不知道场景编号。比如剧集文件夹里的 `[Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv` 会被导入为 S01E08，而 Sonarr 的解析器会把同样的标题读成 S02E08。因此视频会被放置为 `JUJUTSU KAISEN - S02E08 - [Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv`，这样导入就是正确的。原文件名保留在集数之后，Sonarr 仍能读取它的画质和发布组。普通剧集和特别篇的视频保留原名，因为原名里已经有集数了。
- **升级只替换它自己的那一集。** 新视频放好之后，该集的旧视频会从季文件夹中隐藏，即标记为 tombstoned，Radarr 也是这样处理的。文件夹里的其他集不受影响。
- **之后 Sonarr 会重新扫描。** zurg 会告诉挂载点哪些文件夹有变化，并请求 Sonarr 重新扫描该剧集。
- **缺一集不会拖累其他集。** 当某一集暂时没有 zurg 可以获取的版本时，已经找到的其他集仍会被检查和放置。Sonarr 会立即被要求为这些集重新扫描。缺的那一集会按平时的重试计划再次查找。

Sonarr 来源需要启用 `__magic__`（`magic.enabled`）。没有它，该来源将无法启动，并会在日志和获取页面上说明原因。

与 Radarr 一样，Sonarr 中的 **Activity** 会保持为空。在 zurg 请求的重新扫描完成之后，这些集就会直接有文件。`only_new_items` 和 `remove_after_grab` 对 Sonarr 来源不起作用。

## 多季合集 {#packs-of-several-seasons}

一季可以从包含多季的合集中获取，比如
`Game.of.Thrones.S01-08.BDRip.1080p` 或 `Breaking Bad Season 1-5`。索引站会把这类合集归到它涵盖的每一季下面。在 DMM 的 feed 中，Breaking Bad 第 3 季的 691 个结果里有 72 个是多季合集。对某些季来说，账户里只有其中一个合集这一份副本。

- **标题会说明包含哪些季。** `S01-S05`、`S01-05`、`[S01-08]`、`S1-9`、`Seasons 1-8`、`Season 1 to 5`、`Season 1 · 2 · 3`、`Stagioni 01-05` 和 `Temporadas 1-4` 都能识别。没有季号的标题，比如 `Complete Series`，不会被采用。只把单个季以文字形式提到的标题，比如 `Season 3 Complete`，也不采用。这些标题从来不会被当作合集读取。
- **只放入该季。** 为第 4 季获取的合集，只会把第 4 季的集放进季文件夹。其他季的文件保留在媒体库列出的位置。如果合集的文件并未包含该季的每一集，无论标题怎么写，都会在移动任何文件之前被拒绝。
- **大小按每集计算。** 合集的大小先除以它所包含的季数，再除以该季的集数，然后和 `max_size_gb` 比较，就像同一个版本逐集发布时那样。一个 346 GB、包含八个 10 集季的合集，每集 4.3 GB。I Love Lucy 第 2 季 31 集的 remux 为 106 GiB，每集 3.4 GiB，在你设定的 40 之内。如果来源没有列出该季的集数，则这类合集不设每集上限。你写的 `max_season_size_gb` 会额外限制合集中包含的每一季，默认没有此限制。
- **画质仍然优先。** 合集和其他发布版本的排序方式一样：先看分辨率，再看每集的内容量，与 DMM 季页面的排序一致。一个 2160p 的单季合集会优先于 1080p 的八季合集。在同一分辨率下，某一季自己的 remux 会排在总体更大、但每集更小的八季合集之前。
- **同一部剧的其他季使用同一个合集。** 一旦某一季拿到了多季合集，这部剧的其他季会先尝试这个合集，排在它们自己搜索到的同分辨率其他合集之前。它已经在账户里，所以不花费任何额外成本。当某部剧的季在多季合集之间做选择时，它们会逐个依次选择，因此一起请求的季（例如一个 Sonarr 剧集的所有季在同一次轮询中被请求）不会各自选中不同的副本。一旦其中某一季在没有这类合集的情况下做出了选择（因为账户里没有，或配置不允许），其余的季就会同时选择。一小时后请求的季会重新搜索。

## 观看运行效果 {#watching-it-work}

仪表盘上的 **Acquisition** 链接会在 zurg 自己的端口上打开 `/acquisition/`。
每个来源占一行，显示其中有多少条标题已完成、运行中、等待中、已搁置和排队中，同时显示 zurg 同时处理的标题数、同时向单个索引器发出的请求数，以及其 `nzb` 账户允许的新闻服务器连接数。
在这一行下方，每个来源都有一张表，每条标题一行。
每一行显示状态。对于运行中的标题，还会显示它此刻正在做什么（搜索、到目前为止已有多少结果被判定并放行、正在检查的候选项、与新闻服务器的核对、放置）。此外还显示其尝试次数、所选的发布版本及来源给出的质量和评分、放置位置，以及等待中的标题下次何时尝试。
没有可再尝试的发布版本的标题会说明原因，并按规则统计来源的拒绝次数：`14 refused by the source's own rules
(title mismatch 7, quality 5, size 2)`。
因分辨率被拒绝、且未询问来源的发布版本，计入 quality 之下。
页面每五秒自动刷新一次。
同一份快照位于 `/acquisition/status.json`，其中该原因即标题的 `detail` 字段。
当没有启用任何来源，或已配置获取但处于暂停状态时，页面会说明情况及原因。

每部为其选中发布版本的电影，都会在日志中输出一行，用于衡量时间花在哪里：

```
Acquisition: chose <release> for <title>: results=143 local_refusals=97 radarr_refusals=1 inspected=2 radarr_calls=3 in 4.2s
```

`results` 是搜索返回的结果数，`local_refusals` 是未询问来源就被拒绝的结果数，`radarr_refusals` 是来源自身规则拒绝的结果数，`inspected` 是读取的 NZB 数，`radarr_calls` 是向来源提出的询问次数（即读取的 NZB 数加上途中被拒绝的次数，当来源为 Radarr 时），耗时从搜索开始时计算。未询问就被拒绝的发布版本仅在 debug 级别逐条记录。

## 检查仅将 zurg 作为下载客户端的 \*arr {#checking-an-arr-that-only-uses-zurg-as-its-download-client}

指向 zurg 的 [SABnzbd](sonarr-radarr.md) 或
[qBittorrent](sonarr-radarr-torrents.md) 端点的 Sonarr 或 Radarr 会自己搜索，不需要在这里添加源。
zurg 仍然需要它的 API key，因为有三项设置决定每次导入是免费的重命名，还是把整个发布从 debrid 账户下载并写入 zurg 的磁盘：
qBittorrent 客户端上的 Remove Completed、下载文件夹和根文件夹是否在同一个卷上，以及根文件夹是否位于 `__magic__` 内。
有了 API key，zurg 会自动开启 Remove Completed（参见 [qbittorrent.md](sonarr-radarr-torrents.md#what-to-put-in-each-field)），并对另外两项发出警告。
参见 [下载文件夹与根文件夹使用同一个卷](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)。

给 zurg 填入 key 最简单的方法是使用主仪表盘上的横幅，见下文。
或者把它添加为一个已关闭的源：

```yaml
acquisition:
  sources:
    - name: sonarr
      type: sonarr
      enabled: false
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
```

`enabled: false` 的 Radarr 或 Sonarr 源不会获取任何内容。
zurg 从不读取它的 Wanted 列表，也从不为它搜索。
设置了 `url` 和 `api_key`，并且两个端点中至少开启一个时，zurg 只会读取 \*arr 的根文件夹、远程路径映射和下载客户端；
读取时机是启动时、每十分钟一次，以及 \*arr 第一次调用某个端点时。
如果 \*arr 的 zurg qBittorrent 客户端上 Remove Completed 处于关闭状态，zurg 会将其开启，这是 zurg 唯一做出的改动，并会报告导致导入变成复制的目录布局。
所有带 URL 和 API key 的源，无论是否启用，都会以同样的方式检查和修正。
这类源会列在获取页面的 **Checked, never searched for** 下，并附上 zurg 所做的改动；
检查结果写入日志，`zurg doctor` 会以 `imports (<name>)` 的形式显示。
这类源不会检查 `library_path`，因为不会为它放置任何内容。
手动添加到 config.yml 的源在启动时读取，所以用这种方式添加后需要重启 zurg。

zurg 也会注意到它无法检查的 Sonarr 或 Radarr。
两者在每次请求端点时都会发送自己的名称（`Sonarr/4.0.20.3014 (alpine 3.24.1)`），因此 zurg 会记录哪些实例在调用它以及来自哪个地址。
当某个实例调用它，而同类源中没有任何一个同时具有 URL 和 API key 时，zurg 会记录一条警告，`zurg doctor` 会在其 `*arr settings` 行中报告，主仪表盘上也会显示一个横幅，里面有填写 URL 和 API key 的表单。
URL 会用一个猜测值预先填好：即 \*arr 调用时所用的地址，加上它的默认端口（Sonarr 为 8989，Radarr 为 7878）。
这个地址通常是容器自己的地址，zurg 不一定能访问到，所以请改成从 zurg 运行的位置能够访问到 \*arr 的 URL。
API key 位于 \*arr 的 Settings、General、Security 下。
zurg 会先用这个 key 向 \*arr 请求状态，只有当它以被命名的应用身份作出回应时才会保存任何内容。
随后，zurg 会把上面所说的源以 `enabled: false` 添加到 config.yml 中，文件里的其他内容保持不变，并立即检查该源，无需重启。
表单会显示 zurg 发现了什么、做了哪些改动。
这个 key 只会写入 config.yml 并发送给 \*arr，不会用于其他任何地方。

横幅按类型匹配，而不是按地址：\*arr 从它的容器内部调用 zurg，其地址与 zurg 访问它所用的 URL 毫无关系，因此只要有一个带 key 的 Sonarr 源，就会为所有 Sonarr 隐藏横幅。

## 查找重复版本 {#finding-duplicate-releases}

**升级后,被替换的版本仍会留在你的库里。** 当 `magic.allow_delete` 关闭时,Radarr 或 Sonarr 删除旧文件只会把它隐藏在 `__magic__` 里,所以旧版本仍留在 `__all__` 中,也仍在你的账号上。从多个索引器抓取,或者整季合集旁边还有单集,同样会留下多个同一内容的版本。**Manage > Duplicates**(`/manage/duplicates/`)会列出这些版本,告诉你 Radarr 或 Sonarr 正在使用哪一个,并让你删除其他版本。它不会自己删除任何东西。

**正在使用的版本是通过路径而不是名称判断的。** Radarr 和 Sonarr 持有的每个文件都用 `__magic__` 下的一个路径来标识,而 zurg 知道每个路径来自哪个版本,因为把文件移到那里的操作会记下这一点。该视图会读取每个 \*arr 已导入的每个文件(无论是否受监控、是否达到截止标准),并把每个文件追溯到其版本。Sonarr 的文件是逐集追溯的,所以如果 Sonarr 从一个整季合集中取了三集,这三集会显示为正在使用该合集。

**哪些版本可能是副本只是推测,页面也会这样标明。** 满足以下任一条件时,版本会与某部电影或某一季归为一组:

- 某个 \*arr 文件在其中,
- \*arr 的历史记录显示它从这些版本导入过文件,或删除过来自这些版本的文件(升级、手动删除,或文件从磁盘上消失),
- zurg 将它们识别为该电影或剧集的 IMDb id,或
- 它们的名称符合片名和年份(年份相差一年,或 Radarr 记录的第二个年份,仍然算数),或符合剧集名和季数。

每个版本都会列出是哪些条件把它归入该组。只有当多个版本包含相同的集时,一整季才会成为一个组:同一季的六十个单集版本,是六十个不同的集。整季组会列出被多个版本共同包含的集、每集由哪些版本包含、Sonarr 的文件在哪个版本中,以及每个版本独有的集数(即组内其他版本都不包含的集)。页面不会选出一个胜出的版本。没有任何 Radarr 或 Sonarr 条目与之匹配的版本,会列在 **Name matches only** 下,按它们的名称和 IMDb id 分组。

**每个版本的状态为 In use、No reference found 或 Unknown 之一。**

| 状态 | 含义 |
|---|---|
| In use | Radarr 或 Sonarr 当前持有的某个文件在该版本中。该版本无法被选中。 |
| No reference found | 所有已配置的 Radarr 和 Sonarr 都已完整读取,且它们的文件都不在该版本中。Plex、Jellyfin 及其他读取挂载的客户端在这里是看不到的,所以这并不能证明没有任何东西在播放它。 |
| Unknown | zurg 无法判断。只要有某个 \*arr 无法读取、库仍在加载中,或 `__magic__` 关闭,所有版本都会显示为 Unknown。当同一部电影或同一集的某个 \*arr 文件无法追溯到任何版本时,该版本也会显示为 Unknown;当 \*arr 的历史记录显示该版本的某个文件已从磁盘上消失,并且此后这部电影或这一集再没有文件时,该版本同样显示为 Unknown。 |

**画质按质量配置文件的标准显示。** 对于 \*arr 正在使用的版本,显示的是 \*arr 自己给该文件的评级。对于它之前导入过的版本,显示的是当时给出的评级。其他情况则从版本名称中读取,并会注明这一点。每个评级都会放入该条目的质量配置文件中,例如 "rank 15 of 17 in 4K or best available (cutoff at 17)"。

**删除前会先重新读取。** 选中版本后点击 **Check again and delete**。zurg 会重新读取每个 \*arr 当前的文件,然后才提供删除选项。页面加载后才开始被使用的版本会被排除在外;Unknown 的版本只有在该对话框中再次勾选后才会被删除。真正的删除操作是管理页面的批量删除,它会从所有持有该版本的账号中删除该版本的每个副本。

**什么时候读取。** 首次打开页面时,会读取 `acquisition.sources` 下的每个 Radarr 和 Sonarr,包括导入和删除历史。读取大型库的历史可能需要一分钟。之后页面会显示上次读取的内容和时间,直到你点击 **Read Radarr and Sonarr again**。`enabled: false` 的来源仍会被读取:关闭 acquisition 并不会改变该 \*arr 持有的内容。页面会显示每个来源的计数:已读取的文件数、已追溯到版本的文件数、位于其 `library_path` 之外的路径上的文件数,以及位于 `__magic__` 内但指向不存在内容的文件数。如果某个来源的文件一个都没有追溯到版本,请检查它的 `library_path`。

同样的报告也位于 `/manage/duplicates/report.json`,而 `POST /manage/duplicates/check` 配合 `{"hashes": [...]}` 会重新读取 \*arr,并返回每个版本的状态。

## Newznab 和 Torznab {#newznab-and-torznab}

索引器条目用 `type` 标明自己的类型。没有这个字段时按 `newznab` 处理,这也是这个字段出现之前写的所有条目的含义。两种类型的查询完全相同,但返回的结果不同。Newznab 的结果是一个 NZB,会被获取后写入 `nzbs/`,交给 Usenet 后端使用。Torznab 的结果是一个信息哈希,会交给一个 debrid 账户。如果 Torznab 结果里既没有磁力链接,也没有 `infohash` 属性,就会被跳过。zurg 从不下载 `.torrent` 文件,所以只能通过它才能拿到的结果,zurg 无法处理。

**种子只会添加到已经持有该内容的账户。** 每个允许添加的账户都会收到这个哈希,但有一种例外:如果某个 Real-Debrid 账户直接拒绝某个发布名称,就跳过它。原因是各个缓存彼此独立,一个账户清除了某个发布,并不代表下一个账户也没有。第一个已经持有该内容的账户会接手。在所有账户里都没找到时,这只是一次普通的候选失败,遍历会顺着排名移到下一个发布,下一个可能是另一个种子,也可能是一个 NZB。

在 TorBox 和 Debrid-Link 上,未命中时不会添加任何东西。在 AllDebrid 和 Offcloud 上,未命中的种子会立即被删除。Real-Debrid 和 Premiumize 会先把种子添加进去,然后最多监视 20 秒。已缓存的内容一两秒内就能就绪。超过这个时间仍在下载的,会被再次移除。因此账户上不会留下任何正在运行的下载。不过未命中也不是完全没有代价:它仍然可能占用账户的添加次数限制。在 TorBox 上,每次未命中会占用每小时 60 次未缓存添加中的一次。

标记为 `watchlist: true` 的账户会最先收到种子。其余账户按照 `providers:` 列表中的顺序依次尝试。标记为 `add_torrents: false` 的账户则永远不会收到种子。

`prefer` 决定当两种结果都能满足同一目标分辨率时,优先尝试哪一种。分辨率始终优先:一个账户已经持有的 2160p 种子,会先于 1080p 的 NZB 被选中,不管 `prefer` 怎么设置。`usenet` 是默认值,因为获取 Usenet 资源只消耗一次下载,而种子会占用账户的一个添加名额。`torrents` 则反过来。`best` 不区分两者,直接按排名取第一个,在同一分辨率内取体积更大的发布。

一部电影每次尝试最多试三个种子,每个种子都会消耗一次添加。它的 NZB 最多会逐个检查 24 个,具体说明见[选择电影的版本](#choosing-a-movies-release)。使用 `usenet` 时,某个分辨率的 NZB 会排在该分辨率的种子之前尝试。使用 `torrents` 时,种子排在前面。使用 `best` 时,每个种子按排名依次轮到。某个分辨率的 NZB 会在其中最好的那个所在的位置一起尝试。如果来源是 Radarr,所有分辨率的 NZB 会在其中最好的那个所在的位置一起尝试,并按成本从低到高排序,具体见该章节的说明。一季合集每次尝试会试三个发布,无论哪种类型。单集也一样。

发布的验证方式取决于来源。Usenet 发布需要到新闻服务器上查询,这是确认帖子是否还在的唯一方法。`torbox_nzb` 账户没有可以查询的新闻服务器,所以抓取结果会通过 TorBox 是否已经获取该 NZB 来检查。种子之所以被添加,是因为账户已经声明持有该内容,所以剩下要确认的只是这个发布是否已经进入媒体库并包含文件。检查的正是这一点。如果账户列出的发布是空的,就会像失效的帖子一样被弃用。

如果安装环境中没有 NZB 账户(`nzb` 或 `torbox_nzb`),它仍然可以只靠 Torznab 索引器运行获取任务。这种情况下,Newznab 索引器不会被搜索,因为该安装环境中没有任何东西能播放 NZB。日志会针对每个这样的索引器说明一次。如果安装环境中没有能接收种子的账户,它也不会搜索 Torznab 索引器,处理方式相同。无论哪种情况,安装环境无处存放的发布类型都永远不会成为候选,因此不会占用尝试中的发布名额,Radarr 等来源也永远不会被询问这类发布。

### 索引器限制与被拒绝的密钥 {#indexer-limits-and-refused-keys}

**zurg 不会撞上 DMM 的限制，而是主动避开它。** DMM 允许赞助者的 key 每分钟在其所有种子 feed 上共 20 次搜索，因此 zurg 向 DMM 发出搜索的频率最多为每三秒一次。超出的搜索会排队等待，等待并不算搜索失败。如果某次搜索的轮到时间晚于其标题的尝试结束时间，或者晚于两分钟以上，则不会发出该搜索，标题会直接使用其他索引器找到的结果继续处理。

**返回 429 或 503 的索引器会在其要求的时间内被暂停访问。** 每次搜索、NZB 下载和能力检查都会等待其 `Retry-After` 时间，最长两分钟，包括已经在排队等待轮次的请求。要求等待更长时间的索引器，会在那之前不再被请求。

**同一个 DMM key 下的多个 zurg 共享其 20 次搜索额度。** 每个 zurg 都会遵守整个额度的限制，因此同一个 key 下放两三个 zurg 仍然会撞上 DMM 的限制。每次被拒绝后，该 zurg 的 DMM 搜索会暂停一分钟。这样一来，某个标题的搜索和抓取可能需要等待更长时间。

**被拒绝的 key 会暂停使用一小时。** 如果索引器返回错误 100（key 错误）或 101（账户已暂停，这是 DMM 在赞助已过期时返回的错误），则在一小时内不会再次请求，搜索和 NZB 下载都一样。日志只会记录一次，例如 `DMM torrents refused the API key: check dmm_api_key`，并且获取页面的 **Indexers not asked now** 下会列出该索引器。在 `config.yml` 中更改 key 后，会立即重新请求。其他任何错误只影响当次搜索。

## 选择电影的版本 {#choosing-a-movies-release}

电影的 Usenet 候选资源会按确认它们所需的成本来尝试，而不只是按质量好坏排序。只包含一个命名视频的帖子，zurg 只需读取两次文章，通常也是完整的。而一个四十卷的压缩包，则需要一轮大小检测，并在每一卷的首尾各读取一次，而且索引站上大约三分之二的多卷 remux 套装已经失效。索引站自己的 `files` 计数可以预测帖子的结构，因此候选资源按它排序：十个文件或更少，然后最多三十个，然后更多，最后是未知，每一组内再按数量排序。在成本相同的帖子之间，如果 Radarr 这类来源会根据它自己的配置文件判断发布版本，那么标题中含 WEB-DL 或 WEBRip 的排第一，然后是 Blu-ray，其余的排最后，每一组内较大的帖子优先。来源自己的排名不在这里使用，因为只有询问来源才能得知，而 zurg 只在即将检查某个发布版本时才会去询问。没有来源时，先按质量排名，再按大小。若没有任何来源对候选资源做判断，则 `quality` 设置所要求的分辨率优先于成本，因此设为 `best` 的观察列表仍会在可用的资源中取得最佳分辨率，同一分辨率内最便宜的帖子优先。标题为拆分帖子其中一部分的结果（`[1/9] "Movie.part1.rar"`）永远不会成为候选。同名的两个帖子中只保留文件较少的那个，因为资料库只能容纳其中一个。

之后最多检查 24 个候选：每个 NZB 都会被获取，并由 zurg 自己的解析器读取。若一个帖子最多包含两个内容文件，其中一个是有名字的视频（`.mkv`、`.mp4`、`.m4v`、`.avi`、`.mov` 或 `.ts`），且大小至少 500 MB，它就是直接帖子。PAR2 卷以及 `.nfo`、`.sfv`、`.srr`、`.nzb`、图片、`.txt`、`.url` 和 `.exe` 等附属文件都不算内容。第一个直接帖子会立即保存。压缩包帖子会被暂时搁置，直到当前可见的直接帖子用完，然后按卷数从少到多尝试，并通过一个闸门控制，同一时间最多只有六个压缩包发布版本在新闻服务器上等待。只包含修复数据和附属文件的帖子永远不会被保存。已检查过的 NZB 会保存在内存中，因此当一个已保存的发布版本被发现已失效、标题再次尝试时，无需重新获取之前的 NZB，就能直接取得下一个候选。搜索和 NZB 下载共享每个索引站的同时进行请求数量限制。如果索引站返回 `429` 或 `503`，会在暂停后重新请求，并遵守其 `Retry-After`。仪表板会显示每一步：搜索、正在检查哪个候选，以及保存了什么。剧集使用前面所述的流程：排名最靠前、且未被搁置的三个发布版本。当来源（如 Sonarr）会判断发布版本时，每个版本都会先交给它判断，被它拒绝的版本不计入这三个名额。`best_first` 会按下一节所述改变两轮遍历的顺序。

## 优先采用配置文件中最好的版本 {#taking-the-profiles-best-first}

```yaml
acquisition:
  best_first: true
```

默认关闭。开启后，Radarr 或 Sonarr 来源的首次抓取会按质量配置文件的偏好顺序进行，而不再按检查每个版本的成本来排序。Plex 观看列表和 Seerr 没有配置文件，不受影响。获取页面会显示它是否已开启。

- **配置文件中最好的分辨率排在最前。** 每个版本根据其标题中标明的分辨率排位。其位次由配置文件在该分辨率下允许的最佳质量决定。zurg 直接读取它已有的配置文件，不会再向 Radarr 和 Sonarr 额外询问。同一分辨率下的 WEB-DL、Blu-ray 和 remux 共享同一位次。在同一位次内，电影仍然选择检查成本最低的版本。剧集则选择 `quality` 排在最前的那个。标题中没有写明分辨率的版本排在最后。
- **截止质量视为最高。** 只要配置文件允许升级，所有不低于截止质量的版本都与截止质量同等对待。升级流程永远不会替换其中任何一个。如果配置文件升级到 WEB 1080p 为止，那么即使它也允许 2160p，开启"最好优先"也没有任何好处。不允许升级的配置文件则保留完整的顺序，它的第一个文件就是最终保留的那个。
- **沿着配置文件向下回退。** 如果某个版本的 NZB 无法获取或读取，就直接跳过。新闻服务器拒绝的版本照旧搁置。接着尝试配置文件顺序中的下一个版本。无论位次如何，单次尝试总共最多只读取 24 个 NZB。
- **优先级高于 Usenet 或 torrent 的偏好设置。** 如果某个账户已经持有一个 torrent，它会先于位次较低的 NZB 被选中。若两者位次相同，仍由 `prefer` 决定选 NZB 还是 torrent。
- **季包的质量必须不低于单集。** 如果在同一次搜索中，某个季包的排位低于一个单集，该季包就会被跳过，改为逐集获取。Sonarr 也是这样处理的。比较仅限于那一次搜索，不会为了查找是否有更好的版本而单独再次搜索某一集。

这样做也有代价。2160p 配置文件的顶部大多是 remux 和 Blu-ray 合集，有四十卷或更多，而不是单个视频文件。这类合集检查起来更耗时，更容易已从新闻服务器上消失，还要在归档闸门排队等候。因此第一个文件通常会来得更晚。如果某个标题的最佳版本全都已经消失，那么每个版本都会被抓取、检查，然后搁置，之后 zurg 才会沿配置文件向下移动。以单集形式获取的整季，会比一个季包多出几次抓取。它节省的是第二次抓取。已达到截止质量的第一个文件永远不会被升级。

## 获取操作对来源自身列表的影响 {#what-acquiring-does-to-the-sources-own-list}

Plex 观看列表 是 有人 整理 的 列表，它 也 是 唯一 能 说明 他们 想要 某部 影片 的 记录 — Plex 不会 保留 被 移除 条目 的 历史。两个 设置 决定 zurg 可以 对 它 做 什么。两者 都 只 作用于 `plex_watchlist` 来源；Seerr 和 Radarr 来源 不 拥有 zurg 会 写入 的 列表，所以 这两个 设置 在 那里 没有 作用。

`remove_after_grab`（默认 `true`）会在 对应 的 资源 被 检查 之后，把 已 获取 的 影片 从 观看列表 中 移除。这 一直 是 该 功能 的 行为：观看列表 被 当作 待 获取 的 队列 来 读取，zurg 已经 获取 到 的 影片 就 算 完成 了。把 它 设为 `false`，观看列表 就 保持 为 观看列表 — 一个 可以 持续 浏览 的 列表，zurg 会 在 后台 满足 它 的 内容，而 不 去 修改 它。保留 影片 在 列表 中 的 重新 检查 不 需要 任何 成本：收据 已经 覆盖 了 它，所以 不会 再 向 索引器 询问 它。

zurg 没有 获取 到 任何 东西 的 影片，无论 这个 设置 是 什么 都 会 留在 观看列表 中。当 决定 结果 的 每个 资源 都 已经 在 库 中 时（你 自己 的 副本，或者 别人 的 请求 带入 的 副本），既 没有 下载 也 没有 添加 任何 内容，此时 移除 它 只 会 改动 你 的 列表。这些 资源 仍然 会 被 检查，该 影片 也 仍然 算 完成，因此 只要 它 还 在 列表 中，就 不会 再 次 搜索。如果 移除 后 又 重新 添加，它 会 再次 留下。zurg 获取 过 该 剧集 任何 一 季 或 一 集 的 节目，就 算 zurg 获取 到 了 它，并 照常 离开 列表。

`only_new_items`（默认 `true`）会在 来源 第一次 运行 时 接管 列表 中 已有 的 所有 内容，之后 只 处理 新 添加 的 条目。启用 该 功能 应该 是 开始 监视 一个 列表，而 不是 花 一个 晚上 处理 列表 上 的 所有 内容。把 它 设为 `false`，则 会 把 现有 列表 当作 待办 积压 来 处理。

这个 开关 **只 在 来源 第一次 运行 时 生效 一次**。已经 有 队列 的 来源 一直 在 运行，记录 其 已经 处理 和 尚未 处理 内容 的 是 那个 队列，而 不是 这个 开关，所以 之后 打开 它 绝 不会 丢弃 正在 进行 中 的 待办 积压。被 接管 的 影片 只要 还 在 列表 中，就 一直 保持 被 接管 的 状态；移除 后 再 添加，则 是 一次 普通 的 新 请求。

## 验证抓取结果 {#verifying-a-grab}

保存下来的 NZB 不等于可用的发布。索引器有回应、回应能解析成 NZB、文件也进了 `nzbs/`，这些都只说明索引器那边的情况，不说明这个帖子本身能不能用。所以每个获取到的 NZB 在引擎确认请求之前，都会先拿去问一遍已配置的新闻服务器账号。每个内容文件的前 16 篇文章和最后一篇，都会用 `STAT` 查询。每个文件的第一篇文章，再加上文件较少的发布中的几篇，会被整篇抓取（最多 64 篇），因为新闻服务器可能对已经下架的文章也回应 `STAT`。`STAT` 拒绝的文章，在判定为没有之前也会被整篇抓取一次，因为新闻服务器也可能对仍然提供的文章拒绝 `STAT`（NewsDemon 在 2026-10-21 就这样）。每个发布最多整篇抓取 16 篇这样的文章。这和 `/api?mode=addfile` 为 Sonarr 和 Radarr 做的检查是同一套流程。结果分三种，把它们分开很关键：

- **文章没有了。** 这次抓取不算数。收据重新打开，目标重新变回待获取状态，这个发布被记为失效 30 天，这样下一次尝试会排到下一个候选，而不是又选中已经在库里的那个。在这个名单上的发布不算候选：不会被抓取，也不占用一次尝试里的候选名额，所以排在前面的一串失效帖子会被依次跳过，而不会把后面的全部挡在外面。失效的整季合集会让整季重新变回待获取；改为获取零散的单集。如果 NZB 获取是 zurg 自己保存的，就会从监视目录里删除，这样重启之后，在库打开前不会再次加载和检查它。已经在监视目录或库里的 NZB，以及 Sonarr 或 Radarr 导入过的 NZB，都保留在原处。
- **无法询问账号。** 比如池子宕机、账号被限流，或者最普通的情况：库里还没有列出这个新 NZB。这时什么都没确定，所以也不做任何决定：请求会在 20 秒后重新检查，然后是 40 秒、80 秒，之后每两分钟一次，而且等待不消耗任何重试次数。检查只是单纯超时，这种情况不算在内：它会立即用完整时间重新开始，最多三次，之后才进入等待。这个时间是五分钟，但如果发布文件很多而账号连接数很少，时间会更长。zurg 会根据这两个数值、检查过程中测得的最慢速度，以及同时运行的六个检查来算出时间，然后再翻倍。比如一个 90 卷的发布、用 4 个连接，大约会得到 53 分钟的检查时间。以前五分钟每次都会用完，最后这个发布只能未经检查就被搁置。两小时内二十次检查都无法确定结果，这个发布会像失效的一样被搁置，下一次尝试就换一个发布。请求绝不会在无人能检查的发布上被确认。
- **发布是可用的。** 收据释放它所持有的内容，然后继续确认请求。

检查会等到 zurg 学完发布中每个文件的准确大小，或者放弃获取大小为止，SABnzbd 端点也是在这个时点检查。学习大小会读取每个文件的第一篇文章，检查也会读取，所以两者同时进行只会让两边都变慢。比如一份 99 部电影的列表，如果每个发布一被列出就立即检查，Radarr 文件夹里最后一个文件要等将近九分钟才出现。如果检查在等待大小时超时，它会像其他超时的检查一样立即重新开始。发布如果仍在获取大小超过 30 分钟，就会照常检查。同时检查的发布不超过六个，其余的排队等待。

检查只读取，不会把文章内容移入缓存，也不会记录失效文章，所以它不可能让一个能播放的文件被屏蔽。大小获取过程刚刚拿到某个文件的第一篇文章时，检查会读取这份副本，而不会再抓取一次。

没有 NZB 账号（`nzb` 或 `torbox_nzb`）的安装，没有办法检查 NZB 获取。不过，如果有 debrid 账号接收种子，这种安装仍然会执行获取。每个种子都要检查它进入库时是否包含文件，具体做法见 [Newznab 和 Torznab](#newznab-and-torznab)。它还必须包含可以播放的东西：视频、音频，或 zurg 能流式读取的压缩包（RAR、7z、zip 或分卷）。只包含程序、光盘镜像或文本的种子是假货，新剧集在播出后的头几个小时里经常出现这类东西。这样的种子会像失效帖子一样被搁置，并立即尝试下一个发布。如果 zurg 为这次请求把它添加到了账号里，它会从账号中再次删除。账号原本就有的种子则保留在原处。没有 NZB 账号时，绝不会确认 NZB 获取，因为既无法检查，也无法播放。在最后一个 NZB 账号被移除之前就已经在等待的请求，会像失效帖子一样被搁置，然后尝试下一个发布。

## 持久化与恢复 {#persistence-and-recovery}

`data/acquisition.json` 记录每个单独获取项的来源/请求 ID、尝试次数、重试截止时间、进行中的工作和收据，包括剧集。它还会记录每个来源是否已经采用过第一次快照，这样 `only_new_items` 只决定一次，而不是每次重启都决定。
匹配的媒体目标和版本会跨来源复用收据。发布文件名也会与媒体库和已保存的 NZB 去重。收据还会记录仍在等待新闻服务器回复的抓取，而账本会记录已被发现失效的发布，这样重启时等待中断，既不会把未核实的抓取当作已确认，也不会把失效的发布重新交回排序。
收据不能永久信任：在把某个标题视为已拥有之前，zurg 会检查让它成立的内容是否仍然存在。即 Radarr 或 Sonarr 文件夹中已放置的视频，或者对于 DMM wanted、Plex 监控列表或 Seerr 标题，则是媒体库中的该发布本身。如果之后被删除，即使标题仍在列表中且任务已完成，也会重新搜索；而在管理页面中删除的发布不会再次获取。

每个已保存的发布会立即写入磁盘。尝试次数和重试时间会在一分钟内写入，因此崩溃时最多可能丢失一分钟的这些数据，但绝不会丢失一次抓取。
写入时会先刷新临时文件，再替换账本，并在支持的系统上刷新父目录。崩溃前已写好的 NZB 会被复用，即使最后一次账本写入没有完成。获取记录完成后，Plex 移除重试不会再次获取该标题。

失败后分别在 5、10、15 分钟后重试，然后是一小时，再然后是六小时。之后，标题的等待时间为其已失败时长的一半，因此等待会逐步拉长：失败一天后约等半天，失败四天后约两天，最长约一周，上下浮动四分之一，这样一起失败的标题不会同时重试。一次尝试在五分钟内耗尽、且未找到任何结果，也算作一次失败。
如果一次尝试未找到结果，且其中一个索引器无法被询问，是因为它要求在不超过一天之后的某个时间再来（即 `Retry-After`），那么这种情况不计为失败：标题会在该时间之后重试，而且之后等待的时长最多与之前相同，这样一批标题不会同时向索引器发起请求。索引器暂停十分钟，就会在二十分钟内再次尝试。这种情况最多连续发生三次，之后该次尝试将按正常方式计算。没有给出时间的索引器（例如返回 410 Gone 或拒绝密钥的）不会被等待。一个标题如果已失败两周以上、且至少经过八次尝试，就会被**暂停（parked）**：zurg 将停止向索引器询问它。它会在获取页面上以 parked 状态显示，并注明失败了多长时间和原因，日志也会记录一次。在该页面上点击 **Resume**，无论是单个标题，还是某个来源的全部 parked 标题，都会从最初的短间隔重试重新开始。如果某个来源停止列出一个标题，之后又重新列出，就表示它重新请求了该标题，这同样会使其恢复。新闻服务器确认的一次抓取会使标题的两周计时重新开始，因此仍在找到剧集的一季永远不会被暂停。升级（upgrade）也不会被暂停，无论来自哪个来源：它更好的发布可能要几个月后才出现，而该标题仍然保留在列表中，因此它的重试间隔最长保持在一周以内。DMM Wanted 列表上的内容也不会被暂停，原因相同：还未上映的电影，或者一直没有人发布的老片，都会保持 wanted 状态，直到被获取或由你移除。计数和截止时间在重启后依然保留，包括长时间关机之后。

一个永远失败的队列所耗费的代价，是标题列表无法体现的。在某个安装实例上，有数千个 Radarr 和 Sonarr 标题始终找不到任何结果，并且被永久地每六小时重试一次。这使一个索引器的查询量从每天几百次飙升到数万次，最终该索引器暂停了账户。大多数是没有 Usenet 发布的电影，以及那些配置文件允许的每个发布都已被拒绝的升级。未完成的 Seerr 请求仍会被监控。只有在所有计划中的季都已获取并已核实之后，Plex 条目才会从监控列表中移除（NZB 需通过新闻服务器核实，或者在 `torbox_nzb` 账户上，核实 TorBox 是否已经获取了它；种子则需要确认媒体库中出现了可播放的内容），而且还必须满足 `remove_after_grab` 允许，并且 zurg 确实为它们获取过内容。其零散剧集回退机制仍然只限于索引器结果中找到的剧集。

不可用的来源只会暂停它自身的工作。状态写入失败会暂停后续获取，直到保存成功为止。无法读取或不受支持的账本会暂停获取并保留该文件；请修复或还原它，然后重启 zurg。zurg 的其他服务将继续运行。

旧的 `data/plex-watchlist.json` 会被导入一次，导入时完整保留其历史记录、重试次数以及仅在等待 Plex 移除的尝试。原始文件会被保留。两个账本都包含在常规备份中，无需 `--include-caches`。在容器替换时，请保留 `data/` 和 `nzbs/`。

## 添加另一个适配器 {#adding-another-adapter}

在独立的包中实现 `acquisition.Source`：

1. `ID()` 用于在重启后仍能识别该实例。
2. `List(ctx)` 返回一份完整的 `Item` 引用快照。分页出错时，整个快照都要失败。只持久化元数据，绝不保存凭据或完整的 API 用户对象。
3. `Resolve(ctx, item)` 会重新校验该条目，并返回规范化的电影、季或单集目标。`Gone` 用于取消不再需要的工作。`Follow` 用于在当前目标获取完成后，继续监控一个仍然打开的请求。
4. `Complete(ctx, item)` 用于确认一次性获取已经完成。崩溃后重复调用也必须没问题。只读列表可以使用空操作。引擎只会在该条目背后的所有抓取都返回结果后才调用它，所以适配器永远不需要自己检查某个发布版本。被调用这一事实，不能被当作超出这个意思之外的任何证据。

如果某个来源有自己的质量配置，它还可以实现 `acquisition.Assessor`，按照各自的规则评判每个候选发布版本。Radarr 和 Sonarr 适配器就是通过各自的解析器这样做的。

在 acquisition 服务中注册它的配置类型和工厂。队列、持久化、重试和执行器都不需要任何针对具体来源的分支。Trakt、MDBList 和 Simkl 可以套用这个契约，但目前还没有实现。
