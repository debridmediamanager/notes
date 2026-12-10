# Membandingkan zurg, Decypharr, NzbDav, AltMount, dan Warpbox {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## Apa yang terjadi saat sebuah file berhenti diputar? {#what-happens-when-a-file-stops-playing}

Torrent yang sudah ditambahkan ke akun Real-Debrid tetap bisa muncul meski link file-nya sudah tidak berfungsi. zurg memeriksa satu link sampel sebelum menandai file sebagai bisa diputar. Worker perbaikannya dapat menambahkan ulang sebuah rilis. Saat perbaikan diaktifkan dan tidak ada akun yang memegang torrent itu yang bisa memulihkannya, zurg menawarkan hash-nya ke akun lain yang dikonfigurasi dan menyimpan salinan jika ada akun yang sudah memiliki cache-nya. Kegagalan permanen juga memberi Plex trash sweep milik zurg alasan untuk menghapus entri pustaka yang hilang tanpa menunggu masa tenggang biasa. [Panduan Real-Debrid](providers/realdebrid.md) · [Perbaikan dan pemulihan lintas akun](internals/architecture.md#repair) · [Pembersihan sampah Plex](internals/plex-trash-sweep.md)

Penambahan ke Real-Debrid bisa mengembalikan `451 infringing_file` karena dua alasan berbeda. zurg memeriksa nama rilis terhadap aturan nama file penyedia yang sudah diketahui. Endpoint qBittorrent-nya bisa langsung menolak grab yang cocok agar Sonarr atau Radarr dapat mencoba rilis lain. Lonjakan penambahan pada akun yang sama juga bisa menghasilkan respons yang sama untuk nama yang bersih. Dalam kasus itu, zurg menunggu sebelum mencoba lagi. [Batas Real-Debrid](providers/realdebrid.md#limits-worth-knowing)

| Server | Cocok untuk |
|---|---|
| zurg nightly | Mount file dari akun debrid dan Usenet sekaligus. Gunakan endpoint yang kompatibel dengan qBittorrent untuk grab torrent dan endpoint yang kompatibel dengan SABnzbd untuk NZB. [Panduan penyedia](index.md#providers) |
| Decypharr | Mengelola debrid dan Usenet dalam satu gateway dengan API qBittorrent dan SABnzbd untuk arr. Mount-nya memiliki direktori terpisah untuk job torrent dan NZB. [Decypharr](https://github.com/sirrobot01/decypharr) · [Tata letak mount](migrate/decypharr.md) |
| NzbDav | Menjelajahi NZB melalui WebDAV dan mengirimkannya lewat API yang kompatibel dengan SABnzbd. Health check-nya bisa memicu penggantian konten yang dihapus dari news provider. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Tata letak mount](migrate/nzbdav.md) |
| AltMount | Mount pustaka Usenet sebagai filesystem virtual. Jika Anda sudah memakainya untuk season pack atau RAR yang disimpan, bandingkan performanya pada jenis arsip tersebut di tabel di bawah. [AltMount](https://github.com/kipsilabs/altmount) · [Tata letak mount](migrate/altmount.md) |
| Warpbox | Menampilkan pustaka TorBox melalui WebDAV. Ia menyimpan cache link unduhan dan mengantrekan permintaan API saat sebuah scan membuka banyak file. [Warpbox](https://github.com/mainlink0435/warpbox) |

Untuk akun TorBox, zurg juga membatasi jumlah permintaan API dan mengantrekan koneksi berlebih ke setiap host CDN. Batas-batas itu mencakup operasi yang berbeda. Respons `429` saat resolusi link bisa berarti Anda harus menunggu masa cooldown akun. [Batas TorBox](providers/torbox.md#limits-worth-knowing)

## Performa baca Usenet {#usenet-read-performance}

DMM round 11 mengukur build dari 7–8 September 2026 pada empat core khusus dengan sepuluh koneksi NNTP per target. Cold open mengukur waktu untuk membaca megabyte pertama. Ini adalah median yang dipublikasikan untuk lima entri yang paling banyak dilayani target. Decypharr melayani empat. Tabel menampilkan empat server dari perbandingan ini yang ikut dalam round tersebut. Laporan juga mencakup InfiniDysk dan pembaca NNTP langsung. Warpbox tidak termasuk dalam tes ini. [Metode, build, dan hasil round 11](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| Build September | Sequential read (MB/s) | Cold open (s) | Stored RAR read (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (diuji sebagai NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg mencatat median sequential rate tertinggi dan median cold open tersingkat. AltMount adalah yang tercepat pada stored RAR. Untuk entri file rusak, harness membaca ulang file sehat yang sudah ada di cache pada setiap mount. Pembacaan hangat itu ikut memengaruhi median yang dipublikasikan. Gunakan baris rilis individual untuk membandingkan beban kerja yang mirip dengan library Anda. [Koreksi dan hasil mentah](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## zurg publik atau nightly sponsor? {#public-zurg-or-sponsor-nightly}

Rilis publik v1.0.1 mempertahankan dukungan mount dan perbaikan zurg untuk Real-Debrid. Pilih nightly sponsor jika Anda membutuhkan penyedia debrid lain, Usenet langsung, atau antarmuka qBittorrent dan SABnzbd yang dijelaskan di atas. Untuk NZB yang dilindungi kata sandi, nightly dapat men-stream file yang tidak dikompresi dalam arsip RAR5 terenkripsi, termasuk yang header-nya terenkripsi, jika NZB menyertakan kata sandinya. Nightly juga mendukung set 7z yang tidak dikompresi dengan header terenkripsi. Nightly menolak enkripsi RAR4 dan set 7z yang hanya kontennya yang terenkripsi. [Catatan rilis publik v1.0.1](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Panduan Usenet](guides/usenet.md)
