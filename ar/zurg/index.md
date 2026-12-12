# zurg

zurg تضع حساباتك على debrid ومكتبة Usenet في مجلد افتراضي واحد. لا تخزّن أي فيديو محليًا. لا يُجلب أي شيء إلا عندما يطلبه المشغّل. ملف remux بحجم 60 GB لا يستهلك 60 GB من مساحة القرص المحلي.

أربع طرق عرض للمكتبة نفسها:

| نقطة النهاية | للاستخدام مع |
|---|---|
| `/dav/` | WebDAV، وهو ما يركّبه rclone |
| `/http/` | متصفّح المجلدات بصيغة HTML |
| `/infuse/` | نسخة WebDAV مُعدّلة لتتوافق مع خصائص Infuse |
| `/strm/` | روابط موقّعة داخل ملفات `.strm`، للمشغّلات التي تفضّل رابطًا بدلًا من التركيب |

[قارن zurg مع Decypharr وNzbDav وAltMount وWarpbox](compare.md) من حيث الإصلاح، وأداء قراءة Usenet، ودعم المزوّدين.

## الإعداد {#setup}

[اختر إعداد التشغيل الخاص بك](../guides/choose-your-setup.md) يقارن بين التشغيل والمزودين وطريقة الحصول على المحتوى. بمجرد أن تختار المسار المناسب، ثبّت zurg على جهازك المضيف.

- [لينكس](setup/linux.md) — FUSE 3 وبدء التشغيل التلقائي عبر systemd
- [Docker](setup/docker.md) — مضيف Linux مع تركيب مرئي للمضيف
- [macOS](setup/macos.md) — macFUSE وبدء التشغيل التلقائي عبر launchd
- [ويندوز](setup/windows.md) — WinFsp ومهمة بحرف محرك الأقراص

## المزوّدون {#providers}

وجّه zurg إلى حساب. كل صفحة تشرح بيانات الاعتماد وإدخال `config.yml`. الأمثلة تستخدم Docker. التثبيت الثنائي يستخدم إدخال الإعداد نفسه. انظر [الإعداد](setup/index.md) للأوامر.

| الصفحة | ما الذي يميزها |
|---|---|
| [Real-Debrid](providers/realdebrid.md) | اختيار الملفات واحدًا واحدًا، و`__downloads__`، واختيار مضيف CDN، ورمز `.strm` منفصل |
| [TorBox](providers/torbox.md) | طلب واحد لكل تحديث للمكتبة، وسقف للفتحات النشطة بدلًا من سقف عرض النطاق الترددي |
| [AllDebrid](providers/alldebrid.md) | قوائم الملفات تأتي من نقطة نهاية خاصة بها، لذلك يكتمل المسح الأول تدريجيًا |
| [Premiumize](providers/premiumize.md) | التحويلات المكتملة إضافة إلى ملفات السحابة المتبقية، مع بقاء مجلداتها سليمة |
| [Debrid-Link](providers/debridlink.md) | قائمة السيدبوكس تحتوي على كل الملفات، ولا يوجد فحص للتخزين المؤقت |
| [Offcloud](providers/offcloud.md) | الأحجام تُتحقق من خادم التوصيل، ومسارات المجلدات تأتي من البيانات الوصفية المخزنة مؤقتًا |
| [Usenet](providers/usenet.md) | النوع `nzb` كإدخال لمزود. لا يوجد رمز، بل مجلد مراقبة بدلًا منه |
| [حدود TorBox](providers/torbox-limits.md) | الأرقام المقاسة وراء تقييد TorBox، وكيف يضبط zurg سرعته وفقها |
| [خادم أخبار TorBox](providers/torbox-news-server.md) · [خادم أخبار ElfHosted](providers/elfhosted-news-server.md) | ما هي حسابات Usenet المرفقة، كما تظهر على الشبكة |

تحتوي [الصفحة المشتركة](providers/index.md) على الطرق الثلاث لإضافة حساب في Docker، والقواعد التي يفرضها محمّل الإعدادات.

## الأدلة {#guides}

اعمل مع المكتبة.

- [Usenet](guides/usenet.md) — الـ backend من نوع `nzb` من البداية للنهاية: حسابات الأخبار، وNZB، والـ mount، وPlex
- [Sonarr و Radarr لـ Usenet](guides/sonarr-radarr.md) — الـ \*arrs تبحث، وzurg يرد عليها كأنه SABnzbd، فتكون عمليات الاستيراد مجرد إعادة تسمية وليس تنزيلاً
- [Sonarr و Radarr للتورنتات](guides/sonarr-radarr-torrents.md) — الشيء نفسه، لكن مع zurg يرد كأنه qBittorrent؛ وProwlarr كذلك
- [يبحث zurg عن Sonarr و Radarr](guides/sonarr-radarr-fetch.md). يحتفظ Radarr وSonarr بالقائمة، ويجد zurg الإصدار ويضعه في مكانه. لا يوجد indexers ولا download client في أي منهما.
- [`__magic__`](guides/magic.md) — المجلد الوحيد الذي يُحفظ تخطيطه، ولذلك فهو لك لترتيبه، مع تصنيف مكتبتك حسب العنوان لـ Kodi وPlex
- [إعادة التسمية](guides/renaming.md) — أعد تسمية إصدار أو ملف في أي مكان من المكتبة. يُرفض النقل، والصفحة توضح السبب
- [Plex](guides/plex.md) — ما الذي يفعله zurg برمز Plex، وما الذي يتعمد عدم فعله
- [Jellyfin](guides/jellyfin.md) — الشيء نفسه، لكن مع Jellyfin
- [rex مع zurg](../rex/with-zurg.md) — خادم وسائط لتطبيقات Plex لا يملك أي ملفات، ويملؤه zurg من حساب debrid الخاص بك. المزيد في [rex](../rex/index.md)
- [إضافة Stremio](guides/stremio.md) — Stremio يبحث في الـ indexers الخاصة بك، ويشغّل مباشرة من الـ backend الخاص بـ Usenet
- [قائمة المشاهدة وSeerr](guides/acquisition.md) يجلب ما تطلبه عبر الـ indexers الخاصة بك
- [قائمة مشاهدة Plex](guides/plex-watchlist.md) هو الجانب الخاص بـ Plex من ذلك
- [قائمة المطلوبات في DMM](guides/dmm-wanted.md) يجلب ما تضغط عليه Want في DMM، دون أي إعداد إضافي
- [المكتبات المحلية](guides/local-libraries.md) يشغّل قائمة مشتركة من الإصدارات عبر حسابك الخاص
- [Android و Google TV](guides/android.md) يشغّل المكتبة كاملة على هاتف أو جهاز TV box

## الترحيل {#migrating}

ابدأ من مكتبة موجودة وانقلها إلى zurg دون إعادة تنزيل ولا إعادة فحص.

- [من AltMount](migrate/altmount.md)
- [من decypharr](migrate/decypharr.md)
- [من InfiniDysk](migrate/infinidysk.md)
- [من nzbdav](migrate/nzbdav.md)
- [من streamnzb](migrate/streamnzb.md)

## المرجع {#reference}

- [الإعدادات](reference/config.md) — كل خيار موجود في `config.yml`
- [سطر الأوامر](reference/cli.md) يسرد كل أمر وكل علامة يقبلها البرنامج
- [الهوية الصادرة](reference/outbound-identity.md) يوضح ما الذي يخبر به zurg الخدمات التي يتصل بها عن نفسه
- [خادم MCP](reference/mcp.md) يتيح لوكيل ذكاء اصطناعي التحكم في zurg عبر Model Context Protocol
- [الوسوم](reference/tags.md) — ما الذي يُطبَّق على التورنت، ولماذا
- [سجل التغييرات](reference/changelog.md) — ما الذي تغيّر ومتى

## الداخليات {#internals}

كيف بُنيَ zurg، وما الأرقام التي قِيس بها، والملاحظات التصميمية وراء الأجزاء الصعبة.

- [البنية](internals/architecture.md) — شكل النظام ككل، والثوابت التي يسهل كسرها
- [خط الأساس للخدمات الوسيطة](internals/debrid-baseline.md) — تكلفة zurg وسرعة إحساسه عبر RD وAD وTorBox
- [دورة حياة التورنت](internals/torrent-lifecycle.md) — ما تُبلغ عنه كل حساب فعلاً أثناء عملية التنزيل، مقاساً مباشرةً
- [عقد عميل SABnzbd](internals/sabnzbd-client-contract.md) — الصيغ الدقيقة التي يتوقعها Sonarr وRadarr
- [تنظيف المهملات في Plex](internals/plex-trash-sweep.md) · [تراجع مهلة البث](internals/stream-timeout-regression.md) · [تهيئة الدلائل: واجهة وتجربة المستخدم](internals/uiux.md)
- [اختبار E2E](internals/e2e-test.md) · [ملاحظات واجهة Real-Debrid البرمجية](internals/realdebrid-behavior.md)
- [عقد عميل qBittorrent](internals/qbittorrent-client-contract.md) · [الذاكرات المؤقتة الدائمة](internals/persistent-caches.md)
- [التسمية](internals/naming.md) · [رفض نقل rclone](internals/rclone-move-refusal.md)

---

يتوفر zurg للرُعاة: [إصدارات GitHub](https://github.com/debridmediamanager/zurg/releases)
· [الرعاية](https://gatekeeper.debridmediamanager.com/) · [Discord](https://discord.com/invite/7u4YjMThXP)
