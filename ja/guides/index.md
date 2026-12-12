# ガイド {#guides}

すべてのガイドを、プロジェクトごとにまとめています。

## 一般 {#general}

- [plex_debrid からの移行](plex-debrid-migration.md)。切り替える前に、2つ目のライブラリを確認してください
- [Raspberry Pi ホストと NVIDIA Shield プレーヤー](raspberry-pi-shield.md)
- [Plex 向け NZBDav の代替手段](nzbdav-alternatives.md)。実測した初回読み込みとシーク時間を掲載
- [Sonarr がインポート待ちになる](sonarr-stuck-importing.md)。Docker のパスと Sample 警告について
- [セットアップを選ぶ](choose-your-setup.md): 経路マップと、DMM、zurg、rex、Kodi、Stremio、Nuvio、Jellyfin/Emby プラグインをいつ使うか
- [各パーツの役割](glossary.md): DMM、zurg、rex の各パーツと、ガイドに出てくる用語を一行ずつ説明
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): Stremio に表示される緑色の画面の意味と、その対処法
- [Real-Debrid の API トークン](real-debrid-api-token.md): 取得方法、DMM と zurg への設定方法、`bad_token` などのエラーの意味
- [Usenet 入門](usenet-for-beginners.md): プロバイダー、インデクサー、NZB、購入が必要なもの、zurg と DMM の関係
- [Plex での Real-Debrid ライブラリ](real-debrid-plex.md): Plex Media Server 上の zurg の `movies` と `shows` フォルダー、システムごとの設定、よくある問題
- [Real-Debrid をドライブとしてマウント](../zurg/guides/mount-real-debrid.md): zurg の公開ビルドなら無料。Linux、Windows、Docker に対応
- [Jellyfin で TorBox を使う](../zurg/guides/torbox-jellyfin.md): zurg のフォルダー、または TB zurg プラグイン
- [Plex で Usenet をストリーミング](../zurg/guides/usenet-plex.md): Plex が再生している間、zurg が各リリースをプロバイダーから読み込みます
- [Jellyfin で Usenet をストリーミング](../zurg/guides/usenet-jellyfin.md)。NZB プラグインまたは共有マウントを使用
- [テレビで Plex の debrid ライブラリを見る](../rex/debrid-plex-tv.md): rex を使うため、ファイルを保持する Plex サーバーは不要
- [Sonarr と Radarr 用のインデクサー](../dmm/sonarr-radarr-indexer.md): DMM の Torznab と Newznab フィードを、ダウンロードクライアントとしての zurg と組み合わせて使用
- [ヘルプを得る](remote-help.md): zurg と rex の質問先、伝えるべき情報、スポンサー向けのリモートサポート
- [スポンサーシップの特典](sponsorship.md): 各特典と設定場所。DMM 向け特典はリクエストボードで獲得する方法もあります

## DMM

- [Prowlarr でキャッシュ済みの結果を表示](../dmm/prowlarr.md) (Sonarr と Radarr を使用)
- [Torznab フィードを比較](../dmm/torznab-comparison.md) (オープンな映画 4 本を使用)
- [DMM とは何か、その使い方](../dmm/index.md): サインイン、検索、リリースのボタン、ライブラリ
- [Android 向け DMM Mobile](../dmm/android.md): スマートフォン、タブレット、Android TV、Fire TV に対応
- [Stremio で DMM を使う](../dmm/stremio.md): DMM Cast アドオンで Stremio 視聴、うまくいかないときの対処法
- [Debridio と並べて DMM Cast を試す](debridio-to-dmm-cast.md): ディスカバリー用のアドオンを残したまま、Stremio で特定のリリースを選ぶ
- [ハッシュリスト](../dmm/hashlists.md): 共有リストを探して debrid ライブラリに追加する、自分のリストを共有する
- [DMM での TorBox](../dmm/torbox.md): サインイン、各プランでできること、Instant TB、Cast、Usenet リリースを TorBox Pro に送る方法
- [Safari で DMM のボタンを使う](../dmm/safari.md): Mac、iPhone、iPad 向けにブラウザ拡張をユーザースクリプトとして使う
- [DMM 経由の Seerr](../dmm/seerr.md)
- [Sonarr と Radarr 用インデクサー](../dmm/sonarr-radarr-indexer.md): DMM の Torznab フィードと Newznab フィード
- [DMM の Wanted リスト](../zurg/guides/dmm-wanted.md): **Want** を押したものを zurg が取得します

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
