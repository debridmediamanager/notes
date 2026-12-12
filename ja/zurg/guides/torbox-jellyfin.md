# TorBoxでJellyfinを使う一番良い方法は? {#whats-the-best-way-to-use-torbox-with-jellyfin}

もしJellyfin 12だけで視聴するなら、[TB zurg プラグイン](#way-2-the-tb-zurg-plugin)を使ってください。これはJellyfinの中で動作し、rclone、マウントしたフォルダ、別のzurgサービスは不要です。Plex、Infuse、arrアプリでも同じファイルが必要な場合は、[zurgのマウントフォルダ](#way-1-zurgs-folder)を選んでください。

どちらの方法も[DMMのスポンサー](../../guides/sponsorship.md)と有料のTorBoxプランが必要です。**TorBox Essentialで十分です。** マウントする方法では、zurgのsponsor nightlyを使ってください。無料の公開ビルドはReal-Debridのみに対応しています。

| | zurgのフォルダ | TB zurgプラグイン |
|---|---|---|
| 動作するもの | Jellyfinと並んで動くzurg | Jellyfinのみ |
| 他のアプリからライブラリを読めるか(Plex、Infuse、SonarrやRadarr) | はい | いいえ |
| TorBoxで新しくダウンロードしたものがJellyfinに届くタイミング | zurgが変更を検出してJellyfinに通知した後 | 次の同期時(6時間ごと) |
| 必要なもの | zurgと同じマシン上のJellyfin | Jellyfin 12 |

## プラグインは TorBox ライブラリの外にある映画を見つけられますか？ {#can-the-plugin-find-a-movie-outside-my-torbox-library}

プラグインがライブラリを同期します。映画を追加するには、[DMM](../../dmm/torbox.md)で検索し、キャッシュ済みのリリースで**Instant TB**を選び、TorBoxに表示されることを確認してください。その後、Jellyfinで**Sync TorBox library**を実行するか、次の同期を待ちます。マウントしたフォルダーがあれば、zurgがフォルダーの変更をJellyfinに通知できます。

## ローカルにダウンロードせずに、Fire TV Stick で TorBox を使えますか？ {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

家族でFire TV StickのJellyfinアプリを使う場合は、サーバーをパソコンかNASに置いたままにしてください。たとえばZimaOS上のDockerでJellyfin 12を動かしている場合は、Jellyfinの中にTB zurgをインストールします。**Server URL**には、テレビがJellyfinに接続するアドレスを設定してください。テレビに必要なのはJellyfinアプリだけです。

映画の本体はTorBoxに残ります。プラグインは動画をサーバー経由でテレビに送るため、サーバーは起動したままにしておく必要があります。Jellyfinのデータベース、アートワーク、キャッシュ、一時的なトランスコード用ファイルのために、ディスクに空き容量を残しておいてください。

まず普段使っている音声と字幕で、映画を1本試してみてください。再生中に、[Jellyfinのダッシュボードにある再生モード](https://jellyfin.org/docs/general/post-install/transcoding/)を確認します。**Direct Play**は、Jellyfinがそのファイルを変換せずに送っていることを意味します。トランスコードされている場合は、字幕をオフにして同じシーンを試してみてください。古いスティックでは、対応していない[映像、音声、字幕の形式](https://jellyfin.org/docs/general/clients/codec-support/)があるかもしれません。キャッシュ済みのリリースがあるからといって、4K HDRでの再生が保証されるわけではありません。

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

Jellyfinで**Dashboard**を開き、**Libraries**を選んで**Add Media Library**を押します:

1. **Content type**を**Movies**に設定します。
2. **Folders**の横にある**+**を押し、上の表にあるzurgの`movies`フォルダを選びます。
3. **OK**を押します。

同じ手順を**Shows**と`shows`フォルダで行います。Jellyfinが両方をスキャンし、ポスターとタイトルを取得します。

### Docker で Jellyfin はどのパスを使うべきですか？ {#which-path-should-jellyfin-use-in-docker}

Linuxで両方のサービスをDockerで動かしている場合、[zurgのDocker設定](../setup/docker.md)は`/zurg_mnt/zurg`にマウントされます。マウントがJellyfinコンテナ内に現れるように、Jellyfinの既存のCompose volumesに**親**ディレクトリを追加してください。

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Composeのサービス名が`jellyfin`の場合、変更を適用した後にJellyfinから何が見えるかを確認してください。

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

ライブラリには同じ2つのパスを使ってください。ホストからはファイルが見えるのにコンテナからは見えない場合は、再スキャンの前に親ディレクトリの[マウント伝播（mount propagation）](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation)を確認してください。zurgコンテナは`rshared`でマウントを共有し、Jellyfinは`rslave`でそれを受け取ります。zurgをホストに直接インストールしている場合は、表にある対応するホスト側のパスを使ってください。

### 3. zurgに新しいものをJellyfinへ知らせてもらう {#3-let-zurg-tell-jellyfin-about-new-things}

1. zurg のダッシュボード `http://localhost:9999/config/` を開きます。**Jellyfin** の横にある **Connect to Jellyfin** を押します。
2. Jellyfin のアドレス(例: `http://192.168.1.10:8096`)を入力し、**Check Server** を押します。zurg にサーバー名と `QuickConnect is enabled` が表示されます。
3. **Start QuickConnect** を押します。zurg に6桁のコードが表示されます。
4. Jellyfin で右上のプロフィール画像を押し、**Quick Connect** を選びます。コードを入力して **Authorize** を押します。Jellyfin に `You have successfully authenticated your device!` と表示されます。
5. zurg に戻ると、**Jellyfin** の行に **Connected** と表示されています。

これ以降、zurg は変更があったフォルダーごとに Jellyfin へスキャンを依頼します。TorBox に追加した映画は、[DMM](../../dmm/torbox.md) から追加したものでも他の方法でも、1〜2分後には Jellyfin に表示されます。

## 方法2: TB zurgプラグイン {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

YouTube で [英語版](https://youtu.be/TUP29DolBig) または [ブラジルポルトガル語版](https://youtu.be/Xzyi15sDje4) をご覧いただけます。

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
| zurg のログ: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` と `Account torbox refused zurg (the account's plan does not include API access)` | そのキーは TorBox の無料プランになっているか、有料プランの期限が切れています。TorBox で更新してください。zurg は自動的に再度確認します。 |
| Jellyfin のライブラリが空です | zurg がまだ TorBox のライブラリを読み込んでいます。`http://localhost:9999/ready` に `ready` と表示されるまで待ってから、**Dashboard**、**Libraries** の順に進み、**Scan All Libraries** を押してください。 |
| zurg のログ: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin が zurg のフォルダを、zurg とは別のパスで見ています。Docker で Jellyfin を動かしているときによく起きます。手順 2 のように、Jellyfin のコンテナに同じパスでフォルダを渡してください。 |
| zurg のログ: `Jellyfin server is busy` | Jellyfin がスキャン中です。何もする必要はありません。終わると zurg が再度試します。 |
| Jellyfin に `Unknown Quick Connect code` と表示される | コードの入力を間違えたか、有効期限が切れています。zurg で **Start QuickConnect** をもう一度押し、新しいコードを使ってください。 |
| 新しい TorBox のダウンロードが **TorBox Movies** に表示されない | プラグインは 6 時間ごとに同期します。今すぐ同期するには、**Scheduled Tasks** の **Sync TorBox library** を実行してください。 |

### Jellyfin のスキャン中に 429 が出るのはなぜですか？ {#why-do-i-see-a-429-during-a-jellyfin-scan}

どのホストがエラーを返したかを確認してください。TorBox API へのリクエスト、ファイルのストリーミング、自分のサーバーへのリクエストは、それぞれ別の段階で失敗することがあります。API キーと完全なダウンロードリンクはサポート投稿に含めないでください。

TorBox のレート制限に当たった場合は、リトライ間隔が過ぎるまで待ってください。同じ API キーを使う他のクライアントも同じ上限を共有しています。制限中にフルスキャンを繰り返すと、リクエストがさらに増えてしまいます。[TorBox の制限](../providers/torbox-limits.md)と[Jellyfin のスキャン設定](jellyfin.md)を確認してください。チャプターやトリックプレイ画像の抽出は、誰も視聴していなくても動画を読み込むことがあります。

TorBox 自体がダウンしていないか知りたい場合は、[Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me) を確認してください。それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。何を含めればよいかは [ヘルプの依頼について](../../guides/remote-help.md) に書かれています。

## よくある質問 {#questions}

### TorBoxは無料のzurgに含まれていますか? {#is-torbox-in-the-free-zurg}

いいえ。無料で公開されている zurg は Real-Debrid のみです。TorBox は夜間ビルドでスポンサー向けに提供されており、TB zurg プラグインも同様です。それ以外については [スポンサーになるとできること](../../guides/sponsorship.md) を参照してください。

### どのTorBoxプランが必要ですか? {#which-torbox-plan-do-i-need}

有料プランなら何でも使えます。zurg とプラグインはライブラリを読み取るだけなので、プランの同時ダウンロード数による制限は受けません。詳しくは [zurg を使う TorBox](../providers/torbox.md) を参照してください。

### ディスクに何かダウンロードされますか? {#does-anything-download-to-my-disk}

どちらのセットアップでも、映画の完全なローカルコピーは必要ありません。Jellyfin はメタデータ用に容量を使うほか、再生中に一時ファイルを書き込むことがあります。

### TorBox と Real-Debrid は一緒に使えますか? {#can-i-use-torbox-and-real-debrid-together}

はい。zurg はすべてのアカウントを同じ `movies` と `shows` フォルダにまとめます。プラグインを使う場合は、サービスごとに 1 つずつインストールしてください。**RD zurg** は Real-Debrid 用です。

### Plexについてはどうですか? {#what-about-plex}

Plex Media Server でも同じ zurg のフォルダを使えます。詳しくは [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md) を見てください。インストーラーでは、TorBox の場合は `2` と入力します。Plex サーバーがなくても、rex を使えばすべての Plex アプリでライブラリを表示できます。詳しくは [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md) を見てください。
