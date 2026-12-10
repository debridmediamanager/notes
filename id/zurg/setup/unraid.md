# Pasang Real-Debrid di Unraid {#mount-real-debrid-on-unraid}

Template zurg menjalankan build Real-Debrid publik. Template ini menyajikan library Anda lewat WebDAV. Mount rclone di host memberi Plex atau Jellyfin sebuah folder yang bisa mereka pindai. Anda perlu mengaktifkan Docker, menginstal rclone di host Unraid, dan memiliki [token API Real-Debrid](https://real-debrid.com/apitoken) Anda.

Jika terminal host tidak bisa menjalankan `rclone version`, instal [plugin Rclone oleh Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) dari tab **Apps**.

## Pasang template-nya {#install-the-template}

Untuk instalasi baru, buka terminal Unraid dan simpan template di perangkat boot. Pemeriksaan file akan mempertahankan pengaturan dari instalasi sebelumnya.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Buka **Docker → Add Container → Select a template**. Di bagian **User templates**, pilih **zurg**. Masukkan token di **Real-Debrid API Token**, biarkan **Appdata** di penyimpanan persisten, lalu klik **Apply**. Perintah-perintah ini memakai pengaturan WebDAV default dari template, yang memungkinkan akses tanpa username atau password. Port host default adalah 9999. Biarkan tetap di LAN tepercaya Anda. Jika Anda memilih port lain, gunakan port itu di perintah-perintah di bawah.

Dari terminal Unraid, periksa bahwa zurg bisa menyajikan file sebelum melakukan mount apa pun.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Pasang di host {#mount-on-the-host}

Jalankan perintah berikut sebagai root di terminal Unraid. Titik mount harus kosong. Flag `--allow-other` dari FUSE memungkinkan user container media membaca mount. Root bisa langsung memakai flag itu. Layanan rclone non-root butuh kepemilikan titik mount dan baris `user_allow_other` di `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

Daftar pertama seharusnya menampilkan character device (diawali huruf `c`). Jika perintah terakhir menampilkan **private**, jadikan hanya induk khusus itu sebagai mount shared sebelum menambahkan path ke container media.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Mulai mount read-only. Dengan VFS file cache dimatikan, rclone men-stream media tanpa menyimpan salinan di pool kamu.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Setelah `cat /mnt/addons/zurg-media/zurg/version.txt` menampilkan teks yang sama dengan hasil cek HTTP, mount sudah bisa membaca zurg. Sebelum menambahkan media library, tampilkan isi `/mnt/addons/zurg-media/zurg/__all__` dan tunggu rilis yang kamu tahu ada di akun kamu. File version bisa muncul saat zurg masih memuat judul. Saat reboot, start array dan zurg lebih dulu. Ulangi langkah di host dan cek file yang di-mount sebelum menjalankan container media. Matikan autostart untuk container media jika kamu mount secara manual. Jika container sudah berjalan sebelum induk dijadikan shared, hentikan lalu jalankan ulang setelah file terverifikasi.

## Berikan folder ke Plex atau Jellyfin {#give-plex-or-jellyfin-the-folder}

Ubah container **media server** di tab Docker. Tambahkan **Path** dengan host path `/mnt/addons/zurg-media`, container path `/media/zurg-library`, dan access mode **Read Only - Slave**. Terapkan perubahan. Dengan mengikat folder induk, container bisa melihat mount rclone yang muncul kembali setelah container dimulai.

Di Plex atau Jellyfin, pilih `/media/zurg-library/zurg/movies` untuk film dan `/media/zurg-library/zurg/shows` untuk serial TV. Untuk memverifikasi pemetaan dari dalam container, ganti `plex` dengan nama Docker-nya.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Atur ukuran cache pada pool kecil {#size-the-cache-on-a-small-pool}

Biarkan `--vfs-cache-mode off` jika streaming dan seeking sudah berjalan lancar untuk klien Anda. Jika Anda membutuhkan read cache berbasis disk, hentikan pemutaran, lepas mount dengan `umount /mnt/addons/zurg-media/zurg`, lalu ulangi perintah mount dengan opsi berikut sebagai pengganti `--vfs-cache-mode off`:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Gunakan nama pool Anda yang sebenarnya sebagai pengganti `cache`. Pilih anggaran yang menyisakan ruang untuk appdata dan stream yang sedang aktif. Contoh 2 GiB adalah target pembersihan. File yang sedang terbuka dapat membuat cache melebihi ukuran itu sampai pemutaran berakhir. [rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
