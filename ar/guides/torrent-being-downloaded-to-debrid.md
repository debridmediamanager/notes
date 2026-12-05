# ما معنى "Torrent is being downloaded to debrid" {#what-torrent-is-being-downloaded-to-debrid-means}

تعني شاشة **Torrent is being downloaded to debrid...** الخضراء أن الإصدار الذي اخترته غير مخزَّن مسبقًا في خدمة الـdebrid الخاصة بك بعد. أضافت Torrentio، إضافة Stremio التي تعرض هذه النتيجة، ذلك التورنت الآن إلى حسابك في Real-Debrid أو TorBox أو أي خدمة debrid أخرى، والخدمة تقوم بتنزيله الآن. بعد اكتمال التنزيل، يعمل الإصدار نفسه كأي إصدار آخر.

## ما الذي يجب فعله {#what-to-do}

1. **اختر نتيجة مخزّنة بدلاً من ذلك.** في قائمة Torrentio، تعني `[RD+]` (أو `[TB+]` أو `[AD+]` أو `[PM+]`) أن النتيجة مخزّنة، فتعمل فوراً. أما `[RD download]` فتعني أنها غير مخزّنة، وتأتي هذه النتائج بعد المخزّنة.
2. **أو انتظر بضع دقائق، ثم اضغط على النتيجة نفسها مرة أخرى.** طالما أنها ما زالت قيد التنزيل ستظهر لك الشاشة الخضراء مرة أخرى. وبمجرد انتهائها تعمل.
3. **تابع التنزيل** في [صفحة التورنتات على Real-Debrid](https://real-debrid.com/torrents) أو في [لوحة تحكم TorBox](https://torbox.app/dashboard) أو في [مكتبة DMM](https://debridmediamanager.com/library). يعرض DMM نسبة كل تنزيل لم ينتهِ، وعدد الـ seeds والسرعة.
4. **عالق عند 0% دون أي seeds؟** لا أحد يشارك هذا الإصدار الآن، لذا قد لا ينتهي أبداً. اختر نتيجة أخرى.
5. **لا تريد هذه النتائج أصلاً؟** افتح [صفحة إعدادات Torrentio](https://torrentio.strem.fun/configure)، واضبط خدمة الـ debrid والمفتاح كما فعلت سابقاً، ثم ضع علامة على **Don't show download to debrid links** ضمن **Options** واضغط **INSTALL**. عندها لن ترى إلا النتائج المخزّنة.

## اعرف ما إذا كان المحتوى مخزنًا مؤقتًا قبل الضغط على تشغيل {#see-whats-cached-before-you-press-play}

سجّل الدخول إلى [DMM](https://debridmediamanager.com/) بخدمة الـ debrid التي تستخدمها، ثم ابحث عن العنوان. في صفحته، يعني الزر الأخضر **Instant RD** أن Real-Debrid يحتفظ بهذا الإصدار مخبأً، فيُشغَّل فوراً. أما **DL with RD** فيعني أنه غير مخبأ ويجب تنزيله أولاً. اضغط على الشريحة **RD** فوق النتائج لإخفاء كل ما ليس مخبأً. تحصل TorBox وAllDebrid وPremiumize وOffcloud على الأزرار نفسها (**Instant TB** و**DL with TB** وما شابه).

## أسئلة {#questions}

### كم يستغرق الأمر؟ {#how-long-does-it-take}

يعتمد ذلك على عدد الأشخاص الذين يشاركون ذلك التورنت. الإصدار الشائع يكون جاهزًا عادةً خلال دقائق: في اختبارنا على Premiumize، كان فيلم بحجم 1.5 GB جاهزًا بعد خمس دقائق من الضغطة الأولى، وكان يُحمَّل من ثلاثة أقران. أما الإصدار القليل المشاركة فقد يكون بطيئًا، وقد لا ينتهي أبدًا إذا لم يشاركه أحد. تُظهر صفحة Torrents أو لوحة التحكم السرعة وعدد الـ seeds الذي وجده التطبيق.

### لماذا يحدث ذلك في بعض النتائج دون غيرها؟ {#why-does-it-happen-on-some-results-and-not-others}

خدمات الديبريد تحتفظ بالملفات التي ينزّلها مستخدموها. إذا سبق لشخص ما أن جلب هذا الإصدار بالضبط، فهو مخزَّن مؤقتاً ويُشغَّل فوراً. وإذا لم يجلبه أحد، أو إذا أسقطته الخدمة لاحقاً، فيجب على حسابك أن ينزّله أولاً. هذا هو الفرق بين `[RD+]` و`[RD download]`. تشرح TorBox [كيف يعمل التخزين المؤقت لديها](https://support.torbox.app/en/articles/9923071-how-does-the-torbox-cache-work).

### لماذا أظهرت نتيجة `[RD+]` هذه الرسالة؟ {#why-did-an-rd-result-show-it}

على Real-Debrid، لا تسمح الإضافات بالاستعلام عن ما هو مخزن مؤقتاً. لذلك تعني علامة `+` في Torrentio على Real-Debrid أن الإصدار شُغّل لشخص ما مؤخراً، وليس أن Real-Debrid أكدت ذلك الآن. إذا أزالته Real-Debrid منذ ذلك الحين، فسيُعاد تنزيله. اختر نتيجة `+` أخرى، أو انتظر قليلاً.

### هل خدمة debrid الخاصة بي معطلة؟ {#is-my-debrid-broken}

لا. الشاشة الخضراء تعني أن خدمتك استلمت التورنت وتعمل عليه. أما عندما يكون هناك خطأ فعلي، فإن Torrentio يعرض شاشة حمراء أو صفراء مع عبارات أخرى، مثل "Access denied" أو "Some usage limit exceeded".

### إضافتي تعرض رسالة مختلفة {#my-addon-says-something-else}

الكلمات الدقيقة تأتي من Torrentio والنسخ المستضافة ذاتيًا منه. الإضافات الأخرى تقول الشيء نفسه بطريقتها الخاصة. يعرض AIOStreams الرسالة "The file is being downloaded to your debrid. Try again later"، وComet الرسالة "The media you tried to play is not cached yet on this debrid service"، وStremThru الرسالة "Downloading to Store". السبب واحد، والحل واحد.
