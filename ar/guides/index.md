# الأدلة حسب المهمة {#guides}

[المشغّلات](#players) · [الأتمتة](#automation) · [الترحيل](#migration) · [المساعدة](#help)

## ابدأ من هنا {#general}

- [اختر إعدادك](choose-your-setup.md) حسب مشغّل الوسائط وحساباتك
- [ما الذي تفعله كل قطعة](glossary.md) بلغة بسيطة
- [Usenet للمبتدئين](usenet-for-beginners.md) يشرح مزوّدي الخدمة والفهارس وملفات NZB
- [اعثر على رمز API الخاص بـ Real-Debrid](real-debrid-api-token.md) وحل أخطاء تسجيل الدخول
- [تعرّف على ما تشمله الرعاية](sponsorship.md)

## ابحث عن الإصدارات وشاركها مع DMM {#dmm}

- [تسجيل الدخول والبحث عن إصدار وإضافته](../dmm/index.md)
- [استخدام TorBox في DMM](../dmm/torbox.md)
- [مشاركة قوائم الهاشات أو استيرادها](../dmm/hashlists.md)
- [استخدام DMM Mobile على Android وFire TV](../dmm/android.md)
- [إضافة أزرار DMM إلى Safari](../dmm/safari.md)

## أعدّ مكتبة باستخدام zurg {#zurg}

- [تثبيت zurg](../zurg/setup/index.md) على [لينكس](../zurg/setup/linux.md) أو [Docker](../zurg/setup/docker.md) أو [Unraid](../zurg/setup/unraid.md) أو [macOS](../zurg/setup/macos.md) أو [ويندوز](../zurg/setup/windows.md)
- [إضافة مزوّد](../zurg/providers/index.md) أو [إعداد Usenet](../zurg/guides/usenet.md)
- [تركيب Real-Debrid كقرص](../zurg/guides/mount-real-debrid.md)
- [تشغيل zurg وPlex Media Server وrex باستخدام Docker Compose](../zurg/guides/docker-compose.md)
- [استخدام Raspberry Pi كخادم وNVIDIA Shield كمشغّل](raspberry-pi-shield.md)

## شاهد في مشغّلك {#players}

### Plex

- **مع Plex Media Server** — [Real-Debrid](real-debrid-plex.md)، أو [Usenet](../zurg/guides/usenet-plex.md)، أو [إعدادات Plex والمسح](../zurg/guides/plex.md)
- **مع rex** — [شاهد مكتبة debrid الخاصة بك في تطبيق Plex على التلفزيون](../rex/debrid-plex-tv.md)

### Jellyfin و Emby {#jellyfin-and-emby}

- [TorBox في Jellyfin](../zurg/guides/torbox-jellyfin.md) أو [Usenet في Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [إعدادات Jellyfin](../zurg/guides/jellyfin.md) و[تقارير فحص مكتبات Jellyfin وEmby](../zurg/guides/library-scan-report.md)

### Stremio

- [بث إصدار من DMM](../dmm/stremio.md) أو [استخدم DMM Cast مع Debridio](debridio-to-dmm-cast.md)
- [ابحث في Usenet باستخدام إضافة Stremio الخاصة بـ zurg](../zurg/guides/stremio.md)

## شغّل rex لتطبيقات Plex {#rex}

- [اقرأ الأسئلة الشائعة حول rex](../rex/faq.md) قبل التثبيت
- [استكشف الإضافات المجتمعية لبث IPTV والوسائط المحلية والفيديو عبر الويب](../rex/community-addons.md)
- اربط [تطبيقك الخاص](../rex/any-source.md) أو [إضافات Stremio](../rex/stremio.md) أو [zurg](../rex/with-zurg.md)
- شغّل [rex لنظام Android](../rex/android.md) أو [zurg+rex لنظامي Android وGoogle TV](../zurg/guides/android.md)
- أضف [البث المباشر للتلفزيون](../rex/live-tv.md) أو [الموسيقى](../rex/music.md)
- [شارك rex](../rex/sharing.md) أو [اسمح للتطبيقات بالتنزيل مباشرةً من مزوّدك](../rex/direct-download.md)

## أتمتة عمليات البحث والطلبات {#automation}

### أدوات الفهرسة ومديرو التنزيل {#indexers-and-download-clients}

- [إضافة DMM كمفهرس](../dmm/sonarr-radarr-indexer.md)، أو [تصفية النتائج المخزنة مؤقتاً في Prowlarr](../dmm/prowlarr.md)، أو [مقارنة تغذيات Torznab](../dmm/torznab-comparison.md)
- استخدم zurg كعميل تنزيل للـ[تورنتات](../zurg/guides/sonarr-radarr-torrents.md) أو لـ[Usenet](../zurg/guides/sonarr-radarr.md)
- [اسمح لـ zurg بالبحث لـ Sonarr وRadarr](../zurg/guides/sonarr-radarr-fetch.md)
- [تابع القوائم في Sonarr وRadarr](../zurg/guides/import-lists.md)
- [إعداد Whisparr](../zurg/guides/whisparr.md)

### قوائم المشاهدة والطلبات {#watchlists-and-requests}

- [استخدام قائمة المطلوبات في DMM](../zurg/guides/dmm-wanted.md) أو [إرسال طلبات Seerr إلى DMM](../dmm/seerr.md)
- [ربط قائمة مشاهدة Plex الخاصة بك](../zurg/guides/plex-watchlist.md) أو [استخدام المفهرسات الخاصة بك مع Seerr وzurg](../zurg/guides/acquisition.md)

## نظّم مكتبتك {#organize}

- [ترتيب الملفات في `__magic__`](../zurg/guides/magic.md) أو [إعادة تسمية الملفات والإصدارات](../zurg/guides/renaming.md)
- [تصدير مكتبات debrid المحلية واستيرادها](../zurg/guides/local-libraries.md)
- [إضافة الترجمات مع Bazarr](../zurg/guides/subtitles.md) أو [إنشاء المجموعات باستخدام Kometa و rex](../rex/kometa.md)

## قارن الأدوات وانقل مكتبة {#migration}

- [قارن zurg مع الخوادم الأخرى](../zurg/compare.md) أو [قارن بدائل NZBDav لـ Plex](nzbdav-alternatives.md)
- [انتقل من plex_debrid](plex-debrid-migration.md)
- [خطط لانتقالك إلى zurg](../zurg/migrate/index.md) قبل التبديل من [AltMount](../zurg/migrate/altmount.md) أو [decypharr](../zurg/migrate/decypharr.md) أو [InfiniDysk](../zurg/migrate/infinidysk.md) أو [nzbdav](../zurg/migrate/nzbdav.md) أو [streamnzb](../zurg/migrate/streamnzb.md)
- [انتقل من Plex إلى rex](../rex/from-plex.md) و[انقل سجل مشاهدتك](../rex/import-watched.md)

## أنشئ إضافة rex {#build-a-rex-addon}

- [تعرّف على طريقة عمل الإضافات](../rex/addons.md)
- اتبع دليلاً تعليمياً لـ[مقاطع الفيديو المنزلية](../rex/addon-home-videos.md)، أو [الموسيقى](../rex/addon-music.md)، أو [IPTV](../rex/addon-iptv.md)
- [أضف الترجمات والفصول وقوائم التشغيل](../rex/addon-more.md)

## استكشاف الأخطاء وإصلاحها والمساعدة {#help}

- [Stremio تقول “Torrent is being downloaded to debrid”](torrent-being-downloaded-to-debrid.md)
- [Sonarr تقول “Downloaded - Waiting to Import”](sonarr-stuck-importing.md)
- [احصل على مساعدة في DMM أو zurg أو rex](remote-help.md)
