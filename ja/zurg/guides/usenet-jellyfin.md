# Usenet を Jellyfin でリリース全体をダウンロードせずにストリーミングするには? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

もしJellyfinだけで視聴するなら、**NZB zurg** プラグインがNZBファイルのフォルダを読み込み、映画やエピソードをJellyfinに追加します。誰かが再生ボタンを押すと、サーバーはプレーヤーが必要とする動画の部分だけを取得します。プラグインはデコード済みの記事をメモリにキャッシュします。マウントしたドライブも、別のダウンローダーも必要ありません。

Plex、Infuse、arrアプリなどからも同じライブラリを使いたい場合は、[zurgをJellyfinと並行して実行](#share-the-library-with-other-apps)してください。どちらの構成にも、[スポンサーアクセス](../../guides/sponsorship.md)、ニュースプロバイダー、NZBファイルが必要です。NZBはサーバーに記事の場所を伝えるもので、動画そのものは含まれていません。

## Jellyfin プラグインで NZB を 1 つ試す {#try-one-nzb-with-the-jellyfin-plugin}

まずは、再生する権利のある動画から始めましょう。平文の動画、または圧縮も暗号化もされていないアーカイブを選んでください。このプラグインは、圧縮されているか暗号化されたアーカイブのメンバーをスキップします。また、PAR2 で欠落した記事を修復することもできません。

1. NZB を Jellyfin が読めるフォルダに置きます。Docker の場合は、**Jellyfin コンテナ内のパス**を使います。たとえば、ホストのフォルダを `/nzbs` にマウントしている場合は、プラグインに `/nzbs` と入力します。
2. [DMM の Jellyfin ページ](https://debridmediamanager.com/jellyfin)で **Repository URL** をコピーします。この URL には DMM の API キーが含まれています。スクリーンショットやサポート投稿には載せないようにしてください。
3. Jellyfin 12 で **Dashboard → Plugins → Manage Repositories → New Repository** を開きます。名前を `zurg for Jellyfin` とし、URL を貼り付けて保存します。**Available** の下で **NZB zurg** をインストールし、Jellyfin を再起動します。
4. **Dashboard → Plugins → NZB zurg** を開きます。プロバイダーのニュースホスト、ポート、TLS の設定、ユーザー名、パスワードを入力します。同じアカウントを使う他のクライアントのために、接続数に余裕を残しておいてください。
5. **NZB directory** には手順 1 のフォルダを設定します。**Server URL** には、プレーヤーが Jellyfin にアクセスするためのアドレスを設定します。TV の場合、`localhost` は TV 自身を指すので注意してください。設定を保存します。
6. **Dashboard → Scheduled Tasks** で **Sync Usenet library** を実行します。既定のライブラリ名である **Usenet Movies** または **Usenet Shows** の下に、タイトルが表示されているか確認します。それを開いて再生し、先の方へシークしてみてください。

NZB はフォルダに置いたままにしてください。既定では、NZB が消えると、そのアイテムはライブラリから削除されます。別の NZB をすぐに取り込みたい場合は、タスクをもう一度実行します。自動同期は 6 時間ごとに実行されます。

## ライブラリを他のアプリと共有する {#share-the-library-with-other-apps}

[zurgのUsenet設定](usenet.md)は、複数のアプリが同じファイルを必要とする場合や、アーカイブの修復が必要な場合に使ってください。zurgにニュースサーバーの設定を入力し、NZBを`nzbs`フォルダに直接置きます。リリースがマウントされた`movies`または`shows`フォルダに現れたら、そのフォルダを対応するJellyfinライブラリに追加します。Dockerを使っている場合は、Jellyfinからマウントが見えることを確認してください。大量のコレクションを追加する前に、[Jellyfinのスキャン設定](jellyfin.md)を確認しておきましょう。

同じ映画が2つのライブラリに表示されないように、コレクションごとにルートを1つだけ選んでください。どちらのルートでも、再生中はJellyfinと動画を提供するサービスが利用可能である必要があります。ただし、Jellyfinはアートワークやトランスコードのためにディスク容量を使うことがあります。

## NZB を Real-Debrid に送るのはいつがよい? {#when-should-i-send-an-nzb-to-real-debrid}

Real-Debridのライブラリからすでに視聴していて、そのリリースを取り込みたい場合は、[DMMのTransfersページ](https://debridmediamanager.com/transfers)にNZBをアップロードしてください。転送が終わるまで待ってから、そのライブラリで結果を探します。オフラインで再生できる完全なコピーが必要な場合は、通常のダウンローダーを使い、完成したファイルをJellyfinに指定してください。

[Usenet初心者向けガイド](../../guides/usenet-for-beginners.md)では、ニュースプロバイダーとインデクサーの違いを説明しています。
