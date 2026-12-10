# Jellyfin 与 Emby 扫描报告 {#jellyfin-and-emby-scan-report}

当提供方流量在无人观看时升高,请检查哪些媒体库会生成缩略图或检测片头。报告会列出每个媒体库的路径和设置,然后是服务器范围的任务计划。它发起两个只读的 API 请求。

保存[扫描报告脚本](../../assets/tools/library-scan-report.py)。在安装了 Python 3.7 或更高版本的电脑上运行它,并在提示时输入媒体服务器的 API 密钥。本例连接的是同一台机器上的服务器。

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

如果你的服务器端口或基础路径不同,请使用其自己的设置。对于远程服务器,请使用其 HTTPS 地址。在 Windows 上如果使用 Python 启动器,请用 `py -3` 代替 `python3`。

1. 找到路径位于 zurg 挂载点上的媒体库。`Trickplay images`、`Chapter images / preview thumbnails` 和 `Intro marker detection` 可以在后台读取视频。标有 `during scans` 的设置决定对应的已启用功能何时运行。如果某一行缺失,说明服务器没有为该媒体库报告该开关。
2. 在 `Server-wide tasks` 中检查对应的图片、片头或媒体片段任务。报告列出了服务器返回的每一个任务,包括插件任务。每日和每周的时间使用服务器时钟。它是否会处理你的文件,取决于媒体库设置和已安装的提供程序。标有 `no automatic triggers` 的任务仍然可以手动运行。
3. 在服务器仪表板中,关闭你不使用的媒体库功能,或将其计划任务移到空闲时段。再次运行报告以确认更改。有关 zurg 挂载点的控制选项,请参阅 [Jellyfin 扫描设置](jellyfin.md#scan-settings-for-a-zurg-mount)。

已在 Jellyfin 12.0.0 和 Emby 4.10.0.40 上测试。
