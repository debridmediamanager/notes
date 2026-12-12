# zurg

zurg menyatukan akun debrid dan perpustakaan Usenet Anda dalam satu folder virtual. Pemutar Anda membaca video saat diputar, jadi film 60 GB tidak membutuhkan ruang disk lokal sebesar 60 GB.

## Pengaturan {#setup}

[Pilih pengaturan Anda](../guides/choose-your-setup.md) jika Anda sedang memutuskan di mana akan menjalankan zurg. [Panduan instalasi](setup/index.md) membahas installer dan apa saja yang Anda butuhkan untuk setiap platform.

- **Di komputer** — [Linux](setup/linux.md), [macOS](setup/macos.md) atau [Windows](setup/windows.md)
- **Dalam container** — [Docker di Linux](setup/docker.md) atau [Unraid](setup/unraid.md)
- **Di ponsel atau TV** — [zurg+rex untuk Android dan Google TV](guides/android.md)

## Penyedia {#providers}

[Tambahkan akun](providers/index.md) saat pengaturan awal, di dashboard, atau di `config.yml`. Pilih layanan Anda untuk kredensial dan pengaturannya.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) atau [Offcloud](providers/offcloud.md)
- **Usenet** — [Server berita Anda sendiri](providers/usenet.md) atau [Usenet yang dihosting TorBox](providers/torbox-nzb.md)

Untuk batas akun dan server berita yang disertakan, lihat [batas TorBox](providers/torbox-limits.md), [server berita TorBox](providers/torbox-news-server.md) dan [server berita ElfHosted](providers/elfhosted-news-server.md).

## Panduan {#guides}

[Jelajahi semua panduan zurg](guides/index.md) atau pilih tugas.

- **Tonton** dengan [Plex Media Server](guides/plex.md), [aplikasi rex dan Plex](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) atau [Stremio](guides/stremio.md).
- **Otomatiskan permintaan** dengan [Sonarr dan Radarr](guides/index.md#automation), [daftar keinginan DMM](guides/dmm-wanted.md) atau [Seerr](guides/acquisition.md).
- **Atur file** di [`__magic__`](guides/magic.md) atau [ganti nama rilis](guides/renaming.md).

## Migrasi {#migrating}

[Bandingkan media server](compare.md) atau [rencanakan migrasi ke zurg](migrate/index.md). Periksa apa yang terjadi pada path file, riwayat tontonan, dan poster kustom sebelum berpindah.

## Referensi {#reference}

Referensi [zurg](reference/index.md) mencakup [konfigurasi](reference/config.md), [perintah](reference/cli.md), [tag](reference/tags.md), [server MCP](reference/mcp.md), [identitas keluar](reference/outbound-identity.md), dan [changelog](reference/changelog.md).

| Alamat pustaka | Gunakan untuk |
|---|---|
| `/dav/` | Klien WebDAV dan mount rclone |
| `/http/` | Menjelajahi pustaka di peramban web |
| `/infuse/` | WebDAV untuk Infuse |
| `/strm/` | URL bertanda tangan di dalam file `.strm` |

## Internal {#internals}

[Jelajahi internal zurg](internals/index.md) untuk arsitektur, hasil pengukuran performa, protokol klien, dan pengujian.

[Unduh zurg](https://zurg.debridmediamanager.com/id/download.html) · [Sponsor](https://gatekeeper.debridmediamanager.com/) · [Dapatkan bantuan](../guides/remote-help.md)
