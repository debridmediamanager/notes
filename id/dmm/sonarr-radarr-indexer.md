# Indexer apa yang harus saya pakai di Sonarr dan Radarr untuk debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Gunakan **feed Torznab DMM** dengan **zurg** sebagai download client. Feed ini menampilkan rilis yang sudah ada di cache layanan debrid Anda. Sonarr atau Radarr mengambil salah satunya, lalu zurg memasukkannya ke akun debrid Anda. Episode atau film akan diimpor beberapa detik kemudian. Tidak ada yang diunduh, dan proses grab tidak pernah menunggu torrent yang tidak punya seeder. Untuk Usenet, feed **Newznab** dari DMM melakukan tugas yang sama. Kedua feed ini diperuntukkan bagi [sponsor DMM](../guides/sponsorship.md) dan memerlukan API key DMM Anda.

## Feed yang mana? {#which-feed}

Setiap feed berupa URL. Pasang yang sesuai dengan layanan Anda di Sonarr, Radarr, atau Prowlarr:

| Layanan Anda | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Feed Real-Debrid, AllDebrid, dan Debrid-Link berasal dari catatan DMM sendiri. Untuk TorBox, Premiumize, dan Offcloud, kunci layanan Anda harus ditautkan dulu: di halaman [Torznab](https://debridmediamanager.com/torznab) DMM, gunakan **Link a provider key**.

Setiap rilisan yang sudah ter-cache menampilkan **100 seeders**. Hapus `/cached` dari URL untuk mendapatkan semua rilisan yang diketahui DMM, dengan yang sudah ter-cache di urutan pertama. Rilisan yang belum ter-cache harus diunduh dulu ke layanan debrid Anda sebelum bisa diputar. Halaman [Torznab](https://debridmediamanager.com/torznab) DMM mencantumkan lebih banyak kombinasi.

## Yang kamu butuhkan {#what-you-need}

- **Sebuah sponsorship.** Jadi sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/). Dari situ kamu dapat API key DMM. Key 64 karakter yang sama juga bisa dipakai untuk Torznab dan Newznab.
- **zurg sebagai download client.** zurg menjawab Sonarr dan Radarr sebagai qBittorrent untuk torrent dan sebagai SABnzbd untuk Usenet. Keduanya ada di build nightly zurg, yang juga memakai sponsorship yang sama.

## Tambahkan feed ke Sonarr atau Radarr {#add-the-feed-to-sonarr-or-radarr}

1. Di Sonarr atau Radarr, buka **Settings**, lalu **Indexers**, dan tekan **+**.
2. Pilih **Torznab**.
3. Isi:
   - **Name**: `DMM`
   - **URL**: feed untuk layanan Anda dari tabel di atas
   - **API Path**: `/api`
   - **API Key**: API key DMM Anda
4. Tekan **Test**. Tanda centang hijau berarti DMM sudah merespons. Tekan **Save**.

Untuk Usenet, pilih **Newznab** di langkah 2 dan gunakan `https://debridmediamanager.com/api/newznab` sebagai URL. Sisanya sama.

**Pakai Prowlarr?** Buka **Indexers**, tekan **Add Indexer** dan pilih **Generic Torznab**. Isi **Url**, **API Path** dan **API Key** dengan cara yang sama, tekan **Test** lalu simpan. Prowlarr kemudian meneruskan feed ke Sonarr dan Radarr sendiri.

## Tambahkan zurg sebagai download client {#add-zurg-as-the-download-client}

Indexer menemukan rilis. zurg adalah yang memasukkannya ke akun debrid kamu dan membuat Sonarr serta Radarr bisa mengimpor tanpa menyalin apa pun.

- Torrent: [Sonarr dan Radarr dengan torrent](../zurg/guides/sonarr-radarr-torrents.md). zurg menjawab sebagai qBittorrent.
- Usenet: [Sonarr dan Radarr untuk Usenet](../zurg/guides/sonarr-radarr.md). zurg menjawab sebagai SABnzbd.

Dengan keduanya sudah diatur, sebuah grab dari feed Real-Debrid sudah ada di pustaka Radarr 10 detik setelah dikirim.

## Ketika ada yang salah {#when-something-is-wrong}

| Yang Anda lihat | Yang harus dilakukan |
|---|---|
| **Test** menampilkan `Invalid API Key` | API key DMM salah atau terpotong. Salin lagi dari halaman [Torznab](https://debridmediamanager.com/torznab) DMM atau [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM juga menolak key yang masa sponsorship-nya sudah habis. Perpanjang di gatekeeper. |
| `Invalid API Key` pada feed TorBox, Premiumize atau Offcloud, padahal key-nya berfungsi di layanan lain | Key untuk layanan tersebut belum ditautkan. DMM menjawab `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Tautkan di bagian **Link a provider key** pada [halaman Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL-nya diakhiri `/api`. Sonarr dan Radarr menambahkan **API Path** sendiri. Hapus `/api` dari URL. |
| Pencarian tidak menemukan apa pun | DMM belum punya rilis cached untuk judul itu di layanan Anda. Coba URL tanpa `/cached`, atau cari judulnya di [DMM](https://debridmediamanager.com). |
| Grab gagal atau tidak pernah diimpor | Itu masalah di download client. Lihat panduan pemecahan masalah di [Sonarr dan Radarr dengan torrent](../zurg/guides/sonarr-radarr-torrents.md). |

Masih mentok? Tanyakan di forum **dmm-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah saya perlu Prowlarr? {#do-i-need-prowlarr}

Tidak. Tambahkan feed langsung ke Sonarr dan Radarr. Prowlarr hanya menghemat mengetik dua kali.

### Apakah saya perlu indexer lain? {#do-i-need-other-indexers}

Tidak di awal. Nanti kamu bisa menambahkan indexer torrent sendiri di samping DMM. Rilis dari indexer tersebut akan melewati zurg dengan cara yang sama.

### Apakah Seerr bisa dipakai dengan ini? {#does-seerr-work-with-this}

Ya. Seerr, Overseerr, dan Jellyseerr juga bisa memakai DMM sebagai pengganti Sonarr dan Radarr. Lihat [Seerr melalui DMM](seerr.md).

### Apakah ada indexer gratis dari DMM? {#is-there-a-free-indexer-from-dmm}

Feed adalah fitur khusus sponsor. Tanpa sponsor, cari di [DMM](https://debridmediamanager.com) langsung dan tambahkan rilis ke akun debrid Anda dari sana. Dengan Real-Debrid, build publik gratis dari zurg kemudian [me-mount-nya sebagai drive](../zurg/guides/mount-real-debrid.md) untuk Plex.
