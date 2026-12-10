# セットアップ {#setup}

バイナリインストーラーは、Linux、macOS、Windows で最短の方法です。コンテナの方が合う場合は、Linux ホストで Docker も使えます。macOS と Windows の Docker Desktop は、コンテナを VM 内で動かすため、マウントが Finder や Explorer に表示されず、rex が zurg に接続できません。そのため、この場合はバイナリを使ってください。

## ワンライン簡易インストーラー {#one-line-convenience-installers}

スポンサーの nightly を、インストーラーがダウンロードします。まず [gatekeeper](https://gatekeeper.debridmediamanager.com/) でスポンサーになってください。これで、あなたの GitHub アカウントにアクセス権が付与されます。

新規にスポンサー版をインストールする場合は、お使いのホストに合ったコマンドを選んでください。

+++ Linux and macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker on Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
PowerShell で:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

ブートストラップは、プラットフォームの前提条件を確認し、スポンサー権限のために GitHub にサインインし、対応するビルドをダウンロードして、プロバイダー選択画面を起動します。既存のバイナリと設定は残されます。以下の各ガイドには、手動での完全な手順も載っています。

- [Linux](linux.md)
- [Docker](docker.md)(Linux ホスト)
- [Unraid](unraid.md)(公開の Real-Debrid テンプレート)
- [macOS](macos.md)
- [Windows](windows.md)

zurg のインストールが済んだら、[プロバイダー](../providers/index.md) で、どのアカウントを指すかを設定できます。サービスごとにページがあり、認証情報、`config.yml` の項目、そのサービス固有の違いが書かれています。これらのページは Docker 向けに書かれています。バイナリでインストールした場合も、プロバイダーの `config.yml` の項目と Dashboard の手順は同じです。`docker compose restart zurg` の代わりに `./zurg service restart`(Windows では `.\zurg.exe service restart`)を使います。`docker compose run --rm zurg setup` の行は、`./zurg setup`(Windows では `.\zurg.exe setup`)になります。フラグはコンテナ用の `--no-service --skip-downloads --mount-path /zurg_mnt/zurg` を除き同じです。`--…-file` フラグは、`/config` 配下のファイルではなく、お使いのマシン上のファイルを指定します。
