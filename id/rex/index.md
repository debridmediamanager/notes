# rex

[rex](https://rex.debridmediamanager.com/id/) adalah media server untuk aplikasi resmi Plex. Sebuah source memberi tahu rex apa saja yang ada di library Anda, lalu menyajikan file-nya saat Anda menekan play. rex gratis untuk penggunaan pribadi. [Source code-nya](https://github.com/debridmediamanager/rex) bersifat publik di bawah lisensi PolyForm Noncommercial.

Sebelum memasang, [baca FAQ](faq.md) dulu, atau lihat [tampilan library debrid di aplikasi Plex di TV Anda](debrid-plex-tv.md).

## Pilih sumber {#sources}

rex berjalan di Linux, macOS, dan Windows. Pilih panduan sesuai sumber yang menyediakan pustaka Anda.

- [Addon komunitas](community-addons.md) membawa saluran IPTV, file lokal, dan video web.
- [Aplikasi Anda sendiri](any-source.md) mengirim detail pustaka lewat feed API dan menyajikan file melalui HTTP.
- [Addon Stremio](stremio.md) menyediakan katalog dan stream melalui rex-stremio.
- [zurg](with-zurg.md) menyediakan pustaka debrid atau Usenet.

Menjalankan Docker di Linux? Panduan [aplikasi sendiri](any-source.md#run-rex-in-docker) dan [zurg](with-zurg.md#run-rex-in-docker) menyertakan contoh Compose.

## Jalankan rex di Android {#run-rex-on-android}

- [rex untuk Android](android.md) menjalankan rex dan addon-addonnya di ponsel, tablet, atau kotak TV.
- [zurg+rex untuk Android dan Google TV](../zurg/guides/android.md) menghubungkan pustaka debrid dan Usenet untuk sponsor.

## Pindahkan atau perluas pustaka Anda {#move-or-expand-your-library}

- [Pindah dari Plex ke rex](from-plex.md) dan [bawa riwayat tontonan Anda](import-watched.md)
- [Tambahkan TV langsung dan panduan saluran](live-tv.md)
- [Tambahkan musik untuk Plexamp dan aplikasi Plex](music.md)
- [Buat koleksi dan lencana poster dengan Kometa](kometa.md)

## Bagikan dan putar {#share-and-play}

- [Bagikan rex dengan keluarga dan teman](sharing.md)
- [Biarkan aplikasi mengunduh langsung dari penyedia Anda](direct-download.md)

## Buat addon {#build-an-addon}

[Pelajari cara kerja addon rex](addons.md), lalu buat satu dengan Python.

- [Tutorial video rumahan](addon-home-videos.md)
- [Tutorial musik](addon-music.md)
- [Tutorial IPTV](addon-iptv.md)

[Tambahkan subtitle, ekstra, bab, koleksi, dan daftar putar](addon-more.md) ke addon Anda.
