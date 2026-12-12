# Prowlarr で キャッシュ済みの debrid の結果を取得するには? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Prowlarrで **Generic Torznab** を追加します。Real-Debridの場合は、`https://debridmediamanager.com/api/torznab/rd/cached` を **Url** に貼り付け、DMMのAPIキーを **API Key** に入力します。末尾の `/cached` は、DMMがキャッシュ済みと記録したリリースだけにこのフィードを絞り込みます。

Prowlarrは、Sonarr と Radarr のインデクサーを管理します。アプリを1つだけ使っている場合は、[DMMを直接追加](sonarr-radarr-indexer.md)することもできます。どちらの方法でも、取得には [zurg](../zurg/guides/sonarr-radarr-torrents.md) などの別のダウンロードクライアントを使ってください。

## セットアップの動画を見る {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

YouTubeで[英語版](https://youtu.be/Kol1vlQkDk4)または[ブラジルポルトガル語版](https://youtu.be/chyWrwBz2yg)をご覧いただけます。

## 1. フィードを追加する {#1-add-the-feed}

1. DMM の API キーは [Torznab ページ](https://debridmediamanager.com/torznab) で取得します。有効な [スポンサーシップ](../guides/sponsorship.md) が必要です。
2. Prowlarr で **Indexers** を開き、**Add Indexer** を押して **Generic Torznab** を検索します。torrent の結果を選択します。

![Prowlarr's Add Indexer window filtered to one Generic Torznab row](../assets/prowlarr/pick.webp)

3. フィードには `DMM RD cached` のように分かりやすい名前を付けます。**Enable** はオンのままにします。**Sync profile** は **Standard** を使い、最初のテストでは **Tags** を空欄のままにします。
4. URL は 1 つだけ選びます。**API Path** が表示されている場合は `/api` のままにします。Prowlarr がこのパスを URL の後ろに追加します。

| Provider | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

TorBox を使う場合は、先に DMM の Torznab ページで **Link a provider key** を使ってください。Prowlarr の入力欄には引き続き DMM のキーを入れます。[その他のプロバイダーとフィードの設定](sonarr-radarr-indexer.md#which-feed)

![Generic Torznab settings with a sample name, Real-Debrid feed and placeholder key](../assets/prowlarr/feed.webp)

5. キーを入力し、**Test** を押します。テストに成功したら保存します。スクリーンショットではプレースホルダーを使っています。実際のキーはスクリーンショットに写さないようにしてください。
6. **Search** で 1 つのタイトルを検索し、各結果がどのインデクサーから来たかを確認します。有効になっている他のインデクサーからも、キャッシュされていないリリースが返ってくることがあります。想定と件数が違う場合は [2 つの DMM フィードを比較](torznab-comparison.md) してください。

## 2. Sonarr と Radarr を接続する {#2-connect-sonarr-and-radarr}

**設定** → **Apps** を開きます。アプリがすでに接続されていれば、二重に追加せず、そのアプリの設定を確認してください。そうでなければ **Applications** の下にある **+** を押して、アプリを選びます。

| Field | 入力する内容 |
|---|---|
| Prowlarr Server | もう一方のアプリが Prowlarr に接続するためのアドレス |
| Sonarr Server or Radarr Server | Prowlarr がそのアプリに接続するためのアドレス |
| API Key | 受け取る側のアプリにある API キー（**設定** → **General** で確認） |

`prowlarr`、`sonarr`、`radarr` というサービス名で共有の Docker ネットワークを使っている場合、`http://prowlarr:9696`、`http://sonarr:8989`、`http://radarr:7878` を使いました。お使いのネットワークの名前と内部ポートに合わせてください。別々のコンテナで動かしている場合、`localhost` は呼び出し側のコンテナ自身を指すので注意してください。

新しく作ったアプリでは **Full Sync** を使いました。これを使うと、Sonarr や Radarr 側で行ったインデクサーの変更が、Prowlarr によって上書きされます。すでにある環境を変更する前に、[Prowlarr の同期オプション](https://wiki.servarr.com/prowlarr/quick-start-guide)を確認してください。それぞれのアプリで接続テストを行い、保存します。

![Applications の下に Sonarr と Radarr が並び、どちらも Full Sync を使っている Prowlarr の画面](../assets/prowlarr/apps.webp)

## 3. 両方の設定を確認する {#3-check-both-ends}

Prowlarr で **Sync App Indexers** を押します。Sonarr と Radarr で **Settings** → **Indexers** を開きます。`DMM RD cached (Prowlarr)` というエントリを探して、そのインデクサーをテストします。Prowlarr でのテストが成功しても、それは最初の接続を確かめただけです。

エントリが見当たらない場合は、アプリの接続と、アプリおよびインデクサーに付いているタグを確認してください。エントリのテストは通るのに、完了したダウンロードがキューに残り続ける場合は、[インポートパスを確認](../guides/sonarr-stuck-importing.md)してください。

**テスト日: 2026年12月12日。** Prowlarr 2.5.2.5491 で *Sintel* を検索したところ、5件の結果が返り、それぞれ 100 seeders と表示されました。Radarr でも Prowlarr 経由で同じ5件が見つかりました。同期されたフィードは Sonarr 4.0.20.3014 と Radarr 6.3.0.10514 のどちらでもテストに合格しました。テストでは、テスト用のキーを供給するローカルのリレーを経由して、実際の Real-Debrid フィードを使いました。両方の URL で Torznab の機能情報（capabilities）が返されました。TorBox の検索やダウンロードの送信は行っていません。
