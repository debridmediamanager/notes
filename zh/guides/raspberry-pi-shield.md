# 使用 Raspberry Pi 和 NVIDIA Shield 配合 Real-Debrid {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

如果你的 **Pi 已经运行 Plex Media Server**，就在这台 Pi 上运行 zurg。Plex 会扫描它挂载的文件夹，Shield 运行 Plex 播放器。观看时请保持 Pi 处于开机运行状态。

如果 **Shield 运行的是 Plex Media Server**，请先停一下。你 Pi 上的 `/mnt/zurg/movies` 这类路径属于 Pi，不会自动出现在 Shield 的文件夹选择器里。[Plex 的 Shield 指南](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/)介绍了服务器角色的设置。下面的步骤以 Pi 作为主机、Shield 作为播放器来讲解。

## 输入 token 之前先检查 Pi {#check-the-pi-before-entering-a-token}

在一台运行[64 位 Raspberry Pi OS](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/)的机器上，请使用一个全新的目录。以下命令假设你已经安装了 `curl` 和 `unzip`。先检查一下系统。

```bash
uname -m
getconf LONG_BIT
```

如果你看到 `aarch64` 和 `64`，就可以继续下载。32 位系统需要另一个版本。[所有公开版本](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

这个确切压缩包的 SHA-256 是 `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`。如果不一致，就停下来。

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

版本应该是 `v1.0.2`。首次启动时，zurg 会创建 `config.yml`，下载 rclone，然后停在 `Update ./config.yml with your Real-Debrid token, then rerun zurg.` 这里。这是一个设置提示。

## 完成服务器设置 {#finish-the-server-setup}

1. 打开 [把 Real-Debrid 挂载为驱动器](../zurg/guides/mount-real-debrid.md),选择 Linux。完成 FUSE 的第 1 步。你已经有 ARM64 版本,所以跳过第 2 步的下载,从第 3 步继续。把你的 Real-Debrid token 保存在树莓派上。
2. 在添加库之前,先确认运行 Plex 的用户可以打开 `/mnt/zurg/movies` 下的电影。如果文件夹是空的,先检查挂载。
3. [把电影和剧集文件夹添加到 Plex](real-debrid-plex.md#3-add-the-folders-in-plex)。在 Shield 上,在 Plex 播放器中选择该服务器。用你平时的音轨和字幕试播一部电影。

**测试覆盖范围,2026 年 12 月 12 日。** 我们验证了发布包的校验和,并在 Linux ARM 模拟环境中运行了 ARM64 二进制文件,直到首次启动。它写入了示例配置,并下载了一个 ARM64 版本的 rclone 二进制文件。Plex 文件夹测试在另一台 Linux 机器上完成。我们没有测试实体树莓派、Shield 或 4K 播放。本次检查涵盖从安装到 token 提示为止的步骤。
