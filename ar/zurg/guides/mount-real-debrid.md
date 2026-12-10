# كيف أركّب Real-Debrid كقرص؟ {#how-do-i-mount-real-debrid-as-a-drive}

استخدم **zurg**. يعرض كل ما في حسابك على Real-Debrid كمجلد. على Windows يظهر كمحرك الأقراص `Z:`. وبداخله المجلدان `movies` و`shows`، مرتّبان بالفعل. يفتح Plex وJellyfin ومدير الملفات وأي مشغّل الملفات كما يفتح أي قرص عادي. لا يُنزَّل شيء أولاً. يُبَثّ كل ملف من Real-Debrid أثناء قراءته. نسخة zurg العامة **مجانية مع Real-Debrid**. وهي تُنزّل rclone بنفسها، فلا تحتاج إلى إعداد أي شيء آخر.

يحصل الرعاة بدلاً من ذلك على البنيات الليلية لـ zurg. وهي تضيف TorBox وAllDebrid وPremiumize وDebrid-Link وOffcloud وUsenet إلى المجلد نفسه. كما تأتي مع برنامج تثبيت ينفّذ كل خطوة من الخطوات أدناه. انظر [الإعداد](../setup/index.md) و[ما الذي تحصل عليه مع الرعاية](../../guides/sponsorship.md).

## ما تحتاجه {#what-you-need}

- حساب Real-Debrid مميز ورمز API الخاص به. [رمز API الخاص بك في Real-Debrid](../../guides/real-debrid-api-token.md) يوضح مكان العثور عليه.
- جهاز كمبيوتر يبقى مشغّلاً. يعمل Linux أو Windows 10 و11. ويعمل أيضاً Linux مع Docker.
- FUSE، وهو ما يسمح لبرنامج بالظهور كقرص. على Linux هو حزمة `fuse3`. على Windows هو [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. ثبّت FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

يعمل Plex أو Jellyfin كمستخدم آخر؟ اسمح للمستخدمين الآخرين بقراءة القرص مرة واحدة:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. نزّل zurg وشغّله مرة واحدة.** استخدم `linux-arm64` بدلاً من `linux-amd64` على جهاز ARM.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

أول تشغيل يكتب `config.yml` وينزّل rclone إلى `bin/` ثم يتوقف مع `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. أضف رمزك وشغّل التركيب.** افتح `config.yml` بالأمر `nano config.yml`. استبدل `YOUR_RD_API_TOKEN_HERE` برمزك. ثم أضف هذين السطرين في نهاية الملف، كل سطر في سطر مستقل:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

أنشئ المجلد وامنح نفسك صلاحية عليه:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. شغّل zurg.**

```bash
./zurg
```

في نافذة طرفية ثانية، يعرض `ls /mnt/zurg` المجلدات `__all__` و`__downloads__` و`movies` و`shows` و`__unplayable__` و`version.txt`. ويعرض `ls /mnt/zurg/movies` أفلامك. أوقف zurg بالضغط على `Ctrl+C`.

**5. أبقه يعمل.** اجعل zurg خدمة تبدأ مع تشغيل الكمبيوتر. أنشئ `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

السطر الأخير يُبقي zurg يعمل حتى بعد تسجيل خروجك.

+++ Windows

**1. ثبّت WinFsp** من [winfsp.dev](https://winfsp.dev/rel/). أعد تشغيل الجهاز إذا طلب ذلك المثبّت.

**2. نزّل zurg وشغّله مرة واحدة.** نزّل `zurg-v1.0.1-windows-amd64.zip` من [إصدارات zurg](https://github.com/debridmediamanager/zurg-public/releases) وفك ضغطه في مجلد تملكه، مثل `C:\zurg`. افتح PowerShell في ذلك المجلد:

```powershell
.\zurg.exe
```

أول تشغيل يكتب `config.yml` وينزّل `rclone.exe` إلى `bin\` ثم يتوقف مع `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. استبدل `config.yml`** بهذا المحتوى، مع وضع رمزك بدلاً من `YOUR_RD_API_TOKEN`:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

أبقِ علامات الاقتباس حول `"Z:"` وأبقِ `--links`. تشرح [ملاحظات zurg لنظام Windows](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) الأمرين.

**4. شغّل zurg** من سطح مكتبك أنت، لا من خدمة أو جلسة عن بُعد:

```powershell
.\zurg.exe
```

يظهر القرص `Z:` في Explorer ومعه `movies` و`shows`. لتشغيل zurg عند تسجيل الدخول، اتبع [التشغيل في الخلفية](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

على Linux مع Docker، يحتوي مستودع zurg على ملف compose يشغّل zurg وrclone جنباً إلى جنب.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

استبدل `yourtoken` برمز Real-Debrid الخاص بك واحفظ الملف. ثم:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

يعرض الأمر الأخير أفلامك. مجلد غير `/mnt/zurg`؟ غيّره في السطر `/mnt/zurg:/data:rshared` من ملف `docker-compose.yml` أولاً. الحاوية التي تقرأ القرص، مثل Plex، تحتاجه مع `rslave`، مثلاً `/mnt/zurg:/mnt/zurg:rslave`.

+++

على macOS، ثبّت macFUSE أولاً كما يوضح [zurg على macOS](../setup/macos.md#step-1-install-macfuse). القرص عندها هو `/Volumes/Zurg`.

## استخدام القرص {#use-the-drive}

- **Plex أو Jellyfin**: أضف `movies` كمكتبة أفلام و`shows` كمكتبة مسلسلات. يشرح [مكتبة Real-Debrid في Plex](../../guides/real-debrid-plex.md) الخطوات بالتفصيل في Plex.
- **Infuse وKodi ومشغلات WebDAV الأخرى** تستطيع تجاوز القرص والقراءة مباشرة من `http://<zurg's IP>:9999/dav/`.
- **لوحة تحكم zurg** موجودة على `http://localhost:9999/config/`.

أي شيء تضيفه إلى Real-Debrid من [DMM](../../dmm/index.md) أو من أي مكان آخر يظهر في المجلدات تلقائيًا.

## عندما تحدث مشكلة {#when-something-is-wrong}

| ما تراه | ما الذي تفعله |
|---|---|
| سجل zurg: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | الرمز غير صحيح أو مقطوع. انسخه من جديد من [real-debrid.com/apitoken](https://real-debrid.com/apitoken) وضعه في `config.yml`. |
| سجل zurg: `Config failed to load` | يوجد خطأ مطبعي في `config.yml`. من الأخطاء الشائعة سطر ملصوق في نهاية السطر الذي قبله. يجب أن يكون لكل إعداد سطر خاص به. |
| zurg يعمل، لكن المجلد أو القرص يبقى فارغًا | الإعداد `rclone_enabled: true` مفقود. بدونه يقدّم zurg خدمة WebDAV ولا يركّب شيئًا. أضفه ثم أعد تشغيل zurg. |
| على Linux، يرى Plex مجلدًا فارغًا | Plex يعمل بمستخدم آخر. أضف `user_allow_other` إلى `/etc/fuse.conf` كما في الخطوة 1، ثم أعد تشغيل zurg. |
| في Docker، يفقد حاوية Plex المجلد بعد إعادة تشغيل zurg | امنح تلك الحاوية المجلد باستخدام `rslave` كما هو موضح أعلاه. |

### لوحة التحكم لا تفتح أبداً واختبار الشبكة يستمر في إعادة المحاولة {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

إذا كان السجل يكرر `No reachable hosts found. Trying again in 5 minutes.`، فإن الإصدار العام من zurg لنظام Linux ينتظر اختبار الشبكة الذي يجريه عند بدء التشغيل. اقرأ `logs/zurg.log` في التثبيت الأصلي، أو نفّذ `docker compose logs zurg` إذا كنت تستخدم Docker. مع إعدادات الشبكة الافتراضية في هذا الدليل، يمكنك تشغيل الاختبار منفصلاً والسماح لـ zurg باستخدام نتيجته. يستخدم الأمر إعدادات DNS الخاصة بالنظام ومتغير البيئة `PROXY`. إذا ضبطت وكيلاً (proxy) أو خوادم DNS في `config.yml`، فقد يختبر الأمر مساراً مختلفاً.

في كلتا الحالتين، انتظر السطر `Network test completed!`. في سطر `Server list tested`، تحقق من الخوادم المرقمة لإصدار IP الذي تستخدمه. يعمل الأمر المنفصل من دون رمز حسابك، لذلك يكون عدد الخوادم الجغرافية القابلة للوصول صفراً أمراً متوقعاً. إذا انتقل إلى فحص زمن الاستجابة، فابحث عن أعداد الخوادم في أسطر `Found` بدلاً من ذلك.

**Linux الأصلي (v1.0.0 أو v1.0.1)**

1. أوقف zurg. بالنسبة لخدمة Linux في الخطوة 5، نفّذ `systemctl --user stop zurg`. إذا كنت قد شغّلته في نافذة طرفية، فاضغط `Ctrl+C`.
2. من مجلد العمل المعتاد لـ zurg (`cd ~/zurg` لهذا الدليل)، نفّذ `./zurg network-test` بالمستخدم نفسه. سيكتب النتائج في `data/`.
3. شغّل zurg بالطريقة المعتادة (`systemctl --user start zurg` للخدمة، أو `./zurg` في الطرفية). تحقق من `logs/zurg.log` بحثاً عن `Using cached network test results` وافتح لوحة التحكم. إذا استمر في إعادة المحاولة، فأرفق أعداد الخوادم أو رسالة الاحتياط من `logs/network-test.log` عند طلب المساعدة.

**Docker Compose (الإصدار العام v1.0.1)**

نفّذ هذه الأوامر من المجلد الذي يحتوي على ملف Compose الذي استخدمته لتشغيل zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

يطبع الحاوية المؤقتة أعداد الخوادم المرقمة في الطرفية ويكتب النتائج في وحدة التخزين `zurgdata` الخاصة بالخدمة عند المسار `/app/data`. في سجل الخدمة، ابحث عن `Using cached network test results` في أحدث بدء تشغيل. اضغط `Ctrl+C` للخروج من عرض السجل وافتح لوحة التحكم. إذا استمر بدء التشغيل في إعادة المحاولة، فأرفق أعداد الخوادم أو رسالة الاحتياط من مخرجات الأمر المؤقت في الطرفية عند طلب المساعدة.

أبقِ فترة الاختبار الافتراضية البالغة 24 ساعة كما هي، حتى تتمكن الخدمة قيد التشغيل من فحص الخوادم الإقليمية باستخدام حسابك. إذا علقت مرة أخرى عند إعادة تشغيل لاحقة، فكرر الخطوات.

ما زلت عالقاً؟ اسأل في منتدى **zurg-support** على [Discord](https://discord.com/invite/7u4YjMThXP). يوضح [طلب المساعدة](../../guides/remote-help.md) ما يجب تضمينه.

## أسئلة {#questions}

### هل zurg مجاني؟ {#is-zurg-free}

نعم، بالنسبة إلى Real-Debrid. نسخة zurg العامة v1.0.1 مجانية وتدعم Real-Debrid فقط. أما TorBox وخدمات debrid الأخرى وUsenet فهي متوفرة في الإصدارات الليلية لـ[الداعمين](https://gatekeeper.debridmediamanager.com/).

### هل تُنزَّل الملفات إلى جهازي؟ {#do-the-files-download-to-my-computer}

لا. الملفات تبقى على Real-Debrid. والمشغّل يقرأ الجزء الذي يشغّله فقط، تماماً كما يفعل مع قرص محلي.

### هل أحتاج إلى تثبيت rclone؟ {#do-i-need-to-install-rclone}

لا. يقوم zurg بتنزيل rclone عند أول تشغيل له، ثم يبدأ تشغيله بنفسه.

### هل يعمل مع TorBox؟ {#does-it-work-with-torbox}

نعم، وذلك في الإصدارات الليلية المخصصة للرعاة. راجع [TorBox مع Jellyfin](torbox-jellyfin.md) أو [TorBox مع zurg](../providers/torbox.md).

### هل أستطيع المشاهدة في Plex دون تشغيل Plex Media Server؟ {#can-i-watch-it-in-plex-without-running-plex-media-server}

نعم، مع rex. هو خادم وسائط لا يملك أي ملفات، وكل تطبيقات Plex تراه كخادم Plex. راجع [شاهد مكتبة debrid الخاصة بك في Plex على التلفاز](../../rex/debrid-plex-tv.md).
