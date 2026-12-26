# Stremio 插件 {#the-stremio-addon}

zurg 可以作为 Stremio 的插件来响应请求。Stremio 会按 IMDb ID 发起查询。zurg 会搜索你的 Newznab 索引器，并把所选版本的 NZB 拉取到 Usenet 后端。之后它会像处理其他 zurg 版本一样进行播放和修复。
通过这种方式播放的所有内容也会进入你的媒体库，并出现在 Plex 中。

## 配置 {#configuration}

需要为插件配置一个 NZB 账户，即 `nzb` 或 [`torbox_nzb`](../providers/torbox-nzb.md)，由它负责提供文件数据；另外还需要至少一个索引器。使用 `torbox_nzb` 时，如果 TorBox 已经缓存了某个版本，并且没有其他 NZB 投递在等待，它会在插件的等待时间内开始播放；未缓存的版本必须先在 TorBox 上下载完成，这通常比播放器的等待时间还长。

```yaml
stremio:
  enabled: true
  # token: ""            # generated and kept in data/stremio-token when empty
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_KEY
    - name: second-indexer
      url: https://second-indexer.example
      api_key: YOUR_KEY
      api_path: /api/v1/api   # for an indexer that 404s the default /api
```

以上所有设置都在配置页面的 **Stremio Addon** 下：开关、索引器列表和结果数量上限。插件地址也显示在那里，旁边有复制按钮，它根据你打开控制面板时所用的地址生成。请使用这个地址，详见[在其他设备上安装](#installing-it-on-another-device)。

配置页面的 **Stremio Addon** 卡片会显示插件地址。令牌不会被记录到日志中。如果 `stremio.token` 为空，zurg 会生成一个令牌并保存到 `data/stremio-token`：

```
<zurg>/stremio/<token>/manifest.json
```

把地址粘贴到 Stremio 中（在 Addons 里，搜索框可以直接输入地址）。路径中的令牌就是全部的授权凭证，Stremio 客户端本身不发送任何认证信息，所以这些路由和 SABnzbd 端点一样位于基础认证之外。请像保管密码一样保管这个地址：它生成的播放链接中包含你的索引器 API 密钥，任何拿到地址的人都可以消耗你的索引器抓取额度和新闻服务器连接。

## 在其他设备上安装 {#installing-it-on-another-device}

Stremio 只接受在运行 Stremio 本身的那台电脑上使用明文 `http` 的插件地址。也就是 zurg 所在机器上的 `http://127.0.0.1` 或 `http://localhost`。其他情况都需要 `https`。电视、手机或另一台电脑即使能正常访问 zurg，只要使用 `http://` 地址，就会显示 **failed to load manifest**。局域网地址和 Tailscale 地址也一样。只要你是通过这类地址的明文 `http` 打开配置页面，页面就会在插件地址旁边提示这一点。

zurg 自己不提供 `https`。你需要在它前面放一个能提供 `https` 的东西。然后在 `https` 地址上打开配置页面，从那里复制插件地址。zurg 会根据每个请求进来时使用的地址来生成插件地址和所有播放链接。这里没有公开 URL 设置，`base_url` 在这里也不会用到。同一个 zurg 可以同时服务局域网内的播放器和外部的播放器。

前面的那个东西必须告诉 zurg 两件事。主机名来自 `Host` 请求头或 `X-Forwarded-Host`。协议来自 `X-Forwarded-Proto: https`。如果没有这个请求头，插件仍能加载，但播放链接会变成 `http://`，播放会失败。下面每个选项都会同时发送这两个请求头。

Stremio 用到两个路径。`/stremio/` 是插件。`/strm/e/` 是你按下播放后，把播放器带到视频的路径。由于 Stremio 无法发送密码，这两个路径都不需要 zurg 的密码也能访问。保护它们的是插件地址里的 token。当 zurg 对外网开放时，只发布这两个路径。其他内容，比如你的控制面板和媒体库，都不要公开。

### Tailscale Serve

如果每台运行 Stremio 的设备都能运行 Tailscale，这是最简单的方法。zurg 不会暴露在互联网上。

1. 在 Tailscale 管理控制台中打开 MagicDNS 和 HTTPS certificates。
2. 在 zurg 所在的机器上运行这条命令。如果 zurg 不在 9999 端口，请换成你自己的端口。

   ```bash
   tailscale serve --bg 9999
   ```

   在 Windows 上，在 PowerShell 中运行同样的命令。如果提示 access denied，就改用以管理员身份打开的 PowerShell。在 Linux 上，除非你已经把自己设为 Tailscale 的 operator（`sudo tailscale set --operator=$USER`），否则要在前面加上 `sudo`。在 macOS 上，如果找不到 `tailscale`，可以使用 Tailscale 应用自带的版本：`/Applications/Tailscale.app/Contents/MacOS/Tailscale`。

3. 打开 `https://<machine>.<tailnet>.ts.net/config/`，从 **Stremio Addon** 卡片中复制插件地址。

Tailscale 会获取证书，并同时发送两个标头。运行 `tailscale serve reset` 可以再次关闭它。

无法运行 Tailscale 的设备可以改用 Tailscale Funnel。它会把同一个地址发布到互联网上。只发布 Stremio 需要的内容。

```bash
tailscale funnel --bg --set-path /stremio http://127.0.0.1:9999/stremio
tailscale funnel --bg --set-path /strm/e http://127.0.0.1:9999/strm/e
```

配置页面不在这个地址上。像平时一样打开页面，复制插件地址，然后把开头换成 `https://<machine>.<tailnet>.ts.net`。Tailscale 会限制 Funnel 的带宽，4K remux 可能会卡顿。

### 你自己的反向代理 {#your-own-reverse-proxy}

已经在运行带域名和证书的反向代理？把 zurg 加进去就行。
Caddy 会保留 `Host` 请求头，并自动发送 `X-Forwarded-Proto`。
这样只会公开两个 Stremio 路径，其他内容都不会公开。

```
zurg.example.com {
    handle /stremio/* {
        reverse_proxy 127.0.0.1:9999
    }
    handle /strm/e/* {
        reverse_proxy 127.0.0.1:9999
    }
    handle {
        respond 404
    }
}
```

除非你两个头都明确配置，否则 nginx 默认两个都不会发送。

```nginx
location ~ ^/(stremio|strm/e)/ {
    proxy_pass http://127.0.0.1:9999;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_buffering off;
}
```

把上面这段放进已经在 443 端口监听并配有证书的 `server` 块里。`proxy_buffering off` 能让视频流直接传输，而不是先经过 nginx 的缓冲区。

### Cloudflare Tunnel

具名隧道可以让 zurg 通过你在 Cloudflare 上的域名获得一个 `https` 地址，而且不需要开放端口。Cloudflare 会保留 `Host` 请求头，并自己发送 `X-Forwarded-Proto`。只在隧道的 `config.yml` 里为 Stremio 的路径配置路由。

```yaml
ingress:
  - hostname: zurg.example.com
    path: ^/(stremio|strm/e)/
    service: http://127.0.0.1:9999
  - service: http_status:404
```

先说两件事。Cloudflare 在请求超过 100 秒后会放弃。某个版本的第一次播放可能会超过这个时间。这时再按一次播放就能开始了。另外，Cloudflare 的条款允许它限制没有付费套餐、却通过其网络传输大量视频的账户。每次播放都会经过这条隧道。

## 播放时会发生什么 {#what-a-play-does}

选择一个流就是一次 grab（抓取）：zurg 从索引器下载 NZB，放进 `nzbs/`（使用与 SABnzbd 端点相同的命名规则，因此同一个版本抓取两次，或已被 *arr 抓取过，会被找到而不是重复添加），等待库列出它，然后把播放器重定向到已签名的 `/strm/e/` 端点。每个 `.strm` 文件都是通过这个端点播放的，支持范围读取、账户故障转移、RAR/7z 内部文件。

因此，一个版本的首次播放会比 debrid 流慢。需要获取并解析 NZB，还要读取压缩包内部，通常需要几秒；如果是混淆过的帖子，需要运行命名检测，可能要一两分钟。超过等待时间的播放会返回 503 并带 Retry-After，再次点击播放即可走快速路径。之后的每次播放都是即时的。

列出了但结果里没有任何可播放内容的版本，并不意味着这次点击就此结束。这类版本通常是已从缓存池中清除、所有文件都被新闻服务器检查标记为损坏的版本。播放 URL 带有生成它时的请求，因此 zurg 会重新对该标题的版本排序，依次尝试所选条目之后的各行，每一行都走同样的抓取并列出流程。第一个能播放的版本就是播放器被重定向到的目标。它会遍历整个结果，而不只是列表中显示的那些行：`max_results` 是用户想滚动浏览的数量，如果让它也限制恢复过程，那么显示在第十行的标题只能尝试九个，无论搜索实际找到了多少。选择之后的各行是有意为之的：它们分辨率相同且更小，或分辨率更低，绝不会是用户跳过的更大版本。备用版本如果仍在摄入中，同样返回 503，再次点击播放即可解决：被拒的版本会立即被拒绝，备用版本则走快速路径。只有最后一次拒绝会继续往下，503 永远不会。每次尝试都会消耗一次索引器抓取，并像其他抓取一样把版本留在库中，因此整个链条受限于 25 秒的预算和 6 次尝试的上限。之所以以预算为准，是因为各次尝试的代价并不相同：已从缓存池清除的版本会在不到一秒内被拒绝，而一个需要摄入并打开压缩包后才发现没有内容的版本，可能单独就占满大部分预算。当所有尝试过的行都被拒绝时，结果仍是原来的 404。每次回退都会以 info 级别记录日志，写明被拒的版本和接下来尝试的版本。

与另外三个基于 Usenet 的 Stremio 插件在 2026 年 9 月 7 日的对比测试：stremio-addon-findings-2026-09-07.md。简而言之，每分辨率上限解决了上一轮发现的问题，但覆盖率仍然减半，因为当桶里第一个可播放的条目是一个已从缓存池清除的版本时，只有五项的桶无路可走。上面的回退机制是那一轮的第一个修复；此后，桶已从五项扩大到十项。

## 搜索行为 {#search-behaviour}

- 电影搜索使用 `t=movie`，剧集搜索使用 `t=tvsearch` 并带上 `season`/`ep`，两者都按 `imdbid` 查询，并且写成纯数字——因为有些索引器对 `tt` 格式的请求返回零结果。
- 每个索引器会被要求返回 `search_limit` 个发布（默认 100）。下文中的所有上限都是在这批请求结果中做选择，因此它也是最终结果的天花板。
- 索引器并行搜索；某个索引器拒绝请求（触发突发限流、密钥失效等）只会损失它自己的结果，不会影响整个列表。每个索引器的拒绝情况都会记录日志。
- 结果按发布名称去重，先按分辨率排序（高分辨率优先），再按大小排序，并且**按分辨率分别**限制为 `max_results`（默认 10）个。之所以按分辨率计数，是因为排序会优先 2160p：热门影片在大小上限之内的 UHD 发布数量远超上限，如果在整个列表上统一计数，热门影片的结果就只剩 remux 版本，而搜索到的其他内容会被挤掉。
- 每个分辨率保留的不是最大的几个，而是按大小均匀分布的一组：从最大的发布到最小的发布之间均匀取点，且最大和最小的必定包含在内。如果只从顶部取，一个 5 个的 1080p 档位就会全是 19 到 30 GB 的 remux，而手机或笔记本可以直接播放的 4 GB 压制版恰恰会被这个上限删掉——2026 年 9 月 7 日的实测中，《肖申克的救赎》在 zurg 的 15 条结果里有 3 条不到 6 GB，而同一批索引器上这样的发布有 40 个。同一分辨率内的列表仍然按大小降序排列。索引器没有给出大小的发布在这个维度上没有位置，只会填补有大小的发布留下的空位。
- 每个流的描述会包含发布名称、大小、找到它的索引器，以及发布距今多久（如 `3d`、`126d`、`2y`），前提是索引器提供了发布时间。9 月 7 日的那轮测试中，播放失败最常见的原因是新闻服务器上的内容已过期，而发布时间是观众用来规避这个问题的唯一依据。
- 对于无法播放 remux 的播放器，大于 `max_size_gb` 的发布会在排序前被丢弃。默认不设上限：上面的均匀分布已经会把每个分辨率中最小的发布和 remux 并列列出。索引器未给出大小的发布会被保留。这个过滤在列表渲染时才应用，因此修改上限对已缓存的影片同样生效。
- 结果缓存在磁盘上（`data/stremio-cache/`，每部影片一个文件），重新打开同一部影片不会再次调用索引器——索引器通常有每日配额，而且有些索引器在连续快速请求约六次后就会拒绝服务。缓存的有效期取决于搜索到的结果数量，因为结果少说明上传仍在进行中，或者某个索引器当时宕机：1 条结果缓存 1 小时，2 条缓存 2 小时，最多缓存 4 小时；5 条或以上视为已稳定的结果，缓存时长为 `cache_hours`（默认 24，这是唯一可配置的档位）。空结果从不缓存。已缓存的流列表底部有一个 **refresh** 项，会说明该列表已缓存了多久；打开这个项（它在浏览器中打开，而不是播放器中）会清除该影片的缓存，再次打开影片时就会重新搜索。缓存在重启后依然保留，过期的条目会自动清理。
- 第 0 季（特别篇）会被拒绝搜索，而不是错误地搜索；按 ID 搜索的覆盖范围取决于索引器本身——仅能通过文本搜索找到的发布不会出现在结果中。
