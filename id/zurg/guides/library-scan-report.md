# Laporan pemindaian Jellyfin dan Emby {#jellyfin-and-emby-scan-report}

Ketika trafik provider naik padahal tidak ada yang menonton, periksa library mana yang bisa membuat thumbnail atau mendeteksi intro. Laporan ini mencantumkan path dan pengaturan setiap library, dilanjutkan dengan jadwal tugas tingkat server. Laporan ini membuat dua permintaan API yang hanya membaca data.

Simpan [skrip laporan scan](../../assets/tools/library-scan-report.py). Jalankan dari komputer dengan Python 3.7 atau lebih baru, lalu masukkan API key media server Anda saat diminta. Contoh ini terhubung ke server di mesin yang sama.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Gunakan port dan base path server Anda sendiri jika berbeda. Untuk server jarak jauh, gunakan alamat HTTPS-nya. Di Windows dengan Python launcher, gunakan `py -3` sebagai pengganti `python3`.

1. Cari library yang path-nya berada di mount zurg. `Trickplay images`, `Chapter images / preview thumbnails` dan `Intro marker detection` dapat membaca video di latar belakang. Pengaturan yang ditandai `during scans` mengontrol kapan fitur yang bersangkutan dijalankan saat diaktifkan. Baris yang tidak ada berarti server tidak melaporkan sakelar tersebut untuk library ini.
2. Periksa `Server-wide tasks` untuk tugas gambar, intro, atau media segment yang sesuai. Laporan mencantumkan setiap tugas yang dikembalikan server, termasuk tugas plugin. Waktu harian dan mingguan mengikuti jam server. Apakah tugas itu memproses file Anda bergantung pada pengaturan library dan provider yang terpasang. Tugas dengan `no automatic triggers` tetap bisa dijalankan secara manual.
3. Di dashboard server, matikan fitur library yang tidak Anda gunakan atau pindahkan jadwal tugasnya ke waktu yang sepi. Jalankan laporan lagi untuk memastikan perubahannya. Lihat [pengaturan scan Jellyfin](jellyfin.md#scan-settings-for-a-zurg-mount) untuk kontrol pada mount zurg.

Diuji dengan Jellyfin 12.0.0 dan Emby 4.10.0.40.
