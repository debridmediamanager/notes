# zurg+rex の Android と Google TV 向け {#zurgrex-for-android-and-google-tv}

zurg+rexは、スマートフォンで動くPlexサーバーです。zurgがdebridのアカウントとUsenetを取り込み、rexがそれを家庭内のすべてのPlexアプリに配信します。ポスター、シーズン、視聴の進行状況もそのまま表示されます。動作させるのはスマートフォン、タブレット、Android TV、Google TV、Fire TVで、パソコンは必要ありません。

このアプリは無料でダウンロードでき、共有も自由です。ただし動かすには**zurg 2.0のスポンサー権限**が必要で、取得は[gatekeeper](https://gatekeeper.debridmediamanager.com/)からできます。スポンサーではない場合でも、[Android 版 rex](../../rex/android.md)は無料で使え、アドオンが用意したコンテンツを再生できます。

| このアプリ | Plexアプリ内 | その他のPlexアプリ |
|---|---|---|
| ![zurg+rexのステータス画面。ライブラリの準備ができ、rexがPlexにサインインしている様子](../../assets/zurg/android-status.webp) | ![同じスマートフォンから配信されている、Plexアプリ内の『Big Buck Bunny』のページ](../../assets/zurg/android-plex.webp) | ![Plezyアプリで表示した、同じオープンムービーのライブラリ](../../assets/zurg/android-plezy.webp) |

## 始める前に {#before-you-start}

| 必要なもの | 理由 |
|---|---|
| Android 8.0 以降の端末 | スマートフォン、タブレット、Android TV、Google TV、Fire TV のいずれか。Usenet には 64 ビット端末が必要 |
| zurg 2.0 のスポンサー権限と、リンク済みの GitHub アカウント | このアプリは無料だが、エンジン（zurg と rex）はスポンサー向けリリースからダウンロードする。[gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになり、GitHub をリンクする |
| debrid アカウントまたは Usenet アカウント | zurg が取り込む元となるもの。TorBox のホスト型 NZB（`torbox_nzb`）は Android では使えない |
| Plex アカウント | rex は、同じアカウントでサインインしている Plex アプリに表示される。無料アカウントでも十分 |
| DMM の API キー（gatekeeper で取得、任意） | 設定すると、より多くのタイトルで名前やポスターが表示される |

## ステップ 1. ダウンロードする {#step-1-download-it}

デバイスでは、お使いのプロセッサ向けのファイルをダウンロードしてください。サインインは不要で、各リンクは常に最新のナイトリービルドです:

| お使いのデバイス | ダウンロード |
|---|---|
| ほとんどのスマートフォン、タブレット、TVボックス（64ビット） | [zurg-rex-android-arm64-v8a.apk](https://github.com/debridmediamanager/zurg-public/releases/download/android/zurg-rex-android-arm64-v8a.apk) |
| 古い32ビットのスマートフォンとTVスティック | [zurg-rex-android-armeabi-v7a.apk](https://github.com/debridmediamanager/zurg-public/releases/download/android/zurg-rex-android-armeabi-v7a.apk) |
| Chromebookとエミュレータ | [zurg-rex-android-x86_64.apk](https://github.com/debridmediamanager/zurg-public/releases/download/android/zurg-rex-android-x86_64.apk) |

1つのファイルでスマートフォンとTVの両方で動作します。同じファイルは[ダウンロードページ](https://zurg.debridmediamanager.com/ja/download.html#android)にもあります。

## ステップ 2. インストールする {#step-2-install-it}

ダウンロードしたファイルを開き、そのファイルを開いたアプリからのインストールを許可してください。Androidや Play Protect から確認を求められることがあります。

**表示されるもの。** アプリ一覧に **zurg+rex** が表示されます。

## ステップ3. GitHubにサインインしてエンジンをインストール {#step-3-sign-in-to-github-and-install-the-engine}

アプリを開きます。**Welcome to zurg+rex.** と表示されます。

1. **Sign in with GitHub** を押します。アプリにコードが表示されるので、**Open GitHub** を押し、コードを入力して承認してください。sponsor 向けのリリースは非公開のため、GitHub は `repo` へのアクセスを求めます。
2. **エンジンをインストールします。** エンジンとは zurg と rex 本体のことで、アプリとは別のパッケージに入っているため、アプリとは個別に更新されます。**Install** を押してください。Android がインストールの許可を求めてきますので、許可してください。

**表示される内容:** **Add your providers.**

**"This GitHub account has no zurg 2.0 sponsor access yet" と表示される場合:** [gatekeeper](https://gatekeeper.debridmediamanager.com/) で sponsor になり、その GitHub アカウントをリンクしてください。たった今 sponsor になったばかりなら、先に [招待を承諾](https://github.com/debridmediamanager/zurg/invitations) してください。招待は 15 分以内に届きます。その後、もう一度 **Sign in with GitHub** を押してください。

## ステップ4. プロバイダーを追加 {#step-4-add-your-providers}

1. **Add an account** を押して、プロバイダーを選びます。
2. デブリッドのアカウントの場合は、そのトークンを **Provider token** に貼り付けます。Usenet の場合は、**NNTP server**、**Port**、**Username**、**Password**、**Connections** を入力します。
3. **Test account** を押してから、**Add provider** を押します。

アカウントは持っている分だけ追加できます。同じプロバイダーのアカウントが複数ある場合は、**Account name** で区別できます。Usenet アカウントの接続数の上限は、そのアカウントを使っている他のアプリやデバイスも合わせてカウントされます。

## ステップ5. ライブラリを開始 {#step-5-start-your-library}

1. **Phone**、**Tablet**、**TV box**、**TV stick**のいずれかを選びます。小さい方を選ぶと、メモリとキャッシュの使用量が少なくなります。
2. 通知を許可して、アプリがバックグラウンドで動作できるようにします。このデバイスでライブラリを常に配信したい場合は、**Start after reboot**をオンにします。
3. **Start my library**を押します。

**表示される内容。** **Status**に**Ready for your players**と表示され、リリースの件数が数えられます。アカウントのデータが多いと、最初の読み込みに数分かかることがあります。

## ステップ6. Plexにサインイン {#step-6-sign-in-to-plex}

**Status** の **rex for the Plex apps** で **Sign in to Plex** を押します。

- **スマホやタブレットの場合**、ブラウザが Plex のサインインページを開きます。そこでサインインしてください。
- **テレビの場合**、アプリに **On any device, go to plex.tv/link and enter** とコードが表示されます。スマホかパソコンで plex.tv/link を開き、そのコードを入力してください。

Plex アプリにサインインしているのと同じアカウントを使ってください。

**正しく設定できているときの表示。** この端末に Plex がある場合、**Ready for the Plex app** と **Open Plex** ボタンが表示されます。

## ステップ7. Plexアプリで視聴 {#step-7-watch-in-a-plex-app}

同じアカウントでサインインしている Plex アプリを開いてください。この端末でも、テレビでも、別のスマホでも、自宅のパソコンでも構いません。サーバーは、この端末の名前で表示されます。ライブラリ **Debrid Movies** と **Debrid TV** があるはずです。再生を押してください。

rex は、プレイヤーで再生できないものを、端末自身のビデオエンコーダーを使って変換します。

## 名前で他のタイトルを探す {#get-more-titles-named}

**Settings**、**Library** を開き、DMM の API キーを **Dmm api key** 欄に貼り付けて保存します。その後 zurg が DMM に各ファイルの内容を問い合わせます。キーがないと、zurg はリリース名から推測するため、名前やポスターが付くタイトルが少なくなります。

タイトルが間違って見える場合は、Plex アプリでそのタイトルの **⋯** メニューを開き、**Fix Match** を選んで修正できます。

この欄は 2026年11月14日以降の nightly ビルドにあります。それより古いバージョンでは、**Settings** の **Advanced** に `dmm_api_key: YOUR_DMM_API_KEY` を追加してください。同じキーで [DMM のウィッシュリスト](dmm-wanted.md)も読み込めます。

## アドオン {#addons}

アドオンを使うと、ライブラリ以外にも rex で見られるものが増えます。**Addons** を開いてください。Internet Archive のアドオンは最初からインストールされていて、パブリックドメインの映画を追加します。[rex-addons](https://github.com/debridmediamanager/rex-addons) のリポジトリもすでに登録されています。別のリポジトリを追加するには、そのリンクを入力して開き、提供されているアドオンをインストールしてください。

各アドオンは、アクセスできる Web サイトを明示しています。新しいサイトにアクセスするようになったアップデートは、事前に確認を求めます。信頼できる人が提供するアドオンだけをインストールしてください。アカウントが必要なアドオンは、Web サイトで入力するコードを表示します。そこで得られたサインイン情報は、この端末に保存されたままになります。**Log** では、アドオンが最近何をしたかを確認できます。アドオンを削除すると、そのアドオンが追加したタイトルだけが消えます。

## このデバイスの他のプレイヤー {#other-players-on-this-device}

Plex アプリがなくても視聴できます。

- **Library** ではフォルダを参照し、選んだプレイヤーでファイルを再生できます。**More** では別のプレイヤーを開いたり、リリース全体に対する操作を行えます。操作は repair、rename、tags、show all files、delete です。これらはリリース全体に作用し、delete は実行前に確認を求めたうえで、プロバイダーアカウントからリリースを削除します。
- **Files** アプリとドキュメントピッカーには、zurg ルート配下にある同じライブラリが表示されます。Files からプレイヤーを選ぶ前に、一度そのプレイヤーを開いてセットアップを済ませてください。
- VLC、Kodi、Nova などの WebDAV 対応プレイヤーでは、ソースとして `http://127.0.0.1:9999/dav/` を指定します。ポートを変更している場合は、**Status** でアドレスを確認できます。

TV では D-pad と Select で移動し、Back で戻ります。Menu か **More** を押すと、リリースの操作を開けます。テキストフィールドを選択すると入力でき、入力が終わったら Back を押して次に進みます。

## 自宅の他のプレイヤーと共有 {#share-with-other-players-at-home}

Plex アプリが自宅にあるなら、それ以上の設定は要りません。rex は自動で見つけてくれます。別のデバイスにある WebDAV プレーヤーで使うには、**Settings**、**Connection** を開き、**Expose on local network** をオンにしてください。zurg がユーザー名とパスワードを作成し、そのプレーヤーに入力するアドレスを表示します。

信頼できるネットワークでだけ使ってください。パスワードは暗号化されずに送られます。この機能は初期状態ではオフで、自分でオンにしたときだけ有効になります。

## 実行し続ける {#keep-it-running}

- 通知にはサーバーの状態が表示され、**Stop** があります。クイック設定タイルからも開始と停止ができます。
- 一部のスマートフォンは、それでもバックグラウンドのアプリを停止させることがあります。[Don't kill my app](https://dontkillmyapp.com/) では、アプリに必要な設定が説明されています。
- **Updates** では新しいアプリと新しいエンジンを確認できます。両者は別々に更新されます。新しいナイトリービルドが端末で不具合を起こす場合は、**Show engine versions** を押して、正常に動いていたものをインストールしてください。その前に **Status** でライブラリを停止しておきます。
- **Settings** には **Create backup** と **Restore backup** があります。バックアップにはパスワードやトークンが含まれるため、取り扱いに注意してください。復元する前にライブラリを停止しておきます。
- **Settings** の **Connection** にある **rex for the Plex apps** をオフにしてください。そうすると zurg は rex へのデータ送信を止めます。

## アプリが送信する内容と送信先 {#what-the-app-sends-and-where}

​zurg+rex は広告も分析機能もありません。デバイスから外に出るデータは、以下のものがすべてです。

| 送信先 | 内容 | タイミング |
|---|---|---|
| GitHub | サインイン情報と、スポンサー向けリリースの取得リクエスト | サインインしたときと、**Updates** で更新を確認したとき |
| お使いのプロバイダー | アカウントトークンまたは Usenet のログイン情報と、ライブラリやファイルの取得リクエスト | ライブラリの稼働中 |
| debridmediamanager.com | リリース名（それが何かを調べるため）。DMM の API キーを入力している場合はそれも含む | rex を有効にしてライブラリを稼働させている間 |
| plex.tv と Plex のメタデータサービス | サインイン用のコード取得リクエスト（スマートフォンやタブレットの場合は、Plex のサインインページ用にもう一度）。その後、サーバー名、アドレス、タイトルの ID を送信し、ポスターや説明文を取得 | Plex にサインインしたとき、および rex が Plex にサインインした状態で動いている間 |
| debridmediamanager.com (rex-direct) | rex の識別子、Plex から受け取ったサーバートークン、rex の IP アドレスとポート。Plex アプリが HTTPS 経由で接続できるようにするため | Plex にサインインした後は 6 時間ごと |
| 各アドオンのウェブサイトと、追加したリポジトリ | アドオンが要求する内容 | アドオンが同期したとき、またはタイトルを再生したとき |
| logs.debridmediamanager.com | アプリのバージョン、デバイスの機種、アプリとエンジンのログ、設定内容。ただしキー、パスワード、トークンは `[redacted]` に置き換えられます | **Send logs to support** の下にある **Send** を押したときだけ。内容をすべて確認した後に限ります。7 日後に削除されます |

GitHub トークンはデバイス上で暗号化して保存されます。アプリをアンインストールすると、アプリが保存していたデータはすべて削除されます。

## 制限 {#limits}

- **デバイスがサーバーになります。** 電源を入れたまま、ネットワークに接続し、電源につないでおいてください。安いボックスでは動画の変換に時間がかかります。
- **自宅内で再生します。** 外出先からPlexアプリを使うには、デバイスに届くHTTPSアドレスが必要です。そのためにはルーターでポート転送の設定が必要です。詳しくは [Use it outside your home](../../rex/with-zurg.md#use-it-outside-your-home-optional) を参照してください。
- **Usenetには64ビットのAndroidが必要です。** 32ビットのデバイスではデブリッドライブラリのみ実行できます。
- **Google Playでは配布していません。** アップデートはアプリ内の **Updates** から行います。

## トラブルシューティング {#troubleshooting}

| 表示される内容 | 対処方法 |
|---|---|
| GitHub のダウンロードページで 404 が表示される | スポンサーのアカウントで GitHub にサインインし、[招待を承諾](https://github.com/debridmediamanager/zurg/invitations)してください。まだスポンサーでない場合は [gatekeeper](https://gatekeeper.debridmediamanager.com/) をご覧ください |
| **No engine is installed. zurg needs one before it can serve your library.** | **Install an engine** を押して、Android にインストールを許可してください |
| **No engine is available in the sponsor releases for this device yet.** | 最新の nightly には、お使いのプロセッサ向けのエンジンがありません。サポートで相談してください |
| **This is a 32-bit device. Debrid libraries are supported; Usenet needs 64-bit Android.** | debrid アカウントを追加するか、Usenet を使うなら 64 ビットの端末を使ってください |
| **The Plex code expired. Ask for a new one.** | **Sign in to Plex** をもう一度押して、10 分以内に新しいコードを入力してください |
| Plex アプリにサーバーが表示されない | Plex アプリを、ステップ6で使ったアカウントでサインインしてください。両方の端末は同じホームネットワークに接続したままにしてください |
| タイトルがファイル名だけで、ポスターが表示されない | DMM の API キーを入力するか（[タイトル名を増やす](#get-more-titles-named)を参照）、Plex アプリで **Fix Match** を使ってください |
| アドオンの下に **Needs an update** と表示される | このバージョンのアプリでは、そのアドオンのコピーをもう実行できません。リポジトリを更新して **Update** を押してください。その間もタイトルは残ります |
| 画面を消すと停止する | バックグラウンドでの動作を再度許可し、[Don't kill my app](https://dontkillmyapp.com/) を確認してください |
| アップデート後にアプリにエンジンがなくなる | **Updates** からエンジンを一度インストールしてください。プロバイダーと設定はそのまま残ります |

サポートからログを求められた場合は、**Logs** を開いて **Send logs to support** を押してください。送信前に内容をすべて確認できます。そのあと **Send** を押して、表示されたコードを投稿してください。

困ったときは、[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。
