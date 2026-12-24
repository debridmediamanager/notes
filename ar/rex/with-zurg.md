# rex مع zurg {#rex-with-zurg}

[rex](https://rex.debridmediamanager.com/ar/) هو خادم وسائط لتطبيقات Plex الرسمية، ولا يملك أي ملفات. تطبيقات Plex الرسمية تراه كخادم Plex عادي. أي تطبيق يمكنه أن يغذّيه ([rex مع تطبيقك الخاص](any-source.md))؛ وهذه الصفحة تُعدّه باستخدام zurg، الذي يرسل إليه مكتبة debrid الخاصة بك، وعندما تضغط على تشغيل يبثّ rex الملف مباشرة من zurg. لا يُنزَّل شيء أولاً.

تأخذك هذه الصفحة من الصفر حتى تشغيل فيلم، خطوة بخطوة. كل خطوة تشرح ما تفعله، ولماذا هي مهمة، وما الذي يجب أن تراه قبل أن تنتقل إلى التي تليها. إذا لم يطابق ما تراه ذلك، فتوقف عنده: الخطوة التالية لن تصلحه.

![zurg يسجّل نفسه لدى rex ويرسل إليه المكتبة؛ تطبيقات Plex تشغّل عبر rex، الذي يقرأ كل ملف من zurg](../assets/rex/how-it-fits.svg)

أربعة أشياء يجب معرفتها قبل أن تبدأ:

- **zurg هو الجزء الذي يتواصل مع خدمة debrid الخاصة بك.** يسرد ما هو موجود في حسابك ويقدّم الملفات.
- **rex هو الجزء الذي تتواصل معه تطبيقات Plex الخاصة بك.** لا يحتفظ بأي ملفات ولا يحتاج إلى قرص لوسائط الإعلام. ولا يحتاج إلى rclone أو إلى نقطة تركيب (mount).
- **zurg يُخبر rex عن نفسه.** تُعطي zurg عنوان rex، وzurg يتولى الباقي. لا تكتب أبداً تفاصيل zurg داخل rex.
- **zurg وDMM يحددان ما هو كل ملف؛ وPlex يصفه.** يسأل zurg برنامج DMM عن الفيلم أو الحلقة التي يمثلها كل ملف، ويعرض rex ذلك العنوان مع الملصقات والملخصات التي تقدمها بيانات Plex الوصفية نفسها بمجرد أن يكون rex متصلاً بحساب Plex. لا يخمّن rex أبداً من اسم الملف.

rex مجاني للاستخدام الشخصي (PolyForm Noncommercial): لا توجد فئة رعاية ولا يلزم حساب لتنزيله. إصدار zurg الليلي، الذي يستخدمه هذا الدليل، يبقى إصداراً للرعاة؛ أما [rex مع تطبيقك الخاص](any-source.md) فيشغّل rex بدونه. هل لديك هاتف أو جهاز تلفاز فقط؟ zurg+rex، خادم Plex على هاتفك، يشغّل zurg وrex معاً عليه: انظر [دليل Android](../zurg/guides/android.md).

## شاهد الإعداد {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/5bYEiKL6KCM" title="Real-Debrid · zurg + rex · Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

شاهد على YouTube بال[الإنجليزية](https://youtu.be/5bYEiKL6KCM) أو [البرتغالية البرازيلية](https://youtu.be/b58Udk-lKkY).

## قبل أن تبدأ {#before-you-start}

| ما تحتاجه | السبب |
|---|---|
| جهاز يعمل باستمرار: Linux (Ubuntu 22.04 أو أحدث)، أو macOS، أو Windows (64 بت). تعمل حاوية Proxmox LXC، والحاوية غير المميّزة مناسبة أيضًا، بشرط تفعيل FUSE لها (Options > Features > FUSE)، وإلا يتوقف مثبّت zurg بدون `/dev/fuse` | rex وzurg خادمان: تطبيقات Plex لديك تتصل بهما كلما ضغطت على التشغيل. حيث تختلف الأوامر، تجد لكل نظام تبويبًا خاصًا في الخطوة. [Docker](#run-rex-in-docker) مذكور لاحقًا في الصفحة، وهو مخصص لـ Linux. |
| ذاكرة RAM بسعة 1 GB | مع 4,062 فيلمًا و656 مسلسلًا (34,678 حلقة)، استهلك rex أقل من 500 MB أثناء بدء التشغيل، ونحو 730 MB أثناء تصفح المكتبة؛ تحويل الفيديو يستهلك أكثر. أما zurg فيحتاج قليلًا جدًا. |
| حساب debrid (Real-Debrid، TorBox، AllDebrid، Premiumize، Debrid-Link، Offcloud) أو Usenet | هنا تُخزَّن أفلامك ومسلسلاتك فعليًا. |
| حساب GitHub له صلاحية الوصول إلى إصدارات zurg الخاصة بالرعاة | إصدار zurg اليومي (nightly) إصدار خاص على GitHub. يمنح [gatekeeper](https://gatekeeper.debridmediamanager.com/) حسابك الوصول عند رعايتك للمشروع. يسجّل مثبّت zurg دخولك مرة واحدة. |
| مفتاح API الخاص بـ DMM، من [gatekeeper](https://gatekeeper.debridmediamanager.com/) بعد أن تصبح راعيًا (اختياري) | يسأل zurg موقع DMM عن هوية كل ملف. بدونه يستنتج zurg ذلك من اسم الإصدار عبر بحث DMM المجاني عن العناوين: عدد أقل من العناوين يتطابق، والأنمي المرقّم عبر السلسلة كاملة يبقى مرتبًا حسب ترتيب الملفات. |
| حساب Plex جديد، يُنشأ خصيصًا لـ rex | يحصل rex على كل عنوان وملصق وملخص واسم حلقة من Plex بعد [إضافته إلى حساب Plex](#step-3-add-it-to-a-plex-account). إلى أن يحدث ذلك، تبقى العناوين بأسماء ملفاتها ولا تظهر لها ملصقات. |

تتطلب هذه الصفحة إصدار rex اليومي **2026.10.25 أو أحدث** وإصدار zurg اليومي **2026.10.27 أو أحدث**.

## الخطوة 1. تثبيت zurg {#step-1-install-zurg}

**ما تفعله.** يُنزّل zurg، ويطلب منك بيانات حسابك في debrid، ثم يشغّل zurg كخدمة تعود تلقائياً بعد إعادة تشغيل الجهاز.

**لماذا هذا مهم.** كل ما يعرضه rex يأتي من zurg. إذا لم يستطع zurg رؤية مكتبتك، فلن يراها rex أبداً.

**على Windows وmacOS، ثبّت zurg باستخدام المثبّت أدناه، وليس داخل Docker Desktop.** يقرأ rex كل ملف من العنوان الذي يعطيه إياه zurg، ولا يستطيع الوصول إلى zurg الذي يعمل داخل Docker Desktop. عندها ستظهر العناوين، لكن لن يعمل أي شيء.

+++ Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
sudo loginctl enable-linger "$USER"
```

يُنزَّل zurg إلى `~/zurg`. السطر الثاني يُبقي خدماتك تعمل بعد تسجيل الخروج.
+++ macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```

يُنزَّل zurg إلى `~/zurg`. يثبّت المثبّت أيضاً macFUSE، وقد يطلب منك macOS السماح بذلك من **System Settings** ثم **Privacy & Security**، ثم إعادة تشغيل الجهاز: [zurg على macOS](../zurg/setup/macos.md).
+++ Windows
في PowerShell:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

يُنزَّل zurg إلى `$HOME\zurg` (`C:\Users\you\zurg`). يثبّت المثبّت أيضاً WinFsp، ويطلب موافقة المسؤول، ويشغّل zurg كلما سجّلت الدخول إلى Windows: [zurg على Windows](../zurg/setup/windows.md).
+++

يسألك المثبّت عن الخدمات التي تستخدمها (اكتب `1` لـ Real-Debrid)، ثم يطلب رمز API الخاص بك. يبقى الرمز مخفياً أثناء لصقه.

**ما يجب أن تراه.** ينتهي المثبّت بقائمة من أسطر `PASS` وسطر `==> zurg is installed in` مع مجلد zurg. ثم يحمّل zurg مكتبتك: بضع ثوانٍ لحساب صغير، وحوالي عشر دقائق لحساب فيه ألف إصدار على Real-Debrid. افتح لوحة zurg على `http://<this machine>:9999`: يعرض **Library Size** عدد عناصرك بعد الانتهاء.

هل سبق أن شغّلت zurg؟ حدّثه وأعد تشغيله بالأمر `cd ~/zurg && ./zurg update && ./zurg service restart` (على Windows: `cd $HOME\zurg; .\zurg.exe update; .\zurg.exe service restart`).

## الخطوة 2. تثبيت rex {#step-2-install-rex}

**ما الذي تفعله.** تنزّل rex إلى `~/rex` (أو `$HOME\rex` على Windows) وتشغّله كخدمة، مع كل ما تحتاجه الخطوات اللاحقة. لا تحتاج الخطوات التالية إلى إعادة تشغيل، والأقسام الاختيارية أدناه فقط هي التي تتطلب ذلك.

**لماذا يهمّ هذا؟** rex هو ما تتحدث معه تطبيقات Plex الخاصة بك. عند أول تشغيل، ينشئ ملف `rex.db`، والذي يحتفظ بمكتباتك وكل ما يرسله zurg وسجل مشاهدتك.

على Linux يمكنك تشغيل zurg وrex داخل Docker بدلاً من ذلك: انظر [تشغيل rex داخل Docker](#run-rex-in-docker).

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

يأخذ هذا نسخة rex الأحدث، وعادةً ما تكون نسخة ليلية (nightly)، المناسبة لجهازك.

ابحث عن عنوان LAN الخاص بـ rex، أي عنوانه على شبكتك المنزلية. على Linux، يطبع الأمر `hostname -I` عدة عناوين، فاختر العنوان الذي يقع على شبكتك المنزلية، وليس العنوان الذي يبدأ بـ `172.17.` (Docker) أو `100.` (Tailscale). على macOS، يطبع الأمر `ipconfig getifaddr en0` العنوان، وإذا لم يطبع شيئًا فجرّب `en1`. على Windows، يعرض الأمر `ipconfig` العنوان تحت **IPv4 Address** ضمن محوّل Wi-Fi أو Ethernet الخاص بك. **تكتب هذه الصفحة العنوان بالصيغة `192.168.1.20` في كل مكان: ضع عنوانك مكانه.** تصل تطبيقات Plex وzurg وأوامرك الخاصة إلى rex عبر هذا العنوان.

**هل يعمل Plex Media Server على الجهاز نفسه؟** أضف `--port 32500` في نهاية أمر تشغيل rex أدناه، واستخدم `32500` في كل مكان يذكر فيه أمر أو إعداد الرقم `32400`، بما في ذلك قاعدة جدار حماية Windows. السبب أن Plex يستخدم المنفذ 32400 والمنافذ التي تستخدمها التطبيقات للعثور على الخوادم، وعلى أي منفذ آخر يترك rex تلك المنافذ لـ Plex. ستظهر لك تطبيقاتك حينها خادمين باسم الجهاز نفسه: rex هو الخادم الذي تمت مشاركته معك، ويظهر بجانبه اسم الحساب الجديد. بعد أن يصبح rex على حساب Plex الخاص به ([الخطوة 3](#step-3-add-it-to-a-plex-account))، يمكنك تغيير اسمه: سجّل الدخول إلى Plex بذلك الحساب، ثم افتح **Settings** في rex، ثم **General**، وغيّر **Friendly name** واحفظ، ثم أعد تشغيل rex كما هو موضح أدناه. ستعرض تطبيقات Plex الاسم الجديد بعد إعادة التشغيل.

Now make it a service:

+++ Linux
أنشئ الملف `~/.config/systemd/user/rex.service`:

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
journalctl --user -u rex -f
```

**أمر البدء** في rex هو سطر `ExecStart`، والمفاتيح توضع في `~/rex/rex.env`، بمعدل `NAME=value` في كل سطر. بعد أي تغيير، يُعيد الأمر `systemctl --user daemon-reload && systemctl --user restart rex` تشغيل rex. ويعرض `journalctl --user -u rex -f` سجلّ عمله.
+++ macOS
يُشغّل الملف `run.sh` برنامج rex داخل مجلده، ويقوم LaunchAgent بتشغيل `run.sh` عند تسجيل الدخول.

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

يُكتب **أمر التشغيل** لـ rex في السطر الأخير من ملف `~/rex/run.sh`، وتُوضع المفاتيح في ملف `~/rex/rex.env`، بمعدّل `NAME=value` في كل سطر. بعد أي تغيير، أعِد تشغيل rex بالأمر `launchctl kickstart -k gui/$(id -u)/com.rex`. ويعرض الأمر `tail -f ~/rex/rex.log` سجلّ rex.

rex تعمل طالما أنت مسجّل الدخول إلى الماك. إذا كان الماك يُعاد تشغيله تلقائياً، فعّل تسجيل الدخول التلقائي (**System Settings**، ثم **Users & Groups**). وإذا كانت جدار حماية macOS مفعّلاً، فاسمح لـ rex عندما يسألك macOS، أو أضف `~/rex/rex` من **Options** الخاصة بجدار الحماية.
+++ Windows
افتح PowerShell **كمسؤول** وانتقل إلى مجلد rex باستخدام `cd $HOME\rex`. أولاً، أنشئ الملف `run.cmd` الذي يشغّل rex داخل مجلدها ويكتب سجلّها في `rex.log`. ستعرض عليك Notepad إنشاء الملف:

```powershell
notepad run.cmd
```

```bat
@echo off
cd /d "%~dp0"
rex.exe 2>> rex.log
```

Save it. Then let your network through Windows Firewall to rex's port and the two discovery ports, and have Windows run rex in the background from startup, logged in or not:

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

أمر بدء تشغيل rex هو سطر `rex.exe` في ملف `run.cmd`، وتوضع المفاتيح فوقه، بمعدّل `set NAME=value` واحد في كل سطر. بعد أي تغيير، أعِد تشغيل rex باستخدام `Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex` في PowerShell بصلاحيات المسؤول. ويعرض الأمر `Get-Content $HOME\rex\rex.log -Wait` سجلّ rex.

هل بدأت rex يدويًا في PowerShell بدلًا من ذلك؟ عندها يبقى سجلها في تلك النافذة فقط، دون وجود `rex.log`، ولن تبدأ أي مهمة مجدولة rex بعد إعادة التشغيل. تحتفظ rex بقاعدة بياناتها وادعائها في المجلد الذي تبدأ منه، لذلك فإن rex التي تُبدأ من مجلد آخر تكون خادمًا جديدًا غير مُطالَب به. أوقفها بـ Ctrl+C، ثم أعد تشغيلها من مجلد rex نفسه بالخيارات نفسها، أو الأفضل من ذلك، أنشئ المهمة المذكورة أعلاه.

rex يعمل بدون نافذة، لذا لا يوجد شيء يمكن إغلاقه بالخطأ: يبدأ Windows تشغيله بعد دقيقة من الإقلاع، سواء سجّل أحد الدخول أم لا، وإذا توقف في أي وقت فإن المشغّل الثاني يعيد تشغيله خلال 5 دقائق. هل أُعدّ rex باستخدام المهمة القديمة التي كانت تشغّله عند تسجيل الدخول في نافذة؟ احذف تلك المهمة أولاً، في PowerShell بصلاحيات المسؤول، باستخدام الأمر `Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex`، ثم شغّل الكتلة أعلاه.

`-Priority 4` يشغّل rex كبرنامج عادي. من دونه يعطي Windows المهمة أولوية منخفضة ويأخذ منها الذاكرة أولاً، وقد يتوقف Plex عندها مع أن الجهاز ما زال فيه ذاكرة فارغة. المهمة المنشأة من نسخة أقدم من هذه الصفحة لا تحتوي عليه. اضبطه مرة واحدة في PowerShell كمسؤول. السطر الثاني يعيد تشغيل rex:

```powershell
$t = Get-ScheduledTask rex; $t.Settings.Priority = 4; Set-ScheduledTask -InputObject $t
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

في PowerShell، اكتب `curl.exe` في كل مكان تذكر فيه هذه الصفحة `curl`، لأن الأمر `curl` المدمج في Windows PowerShell هو أمر مختلف.
+++

**ما يجب أن تراه.** من بين السطور الأولى:

```
INFO    seeded rex.db: an empty library named yourhost, machine=...
INFO    no source yet: a source registers itself once pointed at this server (PUT /rex/sources/{name}, docs/feed-api.md)
INFO    claim state: unclaimed
INFO    rex on http://192.168.1.20:32400  machine=...  items=0  parts=proxy
```

rex تُسمّي نفسها على اسم الآلة، وتظهر هذه التسمية في تطبيقات Plex لديك. `no source yet` صحيح: لم يُبلَّغ zurg بعد بوجود rex. اترك السجل مفتوحًا.

## الخطوة 3. أضفه إلى حساب Plex {#step-3-add-it-to-a-plex-account}

**ما الذي يفعله.** يسجّل rex في حساب Plex، كما تسجّل خادم Plex Media Server حقيقياً، ثم يشاركه مع حسابك الشخصي.

**لماذا هذا مهم.** يحصل rex على اسم كل عنوان وملصقه وملخصه وأسماء حلقاته من بيانات Plex الوصفية نفسها، ولا يُسمح له بطلبها إلا بعد أن يصبح على حساب. تُسمّى العناوين التي أرسلها zurg قبل التسجيل فور اكتماله. كما أن التسجيل يجعل ميزة Fix Match تعمل، ويُزيل تنبيه "unclaimed"، وهو ضروري قبل [استخدام rex خارج منزلك](#use-it-outside-your-home-optional).

**استخدم حساب Plex جديداً لهذه الخطوة، لا حسابك الشخصي.** rex ليس من إنتاج Plex، وقد تتخذ Plex إجراءً ضد أي حساب يسجّله. احفظ حسابك الحقيقي، بما فيه سجل المشاهدة والأصدقاء وأي Plex Pass تملكه، بعيداً عن الخطر: أنشئ حساباً مجانياً جديداً على [plex.tv](https://www.plex.tv) بعنوان بريد إلكتروني لا تستخدمه في أي مكان آخر، وسجّل rex عليه، ثم شارِك rex مع حسابك الشخصي. بعدها تشاهد وأنت مسجّل الدخول باسمك، تماماً كما تشاهد خادم صديق. لن يشغّل rex أي شيء قبل إتمام هذه الخطوة.

### تسجيل rex على الحساب الجديد {#register-rex-on-the-fresh-account}

1. سجّل الدخول إلى [plex.tv](https://www.plex.tv) **باستخدام الحساب الجديد**، وافتح [plex.tv/claim](https://www.plex.tv/claim) وانسخ الرمز. تنتهي صلاحيته بعد حوالي خمس دقائق.
2. على الجهاز الذي يعمل عليه rex (استخدم `curl.exe` على Windows):

   ```bash
   curl -X POST "http://192.168.1.20:32400/myplex/claim?token=claim-xxxxxxxxxxxx"
   curl -s http://192.168.1.20:32400/identity
   ```

**ما الذي يجب أن تراه.** يعرض الأمر الثاني `claimed="1"`، وملف `claim_state.json` موجود في مجلد rex. احتفظ بنسخة احتياطية من هذا الملف، لأنك إن فقدته ستحتاج إلى ربط الخادم من جديد برمز جديد. ما دام الملف موجودًا، يرفض rex أي عملية ربط ثانية.

### شاركه مع حسابك الخاص {#share-it-with-your-own-account}

1. وأنت ما زلت مسجّلاً بالحساب الجديد، افتح [app.plex.tv](https://app.plex.tv)، ثم **Settings** (أيقونة المفتاح الإنجليزي)، ثم **Manage Library Access** و**Grant Library Access**.
2. أدخل اسم المستخدم أو البريد الإلكتروني لحسابك أنت، واختر خادم rex والمكتبتين **Movies** و**TV Shows**، ثم أرسل الدعوة.
3. سجّل الخروج، وادخل بحسابك **أنت**، واقبل الدعوة. تصلك الدعوة عبر البريد الإلكتروني وداخل app.plex.tv.

![Manage Library Access في إعدادات app.plex.tv، مع زر Grant Library Access](../assets/rex/20-plex-manage-library-access.webp)

![مربع الحوار Grant Library Access مع تحديد Movies وTV Shows على خادم rex](../assets/rex/21-plex-grant-library-access.webp)

**ما الذي يجب أن تراه.** عند تسجيل دخولك بحسابك، تعرض تطبيقات Plex خادم rex بجانب خوادمك الخاصة، مع المكتبتين، وتكونان فارغتين حتى الخطوة التالية. سجلّ المشاهدة الخاص بك على rex يخصّك وحدك، ويُحفظ منفصلاً عن سجلّ الحساب الجديد. شاركه بالطريقة نفسها مع أي شخص آخر في منزلك.

## الخطوة 4. ربط zurg بـ rex {#step-4-connect-zurg-to-rex}

**ما الذي تفعله.** تُخبر zurg بمكان rex. يعرّف zurg نفسه إلى rex، ويرسل مكتبته كاملة، ويقرأ تفاصيل الفيديو والصوت لكل ملف ويرسلها أيضًا، ثم يرسل كل تغيير فور حدوثه.

**لماذا هذا مهم.** هذه هي الصلة الوحيدة بين الاثنين. لا يحتوي rex على إعداد خاص بـ zurg: إذا كان `rex_url` مفقودًا، سيبقى rex فارغًا. يجب أن يكون `rex_url` دائمًا عنوان `http://` العادي لـ rex على شبكتك، وليس عنوان HTTPS من [Use it outside your home](#use-it-outside-your-home-optional)، لأن rex يقبل الإرسال من zurg فقط من شبكاتك الخاصة ([إبقاء المنفذ خاصًا](#keep-the-port-private)). يتيح لك مفتاح DMM أن يسأل zurg موقع DMM عن الفيلم أو الحلقة التي يمثلها كل ملف. ومن دونه يستنتج zurg ذلك من اسم الملف، فتتطابق عناوين أقل.

لن يبدأ zurg بالمفتاح نفسه مرتين، وتكتب لوحة تحكم zurg القيمة `dmm_api_key` في ملف الإعداد عندما تُدخل مفتاحك هناك. إذا لم يكن لديك مفتاح DMM، فاترك `dmm_api_key` خارج الملف.

+++ Linux و macOS
أولًا تحقق مما إذا كان ملف إعداد zurg يحتوي على أحد السطرين:

```bash
grep -n '^rex_url:\|^dmm_api_key:' ~/zurg/config.yml
```

إذا طبع الأمر سطرًا، فهذا المفتاح مضبوط بالفعل. غيّره هناك باستخدام `nano ~/zurg/config.yml`، واتركه خارج أمر `printf` أدناه.

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' >> ~/zurg/config.yml
cd ~/zurg && ./zurg service restart
```
+++ ويندوز
افتح ملف إعداد zurg بالأمر `notepad $HOME\zurg\config.yml`. إذا كان يحتوي بالفعل على السطر `rex_url:` أو `dmm_api_key:`، فغيّر ذلك السطر. أضف الأسطر الأخرى في نهاية الملف:

```yaml
rex_url: http://192.168.1.20:32400
dmm_api_key: your_dmm_key
```

احفظ الملف وأعد تشغيل zurg:

```powershell
cd $HOME\zurg; .\zurg.exe service restart
```
+++

**ما الذي يجب أن تراه.** بعد أن يعيد zurg تحميل المكتبة، يكتب سجل zurg (`~/zurg/logs/zurg.log`، وعلى ويندوز `$HOME\zurg\logs\zurg.log`) السطر `DMM placed N releases` (وإذا لم يكن لديك مفتاح DMM: `Placed N releases by their names (no DMM sponsor key)`)، ويطبع سجل rex:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg upsert: 0 created, 0 updated, 200 held, 0 unchanged, 0 rejected
INFO    FEED identified "Sintel.mp4" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 2 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

يقرأ rex كل ملف من العنوان الموجود في السطر `registered at`، لذلك يجب أن يصل rex إلى zurg على هذا العنوان. لا يكتب rex هذا السطر من جديد إلا عندما يتغير العنوان.

تعني الحالة `held` أن zurg لم يقرأ تفاصيل هذا الملف بعد. يبدأ zurg قراءتها فور اكتمال تحميل المكتبة، واحدًا تلو الآخر، وتصل حلقات الموسم الكامل معًا. ومع مفتاح DMM يصل ما يصل إلى نحو 20 إصدارًا في الدقيقة من التفاصيل المخزنة لدى DMM. قد تستغرق المكتبة الكبيرة عدة ساعات حتى تكتمل. يظهر كل عنوان في rex فور وصول تفاصيله. وأي شيء تضيفه لاحقًا إلى حسابك لدى خدمة الـ debrid سيظهر تلقائيًا بعد أن يقرأه zurg.

**إذا لم يحدث ذلك.**

- لا شيء على الإطلاق في سجل rex: إما أن zurg ما زال يحمل المكتبة، أو أن zurg قديم (حدّثه كما في [step 1](#step-1-install-zurg))، أو أن `rex_url` يحتوي على خطأ مطبعي. يعرض الأمر `grep 'rex feed' ~/zurg/logs/zurg.log | tail -n 5` ما يحدث في جانب zurg (وعلى ويندوز `Select-String 'rex feed' $HOME\zurg\logs\zurg.log | Select-Object -Last 5`). إذا لم يظهر السطر `rex feed: pushing the library to ...`، فهذا يعني أن zurg لم يقرأ `rex_url`. أما السطر `rex feed: snapshot failed, retrying in ...` فيعني أنه لا يستطيع الوصول إلى rex على ذلك العنوان.
- يبقى العنوان في حالة `held` ويكتب zurg `Cannot probe file ...`: فشلت أول قراءة من خدمة الـ debrid. سيحاول zurg مرة أخرى تلقائيًا، لكن **Analyze & Tag Library** ضمن **Utilities** في لوحة تحكم zurg يحاول فورًا.

  ![بطاقة Library Management في صفحة Utilities في zurg، مع الزر Analyze & Tag Library](../assets/rex/72-zurg-analyze-tag.webp)

- تصل العناوين لكن لا تظهر أسطر `identified`: لم يتمكن zurg من مطابقتها بالاسم. وإذا كان `dmm_api_key` مضبوطًا ويكتب zurg `DMM refused the API key for placement`، فهذا يعني أن المفتاح ليس لأحد الرعاة. عندها يطابق zurg بالاسم، ويعيد محاولة المفتاح بعد يوم، أو فورًا عند إعادة التشغيل.
- تظهر العناوين لكن لا شيء يعمل: لا يستطيع rex الوصول إلى zurg على العنوان الموجود في `registered at`. يتحقق صف `upstream failed` في [عندما تحدث مشكلة](#when-something-is-wrong) من ذلك.

هل تشغّل عدة نسخ من zurg (واحدة لكل خدمة debrid)؟ أعطِ كل نسخة اسمًا خاصًا بها بإضافة سطر إضافي، مثل `rex_source: rd` و`rex_source: tb` وهكذا. تملأ جميع هذه النسخ المكتبات نفسها.

### لماذا يضع DMM الملفات {#why-dmm-places-the-files}

غالباً ما تُرقّم أسماء الملفات الحلقات بشكل مختلف عن قوائم الحلقات التي تعرضها تطبيقات Plex. يعرف DMM المكان الحقيقي لكل ملف:

| الإصدار | المسمّى | مكانه الحقيقي |
|---|---|---|
| `[Erai-raws] Hibike Euphonium 3 - 01` | الموسم 1، الحلقة 1 | Sound! Euphonium الموسم 3، الحلقة 1 |
| `[HorribleSubs] One Piece - 486` | الحلقة 486 | الموسم 13، الحلقة 486 |
| `Firefly.S01E02.The.Train.Job` (ترتيب DVD) | الحلقة 2 | الحلقة 1، "The Train Job" |

الملف الذي لا يستطيع zurg تحديد مكانه يبقى بدون مطابقة: فيلم يحمل عنوان ملفه، أو حلقة في مسلسل سُمّي باسم الإصدار، ومرقّمة حسب ترتيب الملفات. إذا كان لديك مفتاح DMM، يسأل zurg DMM عنه مرة أخرى بعد يوم. ويمكنك إصلاحه بنفسك باستخدام **Fix Match** في تطبيق Plex، وأنت مسجّل الدخول بالحساب الجديد الذي يملك rex (يرفض rex هذا الإجراء من الحسابات التي يُشارك معها). العنوان الذي صححته بـ Fix Match يبقى كما حددته.

![قائمة ⋯ لفيلم في تطبيق Plex وفيها Fix Match](../assets/rex/30-plex-fix-match-menu.webp)

![نافذة Fix Match مع نتيجة البحث لاختيارها](../assets/rex/31-plex-fix-match-results.webp)

تعرض لوحة zurg ما فعله مع كل إصدار: افتح الإصدار في **Torrent Manager** وانظر إلى **Placement**. يسأل **Place again** DMM مرة أخرى، ويضع معرّف IMDb المكتوب في **External ID** الإصدار حسب ذلك المعرّف.

![صفحة إصدار في Torrent Manager داخل zurg تظهر فيها External ID وقسم Placement](../assets/rex/70-zurg-placement-row.webp)

## الخطوة 5. شاهد شيئًا {#step-5-watch-something}

**ما الذي يفعله؟** يفتح rex داخل تطبيق Plex، تماماً كما تفتح أي خادم Plex آخر.

**لماذا هذا مهم؟** هذه هي الغاية من الإعداد كله. كما أنه يثبت الحلقة الأخيرة: قراءة rex لملف من zurg أثناء مشاهدتك.

افتح تطبيق Plex (وليس متصفح الويب) على هاتف أو تلفاز أو حاسوب **على الشبكة المنزلية نفسها**. سيظهر rex باسم الجهاز، مع **Movies** و**TV Shows**. اختر فيلماً واضغط على التشغيل.

![تطبيق Plex يعرض مكتبات خادم rex، أي Movies وTV Shows، في الشريط الجانبي بجوار شبكة من الأفلام](../assets/rex/10-plex-server-libraries.webp)

في المنزل لا يلزم أي شيء آخر: تطبيقات Plex تجد rex عبر آلية الاكتشاف المحلي الخاصة بـ Plex وتتصل به عبر شبكتك. يتطلب ذلك أن يكون الجهاز على الشبكة نفسها التي يعمل عليها rex (وليس شبكة الضيوف أو شبكة VLAN منفصلة). يعمل الاكتشاف على المنفذين UDP 32410 و32414، لذا يجب أن يسمح جدار الحماية على جهاز rex بهما (على Windows تتكفل بذلك قواعد جدار الحماية في الخطوة 2). يستجيب rex للاكتشاف عند استخدامه المنفذ 32400. أما إذا نقلت rex إلى المنفذ 32500 لأن Plex يعمل على الجهاز نفسه، فيُترك الاكتشاف لذلك الـ Plex، وتجد التطبيقات rex عبر حساب Plex الذي [شاركته معه](#share-it-with-your-own-account). يعمل app.plex.tv في متصفح الويب في المنزل أيضاً، عبر عنوان HTTPS الذي يمنحه [rex-direct](#rex-direct) لـ rex بعد المطالبة به (rex نسخة nightly 2026.11.02 أو أحدث). في المرة الأولى سيسألك Chrome إن كان بإمكان app.plex.tv الوصول إلى الأجهزة على شبكتك المحلية: اسمح بذلك. الصفحة `http://192.168.1.20:32400/web` ليست Plex Web: فليس لدى rex تطبيق ويب خاص به، وتخبرك تلك الصفحة فقط إن كان rex مطالَباً به وأين تشاهد.

**ما الذي يجب أن تراه؟** ملصقات وعناوين وسنوات كما في أي خادم Plex، والفيلم يعمل.

قد تصادف أمرين:

- **"yourhost server is unclaimed and not secure".** تقول تطبيقات Plex هذا عن أي خادم غير مرتبط بحساب Plex، ولن يشغّل rex أي شيء حتى يُربط بحساب. نفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account). لا تضغط **Claim it now** وأنت مسجّل الدخول باسمك الشخصي: فذلك يسجّل rex على حسابك الخاص.
- **"This server is not powerful enough to convert video".** إن فشلت كل العناوين على كل الأجهزة، فابحث في سجل rex مباشرة بعد ضغطك على تشغيل: إن وجدت `upstream failed` أو `502` هناك، فهذا يعني أن rex لا يستطيع الوصول إلى zurg، ولن يصلح FFmpeg ذلك. يوضح صف `upstream failed` في [عند حدوث خلل](#when-something-is-wrong) ما يجب فعله. أما إن فشلت بعض الملفات فقط، وغالباً فقط في متصفح الويب، فالجهاز لا يستطيع تشغيلها كما هي، وغالباً بسبب صوت AC3 أو DTS. تشغّل تطبيقات Plex على التلفاز والهاتف معظم الملفات كما هي. ولتشغيل كل شيء على كل الأجهزة، اضبط [تحويل الفيديو](#converting-video-optional).

المجلدات الأخرى في zurg غير `movies` و`shows`، مثل `anime`، لا تحتاج إلى أي إعداد: يذهب كل ملف إلى **Movies** أو **TV Shows** بحسب ما يصنّفه zurg. والملف الذي لا يستطيع zurg تحديد نوعه إن كان حلقة يبقى في **Movies**.

لمنح أحد تلك المجلدات مكتبات خاصة به، أضف `rex_movies` تحته في ملف `config.yml` الخاص بـ zurg لمجلد أفلام، و`rex_shows` لمجلد مسلسلات، وكليهما فقط إن احتوى المجلد على النوعين، بجوار مرشّحاته، ثم أعد تشغيل zurg كما في [الخطوة 4](#step-4-connect-zurg-to-rex). يُنشئ كل منهما مكتبة، ولو كانت فارغة: فمجلد أفلام مع `rex_shows` ينتج مكتبة مسلسلات فارغة. يضع DMM بعض ملفات المجلد كأفلام وبعضها كحلقات، وما لا عنوان له من النوع يذهب إلى **Movies** أو **TV Shows**:

```yaml
directories:
  anime:
    rex_shows: Anime
    rex_movies: Anime Movies
  films:
    rex_movies: Films
```

بعد أن يحمّل zurg، ينشئ rex المكتبات **Anime** و**Anime Movies** و**Films**، وينقل إليها ما كان يعرضه من `anime` كما هو: سجل المشاهدة وFix Match والتعديلات كلها. تظهر هذه المكتبات فوراً في Plex Web المفتوح تحت **More** في شريطه الجانبي، حيث يمكنك تثبيتها. شاركها مع حسابك الخاص كما في [الخطوة 3](#share-it-with-your-own-account). أعد تسميتها في تطبيق Plex كما تشاء. وإن حذفت إحداها فستبقى محذوفة، وتعود ملفاتها إلى **Movies** أو **TV Shows**، إلى أن تضيفها من جديد عبر **Add Library**، وتعرض قائمة مجلداته مجلدات zurg. وإزالة `rex_shows` أو `rex_movies` من إعدادات zurg لاحقاً تُبقي المكتبة التي أنشأها rex لها، فارغةً كانت أم لا: احذفها في تطبيق Plex وأنت مسجّل بالحساب الجديد. وإن لم تظهر مكتبة، فسجل zurg أو سجل rex يخبرك بالسبب.

![منتقي المجلدات في Add Library يعرض مجلدات المصدر anime وkids وmovies](../assets/rex/14-plex-add-library-folders.webp)

!!!warning الحذف في تطبيق Plex يحذف من حسابك لدى خدمة debrid
وأنت مسجّل بالحساب الجديد، يحذف **Delete** على فيلم أو حلقة ملفه لدى zurg أيضاً، فيزيل zurg التورنت من حسابك لدى debrid بمجرد ألا يبقى فيه أي ملف. ولا تستطيع الحسابات التي شاركها rex معها الحذف، ومنها حسابك. لإيقاف الحذف: في app.plex.tv وأنت مسجّل بالحساب الجديد، افتح **Settings** ثم **Library** لخادم rex، واضغط **Show Advanced**، وألغِ تحديد **Allow media deletion** ثم احفظ. عندها يرفض rex كل عملية حذف.
!!!

![إعدادات Library لخادم rex مع فتح Show Advanced وتحديد الإطار حول Allow media deletion](../assets/rex/32-plex-allow-media-deletion.webp)

أما العنوان الذي يغادر حسابك لدى debrid بطريقة أخرى، كأن يُزال هناك أو يزيله zurg، فينتقل إلى سلة المهملات في المكتبة داخل rex كما يحدث في Plex: يبقى غير متوفر مع سجل مشاهدته، ويعود كما كان إن أعاده zurg. يفرغ **Empty Trash** على المكتبة السلة نهائياً، و**Empty trash automatically after every scan** (في Settings ثم Library) يفعل ذلك تلقائياً، وهو معطّل افتراضياً.

**انسخ احتياطياً** الملف `rex.db` في مجلد rex (فهو يحتوي على مكتبتك وسجل مشاهدتك وتسجيل دخول zurg، فحافظ على سريته)، وبعد أن تحصل عليهما، الملفين `claim_state.json` و`rex-direct.json` (المطالبة، ومفتاح الشهادة الخاص بـ rex-direct):

+++ Linux وmacOS
```bash
sudo apt install -y sqlite3    # once, on Linux; macOS has it
mkdir -p ~/rex-backup
sqlite3 ~/rex/rex.db ".backup $HOME/rex-backup/rex.db"
cp ~/rex/*.json ~/rex-backup/
```
+++ Windows
لا يتوفر `sqlite3` على Windows، لذا في PowerShell بصلاحيات المسؤول أوقف rex لحظة، مع تعطيل مهمته حتى لا يعيد تشغيله أثناء النسخ، ثم انسخ `rex.db` مع الملفين اللذين بجواره واللذين يبدآن بالاسم نفسه:

```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
New-Item -ItemType Directory -Force $HOME\rex-backup | Out-Null
Copy-Item $HOME\rex\rex.db*, $HOME\rex\*.json $HOME\rex-backup
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++

في Docker تقع الملفات في `~/rex/config`، ولا يقرؤها سوى root. انسخ احتياطياً من داخل الحاوية بالأمر `docker exec rex sqlite3 /config/rex.db ".backup /config/rex.db.bak"`، ثم `mkdir -p ~/rex-backup && sudo cp ~/rex/config/rex.db.bak ~/rex/config/*.json ~/rex-backup/`.

يعيد [استعادة نسخة احتياطية](#restore-a-backup) هذه الملفات إلى مكانها.

لقد انتهيت. الأقسام التالية اختيارية.

## الاستخدام خارج منزلك (اختياري) {#use-it-outside-your-home-optional}

**ما تفعله.** تمنح rex عنوان HTTPS يمكن لتطبيقات Plex خارج المنزل الوصول إليه، وتُبلغ plex.tv بهذا العنوان.

**لماذا هذا مهم.** خارج المنزل، يتصل app.plex.tv فقط بعنوان HTTPS، وتفضّل تطبيقات Plex الأخرى هذا النوع أيضاً. يمكن لخادم Plex الحقيقي أن يعود إلى خادم الترحيل الخاص بـ Plex، أما rex فلا يستطيع ذلك، لذا عليك أن تختار كيف يُوصل إليه. يجب أولاً [ربط](#step-3-add-it-to-a-plex-account) rex بحساب Plex، ويجب على الوكيل الذي يواجه الإنترنت أن يحجب `/rex/` ([إبقاء المنفذ خاصاً](#keep-the-port-private)).

**Plex Pass.** يعمل Plex Web خارج المنزل دون Plex Pass أو Remote Watch Pass على أيٍّ من الحسابين. لم تُختبر تطبيقات Plex الأخرى خارج المنزل.

في وضع الوكيل الافتراضي، تحدّ **سرعة الرفع** لاتصالك المنزلي من جودة التشغيل خارج المنزل. يتحمل اتصال برفع 20 ميغابت/ث فيلم 1080p من نوع WEB-DL بسلاسة، لكنه لا يتحمل ملف remux.

### أيّهما تستخدم {#which-one-to-use}

| وضعك | الخيار المناسب | السبب |
|---|---|---|
| جهاز التوجيه لديك له IP عام ويمكنك توجيه منفذ إليه | **[rex-direct](#rex-direct)** (الأبسط) | مفعّل افتراضيًا: منفذ واحد يُوجَّه. يمنح DMM rex اسمًا وشهادة، ويُبقي الاسم موجّهًا إلى IP منزلك |
| يمكنك تثبيت Tailscale على الأجهزة التي تشاهد عليها | **[Tailscale serve](#tailscale-serve)** (الأفضل) | لا شيء تفتحه على جهاز التوجيه، ويعمل خلف أي اتصال بالإنترنت. تتجدد الشهادة تلقائيًا، ولا يستطيع أحد خارج شبكة tailnet الوصول إلى rex |
| أجهزة بلا Tailscale (تلفاز صديق، أو فندق)، وجهاز التوجيه لديك له IP عام | **[Caddy](#caddy)** مع نطاقك الخاص، أو مع اسم مجاني من `sslip.io` | اتصال مباشر دون أي وسيط، وشهادة مجانية تتجدد تلقائيًا. توجّه المنفذ 443 |
| اتصالك لا يملك IPv4 عامًا (CGNAT أو DS-Lite، وهو شائع لدى مزودي الكابل والشبكات المحمولة وبعض مزودي الألياف) لكنه يملك IPv6 | **[rex-direct عبر IPv6](#rex-direct-over-ipv6)** | لا توجيه منافذ ولا حاجة لاستئجار شيء: تسمح بالمنفذ 32400 عبر IPv6. الأجهزة التي تشاهد عليها تحتاج IPv6 أيضًا، وهو متوفر لدى معظم الشبكات المحمولة |
| اتصالك لا يملك IP عامًا إطلاقًا، أو تشاهد عبر شبكات بلا IPv6، وأجهزة بلا Tailscale | **[VPS صغير](#a-small-vps)** | لا يملك rex خادم ترحيل ولن يحصل على واحد. خادم VPS تستأجره يوفّر IP العام، ويحمل نفقٌ كل شيء إلى rex بعرض النطاق الكامل للخادم |

غير موصى به:

- **Cloudflare Tunnel.** في اختبار وكيل، أسقط النفق أول ترويسة `Range` فأرسل rex الملف كاملًا. مع [التنزيل المباشر](direct-download.md)، يمكن للمشغل أن يتبع رابط المزود ويتجاوز النفق في الفيديو. التحويلات والملفات المُقدَّمة دون إعادة توجيه تمرّ عبر rex والنفق كما في السابق. في وضع `redirect-only` تفشل عمليات التشغيل تلك بدلًا من ذلك. يستمر المشغل في الحصول على الملصقات وتفاصيل المكتبة من rex عبر النفق في كل الأوضاع.
- **Tailscale Funnel وngrok وغيرها من أنفاق الاستضافة.** تفرض حدودًا على عرض النطاق أو البيانات الشهرية، وسرعان ما يستهلكها فيلم واحد. كما أن Tailscale Funnel ينشر rex كاملًا، بما فيه واجهة البرمجة التي يدفع إليها zurg، فيستطيع أي شخص على الإنترنت الإضافة إلى المكتبة أو حذف منها.
- **توجيه المنفذ 32400 دون rex-direct أو شهادة خاصة بك.** ستحصل تطبيقات Plex على عنوان HTTP عادي، ويرفضه app.plex.tv.

### rex-direct

rex-direct هو رد DMM على plex.direct، وهو مفعّل افتراضيًا. على جهاز التوجيه (الراوتر) لديك، وجّه المنفذ 32400 (TCP) إلى جهاز rex. هذا كل شيء، ولا حاجة لإعادة تشغيل أي شيء.

بعد ربط rex، يعطيك DMM اسمين: `<hash>.rex-direct.debridmediamanager.com`، ويشير إلى عنوان IP العام لمنزلك، و`lan.<hash>.rex-direct.debridmediamanager.com`، ويشير إلى عنوان IP الخاص بـ rex داخل شبكتك المحلية، مع شهادة لكليهما. تستغرق الشهادة الأولى بضع دقائق. يخبرك سجل rex بأنها قيد الإصدار، ثم يعرض كل اسم في سطر `rex-direct:`. يلتقط rex عنوان IP المنزلي الجديد وتجديدات الشهادة تلقائيًا. يمكن لحساب Plex واحد أن يحتوي على ما يصل إلى عشرة أسماء rex-direct. في المنزل، يمكن لتطبيقات Plex، بما فيها app.plex.tv، استخدام اسم `lan.`، فيصل إلى rex مباشرة عبر شبكتك. لذلك لا تحتاج إلى توجيه المنفذ إلا عندما تكون خارج المنزل. في app.plex.tv، اسمح بالوصول إلى الأجهزة على شبكتك المحلية عندما يطلب ذلك Chrome، وإلا فسيعود التطبيق إلى الاسم العام، الذي يحتاج إلى توجيه المنفذ. يتحقق [ما يجب أن تراه](#what-you-should-see) من الاسمين.

إذا كان جهاز التوجيه لديك يوجّه منفذًا خارجيًا مختلفًا إلى rex، فأضف المفتاح `REX_DIRECT_PORT=<that port>` كما يوضح [الخطوة 2](#step-2-install-rex) لنظامك، ثم أعد تشغيل rex. توجيه المنفذ لا يفتح الـ API الذي يرسل إليه zurg البيانات. راجع [إبقاء المنفذ خاصًا](#keep-the-port-private).

### rex-direct عبر IPv6 {#rex-direct-over-ipv6}

لاتصال بدون عنوان IPv4 عام (CGNAT أو DS-Lite) ولكن لديه IPv6. بعد أن يتصل DMM بـ rex عبر عنوان IPv6 الخاص به ويجد الخادم نفسه هناك، يوجّه اسم rex-direct الخاص بـ rex إلى هذا العنوان أيضًا. تحتاج إلى rex بالإصدار الليلي 2026.11.08 أو أحدث، وفي Docker تحتاج إلى host networking.

لا يوجد إعادة توجيه للمنافذ في IPv6، ولا ربط للمنافذ أيضًا: يجب أن يستخدم rex المنفذ نفسه من الداخل والخارج، لذا اترك `REX_DIRECT_PORT` غير مضبوط. في جدار الحماية الخاص بجهاز التوجيه، اسمح بالاتصالات الواردة عبر TCP على المنفذ 32400 إلى جهاز rex عبر IPv6. يعرض rex عنوان IPv6 الخاص به بعد دقيقة من بدء تشغيله (أو من المطالبة به)، ثم كل 6 ساعات، لذا أضف القاعدة قبل تشغيل rex، أو أعد تشغيله بعد إضافتها. بعد دقيقة تقريبًا، يُظهر السجل العنوانين معًا:

```
rex-direct: https://<hash>.rex-direct.debridmediamanager.com:32400 -> <IPv4> and <IPv6>
```

إذا لم يظهر أي سطر يحتوي على `and <IPv6>` خلال بضع دقائق، فهذا يعني أن DMM لم يستطع الوصول إلى rex عبر IPv6: تحقّق من قاعدة جدار الحماية، ومن أن rex في Docker يستخدم host networking. على Windows، يعرض rex عنوان IPv6 المؤقت الخاص بـ Windows، والذي يستبدله Windows تقريبًا يوميًا: أوقف العناوين المؤقتة باستخدام الأمر `netsh interface ipv6 set privacy state=disabled` في PowerShell بصلاحيات المسؤول، ثم أعد تشغيل rex حتى يعرض العنوان الثابت. أما `<IPv4>` في ذلك السطر فهو العنوان المشترك لمزود الخدمة، ولا يصل إلى rex، لذا يجب أن تكون الأجهزة التي تشاهد عليها متصلة بـ IPv6 أيضًا. معظم شبكات الهاتف المحمول تدعم IPv6؛ أما شبكة الفندق أو المكتب التي تدعم IPv4 فقط فلا يمكنها الوصول إلى rex بهذه الطريقة.

### Tailscale serve

ثبّت [Tailscale](https://tailscale.com/download) على جهاز rex وعلى الأجهزة التي تشاهد عليها، وسجّل الدخول بالحساب نفسه. ثم على جهاز rex:

```bash
sudo tailscale serve --bg 32400
```

على Windows، شغّله في PowerShell كمسؤول بدون `sudo`. على macOS، استخدم [أداة سطر الأوامر](https://tailscale.com/kb/1080/cli) الموجودة في تطبيق Tailscale بدون `sudo`.

ستطبع العنوان، على سبيل المثال `https://myhost.tailnet.ts.net`. أعطِه لـ rex مع إضافة `:443` إليه: أضف الخيار `--announce-url https://myhost.tailnet.ts.net:443` إلى أمر التشغيل الخاص بـ rex من [الخطوة 2](#step-2-install-rex)، ثم أعد تشغيل rex.

يربط Tailscale أجهزتك ببعضها مباشرةً، لذلك لا يمر البث عبر خوادم Tailscale إلا في الشبكات التي تحجب ذلك.

### Caddy

تحتاج إلى توجيه المنفذ 443 في جهاز الراوتر الخاص بك إلى جهاز rex، وإلى اسم يشير إلى عنوان IP المنزلي:

- **نطاقك الخاص:** سجل `A` مثل `rex.example.com` يشير إلى عنوان IP المنزلي.
- **بدون نطاق:** استخدم `1-2-3-4.sslip.io` مع أرقام عنوان IP العام الخاص بك (يعرضه الأمر `curl -s ifconfig.me`). هذا الاسم يُحلّ دائمًا إلى ذلك العنوان. إذا تغيّر عنوان IP، فحدّث الاسم.

ثبّت [Caddy](https://caddyserver.com/docs/install) وأعطه ملف Caddyfile التالي (`/etc/caddy/Caddyfile` مع حزمة Caddy لنظام Linux؛ وعلى macOS وWindows ملف باسم `Caddyfile` داخل مجلد خاص به، ويقرأه الأمر `caddy run` من داخل ذلك المجلد):

```
rex.example.com {
	respond /rex/* 403
	reverse_proxy 192.168.1.20:32400
}
```

`respond /rex/* 403` يُبقي الـ API الذي يرسل إليه zurg البيانات بعيدًا عن الإنترنت. ولا يزال zurg يصل إليه عبر `http://192.168.1.20:32400`. بعد ذلك، أعد تحميل Caddy (`sudo systemctl reload caddy` مع حزمة Linux). وعلى macOS وWindows، شغّل `caddy run` من داخل مجلده بدلًا من ذلك، وأبقِه يعمل بالطريقة نفسها التي تُبقي بها rex يعمل في [الخطوة 2](#step-2-install-rex)؛ وعلى Windows، اسمح أيضًا للمنفذ TCP 443 بالمرور عبر جدار الحماية كما تفعل الخطوة 2 مع 32400.

يحصل Caddy على شهادة عند تحميل الملف ويجدّدها بنفسه. أضف في نهاية أمر تشغيل rex الخيار `--announce-url https://rex.example.com:443`، ثم أعد تشغيل rex.

### خادم VPS صغير {#a-small-vps}

لاتصال بلا أي IP عام، أو عند المشاهدة من شبكات بلا IPv6: عندها يحمل الخادم الافتراضي الخاص (VPS) كل بث يمر عبر rex، بدلاً من [rex-direct عبر IPv6](#rex-direct-over-ipv6). لا يملك rex خادم وسيط ولن يحصل عليه، لذا يقوم الخادم الذي تستأجره مقام جهاز الراوتر لديك: فهو يملك الـIP العام، ونفق يصل من جهاز rex ويحمل كل شيء إلى rex. أي VPS له IPv4 عام يصلح، بسعر بضعة يوروهات شهرياً. **اختر خطة تغطي حجم البيانات الشهري لما تشاهده خارج المنزل:** كل بايت يمر عبره، وخطة ذات سقف بيانات صغير ستنفد بسرعة.

تحتاج إلى IP الخاص بالـVPS (`1.2.3.4` أدناه)، وفتح المنافذ 443 و80 و7000 عليه، وسلسلة عشوائية طويلة للنفق (`openssl rand -hex 32`).

**على الـVPS**، ثبّت [frp](https://github.com/fatedier/frp/releases) (برنامج `frps`) و[Caddy](https://caddyserver.com/docs/install). أنشئ `frps.toml`:

```toml
bindPort = 7000
auth.token = "your-long-random-string"
proxyBindAddr = "127.0.0.1"
```

يُبقي `proxyBindAddr` طرف النفق على loopback الخاص بالـVPS، فلا يصل الإنترنت إلى rex إلا عبر Caddy. أنشئ `/etc/caddy/Caddyfile`، مع استخدام IP الـVPS بصيغة `1-2-3-4.sslip.io` (اسم مجاني يشير دائماً إلى ذلك الـIP) أو نطاقك الخاص الموجَّه إليه:

```
1-2-3-4.sslip.io {
	respond /rex/* 403
	reverse_proxy 127.0.0.1:32400
}
```

يُبقي `respond /rex/* 403` واجهة البرمجة التي يرسل إليها zurg بعيدة عن الإنترنت. شغّل `frps -c frps.toml` كخدمة، ثم نفّذ `sudo systemctl reload caddy`.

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

شغّله كخدمة: على Linux مثلاً `~/.config/systemd/user/frpc.service` مع `ExecStart=%h/frp/frpc -c %h/frp/frpc.toml` و`Restart=always`؛ وعلى macOS وWindows شغّل `frpc -c frpc.toml` بالطريقة التي يُشغَّل بها rex في [الخطوة 2](#step-2-install-rex). ثم أنهِ أمر تشغيل rex بـ`--announce-url https://1-2-3-4.sslip.io:443`، وأضف المفتاح `REX_DIRECT_URL=off` (خلف CGNAT لا يصل IPv4 الخاص باسم rex-direct إلى rex، لذا لا ينبغي أن يدرجه plex.tv)، ثم أعد تشغيل rex. عندها يمر app.plex.tv في المنزل عبر الـVPS أيضاً، بينما تتصل تطبيقات Plex الأخرى في المنزل بـrex مباشرة.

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

## Sonarr وRadarr وBazarr (اختياري) {#sonarr-radarr-and-bazarr-optional}

لا يحتاج rex إلى نقطة تركيب (mount)، لكن Sonarr وRadarr يحتاجانه، فهما يستوردان إلى نقطة التركيب الخاصة بـ zurg تحت `__magic__`. أعدّهما مع zurg كما يوضح دليل [Sonarr وRadarr للتورنتات](../zurg/guides/sonarr-radarr-torrents.md) أو [لـ Usenet](../zurg/guides/sonarr-radarr.md)، فكل ما يجلبانه يصل إلى rex عبر zurg مثل أي شيء آخر. الترجمات التي يحفظها Bazarr بجانب هذه الملفات المستوردة تظهر في rex خلال دقيقة تقريباً: [الترجمات مع Bazarr](../zurg/guides/subtitles.md). يمكن لـ zurg واحد أن يجمع حساب debrid الخاص بك وUsenet في مكتبة واحدة ([Usenet](../zurg/guides/usenet.md))، ونسختان من الفيلم نفسه تظهران كعنوان واحد في rex، مع نسخة مستقلة لكل منهما.

## تحويل الفيديو (اختياري) {#converting-video-optional}

**ما تفعله.** تتيح لـ rex تحويل ما لا يستطيع الجهاز تشغيله، تماماً كما يفعل Plex.

**لماذا يهم.** بدونها، يظهر على جهاز لا يستطيع تشغيل الملف كما هو الخطأ "This server is not powerful enough to convert video". متصفحات الويب تواجه هذا أكثر من غيرها، مثلاً مع صوت AC3 أو DTS. عندما تفشل كل العناوين على كل الأجهزة، فالسبب شيء آخر: انظر [الخطوة 5](#step-5-watch-something).

ثبّت **jellyfin-ffmpeg** 8، وليس `ffmpeg` الموجود في نظامك. فهذه هي النسخة التي يُقاس بها أداء rex، والنسخة الوحيدة التي تحوّل كل ملفات Dolby Vision، وتعدّل نطاق HDR على شريحة الرسوميات، وترسم الترجمات هناك. أي FFmpeg آخر يحوّل الفيديو العادي، وسجل rex يخبرك بما ينقصه (النسخة الموجودة في Ubuntu 22.04 تنحرف أيضاً بضع ثوانٍ عن الموضع الصحيح). يجدها rex بنفسه.

+++ Linux
تُوضع الحزمة في `/usr/lib/jellyfin-ffmpeg` بجانب أي FFmpeg آخر. السطر الأول يختار النسخة المناسبة لنظامك: توجد نسخ لـ Ubuntu 22.04 و24.04 و26.04 وDebian 12 و13، على amd64 أو arm64. وعلى أي نظام آخر يتوقف `curl` مع خطأ.

```bash
DEB=jellyfin-ffmpeg8_8.1.3-1-$(. /etc/os-release; echo "$VERSION_CODENAME")_$(dpkg --print-architecture).deb
curl -fLO "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/$DEB"
sudo apt install -y "./$DEB" && rm "$DEB"
systemctl --user restart rex
```

على أي توزيعة Linux أخرى، فكّ حزمة jellyfin-ffmpeg المحمولة (portable) داخل `~/rex/ffmpeg`، حيث يبحث rex عنها، ثم أعد تشغيل rex. تستخدم هذه النسخة برنامج تشغيل الرسوميات في نظامك، لذا على نظام أقدم تحوّل على المعالج فقط. استخدم الحزمة حيثما توفرت.

```bash
B=$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
```

مع شريحة رسوميات من Intel أو AMD، شغّل أيضاً `sudo usermod -aG render "$USER"` وأعد التشغيل حتى تنضم الخدمة إلى المجموعة. وداخل LXC، مرّر وحدة GPU إلى الحاوية. الشريحة تجعل التحويل سريعاً، وبدونها يستخدم rex المعالج. وعند عدم وجود شريحة Intel أو AMD، يحاول rex أيضاً مشفّر بطاقة NVIDIA. على Intel، يحوّل `sudo apt install intel-opencl-icd` أيضاً HDR وDolby Vision على الشريحة، بسرعة قريبة من الزمن الحقيقي لدقة 4K على Intel صغير. وبدونه يُحوَّلان على المعالج، وهو ما لا يستطيع Intel منخفض الاستهلاك فعله بالزمن الحقيقي بدقة 4K.
+++ macOS
تُوضع النسخة المحمولة في `~/rex/ffmpeg`، حيث يبحث عنها rex:

```bash
B=$( [ "$(uname -m)" = arm64 ] && echo macarm64 || echo mac64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
launchctl kickstart -k gui/$(id -u)/com.rex
```

على جهاز Mac يحوّل rex دائماً على المعالج، إذ لا توجد طريقة لاستخدام شريحة رسوميات الجهاز.
+++ Windows
تُوضع النسخة المحمولة في مجلد باسم `ffmpeg` داخل مجلد rex، حيث يبحث عنها:

```powershell
cd $HOME\rex
curl.exe -fLO https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Expand-Archive jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip ffmpeg
Remove-Item jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

على Windows يحوّل rex عبر مشفّر بطاقة NVIDIA إن وُجدت، وإلا فعلى المعالج.
+++

**ما يجب أن تراه.** سجل rex فيه سطر `transcoder:` يذكر FFmpeg والعتاد الذي وجده (`hardware none` تعني المعالج). و`transcoder off` عند البدء تعني أنه لم يجد أي FFmpeg. الملف الذي كان يفشل من قبل يعمل الآن، ويُظهر السجل ما جرى تحويله، مثلاً `video=copy h264 audio=ac3->aac 6ch`.

الترجمات في الملف المحوَّل: تُدمج الترجمة المصوّرة في الصورة، وتُرافقه الترجمة التي رفعتها. تحتفظ Plex على Android وiOS أيضاً بالترجمة النصية كمسار منفصل، أما التطبيقات الأخرى فترسمها داخل الصورة. والتنزيلات غير المتصلة المحوَّلة ما زالت تُغفل الترجمات النصية.

## الترجمات {#subtitles}

**ما الذي يفعله.** تبحث ميزة Search Subtitles في تطبيق Plex عن ترجمات من مزود Plex نفسه بعد ربط rex. يتحقق rex من الترجمة التي تختارها مقابل الملف، ويصحح توقيتها إذا تأخرت أو كانت مُعدّة لمعدل إطارات مختلف. عندما يكون حساب Plex الخاص بك مضبوطًا على عرض الترجمات ولا يوجد للعنوان ترجمة بلغتك، يبحث rex عن واحدة لمدة تصل إلى 3 ثوانٍ قبل أن يبدأ التشغيل.

**لماذا يهم.** غالبًا ما تكون النتيجة الأولى من Plex نفسها غير متزامنة مع الملف.

![نافذة Subtitles search في تطبيق Plex تعرض نتائج إنجليزية لفيلم Sintel](../assets/rex/51-plex-search-subtitles.webp)

لا يحتاج الأمر إلى أي إعداد. يتحقق rex من الترجمة مقابل نص الترجمة المدمج في الملف عندما يكون موجودًا. أما الملف الذي لا يحتوي على نص فيُقارَن صوته عند الضغط على تشغيل، وهذا يتطلب إعداد [Converting video](#converting-video-optional) ويقرأ ستة مقاطع من الملف مدة كل منها 90 ثانية.

**ما الذي يجب أن تراه.** يحتوي سجل rex على سطر `SUBTITLE measured` لكل ترجمة يتحقق منها، وسطر `SUBTITLE applied ... corrected by` عندما يصحح واحدة.

## قدرات الأفلام والمسلسلات {#movie-and-tv-capabilities}

أما التنزيلات وتخطّي المقدمة والنهاية وصور المعاينة عند التقديم والإعدادات الأخرى للخادم، فهي موجودة في [دليل إعداد rex](https://github.com/debridmediamanager/rex/blob/main/docs/setup.md#movie-and-tv-capabilities). الموسيقى والتلفزيون المباشر يأتيان من المصادر التي ترسلهما، مثل [rex-live-sports](https://github.com/debridmediamanager/rex-live-sports) للقنوات المباشرة (راجع [حدود rex](https://github.com/debridmediamanager/rex#limits)). لا يوجد DVR، لذلك لا يوجد تسجيل لأي شيء. الصور تأتي فقط من مصدر يرسل صورًا: zurg يرسل الكتب المصورة من مجلد باستخدام [`rex_photos`](../zurg/reference/config.md#directory-options). يعرضها Plex Web، أما تطبيق Plex للأندرويد فلا يعرض مكتبة صور.

أبقِ وضع الوكيل (proxy) الافتراضي للتشغيل المشترك من debrid. Real-Debrid يتتبّع عنوان IP العام لكل جهاز ينزّل منه. استخدام عدة عناوين IP لحساب واحد يعرّضك لتحذير مشاركة الحساب حتى لو نجحت التنزيلات. روابط التنزيل في TorBox تحتوي على مفتاح API كامل، لذلك التحويل المباشر يمنح كل عميل وكل حساب مستخدم مشترك صلاحية الوصول، بما في ذلك الحذف. اقرأ [مخاطر التحويل وطريقة الإعداد](direct-download.md#before-you-start) قبل أن تسمح للتطبيقات بالتنزيل مباشرة من المزوّد.

## تشغيل rex في Docker {#run-rex-in-docker}

هذا هو نفس الإعداد مع تشغيل zurg وrex داخل حاويات على جهاز Linux واحد. الخطوات مطابقة للخطوات السابقة؛ الفرق الوحيد هو طريقة تشغيل كل جزء. على macOS وWindows، يشغّل Docker Desktop الحاويات داخل جهاز افتراضي، لذلك لا تعمل شبكة المضيف (host networking) ولا اكتشاف الشبكة المحلية (LAN discovery) ولا كرت الرسومات كما تعمل على Linux، ولا يستطيع rex الوصول إلى zurg هناك ([الخطوة 1](#step-1-install-zurg)). استخدم الخطوات السابقة بدلاً من ذلك.

### D1. تثبيت zurg في Docker {#d1-install-zurg-in-docker}

**ما الذي يفعله.** يشغّل zurg داخل حاوية، ويظهر الـ mount على الجهاز في `/zurg_mnt/zurg`.

**لماذا هذا مهم.** كما في الخطوة 1، كل ما يعرضه rex يأتي من zurg.

اتبع [صفحة إعداد zurg على Docker](../zurg/setup/docker.md). سكربت التثبيت بسطر واحد هناك يقوم بكل شيء، وقد يطلب أولاً الموافقة على الصلاحيات `read:packages` و`repo` لحساب GitHub الخاص بك، عبر رمز لمرة واحدة في متصفحك. الخطوات اليدوية في الصفحة نفسها تفعل الشيء ذاته بالطريقة اليدوية.

**ما الذي يجب أن تراه.** يجب أن ينتهي الأمر `docker compose exec zurg /app/zurg doctor --working-dir /config` بأسطر `PASS` (السطر `WARN service zurg is not installed` متوقع، لأن Docker هو من يعيد تشغيل zurg وليس systemd)، و

```bash
ls /zurg_mnt/zurg/movies /zurg_mnt/zurg/shows
```

يجب أن تُظهر مكتبتك.

هل شغّلت zurg على Docker من قبل؟ حدّثه بهذا الأمر: `cd ~/zurg && docker compose pull zurg && docker compose up -d zurg`. إذا كانت القيمة `ZURG_TAG` في `~/zurg/.env` تشير إلى إصدار بتاريخ محدد، فغيّرها إلى `latest` أولاً.

### D2. تشغيل rex في Docker {#d2-start-rex-in-docker}

**ما تفعله.** تشغّل rex من صورته (image)، وتحفظ كل ما تحفظه في مجلد بجانب ملف compose.

**لماذا يهم.** هذه هي [الخطوة 2](#step-2-install-rex) في ملف واحد: الصورة هي البرنامج، و Docker يُبقيه قيد التشغيل.

إذا قال `docker ps` إن الصلاحية مرفوضة (permission denied)، ضع `sudo` قبل كل أمر `docker` في هذه الصفحة.

أنشئ مجلدًا، مثلًا `~/rex`، وضع فيه ملف `compose.yml` التالي:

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

- `network_mode: host` يتيح لتطبيقات Plex على شبكتك أن تجد rex بنفسها، ويتيح لـ rex الوصول إلى حاوية zurg.
- هل عندك معالج رسومات من Intel أو AMD؟ أضف `devices: ["/dev/dri:/dev/dri"]` حتى يحوّل rex الفيديو باستخدامه.
- يحصل `./config` على `rex.db` ولاحقًا `claim_state.json`. لا يقرؤهما إلا root، لأن `rex.db` يحتوي على تسجيل دخول zurg.
- هل Plex Media Server يعمل على الجهاز نفسه؟ أضف `command: --port 32500` واستخدم `32500` في أي أمر أو إعداد يذكر `32400`.

```bash
docker compose up -d
docker compose logs -f rex
```

**ما الذي يجب أن تراه.** نفس السطور الموجودة في [الخطوة 2](#step-2-install-rex)، مع `seeded /config/rex.db` و `no source yet`. أبقِ السجل (log) مفتوحًا.

### D3. إضافته إلى حساب Plex {#d3-add-it-to-a-plex-account}

**ما تفعله.** [الخطوة 3](#step-3-add-it-to-a-plex-account) للحاوية، وتُنفَّذ قبل أن يرسل zurg أي شيء حتى تصل العناوين مع ملصقاتها.

اتبع الخطوة 3: أوامر `curl` فيها تعمل كما هي على هذا الجهاز. يظهر الملف `claim_state.json` في `~/rex/config`.

### D4. ربط zurg بـ rex {#d4-connect-zurg-to-rex}

**ماذا يفعل.** نفس [الخطوة 4](#step-4-connect-zurg-to-rex). ملف إعدادات zurg موجود في مجلد compose الخاص بـ zurg، ويملكه root. تحقق منه أولاً، كما في الخطوة 4:

```bash
cd ~/zurg
sudo grep -n '^rex_url:\|^dmm_api_key:' config.yml
```

إذا طبع سطراً، غيّر المفتاح هناك باستخدام `sudo nano config.yml` واتركه خارج `printf`. ثم:

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' | sudo tee -a config.yml >/dev/null
docker compose restart zurg
```

**ما الذي يجب أن تراه.** `SOURCES PUT /rex/sources/zurg -> 200` في سجل rex، والأمر `curl -s http://192.168.1.20:32400/rex/sources` يعرض zurg بعنوان **الحاوية** الخاص به، مثلاً `http://172.18.0.2:9999/dav`. على Linux هذا صحيح، لأن rex يعمل على الجهاز نفسه ويصل إلى الحاوية من هناك.

**zurg و rex على أجهزة مختلفة؟** rex لا يستطيع الوصول إلى عنوان الحاوية هذا. أضف إلى حاوية zurg السطر `network_mode: host` (واحذف أسطر `ports:` منها) حتى تسجّل عنوان LAN الخاص بالجهاز بدلاً من ذلك.

### D5. المشاهدة {#d5-watch}

rex يسجّل في سجلّه كل عنوان كما تقرؤه zurg، كما في [الخطوة 4](#step-4-connect-zurg-to-rex). افتح تطبيق Plex على جهازك في الشبكة كما في [الخطوة 5](#step-5-watch-something).

**ما الذي يجب أن تراه.** تظهر العناوين في **Movies** و**TV Shows**، و`docker compose restart rex` يعيدها مرة أخرى مع `state file /config/rex.db: restored` و`source zurg: registered`.

### D6. التحديث {#d6-update}

```bash
cd ~/rex && docker compose pull && docker compose up -d
```

rex يعود بنفس المكتبة. أما zurg فراجع [إدارة zurg وتحديثه](../zurg/setup/docker.md#managing-and-updating-zurg).

تأتي الصورة مع jellyfin-ffmpeg، لذا فإن [تحويل الفيديو](#converting-video-optional) يحتاج فقط إلى تمرير شريحة الرسوميات إلى الحاوية. يعمل HTTPS كما سبق: تعمل Tailscale وCaddy وfrp على الجهاز نفسه، وأما `--announce-url ...` فتُكتب في `command:` داخل ملف compose.

## إبقاء المنفذ خاصًا {#keep-the-port-private}

واجهة برمجة التغذية الخاصة بـ rex، التي يرسل إليها zurg البيانات، لا تطلب كلمة مرور. هي تستجيب فقط من هذا الجهاز، ومن شبكتك المنزلية ومن Tailscale. لذلك، إن وجّهت منفذ rex لـ [rex-direct](#rex-direct) أو سمحت بالوصول عبر IPv6، فهذا لا يفتحها. أما الراوتر الذي يعطي الزوار من الخارج عنوانه الخاص، فيجعلهم يبدون وكأنهم محليون، وهذا يفتح التغذية للإنترنت. والوكيل (البروكسي) الموجود على جهاز rex يبدو محليًا بالنسبة لـ rex، لذلك احرص على حجب `/rex/*` في أي وكيل (بروكسي) يواجه الإنترنت، كما يفعل مثال [Caddy](#caddy).

## التحديث {#updating}

- **zurg:** كما في [الخطوة 1](#step-1-install-zurg).
- **rex:** لا يقوم rex بالتحديث التلقائي أبدًا. شغّل كتلة التنزيل في [الخطوة 2](#step-2-install-rex) مرة أخرى (فهي تستبدل البرنامج ومجلد `data/`، وتترك `rex.db` ومفاتيحك و`claim_state.json` و`rex-direct.json` كما هي)، ثم أعد تشغيل rex كما توضح الخطوة 2. على Windows، شغّل في PowerShell بصلاحيات المسؤول الأمر `Disable-ScheduledTask rex; Stop-Process -Name rex` قبل كتلة التنزيل، لأن Windows لا يسمح باستبدال `rex.exe` أثناء تشغيله، ولأن المهمة المجدولة ستعيد تشغيل rex وإلا. ثم شغّل بعدها الأمر `Enable-ScheduledTask rex; Start-ScheduledTask rex`. وإذا خرج rex بعد ذلك برسالة `unrecognized arguments`، فاحذف الخيارات التي تذكرها الرسالة من أمر تشغيل rex، فلم تعد هذه الخيارات موجودة في rex.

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

انسخ نسخة احتياطية كما في [الخطوة 5](#step-5-watch-something)، ثم أوقف rex على الجهاز القديم نهائياً، كما تفعل الكتلة الأولى في [إزالة rex](#remove-rex). على الجهاز الجديد، نفّذ [الخطوة 2](#step-2-install-rex)، لكن انسخ ملفات النسخة الاحتياطية إلى مجلد rex قبل أن تجعله خدمة. الخادم هو نفسه بالنسبة لتطبيقات Plex لديك، ولا يزال مربوطاً بحسابك ومشاركاً. ثم:

- ضع عنوان IP الجديد للشبكة المحلية في `rex_url` الخاص بـ zurg، وأعد تشغيل zurg ([الخطوة 4](#step-4-connect-zurg-to-rex)).
- انقل إعادة توجيه المنافذ في جهاز التوجيه إلى الجهاز الجديد، أو قاعدة جدار حماية IPv6 قبل أن يبدأ rex هناك. يبقى اسم rex-direct كما هو ويتبع عنوان IP العام الجديد تلقائياً. أعد إعداد Tailscale serve وCaddy على الجهاز الجديد.

### نقل rex إلى حساب Plex آخر {#move-rex-to-another-plex-account}

إذا فقدت الحساب الذي ربطت به rex أو تم حظره، أو أردت استخدام rex على حساب آخر، فأنشئ حسابًا جديدًا، ثم أوقف rex، واحذف `claim_state.json` من مجلد rex، وشغّل rex من جديد، وكرر [الخطوة 3](#step-3-add-it-to-a-plex-account): الربط ثم المشاركة مع الجميع مرة أخرى. إذا كنت ما زلت قادرًا على تسجيل الدخول إلى الحساب القديم، فأزل rex منه أيضًا: في app.plex.tv افتح **Settings** ثم **Authorized Devices**، وفلتره حسب **Servers**، ثم أزله. هاتان الخطوتان هما كل عملية إلغاء الربط. ليس لدى rex خيار لتسجيل الخروج: طلب تسجيل الخروج من Plex (`DELETE /myplex/account`) يرد بالرمز 200 لكنه يترك rex مرتبطًا. تبقى المكتبة و Fix Match والتعديلات واسم rex-direct كما هي، ويعود سجل مشاهدة كل شخص بعد أن تُشارك rex مع حسابه من جديد.

### أي rex تشغّل؟ {#which-rex-do-i-run}

ليس لدى rex أمر لعرض الإصدار. يظهر تاريخ النسخة الليلية في اسم الملف الذي نزّلته (`2026.10.30.0040-nightly`)، وملف البرنامج يحمل التاريخ نفسه: `ls -l ~/rex/rex` (على Windows استخدم `(Get-Item $HOME\rex\rex.exe).LastWriteTime`). رقم إصدار Plex الذي تعرضه تطبيقاتك ليس إصدار rex. rex يعرض عمداً إصدار Plex Media Server الحالي، لذلك تعامله التطبيقات على أنه محدَّث، وزر **Check for Updates** يقول دائماً إنه محدَّث.

### البدء من جديد {#start-over}

لإعادة ملء المكتبة من zurg مع الاحتفاظ بالمطالبة والمشاركات: أزِل zurg كمصدر (`curl -s -X DELETE http://192.168.1.20:32400/rex/sources/zurg`، ثم أرسل طلب `DELETE` إلى مسار `confirm` الذي يردّ به الخادم، خلال خمس دقائق)، ثم أعد تشغيل zurg. هذا يحذف سجل المشاهدة لما أرسله zurg. للبدء من الصفر، أوقف rex، واحذف الملفات `rex.db` و`rex.db-wal` و`rex.db-shm` و`claim_state.json` و`rex-direct.json`، ثم شغّل rex، وأزِل الخادم القديم من الحساب الجديد كما هو موضح أدناه، ونفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account) ثم أعد تشغيل zurg.

### إزالة rex {#remove-rex}

أوقف rex نهائياً:

+++ Linux
```bash
systemctl --user disable --now rex && rm ~/.config/systemd/user/rex.service
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist && rm ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
في PowerShell بصلاحيات المسؤول:

```powershell
Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex
Remove-NetFirewallRule -DisplayName rex, "rex discovery"
```
+++ Docker
```bash
cd ~/rex && docker compose down
```
+++

ثم احذف سطر `rex_url` من ملف `config.yml` الخاص بـ zurg، وأعد تشغيل zurg. ادخل إلى app.plex.tv بالحساب الجديد، وافتح **Settings**، ثم **Authorized Devices**، وفلتر حسب **Servers**، واحذف rex. احذف توجيه المنفذ (port forward) من الراوتر الخاص بك (أو قاعدة جدار الحماية لـ IPv6)، واحذف مجلد rex.

### الحصول على المساعدة {#getting-help}

إسأل في منتدى **rex-support** على [Discord](https://discord.com/invite/7u4YjMThXP) الخاص بـ DMM: صفحة [الحصول على المساعدة](../guides/remote-help.md) توضح ما يجب تضمينه، وكيف يحصل الداعمون على مساعدة عن بُعد.

## عندما تحدث مشكلة {#when-something-is-wrong}

**طلب المساعدة في Discord.** انشر رمز الدعم هناك، لا سجل rex: مواضيع الدعم عامة، وقد يحتوي السجل على الرموز المميزة (tokens). يرسل `rex support` سجل rex وكيف يبدو zurg من جهاز rex إلى خادم الدعم الخاص بـ DMM، مع إخفاء الرموز المميزة وكلمات المرور، ثم يطبع الرمز. لا يستطيع فتحه إلا فريق الدعم في DMM، ويُحذف بعد 7 أيام. يتوفر في إصدارات rex الليلية من 2026-12-06 فصاعدًا، وفي أول إصدار بعد 0.6.0. إذا أجاب rex قديم بأنه لا يعرف الأمر، فحدّث rex أولًا.

```bash
cd ~/rex && ./rex support                                          # macOS
journalctl --user -u rex -n 20000 | ~/rex/rex support --log -      # Linux
docker logs rex 2>&1 | docker exec -i rex /rex/rex support --log - # Docker
```

```powershell
cd $HOME\rex; .\rex.exe support
```

| ما تراه | ما الذي تفعله |
|---|---|
| `/rex/sources` يبقى `{"size":0}` | zurg قديم، أو `rex_url` خاطئ، أو مكتبة zurg ما زالت تُحمَّل. حدّث zurg كما في [الخطوة 1](#step-1-install-zurg) وانظر إلى نهاية سجل zurg ([الخطوة 4](#step-4-connect-zurg-to-rex)) |
| سجل rex يقول `held ... no media_info yet` وتبقى المكتبة فارغة | zurg لم يقرأ الملفات بعد. انتظر حتى تُحمَّل مكتبته؛ وإذا سجّل zurg `segmentation fault`، فحدّثه وأعد تشغيله كما في [الخطوة 1](#step-1-install-zurg) |
| العناوين تظهر أسماء الملفات بدون ملصقات | rex غير مرتبط بحساب Plex: نفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account). إذا طالبت به بعد أن أرسل zurg العناصر، فستأخذ أسماءها تلقائيًا بعد نجاح المطالبة |
| الفيلم يظهر باسم ملفه، أو حلقة تقع في مسلسل يحمل اسم إصدارها | لم يتمكن zurg من تحديد مكانها. بدون `dmm_api_key` يعني ذلك أن بحث العناوين لم يجد الاسم؛ ومع المفتاح يعني أن DMM لم تحدد مكانها بعد، فيسأل zurg مرة أخرى بعد يوم. لوحة zurg تبيّن السبب: صفحة الإصدار في **Torrent Manager** فيها صف **Placement** (**Unplaced**، **Not asked yet**) وزر **Place again**، ويمكن إعطاء الإصدار غير المحدد معرّف IMDb من هناك. يصلح **Fix Match** الأمر يدويًا |
| عنوان موضوع في مسلسل خاطئ أو مطابق لفيلم خاطئ | حدّدت DMM مكانه بشكل خاطئ. مع تعيين `dmm_api_key` يسأل zurg DMM مرة أخرى كل أسبوع، وهذا يفيد بعد أن تتعلم DMM الصواب. إلى أن يحدث ذلك، وفي كل الحالات بدون مفتاح، استخدم **Fix Match** في تطبيق Plex وأنت مسجّل الدخول بالحساب الجديد الذي يملك rex؛ يرفض rex ذلك (403) للحسابات التي شاركها معها |
| كل العناوين تفشل على كل جهاز، غالبًا مع رسالة "This server is not powerful enough to convert video"، وسجل rex يظهر `upstream failed` أو `502` مباشرة بعد أن تضغط Play (مع إعداد FFmpeg يظهر `TRANSCODE ... exited` مع اتصال مرفوض أو منتهي المهلة) | لا يستطيع rex الوصول إلى zurg على العنوان الذي أعطاه إياه zurg، وFFmpeg لا يصلح ذلك. يُظهر `curl -s http://192.168.1.20:32400/rex/sources` هذا العنوان كقيمة `url` لـ zurg. على جهاز rex، شغّل `curl -I` عليه: أي استجابة HTTP، بما فيها `401`، مقبولة؛ أما `Failed to connect` فتعني أن rex لا يصل إلى zurg هناك. عنوان `172.` يخص حاوية. zurg في Docker Desktop على Windows أو macOS: أزله وثبّت zurg كما في [الخطوة 1](#step-1-install-zurg). zurg في Docker على Linux ورex على جهاز آخر: أعطِ حاويته `network_mode: host` كما في [D4](#d4-connect-zurg-to-rex). الإصدارات الأحدث تقولها صراحة: يسجل rex `SOURCES zurg: cannot reach ... from this machine`، ويسجل zurg `rex feed: rex cannot reach zurg at ...` |
| سجل rex يُظهر `upstream failed: no source ... configured` | ليس لدى rex تسجيل من zurg. أعد تشغيل zurg ([الخطوة 4](#step-4-connect-zurg-to-rex)) ليسجّل من جديد |
| سجل rex يُظهر `part ... is unavailable upstream` | لا يملك zurg هذا الملف الآن: إما ما زال يحمّل مكتبته، أو غادر الإصدار حسابك في الـ debrid |
| لا شيء يُشغَّل وسجل rex يُظهر `PART ... upstream 401` أو `403` | رفض zurg تسجيل دخوله هو. أعد تشغيل zurg ([الخطوة 4](#step-4-connect-zurg-to-rex)) ليرسل إلى rex بيانات الدخول الحالية |
| بعض الملفات فقط تفشل مع "This server is not powerful enough to convert video"، وغالبًا فقط في متصفح الويب | الجهاز لا يستطيع تشغيل الملف كما هو. جرّب تطبيق Plex على تلفاز أو هاتف، أو أعدّ [تحويل الفيديو](#converting-video-optional) |
| ملف Dolby Vision يفشل وسجل rex يقول `DoVi (Profile 5) color space is not supported` | ليس لدى rex برنامج FFmpeg، أو لديه نسخة ليست jellyfin-ffmpeg. ثبّت jellyfin-ffmpeg كما يوضح [تحويل الفيديو](#converting-video-optional)، واترك **Enable HDR tone mapping** مفعّلًا (Settings، Transcoder) |
| rex يخرج برسالة `cannot bind ...:32400 (another rex or Plex on this port? ...)` | برنامج آخر يحجز المنفذ. Plex Media Server على هذا الجهاز: استخدم `--port 32500` كما تقول [الخطوة 2](#step-2-install-rex). rex آخر، مثلًا شغّلته يدويًا: أوقف ذلك |
| جهاز في المنزل لا يستطيع الاتصال، وسطر `heartbeat ... ->` في rex لا يُظهر `http://192.168.1.20:32400` | يعلن rex عنوان الشبكة الخاصة التي يصل منها إلى الإنترنت؛ وخلف VPN أو Tailscale exit node لا تكون تلك شبكتك المنزلية. أضف إلى أمر تشغيل rex ([الخطوة 2](#step-2-install-rex)) `--announce-url http://192.168.1.20:32400` وأعد تشغيل rex |
| في المنزل، لا يصل app.plex.tv إلى rex، ولا يجيب عنوان `lan.` من [ما يجب أن تراه](#what-you-should-see) | بعض الراوترات ومرشّحات DNS تحجب اسمًا عامًا يشير إلى عنوان منزلي (DNS rebind protection). اسمح بـ `rex-direct.debridmediamanager.com` هناك، كما يسمح مستخدمو Plex بـ `plex.direct` |
| جهاز آخر لا يستطيع الوصول إلى rex على Windows، رغم وجود قواعد جدار الحماية في الخطوة 2 | إذا ضغطت يومًا **Cancel** عندما سألك Windows إن كان يسمح لـ rex، فقد حفظ Windows قاعدة تحجبه، وهي تتغلب على قواعد المنافذ. أزلها في PowerShell بصلاحيات المسؤول: <code>Get-NetFirewallApplicationFilter -Program "$HOME\rex\rex.exe" &#124; Get-NetFirewallRule &#124; Where-Object Action -eq Block &#124; Remove-NetFirewallRule</code> (إذا كان rex في مكان آخر، فاستخدم مساره) |
| rex غير ظاهر في تطبيقات Plex خارج المنزل | لم تطالب به، أو الجهاز لا يصل إلى العنوان HTTPS (العنوان الخاص بالـ tailnet يحتاج Tailscale على ذلك الجهاز؛ و[rex-direct عبر IPv6](#rex-direct-over-ipv6) يحتاج IPv6 على شبكة ذلك الجهاز) |
| السجل يقول `waiting for a claim` | نفّذ [الخطوة 3](#step-3-add-it-to-a-plex-account) |
| rex يخرج برسالة `argument --announce-url: '...' is not an http:// or https:// address` | أعطِ `--announce-url` العنوان وحده، مثل `https://myhost.tailnet.ts.net:443`: بدون أقواس أو علامات تنصيص أو رابط حوله |
| zurg يتوقف عند تسجيل الخروج | على Linux، شغّل `sudo loginctl enable-linger "$USER"` (الخطوة 1) |
| zurg لا يبدأ بعد أن عدّلت `config.yml` | المفتاح كان موجودًا في الملف، ويُبلغ zurg `mapping key "..." already defined`: احذف أحد الاثنين |
