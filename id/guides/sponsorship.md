# Apa yang didapat dari sponsor {#what-a-sponsorship-gives-you}

DMM dan rex gratis. Sponsor membantu menjaga keduanya tetap gratis dan membiayai hosting serta pengembangan, termasuk zurg. Halaman ini mencantumkan setiap keuntungan dan tempat mengaturnya.

Jadi sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/). Masuk di sana untuk melihat DMM API key Anda. **Open DMM with this key** menautkannya di browser tersebut. Tambahkan key yang sama di layanan lain yang memintanya. Jaga kerahasiaannya karena fungsinya seperti kata sandi.

Keuntungan mengikuti sponsorship. Saat sponsorship berakhir, DMM menghentikan keuntungan tersebut pada permintaan berikutnya. Plugin Jellyfin dan Emby yang sudah terpasang tetap berfungsi, tetapi unduhan dan pembaruan baru berhenti. Gatekeeper mencabut akses zurg dan peran Discord pada pemeriksaan berikutnya. **Reset key** menghentikan key lama di semua tempat sekaligus.

## zurg

| Yang Anda dapatkan | Di mana |
|---|---|
| Build nightly dengan semua provider dan Usenet beserta image Docker | [pengaturan zurg](../zurg/setup/index.md) setelah Anda menerima undangan GitHub |
| Menjalankan aplikasi Android zurg+rex, server Plex di ponsel Anda (akses sponsor zurg 2.0; aplikasinya sendiri gratis diunduh) | [panduan Android](../zurg/guides/android.md) setelah Anda menerima undangan GitHub |
| Kode sumber lengkap zurg | Repositori privat di GitHub |
| Setiap rilis dinamai untuk rex dan Plex | `dmm_api_key` di [konfigurasi zurg](../zurg/reference/config.md) |
| Detail media DMM tanpa membaca file terlebih dahulu, dan pemeriksaan bahasa sebelum rilis ditambahkan | Tidak ada yang lain selain `dmm_api_key` |
| Folder `__magic__` diurutkan otomatis saat diaktifkan | [\_\_magic\_\_](../zurg/guides/magic.md) |
| Daftar keinginan DMM Anda diambil oleh zurg | [Daftar keinginan DMM](../zurg/guides/dmm-wanted.md) |
| Indexer Usenet dan torrent DMM dicari saat Anda belum punya sendiri | `dmm_api_key` ditambah penyedia Usenet atau akun debrid yang dapat menambahkan torrent |
| Rilis dipilih berdasarkan bahasa asli setiap judul | `original` di [bahasa audio dan subtitle](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) |
| Film yang diinginkan dan tidak ada di indexer mana pun akan di-stream dari unggahan YouTube resminya | [Men-stream film dari YouTube](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

Fitur `dmm_api_key` memerlukan build nightly zurg. Build publik gratis tidak menyertakannya.

## DMM

| Yang Anda dapatkan | Lokasi |
|---|---|
| Daftar keinginan yang diambil zurg beserta episode baru dan peningkatan kualitas. Isi dari DMM atau Kodi atau daftar Trakt, MDBList, TMDB dan Simkl, atau cadangan Radarr atau Sonarr | [Daftar keinginan DMM](../zurg/guides/dmm-wanted.md) |
| Permintaan dari Seerr atau Overseerr atau Jellyseerr masuk ke daftar keinginan Anda | [Seerr lewat DMM](../dmm/seerr.md) |
| Hasil Easynews apa pun dikirim ke zurg Anda hanya dengan satu klik | Hasil Easynews di halaman film atau acara di DMM |
| DMM sebagai indexer Newznab untuk Usenet | [Halaman Newznab](https://debridmediamanager.com/newznab) DMM |
| DMM sebagai indexer Torznab dengan feed khusus yang sudah ter-cache untuk Real-Debrid dan AllDebrid dan Debrid-Link dan TorBox dan Premiumize dan Offcloud | [Halaman Torznab](https://debridmediamanager.com/torznab) DMM. TorBox, Premiumize, dan Offcloud juga membutuhkan kunci layanan yang tertaut |
| Tujuh plugin Jellyfin untuk library debrid dan Usenet, dan enam plugin Emby untuk library debrid tanpa ada yang di-mount | Halaman [Jellyfin](https://debridmediamanager.com/jellyfin) dan [Emby](https://debridmediamanager.com/emby) DMM |
| Sepuluh stream lain per judul di Stremio Cast dan Kodi, bukan lima | Pengaturan DMM untuk Real-Debrid, TorBox, dan AllDebrid; halaman Cast masing-masing penyedia untuk yang lain |
| Unggahan NZB didahulukan dengan kuota Usenet 2 TB per hari, bukan 300 GB | Tab Usenet di DMM |
| Prioritas dan kuota yang sama untuk Sonarr dan Radarr | Kunci API DMM Anda setelah token Real-Debrid Anda di API Key, seperti yang ditunjukkan [halaman SABnzbd](https://debridmediamanager.com/sabnzbd) DMM. Biarkan Password kosong |
| Tiga unggahan torrent sekaligus ke Real-Debrid, bukan satu | Tombol unggah di hasil pencarian DMM dan library |
| Add to DMM Wanted dan folder Wanted di dalam Kodi | Pasangkan Kodi di [halaman Kodi](https://debridmediamanager.com/kodi) DMM |
| API DMM untuk nama rilis, pemeriksaan cache, detail media, dan metadata | [Dokumentasi API](https://debridmediamanager.com/api-docs) |

## rex

rex gratis dan tidak perlu sponsor, di Android juga: [rex untuk Android](../rex/android.md) menjalankan rex dan addon-nya di ponsel atau TV box. Sponsor juga mendapat zurg+rex (di tabel di atas), yang menghubungkan library debrid dan Usenet mereka ke rex di perangkat. Dengan kunci, [rex-stremio](../rex/stremio.md) menambahkan stream debrid dari torrent yang sudah punya probe di DMM dalam hitungan detik, tanpa perlu probe satu per satu. Tempel kunci itu di kolom **DMM** milik rex-stremio. Probe file torrent juga dibagikan ke DMM, kecuali kamu mematikannya.

## Bantuan {#help}

| Apa yang kamu dapatkan | Di mana |
|---|---|
| Bantuan jarak jauh gratis untuk zurg dan rex di terminal kamu sendiri sambil kamu menonton | [Mendapatkan bantuan](remote-help.md) |
| Peran Sponsor di Discord | Hubungkan Discord di gatekeeper |

## Dapatkan tanpa membayar {#earn-it-without-paying}

Isi permintaan di [papan permintaan](https://debridmediamanager.com/requests) DMM. Setiap 10 permintaan yang terisi dapat 7 hari keuntungan DMM di atas. Hanya satu isian per orang per hari yang dihitung. Tautkan kunci dari akun gatekeeper gratis di papan untuk mengklaimnya.

Waktu yang didapat hanya membuka tabel DMM di atas. Waktu itu tidak membuka zurg nightly, kode sumber, peran Discord, bantuan jarak jauh, atau aplikasi Android. Semua itu butuh sponsor berbayar. Fitur `dmm_api_key` juga butuh nightly.

Macet? Tanya di forum **dmm-support** di [Discord](https://discord.com/invite/7u4YjMThXP).
