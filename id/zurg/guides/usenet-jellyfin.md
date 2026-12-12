# Bagaimana cara streaming Usenet di Jellyfin tanpa mengunduh seluruh rilisnya? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

Jika Anda hanya menonton di Jellyfin, plugin **NZB zurg** membaca folder berisi file NZB dan menambahkan film serta episode ke Jellyfin. Saat seseorang menekan play, server mengambil bagian-bagian video yang dibutuhkan pemutar. Plugin ini menyimpan artikel yang sudah didekode di memori. Anda tidak perlu drive yang di-mount maupun downloader terpisah.

Jika Anda juga ingin Plex, Infuse atau aplikasi arr memakai pustaka ini, [jalankan zurg bersama Jellyfin](#share-the-library-with-other-apps). Kedua penyiapan itu membutuhkan [akses sponsor](../../guides/sponsorship.md), penyedia berita, dan file NZB. NZB memberi tahu server di mana menemukan artikel. NZB tidak berisi video.

## Coba satu NZB dengan plugin Jellyfin {#try-one-nzb-with-the-jellyfin-plugin}

Mulailah dengan video yang Anda punya izin untuk distream. Pilih video biasa atau arsip yang tidak dikompresi dan tidak dienkripsi. Plugin ini melewati anggota arsip yang terkompresi atau terenkripsi, dan tidak bisa memperbaiki artikel yang hilang dengan PAR2.

1. Simpan NZB di folder yang bisa dibaca Jellyfin. Jika memakai Docker, gunakan path **di dalam container Jellyfin**. Misalnya, jika folder host Anda dipetakan ke `/nzbs`, masukkan `/nzbs` di plugin.
2. Di [halaman Jellyfin DMM](https://debridmediamanager.com/jellyfin), salin **Repository URL**. URL ini berisi API key DMM Anda. Jangan tampilkan di screenshot atau di postingan dukungan.
3. Di Jellyfin 12, buka **Dashboard → Plugins → Manage Repositories → New Repository**. Beri nama `zurg for Jellyfin`, tempel URL-nya, lalu simpan. Di bagian **Available**, instal **NZB zurg** dan mulai ulang Jellyfin.
4. Buka **Dashboard → Plugins → NZB zurg**. Masukkan host berita, port, pengaturan TLS, username, dan password dari penyedia Anda. Sisakan koneksi yang cukup untuk klien lain yang memakai akun yang sama.
5. Atur **NZB directory** ke folder dari langkah 1. Atur **Server URL** ke alamat yang dipakai player Anda untuk mengakses Jellyfin. Pada TV, `localhost` mengarah ke TV itu sendiri. Simpan pengaturan.
6. Di **Dashboard → Scheduled Tasks**, jalankan **Sync Usenet library**. Cari judul Anda di bawah **Usenet Movies** atau **Usenet Shows**, yaitu nama pustaka default. Buka, tekan play, lalu maju ke bagian lain video.

Biarkan NZB tetap berada di folder. Secara default, plugin menghapus item dari pustaka ketika NZB-nya hilang. Untuk mengambil NZB lain segera, jalankan tugas itu lagi. Sinkronisasi otomatis berjalan setiap enam jam.

## Bagikan pustaka ke aplikasi lain {#share-the-library-with-other-apps}

Gunakan [pengaturan Usenet zurg](usenet.md) jika beberapa aplikasi membutuhkan file yang sama atau jika Anda perlu perbaikan arsip. Berikan pengaturan news server Anda ke zurg dan letakkan NZB langsung di folder `nzbs`-nya. Setelah rilis muncul di folder `movies` atau `shows` yang di-mount, tambahkan folder itu ke library Jellyfin yang sesuai. Di Docker, pastikan Jellyfin bisa melihat mount tersebut. Periksa [pengaturan pemindaian Jellyfin](jellyfin.md) sebelum menambahkan koleksi berukuran besar.

Pilih satu jalur untuk setiap koleksi agar dua library tidak menampilkan film yang sama. Dengan jalur mana pun, Jellyfin dan layanan yang menyediakan video harus tersedia saat pemutaran. Jellyfin tetap bisa memakai ruang disk untuk artwork atau transcoding.

## Kapan sebaiknya mengirim NZB ke Real-Debrid? {#when-should-i-send-an-nzb-to-real-debrid}

Jika kamu sudah menonton dari perpustakaan Real-Debrid dan ingin rilisnya ada di sana, gunakan halaman [Transfers milik DMM](https://debridmediamanager.com/transfers) untuk mengunggah NZB kamu. Tunggu sampai transfer selesai sebelum mencari hasilnya di perpustakaan tersebut. Jika kamu memerlukan salinan lengkap yang bisa diputar secara offline, gunakan pengunduh biasa dan arahkan Jellyfin ke berkas yang sudah selesai diunduh.

[Usenet untuk pemula](../../guides/usenet-for-beginners.md) menjelaskan perbedaan antara news provider dan indexer.
