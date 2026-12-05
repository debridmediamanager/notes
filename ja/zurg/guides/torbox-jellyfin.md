# TorBoxでJellyfinを使う一番良い方法は? {#whats-the-best-way-to-use-torbox-with-jellyfin}

**zurg** を使いましょう。TorBox のライブラリを、`movies` と `shows` が入ったフォルダーとして表示します。この2つのフォルダーを Jellyfin にライブラリとして追加してください。これで TorBox アカウント内のすべてが、どの Jellyfin アプリでも再生できるようになります。再生を押すと TorBox からストリーミングされ、事前にダウンロードされることはありません。zurg は新しいものが届いたときも Jellyfin に知らせるので、手動でスキャンする必要はありません。

Jellyfin だけを使いたいですか？ **TB zurg** プラグインなら、フォルダーも、横で動かす zurg も使わずに、TorBox のライブラリを直接 Jellyfin に入れられます。

どちらも [DMM スポンサーシップ](../../guides/sponsorship.md) に含まれています。TorBox は zurg のナイトリービルドには入っていますが、無料の公開ビルドには入っていません。プラグインは DMM からインストールします。どちらも有料の TorBox プランが必要です。TorBox の無料プランには API アクセスがないためです。

| | zurg のフォルダー | TB zurg プラグイン |
|---|---|---|
| 実行されるもの | Jellyfin の横で動く zurg | Jellyfin のみ |
| 他のアプリもライブラリを読めます（Plex、Infuse、Sonarr、Radarr） | はい | いいえ |
| 新しい TorBox のダウンロードが Jellyfin に届く | zurg がすぐ Jellyfin に知らせる | 次の同期時（6時間ごと） |
| 必要なもの | zurg と同じマシンにある Jellyfin | Jellyfin 12 |

## 方法1: zurgのフォルダ {#way-1-zurgs-folder}

### 必要なもの {#what-you-need}

- **スポンサー登録。** [gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになってください。これにより、GitHub アカウントで zurg の nightly にアクセスできるようになります。
- **有料の TorBox プラン**と、[torbox.app/settings](https://torbox.app/settings) で取得できる API キー。
- **zurg と同じマシンにある Jellyfin**。Jellyfin は zurg のフォルダからファイルを読み込むためです。

### 1. zurgをインストールする {#1-install-zurg}

各セットアップページは、1行のインストーラーから始まります。`Choose one or more providers in priority order:` と聞かれたら、TorBox の場合は `2` と入力し、API キーを貼り付けてください。

| お使いのコンピューター | インストール方法 | ライブラリの場所 |
|---|---|---|
| Linux | [Linux での zurg](../setup/linux.md) | `/mnt/zurg/movies` と `/mnt/zurg/shows` |
| Windows | [Windows での zurg](../setup/windows.md) | `Z:\movies` と `Z:\shows` |
| Mac | [macOS での zurg](../setup/macos.md) | `/Volumes/Zurg/movies` と `/Volumes/Zurg/shows` |
| Docker を使う Linux | [Docker での zurg](../setup/docker.md) | `/zurg_mnt/zurg/movies` と `/zurg_mnt/zurg/shows` |

ブラウザで `http://localhost:9999/ready` を開きます。zurg が TorBox ライブラリの読み込みを終えると `ready` と表示されます。その後、フォルダが埋まっていきます。

### 2. Jellyfinにフォルダを追加 {#2-add-the-folders-in-jellyfin}

Jellyfin で **Dashboard** を開き、**Libraries** を選んで **Add Media Library** を押します:

1. **Content type** を **Movies** に設定します。
2. **Folders** の横にある **+** を押し、上の表にある zurg の `movies` フォルダを選びます。
3. **OK** を押します。

**Shows** と `shows` フォルダでも同じ手順を繰り返します。Jellyfin が両方をスキャンして、ポスターとタイトルを取得します。

**Jellyfin を Docker で動かしている場合は?** そのコンテナに、zurg が使うのと同じパスで zurg のフォルダを `rslave` 付きで渡します。たとえば `/mnt/zurg:/mnt/zurg:ro,rslave` のようにします。こうしておくと、zurg はスキャンを依頼するときに、対応する Jellyfin ライブラリを見つけてくれます。

### 3. zurgに新しいものをJellyfinへ知らせてもらう {#3-let-zurg-tell-jellyfin-about-new-things}

1. zurg のダッシュボード `http://localhost:9999/config/` を開きます。**Jellyfin** の横にある **Connect to Jellyfin** を押します。
2. Jellyfin のアドレス(例: `http://192.168.1.10:8096`)を入力し、**Check Server** を押します。zurg にサーバー名と `QuickConnect is enabled` が表示されます。
3. **Start QuickConnect** を押します。zurg に6桁のコードが表示されます。
4. Jellyfin で右上のプロフィール画像を押し、**Quick Connect** を選びます。コードを入力して **Authorize** を押します。Jellyfin に `You have successfully authenticated your device!` と表示されます。
5. zurg に戻ると、**Jellyfin** の行に **Connected** と表示されています。

これ以降、zurg は変更があったフォルダーごとに Jellyfin へスキャンを依頼します。TorBox に追加した映画は、[DMM](../../dmm/torbox.md) から追加したものでも他の方法でも、1〜2分後には Jellyfin に表示されます。

## 方法2: TB zurgプラグイン {#way-2-the-tb-zurg-plugin}

### 必要なもの {#what-you-need-1}

- **スポンサー登録**と DMM の API キー。[gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになり、キーを DMM の **Settings** に貼り付けます。
- **有料の TorBox プラン**と、[torbox.app/settings](https://torbox.app/settings) から取得できる API キー。
- **Jellyfin 12**。

### 1. DMMのプラグインリポジトリを追加 {#1-add-dmms-plugin-repository}

1. DMM の [Jellyfin ページ](https://debridmediamanager.com/jellyfin) を開き、**Repository URL** をコピーします。この URL には DMM の API キーが含まれています。
2. Jellyfin で **Dashboard** を開き、**Plugins** に進んで **Manage Repositories** を押します。
3. **New Repository** を押します。名前を `zurg for Jellyfin` とし、URL を貼り付けて保存します。

### 2. TB zurgをインストール {#2-install-tb-zurg}

Plugins ページで **Available** を押し、**TB zurg** を開いてインストールします。Jellyfin を再起動してください。

### 3. TorBoxに接続 {#3-connect-it-to-torbox}

1. **Plugins** ページで **TB zurg** を開きます。
2. TorBox のキーを **API key** に貼り付けます。
3. **Server URL** には、アプリから Jellyfin に届くアドレスを設定します（例: `http://192.168.1.10:8096`）。`localhost` は使わないでください。各アイテムがこのアドレスを指すため、テレビやスマホからもこのアドレスに接続できる必要があります。
4. **Save** を押します。

### 4. 最初の同期を実行 {#4-run-the-first-sync}

ダッシュボードを開き、**Scheduled Tasks** を選んで **Sync TorBox library** を実行してください。これで **TorBox Movies** と **TorBox Shows** のライブラリが作られ、中身も入ります。約550個のトレントのライブラリでも2分たらずで終わりました。その後は6時間ごとに自動で同期されます。

このプラグインは、すべてのファイルを Jellyfin サーバー経由でストリーミングします。TorBox のダウンロードリンクには API キーが含まれているためです。キーがプレイヤーに届くことはありません。

## 問題が起きたとき {#when-something-is-wrong}

| 表示される内容 | 対処 |
|---|---|
| zurg のログ: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` と `Account torbox refused zurg (the account's plan does not include API access)` | そのキーは TorBox の無料プランか、有料プランの期限が切れています。TorBox で更新してください。zurg は自動的に再度確認します。 |
| Jellyfin のライブラリが空です | zurg がまだ TorBox ライブラリを読み込んでいます。`http://localhost:9999/ready` が `ready` と表示されるまで待ち、**Dashboard**、**Libraries** の順に進んで **Scan All Libraries** を押してください。 |
| zurg のログ: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin は zurg のフォルダーを zurg とは別のパスで見ています。Jellyfin を Docker で動かしているときに起きます。手順 2 のように、同じパスでフォルダーを Jellyfin のコンテナに渡してください。 |
| zurg のログ: `Jellyfin server is busy` | Jellyfin がスキャン中です。何もしなくて大丈夫です。終わると zurg が再試行します。 |
| Jellyfin に `Unknown Quick Connect code` と表示される | コードの入力ミスか、期限切れです。zurg で **Start QuickConnect** をもう一度押し、新しいコードを使ってください。 |
| 新しい TorBox のダウンロードが **TorBox Movies** に表示されません | プラグインは6時間ごとに同期します。今すぐ同期するには、**Scheduled Tasks** の **Sync TorBox library** を実行してください。 |

TorBox 自体がダウンしていませんか？[TorBox がダウンしているのか、自分だけなのか？](https://debridmediamanager.com/is-torbox-down-or-just-me) で確認できます。まだ解決しませんか？[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。[サポートの受け方](../../guides/remote-help.md) に、何を書けばよいかが載っています。

## よくある質問 {#questions}

### TorBoxは無料のzurgに含まれていますか? {#is-torbox-in-the-free-zurg}

いいえ。無料で公開されている zurg は Real-Debrid のみです。TorBox は夜間ビルドでスポンサー向けに提供されており、TB zurg プラグインも同様です。それ以外については [スポンサーになるとできること](../../guides/sponsorship.md) を参照してください。

### どのTorBoxプランが必要ですか? {#which-torbox-plan-do-i-need}

有料プランなら何でも使えます。zurg とプラグインはライブラリを読み取るだけなので、プランの同時ダウンロード数による制限は受けません。詳しくは [zurg を使う TorBox](../providers/torbox.md) を参照してください。

### ディスクに何かダウンロードされますか? {#does-anything-download-to-my-disk}

いいえ。Jellyfin は再生中に、zurg またはプラグイン経由で TorBox から各ファイルを読み込みます。

### TorBox と Real-Debrid は一緒に使えますか? {#can-i-use-torbox-and-real-debrid-together}

はい。zurg はすべてのアカウントを同じ `movies` と `shows` フォルダにまとめます。プラグインを使う場合は、サービスごとに 1 つずつインストールしてください。**RD zurg** は Real-Debrid 用です。

### Plexについてはどうですか? {#what-about-plex}

Plex Media Server でも同じ zurg のフォルダを使えます。詳しくは [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md) を見てください。インストーラーでは、TorBox の場合は `2` と入力します。Plex サーバーがなくても、rex を使えばすべての Plex アプリでライブラリを表示できます。詳しくは [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md) を見てください。
