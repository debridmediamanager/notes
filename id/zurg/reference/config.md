# Dokumentasi Konfigurasi zurg {#zurg-configuration-documentation}

Dokumen ini menjelaskan semua opsi konfigurasi yang tersedia untuk zurg. Atur opsi-opsi ini di file `config.yml` kamu.

> **Tip:** Sebagian besar pengaturan bisa diatur lewat **Dashboard** di `http://localhost:9999/config/`. Antarmuka web ini memudahkan kamu melihat dan mengubah pengaturan tanpa harus mengedit file config secara langsung.

## Bermigrasi dari konfigurasi sebelum `providers` {#migrating-from-a-pre-providers-config}

Kalau config kamu ditulis sebelum dukungan multi-account masuk, config itu tetap bisa jalan. Key level atas `token:`, `download_tokens:`, dan `strm_link_token:` tetap dibaca sebagai satu hal yang memang bisa mereka wakili: satu akun Real-Debrid. Saat startup, zurg akan memberi peringatan bahwa key tersebut sudah deprecated. Satu-satunya perubahan yang perlu kamu buat di file config adalah memindahkannya ke dalam entri `providers`, dan kamu bisa melakukannya kapan saja. Tidak ada key lain yang diganti nama, diubah tipenya, atau dihapus.

Meski begitu, bukan hanya itu yang berubah. Ada beberapa directive yang namanya dan nilainya tetap sama, tapi cara kerjanya sedikit berbeda karena kode yang membacanya sudah dipindah. Semuanya dikumpulkan di [Apa lagi yang berubah saat kamu upgrade](#what-else-changes-when-you-upgrade) di bawah. Layak dibaca kalau kamu memfilter archive, tag, atau waktu sebuah release ditambahkan.

### Satu-satunya perubahan yang perlu dilakukan {#the-one-change-to-make}

Dulu satu akun Real-Debrid ditulis sebagai tiga kunci tingkat atas. Sekarang ketiganya ada di dalam satu entri `providers`.

Sebelumnya:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

Sesudahnya:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

Hapus kunci lama setelah dipindahkan. Jika dibiarkan di samping blok `providers` yang sudah mengatur Real-Debrid, kunci itu diabaikan, dan saat dijalankan akan muncul peringatan tentang kunci tersebut. Dengan begitu, keduanya tidak akan diam-diam berbeda soal token mana yang aktif. Tidak ada lagi yang perlu diubah di file kamu. Semua kunci lain tetap sama nama dan artinya, dan config yang kredensial satu-satunya adalah `token:` cukup dengan perubahan ini saja.

Kamu tidak wajib melakukannya. Config yang belum dipindahkan tetap bisa jalan: ketiga kunci itu dibaca sebagai satu akun Real-Debrid bernama `realdebrid`, dan saat dijalankan program akan menyebutkan kunci mana yang dibaca beserta penulisan yang seharusnya dipakai. Kunci ini sudah deprecated, bukan lagi didukung: fitur akun baru hanya bisa diakses lewat entri `providers`.

Environment variable `TOKEN` / `RD_TOKEN` masih berfungsi dan tetap otomatis membuat config saat pertama kali dijalankan.

### Apa yang menjadi mungkin, yang mungkin Anda inginkan {#what-became-possible-that-you-may-want}

Semua ini tidak wajib. Ini yang didapat dari blok `providers`:

| Sekarang tersedia | Di mana |
|---|---|
| Backend TorBox, AllDebrid, dan Usenet, bisa dipakai bersama Real-Debrid atau menggantikannya | [Akun](#accounts) |
| Beberapa akun dari layanan yang sama, dibedakan dengan `name` | [Akun](#accounts) |
| `disabled: true` untuk menonaktifkan akun tanpa menghapus kredensialnya | [Akun](#accounts) |
| `watchlist: true` untuk memilih akun mana yang dicoba lebih dulu untuk menambahkan torrent baru | [Akun](#accounts) |
| Filter direktori `provider:` / `not_provider:`, dan direktori per akun | [Direktori](#7-directories--filters) |
| `rd_cdn_host_preference` dan `tb_cdn_host_preference` untuk memilih CDN per layanan | [Pemilihan CDN & Host](#cdn--host-selection) |

Ada dua perubahan kecil yang perlu kamu tahu:

- `cdn_host_preference` masih berfungsi dan tetap berarti Real-Debrid. Sekarang ini menjadi alias untuk `rd_cdn_host_preference`, yang akan diutamakan jika keduanya diatur.
- Kredensial Plex dari alur auth di Dashboard sekarang disimpan kembali ke `config.yml` sebagai `plex_server_url` dan `plex_token`. Dulu kredensial ini ada di `data/plex.json`.

### Bermigrasi secara manual vs. lewat dashboard {#migrating-by-hand-vs-by-dashboard}

Dashboard bisa menyelesaikannya untuk kamu. Config yang belum dimigrasi tetap bisa dimuat, jadi editor providers bisa diakses, dan editor ini menampilkan akun Real-Debrid tempat kunci level atas kamu dibaca. Saat kamu menyimpan akun apa pun, kunci-kunci itu akan dipindahkan ke blok `providers` di disk. Mengedit file secara manual lalu restart juga menghasilkan hal yang sama, dan itu satu-satunya pilihan jika config sama sekali tidak bisa dimuat.

Satu hal yang sekarang tidak lagi diterima Dashboard: `POST /config` dulu menerima `token`, `download_tokens` dan `strm_link_token` sebagai kunci level atas, tapi sekarang membalas `400 Unknown config option`. Kredensial sekarang diedit per akun. Skrip apa pun yang mengatur ketiga kunci itu perlu diperbarui.

### Apa lagi yang berubah saat Anda memperbarui {#what-else-changes-when-you-upgrade}

Setiap direktif di bawah tetap memakai nama, tipe, dan nilai yang sama. Yang berubah adalah kode yang membacanya, jadi konfigurasi yang sama bisa menghasilkan hasil yang berbeda. Tidak ada yang perlu diedit di sini. Ini hanya gambaran tentang apa yang bisa diharapkan, dan apa yang perlu diubah hanya jika Anda tidak setuju dengannya.

**Setiap kondisi dalam satu entri filter harus terpenuhi.** Dulu kondisi diperiksa dalam urutan tetap dan kondisi pertama yang terpenuhi langsung mencocokkan entri tersebut. `has_episodes` juga memutuskan entri itu sendiri, jadi `has_episodes` yang digabung dengan `tags_match_any` dalam satu entri akan memasukkan semua acara TV tanpa peduli tag-nya. Sekarang entri yang memasangkan beberapa kondisi membutuhkan semuanya. Direktori yang bergantung pada satu entri yang cocok dengan salah satu dari dua kondisi perlu dipecah menjadi dua entri, atau ditulis di bawah `or:`. Entri dengan `id` tetap diputuskan oleh `id`, setelah `provider` dan `not_provider`.

**Filter sekarang melihat ke dalam arsip.** `any_file_inside_regex`, `any_file_inside_contains`, `any_file_inside_size_gte`/`_lte`, bentuk `not_`-nya, `has_episodes`, dan `is_music` dulu dievaluasi terhadap arsipnya sendiri, misalnya satu entri bernama `Show.part01.rar` dengan ukuran sebesar volumenya. Setelah zurg mendaftar sebuah arsip, kondisi tersebut dievaluasi terhadap isinya: nama file asli, ukuran asli, dan sengaja *bukan* ukuran arsip itu sendiri, yang dulu menutupi semua isinya. Season pack yang dulu terbaca sebagai satu file raksasa sekarang cocok dengan `has_episodes`. `any_file_inside_regex: /\.mkv$/i` mulai cocok di tempat yang dulu gagal, dan `any_file_inside_not_regex` berhenti cocok di tempat yang dulu lolos. Selain itu, rilis yang semua filenya berupa `.rar`/`.r00`/`.par2` sekarang sampai ke filter, sedangkan dulu langsung masuk ke `__unplayable__`.

Perubahan ini berlaku rilis demi rilis, bukan sekaligus: hanya berlaku untuk arsip yang sudah didaftar zurg, dan daftar hasil dari parser lama dibuang, sehingga sebuah rilis berpindah saat pertama kali dibuka. Jika direktori Anda bergantung pada pembacaan lama, ungkapkan kondisinya terhadap nama arsip dengan `regex`/`not_regex`, yang tetap mencocokkan nama rilis.

**Filter tag tidak lagi menangkap rilis yang tidak pernah diprobe.** Tag `zurg_*` berasal dari ffprobe. Jika tidak ada yang bisa diprobe, semua tabel tingkat berakhir di bawah dan rilis tetap diberi tag `zurg_sdr`, `zurg_very_low_video_bitrate`, `zurg_very_low_audio_bitrate`, dan `zurg_0to20mins_duration`, yang menggambarkan file yang belum pernah diukur. Tag-tag itu sudah tidak dipasang lagi. Filter yang menyebut salah satu dari empat tag ini berubah maknanya untuk rilis yang tidak bisa diprobe: `has_tag`/`tags_match_all`/`tags_match_any` tidak lagi menangkapnya, dan yang perlu diperiksa adalah arah sebaliknya, yaitu `not_has_tag`, `tags_missing_all`, dan `tags_missing_any` **mulai** menangkapnya. Filter yang menyebut tingkat lain tidak terpengaruh.

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` membaca stempel waktu yang lebih lama untuk duplikat.** Jika satu rilis muncul lebih dari sekali, entri sekarang melaporkan waktu penambahan paling awal, bukan yang pertama kali terlihat, sehingga salinan kedua dari rilis lama tidak lagi membuatnya tampak baru ditambahkan. Direktori bergaya `recent` bisa saja menjatuhkan rilis yang sebelumnya dipertahankan.

**Mount men-cache daftar direktori selama 12 jam.** Dulu `check_for_changes_every_secs` menetapkan `--dir-cache-time` milik rclone, sehingga daftar kedaluwarsa setiap 15 detik secara default. Sekarang daftar bertahan 12 jam dan zurg menghapus entri terkait secara eksplisit setiap kali pustaka berubah, sehingga pemindaian media server tetap hangat. Untuk kembali ke perilaku lama, timpa langsung lewat `rclone_extra_args`. Opsi ini menang atas flag bawaan mana pun, kecuali flag remote control, union, dan WebDAV yang ditolaknya:

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**Setiap akun mendapat direktori `__<account>__`.** Direktori ini dibuat dari blok `providers`, bukan dari `directories`. Isinya semua yang dimiliki akun tersebut, mengabaikan filter direktori Anda, dan mengunci pembacaan ke akun itu. `directories` tidak bisa menyembunyikannya. Jika ada lebih dari satu akun, direktori ini tampil di root mount. Build sebelum nightly 2026.10.24.0551 juga menampilkan folder satu akun di sana. Dari nightly itu dan seterusnya, folder tersebut tidak lagi tampil di daftar root mount, karena `__all__` adalah pustaka yang sama. Jalur HTTP dan WebDAV langsung seperti `/http/__realdebrid__/` tetap merespons. Lewat mount, `__<name>__` juga tidak lagi bisa diresolusi. Arahkan pustaka atau skrip apa pun yang memakai `__<name>__` ke `__all__`.

**Dua rilis yang berbagi nama sekarang menjadi dua entri.** Dulu keduanya digabung menjadi satu, sehingga file dari satu rilis diam-diam masuk ke rilis lainnya. Yang tidak mempertahankan nama polosnya diberi akhiran enam karakter dari info hash-nya, misalnya `Movie.2024 {a1b2c3}`. String yang diberi akhiran inilah yang dicocokkan oleh `regex`, `not_regex`, `contains`, dan `not_contains`, sehingga pola yang dijangkarkan akan melewatkannya. Selain itu, entri yang dibedakan karena nama dasar duplikat diganti namanya sekali saat peningkatan versi, dari file id buatan akun menjadi tag yang diturunkan dari path.

**File `.strm` berubah bentuk.** Dengan `serve_strm_files`, setiap `.strm` yang disajikan mount berubah isi dan ukuran yang dilaporkan. URL sekarang menunjuk ke entri pustaka, bukan ke tautan satu akun, sehingga ia beralih cadangan dan bertahan setelah perbaikan. Media server akan melihat setiap `.strm` berubah. Dengan `save_strm_files`, file yang sudah ditulis ditulis ulang di tempat dengan nama yang sama saat zurg pertama kali dijalankan, dan media server mengambil URL baru pada pemindaian berikutnya. Bentuk baru ditandatangani dengan rahasia di `data/strm_secret`. Jika file itu tidak bisa ditulis, zurg mencatat peringatan dan tetap berjalan, tetapi tautannya berhenti berfungsi setelah restart berikutnya. Ini layak diperhatikan.

**`load_dumped_torrents` tidak akan memuat `dump/` dari sebelum peningkatan.** Torrent yang di-cache sekarang membawa akun asalnya, dan yang tidak memiliki stempel itu akan dilewati. Cache utama akan diimpor ulang dari akun pada penyegaran berikutnya. `dump/` tidak punya akun di belakangnya, jadi ia akan kosong saat dimuat dengan peringatan di log. Ekspor ulang dari instance yang sedang berjalan jika Anda membutuhkannya.

**Perbaikan memakai jalur yang berbeda saat `restrict_repair_to_cached` dan `only_full_torrent_repair` bernilai false.** Kedua kunci ini tidak berubah jika diatur ke `true`. Jika keduanya mati, yang merupakan default, strategi per-file dan batch digantikan oleh satu kali penambahan ulang yang menyebut file-file yang rusak. Tujuannya sama, tetapi permintaan ke akun berbeda.

**Perubahan kecil lainnya.** `ignore_renames` sekarang juga menentukan nama `.zurgtorrent` di disk (bermigrasi sendiri saat dimuat). `retries_until_failed` sekarang membatasi percobaan ulang fair-usage Real-Debrid, yang sebelumnya dicoba tanpa henti. `auto_analyze_new_torrents: false` dan `ffprobe_binary` yang hilang tidak lagi menghentikan pembersihan cache, yang dulu ikut dilewati bersama analisisnya. Filter ukuran yang mengecualikan volume pertama sebuah arsip sekarang menyembunyikan seluruh arsip, bukan beralih ke volume berikutnya. Aset statis tanpa autentikasi diperluas dari `/static/css/*` menjadi `/static/*`. Tidak ada rute yang sebelumnya dilindungi yang menjadi publik.

## Konfigurasi Windows {#windows-configuration}

Saat menjalankan zurg di Windows, path harus ditulis dengan format yang berbeda:

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Poin penting untuk Windows:**
- Gunakan tanda kutip di sekitar semua path
- Untuk `mount_path`: gunakan huruf drive seperti `P:\` (ditulis sebagai `P:\\` di YAML) atau `P:/`
- Untuk path binary: garis miring `/` berfungsi dan menghindari masalah escape
- Pastikan ekstensi `.exe` disertakan untuk executable

## 1. Dasar-dasar (Setup Dulu) {#1-essentials-setup-first}

Ini adalah hal-hal wajib agar server bisa berjalan.

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `zurg` | string | *(wajib)* | Pengenal versi konfigurasi. Harus diisi `v1`; nilai lain (termasuk jika kunci ini tidak ada) akan menggagalkan pemuatan. |
| `providers` | list | *(wajib)* | Akun debrid dan Usenet kamu, satu entri untuk setiap akun. Lihat [Akun](#accounts) di bawah. Kunci level atas `token`, `download_tokens` dan `strm_link_token` yang ada sebelum `providers` sudah usang (deprecated): kunci itu tetap bisa dimuat, sebagai satu akun Real-Debrid, dan saat startup akan muncul peringatan. Blok `providers` yang sudah mengatur Real-Debrid akan diutamakan dan kunci yang tersisa akan diabaikan. |
| `mount_path` | string | Bergantung OS | Lokasi filesystem tempat mount rclone kamu berada. Zurg memakai ini untuk memberi tahu media server (Plex, Jellyfin, Emby) di mana file berada. Juga dipakai sebagai titik mount saat `rclone_enabled` bernilai true. Defaultnya `/mnt/zurg` (Linux), `/Volumes/Zurg` (macOS), atau `Z:` (Windows). Pengguna Docker sebaiknya mengisi ini dengan `/zurg_mnt/zurg` beserta volume mount `/zurg_mnt:/zurg_mnt:rshared` (lihat [docker.md](../setup/docker.md)). Jika media server melihat mount di lokasi lain, misalnya Plex di Docker dengan mount di `/zurg` sementara zurg me-mount di `/mnt/zurg`, lihat [Server media melihat mount di path lain](#media-server-sees-the-mount-at-another-path). |
| `base_url` | string | `""` | URL zurg kamu yang bisa dijangkau dari luar. URL ini disisipkan ke dalam file STRM agar media server bisa melakukan streaming. Jika tidak diisi, file `.strm` yang disajikan lewat WebDAV memakai alamat yang diminta pembaca ke zurg, dan file yang ditulis ke disk (`save_strm_files`) akan menggunakan `localhost`, yang tidak akan berfungsi dari perangkat lain. Gunakan IP Tailscale, IP LAN, atau domain yang di-reverse-proxy. Contoh: `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### Akun {#accounts}

Setiap entri di `providers` adalah satu akun. Berapa pun jumlahnya bisa berjalan bersamaan — Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link dan Offcloud sekaligus, atau beberapa akun di layanan yang sama.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `type` | string | *(wajib)* | Backend yang digunakan akun: `realdebrid`, `torbox`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`, `nzb`, atau `torbox_nzb` ([Usenet yang di-host TorBox](../providers/torbox-nzb.md)). |
| `name` | string | nilai dari `type` | Membedakan akun ini dari akun lain dengan tipe yang sama. Nama ini dipakai oleh filter `provider`, [direktori per akun](#per-account-directories), path cache, dan dashboard. Nama harus unik di antara entri, dan `e` dicadangkan untuk perutean link STRM. |
| `token` | string | *(wajib)* | Token API atau kunci akun. Token Real-Debrid bisa diambil dari http://real-debrid.com/?id=20475782, token TorBox dari https://torbox.app/settings, dan token AllDebrid dari https://alldebrid.com/apikeys?uid=1kk5i. Tidak dipakai oleh `nzb`, yang melakukan autentikasi lewat `nntp`. Token Real-Debrid juga bisa diberikan lewat variabel lingkungan `TOKEN` atau `RD_TOKEN` untuk membuat config otomatis saat pertama kali dijalankan. |
| `download_tokens` | list | `[]` | **Real-Debrid dan AllDebrid:** token API cadangan untuk layanan yang sama, dipakai saat jatah bandwidth token yang aktif sudah habis. Token ini memakai katalog entri ini, termasuk [katalog lokal](#local-debrid-catalogs), tanpa mengimpor perpustakaan torrent dari akun tambahan. **TorBox:** diterima, tetapi rotasi tidak memetakan ulang ID torrent/file yang spesifik untuk akun; gunakan entri provider terpisah untuk akun yang berbeda. Tidak dipakai oleh NZB. Premiumize, Debrid-Link dan Offcloud memerlukan entri akun terpisah karena ID file yang tersimpan menjadi milik akun yang membuat daftar. |
| `strm_link_token` | string | `""` | Token API terpisah yang menyelesaikan pembacaan yang masuk ke endpoint `/strm/`, sehingga pemutar yang membuka `.strm` tidak menghabiskan token yang dipakai mount live untuk streaming. Jika tidak diatur, akan memakai `token`. **Real-Debrid dan AllDebrid** — dua backend yang merotasi kredensial, sehingga di sinilah memasang lalu lintas `.strm` ke kunci tersendiri memang berarti. Diterima tetapi tidak dipakai pada entri `torbox` dan `nzb`. Premiumize, Debrid-Link dan Offcloud hanya menerima `token` milik akun itu sendiri di sini. |
| `disabled` | bool | `false` | Menyimpan akun di config tanpa memuatnya. Jika semua entri dinonaktifkan, proses memuat akan gagal. |
| `watchlist` | bool | `false` | Menandai akun yang dicoba pertama untuk penambahan torrent baru. Itu mencakup endpoint download-client dan indexer Torznab dari acquisition. Paling banyak satu entri boleh mengaturnya, dan tidak pernah pada entri `nzb` atau `torbox_nzb`. Jika tidak ada yang diatur, akun pertama yang bisa menambahkan torrent akan dipakai. NZB dari acquisition dikirim ke backend Usenet dan tidak pernah ke akun ini. Lihat [Watchlist](#watchlist). |
| `add_torrents` | bool | `true` | Apakah akun ini ditawari torrent baru sama sekali — yang diserahkan ke endpoint download-client, dan yang diambil acquisition dari indexer Torznab. Atur `false` untuk akun arsip, atau akun yang kuotanya sudah terpakai: akun tetap melayani dan membaca perpustakaannya, tetapi tidak pernah ada yang baru ditambahkan ke sana. **Urutan daftar `providers:` adalah urutan akun yang menerima penambahan dicoba**, sehingga kunci ini dan urutan tersebut dibaca bersamaan; akun yang diberi `watchlist: true` dicoba pertama di posisi mana pun. `false` tidak bisa dikombinasikan dengan `watchlist: true` pada entri yang sama. Pada entri `nzb` atau `torbox_nzb`, kunci ini diabaikan dengan peringatan saat startup, karena entri tersebut tidak pernah menerima torrent. Lihat [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). |
| `cached_only` | bool | `false` | **Hanya `torbox_nzb`.** Mengirim setiap NZB dengan `add_only_if_cached` milik TorBox, sehingga TorBox hanya menerima rilis yang sudah dimilikinya. Jika tidak ada, tidak ada yang tersimpan di akun, statusnya tercatat gagal beserta alasannya, dan tetap dihitung sebagai satu dari 60 pengiriman per jam. Jika mati, TorBox mengambil apa pun yang diberikan. Diabaikan dengan peringatan saat startup pada setiap tipe lain; pengambilan torrent memakai [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). Lihat [Usenet yang di-host TorBox](../providers/torbox-nzb.md). |
| `warm_connections` | int | `1` | Berapa koneksi yang tetap dibuka dan sudah melakukan handshake oleh akun ini **ke setiap host yang pernah dipakainya**, agar pembacaan tidak perlu membuka koneksi baru. Dibatasi maksimal 4. `-1` tidak menyimpan koneksi sama sekali. Diabaikan pada entri `nzb`, yang batas minimumnya ada per akun dan diatur di [`nntp.warm_connections`](../guides/usenet.md). Lihat [warm connections](#warm-connections). |
| `library` | block | *(tidak ada)* | Menyimpan katalog akun ini dalam file `.zurgtorrent` lokal, bukan di akun, atau memindahkan rilis yang sudah selesai ke katalog semacam itu. Lihat [Katalog debrid lokal](#local-debrid-catalogs). |
| `nntp` | block | *(wajib untuk `nzb`)* | Kredensial server berita. Wajib untuk tipe `nzb` dan diabaikan oleh tipe lain. |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### Saat akun menolak kuncinya {#when-an-account-refuses-its-key}

Jika layanan menolak kunci suatu akun, akun lain tetap dimuat dan melayani tanpa kunci tersebut. Ini mencakup token Real-Debrid yang dicabut atau salah ketik, kunci AllDebrid yang dihapus, dan akun TorBox paket gratis, yang tidak dapat mencantumkan torrent-nya melalui API sama sekali (lihat [batasan TorBox](../providers/torbox-limits.md#account-limits)). zurg mencatatnya sekali, dengan format `Account <name> refused zurg (<reason>)`, dan kartu akun tersebut di dasbor menampilkan `Refused:` beserta alasannya. `/stats` memuat alasan yang sama sebagai `user_infos[].refused`.

Rilis milik akun tersebut tetap ada di pustaka sebagaimana adanya, tetapi tidak dapat diputar. Tidak ada yang dihapus atau diperbaiki, sehingga media server tidak melihat rilis itu hilang. zurg meminta ulang ke akun tersebut setiap 10 menit. Begitu akun itu menjawab, zurg mendaftarkannya lagi dan mencatat `Account <name> accepts zurg's key again`.

Pengaturan `download_tokens` milik TorBox tidak menyediakan fallback pemutaran lintas akun seperti yang dimungkinkan oleh tautan terkunci RD dan AD. Resolver-nya mengganti kunci API sambil tetap mempertahankan ID torrent/file dari sumber yang ada. Entri provider TorBox yang terpisah menjaga ID dan katalog tiap akun tetap independen. Untuk pustaka lokal, letakkan manifest yang portabel di direktori sumber masing-masing entri.

#### Seeding TorBox {#torbox-seeding}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `tb_seed_torrents` | string | `never` | Apakah torrent yang ditambahkan zurg ke akun TorBox akan di-seed. `never` mematikan seeding untuk setiap penambahan. `auto` menyerahkan pilihannya ke pengaturan seeding di akun TorBox kamu. `always` mengaktifkan seeding untuk setiap penambahan. Berlaku untuk setiap akun TorBox di config, dan untuk penambahan berikutnya begitu nilainya diubah. Nilai lain apa pun membuat zurg tidak bisa mulai. |

```yaml
tb_seed_torrents: never
```

Biarkan di `never` kecuali kamu memang butuh. Opsi ini ada untuk tracker privat yang menghitung rasio kamu. Rilis yang diambil lewat endpoint
[`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see)
sebagai file `.torrent` ditambahkan dengan pengaturan ini, jadi kalau pakai `always` (atau `auto` di akun yang diatur untuk seeding), TorBox akan mengunggahnya kembali ke swarm tracker. Mengimpornya ke Sonarr atau Radarr tidak mengubah hal itu: unduhan yang sudah selesai dan dihapus oleh client tetap tersimpan di akun.

**Torrent yang sedang di-seed menahan salah satu slot aktif paket kamu selama torrent itu masih di-seed.** TorBox menghitung torrent yang sedang di-seed sama seperti torrent yang sedang diunduh. Paketnya mengizinkan 3, 5, atau 10 sekaligus (Essential, Standard, Pro) dan seeding bisa berlangsung sampai 24 jam, 14 hari, atau 30 hari. Begitu semua slot dipakai torrent yang di-seed, grab dan repair baru di akun itu akan macet sampai ada slot yang kosong, baik karena waktu seeding torrent habis maupun karena kamu menghapusnya di TorBox. Seeding juga dihitung sebagai upload untuk batas penggunaan wajar (fair use) TorBox. Dengan `never`, semua ini tidak terjadi, makanya itu jadi default.

`auto` tidak mengirim preferensi seeding apa pun ke TorBox, jadi pengaturan seeding di akun kamu yang berlaku. Di akun yang pengaturannya belum pernah diubah, itu berarti Auto bawaan TorBox. `always` dan `never` menimpa pengaturan akun hanya untuk torrent yang ditambahkan zurg dan membiarkan yang lain di akun tidak berubah.

#### Akun Usenet {#usenet-accounts}

Tipe `nzb` adalah Usenet, bukan layanan debrid: file `.nzb` yang dimasukkan ke direktori `nzbs/` menjadi torrent di perpustakaan, dan pembacaan dipenuhi dengan mengambil artikel dari server berita Anda lalu men-decode-nya saat diperlukan. Hanya satu entri `nzb` yang aktif yang didukung, karena keduanya akan memindai direktori yang sama. Server berita tambahan sebaiknya ditaruh di `nntp.servers` milik entri tersebut, karena keduanya melayani perpustakaan yang sama, bukan salinan kedua. Entri `nzb` di samping entri [`torbox_nzb`](../providers/torbox-nzb.md) juga ditolak dengan alasan yang sama. Jalankan jenis tersebut di instance tersendiri, dengan direktori kerja sendiri.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `host` | string | *(wajib)* | Nama host server berita, misalnya `news.example.com`. |
| `port` | int | `563` dengan TLS, `119` tanpa TLS | Port server berita. |
| `tls` | bool | `false` | Membungkus koneksi dengan TLS. |
| `username` | string | `""` | Username akun. |
| `password` | string | `""` | Password akun. |
| `connections` | int | `8` | Jumlah koneksi bersamaan yang diizinkan untuk akun. Zurg membaca dengan jumlah ini. Satu koneksi hanya membawa sebagian kecil throughput paket, jadi streaming memenuhi seluruh kuota, bukan mengambil satu artikel dalam satu waktu. Melebihi batas paket akan membuat koneksi ditolak, jadi isi dengan angka yang sebenarnya. |
| `pipeline_depth` | int | `4` | Berapa banyak artikel yang diminta zurg sekaligus pada satu koneksi. Batas maksimalnya 8. Atur ke `1` untuk server yang tidak bisa menangani beberapa perintah sekaligus. zurg akan turun ke 1 dengan sendirinya dan memberi peringatan jika batch terus terputus. |
| `warm_connections` | int | `4` | Berapa banyak dari `connections` yang tetap terbuka, menganggur, dan sudah login, sehingga pembacaan tidak perlu menunggu dial. Tidak pernah melebihi `connections`. `-1` tidak menyimpan koneksi sama sekali, cocok untuk paket yang ditagih berdasarkan waktu koneksi atau server yang keberatan dengan klien yang menganggur. Lihat [warm connections](#warm-connections). |
| `socket_receive_buffer_kb` | int | tidak diatur | Mengunci receive buffer kernel tiap koneksi pada sekian KiB. Biarkan tidak diatur. Buffer yang dikunci berarti kernel berhenti melakukan tuning. Di Linux, itu membuat receive window tertahan di sekitar 64 KiB dan memangkas sebagian besar throughput akun pada jaringan yang memiliki latensi. Opsi ini ada untuk kernel yang tidak pernah melakukan tuning atau yang batas atasnya diatur terlalu rendah. |
| `cache_size_mb` | int | `512` | Berapa banyak data artikel yang sudah di-decode disimpan di memori, dihitung untuk semua file yang sedang dibaca, bukan per file. |
| `priority`, `backup`, `backbone` | | | Cara akun ini dipilih bersama akun-akun di bawah `servers`. Artinya sama seperti [di sana](#more-than-one-news-server). |
| `servers` | list | `[]` | Akun berita tambahan sebagai cadangan, artikel per artikel. Lihat [more than one news server](#more-than-one-news-server). |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### Lebih dari satu news server {#more-than-one-news-server}

Retensi bersifat per penyedia: artikel yang sudah habis masa simpannya di satu server sering kali masih tersedia di server lain. Tanpa akun kedua, satu-satunya cara memulihkan artikel yang rusak adalah PAR2, dan itu berarti membaca **seluruh rilis** dari awal. Jadi server kedua membuat perbedaan antara mengunduh satu artikel saja dan membaca ulang semuanya.

Kunci di atas menjelaskan akun pertama. Apa pun di bawah `servers` adalah akun tambahan, dan diurutkan berdasarkan `priority`: akun dengan nomor yang sama berbagi beban, nomor yang lebih tinggi ditanyakan saat akun dengan nomor lebih rendah tidak dapat mengirimkan artikel, dan akun `backup` ditanyakan paling terakhir. Konfigurasi satu server yang sudah ada tetap berfungsi tanpa perubahan.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `name` | string | nilai `host` | Memberi label pada akun di log. |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | Sama seperti di atas. Setiap akun memiliki jatah koneksinya sendiri. Pipelining dan receive buffer diatur per akun karena toleransinya bergantung pada server. |
| `priority` | int | `0` | Siapa yang ditanya lebih dulu, dari yang terendah. Akun dengan prioritas yang sama membentuk satu kelompok: setiap permintaan dikirim ke salah satunya secara acak, dengan bobot berdasarkan jumlah koneksi yang sedang kosong. Jadi, dalam kondisi lalu lintas yang stabil, pembagiannya mengikuti rasio `connections` masing-masing. Akun yang lambat, karena menahan koneksinya lebih lama, akan mendapat permintaan lebih sedikit. Artikel yang tidak dimiliki satu akun akan ditanyakan ke akun lain. Akun yang menerima login tetapi kemudian membiarkan beberapa permintaan berturut-turut kehabisan waktu akan didiamkan selama satu menit, lalu dua menit, sampai maksimal setengah jam, sementara akun lain tetap melayani. Setelah itu, akun tersebut dicoba lagi dengan satu permintaan dalam satu waktu sampai ia merespons. Selama akun itu dijeda, jawaban "artikel tidak ada" dari akun lain tidak dianggap final. Akun yang menolak delapan artikel dari satu rilis secara berturut-turut akan ditanyakan paling akhir untuk sisa rilis tersebut. Kartu traffic di dashboard dan baris log per jam menampilkan porsi tiap akun serta jeda yang sedang berlaku. Pembagian beban ini membutuhkan sedikit lebih banyak login dibanding mengisi satu akun sampai penuh: setiap akun mempertahankan koneksi hangatnya sendiri dan menambahkannya bila perlu, sehingga lonjakan N pembacaan paralel membuka sekitar 2N koneksi di dua akun, bukan N di satu akun. zurg mencatat peringatan saat hal ini dimulai dan satu baris saat akun tersebut kembali merespons. |
| `backup` | bool | `false` | Menandai akun block (kuota berbayar) yang hanya dihubungi setelah semua akun utama memberi jawaban *no such article*, mengirim salinan yang gagal checksum-nya, kehabisan waktu, atau tidak dapat dijangkau. Akun utama yang **sibuk** tidak cukup menjadi alasan: zurg akan menunggu, daripada menghabiskan byte berbayar untuk sesuatu yang bisa dilayani akun tanpa batas. |
| `backbone` | string | `""` | Spool artikel tempat akun ini terhubung. Dua akun dengan backbone yang sama menyimpan artikel yang sama, jadi begitu salah satunya menyatakan tidak memiliki artikel, atau mengirimnya dengan checksum yang gagal, akun yang lain dilewati dan tidak ditanya hal yang sama. |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

Sensus yang memutuskan apakah sebuah rilis perlu diperbaiki akan menanyakan setiap akun sebelum menyatakan sebuah artikel hilang. Dengan begitu, rilis yang berlubang di satu penyedia tidak memicu pembangunan ulang PAR2 jika penyedia lain masih bisa melayaninya.

Sebuah kunci tingkat atas mengatur apa yang ditinggalkan oleh proses perbaikan:

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `par2_patch_cache_mb` | int | `512` | Seberapa besar ruang di `data/par2/` yang boleh ditempati oleh byte hasil rekonstruksi PAR2. Byte ini adalah satu-satunya hal yang tidak bisa diminta ulang dari news server, karena artikel yang membawanya sudah tidak ada. Dengan menyimpannya, restart tidak memaksa pembacaan ulang seluruh rilis hanya untuk memulihkan beberapa megabyte tersebut. Hanya rentang milik artikel yang rusak yang disimpan, yaitu beberapa megabyte per rilis yang rusak. Ketika anggaran terlampaui, rilis utuh dihapus, dimulai dari yang paling lama tidak diakses. Nilai negatif mematikan penyimpanan ini dan membuat hasil perbaikan hanya disimpan di memori selama proses berjalan. |

Dua opsi berikut mengatur biaya memori dari NZB yang sudah di-parse:

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `nzb_segments` | string | `mmap` di Linux/macOS/BSD, `resident` di Windows | Cara daftar artikel dari NZB yang sudah di-parse disimpan. **Membutuhkan restart.** `mmap` menulis daftar ke `data/nzb-index/<id>.bin` dan memetakan berkas itu saat dibutuhkan, sehingga datanya hidup di page cache, bukan di heap zurg. `reparse` melepaskan daftar tersebut setelah rilis stabil dan membaca ulang NZB dari disk saat pembacaan atau perbaikan membutuhkannya, tanpa memakan ruang disk. `resident` menyimpan semua daftar di memori selama proses berjalan. Ini adalah **perilaku sebelumnya**, dan yang dilakukan oleh setiap build sebelumnya. Nilai yang tidak dikenali akan memakai default dan dicatat dalam peringatan saat startup. Mode yang benar-benar aktif selalu dicatat saat startup. |
| `nzb_segments_idle_secs` | int | `120` | Berapa lama daftar artikel sebuah rilis disimpan setelah pembacaan terakhir, pada mode lazy. **Membutuhkan restart.** Pembersihan berjalan setiap 30 detik, jadi 10 adalah jendela terpendek yang bisa dipenuhi, dan itulah batas bawah di Dashboard. Diabaikan pada mode `resident`, yang tidak pernah melepaskan apa pun. `0` memakai default. |

Pertukarannya perlu dijelaskan dengan jelas, karena ini bukan pertukaran memori-untuk-kecepatan yang biasa. Listing, seperti refresh library, pemeriksaan fingerprint, atau *arr yang menanyakan apakah sebuah job sudah stabil, tidak pernah menyentuh artikel di mode mana pun. Nama berkas, ukuran, dan jumlah artikel dijawab langsung dari entri itu sendiri. Yang dibayar mode lazy adalah pembacaan *pertama* dari rilis yang sudah lama tidak disentuh selama `nzb_segments_idle_secs`. Yang dihemat adalah heap yang ditempati daftar artikel pada sisa waktu. Diukur pada rilis 60 berkas dengan 30.000 segmen (Apple M3 Pro):

| | heap per rilis saat stabil | pembacaan pertama rilis yang lama idle | per artikel di jalur baca |
|---|---|---|---|
| `resident` | 1,74 MB (58 B/segmen) | — | 6 ns |
| `reparse` | 21,3 kB (0,71 B/segmen) | 39 ms | 52 ns |
| `mmap` | 16,6 kB (0,55 B/segmen) | 0,27 ms | 63 ns |

Dua pertiga waktu muat ulang `mmap` digunakan untuk checksum atas indeks yang baru dipetakan. Pemetaannya sendiri hanya 0,08 ms. Checksum ini sepadan: tanpanya, satu byte yang rusak di dalam arena akan disajikan sebagai message id yang tidak pernah diposting. News server akan menjawabnya sebagai artikel mati, dan setiap lapisan di atasnya akan membacanya sebagai kerusakan pada rilis.

Pada library nyata, yaitu 2.636 NZB dengan 27,6 juta segmen, binary yang sama dijalankan tiga kali pada korpus yang sama, dalam kondisi idle setelah pemindaian:

| | resident set | live heap | CPU idle | cold open, p50 | indeks di disk |
|---|---|---|---|---|---|
| `resident` | 2.921 MB | 2.677 MB | 23 % | 806 ms | — |
| `reparse` | 1.188 MB | 987 MB | 31 % | 1.018 ms | — |
| `mmap` | **1.135 MB** | **921 MB** | 23 % | **694 ms** | 1.456 MB |

Warm open, throughput streaming, dan waktu startup tidak menunjukkan perbedaan berarti. `mmap` adalah default di mana pun pemetaan memori tersedia, karena unggul di setiap aspek kecuali penggunaan disk. Cold open pun termasuk, sebab memetakan arena yang sudah tertulis cukup satu syscall, sedangkan mem-parse ulang NZB berarti memproses megabyte XML. Biayanya sekitar 55 byte disk per artikel dan satu penulisan tambahan per rilis saat pemindaian. Indeks ditulis ulang setiap kali NZB berubah dan dihapus ketika NZB dihapus. Pilih `reparse` di host yang tidak boleh membuat `data/` membesar. Di Windows tidak ada pemetaan memori. Indeks harus dibaca ke heap, yang berarti memori resident *ditambah* muat ulang, jadi default di sana tetap `resident`, dan `reparse` adalah mode lazy yang layak dipilih.

## 2. Integrasi Media Server {#2-media-server-integration}

Hubungkan zurg ke media server Anda agar pembaruan library, pencocokan metadata, dan pemantauan watchlist berjalan otomatis.

### Premiumize, Debrid-Link dan Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

Backend ini mendukung penelusuran library, pembacaan streaming dan redirect, STRM, penambahan magnet, unggahan `.torrent`, dan penghapusan. Setiap akun juga muncul di direktori `__<name>__` sendiri. Tambahkan akun lewat dashboard atau `zurg setup`; setup tanpa pengawasan menerima `--premiumize-token-file`, `--debridlink-token-file` dan `--offcloud-token-file`, atau `PREMIUMIZE_TOKEN`, `DEBRIDLINK_TOKEN` dan `OFFCLOUD_TOKEN`.

Premiumize memasang transfer yang sudah selesai dan file cloud yang tetap disimpan setelah daftar transfer dibersihkan. Folder bersarang tetap mempertahankan path-nya. Hash yang diberikan lewat zurg disimpan di `data/premiumize/<account>/sources.json` supaya pencocokan antar akun tetap berjalan saat restart atau saat transfer yang selesai dibersihkan. Konten cloud yang diimpor tanpa hash yang tercatat tetap bisa di-stream, tetapi tidak bisa diperbaiki dengan hash atau dicocokkan ke akun lain dengan hash. Menghapus transfer Premiumize lewat zurg juga menghapus file milik transfer tersebut. Kuota penyimpanan cloud dan fair-use tetap menjadi batas milik akun itu sendiri.

Debrid-Link menampilkan daftar seedbox dengan pagination dan mengurai setiap file berdasarkan ID-nya. Endpoint cache-nya yang sudah dihentikan tidak dipakai; penambahan khusus cached hanya bisa memastikan hit dari respons penambahan. Kegagalan karena kuota harian untuk penambahan dan trafik dilaporkan sebagai batas akun. Backend berhenti sementara setelah ditolak karena flood.

Offcloud mengurai file handle lewat endpoint cloud explore. Ukuran file dicek terhadap delivery server, dan metadata torrent yang di-cache memberikan path folder jika bisa dicocokkan dengan jelas. Daftar file yang ambigu dilaporkan sebagai error. Magnet yang format-nya salah ditolak sebelum dikirim.

URL delivery diperbarui saat cache-nya kedaluwarsa atau saat pembacaan membuatnya tidak valid. Jaga URL yang dihasilkan dan akses STRM tetap privat; kuota provider adalah milik akun yang mengirim byte-nya. Ketiga backend ini memakai satu kredensial per entri akun dan tidak berganti-ganti memakai file ID milik akun lain.

### Server media melihat mount di path lain {#media-server-sees-the-mount-at-another-path}

Sebuah scan menyebutkan folder yang berubah, sebagaimana media server melihatnya. zurg membuatnya dari `mount_path`, jadi `/mnt/zurg/movies/<release>`, lalu mengirimkannya ke section library yang folder-nya menjadi awal dari path tersebut. Jika tidak ada folder section yang cocok, misalnya karena server berjalan di dalam container yang melihat mount di lokasi lain, zurg mengambil direktori teratas dari release (`movies`) dan mencari satu folder section yang berakhiran `/movies`, seperti `/zurg/movies`. Scan kemudian dikirim ke section tersebut dengan path yang ditulis ulang menjadi folder section-nya: `/zurg/movies/<release>`. Ini berlaku sama untuk Plex, Jellyfin dan Emby, dan tidak memerlukan pengaturan apa pun.

Jika dua folder section berakhiran direktori yang sama, misalnya `/zurg/movies` dan `/zurg4k/movies`, zurg tidak menebak di antara keduanya. Ia mencatat peringatan yang menyebutkan kedua folder tersebut dan tidak mengirim scan untuk direktori itu. Beri nama folder yang berbeda, atau pasang library di path yang sama di dalam container seperti `mount_path`, yang selalu dicocokkan lebih dulu.

### Integrasi Plex {#plex-integration}

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `plex_server_url` | string | `""` | URL server Plex Anda. Wajib untuk pencocokan dan pemindaian Plex. Daftar tonton hanya membutuhkan `plex_token`. Contoh: `http://localhost:32400`. Login Plex di dashboard akan menulisnya untuk server yang Anda pilih. rex yang dipilih di sana juga ditulis ke `rex_url`; dengan rex sebagai server Plex, zurg tidak menjalankan pencocokan Plex, perbaikan musim, cadangan Plex, atau pembersihan sampah, karena rex tidak menyimpan database Plex dan mengambil informasi tiap judul dari zurg (lihat [plex.md](../guides/plex.md#when-the-plex-server-is-rex)). |
| `plex_token` | string | `""` | Token autentikasi Plex Anda. Wajib dipakai bersama `plex_server_url`. |
| `plex_scan_check_url` | string | nilai dari `plex_server_url` | Server Plex yang ditanyai zurg apakah pemindaian pustaka sedang berjalan sebelum me-restart mount. zurg menunggu selama pemindaian masih berjalan. Mount yang hilang di tengah pemindaian membuat Plex membuang semua yang tidak bisa dilihatnya. Atur ini pada instance yang tidak menjalankan integrasi Plex sendiri. Biasanya satu instance per provider. Mengatur `plex_server_url` di sana juga akan memulai pencocokan Plex. |
| `plex_scan_check_token` | string | nilai dari `plex_token` | Token untuk `plex_scan_check_url`. |
| `plex_match_every_mins` | int | `1440` | Seberapa sering (dalam menit) zurg memindai pustaka Plex Anda untuk mencocokkan torrent dengan item Plex. Ini mengaktifkan fitur seperti menampilkan torrent mana yang sesuai dengan media Plex mana. Minimal 1; `0` akan kembali ke default. Membutuhkan `mount_path` diatur. |
| `plex_watchlist_enabled` | bool | `false` | Ejaan lama dari `watchlist.enabled` (lihat [Watchlist](#watchlist)); tetap didukung. |
| `plex_watchlist_check_every_secs` | int | — | Ejaan lama dari `watchlist.check_every_secs`; tetap didukung jika blok tidak mengatur nilainya. |
| `watchlist_quality` | string | `"best"` | Ejaan lama dari `watchlist.quality`; tetap didukung jika blok tidak mengatur nilainya. |
| `plex_settings_policy` | string | `"guard"` | Seberapa jauh zurg boleh mengoreksi preferensi Plex yang penting untuk mount debrid. Salah satu dari `off` (tidak menyentuh apa pun), `warn` (melaporkan semuanya, tidak mengubah apa pun), `guard` (hanya memperbaiki pengaturan yang nilai salahnya menghilangkan pustaka, sisanya dilaporkan) atau `enforce` (juga memperbaiki pengaturan yang membuat Plex men-decode seluruh file untuk hasil yang tidak dilihat siapa pun). Apa pun yang punya fitur terlihat di baliknya — Skip Intro, Skip Credits, scrubbing pratinjau, gambar chapter, penyeimbang volume, analisis sonik — hanya dilaporkan. Lihat [Pengaturan Plex](../guides/plex.md#recommended-plex-settings). |
| `plex_settings_ignore` | list | — | ID preferensi Plex yang dibiarkan zurg apa adanya, apa pun kebijakannya, dicocokkan tanpa membedakan huruf besar-kecil. Berlaku per pengaturan, bukan per tingkat, sehingga menonaktifkan satu pengaturan tidak membuat pengaturan lain di sebelahnya ikut terlewat. ID yang tidak dikenal zurg akan dilaporkan saat startup dan tidak mengubah apa pun. Sakelar **Let Plex Empty Its Own Trash** di dashboard menulis `autoEmptyTrash` ke daftar ini. Lihat [Tidak memakai satu pengaturan](../guides/plex.md#opting-out-of-one-setting). |

> **Catatan:** Plex paling baik dikonfigurasi lewat alur autentikasi Dashboard (antarmuka web); alur ini menulis `plex_server_url` dan `plex_token` kembali ke `config.yml`. Kunci di atas tetap didukung untuk konfigurasi manual.

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg dapat mengisi [rex](../../rex/with-zurg.md), sebuah media server untuk aplikasi Plex resmi yang membaca setiap file dari zurg.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | URL rex yang membangun library-nya dari zurg ini, misalnya `http://192.168.1.20:32400`. Saat memilih rex di login Plex pada dashboard, nilai ini diatur ke alamat yang digunakan rex untuk mengambil sumber (alamat LAN atau Tailscale-nya, HTTP biasa), dan feed langsung berjalan tanpa perlu restart; atur secara manual jika ingin mengisi rex tanpa login ke Plex. zurg kemudian mengirim library-nya ke rex: setiap file video di direktori yang dikonfigurasi, setiap file audio di direktori yang diatur dengan `rex_music`, dan buku komik di direktori yang diatur dengan `rex_photos`, lengkap dengan path, ukuran, id IMDb, serta detail media yang dibaca ffprobe, setelah library selesai dimuat, setiap `rex_snapshot_every_hours`, dan setiap kali sebuah release ditambahkan, dianalisis, diganti nama, dipindahkan, atau dihapus. rex tidak dapat memutar file sebelum ffprobe menganalisisnya, jadi mengatur `rex_url` akan mengaktifkan `auto_analyze_new_torrents` apa pun nilai key tersebut, dan menganalisis sisa library setelah selesai dimuat lalu setiap hari. Setiap probe membaca dari akun yang memiliki release tersebut, jadi jaga agar direktorinya tetap sempit, dan jangan sertakan filter `tags_*` (dengan filter tersebut, setiap release di akun akan dianalisis) jika Anda tidak ingin library yang tidak pernah Anda tonton membebani trafik Anda. Refresh juga mencari id IMDb setiap release baru melalui `dmm_api_key` sebelum menempatkannya (lihat `dmm_api_key` untuk cara release ditempatkan). Subtitle yang ditulis oleh \*arr atau Bazarr di samping video di dalam `__magic__` ikut dikirim ke rex bersama videonya (lihat [magic.md](../guides/magic.md)). zurg memberi tahu rex di mana membaca file-nya: WebDAV zurg di `http://<address>:<port>/dav`, dengan `username` dan `password` jika diatur. Alamatnya adalah `host` jika berupa satu alamat. Jika tidak, alamatnya adalah alamat tempat koneksi zurg ke rex keluar. Di dalam container, itu adalah alamat container itu sendiri, yang hanya dapat dijangkau rex jika rex berjalan di mesin Linux yang sama. Dengan Docker Desktop di Windows atau macOS, pasang zurg secara native. Di Linux dengan rex di mesin lain, berikan container zurg `network_mode: host`. zurg mencatat `rex reads zurg's files from <url>`, dan memberi peringatan saat rex melaporkan tidak dapat menjangkau alamat tersebut (rex nightly dengan pengecekan). rex yang sedang mati akan dicoba ulang lalu dikirimi seluruh library; tidak ada yang menunggunya. Tidak ada scan Plex yang dikirim selama `plex_server_url` menunjuk ke rex yang sama ini. Setelah setiap snapshot dan setiap sepuluh menit, zurg membaca Fix Match yang dibuat di rex untuk release-release-nya dan menyimpannya sebagai id release tersebut yang diatur secara manual, kecuali Anda sudah mengatur id lain di halaman manage sejak itu; DMM kemudian menempatkan release berdasarkan id tersebut. Untuk memberi direktori library tersendiri di rex, atur [`rex_shows`, `rex_movies`, `rex_music` atau `rex_photos`](#directory-options) pada direktori tersebut. Biarkan `rex_url` kosong jika Anda tidak menjalankan rex. |
| `rex_feed_token` | string | `""` | Hanya untuk rex yang dijalankan dengan `REX_FEED_TOKEN`: token yang sama, yang kemudian dikirim zurg bersama setiap push. Biarkan kosong untuk rex yang dijalankan tanpa token. |
| `rex_source` | string | `"zurg"` | Nama sumber yang dikenal rex untuk zurg ini. Beri setiap zurg yang mengisi rex yang sama nama sendiri. |
| `rex_snapshot_every_hours` | int | `6` | Seberapa sering seluruh library dikirim ulang ke rex, untuk memperbaiki apa pun yang tertinggal akibat push yang terlewat. Nilai default cocok untuk setiap setup. |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### Watchlist

Tambahkan sesuatu ke daftar tonton Plex Anda dan zurg akan mengambilnya. Setiap item baru di daftar tonton dicari di indexer Anda. Indexer Newznab memberikan NZB. NZB itu masuk ke backend Usenet persis seperti pengambilan Sonarr atau pemutaran Stremio. Ketiganya memakai aturan penamaan yang sama sehingga saling menemukan hasil pengambilan satu sama lain dan tidak mengunduh ganda. Indexer Torznab memberikan torrent. Torrent itu hanya ditambahkan ke akun debrid jika akun tersebut sudah menyimpannya di cache. `prefer` menentukan jenis mana yang dicoba lebih dulu di antara rilis dengan resolusi yang sama. Film menjadi satu rilis. Serial diambil per musim, dan paket musim didahulukan daripada episode lepas. Musim yang tidak ada paketnya akan kembali ke episode lepas yang ditemukan pencarian, yaitu rilis terbaik untuk setiap episode. Item baru dihapus dari daftar tonton setelah rilis di baliknya diperiksa, dan hanya jika `remove_after_grab` mengizinkannya. Kegagalan tetap berada di daftar. Pengambilan dicoba lagi setelah 5, 10 dan 15 menit, lalu setelah satu jam, kemudian dengan jeda yang makin panjang. Judul yang gagal selama dua minggu akan ditunda sampai Anda melanjutkannya di halaman acquisition. Lihat [persistence and recovery](../guides/acquisition.md#persistence-and-recovery).

Dibutuhkan `plex_token` dan setidaknya satu indexer. Tanpa daftar sendiri, monitor meminjam daftar milik addon Stremio. Monitor berkomunikasi dengan layanan cloud Plex, jadi `plex_server_url` tidak wajib. NZB memerlukan provider `nzb` atau `torbox_nzb` pada instance yang sama. Torrent memerlukan akun debrid yang menerimanya. Salah satu saja sudah cukup.

Setiap opsi di bawah ada di halaman config pada **Plex Watchlist**, termasuk daftar indexer. Dashboard menulis blok ini, bukan kunci datar lama, dan mematikan monitor di sana juga menghapus `plex_watchlist_enabled`, karena kunci itu ikut digabung ke sakelar. `remove_after_grab` dan `only_new_items` memerlukan restart. Entri `acquisition.sources` dengan `type: plex_watchlist` menggantikan sakelar, `check_every_secs`, `remove_after_grab` dan `only_new_items` pada blok ini, bahkan ketika entri itu dinonaktifkan, jadi atur nilai tersebut pada entri jika Anda punya satu. Jika dibiarkan kosong di sana, nilainya memakai default, bukan nilai di sini.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `enabled` | bool | `false` | Menjalankan monitor. Kunci lama `plex_watchlist_enabled` tetap dihitung. |
| `check_every_secs` | int | `60` | Seberapa sering daftar tonton diperiksa di layanan cloud Plex. |
| `indexers` | list | `[]` | Indexer yang dicari, masing-masing dengan `name`, `url`, `api_key` dan opsional `api_path` serta `type`. `type: torznab` menandai indexer torrent. Jika tidak ada, nilainya `newznab`. Entri tanpa `url` atau tanpa `api_key` tidak dicari. Di `acquisition.indexers`, indexer Torznab yang tidak memakai kunci, seperti Zilean, boleh tidak mengisi `api_key`, dan zurg menyebutkan entri yang tidak dicarinya saat startup. Bentuknya sama dengan `stremio.indexers`, yang dipinjam utuh ketika daftar ini kosong. |
| `prefer` | string | `"usenet"` | Jenis mana yang dicoba lebih dulu ketika sebuah NZB dan torrent dengan resolusi yang sama sama-sama bisa dipakai. Resolusi memutuskan lebih dulu, sehingga torrent 2160p didahulukan sebelum NZB 1080p. `usenet` mencoba NZB lebih dulu, `torrents` mencoba torrent lebih dulu, dan `best` membiarkan peringkat yang memutuskan. Lihat [Newznab dan Torznab](../guides/acquisition.md#newznab-and-torznab). |
| `max_size_gb` | int | `0` | Rilis yang lebih besar dari ini dibuang untuk film dan episode tunggal, dan paket musim yang berisi lebih dari ini per episode. `0` berarti tanpa batas, sehingga `best` bisa mengambil remux full-disc. zurg memeriksa ukuran lagi di dalam NZB itu sendiri, sehingga posting yang ukurannya tidak dinyatakan indexer, atau dinyatakan salah, tetap dibatasi. Torrent yang ukurannya tidak dinyatakan indexer tetap diambil. |
| `max_season_size_gb` | int | `0` | Batas untuk setiap musim yang dimuat sebuah paket musim, per musim yang disebutkan. `0` berarti tanpa batas: paket hanya dibatasi oleh `max_size_gb` per episode, jika itu ditulis, sehingga remux dari musim panjang tetap dihitung. |
| `quality` | string | `"best"` | Rilis mana yang menang: `best` (resolusi dulu, lalu ukuran), `4k`, `1080p`, `720p` (utamakan resolusi itu, lalu kembali ke best) atau `smallest`. Kunci lama `watchlist_quality` tetap dihitung. Hanya satu nilai di sini; hanya `acquisition.quality` yang menerima daftar (lihat [Sumber akuisisi](#acquisition-sources)). |
| `remove_after_grab` | bool | `true` | Menghapus judul dari daftar tonton Plex Anda setelah rilis yang diambil zurg untuknya diperiksa. Judul yang rilisnya sudah ada di pustaka tetap berada di daftar. Plex tidak menyimpan catatan entri yang dihapus, jadi atur `false` jika Anda ingin menyimpan daftar. |
| `only_new_items` | bool | `true` | Eksekusi pertama membiarkan apa pun yang sudah ada di daftar tonton dan hanya mengambil yang ditambahkan setelahnya. `false` juga memproses daftar yang sudah ada. Berlaku sekali per sumber, pada eksekusi pertamanya. |

`exclude_words` tidak punya salinan di blok ini. Untuk menjaga kata seperti `DV` atau `HDR10+` agar tidak ikut diambil dari daftar tonton, tambahkan blok `acquisition:` yang hanya berisi `exclude_words`, atau atur **Exclude Words** di halaman config dashboard, yang menulis blok itu (`POST /config` dengan kunci `acquisition_exclude_words`; `acquisition_prefer_words` untuk `prefer_words`). Semua pengaturan di atas tetap berlaku. Lihat [excluding releases by name](../guides/acquisition.md#excluding-releases-by-name).

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### Sumber akuisisi {#acquisition-sources}

`acquisition.sources` mendaftar layanan yang menjadi tujuan pengambilan zurg, masing-masing di antrean bersama yang dijelaskan di [acquisition sources](../guides/acquisition.md). Pengaturan pencarian (`indexers`, `quality`, `prefer`, `max_size_gb`, `max_season_size_gb`) berada di samping `sources` di blok `acquisition:` dan jatuh kembali ke blok `watchlist:` di atasnya. Hanya `acquisition.quality` yang juga menerima daftar resolusi, seperti `[1080p, 4k]`: setiap film dan episode serial di daftar keinginan DMM kemudian disimpan satu salinan di masing-masing resolusi tersebut, sementara sumber lain mengambil resolusi tertinggi dalam daftar sebagai satu `quality`-nya. Lihat [a copy at each of several resolutions](../guides/acquisition.md#a-copy-at-each-of-several-resolutions).

Blok ini juga menerima `concurrency` (default `8`, `1` sampai `200`), yaitu berapa banyak judul yang dicari, diperiksa, dan ditempatkan sekaligus, dan `indexer_concurrency` (default `3`, `1` sampai `16`), yaitu berapa banyak panggilan yang dilakukan ke satu indexer sekaligus; jaga angka yang terakhir tetap rendah jika kunci indexer dipakai bersama.

`pause_while_streaming` (bool, default `false`) tidak memulai pekerjaan pengambilan baru selama zurg melayani sebuah film atau episode, atau selama sepuluh detik setelah pembacaan terakhir. Pekerjaan yang sudah berjalan tetap selesai. **Perlu restart.** Lihat [pausing downloads while you watch](../guides/acquisition.md#pausing-downloads-while-you-watch).

`best_first` hanya ada di blok `acquisition:` dan defaultnya mati. Jika dihidupkan, grab pertama dari sumber `radarr` atau `sonarr` akan mengikuti urutan preferensi quality profile. Resolusi terbaik yang diizinkan datang lebih dulu. Apa pun yang sama atau di atas cutoff dihitung sebagai cutoff. Saat sebuah rilis gagal, zurg turun ke bawah profile. Jika dimatikan, film mengambil rilis yang diizinkan dan paling murah untuk diperiksa. Serial mengambil yang diberi peringkat pertama oleh `quality`. Upgrade pass kemudian menuju ke cutoff. Rilis terbaik lebih sering berupa set arsip besar, jadi file pertama biasanya tiba lebih lambat. Lihat [taking the profile's best first](../guides/acquisition.md#taking-the-profiles-best-first).

`upgrades` hanya ada di blok `acquisition:` dan defaultnya hidup; `upgrades: false` mematikannya. Film di daftar keinginan DMM yang rilisnya menyatakan resolusi di bawah yang dituju `quality` tetap berada di daftar, dan zurg mengambil rilis yang lebih baik saat tersedia. Salinan lama dihapus jika zurg yang mengambilnya, yaitu torrent dari akun tempat zurg menambahkannya dan NZB dari direktori pantau, dan disimpan jika sudah menjadi milik Anda. Lihat [Daftar keinginan DMM](../guides/acquisition.md#dmm-wanted-list).

`exclude_dv_only` (bool, default `false`) melewati [Dolby Vision releases without an HDR label](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr). Hapus DV dari `exclude_words` untuk mengizinkan hybrid.

`exclude_disc_images` (bool, default `false`) melewati [full discs](../guides/acquisition.md#excluding-full-discs) berdasarkan nama rilis dan memeriksa file yang dipilih setelah grab.

`exclude_words` (list, default kosong) juga ada di sini dan tidak punya fallback dari watchlist. Rilis yang namanya memuat salah satu kata ini tidak akan pernah diambil, dari sumber mana pun. Pencocokan berdasarkan kata utuh dan tidak peka huruf besar-kecil, sehingga `DV` tidak menangkap `DVDRip`. `DV`, `DoVi`, dan `Dolby Vision` dihitung sebagai satu kata, begitu juga `HDR10+` dan `HDR10Plus`. `HDR10` dan `HDR10+` adalah kata yang berbeda. Entri tanpa huruf atau angka ditolak saat startup. Aturan lengkap dan cara kombinasinya dengan profile Radarr dan Sonarr ada di [excluding releases by name](../guides/acquisition.md#excluding-releases-by-name).

`require_words` (list, default kosong) kebalikannya: grab otomatis hanya mengambil rilis yang namanya memuat setidaknya satu kata dari daftar ini, dicocokkan dengan cara yang sama. Untuk remux saja, atur `require_words: [REMUX]`. Ini juga mematikan fallback stream film. **Require Words** di Dashboard mengubahnya mulai dari pencarian berikutnya, tanpa restart. Lihat [requiring words in release names](../guides/acquisition.md#requiring-words-in-release-names).

`prefer_words` (list, default kosong) ada di sampingnya, dicocokkan dengan cara yang sama, juga tanpa fallback dari watchlist. Rilis yang namanya memuat salah satu kata ini, seperti nama release group, diutamakan di antara rilis dengan resolusi yang sama, kata pertama lebih dulu daripada kata kedua. Ini tidak pernah mendahului resolusi, dan jika tidak ada rilis yang memuat salah satu kata, zurg mengambil apa pun yang akan diambilnya tanpa itu. Lihat [preferring releases by name](../guides/acquisition.md#preferring-releases-by-name).

`rank_groups` (bool, default `true`) mengurutkan rilis dalam satu resolusi berdasarkan seberapa bagus biasanya rilis dari release group-nya, mengikuti tier [TRaSH Guides](https://trash-guides.info/): group Tier 01 di depan, group yang oleh TRaSH dicatat berkualitas rendah di belakang. Ini berlaku setelah `prefer_words`, dan untuk Usenet setelah unduhan yang lebih murah, dan tidak pernah menempatkan rilis di depan resolusi yang lebih baik. `check_streams` (bool, default `true`) membaca stream sebuah rilis dan menyingkirkannya jika tidak cocok dengan namanya, misalnya nama HDR di atas gambar 8-bit atau nama audio lossless di atas AC-3 saja. Atur salah satunya ke `false` untuk mematikannya. `rank_groups` tidak berlaku dengan `quality: smallest`, atau untuk sumber `radarr` dan `sonarr`, yang profile-nya sendiri memberi peringkat rilis; `check_streams` berlaku untuk semua sumber. Lihat [ranking releases by group](../guides/acquisition.md#ranking-releases-by-group) dan [releases that are not what their names say](../guides/acquisition.md#releases-that-are-not-what-their-names-say).

`report_history` (bool, default `true`) memberi tahu daftar keinginan DMM apa yang terjadi pada setiap judul yang diinginkan: setiap rilis yang diambil zurg, setiap rilis yang diunduh atau dicoba lalu ditolak beserta alasannya, dan untuk serial, episode yang sudah tayang mana yang dimiliki dan mana yang belum. Yang dikirim adalah nama rilis, ukuran, tanggal posting, hash torrent, dan SHA-256 setiap NZB, bukan nama indexer, tautan, nama akun, atau path. `upload_nzbs` (bool, default `true`) mengirim ke DMM sebuah NZB yang diambil zurg dari salah satu indexer Anda ketika DMM memintanya, dengan semua bagian selain file, artikel, dan kata sandinya dihapus lebih dulu. Lihat [what zurg tells DMM](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title).

`youtube` (default mati) men-stream film di daftar keinginan DMM yang tidak dimiliki indexer mana pun dari unggahan YouTube milik studionya sendiri: `cookies` (file cookie akun yang sudah login, wajib), `ytdlp_binary` (default `yt-dlp`), `js_runtime` (default `node`), `channels` (id channel; default channel studio Filipina) dan `searches_per_hour` (default 20). Dibaca saat startup. Lihat [streaming a film from YouTube](../guides/acquisition.md#streaming-a-film-from-youtube).

Atur `acquisition.max_nzb_age_days` ke jumlah hari positif untuk melewati posting Usenet yang lebih lama dari jendela retensi Anda sebelum mengambilnya. Default (`0`) tidak menetapkan batas. Torrent dan NZB tanpa tanggal posting yang diketahui tetap memenuhi syarat.

`audio_languages` dan `subtitle_languages` (list, default kosong) juga ada di sini dan tidak punya fallback dari watchlist. Sebuah rilis hanya diambil jika memiliki trek audio, atau trek subtitle, dalam salah satu bahasa yang tercantum, yang dibaca dari stream-nya, bukan dari namanya, dan bahasa yang lebih awal dalam daftar didahulukan. Tulis kode ISO 639 (`en`, `eng`, `de`, `ger`), dengan subtag untuk satu dub (`es-419` Latino, `es-ES` Castilian, `pt-BR`, `fr-CA`, `yue` Kanton, `zh-Hant` Tradisional), atau `original` untuk bahasa yang disebut TMDB sebagai bahasa pembuatan judul, yang membutuhkan `dmm_api_key`. `audio_or_subtitles: true` (default false) mengambil rilis yang memiliki salah satu dari audio atau subtitle, bukan keduanya. Secara default, bahasa yang tidak diketahui lolos. Atur `strict_languages: true` untuk mewajibkan kecocokan yang terkonfirmasi di setiap video utama yang diperiksa setelah grab. Jika tidak ada probe video yang bisa dipakai, grab ditolak. Lihat [choosing by audio and subtitle language](../guides/acquisition.md#choosing-by-audio-and-subtitle-language).

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `name` | string | required | Huruf, angka, `_` dan `-`, unik. Mengidentifikasi antrean tersimpan dari sumber, jadi jaga agar tetap stabil. |
| `type` | string | required | `plex_watchlist`, `dmm`, `seerr`, `radarr` atau `sonarr`. `dmm` adalah [Daftar keinginan DMM](../guides/acquisition.md#dmm-wanted-list) Anda, dibaca dengan `dmm_api_key` dan ditambahkan sebagai `dmm-wanted` setiap kali kunci itu diatur; tulis dengan `enabled: false` untuk mematikannya. Paling banyak satu. |
| `enabled` | bool | `false` | Sumber yang dinonaktifkan tetap disimpan di file dan tidak di-poll. `radarr` atau `sonarr` yang dinonaktifkan tetap dibaca, hanya-baca, oleh [duplicate view](../guides/acquisition.md#finding-duplicate-releases) di halaman manage, dan jika `url` serta `api_key`-nya diatur, zurg hanya menanyakan kepadanya bagaimana ia mengimpor dari endpoint download-client zurg, tidak lebih; lihat [checking an \*arr that only uses zurg as its download client](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client). |
| `check_every_secs` | int | `60` | Seberapa sering sumber di-poll. |
| `url` | string | | `seerr`, `radarr` dan `sonarr`: URL dasar HTTP(S) layanan, tanpa kredensial, query, atau fragment. Basis URL dan `/api/v1` di akhir (Seerr) atau `/api/v3` (Radarr, Sonarr) diterima. |
| `api_key` | string | | `seerr`, `radarr` dan `sonarr`: API key layanan. Dikirim sebagai header, tidak pernah di URL, dan disamarkan dari log serta config yang dibagikan. |
| `library_path` | string | `mount_path` + `/__magic__` | Khusus `radarr` dan `sonarr`: tempat \*arr melihat direktori `__magic__` milik zurg, misalnya `/data/zurg/__magic__` untuk container yang me-mount zurg di `/data/zurg`. Folder film atau serial di bawahnya ditempatkan pada path relatif yang sama di dalam `__magic__`; folder di tempat lain dilewati. Harus absolut; path Windows seperti `Z:\__magic__` diterima. zurg juga membandingkannya dengan tempat \*arr melihat folder unduhan dari download client zurg, dan melaporkan tata letak yang membuat impor menjadi salinan; lihat [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `remove_after_grab` | bool | `true` | Khusus `plex_watchlist`; tidak berpengaruh untuk `seerr`, `radarr` dan `sonarr`. |
| `only_new_items` | bool | `true` | Khusus `plex_watchlist`; tidak berpengaruh untuk `seerr`, `radarr` dan `sonarr`, yang item yang diinginkannya selalu merupakan pekerjaan. |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Pemeliharaan Library Plex (hanya host yang sama) {#plex-library-maintenance-same-host-only}

Ini perlu Plex terpasang di mesin yang sama dengan zurg, karena fitur-fitur ini membaca file database-nya secara langsung. `plex_server_url` sering kali berada di host atau container lain, dan tidak ada endpoint HTTP yang bisa menyerahkan file tersebut, jadi fitur ini dijalankan lewat path yang eksplisit dan tetap mati sampai Anda mengaturnya.

zurg hanya **membaca** database ini, lewat handle read-only. Ia tidak pernah menulis ke database dan tidak pernah menghentikan Plex. Satu-satunya file yang dibuat adalah snapshot di `data/plex-backups/` milik zurg sendiri, tidak pernah di direktori Plex.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `plex_database_path` | string | `""` | Path lengkap ke `com.plexapp.plugins.library.db`. Kosong akan mematikan semua fitur di bagian ini. Jika rex adalah server Plex, zurg tidak membuat snapshot dan tidak menjalankan penyapuan sampah, karena rex tidak punya database seperti itu. |
| `plex_sqlite_binary` | string | lokasi instalasi Plex: `/usr/lib/plexmediaserver/Plex SQLite` di Linux, `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite` di macOS, `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` di Windows | Plex menyertakan build SQLite-nya sendiri. `sqlite3` biasa bisa gagal pada database ini, atau bahkan merusaknya. |
| `plex_backups_keep` | int | `5` | Jumlah snapshot yang disimpan. Setiap snapshot sebesar seluruh database. `0` yang eksplisit hanya mengamati dan tidak pernah membuat snapshot. |
| `plex_backups_every_mins` | int | `15` | Jeda minimum antar snapshot, agar zurg yang restart terus-menerus tidak menyalin database setiap kali restart. |
| `plex_trash_sweep_every_mins` | int | tidak diatur (lihat catatan) | Seberapa sering entri Plex yang file-nya sudah hilang dari mount dihapus. Jika tidak diatur, zurg yang memutuskan: penghapusan berjalan setiap 60 menit ketika tidak ada yang lain mengosongkan tempat sampah Plex, dan berhenti ketika Plex masih mengosongkannya sendiri. `0` yang eksplisit mematikan penghapusan oleh zurg dan membiarkan tempat sampah diurus oleh Anda (dasbor menampilkan nilai tidak diatur sebagai kolom **Auto** yang kosong, dan `0` sebagai `0`); nilai negatif mematikan seluruh penyapuan, termasuk perbaikan. `0` **tidak** mengembalikan pengosongan tempat sampah Plex ke Plex, yang diatur lewat `plex_settings_ignore` dan sakelar **Let Plex Empty Its Own Trash** di dasbor. Lihat [Siapa yang mengosongkan tempat sampah](../guides/plex.md#who-empties-the-trash). |
| `plex_trash_sweep_max_items` | int | `50` | Jumlah entri terbanyak yang boleh dihapus dalam satu penyapuan. Jika terlampaui, penyapuan dibatalkan tanpa menghapus apa pun. |
| `plex_trash_sweep_max_percent` | int | `10` | Persentase terbanyak dari pustaka Plex yang boleh dihapus dalam satu penyapuan, dihitung dari jumlah film dan episode, termasuk yang ada di tempat sampah, dan dibulatkan ke atas sehingga pustaka dengan dua item atau lebih boleh kehilangan satu item. Pustaka yang melebihi jatahnya, atau yang seluruh entrinya boleh dihapus (termasuk pustaka dengan satu item), akan mempertahankan semua entrinya pada penyapuan tersebut, sementara pustaka lain tetap diproses. |
| `plex_trash_sweep_min_age_days` | int | `14` | Berapa lama entri mempertahankan ikon tempat sampah merahnya sebelum boleh dihapus oleh penyapuan. Ini adalah nilai cadangan untuk entri yang tidak memiliki vonis dari zurg. Rilis yang diketahui zurg sudah mati permanen akan dihapus tanpa menunggu, dan yang masih dalam perbaikan tetap dipertahankan berapa pun usianya. `0` yang eksplisit berarti dihapus begitu pemeriksaan lain terpenuhi. |

**Mengapa snapshot**, padahal Plex sudah membuat cadangan sendiri setiap malam: bahayanya adalah mount terganggu saat Plex sedang memindai, dan itu bisa mengosongkan pustaka dalam hitungan detik. Cadangan malam hari bisa berusia 24 jam pada saat itu; snapshot yang dibuat tepat sebelum zurg menyentuh mount hanya berusia beberapa detik.

#### Yang tidak akan pernah dihapus oleh trash sweep {#what-the-trash-sweep-will-never-remove}

Sampah Plex bukan daftar hal yang boleh dihapus. Isinya cuma kandidat, dan sebagian besar di antaranya keliru:

- **Item yang masih punya file.** Plex menandai seluruh film sebagai terhapus saat satu versinya hilang, jadi item di sampah sering masih punya versi yang bisa diputar. Sweep justru membuang versi "hantu" itu, dan item keluar dari sampah dengan koleksi, artwork, status tontonan, dan `added_at` yang masih utuh. Jika perbaikan itu gagal karena alasan apa pun, item **dibiarkan saja**. Item tetap ada di perpustakaanmu dengan ikon sampahnya. Item itu tidak pernah dihapus.
- **Show atau season yang episodenya masih ada.** Item ini sama sekali tidak punya file, jadi tidak ada alasan dari mount untuk menghapusnya.
- **Item yang file-nya belum benar-benar dikonfirmasi hilang**, tepat sebelum dihapus.

Penghapusan dilakukan per item, bukan memakai `emptyTrash` bawaan Plex. `emptyTrash` berlaku untuk seluruh section dan akan ikut menghapus semua entri di atas, dan itulah hal yang tidak boleh dilakukan sweep.

#### Library yang tidak ada di mount zurg {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` adalah satu pengaturan untuk seluruh server Plex, jadi mematikannya untuk mount zurg juga berarti setiap library lain di server berhenti mengosongkan trash-nya, termasuk library di disk lokal atau NAS. Sapuan per item tidak bisa mengambil alih itu, karena zurg tidak bisa memastikan apakah sebuah file di disk lain benar-benar sudah hilang.

Jadi setiap kali sapuan menghapus entri (`plex_trash_sweep_every_mins` tidak diisi sementara zurg membiarkan `autoEmptyTrash` mati, atau diisi di atas `0`), setiap pass juga memanggil **Empty Trash** milik Plex untuk setiap library section yang punya sesuatu di trash-nya dan **tidak punya lokasi di, di atas, atau di bawah `mount_path`**. Dengan begitu section tersebut mendapatkan kembali apa yang dilakukan `autoEmptyTrash` untuknya sebelum zurg dipakai. Ini berjalan dengan guard yang sama seperti bagian sapuan lainnya: tidak dijalankan saat Plex sedang melakukan scan (dicek lagi tepat sebelum dijalankan), dan hanya setelah snapshot database. Sebuah section dilewati untuk pass tersebut jika:

- salah satu folder-nya tidak bisa dibaca atau hasilnya kosong, yang biasanya tampak seperti disk yang belum ter-mount;
- sebuah item di trash-nya masih punya file yang bisa dibaca, atau file yang tidak bisa dibaca oleh zurg;
- salah satu folder-nya ada di mount instance zurg lain (ada `version.txt` di atau di atas folder tersebut), yang dilindungi oleh instance itu sendiri.

zurg tidak pernah menghapus item di disk lain satu per satu berdasarkan pengecekan file miliknya. Section **campuran**, yaitu section dengan satu lokasi di mount zurg dan lokasi lain di tempat berbeda, tetap ditangani oleh sapuan per item, sehingga entri-entri-nya di disk lain tetap berada di trash: buatlah library tersendiri untuk disk itu, atau kosongkan trash secara manual. `plex_trash_sweep_max_items`, `plex_trash_sweep_max_percent`, dan `plex_trash_sweep_min_age_days` hanya berlaku untuk sapuan per item; Empty Trash milik Plex mengosongkan seluruh trash section sekaligus dan tidak punya batas umur. zurg membaca setiap folder menurut path yang disimpan Plex, jadi jika Plex berjalan di dalam container yang melihat path lain dibanding zurg, section tersebut dibiarkan. Hanya section film dan TV yang dikosongkan.

#### zurg sudah tahu apakah file itu akan kembali {#zurg-already-knows-whether-it-is-coming-back}

Untuk setiap file yang hilang, pembersihan akan menanyakan status perbaikan milik zurg sendiri sebelum menggunakan timer:

| Keputusan zurg | Pembersihan |
|---|---|
| file masih terbaca (filter menyembunyikannya dari mount) | kembali ke jendela usia |
| rusak, dan perbaikan belum menyerah | **menyimpan entri**, berapa pun lama perbaikannya |
| rusak dengan alasan yang tidak bisa diperbaiki selamanya (infringing, invalid, not allowed, …) | **langsung menghapusnya** — menunggu tidak akan mengembalikannya |
| tidak ada keputusan — torrent sudah keluar sepenuhnya dari akun, atau path tidak dapat diselesaikan | kembali ke jendela usia |

Item dengan beberapa versi dinilai sebagai satu kesatuan: jika satu versi masih dalam perbaikan, seluruh entri disimpan, dan entri baru dianggap mati jika semua versinya mati. Pencarian yang gagal tidak pernah menjadi izin untuk menghapus. Apa pun yang tidak bisa dijamin zurg akan ditangani oleh jendela usia di bawah, persis seperti sebelumnya.

#### Ikon trash adalah status, jadi penghapusan menunggu {#the-trash-icon-is-a-status-so-removal-waits}

Plex punya tiga status, dan hanya status tengah yang terlihat sebagai masalah:

| State | Yang kamu lihat |
|---|---|
| Live | entri normal yang bisa diputar |
| **Trashed** | entri **masih ada di library kamu dan masih dihitung**, abu-abu dengan **ikon sampah merah**, dan tidak bisa diputar |
| Purged | tidak ada apa-apa, entri sudah hilang sepenuhnya dari Plex |

Ikon sampah adalah satu-satunya tanda bahwa konten hilang, dan jika entri dihapus permanen (purge), tanda itu ikut hilang. Item tidak lagi terlihat rusak, dan malah seolah-olah tidak pernah ada. Jadi entri yang tidak ada vonisnya dari zurg dibiarkan saja sampai ia membawa ikon itu selama `plex_trash_sweep_min_age_days`. Masa tunggu ini adalah kesempatanmu untuk melihatnya dan mengambil ulang. Yang masih rusak setelah itu berarti memang sampah yang layak dibersihkan.

Ini juga berfungsi sebagai lapisan pengaman ketiga di bawah batas (caps) dan mount probe. Masalah mount yang sifatnya sementara biasanya sudah selesai jauh sebelum masa tunggu berakhir.

Masa tunggu hanya berlaku untuk **penghapusan**. Perbaikan mengembalikan item yang bisa diputar ke library kamu, jadi perbaikan dilakukan pada sweep berikutnya tanpa menunggu. Menunggu hanya akan membuat item yang sebenarnya berfungsi tetap memakai ikon sampah tanpa alasan.

Tidak ada status ini yang menyentuh file. File sudah hilang dari mount sejak awal, dan itulah penyebab tombstone tadi. Tidak ada yang pernah dihapus dari akun debrid kamu.

#### Kapan ia menolak untuk berjalan {#when-it-refuses-to-run}

- zurg tidak mengelola rclone (`rclone_enabled: false`) — zurg tidak bisa menjamin mount yang bukan miliknya, jadi "file hilang" tidak berarti apa-apa.
- rclone tidak berjalan, atau mount tidak bisa dibaca. Probe membuka dan membaca sebuah file alih-alih memanggil `stat`, karena `stat` dijawab dari cache direktori rclone dan tetap berhasil jauh setelah pembacaan berhenti berfungsi.
- Plex sedang memindai. Pemindaian yang sedang berjalan masih menentukan apa yang hilang.
- Batas akan terlampaui. Ini yang paling penting: **mount yang kosong tetapi masih bisa dibaca lolos dari semua pemeriksaan lain**, dan membuat seluruh pustaka tampak terhapus. Jika melebihi `plex_trash_sweep_max_items`, sapuan dibatalkan seluruhnya dan tidak ada yang dihapus. Pustaka dengan lebih banyak entri yang bisa dihapus daripada bagiannya menurut `plex_trash_sweep_max_percent`, atau dengan semua entrinya bisa dihapus, menyimpan semua entrinya pada sapuan itu sementara pustaka lain tetap disapu. Dalam kedua kasus, log akan mencatatnya.

Sebelum apa pun dihapus, snapshot dibuat terlebih dahulu, dan jika snapshot gagal, sapuan dibatalkan.

> **Cara mematikannya:** atur `plex_trash_sweep_every_mins: 0` (menghapus kuncinya tidak sama: zurg kemudian memutuskan berdasarkan apakah Plex mengosongkan sampahnya sendiri). Mengubahnya memerlukan restart zurg. Ini hanya mematikan penghapusan oleh zurg. Untuk membuat Plex mengosongkan sampahnya sendiri lagi, gunakan sakelar **Let Plex Empty Its Own Trash** di dasbor, atau cantumkan `autoEmptyTrash` di `plex_settings_ignore`.

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

Jalur itu adalah lokasi yang digunakan paket Linux untuk menyimpan database. Di macOS dan Windows, tulis path lengkapnya, karena zurg tidak memperluas `~` atau `%LOCALAPPDATA%`. `plex_sqlite_binary` sudah memakai lokasi instalasi Plex di setiap sistem secara default.

| Plex di | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Tulis path Windows dalam tanda kutip tunggal di YAML agar garis miring terbaliknya tetap seperti yang tertulis.

> **Pengaturan Plex terkait, di luar zurg:** matikan *Settings → Library → Empty trash automatically after every scan* di Plex. Pengaturan ini aktif secara default di Plex dan tidak aman pada mount zurg. Pemindaian yang menemukan mount yang sesaat tidak bisa dibaca akan menghapus pustaka secara permanen, alih-alih memindahkannya ke sampah, tempat pustaka itu akan kembali bersama mount. zurg mematikannya sendiri di bawah kebijakan default `guard`, dan memberitahukannya di dasbor serta log. Jika file Anda berpindah antarfolder pustaka dan Anda membutuhkan pembersihan itu kembali, sakelar **Let Plex Empty Its Own Trash** di halaman konfigurasi akan mengembalikannya ke Plex dengan risiko Anda sendiri.

### Integrasi Lainnya {#other-integrations}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `jellyfin_server_url` | string | `""` | URL server Jellyfin Anda. Mengaktifkan notifikasi penyegaran pustaka saat zurg mendeteksi perubahan. Contoh: `http://localhost:8096` |
| `jellyfin_token` | string | `""` | Token API Jellyfin untuk autentikasi. |
| `emby_server_url` | string | `""` | URL server Emby Anda. Mengaktifkan notifikasi penyegaran pustaka saat zurg mendeteksi perubahan. Contoh: `http://localhost:8096` |
| `emby_token` | string | `""` | Token API Emby untuk autentikasi. |
| `dmm_api_key` | string | `""` | Kunci API DMM Anda, yang ditampilkan [gatekeeper](https://gatekeeper.debridmediamanager.com/) setelah Anda menjadi sponsor. zurg menggunakannya untuk mengisi id IMDb pada rilis yang tidak memilikinya (atau hanya memiliki penanda gagal dari OpenSubtitles), dari bukti yang paling akurat hingga yang paling lemah: judul yang dicarikan rilisnya oleh [acquisition](../guides/acquisition.md) (yang juga menyimpan id TMDB dan TVDB-nya), tag `imdb-tt…` dalam nama rilis (keduanya dibaca bahkan tanpa kunci), pemetaan DMM untuk hash rilis yang persis sama, 500 hash per permintaan, lalu identifikasi DMM atas nama rilis, yaitu yang digunakan halaman pustakanya, 500 nama per permintaan. Rilis Usenet hanya diidentifikasi berdasarkan nama. Rilis yang tidak dapat dinamai DMM tetap memiliki id kosong agar pencocok Plex tetap dapat mengisinya. Id yang diatur sendiri oleh zurg (bukan diatur manual dan bukan dari acquisition) dibandingkan dengan pemetaan DMM untuk hash rilis yang persis sama sekali seminggu, saat mulai dan pada putaran penempatan sepuluh menit, dan diambil jawaban DMM jika DMM menyebut judul yang berbeda dan penempatan DMM menunjukkan jawabannya aman: DMM menyebut judul jawaban dan menempatkannya sebagai dirinya sendiri, dan id lama juga ditempatkan sebagai judul yang sama (id episode sebagai id show-nya), atau nama rilis ditempatkan sebagai jawaban, dengan jenis yang sama seperti id lama, sementara id lama ditempatkan sebagai dirinya sendiri dan keduanya bukan judul dengan nama yang sama selisih setahun. Jika tidak, id dipertahankan, sehingga rilis tidak pernah dipindahkan ke remake, reboot, atau film dengan nama yang sama, dari id show ke id arc, ataupun dari film ke show. Pemetaan DMM menimbang penilaian keep dan trash dari penggunanya, sehingga id yang pada awalnya salah tebak akan dikoreksi begitu DMM mengetahui lebih baik. Rilis yang dicarikan oleh acquisition juga ditanyakan ke DMM hanya berdasarkan namanya: jika DMM menyebutnya sebagai judul yang berbeda dari yang dicarikan, dan keduanya bukan sama-sama film maupun judul dengan nama yang sama, zurg memberi rilis itu id yang disebut DMM dan menempatkannya sebagai judul tersebut. Dengan kunci sponsor, analisis juga meminta DMM untuk detail media yang sudah dibagikan instance zurg lain untuk hash rilis, dan memakainya untuk setiap file yang path dan ukurannya cocok, alih-alih mengunduhnya dengan ffprobe. Hanya dengan kunci sponsor, zurg juga membagikan dan menggunakan ulang probe untuk file Usenet dan anggota arsip. Yang dikirim adalah nama dasar asli, ukuran hasil decode yang persis, detail stream, dan kunci konten. URL pemutaran dan nama kustom tidak disertakan. Kuncinya adalah info hash torrent untuk arsip torrent, atau hash dari Message-ID artikel pertama untuk Usenet. Arsip Usenet menggunakan kunci volume pertama. DMM menyimpan hasil pertama untuk setiap kunci dan ukuran. zurg mengelompokkan hingga 100 probe per permintaan dan mengirim paling banyak enam permintaan per menit. Dengan `rex_url` atau `magic.placement` diatur, zurg juga meminta DMM menempatkan setiap rilis, 100 rilis per permintaan: apakah itu film atau show, id IMDb dan TMDB film atau show (serta id TVDB show), dan musim serta episode TMDB dari setiap video, dengan id TMDB episode dan, jika DMM mengetahuinya, id TVDB-nya (atau id IMDb-nya jika TVDB tidak punya), yang dipakai rex untuk menemukan episode Plex. Torrent Manager menampilkan penempatan setiap rilis, dengan tombol Place again, dan mendaftar rilis yang tidak ditempatkan di bawah filter Unplaced-nya, yang **Hold 5s: Place N Visible Again** gunakan untuk meminta ulang setiap rilis yang tampil dalam satu putaran di latar belakang; sebuah bilah di sana dan di dasbor menghitung rilis yang sudah, belum, dan sedang menunggu ditempatkan selama putaran berjalan. Dengan `rex_url` diatur, zurg mengirim penempatan ke rex bersama setiap file, sehingga rex dapat menata episode sesuai data TMDB alih-alih membaca nomornya dari nama file, dan penyegaran menempatkan rilis yang baru ditambahkan sebelum mengarsipkannya, dalam menit yang sama saat menunggu id-nya; setiap permintaan penempatan ditunggu selama 10 detik, atau 25 milidetik per file untuk rilis besar, agar satu dari ratusan episode tidak terpotong. Saat startup, sisa pustaka ikut ditempatkan, dan setiap sepuluh menit zurg menempatkan apa yang berubah, termasuk rilis baru: rilis yang dicocokkan ke id lain atau diganti namanya oleh akunnya, atau rilis yang berisi file yang tidak ditanyakan ke DMM, termasuk file yang Anda ganti namanya. Rilis yang tidak dapat dinamai DMM, atau video yang tidak dapat diberi nomor, ditanyakan lagi sehari kemudian. Rilis yang videonya berada di dalam arsip ditempatkan berdasarkan anggota arsipnya: sampai parser yang berjalan mendaftar sebuah set arsip, rilis yang tidak menunjukkan video tidak ditanyakan dan tetap memakai penempatannya, dan di Usenet zurg mendaftar set seperti itu di latar belakang, termasuk set yang didaftar parser lama tanpa menamai video. Tanpa kedua set tersebut, tidak ada yang ditempatkan dan kolom penempatan di Torrent Manager menyatakannya. Tanpa kunci ini, atau selama DMM menolaknya, zurg menempatkan setiap rilis sendiri dari namanya: judulnya melalui pencarian judul terbuka DMM, satu pencarian per detik untuk setiap judul, dan musim serta episode show dari nama file (`S01E02`, `1x02`). Ini menemukan lebih sedikit judul dibanding DMM dan menomori episode sesuai nama file, bukan sesuai TMDB, yang berbeda untuk anime dan show panjang. Id IMDb yang Anda atur sebagai External ID sebuah rilis dipakai sebagai judulnya, alih-alih melakukan pencarian. Nama tanpa tahun, episode, atau kualitas untuk mengakhiri judulnya tidak dicarikan, dan nama yang tidak menempatkan apa pun tidak dicari ulang. Kunci yang ditolak dicoba lagi sehari kemudian; setelah DMM menerimanya, DMM menempatkan ulang rilis-rilis tersebut. Snapshot torrent biasa serta pasangan hash dan id IMDb yang ditemukan pencocok Plex tetap dikirim ke DMM dengan atau tanpa kunci ini. Pengiriman itu menyertakan kunci jika sudah diatur. Kunci ini juga membaca [daftar keinginan DMM](../guides/acquisition.md#dmm-wanted-list) Anda dan mengambil apa yang ada di dalamnya, dan ketika tidak ada indexer yang ditulis di mana pun, acquisition mencari di indexer Usenet dan torrent milik DMM sendiri. |

Untuk koleksi film yang nama file videonya memuat tahun yang berbeda-beda dan tidak memiliki penanda episode yang eksplisit, penempatan rex mengidentifikasi setiap film berdasarkan nama filenya sendiri, bukan memberi setiap file id film pertama dari koleksi. Penempatan rilis secara keseluruhan yang sudah ada akan ditinjau ulang oleh putaran penempatan biasa; tidak perlu menghapus atau menambahkan ulang torrent. Tanpa kunci sponsor, setiap film memakai pencarian judul-persis/tahun yang sama seperti film biasa, sehingga film yang tidak muncul dalam hasil pencarian tersebut tetap tidak teridentifikasi dan tidak meminjam id film lain.

Sebuah rip disc Blu-ray utuh yang ditempatkan sebagai satu film (folder `BDMV/STREAM` berisi stream `.m2ts`) dikirim ke rex sebagai film itu satu kali: ketika satu stream memuat setidaknya setengah dari video rilis, sebagaimana `__movies__` mengarsipkannya, stream itu menjadi film dan stream lainnya menjadi extra-nya (`kind: extra`, `extra_type: other`), sehingga rex menampilkan satu film dengan stream tersebut sebagai klip, bukan satu baris untuk setiap stream. Disc yang memecah filmnya menjadi banyak segmen pendek, paket beberapa film, dan film dalam dua atau tiga bagian tetap diproses seperti sebelumnya.

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. Pemutaran & Struktur File {#3-playback--file-structure}

Mengatur file apa saja yang dilihat media server Anda dan bagaimana konten di-stream.

### Mode Streaming {#streaming-mode}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `disable_stream_proxy` | bool | `false` | Jika true, pembacaan **mount** dialihkan ke URL unduh milik akun itu sendiri, bukan diproxy lewat zurg. Klien harus bisa menjangkau provider secara langsung. **URL TorBox memuat API key lengkap: aktifkan hanya untuk klien yang memang boleh Anda beri key tersebut.** Diabaikan untuk byte yang dirakit secara lokal, seperti Usenet. |
| `redirect_providers` | list | `[]` | Pengalihan yang sama, tetapi hanya untuk provider yang tercantum — setiap entri berupa tipe provider (`torbox`, `realdebrid`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`) atau `name` sebuah akun — sementara sisanya tetap diproxy: Real-Debrid menandai akun yang tautannya dibuka dari beberapa alamat sekaligus, sehingga mount bersama bisa memproxy akun itu sambil tetap memberikan tautan TorBox. Tautan TorBox membawa API key akun, jadi klien yang menerima pengalihan akan memegang key tersebut; berikan tautan TorBox hanya kepada klien yang memang boleh menerima key itu. Satu tipe mencakup setiap akun dengan tipe tersebut, dan akun tanpa `name` diberi nama sesuai tipenya, sehingga `[realdebrid]` mengalihkan setiap akun Real-Debrid. `disable_stream_proxy: true` mengalihkan semua provider tanpa kecuali, dan backend yang dilayani secara lokal tidak pernah dialihkan. Seperti `disable_stream_proxy`, opsi ini hanya mengatur pembacaan mount: `.strm` selalu dijawab dengan tautan milik provider itu sendiri, sehingga pustaka yang dilayani melalui file `.strm` tidak mendapat manfaat darinya (lihat [Apa yang dijangkau dan tidak dijangkau oleh `disable_stream_proxy`](#what-disable_stream_proxy-does-and-does-not-reach)). |
| `serve_strm_files` | bool | `false` | Jika true, zurg menyajikan file `.strm` sebagai pengganti file video sebenarnya di mount WebDAV. Jellyfin, Emby dan Kodi membaca file `.strm` untuk mendapatkan URL streaming. Pustaka film dan serial TV Plex sama sekali tidak memutar file `.strm`, jadi biarkan opsi ini mati untuk Plex dan arahkan pustakanya ke file video yang di-mount, idealnya ke `__magic__/__movies__` dan `__magic__/__shows__`, yang [`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) beri nama sesuai yang dikenali Plex. **Penting:** Saat diaktifkan, file video sebenarnya disembunyikan dan digantikan oleh entri `.strm`. |
| `save_strm_files` | bool | `false` | Jika true, zurg menulis file `.strm` ke direktori `strm/` di samping binary zurg. Berguna untuk pengaturan yang menginginkan file STRM persisten di disk (misalnya untuk impor manual ke media server). Menggunakan `base_url` untuk URL di dalam file. Hanya file yang bisa diputar pemutar yang mendapat `.strm`, yaitu video dan audio yang dikenali ditambah apa pun yang disebut `addl_playable_extensions`, sehingga subtitle, poster, NFO dan volume PAR2 tidak ikut tersimpan, dan file yang ditulis build lama di sana akan dihapus pada penelusuran rilis berikutnya. `.strm` yang URL-nya tidak lagi cocok, karena `base_url` berubah atau ditulis oleh build lama, akan ditulis ulang di tempat saat start berikutnya, atau langsung saat `base_url` diubah di dashboard. File yang sudah cocok tidak disentuh, sehingga media server tidak membaca ulang seluruh folder pada setiap pemindaian. |
| `strm_placed_names` | bool | `false` | Bersama `save_strm_files`, `magic.placement` dan `dmm_api_key` milik sponsor, juga simpan `.strm` untuk setiap rilis [file `__magic__` berdasarkan judul](../guides/magic.md#__movies__-and-__shows__-sorted-by-title), dengan nama tempat file itu diurutkan, beserta `.nfo`-nya di sebelahnya: `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` dan `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm` (`__anime__` juga, dengan `magic.anime`). Arahkan pustaka Film Jellyfin atau Emby ke `strm/__magic__/__movies__` dan pustaka Serial ke `strm/__magic__/__shows__`, bukan ke seluruh `strm/`, yang juga berisi setiap rilis di bawah nama aslinya. Setiap `.strm` berisi URL yang sama dengan yang ada pada `.strm` bernama rilis, dan pohonnya mengikuti folder yang sudah diurutkan: judul yang ditempatkan ulang akan berpindah, rilis yang lebih baik mengambil alih nama, dan file yang dihapus lewat mount atau yang rilisnya keluar dari pustaka akan kehilangan `.strm`-nya, sementara folder yang kosong ikut dihapus. Yang tidak ditempatkan apa pun tetap hanya berada di folder bernama rilis, dan file yang disimpan media server di sini (artwork, `.nfo` miliknya sendiri) dibiarkan. Jika dimatikan, atau jika `magic.placement` atau key-nya dihapus, pohon ini dihapus pada start berikutnya. Dua rilis dari satu film atau episode menjadi satu `.strm`, yaitu milik rilis yang lebih baik, seperti pada `__magic__`. |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**Biarkan pembacaan mount tetap diproxy (default) untuk pemutaran debrid bersama.** Real-Debrid melacak IP publik setiap pengunduh; penggunaan satu akun dari banyak IP memicu peringatan berbagi meskipun unduhan berhasil. Pertahankan setiap penggunaan akun tersebut pada satu IP publik, termasuk probe dan konversi dari server, bukan hanya unduhan pemutar. URL unduh TorBox memuat API key lengkap di `?token=`, sehingga pengalihan memberi setiap klien dan akun pengguna bersama akses, termasuk penghapusan; log pemutar dan riwayat browser bisa menyimpannya. Jangan berikan tautan TorBox kepada klien yang tidak tepercaya.

Risiko ini berlaku baik untuk pengalihan mount `disable_stream_proxy: true` maupun pengalihan `/strm/`. Membiarkan `disable_stream_proxy: false` **tidak** membuat pemutaran `.strm` menjadi diproxy atau aman untuk berbagi jarak jauh.

#### Apa yang dijangkau dan tidak dijangkau oleh `disable_stream_proxy` {#what-disable_stream_proxy-does-and-does-not-reach}

Ini mengatur mount. Ini tidak berlaku untuk endpoint `/strm/`, pada backend apa pun:

| Pembacaan datang lewat | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| Mount, proxy aktif (default) | diproxy lewat zurg | diproxy |
| Mount, proxy nonaktif | `302` ke URL akun | diproxy — tidak ada URL untuk dialihkan |
| File `.strm`, pengaturan apa pun | `307` ke URL akun | diproxy |

Sebuah `.strm` dibuka oleh pemutar yang tidak punya sesi dengan zurg, jadi endpoint hanya bisa memberikan URL yang bisa diambil sendiri oleh pemutar. Mengaktifkan proxy tidak mengalihkan lalu lintas itu kembali lewat zurg. Konsekuensinya perlu diketahui: pembacaan yang datang dari file `.strm` tidak mendapat pencatatan penggunaan bandwidth, tidak ada failover ke akun lain di tengah streaming, dan tidak ada deteksi tautan rusak, padahal semua itu didapat pembacaan mount. Jadi, untuk pustaka yang disajikan terutama lewat `.strm`, `disable_stream_proxy` hampir tidak berpengaruh, dalam kondisi apa pun.

`serve_strm_files` dan `disable_stream_proxy` bersifat independen, berbeda dengan yang tertulis di versi lama halaman ini. Sebuah `.strm` disajikan sebagai teks sebelum keputusan streaming apa pun diambil, jadi keduanya bisa diaktifkan bersamaan. Namun dengan `serve_strm_files` aktif, setiap pemutaran datang ke endpoint `/strm/`, yaitu baris di tabel atas tempat `disable_stream_proxy` tidak mengubah apa-apa.

Saat membaca `.strm` yang di-mount, zurg memeriksa nama file yang dihasilkan terlebih dahulu. Misalnya, `Interview.strm` membuka `Interview.mkv` meskipun `Interview 2.mkv` ada di folder yang sama. Tautan lama yang memakai nama file media lengkap atau awalan yang lebih pendek tetap berfungsi selama tautan itu hanya mengidentifikasi satu file. Jika dua file menghasilkan nama tautan yang sama, beri salah satunya nama yang berbeda sebelum membuka tautan.

### Penyaringan & Deteksi File {#file-filtering--detection}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `addl_playable_extensions` | list | `[]` | Ekstensi file yang harus dianggap zurg sebagai media yang bisa diputar, selain format video/audio bawaan. Titik, tanda kutip, dan huruf besar/kecil akan dirapikan oleh dashboard. Tambahkan ekstensi seperti `m3u` atau `cbz` kalau kamu ingin file tersebut terlihat dan bisa dipilih. |
| `force_select_playable_files` | bool | `false` | Kalau true, zurg otomatis memilih semua file yang bisa diputar di dalam torrent, meskipun file tersebut awalnya tidak dipilih. Bekerja untuk ekstensi video bawaan maupun `addl_playable_extensions`. Berguna kalau torrent punya file video yang belum dipilih tapi ingin kamu akses. |
| `delete_torrent_if_extensions_found` | list | `[]` | Kalau ada file dalam torrent yang punya salah satu ekstensi ini, seluruh torrent akan dihapus dari RD. Berguna untuk otomatis menghapus torrent yang berisi konten tidak diinginkan, seperti arsip `.rar` (bukan yang diekstrak oleh RD) atau file `.zipx`. |
| `stream_compressed_archives` | bool | `true` | Menyajikan file yang ada di dalam arsip terkompresi dengan cara mendekodekannya saat dibaca. Decoder menyimpan jendela terbatas di memori. Atur `false` untuk menolak arsip terkompresi seperti yang dilakukan build lama. |

Format bawaan yang bisa diputar adalah `.avi`, `.flv`, `.m2ts`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpg`, `.mpeg`, `.ts`, `.webm`, `.wmv`, `.mp3`, `.flac`, `.m4a`, dan `.m4b`.

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### Metadata & Penamaan {#metadata--naming}

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-----------|
| `retain_folder_name_extension` | bool | `false` | **Sudah usang — akan dihapus.** Jika `true`, nama folder memakai `Name` akun apa adanya, termasuk ekstensinya, bukan `OriginalName` yang sudah dipotong akhiran `.mp4` lalu `.mkv`. Ini hanya berlaku jika `Name` mengandung `OriginalName` sebagai substring; di tempat lain, pemotongan tetap dilakukan. `retain_rd_torrent_name` dicek lebih dulu dan menutupi opsi ini sepenuhnya. |
| `retain_rd_torrent_name` | bool | `false` | **Sudah usang — akan dihapus.** Jika `true`, nama folder adalah `Name` akun (`filename` dari Real-Debrid); jika `false`, nama folder adalah `OriginalName` (`original_filename`), yaitu nama yang dideklarasikan oleh torrent itu sendiri. Ini penting untuk pack dengan satu file yang dipilih: Real-Debrid memangkas `filename` menjadi nama dasar file itu sendiri, sementara `original_filename` tetap nama pack. Jadi **`false` menghasilkan nama pack dan `true` menghasilkan nama file individual**. |
| `ignore_renames` | bool | `false` | Jika `true`, zurg mengabaikan metadata rename di torrent dan memakai nama file asli. Aktifkan ini jika file yang di-rename menyebabkan masalah pencocokan di media server kamu. Tidak usang. |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

Kedua flag usang ini membuat library dikunci berdasarkan `Name`, yang terus ditulis ulang oleh akun di bawah zurg; default-nya mengunci berdasarkan nama yang dideklarasikan torrent, yang tidak diubah oleh akun. Mengaktifkan salah satunya akan mencatat peringatan saat startup, dan pada instance yang melayani Sonarr atau Radarr (blok `sabnzbd:` atau `qbittorrent:`), default adalah satu-satunya nilai yang benar. Access key yang berpindah setelah impor akan membuat rilis hilang. Perilakunya tidak berubah di rilis ini: nama folder siapa pun tidak akan berpindah. `docs/naming.txt` adalah kumpulan lengkap aturan penamaan.

### Penulisan Mount {#mount-writes}

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `dav_allow_rename` | bool | `true` | Jika false, WebDAV MOVE lewat mount akan ditolak dengan 403. Aktif secara default: mengganti nama torrent atau file adalah tujuan utama dari mount yang bisa ditulis, dan itu tidak menghapus apa pun. |

**WebDAV DELETE lewat mount selalu dijalankan — tidak ada key untuk itu.** Ini menghapus file dari library, dan merilis dari setiap akun debrid yang menyimpannya begitu tidak ada yang tersisa. Pahami dulu konsekuensinya sebelum mengarahkan penulis ke mount: rclone meng-flush file yang ditimpa sebagai DELETE lalu PUT, jadi apa pun yang menulis ulang file di tempat (penulis `.nfo`, proses trickplay, rename \*arr, atau `touch` yang nyasar) akan menghapus konten alih-alih menggantinya. Mount juga memakai kredensial rclone sendiri, jadi autentikasi tidak bisa membedakan keduanya. Hanya bagian PUT yang ditolak yang mencegah urutan ini selesai diam-diam. `mount_read_only: true` adalah yang benar-benar mencegah DELETE sampai ke zurg.

Penulisan yang ditolak dijawab dengan **403** dan mencatat config key yang bisa mengizinkannya, jadi klien yang penulisannya berhenti bekerja akan memberi tahu alasannya di `logs/zurg.log`.

Satu efek samping yang perlu diketahui: ketika sebuah program menulis lewat mount FUSE, cache VFS rclone menyimpan salinan yang sudah diubah dan mencoba ulang upload yang ditolak dengan jeda backoff. Mount menampilkan file yang sudah diubah secara lokal sampai entri cache itu dibuang, sementara file di sisi server tidak tersentuh sepanjang waktu itu. `mount_read_only: true` menghindari ini sepenuhnya dengan membuat penulisan gagal di kernel, sebelum rclone menyimpan apa pun ke cache.

```yaml
dav_allow_rename: true
```

Lihat juga `mount_read_only`, yang membuat kernel menolak penulisan sebelum sampai ke zurg.

### Cache daftar direktori {#directory-listing-cache}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `disable_listing_cache` | bool | `false` | Saat true, setiap listing direktori dibuat ulang dari awal pada setiap permintaan. Biarkan mati: saat menyala, `PROPFIND Depth:1` pada `__all__` me-render ulang seluruh library setiap kali diminta — terukur 59 ms untuk 6,120 release, 121 ms untuk 2,636 release Usenet, 148 ms untuk `__magic__/__all__` — dan pemindaian media server meminta listing yang sama berulang-ulang. |

```yaml
disable_listing_cache: false
```

Cache menyimpan hasil render terakhir dari setiap direktori tingkat atas, satu untuk setiap varian mount (`/dav`, `/infuse`, `/http`), dan mengembalikannya sampai library berubah. Yang dihitung sebagai perubahan bukan tebakan: tepatnya kumpulan kejadian yang memang membuat rclone melupakan salinan cache-nya sendiri untuk listing yang sama — release ditambahkan, dihapus, diganti nama, dipindahkan, file rusak atau pulih — dan rclone menyimpan listing tersebut selama **dua belas jam**. Jadi listing yang disajikan dari sini tidak akan pernah lebih lama usianya daripada yang sudah disajikan mount, dan ada batas keras 60 detik di atasnya sebagai pengaman tambahan.

`__magic__/__all__` — mirror, dan satu-satunya listing di namespace yang layak di-cache, karena root di atasnya hanya berisi mirror dan beberapa baris — juga melacak tata letak yang tersimpan, sehingga impor \*arr hanya membatalkan listing itu dan membiarkan render direktori lain tetap utuh. Permintaan `__downloads__` dan `Depth: 0` sama sekali tidak di-cache.

Respons membawa header `X-Zurg-Listing: hit` atau `miss`, supaya instalasi yang sedang berjalan bisa diukur:

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`, direktori yang bisa kamu atur {#__magic__-a-directory-you-can-organise}

Setiap direktori lain adalah filter tersimpan — sebuah rilis ada di `movies` karena cocok dengan filter movies — jadi tidak ada tempat di pustaka untuk *menaruh* sesuatu. `__magic__` adalah pengecualian: `__magic__/__all__` adalah salinan persis dari `__all__`, dan root di sebelahnya milik Anda, dan apa pun bisa dipindahkan dari mirror ke lokasi mana pun di namespace. Sebuah pemindahan menulis ulang satu baris di `data/magic.journal`, yang kemudian dipadatkan ke `data/magic.json`; tidak ada byte yang berpindah, tidak ada torrent yang diganti namanya, dan baris-baris itu diindeks berdasarkan content hash rilis, sehingga perbaikan yang membangun ulang rilis tidak akan menghilangkan catatan di mana Anda menaruh sesuatu. Inilah yang memungkinkan Radarr dan Sonarr mengimpor dengan rename alih-alih dengan copy.

Penjelasan lengkap, termasuk apa yang tetap bertahan setelah perbaikan dan arti setiap penolakan, ada di [docs/magic.md](../guides/magic.md).

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `magic.enabled` | bool | `false` | Melayani `__magic__` sama sekali. Mati secara default: ini adalah pohon yang bisa ditulis, dan sebuah \*arr yang diarahkan ke root folder yang salah bisa menata ulang pustaka. Tanpa ada yang dipindahkan, `__all__` miliknya sendiri terbaca persis seperti `__all__` pustaka. |
| `magic.placement` | bool | `false` | Dengan `dmm_api_key` dari sponsor, memasukkan setiap rilis yang tidak ditangani Sonarr dan Radarr ke `__movies__` dan `__shows__` berdasarkan bagaimana DMM menempatkannya, sebagai penempatan tersendiri, yang membuatnya keluar dari `__all__` (lihat [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Mati secara default, agar alat yang membaca `__all__` tetap menemukan rilisnya. Jika dimatikan lagi, start berikutnya mengembalikan setiap rilis yang diarsipkan zurg dan mencantumkannya kembali di `__all__`; yang ditempatkan oleh \*arr atau klien tetap ada. Perlu restart. |
| `magic.anime` | bool | `false` | Dengan `magic.placement`, memasukkan acara yang ditempatkan DMM sebagai anime (TMDB mencantumkannya sebagai animasi, berbahasa Jepang, dari Jepang) ke `__anime__` alih-alih `__shows__`, sehingga media server dapat menyimpannya dalam pustaka tersendiri (lihat [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Film, termasuk film anime, tetap di `__movies__`. Menyalakan atau mematikannya memindahkan acara tersebut antara `__shows__` dan `__anime__`, dan dengan demikian antara pustaka media server Anda. Jika diatur tanpa `magic.enabled` dan `magic.placement`, opsi ini tidak melakukan apa-apa, dan zurg memberi tahu hal itu saat startup. Perlu restart. |
| `magic.allow_delete` | bool | `false` | Jika true, DELETE pada **file** di bawah `__magic__` juga menghapus kontennya, seperti DELETE pada mount itu sendiri selalu lakukan. Jika mati (default), delete hanya menyembunyikan: entri keluar dari `__magic__` dan tetap ada di `__all__` serta di setiap direktori filter. Folder rilis dan direktori tidak pernah menghapus konten, apa pun nilai opsi ini — Sonarr menghapus folder job setelah setiap impor. Menghapus video atau entri di dalam arsip juga menghapus seluruh rilisnya setelah tidak ada lagi yang di bawah `__magic__` memakai bagian mana pun darinya. |
| `magic.sidecar_max_mb` | int | `32` | File tunggal terbesar selain file video atau audio yang boleh di-`PUT` klien ke `__magic__`. Di atas itu, penulisan ditolak dengan **413**. Media diterima berapa pun ukurannya: ini adalah \*arr yang mengimpor dengan copy, dan menolaknya berarti kehilangan file (lihat di bawah). |
| `magic.sidecar_budget_mb` | int | `2048` | Ukuran terbesar yang boleh tumbuh oleh seluruh pohon sidecar. Di atas itu, penulisan ditolak dengan **507 Insufficient Storage**, yang menjelaskan hal yang tidak dijelaskan 413: menghapus sesuatu membuat permintaan yang sama berhasil. Total diukur dengan menelusuri pohon saat startup, sehingga restart tidak mengembalikan jatah kepada pohon yang sudah penuh, dan diukur ulang sebelum setiap penolakan — pohon ini adalah direktori `data/local` yang sama tempat mount zurg sendiri menulis, sehingga file yang dihapus di sana di belakang zurg tidak boleh terus dihitung. Nol atau negatif memakai default; tidak ada cara untuk meminta tanpa batas. |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` tidak berlaku di sini, begitu pula jalur delete tanpa gerbang pada mount. Keduanya mencakup rute yang mengganti nama dan menghancurkan apa yang dimiliki akun debrid; penulisan di bawah `__magic__` tidak menjangkau akun mana pun. `mount_read_only: true` tetap menimpa semuanya, di tingkat kernel.

Dua hal yang perlu diketahui. Direktori filter sengaja tidak diubah, jadi rilis yang Anda pindahkan di dalam `__magic__` tetap ada di `recent` dan `movies` dengan nama aslinya — arahkan media server ke `__magic__` **atau** ke filter, jangan ke keduanya. Dan apa pun yang benar-benar baru ditulis ke mount (sebuah `.nfo`, subtitle, poster) akan masuk ke `data/local` milik zurg sendiri dan digabungkan ke dalam daftar, itulah sebabnya sidecar di sebelah sebuah rilis berfungsi begitu saja.

#### File sidecar, dan untuk apa dua batas itu {#sidecar-files-and-what-the-two-caps-are-for}

Mount terpasang adalah union yang upstream pertamanya adalah `data/local`, jadi saat sebuah program membuat file baru di mount, rclone menulisnya ke sana dan zurg tidak pernah dimintai. Tidak ada batas apa pun untuk pohon itu — kecuali [`union_writable: server`](#rclone-settings) membalik urutan union, dan dalam kasus itu pembuatan file sampai ke zurg sebagai `PUT` dan ditolak di luar `__magic__`, serta dibatasi oleh dua batas di dalamnya, kecuali untuk media. File video atau audio yang lebih besar dari `sidecar_max_mb` diterima dan tidak dihitung ke `sidecar_budget_mb`, sedangkan file yang lebih kecil hanya harus muat di anggaran tersebut: rclone sudah memberi tahu \*arr bahwa salinan berhasil, sehingga unggahan yang ditolak tetap berada di write cache, hilang setelah restart, dan \*arr menghapus tautan episodenya. Salinan dari file yang dimiliki library akan diubah kembali menjadi penempatan dalam hitungan menit jika ukurannya lebih besar dari `sidecar_max_mb`, dengan [beberapa pengecualian](../guides/magic.md#copies-an-arr-made-instead-of-moving), seperti pada urutan default; [pemeriksaan disk](cli.md#zurg-doctor) dari `zurg doctor` memberi peringatan untuk kasus lainnya.

Dengan urutan default, kedua batas itu ditujukan untuk jenis klien lain: klien yang me-mount `/dav` secara langsung, tanpa union di depannya. Klien tersebut mengirim `PUT` ke zurg, dan zurg menulis isi body ke `data/local/__magic__/<path>` — direktori yang sama yang disajikan oleh union — sehingga kedua tampilan menunjukkan satu direktori, bukan dua. Tanpa batas, itu menjadi penyimpanan file umum yang dapat diakses melalui WebDAV, dan itulah yang dicegah oleh `sidecar_max_mb` dan `sidecar_budget_mb` untuk semua selain media.

Dua aturan mengikuti dari apa itu `__magic__`, dan keduanya adalah penolakan yang mungkin dilihat klien:

- **Mirror adalah milik library.** `__magic__/__all__` dan folder rilis yang berada langsung di dalamnya dihitung secara otomatis, sehingga `MOVE`, `MKCOL` atau `DELETE` yang ditujukan ke salah satunya akan mendapat **403**: baris di sana akan menjadi alamat kedua untuk rilis yang sudah memiliki alamat. Lebih dalam dari itu adalah folder milik rilis, tempat penulisan sama biasanya seperti di mana pun — di sanalah \*arr menaruh `.nfo` di sebelah file yang diimpornya.
- **Tidak boleh menimpa apa pun yang dijawab library.** Folder rilis, entri di dalamnya, dan path tempat sebuah move telah menempatkan sesuatu, semuanya dirender dari library, sehingga `PUT` atau `MOVE` dari file asli ke salah satu dari itu akan mendapat **403**. Termasuk nama di dalam folder rilis yang tidak dimiliki rilis tersebut: daftar isi folder adalah milik rilis, jadi file yang diletakkan di antara entrinya tidak akan tercantum oleh siapa pun.
- **Penempatan tidak pernah menghancurkan file asli.** Memindahkan sesuatu yang dimiliki library ke path yang sudah ditempati sidecar akan ditolak, bukan menimpanya, bahkan dengan `Overwrite: T`. Hal yang sama berlaku untuk direktori berisi file asli yang dipindahkan ke arah sebaliknya: direktori itu tidak boleh di-rename ke path yang dijawab library, karena file-filenya kemudian berada di folder yang hanya mencantumkan rilis dan tidak ada yang lain.

`DELETE` pada sidecar benar-benar menghapusnya, dan ini satu-satunya tempat di `__magic__` di mana penghapusan bukan tombstone: tombstone menyembunyikan entri yang masih dimiliki library di tempat lain, sedangkan byte sidecar hanya ada di `data/local` dan tidak di tempat lain.

#### Halaman `__magic__` {#the-__magic__-page}

Halaman dashboard punya halaman sendiri untuk namespace ini, di `/magic/`, yang ditautkan dari quick links dashboard setiap kali `__magic__` dikonfigurasi atau disajikan. Di sinilah tabelnya terlihat, dan ini satu-satunya tempat dua dari status-status tersebut bisa dijangkau.

Halaman ini melaporkan berapa banyak baris yang tersimpan (placement, tombstone, dan direktori, dihitung terpisah), berapa ruang yang dipakai journal dan snapshot di disk, berapa dari `sidecar_budget_mb` yang sedang dipakai pohon sidecar, dan ukuran seluruh `data/local`. Angka terakhir inilah yang perlu diawasi: klien yang menyalin, bukan memindahkan, akan menaruh byte-nya di sana, jadi kalau `data/local` terus membengkak sampai gigabyte, berarti ada sesuatu yang mengimpor dengan cara yang salah. Baris-baris dikelompokkan per release. Tabel yang sangat besar akan dipotong di halaman dan halaman akan menyebutkan berapa banyak yang terpotong; angka-angka di atasnya selalu dihitung dari seluruh tabel.

Daftar baris tersimpan hanya menampilkan seribu baris pertama, dan setiap \*arr meninggalkan tombstone setiap kali melakukan impor, jadi di perpustakaan yang tertata sebagian besar baris berada di luar batas itu. Kotak pencarian di halaman baris tersimpan dan baris menggantung bisa menemukan satu release berdasarkan nama, berdasarkan path di mount, atau berdasarkan hash-nya, lalu menampilkan setiap baris yang tersimpan tentangnya beserta tombol-tombolnya. `data/magic.json` bukan jalan pintas untuk itu: zurg menuliskannya dari memori saat berhenti, jadi baris yang dihapus dari sana secara manual selagi zurg berjalan akan kembali.

Ada tiga tombol, dan ketiganya menjalankan satu operasi yang sama, yaitu sebuah baris berhenti ada:

- **Reset** sebuah placement, dan file atau folder akan kembali ke tempat yang ditetapkan library.
- **Unhide** sebuah tombstone, dan entri tersebut kembali terdaftar di `__magic__`. Tidak ada yang dihancurkan untuk menyembunyikannya. Release di `__all__` yang tidak pernah muncul di `__magic__/__all__` memiliki tombstone release. Baris dikunci berdasarkan hash release, jadi release yang keluar dari akun lalu kembali tetap mempertahankan tombstone-nya; untuk menghapusnya, hapus dulu release itu di zurg (halaman manage, sebuah `DELETE`, `magic.allow_delete`). Cari releasenya dan unhide baris tersebut.
- **Delete** sebuah baris **menggantung**, yaitu baris yang release-nya, atau file di dalam release-nya, tidak lagi ada di library. Baris seperti itu tidak menghasilkan apa-apa, sehingga tidak bisa didaftar, dipindahkan, atau dihapus lewat mount, dan baris itu dipertahankan alih-alih dibuang karena perbaikan yang memulihkan release juga memulihkan tempat yang Anda tetapkan. Sampai halaman ini ada, tidak ada cara untuk membersihkannya; **Clear all dangling rows** menyapunya sekaligus.

Sidecar juga didaftar, dan yang **tidak lagi dipertanggungjawabkan oleh apa pun** didaftar terpisah dari yang lain dan dihitung. Itu adalah padanan baris menggantung untuk sidecar: sebuah `.nfo` atau poster yang ditulis di samping release yang sudah keluar dari library, atau di dalam folder yang placement-nya sudah dilupakan. File-file itu tetap disajikan, karena file nyata adalah hal terakhir yang diselesaikan sebuah path `__magic__`, dan tidak ada yang di atasnya lagi mengklaim nama tersebut; jadi yang hilang hanyalah alasan file itu dibuat. zurg tidak pernah menyapu sidecar semacam itu: file yang tertinggal di samping release yang sudah dihapus tetap milik Anda, dan perbaikan yang membawa release kembali akan mempertanggungjawabkan folder itu lagi. Direktori yang Anda buat sendiri untuk sidecar, lewat mount dan bukan lewat zurg, juga tampil seperti ini di sini, karena cara itu juga tidak meninggalkan baris apa pun.

Menghapus sidecar dari halaman ini benar-benar menghapus file-nya, sama seperti `DELETE` lewat mount. Setiap tombol mengubah apa yang di-cache mount untuk path yang terlibat, karena mount menyimpan daftar direktori selama dua belas jam dengan polling dimatikan.

Jika endpoint SABnzbd aktif, halaman ini juga mendaftar job yang pernah diterimanya: id yang dikenal klien untuk tiap job, kategorinya, apakah release-nya sudah sampai di library, dan folder yang akan diimpor setelah itu. Sonarr dan Radarr menghapus job mereka sendiri. Job berstatus Failed atau Stuck yang tidak akan pernah dihapus oleh keduanya bisa dibersihkan dari halaman ini. Itu terjadi ketika zurg tidak lagi menjadi download client mereka. Lihat [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side).

Blok `magic:` dan `sabnzbd:` keduanya bisa diedit penuh dari [halaman config](#sabnzbd-the-download-client-sonarr-and-radarr-see), dan keduanya bertuliskan **Restart Required**, yang memang berarti harfiah: rute yang melayani `__magic__` dan endpoint SABnzbd didaftarkan sekali, saat startup, dari nilai-nilai ini. Mengaktifkan salah satunya menuliskannya ke `config.yml` dan tidak mengubah apa pun pada run yang sedang menjawab; halaman `__magic__` juga menyatakan hal itu, alih-alih menampilkan namespace kosong.

### `sabnzbd`, download client yang dilihat Sonarr dan Radarr {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg dapat menjawab Sonarr dan Radarr seolah-olah dirinya SABnzbd. Mereka menyerahkan sebuah NZB, zurg menuliskan file itu ke `nzbs/` untuk backend Usenet, dan setelah rilisnya masuk ke library, job melaporkan **Completed** dengan folder job di bawah `__magic__/__all__` untuk diimpor. Tidak ada yang diunduh untuk diimpor: *arr mengganti nama file di dalam mount, yang berupa sebuah baris di tabel `__magic__`.

Fitur ini butuh dua bagian agar berguna: provider `nzb` atau `torbox_nzb` untuk membaca NZB, dan `magic.enabled` sebagai tempat impor. Fitur ini nonaktif sampai diminta. Panduan pengaturan lengkap, termasuk apa yang perlu diisi di *arr, ada di [docs/sabnzbd.md](../guides/sonarr-radarr.md).

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `sabnzbd.enabled` | bool | `false` | Mendaftarkan endpoint di `/api` dan `/sabnzbd/api`. Saat nonaktif, kedua route tersebut tidak ada. |
| `sabnzbd.api_key` | string | dibuat otomatis | Satu-satunya gerbang untuk endpoint ini. Hanya panggilan `version` dan `auth`, yang tidak membuka informasi privat, yang dijawab tanpa kunci ini. Sonarr dan Radarr tidak mengirim basic auth, jadi route ini berada di luar basic auth dan kunci inilah yang menggantikannya. Jika dibiarkan kosong saat blok diaktifkan, zurg membuat kunci dan menyimpannya di `data/sabnzbd-apikey` agar tetap ada setelah restart. Kunci tidak pernah dicatat di log. Bacalah dari file tersebut. |
| `sabnzbd.cors_origins` | list | tidak ada | Ekstensi browser yang diizinkan membaca jawaban endpoint, sebagai origin yang persis sama: `chrome-extension://<id>` atau `moz-extension://<uuid>`. Untuk NZB Unity, yang memanggil endpoint dari origin ekstensinya sendiri. Situs web, `*`, dan wildcard diabaikan dengan peringatan saat startup. Panggilan mana yang memerlukan kunci API tidak berubah. Lihat [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity). |
| `sabnzbd.categories` | list | `[tv, movies]` | Kategori yang dilaporkan ke klien. Semuanya mengarah ke direktori yang sama, jadi opsi ini hanya ada agar klien tidak memberi peringatan tentang kategori yang tidak ditemukan. Tambahkan saja kategori yang Anda atur di *arr. `*` selalu ikut dilaporkan. |
| `sabnzbd.history_limit` | int | `60` | Jumlah entri riwayat yang dibaca Sonarr dan Radarr. zurg menahan job yang sudah selesai melewati batas ini di antrean sampai ada slot kosong, yaitu saat klien menghapus salah satu entri atau saat ada entri yang sudah sepuluh menit tidak dihapus sementara job lain menunggu. Samakan dengan `DownloadClientHistoryLimit` di klien jika Anda menaikkannya. `0` memakai default mereka, yaitu 60. |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | Direktori selesai yang dilaporkan ke klien. Path ini harus berupa path yang **dilihat *arr**, yang tidak sama dengan path zurg sendiri jika *arr berjalan di container yang memasang library di lokasi lain. Path ini juga harus berada di volume yang sama dengan root folder, kalau tidak setiap impor akan menjadi salinan. Lihat [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `sabnzbd.import_dropped_nzbs` | bool | aktif untuk setiap *arr di bawah `acquisition.sources` | Menyerahkan NZB yang Anda salin sendiri ke `nzbs/` ke Sonarr jika itu acara TV, atau ke Radarr jika itu film, sehingga NZB tersebut diimpor tanpa Manual Import. Jika tidak diatur, opsi ini aktif untuk Sonarr saat sumber Sonarr dikonfigurasi (diaktifkan, atau dimatikan tetapi URL dan kunci API-nya diisi), dan berlaku sama untuk Radarr. `true` mengaktifkannya untuk keduanya, `false` mematikannya. NZB yang sudah ada di `nzbs/` saat opsi ini pertama kali aktif akan dibiarkan, dan zurg tidak pernah menghapus NZB yang Anda salin sendiri. Lihat [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand). |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

Kunci API adalah seluruh autentikasi, jadi perlakukan endpoint ini sebagaimana Anda memperlakukan bagian lain di port zurg: gunakan di jaringan tepercaya, atau letakkan di belakang sesuatu yang melindunginya. Basic auth tidak bisa dipakai untuk endpoint ini. Klien tidak pernah mengirimkannya, dan respons 401 akan ditampilkan kepada pengguna sebagai "unable to connect", bukan sebagai kegagalan autentikasi.

### `qbittorrent`, download client torrent yang dilihat Sonarr dan Radarr {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

Zurg dapat menjawab Sonarr dan Radarr seolah-olah dirinya adalah qBittorrent. Mereka memberikan magnet atau `.torrent` dan zurg menambahkan info hash tersebut ke akun debrid. Setelah rilis masuk ke library, torrent melaporkan **finished** dengan folder di bawah `__magic__/__all__` untuk diimpor. Tidak ada yang diunduh untuk diimpor. \*arr mengganti nama file di dalam mount dan itu berupa baris di tabel `__magic__`.

Dua bagian membuat fitur ini berguna. Akun yang bisa menambahkan torrent membaca magnet, dan `magic.enabled` memberi \*arr tempat untuk mengimpor. Fitur ini nonaktif sampai diminta. Setup lengkap, termasuk apa yang harus diisi di \*arr, ada di [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md).

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | Daftarkan endpoint di `/api/v2` dan `/qbittorrent/api/v2`. Selama nonaktif, kedua rute tidak ada. |
| `qbittorrent.api_key` | string | dibuat otomatis | Gerbang untuk endpoint, di samping `username` dan `password` dashboard jika diatur. Klien mengirimkannya sebagai bearer token saat kolom **API Key** mereka diisi, dan menerimanya sebagai password pada `auth/login` saat tidak diisi. Jika dibiarkan kosong dengan blok diaktifkan, zurg membuat satu dan menyimpannya di `data/qbittorrent-apikey` agar tetap ada setelah restart. Kunci tidak pernah dicatat ke log; bacalah dari file tersebut. |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | Kategori yang dilaporkan ke klien, yaitu dua yang dibawa \*arr secara bawaan. Semuanya mengarah ke direktori yang sama, jadi opsi ini hanya ada agar klien tidak memberi peringatan tentang kategori yang tidak bisa ditemukan. |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | Save path yang dilaporkan ke klien, dan induk dari setiap folder tempat mereka mengimpor. Path ini harus sama dengan yang dilihat **\*arr**, yang berbeda dari path zurg sendiri jika \*arr berjalan di container yang memasang library di lokasi lain. Path ini harus berada di volume yang sama dengan root folder, jika tidak setiap impor menjadi salinan; lihat [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). Atur `sabnzbd.complete_dir` ke nilai yang sama jika Anda menjalankan kedua endpoint. |
| `qbittorrent.cached_only` | bool | `true` | Terima grab hanya ke akun yang sudah memiliki konten, dan tolak di dalam proses add jika tidak, yaitu satu-satunya penolakan yang ditindaklanjuti Sonarr dan Radarr. `false` memungkinkan grab yang belum di-cache untuk diunduh. Jika tidak diatur sementara `download_timeout_mins` ditulis, mengikuti aturan lama: `0` berarti cached-only dan nilai lain berarti mengunduh. Lihat [Timeouts and cached-only mode](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode). |
| `qbittorrent.download_timeout_mins` | int | `15` | Hanya dengan `cached_only: false`. Berapa lama grab boleh berjalan tanpa pergerakan (tidak ada perubahan tahap dan tidak ada kenaikan progres) sebelum akun tersebut ditinggalkan dan akun berikutnya yang menerima torrent dicoba. Angka negatif tidak pernah menyerah. |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

Lima belas menit adalah angka yang diukur, bukan yang dipilih. AllDebrid menaruh job yang sehat di antrean sendiri dengan semua penghitung nol sebelum memindahkan satu byte pun. Dua dari dua percobaan menunggu di sana selama 580 dan 622 detik. Hasil capture ada di [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md).

Akun mana yang menerima sebuah grab ditentukan oleh [`add_torrents`](#accounts) dan urutan daftar `providers:`. Grab yang timeout atau yang ditinggalkan oleh sebuah akun akan dihapus dari akun tersebut sebelum akun berikutnya dicoba. Hanya instance yang ditambahkan sendiri oleh zurg untuk grab tersebut dan tidak pernah selesai yang menjadi kandidat. Tidak ada hal lain yang dijawab endpoint ini yang menghapus apa pun dari akun debrid.

Endpoint memeriksa setiap panggilan dengan sendirinya. API key membukanya, begitu juga `username` dan `password` dashboard jika diatur, atau sesi yang dimulai dengan login memakai salah satunya. Perlakukan endpoint ini sama seperti sisa port zurg. Letakkan di jaringan tepercaya atau di belakang sesuatu yang tepercaya. Prompt basic-auth bawaan zurg tidak berada di depannya, karena klien membaca 401 sebagai kegagalan autentikasi permanen dan tidak pernah mencoba lagi.

### `arr`, Radarr dan Sonarr yang menjadi tujuan permintaan Seerr {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg bisa menjawab Seerr sebagai Radarr dan Sonarr minimal, di `/arr/radarr`, `/arr/radarr-4k`, `/arr/sonarr` dan `/arr/sonarr-4k`. Permintaan yang dikirim Seerr akan masuk antrean untuk diambil, dengan profil kualitas dari server atau dari permintaan. Ini bisa berjalan bersama sumber `type: seerr` atau sebagai penggantinya. Cara pengaturannya ada di [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr).

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `arr.enabled` | bool | `false` | Mendaftarkan `/arr/*`. Saat nonaktif, tidak ada route yang dibuat. |
| `arr.api_key` | string | dibuat otomatis | Satu-satunya gerbang untuk endpoint, sama seperti `sabnzbd` dan `qbittorrent`. Jika dikosongkan, zurg membuat kunci sendiri dan menyimpannya di `data/arr-apikey`. Kuncinya sendiri tidak pernah dicatat di log. |
| `arr.on_delete` | string | `unwatch` | Apa yang dilakukan saat media dihapus di Seerr. `unwatch` menghentikan zurg mengambil judul tersebut dan membiarkan apa yang sudah ditempatkannya. Nilai lain belum diterima. |
| `arr.import_from_seerr` | object | tidak ada | `url` dan `api_key` dari Seerr yang permintaan terbuka dan sudah disetujuinya akan dimasukkan ke antrean sekali, saat pertama kali dijalankan, dan, tanpa `dmm_api_key`, ID TMDB serta episode serial akan dicari di Seerr tersebut selama nilai ini diatur. |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### Addon `stremio` {#the-stremio-addon}

zurg bisa berfungsi sebagai addon Stremio yang mencari di indexer Newznab milikmu sendiri dan memutar lewat backend Usenet. Dibutuhkan akun NZB, `nzb` atau [`torbox_nzb`](../providers/torbox-nzb.md), dan minimal satu indexer. Dengan `torbox_nzb`, rilis yang sudah ada di TorBox akan mulai dalam batas tunggu addon jika tidak ada postingan NZB lain yang sedang menunggu; rilis yang belum ter-cache harus selesai diunduh di TorBox dulu, dan itu biasanya lebih lama dari yang mau ditunggu pemutar. Dengan `cached_only: true`, rilis seperti itu akan ditolak. Fitur ini nonaktif sampai diminta. Cara pengaturan dan apa yang terjadi saat memutar dijelaskan di [stremio.md](../guides/stremio.md).

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `stremio.enabled` | bool | `false` | Mendaftarkan rute addon di bawah `/stremio/`. Saat nonaktif, rute ini menjawab 404. |
| `stremio.token` | string | dibuat otomatis | Segmen path yang menjaga setiap rute addon. Ini adalah seluruh otorisasinya. Jika dikosongkan, zurg akan membuatnya sendiri dan menyimpannya di `data/stremio-token`. |
| `stremio.indexers` | list | `[]` | Endpoint Newznab yang akan dicari. Setiap entri memiliki `name`, `url`, `api_key`, dan `api_path` (opsional). Entri dengan `type: torznab` akan dilewati, karena addon ini hanya memutar Usenet. |
| `stremio.max_results` | int | `10` | Jumlah rilis yang disimpan untuk setiap resolusi setelah pengurutan. Batasnya berlaku per resolusi. Setiap tingkat menyimpan sebaran dari rilis terbesar sampai yang terkecil. `0` memakai default. |
| `stremio.search_limit` | int | `100` | Jumlah rilis yang diminta dari setiap indexer per pencarian. Semua batas lain memilih dari hasil yang diminta ini, jadi ini adalah batas atas untuk keseluruhan jawaban. `0` memakai default. |
| `stremio.max_size_gb` | int | `0` | Membuang rilis yang lebih besar dari nilai ini sebelum pengurutan, untuk pemutar yang tidak sanggup memutar remux. `0`, yang menjadi default, tidak membuang apa pun. Rilis tanpa ukuran yang tercantum tetap disimpan. |
| `stremio.cache_hours` | int | `24` | Lama jawaban lengkap berisi lima hasil atau lebih disajikan dari `data/stremio-cache` sebelum indexer ditanya lagi. Jawaban yang lebih sedikit disimpan lebih singkat. Jawaban kosong tidak pernah disimpan. `0` memakai default. |

### `mcp`, endpoint untuk agen AI {#mcp-the-endpoint-for-ai-agents}

zurg dapat menjawab agen AI melalui Model Context Protocol di `/mcp`: membaca pustaka, mencari tahu mengapa sebuah rilis tidak bisa diputar, lalu memperbaikinya. Fitur ini mati sampai diminta dan berada di balik `username` dan `password`. Blok ini dibaca saat startup. Untuk menghubungkan klien, daftar toolset, dan hal-hal yang perlu dikonfirmasi, lihat [mcp.md](mcp.md).

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `mcp.enabled` | bool | `false` | Melayani `/mcp`. Saat mati, endpoint ini membalas 404. |
| `mcp.toolsets` | list | `[library, releases, repair]` | [Kelompok tool](mcp.md#toolsets) yang ditawarkan. `all` mengambil semua kelompok dan nama yang diawali `-` akan mengeluarkannya, misalnya `[all, -config, -system]`. Nama yang tidak dikenal diabaikan dengan peringatan saat startup. |
| `mcp.read_only` | bool | `false` | Menyembunyikan setiap tool yang mengubah sesuatu, apa pun isi `toolsets`. |
| `mcp.allow_unauthenticated` | bool | `false` | Melayani `/mcp` tanpa `username` yang diatur. Tanpa opsi ini zurg menolak, karena tool-tool ini bisa menghapus rilis dan siapa pun yang bisa menjangkau port dapat memanggilnya. |
| `mcp.allow_lifecycle` | bool | `false` | Menawarkan tool yang menghentikan zurg, mengendalikan service-nya, atau me-restart mount. |
| `mcp.page_limit` | int | `50` | Jumlah item yang dikembalikan sebuah daftar jika pemanggil tidak menyebut batas. Batas maksimalnya 500. |
| `mcp.max_result_kb` | int | `256` | Ukuran terbesar satu hasil. Halaman yang lebih panjang akan dipangkas dan menyatakan bahwa ia dipangkas. |
| `mcp.session_timeout_mins` | int | `30` | Menutup sesi yang menganggur selama ini. Angka negatif membuat sesi bertahan sampai zurg berhenti. |

```yaml
mcp:
  enabled: true
```

### Analisis Media {#media-analysis}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `auto_analyze_new_torrents` | bool | `false` | Jika true, zurg otomatis menjalankan ffprobe pada setiap torrent baru yang ditambahkan untuk mengambil metadata media (resolusi, codec, durasi, track audio/subtitle). Metadata ini dipakai oleh filter direktori berbasis tag seperti `zurg_4k`, `zurg_aud_eng`, dan tingkat durasi. Matikan jika kamu tidak memakai filter berbasis tag atau ingin mengurangi penggunaan CPU saat ada penambahan baru. Selalu aktif selama `rex_url` diisi. |
| `ffprobe_binary` | string | `"ffprobe"` | Path ke executable ffprobe. Hanya perlu diisi jika ffprobe tidak ada di PATH sistem kamu. Dipakai untuk analisis media. |
| `analysis_workers` | int | `1` | Berapa banyak release yang diproses ffprobe sekaligus dalam satu pass analisis semua: tombol Analyze & Tag Library di dashboard dan, jika `rex_url` diisi, pass yang memproses release yang belum pernah diproses. Setiap worker menyimpan hasil probe sebuah release di memori dan, pada Usenet, melakukan pembacaan dari news server, jadi lebih banyak worker membuat pustaka besar selesai lebih cepat tetapi memakai lebih banyak memori dan koneksi. Nilai nol atau kurang adalah default. Jika `dmm_api_key` diisi, sebuah pass juga meminta hasil probe yang tersimpan dari DMM, dengan batas satu release setiap 3 detik, apa pun nilai di sini. |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. Kesehatan & Perbaikan (Otomatisasi) {#4-health--repairs-automation}

Bagian "pasang dan lupakan". Mengatur cara zurg menjaga kesehatan library kamu dengan mendeteksi dan memperbaiki torrent yang rusak secara otomatis.

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `enable_repair` | bool | `true` | Mengaktifkan perbaikan torrent otomatis. Jika tidak diatur, berarti aktif. Saat sebuah torrent menjadi tidak tersedia (misalnya dihapus dari cache RD), zurg akan mencoba mencari dan menambahkan pengganti. Di AllDebrid, zurg juga memulai ulang magnet yang gagal karena alasan yang bisa diperbaiki dengan percobaan kedua, seperti tidak ada peer atau error tracker, alih-alih membiarkannya gagal. **Penting:** Hanya satu instance zurg yang sebaiknya mengaktifkan repair agar tidak terjadi konflik. Jika opsi ini dan `delete_error_torrents` sama-sama nonaktif, zurg membiarkan torrent yang gagal tetap di akun seperti apa adanya dan hanya mencatatnya di log. |
| `repair_every_mins` | int | `60` | Seberapa sering (dalam menit) zurg memindai torrent rusak yang perlu diperbaiki. Nilai yang lebih kecil mendeteksi masalah lebih cepat, tetapi menambah pemakaian API. |
| `repair_timeout_mins` | int | `30` | Waktu maksimum (dalam menit) untuk menunggu operasi perbaikan selesai. Jika perbaikan memakan waktu lebih lama dari ini, torrent ditandai rusak dan dilewati hingga siklus perbaikan berikutnya. |
| `stalled_download_mins` | int | `10` | Waktu minimum (dalam menit) sebelum torrent yang sedang diunduh dianggap macet. Ambang batas sebenarnya adalah `max(GB_downloaded, stalled_download_mins)`, jadi unduhan besar otomatis mendapat waktu lebih lama. Naikkan nilai ini untuk torrent yang lambat atau sedikit seeder (misalnya tracker publik) yang membutuhkan waktu lebih lama untuk selesai. |
| `restrict_repair_to_cached` | bool | `false` | Jika true, zurg hanya memakai torrent yang sudah ada di cache Real-Debrid untuk perbaikan. Ini membuat perbaikan lebih cepat (tanpa menunggu unduhan), tetapi bisa gagal jika tidak ada alternatif yang sudah di-cache. Jika false, zurg dapat menambahkan torrent yang belum di-cache dan perlu waktu untuk diunduh. |
| `only_full_torrent_repair` | bool | `false` | Jika true, perbaikan memasukkan ulang seluruh torrent dengan pilihan file aslinya, atau menyerah. Jika langkah pertama ini gagal, torrent langsung ditandai rusak dan melewati strategi arsip serta per-file yang seharusnya menyusul. |
| `check_for_changes_every_secs` | int | `15` | Seberapa sering (dalam detik) zurg melakukan polling ke Real-Debrid untuk mendeteksi perubahan library (torrent baru, torrent yang dihapus, perubahan status). Nilai yang lebih kecil membuat media server kamu lebih cepat diperbarui, tetapi menambah jumlah panggilan API. |
| `library_resync_every_mins` | int | `10` | Seberapa sering pemeriksaan perubahan dibangun ulang dari daftar lengkap, bukan dari probe ringan. Ini adalah jaring pengaman yang menangkap perbedaan yang mungkin terlewat oleh probe. Ini bukan seberapa sering zurg melakukan polling. Real-Debrid memakai jalurnya sendiri dan mengabaikan opsi ini. |
| `library_detail` | string | `resident` | `resident` menyimpan detail file di memori. `lazy` melepas detail yang sedang tidak dipakai. `auto` hanya melepas detail yang tidak dipakai saat tekanan memori berlangsung terus-menerus. Semua provider memakai kebijakan instance-wide ini. Perlu restart. Lihat [Detail library](#library-detail). |
| `library_detail_idle_secs` | int | `300` | Waktu minimum tanpa pembacaan detail sebelum `lazy` atau `auto` boleh melepas sebuah tabel. Pembersihan berjalan setiap 30 detik. Diabaikan oleh `resident`; nilai nol atau tidak valid memakai 300. Perlu restart. |
| `downloads_every_mins` | int | `720` | Seberapa sering (dalam menit) zurg mengambil ulang unduhan RD kamu (tautan unrestricted dan tautan file locker) lalu memasangnya. Ini adalah unduhan non-torrent dari RD. |
| `delete_error_torrents` | bool | `false` | Jika true, zurg otomatis menghapus torrent di RD yang berada dalam status error (misalnya torrent mati yang tidak bisa diunduh). Ini menjaga library RD kamu tetap bersih, tetapi torrent tersebut dihapus permanen. Di AllDebrid, magnet yang gagal dan bisa diperbaiki dengan percobaan kedua akan dimulai ulang, bukan dihapus, bahkan saat repair nonaktif, dan hanya dihapus jika memulai ulang itu tidak membantu. Torrent Real-Debrid yang error tetapi masih punya tautan untuk setiap file yang dipilih akan tetap disimpan dan ditambahkan ke library saat tautannya diputar, dan hanya dihapus jika tautannya tidak bisa diputar. |
| `on_library_update` | string | `""` | Perintah shell yang dijalankan setiap kali zurg mendeteksi perubahan library. Setiap path direktori yang berubah diteruskan sebagai argumen. Biasanya dipakai untuk memicu pemindaian library Plex/Jellyfin pada folder tertentu agar pembaruan lebih cepat. Perintah ini dijalankan di `/bin/sh` (path berada di `"$@"`), dan di PowerShell pada Windows (path berada di `$args`, lihat [Windows](../setup/windows.md#running-a-script-when-the-library-changes)). |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### Memperbaiki lintas akun {#repairing-across-accounts}

Setiap strategi repair lain menambahkan kembali sebuah release ke akun asalnya, dan itu bentuk yang tepat selama akun tersebut masih bisa menyediakan kontennya. Bentuk itu salah untuk satu kasus.

Layanan-layanan ini punya cache yang terpisah-pisah. Sebuah release yang sudah dihapus Real-Debrid, atau yang ditolak hanya karena nama filenya, bisa saja masih ada di cache AllDebrid sekarang, dengan info hash yang sama. Release-nya tidak rusak. Yang bermasalah hanya akunnya.

Jadi ketika sebuah release sudah ditolak oleh setiap akun yang memilikinya, zurg menawarkannya ke akun-akun yang sudah kamu konfigurasi tapi belum punya release itu, sesuai urutan kemunculannya di blok `providers`. Akun pertama yang ternyata sudah punya release itu akan mengambilnya, zurg lalu mendaftarkan akun tersebut, dan release itu mendapat salinan kedua seperti release multi-akun pada umumnya: punya file id dan link sendiri, serta failover baca antara kedua akun. Status verdict pada entri akan hilang dengan sendirinya begitu ada salinan yang bisa diperbaiki.

Tidak ada setting untuk ini. Menambahkan akun kedua sudah merupakan keputusannya. zurg sudah mendaftarkan akun itu, menyajikan konten darinya, dan mengalihkan pembacaan ke sana saat gagal. Menanyakan akun itu soal release yang tidak bisa diproduksi akun pertama juga bagian dari pengaturan yang sama. Fitur ini mengikuti `enable_repair` seperti repair lainnya.

Tombol repair pada sebuah release juga melakukan ini, dengan urutan yang benar: pertama mencoba ulang di akun yang memegang release itu, persis seperti sebelumnya, dan baru menawarkan release itu ke akun lain kalau percobaan tersebut gagal. Ini satu-satunya jalur yang tetap jalan walaupun sweep repair dimatikan sepenuhnya.

Yang mencegah ini menjadi loop penambahan adalah bentuk penawarannya, bukan sebuah saklar:

- **Sebuah akun hanya pernah diberi konten yang sudah dimilikinya.** Penawaran berupa add yang akan ditarik dan dihapus lagi kecuali akun itu menyelesaikannya dalam lima belas detik. Akun yang harus mengambil release dari swarm dibiarkan persis seperti saat ditemukan, tanpa memakai kuota transfer sedikit pun. Ini repair, bukan download ulang. `restrict_repair_to_cached` tidak mengontrol ini dan tidak pernah dibaca di sini: key itu mengatur repair akun atas salinannya sendiri, sedangkan jalur ini hanya mau cache, apa pun nilai key itu.
- **Hanya release yang tidak bisa disajikan oleh apa pun.** Release yang masih berfungsi tidak pernah disalin, begitu juga release yang belum selesai ditangani repair.
- **Akun yang menolak akan semakin jarang ditanya.** Jeda setelah penolakan dimulai dari satu hari dan dua kali lipat setiap kali ditolak lagi, sampai sekitar dua minggu. Release yang hanya sedang tidak ada di cache minggu ini akan ditemukan lagi dalam beberapa hari; yang sudah hilang selamanya cukup ditanyakan dua minggu sekali. Tanpa peluruhan ini, mode always-on berarti setiap release mati di setiap akun akan ditambahkan tiap hari, selamanya.
- **Paling banyak sepuluh release per sweep**, jadi sweep pertama setelah menambahkan akun kedua akan memproses tumpukan backlog selama berjam-jam, bukan sekaligus dalam satu lonjakan.

Akun yang sudah punya salinan release itu tidak pernah ditawari instance kedua, seburuk apa pun salinan yang dimilikinya. Strategi repair sendiri yang mengurus akun itu, dan di Real-Debrid add duplikat tidak pernah benar-benar mengunduh. Release yang key-nya bukan info hash bittorrent, yaitu cara backend Usenet mengenali release miliknya sendiri, tidak pernah ditawarkan ke mana pun.

Ini satu-satunya tempat zurg menambahkan sesuatu ke akun yang kontennya kedaluwarsa tanpa diminta. Repair tidak akan menambahkan ulang release ke akun seperti itu sesuai timer, karena mengambil ulang konten yang sengaja dihapus layanannya adalah pola yang oleh layanan-layanan tersebut disebut penyalahgunaan. Penawaran dari cache bukan hal itu: tidak ada yang diambil, tidak ada kuota yang terpakai, dan konten yang diklaim sudah ada di cache layanan karena ada pihak lain yang menaruhnya di sana.

### Detail library {#library-detail}

**`library_detail: resident` tetap menjadi default.** Pilih mode dan waktu idle di halaman konfigurasi dashboard atau di `config.yml`. Kedua pengaturan baru berlaku setelah zurg di-restart. Menyimpannya tidak akan mengubah sebagian library yang sedang berjalan. Kebijakan ini berlaku untuk setiap provider dalam satu instance.

| Mode | Perilaku | Kompromi |
|---|---|---|
| `resident` | Menyimpan detail file setiap release di memori. | Akses lebih mudah diprediksi karena tidak ada pemuatan ulang detail; pemakaian memori paling tinggi. |
| `lazy` | Melepas detail setelah `library_detail_idle_secs` tidak digunakan. | Mengurangi memori saat idle meskipun RAM masih banyak; mengakses detail yang sudah dilepas butuh pemuatan ulang. |
| `auto` | Menyimpan detail selama memori masih cukup, dan melepas tabel idle tertua saat tekanan memori berlangsung terus-menerus. | Menyesuaikan diri dengan kondisi runtime; menambah pemantauan tekanan dan waktu muat ulang yang kurang bisa diprediksi. |

Nama, ukuran, rename, dan visibilitas tetap tersedia untuk listing di semua mode. Saat file dibuka atau diperbaiki, detail yang sudah dilepas akan dibangun ulang sesuai kebutuhan. `auto` tidak langsung memuat ulang seluruh library saat tekanan memori berakhir. Detail akan kembali seiring digunakan dan tetap resident sampai tekanan dan jendela idle memungkinkan pelepasan lagi.

#### Deteksi tekanan otomatis {#automatic-pressure-detection}

`auto` mengambil sampel setiap 30 detik. Dua pembacaan yang berjarak minimal 30 detik dan berada di atas atau sama dengan **90%** dari anggaran yang diukur akan memulai eviction, dalam kelompok maksimal **128 idle tables** per sapuan. Eviction terus berjalan sampai pemakaian mencapai **80%** atau kurang, lalu berhenti sejenak minimal satu menit sebelum mempertimbangkan episode baru. Lonjakan sesaat tidak memicu eviction. Jendela idle yang sudah dikonfigurasi selalu berlaku.

Pembacaan paling ketat yang tersedia menentukan keputusan:

- **Memori host:** total dikurangi memori yang tersedia, termasuk perkiraan OS tentang cache yang bisa dibebaskan. Cache filesystem yang penuh saja bukan berarti RAM kekurangan.
- **Container Linux dan batas layanan:** `memory.max` dan `memory.high` cgroup v2, atau `memory.limit_in_bytes` v1, beserta pemakaian masing-masing leluhur yang terlihat. Cache file dingin dihitung sebagai diskon. Batas container dibaca ulang saat runtime; namespace cgroup privat dapat menyembunyikan batas di atas root yang terlihat.
- **Anggaran runtime eksplisit:** `memory_limit_mb` yang positif, dalam MiB, dibandingkan dengan memori yang dikelola Go. `GOMEMLIMIT`, jika diatur, lebih diutamakan; `GOMEMLIMIT=off` menonaktifkan sinyal khusus ini. Tekanan dari host dan container tetap berlaku. Batas Go otomatis yang diturunkan dari cache Usenet diabaikan karena naik seiring heap yang aktif dan tidak mengukur RAM yang tersedia.

Tidak perlu anggaran tambahan untuk mengaktifkan `auto`:

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

Tanpa pengukuran yang bisa dipakai, eviction otomatis berhenti sementara. Ini adalah optimasi memori yang bertahap, **bukan batas memori yang keras**: file yang aktif, perubahan yang belum disimpan, snapshot pemulihan, dan cache lain bisa mendominasi memori, dan lonjakan alokasi mendadak bisa lebih cepat dari sapuan. `memory_limit_mb` tetap menjadi batas collector yang lunak; mengaturnya di bawah data yang aktif dapat menyebabkan garbage collection berlebihan.

#### Integritas data dan biaya {#data-integrity-and-cost}

Eviction menyimpan **snapshot pemulihan terkompresi** di samping dump `data/*.zurgtorrent` yang sudah ada. Reload dari disk harus sama dengan snapshot itu. Jika dump hilang, rusak, atau diganti, zurg memulihkan snapshot dan tetap menyimpan rilis di memori, lalu mencoba menyimpan data hasil pemulihan lagi. `auto` juga mencoba ulang tabel kotor yang idle saat tekanan memori sudah berakhir, dengan pass penyimpanan terpisah yang dibatasi. Penulisan file dan perubahan state langsung memulihkan kepemilikan, termasuk penulisan lewat pointer yang dipegang stream saat eviction. Penyimpanan yang gagal membiarkan perubahan tetap di memori dan kotor. Penulisan yang saling tumpang tindih tidak diakui oleh save yang lebih lama. Perubahan baru aman dari exit proses kalau save-nya berhasil.

Diukur di Apple Silicon Mac dengan Go 1.26.4, memakai 500 rilis per bentuk lewat jalur konversi dan persistensi, termasuk snapshot pemulihan:

| Bentuk | Byte resident/entri | Byte lazy/entri | Pengurangan | Rata-rata rebuild |
|---|---:|---:|---:|---:|
| Film Real-Debrid, 3 file | 3,662 | 2,845 | 22% | 88 µs |
| Season pack Real-Debrid, 24 file | 15,670 | 7,366 | 53% | 371 µs |
| TorBox, 2 file | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid, 1 file | 2,580 | 2,516 | 2% | 55 µs |
| Set RAR, 7 volume | 5,343 | 3,303 | 38% | 109 µs |

Ini adalah angka heap yang tertahan per rilis, bukan RSS seluruh proses. Rebuild membaca file lokal yang baru ditulis; storage yang cold atau remote bisa lebih lama. Pilih `lazy` untuk reklamasi idle yang konsisten, atau `auto` untuk reklamasi hanya saat tekanan memori. Pakai `resident` kalau akses yang bisa diprediksi lebih penting daripada RAM. Rilis kecil hemat sedikit saja, dan snapshot pemulihan memang sengaja memakai memori untuk melindungi data. Angka-angka ini menggambarkan entri yang di-evict pada `lazy` maupun `auto`; mode otomatis bisa menyimpan lebih banyak entri pada waktu tertentu.

## 5. Jaringan & Konektivitas (Teknis) {#5-network--connectivity-technical}

Pengaturan infrastruktur yang mengatur bagaimana zurg melakukan bind, autentikasi, dan terhubung ke jaringan.

### Server Binding

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `host` | string | `"[::]"` | Antarmuka jaringan yang dipakai. `[::]` mendengarkan di semua antarmuka (IPv4 dan IPv6). Pakai `0.0.0.0` untuk IPv4 saja, atau IP tertentu untuk membatasi akses ke satu antarmuka. |
| `port` | string | `"9999"` | Port tempat zurg mendengarkan. Variabel environment `PORT` akan menimpa nilai ini jika diatur, yang berguna untuk deployment dalam container. |

```yaml
host: "[::]"
port: 9999
```

### Koneksi hangat {#warm-connections}

Membuka koneksi ke layanan debrid itu mahal, sedangkan memakainya hampir gratis. Diukur dari host live pada 2026-08-29, koneksi baru ke host unduhan Real-Debrid memakan satu round trip TCP lalu 68–85 ms untuk TLS handshake sebelum satu byte file pun diminta. Transport HTTP zurg tidak membuka apa pun sampai sebuah read memintanya, dan koneksi yang tidak terpakai akan ditutup lagi setelah 90 detik. Pada perpustakaan yang tidak sibuk, read yang datang setelah masa sepi harus menanggung biaya itu di jalur penonton.

Warm floor memindahkan biaya itu dari jalur tersebut: setiap akun menyimpan sejumlah koneksi yang sudah di-dial dan di-handshake sebelum diminta, sehingga transport sudah punya satu koneksi siap saat read datang.

| Opsi | Tipe | Default | Keterangan |
|------|------|---------|------------|
| `warm_connections` | int | *(tidak diset)* | Batas minimum untuk setiap akun yang tidak menentukan nilainya sendiri. Jika tidak diset, setiap backend memakai default-nya: 1 per host untuk akun debrid, 4 per akun untuk akun news. `-1` mematikan warming di semua akun. `warm_connections` milik akun selalu menang, termasuk atas `-1` global. |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**Seberapa besar manfaatnya bergantung pada host, dan untuk layanan debrid hasilnya lebih kecil dari kedengarannya.** Koneksi yang tidak mengirim apa pun adalah yang pertama dibersihkan layanan-layanan ini, dan mereka melakukannya dengan cepat. Diukur dari host live pada 2026-08-29, dengan membiarkan koneksi diam tetap terbuka dan menunggu sampai diputus:

| Host | Koneksi diam | Setelah melayani satu permintaan |
|---|---|---|
| host unduhan Real-Debrid | ditutup setelah 30 dtk | ditutup seketika |
| `api.alldebrid.com` | ditutup setelah 15 dtk | masih terbuka pada menit ke-4 |
| `api.torbox.app` | ditutup setelah 15 dtk | masih terbuka pada menit ke-4 |
| `api.real-debrid.com` | ditutup setelah 4 dtk | ditutup setelah 5 dtk |

Jadi floor hanya layak dipertahankan untuk host unduhan, dan tidak banyak gunanya di tempat lain. API Real-Debrid sama sekali tidak bisa di-warm: tidak ada floor yang bisa mengalahkan pemutusan dalam 4 detik tanpa membuat lalu lintas palsu untuk menjaga koneksi tetap hidup, dan zurg tidak akan melakukan itu. Daripada berasumsi, **floor mengukur sendiri**: ia menutup koneksinya sendiri setelah 15 detik dan memeriksa apakah tiap koneksi masih hidup saat itu. Host yang terus-menerus menutup koneksi sebelum sempat dipakai oleh read akan ditinggalkan, dan read-nya kembali membuka koneksi seperti biasa. Tidak ada yang perlu dikonfigurasi untuk ini, dan floor yang tidak terpakai di perpustakaan yang sepi tidak akan salah dikira sebagai host seperti itu.

Dua hal lagi yang perlu diketahui sebelum menaikkannya:

- **Floor akun debrid berlaku per host, floor akun news berlaku per akun.** Akun debrid dijangkau lewat banyak host, yaitu hostname API dan host pengiriman untuk setiap tautan, dan host mana saja yang dipakai baru bisa diketahui setelah tautan dibuat. Karena itu, host yang dijaga tetap hangat adalah host yang benar-benar pernah dipakai akun tersebut. Paling banyak 16 host dijaga sekaligus, dan host yang tidak dipakai selama 10 menit akan dilepas. Akun news hanya memiliki satu host, yang disebut di konfigurasi, dan ia menjaga sesinya selama paket mengizinkan. Itulah sebabnya floor akun news yang paling pasti memberi manfaat. Lihat [Usenet](../guides/usenet.md).
- **Koneksi warm adalah koneksi sungguhan, dan dihitung terhadap batas koneksi per host yang ditegakkan provider**, yaitu 32 di Real-Debrid dan AllDebrid, 20 di TorBox. Itu sebabnya floor debrid dibatasi 4: floor sebesar itu hampir tidak memakan batas tersebut, sedangkan floor yang besar akan menghabiskannya untuk soket yang tidak membawa apa pun.

Untuk akun debrid, floor dimatikan jika `proxy` diset, karena proxy HTTP atau SOCKS membuat zurg men-dial proxy-nya dan bukan host tujuan, dan tidak ada yang layak dijaga terbuka di sisi seberang.

### Autentikasi & Proxy {#authentication--proxy}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `username` | string | `""` | Nama pengguna HTTP basic auth. Jika diisi, dashboard, WebDAV, dan API zurg sendiri memerlukannya beserta `password`. Rute SABnzbd, qBittorrent, `/arr`, Stremio, `/strm/`, dan berbagi NZB tetap di luar auth ini dengan kunci atau token sendiri, dan `version.txt` serta `/ready` tetap terbuka untuk pemeriksaan kesehatan. Kosongkan untuk menonaktifkan auth. |
| `password` | string | `""` | Kata sandi HTTP basic auth. Harus diisi bersama `username`. |
| `frame_ancestors` | list | `[]` | Alamat yang halamannya boleh menampilkan zurg di dalam frame, misalnya untuk dashboard seperti Homarr atau Organizr. zurg sudah mengizinkan host-nya sendiri di port mana pun serta host lain dalam domainnya, jadi jika zurg ada di `zurg.example.com` atau `192.168.1.20:9999`, dashboard di `home.example.com` atau `192.168.1.20:7575` tidak perlu diatur di sini. Tambahkan alamat jika dashboard ada di alamat lain, atau di nama yang tidak memakai domain publik (`nas.lan` tidak mencakup `home.lan`), misalnya `https://home.example.org` atau `http://home.lan:7575`. Browser tidak punya bentuk aturan ini untuk alamat IPv6: jika dashboard memakai alamat IPv6, seperti `http://[fd00::1]:7575`, buka keduanya menggunakan nama host. Nilai `*` mengizinkan semua situs, dan itu membuka celah bagi halaman berbahaya untuk menyembunyikan zurg di bawah tombol-tombolnya sendiri. Jika zurg berada di belakang reverse proxy yang tidak meneruskan `Host` maupun `X-Forwarded-Host`, zurg tidak tahu alamatnya sendiri, jadi tambahkan alamat dashboard di sini meskipun berada di domain yang sama. Perlu restart. |
| `proxy` | string | `""` | Mengarahkan permintaan zurg ke layanan debrid Anda melalui proxy. Koneksi ke news server, daftar pantau Plex, dan pengecekan pembaruan tetap langsung. Mendukung protokol `http://`, `https://`, dan `socks5://`. Dengan nilai lain, zurg tidak akan berjalan. Berguna jika ISP Anda memblokir atau membatasi trafik Real-Debrid. Contoh: `socks5://user:pass@host:port`. Variabel lingkungan `PROXY` dipakai jika kunci ini kosong. |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Pengaturan Rclone {#rclone-settings}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `rclone_enabled` | bool | `false` | Jika true, zurg mengelola mount rclone secara otomatis. Dengan ini Anda tidak perlu menjalankan rclone secara terpisah — zurg memulai, memantau, dan me-restart proses rclone bila diperlukan. Mount menggunakan `mount_path` sebagai titik mount. |
| `rclone_binary` | string | `"rclone"` | Path ke executable rclone. Hanya perlu diisi jika rclone tidak ada di PATH sistem Anda. |
| `rclone_extra_args` | list | `[]` | Flag baris perintah tambahan yang diteruskan ke perintah mount rclone. Gunakan ini untuk menimpa default VFS yang dioptimalkan dari benchmark milik zurg (lihat tabel di bawah). Setiap entri adalah satu string flag. Pengaturan RC dan flag backend `--union-*`/`--webdav-*` ditolak: zurg membuatnya sendiri, dan flag tambahan akan mengalahkan apa yang dibangun zurg (`union_writable` jadi tidak lagi menggambarkan mount). Begitu juga `--metadata-mapper` dan setiap flag yang berakhir dengan `-command`, karena keduanya membuat rclone menjalankan sebuah program; untuk konfigurasi rclone yang terenkripsi, atur `RCLONE_CONFIG_PASS` di environment zurg, bukan `--password-command`. |
| `mount_read_only` | bool | `false` | Jika true, mount dijalankan dengan `--read-only` milik rclone, sehingga kernel menolak penulisan sebelum sampai ke zurg. Tidak ada hal lain yang membatasi DELETE pada mount, jadi ini satu-satunya cara untuk menolaknya — meskipun tidak mencakup klien yang berbicara langsung ke endpoint WebDAV — dan juga mencegah penulisan nyasar masuk ke upstream lokal union milik mount. Anda bisa menimpanya per flag dengan `rclone_extra_args: ["--read-only=false"]`. |
| `rclone_cache_reclaim` | bool | `true` | Menentukan apakah zurg menghapus pohon cache VFS yang tertinggal dari konfigurasi mount sebelumnya. rclone memberi nama cache-nya sesuai remote, dan nama itu di-hash dari upstream union, yang membawa path absolut `data/local` — jadi memindahkan direktori zurg atau mengubah `union_writable` akan mengganti nama cache dan meninggalkan pohon lama di tempat yang tidak dihitung batasnya dan tidak pernah dibersihkan. Saat mount dimulai, zurg menanyakan rclone yang sedang berjalan mana pohon yang aktif, lalu menghapus sisanya sambil mencatat ruang yang dibebaskan; ia tidak melakukan apa pun kecuali pohon aktif berada di lokasi yang dilaporkan rclone, dan melewati pembersihan sepenuhnya saat `rclone_extra_args` mengatur `--cache-dir`. Dengan `rclone_enabled: false`, ia menghapus `data/rclone-cache` saat mulai, karena tidak ada mount yang membacanya. Atur ke `false` untuk menyimpan setiap pohon yang tertinggal. Lihat [Disk yang digunakan mount](#disk-the-mount-uses). |
| `union_writable` | string | `"local"` | Sisi union mount tersemat mana tempat file baru ditulis. `local`, default-nya, langsung menaruh file ke upstream lokal (`data/local`) tanpa diketahui zurg. `server` menempatkan upstream WebDAV di urutan pertama, sehingga pembuatan file sampai ke zurg: ditolak di luar `__magic__`, ditulis ke `data/local/__magic__` di dalamnya, dan dibatasi ukurannya kecuali berupa file video atau audio. Penulisan yang ditolak tidak pernah sampai ke disk — cache VFS rclone menerimanya lalu mencoba mengunggah ulang dengan jeda bertahap, sehingga dibatasi oleh batas cache dan terlihat di `logs/rclone.log`, sedangkan dengan urutan lokal byte tanpa batas akan masuk ke `data/local`. Beralih ke `server` hanya mengubah lokasi pembuatan file *baru* dan tidak ada yang lain: apa pun yang sudah ditulis urutan lokal ke `data/local` tetap ada sampai Anda menghapusnya. Baris yang dicatat zurg saat startup menyebutkan mode yang aktif (`new files go to zurg over WebDAV (union_writable: server)`), jadi itulah yang perlu Anda periksa, bukan keberadaan path `data/local`, yang merupakan bagian dari union dalam kedua urutan. |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### Default yang Dioptimalkan dari Benchmark {#benchmark-optimized-defaults}

Zurg menggunakan pengaturan VFS rclone yang sudah diuji dengan benchmark dan dioptimalkan untuk performa streaming:

| Pengaturan | Default | Alasan |
|---------|---------|-----|
| `--buffer-size` | 256M | Buffer besar agar streaming tetap lancar |
| `--vfs-read-chunk-size` | 32M | Berapa lama pembacaan baru memerlukan waktu untuk naik kecepatan. Potongan pertama diambil dengan ukuran ini lalu berlipat ganda dari situ, sehingga pada 4M, pembacaan dari offset dingin menghabiskan sebagian besar waktunya di bawah kecepatan saluran. Ini ukuran permintaan, bukan transfer paksa. rclone tetap berhenti mengambil data saat pembacanya berhenti. |
| `--vfs-read-chunk-size-limit` | 512M | Batas di mana penggandaan di atas berhenti. Chunking aktif secara default, jadi ini adalah batas atas yang dicapai oleh proses naik kecepatan, bukan sesuatu yang dinyalakan oleh override. |
| `--vfs-read-ahead` | 128M | Keseimbangan antara efisiensi buffer dan bandwidth |
| `--max-read-ahead` | 1M | Buffer kernel FUSE yang kecil mengurangi pembacaan kecil. Tidak diteruskan di Windows. |
| `--vfs-read-wait` | 5ms | Penting: nilai yang lebih tinggi menyebabkan perlambatan parah |
| `--vfs-cache-mode` | full | Cache penuh untuk performa terbaik. Tidak selalu pilihan yang tepat untuk pemutar yang membaca mount melalui share. Lihat [Saat cache lebih mahal daripada manfaatnya](#when-the-cache-costs-more-than-it-buys). |
| `--vfs-cache-max-size` | 20G | Batas keras untuk cache VFS di disk. Ini bukan kunci konfigurasi. Timpa dengan `rclone_extra_args`. |
| `--vfs-cache-min-free-space` | 30G, pada rclone 1.64+ | Menghentikan caching sebelum disk cache penuh. rclone versi lama tidak memiliki flag ini dan menolak berjalan jika menemukan flag yang tidak dikenal, jadi zurg tidak menyertakannya di bawah 1.64 dan mencatat hal itu di log. |
| `--vfs-cache-max-age` | 72h | Berapa lama file cache yang tidak tersentuh disimpan. Kata kuncinya adalah tidak tersentuh, dan server media jarang membiarkan sesuatu tidak tersentuh. Lihat [Disk yang digunakan mount](#disk-the-mount-uses). |
| `--vfs-cache-poll-interval` | 1m | Pembaruan cache yang responsif |
| `--vfs-fast-fingerprint` | aktif, pada rclone 1.59+ | Mengidentifikasi file tanpa melakukan hashing. Dimatikan di bawah 1.59, dengan catatan di log, dengan alasan yang sama. |
| `--dir-cache-time` | 12h | Daftar direktori bertahan berjam-jam; zurg melupakan entri terkait melalui RC API saat pustaka berubah, sehingga pemindaian server media tetap cepat |
| `--attr-timeout` | 60s | File pustaka bersifat immutable, dan perubahan status melupakan entri terkait secara eksplisit. Dibatasi agar ukuran yang sudah usang tidak bertahan melampaui satu kali pemindaian. |
| `--poll-interval` | 0 | Pemantauan perubahan adalah tugas zurg, bukan rclone |
| `--timeout` | 5m | Batas waktu idle IO |
| `--no-modtime` / `--no-checksum` | aktif | Keduanya tidak berarti untuk pustaka debrid, dan memintanya membebani permintaan |
| `--async-read` | default rclone (aktif), tidak diteruskan | Zurg tidak menaruh flag ini di baris perintah, dan rclone mengasumsikan nilainya true, sehingga mount membaca secara asinkron, dan semua angka di halaman ini diukur dengan cara itu. Sebuah field tuning pernah mengklaim dapat menonaktifkannya; yang sebenarnya dilakukan hanyalah menambahkan flag polos, yang menetapkan default yang sudah ada. Untuk benar-benar mematikannya: `rclone_extra_args: ["--async-read=false"]`. |
| `--low-level-retries` | 3 | Downloader VFS rclone sudah memulai ulang pembacaan yang gagal sepuluh kali per open, dan setiap restart diulang oleh pacer backend sebanyak nilai ini. Dengan default rclone 10, itu berarti 100 permintaan untuk satu open file yang sengaja dijawab zurg dengan 503. |
| `--retries` | 1 | Anggaran untuk seluruh perintah; pada mount yang tidak pernah berhenti, ini hanya melipatgandakan kegagalan saat startup |
| `--vfs-handle-caching` | 0, pada rclone 1.74+ | rclone 1.74 mulai mempertahankan downloader sebuah file selama lima detik setelah penutupan terakhir, sehingga menyentuh sebuah file memakan lima detik dari apa pun yang bisa ditampung tautan, bukan dari apa yang benar-benar dibaca: diukur pada server 50 MB/s, satu pembacaan 1 MiB menarik 245-250 MiB alih-alih 3-6 MiB, dan penelusuran dua puluh file naik dari 80 MiB menjadi 4,2 GiB. Masa tenggang ini ada untuk `serve nfs`, yang tidak pernah dijalankan zurg. rclone versi lama tidak memiliki flag ini dan menolak berjalan jika menemukan flag yang tidak dikenal, jadi zurg lebih dulu menanyakan versi binary dan tidak meneruskan apa pun di bawah 1.74. |
| `--log-file-max-size`, `--log-file-max-backups` | 10M dan 20, pada rclone 1.71+ | Jika tidak, rclone terus menambahkan isi ke `logs/rclone.log` tanpa batas, dan rotasi log zurg sendiri tidak pernah menyentuhnya: milik satu instalasi sudah mencapai 8,6 GB. rclone merotasinya menjadi file `rclone-<time>.log`, dengan menyimpan 20 file (ukuran dibulatkan ke atas ke MiB penuh). rclone versi lama tidak memiliki flag ini, jadi zurg menanyakan versi binary dan tidak meneruskan apa pun di bawah 1.71. Apa pun versinya, `rclone.log` yang lebih dari 10 MiB akan dipangkas hanya menyisakan 1 MiB terakhir sebelum rclone dimulai, dan inilah yang mengosongkan log yang sudah membesar sebelum rotasi atau di bawah rclone yang terlalu lama untuk merotasi. |
| `--log-level` | NOTICE | Tingkat kecerewetan log rclone itu sendiri, selalu diteruskan |
| `--cache-dir` | `data/rclone-cache` | Dihitung relatif terhadap direktori kerja |
| `--log-file` | `logs/rclone.log` | Dihitung relatif terhadap direktori kerja |

`--vfs-cache-max-size`, `--vfs-cache-min-free-space`, `--low-level-retries`, `--retries`, `--vfs-handle-caching`, `--log-file-max-size`, `--log-file-max-backups`, `--log-level`, `--cache-dir` dan `--log-file` adalah konstanta di `internal/rclone/manager.go`; setiap baris lainnya berasal dari `tuneVFSOptions` di `internal/rclone/tuning.go`, termasuk `--vfs-cache-max-age` dan `--vfs-cache-poll-interval`, meskipun namanya tidak menunjukkannya.

### Disk yang dipakai mount {#disk-the-mount-uses}

`--vfs-cache-mode full` berarti file yang dibaca lewat mount akan diunduh **sepenuhnya** ke `data/rclone-cache` dan tetap disimpan di sana setelah pemutaran selesai. Ini bukan buffer sementara untuk pemutaran yang kosong saat video berhenti. Jika dibiarkan, cache akan terus membesar sampai mencapai `--vfs-cache-max-size`, yang default-nya **20G**, lalu bertahan di ukuran itu.

Ada dua batas yang seharusnya membatasi cache, dan dalam praktiknya hanya satu yang benar-benar bekerja:

- `--vfs-cache-max-size` (20G) adalah batas yang sebenarnya. Naikkan nilainya paling tinggi setengah dari ruang kosong pada disk tempat `data/` berada. Nilai ini sempat 256G sampai 2026-11-03, yang pada drive sistem pada umumnya berarti cache akan memenuhi disk sampai tidak tersisa ruang.
- `--vfs-cache-max-age` (72h) menghapus file yang tidak disentuh selama tiga hari. rclone mengukur usia itu dari catatannya sendiri di `data/rclone-cache/vfsMeta/`, bukan dari atime filesystem, dan **apa pun yang membaca library akan memperbarui catatan itu**. Server Plex dengan tugas terjadwal yang aktif membaca setiap file cache selama jendela pemeliharaan malamnya. Jadi pada 2026-09-09, sebuah instance yang cache-nya berisi 362 file memiliki ATime dari pagi yang sama pada semuanya. Tidak ada file yang sempat usang selama berbulan-bulan, dan memang tidak akan pernah. Jangan mengandalkan penghapusan berdasarkan usia; andalkan batas ukuran.

Untuk mengubah batas, gunakan `rclone_extra_args`:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space` (default 30G) menghentikan caching ketika ruang kosong di disk tinggal sebesar nilai itu. Pertahankan nilainya jauh di atas nol jika disk dipakai bersama aplikasi lain.

zurg juga memantau hal yang sama. Setiap menit, zurg membaca sisa ruang pada disk yang menampung direktori `data`-nya, dan juga disk tempat `--cache-dir` mengarah jika Anda memindahkan cache. Jika ruang kosong di bawah 10 GiB, zurg mencatat peringatan sekali dan menampilkan banner di dashboard sampai ruang kembali tersedia. `zurg doctor` juga menyampaikan hal yang sama. Batas ini berada di bawah batas 30G milik rclone sendiri: di bawah angka itu, rclone sudah melepaskan sebanyak mungkin ruang cache yang bisa dilepas, sehingga apa pun yang masih memenuhi disk berasal dari sumber lain.
Jika `rclone_enabled: false` atau `serve_strm_files: true`, tidak ada video yang masuk ke disk tersebut, jadi zurg hanya memberi peringatan di bawah 2 GiB, yaitu ruang yang dibutuhkan state library dan cache milik zurg sendiri.
Banner juga mencantumkan setiap file di `data/local` yang lebih besar dari `magic.sidecar_max_mb` dan tidak bisa dikembalikan menjadi penempatan oleh zurg (lihat [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving)). zurg tidak pernah menghapus file tersebut dengan sendirinya; banner menyediakan tombol Delete untuk setiap file dan satu tombol untuk semuanya.

Untuk membersihkan cache secara manual, hentikan zurg terlebih dahulu, lalu kosongkan kedua direktori:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

Ukur dengan `du -sh data/rclone-cache`. Entri yang diunduh sebagian adalah sparse file, jadi ukuran yang menghitung byte semu akan melaporkan jauh lebih besar daripada yang sebenarnya dipakai di disk.

#### Saat cache lebih mahal daripada manfaatnya {#when-the-cache-costs-more-than-it-buys}

`full` adalah pilihan default yang tepat untuk media server di host yang sama: ia membaca file
sekali, dan semua setelahnya dibaca dari lokal. Tapi ini tidak otomatis cocok untuk
hardware player yang membaca mount lewat file share.

Dengan `full`, setiap pembacaan harus sudah tersimpan di disk sebelum sampai ke pembaca,
dan yang diambil adalah seluruh file, bukan hanya bagian yang sedang ditonton. Kalau ada
share di depannya, satu disk melayani player sementara rclone masih menulis ke disk yang sama.
Player Zidoo yang membaca share Windows tersendat di setiap judul sampai cache dimatikan,
dan setelah itu berjalan lancar (dilaporkan 2026-08-30). Penjelasan mekanisme di atas
adalah dugaan paling masuk akal untuk laporan tersebut, bukan sesuatu yang sudah diukur di sini. Jadi,
anggap ini hal pertama yang dicoba saat client yang membaca langsung tersendat di mount,
padahal media server di host yang sama memutarnya tanpa masalah:

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

Yang dikorbankan itu nyata. Tanpa salinan lokal, seek akan membaca ulang dari provider,
pemutaran kedua akan mengunduh file lagi, dan tidak ada yang tersimpan setelah restart. Pengaturan ini juga
mengubah apa yang diterima mount sebagai write, jadi biarkan default kalau di host tersebut
ada \*arr yang mengimpor lewat mount — lihat [qbittorrent.md](../guides/sonarr-radarr-torrents.md).

#### Cache yang tertinggal setelah pindah {#caches-stranded-by-a-move}

rclone memberi nama cache-nya sesuai remote yang di-cache, dan nama itu membawa hash dari konfigurasi remote tersebut. Remote zurg adalah union yang upstream-nya memuat path absolut `data/local`, jadi namanya ikut berubah saat konfigurasinya berubah:

| Upstream union | Pohon cache |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg dipindah) | `vfs/zurg{Psid2}` |

rclone hanya menghitung pohon yang sedang dipakainya. Pohon di bawah nama lama tidak dihitung terhadap batas mana pun, tidak dikunjungi oleh pembersih mana pun, dan tidak dihapus oleh apa pun. Jadi memindahkan direktori zurg, atau drive eksternal yang kembali dengan mount point baru, meninggalkan seluruh cache tertinggal. Beberapa kali pindah seperti itu adalah cara instalasi dengan batas 256G berakhir menyimpan beberapa terabyte.

Zurg membersihkan pohon-pohon tersebut saat mount dimulai: ia menanyai rclone yang sedang berjalan untuk mengetahui pohon mana yang aktif, lalu menghapus sisanya sambil mencatat berapa ruang yang dibebaskan. Zurg tidak melakukan apa-apa kecuali pohon yang aktif memang berada di disk tempat rclone menyebutkannya, dan sapuan ini dilewati sepenuhnya jika `rclone_extra_args` mengatur `--cache-dir`, karena direktori yang Anda pilih mungkin dipakai bersama oleh zurg lain. Dengan `rclone_enabled: false`, seluruh `data/rclone-cache` tidak terpakai, sehingga zurg menghapusnya saat start dengan dua aturan yang sama. Atur `rclone_cache_reclaim: false` untuk mematikan fitur ini dan menyimpan semua cache.

Empat flag lagi ditambahkan sesuai platform, semuanya di Linux: `--allow-non-empty` selalu, `--allow-other` hanya saat zurg berjalan sebagai root atau `/etc/fuse.conf` memiliki `user_allow_other` (jika tidak, zurg memberi peringatan dan melakukan mount untuk user-nya sendiri), `--uid` dan `--gid` hanya saat id user yang sedang berjalan bisa dibaca. `--max-read-ahead` dipasang di semua platform kecuali Windows, dan `--read-only` setiap kali [`mount_read_only`](#rclone-settings) diatur.

Nilai buffer dan read-wait ditentukan lewat benchmark pada koneksi 600 Mbps, mencapai throughput cold-cache sekitar 533 Mbps dan TTFB sekitar 235ms. Ukuran read chunk diukur ulang kemudian pada host sekitar 70 MB/s, dengan pengujian berpasangan dan bergantian: median throughput pada Real-Debrid naik dari 49,1 ke 56,5 MB/s saat diubah dari 4M ke 32M, dan hasilnya serupa pada TorBox.

**Mengganti nilai default** menggunakan `rclone_extra_args`:
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

Flag RC (`--rc`, `--rc-addr`, dan flag lain yang diawali `rc-`) ditolak: zurg menjalankan remote control rclone sendiri untuk membatalkan cache VFS saat library berubah.

### User Agent & Jaringan {#user-agent--network}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `user_agent` | string | Chrome UA | HTTP User-Agent bersama untuk provider, indexer, ffprobe, dan integrasi keluar. Jika dikosongkan, akan kembali ke default browser umum; nilai kustom yang dimasukkan akan dikirim apa adanya. Perlu restart. Lihat [identitas permintaan keluar](outbound-identity.md). |
| `omit_user_agent` | boolean | `false` | Menghilangkan HTTP User-Agent, sekaligus menimpa `user_agent`. Permintaan API/CDN GitHub dan TorBox tetap memakai agent yang dikonfigurasi atau default, karena server tersebut bisa menolak permintaan tanpa itu. Perlu restart. |
| `outbound_client_name` | string | `"Media Client"` | Nama produk/klien untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `outbound_client_id` | string | `"media-client"` | Identifier klien Plex, termasuk sign-in, untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `outbound_client_version` | string | `"1.0"` | Versi klien untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `outbound_device_name` | string | `"Media Client"` | Nama perangkat untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `outbound_device_id` | string | `"media-client"` | Identifier perangkat Jellyfin/Emby untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `outbound_platform` | string | `"Desktop"` | Platform Plex untuk integrasi media-server jika didukung. Jika dikosongkan, akan kembali ke default. Perlu restart. |
| `force_ipv6` | bool | `false` | Memaksa semua pengujian jaringan dan pemilihan host zurg menggunakan IPv6. Aktifkan ini jika jaringan Anda memiliki konektivitas IPv6 yang lebih baik ke server RD (misalnya, beberapa ISP membatasi IPv4 tetapi tidak IPv6). |
| `unrestrict_ip` | string | `""` | Alamat IP yang dikirim ke RD saat membuka tautan unduhan. Berguna dalam pengaturan multi-jaringan jika Anda ingin unduhan dibuat untuk IP tertentu (misalnya, IP keluar VPN), bukan IP tempat zurg berjalan. |
| `dns_servers` | list | `[]` (DNS sistem) | Server DNS kustom untuk me-resolve hostname RD. Berguna jika DNS sistem Anda lambat, tidak stabil, atau diblokir oleh ISP Anda. Biarkan kosong untuk menggunakan resolver sistem. Harus menyertakan port (misalnya, `1.1.1.1:53`). |
| `network_test_every_mins` | int | `1440` | Seberapa sering (dalam menit) zurg menjalankan ulang pengujian latensi jaringan untuk menemukan server unduhan RD tercepat. Tidak dapat dinonaktifkan — nilai `<= 0` diperlakukan sebagai `1440`. Hasil disimpan di cache ke `data/network_test_results.json` dan `data/network_test_timestamp`; saat restart, jika cache masih cukup baru, pengujian jaringan dilewati. |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### Berbagi NZB publik {#public-nzb-sharing}

Share NZB adalah URL yang diambil oleh penerima, jadi URL ini hanya berguna kalau penerima bisa menjangkau host ini. Hal itu tidak bisa dijamin untuk zurg yang berada di balik NAT rumahan. Kedua key ini mengarahkan URL tersebut lewat layanan [zrok](https://zrok.io): zurg menghubungi layanan secara outbound dan melayani share melalui koneksi itu, jadi **tidak ada port lokal yang terbuka** dan tidak ada yang baru menjawab di host ini. Yang dibawa tunnel hanyalah dua route share yang dilindungi token, bukan dashboard dan bukan library.

Jika kedua key kosong dan tidak ada environment yang aktif di `data/zrok`, sharing tetap berjalan di jaringan tempat host ini berada tanpa menghubungi tempat lain. Itulah default-nya. Perhatikan bagian kedua: setelah sebuah environment *pernah* diaktifkan, `zrok_account_token` yang kosong tidak lagi berarti hanya lokal, karena proses enable itulah yang menyalakan sharing dan statusnya tersimpan. Untuk mematikan public sharing lagi, hapus `data/zrok`.

Membuat, melayani, dan mencabut share bekerja dengan cara yang sama di kedua kondisi. Share token di path adalah otorisasi untuk URL lokal maupun URL publik.

URL publik tetap sama setelah restart: share di sisi layanan dicari lalu dilekatkan kembali, bukan dibuat ulang. Yang tidak bertahan adalah saat kamu enable lagi: environment baru mendapat share baru, dan URL yang sudah dibagikan di bawah share lama berhenti bisa di-resolve. Itu terjadi ketika kamu menghapus `data/zrok`, dan juga jika identitas yang tersimpan di dalamnya hilang atau tidak bisa dibaca, karena enable ulang adalah satu-satunya jalan kembali dari kondisi itu.

Menghapus `data/zrok` secara manual juga meninggalkan environment itu, dan share di bawahnya, terdaftar di akun zrok. Identitas yang seharusnya bisa melepaskannya justru yang baru saja kamu hapus, jadi bersihkan dari console zrok jika kekacauan itu mengganggu. Cara ini juga bukan cara mematikan sharing di tempat: zurg yang sedang berjalan masih memegang koneksi yang sedang dilayaninya, sehingga URL lama tetap bekerja sampai proses di-restart. zurg melepas environment sendiri setiap kali menggantinya, dan menolak mengganti environment yang tidak bisa dihubungi layanannya untuk dilepas, atau yang file-nya ditemukan di disk tetapi tidak bisa dibaca, karena enable di atas itu akan meninggalkan environment yang masih hidup setiap kali restart.

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `zrok_account_token` | string | `""` | Enable token zrok yang menyalakan public sharing. Gratis dari [myzrok.io](https://myzrok.io) untuk layanan hosted; dari controller milikmu sendiri jika self-host. Hanya dibutuhkan untuk **enable pertama**: enable menukarkannya sekali dan menyimpannya, bersama identitas environment, di bawah `data/zrok`. Setiap panggilan berikutnya diautentikasi dari salinan yang tersimpan itu, jadi key boleh dihapus dari `config.yml` setelahnya dan public sharing tetap naik saat restart berikutnya. Perhatikan konsekuensinya untuk secret: menghapus key dari config tidak menghapus token dari host. Ada dua alasan untuk tetap menaruhnya di sana: enable yang *gagal* (token ditolak, atau layanan tidak bisa dihubungi) belum selesai, dan retry membutuhkan key itu; dan setiap *enable ulang* juga membutuhkannya, jadi instance yang key-nya sudah dihapus lalu kehilangan identitas di `data/zrok` tidak bisa pulih sendiri. Token yang dirotasi akan diambil dari sini dan diterapkan ke environment tersimpan, dengan identitas dan URL publik tetap utuh. |
| `zrok_api_endpoint` | string | `""` | Layanan zrok yang dihubungi, untuk deployment self-hosted; kosong berarti memakai default SDK, `https://api-v2.zrok.io` (layanan hosted). Dibaca **hanya saat enable**. Begitu `data/zrok` berisi environment yang aktif, endpoint yang tersimpan di sana yang berlaku, jadi mengarahkan zurg yang sudah aktif ke layanan lain berarti menghapus `data/zrok` lalu enable lagi. Identitas itu milik layanan yang menerbitkannya, jadi cara ini memang yang paling jujur. Endpoint ini tidak menggantikan `zrok_account_token`: enable pertama tetap butuh token dari layanan yang disebut di sini. Environment variable `ZROK2_API_ENDPOINT` milik SDK mengalahkan key ini pada saat yang sama. |

Keterjangkauan terbelah dua untuk layanan self-hosted, dan hanya satu bagian yang ada di tanganmu: **zurg ini** menjangkau API controller (alamat tailnet sudah cukup untuk itu), sedangkan **penerimamu** menjangkau frontend layanan. Layanan yang hanya bisa dijangkau dari tailnet milikmu sendiri akan memberikan URL share yang hanya bisa dibuka dari tailnet milikmu sendiri.

Ada dua hal lagi yang harus selaras di layanan self-hosted. URL share adalah yang diiklankan layanan untuk frontend-nya, dan host tanpa scheme dianggap `https`, jadi frontend yang melayani HTTP biasa perlu TLS di depannya, atau URL yang diiklankan membawa scheme dan port sendiri. Lalu share dibuat di namespace yang di-resolve oleh SDK zrok, yaitu `public` kecuali `ZROK2_DEFAULT_NAMESPACE` milik SDK menyatakan lain. zurg tidak mengunci keduanya, jadi layanan yang namespace-nya bernama lain harus memberi tahu lewat variabel itu.

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. Performa & Tuning (Lanjutan) {#6-performance--tuning-advanced}

Pengaturan ini jarang perlu diubah, kecuali saat debugging atau saat mengoptimalkan untuk kondisi jaringan Anda.

### Cache baca yang persisten {#persistent-read-caches}

Dua byte cache bertahan saat restart. Keduanya dipakai bersama di seluruh instance dan masing-masing punya anggaran disk sendiri dalam MiB. Perubahan berlaku setelah restart.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | Artikel Usenet yang sudah di-decode disimpan di `data/bytecache/articles/`: 8 MiB pertama dan terakhir dari setiap file yang dibaca klien, artikel pertama dan terakhir dari setiap file, serta header dan indeks arsip. Itulah yang dibaca ulang oleh scan atau listing setelah restart. Data di antaranya yang dibaca oleh playback, seek, dan copy tetap disimpan di memori dan tidak pernah ditulis ke disk. `0` untuk mematikannya. |
| `archive_decoded_disk_cache_mb` | int | `512` | Blok arsip yang sudah di-decompress disimpan di `data/bytecache/decoded/`. Seek mundur atau restart tidak perlu men-decode ulang entry dari awal. Anggaran sebesar itu lagi dipakai untuk `data/bytecache/decoded-tails/`, yang menyimpan 8 MiB terakhir dari entry terkompresi setelah ada yang memintanya. `0` untuk mematikan keduanya. |

Record yang paling lama tidak digunakan akan dihapus lebih dulu saat anggaran sudah penuh. [persistent-caches.md](../internals/persistent-caches.md) membahas setiap cache yang bertahan saat restart.

### Batas memori {#memory-ceiling}

| Opsi | Tipe | Default | Keterangan |
|--------|------|---------|-------------|
| `memory_limit_mb` | int | `0` | Batas lunak, dalam MiB, untuk memori yang dipakai runtime Go milik zurg. `0` atau tidak diisi, entri `nzb` akan mendapat batas yang dihitung dari `cache_size_mb` dan memori yang dipakai untuk data PAR2 yang dibangun ulang (bukan `par2_patch_cache_mb`, yang berupa disk) ditambah 256 MiB, dan batas ini ikut naik turun mengikuti library. Tanpa entri `nzb`, tidak ada batas. Angka yang Anda atur akan dipakai persis seperti yang ditulis dan tidak pernah disesuaikan, jadi pastikan nilainya di atas yang benar-benar dipakai zurg, kalau tidak zurg akan lebih banyak menghabiskan waktu untuk garbage collection. `-1` mematikan batas ini. Variabel lingkungan `GOMEMLIMIT` lebih diutamakan dibanding semua pengaturan di atas. Perlu restart. |

### Pemilihan CDN & Host {#cdn--host-selection}

> **Terkait:** Tes latensi jaringan yang menentukan host tercepat berjalan secara berkala berdasarkan [`network_test_every_mins`](#user-agent--network) (default: setiap 1440 menit / 24 jam).

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | Mengatur server unduhan RD mana yang diutamakan zurg. `auto` memakai apa pun yang disediakan RD. `force_cloudflare` menulis ulang host ke kembarannya `.cloud`, yang menjangkau mesin yang sama melalui Cloudflare. Ini berguna jika IP langsung diblokir. `force_numbered` langsung memakai host bernomor milik RD. `force_location_<location>` (misalnya `force_location_syd`, `force_location_fra`) merutekan lewat server di negara tertentu. |
| `cdn_host_preference` | string | — | Alias lama untuk `rd_cdn_host_preference`, dipertahankan demi kompatibilitas dan hanya untuk Real-Debrid. Jika keduanya diatur, yang eksplisit yang dipakai. |
| `tb_cdn_host_preference` | string | `"auto"` | Wilayah CDN TorBox. `auto` membiarkan pilihan TorBox sendiri. `force_location_<region>` menyajikan unduhan dari wilayah tersebut. Hanya wilayah yang saat ini mengiklankan node pengiriman yang bisa dipaksa, dan daftar pilihan di dashboard hanya berisi wilayah-wilayah tersebut. Tidak ada fallback ke kunci lama, karena nilainya adalah kode lokasi Real-Debrid dan tidak berarti apa-apa di sini. |
| `number_of_hosts` | int | `0` (all) | Membatasi zurg ke N host unduhan tercepat. Setelah menguji kecepatan host yang tersedia, zurg hanya memakai N teratas. Atur ke `0` untuk memakai semua host yang tersedia. Nilai seperti `3` mengurangi penyebaran koneksi, tetapi memastikan Anda selalu memakai server tercepat. |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` dan `force_location_*` saling eksklusif.** RD hanya menerbitkan kembaran `.cloud` untuk host bernomor. Diukur pada 2026-08-09, kedua puluh lima subdomain bernomor semuanya memilikinya, dan tidak ada satu pun dari 22 subdomain khusus negara yang memilikinya. Jadi akun dengan Cloudflare diaktifkan di pengaturan akun RD selalu diberi host bernomor, dan preferensi lokasi apa pun tidak bisa dipenuhi untuknya. Zurg mendeteksi ini dari tautan yang di-unrestrict saat startup, melewati probe geo yang pasti gagal, dan mencatat alasannya jika lokasi tetap dikonfigurasi.

> **Catatan tentang verifikasi `force_location_*`:** Saat memakai preferensi geo-lokasi seperti `force_location_nyk`, endpoint API `/rest/1.0/downloads` milik RD menormalkan URL unduhan ke server bernomor (misalnya `128-4.download.real-debrid.com`), padahal respons unrestrict sebenarnya mengembalikan server geo (misalnya `nyk7-4.download.real-debrid.com`). Kode unduhan itu sendiri menyematkan server bernomor (misalnya kode `...4128` dipetakan ke server `128-4`). Untuk memastikan routing geo berfungsi, periksa log zurg atau respons unrestrict mentah. **Jangan** mengandalkan API downloads RD.

### Rate Limits

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `api_rate_limit_per_minute` | int | `250` | Jumlah maksimum panggilan API per menit ke setiap akun debrid; daftar torrent Real-Debrid punya batasnya sendiri di bawah. Layanan-layanan ini punya batasnya masing-masing, dan pengaturan ini mencegah zurg diblokir untuk sementara waktu. Naikkan hanya jika kamu yakin akunmu memang mengizinkannya. AllDebrid tidak pernah diminta lebih dari 500 per menit. |
| `torrents_rate_limit_per_minute` | int | `75` | Jumlah maksimum panggilan API RD per menit khusus untuk endpoint `/torrents` yang dipakai untuk mengambil daftar torrent kamu. Ini dipisahkan karena pengambilan daftar torrent adalah panggilan API yang paling sering dilakukan dan punya pola batasnya sendiri. |
| `fetch_torrents_page_size` | int | `5000` | Berapa banyak torrent yang diambil per halaman saat menyinkronkan pustaka RD kamu. 5000 juga merupakan nilai terbesar yang didukung Real-Debrid, jadi nilai yang lebih besar akan dipotong ke angka ini. Nilai yang lebih kecil berarti lebih banyak panggilan dengan respons yang lebih kecil. |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### Verifikasi Link {#link-verification}

| Opsi | Tipe | Default | Deskripsi |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | Mengatur cara zurg memeriksa apakah link download masih valid. Jika `false`, zurg memakai request `HEAD` (ringan, tidak ada data yang ditransfer). Jika `true`, zurg memakai header `Range` (`GET bytes=0-0`) yang hanya mengunduh 1 byte. Aktifkan ini jika jaringan kamu atau server RD tidak merespons request HEAD dengan benar, sehingga link dianggap gagal padahal sebenarnya masih valid. |

```yaml
use_range_verification: false
```

### Timeout & Retry {#timeouts--retries}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `api_timeout_secs` | int | `60` | Jumlah detik maksimum untuk menunggu panggilan API debrid merespons, dan untuk terhubung ke server berita. Tambah nilainya jika koneksi Anda lambat dan panggilan sering timeout. |
| `download_timeout_secs` | int | `15` | Jumlah detik maksimum untuk menunggu host unduhan dalam pemeriksaan tautan dan tes kecepatan, serta berapa lama server berita boleh diam saat proses masuk atau saat mengirim artikel. Pemutaran dari host debrid tidak dibatasi oleh nilai ini. |
| `retries_until_failed` | int | `2` | Berapa kali panggilan API yang gagal dicoba ulang sebelum menyerah dan menandainya sebagai gagal. Nilai yang lebih tinggi menambah ketahanan terhadap gangguan RD yang sementara, tetapi memperlambat deteksi kegagalan. |
| `retry_503_errors` | bool | `false` | Jika true, permintaan yang mendapat respons 503 (Service Unavailable) dari RD akan dicoba ulang. RD mengembalikan 503 saat pemeliharaan atau kelebihan beban. Aktifkan opsi ini jika Anda sering mengalami error 503 yang cepat pulih dengan sendirinya. |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### Unduhan & Debugging {#downloads--debugging}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `get_downloads_limit` | int | `1000` | Jumlah maksimum entri unduhan (non-torrent) yang disimpan dari setiap akun Real-Debrid, AllDebrid, dan TorBox, dimulai dari yang terbaru. `-1` berarti tanpa batas (ambil semua), `0` tidak menyimpan apa pun, dan angka positif membatasi jumlahnya (untuk Real-Debrid dalam kelipatan halaman 250). Berguna jika Anda memakai fitur unrestrict tautan langsung dari layanan tersebut dan ingin file-file itu terlihat di zurg. zurg menyimpan daftarnya di memori dan ukurannya bertambah seiring usia akun, jadi gunakan `-1` hanya jika Anda memang membutuhkan unduhan hoster yang lebih lama dari seribu yang terbaru di `__downloads__`. Jika kunci ini tidak ditulis, nilainya `1000`; nilai `0` yang ditulis secara eksplisit dihormati sebagai "jangan cache apa pun" dan akan mencatat peringatan saat startup, karena biasanya itu adalah konfigurasi lama yang ditulis sebelum arti `0` berubah. |
| `load_dumped_torrents` | bool | `false` | Jika true, memuat data torrent dari folder `dump/` dan subfolder-nya saat startup. Ini adalah mekanisme pemulihan: jika zurg sebelumnya membuang status torrent (misalnya saat crash), mengaktifkan opsi ini akan memulihkan status tersebut tanpa mengambil ulang semuanya dari RD. |
| `log_requests` | bool | `false` | Jika true, mencatat statistik rinci untuk setiap permintaan unduhan (path file, waktu respons, byte yang dikirim). Berguna untuk men-debug masalah streaming atau memahami pola akses. Menghasilkan volume log yang besar, jadi nonaktifkan di produksi. |
| `log_level` | string | `DEBUG` | Seberapa detail log yang dicatat: `DEBUG`, `INFO`, `WARN`, `ERROR`, atau `FATAL`. Mengubahnya dari dashboard langsung berlaku tanpa perlu restart, dan sekaligus mengatur ulang level setiap komponen. Opsi ini menimpa variabel lingkungan `LOG_LEVEL`, sehingga kontrol di dashboard tetap berfungsi pada container yang sudah menyertakan nilai tertentu; hapus kunci ini untuk mengembalikan pilihan ke `LOG_LEVEL`. Nilai yang tidak menyebut level apa pun akan diabaikan dengan peringatan saat startup, bukan menghentikan program. |
| `disable_update_check` | bool | `false` | Saat dijalankan, zurg meminta rilis publik terbaru dari GitHub, paling banyak sekali sehari, dan mencatat satu baris jika rilis itu keluar setelah build Anda dibuat. `true` menghentikan pengecekan tersebut. |
| `traffic_alert_gb` | int | `0` | Memberi peringatan saat satu akun debrid melewati lebih dari jumlah GiB ini melalui zurg dalam sehari (harinya direset pukul 00:05 CET, mengikuti kuota Real-Debrid). Peringatan menyebutkan file yang paling banyak dipakai jam itu dan siapa yang membacanya, sehingga pemindaian pustaka atau klien yang menarik seluruh file akan terlihat selagi terjadi. zurg juga mencatat ringkasan file terbesar jam itu di awal setiap jam, dan satu baris untuk setiap pembacaan tunggal sebesar 1 GiB atau lebih, terlepas dari apakah peringatan ini diatur. `0` mematikan peringatan. |
| `traffic_alert_webhook` | string | — | Webhook Discord tempat peringatan traffic juga dikirim. Jaga kerahasiaannya: siapa pun yang memiliki URL ini bisa mengirim pesan ke channel tersebut. |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### Mengirim log ke support {#sending-logs-to-support}

**Export Logs** di dasbor dan `zurg support` mengirim log dan konfigurasi yang sudah diredaksi ke server dukungan DMM di `logs.debridmediamanager.com`, lalu memberimu kode untuk diposting di thread dukunganmu. Tidak ada pengaturan untuk itu. Jika server tersebut tidak bisa dijangkau atau menolak unggahan, file dikirim ke situs paste publik sebagai gantinya, dicoba dengan urutan ini: `paste.c-net.org`, `temp.sh`, `0x0.st`. Jika firewall kamu hanya mengizinkan zurg mengakses beberapa host, izinkan `logs.debridmediamanager.com`.

Host yang merespons dengan 403 berarti mesin ini sudah ditolak, jadi zurg melewatinya selama 24 jam berikutnya, termasuk `logs.debridmediamanager.com`. **Download Logs** di dasbor memberimu file yang sama, sudah diredaksi, tanpa mengirimnya ke mana pun.

### Variabel lingkungan {#environment-variables}

`config.yml` menyimpan pengaturan. Variabel berikut juga dibaca:

| Variabel | Fungsinya |
|----------|-----------|
| `TOKEN` atau `RD_TOKEN`, `MOUNT_PATH` | Mengisi token Real-Debrid dan mount saat zurg membuat `config.yml`. Diabaikan setelah file itu ada. |
| `PORT` | Menimpa `port`. |
| `PROXY` | Dipakai saat `proxy` kosong. |
| `LOG_LEVEL` | Dipakai saat `log_level` kosong. |
| `GOMEMLIMIT` | Menimpa `memory_limit_mb`. |
| `GITHUB_TOKEN` atau `GH_TOKEN` | Digunakan untuk login `zurg update` ke GitHub saat GitHub CLI belum login. Lihat [cli.md](cli.md). |
| `OPENSUBTITLES_API_KEY` | Saat startup, mencari IMDb id untuk rilis yang belum punya id, berdasarkan hash file di OpenSubtitles. |

## 7. Direktori & Filter {#7-directories--filters}

Tentukan direktori virtual yang mengatur torrent Anda berdasarkan aturan filter yang fleksibel. Setiap direktori muncul sebagai folder di mount Anda dan hanya menampilkan torrent yang cocok dengan filternya.

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Cari file provider di Shows {#find-a-provider-file-in-shows}

Gunakan autentikasi dashboard bawaan zurg untuk permintaan read-only ini.

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

Sertakan hash torrent heksadesimal lengkap 40 digit, nama akun yang dikonfigurasi (`provider`, peka huruf besar/kecil) dan `file_id` numerik akun tersebut. TorBox dapat memberi nomor file mulai dari nol. Dua akun dapat memakai nomor yang sama untuk file yang berbeda dalam satu rilis gabungan.

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

Gunakan `path` sebagaimana dikembalikan, sudah di-escape untuk WebDAV. Path ini mengikuti perubahan nama rilis dan file saat ini, filter direktori, dan `serve_strm_files`. Permintaan ini hanya mencari di direktori bernama `shows`. Permintaan ini membaca pustaka lokal tanpa membuka file atau menghubungi penyedia. Permintaan ini tidak memeriksa ketersediaan pemutaran.

Permintaan yang salah format mengembalikan 400. Akun, rilis, atau file yang terlihat yang tidak ditemukan mengembalikan 404, begitu juga arsip virtual tanpa pemetaan file langsung. Jika beberapa entri cocok dengan ID atau berbagi nama yang terlihat, permintaan mengembalikan 409.

### Opsi direktori {#directory-options}

| Opsi | Tipe | Default | Deskripsi |
|------|------|---------|-----------|
| `group` | string | nama direktori itu sendiri | Direktori yang berbagi grup akan bersaing untuk setiap torrent: torrent masuk ke direktori pertama yang filternya cocok, dan tidak ke direktori lain dalam grup itu. Direktori di grup yang berbeda masing-masing mendapat salinannya sendiri. **Assign** pada halaman kelola sebuah rilis juga menambahkannya ke direktori itu, termasuk di grup yang sama; **Unassign** mengeluarkannya. |
| `group_order` | int | `0` (dianggap `1`) | Prioritas dalam grup — yang lebih kecil didahulukan. Jika nilainya sama, nama direktori yang menentukan urutannya. |
| `filters` | list | `[]` | Aturan yang menentukan apa yang masuk ke sini. Sebuah torrent cocok dengan direktori jika **salah satu** entri dalam daftar cocok. Daftar kosong atau tidak ada akan cocok dengan semua torrent. |
| `only_show_the_biggest_file` | bool | `false` | Tampilkan hanya file terbesar dari setiap torrent, dan sembunyikan sampel, ekstra, dan file pendamping. |
| `only_show_files_with_size_lte` | int | `0` (nonaktif) | Sembunyikan file yang lebih besar dari jumlah byte ini. |
| `only_show_files_with_size_gte` | int | `0` (nonaktif) | Sembunyikan file yang lebih kecil dari jumlah byte ini. |
| `rex_shows` | string | `""` (tidak ada) | Bersama `rex_url`: judul pustaka TV di rex yang menampilkan episode dari direktori ini. |
| `rex_movies` | string | `""` (tidak ada) | Bersama `rex_url`: judul pustaka Movies di rex yang menampilkan film dari direktori ini, serta file apa pun yang tidak dapat dikenali rex sebagai episode. |
| `rex_music` | string | `""` (tidak ada) | Bersama `rex_url`: judul pustaka musik di rex yang menampilkan file audio dari direktori ini (`.flac`, `.mp3`, `.m4a`, `.m4b`), termasuk buku audio. Tanpa ini, tidak ada file audio yang dikirim ke rex. |
| `rex_photos` | string | `""` (tidak ada) | Bersama `rex_url`: judul pustaka Photos di rex yang menampilkan komik dari direktori ini (`.cbz`, `.cbr`), masing-masing sebagai album halamannya, yang dijelajahi Plex Web dan diputar sebagai slideshow. Plex untuk Android tidak menampilkan pustaka foto. Komik tetap berupa file di mount. |

File yang secara eksplisit dipaksa tampil di zurg mengabaikan ketiga opsi visibilitas.

Untuk koleksi film, biarkan `only_show_the_biggest_file: false` agar setiap film ditampilkan. Mengaturnya ke `true` akan sengaja menyembunyikan film yang lebih kecil sekaligus ekstra, dan feed rex mengikuti aturan visibilitas yang sama dengan direktori tersebut. Jika sebuah box set tampak lengkap di `__all__` tetapi tidak lengkap di direktori yang dikonfigurasi, periksa opsi visibilitas ini serta filter dan prioritas grup sebelum mengubah deteksi episode. Direktori berbasis tag dapat mengambil prioritas atas `movies` meskipun torrent dikenali dengan benar sebagai koleksi film.

Atur `rex_music` pada sebuah direktori untuk menampilkan audionya di pustaka musik dengan judul tersebut: setiap file menjadi trek yang dinamai berdasarkan tag-nya sendiri (judul, album, album artist, tanggal, nomor trek dan disc), dan file tanpa judul akan ditampilkan sebagai "Track N", bukan nama filenya. Buku audio `.m4b` mempertahankan babnya. Belum ada identifikasi untuk musik, sehingga trek hanya menampilkan apa yang tertulis di tag-nya. Di rex, aktifkan "Store track progress" di pengaturan lanjutan pustaka agar pemutar buku audio dapat melanjutkan dari posisi terakhir.

Atur `rex_shows` dan/atau `rex_movies` pada sebuah direktori untuk memberinya pustaka sendiri di rex; direktori lain tetap berada di Movies dan TV Shows. Direktori yang hanya mengatur salah satunya akan tetap menyimpan file lainnya di Movies atau TV Shows. Mulai ulang zurg setelah mengubahnya; rex kemudian memindahkan file yang sudah ditampilkannya ke pustaka baru, termasuk riwayat tontonannya. Pustaka yang Anda hapus di Plex akan tetap terhapus dan file-filenya kembali ke Movies dan TV Shows, sampai Anda menambahkannya lagi dengan Add Library. zurg memberi peringatan saat startup jika judulnya kosong, atau nama direktori mengandung `/`, dan membiarkannya tidak diikutsertakan; jika rex tidak mau membuat pustaka, zurg mencatat alasan dari rex sekali saja.

Untuk komik, atur `rex_photos` pada direktori yang filternya memilih komik tersebut. zurg membaca daftar halaman setiap komik sekali, di latar belakang, dan mengirimkan halamannya ke rex setelah selesai; komik yang oleh Real-Debrid dikemas dalam satu arsip bersama komik lain akan dibaca dari dalam arsip itu. Album dinamai sama seperti folder rilis dan file komiknya, termasuk `.cbz`.

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### Kondisi filter {#filter-conditions}

| Kondisi | Tipe | Deskripsi |
|-----------|------|-----------|
| `id` | string | ID torrent. Menentukan: tidak ada hal lain dalam entri yang sama yang diperiksa. |
| `regex` | string | Nama torrent cocok dengan pola. |
| `not_regex` | string | Nama torrent tidak cocok dengan pola. |
| `contains` | string | Nama torrent mengandung teks (tidak peka huruf besar/kecil). |
| `contains_strict` | string | Nama torrent mengandung teks (peka huruf besar/kecil). |
| `not_contains` | string | Nama torrent tidak mengandung teks (tidak peka huruf besar/kecil). |
| `not_contains_strict` | string | Nama torrent tidak mengandung teks (peka huruf besar/kecil). |
| `size_gte` | int | Total ukuran torrent minimal sebanyak byte ini. |
| `size_lte` | int | Total ukuran torrent maksimal sebanyak byte ini. |
| `any_file_inside_regex` | string | Ada file dalam torrent yang cocok dengan pola. |
| `any_file_inside_not_regex` | string | Ada file dalam torrent yang tidak cocok dengan pola. |
| `any_file_inside_contains` | string | Ada file yang mengandung teks (tidak peka huruf besar/kecil). |
| `any_file_inside_contains_strict` | string | Ada file yang mengandung teks (peka huruf besar/kecil). |
| `any_file_inside_not_contains` | string | Ada file yang tidak mengandung teks (tidak peka huruf besar/kecil). |
| `any_file_inside_not_contains_strict` | string | Ada file yang tidak mengandung teks (peka huruf besar/kecil). |
| `any_file_inside_size_gte` | int | Ada file yang ukurannya minimal sebanyak byte ini. |
| `any_file_inside_size_lte` | int | Ada file yang ukurannya maksimal sebanyak byte ini. |
| `added_within_hours` | int | Torrent ditambahkan dalam sekian jam terakhir ini. Torrent akan keluar dari direktori dalam satu menit setelah usianya melewati batas ini. |
| `added_within_days` | int | Torrent ditambahkan dalam sekian hari terakhir ini. Torrent keluar dengan cara yang sama. |
| `added_after` | string | Torrent ditambahkan pada atau setelah tanggal ini. Format `YYYY-MM-DD` atau `YYYY-MM-DD HH:MM`. |
| `added_before` | string | Torrent ditambahkan sebelum tanggal ini, dengan format yang sama. Jika dipasangkan dengan `added_after`, keduanya harus terpenuhi. |
| `has_episodes` | bool | Deteksi episode: penanda musim/episode atau hash CRC dalam nama torrent atau file, angka musim saja (`S03`), episode (`E06`) atau `1x02` dalam nama torrent, atau deretan file bernomor. Torrent yang file terbesarnya minimal 5 kali file terbesar kedua dibaca sebagai film dengan ekstra dan ditolak, begitu juga paket film: setiap video menyebut tahun yang berbeda (tahun dalam kurung lebih diutamakan daripada tahun dalam tag pengunggah), atau 2 sampai 10 video berukuran 8 GB atau lebih tanpa tahun dalam namanya. |
| `is_music` | bool | Ada file yang berakhiran `.m3u`, `.mp3`, `.flac`, `.m4a` atau `.m4b`. |
| `has_tag` | string | Torrent memiliki tag ini. Berfungsi sebagai gerbang: tanpanya, tidak ada hal lain dalam entri yang bisa cocok. |
| `not_has_tag` | string | Torrent tidak memiliki tag ini, dan berfungsi sebagai gerbang dengan cara yang sama. |
| `tags_match_all` | list | Semua tag yang tercantum harus ada (tidak peka huruf besar/kecil). |
| `tags_match_any` | list | Minimal satu tag yang tercantum harus ada. |
| `tags_missing_all` | list | Tidak satu pun tag yang tercantum boleh ada. |
| `tags_missing_any` | list | Minimal satu tag yang tercantum tidak ada. |
| `provider` | string | Rilis ini dimiliki oleh akun ini, yang dinamai dengan `name`-nya dalam blok providers. Ini bukan pencocokan melainkan gerbang: jika digabung dengan kondisi lain, keduanya harus terpenuhi. Jika berdiri sendiri, seluruh akun dimasukkan ke dalam direktori. |
| `not_provider` | string | Tidak ada akun yang memegang rilis ini yang merupakan akun ini. Berfungsi sebagai gerbang dengan cara yang sama. |
| `and` | list | Setiap kondisi bersarang harus cocok. |
| `or` | list | Minimal satu kondisi bersarang harus cocok. |

Tag berasal dari analisis media — lihat [tags.md](tags.md) untuk daftar lengkapnya.

Pola ditulis `/expression/flags`, dengan flag berupa kombinasi apa pun dari `i` (tidak peka huruf besar/kecil), `m` (multi-baris), `s` (titik cocok dengan newline) dan `x` (extended). Nilai tanpa garis miring dikompilasi sebagai ekspresi reguler Go biasa.

Setiap kondisi dalam satu entri filter harus terpenuhi: `has_episodes: true` dan `tags_match_any: [zurg_aud_cze]` dalam entri yang sama hanya mencocokkan tayangan dengan audio Ceko. Tulis entri terpisah, atau blok `or:`, jika salah satunya saja sudah cukup. Pengecualiannya adalah `id`: entri dengan `id` akan mencocokkan torrent tersebut apa pun kondisi lainnya, kecuali `provider` dan `not_provider`, jadi berikan entri tersendiri untuknya. Blok `and:` eksplisit memiliki arti yang sama dengan satu entri dan lebih jelas dibaca jika panjang:

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### Direktori per akun {#per-account-directories}

Bersama `__all__`, setiap akun yang dikonfigurasi mendapat direktori sendiri, dinamai sesuai akun tersebut: `__realdebrid__`, `__torbox__`, `__alldebrid__`, `__nzb__`. Direktori ini tidak dikonfigurasi secara terpisah. Direktori muncul karena akunnya ada, dan hilang saat akun dihapus.

Jika hanya satu akun yang dikonfigurasi, isi direktorinya persis sama dengan `__all__`, jadi direktori itu tidak ditampilkan di daftar tingkat atas mount. Kalau tidak, scanner atau `find` yang menelusuri mount akan membaca seluruh pustaka dua kali. Pada mount rclone, direktori ini tidak lagi muncul sama sekali, jadi arahkan pustaka media ke `__all__`. Permintaan WebDAV dan HTTP langsung ke path tersebut tetap berfungsi.

Setiap direktori berisi apa pun yang dimiliki akunnya. Berbeda dengan direktori yang difilter, direktori ini juga menentukan ke mana pembacaan diarahkan. Sebuah rilis yang dimiliki dua akun hanya muncul sebagai satu entri di pustaka. Tanpa mekanisme ini, setiap salinannya akan di-stream dari akun mana pun yang urutannya paling depan di blok `providers`:

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

Pin ini mengecualikan akun lain, bukan sekadar memprioritaskan akun yang disebut. Tidak ada failover diam-diam: jika TorBox tidak dapat menyajikan file, pembacaan di bawah `__torbox__` gagal, dan tidak akan diam-diam menjawab dengan byte milik Real-Debrid. Pembacaan di bagian lain mount tidak terpengaruh dan tetap failover seperti biasa.

Karena isi setiap akun tidak selalu identik, ada dua konsekuensi:

- Sebuah direktori hanya mencantumkan file yang benar-benar dimiliki akunnya. Jika TorBox telah mengunduh sebagian dari sebuah rilis yang sudah lengkap di Real-Debrid, `__torbox__` hanya menampilkan bagian tersebut.
- Status rusak dinilai per akun. File yang mati di Real-Debrid tetapi sehat di TorBox akan menghasilkan 404 di bawah `__realdebrid__`, dan tetap bisa diputar di bawah `__torbox__`, sementara bagian lain mount tetap menyajikannya.

Direktori dinamai sesuai `name` akun, yang secara default sama dengan `type`. Dua akun pada layanan yang sama harus memiliki nama yang berbeda (misalnya `rd-main`, `rd-backup`) dan masing-masing mendapat direktorinya sendiri. Backend Usenet secara default bernama `nzb`, sehingga muncul sebagai `__nzb__`. Jika Anda lebih suka menelusuri `__usenet__`, atur `name: usenet` pada entri provider tersebut.

Nama akun bisa diubah nanti. zurg akan melihat rilis yang sama terdaftar di bawah nama baru dan memindahkannya ke sana. Direktori lama hilang bersama nama lamanya. Jika media server membaca direktori itu, arahkan ke yang baru sebelum Anda mengganti nama.

Karena rilis yang sama muncul di setiap akun yang memilikinya, serta di direktori yang difilter, arahkan media server ke satu bagian mount saja, bukan seluruhnya. Jika tidak, server akan memindai konten yang sama berkali-kali.

Akun yang dinamai sama dengan direktori yang sudah dipakai zurg (`all`, `unplayable`, `dump`, `downloads`) tidak mendapat direktori per akun. zurg akan mencatat peringatan saat startup alih-alih mengambil alih direktori yang sudah ada.

### Katalog debrid lokal {#local-debrid-catalogs}

Setiap entri penyedia debrid menerima blok `library` opsional:

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` default-nya `provider`. Dengan `local`, file `.zurgtorrent` yang dapat dibawa ke mana saja menentukan keanggotaan, dan pemutaran memakai kredensial akun ini. `path` default-nya `torrents/<resolved-account-name>` dan harus tetap berada di bawah `torrents/`. zurg tidak membuat folder ini: buat sendiri folder tersebut, supaya share yang belum ter-mount ditunggu, bukan dibaca sebagai pustaka kosong. Direktori sumber yang sama tidak boleh dimiliki oleh dua akun yang aktif. Penyedia NZB tetap memakai pustaka `nzbs/` yang sudah ada.

Dalam contoh ini, kedua token RD melayani satu katalog yang sama di `torrents/rd-local/`. Token kedua tidak memerlukan entri penyedia atau direktori sendiri, dan pustaka torrent-nya tidak diimpor. `download_tokens` tetap berperilaku sebagai cadangan bandwidth; ia tidak memaksa setiap unduhan lewat token kedua. Dua entri penyedia lokal yang terpisah memiliki dua direktori katalog yang berbeda, meskipun keduanya Real-Debrid. Kredensial tetap berada di config dan tidak pernah diekspor ke file portabel.

Lihat [pustaka portabel](../guides/local-libraries.md) untuk ekspor offline, migrasi dari `dump/`, semantik berbagi, dan batasan pemutaran.

#### Memindahkan akun online ke perpustakaan lokal {#offloading-an-online-account-into-a-local-library}

Akun Real-Debrid atau AllDebrid yang memiliki katalognya sendiri (tanpa `source`, atau `source: provider`) bisa memindahkan rilis yang sudah selesai ke library lokal dan menghapusnya dari akun, sehingga slotnya kosong:

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| Kunci | Default | Keterangan |
|---|---|---|
| `library.offload_to` | none | Nama entri `source: local` yang aktif dan bertipe sama. Hanya akun `realdebrid` dan `alldebrid` yang menerimanya, karena hanya link dari kedua akun ini yang tetap jalan setelah torrent dihapus. Nilai ini tidak boleh menunjuk ke akun itu sendiri. |
| `library.offload_after_mins` | `30` | Berapa lama rilis harus sudah lengkap di akun sebelum dipindahkan otomatis. Dihitung dari saat zurg pertama kali melihatnya lengkap, jadi kalau restart, hitungannya mulai dari awal lagi. Butuh `offload_to`. |

Rilis hanya akan dipindahkan jika setiap file punya link yang bisa ditukar oleh akun lain, tidak ada yang sedang memperbaiki atau mengunduhnya, tidak ada job Sonarr atau Radarr di endpoint qBittorrent yang masih mencantumkannya, dan pemindahan itu menjaga nama folder serta setiap direktori tempatnya berada. Folder-nya tetap di tempat semula dan tidak ada pemindaian media server yang dimulai. Halaman rilis di dashboard bisa memindahkan satu rilis secara manual, dengan atau tanpa `offload_to`. Lihat [library portabel](../guides/local-libraries.md#offload-an-online-account-into-a-local-library) untuk urutan langkahnya, apa yang terjadi kalau salah satu gagal, dan bagaimana pemutaran lokal pada token bersama dilindungi.
