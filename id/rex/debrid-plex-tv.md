# Bagaimana cara menonton pustaka debrid saya di Plex di TV tanpa server Plex yang menyimpan file? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

Gunakan **rex**. rex adalah server media yang tidak menyimpan file apa pun. Aplikasi Plex di TV, ponsel, atau komputer Anda melihat rex sebagai satu server Plex lagi, lengkap dengan poster, season, dan Continue Watching. Sebuah **source** memberi tahu rex apa saja yang ada di library Anda dan menyediakan setiap file. rex men-stream file itu dari source saat Anda menekan play. Tidak ada yang disimpan di mesin rex dan tidak ada drive yang perlu di-mount. rex gratis untuk penggunaan pribadi.

Untuk library debrid, source-nya biasanya **zurg**. zurg membaca library Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud, atau Usenet Anda, lalu mengirimkannya ke rex. nightly zurg yang melakukan ini datang dengan [sponsorship DMM](../guides/sponsorship.md). zurg hanyalah salah satu source di antara yang lain: rex menerima [aplikasi apa pun yang menggunakan feed API-nya](any-source.md), dan [rex-stremio](stremio.md) mengisinya dari addon Stremio secara gratis.

![zurg mendaftar ke rex dan mengirimkan library kepadanya. Aplikasi Plex memutar lewat rex, yang membaca setiap file dari zurg](../assets/rex/how-it-fits.svg)

## Yang kamu butuhkan {#what-you-need}

| Yang Anda butuhkan | Alasannya |
|---|---|
| Mesin yang selalu menyala: Linux, macOS, atau Windows 64-bit | rex dan zurg berjalan di sana. TV Anda hanya menjalankan aplikasi Plex |
| RAM 1 GB | rex tidak menyimpan media. Perpustakaannya berada di satu file database, `rex.db` |
| Akun debrid atau penyedia Usenet | Di situlah film dan serial Anda tersimpan |
| [Dukungan sponsor](https://gatekeeper.debridmediamanager.com/) | Untuk nightly zurg. rex sendiri gratis |
| Akun Plex gratis yang baru, dibuat khusus untuk rex | rex mendapatkan judul dan poster dari Plex setelah berada di sebuah akun. Dari situ Anda membagikannya ke akun Anda sendiri |
| Aplikasi Plex di TV Anda | rex sudah diputar di Plex untuk Apple TV. Aplikasi Plex untuk Android TV, Google TV, Roku, dan smart TV belum diuji. Lihat [Aplikasi Plex mana yang berfungsi?](faq.md#which-plex-apps-work) |

Tidak punya komputer? [rex untuk Android](android.md) menjalankan rex di kotak Android TV, Google TV, atau Fire TV secara gratis. Untuk sponsor, zurg+rex, server Plex di ponsel Anda, juga menghubungkan perpustakaan debrid dan Usenet Anda ke rex: lihat [zurg+rex untuk Android](../zurg/guides/android.md).

## Cara mengaturnya {#how-to-set-it-up}

[rex dengan zurg](with-zurg.md) memandu Anda langkah demi langkah, dengan yang seharusnya Anda lihat setelah tiap langkah. Singkatnya:

1. **Pasang zurg** dan hubungkan dengan akun debrid Anda. [Langkah 1](with-zurg.md#step-1-install-zurg).
2. **Pasang rex** di mesin yang sama atau di mesin lain dalam jaringan Anda. [Langkah 2](with-zurg.md#step-2-install-rex).
3. **Tambahkan rex ke akun Plex baru** dan bagikan ke akun Anda sendiri. [Langkah 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Arahkan zurg ke rex** dengan satu baris di konfigurasi zurg, `rex_url`. zurg mengirim rex seluruh pustakanya dan setiap perubahan sesudahnya. [Langkah 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Buka aplikasi Plex di TV Anda.** rex muncul di samping server Anda yang lain dengan **Movies** dan **TV Shows**. [Langkah 5](with-zurg.md#step-5-watch-something).

Lebih suka container di Linux? [Jalankan rex di Docker](with-zurg.md#run-rex-in-docker) melakukan hal yang sama.

## Yang seharusnya Anda lihat {#what-you-should-see}

Setelah langkah 4, log rex menampilkan zurg datang dan setiap judul mulai disebutkan namanya:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` berarti zurg belum membaca detail file tersebut. Detail itu dikirim sebentar kemudian. Perpustakaan besar akan terisi selama beberapa jam, dan setiap judul muncul saat datang. Apa pun yang Anda tambahkan ke akun debrid nanti, dari [DMM](../dmm/index.md) atau dari tempat lain, akan muncul dengan sendirinya.

## Ketika ada yang salah {#when-something-is-wrong}

| Yang Anda lihat | Yang perlu dilakukan |
|---|---|
| Judul menampilkan nama file dan tidak ada poster | rex belum ada di akun Plex. Lakukan [langkah 3](with-zurg.md#step-3-add-it-to-a-plex-account). Judul yang sudah dikirim akan diberi nama setelah klaim berhasil. |
| Log rex menulis `held ... no media_info yet` dan pustaka tetap kosong | zurg masih membaca pustaka Anda. Tunggu sampai selesai. |
| Log rex menulis `waiting for a claim` | Lakukan [langkah 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex tidak pernah mencatat `SOURCES zurg registered` | zurg tidak punya `rex_url`, ada salah ketik, atau zurg sudah usang. Lihat [langkah 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex tidak ada di aplikasi Plex di TV Anda | TV harus berada di jaringan rumah yang sama dengan rex, dan sudah masuk ke akun yang dibagikan dengan rex. Lihat [langkah 5](with-zurg.md#step-5-watch-something). |

[Ketika ada yang salah](with-zurg.md#when-something-is-wrong) di halaman rex with zurg berisi daftar lengkapnya. Masih macet? Tanya di forum **rex-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah saya masih perlu Plex Media Server? {#do-i-still-need-plex-media-server}

Tidak. rex menggantikan posisinya untuk pustaka ini. Anda tetap bisa menggunakan Plex Media Server untuk file lokal dan menjalankan keduanya: lihat [Pindah dari Plex ke rex](from-plex.md).

### Apakah saya perlu rclone atau drive yang di-mount? {#do-i-need-rclone-or-a-mounted-drive}

Tidak. rex membaca setiap file dari zurg melalui jaringan Anda. Hanya Plex Media Server yang perlu folder zurg di-mount.

### Apakah saya butuh Plex Pass? {#do-i-need-plex-pass}

Tidak. Memutar dari luar rumah dan konversi video tetap bisa dilakukan dengan akun gratis. Lihat [Apakah saya perlu Plex Pass?](faq.md#do-i-need-plex-pass)

### Apakah bisa memutar 4K, HDR, dan Dolby Vision? {#does-it-play-4k-hdr-and-dolby-vision}

Ya. rex memberikan file ke aplikasi apa adanya. Jika TV tidak bisa memutarnya, rex akan mengonversinya selama FFmpeg sudah disiapkan. Lihat [FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Apakah bisa dipakai dengan Usenet? {#does-it-work-with-usenet}

Ya, lewat zurg. Siapkan zurg untuk Usenet dengan [Stream Usenet in Plex](../zurg/guides/usenet-plex.md) lalu arahkan ke rex dengan cara yang sama.

### Apakah aman untuk akun Plex saya? {#is-it-safe-for-my-plex-account}

Rex bukan buatan Plex. Daftarkan di akun Plex gratis yang baru, lalu bagikan ke akun Anda sendiri, seperti yang tertulis di langkah 3. Lihat [Apakah akun Plex saya berisiko?](faq.md#is-my-plex-account-at-risk)
