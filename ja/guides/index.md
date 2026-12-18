# タスク別ガイド {#guides}

[プレーヤー](#players) · [自動化](#automation) · [移行](#migration) · [ヘルプ](#help)

## はじめに {#general}

- [プレーヤーとアカウントに合わせてセットアップを選ぶ](choose-your-setup.md)
- [各パーツの役割をわかりやすく解説](glossary.md)
- [Usenet 入門](usenet-for-beginners.md)では、プロバイダー、インデクサー、NZB について説明しています
- [Real-Debrid の API トークンを確認する](real-debrid-api-token.md)とサインインエラーの解決方法
- [スポンサーシップに含まれる内容を確認する](sponsorship.md)

## DMM でリリースを見つけて共有する {#dmm}

- [サインインして、リリースを検索して追加する](../dmm/index.md)
- [DMM で TorBox を使う](../dmm/torbox.md)
- [ハッシュリストを共有またはインポートする](../dmm/hashlists.md)
- [Android と Fire TV で DMM Mobile を使う](../dmm/android.md)
- [Safari に DMM のボタンを追加する](../dmm/safari.md)

## zurg でライブラリをセットアップする {#zurg}

- [zurg をインストール](../zurg/setup/index.md)：[Linux](../zurg/setup/linux.md)、[Docker](../zurg/setup/docker.md)、[Unraid](../zurg/setup/unraid.md)、[macOS](../zurg/setup/macos.md)、または [Windows](../zurg/setup/windows.md) を選べます
- [プロバイダーを追加](../zurg/providers/index.md)するか、[Usenet をセットアップ](../zurg/guides/usenet.md)します
- [Real-Debrid をドライブとしてマウント](../zurg/guides/mount-real-debrid.md)します
- [Docker Compose で zurg、Plex Media Server、rex を動かす](../zurg/guides/docker-compose.md)
- [Raspberry Pi をホストに、NVIDIA Shield をプレーヤーに使う](raspberry-pi-shield.md)

## プレーヤーで視聴する {#players}

### Plex

- **Plex Media Server** を使う場合 — [Real-Debrid](real-debrid-plex.md)、[Usenet](../zurg/guides/usenet-plex.md)、または [Plex の設定とスキャン](../zurg/guides/plex.md)
- **rex** を使う場合 — [Plex アプリでテレビから debrid ライブラリを見る](../rex/debrid-plex-tv.md)

### Jellyfin と Emby {#jellyfin-and-emby}

- [JellyfinでのTorBox](../zurg/guides/torbox-jellyfin.md) または [JellyfinでのUsenet](../zurg/guides/usenet-jellyfin.md)
- [Jellyfinの設定](../zurg/guides/jellyfin.md) および [JellyfinとEmbyのスキャンレポート](../zurg/guides/library-scan-report.md)

### Stremio

- [DMM でリリースをキャストする](../dmm/stremio.md) または [Debridio と一緒に DMM Cast を使う](debridio-to-dmm-cast.md)
- [zurg の Stremio アドオンで Usenet を検索する](../zurg/guides/stremio.md)

## Plex アプリ向けに rex を動かす {#rex}

- [インストール前に rex FAQ](../rex/faq.md) をお読みください
- [IPTV、ローカルメディア、Web 動画向けのコミュニティアドオン](../rex/community-addons.md) を探す
- [お使いのアプリ](../rex/any-source.md)、[Stremio アドオン](../rex/stremio.md)、または [zurg](../rex/with-zurg.md) に接続する
- [Android 版 rex](../rex/android.md) または [zurg+rex の Android と Google TV 向け](../zurg/guides/android.md) を実行する
- [ライブ TV](../rex/live-tv.md) や [音楽](../rex/music.md) を追加する
- [rex を共有する](../rex/sharing.md) か、アプリに[プロバイダーから直接ダウンロード](../rex/direct-download.md) させる

## 検索とリクエストを自動化する {#automation}

### インデクサーとダウンロードクライアント {#indexers-and-download-clients}

- [DMM をインデクサーとして追加する](../dmm/sonarr-radarr-indexer.md)、[Prowlarr でキャッシュ済みの結果を絞り込む](../dmm/prowlarr.md)、または[Torznab フィードを比較する](../dmm/torznab-comparison.md)
- [torrent](../zurg/guides/sonarr-radarr-torrents.md) または [Usenet](../zurg/guides/sonarr-radarr.md) のダウンロードクライアントとして zurg を使う
- [Sonarr と Radarr の検索を zurg に任せる](../zurg/guides/sonarr-radarr-fetch.md)
- [Sonarr と Radarr でリストをフォローする](../zurg/guides/import-lists.md)
- [Whisparr をセットアップする](../zurg/guides/whisparr.md)

### ウォッチリストとリクエスト {#watchlists-and-requests}

- [DMMのWantedリストを使う](../zurg/guides/dmm-wanted.md)、または[SeerrのリクエストをDMMに送る](../dmm/seerr.md)
- [Plexのウォッチリストを接続する](../zurg/guides/plex-watchlist.md)、または[自分のインデクサーをSeerrとzurgで使う](../zurg/guides/acquisition.md)

## ライブラリを整理する {#organize-your-library}

- [`__magic__`でファイルを整理する](../zurg/guides/magic.md)、または[ファイルとリリースの名前を変更する](../zurg/guides/renaming.md)
- [ローカルのdebridライブラリを書き出し・読み込みする](../zurg/guides/local-libraries.md)
- [Bazarrで字幕を追加する](../zurg/guides/subtitles.md)、または[Kometaとrexでコレクションを作成する](../rex/kometa.md)

## ツールを比較してライブラリを移行する {#migration}

- [zurgと他のサーバーを比較する](../zurg/compare.md)、または[PlexでのNZBDavの代替案を比較する](nzbdav-alternatives.md)
- [plex_debridから移行する](plex-debrid-migration.md)
- [zurgへの移行を計画する](../zurg/migrate/index.md)。[AltMount](../zurg/migrate/altmount.md)、[decypharr](../zurg/migrate/decypharr.md)、[InfiniDysk](../zurg/migrate/infinidysk.md)、[nzbdav](../zurg/migrate/nzbdav.md)、[streamnzb](../zurg/migrate/streamnzb.md)から切り替える前に確認しておきましょう。
- [Plexからrexに移行する](../rex/from-plex.md)、[視聴履歴を引き継ぐ](../rex/import-watched.md)

## rex アドオンを作る {#build-a-rex-addon}

- [アドオンの仕組みを学ぶ](../rex/addons.md)
- チュートリアルに従って、[ホームビデオ](../rex/addon-home-videos.md)、[音楽](../rex/addon-music.md)、[IPTV](../rex/addon-iptv.md)を設定する
- [字幕、チャプター、プレイリストを追加する](../rex/addon-more.md)

## トラブルシューティングとヘルプ {#help}

- [Stremioで「Torrent is being downloaded to debrid」と表示される](torrent-being-downloaded-to-debrid.md)
- [Sonarrで「Downloaded - Waiting to Import」と表示される](sonarr-stuck-importing.md)
- [DMM、zurg、rexのヘルプを受ける](remote-help.md)
