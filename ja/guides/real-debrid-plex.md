# Plex で Real-Debrid を使う（rclone の有無を問わず） {#real-debrid-in-plex-with-or-without-rclone}

**Plex Media Server を使い続けたい場合?** zurg と rclone を使ってください。Real-Debrid のライブラリが `movies` と `shows` の 2 つのフォルダとして表示されます。Plex でこれらをローカルのフォルダと並べて追加します。ファイルは再生時に Real-Debrid からストリーミングされます。[無料の公開ビルド](../zurg/guides/mount-real-debrid.md)でこの構成に対応しています。以下の手順では rclone を含むスポンサー向けの nightly を使います。

**rclone なしで Plex アプリを使いたい場合?** [rex を zurg と一緒に動かす](../rex/with-zurg.md)方法があります。このライブラリには Plex アプリが rex に接続します。ローカルのファイルは引き続き Plex Media Server で管理できます。rex は個人利用であれば無料で、[対応する任意のソース](../rex/any-source.md)からライブラリを取り込めます。ソースとして zurg を使うにはスポンサーアクセスが必要です。

**別のコンピュータがない場合?** [Android 向けの zurg+rex](../zurg/guides/android.md)は、対応する Android デバイス上で動かせます。視聴中は起動したままにしておく必要があります。ハードウェアを選ぶ前に、[TV のセットアップとプレイヤーの要件](../rex/debrid-plex-tv.md)を確認してください。

既存のライブラリを移行する場合は、[plex_debrid と並行してテストする](plex-debrid-migration.md)ことができます。Pi と Shield を使う場合は、[どのデバイスで Plex をホストするか](raspberry-pi-shield.md)を確認してください。

## 必要なもの {#what-you-need}

- **スポンサーシップ。** zurgのナイトリービルドはスポンサー向けです。[gatekeeper](https://gatekeeper.debridmediamanager.com/)でスポンサーになると、あなたのGitHubアカウントでダウンロードできるようになります。詳しくは[スポンサーシップでできること](sponsorship.md)をご覧ください。
- **Real-Debridのプレミアムアカウント**とそのAPIトークン。トークンの場所は[Real-DebridのAPIトークン](real-debrid-api-token.md)に書いてあります。
- **zurgと同じコンピューターにあるPlex Media Server。** Plexはzurgのフォルダーからファイルを読み込むので、そのフォルダーが見えている必要があります。そうすれば、どのPlexアプリからでも視聴できます。
- **常時起動しているコンピューター**: Windows 10または11、Linux、Mac、またはDockerが使えるLinuxマシン。

## 1. zurgをインストールする {#1-install-zurg}

各セットアップページは、1行のインストーラーで始まります。`Choose one or more providers in priority order:` と表示されたら、Real-Debrid には `1` を入力し、トークンを貼り付けてください。

| お使いのコンピューター | インストール方法 | ライブラリの表示場所 |
|---|---|---|
| Windows | [Windows 版 zurg](../zurg/setup/windows.md) | `Z:\movies` と `Z:\shows` |
| Linux | [Linux 版 zurg](../zurg/setup/linux.md) | `/mnt/zurg/movies` と `/mnt/zurg/shows` |
| Mac | [macOS 版 zurg](../zurg/setup/macos.md) | `/Volumes/Zurg/movies` と `/Volumes/Zurg/shows` |
| Docker を使う Linux | [1つの Docker Compose ファイル](../zurg/guides/docker-compose.md)。zurg と並べて Plex Media Server も動かします | `/zurg_mnt/zurg/movies` と `/zurg_mnt/zurg/shows` |

インストーラーは最後に `zurg doctor` を実行します。`PASS` 行の一覧が表示されます。

## 2. フォルダを確認する {#2-check-the-folders}

zurg のドライブまたはフォルダを開いてください。`movies`、`shows`、`__all__`、`__downloads__`、`__unplayable__`、`version.txt` が表示されるはずです。

初回起動時には、Real-Debrid アカウント全体の読み込みが行われます。それが終わるまで、フォルダは空のままです。確認するには、ブラウザで `http://localhost:9999/ready` を開いてください。ライブラリの読み込みが完了すると `ready` と表示されます。

## 3. Plexにフォルダを追加する {#3-add-the-folders-in-plex}

Plex Web で、サイドバーにあるサーバー名の横の **Add Library** ボタンを押します。

1. **Movies** を選んで **Next** を押します。
2. **Browse for media folder** を押し、上の表にある zurg の `movies` フォルダーを選びます。Windows なら `Z:\movies` のようになります。
3. **Add Library** を押します。

**TV Shows** と `shows` フォルダーでも同じ手順を行います。その後 Plex が両方をスキャンして、ポスターとタイトルを自動で取得します。

## 4. zurgに新しいものをPlexへ知らせてもらう {#4-let-zurg-tell-plex-about-new-things}

Plexは、Real-Debridアカウントに新しいものが追加されても気づきません。zurgがそれをPlexに伝えられます。zurgのダッシュボード`http://localhost:9999/config/`を開き、**Media Server Integration**に進んで**Login with Plex**を押してください。Plexにサインインして、サーバーを選びます。

![The Media Server Integration section of zurg's dashboard, with the Login with Plex button](../assets/real-debrid-plex/01-zurg-login-with-plex.webp)

これ以降、zurgは変更があったフォルダごとにPlexへスキャンを依頼します。また、ストリーミングライブラリでは危険なPlexの設定もいくつか無効にします。たとえば**Empty trash automatically after every scan**などです。対象の設定は[推奨されるPlexの設定](../zurg/guides/plex.md#recommended-plex-settings)に一覧があります。

## 問題が起きたとき {#when-something-is-wrong}

| 見えている症状 | やること |
|---|---|
| Plex に何も出てこない、または zurg のフォルダが空 | zurg はまだアカウントを読み込み中です。`http://localhost:9999/ready` が `ready` と返すまで待ってから、Plex で再度スキャンしてください。 |
| Windows で `Z:` ドライブがない、または Plex が `Z:\movies` を見つけられない | `Z:` は Windows のデスクトップセッションに属しており、zurg のインストーラーはログイン時にそこで zurg を起動します。管理者として開いた PowerShell からも見えません。各ケースについては [Windows で問題が起きたとき](../zurg/setup/windows.md#when-something-is-wrong) を参照してください。 |
| Linux で Plex が空のフォルダを見る、または開けず、`./zurg doctor` が `user_allow_other is not enabled in /etc/fuse.conf; the mount will be visible only to the zurg service user` と表示する | Plex は zurg とは別のユーザーで動いています。<code>echo user_allow_other &#124; sudo tee -a /etc/fuse.conf</code> で他のユーザーのアクセスを許可し、zurg のフォルダで `./zurg service restart` を実行してください。 |
| Docker で zurg が再起動すると Plex のライブラリが空になり、`docker exec plex ls /zurg_mnt/zurg` が `Transport endpoint is not connected` と表示する | Plex のコンテナに、`rslave` 付きで zurg のフォルダを渡してください: `/zurg_mnt:/zurg_mnt:rslave`。[Docker Compose ファイル例](../zurg/guides/docker-compose.md) にこの設定が含まれています。 |
| zurg のフォルダには新しいものが出てくるのに、Plex には出てこない | 手順 4 を実行してください。それまでは、Plex でライブラリの **Scan Library Files** を押してください。 |
| zurg が `bad_token` と表示する | Real-Debrid のトークンが間違っているか、途中で切れています。[Real-Debrid の API トークン](real-debrid-api-token.md#when-something-is-wrong) に対処法があります。 |
| ディスクがいっぱいになる | zurg は再生したものの複製を保持します。既定では 20G までです。上限を設定する方法は、Windows は [キャッシュを小さく保つ](../zurg/setup/windows.md#keeping-the-cache-small)、Linux は [マウントが使うディスク容量](../zurg/setup/linux.md#disk-the-mount-uses) を参照してください。 |

それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。何を含めればよいかは [サポートの受け方](remote-help.md) に書いてあります。

## よくある質問 {#questions}

### DMM、zurg、rcloneをセットアップして、Plexでストリーミングする方法のガイドはありますか？ {#is-there-a-guide-to-set-up-dmm-zurg-and-rclone-to-stream-in-plex}

これはこのページです。rclone を自分で設定する必要はありません。zurg のインストーラーが rclone をダウンロードし、zurg がそれを実行します。DMM ではリリースを探して、Real-Debrid アカウントに追加できます（[DMM とは何か、その使い方](../dmm/index.md)）。その後、zurg がフォルダーにリリースを表示し、Plex がそれを読み取ります。

### 映画はパソコンにダウンロードされますか？ {#do-the-movies-download-to-my-computer}

いいえ。Plex は再生ボタンを押すと、zurg を経由して Real-Debrid からファイルを読み込みます。zurg は再生したもののキャッシュを保持しており、その容量は大きくなることがあります。上の表の disk の行を参照してください。

### Plex Media Serverは使わなくてもいいですか？ {#can-i-skip-plex-media-server}

はい、rexを使えば可能です。[rex と zurg の併用](../rex/with-zurg.md)では、Plex Media Serverもマウントも使わずに、zurgのライブラリをPlexアプリで表示できます。両方を同時に動かすこともできます。[One Docker Compose file](../zurg/guides/docker-compose.md)を使えば、zurg、Plex Media Server、rexを1台のマシンで一度に動かせます。

### TorBoxやUsenetでも使えますか？ {#does-it-work-with-torbox-or-usenet-too}

はい。zurg のインストーラーでは、TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud、Usenet も選べて、それらすべてを同じ `movies` と `shows` フォルダーにまとめます。[プロバイダー](../zurg/providers/index.md) に各サービスのページがあります。Usenet については [Stream Usenet in Plex](../zurg/guides/usenet-plex.md) を参照してください。

### 無料で使える方法はありますか？ {#is-there-a-free-way}

はい、Real-Debrid の場合は使えます。zurg の公開ビルドは無料で、[Real-Debrid をドライブとしてマウントし](../zurg/guides/mount-real-debrid.md)、Plex が同じように読み込めるようにしてくれます。
