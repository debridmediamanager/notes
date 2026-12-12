# Alternatif NZBDav mana yang sebaiknya saya pakai untuk Plex? {#which-nzbdav-alternative-should-i-use-for-plex}

**Simpan NZBDav jika streaming berdurasi panjang dan bitrate tinggi sudah berjalan lancar untuk Anda.** Dalam pengujian November kami, NZBDav mencatat laju baca berkelanjutan tertinggi dan lulus kedelapan pemeriksaan penanganan file. Jika melompat maju (skip) ke bagian lain film adalah keluhan utama Anda, coba AltMount berdampingan dengan NZBDav. Jika Anda ingin satu folder untuk pustaka Usenet dan debrid, lihat [zurg with Plex](../zurg/guides/usenet-plex.md). Build sponsor-nya membuka file baru dengan cepat, tetapi mengalami penurunan kecepatan yang lebih dalam saat pembacaan panjang.

## Yang kami ukur {#what-we-measured}

Ini adalah empat dari enam aplikasi dalam [putaran 14 benchmark publik kami](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md). Kami mengembangkan zurg. Setiap aplikasi kami jalankan secara terpisah pada host empat-core yang sama dengan sepuluh koneksi berita, pada 1 dan 2 November 2026.

| Aplikasi | MiB pertama setelah impor | Byte pertama setelah seek | Pembacaan berkelanjutan | Detik lambat |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197,1 ms | 219 ms | 60,58 MB/s | 43,76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24,3 ms | 175 ms | 57,37 MB/s | 39,72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155,3 ms | 574 ms | 57,73 MB/s | 44,10 MB/s |
| [zurg](../zurg/index.md) | 2,5 ms | 517 ms | 47,78 MB/s | 6,33 MB/s |

Dua kolom pertama bisa dibaca sebagai waktu tunggu. Makin kecil makin baik. Dua kolom terakhir menunjukkan seberapa cepat aplikasi menyediakan byte. Makin besar makin baik.

- **Pembacaan pertama** dimulai setelah impor. Server mungkin sudah mengambil bagian awal selama impor. Plex tetap bisa menghabiskan waktu untuk memeriksa file atau memulai transcode.
- **Seek** mengukur lompatan ke data yang belum pernah dibaca. Dengan hanya 6 sampai 11 lompatan per target, anggap 175 dan 219 ms sebagai angka yang berdekatan.
- **Pembacaan berkelanjutan** adalah median dari lima entri yang dapat diputar. Tiga kecepatan pertama berada dalam variasi 9,1% yang terlihat antara pengulangan.
- **Detik lambat** adalah persentil kelima dari laju baca per satu detik, dirangkum dari entri-entri tersebut. Sebagai gambaran, streaming 80 Mb/s membutuhkan sekitar 10 MB/s. Buffer bisa menutupi penurunan singkat.

Build zurg yang diuji mengembalikan nol untuk volume arsip yang hilang. Revisi yang lebih baru menolak set yang tidak lengkap dalam pemeriksaan terpisah. Tabel ini tetap menampilkan pengukuran aslinya. Lihat [hasil mentah](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14) untuk build yang diuji dan setiap pengujian individual.

## Bandingkan satu judul sebelum beralih {#compare-one-title-before-switching}

Gunakan file yang memang Anda punya izin untuk diputar. Biarkan pustaka yang sudah ada tetap di tempatnya. Gunakan akun berita, batas koneksi, file, pemutar, kualitas, dan pengaturan subtitle yang sama untuk kedua tes. Jalankan satu server dalam satu waktu agar keduanya tidak berebut koneksi.

1. Ukur waktu impor secara terpisah. Setelah itu ukur dari saat menekan Play sampai frame pertama muncul.
2. Lompat (seek) ke bagian yang belum pernah ditonton. Catat berapa lama sampai video kembali muncul.
3. Putar bagian yang berat selama beberapa menit. Catat buffering yang terjadi dan apakah Plex sedang melakukan transcoding.
4. Ulangi dengan file kedua. Tetap catat impor yang gagal atau segmen yang hilang di catatan Anda, meskipun file berikutnya berhasil diputar.

Jika masalah hanya muncul dengan satu trek subtitle tertentu atau hanya saat transcoding, uji pengaturan pemutar dan server terlebih dahulu sebelum mengubah pembaca Usenet. Tabel tersebut hanya mengukur pembaca tersebut saja.
