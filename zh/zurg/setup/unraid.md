# 在 Unraid 上挂载 Real-Debrid {#mount-real-debrid-on-unraid}

zurg 模板运行的是公开的 Real-Debrid 版本。它通过 WebDAV 提供你的媒体库。主机上的 rclone 挂载会给 Plex 或 Jellyfin 提供一个可以扫描的文件夹。你需要启用 Docker,在 Unraid 主机上安装 rclone,还要有你的 [Real-Debrid API 令牌](https://real-debrid.com/apitoken)。

如果主机终端无法运行 `rclone version`,请从 **Apps** 标签页安装 [Waseh 开发的 Rclone 插件](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2)。

## 安装模板 {#install-the-template}

对于全新安装,请打开 Unraid 终端,并将模板保存到启动设备上。文件检查会保留之前安装的所有设置。

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

打开 **Docker → Add Container → Select a template**。在 **User templates** 下选择 **zurg**。在 **Real-Debrid API Token** 中输入令牌,将 **Appdata** 保持在持久化存储上,然后点击 **Apply**。这些命令使用模板的默认 WebDAV 设置,无需用户名或密码即可访问。默认主机端口为 9999。请将其保留在可信的局域网内。如果你选择了其他端口,请在下面的命令中使用该端口。

在挂载任何内容之前,请从 Unraid 终端检查 zurg 能否提供文件。

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## 在宿主机上挂载 {#mount-on-the-host}

以 root 身份在 Unraid 终端中运行以下命令。挂载点必须为空。FUSE 的 `--allow-other` 让媒体容器的用户可以读取挂载内容。root 可以直接使用该参数。非 root 的 rclone 服务则需要拥有挂载点的所有权，并在 `/etc/fuse.conf` 中添加 `user_allow_other` 一行。

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

第一次列出时，应显示字符设备（开头为 `c`）。如果最后一条命令显示 **private**，请只把专用的父目录设为共享挂载，然后再把该路径添加到媒体容器中。

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

启动只读挂载。关闭 VFS 文件缓存后，rclone 以流的方式提供媒体，不会在你的存储池上留下副本。

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

当 `cat /mnt/addons/zurg-media/zurg/version.txt` 显示的内容与 HTTP 检查的结果一致时，挂载就可以读取 zurg 了。在添加媒体库之前，先列出 `/mnt/addons/zurg-media/zurg/__all__`，并等待出现一个你知道你的账户中有的发布资源。版本文件可能在 zurg 仍在加载标题时就已出现。重启后，先启动阵列和 zurg。重复主机端的步骤，并在启动媒体容器之前检查挂载的文件。如果你手动挂载，请关闭媒体容器的自动启动。如果它是在你把父目录设为共享之前启动的，请在验证文件后停止并重新启动它。

## 把文件夹交给 Plex 或 Jellyfin {#give-plex-or-jellyfin-the-folder}

在 Docker 标签页中编辑 **media server** 容器。添加一个 **Path**,主机路径为 `/mnt/addons/zurg-media`,容器路径为 `/media/zurg-library`,访问模式选择 **Read Only - Slave**。应用修改。绑定父目录后,即使 rclone 挂载在容器启动后才恢复,容器也能看到它。

在 Plex 或 Jellyfin 中,电影选择 `/media/zurg-library/zurg/movies`,电视剧选择 `/media/zurg-library/zurg/shows`。要在容器内验证映射,请把 `plex` 替换成该容器的 Docker 名称。

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## 在小型存储池上设置缓存大小 {#size-the-cache-on-a-small-pool}

如果你的客户端串流和拖动进度条都正常，就保留 `--vfs-cache-mode off`。如果你需要基于磁盘的读取缓存，先停止播放，然后用 `umount /mnt/addons/zurg-media/zurg` 卸载，再把 `--vfs-cache-mode off` 替换为以下选项，重新执行挂载命令：

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

把 `cache` 换成你的存储池的实际名称。缓存预算要为 appdata 和正在进行的串流留出空间。2 GiB 的示例只是清理目标。在文件被打开期间，缓存可能会超过这个大小，直到播放结束为止。[rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
