# nzbdavからzurgへの移行 {#migrating-from-nzbdav-to-zurg}

[共有ページ](index.md)を先に読んでください。trash guard の仕組みと、ライブラリが `__magic__` に入る理由が説明されています。

nzbdav-dev の最新リリースは2026年4月のv0.6.4で、upstreamのリポジトリはもうメンテナンスされていません。
そのリリースは問題なく動きます。この移行は、メンテナンスされていないソフトウェアから離れるためのものです。急いで切り替える必要はありません。

**これは5つの移行の中で最も簡単です。** 同じ5つのリリースでzurgと比べると、nzbdavのツリーの違いは次の2点だけです。

| | |
|---|---|
| zurg gains | リリースに含まれる `.nfo` ファイル |
| zurg loses | 難読化されたリリース内にあるハッシュ名のpar2ボリューム 5 個 |

**名前は変わりません。** nzbdavが配信するすべてのファイル名は、同じ名前・同じディレクトリ構成でzurgも配信します。RARアーカイブの中でも同じです。2つのサーバーは、コーパス内の非par2ファイル20個すべてで一致していました。

!!!warning WebDAV のルートを絶対にたどらないでください
nzbdav の `.ids` オブジェクトストアは、中身に関係なく5階層すべてで16個の16進数の子ディレクトリを実体化します。つまり 16^5、およそ 1,048,576 個のディレクトリになります。`find`、`du`、`rclone`、そのほかのスキャナーは、必ず `/content`、`/nzbs`、`/completed-symlinks` を明示的に指定してください。`/` は絶対に指定しないでください。
!!!

## 移行後のライブラリの見た目 {#what-your-library-looks-like-afterwards}

**すべて再度追加する必要があります**。ライブラリのルートが `__magic__` に移るためです。
近道も部分的な方法もありません。理由は[共有ページ](index.md)を参照してください。

良いニュースとして、nzbdav からの移行は**接頭辞以外に見た目が変わらない**唯一のケースです。zurg が提供するすべてのファイル名は、nzbdav が提供していたものと同じです。`__magic__` から再インポートする \*arr は、以前と同じものを解析します。手動で整理しているフォルダも、これまでと同じように見えます。

これはどの構成でも同じです。Windows やその他の環境で Plex がマウントを直接読む場合、ファイル名は同一です。Sonarr や Radarr がシンボリックリンクのライブラリを整理している場合も、ファイル名はもともとそれらが付けたものなので、解析されるソースは変わりません。つまり、この移行でライブラリの読み取り方が変わることはありません。変わるのは保存場所だけです。

## 新しいコンテンツはどう表示されるか {#what-new-content-shows-up}

・RAR リリース内の `.nfo`。
・`Sample/` 内の **サンプルクリップ**。nzbdav はディレクトリとクリップの両方を公開しますし、zurg も同様です。これは *新しい* 問題ではありません。4 つのサーバーの中で、nzbdav だけが以前からこれを公開していました。
・アーカイブチェーンが壊れているリリース用の空フォルダー。nzbdav はそれらについて何も作成していません。
・par2 と sfv が表示されなくなります。

このうち Plex のアイテムになるのはサンプルクリップだけで、それは nzbdav がすでに表示していたものです。以前から気になっていなかったのであれば、何も変わりません。

## NZBを取り出す {#get-your-nzbs-out}

zurgはアーカイブ`.nzb`ファイルのディレクトリから読み込むので、nzbdavでは`/nzbs/<category>/`にすべてのファイルがまだ残っています。**コピーしてください。移動はしないでください。** `/nzbs/`から削除するとジョブがキャンセルされます。

```bash
mkdir -p ~/migration/nzbs
for cat in uncategorized movies tv audio software; do
  rclone copy "nzbdav:/nzbs/$cat" ~/migration/nzbs/ --include '*.nzb'
done
ls ~/migration/nzbs | wc -l
```

どちらのサーバーも、リリースフォルダの名前をNZBの*ファイル名*から付けます。つまり、復元したstem(拡張子を除いた部分)はnzbdavが配信しているフォルダと一致するはずです。それを確認し、ずれているものがあれば名前を変更してください。

```bash
rclone lsf "nzbdav:/content/movies" --dirs-only | sed 's:/$::' | sort > ~/migration/folders-old.txt
ls ~/migration/nzbs | sed 's/\.nzb$//' | sort > ~/migration/stems.txt
diff ~/migration/folders-old.txt ~/migration/stems.txt
```

zurgの命名ルールのうち、このリストと照らし合わせて確認しておきたいものが2つあります。

- zurgはフォルダ名末尾の`.mkv`や`.mp4`を取り除きます。いずれかのstemがそれで終わる場合は、`retain_folder_name_extension: true`を設定してください。
- 同じstemを共有する別々のリリースには、どちらか一方に` {shorthash}`の接尾辞が付きます。今のうちに、`ls ~/migration/nzbs | sed 's/\.nzb$//' | sort | uniq -d`で見つけておいてください。

## zurgを並行して構築する {#build-zurg-alongside}

nzbdav は、その間ずっと配信を続けます。
nzbdav の provider ブロックを zurg の設定にコピーします。
zurg には専用のマウントポイントを用意します。
NZB を入れて、スキャンさせます。
watch ディレクトリは約15秒ごとに検出されます。

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.com   # copy from nzbdav's provider settings
      port: 563
      tls: true
      username: USER
      password: PASS
      connections: 30          # your plan's real allowance
rclone_enabled: true
rclone_binary: bin/rclone
mount_path: "/mnt/zurg"
```

```bash
mkdir -p nzbs && cp ~/migration/nzbs/*.nzb nzbs/
./zurg
ls /mnt/zurg/__all__/ | wc -l     # should approach your release count
```

## 切り替える {#cut-over}

今お使いの環境が何であれ、手順は1つだけです。ここではバイトを一切移動しません。

**1. `__magic__` を有効にして**、再起動してください。ルートは起動時に登録されるため、ダッシュボードのトグルだけでは、再起動するまで名前空間が応答しません。

```yaml
magic:
  enabled: true
```

**2. ルートフォルダを作成します。** `__magic__` 直下、zurg がそこに置いている `__all__` の隣に作ってください。`__magic__/__all__` や `__magic__` 自体、マウントのルートではいけません。どちらの \*arr もそれらに対してヘルスチェックの警告を出します。並列のフォルダなら、どちらも警告を出しません。

```bash
mkdir -p /mnt/zurg/__magic__/tv /mnt/zurg/__magic__/movies
ls /mnt/zurg/__magic__/__all__/   # your releases are already listed here
```

`__magic__/__all__` はライブラリをミラーしているので、整理を始める前にすべてのリリースが揃っています。

**3. 整理します。** `__magic__` 内での `mv` は、行を1つ書き換えるだけで、バイトは移動しません。

```bash
mv "/mnt/zurg/__magic__/__all__/Some.Release.S01E01.1080p/ep1.mkv" \
   "/mnt/zurg/__magic__/tv/The Show/Season 01/S01E01.mkv"
```

**Sonarr と Radarr で古いライブラリを整理していた場合は、1つのスクリプトで移し替えられます。** 古いライブラリがリンクしているファイルすべてを、`__magic__` 配下の新しいルートフォルダへ名前を変えて移動します。各ファイルは、\*arr がすでに想定しているパスに配置されます。コピーは発生しません。そのあと、\*arr 側でルートフォルダを切り替えますが、その際に \*arr にファイルを移動させないでください。手順とスクリプトは [共通ページ](index.md#coming-off-a-symlink-library) にあります。\*arr にファイルを直接移動させるのは避けてください。マウント境界をまたぐため、コピーになってライブラリを丸ごとダウンロードしてしまいます。

このスクリプトには、nzbdav のリンク用の `zurg_path` 関数が必要です。これを `zurg_path.sh` という名前で、スクリプトと同じ場所に保存し、`OLDMOUNT` を nzbdav のマウント先に設定してください。

```bash
OLDMOUNT=/mnt/nzbdav            # nzbdav's mount, where the old links point
# The map from each .ids name to its release and file. Built once while nzbdav runs.
[ -s uuid-map.tsv ] || find "$OLDMOUNT/completed-symlinks" -type l | while IFS= read -r l; do
  rel=${l#"$OLDMOUNT"/completed-symlinks/}      # <category>/<release>/<file>
  printf '%s\t%s\n' "$(basename "$(readlink "$l")")" "${rel#*/}"
done | sort -u > uuid-map.tsv
zurg_path() {
  local rel release name videos
  rel=$(awk -F'\t' -v u="$(basename "$1")" '$1==u{print $2; exit}' uuid-map.tsv)
  [ -n "$rel" ] || return
  [ -f "$ZURG/__all__/$rel" ] && { echo "$ZURG/__all__/$rel"; return; }
  # A file under another name. Take the release's one video.
  release=${rel%%/*} name=${rel##*/}
  case "$name" in "$release".*) ;; *) return ;; esac
  videos=$(find "$ZURG/__all__/$release" -type f \( -iname '*.mkv' -o -iname '*.mp4' -o -iname '*.avi' \) ! -ipath '*sample*')
  [ "$(printf '%s\n' "$videos" | grep -c .)" -eq 1 ] && echo "$videos"
}
```

nzbdav のリンクは `.ids` ストアを指していますが、zurg にはそのようなものがありません。そこで関数は、nzbdav の `completed-symlinks` ツリーを一度読み込み、各 `.ids` の名前がどのリリースとどのファイルに対応するかを調べます。スクリプトが終わるまで nzbdav を動かしたままにしてください。nzbdav は名前を変更しないので、見つかった名前はすべて zurg が配信しているものです。

**4. Plex が、作成したルートフォルダを読むように設定します。** 対象は `__magic__/tv` と `__magic__/movies` だけです。`__magic__` のルートは指定しないでください。そこには `__magic__/__all__` を含むライブラリ全体があり、さらに `__magic__` と フィルタ用ディレクトリの両方を指定すると、すべてのエピソードが二重に見つかってしまいます。`autoEmptyTrash` が `0` であることを確認してください。新しいロケーションを追加してスキャンし、そのあと古いロケーションを削除します。古いロケーションとは、\*arr のライブラリパス、または Plex が直接読んでいた場合は nzbdav のマウントです。

**5. いくつかの項目を抜き取りで確認したら、ゴミ箱を空にします。** 視聴状況は GUID の照合で引き継がれます。コレクションとアートワークの選択は引き継がれません。

それまでは nzbdav を動かしたままにしてください。費用はかからず、ロールバックのための手段になります。作業がすべて終わったら停止してください。

```bash
sudo systemctl stop nzbdav
```

## 移行後 {#afterwards}

nzbdavの設定ディレクトリは、代表的なサンプルからストリーミングできるまで残しておいてください。そこがNZBの唯一の別のコピーです。

次に取得について考えましょう。zurgにはオプトインの[SABnzbd互換エンドポイント](../guides/sonarr-radarr.md)があり、SonarrとRadarrがそこ経由でグラブできます。nzbdavの代わりに、これらのダウンロードクライアントとして置き換わります。グラブは`__magic__/__all__`に入り、インポートがリネームで移動させます。何もコピーされません。
zurgは完了と報告する前に各グラブをチェックします。ファイルごとに開始と終了についてニュースサーバーに問い合わせます。また各ファイルの最初の記事もダウンロードします。これは最大64件に加え、ファイル数の少ないリリースではさらに数件です。一部のニュースサーバーは、コンテンツが削除された後も記事が存在すると応答しますが、実際にダウンロードしないとそれはわかりません。zurgは可能な場合、PAR2ファイルから記事が欠けたリリースを再構築します。再構築できないものは**Failed**と報告されます。すると\*arrはそれをブロックリストに入れ、別のものをグラブします。
このチェックはサンプルであり、投稿全体ではありません。サンプルが届かなかった範囲が欠けている投稿は、依然としてCompletedと報告され、欠けた箇所に達した読み込みで失敗します。
\*arrのルートフォルダは`__magic__`の中に置いてください。それ以外の場所にあるルートフォルダでは、インポートのたびに完全なコピーが作られます。Dockerでは、\*arrにzurgのマウント全体を含む1つのボリュームを与えてください。ダウンロードフォルダとルートフォルダが2つのボリュームに分かれていても、インポートのたびにコピーされます。詳しくは[1つのボリューム](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders)を参照してください。
