# Bagaimana cara streaming Usenet di Plex tanpa mengunduh? {#how-can-i-stream-usenet-in-plex-without-downloading}

Gunakan **zurg**. Taruh file NZB di folder `nzbs` milik zurg. Dalam satu atau dua detik, rilisnya muncul di folder `movies` atau `shows` milik zurg. Plex membacanya dari sana seperti file di disk. Saat kamu menekan play, zurg hanya mengambil potongan untuk bagian film tersebut dari penyedia Usenet kamu. Tidak ada yang perlu menunggu unduhan selesai. Kamu tidak memerlukan downloader seperti SABnzbd atau NZBGet, dan rilis 60 GB tidak memerlukan ruang disk 60 GB. Usenet tersedia di build nightly zurg untuk [sponsor DMM](../../guides/sponsorship.md).

Selain zurg, kamu memerlukan dua hal. Pertama, akun **penyedia Usenet**, tempat file-filenya disimpan. Kedua, **NZB**, yang menunjukkan lokasi setiap rilis. Tab **Usenet** di DMM bisa mencari NZB untuk film atau serial apa pun, jadi indexer bersifat opsional. Baru pertama kali mendengar soal ini? [Usenet untuk pemula](../../guides/usenet-for-beginners.md) menjelaskan bagian-bagiannya.

Tidak punya akun Usenet? Tab **Usenet** di DMM juga bisa **Send** rilis ke akun Real-Debrid kamu. Rilis itu kemudian diputar seperti library Real-Debrid lainnya, dengan [build gratis zurg](mount-real-debrid.md) atau [di Plex](../../guides/real-debrid-plex.md).

[Bandingkan NZBDav dan pembaca Usenet lainnya](../../guides/nzbdav-alternatives.md) untuk pembacaan pertama, seek, dan kecepatan berkelanjutan.

## Tonton proses pengaturannya {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Tonton di YouTube dalam [bahasa Inggris](https://youtu.be/VMk6CyNWWF0) atau [bahasa Portugis Brasil](https://youtu.be/Xk5gSjRNwxk).

## Yang kamu butuhkan {#what-you-need}

- **Status sponsor.** Jadilah sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/). Ini memberi akun GitHub kamu akses ke nightly zurg.
- **Akun penyedia Usenet**: alamat server, username, password, dan berapa banyak koneksi yang diizinkan paket kamu.
- **Plex Media Server di mesin yang sama dengan zurg**, karena Plex membaca file dari folder zurg.

## 1. Pasang zurg dengan akun Usenet Anda {#1-install-zurg-with-your-usenet-account}

Setiap halaman setup dimulai dengan installer satu baris: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) atau [Docker](../setup/docker.md). Saat muncul pertanyaan `Choose one or more providers in priority order:`, ketik `4` untuk **Usenet (NZB)**. Setelah itu, akan ditanyakan:

| Yang ditanyakan | Yang Anda ketik |
|---|---|
| `Usenet server host:` | Server penyedia Anda, misalnya `news.example.com` |
| `Usenet username:` | Username Usenet Anda |
| `Usenet password` | Password Anda. Tidak akan terlihat saat Anda mengetik. |
| `Usenet port [563]:` | Tekan Enter. `563` adalah port terenkripsi. |
| `Usenet connections [8]:` | Jumlah koneksi yang diizinkan paket Anda. zurg membaca sesuai angka ini, jadi jika angkanya kecil, pemutaran akan terasa lambat. |

Sudah punya akun debrid di zurg? Ketik keduanya, misalnya `1,4` untuk Real-Debrid dan Usenet. Keduanya akan masuk ke folder `movies` dan `shows` yang sama.

Saat zurg mulai, ia memeriksa akun Usenet Anda. Jika tidak bisa masuk, log akan menampilkan `Cannot reach the news server for nzb:` beserta alasannya.

## 2. Tambahkan NZB {#2-add-an-nzb}

1. Di [DMM](https://debridmediamanager.com), buka film atau serial lalu tekan tab **Usenet**.
2. Tekan ikon file di ujung sebuah baris. Ikon ini menyimpan NZB yang diberi nama sesuai rilisnya.
3. Salin file itu ke folder `nzbs` di dalam folder zurg. Kalau pakai Docker, `nzbs` ada di samping compose file.

Log zurg akan menampilkan `Loaded NZB <name>: <n> files` dan rilisnya muncul di bawah `movies` atau `shows`.

Simpan NZB langsung di `nzbs`. zurg melewati subfolder dan file `.nzb.gz`. Untuk penamaan dan rilis yang tidak biasa, lihat: [Add NZB files](usenet.md#3-add-nzb-files).

## 3. Tambahkan folder-folder di Plex {#3-add-the-folders-in-plex}

Tambahkan folder `movies` dari zurg ke Plex sebagai library **Movies**, dan `shows` sebagai library **TV Shows**, lalu biarkan zurg memberi tahu Plex tentang rilis baru. [Library Real-Debrid di Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) memuat kedua langkah tersebut. Langkahnya sama untuk Usenet.

## 4. Biarkan Sonarr dan Radarr mengambilnya (opsional) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg bertindak sebagai SABnzbd.** Sonarr dan Radarr mengirim NZB ke zurg dan mengimpor rilisnya tanpa ada yang diunduh. Lihat [Sonarr & Radarr untuk Usenet](sonarr-radarr.md).
- **DMM adalah indexer.** Feed Newznab DMM mencari Usenet untuk Sonarr, Radarr dan Prowlarr dengan API key DMM Anda. Lihat [Indexer apa yang harus saya gunakan di Sonarr dan Radarr](../../dmm/sonarr-radarr-indexer.md).
- **Atau zurg mencari sendiri.** Dengan API key DMM Anda di config zurg, zurg mengambil judul yang Anda tekan **Want** di DMM. Lihat [Daftar keinginan DMM](dmm-wanted.md).

## Ketika ada yang salah {#when-something-is-wrong}

| Yang Anda lihat | Yang harus dilakukan |
|---|---|
| Log zurg: `Cannot reach the news server for nzb: ...` | zurg tidak bisa masuk ke provider Anda. Periksa alamat server, username, dan password. Port `563` dipakai dengan TLS, port `119` tanpa TLS. |
| Log zurg: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | NZB sudah terbaca, tetapi zurg tidak bisa menjangkau provider Anda untuk memutarnya. Perbaiki akun seperti pada baris di atas. |
| Provider Anda menolak koneksi, misalnya `502 Too many connections` | Jumlah koneksi zurg diatur lebih tinggi dari yang diizinkan paket Anda, atau ada aplikasi lain yang memakai login yang sama. Turunkan `connections` di `config.yml` sesuai jumlah pada paket Anda. |
| Tidak ada baris `Loaded NZB` setelah Anda menyalin file | File berada di subfolder, berakhiran `.nzb.gz`, atau tidak ada di folder `nzbs` zurg. Pindahkan langsung ke dalam `nzbs`. |
| Sebuah release muncul dengan nama acak, seperti deretan huruf dan angka | zurg memberi nama release sesuai nama file NZB-nya. Ganti nama `.nzb` menjadi nama release. Tab Usenet di DMM menyimpannya dengan nama yang benar. |
| Pemutaran tersendat atau ada bagian yang diam | Potongan release sudah hilang dari provider Anda. zurg membangunnya kembali jika post memiliki file perbaikan. Server berita kedua bisa mengatasi sebagian besar masalah ini: lihat [server berita kedua](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex tidak menemukan apa pun | Pastikan release ada di folder `movies` atau `shows` milik zurg, lalu tekan **Scan Library Files** di Plex. |

Tabel lengkapnya ada di [Usenet dengan zurg](usenet.md#troubleshooting). Masih buntu? Tanyakan di forum **zurg-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah saya perlu SABnzbd atau NZBGet? {#do-i-need-sabnzbd-or-nzbget}

Tidak. zurg memutar rilis langsung dari penyedia Anda. Untuk Sonarr dan Radarr, zurg menjawab sebagai SABnzbd itu sendiri.

### Berapa banyak disk yang dibutuhkan? {#how-much-disk-does-it-need}

Sangat sedikit. zurg menyimpan cache kecil berisi potongan data yang baru dibaca, default-nya 512 MB. Cache ini tidak pernah menyimpan seluruh rilis.

### Apakah saya perlu indexer? {#do-i-need-an-indexer}

Tidak perlu untuk memulai. Tab **Usenet** di DMM mencari NZB untuk film atau serial apa pun. Indexer Newznab milik Anda sendiri juga bisa dipakai.

### Apakah ini bisa dipakai di Jellyfin, Emby, atau Infuse? {#does-it-work-in-jellyfin-emby-or-infuse}

Ya. Keduanya membaca folder `movies` dan `shows` yang sama. Untuk Jellyfin saja, [siapkan plugin zurg NZB](usenet-jellyfin.md) tanpa mount.

### Bisakah saya menonton tanpa server Plex? {#can-i-watch-it-without-a-plex-server}

Ya, dengan rex. Setiap aplikasi Plex melihatnya sebagai server Plex, dan zurg mengirimkan library Usenet kamu ke sana. Lihat [Tonton library debrid kamu di Plex pada TV](../../rex/debrid-plex-tv.md).
