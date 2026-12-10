# Real-Debrid をドライブとしてマウントするには？ {#how-do-i-mount-real-debrid-as-a-drive}

**zurg** を使いましょう。zurg は、Real-Debrid のアカウントにあるものをすべてフォルダとして表示します。Windows では `Z:` ドライブになります。中には `movies` と `shows` があり、すでに振り分けられています。Plex、Jellyfin、ファイルマネージャー、どのプレーヤーでも、ほかのディスクと同じようにファイルを開けます。先にダウンロードすることはありません。各ファイルは読み込まれる時点で Real-Debrid からストリーミングされます。zurg の公開版は **Real-Debrid 向けに無料**です。rclone も自動でダウンロードされるので、ほかに設定するものはありません。

スポンサーは代わりに zurg のナイトリービルドを使えます。これには TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud、Usenet が同じフォルダに追加されます。また、以下の手順をすべて行うインストーラーも付いてきます。[セットアップ](../setup/index.md) と [スポンサーになると得られるもの](../../guides/sponsorship.md) を参照してください。

## 必要なもの {#what-you-need}

- Real-Debrid のプレミアムアカウントと API トークン。[Real-Debrid API トークンの確認方法](../../guides/real-debrid-api-token.md) に場所が書かれています。
- 電源を入れっぱなしにしておくコンピュータ。Linux か Windows 10・11 で動きます。Docker を使う Linux でも動きます。
- FUSE。プログラムをドライブとして見せる仕組みです。Linux では `fuse3` パッケージ。Windows では [WinFsp](https://winfsp.dev/rel/) です。

+++ Linux

**1. FUSE 3 をインストールします。**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Plex や Jellyfin を別のユーザーで動かしていますか？ そのユーザーにもドライブを読めるようにするため、一度だけ次を実行します:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. zurg をダウンロードして一度実行します。** ARM のマシンでは `linux-amd64` ではなく `linux-arm64` を選んでください。

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

最初の実行で `config.yml` が作られ、rclone が `bin/` にダウンロードされます。その後、`Update ./config.yml with your Real-Debrid token, then rerun zurg.` と表示されて止まります。

**3. トークンを追加して、マウントを有効にします。** `nano config.yml` で `config.yml` を開きます。`YOUR_RD_API_TOKEN_HERE` を自分のトークンに置き換えます。そのあと、末尾に次の2行を1行ずつ追加します:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

フォルダを作って、自分の所有にします:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. zurg を起動します。**

```bash
./zurg
```

2つ目のターミナルで `ls /mnt/zurg` を実行すると、`__all__`、`__downloads__`、`movies`、`shows`、`__unplayable__`、`version.txt` が表示されます。`ls /mnt/zurg/movies` で映画の一覧が見られます。`Ctrl+C` で zurg を止めます。

**5. 動かし続けます。** コンピュータの起動と一緒に zurg が始まるサービスにします。`~/.config/systemd/user/zurg.service` を作成します:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

最後の行によって、ログアウトしても zurg は動き続けます。

+++ Windows

**1. [winfsp.dev](https://winfsp.dev/rel/) から WinFsp をインストールします。** インストーラーが求めたら再起動してください。

**2. zurg をダウンロードして一度実行します。** [zurg のリリースページ](https://github.com/debridmediamanager/zurg-public/releases) から `zurg-v1.0.1-windows-amd64.zip` をダウンロードし、`C:\zurg` など自分が管理できるフォルダに展開します。そのフォルダで PowerShell を開きます:

```powershell
.\zurg.exe
```

最初の実行で `config.yml` が作られ、`rclone.exe` が `bin\` にダウンロードされます。その後、`Update ./config.yml with your Real-Debrid token, then rerun zurg.` と表示されて止まります。

**3. `config.yml` をこの内容に置き換えます。** `YOUR_RD_API_TOKEN` の部分は自分のトークンにします:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

`"Z:"` の引用符と `--links` は残してください。[zurg の Windows の注意書き](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) に、どちらも必要な理由が書かれています。

**4. zurg を起動します。** サービスやリモートセッションからではなく、自分のデスクトップから起動してください:

```powershell
.\zurg.exe
```

Explorer に `Z:` ドライブが現れ、`movies` と `shows` が表示されます。ログイン時に zurg を起動したい場合は、[バックグラウンドで動かす](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background) の手順に従ってください。

+++ Docker

Linux で Docker を使う場合、zurg のリポジトリに、zurg と rclone を並べて動かす compose ファイルがあります。

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

`yourtoken` を自分の Real-Debrid トークンに置き換えて保存します。そのあと:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

最後のコマンドで映画の一覧が表示されます。`/mnt/zurg` 以外のフォルダを使いたい場合は、先に `docker-compose.yml` の `/mnt/zurg:/data:rshared` の行を変えてください。Plex のような、ドライブを読むコンテナには `rslave` を付けて渡す必要があります。例: `/mnt/zurg:/mnt/zurg:rslave`。

+++

Mac の場合は、[macOS 版 zurg の手順](../setup/macos.md#step-1-install-macfuse) に従って先に macFUSE をインストールしてください。ドライブは `/Volumes/Zurg` になります。

## ドライブを使う {#use-the-drive}

- **Plex または Jellyfin**: `movies` を映画ライブラリとして、`shows` を TV ライブラリとして追加します。[Plex での Real-Debrid ライブラリ](../../guides/real-debrid-plex.md)で Plex の設定手順を説明しています。
- **Infuse、Kodi などの WebDAV プレーヤー**では、ドライブを経由せずに `http://<zurg's IP>:9999/dav/` を直接読み込めます。
- **zurg のダッシュボード**は `http://localhost:9999/config/` にあります。

[DMM](../../dmm/index.md) やほかの方法で Real-Debrid に追加したものは、自動的にフォルダへ表示されます。

## 問題が起きたとき {#when-something-is-wrong}

| 見えるもの | 対処 |
|---|---|
| zurg のログ: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | トークンが間違っているか、途中で切れています。[real-debrid.com/apitoken](https://real-debrid.com/apitoken) からもう一度コピーし、`config.yml` に貼り直してください。 |
| zurg のログ: `Config failed to load` | `config.yml` にタイプミスがあります。よくあるのは、貼り付けた行が直前の行の末尾にくっついているケースです。設定はすべて、それぞれ独立した行に書く必要があります。 |
| zurg は動いているのに、フォルダやドライブが空のまま | `rclone_enabled: true` が抜けています。これがないと zurg は WebDAV を提供するだけで、何もマウントしません。追加して zurg を再起動してください。 |
| Linux で Plex から見るとフォルダが空 | Plex は別のユーザーとして動いています。手順 1 のとおり `/etc/fuse.conf` に `user_allow_other` を追加して、zurg を再起動してください。 |
| Docker で zurg を再起動すると、Plex のコンテナからフォルダが消える | 前述のとおり、そのコンテナには `rslave` を指定してフォルダを渡してください。 |

### ダッシュボードが開かず、ネットワークテストが再試行を繰り返す {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

ログに `No reachable hosts found. Trying again in 5 minutes.` が繰り返し出ている場合、公開されている Linux ビルドは起動時のネットワークテストを待っている状態です。ネイティブインストールでは `logs/zurg.log` を、Docker では `docker compose logs zurg` を確認してください。このガイドのネットワーク既定値では、テストを別に実行して、その結果を zurg に使わせることができます。このコマンドはシステムの DNS 設定と `PROXY` 環境変数を使います。`config.yml` でプロキシや DNS サーバーを設定している場合、コマンドは別の経路をテストする可能性があります。

どちらの構成でも、`Network test completed!` が出るまで待ってください。`Server list tested` の行で、使っている IP バージョンに対応する番号付きホストを確認します。単独のコマンドはアカウントのトークンなしで実行されるため、地域ホストの到達可能数がゼロになるのは想定どおりです。遅延チェックにフォールバックした場合は、代わりに `Found` のホスト数を確認してください。

**ネイティブ Linux (v1.0.0 または v1.0.1)**

1. zurg を停止します。手順 5 の Linux サービスを使っている場合は `systemctl --user stop zurg` を実行します。ターミナルで起動した場合は `Ctrl+C` を押します。
2. zurg の通常の作業ディレクトリ(このガイドでは `cd ~/zurg`)から、同じユーザーで `./zurg network-test` を実行します。結果は `data/` に書き出されます。
3. 通常の方法で zurg を起動します(サービスなら `systemctl --user start zurg`、ターミナルなら `./zurg`)。`logs/zurg.log` に `Using cached network test results` が出ているか確認し、ダッシュボードを開いてください。それでも再試行が続く場合は、質問する際に `logs/network-test.log` のホスト数やフォールバックのメッセージを添えてください。

**Docker Compose (公開版 v1.0.1)**

zurg の起動に使った Compose ファイルがあるディレクトリで、以下のコマンドを実行してください。

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

使い捨てのコンテナは、番号付きのホスト数をターミナルに表示し、結果をサービスの `zurgdata` ボリューム内の `/app/data` に書き出します。サービスのログで、直近の起動時に `Using cached network test results` が出ているか確認してください。`Ctrl+C` でログ表示を終了し、ダッシュボードを開きます。それでも起動時に再試行が続く場合は、質問する際に使い捨てコマンドのターミナル出力にあるホスト数やフォールバックのメッセージを添えてください。

実行中のサービスがアカウントを使って地域ホストを確認できるよう、既定の 24 時間のテスト間隔はそのままにしておいてください。後で再起動したときにまた止まる場合は、同じ手順を繰り返してください。

それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。何を含めるべきかは [サポートの受け方](../../guides/remote-help.md) に書かれています。

## よくある質問 {#questions}

### zurg は無料ですか？ {#is-zurg-free}

Real-Debrid なら、はい。zurg の公開ビルド v1.0.1 は無料で、対応しているのは Real-Debrid だけです。TorBox、その他の debrid サービス、Usenet は、[スポンサー](https://gatekeeper.debridmediamanager.com/) 向けのナイトリービルドに入っています。

### ファイルはコンピューターにダウンロードされますか？ {#do-the-files-download-to-my-computer}

いいえ。ファイルは Real-Debrid 上に残ります。プレイヤーは再生中の部分だけを読み込みます。ローカルディスクから再生するときと同じです。

### rclone をインストールする必要がありますか？ {#do-i-need-to-install-rclone}

いいえ。zurg は初回起動時に rclone をダウンロードし、自分で起動します。

### TorBox でも使えますか？ {#does-it-work-with-torbox}

スポンサー向けのナイトリービルドで対応しています。[TorBox と Jellyfin](torbox-jellyfin.md) または [TorBox と zurg](../providers/torbox.md) を参照してください。

### Plex Media Server を動かさなくても Plex で視聴できますか？ {#can-i-watch-it-in-plex-without-running-plex-media-server}

はい、rex を使えば可能です。rex はファイルを一切持たないメディアサーバーで、どの Plex アプリからも Plex サーバーとして見えます。[テレビで debrid ライブラリを Plex で見る](../../rex/debrid-plex-tv.md)を参照してください。
