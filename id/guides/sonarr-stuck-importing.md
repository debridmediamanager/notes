# Sonarr menampilkan Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

Buka **Activity** → **Queue** lalu arahkan kursor ke ikon unduhan kuning. Baca pesan di bawah judulnya. Dalam pengujian kami, bilah progres sudah penuh, tetapi Sonarr tidak bisa membuka direktori yang dilaporkan oleh download client. Mengganti indexer tidak akan mengubah path tersebut.

![Antrean Sonarr dengan bilah progres penuh dan peringatan bahwa tidak ada file yang memenuhi syarat di direktori yang dilaporkan](../assets/prowlarr/warning.webp)

## 1. Temukan path yang dilihat Sonarr {#1-find-the-path-that-sonarr-sees}

Kami melihat `No files found are eligible for import in /client/complete/…`. Ada beberapa kemungkinan penyebabnya. Periksa direktori dari dalam Sonarr sebelum mengubah apa pun.

| Lokasi di pengujian kami | Path |
|---|---|
| Direktori yang dilaporkan oleh download client | `/client/complete/` |
| File yang sama di dalam container Sonarr | `/downloads/` |
| Library akhir di dalam Sonarr | `/tv/` |

Untuk Docker, gunakan nama container dan service user sesuai instalasi Anda. Image LinuxServer kami menjalankan Sonarr sebagai `abc`. Perintah-perintah ini hanya membaca direktori yang di-mount.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Periksa juga isi direktori rilisnya. Apakah user tersebut bisa membuka file video dan menulis ke library tujuan? Jika file tidak ada di kedua path input, periksa volume mount dan download client terlebih dahulu. Path mapping hanya menerjemahkan nama. Path mapping tidak bisa memunculkan file yang memang tidak ada.

## 2. Perbaiki satu ketidakcocokan {#2-fix-one-mismatch}

Ketika kedua container berjalan di host yang sama, lebih baik mount direktori yang sama pada path yang sama di masing-masing container. Jika kedua aplikasi harus menggunakan path yang berbeda, buka **Settings** → **Download Clients** → **Remote Path Mappings** lalu tekan **+**.

| Field | Contoh kami | Nilai Anda |
|---|---|---|
| Host | `192.168.0.1` | Pilih host yang digunakan download client di Sonarr. |
| Remote Path | `/client/complete/` | Prefix yang dilaporkan client untuk file yang sudah selesai. |
| Local Path | `/downloads/` | Prefix tempat Sonarr melihat file yang sama tersebut. |

![Path mapping di Sonarr yang menerjemahkan prefix download client ke direktori downloads milik container](../assets/prowlarr/mapped.webp)

Simpan mapping tersebut. Biarkan download tetap berada di queue sementara Sonarr memeriksa client lagi. Local path adalah direktori input. Jika mengarahkannya ke library `/tv/` yang final, Sonarr akan mencari di tempat yang salah.

## 3. Periksa apa yang berubah {#3-check-what-changed}

- **Peringatan masih menyebut path lama.** Bandingkan host dan prefix remote dengan konfigurasi client. Periksa juga apakah ada download client kedua yang melaporkan path lain.
- **Peringatan sekarang menyebut Sample.** Sonarr menemukan file dan menolaknya. Periksa durasi file dan pastikan Anda punya episode penuh. Klip uji 65 detik kami memicu peringatan ini untuk episode 50 menit.
- **Antrean kosong.** Periksa episodenya di library serial dan pastikan file bisa diputar. Antrean yang kosong saja tidak membuktikan impor berhasil.

Jika Anda memakai zurg, [periksa setup torrent](../zurg/guides/sonarr-radarr-torrents.md) sebelum menyalin contoh path apa pun. Pisahkan path download dari root library Anda.

## Yang sudah kami verifikasi {#what-we-verified}

Pada 12 Desember 2026, kami menjalankan Sonarr 4.0.20.3014 di Docker dengan klien qBittorrent tiruan dan video yang dibuat sendiri. Kami mereproduksi direktori yang hilang, mencatat peringatannya, lalu menerapkan pemetaan. Setelah Sonarr mengenali klip pendek itu sebagai sample, video uji berdurasi 50 menit diimpor ke Season 1. Kami memeriksa entri pustaka dan membandingkan setiap byte dengan input. Untuk episode penuh kedua, kami kembali mereproduksi direktori yang hilang. Cukup dengan mengubah pemetaan, antrean dibersihkan dan file yang identik byte demi byte berhasil diimpor. Tidak ada unduhan dari penyedia yang terlibat.
