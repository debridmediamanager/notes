# Pengaturan {#setup}

Installer biner adalah jalur tercepat di Linux, macOS, dan Windows. Docker tetap tersedia di host Linux kalau container lebih cocok untuk kamu. Docker Desktop di macOS dan Windows menjalankan container di dalam VM, jadi mount tidak bisa muncul di Finder atau Explorer dan rex tidak bisa mengakses zurg. Di sana, pakai biner saja.

## Installer satu baris untuk kemudahan {#one-line-convenience-installers}

Installer mengunduh sponsor nightly. Jadi sponsor dulu di [gatekeeper](https://gatekeeper.debridmediamanager.com/). Ini memberi akses akun GitHub kamu.

Untuk instalasi sponsor baru, pilih perintah sesuai host:

+++ Linux dan macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker di Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
Di PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

Bootstrap memeriksa prasyarat platform, masuk ke GitHub untuk akses sponsor, mengunduh build yang sesuai, dan menjalankan pemilih provider. Binary dan config yang sudah ada tetap dipertahankan. Setiap panduan di bawah juga memuat rute manual lengkap.

- [Linux](linux.md)
- [Docker](docker.md) (host Linux)
- [Unraid](unraid.md) (template Real-Debrid publik)
- [macOS](macos.md)
- [Windows](windows.md)

Setelah zurg terpasang, [Penyedia](../providers/index.md) menjelaskan cara mengarahkannya ke sebuah akun. Ada satu halaman per layanan yang berisi kredensial, entri `config.yml`, dan perbedaan cara kerja layanan tersebut. Halaman-halaman itu ditulis untuk Docker. Pada instalasi binary, entri `config.yml` provider dan langkah di Dashboard sama, `./zurg service restart` (`.\zurg.exe service restart` di Windows) menggantikan `docker compose restart zurg`, dan baris `docker compose run --rm zurg setup` menjadi `./zurg setup` (`.\zurg.exe setup` di Windows) dengan flag yang sama, kecuali `--no-service --skip-downloads --mount-path /zurg_mnt/zurg` milik container. Flag `--…-file` kemudian menunjuk ke file di mesin kamu, bukan file di bawah `/config`.
