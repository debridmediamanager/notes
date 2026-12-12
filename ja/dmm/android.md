# Android で Real-Debrid ライブラリを管理するには？ {#how-do-i-manage-my-real-debrid-library-on-android}

[DMM Mobile](https://debridmediamanager.com/mobile)は、Androidのスマートフォン、タブレット、テレビで使える無料のアプリです。アカウントにある映画やシリーズを閲覧し、利用可能なコピーを確認して再生できます。アプリはプロバイダーと直接やり取りします。AllDebrid、Premiumize、Debrid-Link、TorBox、Offcloudも使えます。

リリースを探してプロバイダーに追加するだけでよい場合は、[ブラウザでDMMを開いてください](index.md)。インストールは不要です。Stremioで再生するには、[DMM Cast](stremio.md)を使うと、選んだものがストリームリストに表示されます。

## ダウンロードを選択 {#choose-a-download}

| デバイス | 始め方 |
|---|---|
| Android のスマートフォンまたはタブレット | [Download for Android](https://debridmediamanager.com/mobile)。最近の端末のほとんどは `arm64-v8a` の APK を使います。 |
| Android TV またはTVボックス | そのボックスがどの Android アプリに対応しているか確認してください。32 ビットのシステムの場合は、同じページにある `armeabi-v7a` のファイルを使います。 |
| Fire TV または Fire タブレット | [Debrid Media Manager on the Amazon Appstore](https://www.amazon.com/dp/B0HRQBCR4M)なら、アップデートは自動で行われます。 |

APK には Android 7 以降が必要です。アップデートは同じダウンロード元から受け取るようにしてください。APK を直接入れたもの、Google Play 版、Amazon 版では署名が異なります。入れ替える前に、[ダウンロードページ](https://debridmediamanager.com/mobile)を確認してください。

## 自分のライブラリを使う {#use-your-own-library}

スマホやタブレットでは、**Accounts** からプロバイダーを選びます。Real-Debrid はデバイスコードでサインインできます。TorBox は API キーを使います。テレビでは、DMM にサインインしたスマホでサインインコードをスキャンするか、[テレビのペアリングページ](https://debridmediamanager.com/tv) を開きます。自分のデバイスに表示されたコードだけを承認してください。

**Library** では、映画や番組を探すには **Titles**、個々のリリースを探すには **Torrents** を使います。複数のアカウントを接続している場合は、プロバイダーのフィルターを確認してください。

たとえば、同じアカウントに *Sintel* を 2 つ追加した場合、ポスターが 1 つしか表示されないことがあります。それを開くと、ファイルを比較できます。もし片方が見当たらない場合は、**Torrents** に切り替えてリリース名で検索してください。

[Fire TV のプレビューを見る](https://youtu.be/k-ZhwzHk4FE) または [利用できる構成を比較する](../guides/choose-your-setup.md)
