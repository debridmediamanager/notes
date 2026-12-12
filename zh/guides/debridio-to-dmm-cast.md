# 试试 DMM Cast 配合 Debridio {#try-dmm-cast-alongside-debridio}

如果你用 Debridio 在打开影片时查找播放源,试用 DMM Cast 期间请保留它安装着。Cast 让你在 DMM 上挑选某个特定版本,并在 Stremio 中找回这个选择。如果 Debridio 不再返回播放源,你仍然需要一个可用的发现插件来自动搜索。

下面的示例使用 Premiumize 和 Stremio Web。如果你用的是 Nuvio,请先确认你的版本是否支持 Stremio 插件,再修改设置。

| 你想做的事 | 由谁处理 |
| --- | --- |
| 浏览影片并按下播放 | 继续使用你现在的播放器。 |
| 打开影片时自动查找版本 | 保留一个可用的 抓取插件用于发现。Cast 可以提供一些额外的播放源,但它不会在播放器内部搜索 DMM。 |
| 挑选某个特定版本 | 在 DMM 上搜索,选择版本后按下 **Cast**。 |
| 播放文件 | 文件由你的服务商提供。请保持该账号有效。 |

## 先试一个提供商 {#try-one-provider-first}

1. 打开[提供商列表和安装步骤](../dmm/stremio.md#set-it-up)。如果你使用的是 **Premiumize**,就选择它。每个服务都有自己的插件。截图或发消息时,不要把私人插件地址露出来。
2. 在提供商页面选择 **Install (web)**,然后在 Stremio Web 中点击 **Install**。
3. 在 DMM 中打开一部你有权播放的影片。选择一个 Premiumize 上已有的版本,然后按 **Cast (PM)**。
4. 在 Stremio 中打开同一部影片。在可用的流中找到 **DMM Cast PM (Yours)**。在更改设置之前,先试试播放和拖动进度条。如果是剧集,也要检查季和集的编号是否正确。

![Premiumize Cast 页面,私人地址已隐藏](../assets/dmm-stremio/01-dmm-cast-page.webp)

![在 DMM 中使用 Cast (PM) 选择版本](../assets/dmm-stremio/03-dmm-cast-button.webp)

![Stremio 中流列表里出现了该投放项](../assets/dmm-stremio/04-stremio-streams.webp)

## 检查结果 {#check-the-result}

- **只显示 Cast 快捷方式。** 在 DMM 上打开该影片或剧集,然后投放一个版本。如果 DMM 没有合适的版本,试试你的发现插件(discovery addon)。
- **缺少库行。** 在 Stremio 的 Board 上找 **DMM PM Movies** 和 **DMM PM TV Shows**(用于投放),以及 **DMM PM Library**(用于你账户里的文件)。如果你选择了 **Without catalogs**,串流仍然可用。要显示这些行,请使用常规的安装方式。
- **播放失败。** 直接用你的服务商尝试同一个文件。如果这也失败,先检查账户和文件,再更换插件。如果文件在服务商那边能播放,请检查该插件是否对应该服务商,并参阅 [Cast 故障排除](../dmm/stremio.md)。

要撤销试用,只需在播放器的已安装插件中,移除对应该服务商的 DMM Cast 插件。你的文件保留在服务商库中即可。Cast 和另一个抓取器(scraper)可以同时使用。

## Resumo em português

保持 Debridio 或其他搜索插件处于启用状态,同时在 Stremio 中测试 DMM Cast。如果你使用 Premiumize,请在 DMM 中选择该服务并安装 DMM Cast。请妥善保管插件地址,不要泄露。在 DMM 中选择一个可用版本,然后点击 **Cast (PM)**。在播放器中打开该标题,用一部电影和一集剧集测试 **(Yours)** 选项。如需撤销测试,只需从播放器中移除该插件,文件仍保留在你的服务商账户中。
