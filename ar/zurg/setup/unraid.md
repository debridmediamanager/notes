# تركيب Real-Debrid على Unraid {#mount-real-debrid-on-unraid}

قالب zurg يشغّل النسخة العامة من zurg الخاصة بـ Real-Debrid. وهو يقدّم مكتبتك عبر WebDAV. ثم يحصل Plex أو Jellyfin على مجلد عبر تركيب rclone على مضيف Unraid، فيستطيع المسح فيه. تحتاج إلى تفعيل Docker وتثبيت rclone على مضيف Unraid، و[رمز API الخاص بـ Real-Debrid](https://real-debrid.com/apitoken).

إذا لم يستطع الطرفية على المضيف تشغيل `rclone version`، فثبّت [إضافة Rclone من Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) من تبويب **Apps**.

## تثبيت القالب {#install-the-template}

لتثبيت جديد، افتح الطرفية في Unraid واحفظ القالب على جهاز الإقلاع. فحص الملفات يحافظ على أي إعدادات من تثبيت سابق.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

افتح **Docker → Add Container → Select a template**. ضمن **User templates**، اختر **zurg**. أدخل الرمز في **Real-Debrid API Token**، واترك **Appdata** على تخزين دائم، ثم انقر **Apply**. تستخدم هذه الأوامر إعدادات WebDAV الافتراضية للقالب، والتي تسمح بالوصول بدون اسم مستخدم أو كلمة مرور. المنفذ الافتراضي للمضيف هو 9999. أبقه على شبكتك المحلية الموثوقة. إذا اخترت منفذًا آخر، فاستخدمه في الأوامر أدناه.

من طرفية Unraid، تحقّق من أن zurg يقدّم ملفًا قبل تركيب أي شيء.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## تركيب المجلد على المضيف {#mount-on-the-host}

تشغيل هذه الأوامر كـ root في طرفية Unraid. يجب أن يكون نقطة الربط فارغة. يتيح الخيار `--allow-other` في FUSE لمستخدم حاوية الوسائط قراءة الربط. يستطيع root استخدام هذا الخيار مباشرة. أما خدمة rclone التي لا تعمل كـ root فتحتاج إلى أن تملك نقطة الربط، وإلى سطر `user_allow_other` في `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

يجب أن تُظهر أول قائمة جهازاً حرفياً (يبدأ بالحرف `c`). وإذا أظهر الأمر الأخير الحالة **private**، فاجعل الدليل الأب المخصص فقط ربطاً مشتركاً قبل إضافة المسار إلى حاوية الوسائط.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

ابدأ الربط للقراءة فقط. مع إيقاف ذاكرة التخزين المؤقت للملفات VFS، يبث rclone الوسائط دون أن يضع نسخة منها على مجمّعك.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

بمجرد أن يُظهر `cat /mnt/addons/zurg-media/zurg/version.txt` النص نفسه الذي يظهره فحص HTTP، يستطيع الربط قراءة zurg. وقبل إضافة مكتبة وسائط، اعرض محتويات `/mnt/addons/zurg-media/zurg/__all__` وانتظر إصداراً تعرف أن حسابك يملكه. قد يظهر ملف الإصدار بينما لا يزال zurg يحمّل العناوين. بعد إعادة التشغيل، شغّل المصفوفة وzurg أولاً. أعد خطوات المضيف وتحقق من الملف المربوط قبل تشغيل حاوية الوسائط. أوقف التشغيل التلقائي لحاوية الوسائط إذا كنت تركّب يدوياً. وإذا كانت قد بدأت قبل أن تجعل الدليل الأب مشتركاً، فأوقفها ثم أعد تشغيلها بعد التحقق من الملف.

## إعطاء Plex أو Jellyfin المجلد {#give-plex-or-jellyfin-the-folder}

عدّل حاوية **media server** في تبويب Docker. أضف **Path** بمسار المضيف `/mnt/addons/zurg-media` ومسار الحاوية `/media/zurg-library` ووضع الوصول **Read Only - Slave**. طبّق التعديل. ربط المجلد الأب يتيح للحاوية رؤية تركيب rclone الذي يعود بعد بدء الحاوية.

في Plex أو Jellyfin، اختر `/media/zurg-library/zurg/movies` للأفلام و`/media/zurg-library/zurg/shows` للمسلسلات. للتحقق من الربط من داخل الحاوية، استبدل `plex` باسمها في Docker.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## ضبط حجم الذاكرة المؤقتة على مجموعة تخزين صغيرة {#size-the-cache-on-a-small-pool}

إذا كان البث والتقديم (seeking) يعملان بشكل سليم مع عملائك، فأبقِ `--vfs-cache-mode off`. وإذا احتجت إلى ذاكرة تخزين مؤقت للقراءة على القرص، فأوقف التشغيل، ثم افصل التركيب باستخدام `umount /mnt/addons/zurg-media/zurg`، وأعد تنفيذ أمر التركيب مع الخيارات التالية بدلاً من `--vfs-cache-mode off`:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

استبدل `cache` باسم مجموعة التخزين (pool) الفعلي لديك. اختر حدّاً لحجم الذاكرة المؤقتة يترك مساحة كافية لبيانات appdata والبث النشط. مثال 2 GiB هو هدف للتنظيف فقط، وقد تجعل الملفات المفتوحة الذاكرة المؤقتة تتجاوز هذا الحجم إلى أن تنتهي عملية التشغيل. [rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
