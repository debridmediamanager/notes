# Apa cara terbaik menggunakan TorBox dengan Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Gunakan **zurg**. Alat ini menampilkan perpustakaan TorBox Anda sebagai folder dengan `movies` dan `shows` di dalamnya. Tambahkan kedua folder itu ke Jellyfin sebagai pustaka. Semua yang ada di akun TorBox Anda kemudian bisa diputar di setiap aplikasi Jellyfin. Konten langsung di-stream dari TorBox saat Anda menekan putar, dan tidak ada yang diunduh dulu. zurg juga memberi tahu Jellyfin ketika ada yang baru masuk, jadi Anda tidak perlu memindai secara manual.

Hanya memakai Jellyfin? Plugin **TB zurg** memasukkan perpustakaan TorBox Anda langsung ke Jellyfin, tanpa folder dan tanpa zurg yang berjalan di sampingnya.

Keduanya datang dengan [sponsor DMM](../../guides/sponsorship.md). TorBox ada di build nightly zurg dan tidak ada di build publik gratis. Plugin dipasang dari DMM. Keduanya memerlukan paket TorBox berbayar karena paket gratis TorBox tidak memiliki akses API.

**Mencari judul yang belum Anda tambahkan?** Plugin menampilkan perpustakaan TorBox Anda. Untuk menemukan rilis baru, cari di [DMM](../../dmm/torbox.md), pilih **Instant TB** pada rilis yang sudah ter-cache, dan pastikan rilis itu muncul di TorBox. Lalu jalankan **Sync TorBox library** di Jellyfin atau tunggu sinkronisasi berikutnya. Dengan folder yang di-mount, zurg dapat memberi tahu Jellyfin ketika folder itu berubah.

| | Folder zurg | Plugin TB zurg |
|---|---|---|
| Yang berjalan | zurg di samping Jellyfin | Hanya Jellyfin |
| Aplikasi lain dapat membaca perpustakaan (Plex, Infuse, Sonarr dan Radarr) | Ya | Tidak |
| Unduhan TorBox baru sampai ke Jellyfin | zurg langsung memberi tahu Jellyfin | Pada sinkronisasi berikutnya, setiap enam jam |
| Membutuhkan | Jellyfin di mesin yang sama dengan zurg | Jellyfin 12 |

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
2. Di sebelah **Folders**, tekan **+** dan pilih folder `movies` milik zurg dari tabel di atas.
3. Tekan **OK**.

Lakukan hal yang sama dengan **Shows** dan folder `shows`. Jellyfin akan memindai keduanya dan mengisi poster serta judulnya.

**Jellyfin di Docker?** Berikan container-nya folder zurg di path yang sama dengan yang dipakai zurg, dengan `rslave`. Misalnya `/mnt/zurg:/mnt/zurg:ro,rslave`. Dengan begitu, zurg bisa menemukan library Jellyfin yang cocok saat ia meminta pemindaian.

### 3. Biarkan zurg memberi tahu Jellyfin tentang konten baru {#3-let-zurg-tell-jellyfin-about-new-things}

1. Buka dashboard zurg di `http://localhost:9999/config/`. Di sebelah **Jellyfin**, tekan **Connect to Jellyfin**.
2. Ketik alamat Jellyfin, misalnya `http://192.168.1.10:8096`, lalu tekan **Check Server**. zurg menampilkan nama server Anda dan `QuickConnect is enabled`.
3. Tekan **Start QuickConnect**. zurg menampilkan kode enam digit.
4. Di Jellyfin, tekan foto profil Anda di pojok kanan atas, lalu **Quick Connect**. Ketik kodenya dan tekan **Authorize**. Jellyfin menampilkan `You have successfully authenticated your device!`
5. Kembali ke zurg, baris **Jellyfin** sekarang bertuliskan **Connected**.

Sejak itu zurg meminta Jellyfin memindai setiap folder yang berubah. Film yang Anda tambahkan ke TorBox, dari [DMM](../../dmm/torbox.md) atau dari mana pun, akan muncul di Jellyfin satu atau dua menit kemudian.

## Cara 2: plugin TB zurg {#way-2-the-tb-zurg-plugin}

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
| Log zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` dan `Account torbox refused zurg (the account's plan does not include API access)` | Kunci itu ada di paket gratis TorBox, atau paket berbayar Anda sudah habis. Perpanjang di TorBox. zurg akan mencoba lagi dengan sendirinya. |
| Pustaka Jellyfin kosong | zurg masih membaca pustaka TorBox Anda. Tunggu sampai `http://localhost:9999/ready` menampilkan `ready`, lalu tekan **Scan All Libraries** di **Dashboard**, **Libraries**. |
| Log zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin melihat folder zurg di path yang berbeda dari yang dilihat zurg. Itu terjadi jika Jellyfin berjalan di Docker. Berikan folder itu ke container Jellyfin pada path yang sama, seperti di langkah 2. |
| Log zurg: `Jellyfin server is busy` | Jellyfin sedang melakukan pemindaian. Tidak ada yang perlu dilakukan. zurg akan mencoba lagi setelah selesai. |
| Jellyfin menampilkan `Unknown Quick Connect code` | Kode salah ketik atau sudah kedaluwarsa. Tekan **Start QuickConnect** di zurg lagi dan gunakan kode yang baru. |
| Unduhan TorBox yang baru tidak muncul di **TorBox Movies** | Plugin menyinkronkan setiap enam jam. Jalankan **Sync TorBox library** di **Scheduled Tasks** untuk menyinkronkan sekarang. |

Jika pemindaian bertepatan dengan `429`, periksa layanan mana yang mengembalikannya. Untuk TorBox, tinjau [batas penyedia](../providers/torbox-limits.md) dan [pengaturan pemindaian latar belakang Jellyfin](jellyfin.md) sebelum memulai pemindaian lain.

Apakah TorBox sendiri sedang down? Cek [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me) Masih bermasalah? Tanyakan di forum **zurg-support** di [Discord](https://discord.com/invite/7u4YjMThXP). [Mendapatkan bantuan](../../guides/remote-help.md) menjelaskan apa saja yang perlu disertakan.

## Pertanyaan {#questions}

### Apakah TorBox ada di zurg gratis? {#is-torbox-in-the-free-zurg}

Tidak. zurg publik gratis hanya mendukung Real-Debrid. TorBox ada di build nightly untuk sponsor, begitu juga plugin zurg TB. [Yang didapat dari sponsor](../../guides/sponsorship.md) mencantumkan sisanya.

### Paket TorBox apa yang saya butuhkan? {#which-torbox-plan-do-i-need}

Paket berbayar apa pun. zurg dan plugin hanya membaca pustaka Anda, jadi jumlah unduhan sekaligus yang diizinkan paket tidak membatasi keduanya. [TorBox dengan zurg](../providers/torbox.md) berisi rinciannya.

### Apakah ada yang diunduh ke disk saya? {#does-anything-download-to-my-disk}

Tidak. Jellyfin membaca setiap file dari TorBox melalui zurg atau plugin saat file itu diputar.

### Bisakah saya memakai TorBox dan Real-Debrid bersamaan? {#can-i-use-torbox-and-real-debrid-together}

Ya. zurg memasukkan semua akun ke folder `movies` dan `shows` yang sama. Dengan plugin, pasang satu untuk setiap layanan. **RD zurg** adalah yang untuk Real-Debrid.

### Bagaimana dengan Plex? {#what-about-plex}

Folder zurg yang sama juga berfungsi di Plex Media Server: lihat [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md), dan ketik `2` untuk TorBox di installer. Tanpa server Plex, rex menampilkan pustaka di semua aplikasi Plex: lihat [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md).
