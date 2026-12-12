# Sonarr と Radarr で debrid に使うインデクサーはどれがいい？ {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

**DMM をインデクサーとして、zurg をダウンロードクライアントとして使います。** DMM がリリースを検索します。zurg は grab を受け取り、プロバイダーに追加して、インポート用にファイルを利用できるようにします。どちらの機能も [スポンサーシップ](../guides/sponsorship.md) が必要です。

たとえば、Radarr の検索で `/rd/cached` を使うと、DMM が Real-Debrid 上でキャッシュ済みと記録しているリリースが返されます。`/rd` を使うと、キャッシュされていないリリースも表示されます。キャッシュヒットは、検索時点で DMM が把握している状態を示すものです。それでも、grab はプロバイダーに受け付けられる必要があります。

## どのフィード？ {#which-feed}

各フィードは URL です。お使いのサービス用の URL を Sonarr、Radarr、Prowlarr に設定してください:

| お使いのサービス | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Real-Debrid、AllDebrid、Debrid-Link のフィードは DMM 独自の記録から取得されます。TorBox、Premiumize、Offcloud を使うには、先に各サービスのキーをリンクしておく必要があります。DMM の [Torznab ページ](https://debridmediamanager.com/torznab) で **Link a provider key** を使ってください。

キャッシュ済みのリリースはすべて **100 seeders** と表示されます。URL から `/cached` を外すと、DMM が把握しているすべてのリリースを取得できます。その場合もキャッシュ済みのものが先に並びます。キャッシュされていないリリースは、再生の前にお使いの debrid サービスでダウンロードされる必要があります。他の組み合わせは DMM の [Torznab ページ](https://debridmediamanager.com/torznab) に載っています。

## 必要なもの {#what-you-need}

- **スポンサーシップ。** [gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになります。ここで DMM API キーを取得できます。同じ 64 文字のキーが Torznab と Newznab でも使えます。
- **ダウンロードクライアントとしての zurg。** zurg は torrent 用に qBittorrent として、Usenet 用に SABnzbd として Sonarr と Radarr に応答します。どちらも zurg のナイトリービルドに含まれており、同じスポンサーシップで使えます。

## フィードを Sonarr か Radarr に追加する {#add-the-feed-to-sonarr-or-radarr}

1. Sonarr や Radarr で **Settings** を開き、**Indexers** を選んで **+** を押します。
2. **Torznab** を選びます。
3. 次の項目を入力します:
   - **Name**: `DMM`
   - **URL**: 上の表にあるご利用サービス用のフィード
   - **API Path**: `/api`
   - **API Key**: DMM の API キー
4. **Test** を押します。緑色のチェックマークが出れば、DMM から応答があったということです。**Save** を押します。

Usenet を使う場合は、手順 2 で **Newznab** を選び、URL に `https://debridmediamanager.com/api/newznab` を入力します。それ以外の手順は同じです。

**Prowlarr を使っていますか?** [フィードを追加して各アプリを接続する](prowlarr.md)方法をご覧ください。同期が済んだら、Sonarr と Radarr でエントリをテストします。一部の結果が見当たらない場合は、[完全版フィードとキャッシュ版フィードを比較](torznab-comparison.md)してみてください。

## zurg をダウンロードクライアントとして追加する {#add-zurg-as-the-download-client}

インデクサーがリリースを見つけます。zurg は、それらを debrid アカウントに入れ、Sonarr と Radarr がコピーせずにインポートできるようにする役目を担います。

- トレント: [トレントを使った Sonarr と Radarr](../zurg/guides/sonarr-radarr-torrents.md)。zurg は qBittorrent として応答します。
- Usenet: [Usenet 向けの Sonarr と Radarr](../zurg/guides/sonarr-radarr.md)。zurg は SABnzbd として応答します。

両方を設定すると、Real-Debrid フィードから取得したものが、送信から 10 秒後には Radarr のライブラリに入っていました。

## リクエストはどこで止まったの？ {#where-did-the-request-stop}

1. **検索。** リクエストを送ったアプリのインデクサー履歴を確認します。DMM の Torznab で `429` が返る場合は、リクエストの上限に達しています。[Torznab の制限](https://debridmediamanager.com/torznab)では、通常、スポンサーシップごとに 1 分あたり 20 回の検索が許可されています。Sonarr と Radarr で同じキーを共有している場合、上限は両方で一つです。繰り返しの検索は一旦止め、時間枠があくのを待ってから、一つのタイトルを再試行してください。
2. **キャッシュ。** 検索は成功したのに結果が空だった場合は、同じタイトルを `/cached` あり・なしの両方で比べます。広いフィードにだけ結果がある場合は、cached フィルターで除外されています。両方とも空なら、タイトル、プロバイダー、その他のフィルターを確認してください。
3. **取得。** リリースは見つかったのにクライアントが受け付けなかった場合は、リクエスト時点のダウンロードクライアント履歴と zurg のログを比べます。インデクサーの設定を変える前に、どのサービスがエラーを返したのか確認してください。
4. **インポート。** クライアントでの処理が終わっている場合は、Sonarr や Radarr のキューに表示されているパスを見ます。インポートを行うプロセスがそのパスを見られて、読める必要があります。Docker を使っている場合は、インポートを行うコンテナ内のパスを確認してください。Sonarr が [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md) と表示している場合は、両方のパスを比べてください。詳しくは [torrent のインポート手順](../zurg/guides/sonarr-radarr-torrents.md) を参照してください。

## 問題が起きたとき {#when-something-is-wrong}

| 表示内容 | 対処法 |
|---|---|
| **Test** で `Invalid API Key` と出る | DMM の API キーが間違っているか、途中で切れています。DMM の [Torznab ページ](https://debridmediamanager.com/torznab) または [gatekeeper](https://gatekeeper.debridmediamanager.com/) からキーをコピーし直してください。スポンサーシップが切れているキーも DMM は拒否します。gatekeeper で更新してください。 |
| 他のフィードでは動くのに、TorBox、Premiumize、Offcloud のフィードで `Invalid API Key` と出る | そのサービスのキーが紐付けられていません。DMM は `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` と応答します。[Torznab ページ](https://debridmediamanager.com/torznab) の **Link a provider key** から紐付けてください。 |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL が `/api` で終わっています。Sonarr と Radarr は **API Path** を自動で追加します。URL から `/api` を削除してください。 |

それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **dmm-support** フォーラムで質問してください。何を伝えればよいかは [ヘルプの入手方法](../guides/remote-help.md) に書かれています。

## よくある質問 {#questions}

### Prowlarr は必要？ {#do-i-need-prowlarr}

いいえ。フィードは Sonarr と Radarr に直接追加してください。Prowlarr は同じものを 2 回入力する手間を省いてくれるだけです。

### ほかのインデクサーも必要？ {#do-i-need-other-indexers}

始める時点では必要ありません。後から、DMM のほかに自分の torrent インデクサーを追加することもできます。そこから取得したリリースも、zurg を通る流れは同じです。

### Seerr でも使える？ {#does-seerr-work-with-this}

はい。Seerr、Overseerr、Jellyseerr も、Sonarr と Radarr の代わりに DMM を使えます。[Seerr を DMM 経由で使う](seerr.md) を参照してください。

### DMM の無料インデクサーはある？ {#is-there-a-free-indexer-from-dmm}

フィードはスポンサー特典です。特典がない場合は、[DMM](https://debridmediamanager.com) 自体で検索し、そこから debrid アカウントにリリースを追加してください。Real-Debrid を使う場合は、zurg の無料の公開ビルドで [ドライブとしてマウントできます](../zurg/guides/mount-real-debrid.md)。Plex で使えます。
