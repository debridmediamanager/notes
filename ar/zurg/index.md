# zurg

يجمع zurg حسابات الـ debrid الخاصة بك ومكتبة Usenet في مجلد افتراضي واحد. يقرأ مشغّل الوسائط الفيديو أثناء تشغيله، لذا لا يحتاج فيلم بحجم 60 GB إلى 60 GB من مساحة التخزين المحلية.

## الإعداد {#setup}

[اختر إعدادك](../guides/choose-your-setup.md) إذا كنت تفكر في المكان الذي ستشغّل فيه zurg. يغطي [دليل التثبيت](setup/index.md) برامج التثبيت وما تحتاجه لكل منصة.

- **على الحاسوب** — [لينكس](setup/linux.md)، أو [macOS](setup/macos.md)، أو [ويندوز](setup/windows.md)
- **داخل حاوية** — [Docker على Linux](setup/docker.md) أو [Unraid](setup/unraid.md)
- **على الهاتف أو التلفاز** — [zurg+rex لأجهزة Android وGoogle TV](guides/android.md)

## المزوّدون {#providers}

[إضافة حساب](providers/index.md) أثناء الإعداد، في لوحة التحكم أو في `config.yml`. اختر خدمتك لإدخال بيانات الاعتماد والإعدادات.

- **Debrid** — [Real-Debrid](providers/realdebrid.md) أو [TorBox](providers/torbox.md) أو [AllDebrid](providers/alldebrid.md) أو [Premiumize](providers/premiumize.md) أو [Debrid-Link](providers/debridlink.md) أو [Offcloud](providers/offcloud.md)
- **Usenet** — [خادم الأخبار الخاص بك](providers/usenet.md) أو [Usenet المستضاف من TorBox](providers/torbox-nzb.md)

لمعرفة حدود الحسابات وخوادم الأخبار المضمّنة، راجع [حدود TorBox](providers/torbox-limits.md) و[خادم أخبار TorBox](providers/torbox-news-server.md) و[خادم أخبار ElfHosted](providers/elfhosted-news-server.md).

## الأدلة {#guides}

[تصفح جميع أدلة zurg](guides/index.md) أو اختر مهمة.

- **شاهد** عبر [Plex Media Server](guides/plex.md)، أو [تطبيقات rex وPlex](../rex/with-zurg.md)، أو [Jellyfin](guides/jellyfin.md)، أو [Stremio](guides/stremio.md).
- **أتمتة الطلبات** عبر [Sonarr وRadarr](guides/index.md#automation)، أو [قائمة المطلوبات في DMM](guides/dmm-wanted.md)، أو [Seerr](guides/acquisition.md).
- **نظّم الملفات** في [`__magic__`](guides/magic.md)، أو [أعد تسمية إصدار](guides/renaming.md).

## الترحيل {#migrating}

[قارن بين خوادم الوسائط](compare.md) أو [خطط للانتقال إلى zurg](migrate/index.md). تحقق مما يحدث لمسارات الملفات وسجل المشاهدة والملصقات المخصصة قبل التبديل.

## المرجع {#reference}

[مرجع zurg](reference/index.md) يغطي [الإعدادات](reference/config.md)، و[الأوامر](reference/cli.md)، و[الوسوم](reference/tags.md)، و[خادم MCP](reference/mcp.md)، و[الهوية الصادرة](reference/outbound-identity.md)، و[سجل التغييرات](reference/changelog.md).

| عنوان المكتبة | ما تستخدمه له |
|---|---|
| `/dav/` | عملاء WebDAV وتركيبات rclone |
| `/http/` | تصفح المكتبة من متصفح الويب |
| `/infuse/` | WebDAV لتطبيق Infuse |
| `/strm/` | الروابط الموقّعة داخل ملفات `.strm` |

## الداخليات {#internals}

[استكشف البنية الداخلية لـ zurg](internals/index.md) للاطلاع على البنية وقياسات الأداء وبروتوكولات العملاء والاختبارات.

[تنزيل zurg](https://zurg.debridmediamanager.com/ar/download.html) · [الرعاية](https://gatekeeper.debridmediamanager.com/) · [احصل على المساعدة](../guides/remote-help.md)
