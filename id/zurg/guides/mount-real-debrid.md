# Bagaimana cara me-mount Real-Debrid sebagai drive? {#how-do-i-mount-real-debrid-as-a-drive}

Gunakan **zurg**. Zurg menampilkan semua isi akun Real-Debrid Anda sebagai folder. Di Windows, folder ini muncul sebagai drive `Z:`. Di dalamnya ada `movies` dan `shows`, yang sudah diurutkan. Plex, Jellyfin, pengelola file, atau pemutar apa pun bisa membuka file-file itu seperti disk biasa. Tidak ada yang diunduh lebih dulu. Setiap file di-stream dari Real-Debrid saat sedang dibaca. Build publik zurg **gratis untuk Real-Debrid**. Zurg otomatis mengunduh rclone, jadi Anda tidak perlu menyiapkan apa pun lagi.

Sponsor mendapatkan build harian (nightly) zurg sebagai gantinya. Build ini menambahkan TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud, dan Usenet ke folder yang sama. Build ini juga disertai installer yang menjalankan setiap langkah di bawah ini. Lihat [Pengaturan](../setup/index.md) dan [Apa yang didapat dari sponsorship](../../guides/sponsorship.md).

## Yang kamu butuhkan {#what-you-need}

- Akun premium Real-Debrid beserta API token-nya. [Token API Real-Debrid Anda](../../guides/real-debrid-api-token.md) menjelaskan di mana menemukannya.
- Komputer yang selalu menyala. Linux atau Windows 10 dan 11 bisa. Linux dengan Docker juga bisa.
- FUSE, yang memungkinkan program muncul sebagai drive. Di Linux berupa paket `fuse3`. Di Windows berupa [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Pasang FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Plex atau Jellyfin berjalan sebagai pengguna lain? Izinkan pengguna lain membaca drive sekali saja:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Unduh zurg dan jalankan sekali.** Pakai `linux-arm64` sebagai ganti `linux-amd64` di mesin ARM.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

Saat pertama dijalankan, zurg membuat `config.yml`, mengunduh rclone ke `bin/` lalu berhenti dengan pesan `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Tambahkan token Anda dan nyalakan mount.** Buka `config.yml` dengan `nano config.yml`. Ganti `YOUR_RD_API_TOKEN_HERE` dengan token Anda. Lalu tambahkan dua baris ini di akhir, masing-masing di baris sendiri:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Buat folder dan berikan kepemilikannya kepada Anda:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Jalankan zurg.**

```bash
./zurg
```

Di terminal kedua, `ls /mnt/zurg` menampilkan `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` dan `version.txt`. `ls /mnt/zurg/movies` menampilkan film Anda. Hentikan zurg dengan `Ctrl+C`.

**5. Biarkan tetap berjalan.** Jadikan zurg sebagai service yang mulai saat komputer menyala. Buat `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

Baris terakhir membuat zurg tetap berjalan saat Anda sudah logout.

+++ Windows

**1. Pasang WinFsp** dari [winfsp.dev](https://winfsp.dev/rel/). Restart jika installer-nya memintanya.

**2. Unduh zurg dan jalankan sekali.** Unduh `zurg-v1.0.1-windows-amd64.zip` dari [rilis zurg](https://github.com/debridmediamanager/zurg-public/releases) lalu ekstrak ke folder milik Anda, misalnya `C:\zurg`. Buka PowerShell di folder itu:

```powershell
.\zurg.exe
```

Saat pertama dijalankan, zurg membuat `config.yml`, mengunduh `rclone.exe` ke `bin\` lalu berhenti dengan pesan `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Ganti `config.yml`** dengan isi ini, dengan token Anda menggantikan `YOUR_RD_API_TOKEN`:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Tetap pertahankan tanda kutip di sekitar `"Z:"` dan tetap pakai `--links`. [Catatan Windows zurg](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) menjelaskan keduanya.

**4. Jalankan zurg** dari desktop Anda sendiri, bukan dari service atau sesi jarak jauh:

```powershell
.\zurg.exe
```

Drive `Z:` muncul di Explorer dengan `movies` dan `shows`. Untuk menjalankan zurg saat Anda login, ikuti [Menjalankan di latar belakang](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

Di Linux dengan Docker, repositori zurg punya file compose yang menjalankan zurg dan rclone berdampingan.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Ganti `yourtoken` dengan token Real-Debrid Anda lalu simpan. Lalu:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

Perintah terakhir menampilkan film Anda. Pakai folder selain `/mnt/zurg`? Ubah dulu di baris `/mnt/zurg:/data:rshared` pada `docker-compose.yml`. Container yang membaca drive, seperti Plex, perlu memakainya dengan `rslave`, misalnya `/mnt/zurg:/mnt/zurg:rslave`.

+++

Di Mac, pasang macFUSE dulu seperti yang ditunjukkan [zurg di macOS](../setup/macos.md#step-1-install-macfuse). Drive-nya kemudian berada di `/Volumes/Zurg`.

## Menggunakan drive-nya {#use-the-drive}

- **Plex atau Jellyfin**: tambahkan `movies` sebagai library film dan `shows` sebagai library TV. [Library Real-Debrid di Plex](../../guides/real-debrid-plex.md) menjelaskan langkah-langkahnya untuk Plex.
- **Infuse, Kodi dan player WebDAV lainnya** bisa melewati drive dan membaca `http://<zurg's IP>:9999/dav/` secara langsung.
- **Dashboard zurg** ada di `http://localhost:9999/config/`.

Apa pun yang kamu tambahkan ke Real-Debrid dari [DMM](../../dmm/index.md) atau tempat lain akan muncul di folder dengan sendirinya.

## Ketika ada yang salah {#when-something-is-wrong}

| Yang Anda lihat | Yang harus dilakukan |
|---|---|
| Log zurg: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | Token-nya salah atau terpotong. Salin lagi dari [real-debrid.com/apitoken](https://real-debrid.com/apitoken) ke `config.yml`. |
| Log zurg: `Config failed to load` | Ada salah ketik di `config.yml`. Penyebab umum adalah baris yang tertempel di ujung baris sebelumnya saat ditempel. Setiap pengaturan harus punya barisnya sendiri. |
| zurg berjalan, tetapi folder atau drive tetap kosong | Baris `rclone_enabled: true` belum ada. Tanpa itu, zurg hanya menyajikan WebDAV dan tidak me-mount apa pun. Tambahkan baris tersebut lalu jalankan ulang zurg. |
| Di Linux, Plex melihat folder kosong | Plex berjalan dengan user lain. Tambahkan `user_allow_other` ke `/etc/fuse.conf` seperti pada langkah 1, lalu restart zurg. |
| Di Docker, container Plex kehilangan folder setelah zurg di-restart | Berikan folder itu ke container tersebut dengan `rslave`, seperti yang dijelaskan di atas. |

### Dasbor tidak pernah terbuka dan tes jaringan terus mencoba ulang {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

Jika log berulang menampilkan `No reachable hosts found. Trying again in 5 minutes.`, build Linux publik sedang menunggu tes jaringan saat startup. Baca `logs/zurg.log` untuk instalasi native atau `docker compose logs zurg` jika memakai Docker. Dengan pengaturan jaringan default dalam panduan ini, Anda bisa menjalankan tes secara terpisah dan membiarkan zurg memakai hasilnya. Perintah ini memakai pengaturan DNS sistem dan environment variable `PROXY`. Jika Anda mengatur proxy atau server DNS di `config.yml`, perintah ini bisa menguji jalur yang berbeda.

Untuk kedua jenis setup, tunggu sampai muncul `Network test completed!`. Pada baris `Server list tested`, periksa host yang diberi nomor untuk versi IP yang Anda pakai. Perintah tes terpisah berjalan tanpa token akun Anda, jadi nol host geo yang bisa dijangkau itu wajar. Jika tes beralih ke pemeriksaan latency, cari jumlah host `Found` sebagai gantinya.

**Linux native (v1.0.0 atau v1.0.1)**

1. Hentikan zurg. Untuk service Linux di langkah 5, jalankan `systemctl --user stop zurg`. Jika Anda menjalankannya di terminal, tekan `Ctrl+C`.
2. Dari direktori kerja zurg yang biasa dipakai (`cd ~/zurg` untuk panduan ini), jalankan `./zurg network-test` sebagai pengguna yang sama. Hasilnya ditulis ke `data/`.
3. Jalankan zurg seperti biasa (`systemctl --user start zurg` untuk service, atau `./zurg` di terminal). Periksa `logs/zurg.log` untuk `Using cached network test results` dan buka dashboard. Jika masih mencoba ulang, sertakan jumlah host atau pesan fallback dari `logs/network-test.log` saat meminta bantuan.

**Docker Compose (v1.0.1 publik)**

Jalankan perintah ini dari direktori yang berisi file Compose yang Anda pakai untuk menjalankan zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

Container sekali jalan itu mencetak jumlah host yang diberi nomor di terminal Anda dan menulis hasilnya ke volume `zurgdata` service di `/app/data`. Di log service, cari `Using cached network test results` pada startup terbaru. Tekan `Ctrl+C` untuk keluar dari tampilan log dan membuka dashboard. Jika startup masih mencoba ulang, sertakan jumlah host atau pesan fallback dari output terminal perintah sekali jalan itu saat meminta bantuan.

Biarkan interval tes default 24 jam tetap aktif agar service yang berjalan bisa memeriksa host regional dengan akun Anda. Jika restart berikutnya macet lagi, ulangi langkah-langkahnya.

Masih macet? Tanyakan di forum **zurg-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah zurg gratis? {#is-zurg-free}

Untuk Real-Debrid, ya. Build publik zurg v1.0.1 gratis dan hanya mendukung Real-Debrid. TorBox, layanan debrid lainnya, dan Usenet ada di build nightly untuk [sponsor](https://gatekeeper.debridmediamanager.com/).

### Apakah file-nya diunduh ke komputer saya? {#do-the-files-download-to-my-computer}

Tidak. File-file tersebut tetap berada di Real-Debrid. Pemutar hanya membaca bagian yang sedang diputar, sama seperti saat membaca dari disk lokal.

### Apakah saya perlu menginstal rclone? {#do-i-need-to-install-rclone}

Bukan. zurg mengunduh rclone saat pertama kali dijalankan dan menjalankannya sendiri.

### Apakah ini bekerja dengan TorBox? {#does-it-work-with-torbox}

Ya, di build nightly untuk sponsor. Lihat [TorBox dengan Jellyfin](torbox-jellyfin.md) atau [TorBox dengan zurg](../providers/torbox.md).

### Bisakah saya menonton di Plex tanpa menjalankan Plex Media Server? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Ya, dengan rex. Ini adalah media server yang tidak menyimpan file apa pun, dan setiap aplikasi Plex melihatnya sebagai server Plex. Lihat [Tonton pustaka debrid Anda di Plex di TV](../../rex/debrid-plex-tv.md).
