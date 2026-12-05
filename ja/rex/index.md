# rex

[rex](https://rex.debridmediamanager.com/ja/) は、ファイルを一切持たない公式 Plex アプリ向けのメディアサーバーです。ソースがライブラリの中身を rex に伝え、各ファイルを配信します。再生を押すと、rex がそのファイルをストリーミングします。rex は個人利用であれば無料です。[ソースコード](https://github.com/debridmediamanager/rex) は PolyForm Noncommercial ライセンスで公開されています。Linux、macOS、Windows で動作するほか、Linux 向け Docker イメージ `ghcr.io/debridmediamanager/rex:nightly` としても提供されています（[自分のアプリで使う](any-source.md#run-rex-in-docker)、[zurg と使う](with-zurg.md#run-rex-in-docker)）。

- [Android 版 rex](android.md) は、パソコンなしで、スマートフォン、タブレット、TV ボックス上で rex とそのアドオンを動かします。無料です。スポンサーの方向けには、スマートフォン上で Plex サーバーを動かす [zurg+rex](../zurg/guides/android.md) もあり、debrid と Usenet のライブラリを rex に接続できます。
- [rex よくある質問](faq.md) では、インストール前に知っておきたいことをまとめています。
- [rex をご自身のアプリで使う](any-source.md) は、HTTP でファイルを配信し、rex のフィード API に対応したソースを設定します。
- [rex を Stremio のアドオンと一緒に使う](stremio.md) は rex-stremio で rex を満たします。無料で、スポンサーになる必要はありません。
- [rex と zurg の併用](with-zurg.md) は、zurg を通じて debrid アカウントや Usenet から rex を満たします。
- [debridライブラリをテレビのPlexアプリで見る](debrid-plex-tv.md) では、Plex サーバーがファイルを持たなくても、rex がすべての Plex アプリに debrid ライブラリを表示する仕組みを説明しています。
- [rex でライブ TV を見る](live-tv.md) は、rex-live-sports を使ってライブチャンネルと番組表を追加します。
- [rex での音楽再生](music.md) は、Plexamp や対応する Plex アプリ向けに音楽ライブラリを追加します。
- [Plex から rex へ移行する](from-plex.md) は、rex を Plex と並べて、または Plex の代わりに動かします。
- [家族や友達と rex を共有する](sharing.md) は、一緒に視聴する人を招待する方法を説明しています。
- [rex アドオンの作成](addons.md) は、ホームビデオ、録画、Stremio カタログを rex に取り込みます。
- [Addon tutorials](addon-home-videos.md) では、1 つの Python ファイルで完全なホームビデオ、音楽、IPTV アドオンを作成します。
- [アドオンのその他の機能](addon-more.md) は、字幕、特典、チャプター、コレクション、プレイリストなどを追加します。
- [視聴履歴を持ち込む](import-watched.md) は、Plex から視聴状態、評価、再開位置をコピーします。
- [Kometa と rex の併用](kometa.md) は、rex ライブラリ上でコレクションとポスターのバッジを作成します。
- [アプリはプロバイダーからダウンロードします](direct-download.md) は、Plex アプリがソースのリンクからダウンロードできるようにします。そのため rex のマシンは映画のデータを中継しません。
