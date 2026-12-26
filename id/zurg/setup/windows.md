# Windows, binary, dari nol {#windows-the-binary-from-scratch}

## Opsi satu baris {#one-line-option}

Jalankan bootstrap sponsor opsional dari PowerShell. Bootstrap ini memasang WinFsp melalui UAC, mengunduh zurg, lalu menjalankan
pemilih provider dan diagnostik:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

Bootstrap ini memakai masuk GitHub lewat browser dan memasang ke `$HOME\zurg`. Binary dan config yang sudah ada tetap dibiarkan. Lanjutkan
di bawah untuk rute manual.

Tanpa Docker, tanpa WSL: file `.exe` zurg dalam satu folder, `config.yml` yang kamu tulis sekali saja, dan drive `Z:` di Explorer.
Halaman ini membahas seluruh prosesnya dalam dua tahap: pertama **RealDebrid dengan endpoint qBittorrent**, lalu reset penuh dan **Usenet dengan endpoint SABnzbd**. Dua instalasi ini yang paling sering dibuat orang, dan keduanya menguji bagian zurg yang berbeda.

Semua yang ada di bawah ini dicatat dari instalasi yang sungguhan berjalan: Windows 11 Pro 23H2 (build 22631), PowerShell 5.1, WinFsp 2.0.23075, zurg `2026.08.30.0459-nightly-73-g5b4c9790`, serta akun Real-Debrid dan akun news Usenet. Nama pengguna sudah diganti. API key dan jumlah library hanya contoh. Begitu juga dengan kredensial apa pun.

## Yang kamu butuhkan {#what-you-need}

- **zurg.exe** — dari [rilis sponsor](https://github.com/debridmediamanager/zurg/releases). Jadi sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/) supaya akun GitHub kamu dapat akses. Halaman ini mengasumsikan kamu sudah mengunduhnya.
- **WinFsp** — zurg memasang library lewat rclone, dan rclone butuh WinFsp agar bisa dipakai dengan huruf drive di Windows. Pasang secara senyap, atau dari [installer](https://github.com/winfsp/winfsp/releases):

  ```powershell
  $url = "https://github.com/winfsp/winfsp/releases/download/v2.1/winfsp-2.1.25156.msi"
  Invoke-WebRequest -Uri $url -OutFile "$env:TEMP\winfsp.msi" -UseBasicParsing
  Start-Process msiexec.exe -ArgumentList "/i", "$env:TEMP\winfsp.msi", "/qn", "/norestart" -Wait
  ```

- **Sebuah akun** — token API Real-Debrid untuk tahap pertama, server berita untuk tahap kedua.

Tidak ada yang lain. Installer bawaan akan mengunduh rclone, dan ffprobe juga, kecuali kalau sudah ada di PATH kamu.

## Disarankan: biarkan zurg menyelesaikan pengaturan {#recommended-let-zurg-finish-the-setup}

Buat folder, letakkan `zurg.exe` di dalamnya, lalu jalankan installer dari PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\zurg" | Out-Null
Set-Location "$HOME\zurg"
# Copy the downloaded zurg.exe here, then:
.\zurg.exe setup
.\zurg.exe doctor
```

`setup` akan menanyakan provider mana yang ingin dikonfigurasi. Pilih satu atau beberapa dari Real-Debrid, TorBox, AllDebrid, Usenet, Premiumize, Debrid-Link, dan Offcloud, sesuai urutan prioritas. Setup hanya meminta kredensial untuk provider yang dipilih. Setelah itu, setup akan:

1. Membuat dan memvalidasi `config.yml`.
2. Membatasi ACL-nya hanya untuk user Anda, SYSTEM, dan Administrators.
3. Mengunduh `bin\rclone.exe`, dan `bin\ffprobe.exe` kecuali ffprobe sudah ada di PATH Anda (dalam kasus itu, `config.yml` akan berisi `ffprobe_binary: ffprobe`).
4. Mengaktifkan mount rclone di `Z:`.
5. Mendaftarkan `\Zurg\zurg` sebagai tugas interactive logon dan menjalankannya saat user desktop sedang login.

Pilih drive lain yang belum terpakai jika diperlukan:

```powershell
.\zurg.exe setup --mount-path "Y:"
```

Setup aman dijalankan ulang. Setup akan memperbarui tugas yang dibuat, tetapi tidak akan menggantikan `config.yml` yang sudah ada.

Tugas interactive ini sengaja dipilih. Drive mount WinFsp menjadi milik sesi logon Windows yang membuatnya. Service Windows biasa berjalan di session 0, dan drive-nya tidak akan terlihat oleh Plex maupun Explorer di desktop. Perilaku installer ini sudah diverifikasi di Windows 11 pada 4 September 2026.

Mulai dari nightly 2026.12.10, tugas tersebut juga akan menjalankan ulang zurg dalam waktu 5 menit setiap kali zurg berhenti, misalnya saat jendelanya ditutup. `.\zurg.exe service stop` mematikan fitur ini sampai Anda menjalankan `.\zurg.exe service start`; jalankan `.\zurg.exe setup` lagi untuk menambahkannya ke tugas yang dibuat oleh build lama.

Panduan di bawah ini menunjukkan file dan konfigurasi di balik installer, lalu membangun pengaturan download client untuk Real-Debrid dan Usenet. Langkah menjalankan manual pertama dan resep scheduled task berguna jika Anda ingin merakit bagian-bagian tersebut sendiri.

## 1. Jalankan pertama secara manual: zurg membuat rumahnya sendiri {#1-manual-first-run-zurg-builds-its-own-home}

Buat sebuah folder, letakkan binary di dalamnya, lalu jalankan sekali tanpa file config:

```powershell
PS C:\Users\you> mkdir C:\Users\you\zurg
PS C:\Users\you\zurg> .\zurg.exe
```

zurg akan membuat config default yang netral terhadap provider, memberi tahu langkah berikutnya, lalu keluar:

```
INFO  setup  Config file not found, creating default from config.simple.yml
INFO  zurg   Default config created at config.yml
INFO  zurg   Run zurg setup to choose provider(s), or add a providers block to config.yml, then rerun zurg.
```

Jalankan `.\zurg.exe setup` untuk memilih provider dan mengunduh helper. Setelah setup, isi folder akan terlihat seperti ini:

```
C:\Users\you\zurg\
├── bin\                rclone.exe, and ffprobe.exe unless ffprobe was on your PATH
├── data\               library cache, keys, the __magic__ table
├── dump\
├── logs\               zurg.log, rclone.log
├── nzbs\               the Usenet watch directory (second pass)
├── strm\
├── config.yml
└── zurg.exe
```

File `config.yml` yang dibuat akan dimulai dengan daftar provider yang kosong dan dua filter direktori. Setup akan mengisi daftar itu sesuai pilihanmu. Contoh manual di bawah akan mengganti config tersebut dengan config untuk setiap walkthrough.

## 2. Tahap RealDebrid {#2-the-realdebrid-pass}

### Konfigurasinya {#the-config}

Timpa `config.yml` dengan isi ini: token Real-Debrid, endpoint qBittorrent diaktifkan, dan mount di `Z:`:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

qbittorrent:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv-sonarr, radarr]
```

Ada tiga hal khusus Windows di sini:

- **`--links` itu opsional, tapi tetap sebaiknya dipakai.** zurg menyajikan library sebagai rclone union dari dua bagian, yaitu lokal dan remote. WinFsp menanyakan ke root mount apakah itu symlink begitu drive muncul. Tanpa flag ini, rclone menjawab pertanyaan itu dengan `ERROR : symlinks not supported without the --links flag: /` lalu tetap melakukan mount. Ini diukur pada 2026-08-31 dengan zurg `2026.08.31.0443-nightly` dan rclone 1.74.2 serta 1.75.0. Drive, kedua bagian union, dan penulisan `__magic__` berperilaku sama, baik dengan maupun tanpa flag ini. Dengan flag ini, pemeriksaan yang sama justru mencatat `NOTICE: union root '': Symlinks support enabled`, dan rclone akan membawa symlink asli jika suatu saat kamu menaruhnya di bawah `data\local`. Jadi kalau flag ini dipakai, log tetap bersih.
- **`mount_path: "Z:"`** di sini adalah huruf drive, bukan path POSIX. Huruf apa pun yang masih kosong bisa dipakai.
- **Biarkan `magic.enabled: true`** kalau suatu saat kamu ingin Sonarr atau Radarr mengimpor dari mesin ini. Impor itu sebenarnya cukup rename di dalam `__magic__`, dan tanpa pengaturan ini setiap impor akan menjadi download penuh. Hal yang sama berlaku untuk bagian Usenet di bawah.

### Jalankan dan baca log-nya {#start-it-and-read-the-log}

Untuk sekarang, jalankan zurg dengan cara biasa: buka jendela PowerShell di folder:

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

Hal pertama yang dilakukannya adalah tes jaringan Real-Debrid. Ia membuka tautan uji di setiap wilayah unduh dan mengukur latensinya. Proses ini butuh sekitar dua puluh detik. Setelah itu, baris-baris yang penting akan muncul:

```
INFO  network_test  Network test completed!
INFO  zurg          Provider realdebrid ready (type=realdebrid)
INFO  router        __magic__ serves sidecar files from data\local\__magic__
INFO  router.qbittorrent  qBittorrent API on /api/v2 and /qbittorrent/api/v2, save path Z:/__magic__/__all__, categories tv-sonarr, radarr
INFO  router.qbittorrent  qBittorrent: generated an API key in data/qbittorrent-apikey — paste it into Sonarr or Radarr's API Key field, or pin one as qbittorrent.api_key in config.yml
INFO  zurg          Starting server on http://[::]:9999
INFO  rclone        rclone started with mount Z:, union local C:\Users\you\zurg\data\local
```

Log tidak pernah menampilkan kuncinya. Kunci itu ada di `data\qbittorrent-apikey`. Lalu penelusuran pustaka dimulai. Saat pertama kali dijalankan, zurg membaca setiap torrent di akun Anda, dan pada akun yang besar prosesnya bisa cukup lama. Penelusuran ini memakai bersama anggaran API penyedia dengan semua hal lain di akun. **Selama penelusuran berjalan, `__magic__` akan menjawab *Library is still loading*.** Itu wajar, bukan kesalahan.

Anda mungkin melihat satu peringatan. Peringatan ini sudah diketahui dan tidak berbahaya:

| Peringatan | Artinya |
|---|---|
| `Debug logging is enabled` | Config yang dibuat secara default cukup verbose. Tambahkan `log_level: INFO` agar log lebih tenang. |

![zurg berjalan di jendela PowerShell](../../assets/windows-setup/20-console-rd.webp)

### Dashboard {#the-dashboard}

`http://localhost:9999/` — ukuran library terus bertambah selama proses walk berjalan, traffic yang dilayani, dan memori. **Quick Links** adalah seluruh UI: Torrent Manager, Config, Directories, Magic, Logs.

![Dashboard zurg di Windows](../../assets/windows-setup/10-dashboard-home.webp)

**Config** adalah tempat semua pengaturan disimpan setelah run pertama. Blok providers menampilkan satu akun:

![Blok providers dengan baris Real-Debrid](../../assets/windows-setup/12-config-providers.webp)

Blok download-client berisi toggle yang sama dengan yang kamu atur di `config.yml`, dan bisa diedit di sini. Setiap perubahan diberi tanda **Restart Required**, dan itu memang harfiah: kedua endpoint mendaftarkan route-nya sekali saat startup.

![Blok __magic__ dan download clients dengan endpoint qBittorrent aktif](../../assets/windows-setup/13-config-magic-qbittorrent.webp)

Dan blok mount, yang menampilkan drive letter dan supervisi rclone:

![Blok mount rclone dengan Z: sudah dikonfigurasi](../../assets/windows-setup/14-config-rclone.webp)

### Drive Z: {#the-z-drive}

Saat zurg berjalan, `Z:` menjadi filesystem berskala petabyte di Explorer:

![File Explorer di drive Z:](../../assets/windows-setup/21-explorer-z.webp)

**Tapi hanya jika zurg berjalan di tempat Explorer bisa melihatnya, dan ini satu-satunya aturan di setup ini yang benar-benar khas Windows.** Mount drive letter menjadi milik *sesi logon* yang membuatnya. Jika zurg dijalankan dari koneksi SSH atau sebagai service, mount-nya tetap ada dan berfungsi, tapi tidak terlihat oleh desktop kamu. Ini bukan bug di WinFsp atau rclone. Memang begitulah cara Windows membatasi drive letter. [Bagian terakhir](#keeping-it-running-the-session-rules) berisi resep yang sudah terbukti, yaitu scheduled task interaktif, serta hasil pengujian alternatif lainnya.

### Pastikan endpoint qBittorrent berfungsi {#prove-the-qbittorrent-endpoint}

Sama seperti di platform lain, cek dengan probe yang sama dari PowerShell mana pun:

```powershell
PS> $KEY = Get-Content data\qbittorrent-apikey
PS> Invoke-WebRequest "http://localhost:9999/api/v2/app/webapiVersion"

# the healthy unauthenticated answer is a 403 — "the API is here, log in"
PS> Invoke-RestMethod "http://localhost:9999/api/v2/app/version" -Headers @{ Authorization = "Bearer $KEY" }
v5.0.4
PS> (Invoke-RestMethod "http://localhost:9999/api/v2/app/preferences" -Headers @{ Authorization = "Bearer $KEY" }).save_path
Z:/__magic__/__all__
```

Lalu tambahkan torrent ke sana. File `.torrent` diunggah dengan `curl.exe -F` (`curl` biasa di Windows PowerShell adalah `Invoke-WebRequest`, yang tidak punya `-F`), atau client apa pun bisa melakukannya untuk kamu:

```
INFO  router.qbittorrent  qBittorrent: added op1176 (dc98af37…) to realdebrid as W7FRRMVJWUOMS
```

Release yang diambil instalasi ini belum ter-cache di akun, jadi antrean gaya \*arr menampilkan unduhan sungguhan. Progresnya naik 2% → 10% → 50% → 75% → 99% selama sekitar enam menit dengan kecepatan yang dilaporkan Real-Debrid, lalu:

```
INFO  router.qbittorrent  qBittorrent: op1176 (dc98af37…) finished on realdebrid
```

Setelah itu torrent berstatus selesai dan ada folder untuk diimpor:

```
"content_path": "Z:/__magic__/__all__/[NanakoRaws] One Piece S01E1176 (THK TV 1080p HEVC AAC)"
```

Membaca file lewat `Z:` memuat satu megabyte dalam hitungan milidetik. Pra-baca VFS rclone berada di depan provider, jadi pembacaan yang sudah hangat secepat disk lokal, dan artikelnya di-stream di belakangnya.

Satu penolakan yang perlu kamu tahu: release pertama yang dicoba instalasi ini bernama `…WEBRip…`, dan Real-Debrid memblokir beberapa nama release sepenuhnya. zurg mengenal polanya dan menolak sebelum memakai slot add:

```
WARN  router.qbittorrent  qBittorrent: realdebrid will not take op1176: it refuses that name outright, so the next account is tried
```

Pilih release dengan nama yang berbeda dan prosesnya akan berjalan. [Panduan torrent](../guides/sonarr-radarr-torrents.md) membahas seluruh endpoint secara mendalam, termasuk timeout, mode cached-only, dan semantik kegagalan. Pengaturan client-nya sama seperti di sana, dengan dua catatan untuk Windows: **Host** `localhost` jika \*arr berjalan di mesin yang sama, dan \*arr harus berjalan di sesi logon yang sama dengan zurg agar bisa melihat `Z:`. Lihat [aturan sesi](#keeping-it-running-the-session-rules).

## 3. Reset

Beralih instalasi dari Real-Debrid ke Usenet berarti reset total: hentikan zurg, hapus semua yang dibuat pada percobaan pertama, tetapi simpan binary dan `bin\` supaya unduhan helper tidak perlu diulang.

```powershell
PS> cd C:\Users\you\zurg
PS> .\zurg.exe service uninstall      # removes the task setup made; or Unregister-ScheduledTask zurg for the manual one, or close the console window
PS> taskkill /IM zurg.exe /F ; taskkill /IM rclone.exe /F
PS> Get-ChildItem -Exclude zurg.exe, bin | Remove-Item -Recurse -Force
PS> Get-ChildItem

bin
zurg.exe
```

Perintah `Get-ChildItem -Exclude … | Remove-Item` itu adalah reset lengkapnya: `config.yml`, `data\`, `logs\`, `nzbs\`, semuanya. Yang tersisa adalah tepat yang dibutuhkan instalasi baru.

## 4. Tahap Usenet {#4-the-usenet-pass}

### Konfigurasinya {#the-config-1}

Strukturnya sama, providernya beda: akun Usenet, bukan token debrid, dan endpoint SABnzbd, bukan endpoint qBittorrent:

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.usenet.com
      port: 563
      tls: true
      username: YOUR_NEWS_USERNAME
      password: YOUR_NEWS_PASSWORD
      connections: 8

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

sabnzbd:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv, movies]
```

Delapan koneksi sudah lebih dari cukup untuk streaming; paket akunnya sudah mencantumkan batasnya sendiri.

### Jalankan {#start-it}

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

Bedanya dengan percobaan pertama langsung terlihat: tidak ada walk. Library NZB mulai dalam keadaan kosong. Tidak ada yang bisa diambil dari mana pun sampai kamu memasukkan NZB ke dalamnya. Jadi saat startup, yang dicek adalah tes jaringan, baris endpoint, dan koneksi news:

```
INFO  nzb       NZB articles are kept in memory for the life of the process (nzb_segments: resident)
INFO  zurg      Provider nzb ready (type=nzb)
INFO  router    __magic__ serves sidecar files from data\local\__magic__
INFO  router.sabnzbd  SABnzbd API on /api and /sabnzbd/api, completed directory Z:/__magic__/__all__, categories tv, movies
INFO  router.sabnzbd  SABnzbd: generated an API key in data/sabnzbd-apikey — paste it into Sonarr or Radarr, or pin one as sabnzbd.api_key in config.yml
INFO  zurg      Starting server on http://[::]:9999
INFO  rclone    rclone started with mount Z:, union local C:\Users\you\zurg\data\local
INFO  zurg      Usenet account nzb connected: nntps://news.example.com:563 (8 connections)
```

zurg langsung terhubung ke news server begitu dijalankan dan menjaga koneksinya tetap aktif, termasuk TLS-nya. Kunci SABnzbd akan disimpan di `data\sabnzbd-apikey`.

![zurg melayani Usenet di jendela PowerShell](../../assets/windows-setup/50-console-usenet.webp)

Dashboard sekarang menampilkan library yang kosong, dan itu sudah benar:

![Dashboard dengan provider Usenet, satu item setelah NZB di bawah](../../assets/windows-setup/40-dashboard-usenet.webp)

Blok providers berisi akun news, dan blok download-client sekarang menampilkan bagian SABnzbd:

![Blok providers dengan baris nzb](../../assets/windows-setup/41-config-providers-nzb.webp)

![Blok __magic__ dan download clients dengan endpoint SABnzbd aktif](../../assets/windows-setup/42-config-magic-sabnzbd.webp)

### Masukkan NZB {#drop-an-nzb-in}

Folder `nzbs\` adalah satu-satunya pintu masuk. Taruh satu NZB di sana, diunduh dari indexer mana pun, dan zurg akan mengambilnya:

```powershell
PS> Copy-Item .\lanterns.nzb C:\Users\you\zurg\nzbs\
```

```
INFO  nzb  Loaded NZB lanterns.nzb: 8 files
```

Baris itu menandakan NZB berhasil di-parse. Rilisnya muncul sebagai folder di bawah `__magic__\__all__` pada mount. Karena rilis Usenet menamai file-filenya sesuka hati si poster, file di dalamnya mungkin terlihat seperti `J8AZfuVQCD4yPpRIF566Bv0xKoEpYa3M.mkv`. Folder rilis membawa nama NZB-nya, sedangkan file-filenya membawa nama dari poster:

![File Explorer di dalam folder library, menampilkan folder rilis](../../assets/windows-setup/51-explorer-magic-lanterns.webp)

Pada titik ini belum ada yang diunduh, dan tidak akan ada sampai sesuatu membaca file. Pembacaan pertama episode (162 MB) mengambil persis artikel yang mencakup rentang yang diminta, men-decode yEnc-nya, lalu memberikan jawaban. Pembacaan berikutnya langsung karena VFS sudah membaca di depan di sekitarnya. Remux 60 GB tidak memakan ruang disk sama sekali, baik di Usenet maupun debrid.

Endpoint SABnzbd menjawab probe yang sama seperti biasa:

```powershell
PS> $KEY = Get-Content data\sabnzbd-apikey
PS> Invoke-RestMethod "http://localhost:9999/api?mode=version&apikey=$KEY&output=json"
{"version":"4.5.1"}
PS> (Invoke-RestMethod "http://localhost:9999/api?mode=get_config&apikey=$KEY&output=json").config.misc.complete_dir
Z:/__magic__/__all__
```

Kunci yang salah ditolak di body dengan HTTP 200. Begitulah cara SABnzbd sendiri bekerja, dan zurg meniru hal itu:

```powershell
PS> Invoke-RestMethod "http://localhost:9999/api?mode=queue&apikey=wrong&output=json"
{"status":false,"error":"API Key Incorrect"}
```

Untuk sisi klien (Sonarr, Radarr, kategori, root folder di bawah `Z:\__magic__`), [walkthrough Usenet](../guides/sonarr-radarr.md) adalah panduan langkah demi langkah. Setiap path di sana dipetakan dengan mengganti `/mnt/zurg/__magic__` menjadi `Z:\__magic__`. [Panduan Usenet](../guides/usenet.md) membahas akun block, retention, dan repair.

## Menjaga agar tetap berjalan: aturan sesi {#keeping-it-running-the-session-rules}

Sebuah huruf drive menjadi milik sesi logon yang me-mount-nya. Dalam praktiknya, pada mesin tempat halaman ini diambil:

| Cara zurg dijalankan | Mount-nya |
|---|---|
| Jendela PowerShell yang Anda buka | `Z:` di desktop Anda |
| SSH (`ssh you@machine … zurg.exe`) | Berfungsi, melayani, **tidak terlihat di desktop**: sesi logon SSH bukan milik Anda |
| `Invoke-CimMethod Win32_Process Create` dari SSH | Sama: proses baru mewarisi sesi logon pemanggilnya |
| PsExec `-i 1` | Proses berjalan di sesi interaktif, tetapi di sesi logon **tersendiri**; mount tetap tidak terlihat oleh desktop |
| **Scheduled task interaktif** | **`Z:` di desktop Anda** |

`zurg setup` membuat scheduled task interaktif yang berfungsi secara otomatis. Kelola dari direktori zurg:

```powershell
.\zurg.exe service status
.\zurg.exe service restart
.\zurg.exe service stop
.\zurg.exe service start
.\zurg.exe service uninstall
```

Stop dan restart meminta zurg untuk mematikan diri dengan baik terlebih dahulu, agar proses rclone anaknya melepaskan drive. `uninstall` menghapus task, tetapi membiarkan binary, config, data, log, dan cache tetap ada.

Padanan manualnya adalah scheduled task yang berjalan sebagai Anda hanya saat Anda sedang logon:

```powershell
$wdir = "C:\Users\you\zurg"
Set-Content "$wdir\start-zurg.cmd" "@echo off`ncd /d $wdir`nzurg.exe --config config.yml"

$action    = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c $wdir\start-zurg.cmd"
$trigger   = New-ScheduledTaskTrigger -Once -At (Get-Date).AddSeconds(5)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive
$settings  = New-ScheduledTaskSettingsSet -Priority 4 -AllowStartIfOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName "zurg" -Action $action -Trigger $trigger `
  -Principal $principal -Settings $settings -Force
Start-ScheduledTask -TaskName "zurg"
```

Sebuah **logon trigger** (`New-ScheduledTaskTrigger -AtLogOn`) menggantikan `-Once` agar task kembali berjalan setelah reboot. `ExecutionTimeLimit ([TimeSpan]::Zero)` penting: tanpanya Task Scheduler akan mematikan task setelah 72 jam.

Dua jebakan yang saya ukur di mesin ini:

- **Konsol dengan `-NoExit` membuat slot task macet.** Jika launcher membiarkan jendela terbuka setelah zurg berhenti, scheduler menganggap task masih berjalan dan setiap `Start-ScheduledTask` berikutnya ditolak dengan `0x800710E0`. Jalankan `Stop-ScheduledTask zurg` sebelum memulainya lagi, atau jalankan binary secara langsung seperti di atas agar task berakhir bersamaan dengan berakhirnya zurg.
- **`Get-PSDrive` di satu jendela tidak membuktikan mount-nya mati.** Drive hanya terlihat oleh proses di *sesi logon yang sama*, yaitu aplikasi desktop Anda, bukan oleh setiap PowerShell yang kebetulan Anda buka. Jika `Z:` tidak ada di sebuah jendela, periksa dulu dari mana sesi jendela itu berasal sebelum menyimpulkan bahwa mount-nya gagal.

Jika Anda sama sekali tidak memerlukan Explorer (misalnya mesin headless, atau klien yang berbicara HTTP), semua ini tidak relevan: jalankan zurg sesuai keinginan Anda dan arahkan klien ke `http://localhost:9999/dav/` atau endpoint-nya. Aturan sesi hanya berlaku untuk huruf drive.

### Naikkan prioritas tugas yang lebih lama {#raise-the-priority-of-an-older-task}

`-Priority 4` menjalankan zurg dan rclone-nya sebagai program biasa. Tanpa itu, Windows memberi tugas prioritas rendah dan mengambil memorinya lebih dulu, sehingga pemutaran bisa tersendat padahal PC masih punya memori kosong. Tugas yang dibuat dari versi lama halaman ini, atau yang dibuat `zurg setup` dengan zurg yang lebih lama dari nightly 2026.12.25, tidak memilikinya. Memperbarui zurg tidak mengubah tugas tersebut. Atur sekali, di PowerShell sebagai administrator:

```powershell
Get-ScheduledTask zurg | ForEach-Object { $_.Settings.Priority = 4; Set-ScheduledTask -InputObject $_ }
```

Pengaturan ini berlaku saat zurg dijalankan berikutnya, jadi mulai ulang zurg saat tidak ada yang sedang diputar.

## Mengakses zurg dari mesin lain {#reaching-zurg-from-another-machine}

Program di PC ini mengakses zurg lewat `localhost`. Windows Firewall menahan semua yang lain di jaringan Anda sampai Anda mengizinkannya. Untuk Sonarr, Radarr, media server, atau browser di mesin lain, jalankan perintah ini sekali di PowerShell sebagai administrator (jika `port:` di `config.yml` Anda diubah, gunakan nomor tersebut):

```powershell
New-NetFirewallRule -DisplayName zurg -Protocol TCP -LocalPort 9999
```

Mesin lain kemudian menggunakan alamat IPv4 PC ini, yang ditampilkan oleh `ipconfig`, sebagai pengganti `localhost`.

Jika masih tidak ada respons, cari aturan yang memblokir zurg. Mengklik Cancel pada prompt Windows untuk mengizinkan zurg.exe akan membuat aturan seperti itu, dan aturan blokir akan mengalahkan aturan di atas. Perintah ini menghapus aturan tersebut untuk `zurg.exe` di `$HOME\zurg`, juga sebagai administrator (ubah path-nya jika zurg ada di lokasi lain):

```powershell
Get-NetFirewallApplicationFilter -Program "$HOME\zurg\zurg.exe" | Get-NetFirewallRule | Where-Object Action -eq Block | Remove-NetFirewallRule
```

## Menjaga cache tetap kecil {#keeping-the-cache-small}

Mount menyimpan apa yang dibacanya, dan untuk film yang diputar sampai selesai itu berarti seluruh file, ke `data\rclone-cache` di dalam folder zurg (`$HOME\zurg\data\rclone-cache` jika Anda memakai instalasi satu baris). Cache tetap disimpan setelah pemutaran selesai dan membesar hingga 20G secara default, lalu berhenti menyimpan cache saat sisa ruang drive tinggal 30G (rclone 1.64 atau lebih baru).

Jangan mengandalkan batas usia 72 jam untuk membersihkannya. Tugas terjadwal Plex membaca file cache setiap malam, yang mereset usia file tersebut, jadi tidak ada file yang pernah kedaluwarsa. Batas ukuran adalah batas yang benar-benar berlaku.

Untuk mengubah salah satu batas, atur keduanya di `config.yml`. `rclone_extra_args` adalah satu daftar, jadi tambahkan baris baru di bawah `--links` yang sudah ada, jangan menulis `rclone_extra_args:` kedua:

```yaml
rclone_extra_args:
  - "--links"
  - "--vfs-cache-max-size"
  - "50G"
  - "--vfs-cache-min-free-space"
  - "20G"
```

`--vfs-cache-min-free-space` membuat rclone berhenti menyimpan cache ketika ruang drive sudah mendekati nilai tersebut. Setelah itu, restart zurg:

```powershell
.\zurg.exe service restart
```

rclone akan memangkas cache hingga sesuai batas baru setelah restart. Untuk langsung mengosongkan cache, hentikan zurg terlebih dahulu:

```powershell
.\zurg.exe service stop
Remove-Item -Recurse -Force .\data\rclone-cache\vfs\*, .\data\rclone-cache\vfsMeta\* -ErrorAction SilentlyContinue
.\zurg.exe service start
```

Untuk memeriksa seberapa besar ruang yang benar-benar dipakai, buka Properties dari folder `rclone-cache` dan baca **Size on disk**. File yang baru terunduh sebagian bersifat sparse, sehingga **Size** melaporkan jauh lebih besar daripada yang sebenarnya ditempati di drive.

Penjelasan lebih lanjut ada di [Disk yang dipakai mount](../reference/config.md#disk-the-mount-uses).

## Menjalankan skrip saat pustaka berubah {#running-a-script-when-the-library-changes}

`on_library_update` berjalan di PowerShell pada Windows. Setiap path yang berubah menjadi satu elemen dari `$args`, termasuk yang mengandung spasi. Teruskan semuanya dengan `@args`:

```yaml
on_library_update: '& C:\zurg\my_update.ps1 @args'
```

Di dalam `my_update.ps1`, `$args[0]` adalah path pertama. zurg sudah me-refresh Plex, Jellyfin, dan Emby sendiri, jadi Anda hanya perlu cara ini untuk hal lain, misalnya menjalankan filebot. Contoh lama `plex_update.ps1 --% "$args"` meneruskan teks `$args` dan setiap path terpecah pada spasinya. Ganti dengan baris di atas.

## Memperbarui zurg {#updating-zurg}

Build sponsor memperbarui dirinya sendiri:

```powershell
cd $HOME\zurg
.\zurg.exe update
.\zurg.exe service restart
```

`update` mengambil nightly terbaru, memeriksa bahwa unduhan melaporkan versi yang diharapkan sebelum mengganti apa pun, dan memindahkan `zurg.exe` yang sedang berjalan ke samping supaya Windows mengizinkan yang baru terpasang. Kalau build yang terpasang sudah yang terbaru, ia memberi tahu dan tidak mengubah apa pun. Restart menjalankan build yang baru.

Pada build yang terlalu lama untuk memuat perintah itu, installer melakukan pekerjaan yang sama:

```powershell
$env:ZURG_INSTALL_MODE = "update"; irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

## Ketika ada yang salah {#when-something-is-wrong}

Mulai dengan `.\zurg.exe doctor` di folder zurg (`cd $HOME\zurg`). Perintah ini memeriksa instalasi dan menampilkan baris `PASS`, `WARN` atau `FAIL` untuk setiap bagian. Baris-baris di bawah ini diperiksa di Windows 11 Pro dengan PowerShell 5.1 dan zurg `2026.11.14.1134-nightly` pada 14 November 2026.

| Yang Anda lihat | Yang harus dilakukan |
|---|---|
| `iex : The property 'OSArchitecture' cannot be found on this object.` tepat setelah perintah instalasi | Bug pada installer, sudah diperbaiki pada 12 September 2026. Jalankan lagi perintah yang sama. Jika Anda menyimpan salinan `install.ps1` sebelum tanggal itu, unduh ulang. |
| Installer berhenti dengan `zurg doctor found a failed check.` | Installer menjalankan `zurg doctor` di akhir, dan ada satu pemeriksaan yang gagal. Baris `FAIL` tepat di atasnya menunjukkan pemeriksaan mana yang gagal; baris-baris di bawah ini membahasnya. Setelah diperbaiki, jalankan lagi `.\zurg.exe doctor` di `$HOME\zurg`. Perintah ini menunggu hingga dua menit agar zurg mulai dan memasang `Z:`. |
| `FAIL mount` dengan `drive Z: is already in use on this computer so rclone cannot mount there. Pick a drive letter nothing else uses` | Ada yang sudah memakai `Z:`: disk USB, drive jaringan, atau rclone yang Anda siapkan sebelum zurg menyiapkannya untuk Anda. Berikan zurg huruf drive yang kosong dengan `.\zurg.exe setup --mount-path "Y:"`, lalu `.\zurg.exe service restart`. Setup tetap menyimpan akun dan pengaturan Anda, dan hanya memindahkan drive. |
| `WARN service user service is installed but not running`, lalu `FAIL HTTP` dengan `No connection could be made because the target machine actively refused it.` | zurg tidak sedang berjalan. zurg mulai saat Anda masuk ke Windows. Masuk ke desktop lalu jalankan `.\zurg.exe service start`. |
| `Error: service zurg is not installed` setelah `.\zurg.exe service start` | Tugas terjadwal zurg tidak ada, biasanya karena zurg dijalankan secara manual. Jalankan `.\zurg.exe setup` di folder zurg. Perintah ini mempertahankan `config.yml` Anda, menambahkan tugas, dan memulai zurg. |
| `Error: config ./config.yml is not valid YAML: yaml: unmarshal errors:` dan `mapping key "enable_repair" already defined at line 38` | Pengaturan itu muncul dua kali di `config.yml`. Buka file dengan `notepad config.yml`, hapus salah satu dari dua baris yang disebutkan di error, simpan, lalu jalankan `.\zurg.exe service restart`. |
| Anda tidak bisa membuka `Z:` di Explorer, atau drive-nya tidak ada | Aturan sesi: lihat [di atas](#keeping-it-running-the-session-rules). Mount kemungkinan besar baik-baik saja; periksa `http://localhost:9999/http/` di browser terlebih dahulu. Jika `doctor` menampilkan `FAIL mount`, baris-baris di atas menjelaskan penyebabnya. |
| `dir Z:\` menampilkan `Cannot find drive. A drive with the name 'Z' does not exist.` | PowerShell tersebut tidak bisa melihat drive. Jendela yang dibuka dengan **Run as administrator** tidak melihat `Z:`, begitu pula sesi SSH: keduanya berjalan terpisah dari sesi desktop Anda, tempat `Z:` berada. Gunakan jendela PowerShell biasa, atau Explorer. |
| `symlinks not supported without the --links flag` | Flag `--links` tidak ada di `rclone_extra_args`. Ini hanya kosmetik: rclone menjawab pemeriksaan symlink WinFsp pada root mount, sekali, saat drive mulai aktif. Mount tetap berfungsi tanpa flag ini; tambahkan flag tersebut untuk menghilangkan baris ini. |
| `Z:` memiliki `movies` dan `shows` tetapi kosong, atau `Library is still loading` di bawah `__magic__` atau `/http/` | Proses pertama dengan Real-Debrid akan menelusuri akun. Tunggu saja. Untuk akun yang besar, proses ini bisa memakan waktu hampir satu jam. `curl.exe http://localhost:9999/ready` akan menampilkan `ready` setelah selesai. Pustaka NZB tidak pernah menampilkan ini, karena pustaka itu dimulai dalam keadaan kosong. |
| `realdebrid will not take <name>: it refuses that name outright` | Real-Debrid memblokir beberapa nama rilis (`WEBRip` dan sejenisnya). Ambil rilis dengan nama yang berbeda; tidak ada yang salah dengan pengaturan Anda. |
| Penambahan gagal dengan `could not read back id=…` atau teks rate-limit | Kuota API akun sudah habis. Penelusuran pustaka pertama bisa menghabiskannya. Begitu pula zurg kedua yang memakai token yang sama. Biarkan penelusuran selesai. Jangan membagi satu token untuk beberapa instance. |
| Start tugas ditolak, `0x800710E0` | Tugas masih berstatus "running" karena jendela peluncur tidak pernah tertutup. Jalankan `Stop-ScheduledTask zurg`, lalu mulai lagi. |
| `data\rclone-cache` terus membesar | Itu adalah cache pemutaran dari mount, dibatasi 20G secara default. Lihat [Menjaga cache tetap kecil](#keeping-the-cache-small). |

Masih mengalami masalah? Tanyakan di forum **zurg-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## PowerShell lewat SSH, untuk yang suka remote {#powershell-over-ssh-for-the-remote-minded}

Windows PowerShell salah membaca beberapa kebiasaan POSIX, dan SSH merusak quoting. `&&` bukan pemisah; `2>/dev/null` bukan redirect; `$_.Property` di dalam `-Command` inline akan rusak. Untuk apa pun yang tidak sepele, simpan di `.ps1`, salin ke mesin, lalu jalankan `powershell -ExecutionPolicy Bypass -File C:\path\script.ps1` — seluruh rig di halaman ini dijalankan dengan cara itu.

## Lihat juga {#see-also}

- [Linux](linux.md), [Docker](docker.md) dan [macOS](macos.md) — instalasi yang sama di platform lain
- [Sonarr & Radarr untuk torrent](../guides/sonarr-radarr-torrents.md) — endpoint qBittorrent dari awal sampai akhir, termasuk pengaturan client
- [Sonarr & Radarr](../guides/sonarr-radarr.md) — endpoint SABnzbd, sama seperti di atas
- [Usenet](../guides/usenet.md) — akun news, retention, repair, dan backend `nzb` secara mendalam
- [`__magic__`](../guides/magic.md) — direktori yang diimpor oleh kedua endpoint
