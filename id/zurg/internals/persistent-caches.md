# Cache baca yang persisten {#persistent-read-caches}

Entri NZB yang diimpor, Real-Debrid, AllDebrid, dan TorBox semuanya menyimpan status library mereka di `data/*.zurgtorrent`. File-file ini menjelaskan isi library. Cache persiapan baca dan cache byte disimpan di sebelahnya, jadi saat cache turunan diubah atau dibersihkan, library tidak ditulis ulang dan tag, nama, serta asosiasi akun tidak hilang.

## Apa yang tetap ada setelah restart {#what-survives-a-restart}

| Cache | Lokasi | Pekerjaan yang dihindari |
| --- | --- | --- |
| Manifest dokumen NZB | `data/nzb-manifests/` | Mem-parsing XML yang tidak berubah untuk nama, ukuran, klasifikasi recovery, password, dan jumlah segmen |
| Indeks artikel NZB | `data/nzb-index/` | Membangun ulang referensi artikel; dipakai oleh mode `mmap` dan `resident` |
| Artikel Usenet yang sudah di-decode | `data/bytecache/articles/` | Mengambil dan yEnc-decode artikel yang sudah pernah dibaca |
| Layout arsip | `data/archive-layouts/` | Membaca ulang header arsip untuk membangun ulang rentang volume, entri bersarang, dan offset ZIP yang sudah dipelajari |
| Blok arsip yang sudah didekompresi | `data/bytecache/decoded/` | Men-decode ulang untuk mencapai rentang byte yang tersimpan setelah restart atau seek mundur |
| State provider | `data/provider-cache/` | Membangun ulang jendela unduhan RD yang tidak berubah, atau mengambil tabel region TorBox yang baru |
| Link pengiriman | `data/linkcache/` | Me-resolve URL yang masih valid lagi |

Layout arsip mendukung entri RAR/ZIP yang disimpan maupun yang dikompresi, sumber bersarang, rentang terenkripsi, dan arsip terpisah yang didukung. Layout ini hanya menyimpan referensi sumber dan offset, bukan pembaca HTTP yang aktif. URL provider yang berlaku dilampirkan saat dipulihkan. Layout yang tidak lengkap karena volume hilang akan dibangun ulang dari sumber. Offset payload ZIP yang sudah dipelajari disimpan secara persisten setelah pembacaan pertama, tanpa mengambil header setiap entri secara langsung saat daftar direktori ditampilkan.

Manifest NZB diperiksa terhadap ukuran file sumber, waktu modifikasi dalam nanodetik, dan versi parser, serta terhadap hash dari isi NZB. Setiap kali start, 16 KiB pertama dan terakhir dari setiap NZB dibaca untuk pemeriksaan itu, dan dibaca penuh untuk NZB mana pun yang berubah dengan cara apa pun sejak terakhir (misalnya mode-nya). Manifest yang disimpan oleh versi lama tidak memiliki hash. Pada start pertama, setiap NZB di-parse sekali dan dibandingkan: yang sudah tersimpan tetap dipakai, dan diberi hash, kecuali message id di dalamnya menunjukkan bahwa itu milik NZB lain dengan ukuran dan waktu yang sama. Mode `mmap` memulihkan metadata secara langsung dan memetakan indeks artikel saat dibutuhkan. Mode `resident` memuat indeks tersebut ke memori heap. Mode `reparse` memulihkan metadata secara langsung tetapi tetap mem-parse XML saat referensi artikel dibutuhkan. Library yang sudah ada akan membangun manifest selama pemindaian pertama dengan versi ini; penyimpanan saat startup berlaku untuk pemindaian dan restart berikutnya.

Permintaan bersamaan ke AllDebrid dan TorBox untuk akun/file yang sama dan belum ter-cache kini berbagi satu proses resolusi. Membatalkan satu pemanggil tidak membatalkan resolusi milik pemanggil lain. RD tetap menggunakan penggabungan (coalescing) yang sudah ada. TorBox menggunakan nama dan ukuran katalog yang sudah diketahui saat me-resolve file, sehingga detailnya tidak perlu diambil lagi.

Catatan detail provider di `data/info/` di-memoize setelah decode JSON pertama dalam satu proses. Setiap penggunaan ulang memeriksa identitas file, ukuran, dan waktu modifikasi, lalu mengembalikan salinan yang independen. File library dan detail diganti secara atomik.

## Batas penyimpanan {#storage-budgets}

```yaml
nzb_article_disk_cache_mb: 512
archive_decoded_disk_cache_mb: 512
```

Pengaturan tingkat atas opsional ini diukur dalam MiB dan baru berlaku setelah
restart:

Setiap cache defaultnya 512 MiB untuk seluruh instance. Nilai nol akan mematikan cache tersebut;
nilai negatif dianggap nol. Budget ini menghitung byte record termasuk checksum, bukan
overhead alokasi filesystem. Record yang paling lama tidak dipakai akan dihapus saat record baru masuk.
Mengurangi budget akan memangkas cache yang sudah ada saat inisialisasi. Jika dimatikan, file yang ada tetap bisa dihapus secara manual.

Cache artikel melengkapi cache RAM yang sudah ada. Cache archive menyimpan blok terdekode 64 KiB
dan melengkapi jendela RAM bergulir 64 MiB milik setiap decoder. Tidak ada cache yang mengunduh library di depan.
Pembacaan di luar blok terdekode yang disimpan tetap perlu didekode dari awal entri terkompresi. Cache VFS milik rclone
terpisah dan tetap melayani rentang yang sudah lengkap di cache tanpa masuk ke jalur ini; cache-cache ini juga
membantu pembacaan HTTP/WebDAV langsung.

Entri terkompresi hanya bisa didekode dari awalnya, jadi pembacaan yang jauh ke dalamnya berarti seluruh archive diambil dulu. zurg menahan pembacaan seperti ini selama 20 detik
lalu menjawab `503` daripada membiarkan klien tanpa balasan. Hasil dekode yang sudah dicapai disimpan, jadi pemutar yang mencoba ulang seek maju akan
makin jauh setiap kali. Pembacaan yang ditolak dekat akhir entri juga memulai satu dekode latar belakang untuk entri itu, satu entri setiap kali, yang menyimpan
8 MiB terakhir entri di `data/bytecache/decoded-tails/`. Setelah itu akhir file terbaca langsung, dan inilah yang diminta media server saat menganalisis file.
Penyimpanan itu memakai budget yang sama dengan `archive_decoded_disk_cache_mb` lagi dan dimatikan bersamanya.

Metadata turunan bertambah seiring library dan terpisah dari budget byte ini.
Pemindaian NZB menghapus manifest dan indeks artikel untuk dokumen yang sudah dihapus. Revisi layout archive yang usang bisa dihapus saat instance dihentikan; file itu bisa dibuang dan akan dibangun ulang saat dibutuhkan.

## Validasi dan pemulihan {#validation-and-recovery}

Rekaman metadata dan blob byte baru membawa checksum. Rekaman yang rusak dan penulisan cache yang gagal akan kembali ke sumber. Rekaman artikel hanya masuk ke cache disk setelah pengambilan lengkap berhasil, dan ditulis setelah artikel diserahkan ke read yang mengambilnya, sehingga sebuah read tidak perlu menunggu cache. Saat terjadi lonjakan, penulisan saling menunggu satu sama lain, bukan read yang menunggu penulisan. Hanya ketika rekaman yang menunggu akan memakai lebih dari 64 MB memori, di belakang disk yang lebih lambat dari server berita, rekaman berikutnya dibuang; rekaman yang dibuang akan diambil ulang saat dibutuhkan lagi. Identitas artikel mencakup revisi NZB, konfigurasi server, file, dan segmen; identitas arsip mencakup referensi sumber saat ini, ukuran, konfigurasi akun, password, dan versi format. Penggantian sumber NZB juga membatalkan tata letak arsip dan byte yang sudah didekode.

Fingerprint sumber lokal mengasumsikan penggantian mengubah ukuran atau waktu modifikasi. Fingerprint ini sengaja tidak meng-hash seluruh XML pada setiap startup. Untuk mempertahankan keduanya saat penggantian, cache turunan yang terkait harus dihapus.

Snapshot RD hanya diterima untuk token dan batas unduhan yang dikonfigurasi yang sama, dalam waktu satu jam, setelah probe langsung menyetujui entri terbaru dan jumlah total. Daftar yang berubah memicu rekonsiliasi penuh. Tabel region TorBox tetap memiliki masa berlaku enam jam seperti sebelumnya. Masa berlaku URL pengiriman dan penanganan kegagalan provider tidak berubah: tata letak yang sudah hangat membuka payload-nya sebelum mengonfirmasi keberhasilan HTTP, sehingga URL yang dicabut dapat mengikuti jalur resolusi/retry normal.

Perubahan tautan pengiriman memicu flush disk tergabung sekitar satu detik kemudian. Retry lima menit dan flush saat shutdown tetap berlaku. Penggantian atomik mencegah pembaca melihat rekaman yang tertulis sebagian; ini bukan jaminan fsync terhadap kehilangan daya. File cache baru memakai mode `0600` di Unix, karena tautan dan tata letak arsip terenkripsi dapat membawa kredensial atau kunci turunan. Di Windows, ACL direktori pemuat digunakan sebagai pengganti bit izin Unix.

## Backup dengan cache yang sudah hangat {#backups-with-warm-caches}

Backup default tetap menyimpan state utama yang otoritatif. Untuk menyertakan cache turunan dan cache VFS rclone milik instance ini:

```sh
./zurg backup --include-caches --out warm.zurgbackup
```

Ukurannya bisa jauh lebih besar dari backup standar. Backup ini mencakup root yang tercantum di atas, cache penamaan, ukuran, dan PAR2 NZB, serta state network-test. Log dan snapshot database Plex tetap dikecualikan. Cache rclone di luar `data/rclone-cache/` tidak ikut disertakan. Hentikan instance jika snapshot yang konsisten dari cache aktif itu penting.

Untuk restore, hentikan instance dulu, lalu jalankan `./zurg restore-backup warm.zurgbackup`.
Backup menyimpan timestamp sumber dengan presisi nanodetik, jadi NZB yang tidak berubah bisa tetap memakai indeks dan manifest-nya. Cache yang di-restore tetap menjalani pengecekan validasi dan kedaluwarsa yang normal. Backup juga berisi token dan kredensial yang di-cache dari config.

## Pemeriksaan yang bisa direproduksi {#reproducible-checks}

`BenchmarkParsedDocumentStartup` membandingkan parsing XML dengan setiap mode restore manifest, memakai 60 file dan 30.000 segmen. `BenchmarkDetailJSONRefresh` membandingkan jalur baca JSON dengan akses memoized untuk record 1.000 file. Keduanya adalah benchmark filesystem lokal yang sudah warm, bukan pengukuran startup produksi end-to-end.

Diukur di Apple M3 Pro dengan tiga kali run 500 ms pada 2026-09-05 (median per operasi):

| Operasi | Waktu | Byte yang dialokasikan |
| --- | ---: | ---: |
| Parse XML NZB | 43,49 ms | 20,27 MB |
| Restore metadata di mode `mmap` | 0,224 ms | 59 KB |
| Restore metadata dan indeks artikel yang resident | 0,577 ms | 1,79 MB |
| Restore metadata di mode `reparse` | 0,199 ms | 59 KB |
| Baca/decode record detail provider | 0,538 ms | 784 KB |
| Pakai ulang record detail dengan cek stat dan copy | 0,0084 ms | 59 KB |

Kasus decode detail mengosongkan memo baru sebelum setiap pemanggilan dan sudah termasuk biaya pengisian memo itu. Angka-angka ini hanya membandingkan dua jalur akses yang ada sekarang. Angka ini tidak memperkirakan latensi jaringan dan tidak memproyeksikan waktu boot seluruh library.

Regression test mencakup penggunaan ulang setelah restart, korupsi, perubahan sumber, isolasi akun, resolusi concurrent, identitas byte di awal/tengah/akhir, seek mundur melewati jendela RAM, dan pencabutan URL setelah layout di-restore.

```sh
go test ./...
go test -race ./internal/debrid ./internal/nzb ./internal/rarstream ./internal/universal ./pkg/cachefile ./pkg/diskcache
go test ./internal/nzb ./internal/torrent -run '^$' -bench 'Benchmark(ParsedDocumentStartup|DetailJSONRefresh)$' -benchmem
make integration-test
```

Integration target membutuhkan akun uji live yang sudah didokumentasikan dan dependensi host. Script integration yang di-skip tidak memverifikasi perubahan cache.
