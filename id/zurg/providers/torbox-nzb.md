# TorBox hosted Usenet

`type: torbox_nzb`

Dengan paket TorBox Pro, TorBox mengurus bagian Usenet untuk kamu. zurg
mengirim file `.nzb` di watch directory-nya ke akun TorBox kamu. TorBox
mengambil setiap rilis, memperbaikinya, lalu menyajikannya seperti unduhan
TorBox lainnya. zurg menampilkan apa yang diambil TorBox di mount, berdampingan
dengan konten lainnya. Tidak perlu akun news server, dan tidak ada artikel
Usenet yang di-decode di mesin kamu.

Ini bukan [news server TorBox](torbox-news-server.md). Itu adalah login untuk
backend `nzb`, yang membaca artikel sendiri dan dibahas di [Usenet](usenet.md).
Itu juga bukan entri `torbox`. Entri itu menampilkan torrent kamu, dan dibahas
di halaman [TorBox](torbox.md).

## Yang kamu butuhkan {#what-you-need}

- **Paket TorBox Pro.** Paket yang lebih rendah tidak menerima NZB.
- **API key TorBox Anda** dari [torbox.app/settings](https://torbox.app/settings).
  Ini adalah key yang sama dengan yang dipakai entri `torbox`.
- **zurg nightly terbaru.** Nightly memerlukan sponsorship yang aktif.
- **Host biasa.** zurg+rex Android, yaitu Plex server di ponsel Anda, tidak memiliki backend `torbox_nzb`. Di perangkat Android, putar NZB yang dihosting TorBox melalui TorBox Cast di DMM atau addon Kodi sebagai gantinya.

## Atur konfigurasinya {#configure-it}

Entri ini menerima `token`; tidak ada blok `nntp`. `watchlist` tidak bisa diatur di dalamnya, karena akun NZB tidak bisa menambahkan torrent.

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

Pada instalasi container yang baru, simpan kunci Anda di `~/zurg/secrets/torbox` terlebih dahulu, lalu biarkan setup membacanya.

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

Pada instalasi yang sudah memiliki `config.yml`, Anda juga bisa menggunakan **Add provider** di Dashboard pada `http://localhost:9999/config/` lalu pilih `torbox_nzb`. Apa pun cara yang dipakai, restart zurg setelahnya.

```bash
docker compose restart zurg
```

## Cara NZB masuk {#how-nzbs-get-in}

Semua yang masuk ke entri `nzb` masuk ke sini dengan cara yang sama. Aksi TorBox di DMM adalah satu-satunya jalur yang melewati zurg.

- **Direktori pantau.** Taruh file ke `nzbs/` di samping config (`~/zurg/nzbs/` di host, `/config/nzbs/` di dalam container). zurg akan mengirimkannya ke TorBox.
- **Sonarr dan Radarr** lewat endpoint yang kompatibel dengan SABnzbd milik zurg. Lihat [Sonarr and Radarr for Usenet](../guides/sonarr-radarr.md).
- **Akuisisi.** Indexer Newznab, DMM Wanted, dan daftar pantauan akan mengambil konten ke sini. Lihat [Acquisition](../guides/acquisition.md).
- **Aksi TorBox di DMM** pada hasil Usenet mengirim NZB langsung ke TorBox. Rilisnya juga muncul di zurg, tapi zurg tidak menyimpan NZB untuknya, jadi tombol repair tidak bisa mengambilnya lagi setelah TorBox menghapusnya.

Posting yang tidak bisa diambil TorBox akan dilaporkan ke Sonarr atau Radarr sebagai unduhan gagal. Klien akan memasukkan rilis itu ke daftar blokir dan mencari lagi.

## Yang berbeda dari `nzb` {#what-differs-from-nzb}

- **Tidak ada akun berita.** Tidak ada kuota koneksi yang perlu diatur dan tidak ada masa retensi penyedia yang perlu dipertimbangkan. Spool TorBox sendiri yang menentukan dari mana sebuah posting bisa diambil.
- **Tidak ada artikel yang didekode di sini.** TorBox mengambil seluruh rilis. Pengambilan artikel, perbaikan PAR2, cache artikel, dan pemeriksaan artikel tidak berlaku. Cache disk untuk arsip yang sudah didekode tetap berlaku. Sebuah unduhan diperiksa berdasarkan apakah TorBox sudah mengambilnya.
- **Cache 30 hari.** Rilis yang sudah diambil orang lain di TorBox langsung siap. TorBox menghapus rilis 30 hari setelah TorBox menyimpannya di cache. Tombol perbaikan di dasbor mengambilnya lagi dengan memposting ulang NZB-nya, jadi simpan berkasnya di `nzbs/`. zurg tidak pernah memposting ulang sendiri, karena TorBox menganggap pengunduhan ulang otomatis sebagai penyalahgunaan.
- **Unduhan Anda tetap ada.** Sejak nightly 28 Desember 2026, menghapus sebuah rilis, atau NZB-nya dari `nzbs/`, juga menghapus unduhan di TorBox yang diposting zurg. Unduhan dari NZB yang sama yang sudah ada di akun sebelumnya tetap dibiarkan, dan sejak itu tercatat sebagai apa adanya. Sebelum setiap posting, zurg membaca daftar akun dan antreannya untuk membedakan keduanya. Jika tidak bisa membedakan, zurg hanya menghapus unduhan itu setelah gagal atau kedaluwarsa. Unduhan yang masih berfungsi dibiarkan dan tetap memakai slot atau tempatnya di akun sampai Anda menghapusnya di TorBox. Hal ini berlaku untuk NZB yang diposting oleh zurg versi lama, dan untuk unduhan yang menunggu di antrean TorBox sebelum mulai. Log menyebutkan setiap unduhan yang dibiarkan.
- **Satu slot per NZB yang sedang berjalan.** Posting yang masih diambil TorBox memakai satu dari slot aktif paket Anda. Entri `torbox` dengan kunci yang sama memakai slot yang sama untuk torrent-nya.
- **60 posting per jam.** TorBox menerima 60 NZB baru per jam untuk setiap kunci. Tumpukan besar, misalnya seluruh isi `nzbs/` saat pertama kali dijalankan, akan habis dalam hitungan jam.

## Hanya mengambil apa yang sudah ada di TorBox {#taking-only-what-torbox-already-holds}

`cached_only` nonaktif secara default, dan TorBox mengambil setiap NZB yang diberikan. Dengan `cached_only: true`, setiap NZB dikirim dengan `add_only_if_cached` dari TorBox, sehingga TorBox hanya menerima rilis yang sudah ia simpan. Rilis seperti itu siap begitu TorBox mendaftarkan file-filenya. Jika tidak ada di cache, TorBox tidak membuat apa pun: tidak ada unduhan, tidak ada entri antrean, tidak ada slot. Rilis tersebut tercatat sebagai failed dengan pesan "not cached: TorBox does not have this NZB cached and cached_only is on". Sonarr dan Radarr melihat unduhan gagal di riwayat SABnzbd, jadi mereka memasukkannya ke blocklist dan mencari lagi. Acquisition lanjut ke rilis berikutnya dan tidak memasukkan kegagalan cache ini ke informasi yang ia sampaikan ke DMM tentang rilis tersebut. NZB yang Anda letakkan sendiri di `nzbs/` tetap tercatat sebagai failed. Sebuah kegagalan cache tidak dikirim ulang sampai file berubah atau zurg dimulai ulang, karena pengiriman tetap memakan salah satu dari 60 pengiriman per jam. Tombol repair di dashboard selalu mengirim tanpa flag tersebut, karena fungsinya memang meminta TorBox mengambil ulang sebuah rilis.

## Satu akun NZB per instance {#one-nzb-account-per-instance}

Sebuah instance hanya boleh berisi satu entri `nzb` atau satu entri `torbox_nzb`, tidak boleh keduanya. Jika keduanya ada, setiap file di `nzbs/` akan terdaftar dua kali. Untuk menjalankan keduanya, beri jenis yang satunya lagi instance sendiri dengan direktori kerja sendiri. Jika `dmm_api_key` dipasang di kedua instance, [matikan sumber `dmm-wanted` di salah satu](../guides/dmm-wanted.md#two-zurgs-on-one-key), atau setiap judul Wanted akan diambil dua kali. Keduanya bisa berjalan berdampingan dengan akun debrid Anda.

Addon Stremio dari zurg mengirim pilihannya ke akun NZB mana pun yang dimiliki instance. Dengan `torbox_nzb`, rilisan yang sudah ada di TorBox akan mulai diputar dalam waktu tunggu addon, selama tidak ada post NZB lain yang sedang menunggu. Rilisan yang belum di-cache harus selesai diproses di TorBox dulu, dan itu membutuhkan waktu lebih lama dari yang biasanya ditunggu pemutar.

## Cek apakah sudah berhasil {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

Jika hanya ada satu akun, folder akunnya sendiri tidak ditampilkan di daftar root mount, sehingga mount menampilkan file yang sama di bawah `__all__`. Nama direktori mengikuti nama entri, yang secara default adalah tipenya.
