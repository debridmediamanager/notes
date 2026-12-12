# كيف أحصل على نتائج debrid المخزّنة مؤقتاً في Prowlarr؟ {#how-do-i-get-cached-debrid-results-in-prowlarr}

أضِف **Generic Torznab** في Prowlarr. لـ Real-Debrid، الصق `https://debridmediamanager.com/api/torznab/rd/cached` في حقل **Url** ومفتاح DMM API في حقل **API Key**. تُقصِر النهاية `/cached` هذا المصدر على الإصدارات التي سجّلها DMM على أنها مخزّنة مؤقتاً.

يدير Prowlarr المفهرِس في Sonarr وRadarr. إذا كنت تشغّل تطبيقاً واحداً فقط، يمكنك [إضافة DMM مباشرةً](sonarr-radarr-indexer.md). وفي الحالتين، استخدم عميل تنزيل منفصلاً مثل [zurg](../zurg/guides/sonarr-radarr-torrents.md) لعمليات الجلب.

## شاهد الإعداد {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

شاهد على YouTube باللغة [الإنجليزية](https://youtu.be/Kol1vlQkDk4) أو [البرتغالية البرازيلية](https://youtu.be/chyWrwBz2yg).

## 1. أضِف الخلاصة {#1-add-the-feed}

1. احصل على مفتاح DMM API من [صفحة Torznab](https://debridmediamanager.com/torznab). ستحتاج إلى [رعاية](../guides/sponsorship.md) نشطة.
2. في Prowlarr افتح **Indexers**، واضغط **Add Indexer** وابحث عن **Generic Torznab**. اختر نتيجة torrent.

![نافذة Add Indexer في Prowlarr مفلترة على صف واحد من Generic Torznab](../assets/prowlarr/pick.webp)

3. أعطِ الخلاصة اسمًا يسهل التعرف عليه مثل `DMM RD cached`. اترك **Enable** مفعّلًا. استخدم ملف المزامنة **Standard** واترك **Tags** فارغًا في الاختبار الأول.
4. اختر عنوان URL واحدًا. إذا كان **API Path** ظاهرًا، فاتركه على `/api`. يضيف Prowlarr هذا المسار إلى عنوان URL.

| المزوّد | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

بالنسبة إلى TorBox، استخدم أولًا **Link a provider key** في صفحة Torznab الخاصة بـ DMM. الحقل في Prowlarr ما زال يقبل مفتاح DMM الخاص بك. [مزوّدون آخرون وخيارات الخلاصة](sonarr-radarr-indexer.md#which-feed)

![إعدادات Generic Torznab مع اسم تجريبي وخلاصة Real-Debrid ومفتاح نائب](../assets/prowlarr/feed.webp)

5. أدخل المفتاح، واضغط **Test** واحفظ بعد نجاح الاختبار. تستخدم الصورة المفتاح النائب. أبقِ مفتاحك الحقيقي بعيدًا عن لقطات الشاشة.
6. في **Search**، ابحث عن عنوان واحد وتحقق من المفهرس الذي زوّد كل نتيجة. قد تُرجع المفهرسات الأخرى المفعّلة إصدارات غير مخزّنة مؤقتًا. [قارن بين خلاصتي DMM](torznab-comparison.md) إذا كنت تتوقع عددًا مختلفًا.

## 2. اربط Sonarr وRadarr {#2-connect-sonarr-and-radarr}

افتح **Settings** ← **Apps**. إذا كان التطبيق متصلاً بالفعل، تحقق من إعداداته بدلاً من إضافته مرة ثانية. وإلا، اضغط على **+** تحت **Applications** واختر التطبيق.

| الحقل | ما يُكتب فيه |
|---|---|
| Prowlarr Server | العنوان الذي يستخدمه التطبيق الآخر للوصول إلى Prowlarr |
| Sonarr Server or Radarr Server | العنوان الذي يستخدمه Prowlarr للوصول إلى ذلك التطبيق |
| API Key | مفتاح API الخاص بالتطبيق المستقبِل من **Settings** ← **General** |

على شبكة Docker مشتركة تحمل الخدمات الأسماء `prowlarr` و`sonarr` و`radarr`، استخدمنا `http://prowlarr:9696` و`http://sonarr:8989` و`http://radarr:7878`. استخدم الأسماء والمنافذ الداخلية الخاصة بشبكتك. في حاويات منفصلة، يشير `localhost` إلى الحاوية المستدعِية نفسها.

استخدمنا **Full Sync** في التطبيقات الجديدة. يتيح هذا الخيار لـ Prowlarr أن يستبدل التغييرات التي تجريها على المفهرِسات داخل Sonarr أو Radarr. راجع [خيارات المزامنة في Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) قبل تغيير تثبيت موجود. اختبر كل تطبيق واحفظه.

![يعرض Prowlarr التطبيقين Sonarr وRadarr تحت Applications، وكل منهما يستخدم Full Sync](../assets/prowlarr/apps.webp)

## 3. تحقّق من الطرفين {#3-check-both-ends}

اضغط على **Sync App Indexers** في Prowlarr. افتح **Settings** ← **Indexers** في Sonarr وRadarr. ابحث عن `DMM RD cached (Prowlarr)` واختبر هذا المفهرس. نجاح الاختبار في Prowlarr وحده يتحقق فقط من الاتصال الأول.

إذا كان الإدخال مفقودًا، فتحقق من اتصال التطبيق وأي وسوم (tags) على التطبيق والمفهرس. وإذا اجتاز الإدخال اختباره لكن التنزيل المكتمل بقي في الطابور، فراجع [مسار الاستيراد](../guides/sonarr-stuck-importing.md).

**تم الاختبار في 12 ديسمبر 2026.** أعاد Prowlarr 2.5.2.5491 خمس نتائج لـ *Sintel*، وكانت كل منها تحمل 100 بذرة (seeders). وجد Radarr النتائج الخمس نفسها عبر Prowlarr. اجتاز الموجز المتزامن اختبارات Sonarr 4.0.20.3014 وRadarr 6.3.0.10514. استخدم الاختبار موجز Real-Debrid الحي عبر مرحل محلي (relay) يوفر مفتاح الاختبار. أعاد كلا الرابطين قدراتهما Torznab. لم نجرِ بحثًا في TorBox ولم نرسل أي تنزيل.
