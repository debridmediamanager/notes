# zurg ガイド {#guides}

zurg が初めての方は、まず[ホストにインストール](../setup/index.md)して、[プロバイダーを追加](../providers/index.md)してください。

## ライブラリを設定する {#set-up-the-library}

- [Real-Debrid をドライブとしてマウントする](mount-real-debrid.md)
- [Usenet アカウントを接続して NZB を追加する](usenet.md)
- [Docker Compose で zurg、Plex、rex を実行する](docker-compose.md)
- [Android と Google TV で zurg+rex を実行する](android.md)

## プレーヤーを接続する {#connect-a-player}

- **Plex** — [Real-Debrid での Plex 利用](../../guides/real-debrid-plex.md)、[Usenet での Plex 利用](usenet-plex.md)、[Plex の設定とスキャン](plex.md)、または [zurg と組み合わせた rex](../../rex/with-zurg.md)
- **Jellyfin と Emby** — [Jellyfin での TorBox 利用](torbox-jellyfin.md)、[Jellyfin での Usenet 利用](usenet-jellyfin.md)、[Jellyfin の設定](jellyfin.md)、または [Jellyfin と Emby のスキャンレポート](library-scan-report.md)
- **Stremio** — [zurg アドオンで Usenet を検索する](stremio.md)

## 検索とインポートを自動化する {#automation}

- **Sonarr と Radarr の検索。** zurg を torrent または Usenet 用のダウンロードクライアントとして設定します。[torrents](sonarr-radarr-torrents.md) または [Usenet](sonarr-radarr.md)。[DMM をインデクサーとして追加](../../dmm/sonarr-radarr-indexer.md)するか、[リストをフォロー](import-lists.md)します。
- **zurg の検索。** Sonarr と Radarr で追跡しているタイトルについて、[zurg にリリースを探させます](sonarr-radarr-fetch.md)。
- [Whisparr をセットアップ](whisparr.md)
- [Sonarr のインポートが止まる場合の対処](../../guides/sonarr-stuck-importing.md)

## ウォッチリストとリクエストを追う {#follow-watchlists-and-requests}

- [DMM の Wanted リストを取得する](dmm-wanted.md)
- [Plex のウォッチリストを接続する](plex-watchlist.md)
- [独自のインデクサーでウォッチリストと Seerr を使う](acquisition.md) または [Seerr のリクエストを DMM に送る](../../dmm/seerr.md)

## ファイルと字幕を整理する {#organize-files-and-subtitles}

- [`__magic__` でファイルを整理する](magic.md)
- [リリースやファイルの名前を変更する](renaming.md)
- [ローカルライブラリをエクスポートしてインポートする](local-libraries.md)
- [Bazarr で字幕を追加する](subtitles.md)
