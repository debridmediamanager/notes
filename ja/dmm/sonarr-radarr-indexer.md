# Sonarr と Radarr で debrid に使うインデクサーはどれがいい？ {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

**DMM の Torznab フィード**を、ダウンロードクライアントの **zurg** と組み合わせて使います。このフィードには、お使いの debrid サービスにすでにキャッシュされているリリースが並びます。Sonarr または Radarr がリリースを取得すると、zurg がそれを debrid アカウントに保存します。数秒後にエピソードや映画がインポートされます。何もダウンロードされず、シーダーがいないトレントを待つこともありません。Usenet の場合は、DMM の **Newznab** フィードが同じ役割を果たします。どちらのフィードも [DMM スポンサー](../guides/sponsorship.md)向けで、DMM API キーが必要です。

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

1. Sonarr か Radarr で **Settings** を開き、**Indexers** を選んで **+** を押します。
2. **Torznab** を選びます。
3. 以下を入力します:
   - **Name**: `DMM`
   - **URL**: 上の表にある、お使いのサービス用のフィード
   - **API Path**: `/api`
   - **API Key**: お使いの DMM API キー
4. **Test** を押します。緑のチェックマークが出れば DMM が応答しています。**Save** を押します。

Usenet の場合は、手順 2 で **Newznab** を選び、URL に `https://debridmediamanager.com/api/newznab` を使います。それ以外は同じです。

**代わりに Prowlarr を使いますか？** **Indexers** を開き、**Add Indexer** を押して **Generic Torznab** を選びます。**Url**、**API Path**、**API Key** を同じように入力し、**Test** を押して保存します。その後は Prowlarr が Sonarr と Radarr にフィードを渡してくれます。

## zurg をダウンロードクライアントとして追加する {#add-zurg-as-the-download-client}

インデクサーがリリースを見つけます。zurg は、それらを debrid アカウントに入れ、Sonarr と Radarr がコピーせずにインポートできるようにする役目を担います。

- トレント: [トレントを使った Sonarr と Radarr](../zurg/guides/sonarr-radarr-torrents.md)。zurg は qBittorrent として応答します。
- Usenet: [Usenet 向けの Sonarr と Radarr](../zurg/guides/sonarr-radarr.md)。zurg は SABnzbd として応答します。

両方を設定すると、Real-Debrid フィードから取得したものが、送信から 10 秒後には Radarr のライブラリに入っていました。

## 問題が起きたとき {#when-something-is-wrong}

| 表示される内容 | 対処法 |
|---|---|
| **Test** で `Invalid API Key` と出る | DMM の API キーが間違っているか、途中で切れています。[DMM の Torznab ページ](https://debridmediamanager.com/torznab)か [gatekeeper](https://gatekeeper.debridmediamanager.com/) からキーをコピーし直してください。スポンサーシップの期限が切れたキーも DMM は受け付けません。その場合は gatekeeper で更新してください。 |
| 他のフィードでは動くのに、TorBox・Premiumize・Offcloud のフィードで `Invalid API Key` と出る | そのサービスのキーが連携されていません。DMM は `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` と返します。[Torznab ページ](https://debridmediamanager.com/torznab)の **Link a provider key** からリンクしてください。 |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL が `/api` で終わっています。Sonarr と Radarr は **API Path** を自分で追加します。URL から `/api` を削除してください。 |
| 検索しても何も見つからない | そのサービスには、そのタイトルのキャッシュ済みリリースがまだ DMM にありません。`/cached` を付けない URL で試すか、[DMM](https://debridmediamanager.com) でタイトルを検索してください。 |
| Grab に失敗する、またはインポートされない | ダウンロードクライアント側の問題です。[Sonarr と Radarr で torrent を使う](../zurg/guides/sonarr-radarr-torrents.md)のトラブルシューティングを確認してください。 |

それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **dmm-support** フォーラムで聞いてください。[ヘルプの頼み方](../guides/remote-help.md)に、何を含めればよいかが書かれています。

## よくある質問 {#questions}

### Prowlarr は必要？ {#do-i-need-prowlarr}

いいえ。フィードは Sonarr と Radarr に直接追加してください。Prowlarr は同じものを 2 回入力する手間を省いてくれるだけです。

### ほかのインデクサーも必要？ {#do-i-need-other-indexers}

始める時点では必要ありません。後から、DMM のほかに自分の torrent インデクサーを追加することもできます。そこから取得したリリースも、zurg を通る流れは同じです。

### Seerr でも使える？ {#does-seerr-work-with-this}

はい。Seerr、Overseerr、Jellyseerr も、Sonarr と Radarr の代わりに DMM を使えます。[Seerr を DMM 経由で使う](seerr.md) を参照してください。

### DMM の無料インデクサーはある？ {#is-there-a-free-indexer-from-dmm}

フィードはスポンサー特典です。特典がない場合は、[DMM](https://debridmediamanager.com) 自体で検索し、そこから debrid アカウントにリリースを追加してください。Real-Debrid を使う場合は、zurg の無料の公開ビルドで [ドライブとしてマウントできます](../zurg/guides/mount-real-debrid.md)。Plex で使えます。
