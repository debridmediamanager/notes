# الإعداد {#setup}

ثبّت الطريقة الأسرع على Linux وmacOS وWindows هي مُثبِّت الملف الثنائي (binary installer). يبقى Docker متاحًا على مضيف Linux عندما تكون الحاوية أنسب. أما Docker Desktop على macOS وWindows فيشغّل الحاويات داخل VM، لذلك لا يمكن أن يظهر الجبل (mount) في Finder أو Explorer، ولا يستطيع rex الوصول إلى zurg. استخدم الملف الثنائي هناك.

## مُثبِّتات بسطر أوامر واحد للراحة {#one-line-convenience-installers}

ينزّل المثبِّتات نسخة sponsor الليلية. سجّل كعضو sponsor في [gatekeeper](https://gatekeeper.debridmediamanager.com/) أولاً. هذا يمنح حساب GitHub الخاص بك حق الوصول.

لتثبيت sponsor جديد، اختر الأمر المناسب لجهازك:

+++ Linux و macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker على Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
في PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

يتحقق المثبِّت الأولي من متطلبات النظام، ويسجّل الدخول إلى GitHub للتحقق من صلاحية sponsor، ثم ينزّل النسخة المناسبة لجهازك ويشغّل أداة اختيار المزوّد. الملفات التنفيذية والإعدادات الموجودة تبقى كما هي. ويحتوي كل دليل أدناه أيضاً على الطريقة اليدوية الكاملة.

- [لينكس](linux.md)
- [Docker](docker.md) (أجهزة Linux)
- [Unraid](unraid.md) (قالب Real-Debrid العام)
- [macOS](macos.md)
- [ويندوز](windows.md)

بعد تثبيت zurg، يغطي قسم [المزوّدون](../providers/index.md) طريقة ربطه بحساب. توجد صفحة لكل خدمة تشرح بيانات الاعتماد وإدخال `config.yml` وما تختلف فيه تلك الخدمة. هذه الصفحات مكتوبة لتثبيت Docker. في التثبيت كملف ثنائي، يبقى إدخال `config.yml` للمزوّد وخطوات لوحة التحكم كما هي، ويحل `./zurg service restart` (و`.\zurg.exe service restart` على Windows) محل `docker compose restart zurg`. أما سطر `docker compose run --rm zurg setup` فيصبح `./zurg setup` (أو `.\zurg.exe setup` على Windows) مع الخيارات نفسها، باستثناء الخيارات الخاصة بالحاوية `--no-service --skip-downloads --mount-path /zurg_mnt/zurg`. وفي هذه الحالة يشير خيار `--…-file` إلى ملف على جهازك بدلاً من ملف داخل `/config`.
