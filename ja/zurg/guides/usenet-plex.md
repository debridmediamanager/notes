# Usenetをダウンロードせずにplexでストリーミングするには？ {#how-can-i-stream-usenet-in-plex-without-downloading}

**zurg** を使います。zurg の `nzbs` フォルダに NZB ファイルを入れてください。1〜2 秒ほどで、そのリリースが zurg の `movies` または `shows` フォルダに現れます。Plex はそこからファイルとしてディスク上にあるかのように読み込みます。再生を押すと、zurg はその部分の映像に必要なピースだけを Usenet プロバイダーから取得します。ダウンロードの完了を待つ必要はありません。SABnzbd や NZBGet のようなダウンローダーも不要で、60 GB のリリースでも 60 GB のディスク容量は要りません。Usenet は [DMM のスポンサー](../../guides/sponsorship.md)向けに zurg のナイトリービルドに含まれています。

zurg 以外に必要なものは 2 つです。ファイルを保管している **Usenet プロバイダー**のアカウントと、各リリースの場所を示す **NZB** です。DMM の **Usenet** タブでは、どの映画や番組の NZB も探せるので、インデクサーは必須ではありません。これらが初めての方は、[初心者のための Usenet](../../guides/usenet-for-beginners.md) で各要素を説明しています。

Usenet のアカウントがない場合でも、DMM の **Usenet** タブから **Send** を使ってリリースを Real-Debrid アカウントに送れます。そうすれば、[zurg の無料ビルド](mount-real-debrid.md)や [Plex 内](../../guides/real-debrid-plex.md)で、Real-Debrid ライブラリの他のコンテンツと同じように再生できます。

初回の読み込みやシーク、持続的な速度については、[NZBDav など他の Usenet リーダーとの比較](../../guides/nzbdav-alternatives.md)をご覧ください。

## セットアップの動画を見る {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

YouTubeで視聴できます。[英語版](https://youtu.be/VMk6CyNWWF0)または[ブラジルポルトガル語版](https://youtu.be/Xk5gSjRNwxk)があります。

## 必要なもの {#what-you-need}

- **スポンサー登録。** [gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになってください。これにより、GitHub アカウントで zurg のナイトリービルドを使えるようになります。
- **Usenet プロバイダーのアカウント**: サーバーアドレス、ユーザー名、パスワード、そしてプランで許可されている接続数。
- **zurg と同じマシンにある Plex Media Server**。Plex は zurg のフォルダーからファイルを読み込むためです。

## 1. 自分のUsenetアカウントでzurgをインストールする {#1-install-zurg-with-your-usenet-account}

セットアップの各ページは、1行のインストーラーで始まります。[Linux](../setup/linux.md)、[Windows](../setup/windows.md)、[macOS](../setup/macos.md)、[Docker](../setup/docker.md) のいずれかです。`Choose one or more providers in priority order:` と聞かれたら、**Usenet (NZB)** を選ぶために `4` と入力します。続けて次の項目を聞かれます。

| 聞かれる内容 | 入力するもの |
|---|---|
| `Usenet server host:` | プロバイダーのサーバー。例: `news.example.com` |
| `Usenet username:` | Usenet のユーザー名 |
| `Usenet password` | パスワード。入力中は表示されません。 |
| `Usenet port [563]:` | Enter キーを押すだけです。`563` は暗号化ポートです。 |
| `Usenet connections [8]:` | プランで許可されている接続数。zurg はこの数で読み込むため、少なすぎると再生が遅くなります。 |

zurg にすでに debrid アカウントを登録している場合は、両方を入力します。たとえば Real-Debrid と Usenet なら `1,4` です。どちらも同じ `movies` と `shows` フォルダーに入ります。

zurg は起動すると Usenet アカウントを確認します。サインインできなかった場合、ログに `Cannot reach the news server for nzb:` と理由が表示されます。

## 2. NZBを追加する {#2-add-an-nzb}

1. [DMM](https://debridmediamanager.com) で映画または番組を開き、**Usenet** タブを押します。
2. 行の末尾にあるファイルアイコンを押します。リリース名のついた NZB が保存されます。
3. そのファイルを zurg のフォルダ内にある `nzbs` フォルダにコピーします。Docker の場合は、compose ファイルの横にある `nzbs` です。

zurg のログに `Loaded NZB <name>: <n> files` と表示され、そのリリースが `movies` または `shows` の下に現れます。

NZB は `nzbs` の直下に置いてください。zurg はサブフォルダと `.nzb.gz` ファイルを無視します。命名や特殊なリリースについての詳細は [Add NZB files](usenet.md#3-add-nzb-files) を参照してください。

## 3. Plexにフォルダを追加する {#3-add-the-folders-in-plex}

Plex に zurg の `movies` フォルダを **Movies** ライブラリとして追加し、`shows` を **TV Shows** ライブラリとして追加してください。また、zurg が新しいリリースを Plex に通知するように設定します。[Real-Debrid ライブラリを Plex で使う](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex)に両方の手順があります。Usenet でも手順は同じです。

## 4. Sonarr と Radarr に取得させる（任意） {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg は SABnzbd のように動作します。** Sonarr と Radarr が NZB を送ると、何もダウンロードせずにリリースをインポートします。詳しくは [Sonarr と Radarr で Usenet を使う](sonarr-radarr.md) をご覧ください。
- **DMM はインデクサーです。** DMM の Newznab フィードが、DMM の API キーを使って Sonarr、Radarr、Prowlarr 向けに Usenet を検索します。詳しくは [What indexer should I use in Sonarr and Radarr](../../dmm/sonarr-radarr-indexer.md) をご覧ください。
- **または zurg が自分で検索します。** zurg の設定に DMM の API キーを入れておくと、DMM で **Want** を押した作品を zurg が取得します。詳しくは [DMM のWanted リスト](dmm-wanted.md) をご覧ください。

## 問題が起きたとき {#when-something-is-wrong}

| 表示される内容 | 対処法 |
|---|---|
| zurg log: `Cannot reach the news server for nzb: ...` | zurg がプロバイダーにサインインできません。サーバーアドレス、ユーザー名、パスワードを確認してください。ポート `563` は TLS と組み合わせ、ポート `119` は TLS なしで使います。 |
| zurg log: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | NZB は読み込めていますが、再生するためにプロバイダーへ接続できません。上の行と同じようにアカウントを修正してください。 |
| プロバイダーが接続を拒否する(例: `502 Too many connections`) | zurg の接続数がプランの上限を超えているか、同じログインを別のアプリも使っています。`config.yml` の `connections` を、プランで許可されている数まで下げてください。 |
| ファイルをコピーしても `Loaded NZB` の行が出ない | ファイルがサブフォルダーにあるか、拡張子が `.nzb.gz` になっているか、zurg の `nzbs` フォルダーにありません。`nzbs` フォルダーに直接移動してください。 |
| リリースが英数字の羅列のようなランダムな名前で表示される | zurg はリリース名を NZB ファイル名から付けます。`.nzb` の名前をリリース名に変更してください。DMM の Usenet タブでは、正しい名前で保存されます。 |
| 再生がカクつく、または途中で無音になる | プロバイダーからリリースの一部が消えています。投稿に修復用ファイルが含まれていれば、zurg が欠けた部分を再構築します。2 つ目のプロバイダーを使うと、ほとんどの場合これで解決します。詳しくは [a second news server](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks) を参照してください。 |
| Plex が何も見つけない | リリースが zurg の `movies` または `shows` フォルダーにあるか確認してから、Plex で **Scan Library Files** を押してください。 |

完全な表は [Usenet と zurg](usenet.md#troubleshooting) にあります。それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **zurg-support** フォーラムで質問してください。何を伝えればよいかは [ヘルプの入手方法](../../guides/remote-help.md) に書かれています。

## よくある質問 {#questions}

### SABnzbd や NZBGet は必要ですか？ {#do-i-need-sabnzbd-or-nzbget}

いいえ。zurg はリリースをプロバイダーから直接再生します。Sonarr と Radarr には、zurg が SABnzbd として応答します。

### ディスク容量はどれくらい必要ですか？ {#how-much-disk-does-it-need}

ごくわずかです。zurgは最近読み込んだ部分を小さなキャッシュに保存します。デフォルトでは512 MBです。リリース全体を保存することはありません。

### インデクサーは必要ですか？ {#do-i-need-an-indexer}

始めるだけなら必要ありません。DMM の **Usenet** タブでは、どの映画やテレビ番組の NZB も探せます。自分の Newznab インデクサーも使えます。

### Jellyfin、Emby、Infuse でも動きますか？ {#does-it-work-in-jellyfin-emby-or-infuse}

はい。どちらも同じ `movies` と `shows` のフォルダを読みます。Jellyfin だけで使う場合は、マウントなしで [NZB zurg プラグインをセットアップ](usenet-jellyfin.md) してください。

### Plex サーバーがなくても視聴できますか？ {#can-i-watch-it-without-a-plex-server}

はい、rex を使えば可能です。Plex のアプリはすべて Plex サーバーとして認識し、zurg が Usenet ライブラリを送ります。[テレビで debrid ライブラリを Plex で見る](../../rex/debrid-plex-tv.md)を参照してください。
