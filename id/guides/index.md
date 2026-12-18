# Panduan berdasarkan tugas {#guides}

[Pemutar](#players) · [Otomatisasi](#automation) · [Migrasi](#migration) · [Bantuan](#help)

## Mulai dari sini {#general}

- [Pilih pengaturan Anda](choose-your-setup.md) sesuai pemutar dan akun yang Anda punya
- [Fungsi setiap komponen](glossary.md) dijelaskan dengan bahasa sederhana
- [Usenet untuk pemula](usenet-for-beginners.md) menjelaskan penyedia, indexer, dan NZB
- [Cari token API Real-Debrid Anda](real-debrid-api-token.md) dan atasi error saat sign-in
- [Lihat apa saja yang termasuk dalam sponsorship](sponsorship.md)

## Temukan dan bagikan rilis dengan DMM {#dmm}

- [Masuk, cari, dan tambahkan rilis](../dmm/index.md)
- [Menggunakan TorBox di DMM](../dmm/torbox.md)
- [Membagikan atau mengimpor daftar hash](../dmm/hashlists.md)
- [Menggunakan DMM Mobile di Android dan Fire TV](../dmm/android.md)
- [Menambahkan tombol DMM ke Safari](../dmm/safari.md)

## Siapkan pustaka dengan zurg {#zurg}

- [Pasang zurg](../zurg/setup/index.md) di [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) atau [Windows](../zurg/setup/windows.md)
- [Tambahkan penyedia](../zurg/providers/index.md) atau [atur Usenet](../zurg/guides/usenet.md)
- [Pasang Real-Debrid sebagai drive](../zurg/guides/mount-real-debrid.md)
- [Jalankan zurg, Plex Media Server dan rex dengan Docker Compose](../zurg/guides/docker-compose.md)
- [Gunakan Raspberry Pi sebagai host dan NVIDIA Shield sebagai pemutar](raspberry-pi-shield.md)

## Tonton di pemutar Anda {#players}

### Plex

- **Dengan Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) atau [pengaturan dan pemindaian Plex](../zurg/guides/plex.md)
- **Dengan rex** — [Tonton perpustakaan debrid Anda di aplikasi Plex di TV Anda](../rex/debrid-plex-tv.md)

### Jellyfin dan Emby {#jellyfin-and-emby}

- [TorBox di Jellyfin](../zurg/guides/torbox-jellyfin.md) atau [Usenet di Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Pengaturan Jellyfin](../zurg/guides/jellyfin.md) dan [Laporan pemindaian Jellyfin dan Emby](../zurg/guides/library-scan-report.md)

### Stremio

- [Cast rilis dari DMM](../dmm/stremio.md) atau [gunakan DMM Cast bersama Debridio](debridio-to-dmm-cast.md)
- [Cari Usenet dengan addon Stremio zurg](../zurg/guides/stremio.md)

## Jalankan rex untuk aplikasi Plex {#rex}

- [Baca FAQ rex](../rex/faq.md) sebelum menginstal
- [Jelajahi addon komunitas untuk IPTV, media lokal, dan video web](../rex/community-addons.md)
- Hubungkan [aplikasi Anda sendiri](../rex/any-source.md), [addon Stremio](../rex/stremio.md), atau [zurg](../rex/with-zurg.md)
- Jalankan [rex untuk Android](../rex/android.md) atau [zurg+rex untuk Android dan Google TV](../zurg/guides/android.md)
- Tambahkan [TV langsung](../rex/live-tv.md) atau [musik](../rex/music.md)
- [Bagikan rex](../rex/sharing.md) atau [biarkan aplikasi mengunduh langsung dari penyedia Anda](../rex/direct-download.md)

## Otomatiskan pencarian dan permintaan {#automation}

### Indexer dan klien unduhan {#indexers-and-download-clients}

- [Tambahkan DMM sebagai indexer](../dmm/sonarr-radarr-indexer.md), [saring hasil yang sudah cached di Prowlarr](../dmm/prowlarr.md), atau [bandingkan feed Torznab](../dmm/torznab-comparison.md)
- Gunakan zurg sebagai download client untuk [torrent](../zurg/guides/sonarr-radarr-torrents.md) atau [Usenet](../zurg/guides/sonarr-radarr.md)
- [Biarkan zurg mencari untuk Sonarr dan Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Ikuti daftar di Sonarr dan Radarr](../zurg/guides/import-lists.md)
- [Siapkan Whisparr](../zurg/guides/whisparr.md)

### Daftar tonton dan permintaan {#watchlists-and-requests}

- [Gunakan daftar keinginan DMM](../zurg/guides/dmm-wanted.md) atau [kirim permintaan Seerr ke DMM](../dmm/seerr.md)
- [Hubungkan watchlist Plex Anda](../zurg/guides/plex-watchlist.md) atau [gunakan indexer Anda sendiri dengan Seerr dan zurg](../zurg/guides/acquisition.md)

## Atur pustaka Anda {#organize-your-library}

- [Atur file di `__magic__`](../zurg/guides/magic.md) atau [ganti nama file dan rilis](../zurg/guides/renaming.md)
- [Ekspor dan impor pustaka debrid lokal](../zurg/guides/local-libraries.md)
- [Tambahkan subtitle dengan Bazarr](../zurg/guides/subtitles.md) atau [buat koleksi dengan Kometa dan rex](../rex/kometa.md)

## Bandingkan alat dan pindahkan pustaka {#migration}

- [Bandingkan zurg dengan server lain](../zurg/compare.md) atau [bandingkan alternatif NZBDav untuk Plex](nzbdav-alternatives.md)
- [Pindah dari plex_debrid](plex-debrid-migration.md)
- [Rencanakan migrasi ke zurg](../zurg/migrate/index.md) sebelum beralih dari [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) atau [streamnzb](../zurg/migrate/streamnzb.md)
- [Pindah dari Plex ke rex](../rex/from-plex.md) dan [bawa riwayat tontonan kamu](../rex/import-watched.md)

## Buat addon rex {#build-a-rex-addon}

- [Pelajari cara kerja add-on](../rex/addons.md)
- Ikuti tutorial untuk [video rumahan](../rex/addon-home-videos.md), [musik](../rex/addon-music.md) atau [IPTV](../rex/addon-iptv.md)
- [Tambahkan subtitle, chapter, dan playlist](../rex/addon-more.md)

## Pemecahan masalah dan bantuan {#help}

- [Stremio berkata “Torrent is being downloaded to debrid”](torrent-being-downloaded-to-debrid.md)
- [Sonarr berkata “Downloaded - Waiting to Import”](sonarr-stuck-importing.md)
- [Minta bantuan untuk DMM, zurg atau rex](remote-help.md)
