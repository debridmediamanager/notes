# rex مع تطبيقك الخاص {#rex-with-your-own-app}

[rex](https://rex.debridmediamanager.com/ar/) هو خادم وسائط لتطبيقات Plex الرسمية، ولا يملك أي ملفات. تراه تطبيقات Plex الرسمية كخادم Plex عادي. برنامج آخر، تسمّيه هذه الصفحة **تطبيقك**، يخبر rex بما في مكتبتك ويقدّم الملفات. عند الضغط على تشغيل، يبثّ rex الملف مباشرةً من تطبيقك. لا يُنزَّل شيء أولاً.

تأخذك هذه الصفحة من الصفر حتى تشغيل فيلم، خطوة بخطوة. لا تفترض تطبيقاً بعينه. تشرح بدقة ما يتوقعه rex من التطبيق، حتى تتحقق من أن تطبيقك يفعل ذلك، أو تبني واحداً بنفسك. تذكر كل خطوة ما تفعله ولماذا تهم وما الذي ينبغي أن تراه قبل الانتقال إلى التي بعدها.

أربعة أمور يجب أن تعرفها قبل أن تبدأ:

- **تطبيقك يقدّم الملفات.** يجلب rex الفيديو افتراضياً من تطبيقك عبر HTTP أو HTTPS، كما يحمّل المتصفح الملف. لا يحتفظ rex بأي ملفات، ولا يحتاج إلى قرص أو نقطة تركيب للوسائط.
- **تطبيقك يخبر rex بما لديه.** يرسل إلى rex قائمة بالملفات عبر واجهة برمجة التغذية (feed API) الخاصة بـ rex، وكل تغيير بعد ذلك. لا يسرد rex أي مجلد ولا يفحص أي شيء.
- **تطبيقك يحدد ماهية كل ملف.** يحدد إن كان الملف فيلماً أو حلقة، وإلى أي عنوان ينتمي (بمعرّف IMDb وTMDB)، وبالنسبة للحلقة، موسمها ورقمها. لا يخمّن rex أبداً من اسم الملف.
- **Plex يصف المحتوى.** بمجرد ربط rex بحساب Plex، يعرض كل عنوان بالاسم والملصق والملخص وأسماء الحلقات التي تملكها بيانات Plex الوصفية لتلك المعرّفات. أما ما لا تعرفه أي وكيل في Plex، فيسمّيه تطبيقك بنفسه: انظر [بناء إضافات rex](addons.md).

rex مجاني للاستخدام الشخصي (PolyForm Noncommercial): لا حاجة إلى فئة رعاية ولا إلى حساب لتنزيله. انظر [rex.debridmediamanager.com](https://rex.debridmediamanager.com/ar/). هل لديك هاتف أو جهاز تلفاز فقط؟ يتيح [rex لنظام Android](android.md) تشغيل rex وإضافاته عليه. أما للرعاة، فإن [zurg+rex](../zurg/guides/android.md)، وهو خادم Plex على هاتفك، يربط أيضاً مكتبة debrid وUsenet الخاصة بك بـ rex.

## قبل أن تبدأ {#before-you-start}

| تحتاج إلى | السبب |
|---|---|
| نسخة rex الليلية بتاريخ 2026.10.25 أو أحدث | الخطوة 1 تنزّل الأحدث |
| جهاز يبقى مُشغّلاً: Linux ‏(Ubuntu 22.04 أو أحدث)، أو macOS، أو Windows ‏(64 بت) | rex خادم، وتطبيقات Plex لديك تصل إليه كلما ضغطت تشغيل. حيث تختلف الأوامر، تحتوي الخطوة على تبويب لكل نظام. [Docker](#run-rex-in-docker) موجود أسفل، لنظام Linux |
| ‏1 GB من ذاكرة الوصول العشوائي (RAM) | مع 4,062 فيلماً و656 مسلسلاً (34,678 حلقة)، استهلك rex أقل من 500 MB أثناء بدء التشغيل وحوالي 730 MB أثناء تصفح المكتبة. تحويل الفيديو يحتاج أكثر، وأنوية معالج أكثر أو شريحة رسومات |
| تطبيق يقوم بما يذكره [ما يجب أن يفعله تطبيقك](#what-your-app-must-do) | منه تأتي مكتبتك. |
| تطبيقك يرسل من هذا الجهاز أو من شبكتك المنزلية أو من Tailscale | يقبل rex البيانات من هناك فقط ([إبقاء المنفذ خاصاً](#keep-the-port-private)). لا يستطيع تطبيق على seedbox أو خادم سحابي الإرسال إلى rex إلا إذا كان ذلك الخادم على tailnet الخاص بك؛ أما الملفات نفسها فيمكن تقديمها من أي مكان يصل إليه rex |
| ملفات على أقراص هذا الجهاز؟ شيء يقدّمها عبر HTTP ويرسلها | rex لا يقرأ القرص أبداً. [الخطوة 2](#step-2-see-it-work-by-hand) تفعل ذلك يدوياً لملف واحد؛ وإلا فأبقِ Plex لتلك الملفات |
| Usenet؟ مصدر يقرأه، مثل zurg | rex لا يتواصل أبداً مع مزوّد Usenet. zurg هو مصدر يفعل ذلك: انظر [rex مع zurg](with-zurg.md) |
| حساب Plex جديد، يُنشأ خصيصاً لـ rex | يحصل rex على كل عنوان وملصق وملخص واسم حلقة من Plex بمجرد [إضافته إلى حساب Plex](#step-3-add-it-to-a-plex-account). حتى ذلك الحين تحتفظ العناوين بأسماء ملفاتها ولا تملك ملصقات |

## ما الذي يجب أن يفعله تطبيقك {#what-your-app-must-do}

أرسل هذه القائمة إلى من يبني تطبيقك. مرجع واجهة برمجة rex الكامل موجود في [docs/feed-api.md](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md).

| يجب على تطبيقك | الطريقة | إذا لم يفعل |
|---|---|---|
| تقديم كل ملف عبر HTTP | `GET <address>/<path>` يرجع الملف. طلبات `Range` تجعل التنقل داخل الفيديو سريعًا، ويتبع rex عمليات إعادة التوجيه. مسموح بـ Basic auth أو bearer token | لا شيء يُشغَّل: يسجّل rex الخطأ 502 |
| التسجيل لدى rex | `PUT /rex/sources/<name>` (أحرف وأرقام و`-` و`_`) مع `{"url": ...}`، وإذا كان له تسجيل دخول فأضف `"user"` و`"password"` أو `"bearer"`، ولا تضعها أبدًا داخل الرابط. أعد التسجيل كلما بدأ التشغيل | لا يعرف rex مكانًا يقرأ منه |
| إرسال كل ملف لديه | `POST /rex/feed/<name>/items`، بضع مئات من الملفات في كل طلب | يبقى rex فارغًا |
| إرسال مخرجات ffprobe لكل ملف | مخرجات JSON من `-show_format -show_streams` الخاصة بـ ffprobe كاملةً، ضمن الحقل `media_info` | يُحتجز الملف: يُخزَّن لكنه لا يظهر، لأن تطبيقات Plex ترفض تشغيل ملف بدونها |
| تحديد نوع كل ملف | `kind` (`movie` أو `episode` أو `extra`) و`ids`: معرّف `imdb` أو `tmdb` للفيلم أو **للمسلسل** (يكفي أيٌّ منهما)، وليس معرّف الحلقة أبدًا. للحلقة، ضع `season` و`episode` في العنصر نفسه (بجانب `kind`، وليس داخل `ids`)، بالترقيم الذي يستخدمه TMDB؛ و`episode_end` للملف الذي يحتوي على أكثر من حلقة | يبقى الملف غير مطابَق: يظهر الفيلم بعنوان ملفه، وتظهر الحلقة داخل مسلسل يحمل اسم الإصدار، مرقّمةً حسب ترتيب الملفات |
| الاحتفاظ بالقيمة `id` نفسها للملف إلى الأبد | حتى عندما يعيد تسميته | يصبح الملف المُعاد تسميته عنوانًا جديدًا ويفقد سجل المشاهدة |
| إرسال التغييرات فور حدوثها | الطلب `POST` نفسه للملفات الجديدة أو المتغيرة، و`DELETE /rex/feed/<name>/items` للملفات المحذوفة | تصبح المكتبة قديمة |
| إرسال المكتبة كاملةً بين حين وآخر | `PUT /rex/feed/<name>/snapshot`. يحذف rex كل ما لا تذكره اللقطة | الملفات التي فقد تطبيقك تتبعها تبقى في rex |
| قبول طلب WebDAV `DELETE` لملف | عندما يحذف أحدهم عنوانًا في تطبيق Plex، يطلب rex من تطبيقك حذف الملف أولًا | يبقى العنوان، ويقول تطبيق Plex إنه تعذّر حذفه |

## الخطوة 1. تثبيت rex {#step-1-install-rex}

**ما يفعله.** ينزّل rex إلى `~/rex` (أو `$HOME\rex` على Windows) ويشغّله كخدمة، مع كل ما تحتاجه الخطوات اللاحقة. لا تحتاج الخطوات التالية إلى إعادة تشغيل؛ أما الأقسام الاختيارية الواردة لاحقًا فقط فتحتاج إلى ذلك.

**لماذا هذا مهم.** rex هو ما تتواصل معه تطبيقات Plex لديك. أول تشغيل ينشئ `rex.db`، وهو يحتفظ بمكتباتك وكل ما يرسله تطبيقك وسجل مشاهدتك.

على Linux يمكنك تشغيل صورة Docker الخاصة بـ rex بدلًا من ذلك: انظر [تشغيل rex في Docker](#run-rex-in-docker).

+++ Linux و macOS
```bash
mkdir -p ~/rex && cd ~/rex
TAG=$(curl -fsSL 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1' | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -1)
P=$(uname -s | tr A-Z a-z)-$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/')
curl -fL "https://github.com/debridmediamanager/rex/releases/download/$TAG/rex-$TAG-$P.tar.gz" | tar xz --strip-components=1
```
+++ Windows
في PowerShell:

```powershell
New-Item -ItemType Directory -Force $HOME\rex | Out-Null; cd $HOME\rex
$tag = (Invoke-RestMethod 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1')[0].tag_name
curl.exe -fLO "https://github.com/debridmediamanager/rex/releases/download/$tag/rex-$tag-windows-amd64.zip"
tar -xf "rex-$tag-windows-amd64.zip" --strip-components=1; Remove-Item "rex-$tag-windows-amd64.zip"
```
+++

يأخذ هذا أحدث إصدار من rex لجهازك، وغالبًا يكون إصدارًا ليليًا (nightly).

اعثر على عنوان LAN الخاص بـ rex، أي عنوانه على شبكتك المنزلية. على Linux يطبع `hostname -I` عدة عناوين: خذ العنوان الذي على شبكتك المنزلية، لا العنوان الذي يبدأ بـ `172.17.` (Docker) أو `100.` (Tailscale). على macOS يطبعه `ipconfig getifaddr en0` (أو `en1` إذا لم يطبع الأول شيئًا). على Windows يسرده `ipconfig` باسم **IPv4 Address** تحت محوّل Wi-Fi أو Ethernet. **تكتب هذه الصفحة العنوان `192.168.1.20` في كل موضع: ضع عنوانك مكانه.** تصل تطبيقات Plex وتطبيقك وأوامرك إلى rex عبره.

**هل يعمل Plex Media Server على الجهاز نفسه؟** أنهِ أمر التشغيل أدناه بـ `--port 32500`، واستخدم `32500` في كل مكان يذكر فيه أمر أو إعداد المنفذ `32400`، بما في ذلك قاعدة جدار حماية Windows. ذلك لأن Plex يحتفظ بالمنفذ 32400 والمنافذ التي تستخدمها التطبيقات للعثور على الخوادم، وعلى أي منفذ آخر يترك rex هذه المنافذ لـ Plex. ستعرض تطبيقاتك عندها خادمين باسم الجهاز: rex هو الخادم المشارَك معك، واسم الحساب الجديد بجانبه. بعد أن يصبح rex على حساب Plex الخاص به ([الخطوة 3](#step-3-add-it-to-a-plex-account))، يمكنك إعادة تسميته: سجّل الدخول إلى Plex بذلك الحساب، وافتح **Settings** لـ rex، ثم **General**، وغيّر **Friendly name** واحفظ، ثم أعد تشغيل rex كما يلي. تعرضه تطبيقات Plex باسمه الجديد بعد إعادة التشغيل.

الآن اجعله خدمة:

+++ Linux
أنشئ `~/.config/systemd/user/rex.service`:

```bash
mkdir -p ~/.config/systemd/user
nano ~/.config/systemd/user/rex.service
```

```ini
[Unit]
Description=rex
After=network-online.target

[Service]
WorkingDirectory=%h/rex
EnvironmentFile=-%h/rex/rex.env
ExecStart=%h/rex/rex
Restart=always
RestartSec=5

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now rex
sudo loginctl enable-linger "$USER"
journalctl --user -u rex -f
```

**أمر تشغيل** rex هو سطر `ExecStart`، وتوضع المفاتيح في `~/rex/rex.env`، بمعدل `NAME=value` في كل سطر. بعد أي تغيير، يعيد الأمر `systemctl --user daemon-reload && systemctl --user restart rex` تشغيل rex. يعرض `journalctl --user -u rex -f` سجله. يُبقي `loginctl enable-linger` rex يعمل عند تسجيل الخروج.
+++ macOS
يشغّل `run.sh` rex داخل مجلده، ويشغّل LaunchAgent الملف `run.sh` عند تسجيل دخولك:

```bash
cp ~/rex/examples/run.sh.example ~/rex/run.sh
mkdir -p ~/Library/LaunchAgents
cat > ~/Library/LaunchAgents/com.rex.plist <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.rex</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$HOME/rex/run.sh</string></array>
  <key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$HOME/rex/rex.log</string>
  <key>StandardErrorPath</key><string>$HOME/rex/rex.log</string>
</dict></plist>
PLIST
launchctl load ~/Library/LaunchAgents/com.rex.plist
tail -F ~/rex/rex.log
```

**أمر تشغيل** rex هو السطر الأخير في `~/rex/run.sh`، وتوضع المفاتيح في `~/rex/rex.env`، بمعدل `NAME=value` في كل سطر. بعد أي تغيير، يعيد الأمر `launchctl kickstart -k gui/$(id -u)/com.rex` تشغيل rex. يعرض `tail -f ~/rex/rex.log` سجله.

يعمل rex طالما أنت مسجّل الدخول إلى الـ Mac. إذا كان الـ Mac يُعاد تشغيله تلقائيًا، فعّل تسجيل الدخول التلقائي (**System Settings**، ثم **Users & Groups**). إذا كان جدار حماية macOS مفعّلًا، فاسمح لـ rex عندما يسألك macOS، أو أضف `~/rex/rex` ضمن **Options** لجدار الحماية.
+++ Windows
افتح PowerShell **كمسؤول** وانتقل إلى مجلد rex بالأمر `cd $HOME\rex`. أولًا أنشئ `run.cmd`، وهو يشغّل rex داخل مجلده ويكتب سجله إلى `rex.log`. سيعرض عليك Notepad إنشاء الملف:

```powershell
notepad run.cmd
```

```bat
@echo off
cd /d "%~dp0"
rex.exe 2>> rex.log
```

احفظه. ثم اسمح لشبكتك بالمرور عبر جدار حماية Windows إلى منفذ rex والمنفذين الخاصين بالاكتشاف، واجعل Windows يشغّل rex في الخلفية عند بدء التشغيل، سواء سجّلت الدخول أم لا:

```powershell
New-NetFirewallRule -DisplayName rex -Protocol TCP -LocalPort 32400
New-NetFirewallRule -DisplayName "rex discovery" -Protocol UDP -LocalPort 32410,32414
$boot = New-ScheduledTaskTrigger -AtStartup; $boot.Delay = 'PT1M'
$watch = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$settings = New-ScheduledTaskSettingsSet -Priority 4 -ExecutionTimeLimit 0 -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType S4U
Register-ScheduledTask rex -Action (New-ScheduledTaskAction -Execute "$HOME\rex\run.cmd") -Trigger $boot, $watch -Principal $principal -Settings $settings
Start-ScheduledTask rex; Start-Sleep 3
Get-Content rex.log -Wait
```

**أمر تشغيل** rex هو سطر `rex.exe` في `run.cmd`، وتوضع المفاتيح فوقه، بمعدل `set NAME=value` في كل سطر. بعد أي تغيير، يعيد الأمر `Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex` في PowerShell كمسؤول تشغيل rex. يعرض `Get-Content $HOME\rex\rex.log -Wait` سجله.

هل شغّلت rex يدويًا في PowerShell؟ عندها يكون سجله في تلك النافذة وحدها، دون `rex.log`، ولا توجد مهمة تشغّله بعد إعادة التشغيل. يحتفظ rex بقاعدة بياناته وبمطالبته بالملكية في المجلد الذي يبدأ منه، لذلك فإن rex يبدأ من مجلد آخر يكون خادمًا جديدًا غير مطالَب به. أوقفه بـ Ctrl+C، ثم شغّله من جديد من مجلد rex بالخيارات نفسها، أو الأفضل أن تعد المهمة الموضحة أعلاه.

يعمل rex دون نافذة، فلا يوجد ما يمكن إغلاقه عن طريق الخطأ: يبدأه Windows بعد دقيقة من الإقلاع، سواء سجّل أحد الدخول أم لا، ويعيد المشغّل الثاني تشغيله خلال 5 دقائق إذا توقف. هل أعددت rex سابقًا بالمهمة القديمة التي تشغّله عند تسجيل الدخول في نافذة؟ احذفها أولًا، في PowerShell كمسؤول، بالأمر `Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex`، ثم نفّذ الكتلة أعلاه.

يشغّل `-Priority 4` rex كبرنامج عادي. دون هذا الخيار يمنح Windows المهمة أولوية منخفضة ويسحب ذاكرتها أولًا، فقد يتوقف Plex بينما تبقى ذاكرة الجهاز متاحة. المهمة التي أُنشئت من نسخة أقدم من هذه الصفحة تفتقر إليه. عيّنه مرة واحدة في PowerShell كمسؤول. يعيد السطر الثاني تشغيل rex:

```powershell
$t = Get-ScheduledTask rex; $t.Settings.Priority = 4; Set-ScheduledTask -InputObject $t
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

في PowerShell اكتب `curl.exe` حيثما تذكر هذه الصفحة `curl`، فالأمر `curl` الخاص بـ Windows PowerShell أمر مختلف.
+++

**ما الذي يجب أن تراه.** بين أول الأسطر:

```
INFO    seeded rex.db: an empty library named yourhost, machine=...
INFO    no source yet: a source registers itself once pointed at this server (PUT /rex/sources/{name}, docs/feed-api.md)
INFO    claim state: unclaimed
INFO    rex on http://192.168.1.20:32400  machine=...  items=0  parts=proxy
```

يسمّي rex نفسه باسم الجهاز، وتعرض تطبيقات Plex لديك هذا الاسم. الرسالة `no source yet` صحيحة: لم يسجّل أي تطبيق بعد. أبقِ السجل مفتوحًا.

## الخطوة 2. شاهده يعمل يدويًا {#step-2-see-it-work-by-hand}

**ما الذي تفعله؟** تقوم بدور تطبيقك لفيلم واحد، عبر خادم ملفات مؤقت وأمرين من `curl`.

**لماذا هي مهمة؟** تثبت أن rex يعمل على هذا الجهاز قبل أن يدخل تطبيقك في الصورة. إذا نجحت هذه الخطوة ولم ينجح تطبيقك، فالمشكلة في تطبيقك. تخطَّ هذه الخطوة إذا كان تطبيقك مُعدًّا من قبل.

تحتاج إلى `ffprobe` وخادم ويب صغير وملف فيديو واحد. تسجّل مجلد الملف لدى rex باسم `test`، ثم ترسل الملف إلى rex مع تحديد أنه فيلم Sintel (IMDb `tt1727587`، وTMDB `45745`) ومعه مخرجات ffprobe.

+++ Linux و macOS
ثبّت `ffprobe` و`jq` (`sudo apt install -y ffmpeg jq` على Linux، أو `brew install ffmpeg jq` على macOS). ضع الملف في مكان يستطيع خادم ويب صغير أن يقدّمه:

```bash
mkdir -p ~/rex-test/movies/Sintel.2010
cp /path/to/any-video.mkv ~/rex-test/movies/Sintel.2010/Sintel.2010.mkv
cd ~/rex-test
python3 -m http.server 8099 --bind 127.0.0.1 &
```

سجّله لدى rex:

```bash
curl -s -X PUT http://192.168.1.20:32400/rex/sources/test \
  -H 'Content-Type: application/json' -d '{"url": "http://127.0.0.1:8099"}'
```

أرسل الملف إلى rex:

```bash
P=movies/Sintel.2010/Sintel.2010.mkv
jq -n --arg p "$P" \
  --argjson probe "$(ffprobe -v quiet -print_format json -show_format -show_streams "$P")" \
  '{items: [{id: $p, path: $p, kind: "movie", ids: {imdb: "tt1727587", tmdb: 45745}, media_info: $probe}]}' \
| curl -s -X POST http://192.168.1.20:32400/rex/feed/test/items \
    -H 'Content-Type: application/json' --data-binary @-
```
+++ Windows
ثبّت `ffprobe` وPython بالأمرين `winget install Gyan.FFmpeg` و`winget install Python.Python.3.13`، ثم افتح نافذة PowerShell جديدة. ضع الملف في مكان يستطيع خادم ويب صغير أن يقدّمه:

```powershell
New-Item -ItemType Directory -Force $HOME\rex-test\movies\Sintel.2010 | Out-Null
Copy-Item C:\path\to\any-video.mkv $HOME\rex-test\movies\Sintel.2010\Sintel.2010.mkv
cd $HOME\rex-test
$server = Start-Process py '-m http.server 8099 --bind 127.0.0.1' -WindowStyle Hidden -PassThru
```

سجّله لدى rex:

```powershell
Invoke-RestMethod -Method Put http://192.168.1.20:32400/rex/sources/test -ContentType application/json -Body '{"url": "http://127.0.0.1:8099"}'
```

أرسل الملف إلى rex:

```powershell
$p = 'movies/Sintel.2010/Sintel.2010.mkv'
$probe = ffprobe -v quiet -print_format json -show_format -show_streams $p | Out-String | ConvertFrom-Json
$item = @{ id = $p; path = $p; kind = 'movie'; ids = @{ imdb = 'tt1727587'; tmdb = 45745 }; media_info = $probe }
Invoke-RestMethod -Method Post http://192.168.1.20:32400/rex/feed/test/items -ContentType application/json -Body (ConvertTo-Json @{ items = @($item) } -Depth 20)
```

يعرض PowerShell ردود rex على شكل قوائم بدلًا من JSON.
+++

**ماذا يفترض أن ترى؟** الرد هو `{"created":1,"updated":0,"held":0,"unchanged":0}`، ويطبع سجل rex:

```
INFO    FEED identified "Sintel.2010" -> movie tmdb:45745 (placed)
INFO    FEED test upsert: 1 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

أصبح Sintel الآن في **Movies**، ويُشغَّل من خلال خادم الويب الصغير. لا يستطيع أي تطبيق Plex فتح rex قبل [الخطوة 3](#step-3-add-it-to-a-plex-account)، لذا تتحقق هذه الخطوة من التغذية فقط.

**التنظيف** قبل المتابعة: حذف مصدر الاختبار يزيل كل ما أرسله. يرد الطلب الأول بمسار `confirm`؛ أرسل طلب `DELETE` إلى هذا المسار خلال خمس دقائق.

+++ Linux و macOS
```bash
curl -s -X DELETE http://192.168.1.20:32400/rex/sources/test
curl -s -X DELETE "http://192.168.1.20:32400/rex/sources/test/confirm/<code from the answer>"
kill %1
```
+++ Windows
```powershell
Invoke-RestMethod -Method Delete http://192.168.1.20:32400/rex/sources/test
Invoke-RestMethod -Method Delete "http://192.168.1.20:32400/rex/sources/test/confirm/<code from the answer>"
Stop-Process -InputObject $server
```
+++

**إن لم ينجح الأمر.**

- `"held":1`: `media_info` مفقود أو لا يحتوي على أي مسارات (streams). تحقّق من أن `ffprobe` طبع JSON للملف.
- رد يحتوي على `rejected`: الملف ليس فيديو بحسب امتداده، أو هو عينة (sample)، أو لا يحتوي على `id` أو `path`، أو أن المسار مشوّه، أو أن `id` آخر مرتبط بالفعل بهذا المسار. يوضح الرد وسجل rex كل سبب.
- `404 no such source`: لم يُنفَّذ الطلب `PUT /rex/sources/test` أولًا.

## الخطوة 3. أضفه إلى حساب Plex {#step-3-add-it-to-a-plex-account}

**ما الذي يفعله.** يسجّل rex في حساب Plex، كما لو كان خادم Plex Media Server حقيقيًا، ويشاركه مع حسابك الخاص.

**لماذا هذا مهم.** يأخذ rex اسم كل عنوان وملصقه وملخصه وأسماء حلقاته من بيانات Plex الوصفية نفسها، ولا يمكنه طلب هذه البيانات إلا بعد أن يصبح على حساب. ما يرسله تطبيقك قبل التسجيل يُسمّى بمجرد وصوله، ولا يقدّم Fix Match أي شيء قبل ذلك. كما أن التسجيل يزيل تنبيه "unclaimed"، وهو ضروري قبل [استخدام rex خارج منزلك](#use-it-outside-your-home-optional).

**استخدم حسابًا جديدًا لهذا الغرض، لا حسابك الشخصي.** rex ليس من صنع Plex، وقد تتخذ Plex إجراءً ضد أي حساب يسجّله. أبقِ حسابك الحقيقي، بما فيه سجل المشاهدة والأصدقاء وأي Plex Pass، بعيدًا عن هذا الأمر: أنشئ حسابًا مجانيًا جديدًا على [plex.tv](https://www.plex.tv) ببريد إلكتروني لا تستخدمه في أي مكان آخر، وسجّل rex على هذا الحساب، ثم شارِك rex مع حسابك الخاص. بعدها تشاهد وأنت مسجّل بهويتك، كما تشاهد خادم صديق. لن يعرض rex أي محتوى قبل إكمال هذه الخطوة.

### تسجيل rex على الحساب الجديد {#register-rex-on-the-fresh-account}

1. سجّل الدخول إلى [plex.tv](https://www.plex.tv) **بالحساب الجديد**، وافتح [plex.tv/claim](https://www.plex.tv/claim) وانسخ الرمز. تنتهي صلاحيته بعد حوالي خمس دقائق.
2. على الجهاز الذي يعمل عليه rex (`curl.exe` على ويندوز):

   ```bash
   curl -X POST "http://192.168.1.20:32400/myplex/claim?token=claim-xxxxxxxxxxxx"
   curl -s http://192.168.1.20:32400/identity
   ```

**ما يجب أن تراه.** الأمر الثاني يعرض `claimed="1"`، وملف `claim_state.json` موجود في مجلد rex. احتفظ بنسخة احتياطية من هذا الملف: بدونه سيحتاج rex إلى ربط جديد، ويرفض rex ربطًا ثانيًا ما دام الملف موجودًا. من الآن فصاعدًا تصل العناوين مع أسمائها وملصقاتها، دون الحاجة إلى إعادة تشغيل.

**إن لم يحدث ذلك.**

- يرد الأمر الأول بالرمز `409` مع `rex: already claimed`: rex مرتبط بحساب Plex من قبل.
- يرد بـ `500 Internal Server Error` ويسجّل rex الرسالة `claim exchange failed`: الرمز انتهت صلاحيته أو استُخدم من قبل. احصل على رمز جديد من [plex.tv/claim](https://www.plex.tv/claim).

### شاركه مع حسابك الخاص {#share-it-with-your-own-account}

1. ما زلت مسجّلاً بالحساب الجديد، افتح [app.plex.tv](https://app.plex.tv)، ثم **Settings** (المفتاح الإنجليزي)، ثم **Manage Library Access** و**Grant Library Access**.
2. أدخل اسم المستخدم أو البريد الإلكتروني لحسابك، واختر خادم rex والمكتبتين **Movies** و**TV Shows**، ثم أرسل الدعوة.
3. سجّل الخروج، ثم سجّل الدخول باسم **حسابك أنت**، واقبل الدعوة. تصلك الدعوة بالبريد الإلكتروني وأيضاً داخل app.plex.tv.

![صفحة Manage Library Access في إعدادات app.plex.tv، مع زر Grant Library Access](../assets/rex/20-plex-manage-library-access.webp)

![نافذة Grant Library Access مع تحديد Movies وTV Shows لخادم rex](../assets/rex/21-plex-grant-library-access.webp)

**ما الذي يجب أن تراه.** عند تسجيل الدخول بحسابك، تعرض تطبيقات Plex خادم rex بجانب خوادمك الخاصة، مع المكتبتين. سجلّ المشاهدة على rex خاص بك: يُحفظ منفصلاً عن سجلّ الحساب الجديد. شاركه بالطريقة نفسها مع أي شخص آخر في منزلك.

## الخطوة 4. ربط تطبيقك {#step-4-connect-your-app}

**ما الذي تفعله.** توجّه تطبيقك إلى rex. يسجّل تطبيقك نفسه، ثم يرسل مكتبته كاملة، ثم يرسل كل تغيير فور حدوثه.

**لماذا هذا مهم.** هذه هي الصلة الوحيدة بين الاثنين. ليس لدى rex إعداد خاص بتطبيقك: تطبيقك هو من يجد rex، وليس العكس.

أعطِ تطبيقك عنوان rex، وهو `http://192.168.1.20:32400`. طريقة إدخاله تختلف حسب تطبيقك.

**ما الذي يجب أن تراه.** تطبع سجلات rex، تحت الاسم الذي سجّل به تطبيقك:

```
INFO    SOURCES myapp registered at http://192.168.1.20:8080
INFO    SOURCES PUT /rex/sources/myapp -> 200
INFO    FEED myapp upsert: 0 created, 0 updated, 200 held, 0 unchanged, 0 rejected
INFO    FEED identified "Some.Movie.2019.1080p" -> movie tmdb:12345 (placed)
INFO    FEED myapp upsert: 180 created, 0 updated, 20 held, 0 unchanged, 0 rejected
```

يقرأ rex كل ملف من العنوان الموجود في سطر `registered at`، لذا يجب أن يصل rex إلى تطبيقك هناك. ويعيد rex كتابة هذا السطر فقط عندما يتغير العنوان. الملفات `held` تنتظر مخرجات ffprobe، وتظهر فور أن يرسلها تطبيقك. يمكنك في أي وقت التحقق مما لدى rex من تطبيقك (على Windows، استخدم `curl.exe` بدون `| head -c 600`):

```bash
curl -s http://192.168.1.20:32400/rex/sources                # the apps that registered, and their addresses
curl -s http://192.168.1.20:32400/rex/feed/myapp/items | head -c 600   # what is shown
curl -s http://192.168.1.20:32400/rex/feed/myapp/held  | head -c 600   # what waits for ffprobe output
```

**إذا لم يحدث ذلك.**

- لا شيء على الإطلاق في سجل rex: لم يصل تطبيقك إلى rex أبدًا. تحقق من العنوان الذي أدخلته في تطبيقك، ومن أن منفذ rex مفتوح بين الجهازين.
- تصل الملفات لكن لا تظهر أي أسطر `identified`: تطبيقك لا يرسل `kind` و`ids` (والملفات المعلقة وعمليات إعادة الإرسال غير المتغيرة لا تطبع شيئًا أيضًا). ستبقى هذه العناوين بلا تطابق حتى يفعل ذلك. ومع ذلك يمكنك إصلاح عنوان واحد يدويًا باستخدام **Fix Match** في تطبيق Plex مسجّل الدخول بالحساب الجديد. أما حسابك الشخصي، الذي يُشارَك معه rex، فيُرفض.
- تظهر العناوين لكن لا شيء يُشغَّل: لا يستطيع rex الوصول إلى تطبيقك عند العنوان الموجود في `registered at`. يتحقق صف `upstream failed` في [عندما يحدث خطأ ما](#when-something-is-wrong) من ذلك.

## الخطوة 5. شاهد شيئًا {#step-5-watch-something}

**ما الذي يفعله.** يفتح rex في تطبيق Plex، تماماً كما تفتح أي خادم Plex آخر.

**لماذا هو مهم.** هذه هي الغاية من الإعداد كله. كما أنه يثبت الحلقة الأخيرة: قراءة rex لملف من تطبيقك أثناء المشاهدة.

افتح تطبيق Plex على هاتف أو تلفاز أو حاسوب **على الشبكة المنزلية نفسها**. سيظهر rex تحت اسم الجهاز، مع **Movies** و**TV Shows**. اختر فيلماً واضغط على تشغيل.

![تطبيق Plex يعرض Movies و TV Shows لخادم rex في الشريط الجانبي إلى جانب شبكة من الأفلام](../assets/rex/10-plex-server-libraries.webp)

في المنزل لا يلزم شيء آخر: تطبيقات Plex تجد rex عبر الاكتشاف المحلي الخاص بـ Plex وتتصل به عبر شبكتك. يتطلب ذلك أن يكون الجهاز على الشبكة نفسها التي يوجد عليها rex (وليس شبكة Wi-Fi للضيوف أو VLAN منفصلة). يعمل الاكتشاف على المنفذين UDP 32410 و32414، لذا يجب أن يسمح جدار الحماية على جهاز rex بمرورهما (على Windows، تتكفل بذلك قواعد جدار الحماية في الخطوة 1). يجيب rex على الاكتشاف عندما يستخدم المنفذ 32400. إذا نقلت rex إلى المنفذ 32500 لأن Plex يعمل على الجهاز نفسه، فإن الاكتشاف يُترك لذلك الـ Plex، وتجد التطبيقات rex عبر حساب Plex الذي [تشاركه معه](#share-it-with-your-own-account). يعمل app.plex.tv في متصفح الويب في المنزل أيضاً، عبر عنوان HTTPS الذي يمنحه [rex-direct](#rex-direct) لـ rex بعد المطالبة به (rex nightly 2026.11.02 أو أحدث). في المرة الأولى، سيسألك Chrome إن كان يُسمح لـ app.plex.tv بالوصول إلى الأجهزة على شبكتك المحلية: اسمح بذلك. الصفحة `http://192.168.1.20:32400/web` ليست Plex Web: فليس لدى rex تطبيق ويب خاص به، والصفحة تكتفي بإخبارك إن كان rex مطالَباً به وأين تشاهد.

**ما الذي يجب أن تراه.** ملصقات وعناوين وسنوات كما في أي خادم Plex. يبدأ التشغيل خلال بضع ثوانٍ.

قد تصادف أمرين:

- **"yourhost server is unclaimed and not secure".** تقول تطبيقات Plex هذا عن أي خادم غير مرتبط بحساب Plex، ولا يشغّل rex شيئاً قبل أن يُربط بحساب. نفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account).
- **"This server is not powerful enough to convert video".** إذا فشلت كل العناوين على كل الأجهزة، فتحقق من سجل rex مباشرة بعد ضغطك على تشغيل: إذا ظهر `upstream failed` أو `502` هناك، فهذا يعني أن rex لا يستطيع الوصول إلى تطبيقك، ولن ينفعك FFmpeg في ذلك. يوضح الصف `upstream failed` في [عند حدوث خطأ](#when-something-is-wrong) ما يجب فعله. أما إذا فشلت بعض الملفات فقط، وغالباً فقط في متصفح الويب، فالجهاز لا يستطيع تشغيلها كما هي، وغالباً بسبب صوت AC3 أو DTS. تطبيقات Plex على التلفاز والهاتف تشغّل معظم الملفات كما هي. لتشغيل كل شيء على كل الأجهزة، أعدّ [تحويل الفيديو](#converting-video-optional).

**الحذف يحذف عند تطبيقك.** عند تسجيل الدخول بالحساب الجديد، يؤدي **Delete** على عنوان في تطبيق Plex إلى أن يطلب rex من تطبيقك حذف الملف، كما يوضح [ما يجب أن يفعله تطبيقك](#what-your-app-must-do). الحسابات التي شاركت معها rex لا تستطيع الحذف. لإيقاف الحذف: في app.plex.tv بالحساب الجديد، افتح **Settings**، ثم **Library** لخادم rex، ثم **Show Advanced**، وألغِ تحديد **Allow media deletion** واحفظ.

![إعدادات Library لخادم rex مع Show Advanced مفتوحاً وAllow media deletion محاطاً بإطار](../assets/rex/32-plex-allow-media-deletion.webp)

الملف الذي يزيله تطبيقك ينتقل إلى سلة المهملات الخاصة بالمكتبة كما في Plex: يبقى غير متاح مع سجل مشاهدته، ويعود كما كان إذا أرسله تطبيقك مرة أخرى. يزيله **Empty Trash** على المكتبة نهائياً، والخيار **Empty trash automatically after every scan** (Settings، Library) وهو معطّل، يفعل ذلك تلقائياً.

يذهب كل ملف إلى **Movies** أو **TV Shows** حسب `kind` الذي أرسله تطبيقك. الملف الذي لا يحمل `kind` يُحدَّد حسب مجلده الأول: `shows` تذهب إلى TV Shows، وأي شيء آخر إلى Movies.

لمنح مجلد مكتبات خاصة به، يضيف تطبيقك `directories` إلى تسجيله، مسمياً المجلد الأول من مسارات الملفات وعناوين المكتبات: `{"url": ..., "directories": [{"name": "anime", "shows": "Anime", "movies": "Anime Movies"}]}`، ويكفي عنوان واحد منهما. يُنشئ rex هذه المكتبات عند تسجيل تطبيقك وينقل إليها ما يحويه ذلك المجلد بحالته: سجل المشاهدة وFix Match والتعديلات تبقى كما هي. يُتخطى الإدخال المعيب ويُدرج تحت `ignored` في الرد مع السبب. يمكنك إعادة تسميتها في تطبيق Plex كما تشاء. إذا حذفتها تبقى محذوفة، وتعود ملفاتها إلى Movies أو TV Shows، إلى أن تضيفها من جديد بـ**Add Library** التي تعرض قائمة مجلدات تطبيقك. يشرح [المكتبات التي يصرّح بها المصدر](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md#libraries-a-source-declares) القواعد.

**انسخ احتياطياً** الملف `rex.db` في مجلد rex (يحوي مكتبتك وسجل مشاهدتك وتسجيل دخول تطبيقك، فاحفظه بعيداً عن الآخرين)، والملف `claim_state.json`، وبعد أن يمنح rex-direct لـ rex اسماً، الملف `rex-direct.json` (مفتاح شهادته):

+++ Linux و macOS
```bash
sudo apt install -y sqlite3    # once, on Linux; macOS has it
mkdir -p ~/rex-backup
sqlite3 ~/rex/rex.db ".backup $HOME/rex-backup/rex.db"
cp ~/rex/*.json ~/rex-backup/
```
+++ Windows
لا يحوي Windows الأداة `sqlite3`، لذا في PowerShell بصلاحيات المسؤول أوقف rex لحظة، مع تعطيل مهمته حتى لا يعيد تشغيله أثناء النسخ، ثم انسخ `rex.db` مع الملفين اللذين يبدآن بالاسم نفسه بجانبه:

```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
New-Item -ItemType Directory -Force $HOME\rex-backup | Out-Null
Copy-Item $HOME\rex\rex.db*, $HOME\rex\*.json $HOME\rex-backup
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++

في Docker تقع الملفات في `~/rex/config`، ولا يقرؤها إلا root. انسخ من داخل الحاوية بالأمر `docker exec rex sqlite3 /config/rex.db ".backup /config/rex.db.bak"`، ثم `mkdir -p ~/rex-backup && sudo cp ~/rex/config/rex.db.bak ~/rex/config/*.json ~/rex-backup/`.

يعيد [استعادة نسخة احتياطية](#restore-a-backup) الملفات إلى مكانها.

لقد انتهيت. الأقسام التالية اختيارية.

## الاستخدام خارج منزلك (اختياري) {#use-it-outside-your-home-optional}

**ما تفعله.** تمنح rex عنوان HTTPS تستطيع تطبيقات Plex خارج المنزل الوصول إليه، وتخبر plex.tv بهذا العنوان.

**لماذا هو مهم.** خارج المنزل، لا يتصل app.plex.tv إلا بعنوان HTTPS، وتفضّل تطبيقات Plex الأخرى هذا النوع أيضاً. يستطيع خادم Plex الحقيقي أن يعود إلى مرحّل Plex عند الحاجة، أما rex فلا يستطيع ذلك، لذلك عليك أن تختار طريقة الوصول إليه. يجب أولاً [ربط](#step-3-add-it-to-a-plex-account) rex بحساب Plex. ويجب على أي وكيل يواجه الإنترنت أن يمنع المسار `/rex/`: راجع [إبقاء المنفذ خاصاً](#keep-the-port-private).

**Plex Pass.** يعمل Plex Web خارج المنزل دون Plex Pass أو Remote Watch Pass على أي من الحسابين. لم تُختبر تطبيقات Plex الأخرى خارج المنزل.

في وضع الوكيل الافتراضي، تحدّ سرعة **الرفع** في اتصال منزلك من جودة التشغيل خارج المنزل. وكدليل تقريبي، يكفي رفع بسرعة 20 Mbit/s لتشغيل ملف واحد بدقة 1080p من نوع WEB-DL، وليس ملف remux.

| وضعك | الخيار المناسب | السبب |
|---|---|---|
| لدى جهاز التوجيه عنوان IP عام ويمكنك توجيه منفذ | **[rex-direct](#rex-direct)** (الأبسط) | مفعّل افتراضياً: منفذ واحد يُوجَّه. يمنح DMM الـ rex اسماً وشهادة، ويُبقي الاسم موجهاً إلى عنوان IP المنزلي |
| يمكنك تثبيت Tailscale على الأجهزة التي تشاهد عليها | **[Tailscale serve](#tailscale-serve)** (الأفضل) | لا شيء تفتحه في جهاز التوجيه، ويعمل خلف أي اتصال إنترنت. تُجدَّد الشهادة تلقائياً، ولا يستطيع أحد خارج tailnet الوصول إلى rex |
| أجهزة دون Tailscale (تلفاز صديق، أو فندق)، ولدى جهاز التوجيه عنوان IP عام | **[Caddy](#caddy)** مع نطاقك الخاص، أو مع اسم مجاني من `sslip.io` | اتصال مباشر دون وسيط، وشهادة مجانية تُجدَّد تلقائياً. توجّه المنفذ 443 |
| لا يملك اتصالك عنوان IPv4 عاماً (CGNAT أو DS-Lite، وهو شائع في الكابل والهاتف المحمول وبعض مزودي الألياف) لكن لديه IPv6 | **[rex-direct عبر IPv6](#rex-direct-over-ipv6)** | لا توجيه منفذ ولا حاجة لاستئجار شيء: تسمح للمنفذ 32400 عبر IPv6. يجب أن تملك الأجهزة التي تشاهد عليها IPv6 أيضاً، وهو متوفر في معظم شبكات الهاتف المحمول |
| اتصالك لا يملك عنوان IP عاماً إطلاقاً، أو تشاهد على شبكات دون IPv6، وأجهزة دون Tailscale | **[VPS صغير](#a-small-vps)** | لا يملك rex مرحّلاً ولن يحصل على واحد. خادم VPS مستأجر يملك عنواناً عاماً، ونفق ينقل كل شيء إلى rex بالسرعة الكاملة للـ VPS |

غير موصى بها:

- **Cloudflare Tunnel.** في اختبار للوكيل، أسقط النفق أول ترويسة `Range` فأرسل rex الملف كاملاً. مع [التنزيل المباشر](direct-download.md)، قد يتبع المشغّل رابط المزود ويتجاوز النفق للفيديو. أما التحويلات والملفات المقدَّمة دون إعادة توجيه فما زالت تمر عبر rex والنفق. وفي وضع `redirect-only` تفشل تلك التشغيلات. ويظل المشغّل يحصل على الملصقات وتفاصيل المكتبة من rex عبر النفق في كل الأوضاع.
- **Tailscale Funnel وngrok وغيرها من الأنفاق المستضافة.** تفرض حدوداً على عرض النطاق أو البيانات الشهرية، وفيلم واحد يستهلكها بسرعة. كما ينشر Tailscale Funnel كل rex بما فيه واجهة برمجة التغذية، فيستطيع أي شخص على الإنترنت الإضافة إلى مكتبتك أو الحذف منها.
- **توجيه المنفذ 32400 دون rex-direct أو شهادة خاصة بك.** ستحصل تطبيقات Plex على عنوان HTTP عادي، ويرفضه app.plex.tv.

### rex-direct

ريكس-دايركت هو رد DMM على plex.direct، وهو مفعّل افتراضياً. على جهاز التوجيه (الراوتر) لديك، وجّه المنفذ 32400 (TCP) إلى جهاز rex. هذا كل شيء، ولا تحتاج إلى إعادة تشغيل أي شيء.

وجّه هذا المنفذ فقط. أي منفذ آخر يسمح به جهاز التوجيه، وعلى رأسها Windows Remote Desktop (RDP، المنفذ 3389)، يصبح مفتوحاً للإنترنت كله أيضاً. للوصول إليه استخدم Tailscale أو شبكة VPN أخرى بدلاً من ذلك.

بعد المطالبة بـ rex، يمنحه DMM اسمين: `<hash>.rex-direct.debridmediamanager.com`، ويشير إلى عنوان IP العام لمنزلك، و`lan.<hash>.rex-direct.debridmediamanager.com`، ويشير إلى عنوان IP الخاص بـ rex داخل الشبكة المحلية، مع شهادة لكلا الاسمين. تستغرق الشهادة الأولى بضع دقائق؛ وسجل rex يوضح أنها قيد الإصدار، ثم يعرض كل اسم في سطر `rex-direct:`. يتم التقاط عنوان IP المنزلي الجديد وتجديدات الشهادات تلقائياً. يمكن لحساب Plex واحد أن يحتوي على عشرة أسماء rex-direct كحد أقصى. في المنزل، يمكن لتطبيقات Plex، بما فيها app.plex.tv، استخدام اسم `lan.`، الذي يصل إلى rex مباشرة عبر شبكتك، لذا فإن توجيه المنفذ مطلوب فقط عندما تكون خارج المنزل. في app.plex.tv، اسمح بالوصول إلى الأجهزة على شبكتك المحلية عندما يطلب ذلك Chrome، وإلا سيعود التطبيق إلى الاسم العام الذي يحتاج إلى توجيه المنفذ. يتحقق قسم [ما الذي يجب أن تراه](#what-you-should-see) من الاسمين معاً.

إذا كان جهاز التوجيه لديك يوجّه منفذاً خارجياً مختلفاً إلى rex، فأضف المفتاح `REX_DIRECT_PORT=<that port>` كما يوضح [الخطوة 1](#step-1-install-rex) لنظامك، ثم أعد تشغيل rex. توجيه المنفذ لا يفتح واجهة برمجة تطبيقات الخلاصة: راجع [أبقِ المنفذ خاصاً](#keep-the-port-private).

### rex-direct عبر IPv6 {#rex-direct-over-ipv6}

لاتصال بدون عنوان IPv4 عام (CGNAT أو DS-Lite) ولكن لديه IPv6. بعد أن يتصل DMM بـ rex عبر عنوان IPv6 الخاص به ويجد الخادم نفسه هناك، يوجّه اسم rex-direct الخاص بـ rex إلى هذا العنوان أيضًا. تحتاج إلى rex بالإصدار الليلي 2026.11.08 أو أحدث، وفي Docker تحتاج إلى host networking.

لا يوجد إعادة توجيه للمنافذ في IPv6، ولا ربط للمنافذ أيضًا: يجب أن يستخدم rex المنفذ نفسه من الداخل والخارج، لذا اترك `REX_DIRECT_PORT` غير مضبوط. في جدار الحماية الخاص بجهاز التوجيه، اسمح بالاتصالات الواردة عبر TCP على المنفذ 32400 إلى جهاز rex عبر IPv6. يعرض rex عنوان IPv6 الخاص به بعد دقيقة من بدء تشغيله (أو من المطالبة به)، ثم كل 6 ساعات، لذا أضف القاعدة قبل تشغيل rex، أو أعد تشغيله بعد إضافتها. بعد دقيقة تقريبًا، يُظهر السجل العنوانين معًا:

```
rex-direct: https://<hash>.rex-direct.debridmediamanager.com:32400 -> <IPv4> and <IPv6>
```

إذا لم يظهر أي سطر يحتوي على `and <IPv6>` خلال بضع دقائق، فهذا يعني أن DMM لم يستطع الوصول إلى rex عبر IPv6: تحقّق من قاعدة جدار الحماية، ومن أن rex في Docker يستخدم host networking. على Windows، يعرض rex عنوان IPv6 المؤقت الخاص بـ Windows، والذي يستبدله Windows تقريبًا يوميًا: أوقف العناوين المؤقتة باستخدام الأمر `netsh interface ipv6 set privacy state=disabled` في PowerShell بصلاحيات المسؤول، ثم أعد تشغيل rex حتى يعرض العنوان الثابت. أما `<IPv4>` في ذلك السطر فهو العنوان المشترك لمزود الخدمة، ولا يصل إلى rex، لذا يجب أن تكون الأجهزة التي تشاهد عليها متصلة بـ IPv6 أيضًا. معظم شبكات الهاتف المحمول تدعم IPv6؛ أما شبكة الفندق أو المكتب التي تدعم IPv4 فقط فلا يمكنها الوصول إلى rex بهذه الطريقة.

### Tailscale serve

ثبّت [Tailscale](https://tailscale.com/download) على جهاز rex والأجهزة التي تشاهد عليها، وسجّل الدخول بنفس الحساب. ثم على جهاز rex:

```bash
sudo tailscale serve --bg 32400
```

على Windows، شغّله في PowerShell كمسؤول بدون `sudo`. على macOS، استخدم [أداة سطر الأوامر](https://tailscale.com/kb/1080/cli) الموجودة في تطبيق Tailscale بدون `sudo`.

ستطبع العنوان، مثلاً `https://myhost.tailnet.ts.net`. أعطِه لـ rex مع إضافة `:443` في آخره: أضف إلى أمر التشغيل الخاص بـ rex من [الخطوة 1](#step-1-install-rex) الخيار `--announce-url https://myhost.tailnet.ts.net:443`، ثم أعد تشغيل rex.

كل من في tailnet الخاص بك، بما في ذلك أي شخص تشارك معه هذا الجهاز، يستطيع استخدام feed API الخاص بـ rex. شارك الجهاز فقط مع أشخاص تثق بهم.

### Caddy

تحتاج إلى توجيه المنفذ 443 على جهاز الراوتر إلى جهاز rex، وإلى اسم يشير إلى عنوان IP الخاص بمنزلك:

- **نطاقك الخاص:** سجل `A` مثل `rex.example.com` يشير إلى عنوان IP الخاص بمنزلك.
- **بدون نطاق:** استخدم `1-2-3-4.sslip.io` مع أرقام عنوان IP العام لديك (يعرضه الأمر `curl -s ifconfig.me`). إذا تغيّر عنوان IP، حدّث الاسم.

ثبّت [Caddy](https://caddyserver.com/docs/install) وضع فيه ملف Caddyfile التالي (`/etc/caddy/Caddyfile` مع حزمة Caddy على Linux. أما على macOS وWindows فيكون الملف اسمه `Caddyfile` في مجلد خاص به، ويقرؤه الأمر `caddy run` عند تشغيله داخل هذا المجلد):

```
rex.example.com {
	respond /rex/* 403
	reverse_proxy 192.168.1.20:32400
}
```

يُبقي `respond /rex/* 403` واجهة API الخاصة بالخلاصة بعيدة عن الإنترنت، وتبقى تطبيقك قادراً على الوصول إلى rex مباشرة. ثم أعد تحميل Caddy بالأمر `sudo systemctl reload caddy` مع حزمة Linux. على macOS وWindows، شغّل `caddy run` داخل مجلده بدلاً من ذلك، وأبقه يعمل بالطريقة نفسها التي تُبقي بها [الخطوة 1](#step-1-install-rex) تطبيق rex يعمل. وعلى Windows، اسمح أيضاً بمرور منفذ TCP 443 عبر جدار الحماية كما تفعل الخطوة 1 مع المنفذ 32400. بعد ذلك، أضف `--announce-url https://rex.example.com:443` في نهاية أمر تشغيل rex، ثم أعد تشغيل rex.

### خادم VPS صغير {#a-small-vps}

للاتصال الذي لا يملك أي IP عام، أو عند المشاهدة على شبكات لا تدعم IPv6: يحمل الخادم الافتراضي الخاص (VPS) عندها كل البث الذي يمر عبر rex، بدلاً من [rex-direct عبر IPv6](#rex-direct-over-ipv6). لا يملك rex خادم تحويل (relay) ولن يحصل عليه، لذا يحلّ محل جهاز التوجيه الخاص بك خادم تستأجره: فهو يملك الـIP العام، ونفق (tunnel) من جهاز rex يحمل كل شيء إلى rex. أي VPS يملك IPv4 عاماً يصلح، بتكلفة بضعة يوروهات شهرياً. **اختر خطة يغطي حجم حركة مرورها الشهري ما تشاهده خارج المنزل:** كل بايت يمر عبره، والخطة ذات السعة الصغيرة ستنفد بسرعة.

ستحتاج إلى IP الخادم (`1.2.3.4` في ما يلي)، وفتح المنافذ 443 و80 و7000 عليه، وسلسلة عشوائية طويلة للنفق (`openssl rand -hex 32`).

**على الخادم الافتراضي (VPS)**، ثبّت [frp](https://github.com/fatedier/frp/releases) (برنامج `frps`) و[Caddy](https://caddyserver.com/docs/install). أنشئ `frps.toml`:

```toml
bindPort = 7000
auth.token = "your-long-random-string"
proxyBindAddr = "127.0.0.1"
```

يُبقي `proxyBindAddr` طرف النفق على الـloopback الخاص بالخادم، فلا يصل الإنترنت إلى rex إلا عبر Caddy. أنشئ `/etc/caddy/Caddyfile`، مع استخدام IP الخادم بصيغة `1-2-3-4.sslip.io` (اسم مجاني يشير دائماً إلى ذلك الـIP) أو نطاقك الخاص الموجَّه إليه:

```
1-2-3-4.sslip.io {
	respond /rex/* 403
	reverse_proxy 127.0.0.1:32400
}
```

يُبقي `respond /rex/* 403` واجهة برمجة الـfeed بعيدة عن الإنترنت. شغّل `frps -c frps.toml` كخدمة، ثم نفّذ `sudo systemctl reload caddy`.

**على جهاز rex**، ثبّت frp أيضاً (برنامج `frpc`) وأنشئ `frpc.toml`:

```toml
serverAddr = "1.2.3.4"
serverPort = 7000
auth.token = "your-long-random-string"

[[proxies]]
name = "rex"
type = "tcp"
localIP = "192.168.1.20"
localPort = 32400
remotePort = 32400
```

شغّله كخدمة: على Linux، مثلاً `~/.config/systemd/user/frpc.service` مع `ExecStart=%h/frp/frpc -c %h/frp/frpc.toml` و`Restart=always`؛ وعلى macOS وWindows، شغّل `frpc -c frpc.toml` بالطريقة نفسها التي يُشغَّل بها rex في [الخطوة 1](#step-1-install-rex). ثم أضف إلى أمر تشغيل rex في نهايته `--announce-url https://1-2-3-4.sslip.io:443`، وأضف المفتاح `REX_DIRECT_URL=off` (خلف CGNAT لا يصل IPv4 الخاص باسم rex-direct إلى rex، لذا لا ينبغي لـplex.tv أن يدرجه)، ثم أعد تشغيل rex. عندها يمر app.plex.tv في المنزل عبر الخادم أيضاً، بينما تتصل تطبيقات Plex الأخرى في المنزل بـrex مباشرة.

### ما الذي يجب أن تراه {#what-you-should-see}

```bash
curl -s https://lan.<hash>.rex-direct.debridmediamanager.com:32400/identity
```

تُظهر صفحة XML قصيرة فيها `machineIdentifier` الخاص بـ rex على جهاز الكمبيوتر في المنزل، ولا يُظهر `curl` أي شيء عندما يكون العنوان أو شهادته خاطئة. استخدم عنوانك الخاص: يسجّله rex عند التشغيل بهذا الشكل `rex-direct: https://lan.<hash>.rex-direct.debridmediamanager.com:32400 -> 192.168.1.20 (LAN)` (مع `REX_DIRECT_URL=off` لن يظهر هذا السطر). افتح عنوانك الخارجي مع إضافة `/identity` إليه في متصفح الهاتف مع إيقاف Wi-Fi. إذا كنت تستخدم rex-direct فهو سطر `rex-direct:` الآخر الذي يكتبه rex، وإذا كنت تستخدم Tailscale serve فالعنوان `https://myhost.tailnet.ts.net`، ولن يفتحه الهاتف إلا مع تشغيل Tailscale. تُظهر الصفحة صفحة XML قصيرة دون أي تحذير بشأن الشهادة.

إذا فشل الهاتف، فقد يكون السبب أن المنفذ غير مُحوَّل (أو غير مسموح به [عبر IPv6](#rex-direct-over-ipv6))، أو أن اتصالك خلف CGNAT دون IPv6، أو أن الوصول إلى rex يتم عبر IPv6 فقط وشبكة الهاتف لا تدعمه، أو أن شهادة rex-direct ما زالت قيد الإصدار (يذكر سجل rex ذلك أثناء حدوثه).

يذكر سجل rex العناوين التي يعلنها:

```
INFO    heartbeat every 600s for machine ... -> https://myhost.tailnet.ts.net:443,http://192.168.1.20:32400
```

يطبع rex هذا عند كل تشغيل. وتظهر المشكلات لاحقاً على هيئة `heartbeat failed` أو `announced but NOT visible`. وإلا فإن الخادم يسرد هذه العناوين على plex.tv، وتختار تطبيق Plex البعيد عن المنزل العنوان الذي يستطيع الوصول إليه. إذا سجّل rex الرسالة `waiting for a claim`، فنفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account) أولاً.

## سجل مشاهداتك من خادم Plex آخر (اختياري) {#your-watch-history-from-another-plex-server-optional}

هل شاهدت من قبل على خادم Plex آخر؟ بعد أن تصبح مكتبتك في rex، يمكنك [نقل سجل مشاهدتك](import-watched.md)، فينسخ ما شاهدته ومكان توقفك وتقييماتك بالنجوم من هناك، لكل شخص على حدة.

## تحويل الفيديو (اختياري) {#converting-video-optional}

**ما وظيفته.** تتيح لـ rex تحويل ما لا يستطيع الجهاز تشغيله، تماماً كما يفعل Plex.

**لماذا هو مهم.** بدونه، إذا لم يستطع الجهاز تشغيل الملف كما هو، ستظهر له الرسالة "This server is not powerful enough to convert video". وتتكرر هذه المشكلة أكثر ما تتكرر في متصفحات الويب، مثلاً مع صوت AC3 أو DTS. أما إذا فشلت كل الأفلام على كل الأجهزة، فالسبب شيء آخر: انظر [الخطوة 5](#step-5-watch-something).

ثبّت **jellyfin-ffmpeg** 8، لا `ffmpeg` الذي يقدمه نظامك: فهو النسخة التي يُقاس بها أداء rex، وهو النسخة الوحيدة التي تحوّل كل ملفات Dolby Vision، وتُجري تعيين النغمات (tonemapping) لـ HDR على شريحة الرسوميات، وترسم الترجمات هناك. أي FFmpeg آخر يحوّل الفيديو العادي، وسجل rex يخبرك بما ينقصه (نسخة Ubuntu 22.04 الخاصة به تنتقل أيضاً بفارق بضع ثوانٍ عند التقديم). يجده rex بنفسه.

+++ Linux
توضع الحزمة في `/usr/lib/jellyfin-ffmpeg` بجانب أي FFmpeg آخر. السطر الأول يختار النسخة المناسبة لنظامك: توجد نسخ لـ Ubuntu 22.04 و24.04 و26.04 وDebian 12 و13، على amd64 أو arm64، وعلى أي نظام آخر يتوقف `curl` مع خطأ.

```bash
DEB=jellyfin-ffmpeg8_8.1.3-1-$(. /etc/os-release; echo "$VERSION_CODENAME")_$(dpkg --print-architecture).deb
curl -fLO "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/$DEB"
sudo apt install -y "./$DEB" && rm "$DEB"
systemctl --user restart rex
```

على توزيعة Linux أخرى، فك ضغط النسخة المحمولة من jellyfin-ffmpeg داخل `~/rex/ffmpeg`، وهو المكان الذي يبحث فيه rex، ثم أعد تشغيل rex. هي تستخدم تعريف الرسوميات الخاص بنظامك، لذا على نظام أقدم لن تُحوَّل إلا على المعالج؛ استخدم الحزمة حيثما توجد.

```bash
B=$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
```

إذا كانت لديك شريحة رسوميات Intel أو AMD، نفّذ أيضاً `sudo usermod -aG render "$USER"` ثم أعد التشغيل حتى تحصل الخدمة على المجموعة؛ وفي LXC، مرّر GPU إلى الحاوية. الشريحة تجعل التحويل سريعاً؛ وبدونها يستخدم rex المعالج. وإذا لم تكن لديك شريحة Intel أو AMD، يجرب rex أيضاً مشفّر بطاقة NVIDIA. على Intel، يحوّل `sudo apt install intel-opencl-icd` أيضاً HDR وDolby Vision على الشريحة، بسرعة قريبة من الزمن الحقيقي لـ 4K على معالج Intel صغير؛ وبدونها تُحوَّل على المعالج، وهو ما لا يستطيع معالج Intel منخفض الاستهلاك فعله بالزمن الحقيقي بدقة 4K.
+++ macOS
توضع النسخة المحمولة في `~/rex/ffmpeg`، وهو المكان الذي يبحث فيه rex:

```bash
B=$( [ "$(uname -m)" = arm64 ] && echo macarm64 || echo mac64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
launchctl kickstart -k gui/$(id -u)/com.rex
```

على Mac يحوّل rex دائماً على المعالج، إذ لا توجد له طريقة لاستخدام شريحة رسوميات Mac.
+++ Windows
توضع النسخة المحمولة في مجلد `ffmpeg` داخل مجلد rex، وهو المكان الذي يبحث فيه rex:

```powershell
cd $HOME\rex
curl.exe -fLO https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Expand-Archive jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip ffmpeg
Remove-Item jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

على Windows يحوّل rex باستخدام مشفّر بطاقة NVIDIA عند وجودها، وإلا فعلى المعالج.
+++

**ما يجب أن تراه.** يحتوي سجل rex على سطر `transcoder:` يذكر FFmpeg والعتاد الذي وجده (`hardware none` تعني المعالج)؛ و`transcoder off` عند البدء تعني أنه لم يجد أي FFmpeg. الملف الذي فشل من قبل يعمل الآن؛ ويُظهر السجل ما جرى تحويله، مثلاً `video=copy h264 audio=ac3->aac`.

**الترجمات في الملف المحوَّل:** الترجمة المصوّرة تُدمج في الصورة، والترجمة التي رفعتها تُنقل معه. أما Plex على Android وiOS فيُبقي أيضاً الترجمة النصية كمسار منفصل، والتطبيقات الأخرى ترسمها داخل الصورة. والتنزيلات المحوَّلة للمشاهدة دون اتصال ما زالت تحذف الترجمات النصية.

## الترجمات {#subtitles}

**ما الذي يفعله.** تبحث ميزة Search Subtitles في تطبيق Plex عن ترجمات من مزود Plex نفسه بعد ربط rex. يتحقق rex من الترجمة التي تختارها مقابل الملف، ويصحح توقيتها إذا تأخرت أو كانت مُعدّة لمعدل إطارات مختلف. عندما يكون حساب Plex الخاص بك مضبوطًا على عرض الترجمات ولا يوجد للعنوان ترجمة بلغتك، يبحث rex عن واحدة لمدة تصل إلى 3 ثوانٍ قبل أن يبدأ التشغيل.

**لماذا يهم.** غالبًا ما تكون النتيجة الأولى من Plex نفسها غير متزامنة مع الملف.

![نافذة Subtitles search في تطبيق Plex تعرض نتائج إنجليزية لفيلم Sintel](../assets/rex/51-plex-search-subtitles.webp)

لا يحتاج الأمر إلى أي إعداد. يتحقق rex من الترجمة مقابل نص الترجمة المدمج في الملف عندما يكون موجودًا. أما الملف الذي لا يحتوي على نص فيُقارَن صوته عند الضغط على تشغيل، وهذا يتطلب إعداد [Converting video](#converting-video-optional) ويقرأ ستة مقاطع من الملف مدة كل منها 90 ثانية.

**ما الذي يجب أن تراه.** يحتوي سجل rex على سطر `SUBTITLE measured` لكل ترجمة يتحقق منها، وسطر `SUBTITLE applied ... corrected by` عندما يصحح واحدة.

## قدرات الأفلام والمسلسلات {#movie-and-tv-capabilities}

ستجد التنزيلات واكتشاف المقدمة والتتر الختامي وصور المعاينة عند التقديم (seek thumbnails)، وميزات خادم Plex الأخرى التي يوفرها rex، وإعداداتها، في [دليل إعداد rex](https://github.com/debridmediamanager/rex/blob/main/docs/setup.md#movie-and-tv-capabilities). أما الموسيقى والبث المباشر للتلفزيون فتأتي من مصادر ترسلها ([حدود rex](https://github.com/debridmediamanager/rex#limits))، مثل [rex-live-sports](https://github.com/debridmediamanager/rex-live-sports) للقنوات المباشرة. لا يوجد DVR، لذا لا يتم تسجيل أي شيء. الصور لا تأتي إلا من مصدر يرسل الصور، ([واجهة feed API](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md#photos))، مثل الكتب المصورة القادمة من zurg. تعرض واجهة Plex على الويب هذه الصور، أما تطبيق Plex على Android فلا يعرض مكتبة صور.

خلّي وضع الـ proxy الافتراضي لتشغيل المحتوى المشترك من debrid. Real-Debrid يتتبع عنوان IP العام لكل جهاز يقوم بالتنزيل، واستخدام حساب واحد من عدة عناوين IP يؤدي إلى تحذير بالمشاركة حتى لو نجحت التنزيلات. روابط التنزيل من TorBox تحتوي على مفتاح API كامل، لذلك التحويل المباشر يمنح كل عميل وكل حساب مستخدم مشترك صلاحية الوصول، بما في ذلك الحذف. اقرأ [مخاطر التحويل وطريقة الإعداد](direct-download.md#before-you-start) قبل أن تسمح للتطبيقات بالتنزيل مباشرة من المزود.

## تشغيل rex في Docker {#run-rex-in-docker}

هذه الخطوات مخصصة لجهاز يعمل بنظام Linux. على macOS وWindows، يشغّل Docker Desktop الحاويات داخل آلة افتراضية، لذلك لا تعمل شبكة المضيف (host networking) واكتشاف الشبكة المحلية (LAN discovery) ومعالج الرسوميات بالطريقة نفسها كما على Linux: استخدم الخطوات الموجودة أعلاه بدلاً من ذلك.

أنشئ مجلداً، مثلاً `~/rex`، وضع فيه ملف `compose.yml` التالي:

```yaml
services:
  rex:
    image: ghcr.io/debridmediamanager/rex:nightly
    container_name: rex
    restart: unless-stopped
    network_mode: host
    volumes:
      - ./config:/config
```

- معالج رسوميات Intel أو AMD؟ أضف `devices: ["/dev/dri:/dev/dri"]` حتى يحوّل rex الفيديو باستخدامه.
- يسمح `network_mode: host` لتطبيقات Plex على شبكتك باكتشاف rex تلقائياً، ويسمح لـ rex بالوصول إلى تطبيقك على العنوان الذي يسجّله، كما لو كان من الجهاز نفسه.
- يحتوي `./config` على `rex.db` و`claim_state.json` لاحقاً. لا يمكن قراءتهما إلا من قبل root، لأن `rex.db` يحفظ تسجيل دخول تطبيقك.
- خادم Plex Media Server على الجهاز نفسه؟ أضف `command: --port 32500` واستخدم `32500` في أي أمر أو إعداد يذكر `32400`.

```bash
docker compose up -d
docker compose logs -f rex
```

يجب أن ترى السطور نفسها الموجودة في [الخطوة 1](#step-1-install-rex). ثم نفّذ الخطوات من 2 إلى 5 كما ورد أعلاه. إذا كان تطبيقك يعمل داخل حاوية أيضاً، فيجب أن يسجّل عنواناً يستطيع rex الوصول إليه من الجهاز، لا عنواناً لا تراه إلا الحاويات الأخرى.

حدّث باستخدام `docker compose pull && docker compose up -d`. تحتوي الصورة على jellyfin-ffmpeg، لذلك يحتاج [تحويل الفيديو](#converting-video-optional) فقط إلى تمرير معالج الرسوميات. يعمل HTTPS كما ورد أعلاه: تعمل Tailscale وCaddy وfrp على الجهاز نفسه، ويوضع `--announce-url ...` في `command:` داخل ملف compose.

## إبقاء المنفذ خاصًا {#keep-the-port-private}

لا يطلب rex كلمة مرور على واجهة الـ feed API الخاصة به. وهو يرد على هذه الواجهة فقط من هذا الجهاز، ومن شبكتك المنزلية (10.x، و172.16-31.x، و192.168.x، و169.254.x، وعناوين IPv6 الخاصة)، ومن Tailscale (100.64-127.x). أما من عداهم فيرد كأن الواجهة غير موجودة. لذلك فإن إعادة توجيه منفذ rex من أجل [rex-direct](#rex-direct)، أو السماح بالدخول عبر IPv6، لا يفتح الواجهة للخارج. أما الراوتر الذي يمنح الزوار من الخارج عنوانه هو، فيجعلهم يبدون وكأنهم من الشبكة المحلية، وهذا يفتح الـ feed على الإنترنت. لذلك يجب أن يرسل تطبيقك البيانات من إحدى هذه الشبكات. إذا كنت خلف راوتر منزلي، فإن أي جهاز له عنوان IPv6 ضمن نطاق شبكتك المنزلية يُعتبر مقبولاً أيضاً، لذا يعمل اسم المضيف الذي يُحلّ إلى عنوان IPv6 الخاص بـ rex داخل المنزل. أما على VPS، فحدّد rex باستخدام عنوان من شبكة خاصة. يبدو البروكسي الموجود على جهاز rex محلياً بالنسبة إلى rex، لذا احجب `/rex/*` في أي بروكسي يواجه الإنترنت، كما يفعل مثال [Caddy](#caddy).

## التحديث {#updating}

rex لا يُحدِّث نفسه أبدًا. شغِّل كتلة التنزيل في [الخطوة 1](#step-1-install-rex) من جديد (تستبدل البرنامج و`data/`، وتترك `rex.db` ومفاتيحك و`claim_state.json` و`rex-direct.json` كما هي)، ثم أعد تشغيل rex كما توضح الخطوة 1. على Windows، شغِّل في PowerShell بصلاحيات المسؤول الأمر `Disable-ScheduledTask rex; Stop-Process -Name rex` قبل كتلة التنزيل، لأن Windows لا يسمح باستبدال `rex.exe` وهو قيد التشغيل، ولأن المهمة المجدولة كانت ستعيد تشغيل rex. وبعد التنزيل شغِّل `Enable-ScheduledTask rex; Start-ScheduledTask rex`. وإذا خرج rex بعد ذلك برسالة `unrecognized arguments`، فاحذف الخيارات التي يذكرها من أمر تشغيل rex، لأن rex لم يعد يدعمها.

## لاحقًا: الاستعادة والنقل والإزالة {#later-restore-move-remove}

### استعادة نسخة احتياطية {#restore-a-backup}

أوقِف rex، واحذف `rex.db` والملفين `rex.db-wal` و`rex.db-shm` الموجودين بجانبه، وضع ملفات نسختك الاحتياطية في مجلد rex، ثم شغّل rex من جديد. ترك ملف `rex.db-wal` القديم في مكانه يلغي الاستعادة.

+++ Linux
```bash
systemctl --user stop rex
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
systemctl --user start rex
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist
rm -f ~/rex/rex.db ~/rex/rex.db-wal ~/rex/rex.db-shm
cp ~/rex-backup/* ~/rex/
launchctl load ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
Remove-Item $HOME\rex\rex.db*
Copy-Item $HOME\rex-backup\* $HOME\rex
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++ Docker
```bash
cd ~/rex && docker compose down
sudo rm -f config/rex.db config/rex.db-wal config/rex.db-shm
sudo cp ~/rex-backup/rex.db.bak config/rex.db && sudo cp ~/rex-backup/*.json config/
docker compose up -d
```
+++

### نقل rex إلى جهاز آخر {#move-rex-to-another-machine}

خذ نسخة احتياطية كما في [الخطوة 5](#step-5-watch-something)، ثم أوقف rex على الجهاز القديم نهائياً، كما يفعل أول مقطع في [إزالة rex](#remove-rex). على الجهاز الجديد، نفّذ [الخطوة 1](#step-1-install-rex)، لكن انسخ ملفات النسخة الاحتياطية إلى مجلد rex قبل أن تجعله خدمة. إنه نفس الخادم بالنسبة لتطبيقات Plex الخاصة بك، ما زال مربوطاً ومشتركاً. ثم:

- أعطِ تطبيقك عنوان IP الجديد للشبكة المحلية (LAN)، كما في [الخطوة 4](#step-4-connect-your-app).
- انقل إعادة توجيه المنافذ في جهاز التوجيه (router) إلى الجهاز الجديد، أو قاعدة جدار الحماية لـ IPv6 قبل أن يبدأ rex هناك. اسم rex-direct يبقى كما هو ويتبع عنوان IP العام الجديد تلقائياً. يُعاد إعداد Tailscale serve وCaddy على الجهاز الجديد.

### نقل rex إلى حساب Plex آخر {#move-rex-to-another-plex-account}

إذا فقدت الحساب الذي ربطت به rex أو تم حظره، أو أردت استخدام rex على حساب آخر، فأنشئ حسابًا جديدًا، ثم أوقف rex، واحذف `claim_state.json` من مجلد rex، وشغّل rex من جديد، وكرر [الخطوة 3](#step-3-add-it-to-a-plex-account): الربط ثم المشاركة مع الجميع مرة أخرى. إذا كنت ما زلت قادرًا على تسجيل الدخول إلى الحساب القديم، فأزل rex منه أيضًا: في app.plex.tv افتح **Settings** ثم **Authorized Devices**، وفلتره حسب **Servers**، ثم أزله. هاتان الخطوتان هما كل عملية إلغاء الربط. ليس لدى rex خيار لتسجيل الخروج: طلب تسجيل الخروج من Plex (`DELETE /myplex/account`) يرد بالرمز 200 لكنه يترك rex مرتبطًا. تبقى المكتبة و Fix Match والتعديلات واسم rex-direct كما هي، ويعود سجل مشاهدة كل شخص بعد أن تُشارك rex مع حسابه من جديد.

### أي rex تشغّل؟ {#which-rex-do-i-run}

ليس لدى rex أمر لعرض الإصدار. يظهر تاريخ النسخة الليلية في اسم الملف الذي نزّلته (`2026.10.30.0040-nightly`)، وملف البرنامج يحمل التاريخ نفسه: `ls -l ~/rex/rex` (على Windows استخدم `(Get-Item $HOME\rex\rex.exe).LastWriteTime`). رقم إصدار Plex الذي تعرضه تطبيقاتك ليس إصدار rex. rex يعرض عمداً إصدار Plex Media Server الحالي، لذلك تعامله التطبيقات على أنه محدَّث، وزر **Check for Updates** يقول دائماً إنه محدَّث.

### إزالة rex {#remove-rex}

أوقف rex نهائيًا:

+++ Linux
```bash
systemctl --user disable --now rex && rm ~/.config/systemd/user/rex.service
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist && rm ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
في PowerShell كمسؤول:

```powershell
Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex
Remove-NetFirewallRule -DisplayName rex, "rex discovery"
```
+++ Docker
```bash
cd ~/rex && docker compose down
```
+++

ثم أوقف تطبيقك عن الإرسال إلى rex. على app.plex.tv باستخدام الحساب الجديد، افتح **Settings**، ثم **Authorized Devices**، وفلتر حسب **Servers**، واحذف rex. أزل توجيه المنافذ (port forward) من جهاز الراوتر الخاص بك (أو قاعدة جدار الحماية IPv6)، واحذف مجلد rex.

### الحصول على المساعدة {#getting-help}

إسأل في منتدى **rex-support** على [Discord](https://discord.com/invite/7u4YjMThXP) الخاص بـ DMM: صفحة [الحصول على المساعدة](../guides/remote-help.md) توضح ما يجب تضمينه، وكيف يحصل الداعمون على مساعدة عن بُعد.

## عندما تحدث مشكلة {#when-something-is-wrong}

**احصل على مساعدة في Discord.** انشر رمز الدعم هناك، لا سجل rex: مواضيع الدعم عامة وقد يحتوي السجل على رموز مميزة. يرسل الأمر `rex support` سجل rex وشكل تطبيقك من جهاز rex إلى خادم الدعم الخاص بـ DMM، مع إخفاء الرموز المميزة وكلمات المرور، ثم يعرض الرمز. لا يستطيع فتحه إلا فريق دعم DMM، ويُحذف بعد 7 أيام. هذا الأمر متوفر في إصدارات rex الليلية من 2026-12-06 فصاعدًا، وفي أول إصدار يلي 0.6.0. إذا أجاب rex القديم بأنه لا يعرف الأمر، فحدّث rex أولًا.

```bash
cd ~/rex && ./rex support                                          # macOS
journalctl --user -u rex -n 20000 | ~/rex/rex support --log -      # Linux
docker logs rex 2>&1 | docker exec -i rex /rex/rex support --log - # Docker
```

```powershell
cd $HOME\rex; .\rex.exe support
```

| ما تراه | ما الذي يجب فعله |
|---|---|
| يبقى `/rex/sources` على `{"size":0}` | لم يُسجّل تطبيقك. تحقق من العنوان الذي أُعطي له وأنه يستطيع الوصول إلى منفذ rex |
| يرد الدفع بـ `404 no such source` | دفع تطبيقك قبل التسجيل. يجب أن ينفذ `PUT /rex/sources/<name>` أولًا |
| يقول سجل rex `held ... no media_info yet` | أرسل تطبيقك الملف دون مخرجات ffprobe. تظهر بمجرد وصولها |
| تعرض العناوين أسماء الملفات ولا صور ملصقات | rex ليس على حساب Plex. نفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account). إذا طُالب بـ rex بعد أن أرسل تطبيقك مكتبته، تُسمّى العناوين تلقائيًا بمجرد اكتمال المطالبة |
| عنوان في المسلسل الخطأ، أو فيلم يحمل اسم ملفه | لم يرسل تطبيقك `kind` و`ids` لهذا العنوان، أو أرسل قيمًا خاطئة. صحّحها في تطبيقك، أو استخدم **Fix Match** في تطبيق Plex مسجّل الدخول بالحساب الجديد؛ يبقى Fix Match كما ضبطته |
| يفشل كل عنوان على كل جهاز، غالبًا مع "This server is not powerful enough to convert video"، ويعرض سجل rex `upstream failed` أو `502` مباشرة بعد الضغط على Play (مع إعداد FFmpeg يظهر `TRANSCODE ... exited` مع اتصال مرفوض أو منتهي المهلة) | لا يستطيع rex الوصول إلى تطبيقك على العنوان الذي سجّله، ولا يحل FFmpeg هذه المشكلة. يُظهر `curl -s http://192.168.1.20:32400/rex/sources` ذلك العنوان كـ `url` لتطبيقك. على جهاز rex شغّل `curl -I` عليه: أي رد HTTP، بما فيه `401`، مقبول؛ أما `Failed to connect` فتعني أن rex لا يستطيع الوصول إلى تطبيقك هناك. يجب أن يسجّل تطبيقك عنوانًا يعمل من جهاز rex: عنوان `172.` هو عنوان حاوية خاصة به، ولا يصل إليه rex إلا من جهاز Linux نفسه. الإصدارات الأحدث تذكر ذلك صراحةً: يسجّل rex `SOURCES <name>: cannot reach ... from this machine` |
| يُظهر سجل rex `upstream failed: no source ... configured` | لا يملك rex تسجيلًا من تطبيقك. اطلب من التطبيق إعادة التسجيل: أعد تشغيله |
| يُظهر سجل rex `part ... is unavailable upstream` | أجاب تطبيقك بـ 404 لذلك الملف: لم يعد يملكه |
| لا شيء يُشغَّل، أو 401 أو 403 | رفض تطبيقك تسجيل دخوله الخاص. اطلب منه إعادة التسجيل ببيانات الدخول الحالية |
| تجيب اللقطة بـ 409 `would remove more than half` | هذه حماية rex من تطبيق يرسل مكتبة غير مكتملة. إذا كانت الإزالة حقيقية، فيجب أن يرسل تطبيقك اللقطة كاملة من الجزء 0 من جديد، مع `"force": true` في جزئها الأخير. إرسال الجزء الأخير وحده مرفوض، وإرساله كلقطة جديدة مستقلة مع `force` يزيل كل ما ذكرته الأجزاء السابقة |
| فشل الحذف في تطبيق Plex ويسجل rex `DELETE refused by the source` | لا يقبل تطبيقك `DELETE` للملف. أزله من تطبيقك بدلًا من ذلك |
| تفشل بعض الملفات فقط مع "This server is not powerful enough to convert video"، وغالبًا فقط في متصفح الويب | لا يستطيع الجهاز تشغيل الملف كما هو. جرّب تطبيق Plex على تلفاز أو هاتف، أو أعدّ [تحويل الفيديو](#converting-video-optional) |
| يفشل ملف Dolby Vision ويقول سجل rex `DoVi (Profile 5) color space is not supported` | لا يملك rex برنامج FFmpeg، أو يملك نسخة ليست jellyfin-ffmpeg. ثبّت jellyfin-ffmpeg كما يوضح [تحويل الفيديو](#converting-video-optional)، وأبقِ **Enable HDR tone mapping** مفعّلًا (Settings، Transcoder) |
| يخرج rex برسالة `cannot bind ...:32400 (another rex or Plex on this port? ...)` | يحتل برنامج آخر المنفذ. Plex Media Server على هذا الجهاز: استخدم `--port 32500` كما تقول [الخطوة 1](#step-1-install-rex). rex آخر، مثل نسخة شغّلتها يدويًا: أوقف تلك النسخة |
| لا يستطيع جهاز في المنزل الاتصال، ولا يظهر في سطر `heartbeat ... ->` في السجل `http://192.168.1.20:32400` | يعلن rex عنوانه الخاص على الشبكة التي يصل منها إلى الإنترنت؛ وخلف VPN أو Tailscale exit node فهذه ليست شبكتك المنزلية. أنهِ أمر تشغيل rex ([الخطوة 1](#step-1-install-rex)) بـ `--announce-url http://192.168.1.20:32400` وأعد تشغيل rex |
| لا يصل app.plex.tv في المنزل إلى rex، ولا يستجيب عنوان `lan.` من [ما الذي يجب أن تراه](#what-you-should-see) | تحجب بعض أجهزة التوجيه ومرشحات DNS الاسم العام الذي يشير إلى عنوان منزلي (حماية DNS rebind). اسمح بـ `rex-direct.debridmediamanager.com` هناك، كما يسمح مستخدمو Plex بـ `plex.direct` |
| لا يستطيع جهاز آخر الوصول إلى rex على Windows، رغم وجود قواعد جدار الحماية من الخطوة 1 | إذا نقرت يومًا **Cancel** حين سألك Windows عن السماح لـ rex، فقد حفظ Windows قاعدة تحجبه، وهي تتغلب على قواعد المنفذ. أزلها في PowerShell كمسؤول: <code>Get-NetFirewallApplicationFilter -Program "$HOME\rex\rex.exe" &#124; Get-NetFirewallRule &#124; Where-Object Action -eq Block &#124; Remove-NetFirewallRule</code> (إذا كان rex في مكان آخر، فاستخدم مساره) |
| rex ليس ظاهرًا في تطبيقات Plex خارج المنزل | لم تتم المطالبة به، أو لا يستطيع الجهاز الوصول إلى عنوان HTTPS ([rex-direct عبر IPv6](#rex-direct-over-ipv6) يحتاج IPv6 على شبكة ذلك الجهاز) |
| يخرج rex برسالة `argument --announce-url: '...' is not an http:// or https:// address` | أعطِ `--announce-url` العنوان وحده، مثل `https://myhost.tailnet.ts.net:443`: دون أقواس أو علامات تنصيص أو رابط حوله |
| يتوقف rex عند تسجيل الخروج | على Linux، شغّل `sudo loginctl enable-linger "$USER"` (الخطوة 1). على macOS، يعمل rex الذي تُعدّه الخطوة 1 أثناء تسجيل دخولك. على Windows يعمل سواء سجّل أحد الدخول أم لا |
