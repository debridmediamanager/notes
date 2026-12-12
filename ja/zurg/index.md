# zurg

zurg は、debrid アカウントと Usenet ライブラリをひとつの仮想フォルダにまとめます。ローカルに動画は一切保存しません。プレーヤーが要求するまで何も取得されません。60 GB のリマックスでも、ローカルディスクを 60 GB 使うことはありません。

同じライブラリを見る 4 つの方法:

| エンドポイント | 用途 |
|---|---|
| `/dav/` | WebDAV。rclone がマウントするもの |
| `/http/` | HTML のディレクトリブラウザ |
| `/infuse/` | Infuse の癖に合わせた WebDAV のバリエーション |
| `/strm/` | `.strm` ファイル内の署名付き URL。マウントではなく URL を求めるプレーヤー向け |

修復機能、Usenet の読み取り性能、対応プロバイダーについては、[zurg と Decypharr、NzbDav、AltMount、Warpbox の比較](compare.md)をご覧ください。

## セットアップ {#setup}

[セットアップを選ぶ](../guides/choose-your-setup.md) では、再生方法、プロバイダー、取得方法を比較しています。ルートが決まったら、ホストに zurg をインストールしてください。

- [Linux](setup/linux.md) — FUSE 3 と systemd による自動起動
- [Docker](setup/docker.md) — ホストから見えるマウントを持つ Linux ホスト
- [macOS](setup/macos.md) — macFUSE と launchd による自動起動
- [Windows](setup/windows.md) — WinFsp とドライブレター用のタスク

## プロバイダー {#providers}

zurg をアカウントに接続します。
各ページでは、認証情報と `config.yml` の設定項目を説明しています。
例はすべて Docker を使っています。バイナリでインストールする場合も、設定項目は同じです。
コマンドについては [セットアップ](setup/index.md) を参照してください。

| ページ | 違う点 |
|---|---|
| [Real-Debrid](providers/realdebrid.md) | ファイル単位の選択、`__downloads__`、CDN ホストの選択、`.strm` 用の別トークン |
| [TorBox](providers/torbox.md) | ライブラリ更新ごとのリクエストは 1 回。帯域幅ではなく、同時アクティブスロットの上限で制限される |
| [AllDebrid](providers/alldebrid.md) | ファイル一覧は専用のエンドポイントから届くため、最初のスキャンでは少しずつ埋まっていく |
| [Premiumize](providers/premiumize.md) | 完了した転送と、クラウドに残ったファイルを、フォルダ構成ごと扱う |
| [Debrid-Link](providers/debridlink.md) | seedbox の一覧にはすべてのファイルが含まれ、キャッシュチェックはない |
| [Offcloud](providers/offcloud.md) | サイズは配信サーバーで確認し、フォルダパスはキャッシュされたメタデータから取得する |
| [Usenet](providers/usenet.md) | プロバイダー項目としての `nzb` タイプ。トークンは不要で、代わりに監視ディレクトリを使う |
| [TorBoxの制限](providers/torbox-limits.md) | TorBox のスロットリングの背景にある実測値と、zurg がそれに合わせてどうペース調整するか |
| [TorBox ニュースサーバー](providers/torbox-news-server.md) · [ElfHosted ニュースサーバー](providers/elfhosted-news-server.md) | 同梱の Usenet アカウントが通信上どういうものか |

[共通ページ](providers/index.md)では、Docker でアカウントを追加する 3 つの方法と、設定ローダーが適用するルールを説明しています。

## ガイド {#guides}

ライブラリを扱う

- [Usenet](guides/usenet.md) — `nzb` バックエンドの全体の流れ: ニュースアカウント、NZB、マウント、Plex
- [Sonarr と Radarr（Usenet 用）](guides/sonarr-radarr.md) — *arr の検索と zurg の応答を SABnzbd として扱うので、インポートはダウンロードではなく名前の変更で済みます
- [Sonarr と Radarr（torrent 用）](guides/sonarr-radarr-torrents.md) — 同じ内容ですが、zurg が qBittorrent として応答します。Prowlarr も使います
- [Sonarr と Radarr 向けの zurg 検索](guides/sonarr-radarr-fetch.md)。Radarr と Sonarr はリストを保持し、zurg がリリースを探して配置します。どちらにもインデクサーやダウンロードクライアントは不要です。
- [`__magic__`](guides/magic.md) — レイアウトが保存されるディレクトリ（そのため自分で整理できます）。ライブラリはタイトル順に整理され、Kodi や Plex で使えます
- [リネーム](guides/renaming.md) — ライブラリ内のどこでもリリースやファイルの名前を変更できます。移動は拒否され、その理由がページに書かれています
- [Plex](guides/plex.md) — zurg が Plex トークンでできること、そして意図的にできないこと
- [Jellyfin](guides/jellyfin.md) — Jellyfin 向けの同じ内容です
- [zurg 付きの rex](../rex/with-zurg.md) — Plex アプリ向けのメディアサーバーです。ファイルは持たず、zurg がデバッドアカウントから中身を埋めます。詳しくは [rex](../rex/index.md) をご覧ください
- [Stremio アドオン](guides/stremio.md) — Stremio が自分のインデクサーを検索し、Usenet バックエンドから直接再生します
- [Watchlist と Seerr](guides/acquisition.md) は、自分のインデクサー経由で頼んだものを取得します
- [Plexのウォッチリスト](guides/plex-watchlist.md) は、その Plex 側の機能です
- [DMM のWanted リスト](guides/dmm-wanted.md) は、DMM で Want を押したものを取得します。ほかに設定するものはありません
- [ローカルライブラリ](guides/local-libraries.md) は、共有されたリリースのリストを自分のアカウント経由で再生します
- [Android と Google TV](guides/android.md) は、ライブラリ全体をスマートフォンやテレビボックスで動かします

## 移行 {#migrating}

移行: 既存のライブラリを、再ダウンロードも再スキャンもせずに zurg へ移します。

- [AltMount からの移行](migrate/altmount.md)
- [decypharr からの移行](migrate/decypharr.md)
- [InfiniDysk からの移行](migrate/infinidysk.md)
- [nzbdav からの移行](migrate/nzbdav.md)
- [streamnzb からの移行](migrate/streamnzb.md)

## リファレンス {#reference}

- [設定](reference/config.md) — `config.yml` のすべてのオプション
- [コマンドライン](reference/cli.md) では zurg のバイナリが受け付けるすべてのコマンドとフラグを一覧できます
- [アウトバウンド ID](reference/outbound-identity.md) では、zurg が呼び出すサービスに自分自身について何を伝えるかを説明しています
- [MCPサーバー](reference/mcp.md) では、AI エージェントが Model Context Protocol 経由で zurg を操作する方法を説明しています
- [タグ](reference/tags.md) — torrent にどのタグが付けられ、その理由は何か
- [変更履歴](reference/changelog.md) — いつ何が変わったか

## 内部構造 {#internals}

zurg の構成、計測結果、そして扱いにくい部分の設計メモです。

- [アーキテクチャ](internals/architecture.md) — 全体の構造と、壊れやすい不変条件
- [Debrid のベースライン](internals/debrid-baseline.md) — zurg のコストと、RD、AD、TorBox across での体感速度
- [Torrent のライフサイクル](internals/torrent-lifecycle.md) — 取得の実行中に各アカウントが実際に返す情報（ライブで計測）
- [SABnzbd クライアント仕様](internals/sabnzbd-client-contract.md) — Sonarr と Radarr が期待する正確な形式
- [Plex のゴミ掃除](internals/plex-trash-sweep.md) · [ストリームのタイムアウトの回帰](internals/stream-timeout-regression.md) · [ディレクトリ設定の UI/UX](internals/uiux.md)
- [E2E テスト](internals/e2e-test.md) · [Real-Debrid API のメモ](internals/realdebrid-behavior.md)
- [qBittorrent クライアント仕様](internals/qbittorrent-client-contract.md) · [永続キャッシュ](internals/persistent-caches.md)
- [命名規則](internals/naming.md) · [rclone の移動拒否](internals/rclone-move-refusal.md)

---

zurg はスポンサー向けに配布しています: [GitHub Releases](https://github.com/debridmediamanager/zurg/releases)
· [スポンサー](https://gatekeeper.debridmediamanager.com/) · [Discord](https://discord.com/invite/7u4YjMThXP)
