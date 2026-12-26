# Windows, бинарник, с нуля {#windows-the-binary-from-scratch}

## Вариант в одну строку {#one-line-option}

Запусти необязательный спонсорский bootstrap из PowerShell. Он ставит WinFsp через UAC, скачивает zurg и запускает
выбор провайдера и диагностику:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

Он использует вход через GitHub в браузере и ставит всё в `$HOME\zurg`. Существующие бинарники и конфиги остаются на месте. Дальше — ручной вариант.

Без Docker и без WSL: `.exe` zurg в папке, `config.yml`, который ты пишешь один раз, и диск `Z:` в Проводнике.
На этой странице весь процесс разобран в два прохода: сначала **RealDebrid с endpoint qBittorrent**, потом полный сброс и **Usenet с endpoint SABnzbd**. Именно эти две установки люди делают чаще всего, и они задействуют разные половины zurg.

Всё ниже снято на живой установке: Windows 11 Pro 23H2 (сборка 22631), PowerShell 5.1, WinFsp 2.0.23075, zurg `2026.08.30.0459-nightly-73-g5b4c9790`, а также аккаунт Real-Debrid и учётка новостного сервера Usenet. Имена пользователей изменены. API-ключи и количество файлов в библиотеке условные. Учётные данные тоже условные.

## Что понадобится {#what-you-need}

- **zurg.exe** — из [релизов для спонсоров](https://github.com/debridmediamanager/zurg/releases). Станьте спонсором на [gatekeeper](https://gatekeeper.debridmediamanager.com/), чтобы получить доступ к своему аккаунту GitHub. Эта страница предполагает, что вы уже скачали файл.
- **WinFsp** — zurg монтирует библиотеку через rclone, а rclone на Windows для буквы диска нужен WinFsp. Установите его тихо или возьмите [установщик](https://github.com/winfsp/winfsp/releases):

  ```powershell
  $url = "https://github.com/winfsp/winfsp/releases/download/v2.1/winfsp-2.1.25156.msi"
  Invoke-WebRequest -Uri $url -OutFile "$env:TEMP\winfsp.msi" -UseBasicParsing
  Start-Process msiexec.exe -ArgumentList "/i", "$env:TEMP\winfsp.msi", "/qn", "/norestart" -Wait
  ```

- **Аккаунт** — токен API Real-Debrid для первого этапа и новостной сервер для второго.

Больше ничего не нужно. Встроенный установщик скачает rclone, а также ffprobe, если его нет в вашем PATH.

## Рекомендуется: пусть zurg сам завершит настройку {#recommended-let-zurg-finish-the-setup}

Создайте папку, поместите в неё `zurg.exe` и запустите установщик из PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\zurg" | Out-Null
Set-Location "$HOME\zurg"
# Copy the downloaded zurg.exe here, then:
.\zurg.exe setup
.\zurg.exe doctor
```

`setup` спрашивает, какие провайдеры настроить. Выберите один или несколько из Real-Debrid, TorBox, AllDebrid, Usenet, Premiumize, Debrid-Link и Offcloud, в порядке приоритета. Он запрашивает только учётные данные для выбранных провайдеров. Затем он:

1. Создаёт и проверяет `config.yml`.
2. Ограничивает ACL до вашего пользователя, SYSTEM и группы Administrators.
3. Скачивает `bin\rclone.exe`, а `bin\ffprobe.exe` — только если ffprobe ещё не найден в вашем PATH (тогда в `config.yml` будет указано `ffprobe_binary: ffprobe`).
4. Включает монтирование rclone на диск `Z:`.
5. Регистрирует `\Zurg\zurg` как интерактивную задачу входа в систему и запускает её, когда пользователь вошёл в рабочий стол.

Если нужно, выберите другой свободный диск:

```powershell
.\zurg.exe setup --mount-path "Y:"
```

Установщик можно запускать повторно. Он обновит созданную задачу, но не заменит существующий `config.yml`.

Интерактивная задача — это намеренное решение. Монтирования дисков WinFsp принадлежат сеансу входа в Windows, который их создаёт. Обычная служба Windows работает в сеансе 0, и её диск не виден ни Plex, ни Проводнику на рабочем столе. Это поведение установщика проверено в Windows 11 4 сентября 2026 года.

Начиная с ночной сборки 2026.12.10, задача также перезапускает zurg в течение 5 минут после его остановки, например при закрытии его окна. `.\zurg.exe service stop` отключает это до тех пор, пока вы не выполните `.\zurg.exe service start`. Чтобы добавить этот перезапуск в задачу, созданную старой сборкой, снова выполните `.\zurg.exe setup`.

В руководстве ниже показаны файлы и конфигурация, стоящие за установщиком, а затем описаны настройки клиента загрузки для Real-Debrid и Usenet. Ручной первый запуск и рецепт запланированной задачи полезны, если вы хотите собрать эти части самостоятельно.

## 1. Первый ручной запуск: zurg создаёт свой дом {#1-manual-first-run-zurg-builds-its-own-home}

Создайте папку, положите туда бинарный файл и запустите его один раз без файла конфигурации:

```powershell
PS C:\Users\you> mkdir C:\Users\you\zurg
PS C:\Users\you\zurg> .\zurg.exe
```

zurg создаст нейтральный к провайдеру конфиг по умолчанию, подскажет, что делать дальше, и завершит работу:

```
INFO  setup  Config file not found, creating default from config.simple.yml
INFO  zurg   Default config created at config.yml
INFO  zurg   Run zurg setup to choose provider(s), or add a providers block to config.yml, then rerun zurg.
```

Запустите `.\zurg.exe setup`, чтобы выбрать провайдеров и скачать вспомогательные программы. После setup папка будет выглядеть так:

```
C:\Users\you\zurg\
├── bin\                rclone.exe, and ffprobe.exe unless ffprobe was on your PATH
├── data\               library cache, keys, the __magic__ table
├── dump\
├── logs\               zurg.log, rclone.log
├── nzbs\               the Usenet watch directory (second pass)
├── strm\
├── config.yml
└── zurg.exe
```

Сгенерированный `config.yml` начинается с пустого списка провайдеров и двух фильтров директорий. Setup заполнит список на основе ваших выборов. Примеры ручной настройки ниже заменяют его конфигом для каждого руководства.

## 2. Проход с RealDebrid {#2-the-realdebrid-pass}

### Конфиг {#the-config}

Перезапишите `config.yml` этим содержимым: токен Real-Debrid, включённая точка доступа qBittorrent и монтирование как `Z:`:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

qbittorrent:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv-sonarr, radarr]
```

Три особенности Windows:

- **`--links` необязателен, но всё равно лучше оставить.** zurg отдаёт библиотеку как rclone union, состоящий из локальной и удалённой половин, и WinFsp в момент появления диска спрашивает у корня монтирования, является ли он символической ссылкой. Без флага rclone на этот запрос отвечает `ERROR : symlinks not supported without the --links flag: /` и всё равно монтирует диск. Замерено 31.08.2026 на zurg `2026.08.31.0443-nightly` с rclone 1.74.2 и 1.75.0: диск, обе половины union и запись в `__magic__` вели себя одинаково с флагом и без него. С флагом та же проверка пишет в лог `NOTICE: union root '': Symlinks support enabled`, и rclone будет корректно работать с настоящими символическими ссылками, если вы когда-нибудь положите их в `data\local`. Оставьте флаг, и лог будет чистым.
- **`mount_path: "Z:"`** здесь буква диска, а не путь POSIX. Подойдёт любая свободная буква.
- **Оставьте `magic.enabled: true`**, если когда-нибудь захотите, чтобы Sonarr или Radarr импортировали файлы с этой машины: импорт — это переименование внутри `__magic__`, и без этого каждый импорт превращается в полную загрузку. То же относится и к проходу Usenet ниже.

### Запусти и почитай лог {#start-it-and-read-the-log}

Запускайте zurg пока простым способом: откройте PowerShell в папке:

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

Первое, что он делает, это проверка сети Real-Debrid. Он разблокирует тестовые ссылки во всех регионах загрузки и измеряет задержку. Занимает это около двадцати секунд. Затем появляются важные строки:

```
INFO  network_test  Network test completed!
INFO  zurg          Provider realdebrid ready (type=realdebrid)
INFO  router        __magic__ serves sidecar files from data\local\__magic__
INFO  router.qbittorrent  qBittorrent API on /api/v2 and /qbittorrent/api/v2, save path Z:/__magic__/__all__, categories tv-sonarr, radarr
INFO  router.qbittorrent  qBittorrent: generated an API key in data/qbittorrent-apikey — paste it into Sonarr or Radarr's API Key field, or pin one as qbittorrent.api_key in config.yml
INFO  zurg          Starting server on http://[::]:9999
INFO  rclone        rclone started with mount Z:, union local C:\Users\you\zurg\data\local
```

Сам ключ в логе не выводится. Он лежит в `data\qbittorrent-apikey`. После этого начинается обход библиотеки. При первом запуске zurg читает все торренты на аккаунте, и на большом аккаунте это займёт некоторое время. Обход использует общий лимит API провайдера, так что на всё остальное на аккаунте его хватает меньше. **Пока идёт обход, `__magic__` отвечает *Library is still loading***. Это нормально, а не ошибка.

Может появиться одно предупреждение. Оно известное и не критичное:

| Warning | What it is |
|---|---|
| `Debug logging is enabled` | Сгенерированный конфиг по умолчанию очень подробный. Добавьте `log_level: INFO`, чтобы убрать лишнее. |

![zurg работает в окне PowerShell](../../assets/windows-setup/20-console-rd.webp)

### Панель управления {#the-dashboard}

`http://localhost:9999/`: размер библиотеки растёт по мере обхода, а также видны объём трафика и использование памяти. **Quick Links** — это весь интерфейс: Torrent Manager, Config, Directories, Magic, Logs.

![Панель zurg в Windows](../../assets/windows-setup/10-dashboard-home.webp)

После первого запуска всё настраивается в **Config**. Блок providers показывает единственный аккаунт:

![Блок providers со строкой Real-Debrid](../../assets/windows-setup/12-config-providers.webp)

Блок download-client содержит те же переключатели, что вы задаёте в `config.yml`, но их можно менять прямо здесь. Каждое изменение помечается **Restart Required**, и это буквально: оба эндпоинта регистрируют свои маршруты один раз при запуске.

![Блок __magic__ и download clients с включённым эндпоинтом qBittorrent](../../assets/windows-setup/13-config-magic-qbittorrent.webp)

А вот блок mount, где видно букву диска и контроль rclone:

![Блок mount rclone с настроенной буквой Z:](../../assets/windows-setup/14-config-rclone.webp)

### Диск Z: {#the-z-drive}

Когда zurg запущен, `Z:` в Проводнике — это файловая система петабайтного масштаба:

![Проводник с диском Z:](../../assets/windows-setup/21-explorer-z.webp)

**Но только если zurg запущен там, где Проводник его видит. И это единственное правило в этой настройке, которое действительно специфично для Windows.** Подключение к букве диска принадлежит *сеансу входа в систему*, который его создал. Если запустить zurg через SSH-подключение или как службу, подключение существует, работает и невидимо для вашего рабочего стола. Это не баг WinFsp или rclone, так Windows определяет область действия букв дисков. [В последнем разделе](#keeping-it-running-the-session-rules) описан рабочий способ: запланированная задача в интерактивном сеансе, а также результаты проверки альтернатив.

### Проверь эндпоинт qBittorrent {#prove-the-qbittorrent-endpoint}

Те же проверки, что и на любой платформе, из любого PowerShell:

```powershell
PS> $KEY = Get-Content data\qbittorrent-apikey
PS> Invoke-WebRequest "http://localhost:9999/api/v2/app/webapiVersion"

# the healthy unauthenticated answer is a 403 — "the API is here, log in"
PS> Invoke-RestMethod "http://localhost:9999/api/v2/app/version" -Headers @{ Authorization = "Bearer $KEY" }
v5.0.4
PS> (Invoke-RestMethod "http://localhost:9999/api/v2/app/preferences" -Headers @{ Authorization = "Bearer $KEY" }).save_path
Z:/__magic__/__all__
```

А теперь добавим в него торрент. Файл `.torrent` загружается через `curl.exe -F` (обычный `curl` в Windows PowerShell — это `Invoke-WebRequest`, у которого нет `-F`). Или же любой клиент сделает это за тебя:

```
INFO  router.qbittorrent  qBittorrent: added op1176 (dc98af37…) to realdebrid as W7FRRMVJWUOMS
```

Релиз, который забрала эта установка, не был закеширован на аккаунте, поэтому очередь в стиле \*arr показала настоящую загрузку: прогресс рос 2% → 10% → 50% → 75% → 99% примерно за шесть минут со скоростью, которую сообщал Real-Debrid. Потом:

```
INFO  router.qbittorrent  qBittorrent: op1176 (dc98af37…) finished on realdebrid
```

Когда торрент сообщил о завершении и появилась папка для импорта:

```
"content_path": "Z:/__magic__/__all__/[NanakoRaws] One Piece S01E1176 (THK TV 1080p HEVC AAC)"
```

Чтение файла через `Z:` выдернуло мегабайт за миллисекунды. VFS read-ahead в rclone стоит перед провайдером, поэтому прогретые чтения работают быстро, как с локального диска, а части потока подгружаются следом.

Один отказ, о котором стоит знать: первый релиз, который пробовала эта установка, назывался `…WEBRip…`, а Real-Debrid блокирует некоторые названия релизов полностью. zurg знает эти шаблоны и отказывает до того, как потратит слот добавления:

```
WARN  router.qbittorrent  qBittorrent: realdebrid will not take op1176: it refuses that name outright, so the next account is tried
```

Выбери релиз с другим названием, и он пройдёт. [Руководство по торрентам](../guides/sonarr-radarr-torrents.md) подробно описывает весь эндпоинт: таймауты, режим только закешированного, семантику ошибок. Настройки клиента там те же, с двумя замечаниями для Windows. **Host** `localhost`, если \*arr работает на той же машине. И \*arr должен работать в той же сессии входа, что и zurg, чтобы видеть `Z:`. См. [правила сессии](#keeping-it-running-the-session-rules).

## 3. Сброс {#3-reset}

Переход установки с Real-Debrid на Usenet — это полная очистка: останови zurg, удали всё, что создал первый проход, и оставь бинарник и `bin\`, чтобы помощники не скачивались повторно.

```powershell
PS> cd C:\Users\you\zurg
PS> .\zurg.exe service uninstall      # removes the task setup made; or Unregister-ScheduledTask zurg for the manual one, or close the console window
PS> taskkill /IM zurg.exe /F ; taskkill /IM rclone.exe /F
PS> Get-ChildItem -Exclude zurg.exe, bin | Remove-Item -Recurse -Force
PS> Get-ChildItem

bin
zurg.exe
```

Эта команда `Get-ChildItem -Exclude … | Remove-Item` и есть весь сброс — `config.yml`, `data\`, `logs\`, `nzbs\`, всё. Остаётся ровно то, что нужно для чистой установки.

## 4. Проход с Usenet {#4-the-usenet-pass}

### Конфиг {#the-config-1}

Тот же шаблон, другой провайдер: вместо токена debrid здесь аккаунт Usenet, а вместо эндпоинта qBittorrent используется эндпоинт SABnzbd:

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.usenet.com
      port: 563
      tls: true
      username: YOUR_NEWS_USERNAME
      password: YOUR_NEWS_PASSWORD
      connections: 8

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

sabnzbd:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv, movies]
```

Восьми подключений для стриминга более чем достаточно. Точный лимит указан в тарифе вашего аккаунта.

### Запуск {#start-it}

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

Контраст с первым проходом сразу бросается в глаза: никакого обхода. Библиотека NZB начинается пустой. Пока вы не добавите в неё NZB, загружать неоткуда, поэтому при запуске идут проверка сети, строки с эндпоинтами и подключение к новостному серверу:

```
INFO  nzb       NZB articles are kept in memory for the life of the process (nzb_segments: resident)
INFO  zurg      Provider nzb ready (type=nzb)
INFO  router    __magic__ serves sidecar files from data\local\__magic__
INFO  router.sabnzbd  SABnzbd API on /api and /sabnzbd/api, completed directory Z:/__magic__/__all__, categories tv, movies
INFO  router.sabnzbd  SABnzbd: generated an API key in data/sabnzbd-apikey — paste it into Sonarr or Radarr, or pin one as sabnzbd.api_key in config.yml
INFO  zurg      Starting server on http://[::]:9999
INFO  rclone    rclone started with mount Z:, union local C:\Users\you\zurg\data\local
INFO  zurg      Usenet account nzb connected: nntps://news.example.com:563 (8 connections)
```

zurg подключается к новостному серверу сразу при запуске и держит соединения активными, включая TLS. Ключ SABnzbd сохраняется в `data\sabnzbd-apikey`.

![zurg отдаёт Usenet в окне PowerShell](../../assets/windows-setup/50-console-usenet.webp)

Дашборд теперь показывает пустую библиотеку, и это правильно:

![Дашборд с провайдером Usenet, один элемент после NZB ниже](../../assets/windows-setup/40-dashboard-usenet.webp)

Блок providers содержит новостной аккаунт, а блок клиентов загрузки теперь показывает часть для SABnzbd:

![Блок providers со строкой nzb](../../assets/windows-setup/41-config-providers-nzb.webp)

![Блок __magic__ и клиентов загрузки с включённым эндпоинтом SABnzbd](../../assets/windows-setup/42-config-magic-sabnzbd.webp)

### Закинь NZB {#drop-an-nzb-in}

Папка `nzbs\` — это единственный вход. Положите туда один NZB, скачанный с любого индексатора, и zurg его подхватит:

```powershell
PS> Copy-Item .\lanterns.nzb C:\Users\you\zurg\nzbs\
```

```
INFO  nzb  Loaded NZB lanterns.nzb: 8 files
```

Эта строка означает, что NZB успешно разобран. Релиз появится как папка в `__magic__\__all__` на маунте. Так как Usenet-релиз называет файлы как угодно, как захотел выкладывающий, внутренний файл может выглядеть так: `J8AZfuVQCD4yPpRIF566Bv0xKoEpYa3M.mkv`. Папка релиза носит имя NZB, а файлы получают имена от выкладывающего:

![Проводник Windows внутри папки библиотеки с папкой релиза](../../assets/windows-setup/51-explorer-magic-lanterns.webp)

На этом этапе ничего не скачано, и не будет скачано, пока что-то не прочитает файл. Первое чтение эпизода (162 МБ) загрузило ровно те статьи, которые покрывают запрошенный диапазон, декодировало их из yEnc и отдало ответ. Последующие чтения были мгновенными, потому что VFS заранее прочитал данные вокруг них. Remux на 60 ГБ не занимает 60 ГБ дискового места ни в Usenet, ни в debrid.

Эндпоинт SABnzbd отвечает на те же запросы, что и всегда:

```powershell
PS> $KEY = Get-Content data\sabnzbd-apikey
PS> Invoke-RestMethod "http://localhost:9999/api?mode=version&apikey=$KEY&output=json"
{"version":"4.5.1"}
PS> (Invoke-RestMethod "http://localhost:9999/api?mode=get_config&apikey=$KEY&output=json").config.misc.complete_dir
Z:/__magic__/__all__
```

Неверный ключ отклоняется в теле ответа с HTTP 200. Так работает и сам SABnzbd, и zurg это повторяет:

```powershell
PS> Invoke-RestMethod "http://localhost:9999/api?mode=queue&apikey=wrong&output=json"
{"status":false,"error":"API Key Incorrect"}
```

Что касается клиентской стороны (Sonarr, Radarr, категории, корневые папки в `Z:\__magic__`), то [пошаговое руководство по Usenet](../guides/sonarr-radarr.md) описывает всё по шагам. Каждый путь в нём получается заменой `/mnt/zurg/__magic__` на `Z:\__magic__`. В [руководстве по Usenet](../guides/usenet.md) рассказано о блок-аккаунтах, retention и repair.

## Чтобы работало постоянно: правила сессии {#keeping-it-running-the-session-rules}

Буква диска привязана к сеансу входа, который его смонтировал. На практике, на машине, где снята эта страница:

| Как запущен zurg | Монтирование |
|---|---|
| Окно PowerShell, которое вы открыли | `Z:` на вашем рабочем столе |
| SSH (`ssh you@machine … zurg.exe`) | Работает, отдаёт данные, **не видно на рабочем столе**, потому что сеанс входа SSH не ваш |
| `Invoke-CimMethod Win32_Process Create` из SSH | То же самое: новый процесс наследует сеанс входа вызывающего |
| PsExec `-i 1` | Процесс в интерактивном сеансе, но в **собственном сеансе входа**, поэтому монтирование всё равно не видно рабочему столу |
| **Интерактивная запланированная задача** | **`Z:` на вашем рабочем столе** |

`zurg setup` создаёт рабочую интерактивную задачу автоматически. Управляйте ею из каталога zurg:

```powershell
.\zurg.exe service status
.\zurg.exe service restart
.\zurg.exe service stop
.\zurg.exe service start
.\zurg.exe service uninstall
```

Команды stop и restart сначала просят zurg завершиться штатно, чтобы его дочерний процесс rclone освободил диск. `uninstall` удаляет задачу, но оставляет бинарный файл, конфигурацию, данные, журналы и кэш.

Ручной аналог — запланированная задача, которая запускается от вашего имени только тогда, когда вы вошли в систему:

```powershell
$wdir = "C:\Users\you\zurg"
Set-Content "$wdir\start-zurg.cmd" "@echo off`ncd /d $wdir`nzurg.exe --config config.yml"

$action    = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c $wdir\start-zurg.cmd"
$trigger   = New-ScheduledTaskTrigger -Once -At (Get-Date).AddSeconds(5)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive
$settings  = New-ScheduledTaskSettingsSet -Priority 4 -AllowStartIfOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName "zurg" -Action $action -Trigger $trigger `
  -Principal $principal -Settings $settings -Force
Start-ScheduledTask -TaskName "zurg"
```

Триггер **при входе в систему** (`New-ScheduledTaskTrigger -AtLogOn`) вместо `-Once` позволяет задаче запускаться снова после перезагрузки. Параметр `ExecutionTimeLimit ([TimeSpan]::Zero)` важен: без него Планировщик заданий завершает задачу через 72 часа.

Две ловушки, которые мы замерили на этой машине:

- **Консоль с `-NoExit` блокирует слот задачи.** Если загрузчик оставляет окно открытым после остановки zurg, планировщик считает задачу всё ещё запущенной, и каждый последующий `Start-ScheduledTask` отклоняется с ошибкой `0x800710E0`. Выполните `Stop-ScheduledTask zurg` перед повторным запуском или запускайте бинарный файл напрямую, как показано выше, чтобы задача завершалась вместе с zurg.
- **`Get-PSDrive` в одном окне не опровергает монтирование.** Диск виден процессам в *том же сеансе входа*, то есть вашим приложениям на рабочем столе, а не каждому окну PowerShell, которое вы открыли. Если `Z:` отсутствует в каком-то окне, сначала выясните, из какого сеанса оно запущено, и только потом делайте вывод, что монтирование пропало.

Если Проводник вам вовсе не нужен, например на безголовом сервере или у клиентов, которые работают по HTTP, всё это не важно: запускайте zurg как угодно и направляйте запросы на `http://localhost:9999/dav/` или на конечные точки. Правило сеанса касается только буквы диска.

### Повысить приоритет более старой задачи {#raise-the-priority-of-an-older-task}

`-Priority 4` запускает zurg и его rclone как обычные программы. Без него Windows считает задачу низкоприоритетной и первой отбирает у неё память, из-за чего воспроизведение может зависать, хотя свободной памяти на ПК ещё достаточно. Задача, созданная по старой версии этой страницы, или задача, которую `zurg setup` создал с zurg старше nightly 2026.12.25, этого параметра не содержит. Обновление zurg саму задачу не меняет. Задайте параметр один раз, в PowerShell от имени администратора:

```powershell
Get-ScheduledTask zurg | ForEach-Object { $_.Settings.Priority = 4; Set-ScheduledTask -InputObject $_ }
```

Он вступает в силу при следующем запуске zurg, поэтому перезапустите zurg, когда ничего не воспроизводится.

## Доступ к zurg с другой машины {#reaching-zurg-from-another-machine}

Программы на этом ПК обращаются к zurg по адресу `localhost`. Брандмауэр Windows блокирует всё остальное в вашей сети, пока вы его не откроете. Для Sonarr, Radarr, медиасервера или браузера на другом компьютере выполните один раз в PowerShell от имени администратора (если в `config.yml` указан другой `port:`, используйте этот номер):

```powershell
New-NetFirewallRule -DisplayName zurg -Protocol TCP -LocalPort 9999
```

Другой компьютер тогда использует IPv4-адрес этого ПК, который выводит `ipconfig`, вместо `localhost`.

Если ответа по-прежнему нет, проверьте, нет ли правила, которое блокирует zurg. Если нажать Cancel в окне Windows с запросом на разрешение для zurg.exe, оно создаст такое правило, а правило блокировки важнее правила выше. Эта команда удаляет такие правила для `zurg.exe` в `$HOME\zurg`, тоже от имени администратора (измените путь, если zurg лежит в другом месте):

```powershell
Get-NetFirewallApplicationFilter -Program "$HOME\zurg\zurg.exe" | Get-NetFirewallRule | Where-Object Action -eq Block | Remove-NetFirewallRule
```

## Держим кэш маленьким {#keeping-the-cache-small}

Монтирование сохраняет всё, что читает. Для фильма, который досмотрели до конца, это весь файл. Кэш хранится в `data\rclone-cache` внутри папки zurg (`$HOME\zurg\data\rclone-cache`, если вы ставили одной строкой). После окончания воспроизведения файлы остаются. По умолчанию кэш может вырасти до 20G, а кэширование останавливается, когда на диске остаётся 30G свободного места (нужен rclone 1.64 или новее).

Не рассчитывайте, что кэш очистится сам по истечении 72 часов. Плановые задачи Plex каждую ночь читают кэшированные файлы, и это сбрасывает их возраст, поэтому они никогда не истекают. Реально работает ограничение по размеру.

Чтобы поменять любое из двух ограничений, задайте оба в `config.yml`. `rclone_extra_args` — это один список, поэтому добавляйте новые строки под уже имеющимся `--links`, а не пишите второй `rclone_extra_args:`:

```yaml
rclone_extra_args:
  - "--links"
  - "--vfs-cache-max-size"
  - "50G"
  - "--vfs-cache-min-free-space"
  - "20G"
```

`--vfs-cache-min-free-space` заставляет rclone прекратить кэширование, когда свободного места на диске остаётся столько. Затем перезапустите zurg:

```powershell
.\zurg.exe service restart
```

После перезапуска rclone уменьшит кэш до нового лимита. Чтобы очистить его сразу, сначала остановите zurg:

```powershell
.\zurg.exe service stop
Remove-Item -Recurse -Force .\data\rclone-cache\vfs\*, .\data\rclone-cache\vfsMeta\* -ErrorAction SilentlyContinue
.\zurg.exe service start
```

Чтобы узнать, сколько места кэш занимает на самом деле, откройте свойства папки `rclone-cache` и посмотрите **Размер на диске**. Частично загруженные файлы разрежённые, поэтому **Размер** показывает намного больше, чем реально занимает диск.

Подробнее см. в разделе [Диск, который использует mount](../reference/config.md#disk-the-mount-uses).

## Запуск скрипта при изменении библиотеки {#running-a-script-when-the-library-changes}

В `on_library_update` PowerShell на Windows передаёт каждый изменённый путь как отдельный элемент `$args`, даже если в пути есть пробелы. Передавайте их дальше с помощью `@args`:

```yaml
on_library_update: '& C:\zurg\my_update.ps1 @args'
```

Внутри `my_update.ps1` `$args[0]` — это первый путь. zurg уже сам обновляет Plex, Jellyfin и Emby, так что эта настройка нужна только для всего остального, например для запуска filebot. Старый пример `plex_update.ps1 --% "$args"` передавал текст `$args`, и каждый путь разбивался по пробелам. Замените его на строку выше.

## Обновление zurg {#updating-zurg}

A сборка для спонсоров обновляет сама себя:

```powershell
cd $HOME\zurg
.\zurg.exe update
.\zurg.exe service restart
```

`update` берёт самую свежую nightly-сборку, перед заменой проверяет, что скачанная версия совпадает с ожидаемой, и переносит запущенный `zurg.exe` в сторону, чтобы Windows позволила записать новый файл. Если установленная сборка уже самая свежая, команда так и говорит и ничего не меняет. Перезапуск запускает новую сборку.

На сборке, которая слишком старая для этой команды, установщик делает то же самое:

```powershell
$env:ZURG_INSTALL_MODE = "update"; irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

## Если что-то не работает {#when-something-is-wrong}

Начните с `.\zurg.exe doctor` в папке zurg (`cd $HOME\zurg`). Команда проверяет установку и выводит строку `PASS`, `WARN` или `FAIL` для каждой части. Строки ниже проверены на Windows 11 Pro с PowerShell 5.1 и zurg `2026.11.14.1134-nightly` по состоянию на 14 ноября 2026 года.

| Что вы видите | Что делать |
|---|---|
| `iex : The property 'OSArchitecture' cannot be found on this object.` сразу после команды установки | Ошибка в установщике, исправлена 12 сентября 2026 года. Запустите ту же команду ещё раз. Если вы сохранили копию `install.ps1` до этой даты, скачайте её заново. |
| Установщик останавливается с сообщением `zurg doctor found a failed check.` | Установщик запускает `zurg doctor` последним, и одна проверка не прошла. Строка `FAIL` чуть выше подскажет, какая именно; способы исправления описаны в строках ниже. После исправления снова запустите `.\zurg.exe doctor` в `$HOME\zurg`. Команда ждёт до двух минут, пока zurg запустится и смонтирует `Z:`. |
| `FAIL mount` с текстом `drive Z: is already in use on this computer so rclone cannot mount there. Pick a drive letter nothing else uses` | Буква `Z:` уже занята: USB-диском, сетевым диском или rclone, который вы настроили до того, как zurg установил его за вас. Назначьте zurg свободную букву командой `.\zurg.exe setup --mount-path "Y:"`, затем выполните `.\zurg.exe service restart`. Настройка сохранит ваши аккаунты и параметры и только переместит диск. |
| `WARN service user service is installed but not running`, затем `FAIL HTTP` с `No connection could be made because the target machine actively refused it.` | zurg не запущен. Он стартует при входе в Windows. Войдите в рабочий стол и выполните `.\zurg.exe service start`. |
| `Error: service zurg is not installed` после `.\zurg.exe service start` | Задача zurg в планировщике отсутствует, обычно потому, что zurg запускали вручную. Выполните `.\zurg.exe setup` в папке zurg. Команда сохранит ваш `config.yml`, добавит задачу и запустит zurg. |
| `Error: config ./config.yml is not valid YAML: yaml: unmarshal errors:` и `mapping key "enable_repair" already defined at line 38` | Этот параметр указан в `config.yml` дважды. Откройте файл командой `notepad config.yml`, удалите одну из двух строк, названных в ошибке, сохраните файл и выполните `.\zurg.exe service restart`. |
| Вы не можете открыть `Z:` в Проводнике или диска нет | Правило сессии: см. [выше](#keeping-it-running-the-session-rules). Скорее всего, монтирование в порядке; сначала проверьте `http://localhost:9999/http/` в браузере. Если `doctor` показывает `FAIL mount`, причину ищите в строках выше. |
| `dir Z:\` выдаёт `Cannot find drive. A drive with the name 'Z' does not exist.` | Этот PowerShell не видит диск. Окно, открытое через **Run as administrator**, не видит `Z:`, как и сессия SSH: обе работают отдельно от вашего рабочего стола, где и существует `Z:`. Используйте обычное окно PowerShell или Проводник. |
| `symlinks not supported without the --links flag` | В `rclone_extra_args` не хватает `--links`. Это косметика: rclone один раз отвечает на проверку символических ссылок WinFsp в корне диска при его появлении. Монтирование работает и без флага; добавьте его, чтобы убрать строку. |
| В `Z:` есть папки `movies` и `shows`, но они пустые, либо под `__magic__` или `/http/` написано `Library is still loading` | Первый запуск Real-Debrid проходит по всему аккаунту. Подождите. На большом аккаунте это может занять почти час. Команда `curl.exe http://localhost:9999/ready` выведет `ready`, когда процесс завершится. Библиотека NZB никогда не сообщает об этом: она начинается пустой. |
| `realdebrid will not take <name>: it refuses that name outright` | Real-Debrid блокирует некоторые имена релизов (`WEBRip` и подобные). Возьмите релиз с другим названием; с настройкой всё в порядке. |
| Добавление завершается ошибкой `could not read back id=…` или текстом о лимите запросов | Лимит API для аккаунта исчерпан. Его может съесть первый проход по библиотеке, а также вторая копия zurg с тем же токеном. Дайте проходу завершиться. Не используйте один токен в нескольких экземплярах. |
| Запуск задачи отклонён, `0x800710E0` | Задача всё ещё считается запущенной: окно-лаунчер не закрылось. Выполните `Stop-ScheduledTask zurg`, затем запустите её снова. |
| Папка `data\rclone-cache` постоянно растёт | Это кэш воспроизведения монтирования, по умолчанию ограниченный 20G. См. [Держим кэш маленьким](#keeping-the-cache-small). |

Всё ещё не получается? Задайте вопрос в форуме **zurg-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [Получение помощи](../../guides/remote-help.md) написано, что нужно приложить.

## PowerShell через SSH, для тех, кто любит удалёнку {#powershell-over-ssh-for-the-remote-minded}

Windows PowerShell плохо разбирает некоторые привычки из POSIX, а SSH съедает кавычки. `&&` здесь не разделитель; `2>/dev/null` не перенаправление; `$_.Property` внутри однострочного `-Command` приходит искажённым. Если что-то сложнее простой команды, положи её в `.ps1`, скопируй на машину и запусти `powershell -ExecutionPolicy Bypass -File C:\path\script.ps1`. Всё, что на этой странице, было сделано именно так.

## См. также {#see-also}

- [Linux](linux.md), [Docker](docker.md) и [macOS](macos.md) — та же установка на других платформах
- [Sonarr и Radarr для торрентов](../guides/sonarr-radarr-torrents.md) — эндпоинт qBittorrent от начала до конца, включая настройки клиента
- [Sonarr и Radarr](../guides/sonarr-radarr.md) — эндпоинт SABnzbd, так же
- [Usenet](../guides/usenet.md) — новостные аккаунты, retention, repair, бэкенд `nzb` подробно
- [`__magic__`](../guides/magic.md) — каталог, из которого импортируют оба эндпоинта
