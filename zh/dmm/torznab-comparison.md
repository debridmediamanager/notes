# 我该为 Real-Debrid 使用哪个 Torznab 索引器? {#which-torznab-indexer-should-i-use-for-real-debrid}

对于 Sonarr 或 Radarr，如果你只想要 DMM 当前记录为 Real-Debrid 上可用的资源，就先用 **DMM 的仅缓存订阅源**。遇到很冷门、没有结果的标题时，先检查完整订阅源，再考虑修改其他设置。这两个订阅源都需要[赞助](../guides/sponsorship.md)。

| 你的目标 | 使用的 URL | 取舍 |
|---|---|---|
| 不想等待种子下载完成 | `https://debridmediamanager.com/api/torznab/rd/cached` | 结果较少。缓存记录可能过时。 |
| 查看其他可用资源 | `https://debridmediamanager.com/api/torznab/rd` | 包含未缓存的资源。抓取时可能需要等待下载完成，如果没人做种，则可能失败。 |

两种情况下，DMM 都作为索引器使用。你可以[直接添加到 Sonarr 或 Radarr](sonarr-radarr-indexer.md)，也可以[通过 Prowlarr 管理](prowlarr.md)。如果你已经在使用 Prowlarr，就在那里保留一份订阅源，这样只需在一处修改。

## 添加 /cached 后会有什么变化? {#what-changes-when-you-add-cached}

对于 *Sintel*,Real-Debrid 完整 feed 的第一页包含 100 个发布。其中有 5 个带有 DMM 的缓存标记。过滤后的 feed 返回了 5 个。对于 *Tears of Steel*,AllDebrid 完整 feed 返回了 69 个发布,而过滤后的 feed 一个都没有。两种情况下,索引器都在正常工作。

每个单元格显示的是**仅缓存结果 / 完整 feed 结果**,均为第一页的数据。我们于 2026 年 12 月 12 日查询了 DMM。

| 影片 | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## 检查你自己的结果 {#check-your-own-results}

1. 选一部电影。两次搜索都使用同一个提供方,并保持分类和质量过滤条件一致。
2. 只用缓存 feed 运行一次交互式搜索。记录结果数量,并检查结果来自哪个索引器。
3. 再用完整 feed 做同样的搜索,并与上一步对比。如果你启用了自动搜索,请使用单独的测试配置文件,这样更宽的 feed 就不会触发你不想要的下载。
4. 在 DMM 的结果中查找 **100 seeders**。DMM 用这个值作为缓存标记,它并不代表分享该文件的人数。其他索引器可能以不同的方式使用这个字段。

两个 feed 都返回零结果,说明的问题不多。在断定提供方没有资源之前,请先检查电影 ID、分类以及[索引器测试](sonarr-radarr-indexer.md#when-something-is-wrong)。

## 我们是怎么统计的 {#how-we-counted}

我们发出了 24 个实时 Torznab 请求。我们使用了 `t=movie`、第一页上限 100 条，以及按表格顺序排列的 IMDb ID `1727587`、`1254207`、`2285752` 和 `0807840`。对每部电影和每个提供商，我们分别统计了完整 feed 和仅限缓存 feed 的 RSS 条目数。在全部 12 组对比中，过滤后的数量都与第一页完整结果中标记为 100 个做种者的条目数一致。

这些是 DMM 对四部电影的记录。第一页的 100 条之后可能还有更多结果。我们没有向提供商请求文件，也没有验证播放效果，更没有统计它们的整体片库。样本太小，无法用来给订阅排名。
