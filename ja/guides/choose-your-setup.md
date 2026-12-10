# どの構成を使えばいいですか？ {#which-setup-should-i-use}

**[インタラクティブなアンケートで自分に合ったセットアップを探す](https://debridmediamanager.com/choose-your-setup)**。プレイヤーのアカウントやホスティングについていくつか質問に答えてください。ルート、必要なもの、セットアップのリンクが表示されます。ログインは不要です。

名前の意味がわからない場合は、[各パーツの役割](glossary.md)で一行ずつ説明しています。

**まず、視聴に使うアプリから決めましょう。** すべてのパーツが必要なわけではありません。DMM はリリースを選ぶのを手伝います。プロバイダーがファイルを用意します。zurg はそれを共有ライブラリにまとめられます。rex は Plex 系アプリにライブラリを見せます。一部のルートでは、いくつかのパーツを省きます。

この図は **2026年11月10日** に確認した、対応済みのルートを扱っています。手順を一つ減らす外部の代替手段も含みます。サードパーティのアドオンやデバイスは、動作が異なる場合があります。リンク先のガイドと、そこに書かれた検証済みの制限に従ってください。

## 今使っているものから選ぶ {#pick-by-what-you-already-use}

スマートフォンでは、表を横にスワイプするとすべての列を表示できる。

| 次のような場合… | この方法を選ぶ | 選ぶ理由 | 負担になること |
|---|---|---|---|
| Stremio または Nuvio と debrid または Easynews のアカウントがあり、サーバーを管理したくない | **[DMM Cast](../dmm/stremio.md) → Stremio または Nuvio**、または既存のストリームアドオン | zurg、rex、メディアサーバーを動かさずに、アカウント経由で視聴できる | アドオンとプロバイダーが再生可能なストリームを提供する必要がある。再生はデバイスが行う |
| Kodi と debrid、Easynews、または TorBox Pro のアカウントがある | **DMM の Kodi アドオン → 自分のアカウント** | Kodi の中で閲覧、検索、再生ができる。スマートフォンからペアリングできる。アドオンの TorBox ライブラリには、ホストされた NZB のダウンロードも含まれる | 再生は Kodi が行う。スポンサーの Wanted リストのリクエストを処理するには、依然として zurg が必要 |
| 普段使っているプレーヤーで 1 本の映画を見たい | **DMM Watch → 外部プレーヤー** | ライブラリサーバーが不要 | 対応プレーヤーをインストールし、そのプレーヤーで再生できるファイルを選ぶ |
| Infuse、Kodi、またはその他の WebDAV プレーヤーを使いたい | ホストなしの **プロバイダー WebDAV**。ホストを常時稼働できる場合は **zurg → WebDAV プレーヤー** | Plex、Jellyfin、Emby、rex を使わずに、クラウドライブラリを閲覧できる | Real-Debrid、AllDebrid、Premiumize、TorBox、Debrid-Link は、それぞれ独自のフォルダー構成で独自の WebDAV を提供する。Offcloud には WebDAV がないため zurg が必要。zurg は、視聴中ずっと稼働しているホストを必要とする |
| Kodi、または `.strm` ファイルを読み込むその他のプレーヤーを使いたい | **[zurg → STRM エクスポート](../zurg/reference/config.md#streaming-mode) → 対応プレーヤー** | ファイルシステムをマウントせずに、ストリーム URL 経由でクラウドライブラリを読み込める | zurg を到達可能な `base_url` で稼働させ、エクスポートされた `strm/` ディレクトリをプレーヤーと共有する。debrid の再生はプロバイダーにリダイレクトされる。IP とトークンのルールは、リンク先の設定で確認する |
| すでに動作している Plex Media Server がある | **zurg → マウントされたフォルダー → Plex Media Server → Plex アプリ** | サーバー、そのライブラリ、既存のワークフローを維持できる | zurg とファイルシステムのマウントをサーバーと並行して動かす。スキャンはリモートファイルを読み取る |
| Plex アプリは使いたいが、マウントしたライブラリの管理はしたくない | **zurg → rex → Plex アプリ** | マウントも Plex Media Server も使わず、zurg が rex にライブラリを供給する | 両方のサービスを稼働させたままにする。rex のアプリ互換性とアカウントの案内を確認する |
| Stremio アドオンは使いたいが、Plex アプリを優先したい | **アドオン → rex-stremio → rex → Plex アプリ** | アドオンのカタログを Plex ライブラリに変換できる。zurg は任意 | rex と rex-stremio を稼働させる。ストリームアドオンは、生の torrent ではなく再生可能な URL を返す必要がある |
| プレーヤーがライブラリにアクセスする手段として Jellyfin を使っている | **Jellyfin 内のプロバイダープラグイン → 対応クライアント** | 別の zurg サービスやマウントが不要 | Jellyfin 12 と対応するプラグイン。プラグインにはそれぞれアーカイブの制限がある |
| プレーヤーがライブラリにアクセスする手段として Emby を使っている | **Emby 内のプロバイダープラグイン → 対応クライアント** | 既存の Emby サーバー内ですべてを完結できる | 対応している Emby のバージョンを使う。これら 6 つのプラグインは debrid に対応しており、直接の Usenet には対応していない |
| Jellyfin または Emby を使いつつ、独自のファイルシステムや WebDAV アクセスが必要な利用者もいる | **zurg → マウント → Jellyfin/Emby** | 1 つのライブラリで複数の利用者に対応できる | マウントとサーバーのパスを管理する。ほかの利用者は zurg に直接接続できる |
| NZB ファイル、自分の Usenet アカウント、Jellyfin を使いたい | **Jellyfin 内の NZB プラグイン → 対応クライアント** | 別の zurg サービスなしで NZB をストリーミングできる | NNTP へのアクセスと対応する Jellyfin のバージョン。このプラグインは圧縮・暗号化されたアーカイブメンバーを除外し、PAR2 による修復は行わない |
| SMB 共有を読み取るハードウェアプレーヤーを使いたい | **zurg → マウント → ホストの SMB 共有 → プレーヤー** | プレーヤーのネイティブなファイルブラウザーと再生機能を維持できる | SMB はホストが提供する。zurg 自体が提供するのは WebDAV であり、SMB サーバーではない |
| 自分の Usenet アカウントと Stremio を使いたい | **Newznab インデクサー → zurg の Stremio アドオン → Stremio** | 再生時に検索し、自分のニュースアカウント経由でストリーミングできる | 稼働中の zurg、インデクサーへのアクセス、NNTP の認証情報。別のデバイスから使うには、到達可能な HTTPS のアドオンアドレスが必要 |
| 別のコンピューターを使わず、Android/Google TV デバイスだけで使いたい | **Android 上の zurg+rex → そのデバイス上のプレーヤー、またはそのデバイスと自宅周辺で使う Plex アプリ** | Android デバイス上で zurg と rex を動かし、スマートフォンや TV ボックス上の自分の Plex サーバーで、その画面と自宅周辺の Plex アプリを使える | スポンサーアクセス、サイドロード、バックグラウンド動作。Usenet には 64 ビット版 Android が必要。TorBox のホストされた NZB は Android では利用できない |
| Android/Google TV デバイスで Stremio アドオン、YouTube、Spotify、または NAS 上のファイルを使いたい | **Android 向け rex → そのデバイスと自宅周辺で使う Plex アプリ** | rex とそのアドオンをデバイス上で動かせる。無料で、コンピューターは不要 | サイドロードとバックグラウンド動作。ストリームアドオンは、生の torrent ではなく再生可能な URL を返す必要がある。NAS 上のファイルには、自分で作成するアドオンが必要。debrid と Usenet のライブラリを使うスポンサーは、zurg+rex を使う（上の行） |
| ファイルがすでにディスクや NAS にある | **既存のメディアサーバーまたはネットワークプレーヤー**。rex を使いたい場合は **HTTP ソース → rex** | 所有しているファイルをそのまま使える。debrid や Usenet のアカウントは不要 | rex には、フィード API で送信されるメタデータと、ファイルへの HTTP アクセスが必要。フィードの生成元とファイルサーバーは別々でもよい。rex はディスクをスキャンしない |
| ストリーミング可能な HTTP メディア、または自分の HTTP サーバーを使いたい | **HTTP ソース + rex フィード → rex → Plex アプリ**、または対応プレーヤーに直接接続 | debrid や zurg なしで既存のソースを使える | rex には、識別情報とメディアの詳細を送信するフィード生成元が必要。URL だけではそのメタデータは得られない |

ここから始める: [DMM Cast](https://debridmediamanager.com/stremio/) · [Kodi](https://debridmediamanager.com/kodi) · [DMM Settings](https://debridmediamanager.com/settings) · [zurg setup](../zurg/setup/index.md) · [rex と zurg の併用](../rex/with-zurg.md) · [rex with Stremio addons](../rex/stremio.md) · [Jellyfin plugins](https://debridmediamanager.com/jellyfin) · [Emby plugins](https://debridmediamanager.com/emby) · [zurg's Stremio addon](../zurg/guides/stremio.md) · [zurg+rex on Android](../zurg/guides/android.md) · [Android 版 rex](../rex/android.md) · [rex with any source](../rex/any-source.md).

Cast のリンクは Real-Debrid から始まる。[TorBox](https://debridmediamanager.com/stremio-torbox/)、[AllDebrid](https://debridmediamanager.com/stremio-alldebrid/)、[Premiumize](https://debridmediamanager.com/stremio-premiumize/)、[Offcloud](https://debridmediamanager.com/stremio-offcloud/)、[Debrid-Link](https://debridmediamanager.com/stremio-debridlink/)、[Easynews](https://debridmediamanager.com/stremio-easynews/) のアカウントを使う場合は、それぞれのセットアップページを使う。ここでの Cast は **DMM アドオン** を指し、Chromecast や画面のミラーリングのことではない。Nuvio も同じアドオンを使う。Cast ページのアドオンリンクを Nuvio に貼り付ければよい。

## 再生の全体像 {#the-playback-map}

矢印は「ライブラリまたは再生可能なストリームを提供する先」を意味します。パケットのルーティング図ではありません。ルートによっては、プレーヤーがプロバイダーから直接取得することもあれば、サーバーがデータを中継することもあります。

[再生マップを全画面で開く](../assets/setup-routes/playback.svg)と、拡大表示や保存ができます。

```mermaid
flowchart TD
    A[Debrid account] --> B[DMM Cast]
    E[Easynews account] --> B
    B --> C[Stremio]
    A --> K[DMM Kodi addon]
    E --> K
    K --> KD[Kodi]
    A --> D[Provider WebDAV, when offered]
    D --> W[WebDAV or SMB player]
    D --> KD
    A --> V[DMM Watch]
    E --> V
    V --> F[External player]
    A --> Z[zurg]
    N[Own Usenet account] --> Z
    T2[TorBox hosted NZBs] --> Z
    T2 --> TC[TorBox Cast]
    TC --> C
    T2 --> K
    Z --> W[WebDAV or SMB player]
    Z --> F
    Z --> KD
    Z --> ZA[Stremio NZB search addon]
    ZA --> C
    Z --> M[Filesystem mount]
    M --> SMB[Host SMB share]
    SMB --> W
    M --> S[Plex Media Server, Jellyfin or Emby]
    S --> P[Compatible server clients]
    Z --> R[rex]
    T[Stremio catalogs and URL stream addons] --> X[rex-stremio]
    X --> R
    H[Other HTTP source with rex feed] --> R
    R --> Q[Plex apps]
```

Stremio の NZB 検索ルートには、`nzb` アカウント（TorBox がすでに保持しているリリースの場合は `torbox_nzb`）と Newznab インデクサーが必要です。TorBox でホストされている NZB は、zurg を使わなくても TorBox Cast または Kodi アドオン経由で再生できます。マウントから SMB へのルートには、ホスト側で別途設定した共有フォルダーが必要です。

ほかに、分けて考えておきたい小さなルートが2つあります。

[プラグインマップを全画面で開く](../assets/setup-routes/plugins.svg)。

```mermaid
flowchart LR
    D[Debrid account] --> J[Plugin inside Jellyfin or Emby]
    J --> A[Compatible server clients]
    U[NZBs and own news account] --> N[NZB plugin inside Jellyfin]
    N --> F[Compatible Jellyfin clients]
```

プラグインは別々の連携機能です。プラグイン名に含まれる「zurg」は、zurg アプリケーションを実行しなければならないという意味では **ありません**。また、同じ機能が使えることも保証されません。TorBox プラグインのトレントライブラリは、zurg のホスト型 NZB バックエンドとは別物です。

## ファイルの取得元を選ぶ {#choose-where-the-files-come-from}

**インデクサー**はリリースを探します。**torrent または NZB** は、そのリリースをどう取得するかを説明します。**プロバイダー**が実際のデータ（バイト列）を提供します。**プレーヤー**がそれをデコードします。どれか1つにアクセスできても、他のものまで使えるわけではありません。

| 入力 | 動画を取得・配信するのは？ | 必要なもの | 役立つ場面 |
|---|---|---|---|
| キャッシュ済みの torrent、magnet、torrent ファイル | あなたの debrid プロバイダー | 選んだ連携に対応したアカウント | 目的のリリースがすでに利用可能な場合、待ち時間が最も短いことが多いです |
| キャッシュされていない torrent | debrid プロバイダーが先にダウンロードします | torrent を受け付けるアカウント、利用可能なソース、制限内の空き容量 | 見たいリリースがキャッシュされていない場合。待ち時間が発生し、失敗することもあります |
| NZB（自分のニュースアカウントを使用） | zurg の **direct Usenet** バックエンド、または Jellyfin の NZB プラグインが、必要に応じて記事を読み込みます | NZB、NNTP アクセス、選んだ連携。検索したい場合はインデクサーへのアクセス | プロバイダーやバックボーンを選び、予備のアカウントを使い、動画全体をローカルに保存しないようにします |
| NZB（TorBox のホスティングサービスを使用） | **TorBox が取得と修復を行い**、完成したファイルを配信します | TorBox Pro。DMM または zurg の **TorBox hosted NZB** バックエンドから送信 | ニュースサーバーの認証情報やローカルでのデコードを管理せずに NZB を使いたい場合 |
| DMM の Usenet 結果を Real-Debrid に送信 | DMM のホスト型転送サービスが取得し、**あなたの Real-Debrid ライブラリ**に渡します | Real-Debrid と、利用可能な DMM 転送枠 | すでに RD で視聴していて、そのリリースをそこに入れたい場合。個人の NNTP アカウントは不要です |
| Easynews の検索結果 | Easynews が直接 HTTP のダウンロード/ストリームを配信します | 自分の Easynews アカウント | NZB ライブラリを作らずに、DMM から視聴や Cast をする場合、または Easynews の Cast/Kodi ルートを使う場合 |
| 直接の HTTP(S) ダウンロードリンク | 対応するプレーヤーや HTTP ソース、またはそのダウンロードに対応するプロバイダー | 実際のメディア URL へのアクセス。そこでインポートや unrestrict をする場合は適切なプロバイダーアカウント | torrent や NZB ではなく、すでにファイルの URL を持っている場合 |
| ディスクや NAS 上のファイル | ファイル／メディアサーバー | ローカルストレージと、それに接続できるプレーヤー | オフラインで所有しているファイル、ホームビデオ、既存のコレクションを残したい場合 |

zurg は **Real-Debrid、AllDebrid、TorBox、Premiumize、Offcloud、Debrid-Link** に対応しています。1つのライブラリに複数のアカウントを組み合わせられます。ただし、キャッシュ、利用上限、ファイルの利用可能性はプロバイダーごとに異なります。キャッシュ済みのバッジは目安であり、再生が保証されるわけではありません。詳しくは [プロバイダー](../zurg/providers/index.md) を参照してください。

### 「Usenetアカウントなしのusenet」：どのルートを使う？ {#usenet-without-a-usenet-account-which-route}

[Usenetの図を原寸で開く](../assets/setup-routes/usenet.svg)

```mermaid
flowchart TD
    N[NZB or Usenet search result] --> O{Who fetches it?}
    O --> A[Your news accounts]
    A --> J[Jellyfin NZB plugin]
    J --> F[Compatible Jellyfin clients]
    A --> Z[zurg direct Usenet]
    Z --> V[Your chosen zurg playback route]
    O --> T[TorBox Pro hosted Usenet]
    T --> B[TorBox completed files]
    B --> C[DMM TorBox Cast, the Kodi addon or zurg hosted NZB library]
    O --> D[DMM hosted transfer]
    D --> R[Your Real-Debrid library]
    R --> P[Your chosen RD playback route]
```

**TorBox hosted NZBs を選ぶ**と、ダウンロードと修復はTorBoxが行います。DMMはNZBをTorBoxに送ります。現在のzurgのnightlyでは、プロバイダータイプ`torbox_nzb`を使い、watch directoryとSABnzbdインターフェースから取得したNZBを受け付けます。[TorBox でホストされている Usenet](../zurg/providers/torbox-nzb.md)にzurgの設定方法があります。キャッシュにない場合は、再生の前にダウンロードが完了している必要があります。ダウンロードはtorrentとスロットを共有します。保存されたファイルは期限切れになることがあり、zurgは期限切れのリリースを再取得することを保証しません。別の取得に備えて、NZBは保存しておいてください。

**直接のUsenetを選ぶ**と、自分のニュースアカウント（フォールバックやブロックのアカウントを含む）を通してzurgに読み込ませられます。これは、NNTPの認証情報とともに`nzb`を使います。TorBoxのニュースサーバーのログインもここに含まれます。TorBox hosted NZBsとは別物です。[TorBox NNTP](../zurg/providers/torbox-news-server.md)と[その料金プラン](https://torbox.app/pricing)を参照してください。

**1つのzurgインスタンスは`nzb`か`torbox_nzb`のどちらか一方を使います。** どちらもNZBのwatch directoryを占有します。両方を使うなら、インスタンスと作業ディレクトリを分けて別々に実行してください。両方で`dmm_api_key`を設定している場合は、[片方の`dmm-wanted`ソースをオフにしてください](../zurg/guides/dmm-wanted.md#two-zurgs-on-one-key)。そうしないと、すべてのWantedタイトルが2回取得されてしまいます。どちらのオプションも、torrentプロバイダーと併用できます。zurgのStremioアドオンは、選んだリリースを、そのインスタンスが持つNZBアカウントに送信します。`torbox_nzb`の場合、TorBoxがすでに保持しているリリースだけが、アドオンの待機時間内に開始されます。しかも、ほかのNZBの投稿が待機中でないときに限られます。

**DMM → Real-Debridを選ぶ**と、リリースをReal-Debridのライブラリに入れられます。これはキューと割り当て量のあるホスト型の転送です。キャッシュにないジョブには時間がかかります。Real-Debridやほかのdebridプロバイダーに、ネイティブのNNTPサポートが追加されるわけではありません。DMMの結果と[転送ページ](https://debridmediamanager.com/transfers)で進行状況を確認できます。

Easynewsでは、**Watch**と**Cast**でそのHTTPファイルを再生し、**Download NZB**でリリースのNZBを保存できます。**Send to zurg**を押すと、そのNZBをスポンサー向けのWantedリストに追加します。これには、設定済みのNZBバックエンドが必要です。DMMにEasynewsのログインをしても、zurgのNZBアカウントは設定されません。

### HTTPリンクの場合は？ {#what-about-http-links}

DMMのTorBoxの**Add**ダイアログは、直接のHTTP(S)リンクをウェブダウンロードとして受け付けます。zurgはそれを`__downloads__`に表示します。ただし、そこにあるアイテムは自動的に識別済みのrexライブラリアイテムになるわけではありません。Real-Debridの無制限ダウンロードも、そこに表示されることがあります。DMM TorBox Castには、完了したウェブおよびUsenetのダウンロードとトレントが含まれます。ウェブページでは、ログイン、期限切れになるURL、DRM、独自のプレーヤーなどの理由で、別の連携が必要になる場合があります。

**rexは、フィードAPIを通じてストリーミング可能なHTTP(S)メディアに対応しています。** [ソースまたはアドオン](../rex/any-source.md)がメディアのアドレスとメタデータを送信します。すると、rexがそれをPlexアプリで利用できるようにします。ファイルサーバーとフィード提供元は別々にすることもできます。zurgやdebridのアカウントは不要です。[rex-stremio](../rex/stremio.md)は、対応しているStremioアドオンでこれを行います。生のマグネットリンクやトレント専用のストリームは動作しません。HLSにはrexのFFmpeg設定が必要です。rexは、ソースが提供するIDをそのまま使います。

## タイトルの追加方法を決める {#decide-how-titles-get-added}

取得と再生は別々の選択です。タイトルのリクエスト方法を変えても、視聴に使うアプリを入れ替える必要はありません。

| タイトルの選び方 | ルート | 使う理由 |
|---|---|---|
| 正確なリリースを選ぶ | DMM の検索/ライブラリ → プロバイダー、または NZB → 選択した NZB バックエンド | エディション、サイズ、リリースを自分で管理できる |
| Want を押す、または Trakt/MDBList のリストに従う | [DMM Wanted](../zurg/guides/dmm-wanted.md) → zurg 取得 | Sonarr/Radarr を動かさずに映画や新エピソードを自動取得できる。スポンサーシップが必要 |
| Seerr/Overseerr/Jellyseerr で家族がリクエストする | [DMM 経由の Seerr](../dmm/seerr.md) → Wanted → zurg、または [zurg の Seerr アダプター](../zurg/guides/acquisition.md) → zurg 取得 | arr サーバーなしで使い慣れたリクエスト UI を使える。スポンサーシップが必要。Seerr は接続先として Plex、Jellyfin、Emby のいずれかのサーバーが必要 |
| すでに Plex のウォッチリストがある | [Plex ウォッチリスト](../zurg/guides/plex-watchlist.md) → zurg 取得 | Plex でタイトルを追加し続けると、zurg が設定済みのインデクサーを検索してくれる |
| Sonarr/Radarr で詳細な監視とクオリティプロファイルを使いたい | DMM またはインデクサー → arr → zurg のダウンロードクライアント インターフェース → ライブラリ | arr の判断とインポートの流れを維持できる。サービスやパス設定は増える |
| 再生ボタンを押したときだけ選びたい | DMM Cast/Kodi、別のストリームアドオン、または zurg の Stremio 検索 | すべてのタイトルを管理ライブラリとして事前に作っておく必要がない |

推奨する DMM + zurg の arr ルートでは、**DMM がインデクサー、zurg がダウンロードクライアント**になります。DMM は [Torznab](https://debridmediamanager.com/torznab) と [Newznab](https://debridmediamanager.com/newznab) を提供しています。どちらも有効なスポンサーシップが必要です。Prowlarr は任意です。zurg は [qBittorrent](../zurg/guides/sonarr-radarr-torrents.md) と [SABnzbd](../zurg/guides/sonarr-radarr.md) のインターフェースを提供します。zurg と並べてダウンローダーアプリを用意する必要はありません。[zurg は arr 向けの検索も行えます](../zurg/guides/sonarr-radarr-fetch.md)。

**完全なローカルコピー**が欲しい場合は、プロバイダーまたは zurg からファイルをダウンロードしてください。プレーヤーのオフラインダウンロード機能や、通常のダウンローダーとディスクライブラリを使うこともできます。クォータを確認したうえで、ネットワークなしで保存済みファイルを再生してください。zurg の仮想ファイル、`.strm` リンク、[ローカル debrid カタログ](../zurg/guides/local-libraries.md)はオフラインコピーではありません。ローカルカタログは記録だけを保存します。再生は引き続きプロバイダーに依存します。

## インストール前に知っておくべきトレードオフ {#the-tradeoffs-that-matter-before-installing}

| 質問 | 選択を変える要素 |
|---|---|
| 別のマシンを起動したままにする必要がありますか？ | ホスト型の Cast/Kodi ルート、プロバイダーの WebDAV、DMM Watch は、自分のサーバーが不要です。zurg、rex、rex-stremio、メディアサーバープラグインは、視聴中にそのホストを動かしておく必要があります。Android デバイスでは、zurg+rex で zurg と rex が動き、rex for Android では rex とそのアドオン（Stremio アドオンを含む）が動きます。rex-stremio とメディアサーバープラグインは、引き続き通常のホストが必要です。レンタルや管理型のホストは運用する主体を変えるだけで、基になるルートは変わりません。 |
| テレビでそのファイルを再生できますか？ | WebDAV やアドオンのルートは、プレーヤーのコーデック、音声、字幕に依存します。zurg はバイト列を配信するだけで、動画のトランスコードは行いません。必要に応じて、適切なハードウェアとサーバー/アプリの機能があれば、Plex Media Server、Jellyfin、Emby、または FFmpeg を使う rex で変換できます。 |
| ディスク容量はどのくらい必要ですか？ | ストリーミングなら、コレクション全体を保存する必要はありません。ただし、データベース、アートワーク、キャッシュ、修復やトランスコード、オフラインダウンロードの作業用に容量を確保してください。「先に全部ダウンロードしない」ことは、ディスクをまったく使わないという意味ではありません。 |
| 通信量の料金は誰が負担しますか？ | プロバイダーの通信量制限は引き続き適用されます。サーバー経由のプロキシでは再生の通信がサーバーを通り、その送信帯域を使います。直接再生の場合は、接続が視聴者側に移ります。ライブラリの解析でもリモートのファイルを読むことがあります。 |
| 外出先でも使えますか？ | ホスト型のアドオンなら、自分のサーバーを公開せずに済みます。自前でホストするサービスには、安全にアクセスできるアドレスが必要です。LAN のアドレスだけでは、外部から接続できません。[rex のリモートアクセス](../rex/any-source.md#use-it-outside-your-home-optional)と[Stremio の HTTPS ガイド](../zurg/guides/stremio.md#installing-it-on-another-device)を参照してください。 |
| 家族が同時に使えますか？ | プロバイダーの IP や同時接続のルール、サーバーの共有の仕組みを確認してください。Real-Debrid の利用は、1 つのパブリック IP に固定しておく必要があります。中央のライブラリが提供したものでも、別の世帯への直接リンクはこの条件に違反することがあります。ダウンロード元を理解しないままリダイレクトを有効にしないでください。 |
| 何に料金を払うのですか？ | プロバイダーの契約、インデクサーへのアクセス、DMM のスポンサー、ホスティング、プレーヤーやサーバーの購入は、それぞれ別に考えてください。DMM の基本的な Web サイトと個人利用の rex は無料です。[Android 版 rex](../rex/android.md) も無料です。zurg+rex は、Android 上の rex に debrid と Usenet のライブラリを接続するもので、スポンサー向けです。最新の zurg nightly と DMM のプラグイン配布はスポンサー特典です。Wanted や DMM のインデクサー API も、スポンサーシップが必要です。rex-stremio はスポンサーシップが不要です。[スポンサー特典の内容](sponsorship.md)で、すべての特典と設定方法を確認できます。 |
| カタログに載っていれば、再生できる保証はありますか？ | いいえ。アドオンのカタログはタイトルを表示しているだけです。クラウド上のファイルは期限切れになることがあり、torrent はソースが見つからないことがあり、Usenet の記事は欠けていることがあります。失敗時の挙動や待ち時間に納得できるルートを選んでください。 |

互換性のあるサーバークライアントとして、サードパーティ製のアプリを使うこともできます。[Infuse は Plex、Emby、Jellyfin に接続できます](https://support.firecore.com/hc/en-us/articles/360006462093-Streaming-from-Plex-Emby-and-Jellyfin)。その場合、別途 zurg のマウントは不要かもしれません。プラグインとクライアントは必ず一緒に確認してください。

Infuse は [WebDAV などのネットワーク共有](https://support.firecore.com/hc/en-us/articles/215090977-Streaming-From-a-Mac-PC-or-NAS)に対応しています。`.strm` ファイルを使うと、Kodi のような互換プレーヤーに URL を渡せます。ただし、あらゆるマウントの代わりになるものではありません。クライアントを確認し、プロキシやフェイルオーバーの挙動が異なることを想定してください。通常の Plex Media Server の設定に `.strm` を使わないでください。

[旧版の無料 zurg リリース](https://github.com/debridmediamanager/zurg-public/releases)もあります。これは Real-Debrid のみに対応し、設定形式も異なります。ここで説明している複数プロバイダーの Usenet や Android のルートは、スポンサー向けの nightly を使います。

**rex には独自の互換性の境界があります。** rex は独立した Plex アプリサーバーです。Plex Media Server でも Plex プラグインでもありません。テスト済みのデバイス、トランスコード、リモート利用、新規アカウントの推奨事項については、[FAQ](../rex/faq.md) を参照してください。従来の Plex サーバーを rex と並べて動かすこともできます。

## ルートを変える可能性のある条件 {#needs-that-can-change-the-route}

| 他に必要なこと… | 選ぶ・確認すること |
|---|---|
| ローカルファイルとクラウドのタイトルを一緒に使う | 今使っている Plex/Jellyfin/Emby サーバーはそのまま使い、マウントまたは対応するプラグインを追加してください。rex は複数のフィードソースをまとめられます。ローカルファイル用の HTTP ソースも使えます。ただし、rex にはそれらのメタデータが引き続き必要です。 |
| 字幕ファイルを自動で用意する | プレーヤーが提供する字幕や、動画に埋め込まれた字幕で足りることもあります。arr のワークフローを使う場合は、[zurg と組み合わせた Bazarr](../zurg/guides/subtitles.md) が仮想ビデオの横にローカルのサイドカーファイルを書き出します。ただし、そのサイドカーファイルは DMM Cast、Kodi アドオン、DMM Watch、zurg の Stremio アドオンには届きません。Kodi には zurg の WebDAV ソースとして届きます。Bazarr を使わなくても、rex には Search Subtitles があります。 |
| サーバーを変えるときの視聴履歴 | 切り替える前に [Plex からの移行](../rex/from-plex.md)と[視聴状況のインポート](../rex/import-watched.md)を読んでください。ソースを変えても、すべてのアプリの履歴が自動で移行されるわけではありません。 |
| 自分のアカウントを持つ人と選択内容を共有する | DMM の hashlist では、リリースの選択内容を共有して、相手が自分のアカウントに追加できます。相手に自分の認証情報を渡すことも、再生をホストすることもありません。サーバーを共有するのは別の方法で、そのサービスの共有ルールやプロバイダーのルールに従う必要があります。 |
| 帯域幅が限られた VPS やリモートホスト | 再生がプロキシされているか、リダイレクトされているかを確認してください。[rex のダイレクトダウンロード設定](../rex/direct-download.md)にオプションの説明があります。リダイレクトすると、ダウンローダーの公開IPが変わり、プロバイダーの URL が露出することがあります。 |

## その他のメディアと既存の構成 {#other-media-and-existing-setups}

- **音楽:** [rex の音楽ソース](../rex/music.md)は Plexamp と対応する Plex アプリに届けられます。ソースは音楽用に設定したアドオンや zurg で用意できます。映画・TV 用のアドオンが音楽も提供しているとは思い込まないでください。[DMM Music](https://debridmediamanager.com/music) は Real-Debrid 専用の概念実証(PoC)で、フル機能の音楽アプリではありません。
- **ライブ TV:** [rex のライブ TV ルート](../rex/live-tv.md)では、対応するアプリでチャンネルとガイドを使えます。rex-stremio のライブチャンネルは、チャンネルのライブラリとして表示されます。これは同じガイドのインターフェースではありません。ソースが利用可能か確認してください。rex は DVR 録画には対応していません。
- **ホームビデオ、録画、写真:** 既存のメディアサーバーを使うか、[自分で管理する rex ソース](../rex/addons.md)を使ってください。後者の例は[ホームビデオのチュートリアル](../rex/addon-home-videos.md)にあります。zurg は、コミックを写真として rex に渡すこともできます。ただし、アプリごとの対応状況は異なります。
- **既存の Kodi/Stremio アドオン:** すでに求める体験が得られているなら、そのまま使い続けてください。DMM は、プレーヤーを置き換えなくてもリリースを選んで管理する場所として使えます。プロバイダー、Usenet、HTTP のアドオン対応はまちまちです。DMM のルートがすべてのアドオンで動く保証はありません。
- **すでに導入済みの別の debrid マウント/ダウンローダー:** 切り替える前に[移行の選択肢](../zurg/migrate/index.md)を確認してください。動いている環境は、存在するというだけで別のレイヤーを追加する必要はありません。
- **開発中のネイティブアプリ:** Usenet TV は、ここで推奨できるような公開済みのアプリストア向けセットアップではありません。Yomu TV は読書・オーディオブック向けの別プロジェクトで、この映画・TV のスタックのルートではありません。どちらも、上記のルートに必要ではありません。

## よくある5つの出発点 {#five-common-starting-points}

1. **「Stremio か Nuvio と RD があります。」** まず DMM Cast から始めてください。共有ライブラリ、自動化、または zurg を必要とする別のコンシューマーがほしい場合にだけ zurg を追加します。
2. **「TorBox Pro があり、その投稿の NZB がほしいです。」** DMM を通して NZB を TorBox に送ります。Stremio や Nuvio で視聴するなら TorBox Cast、Kodi で視聴するなら Kodi アドオン、選んだライブラリやプレーヤーのルートにつなぐなら zurg のホスト型 NZB バックエンドを使います。
3. **「すでに Jellyfin があります。」** まず、使っているプロバイダー用のプラグインから始めてください。共有ファイルシステム、自動化、より広いバックエンド機能が必要になったら、別の zurg を選びます。
4. **「Plex のアプリを使いたく、マウントは不要で、既存のアドオンもそのまま使いたいです。」** rex と一緒に rex-stremio を使います。公開したいものが管理中のdebrid/Usenet ライブラリの場合は、代わりに zurg をソースとして使います。どちらのソースも同じ rex に供給できます。
5. **「ニュースサーバーのアカウントがあり、Sonarr/Radarr を使いたいです。」** DMM Newznab か既存のインデクサー、zurg の NZB/SABnzbd ルート、そして最初の表にある再生ルートを使います。ローカルに永続的なファイルを残したい場合は、通常のダウンローダーを選ぶか、完全なコピーを明示的に保存してください。仮想インポートだけではオフラインのファイルにはなりません。

まだ迷っている場合は、**お使いのデバイスやプレーヤー、既存のアカウント、ホストを常時起動しておけるかどうか、そしてオンデマンド再生と自動ライブラリのどちらを望むか**を教えてください。たいていこの答えでルートが決まります。質問先については [ヘルプの入手方法](remote-help.md) を参照してください。
