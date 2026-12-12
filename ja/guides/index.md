# ガイド {#guides}

すべてのガイドを、プロジェクトごとにまとめています。

## 一般 {#general}

- [セットアップを選ぶ](choose-your-setup.md): ルートマップと、DMM、zurg、rex、Kodi、Stremio、Nuvio、Jellyfin/Emby プラグインをいつ使うか
- [各パーツの役割](glossary.md): DMM、zurg、rex の各パーツと、ガイドに出てくる用語を一行ずつ説明
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): Stremio に出る緑の画面が何を意味し、どうすればよいか
- [Your Real-Debrid API token](real-debrid-api-token.md): 取得場所、DMM と zurg での設定場所、`bad_token` などのエラーの意味
- [Usenet入門](usenet-for-beginners.md): プロバイダー、インデクサー、NZB、購入が必要なもの、zurg と DMM の役割
- [A Real-Debrid library in Plex](real-debrid-plex.md): Plex Media Server で zurg の `movies` と `shows` フォルダーを扱う方法（システム別）と、よくある問題
- [Real-Debridをドライブとしてマウントする](../zurg/guides/mount-real-debrid.md): zurg の公開ビルドなら無料。Linux、Windows、Docker で利用可能
- [TorBox と Jellyfin](../zurg/guides/torbox-jellyfin.md): zurg のフォルダーを使うか、TB zurg プラグインを使う
- [Stream Usenet in Plex](../zurg/guides/usenet-plex.md): Plex が再生している間、zurg が各リリースをプロバイダーから読み込む
- [Stream Usenet in Jellyfin](../zurg/guides/usenet-jellyfin.md): NZB プラグインを使うか、共有マウントを利用する
- [debridライブラリをテレビのPlexアプリで見る](../rex/debrid-plex-tv.md): rex を使い、ファイルを保持する Plex サーバーなしで視聴する
- [Sonarr・Radarr 用のインデクサー](../dmm/sonarr-radarr-indexer.md): zurg をダウンロードクライアントにして、DMM の Torznab および Newznab フィードを使う
- [ヘルプの入手方法](remote-help.md): zurg と rex のサポートの受けかた。質問先、伝えるべき情報、スポンサー向けのリモートサポート
- [スポンサーシップで得られるもの](sponsorship.md): スポンサー特典の一覧と設定場所。DMM 向けの特典をリクエストボードで獲得する方法

## DMM

- [DMMの概要と使い方](../dmm/index.md): サインイン、検索、リリースのボタン、ライブラリについて
- [Android向けDMM Mobile](../dmm/android.md)（スマートフォン、タブレット、Android TV、Fire TV向け）
- [StremioでのDMM](../dmm/stremio.md): DMM Cast addonを使ってStremioで視聴する方法と、うまくいかないときの対処法
- [Debridioと並べてDMM Castを使う](debridio-to-dmm-cast.md): 発見用のアドオンを残したまま、Stremioで特定のリリースを選ぶ方法
- [ハッシュリスト](../dmm/hashlists.md): 共有リストを見つけ、debridライブラリに追加し、自分のリストを共有する方法
- [DMMでのTorBox](../dmm/torbox.md): サインイン、各プランでできること、Instant TB、Cast、TorBox ProへのUsenetリリース送信
- [SafariでのDMMボタン](../dmm/safari.md): Mac、iPhone、iPadでブラウザ拡張機能をユーザースクリプトとして使う方法
- [DMM経由のSeerr](../dmm/seerr.md)
- [Sonarr・Radarr向けインデクサー](../dmm/sonarr-radarr-indexer.md): DMMのTorznabおよびNewznabフィード
- [DMMのWantedリスト](../zurg/guides/dmm-wanted.md): **Want**を押したものをzurgが取得します

## zurg

- [Unraid で Real-Debrid をマウントする](../zurg/setup/unraid.md)。公開されている zurg テンプレートと、読み取り専用のメディアコンテナマウントを使います
- [Real-Debrid をドライブとしてマウントする](../zurg/guides/mount-real-debrid.md)
- [TorBox を Jellyfin で使う](../zurg/guides/torbox-jellyfin.md)
- [Plex で Usenet をストリーミングする](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Usenet 向けの Sonarr & Radarr](../zurg/guides/sonarr-radarr.md)
- [torrent 向けの Sonarr & Radarr](../zurg/guides/sonarr-radarr-torrents.md)
- [Sonarr & Radarr のリスト](../zurg/guides/import-lists.md)
- [Sonarr & Radarr 向けの zurg 検索](../zurg/guides/sonarr-radarr-fetch.md)
- [Bazarr で字幕を使う](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_magic\_\_](../zurg/guides/magic.md)
- [リネーム](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Docker Compose ファイル 1 つで構成する](../zurg/guides/docker-compose.md): 1 台の Linux マシン上で zurg、Plex Media Server、rex を動かします
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Jellyfin と Emby のスキャンレポート](../zurg/guides/library-scan-report.md)
- [Stremio アドオン](../zurg/guides/stremio.md)
- [ウォッチリストと Seerr](../zurg/guides/acquisition.md)
- [Plex ウォッチリスト](../zurg/guides/plex-watchlist.md)
- [DMM の Wanted リスト](../zurg/guides/dmm-wanted.md)
- [ローカルライブラリ](../zurg/guides/local-libraries.md)
- [Android と Google TV](../zurg/guides/android.md)
- [他のツールからの移行](../zurg/migrate/index.md)

## rex

- [rex よくある質問](../rex/faq.md): インストール前に
- [rex を自分のアプリで使う](../rex/any-source.md)
- [rex を Stremio のアドオンと使う](../rex/stremio.md)
- [rex を zurg と使う](../rex/with-zurg.md)
- [テレビの Plex で Debrid ライブラリを見る](../rex/debrid-plex-tv.md): ファイルを保存している Plex サーバーがなくても rex を使えます
- [Android 版 rex](../rex/android.md): 無料です。スポンサーの方は、スマホ上で動く Plex サーバーである [zurg+rex](../zurg/guides/android.md) でも debrid と Usenet のライブラリを rex に接続できます
- [rex で Live TV を見る](../rex/live-tv.md)
- [rex で音楽を聴く](../rex/music.md)
- [Plex から rex へ移行する](../rex/from-plex.md)
- [rex を家族や友人と共有する](../rex/sharing.md)
- [rex アドオンを作る](../rex/addons.md)
  - [チュートリアル: ホームビデオのアドオン](../rex/addon-home-videos.md)
  - [チュートリアル: 音楽のアドオン](../rex/addon-music.md)
  - [チュートリアル: IPTV のアドオン](../rex/addon-iptv.md)
  - [アドオンでさらにできること](../rex/addon-more.md)
- [視聴履歴を取り込む](../rex/import-watched.md)
- [rex で Kometa を使う](../rex/kometa.md)
- [アプリがプロバイダーからダウンロードする](../rex/direct-download.md)
