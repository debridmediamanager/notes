# أدلة zurg {#guides}

جديد في zurg؟ [ثبّته على جهازك المضيف](../setup/index.md) و[أضف مزوّداً](../providers/index.md) أولاً.

## إعداد المكتبة {#set-up-the-library}

- [ربط Real-Debrid كقرص](mount-real-debrid.md)
- [ربط حساب Usenet الخاص بك وإضافة ملفات NZB](usenet.md)
- [تشغيل zurg وPlex وrex باستخدام Docker Compose](docker-compose.md)
- [تشغيل zurg+rex على Android وGoogle TV](android.md)

## ربط مشغّل {#connect-a-player}

- **Plex** — [Real-Debrid في Plex](../../guides/real-debrid-plex.md)، [Usenet في Plex](usenet-plex.md)، [إعدادات Plex والفحص](plex.md) أو [rex مع zurg](../../rex/with-zurg.md)
- **Jellyfin وEmby** — [TorBox في Jellyfin](torbox-jellyfin.md)، [Usenet في Jellyfin](usenet-jellyfin.md)، [إعدادات Jellyfin](jellyfin.md) أو [تقارير فحص المكتبة في Jellyfin وEmby](library-scan-report.md)
- **Stremio** — [البحث في Usenet باستخدام إضافة zurg](stremio.md)

## أتمتة البحث والاستيراد {#automation}

- **تكامل Sonarr وRadarr للبحث.** اضبط zurg كعميل تنزيل للـ[تورنتات](sonarr-radarr-torrents.md) أو لـ[Usenet](sonarr-radarr.md). [أضِف DMM كمفهرِس](../../dmm/sonarr-radarr-indexer.md) أو [تابِع قائمة](import-lists.md).
- **عمليات البحث في zurg.** [اسمح لـ zurg بالعثور على الإصدارات](sonarr-radarr-fetch.md) للعناوين التي تتابعها في Sonarr وRadarr.
- [إعداد Whisparr](whisparr.md)
- [حل مشكلة استيراد Sonarr المتوقف](../../guides/sonarr-stuck-importing.md)

## متابعة قوائم المشاهدة والطلبات {#follow-watchlists-and-requests}

- [جلب قائمة المطلوبات الخاصة بك من DMM](dmm-wanted.md)
- [ربط قائمة المشاهدة الخاصة بك في Plex](plex-watchlist.md)
- [استخدم الفهارس الخاصة بك لقوائم المشاهدة وSeerr](acquisition.md) أو [أرسل طلبات Seerr إلى DMM](../../dmm/seerr.md)

## تنظيم الملفات والترجمات {#organize-files-and-subtitles}

- [ترتيب الملفات في `__magic__`](magic.md)
- [إعادة تسمية إصدار أو ملف](renaming.md)
- [تصدير المكتبات المحلية واستيرادها](local-libraries.md)
- [إضافة الترجمات باستخدام Bazarr](subtitles.md)
