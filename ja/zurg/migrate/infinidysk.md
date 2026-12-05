# InfiniDysk から zurg への移行 {#migrating-from-infinidysk-to-zurg}

[共有ページ](index.md)を先に読んでください。トラッシュガードと、ライブラリが `__magic__` に入る理由が説明されています。

同じ 5 つのリリースを使って zurg と比較しました。

| | |
|---|---|
| zurg で増えるもの | サンプル動画、`.nfo` |
| zurg で失われるもの | 難読化されたリリース内にあるハッシュ名の par2 ボリューム 5 個 |
| リネーム | **マルチファイル以外のすべてのリリース** |

!!!warning 移行で一番大きいのはリネームです
InfiniDysk は、リリースが単一のペイロードに解決されると、そのメディアファイルを NZB のファイル名にリネームします。2026-09-01 の参照用コーパスでは、5 つのうち 4 つが `ToyStory5.mkv`、`Obfuscated.mkv`、`FatherBrown.mp4`、`MandaloriaREMUX.mkv` になりました。残ったのは 10 話のシーズンパックだけで、こちらはエピソード名がそのまま残りました。
リネームはどの階層にも適用されます。`FatherBrown.mp4` は、保持されている `Father.Brown.2013.S02E05.HDTV.x264-TLA/` ディレクトリの *内側* にあります。

zurg は投稿者のファイル名をそのまま残します。そのため、リリース名が元に戻り、単一ペイロードのリリースはすべてパスが変わります。このリリース名は、Plex や \*arrs が画質、グループ、エピソードを解析するときに使う文字列です。
!!!

もう 1 つの違いは小さいですが、初めて見ると混乱しやすい点です。InfiniDysk はアーカイブの `Sample/` ディレクトリを作成しますが、中身は**空**のままです。zurg はその中にサンプル動画を入れます。

移行する理由は内容ではありません。ビルド `cd9b1205` では、シーズンパックを含む参照用コーパスの 5 つのリリースすべてがインポートされました。InfiniDysk がファイルを落とすことを心配する必要はありません。変わるのは主にネーミングです。

!!!warning WebDAV のルートを走査しないでください
`.ids` オブジェクトストアは、中身に関係なく 5 階層すべてで 16 個の 16 進数の子ディレクトリを実体化します。つまり 16^5、約 1,048,576 個のディレクトリがあります。`find`、`du`、`rclone`、その他のスキャナは、必ず `/content`、`/nzbs`、`/completed-symlinks` を明示的に指定してください。`/` を指定してはいけません。
!!!

## 移行後のライブラリの見た目 {#what-your-library-looks-like-afterwards}

**`__magic__`にライブラリのルートが移るため、すべて再追加になります。** なぜこれより安い方法がないのかは[共通ページ](index.md)を見てください。

これは、コストが最も小さく、得るものが最も大きい移行です。ほぼすべてのファイル名が良くなります。`ToyStory5.mkv`は`Toy.Story.5.2026.1080p.AMZN.WEB-DL.DDP5.1.H.264-KyoGo.mkv`になり、`__magic__`から再インポートする\*arrは、ファイル名から画質、ソース、グループ、エディションをようやく読み取れるようになります。シーズンパックだけは元のままですが、それらはもともと正しく読めています。

名前が変わるリリースを一覧にしてください。その多くになるはずです。

```bash
ID=/mnt/remote/nzbdav                      # your InfiniDysk mount
find "$ID/content" -mindepth 3 -maxdepth 4 -type f | while IFS= read -r f; do
  rel=$(basename "$(dirname "$f")")
  b=$(basename "$f")
  [ "${b%.*}" = "$rel" ] && echo "RENAMED BY INFINIDYSK: $f"
done
```

`-maxdepth 4`が大事なのは、アーカイブディレクトリの1階層内側でリネームが起きることがあるからです。

!!!info この内容が見えるかどうかは、お使いの環境によります
Plexがマウントを直接読んでいる場合、上記の名前がそのままライブラリで変わります。これは、Windowsのすべての環境と、\*arrのsymlinkファームを使わないLinuxまたはmacOSの環境が対象です。

SonarrとRadarrがリネームを有効にしてsymlinkライブラリを整理している場合、**ファイル名はすでに彼らのもの**になっているので、上記の名前はPlexには表示されません。その場合、名前から分かるのは、\*arrがどれだけ良いパースを元に作業していたかです。これは再インポートのときに重要になります。詳しくは[共通ページ](index.md)を見てください。
!!!

## 新しいコンテンツはどう表示されるか {#what-new-content-shows-up}

- **サンプルクリップ。** 既にある `Sample/` ディレクトリが空ではなくなります。これは設定しておく価値が最もある項目です。9 MB のサンプルがエピソードの2つ目のバージョンとして表示されてほしくない場合は、[`only_show_the_biggest_file: true`](../reference/config.md) を設定してください。
- RAR リリース内の `.nfo`。Plex のデフォルトエージェントでは効果がありません。
- アーカイブのチェーンが途切れているディレクトリ内の空フォルダ。InfiniDysk はこれらに対して何も作成しません。
- **par2 と sfv が見えなくなります。** 難読化されたリリース内のハッシュ名のボリュームも含まれます。これらにはメディアの拡張子がないため、Plex は項目として登録しません。Plex 以外のツールでこれらを走査していた場合は、それに気づくでしょう。

## NZBを取り出す {#get-your-nzbs-out}

zurgには `.nzb` ファイルのディレクトリを渡します。リリースごとに1つで、リリースフォルダの名前を付けてください。InfiniDysk の WebDAV にある `/nzbs/<category>/` はキューを反映しており、読み取り可能です。

```bash
mkdir -p ~/recovered-nzbs
rclone copy infinidysk:nzbs ~/recovered-nzbs/ --include '*.nzb'   # scoped to /nzbs, never the root
find ~/recovered-nzbs -name '*.nzb' | wc -l
```

完了したジョブが終了後も `/nzbs` に表示され続けるかどうかは、**未確認**です。このフォルダはキューを反映しているので、履歴はキューより深く残っているかもしれません。InfiniDysk が再マウント用に保持している NZB メタデータで不足しているものは、`{CONFIG_PATH}/blobs/` にあります。blob の形式も未確認なので、信用する前に確認してください。

```bash
for f in "$CONFIG_PATH"/blobs/*; do head -c 32 "$f" | grep -q '<?xml' && echo "NZB: $f"; done
```

お使いの環境で blob がプレーンな XML でなければ、インデクサーのダウンロード履歴を代わりに使ってください。

そのうえで、実際に持っているリリースフォルダごとに `<release>.nzb` というファイルを作成してください。

```bash
find "$ID/content" -mindepth 2 -maxdepth 2 -type d -printf '%P\n' \
  | awk -F/ '{print $1 "\t" $2}' > releases.tsv
```

`/nzbs/<category>/` から取得した NZB は、通常すでに正しい名前になっています。フォルダ名はそこから取られたものだからです。リストと照らし合わせて確認しておきたい zurg の命名ルールが2つあります。

- zurg はフォルダ名末尾の `.mkv` や `.mp4` を取り除きます。そうした形で終わるリリースフォルダがあれば、`retain_folder_name_extension: true` を設定してください。
- 同じ名前を持つ別々のリリースが2つあると、そのうちの1つに ` {shorthash}` のサフィックスが付きます。`cut -f2 releases.tsv | sort | uniq -d` で見つけられます。InfiniDysk では別の形で同じ問題が起きていました。そこで NZB を再インポートすると `<Release> (2)` が作られました。

## zurgを並行して構築する {#build-zurg-alongside}

InfiniDysk は、ずっとサービスを提供し続けます。

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.com   # copy from InfiniDysk's provider settings
      port: 563
      tls: true
      username: USER
      password: PASS
      connections: 30          # your plan's real allowance
enable_repair: true
rclone_enabled: true
rclone_binary: bin/rclone
mount_path: "/mnt/zurg"
```

```bash
mkdir -p nzbs && cp ~/recovered-nzbs/*.nzb nzbs/
./zurg
ls /mnt/zurg/__all__/ | wc -l          # should approach your release count
```

`__all__` には、ディレクトリのフィルターに関係なく、すべてのリリースが入っています。

## 切り替える {#cut-over}

今お使いの環境に関係なく、方法は一つだけです。ここではバイトは一切動きません。

**1. `__magic__`を有効にして**再起動してください。ルートは起動時に登録されるため、ダッシュボードのトグルだけでは、再起動するまで名前空間が応答しません。

```yaml
magic:
  enabled: true
```

**2. ルートフォルダを作ります。** `__magic__`の直下、zurgがそこに置いている`__all__`の隣に作ってください。`__magic__/__all__`の中でも、`__magic__`そのものでも、マウントのルートでもだめです。両方の\*arrは、それらの場所に対してヘルスチェックの警告を出します。兄弟として並べたフォルダは、どちらも警告を出しません。

```bash
mkdir -p /mnt/zurg/__magic__/tv /mnt/zurg/__magic__/movies
ls /mnt/zurg/__magic__/__all__/   # your releases are already listed here
```

`__magic__/__all__`はライブラリをそのまま映しているので、整理する前にすべてのリリースが揃っています。

**3. 整理します。** `__magic__`の中での`mv`は行を一つ書くだけで、バイトは動きません。

```bash
mv "/mnt/zurg/__magic__/__all__/Some.Release.S01E01.1080p/ep1.mkv" \
   "/mnt/zurg/__magic__/tv/The Show/Season 01/S01E01.mkv"
```

**Sonarr と Radarr が古いライブラリを整理していた場合は、スクリプト一本で移行できます。** 古いライブラリがリンクしている各ファイルを、`__magic__`の下に作った新しいルートフォルダへリネームします。それぞれ、\*arrが期待しているパスに置かれます。コピーは一切発生しません。そのあと、\*arrに何も移動させないまま、\*arrのルートフォルダを切り替えます。手順とスクリプトは[共通ページ](index.md#coming-off-a-symlink-library)にあります。ファイルを\*arr自身に動かさせるのは絶対にやめてください。マウントの境界をまたぐのでコピーになり、ライブラリ全体をダウンロードしてしまいます。

スクリプトには、InfiniDysk のリンク用に`zurg_path`関数が必要です。これを`zurg_path.sh`という名前でスクリプトの隣に保存し、`OLDMOUNT`にInfiniDyskのマウント先を設定してください。

```bash
OLDMOUNT=/mnt/remote/infinidysk # InfiniDysk's mount, where the old links point
# The map from each .ids name to its release and file. Built once while InfiniDysk runs.
[ -s uuid-map.tsv ] || find "$OLDMOUNT/completed-symlinks" -type l | while IFS= read -r l; do
  rel=${l#"$OLDMOUNT"/completed-symlinks/}      # <category>/<release>/<file>
  printf '%s\t%s\n' "$(basename "$(readlink "$l")")" "${rel#*/}"
done | sort -u > uuid-map.tsv
zurg_path() {
  local rel release name videos
  rel=$(awk -F'\t' -v u="$(basename "$1")" '$1==u{print $2; exit}' uuid-map.tsv)
  [ -n "$rel" ] || return
  [ -f "$ZURG/__all__/$rel" ] && { echo "$ZURG/__all__/$rel"; return; }
  # InfiniDysk named a lone video after the release. Take the release's one video.
  release=${rel%%/*} name=${rel##*/}
  case "$name" in "$release".*) ;; *) return ;; esac
  videos=$(find "$ZURG/__all__/$release" -type f \( -iname '*.mkv' -o -iname '*.mp4' -o -iname '*.avi' \) ! -ipath '*sample*')
  [ "$(printf '%s\n' "$videos" | grep -c .)" -eq 1 ] && echo "$videos"
}
```

InfiniDyskのリンクは`.ids`ストアを指していますが、zurgにはそのようなものはありません。そこで関数は、InfiniDyskの`completed-symlinks`ツリーを一度読み込み、各`.ids`名がどのリリースのどのファイルに当たるかを調べます。InfiniDyskが単独の動画にリリース名を付けていた場合は、関数がそのリリースでzurgが配信している唯一の動画を選びます。動画が複数あるリリースについては、推測は一切しません。その場合は`NOT IN ZURG`と表示されます。スクリプトが終わるまでInfiniDyskは動かしたままにしてください。

**4. Plexには、作ったルートフォルダだけを指定します** — `__magic__/tv`と`__magic__/movies`です。それ以外は指定しないでください。`__magic__`のルートはだめです。`__magic__/__all__`にライブラリ全体が入っているためです。`__magic__`と、フィルタ用ディレクトリの両方を指すのもだめです。すべてのエピソードが二重に見つかってしまいます。`autoEmptyTrash`が`0`になっているか確認してください。新しい場所を追加してスキャンします。そのあと古い場所を削除します。古い場所とは、\*arrのライブラリパス、またはPlexがInfiniDyskのマウントを直接読んでいた場合はそのマウントです。

**5. 数点を抜き取り確認したら、ゴミ箱を空にします。** 視聴状態はGUIDマッチで戻ります。コレクションとアートワークの選択は戻りません。

それまではInfiniDyskを動かしたままにしてください。費用はかかりませんし、元に戻すための保険になります。終わったら停止してください。

```bash
sudo systemctl stop infinidysk infinidysk-rclone-mount
```

## 移行後 {#afterwards}

`{CONFIG_PATH}/blobs/` と回収したNZBセットは、代表的なサンプルをストリーミングできるまで残しておいてください。

次に取得について考えましょう。zurgには、オプトインの[SABnzbd互換エンドポイント](../guides/sonarr-radarr.md)があり、SonarrとRadarrはそこからグラブできます。これはInfiniDyskに代わって、両者のダウンロードクライアントになります。グラブは`__magic__/__all__`に入り、インポート時にリネームで移動されます。何もコピーされません。zurgは、完了を報告する前に各グラブをチェックします。ニュースサーバーに各ファイルの先頭と末尾について問い合わせ、各ファイルの最初の記事もダウンロードします。ファイル数が少ないリリースでも、最大64本に加えてさらにいくつかを取得します。ニュースサーバーによっては、内容が削除された後も記事が存在すると応答し続けることがあり、それはダウンロードしてみて初めて分かります。zurgは、できる場合はPAR2ファイルを使って記事が欠けたリリースを再構築します。再構築できないものは**Failed**と報告されます。すると\*arrはそれをブロックリストに入れ、別のものをグラブします。このチェックはサンプルであり、投稿全体ではありません。サンプルが届かなかった範囲が欠けている投稿は、それでもCompletedと報告され、ギャップに到達した読み込みで失敗します。\*arrのルートフォルダは`__magic__`の内側に置いてください。外に置くと、インポートのたびに完全なコピーが作られます。Dockerでは、\*arrにzurgのマウント全体を含む1つのボリュームを与えてください。ダウンロードフォルダとルートフォルダを2つのボリュームに分けると、やはりインポートのたびにコピーされます。詳しくは[単一のボリューム](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)を参照してください。
