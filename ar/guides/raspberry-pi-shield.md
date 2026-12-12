# Real-Debrid مع Raspberry Pi وNVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

إذا كان **جهاز Pi الخاص بك يشغّل Plex Media Server بالفعل**، فشغّل zurg على جهاز Pi هذا. يفحص Plex المجلد المُركَّب. ويشغّل جهاز Shield مشغّل Plex. اترك جهاز Pi يعمل أثناء المشاهدة.

إذا كان **جهاز Shield هو من يشغّل Plex Media Server**، فتوقّف هنا. المسار مثل `/mnt/zurg/movies` على جهاز Pi الخاص بك يخص جهاز Pi، ولن يظهر تلقائيًا في منتقي المجلدات الخاص بجهاز Shield. يشرح [دليل Plex لجهاز Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) دور الخادم. تغطي الخطوات أدناه جهاز Pi كمضيف وجهاز Shield كمشغّل.

## تحقّق من الـPi قبل إدخال الرمز {#check-the-pi-before-entering-a-token}

استخدم مجلدًا جديدًا على جهاز يعمل بنظام [Raspberry Pi OS ذو 64 بت](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). تفترض هذه الأوامر أن لديك `curl` و`unzip`. تحقق من النظام أولًا.

```bash
uname -m
getconf LONG_BIT
```

تابع التنزيل إذا رأيت `aarch64` و`64`. يحتاج النظام ذو 32 بت إلى نسخة مختلفة. [كل الإصدارات العامة](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

قيمة SHA-256 لهذا الأرشيف بالتحديد هي `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. توقف إذا كانت القيمة مختلفة.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

يجب أن يكون الإصدار `v1.0.2`. عند أول تشغيل، ينشئ zurg الملف `config.yml` وينزّل rclone، ثم يتوقف عند الرسالة `Update ./config.yml with your Real-Debrid token, then rerun zurg.`. هذه رسالة إعداد.

## أكمل إعداد الخادم {#finish-the-server-setup}

١. افتح [تركيب Real-Debrid كقرص](../zurg/guides/mount-real-debrid.md) واختر Linux. نفّذ الخطوة 1 الخاصة بـ FUSE. لديك بالفعل نسخة ARM64، لذا تخطَّ التنزيل في الخطوة 2 وتابع من الخطوة 3. احتفظ برمز Real-Debrid على الـ Pi.
٢. قبل إضافة مكتبة، تأكد من أن المستخدم الذي يشغّل Plex يستطيع فتح فيلم داخل `/mnt/zurg/movies`. إذا كان المجلد فارغًا، فتحقق من التركيب أولًا.
٣. [أضف مجلدَي الأفلام والمسلسلات إلى Plex](real-debrid-plex.md#3-add-the-folders-in-plex). على Shield، اختر ذلك الخادم في مشغّل Plex. جرّب فيلمًا واحدًا بمسارات الصوت والترجمة المعتادة لديك.

**تغطية الاختبار، ١٢ ديسمبر ٢٠٢٦.** تحققنا من مجموع اختبار الإصدار وشغّلنا الملف الثنائي ARM64 تحت محاكاة Linux ARM حتى أول تشغيل. كتب ملف الإعداد النموذجي وأنزل ملف rclone الثنائي ARM64. استخدم اختبار مجلد Plex جهاز Linux منفصلًا. لم نختبر Pi حقيقيًا ولا Shield ولا تشغيل 4K. يغطي هذا الفحص التثبيت حتى مطالبة إدخال الرمز.
