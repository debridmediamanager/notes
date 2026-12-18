# rex

[rex](https://rex.debridmediamanager.com/ja/) は、公式の Plex アプリ向けのメディアサーバーです。ソースがライブラリの中身を rex に伝え、再生ボタンを押すとファイルを配信します。rex は個人利用であれば無料です。[ソースコード](https://github.com/debridmediamanager/rex)は PolyForm Noncommercial ライセンスのもとで公開されています。

インストールの前に [FAQ を読んで](faq.md)ください。また、[テレビの Plex アプリで debrid ライブラリがどう見えるか](debrid-plex-tv.md)もご覧いただけます。

## ソースを選ぶ {#sources}

rex は Linux、macOS、Windows で動きます。ライブラリの供給元に合ったガイドを選んでください。

- [コミュニティアドオン](community-addons.md) は IPTV チャンネル、ローカルファイル、Web 動画を取り込みます。
- [自作のアプリ](any-source.md) は、フィード API を通じてライブラリの情報を送り、HTTP でファイルを配信します。
- [Stremio アドオン](stremio.md) は rex-stremio を通じてカタログとストリームを提供します。
- [zurg](with-zurg.md) は debrid または Usenet のライブラリを提供します。

Linux で Docker を使っていますか？ [自作のアプリ](any-source.md#run-rex-in-docker) と [zurg](with-zurg.md#run-rex-in-docker) のガイドには Compose の例が含まれています。

## Android で rex を実行する {#run-rex-on-android}

- [Android 版 rex](android.md) では、スマートフォン、タブレット、TV ボックス上で rex とそのアドオンを動かせます。
- [Android と Google TV 向け zurg+rex](../zurg/guides/android.md) では、スポンサー向けに debrid ライブラリと Usenet ライブラリを接続できます。

## ライブラリを移動または拡張する {#move-or-expand-your-library}

- [Plex から rex へ移行する](from-plex.md)と、[視聴履歴を取り込む](import-watched.md)
- [ライブ TV とチャンネルガイドを追加する](live-tv.md)
- [Plexamp と Plex アプリ向けに音楽を追加する](music.md)
- [Kometa でコレクションとポスターバッジを作る](kometa.md)

## 共有と再生 {#share-and-play}

- [rexを家族や友人と共有する](sharing.md)
- [アプリがプロバイダーから直接ダウンロードできるようにする](direct-download.md)

## アドオンを作る {#build-an-addon}

[rex のアドオンの仕組みを学ぶ](addons.md)、そして Python でアドオンを作る。

- [ホームビデオのチュートリアル](addon-home-videos.md)
- [音楽のチュートリアル](addon-music.md)
- [IPTV のチュートリアル](addon-iptv.md)

[字幕、エクストラ、チャプター、コレクション、プレイリストを](addon-more.md)アドオンに追加する。
