# Indexer Torznab mana yang sebaiknya saya gunakan untuk Real-Debrid? {#which-torznab-indexer-should-i-use-for-real-debrid}

Untuk Sonarr atau Radarr, mulailah dengan **feed cached-only dari DMM** jika Anda hanya ingin rilis yang saat ini dicatat DMM sebagai tersedia di Real-Debrid. Untuk judul langka yang tidak menghasilkan apa-apa, periksa feed lengkap sebelum mengubah bagian lain pengaturan Anda. Kedua feed memerlukan [sponsorship](../guides/sponsorship.md).

| Tujuan Anda | URL yang digunakan | Konsekuensi |
|---|---|---|
| Menghindari menunggu torrent selesai | `https://debridmediamanager.com/api/torznab/rd/cached` | Hasilnya lebih sedikit. Catatan cache bisa sudah usang. |
| Melihat apa lagi yang tersedia | `https://debridmediamanager.com/api/torznab/rd` | Termasuk rilis yang belum di-cache. Pengambilan mungkin butuh waktu untuk selesai, atau gagal jika tidak ada yang menyebarkannya. |

DMM adalah indexer dalam kedua kasus. Tambahkan langsung [ke Sonarr atau Radarr](sonarr-radarr-indexer.md) atau [kelola dengan Prowlarr](prowlarr.md). Jika Anda sudah memakai Prowlarr, simpan satu salinan feed di sana supaya Anda bisa mengubahnya di satu tempat saja.

## Apa yang berubah saat Anda menambahkan /cached? {#what-changes-when-you-add-cached}

Untuk *Sintel*, halaman pertama dari feed Real-Debrid lengkap berisi 100 rilis. Lima di antaranya memiliki penanda cache DMM. Feed yang difilter mengembalikan lima. Untuk *Tears of Steel*, feed AllDebrid lengkap mengembalikan 69 rilis, dan feed yang difilter tidak mengembalikan apa pun. Dalam kedua kasus, indexer berfungsi dengan baik.

Setiap sel menampilkan **hasil yang hanya di-cache / hasil feed lengkap** pada halaman pertama. Kami melakukan kueri ke DMM pada 12 Desember 2026.

| Film | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Periksa hasil Anda sendiri {#check-your-own-results}

1. Pilih satu film. Gunakan satu penyedia untuk kedua pencarian dan pertahankan filter kategori dan kualitas tetap sama.
2. Jalankan pencarian interaktif hanya menggunakan feed cache. Catat jumlahnya dan periksa indexer mana yang menyediakan hasilnya.
3. Bandingkan dengan pencarian yang sama menggunakan feed lengkap. Jika Anda mengaktifkan pencarian otomatis, gunakan profil uji terpisah agar feed yang lebih luas tidak memicu grab yang tidak diinginkan.
4. Cari **100 seeders** pada hasil DMM. DMM menggunakan nilai ini sebagai penanda cache. Nilai ini tidak menghitung jumlah orang yang berbagi file. Indexer lain mungkin menggunakan kolom tersebut secara berbeda.

Hasil nol pada kedua feed memberi Anda informasi yang lebih sedikit. Periksa ID film, kategori, dan [indexer test](sonarr-radarr-indexer.md#when-something-is-wrong) sebelum menyimpulkan bahwa penyedia tidak memiliki apa pun.

## Cara kami menghitungnya {#how-we-counted}

Kami membuat 24 permintaan Torznab langsung. Kami memakai `t=movie`, batas halaman pertama 100, dan ID IMDb `1727587`, `1254207`, `2285752` dan `0807840`, sesuai urutan tabel. Untuk setiap film dan penyedia, kami menghitung item RSS pada feed penuh, lalu pada feed yang hanya berisi cache. Dari 12 pasangan, jumlah hasil yang difilter selalu sama dengan jumlah item yang ditandai 100 seeder pada halaman pertama feed penuh.

Ini adalah catatan DMM untuk empat film tersebut. Halaman berisi 100 hasil mungkin masih punya hasil lain di luar halaman itu. Kami tidak meminta file dari penyedia, tidak memverifikasi pemutaran, dan tidak mengukur seluruh katalog mereka. Sampelnya terlalu kecil untuk memberi peringkat pada langganan.
