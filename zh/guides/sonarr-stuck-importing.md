# Sonarr 显示 Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

打开 **Activity** → **Queue**,将鼠标悬停在黄色的下载图标上,阅读标题下方的消息。在我们的测试中,进度条已经满了,但 Sonarr 无法打开下载客户端报告的目录。更换索引器并不会改变这个路径。

![Sonarr 队列中进度条已满,并警告所报告的目录中没有符合条件的文件](../assets/prowlarr/warning.webp)

## 1. 找到 Sonarr 看到的路径 {#1-find-the-path-that-sonarr-sees}

我们看到了 `No files found are eligible for import in /client/complete/…`。原因可能有好几种。在修改任何东西之前，先从 Sonarr 内部检查一下目录。

| 测试中的位置 | 路径 |
|---|---|
| 下载客户端报告的目录 | `/client/complete/` |
| Sonarr 容器内看到的相同文件 | `/downloads/` |
| Sonarr 内的最终媒体库 | `/tv/` |

对于 Docker，请使用你自己安装对应的容器名称和服务用户。我们使用的 LinuxServer 镜像以 `abc` 用户运行 Sonarr。这些命令只读取已挂载的目录。

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

也要检查发布目录里面的内容。该用户能打开视频文件，并能写入目标媒体库吗？如果两个输入路径里都没有这个文件，先检查卷挂载和下载客户端。路径映射只是转换路径名称，无法让缺失的文件凭空出现。

## 2. 修复一处不匹配 {#2-fix-one-mismatch}

当两个容器运行在同一台主机上时，优先让它们把同一个目录挂载到相同的路径。如果两个应用必须使用不同的路径，请打开 **Settings** → **Download Clients** → **Remote Path Mappings**，然后点击 **+**。

| 字段 | 我们的示例 | 你的值 |
|---|---|---|
| Host | `192.168.0.1` | 选择 Sonarr 中下载客户端所使用的主机。 |
| Remote Path | `/client/complete/` | 客户端为已完成文件报告的路径前缀。 |
| Local Path | `/downloads/` | Sonarr 中看到这些相同文件的路径前缀。 |

![Sonarr 中的路径映射，将下载客户端的前缀转换为容器的 downloads 目录](../assets/prowlarr/mapped.webp)

保存映射。保持下载任务在队列中，Sonarr 会重新检查客户端。本地路径是输入目录。如果把它指向最终的 `/tv/` 库，Sonarr 就会去错误的位置查找文件。

## 3. 检查改动了什么 {#3-check-what-changed}

- **警告仍然指向旧路径。** 对照客户端配置检查主机路径和远程路径前缀。再看看是否有第二个下载客户端在报告另一个路径。
- **警告现在显示 Sample。** Sonarr 找到了一个文件并将其拒绝。检查它的时长，并确认你拥有完整的剧集。我们那个 65 秒的测试片段，导致一个 50 分钟的剧集出现了这条警告。
- **队列清空了。** 在剧集库中找到该剧集，并确认文件可以正常播放。仅仅队列为空，并不能证明导入成功。

如果你使用 zurg，请在复制任何示例路径之前，先[检查 torrent 设置](../zurg/guides/sonarr-radarr-torrents.md)。下载路径要与你的媒体库根目录分开。

## 我们验证过的内容 {#what-we-verified}

2026年12月12日,我们在 Docker 中运行了 Sonarr 4.0.20.3014,并搭配一个模拟的 qBittorrent 客户端和生成的视频。我们复现了目录缺失的问题,捕获了警告,并应用了路径映射。Sonarr 将那个短片段识别为样本后,一个 50 分钟的测试视频被导入到了 Season 1。我们检查了媒体库条目,并将每个字节与输入文件进行了比对。对于第二个完整长度的剧集,我们再次复现了目录缺失的问题。只修改映射就清空了队列,并导入了一个字节完全相同的文件。整个过程没有涉及任何 提供商下载。
