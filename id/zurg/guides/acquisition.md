# Sumber akuisisi {#acquisition-sources}

Watchlist Plex kamu, [daftar keinginan DMM](#dmm-wanted-list), [Seerr](https://github.com/seerr-team/seerr)
[Radarr](https://radarr.video) dan [Sonarr](https://sonarr.tv) memakai satu mesin akuisisi. Mesin ini melacak progres,
percobaan ulang, dan konfirmasi. Hasil Newznab menjadi NZB untuk backend Usenet zurg. Hasil Torznab
menjadi info hash untuk akun debrid. Lihat [Newznab dan Torznab](#newznab-and-torznab).

Mesin hanya mengonfirmasi grab setelah memeriksanya. NZB harus sampai ke news server. Pada akun `torbox_nzb`,
TorBox yang harus mengambilnya. Torrent harus muncul di library beserta file-filenya. Lihat
[Memverifikasi grab](#verifying-a-grab).

Release yang di-grab zurg menyimpan id dari judul yang di-grab, semuanya, yang dipakai Plex untuk mencocokkan judul:
IMDb, TMDB, dan untuk show, TVDB. Release itu tidak pernah dikenali ulang dari namanya. Id tersebut menggantikan id
yang diberikan DMM atau nama release, kecuali id yang kamu atur sendiri secara manual. Release yang sudah ada di library
saat zurg memilihnya mungkin ditambahkan untuk judul lain, jadi id tersebut hanya dipakai kalau release itu belum punya id
atau id-nya sama. Jika [`rex_url`](../reference/config.md#rex) diatur, film yang di-grab dikirim ke rex sebagai film itu,
dengan id tersebut, meskipun DMM tidak bisa menempatkannya. Episode dari show tetap diberi nomor sesuai penempatan DMM
dan membawa id show. Saat start, zurg melakukan hal yang sama untuk setiap release yang di-grab oleh job tersimpan
sebelumnya, sehingga release yang kehilangan id sebelum perubahan ini ikut diperbaiki.

## Konfigurasi {#configuration}

```yaml
acquisition:
  quality: best
  prefer: usenet          # usenet (default), torrents, or best
  best_first: false       # true makes Radarr and Sonarr take the profile's best quality first
  max_nzb_age_days: 0     # skip Usenet posts older than this many days; 0, the default, takes any age
  max_size_gb: 0          # a cap on a film or episode, and each episode of a season pack; 0, the default, is none
  max_season_size_gb: 0   # a cap on each season a pack holds; 0, the default, is none
  exclude_words: [DV, HDR10+]  # never take a release whose name says these
  require_words: [REMUX]       # take only releases whose name says one of these
  prefer_words: [FraMeSToR]    # take a release whose name says these first, within its resolution
  rank_groups: true       # default; then the better release groups first, by TRaSH Guides' tiers
  check_streams: true     # default; set aside a release whose streams contradict its name
  upgrades: true          # default; swap a DMM wanted film for a better release when one comes out
  report_history: true    # default; tell DMM's wanted list what was taken and turned down
  upload_nzbs: true       # default; send DMM an NZB it asks for, anonymized
  audio_languages: [original]  # take only releases with this audio (any one), read from the streams
  subtitle_languages: [en]     # and with these subtitles
  audio_or_subtitles: false    # true: either list is enough
  strict_languages: false      # true: refuse a release whose languages cannot be confirmed
  concurrency: 8          # titles worked on at once (default 8, at most 200)
  indexer_concurrency: 3  # calls to one indexer at once (default 3, at most 16)
  pause_while_streaming: false  # true holds new downloads while zurg is streaming
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
      # type: newznab      # default, a Usenet indexer
    - name: my-trackers
      url: https://prowlarr.example
      api_key: YOUR_PROWLARR_API_KEY
      type: torznab        # a torrent indexer, handed to a debrid account
    - name: zilean
      url: http://zilean:8181/torznab
      type: torznab        # no api_key: Zilean takes none, and is asked without one
  sources:
    - name: plex-watchlist
      type: plex_watchlist
      enabled: true
      check_every_secs: 60
      remove_after_grab: true   # default; false keeps the watchlist intact
      only_new_items: true      # default; false works through the existing list
    - name: requests
      type: seerr
      enabled: true
      url: http://seerr:5055
      api_key: YOUR_SEERR_API_KEY
      check_every_secs: 60
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Radarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Sonarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
```

Jalankan ini pada instance zurg dengan provider `nzb` atau akun `torbox_nzb` (TorBox Pro), akun debrid yang menerima torrent, atau keduanya. NZB dari indexer Newznab akan masuk ke direktori `nzbs/`. Akun `torbox_nzb` tidak punya news server untuk dicek; unduhan di sana diverifikasi dari apakah TorBox sudah berhasil mengambilnya. Torrent dari indexer Torznab dikirim ke akun debrid. Torrent hanya ditambahkan jika akun debrid itu sudah punya cache-nya. Jika tidak ada satu pun dari kedua jenis akun ini, sumber tidak akan berjalan. Halaman acquisition akan menjelaskan alasannya. Plex memerlukan `plex_token` yang sudah ada. Seerr memerlukan base URL dan API key-nya sendiri, terlepas dari pengaturan Plex apa pun di zurg. Subpath URL dan URL yang diakhiri dengan `/api/v1` didukung. Radarr memerlukan base URL-nya (URL base seperti `/radarr` dan `/api/v3` di akhir URL juga boleh), API key-nya dari **Settings > General**, dan `library_path` jika Radarr melihat mount zurg di path yang berbeda: lihat [Perilaku Radarr](#radarr-behavior). Sonarr menggunakan tiga pengaturan yang sama: lihat [Perilaku Sonarr](#sonarr-behavior).

Keduanya dibaca saat zurg dimulai, sama seperti bagian lain dari blok ini. `indexer_concurrency` mencakup pencarian dan unduhan NZB sekaligus, karena indexer membatasi penggunaan per key, bukan per endpoint. API key indexer sering dipakai bersama, dan tiga panggilan per key adalah angka yang terbukti aman pada key yang juga melayani aplikasi lain.

Jaga agar nama dan URL Seerr tetap sama: keduanya mengidentifikasi antrean yang tersimpan. Mengganti API key Seerr tidak akan menghapus antreannya. Restart setelah menambah sumber atau mengubah URL atau kredensialnya. Pengaturan `watchlist:` dan `plex_watchlist_enabled` yang sudah ada tetap berfungsi melalui adapter `plex-watchlist` otomatis. Sumber `plex_watchlist` yang eksplisit, meskipun dinonaktifkan, menggantikan sakelar aktivasi lama. Hanya satu sumber Plex yang dapat menggunakan akun Plex yang dikonfigurasi. Pengaturan pencarian bersama akan kembali ke `watchlist:` dan default-nya; indexer yang tidak dicantumkan akan kembali ke indexer watchlist/Stremio.

## Mengecualikan rilis berdasarkan nama {#excluding-releases-by-name}

```yaml
acquisition:
  exclude_words: [DV, HDR10+]
```

`exclude_words` berisi daftar kata yang tidak boleh ada di nama release mana pun yang diambil.
Gunakan ini untuk menghindari Dolby Vision atau HDR10+ pada player yang tidak bisa menampilkannya
sambil tetap mengambil 4K. Ini berlaku untuk semua sumber, yaitu
watchlist Plex, Seerr, Radarr, dan Sonarr. Ini berlaku untuk hasil Usenet maupun torrent. Release
yang dikecualikan tidak akan pernah diunduh, disimpan, ditambahkan ke akun debrid, atau
dikirim ke Radarr atau Sonarr. Kosongkan saja jika Anda tidak ingin mengecualikan apa pun. zurg membacanya
saat startup, sama seperti pengaturan lain di `config.yml`.

## Menyimpan rilis Dolby Vision dengan HDR {#keeping-dolby-vision-releases-with-hdr}

Jika player Anda memerlukan fallback HDR, atur opsi-opsi ini di config.yml sesuai kebutuhan lalu restart zurg. Keduanya default ke false.

```yaml
acquisition:
  exclude_dv_only: true
  exclude_disc_images: false
```

Dengan `exclude_dv_only`, rilis yang berlabel DV, DoVi atau Dolby Vision harus memiliki label HDR, HDR10, HDR10+ atau HDR10Plus di mana saja dalam nama yang sama. `DV.HDR10` dan `HDR.DV` lolos. `DV.HYBRID` saja tidak. Pengecekan ini dilakukan pada judul dari indexer dan nama torrent di akun Anda. Label tidak bisa menjamin bahwa video yang sebenarnya dapat diputar di perangkat Anda.

Hapus DV dari `exclude_words` jika Anda ingin hybrid. Pengecualian eksplisit tetap berlaku, sehingga `exclude_words: [DV]` menolak kedua jenis tersebut.

## Mengecualikan disc penuh {#excluding-full-discs}

Atur `acquisition.exclude_disc_images: true` di config.yml untuk melewati disc penuh selama akuisisi otomatis. Nilai defaultnya adalah false. Restart zurg setelah mengedit.

Pencarian memeriksa nama rilis untuk BDMV, ISO, BD25, BD50, BD66, BD100, serta COMPLETE BLURAY atau COMPLETE UHD BLURAY. Nama yang bertanda x264, x265, REMUX, BDRip atau BluRayRip tetap memenuhi syarat. Setelah grab, zurg memeriksa file yang dipilih untuk mencari image ISO dan folder BDMV atau VIDEO_TS, meskipun judul dipotong oleh indexer. Disc yang ditemukan pada tahap itu sudah telanjur memakan biaya grab. Transport stream berdiri sendiri atau label BluRay saja tidak dihitung.

## Mewajibkan kata dalam nama rilis {#requiring-words-in-release-names}

```yaml
acquisition:
  require_words: [REMUX]
```

Dengan `require_words` diatur, zurg hanya mengambil rilis yang namanya memuat setidaknya satu dari kata atau frasa ini. Pakai satu entri seperti `REMUX` jika hanya ingin remux.
Pencocokan kata sama seperti pada `exclude_words`: kata utuh, tanpa membedakan huruf besar dan kecil. Biarkan kosong jika tidak ingin mensyaratkan apa pun.

Filter ini berlaku untuk nama rilis dalam pencarian torrent dan Usenet otomatis dari semua sumber, dan filter lainnya tetap berlaku. Jika tidak ada rilis yang cocok, judul tetap berada di daftar keinginan dan zurg akan mencari lagi nanti. Filter ini juga mematikan cadangan stream film. Rilis yang kamu pilih sendiri di DMM tetap diambil meskipun tidak memuat kata-kata tersebut.

Untuk mengaturnya, isi **Require Words** di halaman konfigurasi dasbor, dan filter ini akan berlaku mulai pencarian berikutnya. Jika kamu mengubah `config.yml` secara manual, restart zurg.

## Menjeda unduhan saat Anda menonton {#pausing-downloads-while-you-watch}

```yaml
acquisition:
  pause_while_streaming: true
```

Nyalakan ini jika unduhan baru mengganggu pemutaran. zurg kemudian tidak memulai
pekerjaan akuisisi baru selama sedang melayani film atau episode, atau selama
sepuluh detik setelah pembacaan terakhir. [Halaman akuisisi](#watching-it-work)
menampilkan **waiting for streaming to stop** di samping judul yang antre.
Menunggu tidak dihitung sebagai percobaan yang gagal.

Fitur ini nonaktif secara default dan berlaku untuk Usenet maupun torrent. Mulai
ulang zurg setelah mengubahnya. Pekerjaan yang sudah berjalan akan selesai, dan
NZB serta torrent yang Anda tambahkan sendiri ke zurg tetap diproses. Rilis yang
Anda pilih dengan **Send to zurg** di DMM ikut menunggu seperti pekerjaan lainnya.
Pemindaian pustaka yang membaca file juga bisa menahan antrean. zurg tidak dapat
melihat pemutaran yang langsung menuju penyedia debrid Anda setelah redirect,
sehingga pemutaran jenis itu tidak menjeda apa pun.

## Mengutamakan rilis berdasarkan nama {#preferring-releases-by-name}

```yaml
acquisition:
  prefer_words: [FraMeSToR, CiNEPHiLES]
```

`prefer_words` mendaftar kata-kata, seperti nama grup rilis, yang membuat sebuah rilis didahulukan di antara rilis dengan resolusi yang sama. Pencocokannya sama seperti `exclude_words`: kata utuh, tanpa membedakan huruf besar dan kecil. Daftar ini berupa urutan: rilis dengan kata pertama didahulukan dari rilis dengan kata kedua, dan seterusnya. Ini adalah preferensi, bukan filter. Jika tidak ada rilis yang memiliki salah satu kata tersebut, zurg mengambil rilis yang akan diambilnya tanpa kata-kata itu.

Rilis yang diutamakan tidak pernah mendahului resolusi. Dengan `quality: best`, rilis 2160p dari grup mana pun tetap didahulukan dari rilis 1080p yang diutamakan, dan dengan `quality: 1080p`, rilis 2160p yang diutamakan tidak mendahului rilis 1080p. Peningkatan ke resolusi yang lebih tinggi tetap terjadi jika grup yang diutamakan tidak punya rilis di resolusi tersebut.

Ini berlaku untuk setiap sumber dan untuk hasil Usenet maupun torrent. Dengan sumber `radarr` atau `sonarr`, profil tetap harus menerima rilis yang diutamakan. Saat Radarr atau Sonarr memakai zurg sebagai download client, merekalah yang memilih rilisnya sendiri, dan `prefer_words` tidak berlaku di sana. Hapus saja jika tidak ingin mengutamakan apa pun.

Sebuah rilis film juga tidak pernah diambil jika nama rilisnya menyebut tahun yang selisihnya lebih dari satu dari tahun film tersebut, apa pun sumbernya. Beberapa indexer memasukkan postingan film tertentu di bawah id IMDb film lain: ada yang mencatat The Aswang Chronicles (2012) di bawah sekuelnya tahun 2014. Nama tanpa tahun tidak ditolak karena alasan ini. Untuk daftar keinginan DMM, yang mengirimkan setiap judul sebuah film dikenal (asli, alternatif, dan terjemahan), rilis yang namanya tidak memuat salah satu judul tersebut secara utuh juga ditolak: ada indexer yang mencatat Przesluchanie (1982) di bawah An Affair (1982), dan `Rocky.2015` bukan *Rocky Horror Show Live*. Nama boleh berhenti di tempat subjudul sebuah judul dimulai, setelah titik dua atau tanda hubung dengan spasi, sehingga `Diana.2021` cocok dengan *Diana: The Musical*. Aksen dan umlaut dicocokkan dalam kedua bentuk, sehingga `Les.Miserables` dan `Verwuenscht.nochmal` dihitung cocok.

Cara nama dicocokkan:

- **Hanya kata utuh.** Nama dibaca sebagai kata-kata yang terdiri dari huruf dan angka. Titik, spasi, tanda hubung, garis bawah, kurung siku, dan kurung biasa semuanya memisahkan kata. Huruf besar dan kecil tidak berpengaruh. `DV` mengecualikan `Avengers.Infinity.War.2018.DV.2160p.WEB.H265-RVKD` dan `Mortal_Kombat_II_2026_COMPLETE_BLURAY_2160p_DV_HDR_TrueHD`. Tidak mengecualikan `DVDRip`, `DVD9`, `Come and See DvD 1`, atau judul seperti *Adventures*, karena tidak satu pun dari itu memiliki kata DV.
- **Frasa dicocokkan secara berurutan.** `Dolby Vision` atau `DV HDR` cocok jika kata-kata itu berdampingan dengan urutan tersebut, apa pun pemisahnya.
- **Tanda `+` di akhir termasuk bagian kata.** `HDR10+` adalah kata tersendiri. Mengecualikan `HDR10` tidak menyentuh rilis HDR10+, dan mengecualikan `HDR10+` tidak menyentuh HDR10 biasa. Cantumkan keduanya untuk mengecualikan keduanya. Tanda `+` di antara dua kata berfungsi sebagai pemisah, seperti pada `DD+7.1` atau `DV+HDR10`.
- **Dua keluarga ejaan dihitung sebagai satu kata.** Satu ejaan dalam daftar akan mengecualikan semua ejaan dari keluarganya.

  | Tulis salah satu dari | Mengecualikan nama dengan salah satu dari |
  |---|---|
  | `DV`, `DoVi`, `Dolby Vision`, `DolbyVision` | `DV`, `DoVi`, `Dolby.Vision`, `Dolby-Vision`, `Dolby Vision`, `DolbyVision` |
  | `HDR10+`, `HDR10Plus` | `HDR10+`, `HDR10Plus` |

  Selain itu tidak ada alias. `HDR` mengecualikan nama dengan kata HDR dan tidak mengecualikan `HDR10`, `HDR10+`, atau `HDRip`. `WEB-DL` cocok dengan `WEB-DL`, `WEB.DL`, dan `WEB DL`, dan tidak cocok dengan `WEBDL`.
- **Hanya nama rilis yang dibaca.** Itulah judul yang dijawab indexer sebelum ada yang diunduh. Berkas di dalamnya tidak dibaca. Rilis Dolby Vision yang namanya tidak menyebutkannya tidak dikecualikan.

Mengecualikan sebuah kata tidak pernah memengaruhi resolusi. Dengan `DV` dikecualikan, rilis 2160p dengan HDR biasa atau HDR10 tetap diambil, dan `quality: 4k` tetap mendahulukan 2160p. Rilis yang dikecualikan dihitung sebagai tidak ditemukan. Pencarian film atau episode terus membuka halaman setiap indexer sampai terkumpul sepuluh rilis yang boleh diambil, indexer kehabisan hasil, atau sepuluh halaman sudah dibaca. Pencarian musim membaca satu halaman, dan mencari secara terpisah untuk setiap episode yang tidak ada di halaman itu. Judul yang semua rilisnya dikecualikan gagal dengan "no eligible releases", sama seperti judul yang semua rilisnya melebihi `max_size_gb`, dan akan dicoba lagi nanti. Permintaan 4K dari Seerr hanya mengambil rilis 2160p, sehingga ia menunggu jika setiap rilis 2160p dikecualikan.

### Pengecualian dan profil Radarr atau Sonarr {#exclusions-and-radarr-or-sonarr-profiles}

Dengan sumber `radarr` atau `sonarr`, pengecualian dijalankan lebih dulu. Release yang dikecualikan tidak pernah diberikan ke parser Radarr atau Sonarr. Skor custom format apa pun tidak bisa memunculkannya lagi, dan itu tidak dihitung sebagai penolakan oleh profile. Setiap release lain dinilai oleh profile seperti dijelaskan di [Perilaku Radarr](#radarr-behavior) dan [Perilaku Sonarr](#sonarr-behavior). Sebuah release harus lolos keduanya. Custom format yang memberi skor Dolby Vision di bawah minimum profile melakukan hal yang sama di dalam *arr, dan membiarkannya tidak berbahaya.

Upgrade mengikuti aturan yang sama. Jika satu-satunya release yang bisa menaikkan file ke cutoff profile-nya dikecualikan, file tetap di bawah cutoff dan pass upgrade zurg terus mencari tanpa mengambil apa pun. Ini terjadi ketika custom format memberi Dolby Vision skor tinggi dan skor cutoff membutuhkannya. Turunkan skor cutoff atau hapus skor itu dari custom format.

Saat Radarr atau Sonarr memakai zurg sebagai download client lewat blok `sabnzbd:` atau `qbittorrent:`, mereka mencari di indexer mereka sendiri dan memilih release sendiri. `exclude_words` tidak berlaku di sana. Kecualikan kata yang sama di *arr dengan custom format yang diberi skor di bawah minimum profile, atau **Must Not Contain** di release profile.

## Mengurutkan rilis berdasarkan grup {#ranking-releases-by-group}

```yaml
acquisition:
  rank_groups: true   # the default
```

Di antara rilisan dengan resolusi yang sama, zurg mengambil grup rilisan yang lebih baik lebih dulu. Ia memakai tingkatan dari [TRaSH Guides](https://trash-guides.info/), daftar yang sama dengan yang dipakai banyak pengaturan Radarr dan Sonarr:

| Urutan | Grup |
|---|---|
| 1 | Tier 01 (Remux, UHD Bluray, HD Bluray atau WEB) |
| 2 | Tier 02 |
| 3 | Tier 03 |
| 4 | Grup yang tidak diberi peringkat oleh TRaSH |
| Terakhir | Grup yang oleh TRaSH dicatat sebagai kualitas rendah (LQ), grup dual-audio yang buruk, dan grup yang menambahkan Dolby Vision atau HDR10+ yang tidak ada di sumber aslinya |

Urutan prioritas utamanya tetap sama:

- **Resolusi dulu.** Rilisan Tier 01 1080p tidak akan didahulukan atas rilisan 2160p jika memakai `quality: best`.
- **`prefer_words` dulu.** Grup yang Anda sebutkan namanya didahulukan dibanding grup Tier 01.
- **Unduhan Usenet yang lebih murah dulu.** Posting berkas tunggal tetap datang sebelum set arsip Tier 01, dan tingkatan itu menentukan di antara posting yang biayanya sama. Posting dari grup kualitas rendah tetap ditaruh paling akhir dalam resolusinya.
- **Tidak ada yang dibuang.** Judul yang hanya punya rilisan kualitas rendah tetap mendapatkan satu rilisan.

Fitur ini dimatikan untuk `quality: smallest`, yang berfokus pada ukuran, serta untuk sumber `radarr` dan `sonarr`, karena profil di kedua aplikasi itu sudah mengurutkan rilisan sendiri. Atur `rank_groups: false` untuk mematikannya.

Daftar TRaSH dicocokkan dengan grup yang ada di akhir nama rilisan, dibaca dengan cara yang sama seperti Radarr dan Sonarr membacanya. Pada 19.816 nama rilisan dari pustaka nyata, zurg sepakat dengan Radarr pada 99,6% dan dengan Sonarr pada 99,8%. Sebagian besar sisanya adalah nama yang tidak bisa dibaca grupnya oleh Radarr maupun Sonarr, misalnya nama yang berakhir `.REMUX.FraMeSToR` tanpa tanda hubung, di mana zurg tetap menemukan FraMeSToR.

## Rilis yang tidak sesuai dengan namanya {#releases-that-are-not-what-their-names-say}

```yaml
acquisition:
  check_streams: true   # the default
```

zurg membaca stream sebuah rilis dengan ffprobe dan menyingkirkannya bila isinya bertentangan dengan namanya. Ia hanya menolak yang membuat rilis lebih buruk daripada yang tertulis di namanya:

| Namanya tertulis | Disingkirkan bila rilisnya punya |
|---|---|
| 2160p | gambar di bawah 3000x1600 |
| 1080p | gambar di bawah 1600x900 |
| HDR, HDR10, HDR10+, DV atau Dolby Vision | gambar 8-bit, atau gambar SDR |
| TrueHD, DTS-HD MA atau DTS:X | hanya audio lossy, seperti AC-3 atau DTS biasa |
| Atmos | tidak ada audio TrueHD maupun E-AC-3 |

Yang tidak ditolak:

- **Sesuatu yang sama baiknya dengan nama lain.** Remux yang dinamai DTS-HD MA tapi berisi TrueHD tetap diambil.
- **Yang tidak bisa dibaca.** Banyak probe tidak mencantumkan colour transfer, dan ffprobe sebelum 4.4 tidak mencantumkan Dolby Vision. Sebuah rilis tidak pernah ditolak karena ada yang hilang dari probe-nya, hanya karena ada sesuatu di sana yang bertentangan dengan namanya.
- **Track komentar.** Track ini tidak dihitung sebagai audio film.
- **Disc.** Folder BDMV, ISO dan file `.m2ts` diprobe per klip, sering kali berupa extra, jadi tidak dinilai.
- **Satu episode yang buruk.** Season pack hanya ditolak bila setiap episodenya bertentangan dengan namanya.

Pengecekan ini berjalan di dua titik yang sama dengan [pengecekan bahasa](#how-a-release-is-judged): sebelum torrent ditambahkan, dengan probe yang sudah dimiliki DMM (membutuhkan `dmm_api_key`), dan setelah setiap grab, dengan probe-nya sendiri. Rilis yang disingkirkan diperlakukan seperti post yang mati. Rilis itu dihapus, kandidat berikutnya dicoba, dan dashboard menampilkan alasannya, misalnya "its name says HDR or Dolby Vision, but the picture is 8-bit". Dari 6.905 rilis di pustaka nyata dengan probe di DMM, pengecekan ini menyingkirkan 2. Atur `check_streams: false` untuk mematikannya.

## Memilih berdasarkan bahasa audio dan subtitle {#choosing-by-audio-and-subtitle-language}

```yaml
acquisition:
  audio_languages: [original]   # or [de], [de, en], ...
  subtitle_languages: [en]
```

`audio_languages` hanya mengambil rilis yang punya track audio dalam salah satu bahasa yang tercantum, dan `subtitle_languages` hanya mengambil rilis yang punya track subtitle dalam salah satunya. Biarkan salah satunya kosong jika tidak mau meminta apa pun. Keduanya berlaku untuk setiap sumber.

Setiap daftar juga berfungsi sebagai urutan: torrent dengan bahasa yang lebih awal didahulukan dibanding torrent yang hanya punya bahasa yang lebih belakang. `[de, original]` mengambil dub bahasa Jerman jika ada, dan bahasa asli jika tidak ada.

zurg membaca bahasa dari stream rilis, bukan dari namanya. Kebanyakan rilis tidak menyebutkan bahasanya: hampir tidak ada rilis Parasite yang bertuliskan KOREAN. Tulis kode ISO 639, dua atau tiga huruf: `en`, `eng`, `de`, `deu`, dan `ger` semuanya bisa dipakai. Nama seperti `german` akan ditolak saat startup.

Beberapa bahasa punya dub atau subtitle yang berbeda, dan kode tertentu bisa menunjuk salah satunya:

| Tulis | Untuk |
|---|---|
| `es-419`, `es-ES` | Spanyol Amerika Latin (Latino) atau Spanyol Kastilia |
| `pt-BR`, `pt-PT` | Portugis Brasil atau Portugis Eropa |
| `fr-CA`, `fr-FR` | Prancis Kanada (VFQ) atau Prancis dari Prancis (VFF, VFI) |
| `nl-BE` | Belanda Flam |
| `yue`, `cmn` | Kanton atau Mandarin |
| `zh-Hant`, `zh-Hans` | Subtitle Tionghoa Tradisional atau Sederhana (`zh-TW` dan `zh-HK` dibaca sebagai Tradisional, `zh-CN` sebagai Sederhana; untuk audio Kanton tulis `yue`) |
| `nb`, `nn` | Norwegia Bokmål atau Nynorsk |

Kode biasa mengambil semua variannya: `es` mengambil Latino dan Kastilia, `zh` mengambil Kanton dan Mandarin, `no` mengambil Bokmål dan Nynorsk. Bagian setelah bahasa yang tidak bisa dibaca zurg, misalnya `es-latam`, akan ditolak saat startup. zurg membaca varian sebuah track dari judulnya, karena stream tidak pernah menyimpannya dalam bentuk yang bisa dibaca zurg: "Latino", "Spanish (Latin American)", "Castellano", "French (Canada)", "VFQ", "Portuguese (Brazilian)", "Chinese (Cantonese)", "繁体中字". Track yang judulnya tidak menyebutkan apa pun tidak akan ditolak karena itu. Nama rilis menjadi penentu jika menyebutkannya, misalnya `Dual-Lat`, `[Castellano]`, `MULTi.VFQ`, `VF2`, `PT-BR`, atau `[ES-LA]`. Nama tidak pernah menolak apa pun, dan judul track lebih diutamakan daripada nama. Untuk `[es-419, es]`, zurg mengambil, secara berurutan: track yang judulnya Latino, track tanpa judul di rilis yang namanya Latino, track tanpa judul, track tanpa judul di rilis yang namanya Castellano, dan track yang judulnya Castellano. Untuk rumah tangga Amerika Latin:

```yaml
acquisition:
  audio_languages: [es-419, es]  # Latino first, then Castilian
  subtitle_languages: [es]
  audio_or_subtitles: true       # or any audio with Spanish subtitles
```

`audio_or_subtitles: true` mengambil rilis yang punya audio atau subtitle, tidak harus keduanya. Rilis dengan audio didahulukan dibanding rilis yang hanya punya subtitle.

`original` berarti bahasa yang digunakan saat judul dibuat, sebagaimana tercatat di TMDB: bahasa Korea untuk Parasite, bahasa Prancis untuk Anatomy of a Fall. zurg meminta informasi itu ke DMM, jadi perlu `dmm_api_key`. Tanpa kunci itu, `original` tidak meminta apa pun.

### Cara sebuah rilis dinilai {#how-a-release-is-judged}

- **Sebelum torrent ditambahkan.** DMM menyimpan data ffprobe dari setiap rilis yang sudah dianalisis zurg. Jika `dmm_api_key` diatur, zurg membacanya untuk setiap hasil torrent dalam satu panggilan. Torrent yang streamnya tidak memiliki bahasa tersebut tidak akan pernah ditambahkan. Torrent yang memilikinya didahulukan dibanding torrent yang tidak diketahui isinya. Dalam pengukuran lima film pada 2026-10-25, DMM menyimpan data ini untuk sekitar sepertiga torrent yang di-cache Real-Debrid.
- **Setelah diambil.** Setiap rilis yang diambil, baik torrent maupun Usenet, diperiksa sekali setelah masuk ke perpustakaan: menggunakan data DMM jika tersedia, jika tidak dengan ffprobe. Rilis yang streamnya tidak memiliki bahasa tersebut disisihkan seperti posting mati. Rilis itu dihapus dari akun debrid atau dari direktori pantau, lalu kandidat berikutnya langsung dicoba. Dasbor menjelaskan alasannya, misalnya "tidak ada audio Inggris, hanya Prancis".
- **Peningkatan kualitas tetap mempertahankan bahasanya.** Ketika daftar keinginan DMM meningkatkan film ke resolusi yang lebih baik, rilis baru harus memiliki bahasa yang setidaknya sama awal posisinya dalam daftar Anda dengan salinan yang digantikannya. Salinan 1080p berbahasa Latino tidak ditukar dengan salinan 2160p berbahasa Kastilia.
- **Yang tidak diketahui tetap diterima**, kecuali `strict_languages` diaktifkan. Sebuah rilis tidak ditolak karena hal yang tidak dapat dibaca. Ini mencakup trek tanpa tag, trek yang diberi tag `und` atau `mul`, rilis yang hanya bisa dijangkau melalui arsipnya, atau tidak ada probe dalam satu menit. zurg mencatat bahwa rilis tersebut diterima apa adanya.
- Atur `acquisition.strict_languages: true` untuk mewajibkan kecocokan setelah pengambilan. File media yang belum diprobe dapat memblokir sebuah paket karena durasinya tidak diketahui. Setiap video utama harus mengonfirmasi setiap daftar bahasa yang diminta, atau salah satu daftar dengan `audio_or_subtitles: true`. Trek tanpa tag yang berdampingan dengan trek yang cocok tidak masalah. Jika tidak ada probe video yang dapat digunakan atau bahasa yang diwajibkan tidak dapat dikonfirmasi, zurg menghapus rilis tersebut dan mencoba kandidat berikutnya. Ini dapat menolak rilis yang sebenarnya bisa diputar jika probe gagal. Pengaturan ini tidak berpengaruh tanpa daftar bahasa. Untuk melewati image disc secara terpisah, atur `acquisition.exclude_disc_images: true`.

Trek komentar dan trek deskripsi audio tidak dihitung sebagai audio film, dan subtitle komentar tidak dihitung sebagai subtitle filmnya. Itu termasuk komentar yang hanya disebut dalam judulnya, seperti "Commentary by Bong Joon Ho" pada Parasite. Trek subtitle yang berjudul forced (forzados, forcés), signs atau songs tidak dihitung sebagai subtitle. Penanda forced saja tidak membuat sebuah trek dikecualikan: remux film asing menandai subtitle Inggris lengkapnya sebagai forced agar pemutar menampilkannya.

Hanya file video utama rilis yang dinilai, yaitu yang panjangnya minimal seperlima dari yang terpanjang. Ekstra sering memiliki lebih sedikit dub daripada filmnya. Dalam paket musim, setiap episode harus memiliki bahasa tersebut.

Rilis yang disisihkan karena bahasanya tetap disisihkan selama 30 hari, sama seperti posting mati, bahkan jika Anda mengubah bahasanya.

## Daftar keinginan DMM {#dmm-wanted-list}

Sponsor DMM menambahkan film dan serial ke daftar keinginan dengan tombol **Want** di halaman mereka di debridmediamanager.com, dan daftar itu tampil di `/wanted`. zurg membaca daftar tersebut setiap kali `dmm_api_key` diisi: tidak ada yang perlu ditulis lagi. Tidak ada yang dipasang dan Sonarr atau Radarr tidak terlibat. Sumbernya bernama `dmm-wanted` dan diperiksa setiap 60 detik.

- **Apa yang diambil.** Sebuah film sekali, lalu setiap peningkatannya (di bawah), atau salinan di tiap beberapa resolusi saat `quality` berupa daftar (di bawah). Episode tayang sebuah serial di musim yang diinginkan, atau di setiap musim jika seluruh serial diinginkan, serta episode barunya saat tayang.
  DMM mengirim id IMDb, TMDB dan TVDB tiap judul, tahunnya, dan untuk serial episode yang sudah tayang, dengan nomor seperti yang diberikan TMDB. Episode spesial tidak pernah didaftar. Musim yang masih tayang diambil sebagai episode lepas, karena belum ada paket yang mencakupnya.
- **Kapan dicari.** Film dicari saat pertama kali rilis untuk di rumah: DMM mengirim tanggal rilis digital, fisik, atau TV paling awal jika TMDB mengetahuinya, dan zurg menunggu paling lama sampai hari itu, lalu mencari setiap dua menit selama enam jam dan setiap sepuluh menit sampai dua hari setelahnya, seperti halnya [episode baru](#sonarr-behavior). Tidak pernah tanggal bioskop: WEB-DL diunggah bersama rilis digital. Episode terbaru sebuah serial diberi tanggal dengan cara yang sama, dari jam tayangnya jika DMM mengetahuinya. Judul tanpa tanggal tetap memakai percobaan ulang biasa, paling lama seminggu sekali, dan tidak ada yang di daftar pernah [ditunda](#persistence-and-recovery). Film yang menunggu percobaan berikutnya dicari pada pemeriksaan berikutnya ketika DMM melihat unggahan Usenet baru yang menyebut namanya.
- **Ke mana diambil.** Sama seperti sumber lain: NZB dari indexer Newznab ke backend Usenet instance ini, atau torrent dari indexer Torznab ke akun debrid yang sudah menyimpannya di cache, mana pun yang dicoba lebih dulu menurut `prefer`. `quality`, `max_size_gb` (per episode untuk paket musim), `exclude_words` dan [bahasa](#choosing-by-audio-and-subtitle-language) berlaku, serta `max_season_size_gb` jika Anda menulisnya.
- **Indexer.** Jika tidak ada indexer yang ditulis di bawah `acquisition:`, `watchlist:` atau `stremio:`, kunci ini juga mencari di indexer milik DMM: indexer Usenetnya dan torrent yang diketahuinya tersimpan di Real-Debrid atau AllDebrid (`/api/torznab/cached`). Menulis indexer apa pun menggantikan keduanya.
- **Pengakuan.** Setelah pengambilan film diperiksa, zurg memberi tahu DMM, dan film itu keluar dari daftar yang dibaca zurg, kecuali jika ia menunggu peningkatan atau salinan lain darinya (di bawah); `/wanted` menunjukkan kapan itu terjadi. Serial tetap di daftar dan terus diikuti sampai Anda menghapusnya di sana. Menghapus judul menghentikan pekerjaan untuk judul itu.
- **Peningkatan.** Film yang nama rilisnya menyatakan resolusi di bawah yang dituju `quality` (2160p untuk `best` dan `4k`, 1080p untuk `1080p`, 720p untuk `720p`) tetap berada di daftar. zurg mengambil rilis yang menyatakan resolusi lebih tinggi daripada salinan yang dimilikinya saat rilis itu keluar, sampai ia memiliki yang itu. Setelah salinan yang lebih baik lolos pemeriksaan, salinan lama dihapus jika zurg yang mengambilnya, mulai dari nightly 2026-10-30: torrent dari akun tempat zurg menambahkannya, atau NZB dari direktori pantau. Salinan yang sudah menjadi milik Anda tetap disimpan, begitu juga salinan yang sebagiannya ditempatkan di bawah `__magic__`, misalnya oleh impor Radarr. Rilis yang namanya tidak menyatakan resolusi tidak pernah ditingkatkan, dan `quality: smallest` tidak meningkatkan apa pun. Sampai rilis yang lebih baik muncul, film dicari sekitar seminggu sekali, dan tidak pernah [ditunda](#persistence-and-recovery). Aktif secara bawaan; `upgrades: false` di blok `acquisition:` mematikannya.
- **Salinan di beberapa resolusi.** Jika `quality` ditulis sebagai daftar, misalnya `[1080p, 4k]`, setiap film dan setiap episode disimpan salinannya di tiap resolusi dalam daftar itu. Lihat [salinan di beberapa resolusi](#a-copy-at-each-of-several-resolutions).
- **Tanpa akun pengambilan.** Instance tanpa penyedia `nzb`, tanpa akun `torbox_nzb` (TorBox Pro), dan tanpa akun debrid yang menerima torrent tidak membaca daftar ini.

**Dua zurg dengan kunci yang sama akan mengambil setiap judul dua kali.** Keduanya membaca daftar yang sama, jadi jalankan daftar keinginan di salah satunya dan matikan di yang lain dengan menuliskannya sebagai disabled:

```yaml
acquisition:
  sources:
    - name: dmm-wanted
      type: dmm
      enabled: false
```

Status sponsor yang sudah habis atau kunci yang di-reset akan menghentikan daftar. zurg mencatat peringatan bahwa DMM menolak `dmm_api_key` dan mencoba lagi satu jam kemudian, atau segera saat Anda mengatur kunci baru. Apa pun yang sudah diambil tetap ada di pustaka Anda.

### Apa yang dikatakan zurg ke DMM tentang judul di daftar keinginan {#what-zurg-tells-dmm-about-a-wanted-title}

zurg menyimpan riwayat untuk setiap judul yang diambilnya, dari sumber mana pun: setiap rilis yang diambil dan dikonfirmasi, setiap rilis yang diambil atau dicoba lalu ditolak beserta alasannya, setiap putaran yang tidak menemukan apa-apa, dan setiap rilis yang kemudian diganti atau dihapus. Lima yang terbaru ada di bawah tahap judul tersebut pada [halaman akuisisi](#watching-it-work), dan sepuluh yang terbaru ada di `/acquisition/status.json` sebagai `history`. Sebuah judul menyimpan 100 peristiwa terbaru. Rilis yang sama yang ditolak karena alasan yang sama hanya dihitung sebagai satu peristiwa, berapa kali pun ditemui, dan judul yang gagal dengan cara yang sama setiap setengah jam hanya menyimpan satu peristiwa untuk itu.

Untuk daftar keinginan, zurg mengirim riwayat tersebut ke DMM, tempat `/wanted` menampilkannya.

```yaml
acquisition:
  report_history: true   # the default
  upload_nzbs: true      # the default
```

Yang dikirim untuk setiap peristiwa: kapan terjadinya, nama rilis, ukuran, tanggal posting dan resolusinya, musim dan episodenya, info hash torrent atau SHA-256 dari NZB, alasannya dalam bentuk kode, dan untuk beberapa alasan satu kalimat keterangan. Untuk serial, juga episode tayang mana yang dimiliki zurg dan mana yang belum. Sebuah episode dihitung sebagai dimiliki setelah zurg mengambil rilis untuknya dan rilis itu lolos pemeriksaannya, atau setelah zurg menemukan bahwa rilis yang dijawab oleh pencariannya sudah ada di pustaka. Episode yang Anda tambahkan sendiri sebagai rilis yang tidak dijawab oleh pencarian zurg tidak dihitung: zurg tetap mencarinya, dan DMM menampilkannya sebagai belum ada sampai zurg mengambil salah satu. zurg tidak pernah mengirim nama indexer, tautan NZB, nama akun, id pustaka, atau path. `report_history: false` tidak mengirim apa pun; riwayat tetap tersimpan di halaman akuisisi.

DMM memberikan rilis yang diambil dan dikonfirmasi oleh zurg milik sponsor lain kepada zurg sponsor lain sebagai petunjuk, tanpa menyebutkan milik siapa:

- Rilis yang orang lain **ambil** menjadi satu kandidat lagi untuk judul tersebut. zurg mencobanya lebih dulu di antara rilis dengan resolusi yang sama, dan membatasinya dengan `quality`, `max_size_gb`, `exclude_words`, aturan bahasa, serta pemeriksaan setelah pengambilan, sama seperti hasil pencarian. Rilis ini tidak pernah diambil tanpa diperiksa, berbeda dengan rilis yang Anda kirim sendiri dari DMM.
- Rilis yang dua sponsor atau lebih **tolak** karena sifat rilis itu sendiri (bukan filmnya, tidak ada video, sampel, atau artikelnya hilang) akan dilewati. zurg tidak melaporkan rilis seperti itu sebagai ditolak, karena zurg sendiri tidak memeriksanya.

Ketika zurg mengambil NZB dari salah satu indexer Anda sendiri, DMM mungkin meminta NZB itu agar bisa diberikan kepada sponsor lain. zurg kemudian mengunggah salinan yang dianonimkan: subjek file serta ukuran, nomor, dan message id artikel, dan kata sandinya jika NZB tersebut memilikinya. Semua yang ditulis indexer di dalam unduhan akan dihapus terlebih dahulu: setiap meta tag lain, komentar, poster, tanggal, dan newsgroup, yang pada sebagian indexer diatur berbeda untuk setiap akun. SHA-256 yang dilaporkan zurg adalah dari salinan tersebut. NZB yang DMM sajikan sendiri tidak pernah dikirim balik, begitu pula NZB yang ukurannya lebih dari 8 MB setelah dianonimkan. `upload_nzbs: false` tidak mengunggah apa pun dan tetap melaporkan riwayat.

DMM yang lebih lama, atau yang Anda hosting sendiri, tidak memiliki endpoint ini. zurg kemudian akan mencoba lagi enam jam kemudian dan tetap melakukan akuisisi seperti biasa. DMM membuang peristiwa yang tidak dapat dibacanya dan menyimpan sisanya; zurg mencatat apa yang terbuang dan tidak akan mengirimnya lagi.

### Satu salinan untuk tiap beberapa resolusi {#a-copy-at-each-of-several-resolutions}

Tulis `quality` sebagai daftar untuk menyimpan salinan setiap film dan setiap episode serial pada daftar keinginan di tiap resolusi yang ada di dalamnya, misalnya supaya TV 1080p memutar salinan 1080p tanpa file 4K perlu di-transcode:

```yaml
acquisition:
  quality: [1080p, 4k]
```

Setiap salinan mengambil rilis terbaik pada atau di bawah resolusinya sendiri dan tidak pernah yang di atasnya. Salinan 1080p tidak mengambil rilis 2160p, dan tidak juga rilis yang namanya tidak menyebut resolusi, karena rilis seperti itu bisa berapa saja. Salinan 4K hanya mengambil rilis tanpa resolusi itu jika tidak ada rilis yang menyebut resolusi yang bisa diambil, dan setelah itu menyimpannya terus, karena rilis yang tidak menyebut resolusi tidak pernah di-upgrade. Setiap salinan di-upgrade sendiri-sendiri, sampai resolusinya sendiri. Jika keduanya akan mengambil rilis yang sama, mereka berbagi satu salinan, dan salinan itu dihapus hanya setelah keduanya tidak lagi memegangnya:

| Rilis yang keluar | Salinan 1080p | Salinan 4K | Di perpustakaan Anda |
|---|---|---|---|
| 720p | 720p | 720p yang sama | 720p |
| + 1080p | di-upgrade ke 1080p | di-upgrade ke 1080p | 1080p |
| + 2160p | tetap | di-upgrade ke 2160p | 1080p dan 2160p |

Film yang hanya keluar dalam 2160p langsung mendapatkan salinan 4K-nya, dan salinan 1080p-nya ketika rilis di 1080p atau yang lebih rendah muncul. Sampai saat itu film dicari sekitar seminggu sekali dan tidak pernah ditunda. Film keluar dari daftar yang dibaca zurg hanya setelah setiap salinan memegang rilis yang tidak ingin ia tingkatkan lagi.

- **Isi daftar.** Dua atau lebih dari `4k` (atau `2160p`), `1080p` dan `720p`, masing-masing sekali, dalam urutan dan huruf besar-kecil apa pun. zurg menolak mulai pada yang lain dan menampilkan `acquisition.quality lists resolutions, each once: 4k, 1080p or 720p`. Daftar berisi satu nilai dibaca sebagai nilai itu, jadi `[1080p]` sama dengan `quality: 1080p` dan menyimpan satu salinan; tulis `4k` di sana, karena `[2160p]` ditolak.
- **Hanya di blok `acquisition:`.** `quality` di bawah `watchlist:` hanya satu nilai; daftar di sana membuat zurg tidak bisa mulai. Pengaturan kualitas di halaman konfigurasi hanya mengubah `watchlist.quality` dan tidak berpengaruh selama `acquisition.quality` tertulis.
- **Serial** diikuti di tiap resolusi secara terpisah: setiap salinan mengambil paket musim dan episodenya sendiri, pada atau di bawah resolusinya, dan episode baru dicari di setiap salinan. Sebuah salinan hanya mengambil paket musim jika tidak ada episode lepas dari musim itu yang keluar di resolusi lebih tinggi, sampai batas resolusinya sendiri: salinan 4K mengambil episode 2160p dan tidak paket 1080p. Episode tidak di-upgrade, jadi episode yang saat diambil hanya ada dalam 720p tetap menjadi 720p di kedua salinan. Episode yang Anda kirim dari DMM diambil sekali, bukan sekali per resolusi. Berlaku mulai nightly 2026-11-08; sebelumnya sebuah serial hanya menyimpan satu salinan di resolusi tertinggi dalam daftar.
- **Hanya daftar keinginan DMM.** Setiap sumber lain tetap mendapat satu salinan, dipilih seolah `quality` hanya menyebut resolusi tertinggi dalam daftar: `[1080p, 4k]` berlaku sebagai `quality: 4k` untuknya, dan `[720p, 1080p]` sebagai `quality: 1080p`, yang tetap mengambil rilis 2160p jika tidak ada rilis 1080p.
- **Dengan `upgrades: false`** setiap salinan menyimpan rilis pertama yang diambilnya. Selama hanya ada 720p yang keluar, kedua salinan menjadi 720p itu selamanya.
- **Film dan serial yang diambil sebelum Anda menulis daftar** (atau, untuk serial, sebelum nightly 2026-11-08) diambil ulang, satu salinan di tiap resolusi. Salinan yang rilis terbaiknya sudah ada di perpustakaan Anda memakainya apa adanya. zurg tidak pernah menghapus salinan yang diambil sebelumnya: hapus sendiri jika salinan baru menggantikannya.
- **Kembali ke satu nilai** membiarkan salinan tetap di tempatnya.
- **`/wanted` menampilkan film sebagai sudah diambil** setelah salinan pertamanya masuk, dengan rilis pertama yang diambil zurg. Ia tidak menunjukkan resolusi mana yang masih menunggu. Film yang diambil sebelum Anda menulis daftar bisa tetap menampilkan "waiting for" untuk resolusi yang ditunggunya saat itu.

### Streaming film dari YouTube {#streaming-a-film-from-youtube}

Banyak film yang diinginkan tidak ada di indexer mana pun, tetapi ada di YouTube, diunggah utuh oleh studio yang membuatnya. Dengan `acquisition.youtube` diatur, zurg akan men-stream film seperti itu dari unggahan tersebut, alih-alih membiarkannya tidak diambil. Tidak ada yang diunduh.

```yaml
acquisition:
  youtube:
    cookies: /home/you/zurg/youtube-cookies.txt   # required: a signed-in account's cookies (Netscape format)
    # ytdlp_binary: yt-dlp                        # default; the standalone build
    # js_runtime: node                            # default; yt-dlp needs one to read YouTube's player
    # channels: [UC1D36wr10qyCfisHulZ5G8Q]       # the channel ids uploads are taken from
    # searches_per_hour: 20                       # default; films looked for on YouTube in an hour
```

- **Kapan.** Hanya untuk film di daftar keinginan DMM, dan hanya ketika tidak ada hasil dari indexer yang bisa diambil: tidak ada rilis yang lolos `quality`, `max_size_gb`, `exclude_words`, dan pemeriksaan judul serta tahun, atau semuanya ditemukan sudah hilang dengan semua indexer merespons. Tidak pernah untuk serial atau upgrade, dan tidak juga jika `audio_languages` atau `subtitle_languages` diatur, karena bahasa sebuah unggahan tidak bisa dibaca. Hanya daftar keinginan yang mengambil stream: film yang juga diinginkan oleh watchlist Plex tidak dianggap selesai karena stream itu, sebab Plex tidak bisa memutarnya, jadi watchlist tetap mencari rilis.
- **Seberapa sering.** Paling banyak `searches_per_hour` film dicari dalam satu jam (default 20: 1.820 film butuh empat hari), satu per satu. Film yang tidak ada di YouTube akan ditanyakan lagi sehari kemudian, termasuk setelah restart.
- **Unggahan mana.** zurg mencari di YouTube dengan judul dan tahun, dan dengan judul asli jika DMM mengirimkannya, lalu hanya mengambil unggahan yang memenuhi semua syarat ini: berada di salah satu `channels`; durasinya minimal 90% dari durasi film, atau satu jam jika DMM tidak mengetahui durasinya; judulnya diawali dengan judul film (`'Separada' FULL MOVIE | ...`), tidak menyebut tahun lain, dan bukan trailer, teaser, klip, atau `Part N`. Dari yang tersisa, ia mengambil yang paling panjang, lalu yang paling banyak ditonton, dan memeriksa apakah YouTube men-stream-nya dengan gambar dan suara bersama.
- **Channel.** Daftar default adalah channel milik studio Filipina: ABS-CBN Star Cinema, Regal Entertainment, VIVA Films, SOLAR WATCH NOW, OctoArts Films, CineMo, dan Cinema One. Dari 100 film acak yang belum diambil di satu daftar keinginan (2026-10-31), 65 punya unggahan versi penuh dan 33 ada di channel-channel ini; sisanya adalah unggahan ulang (semua film Disney) dan, untuk rilis baru, penipuan berjudul "full movie". Menulis `channels` akan menggantikan daftar ini. ID channel adalah bagian `UC...` dari alamatnya, atau yang dicetak oleh `yt-dlp --print channel_id <a video's page>`.
- **Yang kamu dapat.** Film diberi nama `Title.Year.1080p.YouTube.WEB-DL` dan DMM diberi tahu bahwa film itu sudah diambil (`youtube:<video id>`). rex mendapatkannya sebagai item HLS di pustaka film kamu, dibaca melalui zurg. Jellyfin dan Kodi mendapatkan `__magic__/__movies__/Title (Year) {tmdb-N}/Title (Year) {tmdb-N}.strm`, dengan `__magic__` aktif. Alamat di dalam `.strm` adalah alamat zurg sendiri, dari [`base_url`](../reference/config.md), dan tidak memerlukan login. Kedua alamat itu adalah playlist stream yang disajikan oleh zurg, dan setiap segmen di dalamnya juga merupakan alamat di zurg, yang diambil zurg langsung dari YouTube. zurg me-resolve stream dengan yt-dlp dan menyimpannya sampai satu jam sebelum kedaluwarsa. Alamat segmen berlaku selama sehari; pemutar yang kembali nanti akan membaca ulang playlist.
- **Upgrade.** Film yang sudah di-stream tetap ada di daftar keinginan selama `upgrades` aktif, dan rilis apa pun dari film itu yang tersedia akan menggantikan stream, berapa pun resolusinya: stream, `.strm`, dan item rex-nya dihapus begitu rilis tersebut lolos pemeriksaannya.

Batasan:

- **Plex tidak bisa memutarnya.** Itu bukan file di mount. Gunakan rex, Jellyfin, atau Kodi.
- **Cookie diperlukan.** Tanpa cookie dari akun yang sudah login, YouTube hanya menawarkan alamat yang mengambil video dan audio secara terpisah, atau tidak ada sama sekali, jadi zurg memulai dengan fallback dimatikan dan memberi tahu alasannya. Ekspor cookie dari browser yang sudah login ke YouTube, sebaiknya di jaringan yang sama. Logout di browser tersebut akan membuat cookie-nya tidak berlaku.
- **Setiap byte melewati zurg.** Tidak ada yang dialihkan ke YouTube: rex mengirim login sumbernya di setiap permintaan yang dibuat transcoder-nya, termasuk yang dialihkan, dan YouTube mengikat stream ke alamat yang me-resolve-nya. Jadi pemutar apa pun yang bisa menjangkau zurg bisa memutarnya, dan zurg yang membawa lalu lintas film tersebut.

## Seerr sebagai Radarr dan Sonarr {#seerr-as-a-radarr-and-sonarr}

zurg bisa menjawab sebagai Radarr dan Sonarr yang minimal, jadi Seerr mengirim permintaannya dengan cara yang sama seperti ke *arr mana pun. Fitur ini bisa berjalan bersama sumber polling `type: seerr` di bawah, atau menggantikannya.

```yaml
arr:
  enabled: true
  api_key: ""          # empty: generated and kept in data/arr-apikey
  on_delete: unwatch   # the only value for now: a delete stops zurg acquiring
  import_from_seerr:   # optional; see below
    url: http://seerr:5055
    api_key: "…"
```

Semua hal lain tetap berada di `acquisition:`: indexer, `prefer`, `max_size_gb`, `max_season_size_gb`, dan pengecualian. Harus ada sesuatu yang bisa dicari: `acquisition.indexers`, atau jika kosong, indexer dari `watchlist:`, lalu dari addon Stremio, dan terakhir indexer milik DMM jika `dmm_api_key` diisi. `acquisition.sources` boleh kosong.

### Menyiapkan Seerr {#setting-up-seerr}

Di Seerr, buka **Settings → Services**, lalu tambahkan server Radarr dan server Sonarr
dengan host dan port zurg, API key (`arr.api_key`, atau yang ada di `data/arr-apikey`), dan salah satu nilai berikut sebagai **URL Base**. File key hanya bisa dibaca oleh user tempat zurg berjalan; di Docker image, bacanya dengan `docker exec zurg cat /config/data/arr-apikey`. Semua server memakai key yang sama, jadi key baru harus ditempel ke semuanya.

| URL Base | Menerima |
| --- | --- |
| `/arr/radarr` | film, di bawah 2160p |
| `/arr/radarr-4k` | film, hanya 2160p (centang **4K Server**) |
| `/arr/sonarr` | serial, di bawah 2160p |
| `/arr/sonarr-4k` | serial, hanya 2160p (centang **4K Server**) |

Pemanggilan add dari Seerr tidak menyebutkan apakah sebuah server adalah server 4K-nya, jadi path yang menentukannya: path tanpa `-4k` tidak menerima rilis 2160p, dan path dengan `-4k` hanya menerima 2160p. Permintaan 4K akan menunggu selama yang keluar baru 1080p. Permintaan 1080p dan 4K untuk judul yang sama adalah dua grab terpisah. Tambahkan juga server 4K jika pengguna harus melihat **Request in 4K**.

Profil kualitas adalah nilai `quality` (`best`, `4k`, `1080p`, `720p`, `smallest`). Profil yang diatur di server, atau yang dipilih saat permintaan, menggantikan `acquisition.quality` untuk permintaan tersebut, dan hanya memberi peringkat rilis di dalam batas yang diterima path itu. Root folder hanyalah placeholder, `/zurg`; ke mana rilis disimpan adalah urusan zurg.

Seperti endpoint SABnzbd dan qBittorrent, `/arr/*` berada di luar basic auth dan hanya dijaga oleh API key, yang memang satu-satunya yang dikirim Seerr.

### Apa yang dilihat Seerr {#what-seerr-sees}

- **Permintaan yang gagal ditambahkan.** Permintaan yang tidak bisa diterima zurg (tidak ada id TMDB atau TVDB, profil tidak dikenal, tidak ada musim yang dipantau, atau specials) akan diberi error, sehingga Seerr menandainya sebagai gagal dan tombol **Retry**-nya bisa dipakai.
- **Progres.** Seerr membaca `/queue` setiap menit. Setiap job yang belum selesai menampilkan tahapannya (`queued`, `searching`, `checking`, `retrying`, `parked`, …) sebagai status, dan alasan mengapa ia menunggu sebagai message: misalnya permintaan 4K yang tidak punya rilisan 2160p akan menyebutkan hal itu. zurg tidak mengunduh apa pun, jadi tidak ada persentase: size dan size left bernilai 0. Sebuah series memiliki satu item untuk setiap musim yang diminta.
- **Sebuah series memiliki musim 1 sampai 100.** zurg belum mengetahui musim-musim sebuah show saat Seerr melakukan pencarian, dan Seerr akan menggagalkan permintaan jika hasil pencarian tidak mencantumkan satu pun musimnya (`Sonarr does not have seasons …`). Maka setiap series, baik di hasil pencarian maupun setelah ditambahkan, mencantumkan musim 1 sampai 100, dan hanya musim yang diminta Seerr yang dipantau. Ini berlaku sama dengan atau tanpa `dmm_api_key` atau Seerr yang bisa dijangkau, dan tidak ada yang dicari untuk musim lainnya. Musim di atas 100, atau musim 0 (specials), tidak bisa diminta.
- **Ketersediaan** tetap berasal dari pemindaian media server milik Seerr sendiri.
- **Penghapusan.** Menghapus media di Seerr berarti zurg berhenti mengambilnya. Apa pun yang sudah ditempatkan zurg tetap tersimpan di library.

Apa yang ditambahkan Seerr disimpan di `data/arr.json`.

### Di samping sumber polling {#beside-the-polling-source}

Endpoint `arr:` dan sumber `type: seerr` bisa berjalan bersamaan. Jika keduanya melihat permintaan yang sama, permintaan itu hanya diambil sekali: jalurnya memilih edisi yang sama dengan sumber polling (4K atau bukan), dan keduanya memakai satu bukti penerimaan (receipt) yang sama.

`arr:` dan `type: seerr` masing-masing adalah pilihan yang lengkap dan berdiri sendiri: bisa salah satu saja, atau keduanya. Keduanya membaca permintaan yang sama, jadi pilih salah satu; zurg akan memberi peringatan saat startup jika keduanya aktif, dan `import_from_seerr` memindahkan permintaan yang masih terbuka ke arr.

Seerr hanya mengirim ke Sonarr id TVDB dan judul sebuah serial, sedangkan zurg menamai serial dengan id TMDB-nya dan membangun setiap season dari episode yang sudah tayang. arr mencari kedua id tersebut sekali dan menyimpan id TMDB di `data/arr.json`:

1. Jika `dmm_api_key` diisi, melalui metadata DMM: judulnya dicari dan jawaban yang id-nya memuat id TVDB diambil, jadi serial yang TMDB beri nama berbeda tidak akan ditemukan di sana.
2. Jika tidak, atau jika DMM tidak memberi jawaban, di setiap Seerr yang diketahui zurg (sumber `type: seerr` atau `import_from_seerr`).

Jika keduanya tidak ada, serial tetap memakai kunci TVDB-nya dan target satu season utuh, dan bisa diambil lagi oleh sumber lain yang menginginkan season yang sama, misalnya daftar tonton Plex.

### Beralih dari sumber polling {#moving-from-the-polling-source}

Untuk berhenti melakukan polling dan hanya menerima permintaan lewat `/arr`:

1. Tambahkan blok `arr:` dengan `import_from_seerr` yang mengarah ke Seerr yang sama, dan tambahkan server di Seerr seperti di atas.
2. Jalankan zurg. Zurg memasukkan permintaan yang sudah disetujui dan masih terbuka ke antrean sekali saja, lalu mencatat jumlahnya. Seerr tidak bisa mengirim ulang permintaan tersebut sendiri: fitur retry-nya hanya mengambil permintaan yang gagal, dan permintaan yang disetujui saat belum ada *arr yang dikonfigurasi tidak pernah ditandai gagal.
3. Hapus sumber `type: seerr`. Jika tidak ada `dmm_api_key`, tetap pertahankan `import_from_seerr`: di sanalah id TMDB dan episode serial dicari. Proses impor itu sendiri hanya berjalan sekali.

Permintaan yang tidak bisa diimpor akan dicatat di log, dan impor akan dicoba lagi saat zurg dijalankan berikutnya sampai semua permintaan berhasil diproses.

## Perilaku Seerr {#seerr-behavior}

Adapter ini mengikuti [request routes](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/routes/request.ts),
[status definitions](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/constants/media.ts)
dan [API contract](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/seerr-api.yml) milik seerr-team/seerr.

- Mengecek semua halaman request yang sudah disetujui memakai `X-Api-Key`. Jika satu halaman gagal, daftar antrean sebelumnya tetap dipakai dan pekerjaan untuk sumber itu dijeda.
- Mengecek ulang persetujuan sebelum acquisition. Request yang pending, declined, failed, completed, removed, atau sudah available tidak akan memulai grab.
- Mengonversi ID lewat Seerr. Acquisition untuk TV dibatasi hanya ke season yang diminta dan sudah disetujui, beserta episode yang diketahui sudah tayang. Season yang belum lengkap tetap pending.
- Memisahkan 4K dan non-4K. Rilis 1080p tidak bisa memenuhi request 4K.
- Mengecek ulang request yang masih terbuka setiap 30 menit setelah acquisition berhasil, untuk menemukan episode baru yang sudah tayang di season yang diminta. Episode yang belum diumumkan baru menjadi pekerjaan setelah muncul di metadata Seerr.
- Mengutamakan pack setelah semua episode yang diketahui sudah tayang. Season yang masih tayang memakai episode lepasan. Specials (season 0) tidak didukung. Request dengan season 0 yang disetujui tidak akan di-acquire sama sekali, dan akan gagal sampai dipark.
- Tidak melakukan penulisan status request atau availability apa pun. Scan media server dari Seerr yang melaporkan ketersediaan yang sebenarnya dan memberi tahu requester. Menyimpan NZB tidak membuktikan bahwa file itu sudah terindeks atau bisa diputar, makanya engine mengeceknya dulu sebelum menganggap season sudah acquired.

Atur library scan Seerr agar mencakup library yang dilayani instance ini. Jika Sonarr/Radarr sudah men-acquire request yang sama, matikan alur kerja yang tumpang tindih itu sebelum mengaktifkan adapter ini. Adapter ini tidak meniru server *arr dan tidak mengubah setup service Seerr. Polling sudah menangani pemulihan setelah restart, jadi webhook tidak diperlukan.

## Perilaku Radarr {#radarr-behavior}

Radarr menyimpan daftar dan memiliki library-nya. zurg yang melakukan pencarian dan pengunduhan. Radarr tidak pernah mencari dan tidak pernah mengambil sendiri: zurg membaca film apa saja yang diinginkan Radarr, memilih release dari indexer-nya sendiri, memeriksanya lewat news server (fetch TorBox pada akun `torbox_nzb`) atau akun debrid yang menyimpannya, lalu menaruh video di folder film tersebut di dalam `__magic__` dan meminta Radarr melakukan rescan untuk film itu saja. Tidak ada yang disalin: video itu adalah file di library zurg yang sekarang terlihat oleh Radarr di folder-nya.

### Menyiapkan Radarr {#setting-up-radarr}

1. **Root folder di dalam `__magic__`, satu level di bawahnya.** Contohnya
   `/mnt/zurg/__magic__/movies` (`/Volumes/Zurg/__magic__/movies` di macOS,
   `Z:\__magic__\movies` di Windows). Bukan `__magic__` itu sendiri, dan bukan
   `__magic__/__all__`, yang berisi setiap rilis di library. Film yang foldernya
   ada di tempat lain akan dilewati, dengan satu peringatan di log zurg.
   Di Windows, Radarr hanya melihat `Z:` jika berjalan di logon session yang sama
   dengan zurg, jadi bukan sebagai Windows service: lihat
   [aturan session](../setup/windows.md#keeping-it-running-the-session-rules).
2. **Import list dengan search on add dimatikan.** Tambahkan film sesuka kamu (manual, lewat list, atau Seerr yang diarahkan ke Radarr). Biarkan **Search for Movie** tidak dicentang saat menambahkan, karena zurg yang melakukan pencarian.
3. **Tidak perlu indexer dan download client.** Jika Radarr punya itu, ia bisa mengambil dari sumber lain selain zurg, jadi matikan automatic search di indexer-nya (atau hapus indexer-nya) untuk film yang ditangani zurg.
4. **`library_path` adalah tempat Radarr melihat `__magic__`.** Jika Radarr berjalan di mesin yang sama dengan zurg dan melihat mount di lokasi yang sama dengan zurg, biarkan kosong: nilai defaultnya adalah `mount_path` zurg ditambah `/__magic__`. Jika Radarr berjalan di container yang memasang zurg di lokasi lain, atur ke path tersebut, misalnya `/data/zurg/__magic__`. Film di `/data/zurg/__magic__/movies/Heat (1995)` kemudian ditempatkan di `movies/Heat (1995)` di dalam `__magic__` milik zurg. Path Windows seperti `Z:\__magic__` juga bisa dipakai. Container Radarr hanya didukung di host Linux: Docker Desktop di macOS dan Windows menjalankan container di dalam VM, dan meneruskan mount zurg ke dalamnya belum diuji, jadi jalankan Radarr secara native di sana.

   Jika Radarr juga menerima grab dari endpoint [SABnzbd](sonarr-radarr.md) atau [qBittorrent](sonarr-radarr-torrents.md) milik zurg, ia harus melihat folder download-nya di `library_path/__all__`, lewat volume yang sama dengan root folder-nya, atau setiap impor dari sana akan menjadi salinan utuh dari file. zurg menanyakan ke Radarr di mana ia melihat keduanya dan memberi tahu di halaman acquisition, di log, dan di `zurg doctor` jika keduanya tidak bisa berbagi mount; lihat [Satu volume untuk folder download dan root folder](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

### Yang diminta zurg dari Radarr {#what-zurg-asks-radarr-for}

Setiap poll membaca daftar film Radarr dan memproses setiap film yang **monitored**, **tersedia** sesuai minimum availability film tersebut, dan yang tidak punya file atau punya file di bawah cutoff profil kualitasnya, selama profil itu mengizinkan upgrade. Di bawah cutoff berarti di bawah cutoff quality atau di bawah cutoff custom-format score, sesuai cara Radarr menghitungnya. Film yang belum rilis, misalnya film yang tanggal rilisnya beberapa bulan lagi, menunggu sampai Radarr menyatakan film itu tersedia.

Setiap kandidat release yang akan diperiksa zurg dikirim ke parser Radarr (`/api/v3/parse`) dan dinilai dengan profil kualitas film, jadi yang diterima zurg adalah yang juga akan diterima Radarr:

- **Harus film yang sama.** Radarr harus mencocokkan judulnya ke film yang sama. Pencarian ID dari indexer kadang mengembalikan film lain (pencarian *Psycho* pernah mengembalikan *Ed Gein: The Real Psycho*), dan judul yang tidak cocok dengan film mana pun akan ditolak. Tahun dalam judul yang selisihnya lebih dari satu dari tahun film juga ditolak.
- **Daftar izin dan skor minimum profil diterapkan lebih dulu.** Kualitas hasil parse harus diizinkan oleh profil, skor custom format harus mencapai minimum profil, dan ukurannya harus sesuai batas kualitas di **Settings > Quality** untuk durasi film.
- **Release harus dalam bahasa profil.** Dengan **Original** (default), Radarr harus membaca judulnya sebagai bahasa asli film, jadi release yang hanya berbahasa Prancis untuk film berbahasa Inggris akan ditolak. Judul yang tidak menyebut bahasa dianggap bahasa asli. Jika bahasa tertentu disebut, release harus dalam bahasa itu, dan **Any** menerima semua bahasa. Aturan ini berlaku sama untuk file pertama maupun upgrade.
- **Upgrade bergerak menuju cutoff belakangan.** Film tanpa file menerima release apa pun yang lolos pemeriksaan di atas. Setelah punya file di bawah cutoff, hanya release yang lebih baik yang diambil: kualitas yang lebih tinggi menurut urutan profil selama file masih di bawah cutoff quality, atau skor custom format yang lebih tinggi (minimal sebesar upgrade step profil) selama file masih di bawah cutoff score. Release dengan kualitas lebih rendah tidak pernah diambil. Release PROPER dan REPACK dengan kualitas yang sama tidak dihitung sebagai upgrade.

Profil diterapkan pada release yang akan diambil zurg sebagai daftar izin: film yang tepat, kualitas yang diizinkan, skor minimum, bahasa, dan batas ukuran. Secara default, urutan preferensi profil tidak dipakai untuk memilih di antara release yang diizinkan. zurg mengambil release yang diizinkan pertama yang paling murah untuk diperiksa, dengan mencoba release web (WEB-DL, WEBRip) dulu, lalu Blu-ray, lalu yang lain, karena release web paling sering diposting sebagai satu file video. Jika profil lebih menyukai kualitas yang lebih baik daripada yang datang dan mengizinkan upgrade, Radarr akan melihat file film berada di bawah cutoff, dan upgrade pass zurg mencari release yang lebih baik setelah film punya file. File pertama datang dengan cepat, dan urutan profil dilayani oleh upgrade. Atur `best_first: true` agar pengambilan pertama mengikuti urutan profil. Lihat [Mengambil yang terbaik dari profil dulu](#taking-the-profiles-best-first).

Ketika pencarian dengan id IMDb atau TMDB film tidak memberi hasil sama sekali, zurg mencari lagi berdasarkan judul dan tahun, seperti yang dilakukan Radarr. Banyak posting, terutama dokumenter kecil, diindeks tanpa id sama sekali. Parser Radarr yang memutuskan apakah setiap hasil itu film yang dimaksud, jadi film lain dengan nama yang sama ditolak seperti kecocokan salah lainnya.

Radarr hanya ditanya tentang sebuah release ketika zurg akan memeriksanya, satu release dalam satu waktu, jadi film dengan release satu file memakan satu sampai tiga pertanyaan. Tidak ada pertanyaan lagi setelah direct post tersimpan. Judul yang menyebut resolusi yang tidak punya kualitas yang diizinkan di profil, misalnya release 2160p untuk profil HD-1080p, langsung ditolak tanpa bertanya ke Radarr. Judul yang tidak menyebut resolusi, atau menyebut lebih dari satu, selalu dikirim ke Radarr, begitu juga setiap judul jika profil mengizinkan kualitas yang namanya tidak menyebut resolusi (SDTV, DVD, Unknown, Raw-HD, BR-DISK). zurg membuat paling banyak delapan panggilan ke satu Radarr dalam satu waktu.

Jika Radarr tidak bisa dihubungi, belum ada keputusan: film menunggu poll berikutnya, dan tidak ada release yang dikesampingkan hanya karena Radarr tidak menjawab.

### Menempatkan file {#placing-the-file}

Setelah sebuah rilis dicek, zurg menaruh video-nya di folder film seperti cara Radarr mengimpornya, yaitu dengan memindahkannya ke dalam `__magic__`. Tidak ada yang disalin atau diunduh.

- **Video terbesar yang akan ditaruh.** Itu adalah file `.mkv`, `.mp4`,
  `.m4v`, `.avi`, `.mov`, atau `.ts` terbesar dalam rilis, termasuk yang ada di dalam arsipnya. Rilis yang disajikan dari satu arsip berarti isi arsip itu. Set RAR dengan file lepas di sebelahnya, misalnya postingan scene yang berisi sampel dan `.nfo`, dijelajahi sebagai folder rilis, dan video di dalamnya ditaruh dari situ. Sampel, featurette, subtitle, dan file `.nfo` tetap berada di `__magic__/__all__`. File mempertahankan nama yang dimilikinya di rilis, kecuali kalau nama itu tidak menyebut apa-apa tentang film (tidak ada tahun dan tidak ada kata dari judulnya). Dalam kasus itu, file memakai nama rilis supaya Radarr bisa membaca kualitasnya.
- **Sampel tidak pernah ditaruh.** Video yang dinamai sebagai sampel (`sample-…`, `….sample.mkv`, atau berada di folder `Sample/`) dilewati, berapa pun ukurannya, kecuali nama rilisnya sendiri juga menyebut sample. Film yang hanya punya kata itu di judulnya (`Sample.Size.2019`, `Death.Proof.2007`) akan menyebutnya juga di nama rilis. Dalam kasus itu, video hanya dilewati kalau ukurannya kurang dari seperlima rilisnya. Rilis yang video satu-satunya adalah sampel, termasuk postingan yang isinya cuma sampel, akan disisihkan dan kandidat berikutnya dicoba. Dengan begitu, upgrade tidak akan mengganti file kamu dengan klip satu menit.
- **Rilis ditolak sebelum dipindahkan kalau tidak bisa dibaca.** Ini adalah pengecekan yang dilakukan impor Sonarr atau Radarr lewat mount. Rilis yang artikelnya sudah tidak disimpan lagi oleh news server, atau arsipnya tidak pernah bisa dibuka, disisihkan seperti postingan mati, lalu kandidat berikutnya dicoba. Rilis yang tidak bisa dibaca untuk sementara, misalnya karena akunnya sedang dalam masa jeda (cooldown), akan dicoba lagi nanti.
- **Radarr menyimpan satu file per film, jadi upgrade akan menggantikan file lama.** Setelah video baru ada di folder, setiap video lain yang ditaruh oleh library zurg disembunyikan dari folder itu. Disembunyikan berarti di-tombstone, sama seperti penghapusan lewat mount: rilis lama tetap ada di `__all__` dan di akunnya. File asli yang kamu taruh sendiri di folder tidak disentuh. File lama baru disingkirkan setelah file baru berhasil ditaruh, jadi kalau penempatan gagal, film tetap punya file yang dulu dimilikinya.
- **Radarr memindai ulang setelahnya.** zurg memberi tahu mount folder mana yang berubah, sehingga pemindaian ulang tidak membaca folder yang masih diingat mount sebagai kosong. Setelah itu zurg meminta Radarr memindai ulang film tersebut saja.

Sumber Radarr membutuhkan `__magic__` (`magic.enabled`). Tanpa itu, sumber tidak akan berjalan dan hal tersebut akan ditulis di log serta di halaman acquisition.

### Yang ditampilkan Radarr {#what-radarr-shows}

**Activity** tetap kosong: tidak ada entri antrean dan tidak ada event grab atau import, karena Radarr tidak melakukan grab apa pun. Film tersebut cukup memiliki file setelah rescan yang diminta zurg, dan kualitas serta custom format-nya adalah pembacaan Radarr terhadap file itu. Log zurg mencatat setiap film yang selesai diproses.

`only_new_items` dan `remove_after_grab` tidak berpengaruh untuk sumber Radarr. Film yang diinginkan Radarr adalah pekerjaan, sama seperti permintaan Seerr yang sudah disetujui, dan Radarr yang memutuskan kapan sebuah film berhenti diinginkan. Jaga agar `name` sumber tetap sama: nama itu mengidentifikasi antrean yang tersimpan, sedangkan URL dan key boleh diubah sesuka hati.

## Perilaku Sonarr {#sonarr-behavior}

Sonarr bekerja dengan cara yang sama seperti Radarr. Sonarr menyimpan daftar dan memiliki perpustakaan.
zurg yang melakukan pencarian dan pengunduhan. Sonarr tidak pernah mencari dan tidak pernah mengambil. zurg membaca episode yang belum ada di Sonarr dan memilih rilis dari indexer-nya sendiri. Ia memeriksa rilis itu dengan server berita (fetch TorBox pada akun `torbox_nzb`) atau akun debrid yang menyimpannya, lalu menaruh video tiap episode di folder musim series tersebut di dalam `__magic__`. Setelah itu, zurg meminta Sonarr memindai ulang series itu saja. Tidak ada yang disalin.

### Menyiapkan Sonarr {#setting-up-sonarr}

1. **Root folder di dalam `__magic__`, satu level di bawah.** Misalnya
   `/mnt/zurg/__magic__/tv` (`/Volumes/Zurg/__magic__/tv` di macOS,
   `Z:\__magic__\tv` di Windows). Series yang folder-nya ada di tempat lain
   akan dilewati dengan satu warning di log zurg.
   Di Windows, Sonarr harus jalan di logon session zurg, sama seperti Radarr.
2. **Search on add dimatikan.** Tambahkan series sesuka kamu. Biarkan
   **Start search for missing episodes** tetap mati, karena zurg yang
   melakukan pencarian.
3. **Tidak perlu indexer dan download client.** Kalau Sonarr punya keduanya,
   Sonarr bisa ikut mengambil file bersama zurg, jadi matikan automatic search
   di indexer-nya untuk series yang diurus zurg.
4. **`library_path` adalah tempat Sonarr melihat `__magic__`.** Cara kerjanya
   persis sama seperti untuk Radarr, termasuk pengecekan bahwa Sonarr bisa
   mengakses download folder milik zurg dan root folder milik Sonarr sendiri lewat satu volume.
   Kosongkan saja kalau Sonarr melihat mount di lokasi yang sama dengan tempat
   zurg memasangnya.

### Yang diminta zurg dari Sonarr {#what-zurg-asks-sonarr-for}

Setiap poll membaca daftar *missing episodes* dari Sonarr. Itu adalah episode yang dimonitor dari series yang juga dimonitor, sudah tayang, dan belum punya file. zurg mengelompokkannya per season dan mengerjakan setiap season sebagai satu pekerjaan.

- **Season yang sudah selesai tayang bisa diambil sebagai pack.** Saat setiap episode dalam satu season hilang dan tidak ada yang masih akan tayang, zurg mencoba season pack dulu. Kalau tidak begitu, episode yang hilang dari season itu diambil satu per satu dari hasil pencarian season tersebut. Season yang sebagian filenya sudah ada tidak pernah mengambil pack. Nanti salinan kedua dari episode-episode itu masuk ke folder.
- **Episode baru adalah pekerjaan baru.** Saat episode minggu depan tayang, season itu muncul lagi di daftar dengan episode tersebut. zurg tidak mencari ulang episode yang sudah dimilikinya.
- **Episode baru dicari lagi dalam hitungan menit.** Rilisnya biasanya diunggah dalam satu jam setelah episode tayang, jadi pencarian tepat saat tayang sering tidak menemukan apa-apa. Selama enam jam setelah episode tayang, zurg mencoba lagi setiap dua menit, lalu setiap sepuluh menit sampai dua hari setelah tayang. Setelah itu zurg mundur seperti untuk hal lain (lihat [persistence and recovery](#persistence-and-recovery)). Di akun debrid, rilisnya juga harus sudah ter-cache di sana, karena zurg hanya menambahkan apa yang dimiliki akun tersebut.
- **Episode yang dihapus akan dicari lagi.** Saat Sonarr mendaftarkan episode yang sudah pernah diambil zurg, zurg memeriksa folder season. Kalau tidak ada lagi video untuk episode itu, episode tersebut dicari ulang. Kalau videonya masih ada, berarti Sonarr belum melakukan rescan dan tidak ada yang dicari.
- **Upgrade dihitung per file.** File episode dianggap upgrade jika berada di bawah cutoff quality profile-nya, selama profile itu mengizinkan upgrade. Di bawah cutoff berarti di bawah cutoff quality atau di bawah skor custom format cutoff. Daftar Cutoff Unmet milik Sonarr hanya menghitung quality. Di Sonarr 4.0.20, file dengan quality cutoff yang skornya 0 dari cutoff score 40 tidak masuk daftar itu. zurg menghitung keduanya, sama seperti aturan upgrade bawaan Sonarr. Satu file yang berisi dua episode dihitung sebagai satu upgrade untuk keduanya.
- **Episode daily show dicari berdasarkan tanggal tayangnya.** Rilisnya diberi nama menurut tanggal (`The.Daily.Show.2026.11.03.Min.Jin.Lee...`), dan indexer tidak menemukannya dengan nomor episode. Karena itu, setiap episode yang hilang juga dicari sebagai pencarian teks berisi judul series dan tanggalnya, yaitu `The Daily Show 2026.11.03`. Parser Sonarr mengubah tanggal itu kembali menjadi episode (S31E124), sama seperti untuk judul yang dinomori per season.
- **Episode anime dicari berdasarkan nomor yang dipakai show itu.** Rilis fansub dinomori dari episode pertama show (`[SubsPlease] Jujutsu Kaisen - 30` adalah episode keenam season kedua), jadi setiap episode yang hilang juga dicari sebagai pencarian teks berisi judul series dan nomor tersebut, yaitu `JUJUTSU KAISEN 30`. Batch yang mencakup nomor-nomor satu season (`(25-47)`) dihitung sebagai season pack. Parser Sonarr memetakan nomor itu ke episodenya, dengan nama scene untuk season tersebut (`Jujutsu Kaisen 2nd Season`, `Jujutsu Kaisen S2`), jadi judul yang dinomori dengan salah satu cara tetap dinilai sebagai episode yang benar. Rilis yang tidak dicocokkan Sonarr ke series mana pun, misalnya karena memakai nama scene yang tidak dikenalnya, ditolak seperti yang lain.
- **Specials adalah season 0.** Specials yang dimonitor di Sonarr didaftarkan seperti season biasa, dan dicari sebagai season `00` (indexer yang diminta season `0` malah menjawab season lain). Hanya rilis yang menyebut `S00Exx` yang bisa cocok. Special yang hanya disebut dengan judulnya tidak menghasilkan apa-apa, di Sonarr juga begitu. Specials ditempatkan di folder sesuai nama di **Specials Folder Format**.

Setiap kandidat rilis diperiksa oleh parser Sonarr sendiri (`/api/v3/parse`) dan dinilai menurut quality profile series tersebut. Yang diterima zurg adalah yang juga akan diterima Sonarr.

- **Harus series dan season yang sama.** Sonarr harus mencocokkan judul ke series yang sama. Judul yang tidak cocok dengan series mana pun akan ditolak, kecuali series itu tidak memakai penomoran scene dan pencarian series bawaan Sonarr menemukan series ini sebagai hasil pertama berdasarkan nama dalam judul (misalnya judul berbahasa asing).
- **Pack harus berisi seluruh season.** Pack parsial ditolak. Pack yang ditulis sebagai rentang, misalnya `Season 1 E01-E07`, diterima kalau rentangnya mencakup seluruh season. Pack yang berisi beberapa season dihitung untuk setiap season yang disebutnya (lihat [Paket beberapa musim](#packs-of-several-seasons)). Sonarr membaca `S01-S05` hanya sebagai season 1 dan tidak pernah menyebut di mana rentang berakhir, jadi zurg membaca rentang itu dari judul. Sonarr tetap harus mencocokkannya ke series dan menganggapnya sebagai pack penuh multi-season. Ukurannya dinilai berdasarkan durasi setiap season yang disebut.
- **Episode harus hanya episode itu saja.** Rilis yang berisi dua episode ditolak untuk satu episode.
- **Profile berlaku seperti di Radarr.** Quality harus diizinkan. Skor custom format harus mencapai minimum profile. Ukuran harus sesuai batas quality di **Settings > Quality** untuk durasi episode yang ada di rilis itu. Upgrade harus mengalahkan file saat ini menurut aturan Sonarr. Profile Sonarr tidak punya pengaturan bahasa, jadi bahasa hanya dihitung lewat skor custom format, sama seperti di Sonarr.

Urutan rilis yang diizinkan berbeda dengan Radarr. Season pack dicoba sebelum episode lepasan karena satu grab sudah mencakup banyak episode. Di antara rilis yang diizinkan Sonarr, zurg mengambil yang paling tinggi peringkatnya menurut pengaturan `quality`. Dengan `best`, yang dipilih adalah resolusi tertinggi lalu ukuran terbesar, dan pack dinilai dari isinya per episode. Jadi season yang sudah selesai tayang dengan pack 1080p akan diisi dari pack itu, meski hasil pencarian yang sama memuat semua episode dalam 2160p. Setelah itu proses upgrade mengganti episode per episode. Pack yang berisi lebih dari `max_size_gb` per episode, atau lebih dari `max_season_size_gb` yang kamu tulis untuk satu season, tidak pernah dijadikan kandidat. `best_first: true` mengubah kedua aturan ini. Lihat [Mengambil yang teratas dari profil lebih dulu](#taking-the-profiles-best-first).

Judul yang menyebut resolusi tanpa quality yang diizinkan di profile akan ditolak tanpa bertanya ke Sonarr. zurg membuat paling banyak delapan panggilan ke satu Sonarr sekaligus. Jika Sonarr tidak bisa dihubungi, tidak ada keputusan yang dibuat. Season itu menunggu poll berikutnya dan tidak ada rilis yang dikesampingkan.

### Menempatkan file-file {#placing-the-files}

Setelah rilis diperiksa, video tiap episode masuk ke folder season. Itu folder tempat file season yang sudah ada berada. Untuk season yang belum punya file, folder yang dipakai adalah folder yang ditentukan **Season Folder Format** di Sonarr, misalnya `Season 1`. Seri yang diatur tidak memakai folder season akan menyimpan filenya di folder seri.

- **Setiap episode punya video sendiri.** Video dicari lewat nomor episode dalam namanya, termasuk di dalam arsip rilis. Sebuah pack menempatkan setiap episode yang menjadi alasan pack itu diambil. Sampel dan file `.nfo` tetap berada di `__magic__/__all__`, dan sampel tidak pernah ditempatkan sebagai episode.
- **Pack yang kurang satu episode ditolak sebelum apa pun dipindahkan.** Pack itu disisihkan seperti posting mati, lalu pack berikutnya atau episode lepasan dicoba.
- **Episode lepasan yang namanya tidak menyebut nomornya mendapat video terbesar dari rilis.** Posting yang diobfuskasi sering seperti ini.
- **Video anime atau acara harian ditempatkan di bawah seri dan episodenya.** Rescan membaca file hanya dari namanya dan tidak tahu penomoran scene. `[Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv` di folder seri diimpor sebagai S01E08, padahal parser Sonarr membaca judul yang sama sebagai S02E08. Jadi video ditempatkan sebagai `JUJUTSU KAISEN - S02E08 - [Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv`, yang akan terimpor dengan benar. Nama aslinya tetap dipertahankan setelah episode supaya Sonarr masih bisa membaca kualitas dan grup-nya. Video dari seri standar dan special tetap memakai namanya sendiri, karena nama itu sudah menunjukkan episodenya.
- **Upgrade hanya menggantikan episodenya sendiri.** Video lama dari episode itu disembunyikan dari folder season setelah video baru masuk. Episode lain di folder itu tidak diubah. Disembunyikan berarti di-tombstone, seperti yang dilakukan untuk Radarr.
- **Sonarr di-rescan setelahnya.** zurg memberi tahu mount folder mana yang berubah dan meminta Sonarr melakukan rescan seri.
- **Satu episode yang hilang tidak menahan yang lain.** Jika sebuah episode belum punya rilis yang bisa diambil zurg, episode yang berhasil ditemukan tetap diperiksa dan ditempatkan. Sonarr diminta rescan untuk episode-episode itu segera. Episode yang hilang dicari lagi sesuai jadwal retry biasa.

Sumber Sonarr membutuhkan `__magic__` (`magic.enabled`). Tanpa itu, sumber tidak akan berjalan, dan hal itu ditulis di log serta di halaman acquisition.

**Activity** di Sonarr tetap kosong, seperti di Radarr. Episodenya akan punya file setelah rescan yang diminta zurg. `only_new_items` dan `remove_after_grab` tidak berpengaruh untuk sumber Sonarr.

## Paket beberapa musim {#packs-of-several-seasons}

Sebuah season bisa diambil dari pack yang berisi beberapa season, misalnya `Game.of.Thrones.S01-08.BDRip.1080p` atau `Breaking Bad Season 1-5`. Indexer menyimpan pack seperti ini di bawah setiap season yang dicakupnya. Di feed DMM, 72 dari 691 hasil untuk Breaking Bad season 3 adalah pack dengan beberapa season. Untuk beberapa season, salah satu pack ini adalah satu-satunya salinan yang dimiliki sebuah akun.

- **Judulnya menunjukkan season apa saja.** `S01-S05`, `S01-05`, `[S01-08]`, `S1-9`, `Seasons 1-8`, `Season 1 to 5`, `Season 1 · 2 · 3`, `Stagioni 01-05`, dan `Temporadas 1-4` semuanya dibaca. Judul tanpa nomor season, seperti `Complete Series`, tidak diambil. Judul yang hanya menyebut satu season sebagai kata, seperti `Season 3 Complete`, juga tidak. Judul seperti itu memang tidak pernah dibaca sebagai pack.
- **Hanya season itu yang dipindahkan.** Pack yang diambil untuk season 4 hanya menaruh episode season 4 ke folder season. File season lain tetap berada di tempat library mencantumkannya. Pack yang filenya tidak memuat semua episode dari season tersebut akan ditolak sebelum ada yang dipindahkan, apa pun yang tertulis di judulnya.
- **Ukuran dinilai per episode.** Ukuran pack dibagi dengan jumlah season yang disebutkan, lalu dibagi lagi dengan jumlah episode season itu, dan hasilnya dibandingkan dengan `max_size_gb`, sama seperti encode yang sama jika diposting per episode. Pack 346 GB berisi delapan season masing-masing sepuluh episode berarti 4,3 GB per episode. Remux season 2 I Love Lucy yang berisi 31 episode berukuran 106 GiB, atau 3,4 GiB per episode, dan masih muat di batas 40 yang ditulis. Jika sumbernya tidak mencantumkan episode season tersebut, pack tidak dibatasi per episode. `max_season_size_gb` yang kamu tulis akan membatasi setiap season yang disebut pack, di atas batas per episode. Secara default, batas ini tidak ada.
- **Kualitas tetap yang utama.** Pack diurutkan seperti rilis lainnya: resolusi dulu, lalu isinya per episode, sesuai urutan di halaman season DMM. Pack 2160p untuk satu season diambil sebelum pack 1080p untuk delapan season. Di dalam resolusi yang sama, remux milik satu season didahulukan daripada pack delapan season yang total ukurannya lebih besar tetapi per episodenya lebih kecil.
- **Season lain dari show yang sama memakai pack yang sama.** Setelah satu season mengambil pack beberapa season, season lain dari show itu akan mencoba pack tersebut lebih dulu, sebelum setiap pack dengan resolusi yang sama hasil pencarian mereka sendiri. Pack itu sudah ada di akun, jadi tidak ada biaya tambahan. Saat season-season sebuah show sedang memilih di antara pack beberapa season, mereka memilih satu per satu. Dengan begitu, season yang diminta bersamaan (misalnya satu series Sonarr dengan semua season-nya pada satu polling) tidak masing-masing memilih salinan show yang berbeda. Setelah salah satu dari mereka memilih tanpa pack seperti itu, karena tidak ada di akun atau profil tidak mengizinkannya, sisanya memilih sekaligus. Season yang diminta satu jam kemudian akan mencari dari awal.

## Melihat cara kerjanya {#watching-it-work}

Tautan **Acquisition** di dasbor membuka `/acquisition/` pada port zurg sendiri.
Setiap sumber mendapat satu baris yang menunjukkan berapa banyak judulnya yang sudah selesai, sedang berjalan, menunggu, dikesampingkan, dan antre, di samping jumlah judul yang dikerjakan zurg sekaligus, jumlah panggilan yang dibuat ke satu indexer sekaligus, dan jumlah koneksi news yang boleh dipakai akun `nzb`-nya.
Di bawahnya, setiap sumber punya tabel dengan satu baris per judul. Sebuah baris menampilkan status, apa yang sedang dilakukan judul yang berjalan saat ini (pencarian, berapa hasil yang sudah dinilai dan diterima sejauh ini, kandidat yang sedang diperiksa, pengecekan ke server news, penempatan), percobaannya, release yang dipilih beserta kualitas dan skor yang diberikan sumber, di mana judul itu ditempatkan, dan kapan judul yang menunggu akan dicoba lagi berikutnya. Judul yang semua release-nya sudah tidak tersisa untuk dicoba akan menjelaskan alasannya, dengan penolakan dari sumber dihitung per aturan: `14 refused by the source's own rules (title mismatch 7, quality 5, size 2)`. Release yang ditolak karena resolusinya tanpa bertanya ke sumber dihitung di bawah quality.
Halaman ini memperbarui dirinya sendiri setiap lima detik. Snapshot yang sama ada di `/acquisition/status.json`, di mana alasan tadi menjadi `detail` judulnya. Saat tidak ada sumber yang diaktifkan, atau acquisition sudah dikonfigurasi tapi dijeda, halaman akan memberi tahu hal itu beserta alasannya.

Setiap film yang dipilih releasenya mendapat satu baris di log, untuk mengukur waktu dihabiskan di mana:

```
Acquisition: chose <release> for <title>: results=143 local_refusals=97 radarr_refusals=1 inspected=2 radarr_calls=3 in 4.2s
```

`results` adalah hasil yang dikembalikan pencarian, `local_refusals` hasil yang ditolak tanpa bertanya ke sumber, `radarr_refusals` hasil yang ditolak oleh aturan sumber itu sendiri, `inspected` NZB yang dibaca, `radarr_calls` pertanyaan yang diajukan ke sumber (NZB yang dibaca ditambah penolakan di jalan menuju ke sana, jika sumbernya Radarr), dan waktunya dihitung dari awal pencarian. Release yang ditolak tanpa bertanya dicatat satu per satu hanya pada level debug.

## Memeriksa *arr yang hanya memakai zurg sebagai download client {#checking-an-arr-that-only-uses-zurg-as-its-download-client}

Sonarr atau Radarr yang diarahkan ke endpoint [SABnzbd](sonarr-radarr.md) atau
[qBittorrent](sonarr-radarr-torrents.md) milik zurg melakukan pencariannya sendiri, dan tidak
perlu sumber di sini. zurg tetap membutuhkan API key-nya, karena tiga pengaturannya
menentukan apakah setiap impor hanya berupa rename gratis atau seluruh rilis diunduh
dari akun debrid dan ditulis ke disk zurg: Remove Completed pada klien qBittorrent, folder unduhan
dan root folder berada di satu volume, dan root folder di dalam `__magic__`. Dengan key tersebut, zurg
mengaktifkan Remove Completed sendiri (lihat [qbittorrent.md](sonarr-radarr-torrents.md#what-to-put-in-each-field))
dan memberi peringatan untuk dua pengaturan lainnya. Lihat
[Satu volume untuk folder unduhan dan root folder](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

Cara termudah untuk memberi zurg key ini adalah lewat banner di dashboard utama,
yang dijelaskan di bawah. Atau tambahkan sebagai sumber yang dimatikan:

```yaml
acquisition:
  sources:
    - name: sonarr
      type: sonarr
      enabled: false
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
```

Sumber Radarr atau Sonarr dengan `enabled: false` tidak mengunduh apa pun. zurg tidak pernah
membaca daftar keinginannya dan tidak pernah mencarinya. Dengan `url` dan `api_key`
diisi, dan salah satu dari dua endpoint aktif, zurg hanya membaca root folder, remote path mapping,
dan download client milik \*arr, saat start, setiap sepuluh menit, dan begitu \*arr pertama kali
memanggil salah satu endpoint. Jika Remove Completed pada klien qBittorrent zurg untuk \*arr tersebut
sedang mati, zurg menyalakannya; ini satu-satunya perubahan yang dilakukan zurg, dan zurg
melaporkan layout yang membuat impor menjadi salinan. Setiap sumber dengan URL dan API key,
baik aktif maupun tidak, diperiksa dan dikoreksi dengan cara yang sama. Sumber tersebut
tercantum di halaman acquisition di bawah **Checked, never searched for**, dengan
apa yang diubah zurg. Temuannya masuk ke log, dan `zurg doctor` menampilkannya sebagai
`imports (<name>)`. `library_path` tidak dinilai untuk sumber seperti ini, karena
tidak ada yang ditempatkan untuknya. Sumber yang ditambahkan ke config.yml secara manual dibaca saat start, jadi restart zurg setelah menambahkan sumber dengan cara itu.

zurg juga mendeteksi Sonarr atau Radarr yang tidak bisa diperiksanya. Keduanya mengirim nama mereka di
setiap permintaan ke endpoint (`Sonarr/4.0.20.3014 (alpine 3.24.1)`), jadi zurg
mencatat mana yang memanggilnya dan dari alamat mana. Ketika ada yang memanggil dan tidak ada
sumber dengan jenis yang sama memiliki URL dan API key, zurg mencatat satu peringatan, `zurg
doctor` melaporkannya di baris `*arr settings`-nya, dan dashboard utama menampilkan banner dengan
form untuk URL dan API key. URL diisi dengan tebakan: alamat tempat \*arr memanggil, pada port default-nya (8989 untuk Sonarr, 7878
untuk Radarr). Alamat itu sering kali milik container, dan zurg mungkin bisa atau tidak bisa menjangkaunya, jadi ubah ke URL apa pun yang bisa menjangkau \*arr dari tempat zurg berjalan. API key ada di \*arr pada Settings, General, Security. zurg
pertama-tama meminta status ke \*arr dengan key itu, dan tidak menyimpan apa pun kecuali \*arr menjawab sebagai aplikasi dengan nama yang sesuai. Lalu zurg menambahkan sumber di atas ke config.yml dengan `enabled: false`, dan menjaga isi file lainnya tetap seperti semula, lalu langsung memeriksanya tanpa restart. Form menampilkan apa yang ditemukan dan diubah zurg. Key ditulis ke config.yml dan dikirim ke \*arr, dan tidak ke tempat lain.

Banner dicocokkan berdasarkan jenis, bukan alamat: \*arr memanggil zurg dari dalam container-nya, lewat alamat yang tidak ada hubungannya dengan URL tempat zurg menjangkaunya, jadi satu sumber Sonarr dengan key sudah cukup untuk menyembunyikan banner untuk semua Sonarr.

## Mencari rilis duplikat {#finding-duplicate-releases}

Sebuah upgrade membiarkan release yang digantikannya tetap ada di library Anda. Dengan `magic.allow_delete` dimatikan, perintah hapus dari Radarr atau Sonarr untuk file lama hanya menyembunyikannya di `__magic__`, sehingga release lama tetap ada di `__all__` dan di akun Anda. Grab dari lebih dari satu indexer, atau season pack bersama episode lepas, juga menyisakan beberapa release dari hal yang sama. **Manage > Duplicates** (`/manage/duplicates/`) menampilkan daftarnya, menunjukkan mana yang sedang dipakai Radarr atau Sonarr, dan memungkinkan Anda menghapus yang lain. Halaman ini tidak pernah menghapus apa pun dengan sendirinya.

**Release mana yang sedang dipakai dibaca dari path, bukan dari nama.** Setiap file yang dipegang Radarr dan Sonarr diberi nama berdasarkan path di bawah `__magic__`, dan zurg tahu dari release mana setiap path itu berasal, karena proses pemindahan yang menaruh file di sana mencatatnya. Tampilan ini membaca setiap file yang telah diimpor oleh setiap *arr, dimonitor atau tidak, baik sudah mencapai cutoff atau belum, lalu melacak setiap file ke release-nya. File Sonarr dilacak episode demi episode, jadi season pack yang diambil Sonarr untuk tiga episode dianggap sedang dipakai untuk ketiga episode tersebut.

**Release mana yang mungkin salinan adalah tebakan, dan halaman ini mengatakannya.** Release dikelompokkan dengan sebuah film, atau dengan sebuah season, jika:

- file *arr ada di dalamnya,
- riwayat *arr menyatakan bahwa file diimpor darinya, atau menghapus file yang berasal darinya (karena upgrade, dihapus manual, atau hilang dari disk),
- zurg mengidentifikasinya sebagai IMDb id film atau series tersebut, atau
- nama release-nya sesuai dengan judul dan tahun (selisih tahun satu tahun, atau tahun kedua milik Radarr untuk film, tetap dihitung) atau dengan series dan season.

Setiap release mencantumkan apa saja yang membuatnya masuk ke dalam grup. Sebuah season hanya menjadi grup jika beberapa release memuat episode yang sama: enam puluh release satu-episode dari satu season adalah enam puluh episode yang berbeda. Grup season mencantumkan episode yang dimuat lebih dari satu release, release mana yang memuat masing-masing episode, file Sonarr ada di release yang mana, dan berapa banyak episode yang dimuat setiap release yang tidak dimuat oleh release lain dalam grup itu. Tidak ada release yang dipilih sebagai pemenang. Release yang tidak cocok dengan item Radarr atau Sonarr mana pun berada di bawah **Name matches only**, dikelompokkan berdasarkan nama dan IMDb id-nya.

**Setiap release berstatus In use, No reference found, atau Unknown.**

| Status | Arti |
|---|---|
| In use | Sebuah file yang sedang dipegang Radarr atau Sonarr berada di release ini. Release ini tidak bisa dipilih. |
| No reference found | Setiap Radarr dan Sonarr yang dikonfigurasi sudah dibaca sepenuhnya, dan tidak ada file mereka di release ini. Plex, Jellyfin, dan klien lain yang membaca mount tidak terlihat di sini, jadi ini bukan bukti bahwa tidak ada yang memutarnya. |
| Unknown | zurg tidak bisa memastikan. Setiap release berstatus Unknown selama sebuah *arr tidak bisa dibaca, selama library masih dimuat, atau saat `__magic__` dimatikan. Sebuah release juga berstatus Unknown jika file *arr untuk film atau episode yang sama tidak bisa dilacak ke release mana pun, atau jika riwayat *arr menunjukkan file dari release ini hilang dari disk dan film atau episode tersebut tidak punya file sejak itu. |

**Kualitas ditampilkan dalam istilah profil.** Untuk release yang dipakai *arr, itu adalah nilai kualitas file dari *arr itu sendiri. Untuk release yang pernah diimpor sebelumnya, itu adalah nilai yang diberikan saat itu. Selain itu, kualitas dibaca dari nama release dan halaman ini mengatakannya. Setiap nilai ditempatkan dalam quality profile item tersebut, misalnya "rank 15 of 17 in 4K or best available (cutoff at 17)".

**Penghapusan membaca ulang lebih dulu.** Pilih release lalu pilih **Check again and delete**. zurg membaca ulang file terkini dari setiap *arr, dan baru setelah itu menawarkan penghapusan. Release yang sudah dipakai sejak halaman dimuat akan dilewati, dan release berstatus Unknown hanya dihapus jika Anda mencentangnya lagi di dialog tersebut. Penghapusan itu sendiri menggunakan bulk delete di halaman manage, yang menghapus setiap salinan release dari setiap akun yang memilikinya.

**Kapan dibaca.** Saat pertama kali membuka halaman, semua Radarr dan Sonarr di bawah `acquisition.sources` dibaca, termasuk riwayat impor dan penghapusan. Membaca riwayat library yang besar bisa memakan waktu satu menit. Setelah itu halaman menampilkan apa yang terakhir dibaca dan kapan, sampai Anda memilih **Read Radarr and Sonarr again**. Sumber dengan `enabled: false` tetap dibaca: mematikan acquisition tidak mengubah apa yang dipegang *arr tersebut. Halaman menampilkan jumlah untuk setiap sumber: file yang dibaca, yang dilacak ke sebuah release, yang berada di path di luar `library_path`-nya, dan yang berada di dalam `__magic__` tetapi tidak mengarah ke mana pun. Jika tidak satu pun file dari sebuah sumber yang bisa dilacak ke release, periksa `library_path`-nya.

Laporan yang sama tersedia di `/manage/duplicates/report.json`, dan `POST /manage/duplicates/check` dengan `{"hashes": [...]}` membaca ulang *arr dan memberikan status setiap release.

## Newznab dan Torznab {#newznab-and-torznab}

Entri indexer memberi tahu jenisnya lewat `type`. Jika tidak ada, artinya `newznab`, yaitu jenis yang dipakai semua entri yang ditulis sebelum fitur ini ada. Kueri untuk keduanya sama, tetapi hasilnya berbeda. Hasil Newznab adalah NZB, yang diambil lalu disimpan ke `nzbs/` untuk backend Usenet. Hasil Torznab adalah info hash, yang diserahkan ke akun debrid. Hasil Torznab yang tidak memiliki atribut magnet atau `infohash` akan dilewati. zurg tidak pernah mengunduh `.torrent`, jadi hasil yang hanya bisa dijangkau lewat cara itu tidak bisa diproses.

**Torrent hanya pernah ditambahkan ke akun yang sudah memilikinya.** Setiap akun yang menerima penambahan akan ditawari hash-nya, kecuali akun Real-Debrid yang dilewati untuk nama rilis yang ditolak mentah-mentah, karena cache tiap akun terpisah dan satu akun yang sudah membersihkan sebuah rilis tidak berarti akun berikutnya juga begitu. Akun pertama yang sudah memilikinya akan mengambilnya. Jika tidak ada akun yang memilikinya, ini dianggap kandidat gagal biasa, sehingga proses berpindah ke rilis berikutnya di peringkat, yang mungkin torrent lain atau NZB.

Di TorBox dan Debrid-Link, jika tidak ada hasil, tidak ada yang ditambahkan. Di AllDebrid dan Offcloud, torrent langsung dihapus. Real-Debrid dan Premiumize akan menambahkan torrent lalu memantaunya selama hingga 20 detik. Konten yang sudah ter-cache siap dalam satu atau dua detik. Apa pun yang masih diunduh setelah itu akan dihapus lagi. Jadi tidak ada unduhan yang dibiarkan berjalan di akun. Meski begitu, percobaan yang meleset tetap tidak sepenuhnya gratis. Percobaan itu tetap bisa dihitung terhadap batas penambahan akun. Di TorBox, percobaan ini memakai salah satu dari 60 penambahan uncached yang diizinkan per jam.

Akun yang diberi tanda `watchlist: true` ditawari torrent lebih dulu. Akun lainnya mengikuti urutan dalam daftar `providers:` kamu. Akun yang diberi tanda `add_torrents: false` tidak pernah ditawari torrent.

`prefer` menentukan jenis mana yang dicoba lebih dulu jika keduanya bisa memenuhi target dengan resolusi yang sama. Resolusi didahulukan: torrent 2160p yang sudah dimiliki akun akan diambil sebelum NZB 1080p, apa pun isi `prefer`-nya. `usenet` adalah pilihan default, karena mengambil dari Usenet memakan satu unduhan sedangkan torrent memakan satu slot penambahan akun. `torrents` membalik urutannya, dan `best` menghapus pembedaan itu dan mengambil apa pun yang ada di urutan teratas peringkat, yaitu rilis yang lebih besar dalam satu resolusi.

Satu film mencoba hingga tiga torrent per percobaan. Setiap torrent memakan satu penambahan. Hingga 24 NZB-nya diperiksa sendiri-sendiri, seperti yang dijelaskan di [memilih rilis film](#choosing-a-movies-release). Dengan `usenet`, NZB dari satu resolusi dicoba sebelum torrent-nya. Dengan `torrents`, torrent-nya datang lebih dulu. Dengan `best`, setiap torrent menunggu gilirannya sesuai peringkat. NZB dari satu resolusi dicoba bersama-sama di posisi NZB terbaiknya. Dengan sumber Radarr, NZB dari semua resolusi dicoba bersama-sama di posisi yang terbaik, dimulai dari yang paling murah, seperti yang dijelaskan di bagian itu. Satu paket musim mencoba tiga rilis per percobaan, dari jenis apa pun. Begitu juga setiap episode lepas.

Verifikasi yang ditunggu sebuah grab berbeda tergantung sumbernya. Rilis Usenet dicek ke news server, yang merupakan satu-satunya cara untuk tahu apakah postingannya masih ada. Akun `torbox_nzb` tidak memiliki news server untuk dicocokkan, jadi grab di sana dicek apakah TorBox sudah mengambil NZB-nya. Torrent hanya ditambahkan karena akun menyatakan sudah memiliki kontennya, jadi yang masih perlu dipastikan adalah bahwa rilis tersebut sudah masuk ke library dengan file di dalamnya. Itulah yang dicek, dan rilis yang oleh akun tercatat kosong akan dikesampingkan seperti postingan mati.

Instalasi tanpa akun NZB (`nzb` atau `torbox_nzb`) tetap bisa menjalankan akuisisi hanya dari indexer Torznab. Indexer Newznab-nya tidak dicari di sana, karena tidak ada apa pun di instalasi itu yang bisa memutar NZB. Log akan menyebutkan hal ini sekali untuk masing-masing indexer tersebut. Instalasi tanpa akun yang menerima torrent juga tidak mencari indexer Torznab-nya, dengan cara yang sama. Dalam kedua kasus, rilis dari jenis yang tidak punya tempat untuk disimpan di instalasi itu tidak akan pernah menjadi kandidat. Rilis seperti itu tidak memakai jatah rilis mana pun dalam sebuah percobaan, dan sumber seperti Radarr tidak akan pernah ditanya tentangnya.

### Batas indexer dan kunci yang ditolak {#indexer-limits-and-refused-keys}

**zurg menahan diri di bawah batas DMM, bukan menabraknya.** DMM mengizinkan kunci sponsor 20 pencarian per menit untuk semua feed torrent-nya, jadi zurg mengirim paling banyak satu pencarian ke DMM setiap tiga detik. Pencarian yang melewati batas itu akan menunggu gilirannya, dan menunggu bukan berarti pencarian gagal. Pencarian yang gilirannya baru datang setelah usaha untuk judulnya harus berakhir, atau lebih dari dua menit lagi, tidak akan dikirim: judul tersebut tetap lanjut dengan hasil dari indexer lain.

**Indexer yang menjawab 429 atau 503 dibiarkan dulu selama waktu yang dia minta.** Setiap pencarian, unduhan NZB, dan pengecekan kemampuan menunggu sesuai `Retry-After`-nya, sampai dua menit, termasuk permintaan yang sudah menunggu gilirannya. Indexer yang minta lebih lama tidak akan ditanya sampai waktu itu lewat.

**Beberapa zurg dengan satu kunci DMM berbagi 20 pencariannya.** Setiap zurg tetap menghitung seluruh jatah, jadi dua atau tiga zurg di satu kunci tetap menabrak batas DMM, dan setiap penolakan menjeda pencarian DMM zurg tersebut selama satu menit. Akibatnya, judul bisa menunggu lebih lama untuk pencarian dan pengambilannya.

**Kunci yang ditolak dibiarkan dulu selama satu jam.** Indexer yang menjawab error 100 (kunci salah) atau 101 (akun ditangguhkan, yang dijawab DMM saat sponsor sudah berakhir) tidak akan ditanya lagi selama satu jam, baik untuk pencarian maupun unduhan NZB. Log hanya mencatatnya sekali, misalnya `DMM torrents refused the API key: check dmm_api_key`, dan halaman acquisition menampilkannya di bawah **Indexers not asked now**. Kunci yang kamu ubah di `config.yml` langsung dicek ulang. Error lain hanya berlaku untuk pencarian itu saja.

## Memilih rilis sebuah film {#choosing-a-movies-release}

Kandidat Usenet untuk film dicoba berdasarkan seberapa mahal biayanya untuk dikonfirmasi, bukan hanya seberapa bagus kualitasnya. Post yang berisi satu video bernama hanya butuh dua kali pembacaan artikel di zurg dan biasanya sudah lengkap, sedangkan satu set arsip empat puluh volume butuh satu kali pengecekan ukuran dan pembacaan di kedua ujung setiap volume, dan sekitar dua pertiga set remux multi-volume di indexer sudah hilang. Jumlah `files` dari indexer itu sendiri memperkirakan bentuk post, jadi kandidat diurutkan berdasarkan jumlah ini: sepuluh file atau kurang, lalu sampai tiga puluh, lalu lebih banyak, lalu tidak diketahui, dan berdasarkan jumlah file di dalam setiap kelompok. Di antara post dengan biaya yang sama, jika sumber seperti Radarr menilai rilis dengan profil miliknya sendiri, judul yang menyebut WEB-DL atau WEBRip didahulukan, lalu Blu-ray, lalu sisanya, dan post yang lebih besar didahulukan di setiap kelompok. Peringkat dari sumber itu sendiri tidak dipakai di sini, karena hanya bisa diketahui dengan bertanya ke sumber, dan zurg baru bertanya tentang sebuah rilis saat akan memeriksanya. Tanpa sumber, peringkat kualitas lalu ukuran yang menentukan. Jika tidak ada sumber yang menilai kandidat, resolusi yang diminta oleh pengaturan `quality` didahulukan sebelum biaya, jadi watchlist yang diatur ke `best` tetap mendapatkan resolusi terbaik yang tersedia, dengan post termurah didahulukan di dalamnya. Hasil yang judulnya merujuk ke salah satu bagian dari post terpisah (`[1/9] "Movie.part1.rar"`) tidak pernah dijadikan kandidat, dan dari dua post dengan nama yang sama hanya post dengan jumlah file lebih sedikit yang disimpan, karena pustaka hanya bisa menampung salah satunya.

Setelah itu, hingga 24 kandidat diperiksa: setiap NZB diunduh dan dibaca dengan parser milik zurg sendiri. Post dengan paling banyak dua file konten, salah satunya video bernama `.mkv`, `.mp4`, `.m4v`, `.avi`, `.mov`, atau `.ts` berukuran minimal 500 MB, disebut direct post; volume PAR2 dan sidecar seperti `.nfo`, `.sfv`, `.srr`, `.nzb`, gambar, `.txt`, `.url`, dan `.exe` tidak dihitung sebagai konten. Direct post pertama langsung disimpan. Archive post ditahan dulu sampai direct post yang ada habis, lalu dicoba dengan volume paling sedikit lebih dulu, melalui gerbang yang hanya membolehkan paling banyak enam rilis arsip menunggu di news server dalam satu waktu. Post yang isinya hanya data perbaikan dan sidecar tidak pernah disimpan. NZB yang sudah diperiksa disimpan di memori, jadi saat rilis yang sudah disimpan ternyata mati dan judulnya dicoba lagi, kandidat berikutnya langsung dicapai tanpa mengunduh ulang NZB sebelumnya. Pencarian dan unduhan NZB berbagi satu batas permintaan yang sedang berjalan per indexer, dan jika indexer membalas `429` atau `503`, permintaan diulang setelah jeda, dengan menghormati `Retry-After`-nya. Dashboard menampilkan setiap langkah: pencarian, kandidat mana yang sedang diperiksa, dan apa yang sudah disimpan. Serial memakai alur awal: tiga rilis peringkat terbaik yang tidak dikesampingkan. Jika sumber menilai rilis, seperti yang dilakukan Sonarr, setiap rilis diajukan ke sumber lebih dulu, dan rilis yang ditolak sumber tidak memakan salah satu dari tiga slot. `best_first` mengubah urutan kedua alur seperti yang dijelaskan di bagian berikutnya.

## Mengambil yang teratas dari profil lebih dulu {#taking-the-profiles-best-first}

```yaml
acquisition:
  best_first: true
```

Nonaktif secara default. Jika diaktifkan, pengambilan pertama dari sumber Radarr atau Sonarr akan mengikuti urutan preferensi dari quality profile, bukan berdasarkan biaya pengecekan sebuah rilis. Watchlist Plex dan Seerr tidak punya profile, jadi tidak terpengaruh. Halaman acquisition akan menunjukkan kalau fitur ini sedang aktif.

- **Resolusi terbaik dari profile didahulukan.** Setiap rilis ditempatkan berdasarkan resolusi yang tertulis di judulnya. Posisinya ditentukan oleh kualitas terbaik yang diizinkan profile di resolusi tersebut. zurg membacanya dari profile yang sudah dimilikinya dan tidak meminta apa pun lagi dari Radarr dan Sonarr. WEB-DL, Blu-ray, dan remux dengan resolusi yang sama berbagi posisi yang sama. Di dalam satu posisi, film tetap mengambil rilis yang paling murah untuk dicek. Serial mengambil rilis yang paling tinggi peringkatnya di `quality`. Judul yang tidak menyebut resolusi ditaruh paling akhir.
- **Cutoff dihitung sebagai yang teratas.** Selama profile mengizinkan upgrade, setiap kualitas di atas atau sama dengan cutoff dianggap sama dengan cutoff. Proses upgrade tidak akan pernah menggantikan salah satu dari kualitas tersebut. Profile yang melakukan upgrade sampai WEB 1080p tidak mendapat keuntungan dari opsi best first, meskipun profile itu juga mengizinkan 2160p. Profile yang tidak mengizinkan upgrade tetap memakai seluruh urutannya. File pertama yang didapat akan disimpan.
- **Turun ke bawah profile jika gagal.** Rilis yang NZB-nya tidak bisa diunduh atau dibaca akan dilewati. Rilis yang ditolak oleh news server tetap disingkirkan seperti sebelumnya. Rilis berikutnya dalam urutan profile akan dicoba. Satu percobaan tetap hanya membaca paling banyak 24 NZB secara keseluruhan, apa pun posisinya.
- **Fitur ini didahulukan sebelum preferensi Usenet atau torrent.** Torrent yang sudah dimiliki sebuah akun akan diambil lebih dulu daripada NZB yang berada di posisi lebih rendah di profile. `prefer` tetap menentukan pilihan antara NZB dan torrent yang berada di posisi yang sama.
- **Season pack harus sama baiknya dengan episode lepas.** Pack yang peringkatnya lebih rendah dari episode lepas dari pencarian yang sama akan dilewati. Episodenya kemudian diambil satu per satu. Sonarr juga membuat pilihan yang sama. Hanya pencarian itu saja yang dibandingkan. Sebuah episode tidak akan dicari lagi secara terpisah untuk memastikan tidak ada rilis yang lebih baik.

Fitur ini punya konsekuensi. Bagian teratas profile 2160p sebagian besar berisi set remux dan Blu-ray dengan empat puluh volume atau lebih, bukan file video tunggal. Set seperti itu butuh waktu lebih lama untuk dicek. Lebih sering sudah hilang dari news server. Selain itu, set tersebut juga harus menunggu giliran di gerbang archive. Akibatnya, file pertama biasanya datang lebih lama. Jika semua rilis terbaik sebuah judul sudah hilang, setiap rilis itu akan diambil, dicek, lalu disingkirkan sebelum zurg turun ke bawah profile. Sebuah season yang diambil sebagai episode lepas memerlukan beberapa kali pengambilan, sedangkan dengan pack cukup satu kali. Yang dihemat adalah pengambilan kedua. File pertama yang sudah berada di cutoff tidak akan pernah di-upgrade.

## Apa yang dilakukan akuisisi pada daftar milik sumber {#what-acquiring-does-to-the-sources-own-list}

Watchlist Plex adalah daftar yang dibuat seseorang, dan itu satu-satunya catatan bahwa mereka menginginkan sebuah judul. Plex tidak menyimpan riwayat entri yang sudah dihapus. Dua pengaturan menentukan apa yang boleh dilakukan zurg terhadap watchlist itu. Keduanya berlaku untuk sumber `plex_watchlist`. Sumber Seerr dan Radarr tidak punya daftar yang ditulis zurg, jadi keduanya tidak berpengaruh di sana.

`remove_after_grab` (default `true`) menghapus judul yang sudah didapat dari watchlist setelah rilis di baliknya diperiksa. Begitulah fitur ini selalu bekerja: watchlist dibaca sebagai antrean hal yang harus didapat, dan judul yang sudah didapat zurg dianggap selesai. Kalau kamu atur ke `false`, watchlist tetap jadi watchlist, yaitu daftar yang tahan lama untuk dijelajahi, dan zurg memenuhinya di latar belakang tanpa mengubahnya. Membiarkan judul tetap di daftar tidak memakan biaya untuk dicek ulang. Buktinya sudah mencakup judul itu, jadi tidak ada indexer yang ditanya lagi soal judul tersebut.

Judul yang tidak didapat zurg sama sekali tetap ada di watchlist, apa pun pengaturan ini. Kalau setiap rilis yang menuntaskan judul itu sudah ada di library, entah salinanmu sendiri atau yang dibawa permintaan lain, tidak ada yang diambil atau ditambahkan. Menghapusnya hanya akan mengubah daftarmu. Rilis-rilis itu tetap diperiksa, dan judul itu tetap dihitung selesai, jadi tidak dicari lagi selama masih ada di daftar. Kalau dihapus lalu ditambahkan lagi, ia akan tetap ada. Serial yang salah satu musim atau episodenya pernah diambil zurg dianggap sudah didapat, dan akan keluar seperti biasa.

`only_new_items` (default `true`) mengadopsi apa pun yang sudah ada di daftar saat sumber pertama kali dijalankan, dan hanya bertindak atas yang ditambahkan setelahnya. Saat fitur ini diaktifkan, yang dimulai adalah memantau sebuah daftar, bukan menghabiskan satu malam untuk mengerjakan semuanya. Atur ke `false` kalau kamu ingin memperlakukan daftar yang sudah ada sebagai tumpukan tertunda.

Pengaturan ini berlaku **sekali, saat sumber pertama kali dijalankan**. Sumber yang sudah punya antrean berarti sudah berjalan, dan antrean itulah, bukan sakelar ini, yang mencatat apa yang sudah dan belum dikerjakan. Jadi mengaktifkannya nanti tidak akan pernah menghapus tumpukan yang sedang berjalan. Judul yang sudah diadopsi tetap diadopsi selama masih ada di daftar. Menghapusnya lalu menambahkannya lagi adalah permintaan baru yang biasa.

## Memverifikasi grab {#verifying-a-grab}

Sebuah NZB yang tersimpan belum tentu rilis. Indexer yang menjawab, jawabannya bisa diurai sebagai NZB, dan file-nya sampai ke `nzbs/` itu semua fakta tentang indexer, bukan tentang posting. Jadi setiap NZB yang diambil akan dicek ke akun news yang sudah dikonfigurasi sebelum mesin mengonfirmasi permintaan. Enam belas artikel pertama dan artikel terakhir dari setiap file konten ditanya dengan `STAT`. Artikel pertama dari setiap file, ditambah beberapa lagi untuk rilis dengan sedikit file, diunduh utuh (paling banyak enam puluh empat). Alasannya, server news bisa menjawab `STAT` untuk artikel yang kontennya sudah mereka turunkan. Artikel yang ditolak `STAT` juga diunduh utuh sebelum dianggap hilang, karena server news bisa juga menolak `STAT` untuk artikel yang masih mereka sajikan (NewsDemon pernah begitu pada 2026-10-21). Paling banyak enam belas artikel seperti ini per rilis. Pengecekan ini sama dengan yang dilakukan `/api?mode=addfile` untuk Sonarr dan Radarr. Ada tiga kemungkinan jawaban, dan memisahkannya itu intinya:

- **Artikel hilang.** Pengambilan tidak dihitung. Tanda terima dibuka lagi, jadi target kembali diminta, dan rilis itu dicatat sebagai mati selama 30 hari. Dengan begitu, percobaan berikutnya akan memilih kandidat berikutnya, bukan kembali ke rilis yang sudah ada di pustaka. Rilis yang ada di daftar ini bukan kandidat: tidak diunduh, dan tidak memakan salah satu kandidat yang dicoba dalam satu percobaan. Jadi deretan posting mati di urutan atas akan dilewati, bukan membuat semua yang di bawahnya tidak terjangkau. Season pack yang mati membuat seluruh season kembali diminta, dan episode lepasannya yang diambil. NZB yang disimpan oleh permintaan ini sendiri akan dihapus dari folder pantau, supaya setelah restart NZB itu tidak dimuat dan dicek lagi sebelum pustaka terbuka. NZB yang sudah ada di folder pantau atau pustaka, dan NZB yang diimpor Sonarr atau Radarr, tetap di tempatnya.
- **Akun tidak bisa ditanya.** Pool sedang mati, akun kena pembatasan laju, atau kasus biasa ketika pustaka belum mendaftarkan NZB baru. Karena belum ada yang terbukti, belum ada keputusan: permintaan dicek ulang dalam 20 detik, lalu setelah 40 dan 80 detik, lalu setiap dua menit. Waktu tunggu ini tidak memakan percobaan ulang. Pengecekan yang hanya kehabisan waktu tidak termasuk kasus ini. Pengecekan itu langsung dimulai lagi dengan waktu penuh, sampai tiga kali, sebelum mulai menunggu. Waktu penuhnya lima menit, atau lebih lama untuk rilis dengan banyak file pada akun dengan sedikit koneksi. zurg menghitungnya dari jumlah file dan koneksi, dari pengecekan paling lambat yang pernah diukur, dan dari enam pengecekan yang berjalan bersamaan, lalu menggandakannya. Rilis 90 volume di empat koneksi sekarang mendapat sekitar 53 menit. Dulu lima menit selalu habis di setiap percobaan, sampai rilis itu disisihkan tanpa pernah dicek. Dua puluh pengecekan selama dua jam yang tidak memastikan apa pun membuat rilis itu disisihkan seperti rilis mati, dan percobaan berikutnya mencoba rilis lain. Permintaan tidak pernah dikonfirmasi untuk rilis yang tidak bisa dicek siapa pun.
- **Rilisnya ada.** Tanda terima melepas apa yang ditahannya, dan konfirmasi dilanjutkan.

Pengecekan menunggu sampai zurg selesai mempelajari ukuran file rilis yang pasti, atau sudah menyerah mempelajarinya. Titik ini sama dengan titik yang dicek endpoint SABnzbd. Mempelajari ukuran berarti membaca artikel pertama dari setiap file, dan pengecekan juga melakukannya, jadi menjalankan keduanya bersamaan hanya membuat keduanya lebih lambat. Pada daftar 99 film, mengecek setiap rilis begitu muncul di daftar membuat file terakhir baru masuk ke folder Radarr setelah hampir sembilan menit. Pengecekan yang masih menunggu ukuran saat waktunya habis langsung dimulai lagi, sama seperti pengecekan yang kehabisan waktu. Rilis yang masih dihitung ukurannya setelah 30 menit tetap dicek. Paling banyak enam rilis dicek bersamaan, sisanya menunggu gilirannya.

Pengecekan hanya membaca. Ia tidak memindahkan isi artikel ke cache dan tidak mencatat artikel mati, jadi tidak bisa membungkam file yang bisa diputar. Ketika pass penentuan ukuran baru saja mengunduh artikel pertama sebuah file, pengecekan membaca salinan itu dan tidak mengunduhnya lagi.

Instalasi tanpa akun NZB (`nzb` atau `torbox_nzb`) tidak punya apa pun untuk mengecek pengambilan NZB. Pengambilan tetap berjalan di sana jika akun debrid menerima torrent. Setiap torrent dicek dengan melihat apakah ia sampai ke pustaka dengan isi file, seperti yang dijelaskan di [Newznab dan Torznab](#newznab-and-torznab). Torrent itu juga harus memuat sesuatu yang bisa diputar: video, audio, atau arsip yang bisa di-stream zurg (RAR, 7z, zip, atau bagian bernomor). Torrent yang hanya berisi program, image disc, atau teks adalah palsu. Hal seperti ini sering muncul dalam beberapa jam pertama setelah episode baru tayang. Torrent seperti itu disisihkan seperti posting mati, dan rilis berikutnya langsung dicoba. Jika zurg menambahkannya ke akun untuk permintaan ini, torrent itu dihapus lagi dari akun. Torrent yang sudah ada di akun sebelumnya dibiarkan di tempatnya. Pengambilan NZB tidak pernah dikonfirmasi tanpa akun NZB, karena tidak ada yang bisa mengeceknya atau memutarnya. NZB yang masih menunggu dari sebelum akun NZB terakhir dihapus akan disisihkan seperti posting mati, dan rilis berikutnya dicoba.

## Penyimpanan dan pemulihan {#persistence-and-recovery}

`data/acquisition.json` menyimpan ID sumber/permintaan, percobaan, tenggat coba ulang, pekerjaan yang sedang berjalan, dan bukti untuk setiap akuisisi individual, termasuk episode. File ini juga mencatat, per sumber, bahwa snapshot pertama sudah diadopsi, sehingga `only_new_items` diputuskan sekali saja, bukan setiap kali restart.
Target media dan edisi yang cocok memakai ulang bukti lintas sumber. Nama file rilis juga dicek duplikatnya terhadap pustaka dan NZB yang sudah disimpan. Bukti juga membawa grab yang masih menunggu jawaban dari news server, dan ledger menyimpan rilis yang sudah ditemukan mati, sehingga restart di tengah penantian tidak mengakui grab yang belum dicek dan tidak mengembalikan rilis mati ke proses ranking.
Bukti tidak dipercaya selamanya: sebelum judul dianggap sudah dimiliki, zurg memastikan bahwa yang menuntaskannya masih ada, yaitu video yang sudah ditempatkan di folder Radarr atau Sonarr, atau untuk item daftar keinginan DMM, watchlist Plex, atau judul Seerr, rilisnya sendiri ada di pustaka. Jika sudah hilang sejak itu, zurg mencarinya lagi, juga ketika judulnya masih terdaftar dan job-nya sudah selesai, dan rilis yang dihapus dari halaman manage tidak akan diambil lagi.

Setiap rilis yang disimpan langsung ditulis ke disk. Jumlah percobaan dan waktu coba ulang ditulis dalam satu menit, jadi jika terjadi crash, paling banyak satu menit datanya hilang, tetapi grab tidak pernah hilang. Penulisan melakukan flush file sementara, mengganti ledger, lalu flush direktori induk jika didukung. NZB yang sudah tertulis sebelum crash tetap dipakai ulang, meskipun penulisan ledger terakhir belum selesai. Setelah akuisisi tercatat, percobaan hapus dari Plex tidak akan mengakuisisi judul itu lagi.

Kegagalan dicoba ulang setelah 5, 10, dan 15 menit, lalu satu jam, lalu enam jam. Dari situ, judul menunggu separuh dari lamanya ia gagal, jadi jedanya makin panjang: sekitar setengah hari setelah sehari gagal, dua hari setelah empat hari, dan paling lama sekitar seminggu, plus minus seperempat, supaya judul yang gagal bersamaan tidak coba ulang bersamaan. Percobaan yang habis lima menit tanpa menemukan apa pun juga dihitung sebagai kegagalan. Percobaan yang tidak menemukan apa-apa saat salah satu indexer Anda tidak bisa ditanya, karena ia meminta dibiarkan sampai waktu tertentu yang paling lama satu hari lagi (`Retry-After`), tidak dihitung: judul dicoba lagi setelah waktu itu, paling lama sama panjang lagi setelahnya, supaya antrean judul tidak meminta indexer sekaligus. Indexer yang istirahat sepuluh menit berarti percobaan berikutnya dalam dua puluh menit. Ini terjadi paling banyak tiga kali berturut-turut, lalu percobaan dihitung seperti biasa. Indexer yang tidak menyebut waktu, misalnya yang menjawab 410 Gone atau menolak kunci API, tidak ditunggu. Judul yang gagal selama dua minggu, dengan minimal delapan percobaan, akan **parked**: zurg berhenti menanyakannya ke indexer. Judul itu tetap tampil di halaman akuisisi sebagai parked, dengan lama gagal dan alasannya, dan log mencatatnya sekali. **Resume** di halaman itu, untuk satu judul atau untuk semua judul parked dari sebuah sumber, memulainya lagi dari coba ulang pendek pertama. Sumber yang berhenti mendaftar judul lalu mendaftarnya lagi berarti meminta ulang, jadi itu juga melanjutkannya. Grab yang dikonfirmasi news server memulai ulang hitungan dua minggu judul itu, sehingga musim yang masih menemukan episode tidak pernah di-parked. Upgrade juga tidak, dari sumber mana pun: rilis yang lebih baik bisa keluar berbulan-bulan kemudian dan judulnya tetap terdaftar, jadi judul itu tetap dicoba dengan jarak paling lama seminggu. Begitu pula item di daftar keinginan DMM Anda, dengan alasan yang sama: film yang belum rilis, atau film lama yang belum ada yang memposting, tetap wanted sampai diambil atau Anda menghapusnya. Hitungan dan tenggat bertahan melewati reboot, termasuk shutdown yang lama.

Antrean yang gagal selamanya mahal dengan cara yang tidak terlihat di daftar judul. Di satu instalasi, ribuan judul Radarr dan Sonarr yang tidak ditemukan apa pun, dicoba ulang setiap enam jam tanpa henti, membuat indexer naik dari beberapa ratus kueri sehari menjadi puluhan ribu, dan indexer akhirnya menangguhkan akun. Kebanyakan adalah film tanpa rilis Usenet dan upgrade yang semua rilisnya yang diizinkan profil sudah ditolak. Permintaan Seerr yang masih terbuka tetap dipantau. Item Plex hanya keluar dari watchlist setelah semua musim yang direncanakan sudah diakuisisi *dan* dicek (NZB dicek ke news server, atau pada akun `torbox_nzb` dengan melihat apakah TorBox sudah mengambilnya; torrent dicek dengan mencapai pustaka dengan sesuatu yang bisa diputar), hanya jika `remove_after_grab` mengizinkan, dan hanya jika zurg sudah mengambil sesuatu untuk item itu. Fallback episode lepasan tetap terbatas pada episode yang ditemukan di hasil indexer.

Sumber yang tidak tersedia menjeda pekerjaannya sendiri. Jika penulisan status gagal, akuisisi lanjutan dijeda sampai penyimpanan berhasil. Ledger yang tidak bisa dibaca atau tidak didukung menjeda akuisisi dan file tetap dipertahankan; perbaiki atau pulihkan, lalu restart zurg. Layanan zurg lainnya tetap berjalan.

File `data/plex-watchlist.json` lama diimpor satu kali beserta riwayat, coba ulang, dan percobaan yang hanya menunggu penghapusan Plex, dalam keadaan utuh. File aslinya tetap disimpan. Kedua ledger ikut dalam backup biasa tanpa `--include-caches`. Pertahankan `data/` dan `nzbs/` saat container diganti.

## Menambahkan adapter lain {#adding-another-adapter}

Implementasikan `acquisition.Source` di package-nya sendiri:

1. `ID()` mengidentifikasi instance tersebut setelah restart.
2. `List(ctx)` mengembalikan snapshot lengkap dari referensi `Item`. Gagalkan snapshot jika terjadi error pagination. Simpan hanya metadata, jangan pernah menyimpan kredensial atau objek user API yang lengkap.
3. `Resolve(ctx, item)` memvalidasi ulang item dan mengembalikan target movie, season, atau episode yang sudah dinormalisasi. `Gone` membatalkan pekerjaan yang tidak diinginkan. `Follow` menjaga request yang masih terbuka tetap dipantau setelah target saat ini didapatkan.
4. `Complete(ctx, item)` menandai acquisition satu kali sebagai selesai. Harus tetap aman jika dipanggil berulang kali setelah crash. Daftar read-only bisa pakai no-op. Engine hanya memanggilnya setelah semua grab di balik item sudah merespons, jadi adapter tidak perlu memeriksa release sendiri. Jangan anggap pemanggilan ini sebagai bukti apa pun selain itu.

Source yang punya quality profile sendiri juga bisa mengimplementasikan `acquisition.Assessor`, yang menilai tiap kandidat release berdasarkan aturannya sendiri. Adapter Radarr dan Sonarr melakukannya lewat parser masing-masing.

Daftarkan tipe konfigurasi dan factory-nya di acquisition service. Queue, persistence, retry, dan executor tidak perlu cabang khusus untuk source tertentu. Trakt, MDBList, dan Simkl bisa cocok dengan kontrak ini, tetapi belum diimplementasikan.
