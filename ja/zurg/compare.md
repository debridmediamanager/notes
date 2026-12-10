# zurg、Decypharr、NzbDav、AltMount、Warpbox の比較 {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## ファイルの再生が止まったら何が起きるか {#what-happens-when-a-file-stops-playing}

Torrent は、Real-Debrid のアカウントに残ったままでも、そのファイルのリンクが動かなくなることがあります。zurg は、ファイルを再生可能としてマークする前にサンプルリンクを1つ確認します。修復ワーカーは、リリースを再度追加することがあります。修復が有効で、その torrent を保持しているどのアカウントも復旧できない場合、zurg はそのハッシュを設定済みの他のアカウントに提示し、いずれかのアカウントにキャッシュ済みのものがあれば、そのコピーを保持します。恒久的な失敗が起きた場合、zurg の Plex trash sweep は、通常の猶予期間を待たずに、欠落したライブラリのエントリを削除できます。 [Real-Debrid guide](providers/realdebrid.md) · [Repair and cross-account recovery](internals/architecture.md#repair) · [Plexのゴミ掃除](internals/plex-trash-sweep.md)

Real-Debrid のアドで `451 infringing_file` が返される理由は2つあります。zurg はリリース名をプロバイダーの既知のファイル名ルールと照合します。その照合に引っかかった場合、zurg の qBittorrent エンドポイントは該当するグラブを即座に拒否するため、Sonarr や Radarr は別のリリースを試せます。また、アカウントへのアドが短時間に集中すると、名前に問題がなくても同じレスポンスが返ることがあります。その場合 zurg は、再試行する前に待機します。[Real-Debrid の制限](providers/realdebrid.md#limits-worth-knowing)

| サーバー | 向いている用途 |
|---|---|
| zurg nightly | debrid アカウントと Usenet のファイルをまとめてマウントします。torrent の取得には qBittorrent 互換エンドポイント、NZB には SABnzbd 互換エンドポイントを使います。[プロバイダーガイド](index.md#providers) |
| Decypharr | debrid と Usenet を 1 つのゲートウェイで管理します。arr 向けに qBittorrent と SABnzbd の API を備えています。マウントには torrent と NZB のジョブ用に別々のディレクトリがあります。[Decypharr](https://github.com/sirrobot01/decypharr) · [マウントのレイアウト](migrate/decypharr.md) |
| NzbDav | NZB を WebDAV で閲覧し、SABnzbd 互換 API で投入します。ヘルスチェックにより、ニュースプロバイダーから削除されたコンテンツの差し替えを開始できます。[NzbDav](https://github.com/nzbdav-dev/nzbdav) · [マウントのレイアウト](migrate/nzbdav.md) |
| AltMount | Usenet ライブラリを仮想ファイルシステムとしてマウントします。シーズンパックや保存済みの RAR に使っている場合は、下の表でそのアーカイブ種別での性能を比較してください。[AltMount](https://github.com/kipsilabs/altmount) · [マウントのレイアウト](migrate/altmount.md) |
| Warpbox | TorBox のライブラリを WebDAV で公開します。ダウンロードリンクをキャッシュし、スキャンで多数のファイルを開くときは API リクエストをキューに入れます。[Warpbox](https://github.com/mainlink0435/warpbox) |

TorBox のアカウントでは、zurg は API リクエストの数も制限し、CDN ホストごとへの過剰な接続もキューに入れて待たせます。これらの制限は、それぞれ異なる操作を対象としています。リンク解決で `429` が返された場合は、アカウントのクールダウンが終わるまで待つ必要があるかもしれません。 [TorBox の制限](providers/torbox.md#limits-worth-knowing)

## Usenet の読み込みパフォーマンス {#usenet-read-performance}

DMM のラウンド11の計測は、2026年9月7〜8日に行われたビルドを対象にしました。専用の4コアと、ターゲットごとに10本のNNTP接続を使っています。コールドオープンは最初の1MBを読み終えるまでの時間を測りました。以下は、最も多くのターゲットで提供された5つのエントリの公開済み中央値です。Decypharr が提供したのは4つのエントリでした。表には、この比較のうちラウンドで動作した4つのサーバーを載せています。レポートには InfiniDysk と直接の NNTP リーダーも含まれています。Warpbox は今回のテストの対象外でした。 [ラウンド11の方法、ビルド、結果](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| 9月のビルド | 連続読み取り (MB/s) | コールドオープン (秒) | 保存済み RAR の読み取り (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (テスト時の表記は NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg は連続読み取りの中央値が最も高く、コールドオープンの中央値が最も短くなりました。保存済み RAR では AltMount が最速でした。破損ファイルのエントリでは、ハーネスがマウントのたびにキャッシュ済みの正常なファイルを読み直しています。この温かい読み取りも、公開された中央値に含まれています。ご自身のライブラリに近いワークロードを比べたい場合は、個々のリリースの行をご覧ください。 [修正内容と生の結果](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## 公開 zurg を使うか、スポンサー向けのナイトリービルドを使うか {#public-zurg-or-sponsor-nightly}

公開版 v1.0.1 では、zurg の Real-Debrid マウントと修復サポートを引き続き提供しています。他の debrid プロバイダー、直接の Usenet、または上で説明した qBittorrent と SABnzbd のインターフェースが必要な場合は、スポンサー向けナイトリービルドを選んでください。パスワード付きの NZB については、NZB にパスワードが含まれていれば、ナイトリービルドで暗号化された RAR5 アーカイブ（ヘッダーが暗号化されたものを含む）内の非圧縮ファイルをストリーミングできます。ヘッダーが暗号化された非圧縮の 7z セットにも対応しています。RAR4 の暗号化と、中身だけが暗号化された 7z セットは拒否します。[公開版 v1.0.1 のリリースノート](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Usenet ガイド](guides/usenet.md)
