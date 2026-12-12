# الأدلة {#guides}

كل دليل على هذا الموقع، مرتّبة حسب المشروع.

## عام {#general}

- [الانتقال من plex_debrid](plex-debrid-migration.md) والتحقق من مكتبة ثانية قبل التبديل
- [Raspberry Pi وNVIDIA Shield](raspberry-pi-shield.md) لجهاز Pi مضيف ومشغل Shield
- [بدائل NZBDav لـ Plex](nzbdav-alternatives.md) مع قياسات لزمن القراءة الأولى والتقديم
- [Sonarr في انتظار الاستيراد](sonarr-stuck-importing.md) مع مسارات Docker وتحذير Sample
- [اختر إعدادك](choose-your-setup.md): خرائط المسارات ومتى تستخدم DMM أو zurg أو rex أو Kodi أو Stremio أو Nuvio أو إضافات Jellyfin/Emby
- [وظيفة كل جزء](glossary.md): سطر واحد لكل جزء من DMM وzurg وrex والكلمات الواردة في الأدلة
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): ماذا تعني تلك الشاشة الخضراء في Stremio وما الذي يجب فعله
- [رمز API الخاص بـ Real-Debrid](real-debrid-api-token.md): أين تحصل عليه، وأين تُدخله في DMM وzurg، وماذا تعني `bad_token` والأخطاء الأخرى
- [Usenet للمبتدئين](usenet-for-beginners.md): المزوّد والفهرس وNZB، وما الذي تحتاج إلى شرائه، وكيف يتناسب zurg وDMM معًا
- [مكتبة Real-Debrid في Plex](real-debrid-plex.md): مجلدا `movies` و`shows` الخاصان بـ zurg في Plex Media Server، لكل نظام، والمشكلات الشائعة
- [تركيب Real-Debrid كقرص](../zurg/guides/mount-real-debrid.md): مجانًا مع الإصدار العام من zurg، على Linux وWindows وDocker
- [TorBox مع Jellyfin](../zurg/guides/torbox-jellyfin.md): مجلد zurg أو إضافة TB zurg
- [بث Usenet في Plex](../zurg/guides/usenet-plex.md): يقرأ zurg كل إصدار من مزوّدك بينما يشغّله Plex
- [بث Usenet في Jellyfin](../zurg/guides/usenet-jellyfin.md) بإضافة NZB أو تركيب مشترك
- [مكتبة Debrid في Plex على تلفازك](../rex/debrid-plex-tv.md): باستخدام rex، دون خادم Plex يحتفظ بالملفات
- [فهرس لـ Sonarr وRadarr](../dmm/sonarr-radarr-indexer.md): خلاصات Torznab وNewznab من DMM مع zurg كعميل تنزيل
- [الحصول على المساعدة](remote-help.md) في zurg وrex: أين تسأل، وما الذي تُدرجه، والمساعدة عن بُعد للرعاة
- [ما الذي تمنحك إياه الرعاية](sponsorship.md): كل ميزة وأين تُعدّها، أو كيف تكسب مزايا DMM عبر لوحة الطلبات

## DMM

- [النتائج المخزنة مؤقتاً في Prowlarr](../dmm/prowlarr.md) مع Sonarr و Radarr
- [مقارنة خلاصات Torznab](../dmm/torznab-comparison.md) باستخدام أربعة أفلام مفتوحة المصدر
- [ما هو DMM وكيفية استخدامه](../dmm/index.md): تسجيل الدخول، والبحث، والأزرار الموجودة على الإصدار، ومكتبتك
- [DMM Mobile لنظام Android](../dmm/android.md) للهواتف والأجهزة اللوحية وAndroid TV وFire TV
- [DMM في Stremio](../dmm/stremio.md): المشاهدة في Stremio عبر الإضافة DMM Cast، وما يجب فعله عند حدوث مشكلة
- [جرّب DMM Cast إلى جانب Debridio](debridio-to-dmm-cast.md) لاختيار إصدار معين في Stremio مع الاحتفاظ بإضافة الاكتشاف الخاصة بك.
- [قوائم التجزئة](../dmm/hashlists.md): ابحث عن القوائم المشتركة، وأضفها إلى مكتبة debrid الخاصة بك، وشارك قائمتك
- [TorBox في DMM](../dmm/torbox.md): تسجيل الدخول، وما الذي تقدمه كل خطة، وInstant TB، وCast، وإرسال إصدارات Usenet إلى TorBox Pro
- [أزرار DMM في Safari](../dmm/safari.md): إضافة المتصفح كبرنامج نصي للمستخدم (userscript) على Mac وiPhone وiPad
- [Seerr عبر DMM](../dmm/seerr.md)
- [الفهرس لـ Sonarr وRadarr](../dmm/sonarr-radarr-indexer.md): خلاصات Torznab وNewznab من DMM
- [قائمة المطلوبات في DMM](../zurg/guides/dmm-wanted.md): يجلب zurg ما تضغط عليه **Want**

## zurg

- [تركيب Real-Debrid على Unraid](../zurg/setup/unraid.md) باستخدام قالب zurg العام وتركيب حاوية وسائط للقراءة فقط
- [تركيب Real-Debrid كقرص](../zurg/guides/mount-real-debrid.md)
- [TorBox مع Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [بث Usenet في Plex](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr و Radarr مع Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr و Radarr مع التورنتات](../zurg/guides/sonarr-radarr-torrents.md)
- [القوائم في Sonarr و Radarr](../zurg/guides/import-lists.md)
- [عمليات بحث zurg لـ Sonarr و Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [الترجمات مع Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_السحر\_\_](../zurg/guides/magic.md)
- [إعادة التسمية](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [ملف Docker Compose واحد](../zurg/guides/docker-compose.md): zurg وPlex Media Server وrex على جهاز Linux واحد
- [Jellyfin](../zurg/guides/jellyfin.md)
- [تقرير فحص المكتبات في Jellyfin وEmby](../zurg/guides/library-scan-report.md)
- [إضافة Stremio](../zurg/guides/stremio.md)
- [قائمة المشاهدة وSeerr](../zurg/guides/acquisition.md)
- [قائمة مشاهدة Plex](../zurg/guides/plex-watchlist.md)
- [قائمة المطلوبات في DMM](../zurg/guides/dmm-wanted.md)
- [المكتبات المحلية](../zurg/guides/local-libraries.md)
- [Android و Google TV](../zurg/guides/android.md)
- [الانتقال من أداة أخرى](../zurg/migrate/index.md)

## rex

- [أسئلة حول rex](../rex/faq.md): قبل أن تثبّت
- [rex مع تطبيقك الخاص](../rex/any-source.md)
- [rex مع إضافات Stremio الخاصة بك](../rex/stremio.md)
- [rex مع zurg](../rex/with-zurg.md)
- [مكتبة Debrid في Plex على التلفاز](../rex/debrid-plex-tv.md): rex من دون خادم Plex يحتفظ بالملفات
- [rex لنظام Android](../rex/android.md): مجاني. للرعاة، [zurg+rex](../zurg/guides/android.md)، وهو خادم Plex على هاتفك، يربط أيضاً مكتبة debrid ومكتبة Usenet الخاصة بك بـ rex
- [التلفاز المباشر مع rex](../rex/live-tv.md)
- [الموسيقى مع rex](../rex/music.md)
- [الانتقال من Plex إلى rex](../rex/from-plex.md)
- [شارك rex مع العائلة والأصدقاء](../rex/sharing.md)
- [بناء إضافات rex](../rex/addons.md)
  - [درس تعليمي: إضافة الفيديوهات المنزلية](../rex/addon-home-videos.md)
  - [درس تعليمي: إضافة الموسيقى](../rex/addon-music.md)
  - [درس تعليمي: إضافة IPTV](../rex/addon-iptv.md)
  - [المزيد من إضافتك](../rex/addon-more.md)
- [إحضار سجل المشاهدة الخاص بك](../rex/import-watched.md)
- [Kometa مع rex](../rex/kometa.md)
- [التطبيقات تنزّل من مزودك](../rex/direct-download.md)
