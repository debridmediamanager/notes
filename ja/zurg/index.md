# zurg

zurgは、debridアカウントとUsenetライブラリを1つの仮想フォルダにまとめます。プレイヤーは動画を再生しながら必要な部分だけを読み込むので、60 GBの映画でも、ローカルのディスク容量が60 GB必要になることはありません。

## セットアップ {#setup}

[セットアップを選ぶ](../guides/choose-your-setup.md)では、zurg をどこで動かすかを決められます。[インストールガイド](setup/index.md)では、インストーラーと、各プラットフォームに必要なものを説明しています。

- **コンピューターで** — [Linux](setup/linux.md)、[macOS](setup/macos.md)、[Windows](setup/windows.md)
- **コンテナで** — [Docker on Linux](setup/docker.md)、[Unraid](setup/unraid.md)
- **スマートフォンやテレビで** — [Android と Google TV 向けの zurg+rex](guides/android.md)

## プロバイダー {#providers}

[アカウントを追加する](providers/index.md)には、セットアップ中、ダッシュボード内、または`config.yml`で行います。認証情報と設定には、利用するサービスを選んでください。

- **Debrid** — [Real-Debrid](providers/realdebrid.md)、[TorBox](providers/torbox.md)、[AllDebrid](providers/alldebrid.md)、[Premiumize](providers/premiumize.md)、[Debrid-Link](providers/debridlink.md)、[Offcloud](providers/offcloud.md)
- **Usenet** — [自分のニュースサーバー](providers/usenet.md)、または[TorBoxのホスト型Usenet](providers/torbox-nzb.md)

アカウントの上限やバンドルされたニュースサーバーについては、[TorBoxの上限](providers/torbox-limits.md)、[TorBoxのニュースサーバー](providers/torbox-news-server.md)、[ElfHostedのニュースサーバー](providers/elfhosted-news-server.md)をご覧ください。

## ガイド {#guides}

[zurgの全ガイドを見る](guides/index.md)か、やりたいことを選んでください。

- **視聴する**: [Plex Media Server](guides/plex.md)、[rexとPlexアプリ](../rex/with-zurg.md)、[Jellyfin](guides/jellyfin.md)、[Stremio](guides/stremio.md)で視聴できます。
- **リクエストを自動化する**: [Sonarr と Radarr](guides/index.md#automation)、[DMM の Wanted リスト](guides/dmm-wanted.md)、または [Seerr](guides/acquisition.md) を使います。
- **ファイルを整理する**: [`__magic__`](guides/magic.md) でまとめるか、[リリース名を変更](guides/renaming.md)します。

## 移行 {#migrating}

[メディアサーバーを比較](compare.md)するか、[zurg への移行を計画](migrate/index.md)してください。切り替える前に、ファイルパス、視聴履歴、カスタムポスターがどうなるかを確認しておきましょう。

## リファレンス {#reference}

[zurg リファレンス](reference/index.md) では、[設定](reference/config.md)、[コマンド](reference/cli.md)、[タグ](reference/tags.md)、[MCP サーバー](reference/mcp.md)、[アウトバウンド ID](reference/outbound-identity.md)、[変更履歴](reference/changelog.md) を扱っています。

| ライブラリのアドレス | 用途 |
|---|---|
| `/dav/` | WebDAV クライアントと rclone マウント用 |
| `/http/` | Web ブラウザでライブラリを閲覧する用 |
| `/infuse/` | Infuse 用の WebDAV |
| `/strm/` | `.strm` ファイル内の署名付き URL 用 |

## 内部構造 {#internals}

[zurg の内部を見る](internals/index.md) で、アーキテクチャ、パフォーマンス計測、クライアントプロトコル、テストについて確認できます。

[zurg をダウンロード](https://zurg.debridmediamanager.com/ja/download.html) · [スポンサーになる](https://gatekeeper.debridmediamanager.com/) · [ヘルプを得る](../guides/remote-help.md)
