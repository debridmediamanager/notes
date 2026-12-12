# panduan zurg {#guides}

Baru mengenal zurg? [Pasang di host Anda](../setup/index.md) dan [tambahkan provider](../providers/index.md) dulu.

## Menyiapkan pustaka {#set-up-the-library}

- [Pasang Real-Debrid sebagai drive](mount-real-debrid.md)
- [Hubungkan akun Usenet Anda dan tambahkan NZB](usenet.md)
- [Jalankan zurg, Plex, dan rex dengan Docker Compose](docker-compose.md)
- [Jalankan zurg+rex di Android dan Google TV](android.md)

## Menghubungkan pemutar {#connect-a-player}

- **Plex** — [Real-Debrid di Plex](../../guides/real-debrid-plex.md), [Usenet di Plex](usenet-plex.md), [Pengaturan dan pemindaian Plex](plex.md) atau [rex dengan zurg](../../rex/with-zurg.md)
- **Jellyfin dan Emby** — [TorBox di Jellyfin](torbox-jellyfin.md), [Usenet di Jellyfin](usenet-jellyfin.md), [Pengaturan Jellyfin](jellyfin.md) atau [Laporan pemindaian Jellyfin dan Emby](library-scan-report.md)
- **Stremio** — [Cari Usenet dengan addon zurg](stremio.md)

## Mengotomatisasi pencarian dan impor {#automation}

- **Pencarian Sonarr dan Radarr.** Atur zurg sebagai download client untuk [torrent](sonarr-radarr-torrents.md) atau [Usenet](sonarr-radarr.md). [Tambahkan DMM sebagai indexer](../../dmm/sonarr-radarr-indexer.md) atau [ikuti sebuah daftar](import-lists.md).
- **Pencarian zurg.** [Biarkan zurg mencari rilis](sonarr-radarr-fetch.md) untuk judul-judul yang Anda pantau di Sonarr dan Radarr.
- [Atur Whisparr](whisparr.md)
- [Atasi impor Sonarr yang macet](../../guides/sonarr-stuck-importing.md)

## Mengikuti daftar tonton dan permintaan {#follow-watchlists-and-requests}

- [Ambil daftar keinginan DMM Anda](dmm-wanted.md)
- [Hubungkan watchlist Plex Anda](plex-watchlist.md)
- [Gunakan indexer Anda sendiri untuk watchlist dan Seerr](acquisition.md) atau [kirim permintaan Seerr ke DMM](../../dmm/seerr.md)

## Mengatur file dan subtitle {#organize-files-and-subtitles}

- [Atur file di `__magic__`](magic.md)
- [Ganti nama rilis atau file](renaming.md)
- [Ekspor dan impor pustaka lokal](local-libraries.md)
- [Tambahkan subtitle dengan Bazarr](subtitles.md)
