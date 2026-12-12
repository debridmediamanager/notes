# Real-Debrid dengan Raspberry Pi dan NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Jika **Pi kamu sudah menjalankan Plex Media Server**, jalankan zurg di Pi tersebut. Plex memindai folder yang sudah di-mount. Shield menjalankan pemutar Plex. Biarkan Pi tetap menyala saat kamu menonton.

Jika **Shield menjalankan Plex Media Server**, berhenti sejenak di sini. Path seperti `/mnt/zurg/movies` di Pi kamu adalah milik Pi. Path itu tidak otomatis muncul di pemilih folder Shield. [Panduan Plex untuk Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) menjelaskan peran server. Langkah-langkah di bawah membahas Pi sebagai host dan Shield sebagai pemutar.

## Periksa Pi sebelum memasukkan token {#check-the-pi-before-entering-a-token}

Gunakan direktori baru di mesin yang menjalankan [Raspberry Pi OS 64-bit](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Perintah-perintah ini mengasumsikan Anda sudah punya `curl` dan `unzip`. Periksa sistem Anda dulu.

```bash
uname -m
getconf LONG_BIT
```

Lanjutkan unduhan ini jika Anda melihat `aarch64` dan `64`. Sistem 32-bit membutuhkan build yang berbeda. [Semua build publik](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

SHA-256 untuk arsip persis ini adalah `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Berhenti jika hasilnya berbeda.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

Versinya seharusnya `v1.0.2`. Saat pertama kali dijalankan, zurg membuat `config.yml`, mengunduh rclone, lalu berhenti di `Update ./config.yml with your Real-Debrid token, then rerun zurg.` Ini adalah pesan pengaturan.

## Selesaikan pengaturan server {#finish-the-server-setup}

1. Buka [Mount Real-Debrid sebagai drive](../zurg/guides/mount-real-debrid.md) dan pilih Linux. Jalankan langkah 1 untuk FUSE. Anda sudah punya build ARM64, jadi lewati unduhan di langkah 2 dan lanjut ke langkah 3. Simpan token Real-Debrid Anda di Pi.
2. Sebelum menambahkan library, pastikan pengguna yang menjalankan Plex bisa membuka film di `/mnt/zurg/movies`. Jika foldernya kosong, periksa mount terlebih dahulu.
3. [Tambahkan folder movies dan shows ke Plex](real-debrid-plex.md#3-add-the-folders-in-plex). Di Shield, pilih server tersebut di Plex player. Coba satu film dengan track audio dan subtitle yang biasa Anda pakai.

**Cakupan pengujian, 12 Desember 2026.** Kami memverifikasi checksum rilis dan menjalankan binary ARM64 di bawah emulasi Linux ARM sampai startup pertama. Binary itu menulis konfigurasi contoh dan mengunduh binary rclone ARM64. Pengujian folder Plex dilakukan di mesin Linux terpisah. Kami tidak menguji Pi fisik, Shield, atau pemutaran 4K. Pemeriksaan ini mencakup instalasi sampai prompt token.
