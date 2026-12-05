# 各コンポーネントの役割 {#what-each-piece-does}

名前だけではそれぞれの役割が分かりにくいので、1行ずつ説明します。**For sponsors** と書かれていないものはすべて無料です。必要なものを探すには、[構成の選び方](choose-your-setup.md) を使ってください。

## 3つのプロジェクト {#the-three-projects}

| 名前 | 何をするか |
|---|---|
| [DMM](https://debridmediamanager.com) (Debrid Media Manager) | リリースを探して、debrid アカウントに追加するためのウェブサイトです。Usenet と Easynews も検索できます |
| [zurg](../zurg/index.md) | すべての debrid アカウントと Usenet を 1 つのライブラリにまとめます。Plex、Jellyfin、Emby はフォルダとして読み込み、Infuse と Kodi は WebDAV 経由で読み込みます。rex はこれを直接受け取ります。最新ビルドはスポンサー向けです |
| [rex](../rex/index.md) | 自分のファイルを持たない、Plex アプリ向けのメディアサーバーです。zurg またはアドオンが、何があるかを教えてくれます。個人利用は無料です |

## DMMから直接視聴する {#watching-straight-from-dmm}

ここで紹介するものは、どれもサーバーは不要です。

| 名前 | 何をするもの |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | debrid または Easynews のアカウントにあるリリースを再生する Stremio アドオンです。Nuvio でも使えます |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | Kodi の中で、debrid または Easynews のアカウントを閲覧、検索、再生できます |
| [DMM Mobile](https://debridmediamanager.com/mobile) | DMM のアプリです。debrid アカウントにある映画やシリーズを、Android のスマホ、タブレット、テレビで再生できます。iPhone や iPad では AltStore または SideStore を使います |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | DMM にあるボタンで、VLC や Infuse などお使いのプレーヤーでファイルを開けます |

## rexにフィードする {#feeding-rex}

| 名前 | 機能 |
|---|---|
| [rex-stremio](../rex/stremio.md) | Stremio のアドオンを rex のライブラリに変換し、Plex アプリで再生できるようにします |
| [rex addons](../rex/addons.md) | rex に再生させるものを用意する小さなプログラムです。ホームビデオ、音楽、IPTV、または自分で書いたものが対象です |
| [rex-live-sports](../rex/live-tv.md) | スポーツのライブチャンネルとガイドを Plex アプリのライブ TV に追加する rex のアドオンです |
| [rex-direct](../rex/any-source.md#rex-direct) | rex 専用の安全なアドレスを発行します。これにより、自宅の外にいても Plex アプリから接続できます |
| [Android 版 rex](../rex/android.md) | Android スマホや TV ボックス上で rex とそのアドオンを動かします。パソコンは不要です |
| [zurg+rex for Android](../zurg/guides/android.md) | スマホ上で動く Plex サーバーです。zurg と rex を 1 台の Android 端末で一緒に動かし、debrid と Usenet のライブラリを使えます。スポンサー向けです |

## JellyfinとEmbyの中で {#inside-jellyfin-and-emby}

| 名前 | 役割 |
|---|---|
| [Debrid plugins](https://debridmediamanager.com/jellyfin) (RD zurg, AD zurg, TB zurg, PM zurg, OC zurg, DL zurg) | debrid のプロバイダーごとに 1 つずつのプラグインです。対象は Real-Debrid、AllDebrid、TorBox、Premiumize、Offcloud、Debrid-Link です。zurg アプリもマウントも使わずに、debrid のライブラリを Jellyfin や [Emby](https://debridmediamanager.com/emby) に表示できます。スポンサー向けです。 |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | 自分の Usenet アカウント経由で NZB をストリーミングする Jellyfin プラグインです。スポンサー向けです。 |

## 自動でタイトルを追加する {#adding-titles-for-you}

| 名前 | 何をするか |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | zurg の取得機能です。Plex のウォッチリスト、Wanted リスト、Seerr からタイトルを受け取り、DMM の Torznab と Newznab で探して、届くまで追跡します。スポンサー向け |
| [Wanted](../zurg/guides/dmm-wanted.md) | DMM で **Want** を押すと、zurg がそれを取得します。新しいエピソードも含みます。スポンサー向け |
| [Seerr を DMM 経由で使う](../dmm/seerr.md) | Seerr でのファミリーのリクエストが Wanted リストに届きます。スポンサー向け |
| [Torznab](https://debridmediamanager.com/torznab) と [Newznab](https://debridmediamanager.com/newznab) | DMM を Sonarr、Radarr、Prowlarr のインデクサーとして使えます。スポンサー向け |
| ダウンロードクライアントとしての zurg | zurg は Sonarr と Radarr に対して、[トレント](../zurg/guides/sonarr-radarr-torrents.md) では qBittorrent として、[Usenet](../zurg/guides/sonarr-radarr.md) では SABnzbd として応答します。そのため、どちらも別途動かす必要はありません。スポンサー向け |
| [zurg の Stremio アドオン](../zurg/guides/stremio.md) | Stremio で再生を押すと Usenet を検索し、zurg 経由でストリーミングします。スポンサー向け |
| [`__magic__`](../zurg/guides/magic.md) | 自分で組んだ zurg フォルダー、または Sonarr と Radarr に組んでもらうフォルダーです。スポンサー向け |

## DMMのその他の機能 {#the-rest-of-dmm}

| 名前 | 内容 |
|---|---|
| [Usenetタブ](usenet-for-beginners.md#where-dmm-fits) | Usenetアカウントがなくても、Usenetのリリースを Real-Debrid のライブラリに送れます。スポンサーが優先され、1日の上限も多くなります。 |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | TorBox にあって Real-Debrid にないリリースに表示されるボタンです。押すと、そのリリースを TorBox から Real-Debrid に送ります。両方にサインインすると表示されます。 |
| [リクエストボード](https://debridmediamanager.com/requests) | Real-Debrid にないリリースをリクエストできます。別の DMM ユーザーがそれをあなたのライブラリに移してくれます。リクエストを10件満たすと、DMM スポンサー特典が7日間もらえます。 |
| [ハッシュリスト](https://debridmediamanager.com/hashlists) | リリースのリストを共有して、他の人が自分のアカウントに追加できるようにします。 |
| ブラウザー拡張機能 | 映画やテレビのサイトや、magnetリンクの横に DMM のボタンを追加します。[Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm)、[Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/)、[Safari](../dmm/safari.md) に対応しています。 |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | スポンサー用のサイトです。ここでスポンサーになり、Patreon または GitHub Sponsors の支援を連携すると、DMM API キーが手に入ります。[スポンサーになると得られるもの](sponsorship.md) |

## ガイドに出てくる用語 {#words-youll-see-in-the-guides}

| 用語 | 意味 |
|---|---|
| Release | 映画、エピソード、シーズンのひとつのコピーで、誰かが公開したもの。1つのタイトルには通常、画質の違うものが多数あります |
| Debrid provider | トレントを代わりにダウンロードして、ストリーミングできるようにする有料サービス。Real-Debrid、AllDebrid、TorBox、Premiumize、Offcloud、Debrid-Link など |
| Cached | プロバイダーにすでにそのリリースがあるため、すぐに再生できます |
| Usenet | リリースを入手できるもうひとつの場所。自分の Usenet アカウントを使うか、TorBox Pro や Easynews に任せるか、DMM に結果を Real-Debrid へ送らせます |
| Easynews | 独自の検索機能を持つ有料の Usenet サービス。ファイルを Web 経由で直接再生します |
| NZB | Usenet リリースの場所を示す小さなファイル。トレントにおける torrent ファイルのような役割です |
| News server | Usenet の投稿が保存されている場所。Usenet プロバイダーがそこへのログイン情報を販売し、zurg はそこからリリースを読み取ります |
| Indexer | リリースを検索するサイト。Sonarr と Radarr はこれを使って目的のものを探します |
| Sonarr, Radarr and Prowlarr | 代わりにタイトルを取得するアプリ。Sonarr はドラマ、Radarr は映画向けです。Prowlarr は各種 indexer を一か所にまとめて管理します |
| Seerr | 家族や友人がリクエストを出すためのサイト。Overseerr や Jellyseerr も同じ仕組みです |
| Stremio, Nuvio and Kodi | メディアプレーヤーアプリ。アドオンが再生するものを提供します。Nuvio は Stremio のアドオンに対応しています |
| DMM API key | gatekeeper が発行するスポンサー向けのキー。ガイドで求められたところに貼り付けて、パスワードと同じように秘密にしておいてください |
| Nightly | zurg または rex の最新ビルドで、毎晩作成されます。zurg のナイトリーはスポンサー向けです |
| WebDAV | ファイルを Web 経由で共有する方法。Infuse、Kodi や多くの TV プレーヤーで開けます |
| Mount | zurg のフォルダーをローカルドライブのように見せ、Plex、Jellyfin、Emby がスキャンできるようにします |
| rclone | zurg がマウントを作成するために使うツール。zurg のセットアップが代わりに用意してくれます |
| `.strm` | 動画の代わりにリンクを入れた小さなファイル。Kodi などのプレーヤー向けです |
| Source | rex に何があるかを伝え、ファイルを配信するもの。zurg、rex-stremio、アドオンなどです |
| Claim | rex を Plex アカウントに紐付けることで、タイトルやポスターを表示でき、Plex アプリから見つけられるようにします |
| Plex Media Server vs Plex apps | サーバーはライブラリを保持し、テレビやスマホのアプリがそれを再生します。rex が置き換えるのはサーバーであり、アプリではありません |

## 各部分のつながり {#how-the-pieces-connect}

1. **見つける:** DMMはトレントとUsenetを検索します。リリースを自分で追加するか、Wanted、Seerr、Sonarr、Radarrが代わりに追加してくれます。
2. **保存:** リリースはdebridアカウントまたはUsenetプロバイダー上に置かれます。マシンには何もダウンロードされません。
3. **サーバーなしで再生:** DMM Cast、Kodiアドオン、DMM Mobile、DMM Watchが、そこから直接再生します。
4. **またはライブラリを作る:** zurgはアカウント内のすべてを1つのライブラリにまとめます。Plex、Jellyfin、Emby はそれをフォルダとして読み込み、rexはすべてのPlexアプリにそれを表示します。
