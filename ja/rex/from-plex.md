# Plex から rex へ移行する {#move-from-plex-to-rex}

Plex Media Serverを使っていて、rexを試してみたいとします。Plexのアプリはそのまま使えます。変わるのはライブラリのソースとサーバーのアドレスです。

## 変わること {#what-changes}

| | Plex Media Server | rex |
|---|---|---|
| ライブラリの取得元 | Plex はディスクやマウントしたフォルダをスキャンします | ソース（自分のアプリ、rex-stremio、zurg など）が rex に持っているものを伝えます。rex がフォルダをスキャンすることはなく、マウントも不要です |
| 各ファイルの中身 | Plex はファイル名をもとに照合します | ソースが中身を判断して rex に伝えます。rex がファイル名を読むことはありません |
| 誤った照合 | サーバーで Fix Match | rex を所有するアカウントでサインインした Plex アプリで **Fix Match** を使います。rex は選択を保持し、zurg のように、ソースがその選択を取り消して保持し直すこともできます（[タイトルが現在の位置に配置される理由](with-zurg.md#why-dmm-places-the-files)） |
| サーバーのアカウント | 通常は自分のアカウント | rex 用に作成した新しい Plex アカウントを、自分のアカウントと共有します |
| 音楽、Live TV、写真 | フォルダとチューナーから | 送ってくるソースからのみ。例：アドオン（[rex アドオンの構築](addons.md#music)）や zurg のコミックブック。Plex Web では写真が表示されますが、Plex for Android では表示されません |
| テレビの録画 | はい | いいえ |

## 方法を選ぶ {#pick-a-way}

| | Plex と並べて | Plex の代わりに |
|---|---|---|
| What you get | Plex の隣で rex を動かします。アプリには両方のサーバーが表示されます | rex だけ。Plex の通常のポートを使います |
| Good for | rex を試すとき、写真や音楽をディスクに入れた Plex を残したいとき、TV を録画するとき | 完全に移行するとき |
| On the same machine as Plex | rex は `32500` ポートで動き、共有している Plex アカウント経由でアプリが見つけます | Plex を停止すると rex が `32400` ポートを使い、家のアプリが自動で見つけます |

置き換えるつもりでも、まずは Plex と並べて始めてください。視聴履歴をコピーするには、古い Plex サーバーが動いている必要があるからです。ステップ 1 から 3 を行い、しばらく rex を使ってみて、準備ができたらステップ 4 を行ってください。

## 手順 1. rex を Plex と並べてセットアップする {#step-1-set-up-rex-beside-plex}

[独自アプリで rex を使う](any-source.md)、[Stremio アドオンで rex を使う](stremio.md)、または [zurg で rex を使う](with-zurg.md) のように、rex を動かすソースを用意して、映像を見られるところまで設定してください。すでに Plex 用に zurg を動かしている場合は、zurg のインストールは飛ばして、rex with zurg の手順 1 に書かれているとおりに更新してください。zurg は nightly **2026.10.27** 以降から rex にデータを送ります。

- **Plex が同じマシンで動いていますか？** [Install rex](any-source.md#step-1-install-rex) にあるその場合の案内どおりに、rex をポート `32500` で動かし、ソースにも同じポートを設定してください。アプリには、マシン名のサーバーが2つ表示されます。共有されている方が rex で、その横に新しいアカウントの名前が付きます。名前の変更方法は [Install rex](any-source.md#step-1-install-rex) に書かれています。
- **新しい Plex アカウントに rex を登録してください。** Plex サーバーがあるアカウントには登録しないでください。方法は [Add it to a Plex account](any-source.md#step-3-add-it-to-a-plex-account) で説明しています。
- **rex-direct を使って外出先から見ますか？** ルーターのポート 32400 はすでに Plex に転送されています。ポート `32500` も rex のマシンに転送するか、[IPv6 の場合](any-source.md#rex-direct-over-ipv6)は `32500` の受信を rex のマシンに通してください。

zurg を使っていますか？ 両方が動いている間は、zurg が Plex と rex の両方にデータを送ります。Plex 用の zurg の設定は、そのまま残してください（`plex_server_url`、`plex_token`、rclone のマウント、スキャンスクリプトなど）。Plex は今までどおり動き、`rex_url` を追加すると rex も加わります。

## 手順 2. 視聴履歴を持ってくる {#step-2-bring-your-watch-history}

ライブラリを rex に入れたら、[視聴履歴を取り込む](import-watched.md)で、Plex サーバーから視聴したもの、途中で止めた位置、星の評価をコピーできます。Plex が動いている間に実行してください。共有している人それぞれが、自分の履歴について同じ操作をします。

## 手順 3. 共有相手を再招待する {#step-3-invite-your-people-again}

友達や家族は、あなたの Plex サーバーには招待されていますが、rex には招待されていません。rex は新しいアカウント上の新しいサーバーなので、そこから招待してください。ほかの共有と同じように、相手が承諾すれば完了です：[家族や友達と rex を共有する](sharing.md)

## 手順 4. Plex を引退させる（任意） {#step-4-retire-plex-optional}

Plexを置き換える場合だけ。両方残すなら、この部分は飛ばしてください。

**Plexを完全に止めましょう。** Linuxでは `sudo systemctl disable --now plexmediaserver` を実行します。Dockerなら、そのコンテナを止めて、composeファイルから消します。WindowsとmacOSでは、Plex Media Serverを終了して、ログイン時に起動するアプリの一覧から外します。

**rexをポート32400に移しましょう。** 同じマシンでPlexと並んで`32500`を使っていた場合:

1. rexの起動コマンド（Dockerなら`command:`の行）から`--port 32500`を削除し、[rexのインストール](any-source.md#step-1-install-rex)にあるお使いのシステム向けの手順どおりにrexを再起動します。Windowsでは、その手順どおりに32400と2つのディスカバリー用ポートをファイアウォールで許可してください。
2. ソースにrexの新しいアドレス`http://192.168.1.20:32400`（rexのLAN IP）を設定して、再起動します。zurgなら`rex_url`、rex-stremioの設定ページなら**rex's address**です。
3. rexのアドレスを書いたほかの場所（Kometaなど）にある`32500`は、すべて`32400`に変えます。
4. rex-directを使っている場合は、ルーターのポート32400転送の宛先をrexのマシンに向け直し、`32500`の転送は削除します。IPv6では、ファイアウォールのルールを`32500`から`32400`に変えて、rexを再起動してください。新しいポートでIPv6を配布するようになります。

これでrexはポート32400で応答し、家にあるPlexアプリが、ネットワーク上のrexを自分で見つけます。

**zurgを使っていますか？ Plexの設定を整理しましょう。** zurgの設定がまだ止めたPlexを指している場合があります:

| zurgの`config.yml`で | やること |
|---|---|
| `plex_server_url`と`plex_token` | 両方を削除するか、zurgのダッシュボード（設定ページ、**Media Server Integration**）でPlexの横にある**Remove**を押します。zurgの[Plexウォッチリスト](../zurg/guides/plex-watchlist.md)を使っていますか？ その場合は`plex_server_url`だけを削除してください。ウォッチリストはplex.tvから`plex_token`を使って読み込まれるので、Plexサーバーは不要です。代わりにrexを指すこともできます。そこで**Re-Auth**を押し、新しいアカウントでサインインしてrexを選んでください。zurg 2026.10.27以降では、サーバーがrexだと認識し、スキャン、Plexのマッチング、シーズン修正、Plexの設定チェックを送らなくなります。トークンは新しいアカウントのものになるので、Plexウォッチリストもそのアカウントに従います |
| Plexのスキャンを実行する`on_library_update`（例: `plex_update.sh`） | 削除します。rexはすべての変更をzurgから直接受け取るためです |
| `plex_database_path`、`plex_scan_check_url`、`plex_scan_check_token` | 削除します。これらは止めたPlexを指しているためです |
| rcloneマウント（`rclone_enabled: true`、または自分で動かしているrclone） | Sonarr、Radarr、Bazarrなど、そこのファイルを読むものがあれば残してください。読んでいたのがPlexだけなら、オフにできます。rexはzurgから直接ファイルを読むためです |

zurgの設定を編集したら、zurgを再起動してください。

## 引き継がれるものと引き継がれないもの {#what-comes-along-and-what-does-not}

| 引き継がれるもの | 方法 |
|---|---|
| あなたの映画と番組 | ソースがrexに送ります。zurgを使う場合、Plexが読み込むのと同じdebridアカウントから届きます |
| 視聴履歴、再生位置、映画とエピソードの星評価 | [視聴履歴を取り込む](import-watched.md)（それぞれの人が個別に行います） |

| 引き継がれないもの | 理由 |
|---|---|
| Plexで行ったFix Matchの修正 | rexはPlexの一致情報を使いません。どのファイルが何かはソースが教えてくれます。間違っている場合は、rexの **Fix Match** で直してください |
| コレクション | コピーされません。[rexのKometa](kometa.md)が、Kometaの設定から作り直します |
| 選んだポスターやアートワーク | 古いサーバーにのみ残ります |
| プレイリストとサーバーの再生履歴一覧 | 古いサーバーにのみ残ります |
| 友達のアクセス権 | 古いサーバーに招待されていました。rexに招待し直してください（[ステップ3](#step-3-invite-your-people-again)） |
| ディスク上の音楽と写真、チューナーからのライブTV、録画 | rexにはチューナーがなく、録画もしません。音楽、写真、ライブチャンネルは、それらを送ってくれるソースからのみ届きます。これらのためにPlexをrexと並べて残しておいてください |
| ローカルディスク上のファイル | rexはフォルダをスキャンしません。アプリがファイルを配信し、rexに知らせる必要があります：[rexを自分のアプリで使う](any-source.md) |
