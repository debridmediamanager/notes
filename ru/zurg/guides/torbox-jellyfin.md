# Какой лучший способ использовать TorBox с Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Используйте **zurg**. Он показывает вашу библиотеку TorBox как папку с `movies` и `shows` внутри. Добавьте эти две папки в Jellyfin как библиотеки. Всё, что есть в вашем аккаунте TorBox, будет воспроизводиться в любом приложении Jellyfin. Видео стримится из TorBox в момент нажатия «play», и ничего заранее не скачивается. zurg также сообщает Jellyfin, когда появляется что-то новое, так что сканировать вручную не нужно.

Используете только Jellyfin? Плагин **TB zurg** подключает библиотеку TorBox прямо к Jellyfin, без папки и без запущенного рядом zurg.

Оба варианта входят в [спонсорскую программу DMM](../../guides/sponsorship.md). TorBox есть в ночных сборках zurg, но нет в публичной бесплатной сборке. Плагин устанавливается из DMM. Для обоих нужен платный тариф TorBox, потому что на бесплатном тарифе TorBox нет доступа к API.

**Ищете тайтл, которого ещё нет в библиотеке?** Плагин показывает вашу библиотеку TorBox. Чтобы найти новый релиз, выполните поиск в [DMM](../../dmm/torbox.md), выберите **Instant TB** у релиза, который уже есть в кэше, и убедитесь, что он появился в TorBox. Затем запустите **Sync TorBox library** в Jellyfin или дождитесь следующей синхронизации. Если вы используете смонтированную папку, zurg может сообщить Jellyfin об её изменениях.

| | Папка zurg | Плагин TB zurg |
|---|---|---|
| Что работает | zurg рядом с Jellyfin | Только Jellyfin |
| Другие приложения могут читать библиотеку (Plex, Infuse, Sonarr и Radarr) | Да | Нет |
| Новые загрузки TorBox попадают в Jellyfin | zurg сообщает Jellyfin сразу | При следующей синхронизации, каждые шесть часов |
| Требования | Jellyfin на той же машине, что и zurg | Jellyfin 12 |

## Способ 1: папка zurg {#way-1-zurgs-folder}

### Что понадобится {#what-you-need}

- **Спонсорство.** Станьте спонсором на [gatekeeper](https://gatekeeper.debridmediamanager.com/). Это даёт вашему аккаунту GitHub доступ к nightly-сборке zurg.
- **Платный тариф TorBox** и его API-ключ с [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin на той же машине, что и zurg**, потому что Jellyfin читает файлы из папки zurg.

### 1. Установите zurg {#1-install-zurg}

Каждая страница установки начинается с однострочного установщика. Когда он спросит `Choose one or more providers in priority order:`, введите `2` для TorBox и вставьте свой API-ключ.

| Ваш компьютер | Установка через | Ваша библиотека появится в |
|---|---|---|
| Linux | [zurg на Linux](../setup/linux.md) | `/mnt/zurg/movies` и `/mnt/zurg/shows` |
| Windows | [zurg на Windows](../setup/windows.md) | `Z:\movies` и `Z:\shows` |
| Mac | [zurg на macOS](../setup/macos.md) | `/Volumes/Zurg/movies` и `/Volumes/Zurg/shows` |
| Linux с Docker | [zurg в Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` и `/zurg_mnt/zurg/shows` |

Откройте `http://localhost:9999/ready` в браузере. Там будет написано `ready`, когда zurg прочитает вашу библиотеку TorBox. После этого папки начнут заполняться.

### 2. Добавьте папки в Jellyfin {#2-add-the-folders-in-jellyfin}

В Jellyfin откройте **Dashboard**, затем **Libraries**, и нажмите **Add Media Library**:

1. Установите **Content type** в **Movies**.
2. Рядом с **Folders** нажмите **+** и выберите папку `movies` из zurg из таблицы выше.
3. Нажмите **OK**.

То же самое сделайте для **Shows** и папки `shows`. Jellyfin просканирует обе папки и подтянет постеры и названия.

**Jellyfin в Docker?** Подключите контейнеру Jellyfin папку zurg по тому же пути, что использует zurg, с опцией `rslave`. Например, `/mnt/zurg:/mnt/zurg:ro,rslave`. Тогда zurg сможет найти нужную библиотеку Jellyfin, когда попросит её обновить.

### 3. Пусть zurg сообщает Jellyfin о новых файлах {#3-let-zurg-tell-jellyfin-about-new-things}

1. Откройте панель zurg по адресу `http://localhost:9999/config/`. Рядом с **Jellyfin** нажмите **Connect to Jellyfin**.
2. Введите адрес Jellyfin, например `http://192.168.1.10:8096`, и нажмите **Check Server**. zurg покажет имя вашего сервера и `QuickConnect is enabled`.
3. Нажмите **Start QuickConnect**. zurg покажет шестизначный код.
4. В Jellyfin нажмите на аватар в правом верхнем углу, затем **Quick Connect**. Введите код и нажмите **Authorize**. Jellyfin напишет `You have successfully authenticated your device!`
5. Вернувшись в zurg, строка **Jellyfin** теперь покажет **Connected**.

С этого момента zurg просит Jellyfin сканировать каждую папку, которая меняется. Фильм, который вы добавите в TorBox, через [DMM](../../dmm/torbox.md) или любым другим способом, появится в Jellyfin через минуту-две.

## Способ 2: плагин TB zurg {#way-2-the-tb-zurg-plugin}

### Что понадобится {#what-you-need-1}

- **Спонсорство** и ваш API-ключ DMM. Оформите спонсорство на [gatekeeper](https://gatekeeper.debridmediamanager.com/), затем вставьте ключ в **Settings** DMM.
- **Платный тариф TorBox** и его API-ключ с [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Добавьте репозиторий плагинов DMM {#1-add-dmms-plugin-repository}

1. Откройте [страницу Jellyfin в DMM](https://debridmediamanager.com/jellyfin) и скопируйте **Repository URL**. В нём хранится ваш API-ключ DMM.
2. В Jellyfin откройте **Dashboard**, затем **Plugins**, и нажмите **Manage Repositories**.
3. Нажмите **New Repository**. Назовите его `zurg for Jellyfin`, вставьте URL и сохраните.

### 2. Установите TB zurg {#2-install-tb-zurg}

На странице **Plugins** нажмите **Available**, откройте **TB zurg** и установите его. Перезапустите Jellyfin.

### 3. Подключите его к TorBox {#3-connect-it-to-torbox}

1. На странице **Plugins** откройте **TB zurg**.
2. Вставьте свой ключ TorBox в поле **API key**.
3. Укажите в **Server URL** адрес, по которому ваши приложения обращаются к Jellyfin, например `http://192.168.1.10:8096`. Не `localhost`: все элементы ссылаются на этот адрес, так что ваш телевизор и телефон тоже должны до него достучаться.
4. Нажмите **Save**.

### 4. Запустите первую синхронизацию {#4-run-the-first-sync}

**Dashboard**, затем **Scheduled Tasks**: откройте их и запустите **Sync TorBox library**. Задача создаёт библиотеки **TorBox Movies** и **TorBox Shows** и заполняет их. Библиотека примерно из 550 торрентов синхронизировалась меньше чем за две минуты. После этого синхронизация запускается сама каждые шесть часов.

Плагин пропускает каждый файл через ваш сервер Jellyfin, потому что ссылка на загрузку TorBox содержит ваш API-ключ. Ваш ключ никогда не попадает в плеер.

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| Лог zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` и `Account torbox refused zurg (the account's plan does not include API access)` | Этот ключ относится к бесплатному тарифу TorBox, либо ваш платный тариф закончился. Продлите подписку на TorBox. zurg сам повторит запрос. |
| Библиотеки Jellyfin пустые | zurg ещё читает вашу библиотеку TorBox. Подождите, пока `http://localhost:9999/ready` покажет `ready`, затем нажмите **Scan All Libraries** в разделе **Dashboard**, **Libraries**. |
| Лог zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin видит папку zurg по другому пути, чем zurg. Так бывает, когда Jellyfin работает в Docker. Передайте его контейнеру папку по тому же пути, как в шаге 2. |
| Лог zurg: `Jellyfin server is busy` | Jellyfin сейчас выполняет сканирование. Ничего делать не нужно. zurg повторит попытку, когда сканирование закончится. |
| Jellyfin пишет `Unknown Quick Connect code` | Код введён с ошибкой или истёк. Снова нажмите **Start QuickConnect** в zurg и используйте новый код. |
| Новая загрузка TorBox не появляется в **TorBox Movies** | Плагин синхронизируется каждые шесть часов. Чтобы синхронизировать сейчас, запустите **Sync TorBox library** в разделе **Scheduled Tasks**. |

Если сканирование совпало с ошибкой `429`, выясните, какой сервис её вернул. Для TorBox сначала посмотрите [ограничения провайдера](../providers/torbox-limits.md) и [настройки фонового сканирования Jellyfin](jellyfin.md), прежде чем запускать новое сканирование.

Может, сам TorBox не работает? Проверьте [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Если проблема не уходит, спросите в форуме **zurg-support** на [Discord](https://discord.com/invite/7u4YjMThXP). В разделе [Получение помощи](../../guides/remote-help.md) написано, что стоит указать.

## Вопросы {#questions}

### Есть ли TorBox в бесплатной версии zurg? {#is-torbox-in-the-free-zurg}

Нет. Бесплатная публичная версия zurg работает только с Real-Debrid. TorBox доступен в ночных сборках для спонсоров, и там же плагин TB zurg. [Что даёт спонсорство](../../guides/sponsorship.md) перечисляет остальное.

### Какой тарифный план TorBox нужен? {#which-torbox-plan-do-i-need}

Любой платный тариф. zurg и плагин только читают вашу библиотеку, поэтому лимит одновременных загрузок на тарифе им не мешает. Подробности в разделе [TorBox with zurg](../providers/torbox.md).

### Что-нибудь скачивается на мой диск? {#does-anything-download-to-my-disk}

Нет. Jellyfin читает каждый файл из TorBox через zurg или плагин во время воспроизведения.

### Можно ли использовать TorBox и Real-Debrid вместе? {#can-i-use-torbox-and-real-debrid-together}

Да. zurg кладёт все аккаунты в одни и те же папки `movies` и `shows`. Для плагинов нужно ставить по одному на каждый сервис. **RD zurg** — это плагин для Real-Debrid.

### А что насчёт Plex? {#what-about-plex}

Те же папки zurg работают и в Plex Media Server: см. [Библиотека Real-Debrid в Plex](../../guides/real-debrid-plex.md), а в установщике введите `2` для TorBox. Без сервера Plex rex показывает библиотеку во всех приложениях Plex: см. [Смотрите свою библиотеку debrid в Plex на телевизоре](../../rex/debrid-plex-tv.md).
