---
label: Unraid
icon: server
order: 82
description: Install the public zurg container on Unraid and give Plex or Jellyfin a read-only mount of your Real-Debrid library.
---

# Mount Real-Debrid on Unraid

The zurg template runs the public Real-Debrid build. It serves your library over WebDAV. A host rclone mount gives Plex or Jellyfin a folder it can scan. You need Docker enabled, rclone installed on the Unraid host, and your [Real-Debrid API token](https://real-debrid.com/apitoken).

If the host terminal cannot run `rclone version`, install the [Rclone plugin by Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) from the **Apps** tab.

## Install the template

For a fresh install, open the Unraid terminal and save the template on the boot device. The file check preserves any settings from a previous installation.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Open **Docker → Add Container → Select a template**. Under **User templates**, choose **zurg**. Enter the token in **Real-Debrid API Token**, keep **Appdata** on persistent storage, then click **Apply**. These commands use the template’s default WebDAV settings, which allow access without a username or password. The default host port is 9999. Keep it on your trusted LAN. If you choose a different port, use it in the commands below.

From the Unraid terminal, check that zurg can serve a file before mounting anything.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Mount on the host

Run the following as root in the Unraid terminal. The mount point must be empty. FUSE's `--allow-other` lets the media container's user read the mount. Root can use that flag directly. A non-root rclone service needs ownership of the mount point and a `user_allow_other` line in `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

The first listing should show a character device (a leading `c`). If the last command shows **private**, make just the dedicated parent a shared mount before adding the path to the media container.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Start the read-only mount. With the VFS file cache off, rclone streams media without putting a copy on your pool.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Once `cat /mnt/addons/zurg-media/zurg/version.txt` shows the same text as the HTTP check, the mount can read zurg. Before adding a media library, list `/mnt/addons/zurg-media/zurg/__all__` and wait for a release you know your account holds. The version file can appear while zurg is still loading titles. On reboot, start the array and zurg first. Repeat the host steps and check the mounted file before starting the media container. Turn off autostart for the media container if you mount manually. If it started before you made the parent shared, stop it and start it again after verifying the file.

## Give Plex or Jellyfin the folder

Edit the **media server** container on the Docker tab. Add a **Path** with host path `/mnt/addons/zurg-media`, container path `/media/zurg-library`, and access mode **Read Only - Slave**. Apply the edit. Binding the parent lets the container see an rclone mount that comes back after the container starts.

In Plex or Jellyfin, choose `/media/zurg-library/zurg/movies` for films and `/media/zurg-library/zurg/shows` for TV. To verify the mapping from inside the container, replace `plex` with its Docker name.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Size the cache on a small pool

Keep `--vfs-cache-mode off` if streaming and seeking work for your clients. If you need a disk-backed read cache, stop playback, unmount with `umount /mnt/addons/zurg-media/zurg`, then repeat the mount command with the following options in place of `--vfs-cache-mode off`:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Use the actual name of your pool in place of `cache`. Choose a budget that leaves room for appdata and active streams. The 2 GiB example is a cleanup target. Open files can take the cache above that size until playback ends. [rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
