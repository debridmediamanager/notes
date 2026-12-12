# Panduan {#guides}

Setiap panduan di situs ini, dikelompokkan per proyek.

## Umum {#general}

- [Pindah dari plex_debrid](plex-debrid-migration.md) dan periksa pustaka kedua sebelum beralih
- [Raspberry Pi dan NVIDIA Shield](raspberry-pi-shield.md) untuk host Pi dan pemutar Shield
- [Alternatif NZBDav untuk Plex](nzbdav-alternatives.md) dengan pembacaan dan seek pertama yang terukur
- [Sonarr menunggu untuk impor](sonarr-stuck-importing.md) dengan path Docker dan peringatan Sample
- [Pilih pengaturan Anda](choose-your-setup.md): peta rute dan kapan memakai DMM, zurg, rex, Kodi, Stremio, Nuvio atau plugin Jellyfin/Emby
- [Fungsi setiap bagian](glossary.md): satu baris untuk setiap bagian DMM, zurg dan rex serta istilah dalam panduan
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): arti layar hijau di Stremio dan apa yang harus dilakukan
- [Token API Real-Debrid Anda](real-debrid-api-token.md): cara mendapatkannya, tempat DMM dan zurg memasukkannya, dan arti `bad_token` serta error lainnya
- [Usenet untuk pemula](usenet-for-beginners.md): provider, indexer dan NZB, apa saja yang perlu dibeli, dan bagaimana zurg dan DMM berperan di dalamnya
- [Pustaka Real-Debrid di Plex](real-debrid-plex.md): folder `movies` dan `shows` milik zurg di Plex Media Server, per sistem, serta masalah yang umum terjadi
- [Pasang Real-Debrid sebagai drive](../zurg/guides/mount-real-debrid.md): gratis dengan build publik zurg, di Linux, Windows dan Docker
- [TorBox dengan Jellyfin](../zurg/guides/torbox-jellyfin.md): folder zurg atau plugin TB zurg
- [Streaming Usenet di Plex](../zurg/guides/usenet-plex.md): zurg membaca setiap rilis dari provider Anda selagi Plex memutarnya
- [Streaming Usenet di Jellyfin](../zurg/guides/usenet-jellyfin.md) dengan plugin NZB atau mount bersama
- [Pustaka debrid di Plex di TV Anda](../rex/debrid-plex-tv.md): rex, tanpa server Plex yang menyimpan file
- [Indexer untuk Sonarr dan Radarr](../dmm/sonarr-radarr-indexer.md): feed Torznab dan Newznab dari DMM dengan zurg sebagai download client
- [Mendapatkan bantuan](remote-help.md) untuk zurg dan rex: tempat bertanya, apa yang perlu disertakan, dan bantuan jarak jauh untuk sponsor
- [Apa yang didapat dari sponsorship](sponsorship.md): setiap keuntungan dan tempat mengaturnya, atau cara mendapatkan keuntungan DMM di papan permintaan

## DMM

- [Hasil yang sudah di-cache di Prowlarr](../dmm/prowlarr.md) bersama Sonarr dan Radarr
- [Bandingkan feed Torznab](../dmm/torznab-comparison.md) menggunakan empat film berlisensi terbuka
- [Apa itu DMM dan cara memakainya](../dmm/index.md): masuk, mencari, tombol-tombol pada sebuah rilis, dan pustaka kamu
- [DMM Mobile untuk Android](../dmm/android.md) untuk ponsel, tablet, Android TV, dan Fire TV
- [DMM di Stremio](../dmm/stremio.md): menonton di Stremio dengan addon DMM Cast, dan apa yang harus dilakukan saat ada masalah
- [Coba DMM Cast bersama Debridio](debridio-to-dmm-cast.md) untuk memilih rilis tertentu di Stremio sambil tetap memakai addon penemuan kamu.
- [Daftar hash](../dmm/hashlists.md): temukan daftar yang dibagikan, tambahkan ke pustaka debrid kamu, bagikan daftar milikmu sendiri
- [TorBox di DMM](../dmm/torbox.md): masuk, paket mana yang menawarkan apa, Instant TB, Cast, dan mengirim rilis Usenet ke TorBox Pro
- [Tombol DMM di Safari](../dmm/safari.md): ekstensi browser sebagai userscript di Mac, iPhone, dan iPad
- [Seerr melalui DMM](../dmm/seerr.md)
- [Indexer untuk Sonarr dan Radarr](../dmm/sonarr-radarr-indexer.md): feed Torznab dan Newznab milik DMM
- [Daftar keinginan DMM](../zurg/guides/dmm-wanted.md): zurg mengambil apa pun yang kamu tekan **Want**

## zurg

- [Pasang Real-Debrid di Unraid](../zurg/setup/unraid.md) dengan template zurg publik dan mount container media secara read-only
- [Pasang Real-Debrid sebagai drive](../zurg/guides/mount-real-debrid.md)
- [TorBox dengan Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [Streaming Usenet di Plex](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr & Radarr untuk Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr & Radarr untuk torrent](../zurg/guides/sonarr-radarr-torrents.md)
- [Daftar di Sonarr & Radarr](../zurg/guides/import-lists.md)
- [Pencarian zurg untuk Sonarr & Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Subtitle dengan Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_sihir\_\_](../zurg/guides/magic.md)
- [Penamaan ulang](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Satu file Docker Compose](../zurg/guides/docker-compose.md): zurg, Plex Media Server, dan rex dalam satu mesin Linux
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Laporan pemindaian Jellyfin dan Emby](../zurg/guides/library-scan-report.md)
- [Addon Stremio](../zurg/guides/stremio.md)
- [Daftar tontonan dan Seerr](../zurg/guides/acquisition.md)
- [Daftar tontonan Plex](../zurg/guides/plex-watchlist.md)
- [Daftar keinginan DMM](../zurg/guides/dmm-wanted.md)
- [Pustaka lokal](../zurg/guides/local-libraries.md)
- [Android dan Google TV](../zurg/guides/android.md)
- [Migrasi dari alat lain](../zurg/migrate/index.md)

## rex

- [Pertanyaan tentang rex](../rex/faq.md): sebelum kamu memasang
- [rex dengan aplikasi kamu sendiri](../rex/any-source.md)
- [rex dengan addon Stremio kamu](../rex/stremio.md)
- [rex dengan zurg](../rex/with-zurg.md)
- [Perpustakaan debrid di Plex di TV kamu](../rex/debrid-plex-tv.md): rex tanpa server Plex yang menyimpan file
- [rex untuk Android](../rex/android.md): gratis. Untuk sponsor, [zurg+rex](../zurg/guides/android.md), server Plex di ponsel kamu, juga menghubungkan perpustakaan debrid dan Usenet kamu ke rex
- [TV langsung dengan rex](../rex/live-tv.md)
- [Musik dengan rex](../rex/music.md)
- [Pindah dari Plex ke rex](../rex/from-plex.md)
- [Bagikan rex dengan keluarga dan teman](../rex/sharing.md)
- [Membuat addon rex](../rex/addons.md)
  - [Tutorial: addon video rumahan](../rex/addon-home-videos.md)
  - [Tutorial: addon musik](../rex/addon-music.md)
  - [Tutorial: addon IPTV](../rex/addon-iptv.md)
  - [Lainnya dari addon kamu](../rex/addon-more.md)
- [Bawa riwayat tontonan kamu](../rex/import-watched.md)
- [Kometa dengan rex](../rex/kometa.md)
- [Aplikasi mengunduh dari penyedia kamu](../rex/direct-download.md)
