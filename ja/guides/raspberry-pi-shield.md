# Raspberry Pi と NVIDIA Shield で使う Real-Debrid {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

もしお使いのPiですでにPlex Media Serverが動いているなら、zurgもそのPiで動かしてください。Plexはマウントされたフォルダをスキャンします。Shieldは再生用のPlexプレーヤーとして使います。視聴中はPiを起動したままにしておいてください。

**ShieldでPlex Media Serverを動かしている**場合は、ここで一度立ち止まってください。Piの `/mnt/zurg/movies` のようなパスはPiのものです。Shieldのフォルダ選択画面に自動では表示されません。[PlexのShieldガイド](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/)では、サーバーの役割について説明されています。以下の手順は、Piをホスト、Shieldをプレーヤーとして使う前提のものです。

## トークンを入力する前に Pi を確認 {#check-the-pi-before-entering-a-token}

新しいディレクトリを、[64 ビット版 Raspberry Pi OS](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/) を実行しているマシン上で用意してください。以下のコマンドでは `curl` と `unzip` が使える前提です。まずシステムを確認します。

```bash
uname -m
getconf LONG_BIT
```

`aarch64` と `64` と表示されていれば、このダウンロードを続けてください。32 ビットのシステムでは別のビルドが必要です。[すべての公開ビルド](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

この正確なアーカイブの SHA-256 は `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e` です。違う場合は中断してください。

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

バージョンは `v1.0.2` になるはずです。初回起動時、zurg は `config.yml` を作成し、rclone をダウンロードして、`Update ./config.yml with your Real-Debrid token, then rerun zurg.` で停止します。これはセットアッププロンプトです。

## サーバーのセットアップを完了する {#finish-the-server-setup}

1. [Real-Debrid をドライブとしてマウントする](../zurg/guides/mount-real-debrid.md) を開き、Linux を選びます。FUSE の手順 1 を実行してください。ARM64 版はすでに用意できているので、手順 2 のダウンロードは飛ばして手順 3 から進めます。Real-Debrid のトークンは Pi 上に保存したままにしてください。
2. ライブラリを追加する前に、Plex を実行するユーザーが `/mnt/zurg/movies` の下の映画を開けるか確認します。フォルダーが空なら、先にマウントを確認してください。
3. [movies と shows のフォルダーを Plex に追加する](real-debrid-plex.md#3-add-the-folders-in-plex)。Shield では、Plex プレーヤーでそのサーバーを選択します。いつも使っている音声と字幕のトラックで、映画を 1 本再生してみてください。

**テストの範囲、2026 年 12 月 12 日。** リリースのチェックサムを検証し、ARM64 バイナリを Linux ARM エミュレーション上で初回起動まで実行しました。サンプル設定が書き出され、ARM64 版の rclone バイナリがダウンロードされることを確認しています。Plex のフォルダーテストは別の Linux マシンで行いました。実機の Pi、Shield、4K 再生はテストしていません。この確認は、インストールからトークンの入力を求めるところまでを対象としています。
