# ما أفضل طريقة لاستخدام TorBox مع Jellyfin؟ {#whats-the-best-way-to-use-torbox-with-jellyfin}

استخدم **zurg**. يعرض لك مكتبة TorBox الخاصة بك كمجلد يحتوي على `movies` و`shows`. أضف هذين المجلدين إلى Jellyfin كمكتبتين. عندها يصبح كل ما في حساب TorBox متاحًا للتشغيل في كل تطبيقات Jellyfin. يتم البث من TorBox عند الضغط على تشغيل، ولا يُنزَّل أي شيء مسبقًا. كما يُخبر zurg برنامج Jellyfin بوصول أي محتوى جديد، فلا تحتاج إلى إجراء مسح يدوي أبدًا.

هل تستخدم Jellyfin فقط؟ إضافة **TB zurg** تضع مكتبة TorBox الخاصة بك مباشرة داخل Jellyfin، دون الحاجة إلى مجلد أو تشغيل zurg بجانبه.

يأتي الاثنان مع [رعاية DMM](../../guides/sponsorship.md). TorBox موجود في البنيات الليلية لـ zurg وليس في البنية العامة المجانية. تُثبَّت الإضافة من DMM. ويحتاج الاثنان إلى خطة TorBox مدفوعة، لأن الخطة المجانية لـ TorBox لا تتيح الوصول إلى الواجهة البرمجية (API).

**تبحث عن عنوان لم تضفه بعد؟** تعرض الإضافة مكتبة TorBox الخاصة بك. للعثور على إصدار جديد، ابحث في [DMM](../../dmm/torbox.md)، واختر **Instant TB** على إصدار مخزّن مؤقتًا، ثم تأكد من ظهوره في TorBox. بعد ذلك، شغّل **Sync TorBox library** في Jellyfin أو انتظر المزامنة التالية. ومع مجلد مركّب، يستطيع zurg إخبار Jellyfin بتغيّر المجلد.

| | مجلد zurg | إضافة TB zurg |
|---|---|---|
| ما يعمل | zurg بجانب Jellyfin | Jellyfin فقط |
| تستطيع التطبيقات الأخرى قراءة المكتبة (Plex وInfuse وSonarr وRadarr) | نعم | لا |
| تصل تنزيلات TorBox الجديدة إلى Jellyfin | يُخبر zurg Jellyfin فورًا | في المزامنة التالية، كل ست ساعات |
| يحتاج إلى | Jellyfin على الجهاز نفسه الذي يعمل عليه zurg | Jellyfin 12 |

## الطريقة 1: مجلد zurg {#way-1-zurgs-folder}

### ما تحتاجه {#what-you-need}

- **رعاية.** ارعَ عبر [gatekeeper](https://gatekeeper.debridmediamanager.com/). تمنح الرعاية حساب GitHub الخاص بك إمكانية الوصول إلى النسخة الليلية من zurg.
- **خطة TorBox مدفوعة** ومفتاح API الخاص بها من [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin على الجهاز نفسه الذي يعمل عليه zurg**، لأن Jellyfin يقرأ الملفات من مجلد zurg.

### 1. تثبيت zurg {#1-install-zurg}

كل صفحة إعداد تبدأ بمُثبِّت من سطر واحد. عندما تسألك `Choose one or more providers in priority order:` اكتب `2` لاختيار TorBox، ثم الصق مفتاح API الخاص بك.

| جهازك | التثبيت باستخدام | تظهر مكتبتك في |
|---|---|---|
| Linux | [zurg على Linux](../setup/linux.md) | `/mnt/zurg/movies` و `/mnt/zurg/shows` |
| Windows | [zurg على Windows](../setup/windows.md) | `Z:\movies` و `Z:\shows` |
| Mac | [zurg على macOS](../setup/macos.md) | `/Volumes/Zurg/movies` و `/Volumes/Zurg/shows` |
| Linux مع Docker | [zurg في Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` و `/zurg_mnt/zurg/shows` |

افتح `http://localhost:9999/ready` في المتصفح. ستظهر فيه الكلمة `ready` بعد أن ينتهي zurg من قراءة مكتبة TorBox الخاصة بك. عندها تبدأ المجلدات بالامتلاء.

### 2. أضف المجلدات في Jellyfin {#2-add-the-folders-in-jellyfin}

في Jellyfin افتح **Dashboard**، ثم **Libraries**، واضغط **Add Media Library**:

1. اضبط **Content type** على **Movies**.
2. بجانب **Folders** اضغط **+** واختر مجلد `movies` الخاص بـ zurg من الجدول أعلاه.
3. اضغط **OK**.

كرر الخطوات نفسها مع **Shows** ومجلد `shows`. سيقوم Jellyfin بفحص المجلدين وملء الملصقات والعناوين.

**Jellyfin يعمل في Docker؟** امنح الحاوية مجلد zurg بالمسار نفسه الذي يستخدمه zurg، مع `rslave`. على سبيل المثال `/mnt/zurg:/mnt/zurg:ro,rslave`. عندها يجد zurg مكتبة Jellyfin المطابقة عندما يطلب الفحص.

### 3. اجعل zurg يخبر Jellyfin بالعناصر الجديدة {#3-let-zurg-tell-jellyfin-about-new-things}

1. افتح لوحة تحكم zurg على العنوان `http://localhost:9999/config/`. بجانب **Jellyfin** اضغط **Connect to Jellyfin**.
2. اكتب عنوان Jellyfin، مثل `http://192.168.1.10:8096`، ثم اضغط **Check Server**. سيعرض zurg اسم خادمك و`QuickConnect is enabled`.
3. اضغط **Start QuickConnect**. سيعرض zurg رمزًا من ستة أرقام.
4. في Jellyfin اضغط صورة ملفك الشخصي في أعلى اليمين، ثم **Quick Connect**. اكتب الرمز واضغط **Authorize**. سيظهر لك Jellyfin الرسالة `You have successfully authenticated your device!`
5. ارجع إلى zurg، وستجد أن صف **Jellyfin** صار يعرض **Connected**.

من هذه اللحظة يطلب zurg من Jellyfin فحص كل مجلد يتغير. أي فيلم تضيفه إلى TorBox، سواء من [DMM](../../dmm/torbox.md) أو من أي مكان آخر، سيظهر في Jellyfin بعد دقيقة أو دقيقتين.

## الطريقة 2: إضافة TB zurg {#way-2-the-tb-zurg-plugin}

### ما تحتاجه {#what-you-need-1}

- **اشتراك رعاية** ومفتاح DMM API الخاص بك. قم بالرعاية عبر [gatekeeper](https://gatekeeper.debridmediamanager.com/)، ثم الصق المفتاح في **Settings** الخاصة بـ DMM.
- **خطة TorBox مدفوعة** ومفتاح API الخاص بها من [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. أضف مستودع إضافات DMM {#1-add-dmms-plugin-repository}

1. افتح صفحة [Jellyfin](https://debridmediamanager.com/jellyfin) في DMM وانسخ **Repository URL**. هذا الرابط يحتوي على مفتاح DMM API الخاص بك.
2. في Jellyfin افتح **Dashboard**، ثم **Plugins**، واضغط **Manage Repositories**.
3. اضغط **New Repository**. سمِّه `zurg for Jellyfin`، والصق الرابط، ثم احفظ.

### 2. ثبّت TB zurg {#2-install-tb-zurg}

على صفحة **Plugins** اضغط **Available**، ثم افتح **TB zurg** وثبّته. أعد تشغيل Jellyfin.

### 3. اربطه بـ TorBox {#3-connect-it-to-torbox}

1. في صفحة **Plugins** افتح **TB zurg**.
2. الصق مفتاح TorBox في حقل **API key**.
3. اضبط **Server URL** على العنوان الذي تصل به تطبيقاتك إلى Jellyfin، مثل `http://192.168.1.10:8096`. لا تستخدم `localhost`: كل العناصر تشير إلى هذا العنوان، لذا يجب أن يصل إليه تلفازك وهاتفك أيضًا.
4. اضغط **Save**.

### 4. شغّل المزامنة الأولى {#4-run-the-first-sync}

افتح **Dashboard**، ثم **Scheduled Tasks**، وشغّل **Sync TorBox library**. تنشئ هذه المهمة مكتبتي **TorBox Movies** و**TorBox Shows** وتملأهما. استغرقت مكتبة تضم نحو 550 تورنت أقل من دقيقتين. بعد ذلك تعمل المزامنة وحدها كل ست ساعات.

تبث الإضافة كل ملف عبر خادم Jellyfin الخاص بك، لأن رابط التنزيل من TorBox يحمل مفتاح API الخاص بك. لا يصل مفتاحك أبدًا إلى المشغّل.

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما الذي تفعله |
|---|---|
| سجل zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` و `Account torbox refused zurg (the account's plan does not include API access)` | هذا المفتاح على الخطة المجانية لـ TorBox، أو أن اشتراكك المدفوع انتهى. جدّد الاشتراك على TorBox. سيعيد zurg المحاولة بنفسه. |
| مكتبات Jellyfin فارغة | ما زال zurg يقرأ مكتبة TorBox الخاصة بك. انتظر حتى يعرض `http://localhost:9999/ready` الحالة `ready`، ثم اضغط **Scan All Libraries** من **Dashboard**، ثم **Libraries**. |
| سجل zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | يرى Jellyfin مجلد zurg في مسار مختلف عن المسار الذي يراه zurg. يحدث ذلك عندما يعمل Jellyfin في Docker. امنح حاوية Jellyfin المجلد على المسار نفسه، كما في الخطوة 2. |
| سجل zurg: `Jellyfin server is busy` | يقوم Jellyfin بعملية فحص في الوقت الحالي. لا شيء تفعله. سيعيد zurg المحاولة عند انتهائه. |
| يقول Jellyfin: `Unknown Quick Connect code` | الرمز مكتوب بشكل خاطئ أو انتهت صلاحيته. اضغط **Start QuickConnect** في zurg مرة أخرى واستخدم الرمز الجديد. |
| تنزيل جديد من TorBox لا يظهر في **TorBox Movies** | يزامن الإضافة كل ست ساعات. شغّل **Sync TorBox library** من **Scheduled Tasks** لتتم المزامنة الآن. |

إذا تزامن فحص مع خطأ `429`، فتحقق من الخدمة التي أرجعته. بالنسبة إلى TorBox، راجع [حدود المزوّد](../providers/torbox-limits.md) و[إعدادات الفحص في الخلفية في Jellyfin](jellyfin.md) قبل بدء فحص آخر.

هل TorBox نفسها متوقفة؟ تحقق من [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). ما زلت عالقًا؟ اسأل في منتدى **zurg-support** على [Discord](https://discord.com/invite/7u4YjMThXP). يوضح [الحصول على المساعدة](../../guides/remote-help.md) ما يجب تضمينه.

## أسئلة {#questions}

### هل TorBox مدعوم في zurg المجاني؟ {#is-torbox-in-the-free-zurg}

لا. النسخة العامة المجانية من zurg تدعم Real-Debrid فقط. TorBox موجود في النسخ الليلية (nightly builds) للرعاة، وكذلك إضافة TB zurg. [ما الذي تحصل عليه مع الرعاية](../../guides/sponsorship.md) يسرد الباقي.

### أي خطة TorBox أحتاج إليها؟ {#which-torbox-plan-do-i-need}

أي خطة مدفوعة. zurg والإضافة تقرأان مكتبتك فقط، لذا لا يحدّ عدد التنزيلات المتزامنة في الخطة من عملهما. [TorBox مع zurg](../providers/torbox.md) يتضمن التفاصيل.

### هل يتم تنزيل أي شيء على القرص الصلب؟ {#does-anything-download-to-my-disk}

لا. يقرأ Jellyfin كل ملف من TorBox عبر zurg أو الإضافة أثناء تشغيله.

### هل يمكنني استخدام TorBox و Real-Debrid معًا؟ {#can-i-use-torbox-and-real-debrid-together}

نعم. zurg يضع كل الحسابات في المجلدين `movies` و`shows` نفسيهما. مع الإضافات، ثبّت إضافة واحدة لكل خدمة. **RD zurg** هي الإضافة الخاصة بـ Real-Debrid.

### ماذا عن Plex؟ {#what-about-plex}

نفس مجلدات zurg تعمل مع Plex Media Server: راجع [مكتبة Real-Debrid في Plex](../../guides/real-debrid-plex.md)، واكتب `2` لـ TorBox في المثبّت. بدون خادم Plex، يعرض rex المكتبة في كل تطبيقات Plex: راجع [شاهد مكتبة debrid الخاصة بك في Plex على التلفاز](../../rex/debrid-plex-tv.md).
