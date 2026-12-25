# Apa cara terbaik menggunakan TorBox dengan Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Jika Anda hanya menonton di Jellyfin 12, gunakan [plugin TB zurg](#way-2-the-tb-zurg-plugin). Plugin ini berjalan di dalam Jellyfin dan tidak membutuhkan rclone, folder yang di-mount, atau layanan zurg terpisah. Jika Plex, Infuse, atau aplikasi arr membutuhkan file yang sama, pilih [folder yang di-mount oleh zurg](#way-1-zurgs-folder).

Kedua cara memerlukan [sponsorship DMM](../../guides/sponsorship.md) dan paket TorBox berbayar. **TorBox Essential sudah cukup.** Untuk cara mount, gunakan build nightly khusus sponsor dari zurg. Build publik gratis hanya mendukung Real-Debrid.

| | Folder zurg | Plugin TB zurg |
|---|---|---|
| Yang berjalan | zurg di samping Jellyfin | Hanya Jellyfin |
| Aplikasi lain bisa membaca pustaka (Plex, Infuse, Sonarr dan Radarr) | Ya | Tidak |
| Unduhan TorBox baru sampai ke Jellyfin | Setelah zurg mendeteksi perubahan dan memberi tahu Jellyfin | Pada sinkronisasi berikutnya, setiap enam jam |
| Kebutuhan | Jellyfin di mesin yang sama dengan zurg | Jellyfin 12 |

## Apakah plugin bisa menemukan film di luar pustaka TorBox saya? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

Plugin ini menyinkronkan pustaka Anda. Untuk menambahkan film, cari di [DMM](../../dmm/torbox.md), pilih **Instant TB** pada rilis yang sudah ter-cache, lalu pastikan film itu muncul di TorBox. Setelah itu, jalankan **Sync TorBox library** di Jellyfin atau tunggu sinkronisasi berikutnya. Jika Anda memakai folder yang di-mount, zurg dapat memberi tahu Jellyfin ketika folder tersebut berubah.

## Bisakah saya memakai TorBox di Fire TV Stick tanpa unduhan lokal? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Untuk keluarga yang memakai aplikasi Jellyfin di Fire TV Stick, biarkan server tetap berjalan di komputer atau NAS Anda. Misalnya, jika Anda menjalankan Jellyfin 12 di Docker pada ZimaOS, pasang TB zurg di dalam Jellyfin. Atur **Server URL** ke alamat yang digunakan TV untuk mengakses Jellyfin. TV hanya perlu aplikasi Jellyfin.

Film lengkapnya tetap berada di TorBox. Plugin mengirim video melalui server Anda ke TV, jadi server harus tetap menyala. Sisakan ruang disk untuk database Jellyfin, artwork, cache, dan file transcoding sementara jika ada.

Coba satu film dengan audio dan subtitle yang biasa Anda pakai. Selama film diputar, lihat [mode pemutaran di dashboard Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** berarti Jellyfin bisa mengirim file itu tanpa diubah. Jika file ditranscode, coba adegan yang sama tanpa subtitle. Stick yang lebih lama mungkin memerlukan [format video, audio, atau subtitle](https://jellyfin.org/docs/general/clients/codec-support/) yang berbeda. Release yang sudah ter-cache saja tidak menjamin pemutaran 4K HDR.

## Cara 1: folder zurg {#way-1-zurgs-folder}

### Yang kamu butuhkan {#what-you-need}

- **Menjadi sponsor.** Jadilah sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/). Ini memberi akun GitHub Anda akses ke nightly zurg.
- **Paket TorBox berbayar** dan API key-nya dari [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin di mesin yang sama dengan zurg**, karena Jellyfin membaca file dari folder zurg.

### 1. Pasang zurg {#1-install-zurg}

Setiap halaman setup dimulai dengan installer satu baris. Saat muncul pertanyaan `Choose one or more providers in priority order:`, ketik `2` untuk TorBox lalu tempel API key kamu.

| Komputer kamu | Install dengan | Library kamu muncul di |
|---|---|---|
| Linux | [zurg di Linux](../setup/linux.md) | `/mnt/zurg/movies` dan `/mnt/zurg/shows` |
| Windows | [zurg di Windows](../setup/windows.md) | `Z:\movies` dan `Z:\shows` |
| Mac | [zurg di macOS](../setup/macos.md) | `/Volumes/Zurg/movies` dan `/Volumes/Zurg/shows` |
| Linux dengan Docker | [zurg di Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` dan `/zurg_mnt/zurg/shows` |

Buka `http://localhost:9999/ready` di browser. Halaman itu akan menampilkan `ready` begitu zurg sudah membaca library TorBox kamu. Setelah itu, folder-foldernya akan terisi.

### 2. Tambahkan folder di Jellyfin {#2-add-the-folders-in-jellyfin}

Di Jellyfin, buka **Dashboard**, lalu **Libraries**, dan tekan **Add Media Library**:

1. Atur **Content type** ke **Movies**.
2. Di samping **Folders**, tekan **+** dan pilih folder `movies` dari zurg pada tabel di atas.
3. Tekan **OK**.

Lakukan hal yang sama dengan **Shows** dan folder `shows`. Jellyfin akan memindai keduanya dan mengisi poster serta judulnya.

### Path mana yang harus digunakan Jellyfin di Docker? {#which-path-should-jellyfin-use-in-docker}

Di Linux dengan kedua layanan berjalan di Docker, [pengaturan Docker zurg](../setup/docker.md) di-mount ke `/zurg_mnt/zurg`. Tambahkan **induk** (parent) ke volume Compose yang sudah ada di Jellyfin agar mount tersebut muncul di dalam container.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Dengan layanan Compose bernama `jellyfin`, periksa apa yang dilihat Jellyfin setelah perubahan diterapkan.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Gunakan dua path yang sama ini untuk pustaka. Jika host melihat file tetapi container tidak, periksa [mount propagation](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) dari induk sebelum memindai ulang. Container zurg membagikan mount melalui `rshared`, dan Jellyfin menerimanya melalui `rslave`. Jika Anda memasang zurg langsung di host, gunakan path host yang sesuai dari tabel sebagai gantinya.

### 3. Biarkan zurg memberi tahu Jellyfin tentang konten baru {#3-let-zurg-tell-jellyfin-about-new-things}

1. Buka dashboard zurg di `http://localhost:9999/config/`. Di sebelah **Jellyfin**, tekan **Connect to Jellyfin**.
2. Ketik alamat Jellyfin, misalnya `http://192.168.1.10:8096`, lalu tekan **Check Server**. zurg menampilkan nama server Anda dan `QuickConnect is enabled`.
3. Tekan **Start QuickConnect**. zurg menampilkan kode enam digit.
4. Di Jellyfin, tekan foto profil Anda di pojok kanan atas, lalu **Quick Connect**. Ketik kodenya dan tekan **Authorize**. Jellyfin menampilkan `You have successfully authenticated your device!`
5. Kembali ke zurg, baris **Jellyfin** sekarang bertuliskan **Connected**.

Sejak itu zurg meminta Jellyfin memindai setiap folder yang berubah. Film yang Anda tambahkan ke TorBox, dari [DMM](../../dmm/torbox.md) atau dari mana pun, akan muncul di Jellyfin satu atau dua menit kemudian.

## Cara 2: plugin TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Tonton di YouTube dalam [bahasa Inggris](https://youtu.be/TUP29DolBig) atau [bahasa Portugis Brasil](https://youtu.be/Xzyi15sDje4).

### Yang kamu butuhkan {#what-you-need-1}

- **Status sponsor** dan API key DMM Anda. Jadilah sponsor di [gatekeeper](https://gatekeeper.debridmediamanager.com/), lalu tempelkan key-nya di **Settings** DMM.
- **Paket TorBox berbayar** dan API key-nya dari [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Tambahkan repositori plugin DMM {#1-add-dmms-plugin-repository}

1. Buka [halaman Jellyfin](https://debridmediamanager.com/jellyfin) di DMM dan salin **Repository URL**. URL ini berisi API key DMM kamu.
2. Di Jellyfin, buka **Dashboard**, lalu **Plugins**, dan tekan **Manage Repositories**.
3. Tekan **New Repository**. Beri nama `zurg for Jellyfin`, tempel URL-nya, lalu simpan.

### 2. Instal TB zurg {#2-install-tb-zurg}

Di halaman **Plugins**, tekan **Available**, buka **TB zurg**, lalu pasang. Mulai ulang Jellyfin.

### 3. Hubungkan ke TorBox {#3-connect-it-to-torbox}

1. Di halaman **Plugins**, buka **TB zurg**.
2. Tempel kunci TorBox Anda ke **API key**.
3. Atur **Server URL** ke alamat yang bisa dijangkau aplikasi Anda untuk Jellyfin, misalnya `http://192.168.1.10:8096`. Jangan pakai `localhost`: setiap item mengarah ke sana, jadi TV dan ponsel Anda juga harus bisa menjangkaunya.
4. Tekan **Save**.

### 4. Jalankan sinkronisasi pertama {#4-run-the-first-sync}

Buka **Dashboard**, lalu **Scheduled Tasks**, dan jalankan **Sync TorBox library**. Tugas ini membuat pustaka **TorBox Movies** dan **TorBox Shows**, lalu mengisinya. Pustaka berisi sekitar 550 torrent selesai dalam waktu kurang dari dua menit. Setelah itu, sinkronisasi berjalan sendiri setiap enam jam.

Plugin ini mengalirkan setiap file lewat server Jellyfin Anda, karena tautan unduhan TorBox memuat API key Anda. Key Anda tidak pernah sampai ke pemutar.

## Ketika ada yang salah {#when-something-is-wrong}

| Yang Anda lihat | Yang harus dilakukan |
|---|---|
| Log zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` dan `Account torbox refused zurg (the account's plan does not include API access)` | Kunci itu ada di paket gratis TorBox, atau paket berbayar Anda sudah habis masa berlakunya. Perpanjang di TorBox. zurg akan mencoba lagi dengan sendirinya. |
| Pustaka Jellyfin kosong | zurg masih membaca pustaka TorBox Anda. Tunggu sampai `http://localhost:9999/ready` menampilkan `ready`, lalu tekan **Scan All Libraries** di **Dashboard**, **Libraries**. |
| Log zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin melihat folder zurg di path yang berbeda dari yang dilihat zurg. Ini terjadi jika Jellyfin berjalan di Docker. Berikan folder tersebut ke container Jellyfin pada path yang sama, seperti di langkah 2. |
| Log zurg: `Jellyfin server is busy` | Jellyfin sedang memindai. Tidak perlu melakukan apa-apa. zurg akan mencoba lagi setelah pemindaian selesai. |
| Jellyfin menampilkan `Unknown Quick Connect code` | Kodenya salah ketik atau sudah kedaluwarsa. Tekan **Start QuickConnect** di zurg lagi dan gunakan kode yang baru. |
| Unduhan TorBox yang baru tidak muncul di **TorBox Movies** | Plugin melakukan sinkronisasi setiap enam jam. Jalankan **Sync TorBox library** di **Scheduled Tasks** untuk sinkronisasi sekarang. |

### Mengapa saya melihat 429 saat pemindaian Jellyfin? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Periksa host yang mengembalikan error. Permintaan API TorBox, stream file, dan permintaan ke server Anda sendiri bisa gagal di titik yang berbeda. Jangan sertakan API key atau link download lengkap di postingan support.

Untuk rate limit TorBox, tunggu sampai interval retry berlalu. Klien lain yang memakai API key yang sama ikut berbagi kuota. Mengulang scan penuh selama limit masih aktif hanya menambah permintaan. Lihat [Batas TorBox](../providers/torbox-limits.md) dan [pengaturan scan Jellyfin](jellyfin.md). Ekstraksi chapter dan gambar trickplay bisa membaca video meskipun tidak ada yang sedang menontonnya.

Apakah TorBox sendiri sedang down? Cek [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Masih bermasalah? Tanyakan di forum **zurg-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah TorBox ada di zurg gratis? {#is-torbox-in-the-free-zurg}

Tidak. zurg publik gratis hanya mendukung Real-Debrid. TorBox ada di build nightly untuk sponsor, begitu juga plugin zurg TB. [Yang didapat dari sponsor](../../guides/sponsorship.md) mencantumkan sisanya.

### Paket TorBox apa yang saya butuhkan? {#which-torbox-plan-do-i-need}

Paket berbayar apa pun. zurg dan plugin hanya membaca pustaka Anda, jadi jumlah unduhan sekaligus yang diizinkan paket tidak membatasi keduanya. [TorBox dengan zurg](../providers/torbox.md) berisi rinciannya.

### Apakah ada yang diunduh ke disk saya? {#does-anything-download-to-my-disk}

Kedua pengaturan ini tidak membutuhkan salinan lengkap setiap film di perangkat lokal. Jellyfin tetap memakai ruang untuk metadata dan dapat menulis file sementara saat pemutaran.

### Bisakah saya memakai TorBox dan Real-Debrid bersamaan? {#can-i-use-torbox-and-real-debrid-together}

Ya. zurg memasukkan semua akun ke folder `movies` dan `shows` yang sama. Dengan plugin, pasang satu untuk setiap layanan. **RD zurg** adalah yang untuk Real-Debrid.

### Bagaimana dengan Plex? {#what-about-plex}

Folder zurg yang sama juga berfungsi di Plex Media Server: lihat [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md), dan ketik `2` untuk TorBox di installer. Tanpa server Plex, rex menampilkan pustaka di semua aplikasi Plex: lihat [Tonton perpustakaan debrid Anda di Plex di TV Anda](../../rex/debrid-plex-tv.md).
