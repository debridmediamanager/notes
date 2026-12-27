# TorBox ホストの Usenet {#torbox-hosted-usenet}

`type: torbox_nzb`

TorBox Proプランを使うと、Usenetの部分はTorBoxが代わりに行います。zurgは
watchディレクトリにある`.nzb`ファイルをあなたのTorBoxアカウントに投稿します。
TorBoxが各リリースを取得し、修復して、ほかのTorBoxのダウンロードと同じように配信します。
zurgは、TorBoxが取得したものをマウント内でほかのものと並べて表示します。
ニュースサーバーのアカウントは必要なく、Usenetの記事をお使いのマシンでデコードすることもありません。

これは[TorBoxのニュースサーバー](torbox-news-server.md)ではありません。それは`nzb`バックエンド用のログインで、記事を自分で読み込みます。
詳しくは[Usenet](usenet.md)にあります。
また、`torbox`エントリーでもありません。そちらはあなたのtorrentを一覧表示するもので、
[TorBox](torbox.md)のページで説明しています。

## 必要なもの {#what-you-need}

- **TorBox Pro プラン。** 下位のプランでは NZB を利用できません。
- **TorBox API キー** ([torbox.app/settings](https://torbox.app/settings))。
  `torbox` エントリで使うのと同じキーです。
- **最新の zurg nightly。** Nightly を使うには、有効なスポンサーシップが必要です。
- **通常のホスト。** zurg+rex Android(スマートフォン上で動く Plex サーバー)には `torbox_nzb` バックエンドがありません。Android デバイスでは、代わりに DMM の TorBox Cast か Kodi アドオンで TorBox がホストする NZB を再生してください。

## 設定する {#configure-it}

このエントリーは `token` を受け取ります。`nntp` ブロックはありません。NZB アカウントではトレントを追加できないため、`watchlist` は設定できません。

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

新規にコンテナをインストールする場合は、まず `~/zurg/secrets/torbox` にキーを保存してから、セットアップでそれを読み込ませてください。

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

すでに `config.yml` があるインストールでは、`http://localhost:9999/config/` の Dashboard にある **Add provider** を使い、`torbox_nzb` を選ぶこともできます。どちらの方法でも、最後に zurg を再起動してください。

```bash
docker compose restart zurg
```

## NZB の取り込み方法 {#how-nzbs-get-in}

`nzb` エントリに届くものは、すべて同じ経路でこのエントリに届きます。DMM の TorBox アクションだけが zurg を経由しない例外です。

- **ウォッチディレクトリ。** 設定ファイルの横にある `nzbs/` にファイルを置いてください（ホストでは `~/zurg/nzbs/`、コンテナ内では `/config/nzbs/`）。zurg がそれを TorBox に送信します。
- **Sonarr と Radarr。** zurg の SABnzbd 互換エンドポイント経由で届きます。[Usenet 向けの Sonarr と Radarr](../guides/sonarr-radarr.md) を参照してください。
- **取得。** Newznab インデクサー、DMM Wanted、ウォッチリストからここに取得されます。[取得](../guides/acquisition.md) を参照してください。
- **Usenet 結果に対する DMM の TorBox アクション。** NZB を TorBox に直接送信します。リリース一覧には zurg にも表示されますが、zurg はそのための NZB を保持していません。そのため、TorBox が削除した後は、修復ボタンでは再取得できません。

TorBox が取得できない投稿は、失敗したダウンロードとして Sonarr や Radarr に報告されます。クライアントはそのリリースをブロックリストに入れて、再検索します。

## `nzb` との違い {#what-differs-from-nzb}

- **ニュースアカウントは不要です。** 接続数の上限を見積もる必要も、プロバイダーの保持期間を検討する必要もありません。投稿をどこから取得できるかは TorBox 自身のスプールが決めます。
- **ここで記事をデコードすることはありません。** リリース全体を TorBox が取得します。記事の取得、PAR2 による修復、記事キャッシュ、記事チェックはいずれも適用されませんが、デコード済みアーカイブのディスクキャッシュは引き続き使われます。取得が完了したかどうかは、TorBox が取得したかどうかで判定します。
- **キャッシュは 30 日間です。** 他の人がすでに TorBox で取得したリリースは、すぐに利用できます。TorBox は、キャッシュしてから 30 日後にそのリリースを削除します。ダッシュボードの修復ボタンは、NZB をもう一度投稿することで再取得します。そのため、ファイルは `nzbs/` に残しておいてください。zurg は自動では再投稿しません。TorBox は、ユーザーの操作を伴わない再ダウンロードを不正利用とみなすためです。
- **自分のダウンロードは残ります。** 2026 年 12 月 28 日の夜間ビルド以降は、リリースまたは `nzbs/` にある NZB を削除すると、zurg の投稿によって TorBox 上に作られたダウンロードも削除されます。投稿前から同じ NZB のダウンロードがアカウントにあった場合は、そのダウンロードは残り、以後はその状態のものとして一覧に表示されます。zurg は、投稿の前に毎回アカウントとそのキューを確認して両者を区別します。区別できない場合は、そのダウンロードが失敗または期限切れになったときにのみ削除します。正常に動いているダウンロードは残り、TorBox 上で削除するまでスロットやアカウント内の位置を保持し続けます。これは、古い zurg が投稿した NZB や、TorBox のキューで開始を待っていたダウンロードにも当てはまります。残るものは、ログにそれぞれ記録されます。
- **処理中の NZB ごとにスロットを使用します。** TorBox がまだ取得中の投稿は、プランのアクティブスロットを 1 つ使用します。同じキーの `torbox` エントリーも、同じスロットをトレントに使用します。
- **1 時間に 60 件まで投稿できます。** TorBox は、キーごとに 1 時間あたり新しい NZB を 60 件まで受け付けます。`nzbs/` がいっぱいの状態で初回起動した場合のように大量のバックログがあると、処理が終わるまで数時間かかります。

## TorBox に既にあるものだけを取り込む {#taking-only-what-torbox-already-holds}

`cached_only` はデフォルトでオフです。その場合、TorBox は受け取った NZB をすべて取得します。`cached_only: true` にすると、各 NZB は TorBox の `add_only_if_cached` 付きで投稿され、TorBox は既に保持しているリリースだけを受け付けます。そのようなリリースは、TorBox がファイル一覧を返した時点で再生可能になります。キャッシュがない場合、TorBox は何も作成しません。ダウンロードも、キューのエントリも、スロットも作られません。リリースは "not cached: TorBox does not have this NZB cached and cached_only is on" という理由で failed として表示されます。Sonarr と Radarr は SABnzbd の履歴で失敗したダウンロードを確認するため、そのリリースをブロックリストに入れて再検索します。取得処理は次のリリースに進み、この失敗を DMM へのリリース情報には含めません。`nzbs/` に自分で置いた NZB は、failed として表示されたままになります。キャッシュがなかった NZB は、ファイルが変わるか zurg が再起動されるまで再投稿されません。投稿のたびに 1 時間あたり 60 回の枠を 1 つ消費するためです。ダッシュボードの修復ボタンは、TorBox にリリースを改めて取得させるためのものなので、このフラグを付けずに常に投稿します。

## インスタンスごとに NZB アカウントは 1 つ {#one-nzb-account-per-instance}

インスタンスには `nzb` のエントリか `torbox_nzb` のエントリのどちらか一方だけを指定できます。両方を指定すると `nzbs/` 内のすべてのファイルが両方に一覧されてしまいます。両方を動かしたい場合は、もう一方の種類に専用のインスタンスと専用の作業ディレクトリを用意してください。`dmm_api_key` を両方に設定している場合は、[片方の `dmm-wanted` ソースをオフにしてください](../guides/dmm-wanted.md#two-zurgs-on-one-key)。そうしないと、すべての Wanted タイトルが二度取得されてしまいます。どちらの構成も、Debrid アカウントと並べて使えます。

zurg の Stremio アドオンは、選んだ候補を、そのインスタンスに設定されている NZB アカウントへ投稿します。`torbox_nzb` を使うと、TorBox がすでに保持しているリリースは、ほかに待機中の NZB 投稿がなければアドオンの待ち時間内に再生が始まります。キャッシュされていないリリースは、先に TorBox 側で処理が完了している必要があり、プレイヤーが待てる時間より長くかかります。

## 正しく動いたか確認する {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

アカウントが1つだけの場合、そのフォルダーはマウントのルート一覧から除外されるため、マウントには `__all__` の下に同じファイルが表示されます。ディレクトリ名はエントリーの名前に従い、名前の既定値はその種類です。
