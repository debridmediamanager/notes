# debridライブラリを、Plexサーバーにファイルを置かずにテレビのPlexで見るにはどうすればいいですか？ {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

**rex** を使います。rex はファイルを一切持たないメディアサーバーです。TV、スマホ、パソコンの Plex アプリからは、ポスター、シーズン、続きから再生などを備えた、ふつうの Plex サーバーの 1 つとして見えます。**source** は、rex にライブラリの中身を伝え、各ファイルを配信する役割です。再生ボタンを押すと、rex はそのファイルを source からストリーミングします。rex のマシンには何も保存されず、マウントするドライブもありません。rex は個人利用であれば無料です。

debrid ライブラリの場合、source はたいてい **zurg** です。zurg は Real-Debrid、TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud、または Usenet のライブラリを読み取り、rex に送ります。この機能を備えた zurg のナイトリー版は、[DMM のスポンサーシップ](../guides/sponsorship.md)で利用できます。zurg は source の 1 つにすぎません。rex は[フィード API に対応する任意のアプリ](any-source.md)を source として使えますし、[rex-stremio](stremio.md) を使えば Stremio のアドオンから無料でライブラリを埋めることもできます。

![zurg は rex に登録し、ライブラリを送る。Plex アプリは rex を通して再生し、rex は各ファイルを zurg から読み取る](../assets/rex/how-it-fits.svg)

## 必要なもの {#what-you-need}

| 必要なもの | 理由 |
|---|---|
| 電源を入れっぱなしにできるマシン: Linux、macOS、または 64 ビット版 Windows | rex と zurg はここで動きます。テレビは Plex アプリを動かすだけです |
| 1 GB の RAM | rex はメディアを保存しません。ライブラリは 1 つのデータベースファイル `rex.db` にあります |
| debrid アカウントまたは Usenet プロバイダー | 映画や番組が保存されている場所です |
| [スポンサー](https://gatekeeper.debridmediamanager.com/)になること | zurg の nightly ビルドのためです。rex 自体は無料です |
| rex 専用に作った新しい無料の Plex アカウント | rex は、Plex アカウントに接続されると、そこからタイトルとポスターを取得します。そのあと、そこから自分のアカウントに共有します |
| テレビの Plex アプリ | rex は Apple TV 版の Plex で再生できることが確認されています。Plex for Android TV、Google TV、Roku、スマート TV 向けアプリはまだテストしていません。[どの Plex アプリで動きますか?](faq.md#which-plex-apps-work) を参照してください |

コンピューターがない場合は、[Android 版 rex](android.md) を使うと、Android TV、Google TV、Fire TV のボックスで無料で rex を動かせます。スポンサーの方は、zurg+rex（スマートフォン上の Plex サーバー）を使うと、debrid と Usenet のライブラリを rex につなげられます。詳しくは [zurg+rex for Android](../zurg/guides/android.md) を参照してください。

## セットアップ方法 {#how-to-set-it-up}

[rex と zurg の併用](with-zurg.md)では、ステップごとに進め方と、各ステップの後に見えるはずの画面を説明しています。ざっくり言うと次のとおりです。

1. **zurg をインストール**して、debrid アカウントを登録します。[ステップ 1](with-zurg.md#step-1-install-zurg)。
2. **rex をインストール**します。zurg と同じマシンでも、同じネットワーク上の別のマシンでもかまいません。[ステップ 2](with-zurg.md#step-2-install-rex)。
3. **新しい Plex アカウントに rex を追加**して、自分のアカウントと共有します。[ステップ 3](with-zurg.md#step-3-add-it-to-a-plex-account)。
4. **zurg の設定に 1 行追加して rex を指定**します。設定項目は `rex_url` です。その後、zurg はライブラリと、その後に起きた変更をすべて rex に送ります。[ステップ 4](with-zurg.md#step-4-connect-zurg-to-rex)。
5. **テレビの Plex アプリを開きます。** rex が他のサーバーと並んで表示され、**Movies** と **TV Shows** が使えるようになります。[ステップ 5](with-zurg.md#step-5-watch-something)。

Linux でコンテナを使いたい場合は、[Docker で rex を実行する](with-zurg.md#run-rex-in-docker)の手順で同じことができます。

## 期待される結果 {#what-you-should-see}

手順 4 のあと、rex のログに zurg が現れ、各タイトルの名前が順に表示されていきます:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` は、zurg がそのファイルの詳細をまだ読み込んでいないという意味です。少し後に送られてきます。大きなライブラリでは数時間かけて埋まっていき、各タイトルは届いたものから順に表示されます。あとから debrid アカウントに追加したもの（[DMM](../dmm/index.md) から追加したものでも、ほかの方法で追加したものでも）は、自動的に表示されます。

## 問題が起きたとき {#when-something-is-wrong}

| 見えるもの | 対処 |
|---|---|
| タイトルがファイル名で表示され、ポスターがない | rex がまだ Plex アカウントに入っていません。[step 3](with-zurg.md#step-3-add-it-to-a-plex-account) を行ってください。送信済みのタイトルは、claim が通ると名前が付きます。 |
| rex のログに `held ... no media_info yet` と出て、ライブラリが空のまま | zurg がまだライブラリを読み込み中です。終わるまで待ってください。 |
| rex のログに `waiting for a claim` と出る | [step 3](with-zurg.md#step-3-add-it-to-a-plex-account) を行ってください。 |
| rex のログに `SOURCES zurg registered` が出ない | zurg に `rex_url` がないか、綴りが間違っているか、zurg が古いバージョンです。[step 4](with-zurg.md#step-4-connect-zurg-to-rex) を確認してください。 |
| TV の Plex アプリに rex が表示されない | TV は rex と同じホームネットワークにつながっている必要があり、rex が共有されているアカウントでサインインしている必要があります。[step 5](with-zurg.md#step-5-watch-something) を確認してください。 |

[問題が起きたとき](with-zurg.md#when-something-is-wrong)（rex と zurg のページ）に全リストがあります。それでも解決しない場合は、[Discord](https://discord.com/invite/7u4YjMThXP) の **rex-support** フォーラムで聞いてください。[ヘルプの入手方法](../guides/remote-help.md) には何を書けばよいかが載っています。

## よくある質問 {#questions}

### それでもPlex Media Serverは必要ですか？ {#do-i-still-need-plex-media-server}

いいえ。このライブラリでは rex が代わりになります。ローカルファイルには Plex Media Server をそのまま使い続けられるので、両方を並行して動かすこともできます。詳しくは [Plex から rex へ移行する](from-plex.md) を参照してください。

### rcloneやマウントしたドライブは必要ですか？ {#do-i-need-rclone-or-a-mounted-drive}

いいえ。rex はネットワーク越しに zurg からすべてのファイルを読み込みます。zurg のフォルダをマウントする必要があるのは Plex Media Server だけです。

### Plex Pass は必要ですか? {#do-i-need-plex-pass}

いいえ。自宅以外での再生や動画の変換は、無料アカウントでも使えます。詳しくは [Plex Pass は必要ですか？](faq.md#do-i-need-plex-pass)

### 4K、HDR、Dolby Vision は再生できますか? {#does-it-play-4k-hdr-and-dolby-vision}

はい。rex はファイルをそのままアプリに渡します。テレビで再生できない場合は、FFmpeg が設定されていれば rex が変換します。詳しくは [FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision) を参照してください。

### Usenet にも対応していますか? {#does-it-work-with-usenet}

はい、zurg 経由で可能です。[Stream Usenet in Plex](../zurg/guides/usenet-plex.md) の手順で zurg を Usenet 用に設定し、同じ要領で rex を指すようにしてください。

### Plexアカウントは安全ですか？ {#is-it-safe-for-my-plex-account}

rex は Plex が作ったものではありません。新しい無料の Plex アカウントに登録し、手順 3 にあるとおりに自分の Plex アカウントと共有してください。[Plex アカウントは危険にさらされていますか?](faq.md#is-my-plex-account-at-risk)を参照してください。
