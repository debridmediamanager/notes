# Coba DMM Cast bersama Debridio {#try-dmm-cast-alongside-debridio}

Jika Anda menggunakan Debridio untuk mencari stream saat membuka sebuah judul, tetap pasang Debridio selama Anda mencoba DMM Cast. Cast memungkinkan Anda memilih rilis tertentu di DMM dan menemukan pilihan itu lagi di Stremio. Jika Debridio berhenti menampilkan stream, Anda tetap memerlukan addon discovery yang berfungsi untuk pencarian otomatis.

Contoh di bawah menggunakan Premiumize dan Stremio Web. Jika Anda menggunakan Nuvio, periksa dulu apakah versi Anda menerima addon Stremio sebelum mengubah pengaturan Anda.

| Yang ingin Anda lakukan | Yang menanganinya |
| --- | --- |
| Menjelajah judul dan menekan Play | Tetap gunakan pemutar Anda saat ini. |
| Menemukan rilis secara otomatis saat membuka sebuah judul | Tetap gunakan addon scraper yang berfungsi untuk discovery. Cast dapat menampilkan beberapa stream tambahan, tetapi tidak mencari DMM dari dalam pemutar. |
| Memilih rilis tertentu | Cari di DMM, pilih rilisnya, lalu tekan **Cast**. |
| Men-stream file | Provider Anda yang menyediakan file. Pastikan akun tersebut tetap aktif. |

## Coba satu penyedia dulu {#try-one-provider-first}

1. Buka [daftar penyedia dan langkah instalasi](../dmm/stremio.md#set-it-up). Pilih **Premiumize** jika itu penyedia Anda. Setiap layanan punya addon sendiri. Jangan tampilkan alamat addon pribadi di tangkapan layar atau pesan.
2. Pilih **Install (web)** di halaman penyedia, lalu **Install** di Stremio Web.
3. Di DMM, buka film yang Anda punya izin untuk diputar. Pilih rilis yang sudah tersedia di Premiumize, lalu tekan **Cast (PM)**.
4. Buka film yang sama di Stremio. Cari **DMM Cast PM (Yours)** di antara daftar stream. Coba putar dan geser posisi pemutaran sebelum Anda mengubah pengaturan. Untuk serial, periksa juga nomor season dan episode-nya.

![Halaman Premiumize Cast dengan alamat pribadi disembunyikan](../assets/dmm-stremio/01-dmm-cast-page.webp)

![Memilih rilis di DMM dengan Cast (PM)](../assets/dmm-stremio/03-dmm-cast-button.webp)

![Cast muncul di antara daftar stream di Stremio](../assets/dmm-stremio/04-stremio-streams.webp)

## Periksa hasilnya {#check-the-result}

- **Hanya pintasan Cast yang muncul.** Buka judul di DMM lalu cast sebuah rilis. Jika DMM tidak punya rilis yang sesuai, coba addon discovery Anda.
- **Baris library tidak ada.** Di Board Stremio, cari **DMM PM Movies** dan **DMM PM TV Shows** untuk cast, serta **DMM PM Library** untuk file di akun Anda. Jika Anda memilih **Without catalogs**, stream tetap berfungsi. Gunakan opsi install biasa untuk mendapatkan baris-baris tersebut.
- **Playback gagal.** Coba file yang sama langsung lewat provider Anda. Jika itu juga gagal, periksa akun dan file sebelum mengubah addon. Jika file bisa diputar di sana, pastikan addon-nya untuk provider tersebut dan lihat [Cast troubleshooting](../dmm/stremio.md).

Untuk membatalkan percobaan, hapus hanya addon DMM Cast untuk provider tersebut dari daftar addon yang terpasang di player Anda. Biarkan file Anda tetap di library provider. Anda bisa menjalankan Cast dan scraper terpisah secara bersamaan.

## Ringkasan dalam bahasa Portugis {#resumo-em-português}

Pertahankan Debridio atau addon pencarian lain saat menguji DMM Cast di Stremio. Jika Anda memakai Premiumize, pilih penyedia itu di DMM dan pasang DMM Cast. Rahasiakan alamat addon. Di DMM, pilih versi yang tersedia lalu klik **Cast (PM)**. Buka judul di player dan uji opsi **(Yours)** dengan satu film dan satu episode. Untuk membatalkan pengujian, cukup hapus addon dari player. File tetap ada di akun penyedia.
