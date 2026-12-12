# Pindah dari plex_debrid tanpa kehilangan pustaka Plex Anda {#moving-from-plex_debrid-without-losing-your-plex-library}

Jika Anda ingin tetap memakai **Plex Media Server**, buatlah pustaka kedua yang mengarah ke folder zurg yang dipasang (mounted). Biarkan pustaka lama Anda tetap utuh sampai Anda bisa memutar dan melakukan seek di pustaka baru. Anda bisa mencobanya dengan [build Real-Debrid gratis](../zurg/guides/mount-real-debrid.md).

Repositori [plex_debrid](https://github.com/itsToggle/plex_debrid) yang asli diarsipkan pada Mei 2024. Sebelum beralih, periksa dulu tugas apa saja yang selama ini dikerjakannya untuk Anda.

| Yang Anda pakai sekarang | Yang mengambil alih |
|---|---|
| Sebuah drive yang dipindai Plex | zurg menampilkan pustaka penyedia Anda, dan rclone memasangnya untuk Plex. |
| Permintaan dari Plex Watchlist | [Akuisisi dari watchlist](../zurg/guides/plex-watchlist.md) adalah pengaturan terpisah. Mount saja tidak akan mengambil film yang diminta. |
| Permintaan dari Sonarr atau Radarr | [DMM mencari rilis dan zurg menangani pengambilannya](../dmm/sonarr-radarr-indexer.md). Jalur ini memerlukan sponsorship. |
| Aplikasi Plex, tanpa perlu menyimpan drive yang dipasang | [Coba rex berdampingan dengan Plex](../rex/from-plex.md). Ini mengambil pustaka dari sumber yang kompatibel. Server lama Anda tetap bisa menangani file lokal. |

## Uji pustaka kedua {#test-a-second-library}

1. **Catat jalur yang lama.** Simpan konfigurasi Anda yang sekarang dan catat satu film yang bisa diputar saat ini, jalur filenya, dan satu titik di tengah durasinya. Biarkan drive lama tetap terhubung. Nonaktifkan [pengosongan sampah otomatis](https://support.plex.tv/articles/200289326-emptying-library-trash/) selama proses pemindahan.
2. **Pilih mount point yang berbeda.** Ikuti [Pasang Real-Debrid sebagai drive](../zurg/guides/mount-real-debrid.md). Jika layanan lain sudah memakai contoh jalur atau port tersebut, selesaikan konfliknya dulu. Pastikan film yang Anda pilih ada di folder `movies` yang baru. Di Docker, periksa dari dalam container Plex.
3. **Buat library Movies sementara** bernama `zurg test` menggunakan [Add Library](real-debrid-plex.md#3-add-the-folders-in-plex). Arahkan hanya ke folder movies yang baru. Jangan ubah jalur library produksi Anda.
4. **Buka film dari library baru.** Gunakan sidebar library agar hasil pencarian gabungan tidak membawa Anda kembali ke salinan yang lama. Mulai putar film, loncat ke tengah, dan periksa satu adegan dekat akhir. Lalu putar lagi salinan yang lama.
5. **Bandingkan sebelum beralih.** Periksa minimal satu serial dengan beberapa episode jika Anda menyimpan acara TV. Perhatikan judul yang hilang, kecocokan yang salah, dan trek yang tidak bisa diputar. Tetap gunakan library lama jika ada pemeriksaan yang gagal.

Jika Anda juga mengotomatisasi permintaan, pilih satu alat untuk menangani setiap daftar tontonan (watchlist). Jeda otomatisasi lama sebelum menguji permintaan baru. Biarkan mount lama tetap berjalan secara independen hingga Anda sudah memverifikasi jalur yang baru.

## Jika Anda perlu kembali {#if-you-need-to-go-back}

Pilih pustaka asli. Jika Anda sudah mengubah request handler, hentikan sementara yang baru sebelum melanjutkan yang lama. Biarkan media dan akun penyedia Anda seperti semula. Pustaka Plex kedua memiliki entri sendiri, jadi periksa kecocokan dan status tontonan sebelum menghentikan penggunaan apa pun.

## Yang sudah kami verifikasi {#what-we-verified}

Pada 12 Desember 2026, Plex Media Server 1.43.6.11212 mengindeks film hasil generate yang sama di dua pustaka dengan folder hanya-baca yang terpisah. Kedua path mengembalikan 65.536 byte yang diharapkan di awal, tengah, dan akhir. Itu memastikan metode pustaka berdampingan bekerja. Itu tidak menguji provider Anda, otomatisasi watchlist, atau riwayat tontonan.
