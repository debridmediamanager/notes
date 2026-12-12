# Bagaimana cara mendapatkan hasil debrid yang ter-cache di Prowlarr? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Tambahkan **Generic Torznab** di Prowlarr. Untuk Real-Debrid, tempelkan `https://debridmediamanager.com/api/torznab/rd/cached` ke **Url** dan API key DMM Anda ke **API Key**. Akhiran `/cached` membatasi feed ini hanya ke rilis yang dicatat DMM sebagai cached.

Prowlarr mengelola indexer di Sonarr dan Radarr. Jika Anda hanya menjalankan satu aplikasi, Anda bisa [menambahkan DMM langsung](sonarr-radarr-indexer.md). Apa pun pilihannya, gunakan download client terpisah seperti [zurg](../zurg/guides/sonarr-radarr-torrents.md) untuk proses grab.

## Tonton proses pengaturannya {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Tonton di YouTube dalam [bahasa Inggris](https://youtu.be/Kol1vlQkDk4) atau [bahasa Portugis Brasil](https://youtu.be/chyWrwBz2yg).

## 1. Tambahkan feed {#1-add-the-feed}

1. Dapatkan kunci API DMM Anda dari [halaman Torznab](https://debridmediamanager.com/torznab). Anda memerlukan [sponsorship](../guides/sponsorship.md) yang aktif.
2. Di Prowlarr, buka **Indexers**, tekan **Add Indexer** lalu cari **Generic Torznab**. Pilih hasil torrent.

![Jendela Add Indexer Prowlarr yang difilter menjadi satu baris Generic Torznab](../assets/prowlarr/pick.webp)

3. Beri feed nama yang mudah dikenali, misalnya `DMM RD cached`. Biarkan **Enable** tetap aktif. Gunakan sync profile **Standard** dan kosongkan **Tags** untuk uji coba pertama.
4. Pilih satu URL. Jika **API Path** terlihat, biarkan nilainya `/api`. Prowlarr akan menambahkan path tersebut ke URL.

| Provider | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

Untuk TorBox, gunakan dulu **Link a provider key** di halaman Torznab DMM. Kolom di Prowlarr tetap menerima kunci DMM Anda. [Provider lain dan opsi feed](sonarr-radarr-indexer.md#which-feed)

![Pengaturan Generic Torznab dengan nama contoh, feed Real-Debrid, dan kunci placeholder](../assets/prowlarr/feed.webp)

5. Masukkan kunci, tekan **Test**, dan simpan setelah tes berhasil. Tangkapan layar ini memakai kunci placeholder. Jangan tampilkan kunci asli Anda di tangkapan layar.
6. Di **Search**, cari satu judul dan periksa indexer mana yang memberikan setiap hasil. Indexer lain yang aktif tetap bisa menampilkan rilis yang belum di-cache. [Bandingkan kedua feed DMM](torznab-comparison.md) jika jumlah hasilnya tidak sesuai harapan Anda.

## 2. Hubungkan Sonarr dan Radarr {#2-connect-sonarr-and-radarr}

Buka **Settings** → **Apps**. Jika sebuah app sudah terhubung, periksa pengaturannya saja, jangan menambahkannya dua kali. Jika belum, tekan **+** di bawah **Applications** lalu pilih app-nya.

| Field | Isinya |
|---|---|
| Prowlarr Server | Alamat yang dipakai app lain untuk menjangkau Prowlarr |
| Sonarr Server atau Radarr Server | Alamat yang dipakai Prowlarr untuk menjangkau app tersebut |
| API Key | API key milik app penerima dari **Settings** → **General** |

Pada jaringan Docker bersama dengan service bernama `prowlarr`, `sonarr` dan `radarr`, kami memakai `http://prowlarr:9696`, `http://sonarr:8989` dan `http://radarr:7878`. Gunakan nama dan port internal sesuai jaringan Anda. Pada container yang terpisah, `localhost` mengarah kembali ke container pemanggil itu sendiri.

Di app yang baru, kami memakai **Full Sync**. Opsi ini membuat Prowlarr dapat menimpa perubahan yang Anda buat pada indexer di dalam Sonarr atau Radarr. Tinjau [opsi sinkronisasi Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) sebelum mengubah instalasi yang sudah ada. Uji dan simpan setiap app.

![Prowlarr menampilkan Sonarr dan Radarr di bawah Applications, masing-masing memakai Full Sync](../assets/prowlarr/apps.webp)

## 3. Periksa kedua ujung {#3-check-both-ends}

Tekan **Sync App Indexers** di Prowlarr. Buka **Settings** → **Indexers** di Sonarr dan Radarr. Cari `DMM RD cached (Prowlarr)` dan tes indexer tersebut. Tes Prowlarr yang berhasil saja hanya memeriksa koneksi pertama.

Jika entri tersebut tidak ada, periksa koneksi aplikasi serta tag pada aplikasi dan indexer. Jika entri lolos tes tetapi unduhan yang sudah selesai tetap berada di antrean, [periksa jalur impor](../guides/sonarr-stuck-importing.md).

**Diuji 12 Desember 2026.** Prowlarr 2.5.2.5491 mengembalikan lima hasil untuk *Sintel*, masing-masing dengan 100 seeder. Radarr menemukan kelima hasil yang sama melalui Prowlarr. Feed yang tersinkron lolos tes di Sonarr 4.0.20.3014 dan Radarr 6.3.0.10514. Tes menggunakan feed Real-Debrid langsung melalui relay lokal yang menyediakan kunci tes. Kedua URL mengembalikan kapabilitas Torznab-nya. Kami tidak menjalankan pencarian TorBox atau mengirim unduhan.
