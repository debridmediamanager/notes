# ما الذي تفعله كل قطعة {#what-each-piece-does}

إذا لم تكن الأسماء واضحة بما يكفي لمعرفة وظيفة كل منها، فإليك سطر واحد لكل منها. كل ما ليس مميزًا بعبارة **For sponsors** مجاني. ولمعرفة ما تحتاجه منها، استخدم [اختر إعدادك](choose-your-setup.md).

## المشاريع الثلاثة {#the-three-projects}

| الاسم | ماذا يفعل |
|---|---|
| [DMM](https://debridmediamanager.com) (Debrid Media Manager) | موقع لإيجاد الإصدارات وإضافتها إلى حسابك على debrid. كما يبحث في Usenet وEasynews |
| [zurg](../zurg/index.md) | يجمع كل حسابات debrid وUsenet في مكتبة واحدة. يقرأها Plex وJellyfin وEmby كمجلد، ويقرأها Infuse وKodi عبر WebDAV، ويصل إليها rex مباشرة. الإصدارات الحالية مخصصة للداعمين |
| [rex](../rex/index.md) | خادم وسائط لتطبيقات Plex لا يحتوي على ملفات خاصة به. يخبره zurg أو إضافة ما الموجود. مجاني للاستخدام الشخصي |

## المشاهدة مباشرةً من DMM {#watching-straight-from-dmm}

لا حاجة إلى خادم لأي من هذه.

| الاسم | ماذا تفعل |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | إضافة لـ Stremio تشغّل الإصدارات من حسابك في debrid أو Easynews. وتعمل أيضاً في Nuvio |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | تصفّح وابحث وشغّل من حسابك في debrid أو Easynews داخل Kodi |
| [DMM Mobile](https://debridmediamanager.com/mobile) | تطبيق DMM: الأفلام والمسلسلات الموجودة في حسابك في debrid، تُشغَّل على هاتف أو جهاز لوحي أو تلفزيون يعمل بنظام Android، أو على iPhone أو iPad عبر AltStore أو SideStore |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | زر في DMM يفتح ملفاً في مشغّلك الخاص، مثل VLC أو Infuse |

## تغذية rex {#feeding-rex}

| الاسم | ماذا يفعل |
|---|---|
| [rex-stremio](../rex/stremio.md) | يحوّل إضافات Stremio الخاصة بك إلى مكتبات rex، فتعمل في تطبيقات Plex |
| [rex addons](../rex/addons.md) | برامج صغيرة تمنح rex شيئاً يشغّله: فيديوهات منزلية، موسيقى، IPTV، أو أي شيء تكتبه بنفسك |
| [rex-live-sports](../rex/live-tv.md) | إضافة rex تضع قنوات الرياضة المباشرة ودليل البرامج ضمن Live TV في تطبيقات Plex |
| [rex-direct](../rex/any-source.md#rex-direct) | يمنح rex الخاص بك عنواناً آمناً خاصاً به، فتصل إليه تطبيقات Plex من خارج المنزل |
| [rex لأندرويد](../rex/android.md) | rex وإضافاته على هاتف Android أو جهاز TV box، دون الحاجة إلى حاسوب |
| [zurg+rex for Android](../zurg/guides/android.md) | خادم Plex على هاتفك: zurg وrex معاً على جهاز Android واحد، مع مكتبة debrid وUsenet الخاصة بك. للرعاة |

## داخل Jellyfin وEmby {#inside-jellyfin-and-emby}

| الاسم | ماذا يفعل |
|---|---|
| [إضافات Debrid](https://debridmediamanager.com/jellyfin) (RD zurg، AD zurg، TB zurg، PM zurg، OC zurg، DL zurg) | إضافة واحدة لكل مزود debrid: Real-Debrid وAllDebrid وTorBox وPremiumize وOffcloud وDebrid-Link. تظهر مكتبة debrid الخاصة بك في Jellyfin أو [Emby](https://debridmediamanager.com/emby) دون الحاجة إلى تطبيق zurg أو أي نقطة تركيب. للرعاة |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | إضافة Jellyfin تبث ملفات NZB عبر حساب Usenet الخاص بك. للرعاة |

## إضافة العناوين نيابةً عنك {#adding-titles-for-you}

| الاسم | ما الذي يفعله |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | أداة الجلب في zurg: تأخذ العناوين من قائمة المشاهدة في Plex أو من قائمة المطلوبات أو من Seerr، وتبحث عنها عبر Torznab وNewznab الخاصين بـ DMM، وتتابع كل عنوان حتى يصل. للرعاة فقط |
| [Wanted](../zurg/guides/dmm-wanted.md) | اضغط **Want** في DMM فيجلبه zurg الخاص بك، بما في ذلك الحلقات الجديدة. للرعاة فقط |
| [Seerr عبر DMM](../dmm/seerr.md) | طلبات العائلة في Seerr تذهب إلى قائمة المطلوبات الخاصة بك. للرعاة فقط |
| [Torznab](https://debridmediamanager.com/torznab) و[Newznab](https://debridmediamanager.com/newznab) | DMM كمفهرس لـ Sonarr وRadarr وProwlarr. للرعاة فقط |
| zurg كعميل تنزيل | يرد zurg على Sonarr وRadarr كأنه qBittorrent للـ[تورنت](../zurg/guides/sonarr-radarr-torrents.md) وكأنه SABnzbd للـ[Usenet](../zurg/guides/sonarr-radarr.md)، لذلك لست بحاجة إلى تشغيل أي منهما. للرعاة فقط |
| [إضافة zurg لـ Stremio](../zurg/guides/stremio.md) | تبحث في Usenet عندما تضغط تشغيل في Stremio وتبثه عبر zurg. للرعاة فقط |
| [`__magic__`](../zurg/guides/magic.md) | مجلد في zurg ترتبه بنفسك، أو تترك Sonarr وRadarr يرتبانه. للرعاة فقط |

## بقية DMM {#the-rest-of-dmm}

| الاسم | ما يفعله |
|---|---|
| [Usenet tab](usenet-for-beginners.md#where-dmm-fits) | يرسل إصدار Usenet إلى مكتبة Real-Debrid الخاصة بك، دون الحاجة إلى حساب Usenet. يحصل الرعاة على الأولوية ومخصص يومي أكبر |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | زر يظهر على الإصدارات الموجودة في TorBox الخاص بك وغير الموجودة في Real-Debrid: يرسل الإصدار من TorBox إلى Real-Debrid. سجّل الدخول إلى الحسابين لرؤيته |
| [Request board](https://debridmediamanager.com/requests) | اطلب إصدارًا لا يوجد لدى Real-Debrid. يقوم مستخدم آخر من DMM بنقله إلى مكتبتك. أكمل 10 طلبات واحصل على 7 أيام من مزايا رعاة DMM |
| [قوائم الهاش](https://debridmediamanager.com/hashlists) | شارك قائمة بالإصدارات حتى يتمكن الآخرون من إضافتها إلى حساباتهم |
| Browser extension | يضيف أزرار DMM إلى مواقع الأفلام والمسلسلات وبجوار روابط magnet. متوفرة لـ [Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm) و[Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/) و[Safari](../dmm/safari.md) |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | موقع الرعاية. ارعَ هناك، واربط اشتراكك في Patreon أو GitHub Sponsors، واحصل على مفتاح API الخاص بـ DMM. [ماذا تمنحك الرعاية](sponsorship.md) |

## المصطلحات التي ستراها في الأدلة {#words-youll-see-in-the-guides}

| الكلمة | ماذا تعني |
|---|---|
| إصدار | نسخة واحدة من فيلم أو حلقة أو موسم كما نشرها شخص ما. العنوان عادةً له إصدارات كثيرة بجودات مختلفة |
| مزود Debrid | خدمة مدفوعة تنزّل التورنتات نيابةً عنك وتتيح لك بثها: Real-Debrid وAllDebrid وTorBox وPremiumize وOffcloud وDebrid-Link |
| مخزّن مؤقتًا | المزود لديه الإصدار بالفعل، لذلك يعمل التشغيل فورًا |
| Usenet | مصدر آخر للحصول على الإصدارات. استخدم حساب Usenet الخاص بك، أو دع TorBox Pro أو Easynews يتولى الأمر، أو اطلب من DMM إرسال نتيجة إلى Real-Debrid |
| Easynews | خدمة Usenet مدفوعة لها بحث خاص بها وتشغّل الملفات مباشرةً عبر الويب |
| NZB | ملف صغير يحدد مكان إصدار Usenet، مثلما يفعل ملف التورنت مع التورنتات |
| خادم الأخبار | المكان الذي تُخزَّن فيه مشاركات Usenet. يبيعك مزود Usenet تسجيل دخول إليه، ويقرأ zurg الإصدارات منه |
| موقع فهرسة | موقع بحث عن الإصدارات. يستخدمه Sonarr وRadarr للعثور على المحتوى |
| Sonarr وRadarr وProwlarr | تطبيقات تجلب العناوين نيابةً عنك: Sonarr للمسلسلات وRadarr للأفلام. يحتفظ Prowlarr بمواقع الفهرسة الخاصة بهما في مكان واحد |
| Seerr | موقع طلبات للعائلة والأصدقاء. يعمل Overseerr وJellyseerr بالطريقة نفسها |
| Stremio وNuvio وKodi | تطبيقات مشغّلات وسائط. الإضافات تزودها بما تشغّله. يقبل Nuvio إضافات Stremio |
| مفتاح DMM API | مفتاح خاص بالراعي من gatekeeper. الصقه حيث يطلبه الدليل، واحتفظ به سرًا كما تحتفظ بكلمة المرور |
| البنية الليلية | أحدث نسخة من zurg أو rex، تُصنع كل ليلة. البنى الليلية الخاصة بـ zurg مخصصة للرعاة |
| WebDAV | طريقة لمشاركة الملفات عبر الويب. يستطيع Infuse وKodi وكثير من مشغّلات التلفاز فتحها |
| التركيب | يجعل مجلد zurg يبدو كقرص محلي، حتى يتمكن Plex أو Jellyfin أو Emby من مسحه |
| rclone | الأداة التي يستخدمها zurg لإنشاء التركيب. يحضّرها إعداد zurg لك |
| `.strm` | ملف صغير يحمل رابطًا بدلًا من الفيديو، لمشغّلات مثل Kodi |
| المصدر | أي شيء يخبر rex بما لديه ويقدم الملفات: zurg أو rex-stremio أو إضافة |
| الربط | وضع rex على حساب Plex، حتى يتمكن من عرض العناوين والملصقات وتجد تطبيقات Plex الخادم |
| Plex Media Server مقابل تطبيقات Plex | الخادم يحتفظ بمكتبتك. التطبيقات على التلفاز والهاتف تشغّلها. يحل rex محل الخادم، لا محل التطبيقات |

## كيف تتصل الأجزاء ببعضها {#how-the-pieces-connect}

1. **اكتشف:** يبحث DMM في التورنتات وUsenet. تضيف الإصدار بنفسك، أو تتولى Wanted وSeerr وSonarr وRadarr إضافته عنك.
2. **خزّن:** يبقى الإصدار في حسابك لدى خدمة debrid أو لدى مزوّد Usenet الخاص بك. لا يُنزَّل أي شيء على جهازك.
3. **شغّل دون خادم:** يشغّل DMM Cast وإضافة Kodi وDMM Mobile وDMM Watch المحتوى مباشرة من هناك.
4. **أو ابنِ مكتبة:** يحوّل zurg كل ما في حساباتك إلى مكتبة واحدة. تقرأها Plex وJellyfin وEmby كمجلد، ويعرضها rex في كل تطبيقات Plex.
