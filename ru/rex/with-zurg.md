# rex с zurg {#rex-with-zurg}

[rex](https://rex.debridmediamanager.com/ru/) — это медиасервер для официальных приложений Plex, который не хранит никаких файлов. Официальные приложения Plex видят его как обычный сервер Plex. Наполнить его можно любым приложением ([rex с вашим приложением](any-source.md)); эта страница настраивает его вместе с zurg, который передаёт ему вашу библиотеку debrid, а при нажатии на «Воспроизвести» rex стримит файл напрямую из zurg. Ничего не скачивается заранее.

Эта страница проведёт вас от нуля до просмотра фильма, шаг за шагом. В каждом шаге описано, что он делает, зачем он нужен и что вы должны увидеть, прежде чем перейти дальше. Если увиденное не совпадает с описанием, остановитесь: следующий шаг это не исправит.

![zurg регистрируется в rex и передаёт ему библиотеку; приложения Plex воспроизводят через rex, который читает каждый файл из zurg](../assets/rex/how-it-fits.svg)

Четыре вещи, которые нужно знать перед стартом:

- **zurg — это часть, которая общается с вашим сервисом debrid.** Он составляет список того, что есть в вашем аккаунте, и отдаёт файлы.
- **rex — это часть, с которой общаются ваши приложения Plex.** Он не хранит файлы и не нуждается в диске для медиа. Ему не нужны rclone или монтирование.
- **zurg сам сообщает rex о себе.** Вы даёте zurg адрес rex, а дальше zurg всё делает сам. Данные zurg вводить в rex не нужно.
- **zurg и DMM определяют, что за файл; Plex его описывает.** zurg спрашивает DMM, какой это фильм или эпизод, а rex показывает это название с постерами и описаниями из собственных метаданных Plex, как только rex подключён к аккаунту Plex. rex никогда не угадывает по имени файла.

rex бесплатен для личного использования (PolyForm Noncommercial): нет спонсорского уровня и не нужен аккаунт, чтобы его скачать. Ночная сборка zurg, которую использует это руководство, остаётся спонсорским релизом; [rex с вашим приложением](any-source.md) запускает rex без неё. Есть только телефон или ТВ-приставка? zurg+rex, сервер Plex на вашем телефоне, запускает zurg и rex вместе прямо на нём: см. [руководство для Android](../zurg/guides/android.md).

## Смотрите настройку {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/5bYEiKL6KCM" title="Real-Debrid · zurg + rex · Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Смотрите на YouTube на [английском](https://youtu.be/5bYEiKL6KCM) или [бразильском португальском](https://youtu.be/b58Udk-lKkY).

## Перед началом {#before-you-start}

| Что нужно | Зачем |
|---|---|
| Машина, которая работает постоянно: Linux (Ubuntu 22.04 или новее), macOS или Windows (64-бит). Подойдёт Proxmox LXC, в том числе непривилегированный, если в нём включён FUSE (Options > Features > FUSE): установщик zurg без `/dev/fuse` останавливается | rex и zurg — это серверы: твои приложения Plex обращаются к ним каждый раз, когда ты нажимаешь «играть». Там, где команды отличаются, у шага есть вкладка для каждой системы. [Docker](#run-rex-in-docker) описан ниже, для Linux |
| 1 ГБ оперативной памяти | При 4,062 фильмах и 656 сериалах (34,678 серий) rex использовал меньше 500 МБ при запуске и около 730 МБ при просмотре библиотеки; конвертация видео требует больше. zurg нужно мало |
| Аккаунт debrid (Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud) или Usenet | Именно там на самом деле хранятся твои фильмы и сериалы |
| Аккаунт GitHub с доступом к спонсорским релизам zurg | Ночная сборка zurg — это приватный релиз GitHub. [gatekeeper](https://gatekeeper.debridmediamanager.com/) открывает доступ твоему аккаунту, когда ты становишься спонсором. Установщик zurg входит в аккаунт один раз |
| Твой API-ключ DMM, который выдаёт [gatekeeper](https://gatekeeper.debridmediamanager.com/) после спонсорства (необязательно) | zurg спрашивает у DMM, что это за файл. Без ключа zurg определяет это по названию релиза через бесплатный поиск по названиям DMM: совпадает меньше тайтлов, а аниме с нумерацией по всей серии остаётся в порядке файлов |
| Новый аккаунт Plex, созданный специально для rex | rex берёт все названия, постеры, описания и названия серий из Plex, когда он [добавлен в аккаунт Plex](#step-3-add-it-to-a-plex-account). До этого названия остаются именами файлов, и постеров нет |

Эта страница требует ночную сборку rex **2026.10.25 или новее** и ночную сборку zurg **2026.10.27 или новее**.

## Шаг 1. Установите zurg {#step-1-install-zurg}

**Что делает.** Скачивает zurg, спрашивает данные твоего debrid-аккаунта и запускает zurg как службу, которая поднимется после перезагрузки.

**Почему это важно.** Всё, что показывает rex, берётся из zurg. Если zurg не видит твою библиотеку, rex её тоже не увидит.

**На Windows и macOS ставь zurg установщиком ниже, а не в Docker Desktop.** rex читает каждый файл по адресу, который ему даёт zurg, а до zurg внутри Docker Desktop он не достучится: тайтлы появятся, а воспроизводиться ничего не будет.

+++ Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
sudo loginctl enable-linger "$USER"
```

zurg окажется в `~/zurg`. Вторая строка оставит твои службы запущенными после выхода из системы.
+++ macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```

zurg окажется в `~/zurg`. Установщик также ставит macFUSE, и macOS может попросить разрешить его в **System Settings**, **Privacy & Security**, а потом перезагрузиться: [zurg на macOS](../zurg/setup/macos.md).
+++ Windows
В PowerShell:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

zurg окажется в `$HOME\zurg` (`C:\Users\you\zurg`). Установщик также ставит WinFsp, запрашивая подтверждение администратора, и запускает zurg при каждом входе в Windows: [zurg на Windows](../zurg/setup/windows.md).
+++

Установщик спросит, какими сервисами ты пользуешься (введи `1` для Real-Debrid), а потом попросит API-токен. Токен скрыт, пока ты его вставляешь.

**Что должно появиться.** Установщик завершится списком строк `PASS` и строкой `==> zurg is installed in` с папкой zurg. Потом zurg загрузит твою библиотеку: несколько секунд для небольшого аккаунта и около десяти минут для аккаунта с тысячей релизов на Real-Debrid. Открой панель zurg по адресу `http://<this machine>:9999`: когда загрузка закончится, **Library Size** покажет количество твоих элементов.

Уже запускал zurg? Обнови и перезапусти его командой `cd ~/zurg && ./zurg update && ./zurg service restart` (на Windows: `cd $HOME\zurg; .\zurg.exe update; .\zurg.exe service restart`).

## Шаг 2. Установите rex {#step-2-install-rex}

**Что делает этот шаг.** Скачивает rex в `~/rex` (`$HOME\rex` в Windows) и запускает его как службу со всем, что нужно следующим шагам. Шаги после этого не требуют перезапуска; перезапуск нужен только в необязательных разделах ниже.

**Почему это важно.** rex — это то, с чем разговаривают ваши приложения Plex. При первом запуске создаётся `rex.db`, в котором хранятся ваши библиотеки, всё, что присылает zurg, и история просмотров.

В Linux вместо этого можно запустить zurg и rex в Docker: см. [Запуск rex в Docker](#run-rex-in-docker).

+++ Linux и macOS
```bash
mkdir -p ~/rex && cd ~/rex
TAG=$(curl -fsSL 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1' | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -1)
P=$(uname -s | tr A-Z a-z)-$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/')
curl -fL "https://github.com/debridmediamanager/rex/releases/download/$TAG/rex-$TAG-$P.tar.gz" | tar xz --strip-components=1
```
+++ Windows
В PowerShell:

```powershell
New-Item -ItemType Directory -Force $HOME\rex | Out-Null; cd $HOME\rex
$tag = (Invoke-RestMethod 'https://api.github.com/repos/debridmediamanager/rex/releases?per_page=1')[0].tag_name
curl.exe -fLO "https://github.com/debridmediamanager/rex/releases/download/$tag/rex-$tag-windows-amd64.zip"
tar -xf "rex-$tag-windows-amd64.zip" --strip-components=1; Remove-Item "rex-$tag-windows-amd64.zip"
```
+++

Это скачает самую новую сборку rex для вашей машины, обычно ночную (nightly).

Узнайте LAN IP rex, его адрес в домашней сети. В Linux `hostname -I` выводит несколько адресов: возьмите тот, что относится к домашней сети, а не начинающийся с `172.17.` (Docker) или `100.` (Tailscale). В macOS `ipconfig getifaddr en0` покажет его (`en1`, если первая команда ничего не выводит). В Windows `ipconfig` покажет его как **IPv4 Address** в разделе вашего Wi-Fi или Ethernet-адаптера. **На этой странице везде указан адрес `192.168.1.20`: подставьте свой.** По нему приложения Plex, zurg и ваши команды обращаются к rex.

**Plex Media Server работает на той же машине?** Завершите команду запуска rex ниже параметром `--port 32500` и используйте `32500` вместо `32400` везде, где команда или настройка содержит `32400`, включая правило брандмауэра Windows. Plex уже занимает порт 32400 и порты, по которым приложения находят серверы, а на любом другом порту rex оставляет их Plex. Тогда в ваших приложениях будет два сервера с именем машины: rex — тот, что вам открыт, с именем нового аккаунта рядом. Когда rex будет привязан к аккаунту Plex ([шаг 3](#step-3-add-it-to-a-plex-account)), его можно переименовать: войдите в Plex под этим аккаунтом, откройте **Settings** в rex, раздел **General**, измените **Friendly name** и сохраните, затем перезапустите rex, как показано ниже. После перезапуска приложения Plex покажут его под новым именем.

Теперь сделаем из rex службу:

+++ Linux
Создайте `~/.config/systemd/user/rex.service`:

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

**Команда запуска** rex — строка `ExecStart`, а ключи задаются в `~/rex/rex.env`, по одному `NAME=value` на строку. После изменений перезапустите rex командой `systemctl --user daemon-reload && systemctl --user restart rex`. `journalctl --user -u rex -f` показывает его лог.
+++ macOS
`run.sh` запускает rex в его папке, а LaunchAgent запускает `run.sh` при входе в систему:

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

**Команда запуска** rex — последняя строка `~/rex/run.sh`, а ключи задаются в `~/rex/rex.env`, по одному `NAME=value` на строку. После изменений перезапустите rex командой `launchctl kickstart -k gui/$(id -u)/com.rex`. `tail -f ~/rex/rex.log` показывает его лог.

rex работает, пока вы вошли в систему на Mac. Если Mac перезагружается сам, включите автоматический вход (**System Settings**, **Users & Groups**). Если брандмауэр macOS включён, разрешите rex, когда macOS об этом спросит, или добавьте `~/rex/rex` в **Options** брандмауэра.
+++ Windows
Откройте PowerShell **от имени администратора** и перейдите в папку rex командой `cd $HOME\rex`. Сначала создайте `run.cmd`, который запускает rex в его папке и пишет лог в `rex.log`. Блокнот предложит создать файл:

```powershell
notepad run.cmd
```

```bat
@echo off
cd /d "%~dp0"
rex.exe 2>> rex.log
```

Сохраните файл. Затем разрешите сети доступ к порту rex и к двум портам обнаружения через брандмауэр Windows и настройте запуск rex в фоне при старте системы, независимо от того, вошли вы в систему или нет:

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

**Команда запуска** rex — строка `rex.exe` в `run.cmd`, а ключи задаются над ней, по одному `set NAME=value` на строку. После изменений перезапустите rex командой `Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex` в PowerShell от имени администратора. `Get-Content $HOME\rex\rex.log -Wait` показывает его лог.

Запустили rex вручную в PowerShell? Тогда его лог есть только в этом окне, файла `rex.log` нет, и после перезагрузки ничего его не запустит. rex хранит базу данных и свою привязку в папке, из которой запущен, поэтому rex, запущенный из другой папки, будет новым, непривязанным сервером. Остановите его через Ctrl+C и запустите снова из папки rex с теми же флагами или, лучше, настройте задачу, описанную выше.

rex работает без окна, поэтому закрыть его по ошибке нечем: Windows запускает его через минуту после загрузки, вошли вы в систему или нет, а второй триггер запустит его снова в течение 5 минут, если он когда-либо остановится. Настраивали rex по старой задаче, которая запускала его при входе в окне? Сначала удалите её в PowerShell от имени администратора командой `Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex`, затем выполните блок выше.

`-Priority 4` запускает rex как обычную программу. Без него Windows даёт задаче низкий приоритет и первой забирает у неё память, и тогда Plex может зависать, хотя на ПК память ещё свободна. В задаче, созданной по старой версии этой страницы, этого параметра нет. Задайте его один раз в PowerShell от имени администратора. Вторая строка перезапускает rex:

```powershell
$t = Get-ScheduledTask rex; $t.Settings.Priority = 4; Set-ScheduledTask -InputObject $t
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

В PowerShell вместо `curl` на этой странице пишите `curl.exe`: встроенная в Windows PowerShell команда `curl` — это другая команда.
+++

**Что вы должны увидеть.** Среди первых строк:

```
INFO    seeded rex.db: an empty library named yourhost, machine=...
INFO    no source yet: a source registers itself once pointed at this server (PUT /rex/sources/{name}, docs/feed-api.md)
INFO    claim state: unclaimed
INFO    rex on http://192.168.1.20:32400  machine=...  items=0  parts=proxy
```

rex называет себя по имени машины; это имя увидят ваши приложения Plex. `no source yet` — это нормально: zurg ещё не настроен на rex. Оставьте лог открытым.

## Шаг 3. Добавьте в аккаунт Plex {#step-3-add-it-to-a-plex-account}

**Что это делает.** Регистрирует rex в аккаунте Plex, как если бы это был настоящий Plex Media Server, и делает его доступным для вашего собственного аккаунта.

**Почему это важно.** rex получает название, постер, описание и названия эпизодов для каждого тайтла из собственных метаданных Plex, и запрашивать их он может только после того, как появится в аккаунте. Тайтлы, которые zurg отправил до регистрации, получат названия сразу, как только она пройдёт. Кроме того, это включает работу Fix Match, убирает уведомление «unclaimed» и нужно, если вы хотите [использовать rex вне дома](#use-it-outside-your-home-optional).

**Для этого используйте новый аккаунт Plex, а не свой.** rex сделан не компанией Plex, и Plex может принять меры против аккаунта, который его регистрирует. Поэтому держите свой основной аккаунт, с историей просмотров, друзьями и любой подпиской Plex Pass, в стороне: создайте новый бесплатный аккаунт на [plex.tv](https://www.plex.tv) с адресом электронной почты, который вы нигде больше не используете, зарегистрируйте rex на нём и поделитесь rex со своим собственным аккаунтом. Тогда вы смотрите, войдя как самого себя, так же, как смотрели бы сервер друга. Пока этот шаг не выполнен, rex ничего не воспроизводит.

### Зарегистрируйте rex на новом аккаунте {#register-rex-on-the-fresh-account}

1. Войдите в [plex.tv](https://www.plex.tv) **под новым аккаунтом**, откройте [plex.tv/claim](https://www.plex.tv/claim) и скопируйте код. Он истекает примерно через пять минут.
2. На машине с rex (`curl.exe` в Windows):

   ```bash
   curl -X POST "http://192.168.1.20:32400/myplex/claim?token=claim-xxxxxxxxxxxx"
   curl -s http://192.168.1.20:32400/identity
   ```

**Что вы должны увидеть.** Вторая команда показывает `claimed="1"`, и файл `claim_state.json` есть в папке rex. Сделайте резервную копию этого файла: без него придётся привязываться заново с новым кодом. Пока он существует, rex не даёт привязать его ещё раз.

### Поделитесь им со своим аккаунтом {#share-it-with-your-own-account}

1. Всё ещё войдя в свежий аккаунт, откройте [app.plex.tv](https://app.plex.tv), затем **Settings** (значок гаечного ключа), **Manage Library Access** и **Grant Library Access**.
2. Введите имя пользователя или email своего собственного аккаунта, выберите сервер rex и обе библиотеки, **Movies** и **TV Shows**, и отправьте приглашение.
3. Выйдите, войдите как **сам себе** и примите приглашение. Оно придёт по email и в app.plex.tv.

![Manage Library Access в настройках app.plex.tv, с кнопкой Grant Library Access](../assets/rex/20-plex-manage-library-access.webp)

![Диалог Grant Library Access с отмеченными Movies и TV Shows сервера rex](../assets/rex/21-plex-grant-library-access.webp)

**Что должно быть видно.** Войдя под своим аккаунтом, приложения Plex покажут сервер rex рядом с твоими собственными серверами, с обеими библиотеками. Они будут пустыми до следующего шага. История просмотров на rex принадлежит тебе: она хранится отдельно от истории свежего аккаунта. Точно так же можно открыть доступ к серверу rex кому-то ещё из домашних.

## Шаг 4. Подключите zurg к rex {#step-4-connect-zurg-to-rex}

**Что это делает.** Сообщает zurg, где находится rex. zurg представляется rex, отправляет всю свою библиотеку, считывает видео- и аудиоданные каждого файла и тоже их отправляет, а потом каждое изменение по мере его появления.

**Зачем это нужно.** Это единственная связь между ними. У rex нет настройки для zurg: если `rex_url` отсутствует, rex остаётся пустым. `rex_url` всегда должен быть простым адресом rex `http://` в вашей сети, а не HTTPS-адресом из [Использование вне дома](#use-it-outside-your-home-optional): rex принимает данные от zurg только из ваших собственных сетей ([Закрытие порта](#keep-the-port-private)). Ваш ключ DMM позволяет zurg спрашивать у DMM, какой фильм или эпизод соответствует каждому файлу. Без него zurg определяет это по имени, и совпадений будет меньше.

zurg не запустится с одним и тем же ключом дважды, а панель zurg записывает `dmm_api_key` в конфиг, когда вы вводите там свой ключ. Если ключа DMM нет, не добавляйте `dmm_api_key`.

+++ Linux и macOS
Сначала проверьте, нет ли уже в конфиге zurg одной из этих строк:

```bash
grep -n '^rex_url:\|^dmm_api_key:' ~/zurg/config.yml
```

Если команда выводит строку, этот ключ уже задан. Измените его там командой `nano ~/zurg/config.yml` и не добавляйте в `printf` ниже.

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' >> ~/zurg/config.yml
cd ~/zurg && ./zurg service restart
```
+++ Windows
Откройте конфиг zurg командой `notepad $HOME\zurg\config.yml`. Если в нём уже есть строка `rex_url:` или `dmm_api_key:`, измените её. Остальные добавьте в конец:

```yaml
rex_url: http://192.168.1.20:32400
dmm_api_key: your_dmm_key
```

Сохраните файл и перезапустите zurg:

```powershell
cd $HOME\zurg; .\zurg.exe service restart
```
+++

**Что вы должны увидеть.** Когда zurg снова загрузит библиотеку, лог zurg (`~/zurg/logs/zurg.log`, в Windows `$HOME\zurg\logs\zurg.log`) напишет `DMM placed N releases` (без ключа DMM: `Placed N releases by their names (no DMM sponsor key)`), а лог rex выведет:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg upsert: 0 created, 0 updated, 200 held, 0 unchanged, 0 rejected
INFO    FEED identified "Sintel.mp4" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 2 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

rex читает каждый файл по адресу из строки `registered at`, поэтому zurg должен быть доступен по нему. rex записывает эту строку повторно, только когда адрес меняется.

`held` означает, что zurg ещё не считал данные этого файла. zurg начинает их считывать, как только его библиотека загрузилась, по одному релизу за раз, и эпизоды сезонного пака приходят вместе. С ключом DMM примерно до 20 релизов в минуту приходят из сохранённых данных DMM. Большая библиотека заполняется несколько часов. Каждый тайтл появляется в rex, как только его данные готовы. Всё, что вы добавите в аккаунт debrid-сервиса позже, появится само, когда zurg его считает.

**Если нет.**

- В логе rex ничего нет: zurg ещё загружает библиотеку, zurg устарел (обновите его, как в [шаге 1](#step-1-install-zurg)) или в `rex_url` опечатка. `grep 'rex feed' ~/zurg/logs/zurg.log | tail -n 5` показывает сторону zurg (в Windows `Select-String 'rex feed' $HOME\zurg\logs\zurg.log | Select-Object -Last 5`). Если нет строки `rex feed: pushing the library to ...`, zurg не прочитал `rex_url`. А `rex feed: snapshot failed, retrying in ...` означает, что по этому адресу он не может достучаться до rex.
- Тайтл остаётся `held`, а zurg пишет `Cannot probe file ...`: первое чтение от debrid-сервиса не удалось. zurg пробует снова сам. **Analyze & Tag Library** в разделе **Utilities** на панели zurg запускает повтор сразу.

  ![Карточка Library Management на странице Utilities в zurg, с кнопкой Analyze & Tag Library](../assets/rex/72-zurg-analyze-tag.webp)

- Тайтлы приходят, но строк `identified` нет: zurg не смог сопоставить их по имени. Если задан `dmm_api_key`, zurg пишет `DMM refused the API key for placement`, когда ключ не спонсорский. Тогда zurg сопоставляет по имени и пробует ключ снова через день или сразу при перезапуске.
- Тайтлы появляются, но ничего не воспроизводится: rex не может достучаться до zurg по адресу из `registered at`. Строка `upstream failed` в разделе [Когда что-то не так](#when-something-is-wrong) это проверяет.

Запускаете несколько zurg (по одному на каждый debrid-сервис)? Дайте каждому своё имя дополнительной строкой `rex_source: rd`, `rex_source: tb` и так далее. Они заполняют одни и те же библиотеки.

### Почему DMM размещает файлы {#why-dmm-places-the-files}

Имена файлов часто нумеруют серии не так, как их показывают списки эпизодов в приложениях Plex. DMM знает, где на самом деле находится каждый файл:

| Релиз | Как назван | Где он на самом деле |
|---|---|---|
| `[Erai-raws] Hibike Euphonium 3 - 01` | сезон 1, серия 1 | Sound! Euphonium сезон 3, серия 1 |
| `[HorribleSubs] One Piece - 486` | серия 486 | сезон 13, серия 486 |
| `Firefly.S01E02.The.Train.Job` (порядок DVD) | серия 2 | серия 1, "The Train Job" |

Файл, который zurg не может разместить, остаётся без совпадения. Это фильм, названный как его файл, или серия шоу с названием релиза, пронумерованная в порядке файлов. Если у тебя есть ключ DMM, zurg снова спросит DMM через день. Исправить вручную можно через **Fix Match** в приложении Plex, войдя в новый аккаунт, которому принадлежит rex (rex не даёт делать это аккаунтам, с которыми он расшарен). Название, которое ты исправил через Fix Match, сохраняется так, как ты его задал.

![Меню ⋯ фильма в приложении Plex с пунктом Fix Match](../assets/rex/30-plex-fix-match-menu.webp)

![Диалог Fix Match с результатом поиска для выбора](../assets/rex/31-plex-fix-match-results.webp)

Дашборд zurg показывает, что он сделал с каждым релизом. Открой релиз в **Torrent Manager** и посмотри раздел **Placement**. Кнопка **Place again** заново спрашивает DMM, а IMDb id, введённый в поле **External ID**, размещает релиз по этому id.

![Страница релиза в Torrent Manager zurg с полем External ID и разделом Placement](../assets/rex/70-zurg-placement-row.webp)

## Шаг 5. Посмотрите что-нибудь {#step-5-watch-something}

**Что делает.** Открывает rex в приложении Plex так же, как любой другой сервер Plex.

**Зачем это нужно.** Ради этого и настраивается вся схема. Здесь также проверяется последнее звено: rex читает файл из zurg во время просмотра.

Откройте приложение Plex (не браузер) на телефоне, телевизоре или компьютере **в той же домашней сети**. rex появится под именем машины, с разделами **Movies** и **TV Shows**. Выберите фильм и нажмите «Воспроизвести».

![Приложение Plex: в боковой панели библиотеки сервера rex, Movies и TV Shows, рядом сетка фильмов](../assets/rex/10-plex-server-libraries.webp)

Дома больше ничего не нужно: приложения Plex находят rex с помощью собственного локального обнаружения Plex и подключаются к нему по вашей сети. Для этого устройство должно быть в одной сети с rex (не в гостевой Wi-Fi и не в отдельной VLAN). Обнаружение работает по UDP-портам 32410 и 32414, поэтому брандмауэр на машине с rex должен их пропускать (в Windows это делают правила брандмауэра из шага 2). rex отвечает на обнаружение, если работает на порту 32400. Если вы перенесли rex на порт 32500, потому что Plex работает на той же машине, обнаружением занимается этот Plex, и приложения находят rex через аккаунт Plex, с которым он [разделён](#share-it-with-your-own-account). Дома работает и app.plex.tv в браузере, по HTTPS-адресу, который [rex-direct](#rex-direct) выдаёт rex после привязки (rex nightly 2026.11.02 или новее). При первом входе Chrome спросит, разрешать ли app.plex.tv доступ к устройствам в локальной сети: разрешите. Страница `http://192.168.1.20:32400/web` — это не Plex Web: у rex нет собственного веб-приложения, и эта страница лишь показывает, привязан ли rex и где смотреть.

**Что вы должны увидеть.** Постеры, названия и годы, как на любом сервере Plex, и фильм воспроизводится.

Могут встретиться две вещи:

- **«yourhost server is unclaimed and not secure».** Так приложения Plex говорят о любом сервере, не привязанном к аккаунту Plex, и rex ничего не воспроизводит, пока не будет привязан. Выполните [шаг 3](#step-3-add-it-to-a-plex-account). Не нажимайте **Claim it now**, будучи вошедшими под своим аккаунтом: тогда rex зарегистрируется на вашем собственном аккаунте.
- **«This server is not powerful enough to convert video».** Если не воспроизводится ни один тайтл ни на одном устройстве, посмотрите в журнале rex сразу после нажатия «Воспроизвести»: строки `upstream failed` или `502` означают, что rex не может достучаться до zurg, и FFmpeg это не исправит. Строка `upstream failed` из раздела [Если что-то не так](#when-something-is-wrong) подскажет, что делать. Если не воспроизводятся только некоторые файлы, часто только в браузере, устройство не может проиграть их как есть, чаще всего из-за звука AC3 или DTS. Приложения Plex на телевизорах и телефонах воспроизводят большинство файлов без изменений. Чтобы играло всё и везде, настройте [Конвертацию видео](#converting-video-optional).

Папки zurg, кроме `movies` и `shows`, например `anime`, ничего не требуют: каждый файл попадает в **Movies** или **TV Shows** в зависимости от того, что zurg сообщает о нём. Файл, в котором zurg не может распознать эпизод, ожидает в **Movies**.

Чтобы дать одной из этих папок собственные библиотеки, добавьте в `config.yml` zurg под ней `rex_movies` для папки с фильмами, `rex_shows` для папки с сериалами, и оба ключа только тогда, когда в ней есть и то, и другое, рядом с её фильтрами, затем перезапустите zurg, как в [шаге 4](#step-4-connect-zurg-to-rex). Каждый из них создаёт библиотеку, в том числе пустую: папка с фильмами и `rex_shows` даст пустую библиотеку сериалов. DMM размещает часть файлов папки как фильмы, часть как эпизоды, а тип, у которого нет собственного тайтла, попадает в **Movies** или **TV Shows**:

```yaml
directories:
  anime:
    rex_shows: Anime
    rex_movies: Anime Movies
  films:
    rex_movies: Films
```

Когда zurg загрузится, rex создаст **Anime**, **Anime Movies** и **Films** и перенесёт в них то, что уже показывалось из `anime`, как было: история просмотра, Fix Match и правки сохраняются. Открытый Plex Web сразу покажет их в **More** на боковой панели, где их можно закрепить. Разделите их со своим аккаунтом, как в [шаге 3](#share-it-with-your-own-account). Переименовывайте их в приложении Plex как угодно. Если удалить библиотеку, она останется удалённой, а её файлы вернутся в **Movies** или **TV Shows**, пока вы не добавите её снова через **Add Library**, где в списке папок видны папки zurg. Если позже убрать `rex_shows` или `rex_movies` из конфига zurg, библиотека, которую создал для них rex, сохранится, пустая или нет: удалите её в приложении Plex, войдя под новым аккаунтом. Если библиотека не появилась, причину покажут журнал zurg или журнал rex.

![Выбор папки в Add Library: список папок источника anime, kids и movies](../assets/rex/14-plex-add-library-folders.webp)

!!!warning Удаление в приложении Plex удаляет из вашего аккаунта debrid
Войдя под новым аккаунтом, **Delete** у фильма или эпизода удаляет и его файл в zurg, а zurg удаляет торрент из вашего аккаунта debrid, когда не остаётся ни одного его файла. Аккаунты, с которыми разделён rex, включая ваш, удалять не могут. Чтобы отключить удаление: в app.plex.tv, войдя под новым аккаунтом, откройте **Settings**, **Library** сервера rex, нажмите **Show Advanced**, снимите галочку **Allow media deletion** и сохраните. Тогда rex отказывает в любом удалении.
!!!

![Настройки Library сервера rex с открытым Show Advanced и обведённым Allow media deletion](../assets/rex/32-plex-allow-media-deletion.webp)

Тайтл, который уходит из вашего аккаунта debrid другим путём, удалён там или самим zurg, попадает в корзину библиотеки в rex, как было бы в Plex: он остаётся недоступным, вместе с историей просмотра, и возвращается как был, если zurg снова его получит. **Empty Trash** у библиотеки удаляет его окончательно, а **Empty trash automatically after every scan** (Settings, Library) делает это автоматически; по умолчанию эта опция выключена.

**Сделайте резервную копию** `rex.db` в папке rex (там ваша библиотека, история просмотра и вход в zurg, так что храните её в секрете), а также, когда они появятся, `claim_state.json` и `rex-direct.json` (привязка и ключ сертификата rex-direct):

+++ Linux и macOS
```bash
sudo apt install -y sqlite3    # once, on Linux; macOS has it
mkdir -p ~/rex-backup
sqlite3 ~/rex/rex.db ".backup $HOME/rex-backup/rex.db"
cp ~/rex/*.json ~/rex-backup/
```
+++ Windows
В Windows нет `sqlite3`, поэтому в PowerShell от имени администратора остановите rex на время, отключив его задачу, чтобы она не запустила rex снова во время копирования, и скопируйте `rex.db` вместе с двумя файлами рядом, имена которых начинаются так же:

```powershell
Disable-ScheduledTask rex | Out-Null; Stop-Process -Name rex; Start-Sleep 1
New-Item -ItemType Directory -Force $HOME\rex-backup | Out-Null
Copy-Item $HOME\rex\rex.db*, $HOME\rex\*.json $HOME\rex-backup
Enable-ScheduledTask rex | Out-Null; Start-ScheduledTask rex
```
+++

В Docker файлы лежат в `~/rex/config`, и читать их может только root. Делайте резервную копию изнутри контейнера командой `docker exec rex sqlite3 /config/rex.db ".backup /config/rex.db.bak"`, затем `mkdir -p ~/rex-backup && sudo cp ~/rex/config/rex.db.bak ~/rex/config/*.json ~/rex-backup/`.

[Восстановление из резервной копии](#restore-a-backup) возвращает их на место.

Готово. Разделы ниже необязательны.

## Использование вне дома (необязательно) {#use-it-outside-your-home-optional}

**Что это делает.** Даёт rex HTTPS-адрес, по которому приложения Plex вне дома могут до него достучаться, и сообщает об этом адресе plex.tv.

**Почему это важно.** Вне дома app.plex.tv подключается только к HTTPS-адресу, а остальные приложения Plex тоже предпочитают его. Настоящий сервер Plex может переключиться на ретрансляцию Plex, а rex так не умеет, поэтому способ доступа выбираете вы. Сначала rex нужно [привязать](#step-3-add-it-to-a-plex-account) к аккаунту, а прокси, смотрящий в интернет, должен блокировать `/rex/` ([Держите порт закрытым](#keep-the-port-private)).

**Plex Pass.** Plex Web воспроизводит вне дома без Plex Pass или Remote Watch Pass на любом из аккаунтов. Другие приложения Plex вне дома не проверялись.

В режиме прокси по умолчанию воспроизведение вне дома ограничивает **скорость отдачи** вашего домашнего соединения. Отдача 20 Мбит/с спокойно тянет один 1080p WEB-DL, но не remux.

### Какой вариант выбрать {#which-one-to-use}

| Ваша ситуация | Что использовать | Почему |
|---|---|---|
| У роутера есть публичный IP, и вы можете пробросить порт | **[rex-direct](#rex-direct)** (проще всего) | Включён по умолчанию: достаточно одного проброса порта. DMM даёт rex имя и сертификат и следит, чтобы имя указывало на ваш домашний IP |
| Вы можете установить Tailscale на устройства, с которых смотрите | **[Tailscale serve](#tailscale-serve)** (лучший вариант) | Ничего не нужно открывать на роутере, работает за любым интернет-подключением. Сертификат обновляется сам, а до rex не может добраться никто вне вашего tailnet |
| Устройства без Tailscale (телевизор у друга, гостиница), и у роутера есть публичный IP | **[Caddy](#caddy)** со своим доменом или с бесплатным именем `sslip.io` | Прямое соединение без посредников и бесплатный сертификат, который обновляется сам. Пробрасываете порт 443 |
| У вашего подключения нет публичного IPv4 (CGNAT или DS-Lite, часто встречается у кабельных, мобильных и некоторых оптоволоконных провайдеров), но есть IPv6 | **[rex-direct поверх IPv6](#rex-direct-over-ipv6)** | Проброс порта не нужен, и ничего арендовать не придётся: вы пропускаете порт 32400 по IPv6. Устройствам, с которых смотрите, тоже нужен IPv6, а он есть у большинства мобильных сетей |
| У вашего подключения вообще нет публичного IP, или вы смотрите в сетях без IPv6, и при этом устройства без Tailscale | **[Небольшой VPS](#a-small-vps)** | У rex нет ретранслятора и не будет. Арендованный VPS даёт публичный IP, а туннель передаёт весь трафик до rex на полной пропускной способности VPS |

Не рекомендуется:

- **Cloudflare Tunnel.** В тесте прокси туннель терял первый заголовок `Range`, и rex отдавал весь файл целиком. При [прямой загрузке](direct-download.md) плеер может перейти по ссылке провайдера и обойти туннель для видео. Конвертации и файлы, которые отдаются без перенаправления, по-прежнему проходят через rex и туннель. В режиме `redirect-only` такие воспроизведения в этом случае не работают. В любом режиме плеер получает от rex через туннель постеры и сведения о библиотеке.
- **Tailscale Funnel, ngrok и другие хостируемые туннели.** Они ограничивают пропускную способность или месячный объём данных, а фильм расходует его быстро. Tailscale Funnel также публикует весь rex, включая API, на который отправляет данные zurg: любой в интернете смог бы добавлять или удалять что-то в вашей библиотеке.
- **Проброс порта 32400 без rex-direct или собственного сертификата.** Приложения Plex получили бы обычный HTTP-адрес, который app.plex.tv не принимает.

### rex-direct

rex-direct — это ответ DMM на plex.direct, и по умолчанию он включён. На роутере перенаправьте порт 32400 (TCP) на машину с rex. Больше ничего делать не нужно, перезапускать ничего не придётся.

Перенаправляйте только этот порт. Всё остальное, что пропускает ваш роутер, в первую очередь Windows Remote Desktop (RDP, порт 3389), тоже будет открыто для всего интернета: подключайтесь к нему через Tailscale или другой VPN.

После привязки DMM выдаёт rex два имени: `<hash>.rex-direct.debridmediamanager.com`, указывающее на публичный IP вашего дома, и `lan.<hash>.rex-direct.debridmediamanager.com`, указывающее на LAN IP rex, а также сертификат для обоих. Первый сертификат выпускается несколько минут; в логе rex сказано, что он выпускается, а затем каждое имя показано в строке `rex-direct:`. Новый домашний IP и продление сертификатов подхватываются автоматически. На одном аккаунте Plex может быть до десяти имён rex-direct. Дома приложения Plex, включая app.plex.tv, могут использовать имя `lan.`, которое ведёт прямо к rex по вашей сети, поэтому перенаправление порта нужно только для доступа вне дома. В app.plex.tv, когда Chrome спросит, разрешите доступ к устройствам в локальной сети, иначе будет использовано публичное имя, для которого нужно перенаправление порта. [Что вы должны увидеть](#what-you-should-see) поможет проверить оба имени.

Если ваш роутер перенаправляет на rex другой внешний порт, добавьте ключ `REX_DIRECT_PORT=<that port>`, как показано в [шаге 2](#step-2-install-rex) для вашей системы, и перезапустите rex. Перенаправление порта не открывает API, на который отправляет данные zurg: см. [Держите порт закрытым](#keep-the-port-private).

### rex-direct через IPv6 {#rex-direct-over-ipv6}

Для подключения без публичного IPv4 (CGNAT или DS-Lite), но с IPv6. Когда DMM подключается к rex по его IPv6-адресу и находит там тот же сервер, он привязывает к этому адресу и имя rex-direct. Нужен rex nightly 2026.11.08 или новее, а в Docker нужен host networking.

Проброс портов для IPv6 не нужен, и маппинг портов тоже не нужен: rex должен использовать один и тот же порт снаружи и внутри, поэтому оставьте `REX_DIRECT_PORT` не заданным. В файрволе роутера разрешите входящие TCP-подключения на порт 32400 к машине с rex по IPv6. rex публикует свой IPv6 через минуту после запуска (или после привязки) и далее каждые 6 часов, поэтому добавьте правило до запуска rex или перезапустите rex после его добавления. Примерно через минуту в логе появятся оба адреса:

```
rex-direct: https://<hash>.rex-direct.debridmediamanager.com:32400 -> <IPv4> and <IPv6>
```

Если строка с `and <IPv6>` не появилась в течение нескольких минут, DMM не смог подключиться к rex по IPv6. Проверьте правило файрвола и то, что rex в Docker использует host networking. В Windows rex публикует временный IPv6-адрес Windows, который система меняет примерно раз в сутки. Чтобы отключить временные адреса, выполните `netsh interface ipv6 set privacy state=disabled` в PowerShell от имени администратора, а затем перезапустите rex, чтобы он опубликовал стабильный адрес. `<IPv4>` в этой строке — общий адрес вашего провайдера, по нему rex не достучаться, поэтому устройствам, с которых вы смотрите, тоже нужен IPv6. Большинство мобильных сетей поддерживают IPv6; гостиничная или офисная сеть только с IPv4 таким способом до rex не дотянется.

### Tailscale serve

Установите [Tailscale](https://tailscale.com/download) на машину с rex и на устройства, с которых будете смотреть, и войдите в один и тот же аккаунт. Затем на машине с rex:

```bash
sudo tailscale serve --bg 32400
```

В Windows запустите это в PowerShell от имени администратора, без `sudo`. На macOS используйте [командную строку](https://tailscale.com/kb/1080/cli) приложения Tailscale, тоже без `sudo`.

Команда выведет адрес, например `https://myhost.tailnet.ts.net`. Добавьте к нему `:443` и передайте rex: в конец команды запуска rex из [шага 2](#step-2-install-rex) допишите `--announce-url https://myhost.tailnet.ts.net:443` и перезапустите rex.

Tailscale соединяет ваши устройства напрямую, поэтому поток не проходит через серверы Tailscale, кроме случаев, когда сеть это блокирует.

### Caddy

Нужно, чтобы на роутере был проброшен порт 443 на машину с rex, и имя для домашнего IP-адреса:

- **Свой домен:** запись `A`, например `rex.example.com`, которая указывает на твой домашний IP.
- **Без домена:** используй `1-2-3-4.sslip.io` с цифрами твоего публичного IP (`curl -s ifconfig.me` его покажет). Оно всегда резолвится в этот IP. Если IP меняется, обнови имя.

Установи [Caddy](https://caddyserver.com/docs/install) и дай ему такой Caddyfile (`/etc/caddy/Caddyfile` для пакета Caddy на Linux; на macOS и Windows это файл с именем `Caddyfile` в отдельной папке, которую читает `caddy run`, запущенный в этой папке):

```
rex.example.com {
	respond /rex/* 403
	reverse_proxy 192.168.1.20:32400
}
```

`respond /rex/* 403` не даёт API, на который отправляет данные zurg, быть доступным из интернета. zurg всё равно достучится до него по `http://192.168.1.20:32400`. Затем перезагрузи Caddy (`sudo systemctl reload caddy` для пакета на Linux). На macOS и Windows вместо этого запусти `caddy run` в его папке и держи его запущенным так же, как [шаг 2](#step-2-install-rex) держит rex. На Windows ещё разреши TCP-порт 443 через брандмауэр, как в шаге 2 делается для 32400.

Caddy получает сертификат при загрузке файла и продлевает его сам. Добавь к команде запуска rex `--announce-url https://rex.example.com:443` и перезапусти rex.

### Небольшой VPS {#a-small-vps}

Для подключения без публичного IP вообще или когда вы смотрите в сетях без IPv6: тогда VPS проводит весь трафик, который идёт через rex, вместо [rex-direct через IPv6](#rex-direct-over-ipv6). У rex нет ретранслятора и не будет, поэтому арендованный сервер заменяет ваш роутер: у него есть публичный IP, а туннель от машины с rex доставляет всё до rex. Подойдёт любой VPS с публичным IPv4, за пару евро в месяц. **Выбирайте тариф, у которого месячного трафика хватает на то, что вы смотрите вне дома:** каждый байт проходит через него, и тариф с небольшим лимитом трафика быстро закончится.

Понадобятся IP VPS (`1.2.3.4` ниже), открытые порты 443, 80 и 7000 на нём и длинная случайная строка для туннеля (`openssl rand -hex 32`).

**На VPS** установите [frp](https://github.com/fatedier/frp/releases) (программа `frps`) и [Caddy](https://caddyserver.com/docs/install). Создайте `frps.toml`:

```toml
bindPort = 7000
auth.token = "your-long-random-string"
proxyBindAddr = "127.0.0.1"
```

`proxyBindAddr` оставляет конец туннеля на loopback VPS, поэтому интернет попадает к rex только через Caddy. Создайте `/etc/caddy/Caddyfile`, где в качестве имени используется IP VPS в виде `1-2-3-4.sslip.io` (бесплатное имя, которое всегда указывает на этот IP), или ваш собственный домен, направленный на него:

```
1-2-3-4.sslip.io {
	respond /rex/* 403
	reverse_proxy 127.0.0.1:32400
}
```

`respond /rex/* 403` закрывает API, на который отправляет данные zurg, от доступа из интернета. Запустите `frps -c frps.toml` как службу и выполните `sudo systemctl reload caddy`.

**На машине с rex** тоже установите frp (программа `frpc`) и создайте `frpc.toml`:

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

Запускайте как службу: в Linux, например, `~/.config/systemd/user/frpc.service` с `ExecStart=%h/frp/frpc -c %h/frp/frpc.toml` и `Restart=always`; в macOS и Windows запускайте `frpc -c frpc.toml` так же, как rex запускается в [шаге 2](#step-2-install-rex). Затем добавьте в конец команды запуска rex `--announce-url https://1-2-3-4.sslip.io:443`, добавьте ключ `REX_DIRECT_URL=off` (за CGNAT IPv4 имени rex-direct не достигает rex, поэтому plex.tv не должен его показывать) и перезапустите rex. Тогда app.plex.tv дома тоже пойдёт через VPS; остальные приложения Plex дома по-прежнему подключаются к rex напрямую.

### Что вы должны увидеть {#what-you-should-see}

```bash
curl -s https://lan.<hash>.rex-direct.debridmediamanager.com:32400/identity
```

показывает короткую XML-страницу с `machineIdentifier` rex на домашнем компьютере; `curl` ничего не показывает, если адрес или его сертификат неверны. Используйте свой адрес: rex записывает его при запуске в виде `rex-direct: https://lan.<hash>.rex-direct.debridmediamanager.com:32400 -> 192.168.1.20 (LAN)` (при `REX_DIRECT_URL=off` такой строки нет). Откройте свой внешний адрес с добавленным `/identity` в браузере телефона при выключенном Wi-Fi: при rex-direct это вторая строка `rex-direct:` из лога rex, а при Tailscale serve это `https://myhost.tailnet.ts.net`, который телефон открывает только при включённом Tailscale. Должна появиться короткая XML-страница без предупреждения о сертификате.

Если телефон не подключается, значит, порт не перенаправлен (или, [через IPv6](#rex-direct-over-ipv6), не пропускается), ваше соединение находится за CGNAT без IPv6, rex доступен только по IPv6, а в сети телефона IPv6 нет, или сертификат rex-direct ещё выпускается (пока это происходит, об этом пишет лог rex).

В логе rex перечислены адреса, которые он объявляет:

```
INFO    heartbeat every 600s for machine ... -> https://myhost.tailnet.ts.net:443,http://192.168.1.20:32400
```

rex выводит это при каждом запуске. Проблемы потом проявляются как `heartbeat failed` или `announced but NOT visible`. В остальном сервер передаёт эти адреса на plex.tv, и приложение Plex вне дома выбирает тот, до которого может достучаться. Если rex пишет `waiting for a claim`, сначала выполните [шаг 3](#step-3-add-it-to-a-plex-account).

## История просмотра с другого сервера Plex (необязательно) {#your-watch-history-from-another-plex-server-optional}

Уже смотрели что-нибудь на другом сервере Plex? Когда ваша библиотека будет в rex, [Перенесите историю просмотров](import-watched.md) скопирует оттуда, что вы смотрели, на каком месте остановились и ваши оценки по звёздочкам. Для каждого человека это делается отдельно.

## Sonarr, Radarr и Bazarr (необязательно) {#sonarr-radarr-and-bazarr-optional}

rex не требует монтирования, а вот Sonarr и Radarr требуют: они импортируют файлы в монтирование zurg, в папку `__magic__`. Настройте их вместе с zurg по инструкции [Sonarr и Radarr для торрентов](../zurg/guides/sonarr-radarr-torrents.md) или [для Usenet](../zurg/guides/sonarr-radarr.md). То, что они скачают, попадёт в rex через zurg, как и всё остальное. Субтитры, которые Bazarr сохраняет рядом с импортированными файлами, появляются в rex примерно через минуту: [Субтитры с Bazarr](../zurg/guides/subtitles.md). Один zurg может держать в одной библиотеке и ваш аккаунт debrid, и Usenet ([Usenet](../zurg/guides/usenet.md)). Две копии одного фильма в rex считаются одним тайтлом, и у каждой есть своя версия.

## Конвертация видео (необязательно) {#converting-video-optional}

**Что это делает.** Позволяет rex перекодировать то, что устройство не может воспроизвести, так же, как это делает Plex.

**Зачем это нужно.** Без этого, если устройство не может воспроизвести файл в исходном виде, появляется сообщение "This server is not powerful enough to convert video". Чаще всего с ним сталкиваются веб-браузеры, например при звуке AC3 или DTS. Если не играет вообще всё на всех устройствах, причина другая: см. [шаг 5](#step-5-watch-something).

Установите **jellyfin-ffmpeg** 8, а не `ffmpeg` из вашей системы: это сборка, с которой тестируется rex, и единственная, которая перекодирует все файлы Dolby Vision, тонмаппит HDR на видеочипе и рисует там субтитры. Другой FFmpeg перекодирует обычное видео, а лог rex покажет, чего ему не хватает (собственный FFmpeg Ubuntu 22.04 ещё и промахивается по перемотке на несколько секунд). rex находит его сам.

+++ Linux
Пакет ставится в `/usr/lib/jellyfin-ffmpeg` рядом с любым другим FFmpeg. Первая строка выбирает сборку под вашу систему: есть сборки для Ubuntu 22.04, 24.04 и 26.04 и Debian 12 и 13, для amd64 или arm64, а на любой другой системе `curl` остановится с ошибкой.

```bash
DEB=jellyfin-ffmpeg8_8.1.3-1-$(. /etc/os-release; echo "$VERSION_CODENAME")_$(dpkg --print-architecture).deb
curl -fLO "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/$DEB"
sudo apt install -y "./$DEB" && rm "$DEB"
systemctl --user restart rex
```

На другом Linux распакуйте портативную сборку jellyfin-ffmpeg в `~/rex/ffmpeg`, где rex её ищет, и перезапустите rex. Она использует драйвер видеокарты из вашей системы, поэтому на старой системе перекодирование идёт только на процессоре; где есть пакет, используйте его.

```bash
B=$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
```

Если у вас видеочип Intel или AMD, также выполните `sudo usermod -aG render "$USER"` и перезагрузитесь, чтобы служба получила эту группу; в LXC пробросьте GPU. Чип ускоряет перекодирование; без него rex использует процессор. Без чипа Intel или AMD rex также пробует энкодер видеокарты NVIDIA. На Intel команда `sudo apt install intel-opencl-icd` позволяет перекодировать HDR и Dolby Vision на чипе почти в реальном времени для 4K на маломощном Intel; без неё они перекодируются на процессоре, который маломощный Intel не может тянуть в реальном времени в 4K.
+++ macOS
Портативная сборка кладётся в `~/rex/ffmpeg`, где rex её ищет:

```bash
B=$( [ "$(uname -m)" = arm64 ] && echo macarm64 || echo mac64 )
mkdir -p ~/rex/ffmpeg && curl -fL "https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_${B}-gpl.tar.xz" | tar xJ -C ~/rex/ffmpeg
launchctl kickstart -k gui/$(id -u)/com.rex
```

На Mac rex всегда перекодирует на процессоре: у него нет способа использовать видеочип Mac.
+++ Windows
Портативная сборка кладётся в папку `ffmpeg` внутри папки rex, где rex её ищет:

```powershell
cd $HOME\rex
curl.exe -fLO https://github.com/jellyfin/jellyfin-ffmpeg/releases/download/v8.1.3-1/jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Expand-Archive jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip ffmpeg
Remove-Item jellyfin-ffmpeg_8.1.3-1_portable_win64-clang-gpl.zip
Stop-Process -Name rex; Start-Sleep 1; Start-ScheduledTask rex
```

В Windows rex перекодирует на энкодере видеокарты NVIDIA, если она есть, а иначе на процессоре.
+++

**Что должно появиться.** В логе rex есть строка `transcoder:` с названием FFmpeg и найденным железом (`hardware none` означает процессор); `transcoder off` при старте означает, что ничего не найдено. Файл, который раньше не играл, теперь воспроизводится; в логе видно, что было перекодировано, например `video=copy h264 audio=ac3->aac 6ch`.

Субтитры в перекодированном файле: графические субтитры вшиваются в картинку, а загруженные вами субтитры передаются вместе с файлом. Plex для Android и iOS также сохраняет текстовые субтитры как отдельную дорожку; в других приложениях они вшиваются в картинку. Перекодированные офлайн-загрузки по-прежнему не содержат текстовых субтитров.

## Субтитры {#subtitles}

**Что это делает.** Поиск субтитров в приложении Plex находит субтитры у провайдера самого Plex, как только rex подключён. rex проверяет выбранные вами субтитры по файлу и исправляет их тайминг, если они идут с опозданием или были сделаны под другую частоту кадров. Если в вашем аккаунте Plex включён показ субтитров и у фильма нет субтитров на вашем языке, rex ищет их до 3 секунд перед началом воспроизведения.

**Зачем это нужно.** Первый результат Plex часто не совпадает с файлом по синхронизации.

![Диалог поиска субтитров Subtitles в приложении Plex, со списком английских результатов для Sintel](../assets/rex/51-plex-search-subtitles.webp)

Ничего настраивать не нужно. rex сверяет субтитр с текстовыми субтитрами самого файла, если они там есть. Файл без них сверяется со звуком в момент нажатия «Play». Для этого нужно настроить [Converting video](#converting-video-optional), и rex читает шесть кусков файла по 90 секунд.

**Что вы должны увидеть.** В логе rex есть строка `SUBTITLE measured` для каждого проверенного субтитра, а когда он его исправил, появляется строка `SUBTITLE applied ... corrected by`.

## Возможности для фильмов и сериалов {#movie-and-tv-capabilities}

Загрузки, пропуск интро и титров, превью при перемотке и другие серверные настройки описаны в [руководстве по настройке rex](https://github.com/debridmediamanager/rex/blob/main/docs/setup.md#movie-and-tv-capabilities). Музыка и Live TV приходят из источников, которые их отдают ([ограничения rex](https://github.com/debridmediamanager/rex#limits)), например из [rex-live-sports](https://github.com/debridmediamanager/rex-live-sports) для прямых эфиров каналов. DVR нет, поэтому ничего не записывается. Фото появляются только из источника, который отдаёт картинки: zurg отдаёт комиксы из папки с [`rex_photos`](../zurg/reference/config.md#directory-options). Plex Web их показывает, а Plex для Android медиатеку с фото не показывает.

Для совместного воспроизведения с debrid оставь режим прокси по умолчанию. Real-Debrid отслеживает публичный IP каждого, кто качает; если с одного аккаунта идёт загрузка с нескольких IP, он выдаст предупреждение о шаринге, даже когда загрузки проходят успешно. Ссылки на загрузку TorBox содержат полный API-ключ, поэтому при редиректе каждый клиент и каждый общий пользовательский аккаунт получит доступ, включая удаление. Прочитай [риски и настройку редиректа](direct-download.md#before-you-start), прежде чем разрешать приложениям загружать с провайдера.

## Запуск rex в Docker {#run-rex-in-docker}

Та же настройка, где zurg и rex запущены в контейнерах на одной машине с Linux. Шаги совпадают с описанными выше, отличается только способ запуска каждой части. На macOS и Windows Docker Desktop запускает контейнеры внутри виртуальной машины, поэтому host networking, обнаружение в локальной сети и графический процессор там работают не так, как в Linux, и rex не может подключиться к zurg: ([шаг 1](#step-1-install-zurg)): вместо этого используйте шаги выше.

### D1. Установите zurg в Docker {#d1-install-zurg-in-docker}

**Что делает.** Запускает zurg в контейнере, точка монтирования которого появляется на машине в `/zurg_mnt/zurg`.

**Зачем это нужно.** Как и на шаге 1, всё, что показывает rex, берётся из zurg.

Следуй [инструкции по Docker для zurg](../zurg/setup/docker.md). Установщик в одну строку, который там есть, делает всё сам. Он может сначала попросить подтвердить доступы `read:packages` и `repo` для твоего входа в GitHub: с помощью одноразового кода в браузере. Ручные шаги на той же странице делают то же самое вручную.

**Что ты должен увидеть.** `docker compose exec zurg /app/zurg doctor --working-dir /config` заканчивается строками `PASS` (`WARN service zurg is not installed` ожидаемо: Docker перезапускает zurg, а не systemd), и

```bash
ls /zurg_mnt/zurg/movies /zurg_mnt/zurg/shows
```

показывает твою библиотеку.

Уже запускал zurg в Docker? Обнови его: `cd ~/zurg && docker compose pull zurg && docker compose up -d zurg`. Если `ZURG_TAG` в `~/zurg/.env` указывает на сборку с датой, сначала поставь `latest`.

### D2. Запустите rex в Docker {#d2-start-rex-in-docker}

**Что он делает.** Запускает rex из его образа и хранит все, что тот сохраняет, в папке рядом с compose-файлом.

**Зачем это нужно.** Это [шаг 2](#step-2-install-rex) в одном файле: образ — это сама программа, а Docker следит за тем, чтобы она работала.

Если `docker ps` выдаёт permission denied, ставьте `sudo` перед каждой командой `docker` на этой странице.

Создайте папку, например `~/rex`, с таким `compose.yml`:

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

- `network_mode: host` позволяет приложениям Plex в вашей сети находить rex самостоятельно, а также даёт rex доступ к контейнеру zurg.
- Графика Intel или AMD? Добавьте `devices: ["/dev/dri:/dev/dri"]`, чтобы rex конвертировал видео на ней.
- В `./config` попадают `rex.db` и позже `claim_state.json`. Читать их может только root, потому что `rex.db` хранит логин zurg.
- Plex Media Server на той же машине? Добавьте `command: --port 32500` и используйте `32500` везде, где команда или настройка указывает `32400`.

```bash
docker compose up -d
docker compose logs -f rex
```

**Что вы должны увидеть.** Те же строки, что и в [шаге 2](#step-2-install-rex), с `seeded /config/rex.db` и `no source yet`. Оставьте лог открытым.

### D3. Добавьте в аккаунт Plex {#d3-add-it-to-a-plex-account}

**Что это делает.** [Шаг 3](#step-3-add-it-to-a-plex-account) для контейнера, выполняется до того, как zurg начнёт что-либо отправлять, чтобы названия приходили вместе с постерами.

Следуйте шагу 3: его команды `curl` работают как есть на этой машине. `claim_state.json` появляется в `~/rex/config`.

### D4. Подключите zurg к rex {#d4-connect-zurg-to-rex}

**Что это делает.** То же, что и [шаг 4](#step-4-connect-zurg-to-rex). Конфиг zurg лежит в папке compose у zurg и принадлежит root. Сначала проверь его, как в шаге 4:

```bash
cd ~/zurg
sudo grep -n '^rex_url:\|^dmm_api_key:' config.yml
```

Если он что-то выводит, поменяй нужный ключ там с помощью `sudo nano config.yml` и не добавляй его в `printf`. Потом:

```bash
printf '\nrex_url: http://192.168.1.20:32400\ndmm_api_key: your_dmm_key\n' | sudo tee -a config.yml >/dev/null
docker compose restart zurg
```

**Что ты должен увидеть.** В логе rex будет `SOURCES PUT /rex/sources/zurg -> 200`, а `curl -s http://192.168.1.20:32400/rex/sources` покажет zurg с его **адресом в контейнере**, например `http://172.18.0.2:9999/dav`. На Linux это нормально: rex работает на той же машине и достучится до контейнера напрямую.

**zurg и rex на разных машинах?** rex не сможет достучаться до адреса контейнера. Добавь контейнеру zurg `network_mode: host` (и удали его строки `ports:`), чтобы он регистрировался с LAN-IP машины.

### D5. Смотрите {#d5-watch}

rex в логе называет каждый тайтл по мере того, как его читает zurg, как в [шаге 4](#step-4-connect-zurg-to-rex). Откройте приложение Plex в вашей сети, как в [шаге 5](#step-5-watch-something).

**Что вы должны увидеть.** Тайтлы появляются в **Movies** и **TV Shows**, а `docker compose restart rex` возвращает их обратно с `state file /config/rex.db: restored` и `source zurg: registered`.

### D6. Обновление {#d6-update}

```bash
cd ~/rex && docker compose pull && docker compose up -d
```

rex возвращается с той же библиотекой. Про zurg см. [Управление zurg и его обновление](../zurg/setup/docker.md#managing-and-updating-zurg).

В образе есть jellyfin-ffmpeg, поэтому для [конвертации видео](#converting-video-optional) нужно только передать графический чип. HTTPS работает так же, как описано выше: Tailscale, Caddy и frp запускаются на самой машине, а `--announce-url ...` идёт в `command:` compose-файла.

## Держите порт закрытым {#keep-the-port-private}

API фида rex, на который zurg отправляет данные, не требует пароля. Он отвечает только с этой машины, из вашей домашней сети и из Tailscale. Поэтому проброс порта rex для [rex-direct](#rex-direct) или доступ по IPv6 его не открывают. Если роутер даёт внешним посетителям свой собственный адрес, они начинают выглядеть как локальные, и тогда фид становится доступен из интернета. Прокси на машине rex выглядит как локальный для самого rex, поэтому `/rex/*` нужно блокировать в любом прокси, который смотрит в интернет, как это сделано в примере с [Caddy](#caddy).

## Обновление {#updating}

- **zurg:** как в [шаге 1](#step-1-install-zurg).
- **rex:** rex никогда не обновляется сам. Запустите блок загрузки из [шага 2](#step-2-install-rex) ещё раз (он заменяет программу и `data/` и не трогает `rex.db`, ваши ключи, `claim_state.json` и `rex-direct.json`), затем перезапустите rex, как показано в шаге 2. В Windows откройте PowerShell от имени администратора и выполните `Disable-ScheduledTask rex; Stop-Process -Name rex` перед блоком загрузки, потому что Windows не даёт заменить запущенный `rex.exe`, а задача снова запустила бы rex. После блока выполните `Enable-ScheduledTask rex; Start-ScheduledTask rex`. Если rex после этого завершится с ошибкой `unrecognized arguments`, удалите из команды запуска rex флаги, которые она назовёт: в rex их больше нет.

## Позже: восстановление, перенос, удаление {#later-restore-move-remove}

### Восстановление из резервной копии {#restore-a-backup}

Остановите rex, удалите `rex.db` и лежащие рядом с ним `rex.db-wal` и `rex.db-shm`, положите в папку rex файлы из вашей резервной копии и запустите rex. Если оставить старый `rex.db-wal` на месте, восстановление отменяется.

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

### Перенос rex на другую машину {#move-rex-to-another-machine}

Сделайте бэкап, как описано в [шаге 5](#step-5-watch-something), затем окончательно остановите rex на старой машине, как в первом блоке [Удаление rex](#remove-rex). На новой выполните [шаг 2](#step-2-install-rex), но скопируйте файлы бэкапа в папку rex до того, как сделаете его службой. Для ваших приложений Plex это тот же сервер: он по-прежнему привязан к аккаунту и расшарен. Затем:

- Укажите новый LAN IP в `rex_url` у zurg и перезапустите zurg ([шаг 4](#step-4-connect-zurg-to-rex)).
- Перенесите проброс портов на роутере на новую машину или правило IPv6-файрвола до того, как rex запустится там. Имя rex-direct остаётся прежним и само следует за новым публичным IP. Tailscale serve и Caddy настраиваются заново на новой машине.

### Перенос rex на другой аккаунт Plex {#move-rex-to-another-plex-account}

Если аккаунт, к которому привязан rex, потерян или заблокирован, или вы хотите перенести rex на другой аккаунт, создайте новый аккаунт, остановите rex, удалите `claim_state.json` в папке rex, запустите rex и заново выполните [шаг 3](#step-3-add-it-to-a-plex-account): привяжите сервер, а затем снова откройте к нему доступ всем. Если вы ещё можете войти в старый аккаунт, удалите rex и там: в app.plex.tv откройте **Settings**, **Authorized Devices**, выберите фильтр **Servers** и удалите его. Этих двух шагов достаточно, чтобы полностью отвязать rex. У rex нет выхода из аккаунта: запрос Plex на выход (`DELETE /myplex/account`) возвращает 200, но rex остаётся привязанным. Библиотека, Fix Match, правки и имя rex-direct сохраняются, а история просмотров каждого человека вернётся, как только rex снова будет открыт для его аккаунта.

### Какой rex запускать? {#which-rex-do-i-run}

rex не имеет команды version. Дата nightly-сборки указана в названии загрузки (`2026.10.30.0040-nightly`), а у файла программы та же дата: `ls -l ~/rex/rex` (в Windows `(Get-Item $HOME\rex\rex.exe).LastWriteTime`). Версия Plex, которую показывают твои приложения, не относится к rex: rex намеренно сообщает текущую версию Plex Media Server, поэтому приложения считают её актуальной, а **Check for Updates** всегда говорит, что обновление не нужно.

### Начать сначала {#start-over}

Чтобы снова наполнить библиотеку из zurg, сохранив привязку (claim) и общие доступы (shares): удали zurg как источник (`curl -s -X DELETE http://192.168.1.20:32400/rex/sources/zurg`, затем отправь `DELETE` по пути `confirm` из ответа, в течение пяти минут) и перезапусти zurg. Это сбросит историю просмотров того, что zurg отправил. Чтобы начать с нуля, останови rex, удали `rex.db`, `rex.db-wal`, `rex.db-shm`, `claim_state.json` и `rex-direct.json`, запусти rex, убери старый сервер из нового аккаунта, как описано ниже, выполни [шаг 3](#step-3-add-it-to-a-plex-account) и перезапусти zurg.

### Удаление rex {#remove-rex}

Полностью остановите rex:

+++ Linux
```bash
systemctl --user disable --now rex && rm ~/.config/systemd/user/rex.service
```
+++ macOS
```bash
launchctl unload ~/Library/LaunchAgents/com.rex.plist && rm ~/Library/LaunchAgents/com.rex.plist
```
+++ Windows
В PowerShell от имени администратора:

```powershell
Unregister-ScheduledTask rex -Confirm:$false; Stop-Process -Name rex
Remove-NetFirewallRule -DisplayName rex, "rex discovery"
```
+++ Docker
```bash
cd ~/rex && docker compose down
```
+++

Затем удалите строку `rex_url` из `config.yml` у zurg и перезапустите zurg. Зайдите на app.plex.tv под новым аккаунтом, откройте **Settings**, **Authorized Devices**, включите фильтр по **Servers** и удалите rex. Уберите проброс порта на роутере (или правило IPv6 в файрволе) и удалите папку rex.

### Где получить помощь {#getting-help}

Спрашивайте на форуме **rex-support** в [Discord](https://discord.com/invite/7u4YjMThXP) у DMM: в [Как получить помощь](../guides/remote-help.md) написано, что нужно прикладывать, и как спонсоры получают удалённую помощь.

## Если что-то не работает {#when-something-is-wrong}

**Просьба о помощи в Discord.** Публикуйте там код поддержки, а не лог rex: темы поддержки открыты для всех, а в логе могут быть токены. `rex support` отправляет лог rex и то, как zurg виден с машины rex, на сервер поддержки DMM, скрыв токены и пароли, и выводит код. Открыть его могут только сотрудники поддержки DMM, а через 7 дней он удаляется. Команда есть в ночных сборках rex начиная с 2026-12-06 и в первом релизе после 0.6.0. Старый rex ответит, что не знает такой команды: сначала обновите rex.

```bash
cd ~/rex && ./rex support                                          # macOS
journalctl --user -u rex -n 20000 | ~/rex/rex support --log -      # Linux
docker logs rex 2>&1 | docker exec -i rex /rex/rex support --log - # Docker
```

```powershell
cd $HOME\rex; .\rex.exe support
```

| Что видно | Что делать |
|---|---|
| `/rex/sources` остаётся `{"size":0}` | zurg устарел, `rex_url` указан неверно или библиотека zurg ещё загружается. Обновите zurg, как в [шаге 1](#step-1-install-zurg), и посмотрите конец лога zurg ([шаг 4](#step-4-connect-zurg-to-rex)) |
| В логе rex написано `held ... no media_info yet`, и библиотека пустая | zurg ещё не прочитал файлы. Подождите, пока загрузится его библиотека; если zurg пишет `segmentation fault`, обновите его и перезапустите, как в [шаге 1](#step-1-install-zurg) |
| Названия показывают имена файлов, а постеров нет | rex не привязан к аккаунту Plex: сделайте [шаг 3](#step-3-add-it-to-a-plex-account). Если вы привязали его после того, как zurg отправил названия, они подтянутся сами, как только привязка пройдёт |
| Фильм назван как его файл, или эпизод лежит в сериале, названном по релизу | zurg не смог его определить. Без `dmm_api_key` это значит, что поиск по названию ничего не нашёл; с ключом DMM ещё не определил его, и zurg спросит снова через день. Панель zurg покажет, что именно: на странице релиза в **Torrent Manager** есть строка **Placement** (**Unplaced**, **Not asked yet**) и кнопка **Place again**, а нераспознанному релизу там можно указать IMDb id. **Fix Match** исправляет вручную |
| Название лежит в не том сериале или сопоставлено не с тем фильмом | DMM определил неверно. Если задан `dmm_api_key`, zurg спрашивает DMM снова раз в неделю, что поможет, когда DMM научится лучше. До тех пор, а без ключа всегда, используйте **Fix Match** в приложении Plex, войдя в новый аккаунт, которому принадлежит rex; rex отказывает в этом аккаунтам, с которыми он расшарен (403) |
| Каждое название не работает на каждом устройстве, часто с сообщением "This server is not powerful enough to convert video", а в логе rex после нажатия Play появляется `upstream failed` или `502` (если настроен FFmpeg, `TRANSCODE ... exited` с отказом в соединении или по таймауту) | rex не может достучаться до zurg по адресу, который zurg ему передал, и FFmpeg это не исправит. `curl -s http://192.168.1.20:32400/rex/sources` покажет этот адрес как `url` zurg. На машине rex выполните `curl -I` по нему: любой HTTP-ответ, включая `401`, означает, что всё в порядке; `Failed to connect` значит, что rex не может достучаться до zurg. Адрес `172.` принадлежит контейнеру. zurg в Docker Desktop на Windows или macOS: удалите его и установите zurg, как в [шаге 1](#step-1-install-zurg). zurg в Docker на Linux, когда rex на другой машине: дайте его контейнеру `network_mode: host`, как в [D4](#d4-connect-zurg-to-rex). Новые сборки говорят об этом прямо: rex пишет `SOURCES zurg: cannot reach ... from this machine`, а zurg пишет `rex feed: rex cannot reach zurg at ...` |
| В логе rex написано `upstream failed: no source ... configured` | rex не получил регистрацию от zurg. Перезапустите zurg ([шаг 4](#step-4-connect-zurg-to-rex)), чтобы он зарегистрировался снова |
| В логе rex написано `part ... is unavailable upstream` | У zurg сейчас нет такого файла: он ещё загружает библиотеку или релиз покинул ваш аккаунт debrid |
| Ничего не играет, а в логе rex написано `PART ... upstream 401` или `403` | zurg отклонил собственный вход. Перезапустите zurg ([шаг 4](#step-4-connect-zurg-to-rex)), чтобы он передал rex актуальный |
| Некоторые файлы не играют с сообщением "This server is not powerful enough to convert video", часто только в веб-браузере | Устройство не может воспроизвести файл в исходном виде. Попробуйте приложение Plex на телевизоре или телефоне либо настройте [конвертацию видео](#converting-video-optional) |
| Файл Dolby Vision не играет, а в логе rex написано `DoVi (Profile 5) color space is not supported` | У rex нет FFmpeg или установлен не jellyfin-ffmpeg. Установите jellyfin-ffmpeg, как показано в [конвертации видео](#converting-video-optional), и оставьте включённой **Enable HDR tone mapping** (Settings, Transcoder) |
| rex завершается с `cannot bind ...:32400 (another rex or Plex on this port? ...)` | Порт занят другой программой. Plex Media Server на этой машине: используйте `--port 32500`, как сказано в [шаге 2](#step-2-install-rex). Другой rex, например запущенный вручную: остановите его |
| Устройство дома не может подключиться, а строка `heartbeat ... ->` в логе rex не содержит `http://192.168.1.20:32400` | rex объявляет приватный адрес сети, через которую он выходит в интернет; за VPN или exit-узлом Tailscale это не ваша домашняя сеть. Допишите в команду запуска rex ([шаг 2](#step-2-install-rex)) `--announce-url http://192.168.1.20:32400` и перезапустите rex |
| Дома app.plex.tv не достигает rex, и адрес `lan.` из раздела [Что вы должны увидеть](#what-you-should-see) не отвечает | Некоторые роутеры и DNS-фильтры блокируют публичное имя, которое указывает на домашний адрес (защита от DNS rebinding). Разрешите там `rex-direct.debridmediamanager.com`, как пользователи Plex разрешают `plex.direct` |
| На Windows другая машина не может достучаться до rex, хотя правила брандмауэра из шага 2 есть | Если вы когда-либо нажали **Cancel**, когда Windows спросила, разрешить ли rex, Windows сохранила правило, которое блокирует его, и оно важнее правил для портов. Удалите его в PowerShell от имени администратора: <code>Get-NetFirewallApplicationFilter -Program "$HOME\rex\rex.exe" &#124; Get-NetFirewallRule &#124; Where-Object Action -eq Block &#124; Remove-NetFirewallRule</code> (если rex лежит в другом месте, укажите его путь) |
| rex нет в приложениях Plex вне дома | Не привязан, или устройство не может достучаться до HTTPS-адреса (адресу только в tailnet нужен Tailscale на этом устройстве; [rex-direct через IPv6](#rex-direct-over-ipv6) требует IPv6 в сети устройства) |
| В логе написано `waiting for a claim` | Сделайте [шаг 3](#step-3-add-it-to-a-plex-account) |
| rex завершается с `argument --announce-url: '...' is not an http:// or https:// address` | Передайте `--announce-url` только адрес, например `https://myhost.tailnet.ts.net:443`: без квадратных скобок, кавычек или ссылки вокруг |
| zurg останавливается при выходе из системы | В Linux выполните `sudo loginctl enable-linger "$USER"` (шаг 1) |
| zurg не запускается после правки `config.yml` | Ключ уже был в файле, и zurg пишет `mapping key "..." already defined`: удалите один из двух |
