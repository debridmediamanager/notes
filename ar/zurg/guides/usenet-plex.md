# كيف أبث Usenet في Plex من دون تنزيل؟ {#how-can-i-stream-usenet-in-plex-without-downloading}

استخدم **zurg**. ضع ملف NZB في مجلد `nzbs` الخاص بـ zurg. خلال ثانية أو ثانيتين يظهر الإصدار في مجلد `movies` أو `shows` داخل zurg. يقرأه Plex من هناك كما يقرأ ملفًا موجودًا على القرص. عند الضغط على تشغيل يجلب zurg من مزود Usenet الخاص بك الأجزاء الخاصة بذلك المقطع من الفيلم فقط. لا شيء ينتظر حتى ينتهي التنزيل. لا تحتاج إلى أداة تنزيل مثل SABnzbd أو NZBGet، ولا يحتاج إصدار بحجم 60 GB إلى 60 GB من مساحة القرص. Usenet موجود في البنيات الليلية (nightly builds) من zurg لـ [رعاة DMM](../../guides/sponsorship.md).

تحتاج إلى شيئين إضافيين إلى جانب zurg: حساب **مزود Usenet** وهو الذي يحتوي على الملفات، و**NZBs** وهي التي تحدد مكان كل إصدار. تبويب **Usenet** في DMM يجد NZBs لأي فيلم أو مسلسل، لذا فإن المفهرس (indexer) اختياري. إذا كانت هذه الأمور جديدة عليك، فإن [Usenet للمبتدئين](../../guides/usenet-for-beginners.md) يشرح مكوناتها.

ليس لديك حساب Usenet؟ يمكن لتبويب **Usenet** في DMM أيضًا أن **يرسل** الإصدار إلى حسابك في Real-Debrid. عندها يُشغَّل مثل بقية مكتبة Real-Debrid لديك، باستخدام [النسخة المجانية من zurg](mount-real-debrid.md) أو [في Plex](../../guides/real-debrid-plex.md).

[قارن بين NZBDav وقارئات Usenet الأخرى](../../guides/nzbdav-alternatives.md) من حيث أول قراءة، والتنقل داخل الملف، وسرعات النقل المستمرة.

## شاهد الإعداد {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

شاهد على YouTube بال[الإنجليزية](https://youtu.be/VMk6CyNWWF0) أو [البرتغالية البرازيلية](https://youtu.be/Xk5gSjRNwxk).

## ما تحتاجه {#what-you-need}

- **رعاية.** ارعَ المشروع عبر [gatekeeper](https://gatekeeper.debridmediamanager.com/). تمنح هذه الرعاية حساب GitHub الخاص بك حق الوصول إلى النسخة الليلية من zurg.
- **حساب مزوّد Usenet**: عنوان الخادم، واسم المستخدم، وكلمة المرور، وعدد الاتصالات التي تسمح بها خطتك.
- **Plex Media Server على الجهاز نفسه الذي يعمل عليه zurg**، لأن Plex يقرأ الملفات من مجلدات zurg.

## 1. ثبّت zurg مع حساب Usenet الخاص بك {#1-install-zurg-with-your-usenet-account}

كل صفحة إعداد تبدأ بمُثبِّت من سطر واحد: [لينكس](../setup/linux.md)، [ويندوز](../setup/windows.md)، [macOS](../setup/macos.md) أو [Docker](../setup/docker.md). عندما يطلب منك `Choose one or more providers in priority order:`، اكتب `4` لخيار **Usenet (NZB)**. بعدها يطلب منك:

| يسأل | تكتب |
|---|---|
| `Usenet server host:` | خادم مزوّدك، مثل `news.example.com` |
| `Usenet username:` | اسم المستخدم الخاص بك في Usenet |
| `Usenet password` | كلمة المرور. تبقى مخفية أثناء الكتابة. |
| `Usenet port [563]:` | اضغط Enter. `563` هو المنفذ المشفّر. |
| `Usenet connections [8]:` | عدد الاتصالات التي تسمح بها خطتك. يقرأ zurg بهذا العدد، لذلك إذا كان منخفضاً يصبح التشغيل بطيئاً. |

لديك حساب debrid في zurg بالفعل؟ اكتب الاثنين، مثل `1,4` لـ Real-Debrid و Usenet. يصب الاثنان في مجلدي `movies` و `shows` نفسيهما.

عند بدء تشغيل zurg يتحقق من حساب Usenet الخاص بك. إذا تعذّر عليه تسجيل الدخول، يكتب السجل `Cannot reach the news server for nzb:` والسبب.

## 2. أضف NZB {#2-add-an-nzb}

1. افتح فيلمًا أو مسلسلًا على [DMM](https://debridmediamanager.com) ثم اضغط على تبويب **Usenet**.
2. اضغط على أيقونة الملف في نهاية الصف. ستحفظ ملف NZB باسم الإصدار.
3. انسخ الملف إلى مجلد `nzbs` داخل مجلد zurg. مع Docker يكون `nzbs` بجانب ملف compose.

سجل zurg يعرض السطر `Loaded NZB <name>: <n> files` ويظهر الإصدار تحت `movies` أو `shows`.

احتفظ بملفات NZB داخل `nzbs` مباشرة. يتجاهل zurg المجلدات الفرعية وملفات `.nzb.gz`. لمزيد من التفاصيل حول التسمية والإصدارات غير العادية: [إضافة ملفات NZB](usenet.md#3-add-nzb-files).

## 3. إضافة المجلدات في Plex {#3-add-the-folders-in-plex}

​أضِف مجلد `movies` في zurg إلى Plex كمكتبة **Movies**، ومجلد `shows` كمكتبة **TV Shows**، واجعل zurg يُبلغ Plex بالإصدارات الجديدة. يحتوي [مكتبة Real-Debrid في Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) على الخطوتين. الخطوات نفسها بالنسبة إلى Usenet.

## 4. دع Sonarr وRadarr يجلبانه (اختياري) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg يعمل كـ SABnzbd.** ترسل له Sonarr وRadarr ملف NZB وتستوردان الإصدار دون تنزيل أي شيء. راجع [Sonarr وRadarr مع Usenet](sonarr-radarr.md).
- **DMM هو المفهرس.** خدمة Newznab التابعة لـ DMM تبحث في Usenet لصالح Sonarr وRadarr وProwlarr باستخدام مفتاح DMM API الخاص بك. راجع [ما المفهرس الذي يجب أن أستخدمه في Sonarr وRadarr](../../dmm/sonarr-radarr-indexer.md).
- **أو يبحث zurg بنفسه.** عند إضافة مفتاح DMM API الخاص بك إلى إعدادات zurg، يجلب zurg ما تضغط **Want** عليه في DMM. راجع [قائمة المطلوبات في DMM](dmm-wanted.md).

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما الذي تفعله |
|---|---|
| سجل zurg: `Cannot reach the news server for nzb: ...` | لا يستطيع zurg تسجيل الدخول إلى مزوّدك. تحقّق من عنوان الخادم واسم المستخدم وكلمة المرور. المنفذ `563` يُستخدم مع TLS، والمنفذ `119` يُستخدم بدونه. |
| سجل zurg: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | قُرئ ملف NZB، لكن zurg لا يستطيع الوصول إلى مزوّدك لتشغيله. أصلِح الحساب كما في الصف أعلاه. |
| مزوّدك يرفض الاتصالات، مثل `502 Too many connections` | عدد الاتصالات في zurg أعلى من الذي يسمح به اشتراكك، أو أن تطبيقاً آخر يستخدم نفس تسجيل الدخول. اخفض قيمة `connections` في `config.yml` إلى عدد اشتراكك. |
| لا يظهر سطر `Loaded NZB` بعد نسخ ملف | الملف موجود في مجلد فرعي، أو ينتهي بـ `.nzb.gz`، أو ليس في مجلد `nzbs` الخاص بـ zurg. انقله مباشرةً إلى `nzbs`. |
| يظهر الإصدار باسم عشوائي، مثل سلسلة من الحروف والأرقام | يسمّي zurg الإصدار باسم ملف NZB الخاص به. أعد تسمية ملف `.nzb` إلى اسم الإصدار. تحفظه تبويبة Usenet في DMM بالاسم الصحيح. |
| يتقطّع التشغيل أو يُشغَّل جزء صامت | فُقدت أجزاء من الإصدار لدى مزوّدك. يعيد zurg بناءها عندما تحتوي المشاركة على ملفات إصلاح. يحل مزوّد ثانٍ معظم هذه الحالات: انظر [خادم أخبار ثانٍ](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex لا يجد شيئاً | تحقّق من وجود الإصدار في مجلد `movies` أو `shows` الخاص بـ zurg، ثم اضغط **Scan Library Files** في Plex. |

الجدول الكامل موجود في [Usenet مع zurg](usenet.md#troubleshooting). ما زلت عالقاً؟ اسأل في منتدى **zurg-support** على [Discord](https://discord.com/invite/7u4YjMThXP). يوضح [طلب المساعدة](../../guides/remote-help.md) ما الذي يجب ذكره.

## أسئلة {#questions}

### هل أحتاج إلى SABnzbd أو NZBGet؟ {#do-i-need-sabnzbd-or-nzbget}

لا. zurg يشغّل الإصدار مباشرةً من مزوّدك. أما بالنسبة إلى Sonarr وRadarr، فإن zurg يتصرّف كأنه SABnzbd نفسه.

### كم مساحة القرص التي يحتاجها؟ {#how-much-disk-does-it-need}

قليل جدًا. zurg يحتفظ بذاكرة مؤقتة صغيرة لأجزاء قُرئت مؤخرًا، حجمها 512 MB افتراضيًا. لا يخزّن أبدًا إصدارات كاملة.

### هل أحتاج إلى مفهرس؟ {#do-i-need-an-indexer}

ليس في البداية. تبويب **Usenet** في DMM يبحث عن ملفات NZB لأي فيلم أو مسلسل. ويعمل أيضاً أي فهرس Newznab خاص بك.

### هل يعمل مع Jellyfin أو Emby أو Infuse؟ {#does-it-work-in-jellyfin-emby-or-infuse}

نعم. الاثنان يقرآن نفس مجلدي `movies` و`shows`. أما إذا كنت تستخدم Jellyfin وحده، فقم بـ[إعداد إضافة zurg للـ NZB](usenet-jellyfin.md) دون استخدام نقطة تركيب.

### هل أستطيع المشاهدة من دون خادم Plex؟ {#can-i-watch-it-without-a-plex-server}

نعم، مع rex. يراه كل تطبيق Plex خادمَ Plex، وترسل zurg إليه مكتبة Usenet الخاصة بك. انظر [شاهد مكتبة debrid الخاصة بك في Plex على تلفازك](../../rex/debrid-plex-tv.md).
