# Real-Debrid في Plex، مع rclone أو بدونه {#real-debrid-in-plex-with-or-without-rclone}

**هل تحتفظ بـ Plex Media Server؟** استخدم zurg وrclone. تظهر مكتبة Real-Debrid لديك كمجلدين، `movies` و`shows`. أضفهما إلى جانب مجلداتك المحلية في Plex. تُبث الملفات من Real-Debrid عند تشغيلها. يدعم [الإصدار العام المجاني](../zurg/guides/mount-real-debrid.md) هذا الإعداد. تستخدم الخطوات أدناه الإصدار الليلي للراعي، الذي يتضمن rclone.

**تريد تطبيقات Plex دون rclone؟** [شغّل rex مع zurg](../rex/with-zurg.md). يتصل تطبيق Plex بـ rex لهذه المكتبة. يمكنك الاحتفاظ بـ Plex Media Server لملفاتك المحلية. rex مجاني للاستخدام الشخصي، ويأخذ المكتبة من [أي مصدر متوافق](../rex/any-source.md). يتطلب استخدام zurg كمصدر وصولاً للراعي.

**لا يوجد كمبيوتر منفصل؟** يمكن تشغيل [zurg+rex لنظام Android](../zurg/guides/android.md) على جهاز Android متوافق. يجب أن يبقى قيد التشغيل أثناء المشاهدة. راجع [متطلبات إعداد التلفاز والمشغل](../rex/debrid-plex-tv.md) قبل اختيار الأجهزة.

هل تنقل مكتبة موجودة؟ [اختبرها بجانب plex_debrid](plex-debrid-migration.md). إن كنت تستخدم Pi وShield، [تحقق من الجهاز الذي يستضيف Plex](raspberry-pi-shield.md).

## ما تحتاجه {#what-you-need}

- **اشتراك رعاية.** النسخة الليلية من zurg متاحة للرعاة فقط. سجّل رعايتك على [gatekeeper](https://gatekeeper.debridmediamanager.com/) وسيمنح حساب GitHub الخاص بك صلاحية الوصول إلى التنزيل. [ما الذي يمنحه اشتراك الرعاية](sponsorship.md) يشرح لك الباقي.
- **حساب Real-Debrid مميز** و**رمز API** الخاص به: [رمز API الخاص بـ Real-Debrid](real-debrid-api-token.md) يوضح مكان العثور عليه.
- **خادم Plex على نفس الجهاز الذي يعمل عليه zurg.** يقرأ Plex الملفات من مجلدات zurg، لذا يجب أن يتمكن من رؤيتها. بعد ذلك يمكن لأي تطبيق Plex أن يعرض المحتوى.
- **جهاز يبقى مفتوحًا دائمًا**: Windows 10 أو 11، أو Linux، أو Mac، أو جهاز Linux يعمل عليه Docker.

## 1. تثبيت zurg {#1-install-zurg}

كل صفحة إعداد تبدأ بمثبّت من سطر واحد. عندما تظهر الرسالة `Choose one or more providers in priority order:`، اكتب `1` لـ Real-Debrid، ثم الصق الرمز المميز (token) الخاص بك.

| جهازك | التثبيت باستخدام | تظهر مكتبتك في |
|---|---|---|
| Windows | [zurg على Windows](../zurg/setup/windows.md) | `Z:\movies` و `Z:\shows` |
| Linux | [zurg على Linux](../zurg/setup/linux.md) | `/mnt/zurg/movies` و `/mnt/zurg/shows` |
| Mac | [zurg على macOS](../zurg/setup/macos.md) | `/Volumes/Zurg/movies` و `/Volumes/Zurg/shows` |
| Linux مع Docker | [ملف Docker Compose واحد](../zurg/guides/docker-compose.md)، الذي يشغّل Plex Media Server جنبًا إلى جنب مع zurg | `/zurg_mnt/zurg/movies` و `/zurg_mnt/zurg/shows` |

ينتهي المثبّت بتشغيل `zurg doctor`، وهو قائمة من أسطر `PASS`.

## 2. التحقق من المجلدات {#2-check-the-folders}

افتح مجلد zurg أو القرص الخاص به. يفترض أن ترى `movies` و`shows` و`__all__` و`__downloads__` و`__unplayable__` و`version.txt`.

تقرأ أول مرة تشغيل مكتبة Real-Debrid الكاملة الخاصة بحسابك. وحتى ينتهي ذلك تبقى المجلدات فارغة. للتحقق، افتح `http://localhost:9999/ready` في المتصفح: سيظهر فيه `ready` بمجرد اكتمال تحميل مكتبتك.

## 3. إضافة المجلدات في Plex {#3-add-the-folders-in-plex}

في Plex Web، اضغط على **Add Library**، الزر الموجود بجانب اسم السيرفر في الشريط الجانبي:

1. اختر **Movies** واضغط على **Next**.
2. اضغط على **Browse for media folder** واختر مجلد `movies` الخاص بـ zurg من الجدول أعلاه، مثل `Z:\movies` على Windows.
3. اضغط على **Add Library**.

كرر نفس الخطوات مع **TV Shows** ومجلد `shows`. بعدها يفحص Plex المجلدين ويملأ الملصقات والعناوين تلقائياً.

## 4. جعل zurg يُخبر Plex بالأشياء الجديدة {#4-let-zurg-tell-plex-about-new-things}

بلكس لا ينتبه عندما يُضاف شيء جديد إلى حسابك على Real-Debrid. يستطيع zurg إبلاغه بذلك. افتح لوحة تحكم zurg على `http://localhost:9999/config/`، ثم انتقل إلى **Media Server Integration** واضغط **Login with Plex**. سجّل الدخول إلى Plex واختر السيرفر الخاص بك.

![قسم Media Server Integration في لوحة تحكم zurg، مع زر Login with Plex](../assets/real-debrid-plex/01-zurg-login-with-plex.webp)

من تلك اللحظة يطلب zurg من Plex فحص كل مجلد يتغيّر. كما يوقف بعض إعدادات Plex الخطرة على مكتبة مبثوثة، مثل **Empty trash automatically after every scan**: [إعدادات Plex الموصى بها](../zurg/guides/plex.md#recommended-plex-settings) يسرد هذه الإعدادات.

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما الذي تفعله |
|---|---|
| لا تجد Plex شيئاً، أو مجلدات zurg فارغة | لا يزال zurg يقرأ حسابك. انتظر حتى تقول `http://localhost:9999/ready` كلمة `ready`، ثم أعد المسح في Plex. |
| على Windows لا يوجد محرك `Z:`، أو لا يجد Plex المسار `Z:\movies` | ينتمي `Z:` إلى جلسة سطح مكتب Windows الخاصة بك، ويبدأ مثبّت zurg تشغيل zurg هناك عند تسجيل الدخول. ولا ترى PowerShell المفتوحة بصلاحيات المسؤول هذا المحرك أيضاً. يغطي [عند وجود خطأ على Windows](../zurg/setup/windows.md#when-something-is-wrong) كل حالة على حدة. |
| على Linux، يرى Plex مجلداً فارغاً أو لا يستطيع فتحه، ويقول `./zurg doctor` الرسالة `user_allow_other is not enabled in /etc/fuse.conf; the mount will be visible only to the zurg service user` | يعمل Plex بمستخدم مختلف عن مستخدم zurg. اسمح للمستخدمين الآخرين بالوصول عبر <code>echo user_allow_other &#124; sudo tee -a /etc/fuse.conf</code>، ثم شغّل `./zurg service restart` داخل مجلد zurg. |
| في Docker، تصبح مكتبات Plex فارغة بعد إعادة تشغيل zurg، ويقول `docker exec plex ls /zurg_mnt/zurg` الرسالة `Transport endpoint is not connected` | امنح حاوية Plex مجلد zurg باستخدام `rslave`: `/zurg_mnt:/zurg_mnt:rslave`. يحتوي [ملف Docker Compose واحد](../zurg/guides/docker-compose.md) على هذا الإعداد. |
| تظهر أشياء جديدة في مجلدات zurg لكنها لا تظهر في Plex | نفّذ الخطوة 4. وحتى ذلك الحين، اضغط **Scan Library Files** على المكتبة في Plex. |
| يقول zurg الرسالة `bad_token` | رمز Real-Debrid غير صحيح أو مقطوع. يحتوي [رمز واجهة برمجة تطبيقات Real-Debrid الخاص بك](real-debrid-api-token.md#when-something-is-wrong) على الحل. |
| يمتلئ القرص لديك | يحتفظ zurg بنسخة مما تشغّله، حتى 20G افتراضياً. حدّد ذلك كما يوضح [الحفاظ على صغر الذاكرة المؤقتة](../zurg/setup/windows.md#keeping-the-cache-small) (Windows) أو [القرص الذي تستخدمه نقطة التركيب](../zurg/setup/linux.md#disk-the-mount-uses) (Linux). |

ما زلت عالقاً؟ اسأل في منتدى **zurg-support** على [Discord](https://discord.com/invite/7u4YjMThXP). يوضح [طلب المساعدة](remote-help.md) ما يجب أن تضمّنه.

## أسئلة {#questions}

### هل يوجد دليل لإعداد DMM و zurg و rclone للبث في Plex؟ {#is-there-a-guide-to-set-up-dmm-zurg-and-rclone-to-stream-in-plex}

هذه الصفحة. أنت لا تقوم بإعداد rclone بنفسك: مثبّت zurg يقوم بتنزيله، وzurg يشغّله. DMM هو المكان الذي تجد فيه الإصدارات وتضيفها إلى حسابك على Real-Debrid ([ما هو DMM وكيفية استخدامه](../dmm/index.md)). ثم يعرضها zurg في مجلداته، ويلتقطها Plex.

### هل تُحمَّل الأفلام على جهاز الكمبيوتر الخاص بي؟ {#do-the-movies-download-to-my-computer}

لا. يقرأ Plex كل ملف من Real-Debrid عبر zurg عند الضغط على تشغيل. يحتفظ zurg بذاكرة مؤقتة (cache) لما تم تشغيله، ويمكن أن تكبر هذه الذاكرة كثيرًا: انظر إلى صف القرص في الجدول أعلاه.

### هل يمكنني تخطي Plex Media Server؟ {#can-i-skip-plex-media-server}

نعم، مع rex. [rex مع zurg](../rex/with-zurg.md) يعرض مكتبة zurg الخاصة بك داخل تطبيقات Plex، من دون الحاجة إلى Plex Media Server ومن دون أي نقطة تركيب. ويمكنك أيضاً تشغيل الاثنين معاً: [ملف Docker Compose واحد](../zurg/guides/docker-compose.md) يشغّل zurg وPlex Media Server وrex على جهاز واحد.

### هل يعمل مع TorBox أو Usenet أيضًا؟ {#does-it-work-with-torbox-or-usenet-too}

نعم. يقدّم مثبّت zurg أيضاً TorBox وAllDebrid وPremiumize وDebrid-Link وOffcloud وUsenet، ويضعها كلها في المجلدين نفسيهما `movies` و`shows`. تتوفر صفحة لكل مزوّد في [مزوّدو الخدمة](../zurg/providers/index.md). أما بالنسبة إلى Usenet فراجع [Stream Usenet in Plex](../zurg/guides/usenet-plex.md).

### هل هناك طريقة مجانية؟ {#is-there-a-free-way}

نعم، مع Real-Debrid. نسخة zurg العامة مجانية، و[تركّب Real-Debrid كقرص](../zurg/guides/mount-real-debrid.md) يقرأه Plex بالطريقة نفسها.
