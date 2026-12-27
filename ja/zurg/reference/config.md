# zurg の設定ドキュメント {#zurg-configuration-documentation}

このドキュメントでは、zurg で利用できるすべての設定オプションを説明します。これらのオプションは `config.yml` ファイルで設定してください。

> **ヒント:** ほとんどの設定は **Dashboard** で行えます。アクセス先は `http://localhost:9999/config/` です。Web インターフェースを使えば、設定ファイルを直接編集しなくても、設定の確認や変更が簡単にできます。

## `providers` より前の設定からの移行 {#migrating-from-a-pre-providers-config}

設定ファイルが複数アカウント対応の導入前に書かれたものでも、そのまま起動します。トップレベルの `token:`、`download_tokens:`、`strm_link_token:` キーは、本来の意味どおり、Real-Debrid アカウントひとつを指すものとして読まれます。そのため、起動時には非推奨の警告が表示されます。これらを `providers` のエントリに移すだけで済みます。いつ対応するかはご自由にどうぞ。ほかのキーの名前、型、削除に変更はありません。

ただし、変わるのはそれだけではありません。名前と値はそのままでも、コードの置き場所が変わったため、動作が少し違うディレクティブがいくつかあります。それらは下の [アップグレード時にほかに変わること](#what-else-changes-when-you-upgrade) にまとめています。アーカイブ、タグ、リリースの追加日時で絞り込んでいる場合は、ぜひ一度目を通してください。

### 変更すべき 1 点 {#the-one-change-to-make}

A single Real-Debrid account used to be three top-level keys. All three now live inside one `providers` entry.

変更前:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

変更後:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

移したら古いキーは削除してください。`providers` ブロックですでに Real-Debrid が設定されている場合、古いキーは無視され、起動時に警告が出ます。そのため、どのトークンが有効かが黙って食い違うことはありません。ほかの部分は変更しなくて大丈夫です。ほかのキーは名前も意味もそのままです。認証情報が `token:` だけの設定なら、この変更だけで済みます。

必ず移行しなければならないわけではありません。移行していない設定でも起動はできます。その場合、3つのキーは `realdebrid` という名前の1つの Real-Debrid アカウントとして読み込まれ、起動時に読み込んだキーの名前と、代わりに書くべき内容が表示されます。これらのキーは非推奨で、サポート対象外です。新しいアカウント機能は `providers` エントリからのみ使えます。

`TOKEN` / `RD_TOKEN` 環境変数は引き続き使えます。初回起動時には設定ファイルを自動で作成します。

### できるようになったこと（必要かもしれないもの） {#what-became-possible-that-you-may-want}

これらはどれも必須ではありません。`providers` ブロックを使うと、次のことができるようになります:

| 利用可能になったもの | 場所 |
|---|---|
| TorBox、AllDebrid、Usenet バックエンドに対応（Real-Debrid と併用も、置き換えも可能） | [アカウント](#accounts) |
| 同じサービスの複数アカウント（`name` で区別） | [アカウント](#accounts) |
| `disabled: true` で、認証情報を消さずにアカウントを一時停止 | [アカウント](#accounts) |
| `watchlist: true` で、新しいトレントの追加を最初に試すアカウントを選択 | [アカウント](#accounts) |
| `provider:` / `not_provider:` のディレクトリフィルター、アカウントごとのディレクトリ | [ディレクトリ](#7-directories--filters) |
| `rd_cdn_host_preference` と `tb_cdn_host_preference` でサービスごとの CDN を選択 | [CDN とホストの選択](#cdn--host-selection) |

知っておくと良い小さな変更点が 2 つあります:

- `cdn_host_preference` は引き続き動作し、Real-Debrid を指します。現在は `rd_cdn_host_preference` の別名になっており、両方設定されている場合は `rd_cdn_host_preference` が優先されます。
- ダッシュボードの認証フローで取得した Plex の認証情報は、`plex_server_url` と `plex_token` として `config.yml` に書き戻されるようになりました。以前は `data/plex.json` に保存されていました。

### 手動での移行とダッシュボードでの移行 {#migrating-by-hand-vs-by-dashboard}

Dashboard で自動的に移行できます。移行前の設定でも読み込めるので、providers エディタにアクセスでき、トップレベルのキーが読み取られた Real-Debrid アカウントが一覧に表示されます。どれかのアカウントを保存すると、それらのキーがディスク上の `providers` ブロックに移動します。ファイルを手動で編集して再起動しても同じ結果になります。設定そのものが読み込めない場合は、これが唯一の方法です。

Dashboard で、もう受け付けなくなったものが一つあります。`POST /config` は以前、`token`、`download_tokens`、`strm_link_token` をトップレベルのキーとして受け取っていましたが、今では `400 Unknown config option` を返します。認証情報はアカウントごとに編集するようになりました。この3つを使ってスクリプトを書いている場合は、更新が必要です。

### アップグレード時にほかに変わること {#what-else-changes-when-you-upgrade}

これらの設定項目はすべて名前、型、値が変わりません。変わったのは、それを読み取るコードです。そのため、同じ設定でも結果が変わることがあります。ここで変更を加える必要はありません。これは今後の動作の説明で、同意しない部分があれば、その場合にだけ設定を変えてください。

**1つのフィルターエントリー内のすべての条件が満たされる必要があります。** 以前は条件が決まった順序で確認され、最初に成立したものでエントリーが一致していました。また `has_episodes` はそれだけでエントリーを判定していたため、`has_episodes` と `tags_match_any` を同じエントリーに書くと、タグに関係なくすべてのシリーズが振り分けられていました。今は、組み合わせた条件のエントリーはすべての条件を満たす必要があります。2つの条件のどちらかに一致させたいディレクトリは、エントリーを2つに分けるか、`or:` の下に書いてください。`id` を持つエントリーは、引き続き `id` で判定されます（`provider` と `not_provider` の後に判定されます）。

**フィルターがアーカイブの中身を見るようになりました。** `any_file_inside_regex`、`any_file_inside_contains`、`any_file_inside_size_gte`/`_lte`、それらの `not_` 版、`has_episodes`、`is_music` は、以前はアーカイブ自体に対して評価されていました。たとえば `Show.part01.rar` という1つのエントリーがあり、そのサイズはボリューム1つ分でした。zurg がアーカイブを一覧に載せた後は、これらの条件はアーカイブの中身に対して評価されます。実際のファイル名と実際のサイズを使い、アーカイブ自体のサイズは意図的に使いません（中身より大きく見えてしまうため）。以前は1つの巨大なファイルとして読まれていたシーズンパックが `has_episodes` に一致するようになりました。`any_file_inside_regex: /\.mkv$/i` は、以前は一致しなかったものにも一致するようになり、`any_file_inside_not_regex` は以前は通っていたものを除外するようになります。また、すべてのファイルが `.rar`、`.r00`、`.par2` のリリースも、以前のように直接 `__unplayable__` へ送られるのではなく、フィルターまで届くようになりました。

この変更はリリースごとに順次反映されます。すでに zurg が一覧に載せたアーカイブにだけ適用され、古いパーサーで書かれた一覧は破棄されるため、リリースは一度開かれた時点で移行します。古い読み方に依存しているディレクトリがある場合は、アーカイブ名に対して `regex`/`not_regex` を使ってください。これらはリリース名に対して一致します。

**タグフィルターは、プローブできなかったリリースを捕まえなくなりました。** `zurg_*` タグは ffprobe から付けられます。プローブできなかった場合、すべてのティアの表が最下位まで落ち、そのリリースには `zurg_sdr`、`zurg_very_low_video_bitrate`、`zurg_very_low_audio_bitrate`、`zurg_0to20mins_duration` が付いていました。これは誰も測定していないファイルを説明するものでした。これら4つはもう付与されません。この4つのいずれかを指定しているフィルターは、プローブできないリリースに対して意味が変わります。`has_tag`、`tags_match_all`、`tags_match_any` はそれらを捕まえなくなり、確認すべき方向として、`not_has_tag`、`tags_missing_all`、`tags_missing_any` はそれらを捕まえ**始めます**。それ以外のティアを指定しているフィルターは影響を受けません。

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` が重複のために古いタイムスタンプを読むようになりました。** 同じリリースが複数存在する場合、エントリーは最初に見たときではなく最も早い追加時刻を報告するようになりました。そのため、古いリリースの2つ目のコピーが新しく追加されたように見えることはなくなります。`recent` 形式のディレクトリでは、以前残していたリリースが除外されることがあります。

**マウントはディレクトリの一覧を12時間キャッシュします。** 以前は `check_for_changes_every_secs` が rclone の `--dir-cache-time` を設定していたため、デフォルトでは一覧が15秒ごとに期限切れになっていました。今は12時間保持され、ライブラリが変わるたびに zurg が影響を受けたエントリーを明示的に破棄するため、メディアサーバーのスキャンが速いままになります。元に戻したい場合は、直接上書きしてください。`rclone_extra_args` は、リモートコントロール、union、WebDAV 用のフラグを除き、組み込みのフラグより優先されます（これらの3つは拒否されます）:

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**各アカウントに `__<account>__` ディレクトリが作られます。** これは `directories` ではなく `providers` ブロックから作られ、そのアカウントが持つすべてを含み、ディレクトリのフィルターを無視し、読み取りをそのアカウントに固定します。`directories` で非表示にすることはできません。アカウントが複数ある場合は、マウントのルートに一覧表示されます。nightly 2026.10.24.0551 より前のビルドでは、単一アカウントのフォルダーもそこに表示されていました。その nightly 以降は、`__all__` が同じライブラリを指すため、マウントのルート一覧から外されています。`/http/__realdebrid__/` のような HTTP および WebDAV の直接パスは引き続き応答します。マウント経由では `__<name>__` はもう解決されません。`__<name>__` を使っていたライブラリやスクリプトは、`__all__` を指すように変更してください。

**同じ名前を共有していた2つのリリースは、別々のエントリーになりました。** 以前は1つにまとめられ、片方のリリースのファイルがもう片方に静かに混ざっていました。素の名前を使わない方には、info hash の6文字が付きます（例: `Movie.2024 {a1b2c3}`）。この接尾辞付きの文字列が、`regex`、`not_regex`、`contains`、`not_contains` の照合対象になるため、末尾を固定したパターンは一致しなくなります。また、重複するベース名で区別されていたエントリーは、アップグレード時に一度だけ名前が変わります。アカウントが発行したファイル ID から、パスに由来するタグへ変更されます。

**`.strm` ファイルの形式が変わりました。** `serve_strm_files` を使っている場合、マウントが提供するすべての `.strm` の内容と報告されるサイズが変わります。URL が1つのアカウントのリンクではなく、ライブラリのエントリーを指すようになったため、フェイルオーバーや修復後も機能し続けます。メディアサーバーはすべての `.strm` が変わったとみなします。`save_strm_files` を使っている場合、zurg の初回起動時に、すでに書き出されているファイルは同じ名前のまま上書きされ、メディアサーバーは次回のスキャンで新しい URL を取り込みます。新しい形式は `data/strm_secret` にある秘密鍵で署名されます。これを書き込めなかった場合、zurg は警告をログに出して起動しますが、次回の再起動後にリンクが解決しなくなります。無視しないでください。

**アップグレード前の `dump/` は `load_dumped_torrents` で読み込めなくなりました。** キャッシュされたトレントが、それを取得したアカウントの情報を持つようになりました。その情報がないものはスキップされます。メインキャッシュは次回の更新時にアカウントから再インポートされます。一方 `dump/` には裏付けとなるアカウントがないため、空のままになり、ログに警告が出ます。必要な場合は、実行中のインスタンスから再度エクスポートしてください。

**`restrict_repair_to_cached` と `only_full_torrent_repair` が false の場合、修復の経路が変わります。** どちらも `true` に設定されている場合は、キー自体も動作も変わりません。デフォルトである両方が false の場合、ファイルごとの方式とバッチ方式は、壊れたファイルを指定する単一の再追加に置き換えられました。意図は同じですが、アカウントへのリクエストが変わります。

**その他の小さな変更です。** `ignore_renames` は、ディスク上の `.zurgtorrent` の名前も決めるようになりました（読み込み時に自動で移行します）。`retries_until_failed` は、Real-Debrid の fair-usage リトライ回数も制限するようになりました。以前は無期限にリトライしていました。`auto_analyze_new_torrents: false` と `ffprobe_binary` の未設定では、キャッシュのクリーンアップが行われなくなっていました。分析と一緒にスキップされていたためです。現在はクリーンアップが実行されます。アーカイブの最初のボリュームを除外するサイズフィルターは、後続のボリュームに切り替えるのではなく、そのアーカイブ全体を非表示にするようになりました。認証不要の静的アセットは `/static/css/*` から `/static/*` に広がりましたが、以前保護されていたルートが公開されることはありません。

## Windows の設定 {#windows-configuration}

Windows で zurg を実行する場合、パスの書き方が異なります:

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

**Windows での重要なポイント:**
- すべてのパスを引用符で囲む
- `mount_path` にはドライブレター付きのパス（例: `P:\`）を使う。YAML では `P:\\` とエスケープする。または `P:/` と書く
- バイナリのパスは、フォワードスラッシュ `/` を使うと、エスケープの問題を避けられる
- 実行ファイルには `.exe` の拡張子を付ける

## 1. 基本設定（最初に行うこと） {#1-essentials-setup-first}

これらは、サーバーを起動させるために欠かせない項目です。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `zurg` | string | *(必須)* | 設定バージョンの識別子です。`v1` に設定する必要があります。それ以外の値(キー自体がない場合も含む)では読み込みに失敗します。 |
| `providers` | list | *(必須)* | お使いの debrid と Usenet のアカウントを、1 件ずつ記載します。下の [アカウント](#accounts) を参照してください。`providers` より前のトップレベルの `token`、`download_tokens`、`strm_link_token` は非推奨です。これらは今でも読み込まれ、単一の Real-Debrid アカウントとして扱われ、起動時に警告が出ます。すでに Real-Debrid を設定している `providers` ブロックがあれば、そちらが優先され、余分なキーは無視されます。 |
| `mount_path` | string | OS によって異なる | rclone のマウントがあるファイルシステムのパスです。Zurg はこのパスを使って、メディアサーバー(Plex、Jellyfin、Emby)にファイルの場所を伝えます。`rclone_enabled` が true のときは、マウントポイントとしても使われます。デフォルトは `/mnt/zurg`(Linux)、`/Volumes/Zurg`(macOS)、`Z:`(Windows)です。Docker を使う場合は、`/zurg_mnt/zurg` に設定し、`/zurg_mnt:/zurg_mnt:rshared` のボリュームマウントを使ってください([docker.md](../setup/docker.md) を参照)。メディアサーバーからマウントが別のパスに見える場合、たとえば Docker 版の Plex では `/zurg` にマウントされているのに、zurg は `/mnt/zurg` にマウントしている場合は、[メディアサーバーからマウントが別のパスに見える](#media-server-sees-the-mount-at-another-path) を参照してください。 |
| `base_url` | string | `""` | zurg インスタンスの外部からアクセスできる URL です。STRM ファイルに埋め込まれ、メディアサーバーがコンテンツをストリーミングできるようにします。未設定の場合、WebDAV で配信される `.strm` ファイルは、読み取り側が zurg に要求したアドレスを使います。ディスクに書き出される `.strm` ファイル(`save_strm_files`)は `localhost` になるため、他のデバイスからは動作しません。Tailscale の IP、LAN の IP、またはリバースプロキシ経由のドメインを使ってください。例: `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### アカウント {#accounts}

各エントリー `providers` は1つのアカウントです。任意の数を並行して動かせます。Real-Debrid、TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud を一緒に使うことも、同じサービスの複数アカウントを使うこともできます。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `type` | string | *(必須)* | アカウントが使うバックエンドです。`realdebrid`、`torbox`、`alldebrid`、`premiumize`、`debridlink`、`offcloud`、`nzb`、`torbox_nzb`（[TorBox のホスト型 Usenet](../providers/torbox-nzb.md)）のいずれかを指定します。 |
| `name` | string | `type` の値 | 同じ種類の他のアカウントと区別するための名前です。`provider` フィルター、[アカウントごとのディレクトリ](#per-account-directories)、キャッシュパス、ダッシュボードで使われる名前です。名前はエントリー間で一意である必要があり、`e` は STRM のリンクルーティング用に予約されています。 |
| `token` | string | *(必須)* | アカウントの API トークンまたはキーです。Real-Debrid のトークンは http://real-debrid.com/?id=20475782、TorBox のトークンは https://torbox.app/settings、AllDebrid のトークンは https://alldebrid.com/apikeys?uid=1kk5i から取得できます。`nzb` では使われません。代わりに `nntp` で認証します。Real-Debrid のトークンは、環境変数 `TOKEN` または `RD_TOKEN` で渡すと、初回起動時に設定ファイルを自動作成できます。 |
| `download_tokens` | list | `[]` | **Real-Debrid と AllDebrid:** 同じサービスのバックアップ API トークンです。現在のトークンの帯域上限に達したときに使われます。このエントリーのカタログ（[ローカルカタログ](#local-debrid-catalogs)を含む）を使いますが、追加アカウントのトレントライブラリは取り込みません。**TorBox:** 指定はできますが、トークンのローテーションではアカウント固有のトレント/ファイル ID は付け替えられません。別々のアカウントには別々のプロバイダーエントリーを使ってください。NZB では使われません。Premiumize、Debrid-Link、Offcloud は、保存されたファイル ID がその一覧を取得したアカウントに属するため、アカウントごとに別のエントリーが必要です。 |
| `strm_link_token` | string | `""` | `/strm/` エンドポイントに届く読み取りを解決する専用の API トークンです。プレーヤーが `.strm` を開いたときに、ライブマウントがストリーミングに使うトークンを消費しないようにします。未設定の場合は `token` が使われます。**Real-Debrid と AllDebrid:** 認証情報をローテーションする 2 つのバックエンドです。そのため、`.strm` のトラフィックを専用のキーに固定することに意味があるのはこの 2 つです。`torbox` と `nzb` のエントリーでは受け付けられますが使われません。Premiumize、Debrid-Link、Offcloud では、アカウント自身の `token` のみ受け付けます。 |
| `disabled` | bool | `false` | アカウントを読み込まずに設定ファイルに残しておきます。すべてのエントリーが無効だと、読み込みは失敗します。 |
| `watchlist` | bool | `false` | 新しいトレントの追加で最初に試されるアカウントとして指定します。対象は、ダウンロードクライアントのエンドポイントと、acquisition の Torznab インデクサーです。指定できるのは 1 エントリーのみで、`nzb` と `torbox_nzb` のエントリーには指定できません。どれも指定されていない場合は、トレントを追加できる最初のアカウントが使われます。acquisition の NZB は Usenet バックエンドに送られ、このアカウントには送られません。[ウォッチリスト](#watchlist) を参照してください。 |
| `add_torrents` | bool | `true` | このアカウントに新しいトレントを割り当てるかどうかです。対象は、ダウンロードクライアントのエンドポイントに渡されるものと、acquisition が Torznab インデクサーから取得するものです。アーカイブ用のアカウントや、割り当て枠が埋まっているアカウントでは `false` にします。そのアカウントは引き続きライブラリを提供し読み取りはされますが、新しいものは追加されません。**`providers:` リストの順序は、追加を受け付けるアカウントを試す順序です。** そのため、このキーとリストの順序は合わせて読まれます。`watchlist: true` を指定したアカウントは、リスト内の位置に関係なく最初に試されます。同じエントリーで `false` と `watchlist: true` を組み合わせることはできません。`nzb` または `torbox_nzb` のエントリーでは、このキーは無視され、起動時に警告が出ます。これらはトレントを受け取ることがないためです。[`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) を参照してください。 |
| `cached_only` | bool | `false` | **`torbox_nzb` のみ。** 各 NZB を TorBox の `add_only_if_cached` 付きで投稿します。そのため TorBox は、すでに保持しているリリースだけを受け付けます。キャッシュにない場合は、アカウントに何も残らず、理由とともに失敗として一覧に載ります。それでも、1 時間あたり 60 回の投稿の 1 回として数えられます。オフの場合、TorBox は渡されたものをすべて取得します。他の種類では無視され、起動時に警告が出ます。トレントの取得は [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) を使います。[TorBox のホスト型 Usenet](../providers/torbox-nzb.md) を参照してください。 |
| `warm_connections` | int | `1` | このアカウントが**これまで使ってきた各ホストに対して**、接続を確立済みの状態で保つ数です。そうすると読み取りのたびに接続を開き直さずに済みます。上限は 4 です。`-1` にすると何も保ちません。`nzb` エントリーでは無視されます。そちらのフロアはアカウントごとに設定され、[`nntp.warm_connections`](../guides/usenet.md) にあります。[ウォーム接続](#warm-connections) を参照してください。 |
| `library` | block | *(なし)* | このアカウントのカタログを、アカウント上ではなくローカルの `.zurgtorrent` ファイルで保持します。または、完了したリリースをそのようなカタログへ移します。[ローカル debrid カタログ](#local-debrid-catalogs) を参照してください。 |
| `nntp` | block | *(`nzb` では必須)* | ニュースサーバーの認証情報です。種類が `nzb` の場合は必須で、他の種類では無視されます。 |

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

#### アカウントがキーを拒否する場合 {#when-an-account-refuses-its-key}

サービスがアカウントのキーを拒否した場合、他のアカウントは、そのキーを使わずに読み込みと配信を続けます。これには、無効化されたかタイプミスがある Real-Debrid トークン、削除された AllDebrid キー、そして API 経由でトレントの一覧を取得できない無料プランの TorBox アカウントが含まれます（[TorBox の制限](../providers/torbox-limits.md#account-limits)を参照）。zurg は、これを一度だけ `Account <name> refused zurg (<reason>)` の形式でログに記録します。また、そのアカウントのダッシュボードのカードには `Refused:` と理由が表示されます。`/stats` には、同じ理由が `user_infos[].refused` として含まれます。

アカウントのリリースはライブラリに残ったままですが、再生はできません。何も削除や修復はされないため、メディアサーバーからは消えたように見えません。zurg は 10 分ごとにアカウントへ問い合わせ直します。応答があると、zurg はそのアカウントを再びリストに表示し、`Account <name> accepts zurg's key again` というログを出力します。

TorBoxの`download_tokens`設定は、RDやADのロック済みリンクで可能な、アカウントをまたいだ再生時のフォールバックを提供しません。TorBoxのリゾルバーはAPIキーを変更しますが、既存のソースからtorrent/ファイルIDを引き継ぎます。TorBoxのプロバイダーエントリーを別々に用意すると、各アカウントのIDとカタログはそれぞれ独立して保たれます。ローカルライブラリの場合は、ポータブルなマニフェストを各エントリーの専用ソースディレクトリに置いてください。

#### TorBox のシーディング {#torbox-seeding}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `tb_seed_torrents` | 文字列 | `never` | zurg が TorBox アカウントに追加するトレントをシードするかどうかを決めます。`never` は追加するすべてのトレントでシードをオフにします。`auto` は TorBox アカウントのシード設定に任せます。`always` は追加するすべてのトレントでシードをオンにします。設定内のすべての TorBox アカウントに適用され、変更すると次に追加するトレントからすぐ反映されます。それ以外の値を指定すると、zurg は起動しません。 |

```yaml
tb_seed_torrents: never
```

特別な理由がなければ `never` のままにしておいてください。この設定は、アップロード量で評価するプライベートトラッカー向けのものです。[`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) エンドポイント経由で `.torrent` ファイルとして取得したリリースは、この設定で追加されます。そのため `always`（または、シードするよう設定したアカウントでの `auto`）にすると、TorBox がそのファイルをトラッカーのスウォームへアップロードし直します。Sonarr や Radarr にインポートしても、これは止まりません。クライアントが削除した完了済みのダウンロードも、アカウント上に残ります。

**シード中のトレントは、シードしている間ずっとプランのアクティブスロットを1つ占有します。** TorBox は、シード中のトレントもダウンロード中のトレントと同じように数えます。プランごとの同時上限は 3、5、10 です（Essential、Standard、Pro）。シード時間はそれぞれ最大 24 時間、14 日、30 日です。すべてのスロットがシード中のトレントで埋まると、そのアカウントでの新しい取得と修復は、トレントのシード時間が終わるか、TorBox 上でトレントを削除してスロットが空くまで止まります。シードは、TorBox のフェアユース上限にもアップロードとしてカウントされます。`never` にしておけば、これらは一切起きません。だからこれがデフォルトになっています。

`auto` は TorBox にシードの指定を一切送りません。そのため、アカウントのシード設定がそのまま適用されます。誰も変更していないアカウントでは、TorBox 側の Auto になります。`always` と `never` は、zurg が追加したトレントに対してだけアカウント設定を上書きし、アカウント内のそれ以外には手を加えません。

#### Usenet アカウント {#usenet-accounts}

`nzb` タイプは debrid サービスではなく Usenet です。`nzbs/` ディレクトリに置いた `.nzb` ファイルがライブラリ内のトレントになり、読み込みはニュースサーバーから記事を取得してその場でデコードすることで行われます。同じディレクトリをスキャンすることになるため、有効な `nzb` エントリは 1 つだけサポートされています。追加のニュースサーバーは、そのエントリの `nntp.servers` の下に書いてください。同じライブラリを提供するものであり、2 つ目のコピーを作るものではありません。[`torbox_nzb`](../providers/torbox-nzb.md) エントリと並んで `nzb` エントリを置くことも同じ理由で拒否されます。その種類は独自の作業ディレクトリを持つ別のインスタンスで実行してください。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `host` | string | *(必須)* | ニュースサーバーのホスト名。例: `news.example.com`。 |
| `port` | int | TLS 利用時 `563`、未使用時 `119` | ニュースサーバーのポート。 |
| `tls` | bool | `false` | 接続を TLS でラップします。 |
| `username` | string | `""` | アカウントのユーザー名。 |
| `password` | string | `""` | アカウントのパスワード。 |
| `connections` | int | `8` | アカウントの同時接続許容数。Zurg はこの数で読み込みを行います。1 接続ではプランのスループットの一部しか出ないため、ストリーミングでは 1 記事ずつ取得するのではなく許容数を使い切ります。プランで許可された数を超えると接続が拒否されるので、実際の数値を設定してください。 |
| `pipeline_depth` | int | `4` | 1 接続で zurg が一度に要求する記事の数。上限は 8 です。同時に複数のコマンドを処理できないサーバーの場合は `1` に設定してください。バッチが繰り返し途切れた場合、zurg は警告を出して自動的に 1 に下げます。 |
| `warm_connections` | int | `4` | `connections` のうち、アイドル状態でサインイン済みのまま開いておく接続数。読み込みで接続確立を待たずに済みます。`connections` を超えることはありません。`-1` にすると何も保持しません。接続時間で課金されるプランや、アイドルクライアントを嫌うサーバーの場合に使います。[ウォーム接続](#warm-connections)を参照してください。 |
| `socket_receive_buffer_kb` | int | 未設定 | 各接続のカーネル受信バッファを KiB 単位で固定します。未設定のままにしてください。固定されたバッファはカーネルによる自動調整が効かなくなります。Linux では受信ウィンドウが約 64 KiB に抑えられ、遅延のあるリンクではアカウントのスループットの大半が失われます。自動調整をしないカーネル、または上限が低すぎるカーネル向けの設定です。 |
| `cache_size_mb` | int | `512` | デコード済みの記事データをメモリに保持する量。ファイルごとではなく、読み込み中のすべてのファイルで共有されます。 |
| `priority`, `backup`, `backbone` | | | `servers` 配下の他のアカウントとの関係で、このアカウントがどう扱われるか。意味は[こちら](#more-than-one-news-server)と同じです。 |
| `servers` | list | `[]` | 記事単位でフォールバックする追加のニュースアカウント。[複数のニュースサーバー](#more-than-one-news-server)を参照してください。 |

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

##### 複数のニュースサーバー {#more-than-one-news-server}

保持期間はプロバイダーごとに決まります。あるサーバーで期限切れになった記事が、別のサーバーには残っていることがよくあります。2つ目のアカウントがない場合、消えた記事を取り戻す方法はPAR2しかなく、そのためにはリリース**全体**を読み直す必要があります。だから2つ目のサーバーがあれば、1つの記事を取り直すだけで済むか、すべてを読み直すことになるかの差が生まれます。

上に挙げたキーは最初のアカウントについてのものです。`servers` の下に書いたものは追加のアカウントで、`priority` の順に使われます。同じ番号のアカウントは負荷を分け合い、番号が大きいほど、小さい番号のアカウントが記事を渡せなかったときに呼び出されます。`backup` のアカウントは最後に使われます。既存の単一サーバー設定はそのまま動き続けます。

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `name` | string | `host` の値 | ログでアカウントを識別するためのラベルです。 |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | 上記と同じです。各アカウントは独自の接続数の上限を持ちます。パイプラインと受信バッファは、それらに耐えられるかどうかがサーバーごとに異なるため、アカウントごとに設定します。 |
| `priority` | int | `0` | 最初に問い合わせる順番で、小さい値から使われます。同じ優先度のアカウントは1つのプールを構成します。各リクエストは、空いている接続数に比例した重みを付けてランダムに選ばれたアカウントへ送られます。そのため通常時のトラフィックは各アカウントの `connections` の比率で分かれ、接続を長く占有する遅いアカウントには送られる量が少なくなります。あるアカウントが持っていない記事は、他のアカウントに問い合わせられます。ログインは受け付けるのに、連続したリクエストがタイムアウトするアカウントは、まず1分、次に2分というように最長30分まで一時停止されます。その間は他のアカウントが応答を続けます。停止中に他のアカウントが記事がないと答えても、それは最終結果とはみなされません。その後、一度に1件ずつのリクエストで応答が返ってくるまで試されます。1つのリリースの記事を8件連続で拒否したアカウントは、そのリリースの残りについて最後に問い合わせられます。ダッシュボードのトラフィックカードと1時間ごとのログ行には、各アカウントの分担割合と一時停止の有無が表示されます。分散させると、1つのアカウントを先に埋める方式よりもログイン回数が少し増えます。各アカウントが自分のウォーム接続を保持して補充するため、同時読み取りがN件あった場合、1アカウントでN接続を開く代わりに、2アカウントでおよそ2N接続が開かれます。分散が始まると zurg は警告を、回復すると一行のログを出力します。 |
| `backup` | bool | `false` | ブロック（従量課金）アカウントであることを示します。すべての主要アカウントが *記事なし* と答えたとき、チェックサムに失敗したコピーを送ってきたとき、タイムアウトしたとき、または接続できなかったときにだけ問い合わせられます。主要アカウントが**混雑している**だけでは不十分です。無制限のアカウントで賄えるものに従量課金のバイトを使わないよう、zurg は待機します。 |
| `backbone` | string | `""` | このアカウントが解決する記事のスプールです。同じバックボーンを持つ2つのアカウントは同じ記事を保持しているため、一方が記事なしと答えた場合、またはチェックサムが一致しない記事を送ってきた場合、もう一方には同じ質問をせずスキップします。 |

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

リリースを修復する必要があるかを判断する集計は、記事が欠けていると判定する前にすべてのアカウントに問い合わせます。そのため、あるプロバイダーで穴があいていても別のプロバイダーから配信できるリリースは、PAR2の再構築を引き起こしません。

最上位のキーは、修復の後に残るものを決めます。

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `par2_patch_cache_mb` | int | `512` | PAR2修復によって再構築されたバイトが `data/par2/` で占めてよい容量です。これらのバイトは、リーダーがニュースサーバーに再度要求できない唯一のものです。それらを運んでいた記事はすでに消えています。そのため保存しておけば、再起動のたびにリリース全体を読み直して同じ数メガバイトを取り戻す必要がなくなります。保存されるのは壊れた記事の範囲だけで、損傷したリリース1件あたり一桁メガバイト程度です。予算を超えると、最も長く使われていないリリースから順に全体が削除されます。負の値を指定すると永続化は無効になり、修復はプロセスの生存期間中メモリ上にのみ保持されます。 |

さらに2つのキーは、解析済みのNZBがメモリにかける負荷を決めます。

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `nzb_segments` | string | Linux/macOS/BSD では `mmap`、Windows では `resident` | 解析済みNZBの記事リストをどのように保持するかです。**再起動が必要です。** `mmap` は記事リストを `data/nzb-index/<id>.bin` に書き出し、そのファイルを必要なときにマップします。そのためデータはzurgのヒープではなくページキャッシュに置かれます。`reparse` はリリースが落ち着いた後にリストを解放し、読み取りや修復が必要になったときにディスク上のNZBから再読み込みします。ディスクは使いません。`resident` はプロセスの生存期間中、すべてのリストをメモリに保持します。これは **以前の動作** で、これまでのすべてのビルドがこの方式でした。認識できない値は既定値として扱われ、起動時の警告で名前が示されます。どの場合でも、実際に有効なモードは起動時にログへ出力されます。 |
| `nzb_segments_idle_secs` | int | `120` | 遅延モードで、リリースの記事リストが最後に読まれてから保持される時間です。**再起動が必要です。** 30秒ごとに掃除が行われるため、10 はその掃除が守れる最短の時間であり、ダッシュボードの下限でもあります。`resident` では無視されます。`resident` は何も解放しないためです。`0` を指定すると既定値になります。 |

ここでのトレードオフは、通常のメモリと速度のトレードオフとは違うので、はっきり述べておく価値があります。一覧表示（ライブラリの更新、フィンガープリントの確認、*arr がジョブが落ち着いたかを尋ねるなど）は、どのモードでも記事に触れることはありません。ファイル名、サイズ、記事数は、エントリそのものから答えられます。遅延モードのコストは、`nzb_segments_idle_secs` の間誰も触れていなかったリリースの *最初の* 読み取りで、節約されるのは、記事リストがそれ以外の時間に占めるヒープです。60ファイル・30,000セグメントのリリース（Apple M3 Pro）での計測は次のとおりです。

| | 落ち着いた後のリリースあたりのヒープ | アイドルなリリースの最初の読み取り | 読み取り経路での記事あたりの時間 |
|---|---|---|---|
| `resident` | 1.74 MB（セグメントあたり 58 B） | — | 6 ns |
| `reparse` | 21.3 kB（セグメントあたり 0.71 B） | 39 ms | 52 ns |
| `mmap` | 16.6 kB（セグメントあたり 0.55 B） | 0.27 ms | 63 ns |

`mmap` での再読み込みの約3分の2は、マップしたばかりのインデックスに対するチェックサムの計算によるものです。マップ自体は 0.08 ms です。それだけの価値はあります。チェックサムがなければ、アリーナ内の1バイトの破損が、誰も投稿していないメッセージIDとして扱われてしまいます。ニュースサーバーはそれを記事なしとして応答し、上位のすべての層がそれをリリースの損傷と解釈してしまいます。

実際のライブラリでの結果は次のとおりです。2,636 件のNZB、2,760万セグメント、同じコーパスに対して同じバイナリを3回実行し、スキャン後はアイドル状態でした。

| | 常駐セット | 生きているヒープ | アイドル時のCPU | コールドオープン（p50） | ディスク上のインデックス |
|---|---|---|---|---|---|
| `resident` | 2,921 MB | 2,677 MB | 23 % | 806 ms | — |
| `reparse` | 1,188 MB | 987 MB | 31 % | 1,018 ms | — |
| `mmap` | **1,135 MB** | **921 MB** | 23 % | **694 ms** | 1,456 MB |

ウォームオープン、ストリーミングのスループット、起動時間には違いがありませんでした。実際にマッピングが可能な環境では `mmap` が既定です。ディスク以外のすべての項目で勝っているからです。コールドオープンでも勝ちます。書き込み済みのアリーナをマップするのはシステムコール1回ですが、NZBを再度パースするには数メガバイトのXMLを処理する必要があるためです。そのコストは、記事1件あたりおよそ55バイトのディスク容量と、スキャン時にリリースごとに1回の余分な書き込みです。インデックスは NZB が変わるたびに書き直され、NZB が削除されると一緒に削除されます。`data/` が大きくなってはいけないホストでは `reparse` を選んでください。Windows にはメモリマッピングがありません。インデックスはヒープに読み込まれることになり、常駐メモリに加えて再読み込みのコストもかかってしまいます。そのため Windows の既定値は `resident` のままで、遅延モードとして選ぶ価値があるのは `reparse` です。

## 2. メディアサーバー連携 {#2-media-server-integration}

zurg をメディアサーバーに接続すると、ライブラリの更新、メタデータの照合、ウォッチリストの監視が自動で動くようになります。

### Premiumize、Debrid-Link、Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

これらのバックエンドは、ライブラリの閲覧、ストリーミングとリダイレクトによる読み取り、STRM、マグネットリンクの追加、`.torrent` のアップロードと削除に対応しています。各アカウントは、それぞれ専用の `__<name>__` ディレクトリにも表示されます。アカウントは、ダッシュボードか `zurg setup` で追加してください。手動操作なしのセットアップでは、`--premiumize-token-file`、`--debridlink-token-file`、`--offcloud-token-file` のほか、`PREMIUMIZE_TOKEN`、`DEBRIDLINK_TOKEN`、`OFFCLOUD_TOKEN` も使えます。

Premiumize では、完了した転送と、転送リストを消去した後も残っているクラウドファイルがマウントされます。ネストされたフォルダはパスをそのまま維持します。zurg 経由で渡されたハッシュは `data/premiumize/<account>/sources.json` に保存されるので、再起動や完了済み転送の消去後も、アカウント間のハッシュ照合が維持されます。ハッシュが記録されていないインポート済みのクラウドコンテンツもストリーミングはできますが、ハッシュによる修復や、別アカウントとのハッシュ照合はできません。zurg から Premiumize の転送を削除すると、その転送が所有するファイルも一緒に削除されます。クラウドストレージとフェアユース（fair-use）のクォータは、引き続きアカウント自身の上限になります。

Debrid-Link は、ページネーションを使ってシードボックスの一覧を取得し、各ファイルはそのIDで解決します。廃止されたキャッシュエンドポイントは使っていません。そのため、キャッシュのみの追加では、ヒットかどうかは追加時のレスポンスからしか判断できません。1日あたりの追加回数やトラフィックのクォータ超過は、アカウントの上限として報告されます。フラッド拒否（flood refusal）を受けると、バックエンドは一時停止します。

Offcloud は、cloud explore エンドポイントを通じてファイルハンドルを解決します。ファイルサイズは配信サーバー側で照合されます。キャッシュされた torrent のメタデータは、一意に対応付けられる場合にフォルダパスを補完します。曖昧なファイル一覧はエラーとして報告されます。不正な形式のマグネットリンクは、送信前に拒否されます。

配信URLは、キャッシュの期限が切れたとき、または読み取りで無効と判定されたときに更新されます。生成されたURLとSTRMへのアクセスは非公開にしてください。プロバイダのクォータは、データを配信しているアカウントに属します。これら3つのバックエンドでは、アカウントエントリごとに1つの認証情報を使い、別のアカウントのファイルIDを使い回すことはありません。

### メディアサーバーがマウントを別のパスで見ている {#media-server-sees-the-mount-at-another-path}

スキャンでは、変更されたフォルダをメディアサーバーから見たパスで指定します。zurg はそのパスを `mount_path` から組み立てます(例: `/mnt/zurg/movies/<release>`)。そして、そのパスがセクションのフォルダで始まるライブラリセクションにスキャンを送ります。どのセクションのフォルダにも一致しない場合、つまりサーバーがコンテナ内で別の場所にマウントを見ている場合は、zurg はリリースの最上位ディレクトリ(`movies`)を取り出し、`/movies` で終わるセクションフォルダ(例: `/zurg/movies`)を一つ探します。そのうえで、そのセクションにパスを書き換えてスキャンを送ります(`/zurg/movies/<release>`)。これは Plex、Jellyfin、Emby のいずれでも同じように動作し、設定は不要です。

二つのセクションフォルダが同じディレクトリ名で終わる場合(たとえば `/zurg/movies` と `/zurg4k/movies`)、zurg は推測で選ぶことはしません。両方の名前を挙げた警告をログに出し、そのディレクトリについてはスキャンを送りません。フォルダに異なる名前を付けるか、ライブラリをコンテナ内で `mount_path` と同じパスにマウントしてください。`mount_path` による一致は常に最初に試されます。

### Plex 連携 {#plex-integration}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `plex_server_url` | string | `""` | Plex サーバーの URL。Plex のマッチングとスキャンに必要です。Watchlist には `plex_token` だけで足ります。例: `http://localhost:32400`。ダッシュボードの Plex サインインで選んだサーバー用にこの値が書き込まれます。そこで rex を選んだ場合は `rex_url` にも書き込まれます。Plex サーバーが rex のときは、zurg は Plex のマッチング、シーズン修正、Plex のバックアップ、ゴミ箱の掃除を一切行いません。rex は Plex データベースを持たず、各タイトルの情報は zurg から受け取るためです（[plex.md](../guides/plex.md#when-the-plex-server-is-rex) を参照）。 |
| `plex_token` | string | `""` | Plex の認証トークン。`plex_server_url` と一緒に必要です。 |
| `plex_scan_check_url` | string | `plex_server_url` の値 | zurg がマウントを再起動する前に、ライブラリのスキャンが実行中かどうかを確認する Plex サーバー。スキャン中は待機します。スキャン中にマウントが消えると、Plex は見えなくなったものをすべてゴミ箱に入れてしまいます。独自の Plex 連携を実行していないインスタンスでこれを設定してください。通常は、プロバイダーごとに 1 インスタンスです。そこで `plex_server_url` を設定すると、Plex のマッチングも始まってしまいます。 |
| `plex_scan_check_token` | string | `plex_token` の値 | `plex_scan_check_url` 用のトークン。 |
| `plex_match_every_mins` | int | `1440` | zurg が Plex ライブラリをスキャンして、torrent を Plex のアイテムにマッチングする間隔（分）。どの torrent がどの Plex メディアに対応するかを表示するといった機能を有効にします。最小 1。`0` の場合はデフォルト値になります。`mount_path` の設定が必要です。 |
| `plex_watchlist_enabled` | bool | `false` | `watchlist.enabled` の旧表記（[ウォッチリスト](#watchlist) を参照）。引き続き有効です。 |
| `plex_watchlist_check_every_secs` | int | — | `watchlist.check_every_secs` の旧表記。ブロック側で設定されていない場合は引き続き有効です。 |
| `watchlist_quality` | string | `"best"` | `watchlist.quality` の旧表記。ブロック側で設定されていない場合は引き続き有効です。 |
| `plex_settings_policy` | string | `"guard"` | debrid マウントにとって重要な Plex の設定を、zurg がどこまで修正してよいかを決めます。`off`（何も触らない）、`warn`（すべてを報告するが変更しない）、`guard`（値が誤っているとライブラリを失う設定だけを修正し、残りは報告する）、`enforce`（誰にも見えない結果のためにファイル全体をデコードさせてしまう設定も修正する）のいずれかです。Skip Intro、Skip Credits、プレビューのスクラビング、チャプター画像、音量の均一化、ソニック解析など、見える機能が背後にあるものは、報告のみです。[Plex 設定](../guides/plex.md#recommended-plex-settings) を参照。 |
| `plex_settings_ignore` | list | — | ポリシーに関係なく zurg が変更しない Plex 設定 ID。大文字小文字は区別しません。設定単位で指定するため、ある設定を除外しても、その隣の設定は引き続き対象になります。zurg が知らない設定 ID は起動時に報告され、何も変更されません。ダッシュボードの **Let Plex Empty Its Own Trash** スイッチは、この一覧に `autoEmptyTrash` を書き込みます。[設定を 1 つだけ除外する](../guides/plex.md#opting-out-of-one-setting) を参照。 |

> **Note:** Plex はダッシュボード（Web UI）の認証フローで設定するのが最適です。このフローが `plex_server_url` と `plex_token` を `config.yml` に書き戻します。上記のキーは手動設定用としても引き続きサポートされています。

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurgは[rex](../../rex/with-zurg.md)にファイルを供給できます。rexは公式のPlexアプリ向けのメディアサーバーで、zurgからすべてのファイルを読み取ります。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | このzurgからライブラリを構築するrexのURL。例: `http://192.168.1.20:32400`。ダッシュボードのPlexサインインでrexを選ぶと、rexがソースを取得するアドレス(LANまたはTailscaleのアドレス、プレーンHTTP)が設定され、再起動なしでフィードが始まります。Plexにサインインせずにrexへ供給したい場合は手動で設定してください。zurgは、設定されたディレクトリ内のすべての動画ファイル、`rex_music`で指定されたディレクトリ内のすべての音声ファイル、`rex_photos`で指定されたディレクトリ内のコミックブックを、パス、サイズ、IMDb ID、ffprobeが読み取ったメディア詳細とともにrexへプッシュします。プッシュのタイミングは、ライブラリの読み込みが完了したとき、`rex_snapshot_every_hours`ごと、そしてリリースが追加・解析・名前変更・移動・削除されたときです。rexはffprobeが解析するまでファイルを再生できないため、`rex_url`を設定すると、そのキーの設定に関係なく`auto_analyze_new_torrents`が有効になり、ライブラリの読み込み後に残りのライブラリを解析し、その後は毎日解析します。各プローブは、そのリリースを保持しているアカウントから読み取ります。視聴しないライブラリのトラフィックを避けたい場合は、ディレクトリを絞り、`tags_*`フィルターは使わないでください(いずれかを設定すると、そのアカウント上のすべてのリリースが解析されます)。更新時には、新しいリリースをファイリングする前に、`dmm_api_key`を通じて各リリースのIMDb IDも検索します(リリースの配置方法は`dmm_api_key`を参照)。`__magic__`内の動画の横に\*arrやBazarrが書き込んだ字幕も、動画とともにrexへ送られます([magic.md](../guides/magic.md)を参照)。zurgは、rexがファイルを読み取る場所も伝えます。それは`http://<address>:<port>/dav`にあるzurgのWebDAVで、設定されていれば`username`と`password`も含まれます。アドレスは、1つのアドレスである場合は`host`になります。そうでなければ、zurgからrexへの接続が出ていくアドレスになります。コンテナ内では、それはコンテナ自身のアドレスであり、rexが同じLinuxマシン上で動いている場合にのみ到達できます。WindowsまたはmacOSのDocker Desktopでは、代わりにzurgをネイティブにインストールしてください。rexが別のマシン上にあるLinuxでは、zurgコンテナに`network_mode: host`を設定します。zurgは`rex reads zurg's files from <url>`とログに出力し、rexがそのアドレスに到達できないと報告した場合(確認機能付きのrexナイトリー)に警告します。到達できないrexには再試行が行われ、その後はライブラリ全体が送信されます。これを待つ処理はありません。`plex_server_url`がこの同じrexである場合、Plexのスキャンは送信されません。スナップショットの後と10分ごとに、zurgはrexで行われたそのリリースに対するFix Matchesを読み取り、マネージページで後から別のIDを設定していない限り、それを各リリースの手動設定IDとして保持します。DMMはそのIDに基づいてリリースを配置します。ディレクトリに対してrex内で独自のライブラリを持たせるには、そのディレクトリに[`rex_shows`、`rex_movies`、`rex_music`、または`rex_photos`](#directory-options)を設定します。rexを使わない場合は`rex_url`を空のままにしてください。 |
| `rex_feed_token` | string | `""` | `REX_FEED_TOKEN`を指定して起動したrexにのみ使用します。同じトークンを指定すると、zurgはそれをすべてのプッシュに付与して送信します。トークンなしで起動したrexでは空のままにしてください。 |
| `rex_source` | string | `"zurg"` | rexがこのzurgを識別するためのソース名。同じrexに供給する各zurgには、それぞれ別の名前を付けてください。 |
| `rex_snapshot_every_hours` | int | `6` | ライブラリ全体をrexへ再度プッシュする間隔。欠落したプッシュによって生じた不整合を修復します。デフォルト値はどの構成にも適しています。 |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### ウォッチリスト {#watchlist}

Plexのウォッチリストに何かを追加すると、zurgがそれを取得します。新しく追加された項目はすべて、インデクサーで検索されます。NewznabインデクサーはNZBを返し、それはSonarrの取得やStremioの再生とまったく同じようにUsenetバックエンドへ入ります。3つは命名ルールを共有しているので、互いの取得を見つけ合い、同じものを重複して取得することがありません。Torznabインデクサーはtorrentを返し、そのdebridアカウントにすでにキャッシュされている場合に限り、そのアカウントへ追加されます。`prefer`は、同じ解像度のリリースの間でどちらの種類を先に試すかを決めます。映画は1つのリリースになります。シリーズはシーズンごとに取得され、シーズンパックが個別のエピソードより優先されます。パックが投稿されていないシーズンは、検索で見つかった個別エピソードに戻り、各エピソードで最良のリリースが選ばれます。項目は、その背後にあるリリースが確認され、かつ`remove_after_grab`がそれを許可した場合にのみウォッチリストから外れます。失敗した項目はリストに残ります。5分後、10分後、15分後、その後1時間後と、間隔を広げながら再試行され、2週間失敗し続けたタイトルは、取得ページで再開するまで保留されます。詳しくは[persistence and recovery](../guides/acquisition.md#persistence-and-recovery)を参照してください。

`plex_token`と、少なくとも1つのインデクサーが必要です。独自のリストがない場合は、Stremioアドオンのリストを借用します。モニターはPlexのクラウドサービスと通信するため、`plex_server_url`は必須ではありません。NZBには、同じインスタンス上の`nzb`または`torbox_nzb`プロバイダーが必要です。Torrentには、それを受け付けるdebridアカウントが必要です。どちらか一方があれば十分です。

以下のすべてのオプションは、インデクサーリストを含めて、設定ページの**Plex Watchlist**にあります。ダッシュボードはレガシーのフラットなキーではなく、このブロックを書き込みます。そこでモニターをオフにすると、スイッチにORされている`plex_watchlist_enabled`も消去されます。`remove_after_grab`と`only_new_items`は再起動が必要です。`acquisition.sources`の`type: plex_watchlist`エントリーは、そのエントリーが無効になっていても、このブロックのスイッチ、`check_every_secs`、`remove_after_grab`、`only_new_items`を置き換えます。そのため、エントリーがある場合はそのエントリー側で設定してください。ここで指定した値ではなく、省略された場合はデフォルトが使われます。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `enabled` | bool | `false` | モニターを起動します。レガシーの`plex_watchlist_enabled`キーも引き続き有効です。 |
| `check_every_secs` | int | `60` | Plexのクラウドサービスでウォッチリストを確認する間隔です。 |
| `indexers` | list | `[]` | 検索するインデクサーです。各エントリーは`name`、`url`、`api_key`を持ち、任意で`api_path`と`type`を指定できます。`type: torznab`はtorrentインデクサーを示します。省略時は`newznab`です。`url`または`api_key`がないエントリーは検索されません。`acquisition.indexers`では、Zilean のようにキーを必要としないTorznabインデクサーは`api_key`を省略でき、zurgは起動時に検索しないエントリーを名指しで通知します。このリストが空のときにそのまま借用される`stremio.indexers`と同じ形式です。 |
| `prefer` | string | `"usenet"` | 同じ解像度のNZBとtorrentの両方が使える場合に、どちらの種類を先に試すかを決めます。まず解像度で判断するため、2160pのtorrentは1080pのNZBより先に試されます。`usenet`はNZBを先に、`torrents`はtorrentを先に試し、`best`はランキングだけで決めます。[Newznab と Torznab](../guides/acquisition.md#newznab-and-torznab)を参照してください。 |
| `max_size_gb` | int | `0` | この値より大きいリリースは、映画と単一エピソードでは除外され、シーズンパックは1エピソードあたりがこの値を超えると除外されます。`0`は制限なしを意味するため、`best`はフルディスクのremuxも選びます。zurgはNZB自体でもサイズを再確認するため、インデクサーがサイズを示さなかった、または誤って示した投稿も同じ制限の対象になります。インデクサーがサイズを示さなかったtorrentは受け入れられます。 |
| `max_season_size_gb` | int | `0` | シーズンパックが含む各シーズンへの上限で、パックが示す各シーズンごとに適用されます。`0`は制限なしです。パックは、設定されていれば`max_size_gb`で1エピソードあたりの上限のみで判断されるため、長いシーズンのremuxも対象に含まれます。 |
| `quality` | string | `"best"` | 勝つリリースを決めます。`best`(解像度が先、次にサイズ)、`4k`、`1080p`、`720p`(その解像度を優先し、なければbestに戻る)、`smallest`のいずれかです。レガシーの`watchlist_quality`キーも引き続き有効です。ここでは値は1つだけです。リストを受け付けるのは`acquisition.quality`のみです([取得元](#acquisition-sources)を参照)。 |
| `remove_after_grab` | bool | `true` | zurgが取得したリリースが確認されたら、そのタイトルをPlexのウォッチリストから外します。リリースがすでにライブラリにあったタイトルは残ります。Plexは削除したエントリーの記録を残さないため、リストを保持したい場合は`false`に設定してください。 |
| `only_new_items` | bool | `true` | 最初の実行では、すでにウォッチリストにあるものは残し、その後に追加されたものだけを取得します。`false`にすると、既存のリストも順に処理します。ソースごとに、最初の実行時に一度だけ適用されます。 |

`exclude_words`のコピーはこのブロックにはありません。`DV`や`HDR10+`などの語をウォッチリストからの取得で除外したい場合は、`exclude_words`だけを含む`acquisition:`ブロックを追加するか、ダッシュボードの設定ページで**Exclude Words**を設定してください。後者は、そのブロックを書き込みます(`POST /config`のキー`acquisition_exclude_words`、`prefer_words`の場合は`acquisition_prefer_words`)。上記のすべての設定は引き続き適用されます。[excluding releases by name](../guides/acquisition.md#excluding-releases-by-name)を参照してください。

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

### 取得元 {#acquisition-sources}

`acquisition.sources` は、zurg が取得を行うサービスの一覧です。それぞれは [acquisition sources](../guides/acquisition.md) で説明している共有キューに乗ります。検索の設定（`indexers`、`quality`、`prefer`、`max_size_gb`、`max_season_size_gb`）は `acquisition:` ブロック内で `sources` の隣に置き、`watchlist:` ブロックの設定を引き継ぎます。`acquisition.quality` だけは `[1080p, 4k]` のように解像度のリストも指定できます。その場合、DMM の Wanted リストにある映画とドラマのエピソードは、リストに挙がった解像度ごとにコピーが保持されます。それ以外のソースは、リストの中で最も高い解像度を単一の `quality` として使います。詳しくは [a copy at each of several resolutions](../guides/acquisition.md#a-copy-at-each-of-several-resolutions) を参照してください。

このブロックには `concurrency`(デフォルトは `8`、`1` から `200`)も指定でき、一度に検索、確認、配置するタイトルの数を決めます。また `indexer_concurrency`(デフォルトは `3`、`1` から `16`)は、1つのインデクサーに対して同時に行うリクエストの数を決めます。インデクサーのキーを複数で共有している場合は、この値を低めにしておいてください。

`pause_while_streaming`(bool、デフォルトは`false`)は、zurgが映画やエピソードを配信している間、または最後の読み取りから10秒間、新しい取得ジョブを開始しません。すでに実行中のジョブは完了します。**再起動が必要です。** 詳しくは[視聴中のダウンロードを一時停止する](../guides/acquisition.md#pausing-downloads-while-you-watch)を参照してください。

`best_first` は `acquisition:` ブロックだけにあるオプションで、初期値はオフです。オンにすると、`radarr` または `sonarr` のソースで最初に取得するリリースが、品質プロファイルの優先順位に従うようになります。最も高い許可された解像度が最初に来ます。カットオフ以上のものはすべてカットオフとして扱われます。リリースが失敗すると、プロファイル内で順位を下げていきます。オフのときは、映画は許可されたリリースのうち確認コストが最も低いものを取ります。シリーズは `quality` で最も上位のものを取ります。その後、アップグレードのパスがカットオフを目指します。最良のリリースは大きなアーカイブセットであることが多いため、最初のファイルが届くまで時間がかかる傾向があります。[プロファイルの最良を最初に取る](../guides/acquisition.md#taking-the-profiles-best-first) を参照してください。

`upgrades` は `acquisition:` ブロックだけに属し、デフォルトで有効になっています。`upgrades: false` と書くと無効になります。DMM の Wanted リストにある映画で、リリースの解像度が `quality` が目指す解像度より低い場合、その映画はリストに残ります。より良いリリースが出ると、zurg がそれを取得します。古いコピーは、zurg が取得したものであれば削除されます。torrent の場合は zurg が追加したアカウントから、NZB の場合は watch ディレクトリから削除されます。すでにお手元にあったものであれば、削除されずに残ります。詳しくは [DMM Wanted リスト](../guides/acquisition.md#dmm-wanted-list) を参照してください。

`exclude_dv_only`（bool、デフォルトは`false`）を設定すると、HDR ラベルのない [Dolby Vision リリース](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr)をスキップします。ハイブリッドも許可したい場合は、`exclude_words` から DV を削除してください。

`exclude_disc_images`(bool、デフォルトは`false`)は、リリース名で[フルディスク](../guides/acquisition.md#excluding-full-discs)をスキップし、取得後に選択されたファイルをチェックします。

`exclude_words`(リスト、デフォルトは空)もここにあり、こちらには ウォッチリストへのフォールバックはありません。リリース名にこれらの単語のいずれかが含まれていると、どのソースからであっても採用されません。単語単位で一致し、大文字と小文字は区別しません。そのため、`DV` は `DVDRip` にはマッチしません。`DV`、`DoVi`、`Dolby Vision` は1つの単語として扱われ、`HDR10+` と `HDR10Plus` も同様です。`HDR10` と `HDR10+` は別の単語です。文字も数字も含まないエントリは、起動時に拒否されます。詳しいルール、および Radarr と Sonarr のプロファイルとの組み合わせ方は、[リリース名による除外](../guides/acquisition.md#excluding-releases-by-name)にまとまっています。

`require_words`（リスト、デフォルトは空）はその逆の設定です。自動取得では、リリース名に少なくとも 1 つこれらの単語を含むリリースだけが取得されます。一致の判定方法は同じです。リマックス（REMUX）だけを対象にする場合は `require_words: [REMUX]` と設定します。この設定を使うと、映画のストリームフォールバックも無効になります。ダッシュボードの **Require Words** で変更すると、再起動なしで次回の検索から反映されます。詳しくは [リリース名に必須の単語を指定する](../guides/acquisition.md#requiring-words-in-release-names) を参照してください。

`prefer_words`(リスト、デフォルトは空)は、その隣にあり、同じ方法で照合されます。こちらも ウォッチリストへのフォールバックはありません。リリース名にこれらの単語のいずれか(リリースグループなど)が含まれている場合、そのリリースは同じ解像度のリリースの中で先頭に来ます。先頭の単語に一致するものが次の単語に一致するものより前になります。解像度より前に来ることはありません。どのリリースにもこれらの単語が含まれていない場合は、zurg は本来選んでいたものをそのまま選びます。詳しくは [リリース名による優先](../guides/acquisition.md#preferring-releases-by-name) を参照してください。

`rank_groups`（bool、既定値は`true`）は、解像度が同じリリースを、そのリリースグループの作品が通常どの程度の品質かによって並べ替えます。並べ替えには[TRaSH Guides](https://trash-guides.info/)のティアを使い、Tier 01のグループを先頭に、TRaSHが低品質と分類したグループを最後に並べます。並べ替えは`prefer_words`の後に行われ、Usenetの場合はダウンロードの安さの後に行われます。解像度がより良いリリースを追い越すことはありません。`check_streams`（bool、既定値は`true`）は、リリースのストリームを読み取り、名前と食い違う場合にそのリリースを除外します。たとえば名前はHDRなのに映像が8ビットの場合や、名前はロスレス音声なのに音声がAC-3だけの場合が該当します。それぞれ`false`に設定すると、その機能をオフにできます。`rank_groups`は`quality: smallest`の場合と、プロファイルでリリースを並べる`radarr`および`sonarr`のソースには適用されません。`check_streams`はすべてのソースに適用されます。詳しくは[グループによるリリースの並べ替え](../guides/acquisition.md#ranking-releases-by-group)と[名前どおりではないリリース](../guides/acquisition.md#releases-that-are-not-what-their-names-say)を参照してください。

`report_history`（bool、デフォルトは`true`）は、DMM の Wanted リストに各タイトルの経緯を伝えます。具体的には、zurg が取得したリリースすべて、取得した、または取得を試みたうえで理由付きで見送ったリリースすべて、そして番組については放送済みエピソードのうち手元にあるものと不足しているものです。送信するのはリリース名、サイズ、投稿日、torrent ハッシュ、各 NZB の SHA-256 で、インデクサー名、リンク、アカウント名、パスは送りません。`upload_nzbs`（bool、デフォルトは`true`）は、DMM が求めた場合に、zurg がいずれかのインデクサーから取得した NZB を送信します。送信前に、ファイル、その記事、パスワード以外のものはすべて取り除かれます。詳しくは [zurg が DMM に伝える内容](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title) を参照してください。

`youtube`（デフォルトではオフ）は、どのインデクサーにも載っていない DMM の Wanted 映画を、制作スタジオ自身の YouTube アップロードからストリーミングします。`cookies`（サインイン済みアカウントの cookies ファイル。必須）、`ytdlp_binary`（デフォルトは `yt-dlp`）、`js_runtime`（デフォルトは `node`）、`channels`（チャンネル ID。デフォルトはフィリピンのスタジオのチャンネル）、`searches_per_hour`（デフォルトは 20）を設定できます。起動時に読み込まれます。詳しくは [YouTube から映画をストリーミングする](../guides/acquisition.md#streaming-a-film-from-youtube) を参照してください。

`acquisition.max_nzb_age_days` に正の日数を設定すると、取得前に保持期間より古い Usenet 投稿をスキップできます。デフォルト値（`0`）では制限はありません。投稿日が不明な torrent や NZB は、引き続き対象になります。

`audio_languages` と `subtitle_languages`（リスト形式、デフォルトは空）もここにあり、ウォッチリストへのフォールバックはありません。リリースは、リストに含まれる言語の音声トラックまたは字幕トラックがある場合にのみ取得されます。判定は名前ではなくストリームから読み取ります。リスト内で前に書かれた言語が優先されます。言語は ISO 639 コード（`en`、`eng`、`de`、`ger`）で書き、特定の吹き替えはサブタグで指定します（`es-419` はラテンアメリカ向け、`es-ES` はカスティーリャ、`pt-BR`、`fr-CA`、`yue` は広東語、`zh-Hant` は繁体字）。TMDB がその作品の制作言語としているものを指す場合は `original` と書けますが、これには `dmm_api_key` が必要です。`audio_or_subtitles: true`（デフォルトは false）にすると、音声と字幕の両方ではなく、どちらか一方が一致すればリリースを取得します。デフォルトでは、言語が不明なものも通します。`strict_languages: true` を設定すると、取得後に調べた主要な動画それぞれで、言語が確実に一致することを求めます。使える動画のプローブ結果がない場合は、そのときは取得を拒否します。詳しくは [音声と字幕の言語による選択](../guides/acquisition.md#choosing-by-audio-and-subtitle-language) を参照してください。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `name` | string | 必須 | 英字、数字、`_`、`-` を使え、一意である必要があります。ソースの保存済みキューを識別するため、固定した値にしてください。 |
| `type` | string | 必須 | `plex_watchlist`、`dmm`、`seerr`、`radarr`、`sonarr` のいずれか。`dmm` は [DMM の Wanted リスト](../guides/acquisition.md#dmm-wanted-list) を読み取るもので、`dmm_api_key` が設定されていれば常に `dmm-wanted` として追加されます。無効にしたい場合は `enabled: false` を指定してください。指定できるのは 1 つだけです。 |
| `enabled` | bool | `false` | 無効にしたソースはファイルに残りますが、ポーリングはされません。無効にした `radarr` や `sonarr` のソースも、管理ページの[重複表示](../guides/acquisition.md#finding-duplicate-releases)のために読み取り専用で読まれます。`url` と `api_key` を設定している場合、zurg はそのサービスに対して、zurg のダウンロードクライアント用エンドポイントからどのようにインポートしているかを問い合わせます（それ以外の目的では使いません）。詳しくは [zurg をダウンロードクライアントとしてのみ使う *arr の確認](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client) を参照してください。 |
| `check_every_secs` | int | `60` | ソースをポーリングする間隔です。 |
| `url` | string | | `seerr`、`radarr`、`sonarr` で使用します。サービスの HTTP(S) ベース URL で、認証情報、クエリ、フラグメントは含めないでください。URL のベースに加えて、末尾に `/api/v1`（Seerr）や `/api/v3`（Radarr、Sonarr）を付けた形式も受け付けます。 |
| `api_key` | string | | `seerr`、`radarr`、`sonarr` で使用します。サービスの API キーです。URL には含めず、ヘッダーとして送信されます。共有されるログや設定ファイルからは伏せ字になります。 |
| `library_path` | string | `mount_path` + `/__magic__` | `radarr` と `sonarr` のみで使用します。\*arr から見た zurg の `__magic__` ディレクトリの場所を指定します。例えば、コンテナで zurg を `/data/zurg` にマウントしている場合は `/data/zurg/__magic__` となります。その下にある映画やシリーズのフォルダは、`__magic__` 内の同じ相対パスに配置されます。それ以外の場所にあるフォルダはスキップされます。絶対パスである必要があり、`Z:\__magic__` のような Windows のパスも指定できます。zurg は、zurg のダウンロードクライアントのダウンロードフォルダが \*arr からどう見えるかとも比較し、インポートがコピーになってしまうレイアウトを検出すると報告します。詳しくは [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders) を参照してください。 |
| `remove_after_grab` | bool | `true` | `plex_watchlist` のみで有効です。`seerr`、`radarr`、`sonarr` では効果がありません。 |
| `only_new_items` | bool | `true` | `plex_watchlist` のみで有効です。`seerr`、`radarr`、`sonarr` では効果がありません。これらのソースの Wanted 項目は常に処理対象になります。 |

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

### Plex ライブラリのメンテナンス（同じホストのみ） {#plex-library-maintenance-same-host-only}

これらは zurg と同じマシンに Plex がインストールされている必要があります。Plex のデータベースファイルを直接読むためです。`plex_server_url` は別のホストやコンテナにあることが多く、HTTP エンドポイントではそのファイルを渡せません。そのため、明示的なパスで動作し、設定するまでは無効のままです。

zurg はこのデータベースを読み取り専用ハンドルで**読むだけ**です。書き込むことも、Plex を停止させることもありません。作成するファイルは 1 つだけで、それは zurg 自身の `data/plex-backups/` に置かれるスナップショットです。Plex のディレクトリに作られることはありません。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `plex_database_path` | string | `""` | `com.plexapp.plugins.library.db` へのフルパス。空にすると、このセクションのすべての機能がオフになります。Plex サーバーとして rex を使っている場合、rex にはこのデータベースがないため、zurg はスナップショットを取らず、ゴミ箱の掃除も行いません。 |
| `plex_sqlite_binary` | string | Plex がインストールする場所: Linux では `/usr/lib/plexmediaserver/Plex SQLite`、macOS では `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite`、Windows では `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` | Plex は独自の SQLite ビルドを同梱しています。標準の `sqlite3` では、このデータベースで失敗したり、破損させたりすることがあります。 |
| `plex_backups_keep` | int | `5` | 保持するスナップショットの数。それぞれがデータベース全体と同じサイズです。明示的に `0` を指定すると、スナップショットは一切取らず、観察だけを行います。 |
| `plex_backups_every_mins` | int | `15` | スナップショット間の最短間隔。zurg がクラッシュを繰り返しても、再起動のたびにデータベースをコピーしないようにするためのものです。 |
| `plex_trash_sweep_every_mins` | int | 未設定（下の注を参照） | マウントからファイルが消えた Plex のエントリを削除する頻度。未設定の場合は zurg が判断します。Plex のゴミ箱を空にする他の仕組みがない場合は 60 分ごとに削除を実行し、Plex 側がまだゴミ箱を空にしている場合は実行を止めます。明示的に `0` を指定すると zurg 自身の削除は無効になり、ゴミ箱はあなたに任されます（ダッシュボードでは、未設定は空の **Auto** フィールドとして、`0` は `0` として表示されます）。負の値を指定すると、修復を含むスイープ全体が無効になります。`0` を指定しても、Plex 自身のゴミ箱を空にする動作は戻りません。それを戻すのは `plex_settings_ignore` と、ダッシュボードの **Let Plex Empty Its Own Trash** スイッチです。[誰がゴミ箱を空にするか](../guides/plex.md#who-empties-the-trash) を参照してください。 |
| `plex_trash_sweep_max_items` | int | `50` | 1 回のスイープで削除できるエントリの最大数。これを超えると、何も削除せずにスイープを中止します。 |
| `plex_trash_sweep_max_percent` | int | `10` | 1 回のスイープで Plex ライブラリから削除できる最大割合。ライブラリの映画とエピソード（ゴミ箱に入っているものを含む）に対するパーセントで、切り上げられます。そのため、2 件以上のライブラリでは 1 件削除される場合があります。割り当てを超えているライブラリ、またはすべてのエントリが削除可能なライブラリ（1 件だけのライブラリを含む）では、そのスイープでは全エントリを残し、他のライブラリの処理は続行されます。 |
| `plex_trash_sweep_min_age_days` | int | `14` | スイープが削除できるようになるまで、エントリが赤いゴミ箱アイコンを表示し続ける期間。zurg が判定を持たないエントリに対するフォールバックです。zurg が永久に壊れていると判断したリリースは、この待機なしで削除されます。修復中のものは、経過日数に関係なく残ります。明示的に `0` を指定すると、他のガードが許す限りすぐに削除されます。 |

**スナップショットを取る理由**: Plex は毎晩自動でバックアップを取っていますが、危険なのは、Plex がスキャン中にマウントが乱れることです。その場合、数秒でライブラリが空になることがあります。夜間のバックアップは、その時点で 24 時間古くなっている可能性があります。一方、zurg がマウントに触れる直前に取られたスナップショットは、数秒前の状態です。

#### ごみ箱の掃除で決して削除されないもの {#what-the-trash-sweep-will-never-remove}

Plexのごみ箱は、削除してよいものの一覧ではありません。削除候補の一覧にすぎず、そのうちかなりの割合は間違っています:

- **まだファイルが残っているアイテム。** 映画の複数バージョンのうち1つが消えただけでも、Plexはその映画全体を削除済み扱い（tombstone）にします。そのため、ごみ箱に入っていても再生できるバージョンが残っていることがよくあります。スイープは、その幽霊バージョンを削除して対応します。すると、コレクション、アートワーク、視聴状況、`added_at` をそのまま保ったまま、アイテムがごみ箱から戻ります。何らかの理由でこの修復に失敗した場合、アイテムには **手を付けません**。ライブラリに残り、ごみ箱アイコンが付いたままになります。削除されることは決してありません。
- **エピソードがまだ残っているシリーズやシーズン。** これら自体はファイルを持っていないので、マウントの状態を理由に削除する根拠はありません。
- **削除直前に、ファイルが欠けていることを個別に確認できていないもの。**

削除はPlex標準の`emptyTrash`ではなく、アイテムごとに行います。`emptyTrash`はセクション全体が対象なので、上で挙げたものまでまとめて消えてしまいます。スイープが絶対にやってはいけないのが、まさにそれです。

#### zurg マウント上にないライブラリ {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` はPlexサーバー全体の設定なので、zurgのマウントに対してこれをオフにすると、ローカルディスクやNASにあるライブラリを含め、サーバー上の他のすべてのライブラリもゴミ箱を空にしなくなります。ファイルごとのスイープでは、それらの代わりはできません。別のディスク上のファイルが本当に消えているかどうかは、zurgが保証できることではないからです。

スイープがエントリを削除する場合（`plex_trash_sweep_every_mins` が未設定で、zurgが `autoEmptyTrash` をオフのままにしている場合、または `0` より大きい値に設定されている場合）は、毎回のパスで、ゴミ箱に何かがあり、かつ `mount_path` の上、下、または中に**場所を一つも持たない**ライブラリセクションごとに、Plex自身の**Empty Trash**も呼び出されます。これにより、zurgを導入する前に `autoEmptyTrash` がそれらのセクションに対して行っていたことが戻ります。これは、スイープの他の部分と同じガードの下で動作します。Plexがスキャン中でないこと（直前にもう一度確認します）、そしてデータベースのスナップショットを取った後にだけ実行されます。次の場合、そのパスではセクションは対象外になります。

- フォルダの一つが一覧表示できない、または何も一覧表示しない。これはマウントされていないディスクの状態です。
- ゴミ箱の項目に、読み取れるファイルが残っている、またはzurgが読み取れないファイルが残っている。
- フォルダの一つが別のzurgインスタンスのマウント上にある（その上または同じ階層に `version.txt` がある）。そのインスタンスが自分で保護します。

zurgは、自身のファイルチェックから、別のディスク上の項目を一つずつ削除することはありません。**混在セクション**、つまりひとつの場所がzurgのマウント上にあり、別の場所が他にあるセクションは、ファイルごとのスイープの対象のままになります。そのため、別のディスク上のエントリはゴミ箱に残ります。そのディスクには独自のライブラリを用意するか、ゴミ箱を手動で空にしてください。`plex_trash_sweep_max_items`、`plex_trash_sweep_max_percent`、`plex_trash_sweep_min_age_days` はファイルごとのスイープにだけ適用されます。Plex自身のEmpty Trashはセクション全体のゴミ箱を一度に空にし、経過日数による制限はありません。zurgは各フォルダをPlexが保存しているパスで読み取るため、Plexがzurgとは異なるパスを見るコンテナで動いている場合、それらのセクションは対象外になります。空にされるのは映画とテレビのセクションだけです。

#### zurg は戻ってくるかどうかをすでに把握している {#zurg-already-knows-whether-it-is-coming-back}

ファイルが見つからないエントリーはすべて、タイマーに頼る前に、zurg 自身の修復状態を確認します。

| zurg の判定 | スイープの動作 |
|---|---|
| ファイルがまだ読める（フィルターによりマウントからは隠れている） | 経過日数の期間にフォールバックする |
| 壊れているが、修復はまだ諦められていない | **エントリーを残す**。修復にどれだけ時間がかかっても |
| 壊れていて、修復不可能な理由がある（infringing、invalid、not allowed など） | **すぐに削除する**。待っても元に戻らないため |
| 判定なし（torrent がアカウントから完全に消えた場合、またはパスが解決できない場合） | 経過日数の期間にフォールバックする |

複数のバージョンを持つアイテムは、1つのまとまりとして判定されます。1つでも修復中のバージョンがあれば、アイテム全体を残します。すべてのバージョンが無効と確定した場合にのみ、そのエントリーは無効とみなされます。照会に失敗したことを理由に削除することは決してありません。zurg が保証できないものは、以下の経過日数の期間によって、これまでどおり扱われます。

#### ごみ箱アイコンは状態表示なので、削除は待機する {#the-trash-icon-is-a-status-so-removal-waits}

Plex には 3 つの状態があり、問題として目に見えるのは真ん中の状態だけです。

| 状態 | 見えるもの |
|---|---|
| Live | 通常のエントリで、再生できます |
| **Trashed** | エントリは**ライブラリに残ったままで、件数にも含まれ**、グレーアウトして**赤いゴミ箱アイコン**が付きます。再生はできません |
| Purged | 何も表示されません。エントリは Plex から完全に消えています |

ゴミ箱アイコンは、コンテンツが消えたことを知らせてくれる唯一の通知です。エントリを purge すると、その通知も一緒に消えてしまいます。アイテムは目に見えて壊れている状態ではなくなり、ただ存在しなくなります。そのため、zurg が判定を下していないエントリは、アイコンが `plex_trash_sweep_min_age_days` の期間付いたままになるまで放置されます。この猶予期間は、問題に気づいて再取得するためのチャンスです。その後も壊れたままのものは、削除しても良いジャンクだったということです。

猶予期間は、キャップやマウントプローブに加わる 3 つ目の安全層としても働きます。一時的なマウントの問題は、猶予期間が過ぎるよりずっと前に自然に解消されることが多いです。

猶予期間が適用されるのは**削除のみ**です。修復では再生可能なアイテムがライブラリに戻るので、猶予期間に関係なく次のスイープで実行されます。待ってしまうと、正常に動くアイテムが理由もなくゴミ箱アイコンを付けたままになってしまうからです。

これらの状態はどれもファイルには影響しません。ファイルはすでにマウントから消えていて、それがトゥームストーンの原因です。また、debrid アカウントから何かが削除されることもありません。

#### 実行されないとき {#when-it-refuses-to-run}

- zurg はrclone を管理していません（`rclone_enabled: false`）。自分が所有していないマウントについては確認できないため、「ファイルが見当たらない」という判断は意味を持ちません。
- rclone が動いていないか、マウントが読み取れない状態です。プローブはファイルを `stat` で確認するのではなく、実際に開いて読み取ります。`stat` はrclone のディレクトリキャッシュから応答されるため、読み取りが止まってから長い間成功し続けてしまうからです。
- Plex がスキャン中です。実行中のスキャンは、まだ何が欠けているかを判断している最中です。
- 上限を超えてしまう場合。ここが最も重要です。**空だけれど読み取れるマウントは、他のすべてのチェックを通過してしまい**、ライブラリ全体が削除されたように見えてしまいます。`plex_trash_sweep_max_items` を超えると、スイープ全体が中止され、何も削除されません。削除対象の項目数がそのライブラリの `plex_trash_sweep_max_percent` の割合を超える場合、またはすべての項目が削除対象になってしまう場合は、そのスイープではそのライブラリの項目をすべて残し、他のライブラリはスイープを続けます。どちらの場合もログにその旨が記録されます。

削除の前には必ずスナップショットを取ります。スナップショットに失敗した場合は、スイープを中止します。

> **オフにする方法:** `plex_trash_sweep_every_mins: 0` を設定してください（キーを削除するのは同じ意味ではありません。キーを削除すると、zurg は Plex が自分のゴミ箱を空にするかどうかで判断するようになります）。変更を反映するには zurg の再起動が必要です。これで止まるのは zurg による削除だけです。Plex に自分のゴミ箱を再び空にさせたい場合は、ダッシュボードの **Let Plex Empty Its Own Trash** スイッチを使うか、`plex_settings_ignore` に `autoEmptyTrash` を書いてください。

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

これは Linux パッケージでデータベースが置かれているパスです。macOS と Windows では、zurg は `~` や `%LOCALAPPDATA%` を展開しないため、パスをフルで書いてください。`plex_sqlite_binary` は、各システムで Plex がインストールされる場所をすでにデフォルトとして指定しています。

| Plex の環境 | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Windows のパスは、バックスラッシュがそのまま残るように YAML でシングルクォートで囲んでください。

> **関連する Plex の設定（zurg の外側）:** Plex の *Settings → Library → Empty trash automatically after every scan* を**オフ**にしてください。この設定は Plex ではデフォルトでオンになっており、zurg のマウントでは危険です。一時的に読み取れなくなっているマウントにスキャンが当たると、ライブラリがゴミ箱に入らず完全に削除されてしまい、マウントが戻ってもそのまま戻ってきません。zurg はデフォルトの `guard` ポリシーの下で自分でこの設定をオフにし、その旨をダッシュボードとログに表示します。ファイルをライブラリフォルダ間で移動していて、そのクリーンアップが必要な場合は、設定ページの **Let Plex Empty Its Own Trash** スイッチで Plex に再び任せることができます。ただしその場合のリスクはご自身の責任となります。

### その他の連携 {#other-integrations}

| オプション | 種類 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `jellyfin_server_url` | string | `""` | Jellyfin サーバーの URL です。zurg が変更を検出したときにライブラリ更新の通知を行えるようになります。例: `http://localhost:8096` |
| `jellyfin_token` | string | `""` | 認証に使う Jellyfin API トークンです。 |
| `emby_server_url` | string | `""` | Emby サーバーの URL です。zurg が変更を検出したときにライブラリ更新の通知を行えるようになります。例: `http://localhost:8096` |
| `emby_token` | string | `""` | 認証に使う Emby API トークンです。 |
| `dmm_api_key` | string | `""` | DMM の API キーです。スポンサーになると [gatekeeper](https://gatekeeper.debridmediamanager.com/) に表示されます。zurg はこれを使い、IMDb id が無い(または OpenSubtitles の不明マーカーしか無い)リリースの id を補います。根拠が確かな順に、[acquisition](../guides/acquisition.md) がそのリリースを取得したときのタイトル(TMDB と TVDB の id も保持されます)、リリース名中の `imdb-tt…` タグ(この 2 つはキーが無くても読み取られます)、リリースの完全一致ハッシュに対する DMM のマッピング、リクエストごとに 500 ハッシュ、そして DMM がリリース名を識別した結果(DMM のライブラリページが使うもの)、リクエストごとに 500 名です。Usenet のリリースは名前だけで識別されます。DMM が名前を特定できないリリースは id が空のままになり、Plex のマッチャーが後から補えます。zurg が自分で設定した id(手動でも取得時でもないもの)は、週に一度、起動時、そして 10 分ごとの配置パスで、リリースの完全一致ハッシュに対する DMM のマッピングと比べられます。DMM が別のタイトルを示し、かつ DMM の配置が回答を安全と示す場合には、DMM の回答を採用します。安全とは、DMM が回答のタイトルを名前付きで、それ自身として配置しており、かつ、古い id が同じタイトルとして配置される(エピソードの id ならその番組の id として)か、リリース名が回答として、古い id と同じ種類で配置され、古い id がそれ自身として配置され、両者が 1 年以上離れた同名のタイトルではない場合を指します。そうでない場合は id を保持するため、リリースがリメイク、リブート、同名の映画へ移されることはありません。番組の id からアークの id へ、あるいは映画から番組へ移されることもありません。DMM のマッピングは利用者の keep/trash の判定を重み付けしているため、最初に誤って推測された id も、DMM がより正しく把握したときに修正されます。acquisition が取得したリリースは、名前だけで DMM に問い合わせられます。取得時のタイトルとは異なるタイトルを DMM が示し、両者が両方とも映画ではなく、かつ同名のタイトルでもない場合、zurg は DMM が示す id をリリースに与え、そのタイトルとして配置します。スポンサーのキーがあれば、解析時に、他の zurg がリリースのハッシュについて既に共有しているメディア詳細を DMM に問い合わせ、パスとサイズが一致する各ファイルについては、ffprobe でダウンロードする代わりにそれを使います。スポンサーのキーがある場合に限り、zurg は Usenet のファイルやアーカイブの構成ファイルについても probe を共有・再利用します。送信するのは元のベース名、正確なデコード後のサイズ、ストリーム詳細、コンテンツキーです。再生 URL とカスタム名は含めません。キーは、torrent アーカイブの場合は torrent の info hash、Usenet の場合は最初の記事の Message-ID のハッシュです。Usenet のアーカイブでは最初のボリュームのキーを使います。DMM は各キーとサイズについて最初の結果を保持します。zurg は 1 リクエストあたり最大 100 件の probe をまとめて送り、1 分あたり最大 6 リクエストまでです。`rex_url` または `magic.placement` が設定されていると、zurg は全リリースの配置も DMM に依頼します。1 リクエストあたり 100 リリースです。映画か番組かの判定、映画または番組の IMDb id と TMDB id(番組の場合は TVDB id も)、各ビデオの TMDB のシーズンとエピソード、エピソードの TMDB id、そして DMM が把握していればその TVDB id(TVDB が無い場合は IMDb id)を取得します。rex はこれを使って Plex のエピソードを見つけます。Torrent Manager は各リリースの配置を表示し、「Place again」ボタンを備えます。配置されなかったものは「Unplaced」フィルターの下に一覧表示され、そこにある **Hold 5s: Place N Visible Again** は、表示中の全リリースを 1 回のパスでバックグラウンドで再確認します。そこと dashboard のバーには、パス実行中に配置済み、未配置、待機中のリリース数が表示されます。`rex_url` が設定されていると、zurg は各ファイルとともに配置情報を rex に送ります。これにより rex は、ファイル名から番号を読み取る代わりに、TMDB が示す位置にエピソードを整理できます。更新時には、追加されたリリースを、その id を待つのと同じ 1 分以内に配置してから整理します。配置リクエストは 10 秒、または大きなリリースの場合はファイル 1 件あたり 25 ミリ秒まで待機するため、数百のエピソードのうち一部が途中で打ち切られることはありません。起動時にはライブラリの残りが配置され、その後 10 分ごとに、変更されたもの(新しいリリース、別の id に一致したもの、またはアカウントで名前が変えられたもの、DMM に問い合わせていないファイルを含むもの、あなたがリネームしたファイルを含むもの)が配置されます。DMM が名前を特定できなかったリリースや、番号を付けられなかったビデオは、1 日後に再度問い合わせられます。ビデオがアーカイブ内にあるリリースは、アーカイブのメンバーによって配置されます。実行中のパーサーがアーカイブのセットを一覧化するまでは、ビデオが見当たらないリリースは問い合わせられず、現在の配置をそのまま保持します。Usenet では、古いパーサーが一覧化したもののビデオ名を特定できなかったものも含め、そのようなセットをバックグラウンドで一覧化します。どちらも設定されていない場合は、何も配置されず、Torrent Manager の配置列にその旨が表示されます。このキーが無い場合、または DMM がそれを拒否している間は、zurg が各リリースを名前から自分で配置します。タイトルは DMM のオープンなタイトル検索を通じて、タイトルごとに毎秒 1 回の検索で取得します。番組のシーズンとエピソードは、ファイル名(`S01E02`、`1x02`)から読み取ります。この方法では DMM より少ないタイトルしか見つからず、エピソード番号もファイル名のとおりに付けられ、TMDB のようには付けません。この違いはアニメや長寿番組で生じます。リリースの External ID として設定した IMDb id は、検索せずにそのままタイトルとして使われます。タイトルの末尾に年、エピソード、画質の情報が無い名前は検索されず、何も配置されなかった名前は再度検索されません。拒否されたキーは 1 日後に再試行されます。DMM がキーを受け入れると、DMM はそれらのリリースを再度配置します。通常の torrent スナップショットと、Plex のマッチャーが見つけたハッシュと IMDb id の組は、このキーの有無にかかわらず DMM に送られます。キーが設定されていれば、それも含まれます。このキーは [DMM の Wanted リスト](../guides/acquisition.md#dmm-wanted-list) も読み取り、そこにあるものを取得します。また、どこにもインデクサーが書かれていない場合、acquisition は DMM 独自の Usenet および torrent インデクサーを検索します。 |

映画のコレクションで、ビデオのファイル名に独立した年が含まれ、明示的なエピソードの目印が無い場合、rex の配置は、コレクションの最初の映画の ID を全ファイルに与えるのではなく、各ファイル自身の名前から各映画を識別します。既存のリリース単位の配置は、通常の配置パスで再確認されます。torrent を削除して再追加する必要はありません。スポンサーのキーが無い場合、各映画は通常の映画と同じ、タイトルと年の完全一致検索を使います。そのため、検索結果に無い映画は、別の映画の ID を借りず、識別されないままになります。

1 つの映画として配置された Blu-ray ディスクの完全なリップ(`BDMV/STREAM` フォルダーの `.m2ts` ストリーム)は、その映画として 1 回だけ rex に送られます。1 つのストリームがリリースのビデオの少なくとも半分を占めるとき、`__movies__` がそう整理するのと同じく、そのストリームが映画となり、他のストリームはその特典になります(`kind: extra`、`extra_type: other`)。そのため rex は、ストリームごとに行を作るのではなく、特典をクリップとして含む 1 本の映画を表示します。映画を多数の短いセグメントに分割しているディスク、映画のパック、2、3 パートに分かれた映画は、従来どおりに扱われます。

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. 再生とファイル構成 {#3-playback--file-structure}

ファイルのうち、メディアサーバーに見せるものと、コンテンツのストリーミング方法を制御します。

### ストリーミングモード {#streaming-mode}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `disable_stream_proxy` | bool | `false` | `true` にすると、**mount** の読み取りは zurg を経由してプロキシする代わりに、アカウント自身のダウンロード URL へリダイレクトされます。クライアントはプロバイダーへ直接接続できる必要があります。**TorBox の URL には API キー全体が含まれます。そのキーを渡してもよいクライアントに対してのみ有効にしてください。** Usenet など、ローカルで組み立てられたデータには無効です。 |
| `redirect_providers` | list | `[]` | 指定したプロバイダーだけに同じリダイレクトを適用します。各エントリはプロバイダーの種類（`torbox`、`realdebrid`、`alldebrid`、`premiumize`、`debridlink`、`offcloud`）またはアカウントの `name` です。それ以外は引き続きプロキシされます。Real-Debrid は、複数のアドレスから同時にリンクを開かれたアカウントにフラグを立てるため、共有マウントでは Real-Debrid をプロキシし、TorBox のリンクだけを渡すことができます。TorBox のリンクにはアカウントの API キーが含まれるため、リダイレクトを受け取ったクライアントはそのキーを持つことになります。TorBox のリンクは、キーを渡してもよいクライアントにだけ渡してください。種類を指定すると、その種類のすべてのアカウントが対象になります。`name` のないアカウントは種類名で呼ばれるため、`[realdebrid]` と書くとすべての Real-Debrid アカウントがリダイレクトされます。`disable_stream_proxy: true` は、すべてのプロバイダーを条件に関係なくリダイレクトします。ローカルで配信されているバックエンドは、どの場合もリダイレクトされません。`disable_stream_proxy` と同様に、これはマウントの読み取りだけを制御します。`.strm` は常にプロバイダー自身のリンクで応答するため、`.strm` ファイルで配信されているライブラリにはこの設定は効きません（[`disable_stream_proxy` が及ぶ範囲と及ばない範囲](#what-disable_stream_proxy-does-and-does-not-reach) を参照）。 |
| `serve_strm_files` | bool | `false` | `true` にすると、zurg は WebDAV マウント内の実際の動画ファイルの代わりに `.strm` ファイルを提供します。Jellyfin、Emby、Kodi は `.strm` ファイルを読んでストリーミング URL を取得します。Plex の映画・テレビライブラリは `.strm` ファイルを再生しないため、Plex ではこれをオフのままにし、代わりにライブラリを mount 上の動画ファイルに向けてください。おすすめは `__magic__/__movies__` と `__magic__/__shows__` で、[`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) が Plex に一致する名前でファイルを配置します。**重要:** 有効にすると、実際の動画ファイルは隠され、`.strm` エントリに置き換えられます。 |
| `save_strm_files` | bool | `false` | `true` にすると、zurg は zurg バイナリと同じ場所にある `strm/` ディレクトリへ `.strm` ファイルを書き出します。メディアサーバーへ手動で取り込むなど、ディスク上に永続的な STRM ファイルを残したい場合に便利です。ファイル内の URL には `base_url` を使います。プレイヤーが開けるファイルだけに作成されます。認識される動画と音声、そして `addl_playable_extensions` で指定されたものが対象です。そのため字幕、ポスター、NFO、PAR2 ボリュームは書き出しに含まれません。以前のビルドがそこに書き出したものは、次回リリースを走査した時に削除されます。`base_url` が変わったり、以前のビルドが書いたりして URL が一致しなくなった `.strm` は、次回起動時に書き換えられます。ダッシュボードで `base_url` を変更した場合は、その場で書き換えられます。すでに一致しているファイルには触れないため、スキャンのたびにメディアサーバーがフォルダ全体を読み直すことはありません。 |
| `strm_placed_names` | bool | `false` | `save_strm_files`、`magic.placement`、そしてスポンサーの `dmm_api_key` と一緒に使うと、[タイトル別に並べられた `__magic__` ファイル](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) のすべてのリリースについて、それを配置した名前で `.strm` を保存します。その横には `.nfo` も置かれます。例: `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` と `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm`（`magic.anime` を設定している場合は `__anime__` も）。Jellyfin または Emby の映画ライブラリは `strm/__magic__/__movies__`、番組ライブラリは `strm/__magic__/__shows__` に向けてください。`strm/` 全体に向けると、各リリースをその元の名前で保存したフォルダも対象になってしまいます。各 `.strm` には、リリース名のものと同じ URL が入ります。ツリーは並べ替えられたフォルダに従います。再配置されたタイトルは移動し、より良いリリースは名前を引き継ぎ、mount 経由で削除されたファイルやライブラリから外れたリリースの `.strm` は消え、空になったフォルダも削除されます。何にも配置されなかったものはリリース名のフォルダにだけ残ります。メディアサーバーがここに保存したファイル（アートワークや独自の `.nfo`）は変更されません。無効にした場合、または `magic.placement` や該当キーがなくなった場合、ツリーは次回起動時に削除されます。同じ映画やエピソードの 2 つのリリースは、`__magic__` と同様に、より良いリリースの 1 つの `.strm` になります。 |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**共有の debrid 再生には、マウント読み取りのプロキシ（デフォルト）を維持してください。** Real-Debrid は各ダウンローダーのパブリック IP を追跡しており、1 つのアカウントを複数の IP で使うと、ダウンロードが成功していても共有に関する警告が出ます。プレイヤーからのダウンロードだけでなく、サーバーによるプローブや変換を含め、そのアカウントの利用はすべて 1 つのパブリック IP にまとめてください。TorBox のダウンロード URL には `?token=` の中に API キー全体が含まれるため、リダイレクトすると、すべてのクライアントと共有ユーザーアカウントがアクセスできるようになります。削除も可能です。プレイヤーのログやブラウザの履歴にキーが残る場合もあります。信頼できないクライアントには TorBox のリンクを渡さないでください。

これらのリスクは、`disable_stream_proxy: true` によるマウントのリダイレクトと、`/strm/` のリダイレクトの両方に当てはまります。`disable_stream_proxy: false` のままにしても、`.strm` の再生がプロキシされることや、リモートでの共有が安全になることはありません。

#### `disable_stream_proxy` が効くもの・効かないもの {#what-disable_stream_proxy-does-and-does-not-reach}

ここではマウントを制御します。`/strm/` エンドポイントには、どのバックエンドでも効果が及びません。

| 読み取りの経路 | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| マウント、proxy オン（デフォルト） | zurg 経由でプロキシ | プロキシ |
| マウント、proxy オフ | アカウントの URL への `302` | プロキシ（リダイレクト先の URL が存在しないため） |
| `.strm` ファイル、どちらの設定でも | アカウントの URL への `307` | プロキシ |

`.strm` は、zurg がセッションを持っていないプレイヤーによって開かれます。そのため、エンドポイントが返せるのは、プレイヤーが自分で取得できる URL だけです。proxy をオンにしても、そのトラフィックが zurg を経由するようにはなりません。知っておくと役立つ結果として、`.strm` から来た読み取りには、帯域の集計、別アカウントへのストリーム途中での切り替え（フェイルオーバー）、壊れたリンクの検出がありません。マウントからの読み取りにはこれらすべてが適用されます。そのため、主に `.strm` で配信するライブラリでは、どちらの設定でも `disable_stream_proxy` の効果はほとんどありません。

`serve_strm_files` と `disable_stream_proxy` は互いに独立しています。古いバージョンのこのページの記述は誤りです。`.strm` は、ストリーミングの判断が行われる前にテキストとして配信されるため、両方を同時に有効にできます。ただし `serve_strm_files` をオンにすると、すべての再生が `/strm/` エンドポイントに届きます。これは上の表の行にあたり、そこでは `disable_stream_proxy` は何も変えません。

マウントされた `.strm` を読むとき、zurg はまず生成されたファイル名を確認します。たとえば `Interview.strm` は、同じフォルダーに `Interview 2.mkv` があっても `Interview.mkv` を開きます。メディアファイルの完全な名前や、短い接頭辞を使った古いリンクも、1 つのファイルを特定できれば引き続き動作します。2 つのファイルが同じリンク名を生成する場合は、リンクを開く前にどちらか一方に別の名前を付けてください。

### ファイルのフィルタリングと検出 {#file-filtering--detection}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | 内蔵の動画・音声形式に加えて、zurg が再生可能なメディアとして扱うファイル拡張子です。ドット、引用符、大文字小文字はダッシュボードで正規化されます。`m3u` や `cbz` などの拡張子を追加すると、そのファイルが表示され、選択できるようになります。 |
| `force_select_playable_files` | bool | `false` | true にすると、元は選択されていなくても、zurg がトレント内の再生可能なファイルをすべて自動で選択します。内蔵の動画拡張子と `addl_playable_extensions` の両方で動作します。未選択の動画ファイルにアクセスしたいトレントがあるときに便利です。 |
| `delete_torrent_if_extensions_found` | list | `[]` | トレント内のどれか 1 つでもこれらの拡張子を持つファイルがあると、トレント全体が RD から削除されます。`.rar` アーカイブ（RD で展開されたものを除く）や `.zipx` ファイルなど、不要なコンテンツを自動で削除するのに便利です。 |
| `stream_compressed_archives` | bool | `true` | 圧縮アーカイブに入ったファイルを、読み取りながらデコードして配信します。デコーダーはメモリ上で有限のウィンドウだけを保持します。`false` に設定すると、古いビルドと同じように圧縮アーカイブを拒否します。 |

内蔵の再生可能な形式は、`.avi`、`.flv`、`.m2ts`、`.m4v`、`.mkv`、`.mov`、`.mp4`、`.mpg`、`.mpeg`、`.ts`、`.webm`、`.wmv`、`.mp3`、`.flac`、`.m4a`、`.m4b` です。

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### メタデータと命名 {#metadata--naming}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `retain_folder_name_extension` | bool | `false` | **非推奨 — 今後削除されます。** true の場合、フォルダー名はアカウントの `Name` をそのまま使います（拡張子も含みます）。通常は `OriginalName` の末尾にある `.mp4` と `.mkv` を取り除きますが、それを行いません。これは `Name` に `OriginalName` が部分文字列として含まれている場合にのみ適用されます。それ以外の場合は、どのみち取り除きが行われます。`retain_rd_torrent_name` が先にチェックされ、こちらを完全に上書きします。 |
| `retain_rd_torrent_name` | bool | `false` | **非推奨 — 今後削除されます。** true の場合、フォルダー名はアカウントの `Name`（Real-Debrid の `filename`）になります。false の場合は `OriginalName`（`original_filename`）になり、これは torrent 自体が宣言した名前です。これは、ファイルを 1 つだけ選んだパックの場合に影響します。Real-Debrid は `filename` をそのファイル自身のベース名に縮めますが、`original_filename` はパック名のままです。つまり **`false` だとパック名になり、`true` だと個別ファイルの名前になります**。 |
| `ignore_renames` | bool | `false` | true の場合、zurg は torrent 内のリネーム用メタデータをすべて無視し、元のファイル名を使います。リネームされたファイルがメディアサーバーのマッチングで問題を起こしている場合は、これを有効にしてください。非推奨ではありません。 |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

両方の非推奨フラグは、アカウント側で書き換えられてしまう `Name` でライブラリを紐づけます。デフォルトは、torrent 自体が宣言した名前で紐づけます。こちらはアカウント側が手を加えない名前です。どちらかを設定すると、起動時に警告が出ます。Sonarr や Radarr の前段で動かしている場合（`sabnzbd:` または `qbittorrent:` ブロックがある場合）は、デフォルト値だけが正しい設定です。インポート後にアクセスキーが変わると、リリースを見失ってしまうからです。今回のリリースでは動作は変わりません。誰のフォルダー名も移動しません。完全な命名ルールは `docs/naming.txt` にまとめてあります。

### マウント書き込み {#mount-writes}

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `dav_allow_rename` | bool | `true` | false にすると、マウント経由の WebDAV MOVE は 403 で拒否されます。既定でオンです。書き込み可能なマウントの主な用途はtorrentやファイルのリネームで、何も壊さないからです。 |

**マウント経由の WebDAV DELETE は常に実行されます。これを切り替えるキーはありません。** ライブラリからファイルを削除し、残りがなくなると、そのリリースを保持しているすべての debrid アカウントからも削除します。書き込みツールをマウントに向ける前に、そのコストを理解しておいてください。rclone は上書きされるファイルを DELETE の後に PUT として書き出すため、ファイルをその場で書き換えるもの（`.nfo` ライターやトリックプレイの処理、\*arr のリネーム、うっかりの `touch`）は、コンテンツを置き換えるのではなく削除してしまいます。しかもマウントは rclone 自身の認証情報を使うので、認証では両者を区別できません。その流れが静かに完了してしまうのを防げるのは、PUT 側だけが拒否されることです。DELETE が zurg に届くこと自体を止めるのは `mount_read_only: true` です。

拒否された書き込みには **403** が返り、それを許可する設定キーがログに記録されます。そのため書き込みが動かなくなったクライアントは、`logs/zurg.log` にその理由が出ています。

知っておきたい副作用が一つあります。プログラムが FUSE マウント経由で書き込むと、rclone の VFS キャッシュは変更済みのコピーを保持し、拒否されたアップロードを間隔を空けて再試行します。そしてそのキャッシュエントリが破棄されるまで、マウントにはローカルで変更されたファイルが表示されます。その間、サーバー側のファイルは最後まで変わりません。`mount_read_only: true` なら、rclone が何もキャッシュする前にカーネルで書き込みを失敗させるので、この問題は完全に避けられます。

```yaml
dav_allow_rename: true
```

関連: `mount_read_only`。こちらは書き込みが zurg に届く前にカーネルで拒否させる設定です。

### ディレクトリ一覧のキャッシュ {#directory-listing-cache}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | true のときは、ディレクトリの一覧を毎回のリクエストで最初から描画し直します。オフのままにしておいてください。オンにしていると、`__all__` に対する `PROPFIND Depth:1` のたびにライブラリ全体が描画し直されます。計測値は、6,120 件のリリースで 59 ms、2,636 件の Usenet リリースで 121 ms、`__magic__/__all__` で 148 ms でした。さらに、メディアサーバーのスキャンは同じ一覧を何度も要求します。 |

```yaml
disable_listing_cache: false
```

キャッシュは、トップレベルの各ディレクトリについて、マウントの種類（`/dav`、`/infuse`、`/http`）ごとに最後の描画結果を保持し、ライブラリに変更が入るまでそれを返します。何を変更とみなすかは推測ではありません。rclone が同じ一覧について自前のキャッシュを忘れるきっかけとなるイベントがそのまま使われます。つまり、リリースの追加・削除・名前変更・再分類、ファイルの破損や復旧などです。rclone はこれらの一覧を **12 時間** 保持します。そのため、ここから返される一覧が、マウントがすでに提供している一覧より古くなることはありません。さらに念のため、60 秒の厳しい上限も設けています。

`__magic__/__all__` はミラーで、名前空間の中でキャッシュする価値があるのはこの一覧だけです。その上のルートにはミラーと数行しかないためです。この一覧は、保存済みのレイアウトも追跡します。そのため、\*arr からのインポートがあっても無効になるのはこの一覧だけで、他のディレクトリの描画結果はそのまま残ります。`__downloads__` と `Depth: 0` のリクエストは、一切キャッシュされません。

レスポンスには `X-Zurg-Listing: hit` または `miss` ヘッダーが付くので、実際に動いている環境でも計測できます:

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`、整理できるディレクトリ {#__magic__-a-directory-you-can-organise}

ほかのディレクトリはすべて保存済みのフィルターです。リリースが `movies` にあるのは、movies フィルターに一致しているからです。そのため、ライブラリの中に何かを「置く」場所はありません。例外は `__magic__` です。`__magic__/__all__` は `__all__` の完全なコピーで、その隣にあるルートはユーザーのものになります。ミラーから名前空間の好きな場所へ、何でも移動できます。移動すると `data/magic.journal` の行が書き換えられ、それが `data/magic.json` にまとめられます。バイトは動かず、torrent の名前も変わりません。行はリリースのコンテンツハッシュをキーにしているため、リリースを作り直す修復を行っても、置いた場所が失われることはありません。これにより、Radarr と Sonarr はコピーではなく名前の変更でインポートできるようになります。

完全な解説です。修復後も残るもの、そして各拒否が何を意味するかを含みます: [docs/magic.md](../guides/magic.md)

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `magic.enabled` | bool | `false` | `__magic__` を提供するかどうかを決めます。既定ではオフです。書き込み可能なツリーなので、間違ったルートフォルダを指定した \*arr がライブラリを整理し直してしまうおそれがあるためです。何も移動していない場合、`__magic__` の `__all__` はライブラリ本体の `__all__` とまったく同じに見えます。 |
| `magic.placement` | bool | `false` | スポンサーの `dmm_api_key` があると、Sonarr と Radarr が扱わなかったリリースをすべて、DMM が判定した種類に応じて `__movies__` と `__shows__` に振り分けます。これは独自の配置として扱われ、`__all__` からは外れます([magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) を参照)。既定ではオフなので、`__all__` を読むツールは引き続きリリースを見つけられます。オフに戻すと、次回の起動で zurg が振り分けたリリースをすべて元に戻し、`__all__` に再び一覧表示します。\*arr やクライアントが配置したものはそのまま残ります。再起動が必要です。 |
| `magic.anime` | bool | `false` | `magic.placement` と併用すると、DMM がアニメと判定した番組(TMDB で日本発・日本語のアニメーションとして登録されているもの)を `__shows__` ではなく `__anime__` に振り分けます。これによりメディアサーバーで独自のライブラリとして管理できます([magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) を参照)。アニメ映画を含む映画は `__movies__` に残ります。このオプションをオンまたはオフにすると、該当する番組が `__shows__` と `__anime__` の間で移動し、メディアサーバーのライブラリ間でも移動します。`magic.enabled` と `magic.placement` を両方オンにしていない状態で設定しても何もしません。その場合、zurg は起動時にその旨を表示します。再起動が必要です。 |
| `magic.allow_delete` | bool | `false` | true にすると、`__magic__` 配下の**ファイル**に対する DELETE が、マウント本体での DELETE と同様にコンテンツも削除します。既定でオフの場合、削除は非表示にするだけです。そのエントリは `__magic__` から消えますが、`__all__` とすべてのフィルターディレクトリには残ります。この設定がどうであっても、リリースフォルダーとディレクトリはコンテンツを削除しません。Sonarr はインポートのたびにジョブフォルダーを削除するためです。動画やアーカイブ内のエントリを削除した場合は、そのリリースのどの部分も `__magic__` 配下から使われなくなった時点で、リリース全体も削除されます。 |
| `magic.sidecar_max_mb` | int | `32` | クライアントが `__magic__` に `PUT` できる、動画や音声以外の単一ファイルの最大サイズです。これを超えると、書き込みは **413** で拒否されます。メディアファイルはサイズに関係なく受け付けられます。\*arr はコピーによってインポートするため、拒否するとファイルが失われてしまうからです(下記を参照)。 |
| `magic.sidecar_budget_mb` | int | `2048` | サイドカーツリー全体が大きくなれる最大サイズです。これを超えると、書き込みは **507 Insufficient Storage** で拒否されます。413 では分からないことも、このエラーは伝えます。つまり、何かを削除すると同じリクエストが成功するようになります。合計サイズは起動時にツリーを走査して計測されるため、すでに満杯のツリーに対して再起動しても許容量が戻ることはありません。また、拒否する前にも改めて計測されます。このツリーは、zurg 自身のマウントが書き込む `data/local` ディレクトリと同じものです。そのため、zurg の知らないところでそこからファイルが削除された場合、そのファイルを使用量に含め続けてはいけません。0 や負の値を指定すると既定値が使われます。上限を設けない指定方法はありません。 |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` はここでは適用されません。マウントの、gatekeeper を通さない削除経路も同様です。これらが対象にするのは、debrid アカウントが保持しているものをリネームしたり削除したりする経路です。`__magic__` 配下への書き込みはどの debrid アカウントにも届きません。`mount_read_only: true` は、それでもなお、すべてに優先されます。カーネルレベルで適用されます。

知っておくとよい点が2つあります。フィルターのディレクトリは、設計上そのままにしてあります。そのため、`__magic__` の中で移動したリリースも、元の名前のまま `recent` や `movies` に残ります。メディアサーバーは `__magic__` **か**フィルター、どちらか一方だけを指定してください。両方を指定しないようにしてください。また、マウント内に新しく書き込まれたもの（`.nfo`、字幕、ポスターなど）は zurg 自身の `data/local` に保存され、一覧にマージされます。そのため、リリースの横に置いたサイドカーファイルはそのまま動きます。

#### サイドカーファイルと 2 つの上限の役割 {#sidecar-files-and-what-the-two-caps-are-for}

埋め込みマウントは、最初の上流が`data/local`である union です。そのため、プログラムがマウント上に新しいファイルを作成すると、rclone はそれを`data/local`に書き込み、zurg には問い合わせません。このツリーには上限がありません。ただし[`union_writable: server`](#rclone-settings)を指定すると union の順序が入れ替わり、作成要求は`PUT`として zurg に届きます。その場合、`__magic__`の外への書き込みは拒否され、`__magic__`の内側では2つの上限に従います。ただしメディアは例外です。動画または音声ファイルが`sidecar_max_mb`より大きい場合は受け付けられ、`sidecar_budget_mb`には計上されません。小さい場合は、その予算に収まる必要があります。rclone は、コピーが完了したことをすでに \*arr に伝えています。そのため、拒否されたアップロードは書き込みキャッシュに残り、再起動すると消えてしまいます。すると \*arr はエピソードのリンクを外します。ライブラリが保持しているファイルのコピーで、`sidecar_max_mb`より大きいものは、数分以内に配置へ戻されます。例外は[いくつかあります](../guides/magic.md#copies-an-arr-made-instead-of-moving)。これはデフォルトの順序の場合と同じです。それ以外のコピーについては、[`zurg doctor`のディスクチェック](cli.md#zurg-doctor)が警告を出します。

デフォルトの順序では、2つの上限は、`/dav` を直接マウントする別の種類のクライアント向けです。その場合、union を前段に置かずにマウントします。これらのクライアントは zurg に `PUT` を送り、zurg はリクエストの body を `data/local/__magic__/<path>` に書き込みます。これは union が配信しているのと同じディレクトリです。そのため、2つのビューは別々のディレクトリではなく、同じ1つのディレクトリを表示することになります。上限がなければ、WebDAV 経由でアクセスできる汎用のファイルストアになってしまいます。`sidecar_max_mb` と `sidecar_budget_mb` は、メディア以外のものがそうなるのを防ぐためにあります。

2つのルールは `__magic__` が何であるかから導かれ、どちらもクライアントに表示されうる拒否です。

- **ミラーはライブラリ自身のものです。** `__magic__/__all__` とその直下のリリースフォルダは計算によって生成されるため、いずれかを対象とする `MOVE`、`MKCOL`、`DELETE` は **403** になります。そこに行を作ると、既に別の場所を持つリリースへの二つ目のアドレスになってしまうためです。さらに深い階層にあるリリース自身のフォルダへの書き込みは通常どおり可能です。\*arr がインポートしたファイルの隣に `.nfo` を置くのは、まさにこの場所です。
- **ライブラリが応答する対象には、何も上書きできません。** リリースフォルダ、その中のエントリ、そして移動によって何かが配置されたパスは、いずれもライブラリから生成されます。そのため、実ファイルを `PUT` または `MOVE` して、これらのいずれかに置こうとすると **403** になります。リリースフォルダ内で、そのリリースが持っていない名前を使う場合も同様です。フォルダの一覧はリリースのものなので、その中に置かれたファイルはどこにも表示されないことになります。
- **配置によって実ファイルが失われることはありません。** ライブラリが保持しているものを、サイドカーが占有しているパスへ移動しようとした場合は、`Overwrite: T` を指定していても上書きせず、拒否されます。実ファイルを含むディレクトリを反対方向に移動する場合も同じです。ライブラリが応答するパスへ名前を変更することはできません。そうすると、そのファイルが、リリースだけを一覧してほかには何も一覧しないフォルダの中に置かれてしまうためです。

`DELETE` でサイドカーを削除すると、実際にファイルが消えます。これは `__magic__` の中で、削除がトゥームストーンにならない唯一のケースです。トゥームストーンは、ライブラリが別の場所にまだ保持しているエントリを隠すだけです。一方サイドカーのデータは `data/local` にしかなく、ほかのどこにもありません。

#### `__magic__` ページ {#the-__magic__-page}

ダッシュボードには名前空間専用のページがあり、`/magic/` にあります。`__magic__` が設定されているか提供されている場合は、ダッシュボードのクイックリンクからたどれます。テーブルが見えるのはこのページで、後述する二つの状態にはここからしか到達できません。

このページでは、保存されている行数を表示します。配置(placement)、墓標(tombstone)、ディレクトリをそれぞれ別々に数えます。ジャーナルとスナップショットがディスク上で占めるサイズ、`sidecar_budget_mb` のうちサイドカーのツリーが使っている量、そして `data/local` 全体のサイズも表示されます。注視すべきは最後の数字です。移動ではなくコピーするクライアントは、そのバイトを `data/local` に書き込みます。`data/local` がギガバイト単位まで増えているなら、何かが逆方向にインポートしています。行はリリースごとにまとめられています。非常に大きなテーブルはページ上で切り詰められ、その旨と切り詰めた行数が表示されます。ただし上の数値は常にテーブル全体の数です。

保存行の一覧には先頭の1000行だけが表示されます。\*arr はインポートのたびに墓標を残すため、整理されたライブラリでは大半の行がその先にあります。保存行と宙に浮いた行(dangling)のページには検索ボックスがあり、リリース名、マウント上のパス、ハッシュのいずれかで一つのリリースを探せます。見つかったリリースについて保存されているすべての行を、それぞれのボタン付きで一覧表示します。`data/magic.json` はその代わりにはなりません。zurg は停止時にメモリの内容からこのファイルを書き出すため、zurg の実行中に手で削除した行は戻ってきてしまいます。

ボタンは三つあり、いずれも行が存在しなくなるという同じ一つの操作を経由します。

- **Reset**: 配置を戻します。ファイルやフォルダはライブラリが配置する場所に戻ります。
- **Unhide**: 墓標を解除し、そのエントリを `__magic__` に再び表示します。非表示にするために何かを破壊したわけではありません。`__all__` にあるのに `__magic__/__all__` に現れないリリースには、リリースの墓標があります。行はリリースのハッシュをキーにしているため、アカウントから一度外れて戻ってきたリリースは墓標を保持します。これを消すには、まず zurg で削除します(管理ページ、`DELETE`、`magic.allow_delete`)。その上で検索し、該当する行を Unhide します。
- **Delete**: **宙に浮いた**行を削除します。宙に浮いた行とは、そのリリース、またはリリース内のファイルがライブラリに存在しなくなった行のことです。このような行は何も解決しないため、マウント経由で一覧表示・移動・削除することができません。それでも残しておくのは、リリースを復元する修復を行えば、置いた場所も元どおりに戻るからです。このページができるまでは、これを掃除する方法がありませんでした。**Clear all dangling rows** で、そうした行をまとめて一度に掃除できます。

サイドカーも一覧に表示されます。もはや何にも紐づいていないサイドカーは、他とは別に一覧表示され、その数も数えられます。これはサイドカーにおける宙に浮いた行に相当します。すでにライブラリから外れたリリースの横に、あるいは配置が忘れられたフォルダの中に書き込まれた `.nfo` やポスターがこれにあたります。これらも引き続き配信されます。実体のあるファイルは、`__magic__` のパスが最後に解決される先であり、その名前を上位の何かがもう主張していないからです。失われたのは、それが置かれた理由だけです。zurg がこれを自動で掃除することはありません。削除されたリリースの横に残されたファイルは、今もあなたのものだからです。そして、そのリリースを戻す修復を行えば、フォルダは改めて紐づけられます。zurg 経由ではなくマウント越しにご自身で作ったサイドカー用ディレクトリも同様にここに表示されます。zurg を経由せずに作られたものでも行は残らないためです。

このページからサイドカーを削除すると、ファイルは実際に削除されます。これはマウント経由の `DELETE` と同じ動作です。どのボタンを押しても、関係するパスについてマウントがキャッシュしている内容は更新されます。マウントは、ポーリングを無効にした状態でディレクトリの一覧を十二時間保持しているためです。

SABnzbd エンドポイントが有効になっている場合、このページには受け取ったジョブも一覧表示されます。表示されるのは、クライアントが各ジョブを識別する ID、カテゴリ、そのリリースがライブラリにすでに届いたかどうか、そして届いた後にインポート元となるフォルダです。Sonarr と Radarr は自分のジョブを自分で削除します。Failed または Stuck のジョブで、どちらも削除しないものは、このページからクリアできます。zurg がそれらのダウンロードクライアントではなくなった場合がこれにあたります。詳しくは [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side) を参照してください。

`magic:` ブロックと `sabnzbd:` ブロックは、どちらも [設定ページ](#sabnzbd-the-download-client-sonarr-and-radarr-see) で全体を編集できます。どちらにも **Restart Required** と表示されており、その意味は文字どおりです。`__magic__` を配信するルートと SABnzbd エンドポイントは起動時に一度だけ、これらの値から登録されます。どちらかを有効にすると `config.yml` に書き込まれますが、それに応答している現在の実行には何の変化もありません。`__magic__` のページもそのことを表示し、空の名前空間を描画するのではなく、その旨を伝えます。

### `sabnzbd`（Sonarr と Radarr が見るダウンロードクライアント） {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg は Sonarr と Radarr に対して SABnzbd のふりをして応答できます。\*arr が NZB を渡すと、zurg はそれを Usenet バックエンド用の `nzbs/` に書き込みます。リリースがライブラリに入ると、ジョブは **Completed** と報告し、インポート元として `__magic__/__all__` 配下のジョブフォルダーを示します。インポートのためにダウンロードは行われません。\*arr がマウント内のファイル名を変更するだけで、これは `__magic__` テーブルの 1 行です。

役に立つためには 2 つが必要です。NZB を読むための `nzb` または `torbox_nzb` プロバイダーと、インポート元となる `magic.enabled` です。この機能は、要求されるまで無効になっています。\*arr 側で設定する内容も含めた完全なセットアップ手順は [docs/sabnzbd.md](../guides/sonarr-radarr.md) にあります。

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | `/api` と `/sabnzbd/api` にエンドポイントを登録します。オフの間は、どちらのルートも存在しません。 |
| `sabnzbd.api_key` | string | 自動生成 | エンドポイントを守る唯一の仕組みです。個人情報を含まない `version` と `auth` の呼び出しだけは、キーなしで応答します。Sonarr と Radarr は basic 認証を送らないため、これらのルートは basic 認証の外側に置かれ、代わりにこのキーが認証を担います。ブロックを有効にしたままこの値を空にすると、zurg が生成し、再起動後も残るように `data/sabnzbd-apikey` に保存します。キーはログに出力されません。このファイルから読み取ってください。 |
| `sabnzbd.cors_origins` | list | なし | エンドポイントの応答を読むことを許可するブラウザー拡張機能を、完全一致のオリジンで指定します。形式は `chrome-extension://<id>` または `moz-extension://<uuid>` です。NZB Unity 向けで、同拡張機能自身のオリジンからエンドポイントを呼び出します。Web サイト、`*`、ワイルドカードは無視され、起動時に警告が出ます。どの呼び出しで API キーが必要かは変わりません。[sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity) を参照してください。 |
| `sabnzbd.categories` | list | `[tv, movies]` | クライアントに報告するカテゴリーです。すべて同じディレクトリに解決されるため、このリストはクライアントがカテゴリーを見つけられないという警告を出さないためだけにあります。\*arr で設定したものを追加してください。`*` は常に報告されます。 |
| `sabnzbd.history_limit` | int | `60` | Sonarr と Radarr が読み取る履歴エントリーの数です。zurg は、これを超える完了済みジョブをキューに保持し、スロットが空くまで待ちます。スロットが空くのは、クライアントが履歴エントリーを 1 つ消去したとき、またはジョブが待機している間に履歴エントリーが 10 分間消去されないままになったときです。クライアントの `DownloadClientHistoryLimit` を上げている場合は、その値に合わせてください。`0` にすると、既定値の 60 になります。 |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | クライアントに報告する完了ディレクトリーです。zurg 自身のパスではなく、**\*arr から見えるパス**でなければなりません。\*arr がライブラリを別の場所にマウントしたコンテナーで動いている場合は、この違いが生じます。また、ルートフォルダーと同じボリューム上にある必要があります。そうでないと、インポートのたびにコピーが発生します。[sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders) を参照してください。 |
| `sabnzbd.import_dropped_nzbs` | bool | `acquisition.sources` 配下の各 \*arr で有効 | 自分で `nzbs/` にコピーした NZB を、番組であれば Sonarr、映画であれば Radarr に渡し、手動インポートを使わずに取り込ませます。未設定の場合、Sonarr ソース（有効化されているか、URL と API キーを設定して無効化されているもの）が設定されていれば Sonarr 向けに有効になり、Radarr も同様です。`true` にするとどちらも有効になり、`false` にするとどちらも無効になります。この機能が初めて有効になった時点で `nzbs/` に既にある NZB は対象外で、zurg があなたが置いた NZB を削除することもありません。[sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand) を参照してください。 |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

API キーが認証のすべてです。そのため、このエンドポイントは zurg のポートの他の部分と同じように扱ってください。信頼できるネットワーク上に置くか、それを守る仕組みの背後に置いてください。basic 認証はこのエンドポイントには使えません。クライアントはそれを送信せず、401 はユーザーには「認証の失敗」ではなく「接続できません」として表示されるためです。

### `qbittorrent`（Sonarr と Radarr が見る torrent ダウンロードクライアント） {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg は Sonarr や Radarr に対して qBittorrent のふりをして応答できます。両者がマグネットリンクまたは `.torrent` を渡すと、zurg はその info hash を debrid アカウントに追加します。リリースがライブラリに入ると、トレントは **finished** と表示され、インポート元として `__magic__/__all__` 配下にフォルダができます。インポートのためにダウンロードは一切行われません。\*arr がマウント内のファイル名を変更すると、その変更は `__magic__` テーブルの1行として記録されます。

役立つようにするには2つの要素が必要です。1つは、トレントを追加できるアカウントがマグネットリンクを読み取ること。もう1つは、`magic.enabled` によって \*arr がインポート元を見つけられるようにすることです。この機能は要求されるまで無効になっています。\*arr 側に設定すべき内容を含む完全なセットアップ手順は [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md) を参照してください。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | `/api/v2` と `/qbittorrent/api/v2` にエンドポイントを登録します。無効の間は、どちらのルートも存在しません。 |
| `qbittorrent.api_key` | string | 自動生成 | エンドポイントへのゲートです。ダッシュボードの `username` と `password` が設定されている場合はそれに加わります。クライアントは **API Key** 欄が設定されていればそれをベアラートークンとして送信し、未設定の場合は `auth/login` のパスワードとして受け付けます。ブロックを有効にした状態で空のままにすると、zurg が自動生成し、再起動後も残るよう `data/qbittorrent-apikey` に保存します。キーはログに出力されません。そのファイルから読み取ってください。 |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | クライアントに報告されるカテゴリです。\*arr に最初から含まれている2つです。どのカテゴリも同じディレクトリに解決されるため、このオプションは、クライアントが見つけられないカテゴリについて警告するのを防ぐためだけに存在します。 |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | クライアントに報告される保存パスで、クライアントがインポートする全フォルダの親になります。これは **\*arr** から見えるパスでなければなりません。\*arr がライブラリを別の場所にマウントしたコンテナ内で動いている場合、それは zurg 自身のパスとは異なります。ルートフォルダと同じボリューム内にある必要があります。そうでないと、すべてのインポートがコピーになります。[sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders) を参照してください。両方のエンドポイントを動かす場合は、`sabnzbd.complete_dir` も同じ値に設定してください。 |
| `qbittorrent.cached_only` | bool | `true` | 既にコンテンツを保持しているアカウントにのみ grab を受け付け、それ以外の場合は追加の時点で拒否します。これは Sonarr と Radarr が反応する唯一の拒否です。`false` にすると、キャッシュされていない grab もダウンロードされます。このオプションを未設定のまま `download_timeout_mins` が記述されている場合は、従来のルールに従います。`0` はキャッシュのみ、それ以外の値はダウンロードです。[タイムアウトとキャッシュのみモード](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode) を参照してください。 |
| `qbittorrent.download_timeout_mins` | int | `15` | `cached_only: false` の場合のみ有効です。動きがない（ステージの変化も進捗の上昇もない）まま grab が続ける時間の上限です。その時間を超えると、そのアカウントは諦められ、次にトレントを受け付けるアカウントが試されます。負の数の場合は決して諦めません。 |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

15分という値は、任意に選んだものではなく、計測に基づいています。AllDebrid は、正常なジョブでも1バイトも進む前に、自身のキューに入れてすべてのカウンターをゼロのまま保持します。2回試したところ、それぞれ580秒と622秒そのまま待機しました。計測記録は [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md) にあります。

grab をどのアカウントに送るかは [`add_torrents`](#accounts) と `providers:` リストの順序によって決まります。タイムアウトしたか、アカウントが諦めた grab は、次を試す前にそのアカウントから削除されます。削除の対象になるのは、その grab のために zurg 自身が追加したインスタンスのうち、完了しなかったものだけです。このエンドポイントが応答するそれ以外の操作が、debrid アカウントから何かを削除することはありません。

エンドポイントは、すべての呼び出しを自分で検証します。API キーで開くほか、ダッシュボードの `username` と `password` が設定されている場合はそれらでも、いずれかでログインして開始したセッションでも開きます。このエンドポイントは、zurg のポート上の他の部分と同じように扱ってください。信頼できるネットワーク上に置くか、それを守るものの背後に置いてください。zurg 自身の basic 認証プロンプトは前面にありません。クライアントは 401 を、再試行しない致命的な認証失敗として扱うためです。

### `arr`、Seerr がリクエストを送る Radarr と Sonarr {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg は最小構成の Radarr と Sonarr として Seerr に応答できます。エンドポイントは `/arr/radarr`、`/arr/radarr-4k`、`/arr/sonarr`、`/arr/sonarr-4k` です。Seerr が送ったリクエストは、サーバーまたはリクエストのクオリティプロファイルを使って取得キューに入ります。`type: seerr` のソースと並行して使うことも、その代わりに使うこともできます。設定方法は [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr) にあります。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `arr.enabled` | bool | `false` | `/arr/*` を登録します。オフの間はルートが存在しません。 |
| `arr.api_key` | string | 自動生成 | エンドポイントへのアクセスを制限する唯一の手段です。`sabnzbd` や `qbittorrent` と同じ仕組みです。空のままにすると、zurg が生成して `data/arr-apikey` に保存します。キー自体はログに記録されません。 |
| `arr.on_delete` | string | `unwatch` | Seerr でメディアを削除したときの動作です。`unwatch` を指定すると、zurg はそのタイトルの取得を停止しますが、それまでに配置されたものはそのまま残します。現時点では他の値は受け付けません。 |
| `arr.import_from_seerr` | object | なし | `url` と `api_key` を指定した Seerr の、未処理で承認済みのリクエストを、初回起動時に一度だけキューに追加します。`dmm_api_key` を指定していない場合は、この設定が有効な間、この Seerr でシリーズの TMDB ID とエピソードを検索します。 |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### `stremio` アドオン {#the-stremio-addon}

zurgは、自分のNewznab indexerを検索してUsenetバックエンド経由で再生するStremioアドオンにできます。NZBアカウント(`nzb`または[`torbox_nzb`](../providers/torbox-nzb.md))と、少なくとも1つのindexerが必要です。`torbox_nzb`を使う場合、TorBoxにすでにあるリリースは、ほかにNZBの投稿が待機していなければ、アドオンの待ち時間の中で再生が始まります。キャッシュされていないリリースは、先にTorBoxでの処理が終わる必要があり、それにはたいてい再生側の待ち時間より長くかかります。`cached_only: true`にすると、そのようなリリースは再生を拒否されます。デフォルトではオフになっており、有効にするまで動作しません。セットアップと再生時の動作は[stremio.md](../guides/stremio.md)にあります。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `stremio.enabled` | bool | `false` | アドオンのルートを`/stremio/`の下に登録します。オフの間は404を返します。 |
| `stremio.token` | string | 自動生成 | アドオンのすべてのルートを保護するパスセグメントです。認可はこれだけで行われます。空のままにすると、zurgが生成して`data/stremio-token`に保存します。 |
| `stremio.indexers` | list | `[]` | 検索するNewznabエンドポイントです。各項目は`name`、`url`、`api_key`、任意で`api_path`を指定します。`type: torznab`の項目はスキップされます。このアドオンはUsenetでの再生しか行わないためです。 |
| `stremio.max_results` | int | `10` | ランキング後に、解像度ごとに残すリリースの数です。上限は解像度ごとに適用されます。各階層では、最大のリリースから最小のリリースまでの幅を持たせて残します。`0`を指定するとデフォルト値になります。 |
| `stremio.search_limit` | int | `100` | 1回の検索でindexerごとに要求するリリースの数です。ほかのすべての上限は、ここで要求された中から選ぶため、この値が応答全体の上限になります。`0`を指定するとデフォルト値になります。 |
| `stremio.max_size_gb` | int | `0` | ランキングの前に、このサイズより大きいリリースを除外します。リマックス版を扱えないプレーヤー向けの設定です。`0`(デフォルト)の場合は何も除外しません。サイズが記載されていないリリースは残します。 |
| `stremio.cache_hours` | int | `24` | 5件以上の結果がある完全な応答を、`data/stremio-cache`から提供する期間です。その期間が過ぎると、indexerに再度問い合わせます。結果が少ない応答は、より短い期間で保持します。結果が0件の応答は保持しません。`0`を指定するとデフォルト値になります。 |

### `mcp`、AI エージェント向けのエンドポイント {#mcp-the-endpoint-for-ai-agents}

zurg は Model Context Protocol 経由で AI エージェントに応答できます(`/mcp`)。ライブラリを読んだり、リリースが再生できない理由を調べたり、修復したりできます。初期状態では無効で、要求があるまで動きません。また `username` と `password` で保護されています。この設定ブロックは起動時に読み込まれます。クライアントの接続方法、ツールセット、確認が必要な操作については [mcp.md](mcp.md) を参照してください。

| オプション | 型 | デフォルト | 説明 |
|------------|----|------------|------|
| `mcp.enabled` | bool | `false` | `/mcp` を提供します。オフの間は 404 を返します。 |
| `mcp.toolsets` | list | `[library, releases, repair]` | 提供する[ツールのグループ](mcp.md#toolsets)です。`all` はすべてのグループを取り込み、`-` で始まる名前は除外します(例: `[all, -config, -system]`)。不明な名前は無視され、起動時に警告が出ます。 |
| `mcp.read_only` | bool | `false` | `toolsets` の設定に関係なく、何かを変更するすべてのツールを提供しません。 |
| `mcp.allow_unauthenticated` | bool | `false` | `username` が設定されていなくても `/mcp` を提供します。これがない場合、zurg は `/mcp` の提供を拒否します。これらのツールはリリースを削除するため、ポートに到達できる人なら誰でも呼び出せてしまうからです。 |
| `mcp.allow_lifecycle` | bool | `false` | zurg を停止するツール、そのサービスを制御するツール、マウントを再起動するツールを提供します。 |
| `mcp.page_limit` | int | `50` | 呼び出し元が件数を指定しなかった場合に、一覧が返す項目数です。上限は 500 です。 |
| `mcp.max_result_kb` | int | `256` | 1 回の結果の最大サイズです。これを超えるページは切り詰められ、その旨が示されます。 |
| `mcp.session_timeout_mins` | int | `30` | この時間アイドル状態が続いたセッションを閉じます。負の数を指定すると、zurg が停止するまで保持します。 |

```yaml
mcp:
  enabled: true
```

### メディア解析 {#media-analysis}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `auto_analyze_new_torrents` | bool | `false` | `true` にすると、zurg は追加された新しい torrent すべてに対して ffprobe を自動的に実行し、メディアのメタデータ(解像度、コーデック、再生時間、音声・字幕トラック)を取得します。このメタデータは `zurg_4k`、`zurg_aud_eng`、再生時間の区分などのタグベースのディレクトリフィルターを動かします。タグベースのフィルターを使わない場合や、新規追加時の CPU 使用率を抑えたい場合は無効にしてください。`rex_url` が設定されている間は常に有効です。 |
| `ffprobe_binary` | string | `"ffprobe"` | ffprobe 実行ファイルのパス。ffprobe がシステムの PATH 上にない場合にのみ必要です。メディア解析に使われます。 |
| `analysis_workers` | int | `1` | 解析の一括実行で、同時に何本のリリースを probe するかを指定します。対象はダッシュボードの Analyze & Tag Library と、`rex_url` が設定されている場合に未 probe のものを処理するパスです。各ワーカーはリリースの probe を メモリ上に保持し、Usenet の場合はニュースサーバーの読み取りも行います。ワーカーを増やすと大きなライブラリを早く処理できますが、メモリと接続数の使用量も増えます。ゼロ以下の値はデフォルトとして扱われます。`dmm_api_key` が設定されている場合、この値に関係なく、解析パスは保存済みの probe を DMM に問い合わせ、その際は 3 秒に 1 リリースより速くは行いません。 |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. ヘルスチェックと修復（自動化） {#4-health--repairs-automation}

「設定しておけば放っておける」セクションです。zurg がライブラリを健全に保つため、壊れた torrent を自動で検出して修復する仕組みを制御します。

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | 自動 torrent 修復を有効にします。未設定の場合は有効になります。torrent が利用できなくなると (例: RD のキャッシュから削除された場合)、zurg は代わりの torrent を探して追加しようとします。AllDebrid では、ピアなし やトラッカーのエラーなど、再試行で直る可能性のある理由で失敗した magnet も、失敗のまま放置せず再開します。**重要:** 競合を避けるため、修復を有効にする zurg インスタンスは 1 つだけにしてください。この設定と `delete_error_torrents` の両方がオフの場合、zurg は失敗した torrent をアカウント上にそのまま残し、ログに記録するだけです。 |
| `repair_every_mins` | int | `60` | zurg が修復が必要な壊れた torrent をスキャンする頻度 (分単位) です。値を小さくすると問題をより早く検出できますが、API の使用量が増えます。 |
| `repair_timeout_mins` | int | `30` | 修復処理の完了を待つ最大時間 (分単位) です。修復がこの時間を超えると、その torrent は壊れたものとしてマークされ、次の修復サイクルまでスキップされます。 |
| `stalled_download_mins` | int | `10` | ダウンロード中の torrent が停止状態とみなされるまでの最短時間 (分単位) です。実際のしきい値は `max(GB_downloaded, stalled_download_mins)` で、大きなダウンロードには自動的に長い猶予が与えられます。速度が遅い torrent やシードの少ない torrent (例: 公開トラッカーのもの) で完了までに時間が必要な場合は、この値を増やしてください。 |
| `restrict_repair_to_cached` | bool | `false` | `true` にすると、zurg は修復に Real-Debrid ですでにキャッシュされている torrent のみを使用します。ダウンロードを待つ必要がないため修復は速くなりますが、キャッシュ済みの代替がない場合は失敗することがあります。`false` の場合、zurg はダウンロードに時間がかかるキャッシュ外の torrent も追加できます。 |
| `only_full_torrent_repair` | bool | `false` | `true` にすると、修復は元のファイル選択のまま torrent 全体を再投入するか、諦めるかのどちらかになります。この最初の手順が失敗すると、本来なら続くはずのアーカイブ単位や個別ファイル単位の戦略を飛ばして、直ちに壊れたものとしてマークされます。 |
| `check_for_changes_every_secs` | int | `15` | zurg がライブラリの変化 (新しい torrent、削除された torrent、ステータスの変化) を検出するために Real-Debrid を問い合わせる頻度 (秒単位) です。値を小さくするとメディアサーバーへの反映が速くなりますが、API の呼び出しが増えます。 |
| `library_resync_every_mins` | int | `10` | 変化チェックの基準を、軽量な確認ではなく全件の一覧から作り直す頻度です。確認だけでは取りこぼすズレを補うためのセーフティネットです。zurg がポーリングする頻度ではありません。Real-Debrid は独自の方法で動作するため、この設定は無視されます。 |
| `library_detail` | string | `resident` | `resident` はファイルの詳細情報をメモリ上に保持します。`lazy` は使われていない詳細情報を解放します。`auto` は、メモリ不足が長く続いている場合にのみ使われていない詳細情報を解放します。このポリシーはインスタンス全体に適用され、すべてのプロバイダーで共通です。反映には再起動が必要です。[ライブラリの詳細](#library-detail) を参照してください。 |
| `library_detail_idle_secs` | int | `300` | `lazy` または `auto` が、詳細情報の読み取りがない状態でテーブルを解放してよくなるまでの最短時間です。解放処理は 30 秒ごとに実行されます。`resident` では無視されます。値が 0 や不正な場合は 300 が使われます。反映には再起動が必要です。 |
| `downloads_every_mins` | int | `720` | zurg が RD のダウンロード (ロック解除済みリンクやファイルロッカーのリンク) を再取得してマウントする頻度 (分単位) です。これらは RD からの torrent 以外のダウンロードです。 |
| `delete_error_torrents` | bool | `false` | `true` にすると、エラー状態の torrent (例: ダウンロードできない無効な torrent) を RD から自動的に削除します。RD のライブラリを整理された状態に保てますが、削除された torrent は完全に失われます。AllDebrid では、再試行で直る可能性のある失敗した magnet は、修復がオフでも削除される代わりに再開されます。再開しても改善しない場合にのみ削除されます。Real-Debrid のエラー状態の torrent で、選択されたすべてのファイルにリンクが残っている場合は保持され、そのリンクが再生された時点でライブラリに追加されます。リンクが再生できない場合にのみ削除されます。 |
| `on_library_update` | string | `""` | zurg がライブラリの変化を検出するたびに実行されるシェルコマンドです。変更されたディレクトリのパスが引数として渡されます。特定のフォルダーに対して Plex や Jellyfin のライブラリスキャンを行い、反映を速めるためによく使われます。`/bin/sh` で実行されます (パスは `"$@"`)。Windows では PowerShell で実行されます (パスは `$args`。詳しくは [Windows](../setup/windows.md#running-a-script-when-the-library-changes) を参照してください)。 |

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

### アカウントをまたいだ修復 {#repairing-across-accounts}

ほかの修復方法は、リリースを取得元のアカウントに再度追加します。そのアカウントがまだコンテンツを用意できるうちは、それが正しいやり方です。ただし、1つのケースだけは違います。

各サービスはそれぞれ独立したキャッシュを持っています。Real-Debrid が削除したリリース、あるいはファイル名だけで受け付けてくれないリリースでも、同じ info hash で AllDebrid にキャッシュされて残っていることがあります。リリース自体に問題はありません。問題があるのはアカウントの方です。

そこで、リリースを持つすべてのアカウントが修復を諦めた場合、zurg は、そのリリースを持っていない設定済みのアカウントに、`providers` ブロックに書かれた順番で声をかけます。最初にそのリリースを持っているアカウントがそれを受け取り、zurg はそのアカウントの一覧にリリースを表示します。その後、リリースは複数アカウントのリリースと同じ扱いになります。独自のファイル ID と独自のリンクを持ち、2つのアカウント間で読み込みのフェイルオーバーが行われます。コピーを修復できる状態になれば、そのエントリーの判定は自動的に消えます。

この機能に設定項目はありません。2つ目のアカウントを追加すること自体が決定になります。zurg はすでにそのアカウントを一覧に出し、そこから配信し、読み込みをフェイルオーバーさせています。最初のアカウントがなしでは用意できないリリースについて問い合わせるのも、同じ仕組みの一部です。これは、ほかのすべての修復と同じく `enable_repair` に従います。

リリースの修復ボタンもこの処理を行い、順序も正しく守られます。まず、リリースを持っているアカウントを、これまでどおり再試行します。その試行が失敗した場合にだけ、リリースを他のアカウントに回します。これは、修復の自動巡回がまったく無効になっていても動く唯一の経路です。

この仕組みが無限に追加を繰り返す「追加ループ」にならないように、設定のスイッチではなく、提案の形そのものでそれを防いでいます。

- **アカウントには、すでに持っているコンテンツしか渡しません。** 提案は一度追加してから、15秒以内にそのアカウントが完了させなければ取り消して削除されます。リリースをスウォームから取りに行かなければならないアカウントは、見つけたときの状態のまま残され、転送の許容量も使いません。これは修復であって、再ダウンロードではないからです。`restrict_repair_to_cached` はこれを制御しませんし、ここでは一切読み込まれません。このキーはアカウントが自分のコピーを修復する場合の設定です。この経路は、そのキーの値に関係なく、常にキャッシュ済みのものだけを対象にします。
- **どのアカウントも配信できないリリースだけが対象です。** 動いているリリースがコピーされることはありませんし、修復がまだ諦めていないリリースも対象になりません。
- **拒否したアカウントへの問い合わせは、だんだん減っていきます。** 一度断られたあとの待ち時間は1日から始まり、断られるたびに倍になっていって、最長でおよそ2週間になります。今週キャッシュ切れになっただけのリリースは、数日以内に再び見つかります。完全になくなったリリースは、2週間ごとの問い合わせに落ち着きます。この減衰がなければ、常時有効にすると、すべてのアカウントで死んだリリースすべてに毎日追加が発生し、いつまでも続いてしまいます。
- **1回の巡回で扱うのは最大10件までです。** そのため、2つ目のアカウントを追加した後の最初の巡回では、一度に大量に処理するのではなく、数時間かけて未処理分を少しずつ片付けます。

すでにそのリリースのコピーを持っているアカウントには、どれほど壊れたコピーであっても、2つ目のインスタンスは決して提案しません。そのアカウントは修復の既存の方法が担当しますし、Real-Debrid では重複の追加はまったくダウンロードされないからです。bittorrent の info hash 形式ではないキーを持つリリースは、Usenet バックエンドが自分のリリースを識別するために使うもので、どこにも提案されません。

これは、zurg が期限切れのコンテンツを持つアカウントに、頼まれてもいないのに追加する唯一の場所です。修復が一定間隔でそのようなアカウントにリリースを再追加することはありません。サービス側が意図的に削除したコンテンツを再取得することは、それらのサービスが乱用と呼ぶパターンだからです。ただし、キャッシュ済みの提案は別物です。何も取得されず、転送の許容量も使われず、主張されているコンテンツは、誰かがすでにサービスのキャッシュに入れたものです。

### ライブラリの詳細 {#library-detail}

**`library_detail: resident` は引き続きデフォルトです。** モードとアイドル時間は、ダッシュボードの設定ページか `config.yml` で選べます。どちらの設定も zurg を再起動すると反映されます。保存しただけでは、動作中のライブラリが一部だけ切り替わることはありません。このポリシーは、インスタンス内のすべてのプロバイダーに適用されます。

| モード | 動作 | トレードオフ |
|---|---|---|
| `resident` | すべてのリリースのファイル詳細をメモリに保持します。 | アクセスが安定していて、詳細の再読み込みも発生しません。ただし、保持するメモリ量が最も多くなります。 |
| `lazy` | `library_detail_idle_secs` の間使われなかったリリースの詳細を解放します。 | メモリに余裕があっても、アイドル時のメモリ使用量を減らせます。ただし、使われていない詳細にアクセスすると再読み込みが必要になります。 |
| `auto` | メモリに余裕があるあいだは詳細を保持し、継続的な負荷がかかると、アイドル状態が最も長いテーブルから解放します。 | 実行時の状況に応じて動きます。一方で、負荷の監視が加わり、再読み込みの待ち時間は予測しにくくなります。 |

名前、サイズ、リネーム、表示状態は、どのモードでもリスト表示に引き続き使えます。ファイルを開いたり修復したりすると、解放された詳細はその場で再構築されます。`auto` は負荷が下がってもライブラリを先回りして再読み込みすることはありません。詳細は使われるにつれて戻り、負荷とアイドル時間の条件がそろうまで常駐したままになります。

#### 自動の負荷検出 {#automatic-pressure-detection}

`auto` は30秒ごとにサンプリングします。測定された予算の **90%** 以上の値が、30秒以上の間隔を空けて2回続けて読み取られると、退避を開始します。退避は1回のスイープにつき最大 **128個のアイドルテーブル** ずつ行われます。使用量が **80%** 以下になるまで退避を続け、その後、新しいエピソードを検討する前に少なくとも1分間停止します。一時的なスパイクでは退避は始まりません。設定されたアイドル時間の窓は常に適用されます。

判断には、利用可能な測定値のうち最も厳しいものが使われます:

- **ホストメモリ:** 合計から利用可能メモリを引いた値です。OS が回収可能と見積もるキャッシュも含みます。ファイルシステムキャッシュがいっぱいになっただけでは、RAM 不足ではありません。
- **Linux コンテナとサービス制限:** cgroup v2 の `memory.max` と `memory.high`、または v1 の `memory.limit_in_bytes` を使い、見えている各祖先の使用量も含めます。使われていないファイルキャッシュは差し引いて扱います。コンテナの制限はランタイム中に再読み込みされます。プライベートな cgroup namespace では、見えているルートより上の制限が隠れることがあります。
- **明示的なランタイム予算:** 正の値の `memory_limit_mb`（MiB 単位）を、Go が管理するメモリと比較します。`GOMEMLIMIT` が設定されている場合はそちらが優先されます。`GOMEMLIMIT=off` にすると、この信号だけが無効になります。ホストとコンテナの圧迫は引き続き適用されます。Usenet キャッシュから導かれる自動の Go 上限は無視されます。これはライブヒープとともに上がるもので、利用可能な RAM を測るものではないためです。

`auto` を有効にするために追加の予算は必要ありません:

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

使える測定値がない場合、自動の退避は停止します。これは徐々に行うメモリ最適化であり、**ハードなメモリ上限ではありません**。アクティブなファイル、未保存の変更、リカバリスナップショット、その他のキャッシュがメモリを大きく占めることもありますし、突発的なメモリ確保の急増がスイーパーの処理を上回ることもあります。`memory_limit_mb` は引き続きソフトなコレクタの上限です。ライブデータより低く設定すると、ガベージコレクションが過剰に発生するおそれがあります。

#### データの整合性とコスト {#data-integrity-and-cost}

追い出し（eviction）時には、既存の `data/*.zurgtorrent` ダンプに加えて、**圧縮された復旧用スナップショット**も保持されます。ディスクからの再読み込みは、このスナップショットと一致している必要があります。ダンプが見つからない、壊れている、または置き換えられている場合、zurg はスナップショットを復元してリリースを resident のまま保持し、その後、復旧したデータの保存を再試行します。`auto` では、メモリ圧迫が収まった後に、アイドル状態の dirty なテーブルの保存も再試行します。これは別の、上限付きの保存パスで行われます。ファイルへの書き込みや状態の変更では、すぐに所有権が復元されます。追い出しをまたいで、ストリームが保持しているポインタ経由で行われた書き込みも含まれます。保存に失敗した場合、変更は resident かつ dirty のまま残ります。重なった書き込みが、それより前の保存によって確認されることはありません。プロセス終了後も変更を残すには、保存が成功している必要があります。

Apple Silicon の Mac、Go 1.26.4 で測定しました。変換と永続化の処理を通した、形状ごとに 500 リリースずつの結果で、復旧用スナップショットも含みます。

| 形状 | Resident bytes/entry | Lazy bytes/entry | 削減率 | 平均再構築時間 |
|---|---:|---:|---:|---:|
| Real-Debrid の映画、3ファイル | 3,662 | 2,845 | 22% | 88 µs |
| Real-Debrid のシーズンパック、24ファイル | 15,670 | 7,366 | 53% | 371 µs |
| TorBox、2ファイル | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid、1ファイル | 2,580 | 2,516 | 2% | 55 µs |
| RAR セット、7ボリューム | 5,343 | 3,303 | 38% | 109 µs |

これらの数値は、リリースごとの保持ヒープ量です。プロセス全体の RSS ではありません。再構築は最近書き込まれたローカルファイルを読み込みます。コールドストレージやリモートストレージでは、もっと時間がかかることがあります。アイドル時のメモリ回収を一定に行いたい場合は `lazy` を、メモリ圧迫時のみ回収したい場合は `auto` を選んでください。アクセスの予測可能性が RAM より重要な場合は `resident` のままにしてください。小さいリリースではあまり節約になりません。また、復旧用スナップショットは、データを守るために意図的にメモリを使います。これらの測定値は、`lazy` と `auto` の両方で追い出されたエントリを対象としています。自動モードでは、任意の時点で保持されるエントリが多くなることがあります。

## 5. ネットワークと接続（技術編） {#5-network--connectivity-technical}

zurgがどのようにバインドし、認証し、ネットワークに接続するかを制御するインフラ設定です。

### サーバーのバインド {#server-binding}

| オプション | 型 | 初期値 | 説明 |
|--------|------|---------|-------------|
| `host` | string | `"[::]"` | 待ち受けるネットワークインターフェースです。`[::]` はすべてのインターフェース（IPv4 と IPv6）で待ち受けます。IPv4 のみにしたい場合は `0.0.0.0` を使ってください。特定の IP を指定すると、1 つのインターフェースだけにアクセスを制限できます。 |
| `port` | string | `"9999"` | zurg が待ち受けるポートです。`PORT` 環境変数を設定すると、この値より優先されます。コンテナでのデプロイに便利です。 |

```yaml
host: "[::]"
port: 9999
```

### ウォーム接続 {#warm-connections}

debrid service への接続を新しく開くのはコストが高く、一度開いた接続を使うのはほぼ無料です。2026-08-29 に稼働中のホストで計測したところ、Real-Debrid のダウンロードホストへ新しく接続すると、ファイルのバイトを一つ要求する前に、TCP の往復 1 回と 68〜85 ms の TLS ハンドシェイクがかかります。さらに zurg の HTTP トランスポートは、読み取りが必要になるまで何も開かず、使われなかった接続は 90 秒後に閉じます。ライブラリが混み合っていない限り、しばらく静かだった後の読み取りは、その待ち時間を視聴者の側で払うことになります。

ウォームフロアは、この待ち時間を視聴者の側から取り除きます。各アカウントで指定した数の接続をあらかじめダイヤルしてハンドシェイクを済ませておくので、読み取りが来たときにはすぐ使える接続がトランスポートの手元にあります。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `warm_connections` | int | *(未設定)* | 独自の値を指定していないすべてのアカウントに適用される下限です。未設定の場合、各バックエンドは既定値を使います。debrid アカウントはホストごとに 1、news アカウントはアカウントごとに 4 です。`-1` を指定するとすべてでウォームアップを無効にします。アカウント自身の `warm_connections` は常に優先され、グローバルの `-1` よりも優先されます。 |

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

**この効果がどれだけ得られるかはホストによって異なり、debrid サービスの場合は思ったほどではありません。** 何も送っていない接続は、これらのサービスが最初に切断するもので、その切断は速いです。2026-08-29 に稼働中のホストで、無通信の接続を開いたまま相手に切断されるまでの時間を計測しました。

| ホスト | 無通信の接続 | リクエストを処理した後 |
|---|---|---|
| Real-Debrid のダウンロードホスト | 30 秒後に切断 | すぐに切断 |
| `api.alldebrid.com` | 15 秒後に切断 | 4 分経っても接続したまま |
| `api.torbox.app` | 15 秒後に切断 | 4 分経っても接続したまま |
| `api.real-debrid.com` | 4 秒後に切断 | 5 秒後に切断 |

そのため、ウォームフロアが役立つのはダウンロードホストへの接続だけで、それ以外ではあまり効果がありません。Real-Debrid の API は、そもそもウォームアップできません。4 秒で切断されてしまうため、zurg が行わない余計な通信を発生させて接続を維持しない限り、どのようなフロアも間に合いません。推測に頼らず、**フロアは実際に計測します**。自分が開いた接続を 15 秒で閉じ、閉じる時点でまだ生きていたかを確認します。読み取りで使える前に繰り返し切断されるホストであれば、そのホストへのフロアは諦め、読み取りは従来どおり都度ダイヤルします。設定は不要で、静かなライブラリでフロアが使われなかったことを、切断と誤認することもありません。

フロアを上げる前に知っておきたいことが、あと 2 つあります。

- **debrid アカウントのフロアはホスト単位、news アカウントのフロアはアカウント単位です。** debrid アカウントは、API のホスト名と、リンクごとのダウンロードホストなど、複数のホストを経由します。どのホストを使うかはリンクを発行するまで分からないため、ウォームアップするのはそのアカウントが実際に使ってきたホストです。同時に保持するのは最大 16 ホストで、10 分間使われなかったホストは閉じられます。news アカウントは設定に書いた 1 つのホストに接続し、プランが許す限りセッションを保持します。そのため、フロアが確実に効果を発揮するのは news アカウントの方です。詳しくは [Usenet](../guides/usenet.md) を参照してください。
- **ウォーム接続も実際の接続であり、プロバイダーが監視しているホストごとの上限に含まれます。** Real-Debrid と AllDebrid では 32、TorBox では 20 です。そのため debrid のフロアは 4 に制限されています。この程度のフロアなら上限はほぼそのまま残りますが、大きなフロアでは中身のないソケットに上限を使い果たしてしまうためです。

debrid アカウントでは、`proxy` が設定されている場合はフロアが無効になります。HTTP または SOCKS のプロキシが設定されていると、zurg はホストではなくプロキシに接続するため、その先で保持しておく価値のある接続がないからです。

### 認証とプロキシ {#authentication--proxy}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `username` | string | `""` | HTTP basic 認証のユーザー名。設定すると、ダッシュボード、WebDAV、zurg 自身の API はこれと `password` を必要とします。SABnzbd、qBittorrent、`/arr`、Stremio、`/strm/`、NZB 共有のルートは対象外で、それぞれ独自のキーまたはトークンを使います。`version.txt` と `/ready` はヘルスチェック用に開放されています。認証を無効にするには空のままにします。 |
| `password` | string | `""` | HTTP basic 認証のパスワード。`username` と一緒に設定する必要があります。 |
| `frame_ancestors` | list | `[]` | Homarr や Organizr などのダッシュボードで、zurg のページをフレーム内に表示することを許可するアドレスの一覧です。zurg は自身のホストを任意のポートで、またドメイン内の他のホストも許可しています。そのため、zurg が `zurg.example.com` または `192.168.1.20:9999` にあり、ダッシュボードが `home.example.com` または `192.168.1.20:7575` にある場合は、ここに何も追加する必要はありません。別のアドレスや、公開ドメインのない別の名前（`nas.lan` は `home.lan` をカバーしません）にあるダッシュボードの場合は、`https://home.example.org` や `http://home.lan:7575` のように追加してください。ブラウザはIPv6アドレスに対してこの規則の形式を一切認識しません。ダッシュボードが `http://[fd00::1]:7575` のような IPv6 アドレスにある場合は、代わりにダッシュボードと zurg の両方をホスト名で開いてください。`*` はすべてのサイトを許可するため、悪意のあるページが zurg をそのボタンの下に隠すことができてしまいます。zurg がリバースプロキシの背後にあり、`Host` も `X-Forwarded-Host` も渡さない場合、zurg は自身のアドレスを認識できません。そのため、同じドメインであってもダッシュボードのアドレスをここに追加してください。再起動が必要です。 |
| `proxy` | string | `""` | zurg から debrid サービスへのリクエストをプロキシ経由で送ります。ニュースサーバーへの接続、Plex の watchlist、更新確認は直接接続のままです。`http://`、`https://`、`socks5://` のプロトコルに対応しています。それ以外の値を指定すると zurg は起動しません。ISP が Real-Debrid のトラフィックをブロックまたは帯域制限している場合に便利です。例: `socks5://user:pass@host:port`。この項目が空の場合は `PROXY` 環境変数が使われます。 |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Rclone の設定 {#rclone-settings}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `rclone_enabled` | bool | `false` | `true` の場合、zurg が rclone のマウントを自動で管理します。rclone を別途実行する必要がなくなります。zurg が rclone プロセスを起動し、監視し、必要に応じて再起動します。マウントポイントには `mount_path` が使われます。 |
| `rclone_binary` | string | `"rclone"` | rclone 実行ファイルのパス。rclone がシステムの PATH 上にない場合にのみ必要です。 |
| `rclone_extra_args` | list | `[]` | rclone のマウントコマンドに渡す追加のコマンドラインフラグ。zurg のベンチマーク最適化済み VFS デフォルト（下表を参照）を上書きするために使います。各項目は 1 つのフラグ文字列です。RC の設定と `--union-*`/`--webdav-*` のバックエンドフラグは拒否されます。これらは zurg 自身が組み立てるもので、フラグを渡すと zurg の組み立てた内容より優先されてしまうためです（たとえば `union_writable` がマウントの実態を正しく表さなくなります）。`--metadata-mapper` と、末尾が `-command` のフラグもすべて拒否されます。これらはいずれも rclone にプログラムを実行させるためです。暗号化された rclone 設定を使う場合は、`--password-command` ではなく、zurg の環境変数に `RCLONE_CONFIG_PASS` を設定してください。 |
| `mount_read_only` | bool | `false` | `true` の場合、マウントは rclone の `--read-only` を付けて起動されます。そのためカーネルが書き込みを zurg に届く前に拒否します。マウントに対する DELETE を止める手段は、これ以外にありません。ただし WebDAV エンドポイントに直接接続するクライアントは対象外です。さらに、マウントのローカル union 上流に誤って書き込みが入るのも防ぎます。フラグごとに `rclone_extra_args: ["--read-only=false"]` で上書きできます。 |
| `rclone_cache_reclaim` | bool | `true` | 以前のマウント設定が残した VFS キャッシュのディレクトリを、zurg が削除するかどうか。rclone はキャッシュ名をリモートから決めますが、その名前は union の上流のハッシュから作られ、上流には `data/local` の絶対パスが含まれています。そのため zurg ディレクトリを移動したり `union_writable` を切り替えたりすると、キャッシュ名が変わり、古いツリーが上限の計算対象にも掃除の対象にもならない場所に取り残されます。マウント開始時に zurg は、動作中の rclone に現在使われているツリーを問い合わせ、それ以外を削除して、解放した内容をログに記録します。動作中のツリーが rclone の示す場所にない場合は何もせず、`rclone_extra_args` で `--cache-dir` を指定している場合は掃除を丸ごとスキップします。`rclone_enabled: false` の場合は、マウントがこれを読まないため、開始時に `data/rclone-cache` を削除します。取り残されたツリーをすべて残したい場合は `false` に設定してください。[マウントが使うディスク](#disk-the-mount-uses) を参照してください。 |
| `union_writable` | string | `"local"` | 埋め込みマウントの union のどちら側に、作成されるファイルを書き込むかを指定します。`local`（デフォルト）は、zurg を経由せず、ローカル上流（`data/local`）に直接書き込みます。`server` は WebDAV 上流を先頭に置くため、作成要求が zurg に届きます。その場合、`__magic__` の外への作成は拒否され、`__magic__` 内では `data/local/__magic__` に書き込まれ、動画または音声ファイル以外はサイズ上限が適用されます。拒否された書き込みはディスクには届きません。rclone の VFS キャッシュは書き込みを受け付けたうえで、バックオフ付きでアップロードを再試行します。そのため書き込みはキャッシュの上限で抑えられ、`logs/rclone.log` で確認できます。ローカル順序の場合は、上限のないバイト数が `data/local` に入ってしまう状況でした。`server` に切り替えても変わるのは *新しい* 作成の行き先だけです。ローカル順序で既に `data/local` に書き込まれたものは、削除するまで残ります。zurg が起動時に出力する行で現在のモードを確認できます（`new files go to zurg over WebDAV (union_writable: server)`）。`data/local` のパスはどちらの順序でも union の一部なので、そのパスの有無ではなく、この行を確認してください。 |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### ベンチマーク最適化のデフォルト値 {#benchmark-optimized-defaults}

Zurg は、ストリーミング性能に合わせてベンチマークで検証した rclone の VFS 設定を使います:

| 設定 | 既定値 | 理由 |
|---------|---------|-----|
| `--buffer-size` | 256M | 滑らかなストリーミングのための大きなバッファ |
| `--vfs-read-chunk-size` | 32M | 新しい読み込みが速度を上げるまでの時間。最初のチャンクはこのサイズで取得され、そこから倍々に増えていきます。4M だと、コールドなオフセットからの読み込みの大半が回線速度を下回ったままになっていました。これはリクエストサイズであり、強制的な転送ではありません。リーダーが読み取りを止めれば rclone も取得を止めます。 |
| `--vfs-read-chunk-size-limit` | 512M | 上記の倍増が止まる上限。チャンク分割は既定で有効なので、これはオーバーライドで有効化するものではなく、ランプが到達する天井です。 |
| `--vfs-read-ahead` | 128M | バッファと帯域効率のバランス |
| `--max-read-ahead` | 1M | 小さな FUSE カーネルバッファにより、小さな読み込みを減らします。Windows では渡されません。 |
| `--vfs-read-wait` | 5ms | 重要: 値を大きくすると深刻な速度低下を招きます |
| `--vfs-cache-mode` | full | 最高の性能を得るための完全キャッシュ。共有越しにマウントを読むプレーヤーの場合、常に適切なトレードオフとは限りません。[キャッシュが得るものより費用がかさむとき](#when-the-cache-costs-more-than-it-buys) を参照してください。 |
| `--vfs-cache-max-size` | 20G | ディスク上の VFS キャッシュの厳格な上限。設定キーではなく、`rclone_extra_args` で上書きします。 |
| `--vfs-cache-min-free-space` | 30G、rclone 1.64 以降 | キャッシュディスクが一杯になる前にキャッシュを止めます。古い rclone にはこのフラグがなく、未知のフラグがあると起動を拒否するため、zurg は 1.64 未満では省略し、その旨をログに記録します。 |
| `--vfs-cache-max-age` | 72h | 触られていないキャッシュファイルを保持する期間。重要なのは「触られていない」という点で、メディアサーバーはほとんど何も触られないままにしません。[マウントが使うディスク](#disk-the-mount-uses) を参照してください。 |
| `--vfs-cache-poll-interval` | 1m | キャッシュの更新に素早く反応します |
| `--vfs-fast-fingerprint` | on、rclone 1.59 以降 | ファイルをハッシュせずに識別します。1.59 未満では、同じ理由により、ログに一行出力したうえで無効のままにします。 |
| `--dir-cache-time` | 12h | 一覧は数時間保持されます。ライブラリが変わると、zurg は影響を受けたエントリを RC API 経由で破棄するため、メディアサーバーのスキャンでもキャッシュは温かいままです。 |
| `--attr-timeout` | 60s | ライブラリのファイルは不変で、状態の変化があれば影響するエントリを明示的に破棄します。古いサイズがスキャンの一巡を超えて残らないよう、上限を設けています。 |
| `--poll-interval` | 0 | 変更のポーリングは rclone ではなく zurg の役目です |
| `--timeout` | 5m | IO のアイドルタイムアウト |
| `--no-modtime` / `--no-checksum` | on | どちらも debrid ライブラリでは意味がなく、要求するとリクエストが余計にかかります |
| `--async-read` | rclone の既定（on）、渡さない | zurg はこのフラグをコマンドラインに付けず、rclone の既定値は true です。つまりマウントは非同期に読み込み、このページのすべての数値はその前提で計測しています。以前のチューニング項目はこれを無効にすると説明していましたが、実際にやっていたのは裸のフラグを追加することだけで、それは既に持っている既定値を設定するだけでした。実際に無効にするには `rclone_extra_args: ["--async-read=false"]` とします。 |
| `--low-level-retries` | 3 | rclone の VFS ダウンローダーは、1 回のオープンにつき失敗した読み込みを 10 回再開します。そして再開のたびに、バックエンドのペーサーがこの回数だけ再試行します。rclone の既定値 10 のままだと、zurg が意図的に 503 を返しているファイル 1 回のオープンに対して 100 回のリクエストが発生します。 |
| `--retries` | 1 | コマンド全体の試行回数の上限。終了しないマウントでは、起動失敗を増幅させるだけです。 |
| `--vfs-handle-caching` | 0、rclone 1.74 以降 | rclone 1.74 では、ファイルを最後に閉じた後も 5 秒間ダウンローダーを維持するようになりました。そのため、ファイルに触れるだけで、読み取ったデータ量ではなく、リンクが運べる量の 5 秒分が消費されます。50 MB/s のサーバーで計測したところ、1 MiB の読み込み 1 回で 3〜6 MiB ではなく 245〜250 MiB が転送され、20 ファイルのスイープでは 80 MiB が 4.2 GiB になりました。この猶予期間は zurg が実行しない `serve nfs` のためのものです。古い rclone にはこのフラグがなく、未知のフラグがあると起動を拒否するため、zurg はまずバイナリにバージョンを問い合わせ、1.74 未満では何も渡しません。 |
| `--log-file-max-size`、`--log-file-max-backups` | 10M と 20、rclone 1.71 以降 | rclone はそのままだと `logs/rclone.log` に追記し続け、zurg 自身のログローテーションはこのファイルに触れません。ある環境では 8.6 GB に達しました。rclone はこれを `rclone-<time>.log` ファイルにローテーションし、20 個を保持します（サイズは MiB 単位に切り上げます）。古い rclone にはこのフラグがないため、zurg はバイナリにバージョンを問い合わせ、1.71 未満では何も渡しません。バージョンに関係なく、10 MiB を超える `rclone.log` は rclone の起動前に末尾 1 MiB だけを残して切り詰められます。ローテーション前に膨らんだログや、ローテーションに対応しない古い rclone の下で膨らんだログを空にするのは、この処理です。 |
| `--log-level` | NOTICE | rclone 自身の詳細度。常に渡します |
| `--cache-dir` | `data/rclone-cache` | 作業ディレクトリを基準に解決されます |
| `--log-file` | `logs/rclone.log` | 作業ディレクトリを基準に解決されます |

`--vfs-cache-max-size`、`--vfs-cache-min-free-space`、`--low-level-retries`、`--retries`、`--vfs-handle-caching`、`--log-file-max-size`、`--log-file-max-backups`、`--log-level`、`--cache-dir`、`--log-file` は `internal/rclone/manager.go` の定数です。それ以外の行はすべて `internal/rclone/tuning.go` の `tuneVFSOptions` によるもので、名前に反して `--vfs-cache-max-age` と `--vfs-cache-poll-interval` もここに含まれます。

### マウントが使うディスク {#disk-the-mount-uses}

`--vfs-cache-mode full` は、マウント経由で読んだファイルを**丸ごと**ダウンロードし、`data/rclone-cache` に再生終了後も残します。動画を止めると空になる再生用の一時バッファではありません。放っておくと、キャッシュは `--vfs-cache-max-size` まで増え続け、そのまま居座ります。この上限のデフォルトは **20G** です。

キャッシュを抑える仕組みは2つありますが、実際に効くのは1つだけです。

- `--vfs-cache-max-size`(20G)が本当の上限です。`data/` が置かれているディスクの空き容量の半分以下まで引き上げてください。2026-11-03 までは 256G でした。一般的なシステムドライブではディスクを底まで埋めてしまう値です。
- `--vfs-cache-max-age`(72h)は、3日間誰も触れなかったファイルを削除します。経過時間は、ファイルシステムの atime ではなく、rclone 自身が `data/rclone-cache/vfsMeta/` に残した記録から測られます。そして**ライブラリを読むものは何でもその記録を更新します**。スケジュールタスクが有効な Plex サーバーは、夜間のメンテナンス時間帯にキャッシュ内の全ファイルを読みます。2026-09-09 には、キャッシュに 362 ファイルあったインスタンスで、そのすべてに同じ朝の ATime が付いていました。何か月も何も期限切れにならず、この先も期限切れにはなりません。経過時間による削除は当てにしないでください。サイズ上限を基準に計画を立ててください。

上限の変更は `rclone_extra_args` で行います:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space`(デフォルト 30G)は、ディスクの空きがこの量まで減るとキャッシュ作成を止めます。他のものと共有しているディスクでは、0 よりずっと大きく保ってください。

zurg も同じ数値を自前で監視しています。1分ごとに、`data` ディレクトリがあるディスク、および `--cache-dir` で cache を移動している場合はそのディスクの空き容量を確認します。空きが 10 GiB を下回ると、警告を一度ログに出し、空きが戻るまでダッシュボードにバナーを表示します。`zurg doctor` も同じ内容を表示します。この 10 GiB は rclone 自身の 30G の下限より低い値です。その水準まで下がると rclone はキャッシュをできる限り解放しているので、ディスクを埋めているのは別のものだということになります。
`rclone_enabled: false` または `serve_strm_files: true` の場合、そのディスクには動画が書き込まれないため、zurg の警告は空きが 2 GiB を下回った場合のみになります。これは zurg 自身のライブラリ状態とキャッシュに必要な容量です。
また、バナーには `data/local` 内の `magic.sidecar_max_mb` を超えるファイルで、zurg が配置に戻せなかったものも一覧表示されます(詳細は [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving) を参照)。zurg はこれらを自動では削除しません。バナーには各ファイル用の Delete ボタンと、全件まとめて削除する Delete ボタンがあります。

キャッシュを手動で空にするには、まず zurg を停止してから両方のツリーを空にしてください:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

サイズは `du -sh data/rclone-cache` で測ってください。部分的にダウンロードされたエントリはスパースファイルなので、見かけのバイト数で数えると、ディスクが実際に保持している量よりずっと大きく出ます。

#### キャッシュの費用が効果を上回るとき {#when-the-cache-costs-more-than-it-buys}

`full` は、同じホスト上のメディアサーバーにとっては適切なデフォルトです。ファイルを一度読めば、その後の処理はすべてローカルで完結するからです。ただし、ファイル共有経由でマウントを読むハードウェアプレーヤーにとって、自動的に正しい設定とは限りません。

`full` では、読み取りはリーダーに届く前にまずディスクへ書き込まれている必要があります。しかも取得されるのは、視聴中の部分ではなくファイル全体です。その前に共有を置くと、rclone がまだディスクに書き込んでいる最中に、同じディスクがプレーヤーへの配信も担うことになります。Zidoo プレーヤーで Windows の共有を読み込んだところ、キャッシュをオフにするまでどのタイトルでもカクつき、その後は問題なく再生できたという報告があります（2026-08-30 報告）。以下の仕組みは、この報告についてもっともらしい解釈であって、ここでは測定していません。直接読み取るクライアントが、同じホスト上のメディアサーバーでは問題なく再生できるマウントでカクつく場合は、まずこれを試してみてください。

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

失うものも現実的です。ローカルコピーがないと、シークのたびにプロバイダーから再読み込みされ、2回目の再生では同じファイルをまた丸ごとダウンロードします。再起動すると何も残りません。また、マウントが受け付ける書き込みの扱いも変わります。そのため、\*arr がマウント経由でインポートするホストでは、デフォルトのままにしておいてください。詳しくは [qbittorrent.md](../guides/sonarr-radarr-torrents.md) を参照してください。

#### 移動によって取り残されたキャッシュ {#caches-stranded-by-a-move}

rclone はキャッシュに、キャッシュ対象のリモート名を付けます。その名前には、リモートの設定のハッシュも含まれています。Zurg のリモートは union で、その upstream には `data/local` の絶対パスが埋め込まれています。そのため、設定が変わると名前も変わります。

| Union の upstream | キャッシュのディレクトリ |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg を移動した場合) | `vfs/zurg{Psid2}` |

rclone が数えるのは、いま使っているキャッシュのディレクトリだけです。古い名前のディレクトリは、どの上限にも数えられず、どのクリーナーにも調べられず、何にも削除されません。そのため、zurg のディレクトリを移動したり、マウントポイントが変わった外付けドライブが別の名前で戻ってきたりすると、キャッシュが丸ごと残ってしまいます。こうした移動を何度か繰り返すと、256G の上限を設定したはずのインストールが、結局数テラバイトのキャッシュを抱え込むことになります。

Zurg は、マウント開始時にこうした古いディレクトリを回収します。実行中の rclone に、いま使われているディレクトリを問い合わせ、それ以外を削除して、解放した容量をログに記録します。これは、ライブのディレクトリが rclone の示す場所にディスク上で実在する場合にだけ動きます。また、`rclone_extra_args` で `--cache-dir` を設定している場合は、掃除を丸ごとスキップします。指定したディレクトリは別の zurg と共有されているかもしれないからです。`rclone_enabled: false` の場合は、`data/rclone-cache` 全体が使われません。そのため zurg は、この 2 つのルールに従って、起動時にそれを削除します。キャッシュをすべて残したい場合は、`rclone_cache_reclaim: false` を設定すると、この回収機能をオフにできます。

このほか、プラットフォームに応じて 4 つのフラグが追加されます。いずれも Linux の場合です。`--allow-non-empty` は常に付きます。`--allow-other` は、zurg が root で動いているか、`/etc/fuse.conf` に `user_allow_other` が設定されている場合だけ付きます(それ以外の場合、zurg は警告を出し、自分のユーザーとしてマウントします)。`--uid` と `--gid` は、実行中のユーザーの ID を読み取れた場合だけ付きます。`--max-read-ahead` は、Windows 以外のすべての環境で渡されます。[`mount_read_only`](#rclone-settings) が設定されている場合は、`--read-only` が付きます。

バッファと読み取り待ちの値は、600 Mbps の回線でのベンチマークにより決めました。コールドキャッシュでのスループットは約 533 Mbps、TTFB は約 235 ms でした。読み取りのチャンクサイズは、後になって約 70 MB/s のホストで測り直しました。対応させて交互に測定した結果、Real-Debrid では 4M から 32M に変えると、中央値のスループットが 49.1 から 56.5 MB/s に上がりました。TorBox でも同じ方向の変化が見られました。

**`rclone_extra_args` で既定値を上書きする**:
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

RC 関連のフラグ(`--rc`、`--rc-addr`、そして `rc-` で始まるその他のフラグ)は拒否されます。ライブラリが変わったときに VFS キャッシュを無効化するため、zurg は rclone のリモートコントロールを自分で起動しているからです。

### User Agent とネットワーク {#user-agent--network}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `user_agent` | string | Chrome UA | プロバイダー、インデクサー、ffprobe、外部への連携で共通して使われる HTTP User-Agent です。空欄にすると一般的なブラウザ向けのデフォルトに戻ります。明示的にカスタム値を入力した場合は、入力したとおりに送信されます。再起動が必要です。詳しくは [outbound request identity](outbound-identity.md) を参照してください。 |
| `omit_user_agent` | boolean | `false` | HTTP User-Agent を送信しないようにします。`user_agent` の設定より優先されます。GitHub と TorBox の API/CDN へのリクエストは、User-Agent がないと拒否されることがあるため、設定済みまたはデフォルトの User-Agent が引き続き使われます。再起動が必要です。 |
| `outbound_client_name` | string | `"Media Client"` | 対応しているメディアサーバー連携で使われる、製品名またはクライアント名です。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `outbound_client_id` | string | `"media-client"` | 対応しているメディアサーバー連携で使われる Plex のクライアント識別子です。サインイン時にも使われます。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `outbound_client_version` | string | `"1.0"` | 対応しているメディアサーバー連携で使われるクライアントのバージョンです。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `outbound_device_name` | string | `"Media Client"` | 対応しているメディアサーバー連携で使われるデバイス名です。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `outbound_device_id` | string | `"media-client"` | 対応しているメディアサーバー連携で使われる Jellyfin/Emby のデバイス識別子です。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `outbound_platform` | string | `"Desktop"` | 対応しているメディアサーバー連携で使われる Plex のプラットフォームです。空欄にするとデフォルトに戻ります。再起動が必要です。 |
| `force_ipv6` | bool | `false` | zurg のネットワークテストとホスト選択をすべて IPv6 で行うように強制します。お使いのネットワークで RD サーバーへの IPv6 接続のほうが安定している場合に有効にしてください(例: IPv4 だけを絞るプロバイダーがある場合など)。 |
| `unrestrict_ip` | string | `""` | ダウンロードリンクを unrestrict する際に RD へ渡す IP アドレスです。zurg を動かしている IP ではなく、特定の IP(例: VPN の出口 IP)向けにダウンロード用リンクを生成したい複数ネットワーク構成で役立ちます。 |
| `dns_servers` | list | `[]`(システムの DNS) | RD のホスト名を名前解決するためのカスタム DNS サーバーです。システムの DNS が遅い、不安定、またはプロバイダーによってブロックされている場合に役立ちます。空欄にするとシステムのリゾルバーを使います。ポート番号を含めてください(例: `1.1.1.1:53`)。 |
| `network_test_every_mins` | int | `1440` | zurg が、最速の RD ダウンロードサーバーを見つけるためにネットワークのレイテンシテストを再実行する間隔(分)です。無効にすることはできません。`<= 0` の値は `1440` として扱われます。結果は `data/network_test_results.json` と `data/network_test_timestamp` にキャッシュされます。再起動時にキャッシュが十分新しければ、ネットワークテストはスキップされます。 |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### NZB の公開共有 {#public-nzb-sharing}

NZB共有は、受信者が取りに行くURLです。そのため、受信者がこのホストに届く場合にしか役に立ちません。ところが、ホームNATの裏にあるzurgは、それを保証できません。この2つのキーは、そのURLを代わりに[zrok](https://zrok.io)サービス経由にします。zurgがサービスへ外向きに接続し、その接続を通じて共有を提供するので、**ローカルのポートは一つも開かず**、このホストで新しく応答するものもありません。トンネルで流れるのは、トークンで保護された2つの共有ルートだけです。ダッシュボードもライブラリも流れません。

両方が空で、`data/zrok`に有効な環境がなければ、共有はこのホストが今いるネットワーク上にとどまり、どこにも接続しません。これがデフォルトです。ただし後半も大事です。環境が一度*有効化された*後は、`zrok_account_token`が空でも、もうローカルのみという意味にはなりません。有効化によって共有がオンになり、その状態が保存されるからです。公開共有をオフに戻すには、`data/zrok`を削除してください。

共有の作成、提供、取り消しは、どちらの場合も同じように動きます。パスに含まれる共有トークンが、ローカルURLでも公開URLでも認可になります。

公開URLは再起動後も残ります。サービス側の共有は、作り直されるのではなく、探し出して再接続されます。残らないのは、再度有効化した場合です。新しい環境には新しい共有が作られ、古い環境で発行されたURLは解決しなくなります。これは`data/zrok`を削除したときに起きます。また、そこに保存されたIDが消えたり読めなくなったりした場合も同じです。その場合は、再度有効化するしか復旧の方法がないからです。

`data/zrok`を手で削除しても、その環境と配下の共有はzrokアカウントに登録されたままになります。それらを解放できたIDは、今まさに削除したものだからです。ゴミが気になる場合は、zrokコンソールから整理してください。また、これは共有をその場でオフにする方法でもありません。動いているzurgは、すでに提供中の接続を保持しているので、プロセスが再起動するまで古いURLは使えたままです。zurgは、環境を置き換えるときに自分で古い環境を解放します。サービスに届かず解放できなかった場合や、ディスク上にファイルは見つかったけれど読めない場合は、置き換えを拒否します。読めない環境の上から有効化すると、再起動のたびに動いている環境を放棄することになるからです。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `zrok_account_token` | string | `""` | 公開共有をオンにするzrokの有効化トークンです。ホストされたサービスを使う場合は[myzrok.io](https://myzrok.io)で無料で取得できます。自前でホストする場合は、自分のコントローラーから取得します。必要なのは**最初の有効化のときだけ**です。有効化の際に一度だけ使われ、環境のIDとともに`data/zrok`に保存されます。それ以降の呼び出しは、この保存されたものを使って認証します。そのため、後で`config.yml`からキーを消しても、次回の再起動時に公開共有は問題なく立ち上がります。ただし、秘密情報について次のことを意味します。設定からキーを消しても、トークンはホストから消えません。それでもキーを残しておく理由は二つあります。一つ目は、有効化が*失敗*した場合です。トークンが拒否された、あるいはサービスに届かなかった場合などは完了していないので、再試行にキーが必要です。二つ目は、後で*再度*有効化する場合です。キーを消した後で`data/zrok`内のIDを失ったインスタンスは、自力では復旧できません。有効化済みのトークンを更新した場合は、ここから新しい値が読み込まれ、保存された環境、ID、公開URLはそのまま保たれたまま適用されます。 |
| `zrok_api_endpoint` | string | `""` | 接続先のzrokサービスです。自前でホストする場合に使います。空のままだと、SDKのデフォルトである`https://api-v2.zrok.io`（ホストされたサービス）になります。**有効化の時点でのみ**読み込まれます。`data/zrok`に有効な環境が一度保存されると、そこに保存されたエンドポイントが優先されます。そのため、既に有効化済みのzurgを別のサービスに向けたい場合は、`data/zrok`を削除してから、もう一度有効化する必要があります。IDは発行したサービスに属するものなので、この順序が筋が通っています。これは`zrok_account_token`の代わりにはなりません。最初の有効化には、ここで指定したサービスから取得したトークンが今でも必要です。同じ時点では、SDK自身の`ZROK2_API_ENDPOINT`環境変数がこのキーより優先されます。 |

自前でホストするサービスの場合、到達性は2つの方向で別々に考える必要があり、そのうち自分で管理できるのは一方だけです。**このzurg**はコントローラーAPIに届く必要があり、そのためにはtailnetのアドレスで十分です。一方、**受信者**はサービスのフロントエンドに届く必要があります。自分のtailnet内でしか届かないサービスでは、自分のtailnet内の人しか開けない共有URLが発行されてしまいます。

自前でホストするサービスでは、さらに2点を揃える必要があります。共有URLは、サービスがフロントエンド用に広告しているURLになります。スキームのない素のホスト名は`https`と見なされます。そのため、平文HTTPで配信するフロントエンドの前にはTLSを置くか、スキームとポートを含む完全なURLを広告させてください。もう一つは、共有がzrok SDKの解決する名前空間に作られる点です。これは、SDK自身の`ZROK2_DEFAULT_NAMESPACE`で別の指定がない限り`public`です。zurgはどちらも固定しないので、名前空間の名前が違うサービスの場合は、その環境変数で伝えてください。

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. パフォーマンスとチューニング（上級編） {#6-performance--tuning-advanced}

これらの設定は、デバッグや特定のネットワーク環境に合わせた最適化をするとき以外は、ほとんど触る必要はありません。

### 永続的な読み取りキャッシュ {#persistent-read-caches}

2 つのバイトキャッシュは、再起動後も残ります。どちらもインスタンス全体で共有され、それぞれ MiB 単位のディスク容量の上限を個別に持ちます。設定を変更した場合は、再起動後に反映されます。

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | デコード済みの Usenet 記事を `data/bytecache/articles/` に保存します。クライアントが読むファイルごとの先頭と末尾 8 MiB、各ファイルの最初と最後の記事、アーカイブのヘッダーとインデックスが対象です。再起動後にスキャンや一覧表示で再び読まれるのはこの部分です。再生、シーク、コピーで読まれるその他のデータはメモリ上に置かれ、ディスクには書き込まれません。`0` にすると無効になります。 |
| `archive_decoded_disk_cache_mb` | int | `512` | 展開済みのアーカイブブロックを `data/bytecache/decoded/` に保存します。後方シークや再起動のあとも、エントリの先頭から再デコードしなくてすみます。同じ容量の予算が `data/bytecache/decoded-tails/` にも使われ、一度要求された圧縮エントリの末尾 8 MiB を保持します。`0` にすると両方とも無効になります。 |

古い未使用のレコードから先に、予算がいっぱいになると削除されます。再起動後も残るすべてのキャッシュについては、[persistent-caches.md](../internals/persistent-caches.md) で説明しています。

### メモリの上限 {#memory-ceiling}

| オプション | 型 | 既定値 | 説明 |
|--------|------|---------|-------------|
| `memory_limit_mb` | int | `0` | zurg の Go ランタイムが使うメモリに対する、MiB 単位のソフトな上限です。`0` または未設定の場合、`nzb` エントリがあれば、その `cache_size_mb` と、再構築した PAR2 データ用に保持するメモリ(ディスクを使う `par2_patch_cache_mb` のことではありません)に 256 MiB を加えた値から自動で決まり、ライブラリの状況に応じて上下します。`nzb` エントリがなければ上限はありません。数値を指定した場合はそのまま使われ、自動調整はされません。そのため、zurg が実際に保持するメモリより大きい値にしてください。小さすぎるとガベージコレクションに時間を取られます。`-1` で上限を無効にします。`GOMEMLIMIT` 環境変数はこれらの設定より優先されます。反映には再起動が必要です。 |

### CDN とホストの選択 {#cdn--host-selection}

> **関連:** 最速のホストを決めるネットワーク遅延テストは、[`network_test_every_mins`](#user-agent--network) に基づいて定期的に実行されます(デフォルト: 1440 分ごと / 24 時間)。

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | zurg が優先する RD のダウンロードサーバーを指定します。`auto` は RD が提供するものをそのまま使います。`force_cloudflare` はホストを `.cloud` の対になるホストに書き換えます。これは同じマシンに Cloudflare 経由で到達するもので、直接の IP がブロックされている場合に便利です。`force_numbered` は RD の番号付きホストをそのまま使います。`force_location_<location>`(例: `force_location_syd`、`force_location_fra`)は、特定の国のサーバー経由でルーティングします。 |
| `cdn_host_preference` | string | — | `rd_cdn_host_preference` の旧称で、互換性のために残されており、Real-Debrid 専用です。両方が設定されている場合は、明示的に指定された方が優先されます。 |
| `tb_cdn_host_preference` | string | `"auto"` | TorBox の CDN リージョンです。`auto` は TorBox 自身の選択をそのまま使います。`force_location_<region>` はそのリージョンからダウンロードを配信します。現在配信ノードを公開しているリージョンだけを強制でき, ダッシュボードの選択リストにはまさにそれらが表示されます。レガシーキーへのフォールバックはありません。そのキーの値は Real-Debrid のロケーションコードであり、ここでは意味を持たないためです。 |
| `number_of_hosts` | int | `0`(すべて) | zurg が使用するダウンロードホストを、速い順に N 個までに制限します。利用可能なホストの速度テストを行ったあと、zurg は上位 N 個だけを使います。すべての利用可能なホストを使うには `0` を設定します。`3` のような値にすると接続の分散は減りますが、常に最速のサーバーを使えるようになります。 |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` と `force_location_*` は同時に使えません。** RD が `.cloud` の対になるホストを公開しているのは番号付きホストだけです。2026-08-09 時点で測定したところ、25 個ある番号付きサブドメインはすべて対を持っていましたが、国別の 22 個にはどれも対がありませんでした。そのため、RD アカウントの設定で Cloudflare を有効にしているアカウントには、必ず番号付きホストが割り当てられ、どのロケーション設定も反映されません。zurg は起動時にアンレストリクトしたリンクからこの状態を検出し、成功しえない地理的なプローブをスキップします。また、それでもロケーションが設定されている場合は、その理由をログに出力します。

> **`force_location_*` の確認についての注意:** `force_location_nyk` のような地理的な場所の設定を使っている場合、RD の `/rest/1.0/downloads` API エンドポイントは、実際の unrestrict レスポンスが地理的なサーバー(例: `nyk7-4.download.real-debrid.com`)を返していても、ダウンロード URL を番号付きサーバー(例: `128-4.download.real-debrid.com`)に正規化します。ダウンロードのコード自体にも番号付きサーバーが埋め込まれています(例: コード `...4128` はサーバー `128-4` に対応します)。地理的ルーティングが機能しているかを確認するには、zurg のログか unrestrict の生のレスポンスを確認してください。RD の downloads API は **信用しないでください**。

### レート制限 {#rate-limits}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `api_rate_limit_per_minute` | int | `250` | 各 debrid アカウントへの 1 分あたりの最大 API 呼び出し数です。Real-Debrid のトレント一覧には、下記の別の上限があります。各サービスには独自の上限があり、この設定によって zurg がしばらくブロックされるのを防ぎます。アカウントで許可されていると分かっている場合にのみ増やしてください。AllDebrid へは 1 分あたり 500 回を超えて問い合わせることはありません。 |
| `torrents_rate_limit_per_minute` | int | `75` | トレント一覧の取得に使う `/torrents` エンドポイントへの 1 分あたりの最大 RD API 呼び出し数です。トレント一覧の取得は最も頻繁に行われる API 呼び出しで、独自のレート動作があるため、別々に設定されています。 |
| `fetch_torrents_page_size` | int | `5000` | RD ライブラリを同期する際に 1 ページで取得するトレントの数です。Real-Debrid が受け付ける上限も 5000 なので、それより大きい値はこの値に切り詰められます。小さい値にすると、呼び出し回数は増えますが、1 回あたりの応答は小さくなります。 |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### リンクの検証 {#link-verification}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | zurg がダウンロードリンクがまだ有効かどうかを確認する方法を制御します。false の場合、zurg は `HEAD` リクエストを使います（軽量で、データは転送されません）。true の場合は `Range` ヘッダー（`GET bytes=0-0`）を使い、1 バイトだけダウンロードします。ネットワークや RD のサーバーが HEAD リクエストに正しく応答せず、リンクが誤って失敗扱いになる場合は、これを有効にしてください。 |

```yaml
use_range_verification: false
```

### タイムアウトとリトライ {#timeouts--retries}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `api_timeout_secs` | int | `60` | debrid API の呼び出しに応答を待つ最大秒数、およびニュースサーバーへ接続する最大秒数。回線が遅く呼び出しがタイムアウトする場合は増やしてください。 |
| `download_timeout_secs` | int | `15` | リンクチェックと速度テストでダウンロードホストの応答を待つ最大秒数。また、ニュースサーバーがサインイン中や記事送信中に無応答でいられる時間でもあります。debrid ホストからの再生はこの値の影響を受けません。 |
| `retries_until_failed` | int | `2` | 失敗した API 呼び出しを、諦めて失敗とマークするまでに何回再試行するか。値を大きくすると一時的な RD の障害に強くなりますが、失敗の検出は遅くなります。 |
| `retry_503_errors` | bool | `false` | true の場合、RD から 503 (Service Unavailable) が返された要求を再試行します。RD はメンテナンス中や負荷過多のときに 503 を返します。すぐに自然回復する 503 エラーが頻発する場合に有効にしてください。 |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### ダウンロードとデバッグ {#downloads--debugging}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `get_downloads_limit` | int | `1000` | Real-Debrid、AllDebrid、TorBox の各アカウントから保持するダウンロードエントリ（torrent 以外）の最大数を、新しいものから順に指定します。`-1` は無制限（すべて取得）、`0` は何も保持しない、正の数は上限を設定します（Real-Debrid は 250 件単位のページで制限されます）。サービスの直接リンク展開機能を使っていて、そのファイルを zurg で見られるようにしたい場合に便利です。zurg はリストをメモリに保持するため、アカウントの利用期間に応じて増えていきます。`__downloads__` にある新しい 1000 件より古いホスターのダウンロードが必要な場合にのみ `-1` を設定してください。キーを省略すると `1000` として扱われます。明示的に `0` を指定すると「何もキャッシュしない」として扱われ、起動時に警告がログに出力されます。`0` の意味が変わる前に書かれた設定である可能性が高いためです。 |
| `load_dumped_torrents` | bool | `false` | true にすると、起動時に `dump/` フォルダーとそのサブフォルダーから torrent データを読み込みます。これは復旧用の仕組みです。zurg が以前 torrent の状態をダンプしていた場合（例：クラッシュ時）、これを有効にすると、RD からすべてを再取得することなくその状態を復元できます。 |
| `log_requests` | bool | `false` | true にすると、ダウンロードリクエストごとに詳細な統計（ファイルパス、応答時間、送信バイト数）をログに記録します。ストリーミングの問題のデバッグや、アクセスパターンの把握に便利です。ログ量が大幅に増えるため、本番環境では無効にしてください。 |
| `log_level` | string | `DEBUG` | ログの詳細度を指定します。`DEBUG`、`INFO`、`WARN`、`ERROR`、`FATAL` のいずれかです。ダッシュボードから変更すると即座に反映され、再起動は不要で、すべてのコンポーネントのレベルが一度に変更されます。この設定は環境変数 `LOG_LEVEL` より優先されるため、ビルド時に値が組み込まれたコンテナでもダッシュボードからの操作が有効です。キーを省略すると、選択を `LOG_LEVEL` に任せます。レベル名ではない値は、起動時に警告を出して無視されます（致命的エラーにはなりません）。 |
| `disable_update_check` | bool | `false` | 起動時に zurg は GitHub に最新の公開リリースを問い合わせます（最大で 1 日 1 回）。使用中のビルドの作成後に新しいリリースが公開されていた場合、その旨を 1 行ログに出力します。`true` にすると問い合わせを行いません。 |
| `traffic_alert_gb` | int | `0` | 1 つの debrid アカウントが 1 日に zurg 経由で転送するデータ量が、この GiB 数を超えると警告します（日付は CET の 00:05 に切り替わり、Real-Debrid の利用枠と同じタイミングです）。警告には、その時間帯に最も多く読み込まれたファイルと、それを読み取ったクライアントが示されるため、ライブラリのスキャンやファイル全体を取得するクライアントの動きを、発生中に把握できます。アラートの設定に関係なく、zurg は毎時の先頭に、その時間の最大ファイルの概要を、また 1 GiB 以上の単一読み取りについても、それぞれログに出力します。`0` にするとアラートは無効になります。 |
| `traffic_alert_webhook` | string | — | トラフィックアラートを（ログに加えて）投稿する Discord の webhook です。URL を知っている人は誰でもそのチャンネルに投稿できるため、非公開で管理してください。 |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### サポートへのログ送信 {#sending-logs-to-support}

**Export Logs** をダッシュボードで押すか `zurg support` を実行すると、マスキング済みのログと設定が DMM のサポートサーバー `logs.debridmediamanager.com` に送られ、サポートスレッドに貼るためのコードが表示されます。これを変更する設定はありません。このサーバーに接続できないか、アップロードを拒否された場合は、ファイルは公開ペーストサービスに送られます。その際は次の順番で試されます: `paste.c-net.org`、`temp.sh`、`0x0.st`。ファイアウォールで zurg がアクセスできるホストを制限している場合は、`logs.debridmediamanager.com` を許可してください。

403 を返したホストは、このマシンからのアクセスを拒否したとみなされるため、zurg はそのホストを 24 時間スキップします。`logs.debridmediamanager.com` も対象です。ダッシュボードの **Download Logs** を使うと、マスキング済みの同じファイルを、どこにも送信せずに入手できます。

### 環境変数 {#environment-variables}

`config.yml` には設定が入っています。次の変数も読み込まれます。

| 変数 | 役割 |
|----------|--------------|
| `TOKEN` または `RD_TOKEN`、`MOUNT_PATH` | zurg が `config.yml` を作成する際に、Real-Debrid のトークンとマウント先を設定します。ファイルが作成された後は無視されます。 |
| `PORT` | `port` の値を上書きします。 |
| `PROXY` | `proxy` が空の場合に使われます。 |
| `LOG_LEVEL` | `log_level` が空の場合に使われます。 |
| `GOMEMLIMIT` | `memory_limit_mb` の値を上書きします。 |
| `GITHUB_TOKEN` または `GH_TOKEN` | GitHub CLI でサインインしていない場合に、`zurg update` の GitHub サインインに使われます。詳しくは [cli.md](cli.md) を参照してください。 |
| `OPENSUBTITLES_API_KEY` | 起動時に、IMDb ID がまだないリリースについて、ファイルハッシュを使って OpenSubtitles で IMDb ID を検索します。 |

## 7. ディレクトリとフィルター {#7-directories--filters}

仮想ディレクトリを定義して、柔軟なフィルタールールに基づいてトレントを整理できます。各ディレクトリはマウント内のフォルダとして表示され、そのフィルターに一致するトレントだけが表示されます。

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Shows 内でプロバイダーのファイルを探す {#find-a-provider-file-in-shows}

zurgの通常のダッシュボード認証を使って、この読み取り専用のリクエストを送ってください。

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

40桁の16進数のtorrentハッシュ、設定済みのアカウント名（`provider`、大文字小文字を区別）、そのアカウントの数値の`file_id`を指定してください。TorBoxではファイル番号が0から始まることがあります。統合されたリリースでは、2つのアカウントが異なるファイルに同じ番号を使うことがあります。

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

返された`path`をそのまま使ってください。これはすでにWebDAV用にエスケープされています。現在のリリース名やファイル名の変更、ディレクトリフィルター、`serve_strm_files`が反映されます。このリクエストが参照するのは`shows`という名前のディレクトリだけです。ファイルを開いたり、プロバイダーに接続したりせずに、ローカルのライブラリを読み取ります。再生可否は確認しません。

不正なリクエストは400を返します。アカウント、リリース、または表示されているファイルが見つからない場合は404を返します。直接のファイル対応がない仮想アーカイブの場合も404です。IDに一致する項目が複数あったり、表示名が重複していたりする場合は409を返します。

### ディレクトリのオプション {#directory-options}

| オプション | 型 | デフォルト | 説明 |
|--------|------|---------|-------------|
| `group` | string | ディレクトリ自身の名前 | 同じグループを共有するディレクトリは、各 torrent を奪い合います。torrent は、フィルターが一致する最初のディレクトリに入り、同じグループ内の他のディレクトリには入りません。異なるグループのディレクトリは、それぞれ独自のコピーを受け取ります。リリースの管理ページにある **Assign** は、そのリリースを同じグループ内のこのディレクトリにも追加します。**Unassign** は取り除きます。 |
| `group_order` | int | `0`（`1` として扱われる） | グループ内の優先順位です。小さい値ほど先に処理されます。同順位の場合はディレクトリ名で決まります。 |
| `filters` | list | `[]` | ここに入るものを決めるルールです。torrent は、リスト内の**いずれか**のエントリに一致すると、そのディレクトリに一致します。リストが空または存在しない場合は、すべての torrent に一致します。 |
| `only_show_the_biggest_file` | bool | `false` | 各 torrent の最大のファイルだけを表示し、サンプル、特典、付随ファイルを隠します。 |
| `only_show_files_with_size_lte` | int | `0`（オフ） | このバイト数より大きいファイルを隠します。 |
| `only_show_files_with_size_gte` | int | `0`（オフ） | このバイト数より小さいファイルを隠します。 |
| `rex_shows` | string | `""`（なし） | `rex_url` と併用します。このディレクトリのエピソードを表示する、rex の TV ライブラリのタイトルです。 |
| `rex_movies` | string | `""`（なし） | `rex_url` と併用します。このディレクトリの映画と、rex がエピソードと判別できないファイルを表示する、rex の Movies ライブラリのタイトルです。 |
| `rex_music` | string | `""`（なし） | `rex_url` と併用します。このディレクトリの音声ファイル（`.flac`、`.mp3`、`.m4a`、`.m4b`）を表示する、rex の音楽ライブラリのタイトルです。オーディオブックも含みます。これを設定しない場合、音声ファイルは rex に送られません。 |
| `rex_photos` | string | `""`（なし） | `rex_url` と併用します。このディレクトリのコミックブック（`.cbz`、`.cbr`）を表示する、rex の Photos ライブラリのタイトルです。各コミックは、そのページからなるアルバムとして扱われ、Plex Web ではページをめくりながらスライドショーとして再生されます。Plex for Android では写真ライブラリは表示されません。コミックはマウント上のファイルのままです。 |

zurg で明示的に表示されるよう指定されたファイルは、3 つの表示オプションすべてを無視します。

映画コレクションの場合、すべての映画を表示するには `only_show_the_biggest_file: false` のままにしてください。`true` にすると、特典と同様に小さい映画も意図的に隠されます。rex のフィードも、そのディレクトリと同じ表示ルールに従います。ボックスセットが `__all__` では完全に見えるのに、設定したディレクトリでは不完全に見える場合は、エピソードの検出を変更する前に、これらの表示オプションとフィルター、グループの優先順位を確認してください。torrent が映画コレクションとして正しく認識されていても、タグベースのディレクトリが `movies` より優先されることがあります。

ディレクトリに `rex_music` を設定すると、その音声を同じタイトルの音楽ライブラリに表示できます。各ファイルは、それ自身のタグ（タイトル、アルバム、アルバムアーティスト、日付、トラック番号とディスク番号）によって名前が付けられたトラックになります。タイトルのないファイルは、ファイル名ではなく「Track N」と表示されます。`.m4b` のオーディオブックはチャプターを保持します。まだ何も識別されないため、トラックにはタグに書かれている内容だけが表示されます。オーディオブックプレーヤーで途中から再開できるようにするには、rex でライブラリの詳細設定から「Store track progress」を有効にしてください。

ディレクトリに `rex_shows` や `rex_movies` を設定すると、そのディレクトリは rex 上に独自のライブラリを持ちます。他のディレクトリは Movies と TV Shows に残ります。どちらか一方だけを設定したディレクトリは、残りのファイルを Movies または TV Shows に保持します。変更後は zurg を再起動してください。rex は、すでに表示しているファイルを視聴履歴を含めて新しいライブラリに移動します。Plex で削除したライブラリは削除されたままになり、そのファイルは Add Library で再び追加するまで Movies と TV Shows に戻ります。zurg は起動時に、空のタイトルや `/` を含むディレクトリ名について警告し、そのディレクトリを除外します。rex がライブラリを作成しない場合、zurg は rex の理由を一度だけログに記録します。

コミックブックについては、フィルターで選ばれるディレクトリに `rex_photos` を設定してください。zurg は各コミックのページ一覧をバックグラウンドで一度読み込み、読み込みが完了するとそのページを rex に送ります。Real-Debrid が他のコミックと一緒に 1 つのアーカイブにまとめたコミックは、そのアーカイブの中から読み取られます。アルバムには、リリースフォルダーとコミックファイルと同じ名前が付けられます（`.cbz` を含む）。

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### フィルター条件 {#filter-conditions}

| 条件 | 型 | 説明 |
|-----------|------|-------------|
| `id` | string | トレントの ID。決定的で、同じエントリ内の他の条件は一切考慮されない。 |
| `regex` | string | トレント名がパターンに一致する。 |
| `not_regex` | string | トレント名がパターンに一致しない。 |
| `contains` | string | トレント名にそのテキストが含まれる（大文字小文字を区別しない）。 |
| `contains_strict` | string | トレント名にそのテキストが含まれる（大文字小文字を区別する）。 |
| `not_contains` | string | トレント名にそのテキストが含まれない（大文字小文字を区別しない）。 |
| `not_contains_strict` | string | トレント名にそのテキストが含まれない（大文字小文字を区別する）。 |
| `size_gte` | int | トレントの合計サイズが、この バイト数以上である。 |
| `size_lte` | int | トレントの合計サイズが、この バイト数以下である。 |
| `any_file_inside_regex` | string | トレント内のいずれかのファイルがパターンに一致する。 |
| `any_file_inside_not_regex` | string | トレント内のいずれかのファイルがパターンに一致しない。 |
| `any_file_inside_contains` | string | いずれかのファイルにそのテキストが含まれる（大文字小文字を区別しない）。 |
| `any_file_inside_contains_strict` | string | いずれかのファイルにそのテキストが含まれる（大文字小文字を区別する）。 |
| `any_file_inside_not_contains` | string | いずれかのファイルにそのテキストが含まれない（大文字小文字を区別しない）。 |
| `any_file_inside_not_contains_strict` | string | いずれかのファイルにそのテキストが含まれない（大文字小文字を区別する）。 |
| `any_file_inside_size_gte` | int | いずれかのファイルが、この バイト数以上である。 |
| `any_file_inside_size_lte` | int | いずれかのファイルが、この バイト数以下である。 |
| `added_within_hours` | int | トレントが、この時間数以内に追加された。経過するとディレクトリから 1 分以内に外れる。 |
| `added_within_days` | int | トレントが、この日数以内に追加された。同じ仕組みで外れる。 |
| `added_after` | string | トレントが、この日付以降に追加された。形式は `YYYY-MM-DD` または `YYYY-MM-DD HH:MM`。 |
| `added_before` | string | トレントが、この日付より前に追加された。形式は同じ。`added_after` と組み合わせた場合は、両方を満たす必要がある。 |
| `has_episodes` | bool | エピソードの検出。トレント名またはファイル名にあるシーズン/エピソードの目印や CRC ハッシュ、トレント名にある単独のシーズン番号（`S03`）、エピソード番号（`E06`）、`1x02` 形式の番号、または連番のファイル群。最大のファイルが 2 番目に大きいファイルの 5 倍以上ある場合は、特典付きの映画とみなして除外する。同様に、映画のパックも除外する。具体的には、各動画の名前に含まれる年が異なる場合（括弧内の年は、アップローダーのタグ内の年より優先される）、または 8 GB 以上の動画が 2 本から 10 本あり、名前に年がない場合。 |
| `is_music` | bool | いずれかのファイルの拡張子が `.m3u`、`.mp3`、`.flac`、`.m4a`、`.m4b`。 |
| `has_tag` | string | トレントにこのタグが付いている。ゲートとして働き、このタグがなければエントリ内の他の条件は一切一致しない。 |
| `not_has_tag` | string | トレントにこのタグが付いていない。同じくゲートとして働く。 |
| `tags_match_all` | list | 列挙したタグがすべて存在する（大文字小文字を区別しない）。 |
| `tags_match_any` | list | 列挙したタグのうち、少なくとも 1 つが存在する。 |
| `tags_missing_all` | list | 列挙したタグがどれも存在しない。 |
| `tags_missing_any` | list | 列挙したタグのうち、少なくとも 1 つが存在しない。 |
| `provider` | string | このリリースを、providers ブロックでその `name` により指定されたこのアカウントが保有している。一致ではなくゲートであり、他の条件と組み合わせると両方を満たす必要がある。単独で使うと、アカウント全体がディレクトリに入る。 |
| `not_provider` | string | このリリースを保有しているアカウントの中に、このアカウントが含まれない。同じくゲートとして働く。 |
| `and` | list | ネストされたすべての条件に一致する必要がある。 |
| `or` | list | ネストされた条件のうち、少なくとも 1 つに一致する必要がある。 |

タグはメディア解析から得られます。完全な一覧は [tags.md](tags.md) を参照してください。

パターンは `/expression/flags` の形式で書きます。フラグには `i`（大文字小文字を区別しない）、`m`（複数行）、`s`（ドットが改行にも一致する）、`x`（拡張）のいずれかを指定できます。スラッシュで囲まれていない値は、そのまま Go の正規表現としてコンパイルされます。

1 つのフィルターエントリ内のすべての条件を満たす必要があります。たとえば `has_episodes: true` と `tags_match_any: [zurg_aud_cze]` を同じエントリに書くと、チェコ語音声の番組だけが一致します。いずれか 1 つで十分な場合は、別々のエントリとして書くか、`or:` ブロックを使ってください。例外は `id` です。`id` を含むエントリは、他の条件に関係なくそのトレントに一致します（`provider` と `not_provider` を除く）。そのため `id` には専用のエントリを用意してください。明示的な `and:` ブロックは、1 つのエントリと同じ意味になり、長くなる場合に読みやすくなります。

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

### アカウントごとのディレクトリ {#per-account-directories}

`__all__` と並んで、設定されたアカウントごとに、アカウント名を付けた専用のディレクトリができます。`__realdebrid__`、`__torbox__`、`__alldebrid__`、`__nzb__` がそれです。これらは設定するものではなく、アカウントが存在するために現れ、アカウントを削除すると消えます。

アカウントが1つだけ設定されている場合、そのディレクトリの中身は `__all__` とまったく同じになります。そのため、マウントのトップレベルの一覧からは除外されています。除外しないと、スキャナーや `find` がマウント全体を歩く際にライブラリを2回読んでしまうからです。rclone のマウントでは、このディレクトリはまったく表示されなくなるので、メディアライブラリは `__all__` に向けてください。WebDAV や HTTP で直接このパスにアクセスすることは引き続き可能です。

各ディレクトリには、そのアカウントが持っているものがすべて入ります。さらに、フィルタ済みのディレクトリとは違い、読み込み先の決定にも使われます。2つのアカウントが持っているリリースは、ライブラリ上では1つのエントリです。この仕組みがなければ、そのコピーはすべて `providers` ブロックで最初に来るアカウントからストリーミングされてしまいます。

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

このピン留めは、指定したアカウント以外を単に優先度を下げるのではなく、除外します。黙って別のアカウントに切り替わることはありません。TorBox がファイルを提供できなければ、`__torbox__` 配下の読み込みは失敗します。Real-Debrid のデータが黙って返されることはありません。マウント内の他の場所での読み込みには影響がなく、通常どおりフェイルオーバーします。

アカウントごとに保持する内容が同一でないことから、次の2点が生じます。

- ディレクトリには、そのアカウントが実際に持っているファイルだけが表示されます。Real-Debrid では完全に揃っているリリースの一部だけを TorBox がダウンロードしている場合、`__torbox__` には一部分だけが表示されます。
- 壊れているかどうかは、アカウントごとに判定されます。Real-Debrid では無効でも TorBox では正常なファイルは、`__realdebrid__` では 404 になりますが、`__torbox__` では再生できます。マウントの他の場所では、そのファイルは引き続き配信されます。

ディレクトリ名は、アカウントの `name` にちなんで付けられます。`name` は既定で `type` になります。同じサービスで2つのアカウントを使う場合は、名前を別々に（`rd-main`、`rd-backup` のように）つける必要があり、それぞれにディレクトリが作られます。Usenet バックエンドの既定の `name` は `nzb` なので、`__nzb__` として表示されます。`__usenet__` として参照したい場合は、そのプロバイダーのエントリに `name: usenet` を設定してください。

アカウントの名前は後から変更できます。zurg は、新しい名前の下に同じリリースが並んでいることを認識し、それらを新しいディレクトリへ移動します。古いディレクトリは、古い名前とともに消えます。メディアサーバーがそのディレクトリを読んでいる場合は、名前を変更する前に新しいディレクトリを指すように変更してください。

同じリリースは、それを保持しているすべてのアカウントのディレクトリにも、フィルタ済みのディレクトリにも現れます。そのため、マウント全体ではなくマウントの一部だけをメディアサーバーに向けてください。そうしないと、同じコンテンツを何度もスキャンしてしまいます。

zurg がすでに使用しているディレクトリ名（`all`、`unplayable`、`dump`、`downloads`）と同じ名前のアカウントには、アカウント専用のディレクトリは作られません。その場合、zurg は起動時に警告をログに出力し、既存のディレクトリを置き換えることはしません。

### ローカルのデブリッドカタログ {#local-debrid-catalogs}

各 debrid プロバイダーのエントリーでは、任意の `library` ブロックを指定できます:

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

`source` のデフォルトは `provider` です。`local` を指定すると、ポータブルな `.zurgtorrent` ファイルがライブラリのメンバーシップを管理し、再生にはこのアカウントの認証情報を使います。`path` のデフォルトは `torrents/<resolved-account-name>` で、必ず `torrents/` の下に置く必要があります。zurg はこのフォルダーを自動では作成しません。自分で作成してください。そうすることで、共有フォルダーがマウントされていない場合に、空のライブラリとして扱われるのではなく、マウントされるまで待機します。同じソースディレクトリを、有効な2つのアカウントに割り当てることはできません。NZB プロバイダーは、既存の `nzbs/` ライブラリをそのまま使い続けます。

この例では、2つの RD トークンが `torrents/rd-local/` にある1つのカタログを共有しています。2つ目のトークンにはプロバイダーエントリーもディレクトリも必要ありません。また、その torrent ライブラリはインポートされません。`download_tokens` の帯域幅フォールバック動作はそのまま維持され、すべてのダウンロードを2つ目のトークンに強制するものではありません。逆に、2つの別々の local プロバイダーエントリーを作成すると、たとえ両方が Real-Debrid であっても、それぞれ異なるカタログディレクトリを持てます。認証情報は設定ファイルに保持され、ポータブルファイルにエクスポートされることは決してありません。

オフラインでのエクスポート、`dump/` からの移行、共有の仕組み、再生の制限については、[ポータブルライブラリ](../guides/local-libraries.md)を参照してください。

#### オンラインアカウントをローカルライブラリへオフロードする {#offloading-an-online-account-into-a-local-library}

自分でカタログを持っている Real-Debrid または AllDebrid アカウント（`source` がない、または `source: provider` のもの）は、完成したリリースをローカルライブラリに移動し、アカウントから削除できます。これでスロットが空きます:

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

| Key | Default | 意味 |
|---|---|---|
| `library.offload_to` | none | 同じ種類の、有効になっている `source: local` エントリーの名前。受け付けるのは `realdebrid` と `alldebrid` のアカウントだけです。これらのアカウントのリンクだけが、torrent を削除した後も使い続けられるためです。アカウント自身の名前は指定できません。 |
| `library.offload_after_mins` | `30` | リリースが自動で移動されるまでに、アカウント上で完成している状態が続いている必要がある時間です。zurg が完成を最初に確認した時点から数えるため、再起動すると待ち時間は最初からやり直しになります。`offload_to` が必要です。 |

リリースが移動されるのは、次の条件をすべて満たしたときだけです。すべてのファイルに、ほかのアカウントが引き換えられるリンクがあること。修復もダウンロードもされていないこと。qBittorrent エンドポイントの Sonarr や Radarr のジョブに、まだ一覧されていないこと。そして、移動してもフォルダー名と、そのリリースが入っているすべてのディレクトリが保たれること。フォルダーは元の場所に残ったままで、メディアサーバーのスキャンも開始されません。ダッシュボードのリリースページからは、`offload_to` の有無にかかわらず、1 つのリリースを手動で移動できます。手順の順番、どこかの手順が失敗したときの動き、共有トークンでのローカル再生がどう守られるかについては、[ポータブルライブラリ](../guides/local-libraries.md#offload-an-online-account-into-a-local-library) を参照してください。
