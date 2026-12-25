# Bazarrで字幕を追加 {#subtitles-with-bazarr}

Bazarr は Sonarr や Radarr がインポートした作品の字幕を探して、それぞれの動画の横に保存します。zurg を使うと、動画も字幕も `__magic__` に置かれます。`__magic__` を指定した Plex や Jellyfin のライブラリは、字幕をディスク上の字幕と同じように読み込みます。rex も字幕メニューに **English (SRT External)** として表示します。

これを使うには、2026-10-24 以降のナイトリー版の zurg と rex が必要です。

以下の内容はすべて、2026-10-23 に、Radarr `6.3.0.10514`、現在の `lscr.io/linuxserver/bazarr` イメージ、その日の zurg と rex、そして Real-Debrid アカウントを使ってテストしました。

## 始める前に {#before-you-start}

Radarr（または Sonarr）が、ルートフォルダーを `__magic__` 内に置いた状態で、すでに zurg 経由でインポートできている必要があります。例：`/mnt/zurg/__magic__/movies`（macOS では `/Volumes/Zurg/__magic__/movies`、Windows では `Z:\__magic__\movies`）。まだの場合は、先に [torrent 向けの Sonarr & Radarr](sonarr-radarr-torrents.md) か、[Usenet 向け](sonarr-radarr.md) の手順に従ってください。

## 1. Bazarrを起動 {#1-run-bazarr}

Linux ホストでは、Radarr と同じボリュームを Bazarr にも渡してください。そうすると両方が同じパスで映画を見るので、パスマッピングは不要です:

```yaml
services:
  bazarr:
    image: lscr.io/linuxserver/bazarr:latest
    container_name: bazarr
    environment:
      - PUID=1000
      - PGID=1000
      - TZ=Etc/UTC
    volumes:
      - ./bazarr:/config
      - /mnt:/mnt:rslave
    ports:
      - 6767:6767
    restart: unless-stopped
```

マウントしている先ではなく、zurg のマウントの **1つ上** のフォルダ（`/mnt/zurg` を含む `/mnt`）をバインドしてください。マウントそのものをバインドしたコンテナは、zurg を再起動すると古いマウントが残ってしまい、すべての読み取りで `Socket not connected` が返ります。理由は [torrent ガイドの Docker の手順](sonarr-radarr-torrents.md#8-if-your-arr-is-in-docker)に書かれています。`PUID` と `PGID` の扱いは Whisparr と同じように注意してください: [こちらを参照](whisparr.md#2-run-whisparr)。

macOS と Windows では、この compose ファイルは使えません。理由は [Usenet ガイドのステップ8](sonarr-radarr.md#8-if-your-arr-is-in-docker)に書かれています。その場合は、Radarr や zurg と同じマシンで、zurg と同じユーザーとして、ソースから Bazarr を起動してください（`python bazarr.py`）。手順は Bazarr 公式の [macOS](https://wiki.bazarr.media/Getting-Started/Installation/MacOS/macos/) と [Windows](https://wiki.bazarr.media/Getting-Started/Installation/Windows/source/) のページに従ってください。Windows では Bazarr のインストーラーは使わないでください。インストーラーは Bazarr を Windows サービスとして設定しますが、サービスからは zurg の `Z:` ドライブが見えません（[理由](sonarr-radarr.md#before-you-start)）。代わりに、ログイン中の自分のセッションから `bazarr.py` を起動してください。そうすると Radarr が報告するパスで各映画が見えるので、パスマッピングは不要です。上記の Docker イメージだけが動作確認済みです。

`http://<your server>:6767` を開いてください。

## 2. RadarrとSonarrに接続 {#2-connect-it-to-radarr-and-sonarr}

**Settings → Radarr**: オンにして、Radarr のアドレス、ポート、API キーを入力します（Radarr の **Settings → General** にあります）。コンテナの中から使う場合は、`localhost` ではなくホストの LAN IP を使ってください。**Test** を押してから **Save** を押します。Sonarr も **Settings → Sonarr** で同じように設定できます。

## 3. 言語 {#3-languages}

**Settings → Languages**: 言語を追加して、それらを使って言語プロファイルを作り、映画用とシリーズ用の両方のデフォルトプロファイルに設定してください。そうすると、Bazarr は Radarr と Sonarr がすでに持っているすべてのコンテンツについて字幕を要求します。

## 4. プロバイダー {#4-providers}

**Settings → Providers**: 字幕サイトのうち、Bazarr が検索するものを追加します。アカウントが必要なものもあれば、不要なものもあります。テストで遭遇した点が 2 つあります。

- **subf2m** は、プロバイダー設定で User-Agent を入力する必要があります。入力しないと、最初の検索で Bazarr がこのプロバイダーを 12 時間停止します。
- Bazarr は、失敗したプロバイダーをしばらくの間一時停止します。すべてのプロバイダーが停止していると、検索は何も見つけられません。**System → Providers** で停止中のプロバイダーを確認し、リセットできます。

## 5. 埋め込み字幕 {#5-embedded-subtitles}

多くのリリースには、動画ファイルの中にすでに英語のトラックが入っています。Bazarr はそれを英語があるとみなし、字幕は何もダウンロードしません。それでも字幕ファイルがほしい場合は、**Settings → Subtitles** で **Use Embedded Subtitles** をオフにしてください。

## 6. 1つ確認 {#6-check-one}

Bazarr の **Movies** ページには、各映画で何の字幕が不足しているかが表示されます。そのページから検索すると、字幕が動画の隣に保存されます（Windows では、エクスプローラーで `Z:\__magic__\movies` の同じフォルダを確認してください）:

```bash
$ ls "/mnt/zurg/__magic__/movies/Night of the Living Dead (1968)/"
Night Of The Living Dead 1968 Upscaled BluRay 2160p HDR10 HEVC.en.hi.srt
Night Of The Living Dead 1968 Upscaled BluRay 2160p HDR10 HEVC.mkv
```

字幕は zurg のディスク上にある実際のファイルで、`data/local/__magic__/` に置かれます（[サイドカー](magic.md#sidecars-nfo-posters-subtitles) を参照）。動画は引き続きアカウントからストリーミングされます。

## rexでは {#in-rex}

zurgは、`__magic__`内の動画の横にある字幕をすべてrexに送ります。動画の場所をRadarrやSonarrが移動していても同じです。zurgは1分ごとに新規・変更・削除された字幕を確認します。そのため、Bazarrが保存した字幕は約1分以内にrexに表示され、削除した字幕も同じくらいの速さで消えます。設定が必要なのは、zurgの設定にある`rex_url`だけです。これは[rexのガイド](../../rex/with-zurg.md)で既に設定しているはずです。

ファイル名を見れば、字幕の種類がわかります。Plexが字幕名を読むときと同じ仕組みです。

| ファイル名の末尾 | rexの表示 |
|---|---|
| `.srt` | Unknown (SRT External) |
| `.en.srt` | English (SRT External) |
| `.en.forced.srt` | English Forced (SRT External) |
| `.en.hi.srt`, `.en.sdh.srt`, `.en.cc.srt` | English SDH (SRT External) |

読み込まれるのは`.srt`、`.ass`、`.ssa`、`.smi`、`.txt`のファイルです。言語コードは2文字または3文字で書けます（`en`、`eng`、`de`、`ger`など）。その前の名前は、Bazarrが書くとおりに動画本体と同じ名前にしておく必要があります。

rexに届くのは`__magic__`内の字幕だけです。zurgの別のフォルダ（たとえば`/mnt/zurg/movies`）にある動画の横に保存された字幕は送られません。

rexは、Bazarrがなくても字幕を自分で検索できます。どのPlexアプリでも**Search Subtitles**を使えます。詳しくは[rexの字幕](../../rex/with-zurg.md#subtitles)をご覧ください。
