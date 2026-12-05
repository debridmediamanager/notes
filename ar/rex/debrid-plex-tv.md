# كيف أشاهد مكتبة debrid الخاصة بي في Plex على التلفزيون دون أن يحتفظ خادم Plex بالملفات؟ {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

**rex** استخدم. هو خادم وسائط لا يملك أي ملفات. يرى تطبيق Plex على تلفازك أو هاتفك أو حاسوبك rex كخادم Plex آخر، مع الملصقات والمواسم و Continue Watching. يُخبر **المصدر** rex بما في مكتبتك ويقدّم كل ملف. يبثّ rex ذلك الملف من المصدر عندما تضغط على التشغيل. لا يُخزَّن شيء على جهاز rex ولا يوجد قرص تقوم بتركيبه. rex مجاني للاستخدام الشخصي.

بالنسبة إلى مكتبة debrid يكون المصدر عادةً **zurg**. يقرأ zurg مكتبتك على Real-Debrid أو TorBox أو AllDebrid أو Premiumize أو Debrid-Link أو Offcloud أو Usenet ويرسلها إلى rex. يأتي البرنامج الليلي في zurg الذي يقوم بهذا مع [رعاية DMM](../guides/sponsorship.md). zurg ليس المصدر الوحيد: يقبل rex [أي تطبيق يتحدث واجهة برمجة التغذية الخاصة به](any-source.md)، و[rex-stremio](stremio.md) يملؤه من إضافات Stremio مجانًا.

![zurg يسجّل نفسه لدى rex ويرسل إليه المكتبة. تطبيقات Plex تشغّل عبر rex، الذي يقرأ كل ملف من zurg](../assets/rex/how-it-fits.svg)

## ما تحتاجه {#what-you-need}

| ما تحتاجه | السبب |
|---|---|
| جهاز يعمل باستمرار: Linux أو macOS أو Windows بمعالج 64 بت | يعمل rex وzurg عليه. تلفازك يشغّل تطبيق Plex فقط |
| 1 GB من ذاكرة الوصول العشوائي (RAM) | لا يحتفظ rex بأي ملفات وسائط. تُخزَّن مكتبته في ملف قاعدة بيانات واحد، `rex.db` |
| حساب debrid أو مزوّد Usenet | هناك تُحفظ أفلامك ومسلسلاتك |
| [اشتراك رعاية](https://gatekeeper.debridmediamanager.com/) | لتحديث zurg الليلي. rex نفسه مجاني |
| حساب Plex جديد ومجاني، يُنشأ خصيصًا لـ rex | يحصل rex على العناوين والملصقات من Plex بمجرد أن يكون على حساب. ثم تشاركه من هناك مع حسابك الخاص |
| تطبيق Plex على تلفازك | جرى تشغيل rex على Plex لـ Apple TV. لم تُختبر بعد تطبيقات Plex لـ Android TV وGoogle TV وRoku وتطبيقات التلفزيونات الذكية. راجع [أي تطبيقات Plex تعمل؟](faq.md#which-plex-apps-work) |

ليس لديك حاسوب؟ [rex لنظام Android](android.md) يشغّل rex على جهاز Android TV أو Google TV أو Fire TV مجانًا. للرعاة، يربط zurg+rex، وهو خادم Plex على هاتفك، مكتبة debrid وUsenet الخاصة بك بـ rex أيضًا: راجع [zurg+rex لنظام Android](../zurg/guides/android.md).

## كيفية الإعداد {#how-to-set-it-up}

[rex مع zurg](with-zurg.md) يرشدك خطوة بخطوة، مع ما يجب أن تراه بعد كل خطوة. باختصار:

1. **ثبّت zurg** وأضف إليه حساب debrid الخاص بك. [الخطوة 1](with-zurg.md#step-1-install-zurg).
2. **ثبّت rex** على الجهاز نفسه أو على جهاز آخر في شبكتك. [الخطوة 2](with-zurg.md#step-2-install-rex).
3. **أضف rex إلى حساب Plex جديد** وشاركه مع حسابك. [الخطوة 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **وجّه zurg إلى rex** بسطر واحد في ملف إعدادات zurg، وهو `rex_url`. يرسل zurg إلى rex مكتبته وكل تغيير يحدث بعد ذلك. [الخطوة 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **افتح تطبيق Plex على التلفاز.** سيظهر rex بجانب خوادمك الأخرى مع **Movies** و**TV Shows**. [الخطوة 5](with-zurg.md#step-5-watch-something).

تفضّل الحاويات على Linux؟ [شغّل rex في Docker](with-zurg.md#run-rex-in-docker) يحقق الشيء نفسه.

## ما الذي يجب أن تراه {#what-you-should-see}

بعد الخطوة 4، يُظهر سجل rex وصول zurg وظهور اسم كل عنوان:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

تعني الحالة `held` أن zurg لم يقرأ تفاصيل هذا الملف بعد، وسيرسلها بعد لحظات قليلة. تمتلئ المكتبة الكبيرة على مدى عدة ساعات، ويظهر كل عنوان فور وصوله. وأي شيء تضيفه لاحقاً إلى حسابك في debrid، سواء من [DMM](../dmm/index.md) أو من أي مكان آخر، يظهر تلقائياً.

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما الذي تفعله |
|---|---|
| تظهر العناوين أسماء الملفات بدون ملصقات | rex ليس على حساب Plex بعد. نفّذ [الخطوة 3](with-zurg.md#step-3-add-it-to-a-plex-account). العناوين التي أُرسلت بالفعل تأخذ أسماءها بمجرد وصول الربط. |
| سجل rex يقول `held ... no media_info yet` والمكتبة تبقى فارغة | zurg ما زال يقرأ مكتبتك. انتظر حتى ينتهي. |
| سجل rex يقول `waiting for a claim` | نفّذ [الخطوة 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex لا يسجّل أبدًا `SOURCES zurg registered` | zurg ليس لديه `rex_url`، أو فيه خطأ إملائي، أو zurg قديم. راجع [الخطوة 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex غير موجود في تطبيق Plex على التلفاز | يجب أن يكون التلفاز على نفس شبكة المنزل المحلية التي يعمل عليها rex، وأن يكون مسجّل الدخول إلى الحساب الذي تُشارَك معه rex. راجع [الخطوة 5](with-zurg.md#step-5-watch-something). |

[عند حدوث مشكلة](with-zurg.md#when-something-is-wrong) في صفحة rex مع zurg تجد القائمة الكاملة. لا تزال عالقًا؟ اسأل في المنتدى **rex-support** على [Discord](https://discord.com/invite/7u4YjMThXP). صفحة [طلب المساعدة](../guides/remote-help.md) توضح ما يجب تضمينه.

## أسئلة {#questions}

### هل ما زلت أحتاج إلى Plex Media Server؟ {#do-i-still-need-plex-media-server}

لا، يحلّ rex محلّه في هذه المكتبة. يمكنك الإبقاء على Plex Media Server للملفات المحلية وتشغيل الاثنين معاً: راجع [الانتقال من Plex إلى rex](from-plex.md).

### هل أحتاج إلى rclone أو قرص مثبّت؟ {#do-i-need-rclone-or-a-mounted-drive}

لا، rex يقرأ كل ملف من zurg عبر شبكتك. فقط Plex Media Server يحتاج إلى تركيب مجلد zurg.

### هل أحتاج إلى Plex Pass؟ {#do-i-need-plex-pass}

لا. التشغيل خارج المنزل وتحويل الفيديو يعملان مع الحسابات المجانية. انظر [هل أحتاج إلى Plex Pass؟](faq.md#do-i-need-plex-pass)

### هل يشغّل 4K وHDR وDolby Vision؟ {#does-it-play-4k-hdr-and-dolby-vision}

نعم. يسلّم rex الملف للتطبيق كما هو. وإذا تعذّر على التلفاز تشغيله، يحوّله rex إذا كان FFmpeg مُعدًّا. راجع [الأسئلة الشائعة](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### هل يعمل مع Usenet؟ {#does-it-work-with-usenet}

نعم، عن طريق zurg. أعدّ zurg لاستخدام Usenet باتباع [بث Usenet في Plex](../zurg/guides/usenet-plex.md) ووجّهه إلى rex بالطريقة نفسها.

### هل هذا آمن لحساب Plex الخاص بي؟ {#is-it-safe-for-my-plex-account}

rex ليس من تطوير Plex. سجّله على حساب Plex مجاني جديد وشاركه مع حسابك الخاص، كما تذكر الخطوة 3. انظر [هل حساب Plex الخاص بي معرّض للخطر؟](faq.md#is-my-plex-account-at-risk)
