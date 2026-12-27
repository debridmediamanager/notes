# rex と zurg {#rex-with-zurg}

[rex](https://rex.debridmediamanager.com/ja/) は、ファイルを一切持たない公式 Plex アプリ向けのメディアサーバーです。公式 Plex アプリからは、普通の Plex サーバーに見えます。どのアプリからでも中身を入れられます（[rex を自分のアプリで使う](any-source.md)）。このページでは zurg と組み合わせて設定します。zurg がdebrid ライブラリを rex に送り、再生するとき rex は zurg からファイルを直接ストリーミングします。先にダウンロードすることはありません。

このページでは、何もない状態から映画を再生するまでを、一歩ずつ説明します。各ステップで、何をするのか、なぜ大切なのか、次に進む前に何が見えるべきかを書いています。画面の表示が一致しない場合は、そこで止めてください。次のステップを進めても直りません。

![zurg が rex に登録し、ライブラリを送る。Plex アプリは rex 経由で再生し、rex が各ファイルを zurg から読み込む](../assets/rex/how-it-fits.svg)

始める前に知っておいてほしいことが 4 つあります。

- **zurg は、debrid サービスと通信する部分です。** アカウントにあるものを一覧にして、ファイルを配信します。
- **rex は、Plex アプリが話しかける部分です。** メディア用のファイルは持たず、ディスクも必要としません。rclone やマウントも不要です。
- **zurg が rex に自分のことを知らせます。** rex のアドレスを zurg に教えれば、あとは zurg が自動でやります。zurg の情報を rex に入力する必要はありません。
- **zurg と DMM が、各ファイルが何かを判断し、Plex がそれを説明します。** zurg は、各ファイルがどの映画やエピソードかを DMM に問い合わせます。rex は、rex を Plex アカウントに接続した後、Plex 自身のメタデータが付けるポスターとあらすじを使って、そのタイトルを表示します。rex がファイル名から推測することはありません。

rex は個人利用であれば無料です（PolyForm Noncommercial）。スポンサー階層はなく、ダウンロードにアカウントも要りません。このガイドで使う zurg のナイトリー版は、引き続きスポンサー向けリリースです。[rex を自分のアプリで使う](any-source.md) では、zurg なしで rex を動かせます。スマホやテレビボックスしかない場合は、zurg+rex（スマホ上で Plex サーバーを動かす構成）があり、zurg と rex を 1 台で一緒に動かせます。詳しくは [Android ガイド](../zurg/guides/android.md) をご覧ください。

## セットアップの動画を見る {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/5bYEiKL6KCM" title="Real-Debrid · zurg + rex · Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

YouTubeで[英語版](https://youtu.be/5bYEiKL6KCM)または[ブラジルポルトガル語版](https://youtu.be/b58Udk-lKkY)をご覧いただけます。

## 始める前に {#before-you-start}

| 必要なもの | 理由 |
|---|---|
| 電源を入れっぱなしにできるマシン: Linux (Ubuntu 22.04 以降)、macOS、または Windows (64 ビット)。Proxmox LXC でも動きます。特権なしのコンテナで問題ありません。ただし、FUSE を有効にする必要があります (Options > Features > FUSE)。FUSE がないと zurg のインストーラーが `/dev/fuse` の不足で止まります | rex と zurg はサーバーです。Plex アプリは再生を押すたびにこれらにアクセスします。コマンドがシステムによって違う場合は、手順ごとにタブがあります。Linux 向けの [Docker](#run-rex-in-docker) は下のほうで説明しています |
| 1 GB の RAM | 4,062 本の映画と 656 本の番組 (34,678 エピソード) の場合、rex は起動中に 500 MB 未満、ライブラリを閲覧中は約 730 MB を使いました。動画の変換を行うとさらに多く必要です。zurg はあまり必要としません |
| debrid アカウント (Real-Debrid、TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud) または Usenet | 映画や番組の実体はここにあります |
| zurg のスポンサー向けリリースにアクセスできる GitHub アカウント | zurg のナイトリーは非公開の GitHub リリースです。スポンサーになると [gatekeeper](https://gatekeeper.debridmediamanager.com/) がアカウントにアクセス権を付与します。zurg のインストーラーで一度サインインします |
| DMM の API キー。スポンサーになった後に [gatekeeper](https://gatekeeper.debridmediamanager.com/) から取得します (任意) | zurg は各ファイルが何かを DMM に問い合わせます。キーがない場合、zurg はリリース名から判断し、DMM の無料のタイトル検索を使います。一致するタイトルが減り、シリーズ全体で通し番号が付いたアニメは、ファイルの順番のままになります |
| rex 専用に作った新しい Plex アカウント | rex は [Plex アカウントに追加された](#step-3-add-it-to-a-plex-account)後に、Plex からすべてのタイトル、ポスター、概要、エピソード名を取得します。それまでは、タイトルはファイル名のままで、ポスターも表示されません |

このページは rex nightly **2026.10.25 以降**、zurg nightly **2026.10.27 以降** が必要です。

## ステップ 1. zurg をインストールする {#step-1-install-zurg}

**何をするか。** zurg をダウンロードして、debrid アカウントの情報を尋ね、再起動後も自動で立ち上がるサービスとして zurg を起動します。

**なぜ重要か。** rex に表示されるものはすべて zurg から来ています。zurg がライブラリを見られなければ、rex も表示できません。

**Windows と macOS では、Docker Desktop ではなく、下のインストーラーで zurg をインストールしてください。** rex は zurg が指定するアドレスからすべてのファイルを読み込みますが、Docker Desktop の中にある zurg には接続できません。タイトルは表示されても、何も再生できなくなります。

+++ Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
sudo loginctl enable-linger "$USER"
```

zurg は `~/zurg` にインストールされます。2 行目のコマンドは、ログアウトしてもサービスを動かし続けます。
+++ macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```

zurg は `~/zurg` にインストールされます。インストーラーは macFUSE もインストールします。macOS から許可を求められた場合は、**System Settings** の **Privacy & Security** で許可してから再起動してください: [macOS での zurg](../zurg/setup/macos.md)。
+++ Windows
PowerShell で:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

zurg は `$HOME\zurg`（`C:\Users\you\zurg`）にインストールされます。インストーラーは WinFsp もインストールします。その際に管理者の承認を求められます。また、Windows にログインするたびに zurg が起動します: [Windows での zurg](../zurg/setup/windows.md)。
+++

インストーラーはどのサービスを使っているか尋ねます（Real-Debrid の場合は `1` と入力）。その後 API トークンを尋ねます。貼り付けている間、トークンは表示されません。

**表示されるもの。** インストーラーは `PASS` の行が並び、最後に `==> zurg is installed in` と zurg のフォルダーが表示されて終わります。その後 zurg がライブラリを読み込みます。小さいアカウントなら数秒、Real-Debrid に 1,000 件のリリースがあるアカウントならおよそ 10 分です。`http://<this machine>:9999` で zurg のダッシュボードを開いてください。読み込みが終わると、**Library Size** にアイテム数が表示されます。

すでに zurg を使っていますか？ 次のコマンドで更新して再起動してください: `cd ~/zurg && ./zurg update && ./zurg service restart`（Windows の場合は `cd $HOME\zurg; .\zurg.exe update; .\zurg.exe service restart`）。

## ステップ 2. rex をインストールする {#step-2-install-rex}

**何をするか。** rex を `~/rex`(Windows では `$HOME\rex`)にダウンロードし、サービスとして起動します。後続の手順に必要なものはすべてそろいます。後の手順で再起動は必要ありません。再起動が必要なのは、後ろにある任意のセクションだけです。

**なぜ大事か。** rex は Plex アプリが通信する相手です。最初の起動で `rex.db` が作られ、ここにライブラリ、zurg から送られてきたものすべて、視聴履歴が保存されます。

Linux では、zurg と rex を Docker で動かすこともできます。詳しくは [Docker で rex を実行](#run-rex-in-docker) を参照してください。

+++ Linux と macOS
```bash
mkdir -p ~/rex && cd ~/rex
TAG=$(curl -fsSL 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1' | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -1)
P=$(uname -s | tr A-Z a-z)-$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/')
curl -fL "https://github.com/debridmediamanager/rex/releases/download/$TAG/rex-$TAG-$P.tar.gz" | tar xz --strip-components=1
```
+++ Windows
PowerShell で実行します:

```powershell
New-Item -ItemType Directory -Force $HOME\rex | Out-Null; cd $HOME\rex
$tag = (Invoke-RestMethod 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1')[0].tag_name
curl.exe -fLO "https://github.com/debridmediamanager/rex/releases/download/$tag/rex-$tag-windows-amd64.zip"
tar -xf "rex-$tag-windows-amd64.zip" --strip-components=1; Remove-Item "rex-$tag-windows-amd64.zip"
```
+++

これで、お使いのマシン向けの rex の最新ビルド(通常は nightly)を取得します。

rex の LAN IP、つまりホームネットワーク上のアドレスを調べます。Linux では `hostname -I` が複数の値を表示するので、ホームネットワーク側のものを選んでください。`172.17.` で始まるもの(Docker)や `100.` で始まるもの(Tailscale)は除外します。macOS では `ipconfig getifaddr en0` で取得できます(何も表示されない場合は `en1`)。Windows では `ipconfig` の出力で、Wi-Fi または Ethernet のアダプターの下にある **IPv4 Address** を見てください。**このページでは、そのアドレスを `192.168.1.20` と書いています。お使いの値に読み替えてください。** Plex アプリ、zurg、そして自分で実行するコマンドは、すべてこのアドレスで rex に接続します。

**同じマシンで Plex Media Server も動かしていますか?** 下の起動コマンドの末尾に `--port 32500` を付け、コマンドや設定で `32400` と書かれている箇所はすべて `32500` にしてください。Windows のファイアウォールルールも同様です。Plex はすでにポート 32400 と、アプリがサーバーを探すためのポートを使っています。別のポートで動かすと、rex はそれらのポートを Plex に任せます。そうすると、アプリにはマシン名の付いたサーバーが 2 つ表示されます。共有されている方が rex で、その隣に新しいアカウントの名前が出ます。rex を Plex アカウントに登録したら([手順 3](#step-3-add-it-to-a-plex-account))、名前を変更できます。そのアカウントで Plex にサインインした状態で、rex の **Settings**、**General** を開き、**Friendly name** を変更して保存します。その後、下記のように rex を再起動してください。再起動後、Plex アプリには新しい名前で表示されます。

では、rex をサービスとして登録します:

+++ Linux
`~/.config/systemd/user/rex.service` を作成します:

```bash
mkdir -p ~/.config/systemd/user
nano ~/.config/systemd/user/rex.service
```

```ini
[Unit]
Description=rex
After=network-online.target

[Service]
WorkingDirectory=%h/rex
EnvironmentFile=-%h/rex/rex.env
ExecStart=%h/rex/rex
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now rex
journalctl --user -u rex -f
```

rex の **起動コマンド** は `ExecStart` の行です。キーは `~/rex/rex.env` に 1 行に 1 つずつ `NAME=value` の形式で書きます。変更後は `systemctl --user daemon-reload && systemctl --user restart rex` で rex を再起動します。`journalctl --user -u rex -f` でログを確認できます。
+++ macOS
`run.sh` は rex をそのフォルダーで起動し、LaunchAgent はログイン時に `run.sh` を起動します:

```bash
cp ~/rex/examples/run.sh.example ~/rex/run.sh
mkdir -p ~/Library/LaunchAgents
cat > ~/Library/LaunchAgents/com.rex.plist <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.rex</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$HOME/rex/run.sh</string></array>
  <key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$HOME/rex/rex.log</string>
  <key>StandardErrorPath</key><string>$HOME/rex/rex.log</string>
</dict></plist>
PLIST
launchctl load ~/Library/LaunchAgents/com.rex.plist
tail -F ~/rex/rex.log
```

rex の **起動コマンド** は `~/rex/run.sh` の最終行です。キーは `~/rex/rex.env` に 1 行に 1 つずつ `NAME=value` の形式で書きます。変更後は `launchctl kickstart -k gui/$(id -u)/com.rex` で rex を再起動します。`tail -f ~/rex/rex.log` でログを確認できます。

rex は、Mac にログインしている間だけ動きます。自動的に再起動する Mac で使う場合は、自動ログインを有効にしてください(**System Settings**、**Users & Groups**)。macOS のファイアウォールが有効なら、macOS が許可を求めてきた時点で rex を許可するか、ファイアウォールの **Options** に `~/rex/rex` を追加してください。
+++ Windows
**管理者として**実行した PowerShell を開き、`cd $HOME\rex` で rex のフォルダーに移動します。まず `run.cmd` を作成します。これは rex をそのフォルダーで起動し、ログを `rex.log` に書き出すファイルです。メモ帳がファイルの作成を促すので、そのまま作成してください:

```powershell
notepad run.cmd
```

```bat
@echo off
cd /d "%~dp0"
rex.exe 2>> rex.log
```

保存します。次に、Windows ファイアウォールで rex のポートと 2 つの検出用ポートへのネットワークを許可し、Windows がスタートアップ時から、ログインの有無に関係なくバックグラウンドで rex を実行するように設定します:

```powershell
New-NetFirewallRule -DisplayName rex -Protocol TCP -LocalPort 32400
New-NetFirewallRule -DisplayName "rex discovery" -Protocol UDP -LocalPort 32410,32414
$boot = New-ScheduledTaskTrigger -AtStartup; $boot.Delay = 'PT1M'
$watch = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -Priority 4 -ExecutionTimeLimit 0 -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType S4U
Register-ScheduledTask rex -Action (New-ScheduledTaskAction -Execute "$HOME\rex\run.cmd") -Trigger $boot, $watch -Principal $principal -Settings $settings
Start-ScheduledTask rex; Start-Sleep 3
Get-Content rex.log -Wait
```

rex の **起動コマンド** は `run.cmd` の `rex.exe` の行です。キーはその上に、1 行に 1 つずつ `set NAME=value` の形式で書きます。変更後は、管理者として実行した PowerShell で `Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex` を実行すると rex が再起動します。`Get-Content $HOME\rex\rex.log -Wait` でログを確認できます。

PowerShell で手動で rex を起動したのですか? その場合、ログはその PowerShell のウィンドウにしか出ず、`rex.log` は作られません。また、再起動後に rex を起動するタスクもありません。rex はデータベースと所有権の情報を、起動したフォルダーに保存します。そのため、別のフォルダーから起動した rex は、新しい未登録のサーバーになってしまいます。Ctrl+C で停止し、rex のフォルダーから同じフラグを付けて起動し直してください。できればタスクを設定するのが望ましいです。

rex はウィンドウなしで動くので、誤って閉じてしまうことはありません。Windows は起動から 1 分後に、ログインの有無にかかわらず rex を起動します。もし停止しても、2 つ目のトリガーが 5 分以内に再度起動します。古いバージョンで、ログオン時にウィンドウで起動するタスクを使っていた場合は、先にそのタスクを削除してください。管理者として実行した PowerShell で `Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex` を実行し、その後に上のブロックを実行します。

`-Priority 4` を付けると、rex は通常のプログラムとして動きます。これがないと Windows はタスクの優先度を下げ、メモリも真っ先に取り上げます。その結果、PC に空きメモリがあるのに Plex が止まることがあります。このページの古いバージョンで作られたタスクには、この設定がありません。管理者として実行した PowerShell で一度だけ設定してください。2 行目は rex を再起動します:

```powershell
$t = Get-ScheduledTask rex; $t.Settings.Priority = 4; Set-ScheduledTask -InputObject $t
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

PowerShell では、このページで `curl` と書かれている箇所に `curl.exe` と入力してください。Windows PowerShell の `curl` は別のコマンドです。
+++

**表示されるはずの内容。** 最初の数行に次のような出力が見えます:

```
INFO    seeded rex.db: an empty library named yourhost, machine=...
INFO    no source yet: a source registers itself once pointed at this server (PUT /rex/sources/{name}, docs/feed-api.md)
INFO    claim state: unclaimed
INFO    rex on http://192.168.1.20:32400  machine=...  items=0  parts=proxy
```

rex はマシン名で自分を名乗ります。Plex アプリにはその名前が表示されます。`no source yet` と出るのは正常です。zurg にはまだ rex のことを伝えていないからです。ログは開いたままにしておいてください。

## ステップ 3. Plex アカウントに追加 {#step-3-add-it-to-a-plex-account}

**何をするか** rex を Plex アカウントに登録し、本物の Plex Media Server と同じように扱えるようにします。そのうえで、自分のアカウントと共有します。

**なぜ必要か** rex は各タイトルの名前、ポスター、あらすじ、エピソード名を Plex 自身のメタデータから取得します。そして、アカウントに登録されてからでないと Plex に問い合わせられません。登録前に zurg が送ってきたタイトルは、登録された時点で名前が付きます。また、Fix Match が使えるようになり、"unclaimed" の通知も消えます。[自宅の外で rex を使う](#use-it-outside-your-home-optional)にも、この登録が必要です。

**この作業には自分のアカウントではなく、新しい Plex アカウントを使ってください。** rex は Plex が作ったものではなく、Plex は rex を登録したアカウントに対して措置を取る可能性があります。視聴履歴、友達、Plex Pass のある本来のアカウントを守るために、まず [plex.tv](https://www.plex.tv) で新しい無料アカウントを作ってください。メールアドレスは他で使っていないものを選びます。そのアカウントに rex を登録し、rex を自分のアカウントと共有します。その後は、友達のサーバーを見るのと同じように、自分の名前でサインインして視聴します。この手順が終わるまで、rex は何も再生しません。

### 新しいアカウントに rex を登録 {#register-rex-on-the-fresh-account}

1. [plex.tv](https://www.plex.tv) に **新しく作ったアカウントで** サインインし、[plex.tv/claim](https://www.plex.tv/claim) を開いてコードをコピーします。コードの有効期限は約5分です。
2. rex のマシンで（Windows では `curl.exe`）:

   ```bash
   curl -X POST "http://192.168.1.20:32400/myplex/claim?token=claim-xxxxxxxxxxxx"
   curl -s http://192.168.1.20:32400/identity
   ```

**表示されるはずの内容。** 2つ目のコマンドは `claimed="1"` と表示され、rex のフォルダに `claim_state.json` ができています。このファイルはバックアップしておいてください。これがないと、新しいコードでもう一度 claim する必要があります。このファイルが存在する間、rex は2回目の claim を受け付けません。

### 自分のアカウントと共有 {#share-it-with-your-own-account}

1. まだ新しいアカウントでサインインした状態で、[app.plex.tv](https://app.plex.tv) を開き、**Settings**（レンチのアイコン）、**Manage Library Access**、**Grant Library Access** の順にクリックします。
2. 自分のアカウントのユーザー名またはメールアドレスを入力し、rex サーバーと、**Movies** と **TV Shows** の両方のライブラリを選んで、招待を送ります。
3. サインアウトして、**自分自身の**アカウントでサインインし、招待を承諾します。招待はメールと app.plex.tv の両方に届きます。

![app.plex.tv の設定にある Manage Library Access と Grant Library Access ボタン](../assets/rex/20-plex-manage-library-access.webp)

![rex サーバーの Movies と TV Shows にチェックが入った Grant Library Access のダイアログ](../assets/rex/21-plex-grant-library-access.webp)

**表示されるもの。** 自分のアカウントでサインインすると、Plex アプリの自分のサーバーの横に rex サーバーが表示され、両方のライブラリが並びます。次のステップまでは中身は空っぽです。rex での視聴履歴は自分だけのものになり、新しいアカウントの履歴とは別に保存されます。家族など他の人と共有したい場合も、同じ手順で進めてください。

## ステップ 4. zurg を rex に接続する {#step-4-connect-zurg-to-rex}

**何をするか。** zurg に rex の場所を教えます。zurg は自分を rex に紹介し、ライブラリ全体を送ります。各ファイルの映像と音声の詳細も読み取って送り、その後は変更があるたびに送信します。

**なぜ重要か。** これは両者をつなぐ唯一のリンクです。rex には zurg 用の設定がありません。`rex_url` がないと rex は空のままです。`rex_url` は常に、ネットワーク上の rex の素の `http://` アドレスにしてください。[自宅の外から使う](#use-it-outside-your-home-optional) で説明している HTTPS のアドレスは使えません。rex は、自分のネットワークからの zurg の送信だけを受け付けるためです（[ポートを非公開にする](#keep-the-port-private)）。DMM キーがあれば、zurg は DMM に各ファイルがどの映画やエピソードかを問い合わせられます。キーがなくても zurg は名前から推測しますが、一致する作品は少なくなります。

同じキーが設定に2回あると、zurg は起動しません。また、ダッシュボードにキーを入力すると、zurg は `dmm_api_key` を設定ファイルに書き込みます。DMM キーがない場合は、`dmm_api_key` を書かないでください。

+++ Linux and macOS
まず、zurg の設定にどちらかの行がすでにあるか確認します:

```bash
grep -n '^rex_url:\|^dmm_api_key:' ~/zurg/config.yml
```

行が表示されたら、そのキーはすでに設定されています。`nano ~/zurg/config.yml` で書き換え、下の `printf` からは外してください。

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' >> ~/zurg/config.yml
cd ~/zurg && ./zurg service restart
```
+++ Windows
`notepad $HOME\zurg\config.yml` で zurg の設定を開きます。すでに `rex_url:` または `dmm_api_key:` の行がある場合は、その行を書き換えます。足りないものは末尾に追加してください:

```yaml
rex_url: http://192.168.1.20:32400
dmm_api_key: your_dmm_key
```

保存して zurg を再起動します:

```powershell
cd $HOME\zurg; .\zurg.exe service restart
```
+++

**表示されるもの。** zurg がライブラリを再読み込みすると、zurg のログ（`~/zurg/logs/zurg.log`、Windows では `$HOME\zurg\logs\zurg.log`）に `DMM placed N releases` と表示されます（DMM キーがない場合は `Placed N releases by their names (no DMM sponsor key)`）。rex のログには次のように出力されます:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg upsert: 0 created, 0 updated, 200 held, 0 unchanged, 0 rejected
INFO    FEED identified "Sintel.mp4" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 2 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

rex は `registered at` の行にあるアドレスから各ファイルを読み取るため、そのアドレスで zurg に到達できる必要があります。rex がこの行を再度出力するのは、アドレスが変わったときだけです。

`held` は、zurg がそのファイルの詳細をまだ読み取っていないことを意味します。zurg はライブラリの読み込みが終わるとすぐに、一度に1つのリリースずつ詳細の読み取りを始めます。シーズンパックのエピソードはまとめて届きます。DMM キーがあれば、DMM が保存している詳細から1分あたり最大約20リリースが届きます。大きなライブラリでは、読み込みが完了するまで数時間かかることがあります。各タイトルは、詳細が届くたびに rex に表示されます。後から debrid サービスのアカウントに追加したものは、zurg が読み取ると自動的に表示されます。

**うまくいかない場合。**

- rex のログに何も出ていない場合: zurg がまだライブラリを読み込んでいるか、zurg が古いか（[ステップ1](#step-1-install-zurg) のとおり更新してください）、`rex_url` にタイプミスがあります。`grep 'rex feed' ~/zurg/logs/zurg.log | tail -n 5` で zurg 側の状況を確認できます（Windows では `Select-String 'rex feed' $HOME\zurg\logs\zurg.log | Select-Object -Last 5`）。`rex feed: pushing the library to ...` の行がなければ、zurg は `rex_url` を読めていません。`rex feed: snapshot failed, retrying in ...` と出ている場合は、zurg がそのアドレスで rex に到達できていません。
- タイトルが `held` のままで、zurg が `Cannot probe file ...` と記録する場合: debrid サービスからの最初の読み取りに失敗しています。zurg は自動で再試行します。すぐに試したい場合は、zurg のダッシュボードの **Utilities** にある **Analyze & Tag Library**（下の画面）を使ってください。

  ![Utilities ページにある Analyze & Tag Library 付きの zurg の Library Management カード](../assets/rex/72-zurg-analyze-tag.webp)

- タイトルは届くのに `identified` の行が出ない場合: zurg は名前で一致させられませんでした。`dmm_api_key` を設定していて、そのキーがスポンサーのものでない場合、zurg は `DMM refused the API key for placement` と記録します。その場合、zurg は名前による一致を使い、翌日（または再起動時にすぐ）キーを再試行します。
- タイトルは表示されるのに再生できない場合: rex は `registered at` のアドレスで zurg に到達できません。[問題が起きたとき](#when-something-is-wrong) の `upstream failed` の行で確認できます。

複数の zurg を動かしている場合（debrid サービスごとに1つずつ）は、追加の行 `rex_source: rd`、`rex_source: tb` などで、それぞれに個別の名前を付けてください。同じライブラリに反映されます。

### DMM がファイルを配置する理由 {#why-dmm-places-the-files}

ファイル名のエピソード番号は、Plexアプリに表示されるエピソード一覧と異なることがよくあります。DMMは各ファイルが実際にどこに属するかを把握しています：

| リリース | ファイル名上の番号 | 実際の位置 |
|---|---|---|
| `[Erai-raws] Hibike Euphonium 3 - 01` | シーズン1・エピソード1 | Sound! Euphonium シーズン3・エピソード1 |
| `[HorribleSubs] One Piece - 486` | エピソード486 | シーズン13・エピソード486 |
| `Firefly.S01E02.The.Train.Job` （DVD順） | エピソード2 | エピソード1、"The Train Job" |

zurgが配置できないファイルは、未一致のまま残ります。映画の場合はファイルと同じタイトルで表示され、リリース名のままの番組に入ったエピソードは、ファイルの順番どおりに番号が振られます。DMMのキーがあれば、zurgは1日後にDMMへ再度問い合わせます。また、Plexアプリで**Fix Match**を使えば、自分で直すこともできます。その際は、rexを所有している新しいアカウントでサインインしてください（rexは共有先のアカウントでは受け付けません）。Fix Matchで直したタイトルは、設定したとおりのまま残ります。

![Plexアプリで映画の⋯メニューを開き、Fix Matchが表示されている様子](../assets/rex/30-plex-fix-match-menu.webp)

![選択する検索結果が表示されたFix Matchダイアログ](../assets/rex/31-plex-fix-match-results.webp)

zurgのダッシュボードには、各リリースに対して何をしたかが表示されます。**Torrent Manager**でリリースを開き、**Placement**を確認してください。**Place again**を押すと、もう一度DMMに問い合わせます。**External ID**にIMDb IDを入力すると、そのIDをもとに配置されます。

![zurgのTorrent Managerにあるリリースページ。External IDとPlacementセクションが表示されている様子](../assets/rex/70-zurg-placement-row.webp)

## ステップ 5. 何か視聴してみる {#step-5-watch-something}

**What it does.** rex を Plex アプリで開きます。ほかの Plex サーバーを開くのと同じ手順です。

**Why it matters.** これがこの設定の目的です。また、最後のつながりが確認できます。つまり、視聴中に rex が zurg からファイルを読み込めているかどうかです。

同じホームネットワーク上にある、スマートフォン、テレビ、またはパソコンの Plex アプリ（Web ブラウザーではなくアプリ）を開きます。rex がマシン名の下に **Movies** と **TV Shows** とともに表示されます。映画を選んで再生を押してください。

![A Plex app showing the rex server's Movies and TV Shows in the sidebar beside a grid of films](../assets/rex/10-plex-server-libraries.webp)

自宅では、ほかに必要なものはありません。Plex アプリは Plex 独自のローカル検出機能で rex を見つけ、ネットワーク経由で接続します。そのためには、デバイスが rex と同じネットワーク上にある必要があります（ゲスト Wi-Fi や別の VLAN ではだめです）。検出は UDP ポート 32410 と 32414 で行われるため、rex のマシンのファイアウォールでこれらを通す必要があります（Windows では、手順 2 のファイアウォールルールでこれが行われます）。rex がポート 32400 を使っている場合、rex は検出に応答します。Plex が同じマシンで動いているために rex をポート 32500 に移した場合、検出は Plex に任されるため、アプリは [共有されている](#share-it-with-your-own-account) Plex アカウント経由で rex を見つけます。Web ブラウザーで app.plex.tv を開いても、自宅では動作します。rex が登録された後に [rex-direct](#rex-direct) が rex に割り当てる HTTPS アドレスを使います（rex nightly 2026.11.02 以降）。初回は Chrome が app.plex.tv にローカルネットワーク上のデバイスへのアクセスを許可するか尋ねるので、許可してください。`http://192.168.1.20:32400/web` は Plex Web ではありません。rex には独自の Web アプリがなく、そのページは rex が登録済みかどうかと、どこで視聴できるかを示すだけです。

**What you should see.** ほかの Plex サーバーと同じように、ポスター、タイトル、公開年が表示され、映画が再生されます。

起こりうることが 2 つあります。

- **"yourhost server is unclaimed and not secure".** Plex アプリは、Plex アカウントに登録されていないサーバーに対してこの表示を出します。登録されるまで rex は何も再生しません。[手順 3](#step-3-add-it-to-a-plex-account) を行ってください。自分のアカウントでサインインした状態で **Claim it now** を押さないでください。押すと rex が自分のアカウントに登録されてしまいます。
- **"This server is not powerful enough to convert video".** すべてのデバイスですべてのタイトルが失敗する場合は、再生を押した直後の rex のログを確認してください。そこに `upstream failed` や `502` があれば、rex が zurg に到達できていないということで、FFmpeg では解決しません。[問題が起きたとき](#when-something-is-wrong) の `upstream failed` の行に対処方法があります。一部のファイルだけが失敗する場合（特に Web ブラウザーでの再生）、そのデバイスはファイルをそのままでは再生できません。多くは AC3 や DTS の音声です。テレビやスマートフォンの Plex アプリはほとんどのファイルをそのまま再生できます。すべてをどこでも再生できるようにするには、[Converting video](#converting-video-optional) を設定してください。

`movies` と `shows` 以外の zurg のフォルダー（たとえば `anime`）には、特別な設定は必要ありません。各ファイルは zurg がそれを何と判断したかに従って **Movies** か **TV Shows** に振り分けられます。zurg が判断できないファイルは、エピソードであっても **Movies** に入ります。

それらのフォルダーに専用のライブラリを持たせたい場合は、zurg の `config.yml` でそのフォルダーの下に、映画のフォルダーには `rex_movies`、番組のフォルダーには `rex_shows` を追加します。両方を含む場合のみ両方を書いてください。フィルターの横に書き、[手順 4](#step-4-connect-zurg-to-rex) のとおり zurg を再起動します。それぞれがライブラリを 1 つ作ります。中身が空でも作られます。たとえば映画のフォルダーに `rex_shows` を付けると、空の TV ライブラリができます。DMM はフォルダーのファイルの一部を映画として、一部をエピソードとして配置します。タイトルを持たない種類のものは **Movies** か **TV Shows** に入ります。

```yaml
directories:
  anime:
    rex_shows: Anime
    rex_movies: Anime Movies
  films:
    rex_movies: Films
```

zurg が読み込まれると、rex は **Anime**、**Anime Movies**、**Films** を作り、`anime` にすでにあったものをそのまま移動します。視聴履歴、Fix Match、編集内容もすべて引き継がれます。開いている Plex Web では、サイドバーの **More** に直ちに表示され、ピン留めもできます。[手順 3](#share-it-with-your-own-account) のとおり、自分のアカウントと共有してください。Plex アプリで自由に名前を変更できます。ライブラリを削除すると、削除したままになり、そのファイルは **Movies** または **TV Shows** に戻ります。ただし、zurg のフォルダーを表示する **Add Library** のフォルダー一覧から再度追加すれば復活します。後で zurg の設定から `rex_shows` や `rex_movies` を削除しても、rex が作ったライブラリは空でも残ります。削除するには、新しいアカウントでサインインして Plex アプリから行ってください。ライブラリが表示されない場合は、zurg のログか rex のログに理由が書かれています。

![Add Library's folder picker listing the source's folders anime, kids and movies](../assets/rex/14-plex-add-library-folders.webp)

!!!warning Deleting in a Plex app deletes from your debrid account
新しいアカウントでサインインした状態で、映画やエピソードの **Delete** を押すと、zurg 上のファイルも削除されます。ファイルが 1 つも残らなくなると、zurg はそのトレントを debrid アカウントから削除します。rex と共有しているアカウント（自分のアカウントも含む）は削除できません。削除を無効にするには、新しいアカウントで app.plex.tv を開き、**Settings**、rex サーバーの **Library**、**Show Advanced** の順に進み、**Allow media deletion** のチェックを外して保存します。すると rex はすべての削除を拒否します。
!!!

![The rex server's Library settings with Show Advanced open and Allow media deletion outlined](../assets/rex/32-plex-allow-media-deletion.webp)

debrid アカウントからタイトルが別の方法で消えた場合（そこで削除された場合や zurg によって削除された場合）は、Plex と同じように rex のライブラリのごみ箱に移ります。タイトルは利用不可の状態で残り、視聴履歴も保持されます。zurg が再び取得すれば、元の状態で戻ります。ライブラリの **Empty Trash** を押すと完全に削除されます。**Empty trash automatically after every scan**（Settings、Library）を有効にすると、スキャンのたびに自動で削除されます。この設定は初期状態では無効です。

**Back up** rex のフォルダーにある `rex.db`（ライブラリ、視聴履歴、zurg のログイン情報が含まれるので、非公開で保管してください）と、それらができたら `claim_state.json` と `rex-direct.json`（登録情報と rex-direct の証明書の鍵）もバックアップします。

+++ Linux and macOS
```bash
sudo apt install -y sqlite3    # once, on Linux; macOS has it
mkdir -p ~/rex-backup
sqlite3 ~/rex/rex.db ".backup $HOME/rex-backup/rex.db"
cp ~/rex/*.json ~/rex-backup/
```
+++ Windows
Windows には `sqlite3` がないため、管理者として PowerShell で、rex を一時停止してからコピーします。その際、rex が途中で再起動しないように、そのタスクを無効にしておきます。`rex.db` と、同じ名前で始まる 2 つのファイルをコピーします。

```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
New-Item -ItemType Directory -Force $HOME\rex-backup | Out-Null
Copy-Item $HOME\rex\rex.db*, $HOME\rex\*.json $HOME\rex-backup
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++

Docker では、ファイルは `~/rex/config` にあり、root だけが読めます。コンテナー内からバックアップするには、`docker exec rex sqlite3 /config/rex.db ".backup /config/rex.db.bak"` を実行し、続けて `mkdir -p ~/rex-backup && sudo cp ~/rex/config/rex.db.bak ~/rex/config/*.json ~/rex-backup/` を実行します。

[バックアップを復元](#restore-a-backup) で元に戻せます。

これで完了です。以下のセクションは任意です。

## 家の外から使う (任意) {#use-it-outside-your-home-optional}

**機能。** rexにHTTPSのアドレスを与え、外出先のPlexアプリからアクセスできるようにして、そのアドレスをplex.tvに登録します。

**重要な理由。** 外出先では、app.plex.tvはHTTPSのアドレスにしか接続できず、他のPlexアプリもHTTPSを優先します。本物のPlexサーバーはPlexの中継サーバーにフォールバックできますが、rexにはそれができないため、どのように接続させるかを自分で選ぶ必要があります。rexは先に[claim](#step-3-add-it-to-a-plex-account)しておく必要があり、インターネットに面したプロキシを使う場合は`/rex/`をブロックしてください（[ポートを非公開にする](#keep-the-port-private)）。

**Plex Pass.** Plex Webは、どちらのアカウントにもPlex PassやRemote Watch Passがなくても、外出先で再生できます。他のPlexアプリについては、外出先での動作は検証していません。

デフォルトのプロキシモードでは、外出先での再生速度は自宅回線の**アップロード**速度に制限されます。20 Mbit/sのアップロードなら、1080p WEB-DLを1本快適に流せますが、リミュックは無理です。

### どちらを使うか {#which-one-to-use}

| 状況 | 使うもの | 理由 |
|---|---|---|
| ルーターにパブリック IP があり、ポート転送ができる | **[rex-direct](#rex-direct)**(一番簡単) | デフォルトで有効です。ポート転送を1つ設定するだけです。DMM が rex に名前と証明書を割り当て、その名前を自宅の IP に向け続けます |
| 視聴するデバイスに Tailscale を入れられる | **[Tailscale serve](#tailscale-serve)**(一番おすすめ) | ルーターで開けるポートはありません。どのインターネット接続の裏でも動きます。証明書は自動で更新され、tailnet の外からは rex に届きません |
| Tailscale を入れられないデバイス(友人のテレビ、ホテルのデバイスなど)で、ルーターにパブリック IP がある | 自分のドメイン、または無料の `sslip.io` 名を使う **[Caddy](#caddy)** | 間に誰も挟まない直接接続で、無料の証明書は自動で更新されます。ポート 443 を転送します |
| 接続にパブリック IPv4 がない(CGNAT や DS-Lite。ケーブル、モバイル、一部の光回線で多いです)が、IPv6 はある | **[IPv6 経由の rex-direct](#rex-direct-over-ipv6)** | ポート転送も借りるものも不要です。ポート 32400 への通信を IPv6 経由で許可します。視聴するデバイスも IPv6 が必要ですが、ほとんどのモバイル回線では使えます |
| 接続にパブリック IP がまったくない、または視聴先のネットワークが IPv6 に対応していない。さらに Tailscale を入れられないデバイスもある | **[小さな VPS](#a-small-vps)** | rex にはリレーがなく、今後も追加される予定はありません。レンタルした VPS がパブリック IP を持ち、トンネルが通信をすべて rex へ運びます。帯域は VPS の全速です |

おすすめしないもの:

- **Cloudflare Tunnel。** プロキシのテストでは、トンネルが最初の `Range` ヘッダーを落とし、rex はファイル全体を送ってしまいました。[直接ダウンロード](direct-download.md)を使うと、プレーヤーはプロバイダーのリンクをたどり、動画についてはトンネルを迂回できます。変換処理や、リダイレクトなしで配信されるファイルは、引き続き rex とトンネルを通ります。`redirect-only` モードでは、その再生は失敗します。プレーヤーはどのモードでもトンネル経由で rex からポスターやライブラリの詳細を取得します。
- **Tailscale Funnel、ngrok などのホスト型トンネル。** 帯域や月間のデータ量に上限があり、映画1本でもすぐに使い切ってしまいます。Tailscale Funnel は rex 全体、つまり zurg が通知を送る API も公開してしまいます。インターネット上の誰もが、そのライブラリに追加したり削除したりできてしまいます。
- **rex-direct も自前の証明書もなしにポート 32400 を転送すること。** Plex アプリは平文の HTTP アドレスを受け取ることになり、app.plex.tv がそれを拒否します。

### rex-direct

rex-direct は DMM の plex.direct の代わりとなるもので、デフォルトで有効になっています。ルーターでポート 32400 (TCP) を rex のマシンに転送してください。それだけで完了で、再起動は不要です。

ポートを転送するのは、その1つだけにしてください。ルーターでそれ以外に通しているものは、インターネット全体に公開されたままになります。特に Windows のリモートデスクトップ (RDP、ポート 3389) は要注意です。ポート転送で外に出すのではなく、Tailscale などの VPN を使って接続してください。

rex が登録されると、DMM から 2 つの名前が届きます。1 つ目は `<hash>.rex-direct.debridmediamanager.com` で、ご自宅の公開 IP を指します。2 つ目は `lan.<hash>.rex-direct.debridmediamanager.com` で、rex の LAN IP を指します。どちらも同じ証明書で保護されます。最初の証明書の発行には数分かかります。rex のログには発行中であることが表示され、その後 `rex-direct:` で始まる行に各名前が表示されます。
新しい自宅の IP や証明書の更新は、自動的に反映されます。1 つの Plex アカウントに登録できる rex-direct の名前は最大 10 個です。
自宅では、app.plex.tv を含む Plex アプリから `lan.` の名前を使えます。この名前は ご自宅のネットワーク経由で rex に直接届くので、ポート開放が必要なのは外出先からの接続だけです。
app.plex.tv では、Chrome から確認を求められたらローカルネットワーク上のデバイスへのアクセスを許可してください。許可しないと公開名にフォールバックし、そちらはポート開放が必要になります。
[期待される結果](#what-you-should-see) で、両方の名前を確認できます。

ルーターで rex に別の外部ポートを転送している場合は、[ステップ 2](#step-2-install-rex) に示す手順に従って、お使いのシステム向けに `REX_DIRECT_PORT=<that port>` というキーを追加し、rex を再起動してください。ポート転送では zurg の送信先である API は開放されません。詳しくは [ポートを非公開にする](#keep-the-port-private) を参照してください。

### rex-direct over IPv6

パブリックIPv4がなく（CGNATまたはDS-Lite）、IPv6が使える回線向けの設定です。DMMがIPv6アドレスでrexに接続し、同じサーバーであることを確認できたら、rex-directの名前もそのアドレスを指すように設定します。rex nightly 2026.11.08以降が必要で、Dockerではホストネットワーキングを使ってください。

IPv6にはポートフォワードもポートマッピングもありません。rexは内側と外側で同じポートを使う必要があるため、`REX_DIRECT_PORT`は未設定のままにしてください。ルーターのファイアウォールで、IPv6経由でrexマシンのポート32400へのTCP接続を許可します。rexは起動後（またはclaimされた後）1分でIPv6を公開し、その後は6時間ごとに公開します。そのため、ルールはrexを起動する前に追加するか、追加後にrexを再起動してください。1分ほどすると、ログに両方のアドレスが表示されます。

```
rex-direct: https://<hash>.rex-direct.debridmediamanager.com:32400 -> <IPv4> and <IPv6>
```

数分以内に`and <IPv6>`を含む行が表示されない場合、DMMはIPv6経由でrexに到達できていません。ファイアウォールのルールと、Dockerのrexがホストネットワーキングを使っているかを確認してください。Windowsでは、rexはWindowsの一時的なIPv6アドレスを公開します。このアドレスは約1日ごとに置き換えられます。一時アドレスを無効にするには、管理者権限のPowerShellで`netsh interface ipv6 set privacy state=disabled`を実行し、その後rexを再起動して固定のアドレスを公開させてください。ログの行にある`<IPv4>`はプロバイダーの共有アドレスで、rexには届きません。そのため、視聴に使うデバイスもIPv6に対応している必要があります。多くのモバイル回線はIPv6に対応しています。IPv4しかないホテルやオフィスのネットワークからは、この方法ではrexに接続できません。

### Tailscale serve

[Tailscale](https://tailscale.com/download) を rex のマシンと、視聴に使うデバイスの両方にインストールして、同じアカウントでサインインしてください。そのあと rex のマシンで:

```bash
sudo tailscale serve --bg 32400
```

Windows では、`sudo` を付けずに PowerShell を管理者として実行してください。macOS では、`sudo` を付けずに Tailscale アプリの[コマンドラインツール](https://tailscale.com/kb/1080/cli)を使ってください。

アドレスが表示されます。例えば `https://myhost.tailnet.ts.net` のような形式です。これに `:443` を付けて rex に渡します。[ステップ2](#step-2-install-rex) の rex の起動コマンドの末尾に `--announce-url https://myhost.tailnet.ts.net:443` を追加して、rex を再起動してください。

Tailscale はデバイス同士を直接つなぐので、ストリームは（そうした通信をブロックするネットワーク上を除き）Tailscale のサーバーを経由しません。

### Caddy

rex のマシンへ、ルーターのポート 443 を転送する必要があります。そして、自宅の IP アドレスに名前を付けます：

- **独自ドメインがある場合:** `rex.example.com` などの `A` レコードを、自宅の IP を指すように設定します。
- **ドメインがない場合:** グローバル IP の数字を使って `1-2-3-4.sslip.io` を使います（`curl -s ifconfig.me` で確認できます）。この名前は常にその IP に解決されます。IP が変わったら、名前も更新してください。

[Caddy](https://caddyserver.com/docs/install) をインストールし、この Caddyfile を用意します（Linux パッケージの場合は `/etc/caddy/Caddyfile`。macOS と Windows では、専用のフォルダに `Caddyfile` という名前のファイルを置きます。そのフォルダで `caddy run` を実行すると読み込まれます）：

```
rex.example.com {
	respond /rex/* 403
	reverse_proxy 192.168.1.20:32400
}
```

`respond /rex/* 403` により、zurg がプッシュ先にしている API はインターネットからアクセスできなくなります。zurg は引き続き `http://192.168.1.20:32400` でアクセスできます。その後、Caddy を再読み込みします（Linux パッケージなら `sudo systemctl reload caddy`）。macOS と Windows では、代わりにフォルダ内で `caddy run` を起動し、[ステップ 2](#step-2-install-rex) で rex を動かし続けているのと同じ方法で、起動したままにしてください。Windows では、ステップ 2 で 32400 に行ったのと同様に、TCP ポート 443 もファイアウォールで許可してください。

Caddy は、ファイルを読み込むときに証明書を取得し、自動で更新します。rex の起動コマンドの末尾に `--announce-url https://rex.example.com:443` を付けて、rex を再起動してください。

### 小さな VPS {#a-small-vps}

公開IPがまったくない場合や、IPv6のないネットワークで視聴する場合は、[IPv6経由のrex-direct](#rex-direct-over-ipv6)の代わりに、rexを通るすべてのストリームをVPSが運ぶことになります。rexにはリレーがなく、今後も追加される予定はありません。そのため、レンタルしたサーバーがルーターの代わりを務めます。公開IPを持ち、rexのマシンからそこへトンネルを張ることで、すべての通信をrexへ届けます。公開IPv4があるVPSであれば、どれでも使えます。月額数ユーロほどです。**外出先で視聴する分の月間トラフィックが含まれるプランを選んでください。** すべてのバイトがこのVPSを通るため、データ上限の小さいプランではすぐに使い切ってしまいます。

必要なものは、VPSのIP（以下では`1.2.3.4`）、VPSで開放されたポート443、80、7000、そしてトンネル用の長いランダム文字列です（`openssl rand -hex 32`で生成できます）。

**VPSでの作業:** [frp](https://github.com/fatedier/frp/releases)（`frps`プログラム）と[Caddy](https://caddyserver.com/docs/install)をインストールします。`frps.toml`を作成します。

```toml
bindPort = 7000
auth.token = "your-long-random-string"
proxyBindAddr = "127.0.0.1"
```

`proxyBindAddr`により、トンネルの終端はVPSのループバックに置かれるため、インターネットからrexに届くのはCaddy経由のみになります。`/etc/caddy/Caddyfile`を作成します。VPSのIPを指す無料の名前`1-2-3-4.sslip.io`（常にそのIPを指す）か、そこに向けた独自ドメインを使ってください。

```
1-2-3-4.sslip.io {
	respond /rex/* 403
	reverse_proxy 127.0.0.1:32400
}
```

`respond /rex/* 403`により、zurgが送信先とするAPIがインターネットからアクセスできないようになります。`frps -c frps.toml`をサービスとして起動し、`sudo systemctl reload caddy`を実行してください。

**rexのマシンでの作業:** こちらにもfrp（`frpc`プログラム）をインストールし、`frpc.toml`を作成します。

```toml
serverAddr = "1.2.3.4"
serverPort = 7000
auth.token = "your-long-random-string"

[[proxies]]
name = "rex"
type = "tcp"
localIP = "192.168.1.20"
localPort = 32400
remotePort = 32400
```

サービスとして実行します。Linuxでは、たとえば`~/.config/systemd/user/frpc.service`に`ExecStart=%h/frp/frpc -c %h/frp/frpc.toml`と`Restart=always`を記述します。macOSとWindowsでは、[手順2](#step-2-install-rex)でrexを起動するのと同じ方法で`frpc -c frpc.toml`を起動してください。次に、rexの起動コマンドの末尾に`--announce-url https://1-2-3-4.sslip.io:443`を付け、キー`REX_DIRECT_URL=off`を追加して、rexを再起動します（CGNATの背後では、rex-direct名のIPv4でrexに到達できないため、plex.tvに一覧表示しないようにします）。これで、自宅のapp.plex.tvも VPS経由で接続されます。自宅の他のPlexアプリは、引き続きrexに直接接続します。

### 期待される結果 {#what-you-should-see}

```bash
curl -s https://lan.<hash>.rex-direct.debridmediamanager.com:32400/identity
```

は、家のコンピュータ上で rex の `machineIdentifier` を示す短い XML ページを表示します。`curl` は、アドレスまたはその証明書が間違っていると何も表示しません。自分のアドレスを使ってください。rex は起動時に `rex-direct: https://lan.<hash>.rex-direct.debridmediamanager.com:32400 -> 192.168.1.20 (LAN)` のように記録します（`REX_DIRECT_URL=off` の場合は表示されません）。外のアドレスに `/identity` を付けて、Wi-Fi をオフにしたスマホのブラウザで開いてください。rex-direct の場合は、rex のもう一方の `rex-direct:` 行のアドレスを使います。Tailscale serve の場合は `https://myhost.tailnet.ts.net` で、スマホで Tailscale をオンにしたときだけ開けます。証明書の警告なしに、短い XML ページが表示されれば成功です。

スマホで開けない場合は、ポートが転送されていないか（または [IPv6 経由](#rex-direct-over-ipv6) で受け付けられていない）、接続が IPv6 なしの CGNAT の背後にあるか、rex が IPv6 経由でしか届かず、スマホのネットワークに IPv6 がないか、rex-direct の証明書がまだ発行中か（発行中は rex のログにその旨が出ます）を確認してください。

rex のログには、通知しているアドレスが書かれています。

```
INFO    heartbeat every 600s for machine ... -> https://myhost.tailnet.ts.net:443,http://192.168.1.20:32400
```

rex は起動するたびこれを表示します。問題は後から `heartbeat failed` や `announced but NOT visible` として現れます。そうでなければ、サーバーはこれらのアドレスを plex.tv に登録し、外出先の Plex アプリが到達できるものを選びます。rex が `waiting for a claim` と記録している場合は、先に [ステップ3](#step-3-add-it-to-a-plex-account) を行ってください。

## 別の Plex サーバーの視聴履歴 (任意) {#your-watch-history-from-another-plex-server-optional}

ほかの Plex サーバーで視聴したことがありますか？ ライブラリを rex に入れたら、[視聴履歴を持ってくる](import-watched.md)で、視聴したもの、どこまで見たか、星の評価を、ユーザーごとに別々にコピーできます。

## Sonarr、Radarr、Bazarr（任意） {#sonarr-radarr-and-bazarr-optional}

rexにはマウントは不要ですが、SonarrとRadarrには必要です。両者は`__magic__`の下にあるzurgのマウントへインポートします。設定は[Sonarr と Radarr（トレント用）](../zurg/guides/sonarr-radarr-torrents.md)（トレント向け）または[for Usenet](../zurg/guides/sonarr-radarr.md)（Usenet向け）の手順に従ってください。取得したファイルは、他のファイルと同じようにzurg経由でrexに届きます。Bazarrが取り込んだファイルの横に保存する字幕は、約1分以内にrexに表示されます。詳しくは[Bazarr で字幕を取得する](../zurg/guides/subtitles.md)を参照してください。1つのzurgでDebridアカウントとUsenetを同じライブラリにまとめられます（[Usenet](../zurg/guides/usenet.md)）。同じ映画が2つあっても、rexでは1つのタイトルとして扱われ、それぞれのバージョンが表示されます。

## 動画の変換 (任意) {#converting-video-optional}

**何をするか。** 機器が再生できないファイルを、Plex と同じように rex が変換できるようにします。

**なぜ重要か。** これがないと、そのままでは再生できない機器で "This server is not powerful enough to convert video" と表示されます。特に Web ブラウザでよく起きます。たとえば AC3 や DTS の音声の場合です。どの作品もどの機器でも失敗する場合は、原因が別にあります。[手順 5](#step-5-watch-something) を見てください。

**jellyfin-ffmpeg** 8 をインストールしてください。システムが提供する `ffmpeg` ではありません。これは rex が計測に使っているビルドで、すべての Dolby Vision ファイルを変換できる唯一のものです。さらに、HDR をグラフィックチップでトーンマッピングし、字幕もそこで描画します。他の FFmpeg でも通常の動画は変換できます。その場合、rex のログに不足している機能が表示されます（Ubuntu 22.04 標準のものでは、数秒ずれたシークも起きます）。rex は自動で見つけます。

+++ Linux
パッケージは `/usr/lib/jellyfin-ffmpeg` に、他の FFmpeg と並んで入ります。最初の行で、お使いのシステム向けのビルドが選ばれます。Ubuntu 22.04、24.04、26.04 と Debian 12、13 向けのビルドがあり、amd64 と arm64 に対応しています。それ以外のシステムでは、`curl` がエラーで止まります。

```bash
DEB=jellyfin-ffmpeg8_8.1.3-1-$(. /etc/os-release; echo "$VERSION_CODENAME")_$(dpkg --print-architecture).deb
curl -fLO "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/$DEB"
sudo apt install -y "./$DEB" && rm "$DEB"
systemctl --user restart rex
```

他の Linux では、jellyfin-ffmpeg のポータブル版を rex が探す `~/rex/ffmpeg` に展開し、rex を再起動してください。システムのグラフィックドライバーを使うため、古いシステムではプロセッサーだけで変換します。パッケージがある環境では、パッケージを使ってください。

```bash
B=$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
```

Intel か AMD のグラフィックチップがある場合は、`sudo usermod -aG render "$USER"` も実行し、サービスがグループを取得できるように再起動してください。LXC では GPU をパススルーしてください。チップがあると変換が速くなります。ない場合、rex はプロセッサーを使います。Intel や AMD のチップがない場合、rex は NVIDIA カードのエンコーダーも試します。Intel では、`sudo apt install intel-opencl-icd` を実行すると、HDR と Dolby Vision もチップで変換できます。小型の Intel では 4K でほぼリアルタイムになります。これがないと、それらはプロセッサーで変換されます。省電力型の Intel では、4K をプロセッサーでリアルタイム変換できません。
+++ macOS
ポータブル版を、rex が探す `~/rex/ffmpeg` に入れてください:

```bash
B=$( [ "$(uname -m)" = arm64 ] && echo macarm64 || echo mac64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
launchctl kickstart -k gui/$(id -u)/com.rex
```

Mac では、rex は常にプロセッサーで変換します。Mac のグラフィックチップは使えないためです。
+++ Windows
ポータブル版を、rex のフォルダー内にある `ffmpeg` フォルダーに入れてください。rex はそこを探します:

```powershell
cd $HOME\rex
curl.exe -fLO https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Expand-Archive jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip ffmpeg
Remove-Item jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

Windows では、NVIDIA カードがあればそのエンコーダーで変換し、なければプロセッサーで変換します。
+++

**見え方。** rex のログに、見つけた FFmpeg とハードウェアを示す `transcoder:` の行が出ます（`hardware none` はプロセッサーを意味します）。起動時に `transcoder off` と出ていれば、FFmpeg は見つからなかったということです。以前失敗していたファイルが再生できるようになります。ログには何が変換されたかが表示されます。例: `video=copy h264 audio=ac3->aac 6ch`。

変換したファイルの字幕: 画像字幕は映像に焼き込まれ、アップロードした字幕はそのまま付いてきます。Plex for Android と iOS では、テキスト字幕もトラックとして残ります。他のアプリでは、映像に描画されます。変換したオフライン ダウンロードでは、テキスト字幕は引き続き含まれません。

## 字幕 {#subtitles}

**何ができるか。** rex を Plex で認証すると、Plex アプリの Search Subtitles が Plex 独自の提供元から字幕を探してくれます。rex は選んだ字幕をファイルに照らして確認し、字幕が遅れていたり別のフレームレート向けに作られていたりすると、タイミングを直します。Plex アカウントで字幕を表示する設定にしていて、ある作品に自分の言語の字幕がない場合、再生を始める前の最大 3 秒間、rex が字幕を探します。

**なぜ大事か。** Plex 独自の最初の検索結果は、ファイルとずれていることがよくあります。

![Plex アプリの Subtitles 検索ダイアログ。Sintel の英語の検索結果が並んでいる](../assets/rex/51-plex-search-subtitles.webp)

設定は特に必要ありません。rex は、ファイル内にテキスト字幕があれば、その字幕を使って字幕を確認します。テキスト字幕がないファイルは、再生ボタンを押したときに音声を使って確認します。これには [Converting video](#converting-video-optional) の設定が必要で、ファイルの 90 秒の区間を 6 か所読み込みます。

**見えるはずのもの。** rex のログには、確認した字幕ごとに `SUBTITLE measured` の行が出ます。修正したときは `SUBTITLE applied ... corrected by` の行が出ます。

## 映画と TV の機能 {#movie-and-tv-capabilities}

ダウンロード、イントロやクレジットのスキップ、シークサムネイル、その他のサーバー設定は、[rexのセットアップガイド](https://github.com/debridmediamanager/rex/blob/main/docs/setup.md#movie-and-tv-capabilities)にあります。音楽とライブTVは、それらを送ってくるソースから提供されます([rexの制限事項](https://github.com/debridmediamanager/rex#limits)を参照)。たとえばライブチャンネルなら[rex-live-sports](https://github.com/debridmediamanager/rex-live-sports)が使えます。DVRはないので、録画はできません。写真は、写真を送ってくるソースからのみ提供されます。zurgでは、[`rex_photos`](../zurg/reference/config.md#directory-options)を指定したフォルダからコミックブックを送れます。Plex Webでは表示されますが、Plex for Androidでは写真ライブラリは表示されません。

共有のdebridプレイバックには、デフォルトのプロキシモードのままにしてください。Real-Debridは、ダウンロードを行う各ユーザーのパブリックIPアドレスを追跡しています。1つのアカウントを複数のIPから使うと、ダウンロードが成功していても共有に関する警告が出ます。TorBoxのダウンロードURLにはAPIキー全体が含まれているため、リダイレクトすると、すべてのクライアントと共有ユーザーアカウントがアクセスでき、削除もできてしまいます。アプリにプロバイダーからのダウンロードを任せる前に、[リダイレクトのリスクと設定](direct-download.md#before-you-start)を必ず確認してください。

## Docker で rex を実行 {#run-rex-in-docker}

同じ構成を、1台の Linux マシン上でコンテナとして zurg と rex を動かします。手順は上の内容と同じで、各パーツの起動方法だけが違います。macOS と Windows では、Docker Desktop がコンテナを仮想マシンの中で動かします。そのため、ホストネットワーク、LAN の検出、GPU は Linux と同じようには動きません。rex からも zurg に接続できません（[手順 1](#step-1-install-zurg)）。その場合は、上の手順を使ってください。

### D1. Docker に zurg をインストールする {#d1-install-zurg-in-docker}

**何をするか。** zurg をコンテナで実行し、そのマウントをマシン上の `/zurg_mnt/zurg` に表示させます。

**なぜ重要か。** ステップ 1 と同じく、rex に表示されるものはすべて zurg から来ています。

[zurg の Docker セットアップ](../zurg/setup/docker.md)に従ってください。そこにある 1 行のインストーラーで全部できます。最初に、ブラウザで一度だけ使えるコードを使って、GitHub サインインに `read:packages` と `repo` のスコープを承認するよう求められることがあります。同じページにある手動の手順でも、同じことを手作業でできます。

**確認すること。** `docker compose exec zurg /app/zurg doctor --working-dir /config` の出力が `PASS` の行で終われば成功です。`WARN service zurg is not installed` は想定内です。zurg を再起動するのは systemd ではなく Docker だからです。そして、

```bash
ls /zurg_mnt/zurg/movies /zurg_mnt/zurg/shows
```

にライブラリの一覧が表示されます。

すでに Docker で zurg を動かしている場合は、更新してください。`cd ~/zurg && docker compose pull zurg && docker compose up -d zurg` を実行します。`~/zurg/.env` の `ZURG_TAG` が日付付きのビルドを指している場合は、先に `latest` に変更してください。

### D2. Docker で rex を起動する {#d2-start-rex-in-docker}

**これは何をするか。** イメージから rex を起動し、保存するものはすべて compose ファイルの横のフォルダに入れます。

**なぜ大事か。** これは 1 つのファイルで行う [ステップ 2](#step-2-install-rex) です。イメージがプログラム本体で、Docker がそれを動かし続けてくれます。

`docker ps` で permission denied と出る場合は、このページにある `docker` コマンドの前にすべて `sudo` を付けてください。

`~/rex` などのフォルダを作り、次の `compose.yml` を置いてください:

```yaml
services:
  rex:
    image: ghcr.io/debridmediamanager/rex:nightly
    container_name: rex
    restart: unless-stopped
    network_mode: host
    volumes:
      - ./config:/config
```

- `network_mode: host` を指定すると、同じネットワーク上の Plex アプリが rex を自動で見つけられます。また、rex が zurg のコンテナに接続できるようになります。
- Intel または AMD の GPU を使っていますか? `devices: ["/dev/dri:/dev/dri"]` を追加すると、rex がその GPU で動画を変換します。
- `./config` には `rex.db` と、後で作られる `claim_state.json` が入ります。`rex.db` には zurg のログイン情報が入っているため、読めるのは root だけになっています。
- 同じマシンで Plex Media Server も動かしていますか? `command: --port 32500` を追加し、コマンドや設定で `32400` と書かれている箇所はすべて `32500` に置き換えてください。

```bash
docker compose up -d
docker compose logs -f rex
```

**表示されるはずのもの。** [ステップ 2](#step-2-install-rex) と同じ行が出ますが、`seeded /config/rex.db` と `no source yet` も表示されます。ログはそのまま開いておいてください。

### D3. Plex アカウントに追加する {#d3-add-it-to-a-plex-account}

**何をするか。** [ステップ3](#step-3-add-it-to-a-plex-account)で説明しているコンテナの設定です。zurgが何かを送信する前に行うので、タイトルがポスター付きで届きます。

ステップ3の手順に従ってください。`curl`コマンドはこのマシンでそのまま動きます。`claim_state.json`は`~/rex/config`に作成されます。

### D4. zurg を rex に接続する {#d4-connect-zurg-to-rex}

**内容。** [ステップ 4](#step-4-connect-zurg-to-rex) と同じです。zurg の設定は zurg の compose フォルダにあり、所有者は root です。ステップ 4 と同じように、まず確認してください:

```bash
cd ~/zurg
sudo grep -n '^rex_url:\|^dmm_api_key:' config.yml
```

行が表示されたら、`sudo nano config.yml` でそのキーを変更し、`printf` からは外してください。そのうえで:

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' | sudo tee -a config.yml >/dev/null
docker compose restart zurg
```

**表示されるはずの結果。** rex のログに `SOURCES PUT /rex/sources/zurg -> 200` と表示されます。また `curl -s http://192.168.1.20:32400/rex/sources` を実行すると、zurg が **コンテナ** のアドレス(たとえば `http://172.18.0.2:9999/dav`)で表示されます。Linux ではこれで正常です。rex と zurg は同じマシン上で動いていて、rex はそのコンテナにそのまま届くからです。

**zurg と rex が別々のマシンにある場合は?** rex はそのコンテナアドレスには届きません。zurg のコンテナに `network_mode: host` を設定し(`ports:` の行は削除してください)、マシンの LAN IP で登録されるようにしてください。

### D5. 視聴する {#d5-watch}

rexのログには、zurgが読み取った各タイトルの名前が表示されます。たとえば[step 4](#step-4-connect-zurg-to-rex)のように。ネットワーク上のPlexアプリを開くには、[step 5](#step-5-watch-something)を見てください。

**正しく動いていれば見える画面。** タイトルが**Movies**と**TV Shows**に表示されます。`docker compose restart rex`を実行すると、`state file /config/rex.db: restored`と`source zurg: registered`が出て、タイトルが元どおり戻ります。

### D6. アップデートする {#d6-update}

```bash
cd ~/rex && docker compose pull && docker compose up -d
```

rex は同じライブラリのまま再び起動します。zurg については [zurg の管理と更新](../zurg/setup/docker.md#managing-and-updating-zurg) を参照してください。

このイメージには jellyfin-ffmpeg が含まれているので、[動画の変換](#converting-video-optional) にはグラフィックチップを渡すだけで済みます。HTTPS は上で説明したとおりに動きます。Tailscale、Caddy、frp はマシン上で動作し、`--announce-url ...` は compose ファイルの `command:` に記述します。

## ポートを非公開にする {#keep-the-port-private}

rex のフィード API（zurg がプッシュする先）はパスワードを必要としません。このマシン、ご自宅のネットワーク、Tailscale からのアクセスにしか応答しないので、rex のポートを [rex-direct](#rex-direct) 用に転送しても、IPv6 経由で受け入れても、外部には開きません。ただし、外部の訪問者に自分のアドレスを与えるルーターだと、その訪問者がローカルのアクセスに見えてしまい、フィードがインターネットに公開されてしまいます。rex マシン上のプロキシは rex からはローカルに見えるので、インターネットに面したプロキシでは、[Caddy](#caddy) の例のように `/rex/*` をブロックしたままにしてください。

## アップデート {#updating}

- **zurg:** [ステップ 1](#step-1-install-zurg) と同じ手順です。
- **rex:** rex は自分で更新されません。[ステップ 2](#step-2-install-rex) のダウンロードブロックをもう一度実行してください(プログラムと `data/` が置き換えられ、`rex.db`、お使いのキー、`claim_state.json`、`rex-direct.json` はそのまま残ります)。その後、ステップ 2 に示されているとおりに rex を再起動します。Windows では、実行中の `rex.exe` は置き換えられず、タスクが rex を再び起動してしまうため、ダウンロードブロックの前に、管理者として PowerShell で `Disable-ScheduledTask rex; Stop-Process -Name rex` を実行してください。ダウンロードの後には `Enable-ScheduledTask rex; Start-ScheduledTask rex` を実行します。その後、rex が `unrecognized arguments` で終了する場合は、rex の起動コマンドから、エラーで指摘されたフラグを削除してください。rex にはそれらのフラグがもうありません。

## あとで: 復元、移動、削除 {#later-restore-move-remove}

### バックアップを復元 {#restore-a-backup}

rex を停止し、`rex.db` と、その隣にある `rex.db-wal` および `rex.db-shm` を削除してください。そのあとバックアップのファイルを rex のフォルダに入れ、rex を起動します。古い `rex.db-wal` を残したままにすると、復元が元に戻ってしまいます。

+++ Linux
```bash
systemctl --user stop rex
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
systemctl --user start rex
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
launchctl load ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
Remove-Item $HOME\rex\rex.db*
Copy-Item $HOME\rex-backup\* $HOME\rex
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++ Docker
```bash
cd ~/rex && docker compose down
sudo rm -f config/rex.db config/rex.db-wal config/rex.db-shm
sudo cp ~/rex-backup/rex.db.bak config/rex.db && sudo cp ~/rex-backup/*.json config/
docker compose up -d
```
+++

### rex を別のマシンに移動 {#move-rex-to-another-machine}

バックアップは[ステップ5](#step-5-watch-something)の手順で取ってください。そのあと、[rexを削除](#remove-rex)の最初のブロックにあるとおり、古いマシンのrexを完全に停止します。新しいマシンでは[ステップ2](#step-2-install-rex)を実行しますが、サービスとして登録する前に、バックアップのファイルをrexのフォルダーにコピーしてください。Plexアプリから見ると同じサーバーのままで、クレームと共有もそのまま引き継がれています。その後:

- zurgの`rex_url`に新しいマシンのLAN IPを設定して、zurgを再起動します([ステップ4](#step-4-connect-zurg-to-rex))。
- rexが起動する前に、ルーターのポート転送(またはIPv6のファイアウォールルール)を新しいマシンに移してください。rex-directの名前は変わらず、新しいパブリックIPにも自動で追従します。Tailscale serveとCaddyは、新しいマシンで設定し直してください。

### rex を別の Plex アカウントに移動 {#move-rex-to-another-plex-account}

元のアカウントが使えなくなったり、banされたり、rexを別のアカウントで使いたくなったりしたら、新しいアカウントを作ってください。rexを停止し、rexのフォルダ内の`claim_state.json`を削除してから、rexを起動し直します。そのあと[ステップ3](#step-3-add-it-to-a-plex-account)をもう一度行ってください。つまり、claimしてから、改めて全員に共有します。古いアカウントにまだサインインできるなら、そこでもrexを削除しておきましょう。app.plex.tvを開き、**Settings**、**Authorized Devices**の順に進んで、**Servers**でフィルターをかけてからrexを削除します。この2つの手順がunclaimのすべてです。rexにはサインアウト機能がありません。Plexのサインアウトのリクエスト（`DELETE /myplex/account`）は200を返しますが、rexはclaimされたままになります。ライブラリ、Fix Match、編集内容、rex-directの名前はそのまま残ります。また、各ユーザーの視聴履歴は、rexをそのユーザーのアカウントに再び共有すると戻ってきます。

### どの rex を実行すればいい? {#which-rex-do-i-run}

rex にはバージョンを表示するコマンドがありません。nightly のバージョンは、ダウンロードの名前に含まれる日付で確認できます（`2026.10.30.0040-nightly`）。プログラムファイルにも同じ日付が入っています。確認するには `ls -l ~/rex/rex` を実行してください（Windows では `(Get-Item $HOME\rex\rex.exe).LastWriteTime`）。アプリに表示される Plex のバージョンは rex のものではありません。rex はあえて現在の Plex Media Server のバージョンを報告するため、アプリはそれを最新版として扱います。そのため **Check for Updates** は、いつも最新だと表示します。

### 最初からやり直す {#start-over}

zurg からライブラリを再度埋め直すには、claim と共有はそのままにして、まず zurg をソースから外します。`curl -s -X DELETE http://192.168.1.20:32400/rex/sources/zurg` を実行し、返ってきた `confirm` パスに対して 5 分以内に `DELETE` を送ってください。その後 zurg を再起動します。この方法では、zurg が送ったものの視聴履歴は消えます。最初からやり直すなら、rex を停止し、`rex.db`、`rex.db-wal`、`rex.db-shm`、`claim_state.json`、`rex-direct.json` を削除してから rex を起動します。新しいアカウントから古いサーバーを下記のとおり削除し、[手順3](#step-3-add-it-to-a-plex-account) を行ったあと、zurg を再起動してください。

### rex を削除 {#remove-rex}

rexを完全に停止する:

+++ Linux
```bash
systemctl --user disable --now rex && rm ~/.config/systemd/user/rex.service
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist && rm ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
管理者としてPowerShellで実行します:

```powershell
Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex
Remove-NetFirewallRule -DisplayName rex, "rex discovery"
```
+++ Docker
```bash
cd ~/rex && docker compose down
```
+++

その後、zurgの`config.yml`から`rex_url`の行を削除して、zurgを再起動します。新しく作ったアカウントでapp.plex.tvを開き、**Settings**、**Authorized Devices**の順に進みます。**Servers**でフィルターをかけて、rexを削除してください。ルーターのポート転送（またはIPv6のファイアウォールルール）も削除して、rexのフォルダーも削除します。

### ヘルプを求める {#getting-help}

DMM [Discord](https://discord.com/invite/7u4YjMThXP) の **rex-support** フォーラムで質問してください。何を含めればよいかは [ヘルプの入手方法](../guides/remote-help.md) に書いてあり、スポンサーがリモートサポートを受ける方法も載っています。

## 問題が起きたとき {#when-something-is-wrong}

**Discord で助けを求めるとき。** rex のログそのものではなく、サポートコードを投稿してください。サポートのスレッドは公開されていて、ログにはトークンが含まれることがあるためです。`rex support` は、rex のログと、rex のマシンから見た zurg の様子を DMM のサポートサーバーに送り、コードを表示します。その際、トークンとパスワードは隠されます。このコードを開けるのは DMM のサポートスタッフだけで、7 日後に削除されます。2026-12-06 以降の rex nightly と、0.6.0 の次のリリースに含まれています。古い rex は、このコマンドを知らないと答えます。まず rex を更新してください。

```bash
cd ~/rex && ./rex support                                          # macOS
journalctl --user -u rex -n 20000 | ~/rex/rex support --log -      # Linux
docker logs rex 2>&1 | docker exec -i rex /rex/rex support --log - # Docker
```

```powershell
cd $HOME\rex; .\rex.exe support
```

| 表示される内容 | 対処法 |
|---|---|
| `/rex/sources` が `{"size":0}` のまま | zurg が古いか、`rex_url` が間違っているか、zurg のライブラリがまだ読み込み中です。[step 1](#step-1-install-zurg) のとおり zurg を更新し、zurg のログの末尾を確認してください（[step 4](#step-4-connect-zurg-to-rex)） |
| rex のログに `held ... no media_info yet` と出て、ライブラリが空のまま | zurg がまだファイルを読んでいません。ライブラリの読み込みが終わるまで待ってください。zurg のログに `segmentation fault` と出る場合は、[step 1](#step-1-install-zurg) のとおり更新して再起動してください |
| タイトルがファイル名のままで、ポスターが出ない | rex がどの Plex アカウントにも紐付いていません。[step 3](#step-3-add-it-to-a-plex-account) を行ってください。zurg がタイトルを送った後に claim した場合は、claim が完了すると自動で正しい名前になります |
| 映画がファイル名のままのタイトルになっている、またはエピソードがリリース名のついたシリーズに入っている | zurg が正しく振り分けられませんでした。`dmm_api_key` がない場合は、タイトル検索で見つからなかったという意味です。ある場合は、DMM がまだ振り分けていないということで、zurg は 1 日後にもう一度問い合わせます。zurg のダッシュボードで、どちらかが分かります。**Torrent Manager** のそのリリースのページに **Placement** の行があり（**Unplaced**、**Not asked yet**）、**Place again** があります。振り分けられていないリリースには、そこで IMDb の id を指定できます。手動で直すには **Fix Match** を使います |
| タイトルが別のシリーズに入っている、または別の映画に紐付いている | DMM が誤って振り分けています。`dmm_api_key` を設定していると、zurg は週に 1 回 DMM に再度問い合わせます。DMM が正しく学習した後には役立ちます。それまでと、キーがない場合は常に、rex を所有する新しいアカウントでサインインした Plex アプリから **Fix Match** を使ってください。rex は共有先のアカウントからの操作を拒否します（403） |
| すべてのデバイスですべてのタイトルが失敗し、「This server is not powerful enough to convert video」と出ることが多い。再生を押した直後に rex のログに `upstream failed` または `502` が出る（FFmpeg を設定している場合は、接続拒否またはタイムアウトによる `TRANSCODE ... exited`） | rex が zurg の指定したアドレスに到達できません。FFmpeg では直りません。`curl -s http://192.168.1.20:32400/rex/sources` を実行すると、zurg の `url` としてそのアドレスが表示されます。rex のマシンで、そのアドレスに対して `curl -I` を実行してください。HTTP の応答が返れば（`401` も含めて）問題ありません。`Failed to connect` なら、rex は zurg に到達できていません。`172.` のアドレスはコンテナのものです。Windows または macOS の Docker Desktop で動かしている zurg は、削除して [step 1](#step-1-install-zurg) のとおりインストールし直してください。Linux の Docker で zurg を動かし、rex が別のマシンにある場合は、[D4](#d4-connect-zurg-to-rex) のとおり、コンテナに `network_mode: host` を設定してください。新しいビルドでは、はっきり表示されます。rex のログに `SOURCES zurg: cannot reach ... from this machine`、zurg のログに `rex feed: rex cannot reach zurg at ...` と出ます |
| rex のログに `upstream failed: no source ... configured` | rex が zurg からの登録を受け取っていません。zurg を再起動して、再登録させてください（[step 4](#step-4-connect-zurg-to-rex)） |
| rex のログに `part ... is unavailable upstream` | zurg にそのファイルがいま存在しません。ライブラリをまだ読み込み中か、そのリリースが debrid アカウントから消えています |
| 何も再生されず、rex のログに `PART ... upstream 401` または `403` | zurg が自分自身のログインを拒否しました。zurg を再起動して、現在のログイン情報を rex に送らせてください（[step 4](#step-4-connect-zurg-to-rex)） |
| 一部のファイルだけが「This server is not powerful enough to convert video」で失敗する（多くはウェブブラウザのみ） | デバイスがそのままではそのファイルを再生できません。テレビやスマートフォンの Plex アプリを試すか、[動画の変換](#converting-video-optional)を設定してください |
| Dolby Vision のファイルが失敗し、rex のログに `DoVi (Profile 5) color space is not supported` | rex に FFmpeg がないか、jellyfin-ffmpeg ではない FFmpeg が入っています。[動画の変換](#converting-video-optional)に示すとおり jellyfin-ffmpeg をインストールし、Settings の Transcoder にある **Enable HDR tone mapping** をオンのままにしてください |
| rex が `cannot bind ...:32400 (another rex or Plex on this port? ...)` で終了する | 別のプログラムがポートを使っています。このマシンで Plex Media Server が動いている場合は、[step 2](#step-2-install-rex) のとおり `--port 32500` を使ってください。手動で起動した別の rex などの場合は、その rex を停止してください |
| 自宅のデバイスが接続できず、rex の `heartbeat ... ->` 行に `http://192.168.1.20:32400` が表示されない | rex は、インターネットへの経路になっているネットワークのプライベートアドレスを通知します。VPN や Tailscale の exit node の背後では、それが自宅のネットワークではありません。rex の起動コマンド（[step 2](#step-2-install-rex)）の末尾に `--announce-url http://192.168.1.20:32400` を付けて、rex を再起動してください |
| 自宅で app.plex.tv から rex に届かず、[期待される結果](#what-you-should-see) の `lan.` アドレスも応答しない | 一部のルーターや DNS フィルターは、自宅のアドレスを指す公開名をブロックします（DNS rebind protection）。Plex ユーザーが `plex.direct` を許可するのと同じように、`rex-direct.debridmediamanager.com` を許可してください |
| Windows で、step 2 のファイアウォールルールはあるのに、別のマシンから rex に届かない | Windows が rex を許可するか尋ねたときに **Cancel** を押したことがあると、Windows がそれを遮断するルールを保存していて、そちらがポートのルールより優先されます。管理者として PowerShell で削除してください: <code>Get-NetFirewallApplicationFilter -Program "$HOME\rex\rex.exe" &#124; Get-NetFirewallRule &#124; Where-Object Action -eq Block &#124; Remove-NetFirewallRule</code>（rex が別の場所にある場合は、その場所のパスを使ってください） |
| 自宅の外で Plex アプリに rex が出てこない | claim されていないか、デバイスが HTTPS アドレスに到達できません（tailnet 限定のアドレスは、そのデバイスに Tailscale が必要です。[rex-direct over IPv6](#rex-direct-over-ipv6) は、そのデバイスのネットワークに IPv6 が必要です） |
| ログに `waiting for a claim` と出る | [step 3](#step-3-add-it-to-a-plex-account) を行ってください |
| rex が `argument --announce-url: '...' is not an http:// or https:// address` で終了する | `--announce-url` には、`https://myhost.tailnet.ts.net:443` のようにアドレスだけを渡してください。前後に角括弧、引用符、リンクを付けないでください |
| ログアウトすると zurg が止まる | Linux では `sudo loginctl enable-linger "$USER"` を実行してください（step 1） |
| `config.yml` を編集した後に zurg が起動しない | そのキーはすでにファイルにあり、zurg は `mapping key "..." already defined` と報告しています。どちらか一方を削除してください |
