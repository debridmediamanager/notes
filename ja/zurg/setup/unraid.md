# Unraid で Real-Debrid をマウントする {#mount-real-debrid-on-unraid}

zurgテンプレートは、公開されているReal-Debrid版のビルドを動かします。ライブラリをWebDAVで配信します。ホストのrcloneマウントにより、PlexやJellyfinがスキャンできるフォルダが用意されます。Unraidホストで、Dockerを有効にし、rcloneをインストールしておく必要があります。また、[Real-DebridのAPIトークン](https://real-debrid.com/apitoken)も必要です。

ホストのターミナルで`rclone version`が実行できない場合は、**Apps**タブから[Waseh製のRcloneプラグイン](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2)をインストールしてください。

## テンプレートをインストールする {#install-the-template}

ファーストインストールの場合は、Unraid のターミナルを開き、テンプレートをブートデバイスに保存してください。ファイルチェックにより、以前のインストールの設定は保持されます。

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

**Docker → Add Container → Select a template** を開きます。**User templates** で **zurg** を選びます。**Real-Debrid API Token** にトークンを入力し、**Appdata** は永続ストレージのままにして、**Apply** をクリックします。これらのコマンドはテンプレートのデフォルトの WebDAV 設定を使用します。この設定ではユーザー名もパスワードもなしにアクセスできます。デフォルトのホストポートは 9999 です。信頼できる LAN 内に留めてください。別のポートを選んだ場合は、以下のコマンドでそのポートを使用してください。

Unraid のターミナルから、マウントを行う前に zurg がファイルを提供できるか確認してください。

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## ホストにマウントする {#mount-on-the-host}

Unraid のターミナルで、root として次を実行してください。マウントポイントは空である必要があります。FUSE の `--allow-other` によって、メディアコンテナのユーザーがマウントを読み取れるようになります。root であれば、このフラグをそのまま使えます。root 以外で動く rclone サービスの場合は、マウントポイントの所有権を渡し、`/etc/fuse.conf` に `user_allow_other` の行を追加する必要があります。

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

最初のリスト表示で、文字デバイス(先頭が `c`)が表示されるはずです。最後のコマンドで **private** と表示される場合は、コンテナにパスを追加する前に、専用の親ディレクトリだけを共有マウントにしてください。

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

読み取り専用でマウントを開始します。VFS ファイルキャッシュをオフにしておけば、rclone はプールにコピーを残さずメディアをストリーミングします。

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

`cat /mnt/addons/zurg-media/zurg/version.txt` の結果が HTTP チェックと同じテキストになれば、マウントから zurg を読み取れる状態です。メディアライブラリを追加する前に `/mnt/addons/zurg-media/zurg/__all__` を一覧表示し、アカウントに含まれていることが確実なリリースが現れるまで待ってください。version ファイルは、zurg がまだタイトルを読み込み中でも表示されることがあります。再起動時は、アレイと zurg を先に起動してください。ホスト側の手順をもう一度実行し、メディアコンテナを起動する前にマウントされたファイルを確認します。手動でマウントする場合は、メディアコンテナの自動起動をオフにしてください。親ディレクトリを共有にする前にコンテナが起動していた場合は、ファイルを確認したあとで一度停止してから起動し直してください。

## Plex または Jellyfin にフォルダを渡す {#give-plex-or-jellyfin-the-folder}

Dockerタブで**media server**コンテナを編集します。**Path**を追加し、ホストのパスを`/mnt/addons/zurg-media`、コンテナのパスを`/media/zurg-library`、アクセスモードを**Read Only - Slave**にします。編集を適用してください。親ディレクトリをバインドしておくと、コンテナの起動後に戻ってくるrcloneマウントもコンテナから見えるようになります。

PlexまたはJellyfinでは、映画には`/media/zurg-library/zurg/movies`を、テレビ番組には`/media/zurg-library/zurg/shows`を選択します。コンテナ内からマッピングを確認するには、`plex`の部分をDockerでの名前に置き換えてください。

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## 小さなプールでキャッシュのサイズを決める {#size-the-cache-on-a-small-pool}

`--vfs-cache-mode off` のままで、クライアントでストリーミングとシークが問題なく動いているなら、そのままで構いません。ディスクベースの読み取りキャッシュが必要な場合は、再生を止めて `umount /mnt/addons/zurg-media/zurg` でアンマウントし、`--vfs-cache-mode off` の代わりに次のオプションを入れて、マウントコマンドを実行し直してください:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

`cache` の部分は、お使いのプールの実際の名前に置き換えてください。予算は、appdata とアクティブなストリームの分が残る量にしてください。2 GiB という例は、クリーンアップの目標値です。開いているファイルがあると、再生が終わるまでキャッシュがそれを超えることがあります。[rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
