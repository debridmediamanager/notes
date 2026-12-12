# ما المفهرس الذي يجب أن أستخدمه في Sonarr وRadarr مع debrid؟ {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

استخدم **DMM كمُفهرِس** و**zurg كعميل تنزيل**. يبحث DMM عن الإصدارات، ويستقبل zurg طلب الجلب فيضيفه إلى مزودك ويجعل الملفات متاحة للاستيراد. تحتاج الميزتان إلى [رعاية](../guides/sponsorship.md).

على سبيل المثال، يعيد البحث في Radarr باستخدام `/rd/cached` الإصدارات التي سجّل DMM أنها مخزّنة مؤقتاً على Real-Debrid. أما `/rd` فيعرض أيضاً الإصدارات غير المخزّنة مؤقتاً. تصف نتيجة التخزين المؤقت ما يعرفه DMM وقت البحث. ويبقى على المزود أن يقبل طلب الجلب.

## أي خلاصة (feed)؟ {#which-feed}

| خدمتك | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

كل خلاصة عبارة عن رابط URL. ضع الرابط الخاص بخدمتك في Sonarr أو Radarr أو Prowlarr:

تأتي الخلاصات الخاصة بـ Real-Debrid وAllDebrid وDebrid-Link من سجلات DMM نفسها. أما TorBox وPremiumize وOffcloud فتحتاج أولاً إلى ربط مفتاح الخدمة الخاص بك: من [صفحة Torznab](https://debridmediamanager.com/torznab) في DMM، استخدم **Link a provider key**.

كل إصدار مخزّن مؤقتاً يظهر بـ **100 seeders**. احذف `/cached` من الرابط لتحصل على كل الإصدارات التي يعرفها DMM، مع ظهور المخزّنة منها أولاً. الإصدار غير المخزّن مؤقتاً يجب عندها أن يُنزَّل على خدمة debrid الخاصة بك قبل أن يُشغَّل. تعرض [صفحة Torznab](https://debridmediamanager.com/torznab) في DMM تركيبات أخرى.

## ما تحتاجه {#what-you-need}

- **رعاية.** ارعَ المشروع عبر [gatekeeper](https://gatekeeper.debridmediamanager.com/). تحصل بعدها على مفتاح DMM API الخاص بك. المفتاح نفسه المكوّن من 64 حرفًا يعمل مع Torznab وNewznab.
- **zurg كعميل تنزيل.** يستجيب zurg لـ Sonarr وRadarr كـ qBittorrent للتورنتات، وكـ SABnzbd لـ Usenet. كلاهما متوفر في البنيات الليلية (nightly builds) لـ zurg، وتأتي مع الرعاية نفسها.

## أضف الخلاصة إلى Sonarr أو Radarr {#add-the-feed-to-sonarr-or-radarr}

1. في Sonarr أو Radarr افتح **Settings**، ثم **Indexers**، واضغط **+**.
2. اختر **Torznab**.
3. املأ الحقول:
   - **Name**: `DMM`
   - **URL**: رابط الـ feed الخاص بخدمتك من الجدول أعلاه
   - **API Path**: `/api`
   - **API Key**: مفتاح API الخاص بك في DMM
4. اضغط **Test**. العلامة الخضراء تعني أن DMM ردّ. ثم اضغط **Save**.

إذا كنت تستخدم Usenet، اختر **Newznab** في الخطوة 2 واستخدم `https://debridmediamanager.com/api/newznab` كرابط URL. بقية الخطوات كما هي.

**تستخدم Prowlarr؟** [أضف الـ feed واربط كل تطبيق](prowlarr.md). بعد أن تتم المزامنة، اختبر الإدخال في Sonarr وRadarr. [قارن الـ feed الكامل والـ feed الخاص بالمحتوى المخزّن مؤقتًا](torznab-comparison.md) إذا بدت بعض النتائج ناقصة.

## أضف zurg كعميل تنزيل {#add-zurg-as-the-download-client}

المفهرِس يعثر على الإصدارات. أما zurg فهو ما يضعها في حساب debrid الخاص بك، ويتيح لـ Sonarr وRadarr استيرادها دون نسخ أي شيء.

- التورنتات: [Sonarr وRadarr مع التورنتات](../zurg/guides/sonarr-radarr-torrents.md). يرد zurg كـ qBittorrent.
- Usenet: [Sonarr وRadarr لـ Usenet](../zurg/guides/sonarr-radarr.md). يرد zurg كـ SABnzbd.

بعد إعداد الاثنين، كان الإصدار المُلتقط من مصدر Real-Debrid موجوداً في مكتبة Radarr بعد 10 ثوانٍ من إرساله.

## أين توقف الطلب؟ {#where-did-the-request-stop}

1. **البحث.** راجع سجل المفهرسات في التطبيق الذي أرسل الطلب. رمز `429` من DMM Torznab يعني أنه تم الوصول إلى حد الطلبات. تسمح [حدود Torznab](https://debridmediamanager.com/torznab) عادةً بعشرين بحثًا في الدقيقة لكل رعاية. المفتاح المشترك بين Sonarr وRadarr له ميزانية واحدة. أوقف عمليات البحث المتكررة وانتظر حتى تنتهي النافذة الزمنية قبل إعادة المحاولة لعنوان واحد.
2. **التخزين المؤقت.** إذا نجح البحث لكنه عاد فارغًا، قارن العنوان نفسه مع `/cached` وبدونه. إذا ظهرت النتيجة فقط في الخلاصة الأوسع، فهذا يعني أن فلتر التخزين المؤقت استبعدها. إذا كانت النتيجتان فارغتين، فتحقق من العنوان والمزود والفلاتر الأخرى.
3. **الالتقاط.** إذا ظهر الإصدار لكن العميل رفضه، فقارن سجل عميل التنزيل وسجل zurg في وقت الطلب. تحقق من الخدمة التي أبلغت عن الخطأ قبل تغيير إعدادات المفهرس.
4. **الاستيراد.** إذا أنهى العميل التنزيل، فانظر إلى المسار الظاهر في قائمة انتظار Sonarr أو Radarr. يجب أن تتمكن عملية الاستيراد من رؤية هذا المسار وقراءته. في Docker، تحقق من المسار داخل الحاوية المسؤولة عن الاستيراد. إذا أظهر Sonarr الحالة [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md)، فقارن المسارين. انظر [شرح استيراد التورنت](../zurg/guides/sonarr-radarr-torrents.md).

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما يجب فعله |
|---|---|
| **Test** يعرض `Invalid API Key` | مفتاح DMM API خاطئ أو مقطوع. انسخه من جديد من صفحة [Torznab](https://debridmediamanager.com/torznab) الخاصة بـ DMM أو من [gatekeeper](https://gatekeeper.debridmediamanager.com/). كما ترفض DMM المفتاح إذا انتهت رعايته. جدّدها من خلال gatekeeper. |
| `Invalid API Key` على خلاصة TorBox أو Premiumize أو Offcloud، رغم أن المفتاح يعمل مع الخدمات الأخرى | مفتاح تلك الخدمة غير مربوط. ترد DMM بالرسالة `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` اربطه من خلال **Link a provider key** في صفحة [Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | الرابط ينتهي بـ `/api`. يضيف Sonarr وRadarr **API Path** بأنفسهما. احذف `/api` من الرابط. |

ما زلت عالقاً؟ اسأل في منتدى **dmm-support** على [Discord](https://discord.com/invite/7u4YjMThXP). توضح صفحة [الحصول على المساعدة](../guides/remote-help.md) ما يجب تضمينه.

## أسئلة {#questions}

### هل أحتاج إلى Prowlarr؟ {#do-i-need-prowlarr}

لا. أضف الموجز مباشرةً إلى Sonarr وRadarr. Prowlarr يوفّر عليك كتابته مرتين فقط.

### هل أحتاج إلى مفهرسات أخرى؟ {#do-i-need-other-indexers}

ليس الآن. يمكنك لاحقاً إضافة فهارس التورنت الخاصة بك إلى جانب DMM. وأي إصدار يأتي منها يمر عبر zurg بالطريقة نفسها.

### هل يعمل Seerr مع هذا؟ {#does-seerr-work-with-this}

نعم. يمكن لـ Seerr وOverseerr وJellyseerr أيضاً استخدام DMM بدلاً من Sonarr وRadarr. انظر [Seerr عبر DMM](seerr.md).

### هل يوجد مفهرس مجاني من DMM؟ {#is-there-a-free-indexer-from-dmm}

ملاحظة: الخلاصات ميزة مخصصة للرعاة. إذا لم تكن راعيًا، ابحث في [DMM](https://debridmediamanager.com) نفسه وأضف الإصدارات إلى حسابك على debrid من هناك. إذا كنت تستخدم Real-Debrid، فإن نسخة zurg المجانية العامة [تركّبها كقرص](../zurg/guides/mount-real-debrid.md) لـ Plex.
