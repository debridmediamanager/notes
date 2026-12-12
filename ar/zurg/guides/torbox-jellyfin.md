# ما أفضل طريقة لاستخدام TorBox مع Jellyfin؟ {#whats-the-best-way-to-use-torbox-with-jellyfin}

إذا كنت تشاهد فقط عبر Jellyfin 12، فاستخدم [إضافة TB zurg](#way-2-the-tb-zurg-plugin). تعمل داخل Jellyfin ولا تحتاج إلى rclone أو مجلد مركّب أو خدمة zurg منفصلة. أما إذا كانت Plex أو Infuse أو تطبيقات arr تحتاج إلى الملفات نفسها، فاختر [المجلد المركّب من zurg](#way-1-zurgs-folder).

يتطلب المساران [رعاية DMM](../../guides/sponsorship.md) واشتراك TorBox مدفوعًا. **يكفي TorBox Essential.** في المسار المركّب، استخدم نسخة zurg الليلية الخاصة بالرعاة. أما النسخة العامة المجانية فتدعم Real-Debrid فقط.

| | المجلد من zurg | إضافة TB zurg |
|---|---|---|
| ما الذي يعمل | zurg بجانب Jellyfin | Jellyfin وحده |
| هل يمكن للتطبيقات الأخرى قراءة المكتبة (Plex وInfuse وSonarr وRadarr) | نعم | لا |
| متى تصل التنزيلات الجديدة من TorBox إلى Jellyfin | بعد أن يكتشف zurg التغيير ويُبلغ Jellyfin | عند المزامنة التالية، كل ستّ ساعات |
| المتطلبات | Jellyfin على الجهاز نفسه الذي يعمل عليه zurg | Jellyfin 12 |

## هل يمكن للإضافة العثور على فيلم خارج مكتبة TorBox الخاصة بي؟ {#can-the-plugin-find-a-movie-outside-my-torbox-library}

يقوم الإضافة بمزامنة مكتبتك. لإضافة فيلم، ابحث عنه في [DMM](../../dmm/torbox.md)، واختر **Instant TB** على إصدار مخزّن مؤقتًا، ثم تأكد من ظهوره في TorBox. بعد ذلك شغّل **Sync TorBox library** في Jellyfin أو انتظر المزامنة التالية. ومع وجود مجلد مركّب، يستطيع zurg إخبار Jellyfin بالتغييرات التي تطرأ على المجلد.

## هل يمكنني استخدام TorBox على Fire TV Stick دون أي تنزيلات محلية؟ {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

بالنسبة إلى عائلة تستخدم تطبيق Jellyfin على Fire TV Stick، أبقِ الخادم على جهاز الكمبيوتر أو على NAS الخاص بك. على سبيل المثال، إذا كنت تشغّل Jellyfin 12 في Docker على ZimaOS، فثبّت TB zurg داخل Jellyfin. اضبط **Server URL** على العنوان الذي يستخدمه التلفزيون للوصول إلى Jellyfin. التلفزيون يحتاج فقط إلى تطبيق Jellyfin.

يبقى الفيلم الكامل في TorBox. يمرّر الملحق الفيديو عبر خادمك إلى التلفزيون، لذلك يجب أن يبقى الخادم مشغّلاً. اترك مساحة تخزين كافية لقاعدة بيانات Jellyfin والصور الفنية والذاكرة المؤقتة وأي ملفات مؤقتة للترميز.

جرّب فيلماً واحداً مع الصوت والترجمات المعتادة لديك. أثناء تشغيله، انظر إلى [وضع التشغيل في لوحة تحكم Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). يعني **Direct Play** أن Jellyfin يستطيع إرسال ذلك الملف كما هو دون تغيير. إذا كان يتم الترميز (Transcode)، فجرّب المشهد نفسه بدون ترجمات. قد تحتاج عصا التلفزيون الأقدم إلى [صيغ فيديو أو صوت أو ترجمات](https://jellyfin.org/docs/general/clients/codec-support/) مختلفة. لا يضمن مجرد توفر الإصدار في الذاكرة المؤقتة تشغيل بجودة 4K HDR.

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
2. بجوار **Folders** اضغط **+** واختر مجلد `movies` الخاص بـ zurg من الجدول أعلاه.
3. اضغط **OK**.

كرر الخطوات نفسها مع **Shows** ومجلد `shows`. يقوم Jellyfin بفحص المجلدين ويملأ الملصقات والعناوين.

### أي مسار يجب أن يستخدمه Jellyfin في Docker؟ {#which-path-should-jellyfin-use-in-docker}

على لينكس وعند تشغيل الخدمتين في Docker، يُركَّب إعداد [zurg في Docker](../setup/docker.md) على المسار `/zurg_mnt/zurg`. أضِف **المجلد الأب** إلى أحجام Compose الموجودة لدى Jellyfin، حتى يظهر المُركَّب داخل الحاوية.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

مع خدمة Compose اسمها `jellyfin`، تحقّق مما يراه Jellyfin بعد تطبيق التغيير.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

استخدم هذين المسارين نفسيهما للمكتبات. إذا كان المضيف يرى الملفات والحاوية لا تراها، فتحقّق من [انتشار التركيب](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) للمجلد الأب قبل إعادة الفحص. تشارك حاوية zurg التركيب عبر `rshared`، ويستقبله Jellyfin عبر `rslave`. إذا ثبّتَ zurg مباشرةً على المضيف، فاستخدم مسارات المضيف المقابلة في الجدول بدلاً من ذلك.

### 3. اجعل zurg يخبر Jellyfin بالعناصر الجديدة {#3-let-zurg-tell-jellyfin-about-new-things}

1. افتح لوحة تحكم zurg على العنوان `http://localhost:9999/config/`. بجانب **Jellyfin** اضغط **Connect to Jellyfin**.
2. اكتب عنوان Jellyfin، مثل `http://192.168.1.10:8096`، ثم اضغط **Check Server**. سيعرض zurg اسم خادمك و`QuickConnect is enabled`.
3. اضغط **Start QuickConnect**. سيعرض zurg رمزًا من ستة أرقام.
4. في Jellyfin اضغط صورة ملفك الشخصي في أعلى اليمين، ثم **Quick Connect**. اكتب الرمز واضغط **Authorize**. سيظهر لك Jellyfin الرسالة `You have successfully authenticated your device!`
5. ارجع إلى zurg، وستجد أن صف **Jellyfin** صار يعرض **Connected**.

من هذه اللحظة يطلب zurg من Jellyfin فحص كل مجلد يتغير. أي فيلم تضيفه إلى TorBox، سواء من [DMM](../../dmm/torbox.md) أو من أي مكان آخر، سيظهر في Jellyfin بعد دقيقة أو دقيقتين.

## الطريقة 2: إضافة TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

شاهده على YouTube باللغة [الإنجليزية](https://youtu.be/TUP29DolBig) أو [البرتغالية البرازيلية](https://youtu.be/Xzyi15sDje4).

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
| سجل zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` و `Account torbox refused zurg (the account's plan does not include API access)` | هذا المفتاح على الخطة المجانية لـ TorBox، أو أن خطتك المدفوعة انتهت. جدّد اشتراكك في TorBox. وzurg سيعيد المحاولة من تلقاء نفسه. |
| مكتبات Jellyfin فارغة | لا يزال zurg يقرأ مكتبة TorBox الخاصة بك. انتظر حتى يظهر `http://localhost:9999/ready` كلمة `ready`، ثم اضغط **Scan All Libraries** تحت **Dashboard**، ثم **Libraries**. |
| سجل zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin يرى مجلد zurg في مسار مختلف عن المسار الذي يراه zurg. يحدث هذا عند تشغيل Jellyfin في Docker. امنح حاوية Jellyfin المجلد على المسار نفسه، كما في الخطوة 2. |
| سجل zurg: `Jellyfin server is busy` | Jellyfin منشغل حاليًا بعملية فحص. لا شيء عليك فعله. سيعيد zurg المحاولة بعد انتهائها. |
| يقول Jellyfin: `Unknown Quick Connect code` | الرمز أُدخل بشكل خاطئ أو انتهت صلاحيته. اضغط **Start QuickConnect** في zurg مرة أخرى، واستخدم الرمز الجديد. |
| تنزيل TorBox جديد لا يظهر في **TorBox Movies** | تقوم الإضافة بالمزامنة كل ست ساعات. شغّل **Sync TorBox library** تحت **Scheduled Tasks** لمزامنتها الآن. |

### لماذا أرى خطأ 429 أثناء فحص Jellyfin؟ {#why-do-i-see-a-429-during-a-jellyfin-scan}

تحقق من المضيف الذي أعاد الخطأ. يمكن أن يفشل طلب TorBox API وبث الملفات وطلب إلى خادمك الخاص عند نقاط مختلفة. لا تضع مفاتيح API وروابط التنزيل الكاملة في منشورات الدعم.

بالنسبة إلى حد الطلبات في TorBox، انتظر حتى تنتهي فترة إعادة المحاولة. يشارك العملاء الآخرون الذين يستخدمون مفتاح API نفسه حصة الطلبات. تكرار فحص كامل أثناء سريان الحد يضيف طلبات أخرى. راجع [حدود TorBox](../providers/torbox-limits.md) و[إعدادات الفحص في Jellyfin](jellyfin.md). قد يقرأ استخراج الفصول وصور trickplay الفيديو حتى لو لم يشاهده أحد.

هل TorBox نفسه معطل؟ راجع [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). ما زلت عالقاً؟ اسأل في منتدى **zurg-support** على [Discord](https://discord.com/invite/7u4YjMThXP). يشرح [الحصول على المساعدة](../../guides/remote-help.md) ما يجب تضمينه.

## أسئلة {#questions}

### هل TorBox مدعوم في zurg المجاني؟ {#is-torbox-in-the-free-zurg}

لا. النسخة العامة المجانية من zurg تدعم Real-Debrid فقط. TorBox موجود في النسخ الليلية (nightly builds) للرعاة، وكذلك إضافة TB zurg. [ما الذي تحصل عليه مع الرعاية](../../guides/sponsorship.md) يسرد الباقي.

### أي خطة TorBox أحتاج إليها؟ {#which-torbox-plan-do-i-need}

أي خطة مدفوعة. zurg والإضافة تقرأان مكتبتك فقط، لذا لا يحدّ عدد التنزيلات المتزامنة في الخطة من عملهما. [TorBox مع zurg](../providers/torbox.md) يتضمن التفاصيل.

### هل يتم تنزيل أي شيء على القرص الصلب؟ {#does-anything-download-to-my-disk}

لا يحتاج أي من الإعدادين إلى نسخة محلية كاملة من كل فيلم. ومع ذلك، يستهلك Jellyfin مساحة لتخزين البيانات الوصفية، وقد يكتب ملفات مؤقتة أثناء التشغيل.

### هل يمكنني استخدام TorBox و Real-Debrid معًا؟ {#can-i-use-torbox-and-real-debrid-together}

نعم. zurg يضع كل الحسابات في المجلدين `movies` و`shows` نفسيهما. مع الإضافات، ثبّت إضافة واحدة لكل خدمة. **RD zurg** هي الإضافة الخاصة بـ Real-Debrid.

### ماذا عن Plex؟ {#what-about-plex}

نفس مجلدات zurg تعمل مع Plex Media Server: راجع [مكتبة Real-Debrid في Plex](../../guides/real-debrid-plex.md)، واكتب `2` لـ TorBox في المثبّت. بدون خادم Plex، يعرض rex المكتبة في كل تطبيقات Plex: راجع [شاهد مكتبة debrid الخاصة بك في Plex على التلفاز](../../rex/debrid-plex-tv.md).
