# スポンサーシップで得られるもの {#what-a-sponsorship-gives-you}

DMM と rex は無料です。スポンサーシップが、ホスティングと開発(zurg を含む)の費用を支えて、無料で使えるようにしています。このページでは、すべての特典と、その設定方法を紹介します。

[gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになってください。そこにサインインすると、DMM の API キーが表示されます。**Open DMM with this key** を押すと、そのブラウザで DMM にこのキーがリンクされます。キーを求めてくる他のサービスにも、同じキーを入力してください。パスワードと同じ働きをするため、他人に知られないよう秘密にしてください。

特典はスポンサーシップに連動しています。スポンサーシップが終わると、DMM は次のリクエストから特典を止めます。すでにインストールした Jellyfin や Emby のプラグインは引き続き動きますが、新しいダウンロードや更新はできなくなります。gatekeeper は次回のチェックで zurg へのアクセスと Discord のロールを取り消します。**Reset key** を押すと、古いキーがすべての場所で一斉に無効になります。

## zurg

| 提供内容 | 場所 |
|---|---|
| すべてのプロバイダーと Usenet を含む毎晩のビルド、および Docker イメージ | GitHub の招待を承諾した後に [zurg のセットアップ](../zurg/setup/index.md) |
| zurg+rex の Android アプリの実行、スマートフォン上の Plex サーバー (zurg 2.0 スポンサー向けアクセス。アプリ本体は無料ダウンロード) | GitHub の招待を承諾した後に [Android ガイド](../zurg/guides/android.md) |
| zurg の完全なソースコード | GitHub 上のプライベートリポジトリ |
| rex と Plex 向けに名前が付けられたすべてのリリース | [zurg の設定](../zurg/reference/config.md) の `dmm_api_key` |
| 先にファイルを読まなくても DMM のメディア詳細が分かり、リリースを追加する前に言語チェックも行われる | `dmm_api_key` のみ |
| 有効にすると `__magic__` フォルダーが自動で整理される | [\_\_magic\_\_](../zurg/guides/magic.md) |
| zurg が取得する DMM の Wanted リスト | [DMM の Wanted リスト](../zurg/guides/dmm-wanted.md) |
| 自分のインデクサーがない場合に検索される DMM の Usenet およびトレントインデクサー | `dmm_api_key` に加え、Usenet プロバイダーまたはトレントを追加できる debrid アカウント |
| 各タイトルの原語に基づいて選ばれるリリース | [音声と字幕の言語](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) の `original` |
| どのインデクサーにもない Wanted の映画は、公式の YouTube アップロードからストリーミング | [YouTube から映画をストリーミングする](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

`dmm_api_key` の機能には zurg の毎晩のビルドが必要です。無料で公開されているビルドにはこれらの機能は含まれていません。

## DMM

| 得られるもの | 場所 |
|---|---|
| zurg が新しいエピソードとアップグレードを取得する Wanted リスト。DMM または Kodi、Trakt、MDBList、TMDB、Simkl のリスト、または Radarr か Sonarr のバックアップから追加できます | [DMM の Wanted リスト](../zurg/guides/dmm-wanted.md) |
| Seerr、Overseerr、Jellyseerr からのリクエストが Wanted リストに入ります | [DMM 経由の Seerr](../dmm/seerr.md) |
| 映画や番組のページにある Easynews の結果を、ワンクリックで zurg に送れます | DMM の映画や番組のページにある Easynews の結果 |
| Usenet 用の Newznab インデクサーとしての DMM | DMM の [Newznab ページ](https://debridmediamanager.com/newznab) |
| Real-Debrid、AllDebrid、Debrid-Link、TorBox、Premiumize、Offcloud 向けの、キャッシュ済みのみのフィードを持つ Torznab インデクサーとしての DMM | DMM の [Torznab ページ](https://debridmediamanager.com/torznab)。TorBox、Premiumize、Offcloud では、リンクしたサービスのキーも必要です |
| debrid と Usenet のライブラリ向けの Jellyfin プラグイン 7 種、マウントなしの debrid ライブラリ向けの Emby プラグイン 6 種 | DMM の [Jellyfin](https://debridmediamanager.com/jellyfin) と [Emby](https://debridmediamanager.com/emby) のページ |
| Stremio Cast と Kodi で、作品ごとに 5 つではなく 10 個の他のストリーム | Real-Debrid、TorBox、AllDebrid は DMM の Settings。その他は各プロバイダーの Cast ページ |
| NZB のアップロードを優先し、Usenet を 1 日 300 GB ではなく 2 TB まで使えます | DMM の Usenet タブ |
| Sonarr と Radarr にも同じ優先度と枠が適用されます | API Key に、Real-Debrid トークンの後ろに DMM の API キーを入れます（DMM の [SABnzbd ページ](https://debridmediamanager.com/sabnzbd) に記載の通り）。Password は空のままにします |
| torrent を Real-Debrid に 1 件ではなく一度に 3 件アップロードできます | DMM の検索結果とライブラリにあるアップロードボタン |
| DMM の Wanted に追加し、Kodi 内に Wanted フォルダーを作成 | DMM の [Kodi ページ](https://debridmediamanager.com/kodi) で Kodi をペアリング |
| リリース名、キャッシュ確認、メディア詳細、メタデータ用の DMM API | [API docs](https://debridmediamanager.com/api-docs) |

## rex

rex は無料で、スポンサーシップも不要です。Android でも使えます。[Android 版 rex](../rex/android.md) を使うと、スマホや TV ボックスで rex とそのアドオンを動かせます。スポンサーは、上の表にある zurg+rex も使えます。これは、debrid や Usenet のライブラリをデバイス上の rex につなぐものです。キーがあれば、[rex-stremio](../rex/stremio.md) が DMM がすでにプローブ情報を持っているトレントのdebrid ストリームを追加します。各トレントを個別にプローブする代わりに、数秒で済みます。キーは rex-stremio の **DMM** 欄に貼り付けてください。オフにしない限り、トレントファイルのプローブ結果は DMM と共有されます。

## ヘルプ {#help}

| 得られるもの | 場所 |
|---|---|
| 作業の様子を見守りながら、自分のターミナルで zurg と rex の無料リモートサポートを受けられます | [ヘルプの入手方法](remote-help.md) |
| Discord での Sponsor ロール | gatekeeper で Discord を接続 |

## お金を払わずに手に入れる {#earn-it-without-paying}

DMM の[リクエストボード](https://debridmediamanager.com/requests)でリクエストに応えてください。10件ごとに、上記の DMM 特典が7日分もらえます。同じ人への対応は1日1回だけカウントされます。無料 gatekeeper アカウントのキーをボードに紐付けると、特典を受け取れます。

獲得した期間で開けるのは、上記の DMM テーブルだけです。zurg のナイトリービルド、ソースコード、Discord ロール、リモートサポート、Android アプリは対象外で、有料のスポンサーシップが必要です。`dmm_api_key` の機能にもナイトリービルドが必要です。

困ったときは、[Discord](https://discord.com/invite/7u4YjMThXP) の **dmm-support** フォーラムで聞いてください。
