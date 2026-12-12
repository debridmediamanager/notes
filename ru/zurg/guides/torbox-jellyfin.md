# Какой лучший способ использовать TorBox с Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Если вы смотрите только в Jellyfin 12, используйте [плагин TB zurg](#way-2-the-tb-zurg-plugin). Он работает внутри Jellyfin и не требует rclone, смонтированной папки или отдельного сервиса zurg. Если Plex, Infuse или приложения arr должны видеть те же файлы, выберите [смонтированную папку zurg](#way-1-zurgs-folder).

Для обоих способов нужен [спонсорский доступ к DMM](../../guides/sponsorship.md) и платный тариф TorBox. **TorBox Essential подойдёт.** Для варианта со смонтированной папкой используйте ночную сборку zurg для спонсоров. Бесплатная публичная сборка работает только с Real-Debrid.

| | Папка zurg | Плагин TB zurg |
|---|---|---|
| Что запущено | zurg рядом с Jellyfin | Только Jellyfin |
| Другие приложения могут читать библиотеку (Plex, Infuse, Sonarr и Radarr) | Да | Нет |
| Новые загрузки TorBox попадают в Jellyfin | После того как zurg заметит изменение и уведомит Jellyfin | При следующей синхронизации, каждые шесть часов |
| Требования | Jellyfin на той же машине, что и zurg | Jellyfin 12 |

## Может ли плагин найти фильм вне моей библиотеки TorBox? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

Плагин синхронизирует вашу библиотеку. Чтобы добавить фильм, найдите его в [DMM](../../dmm/torbox.md), выберите **Instant TB** у релиза, который уже есть в кэше, и убедитесь, что он появился в TorBox. Затем запустите **Sync TorBox library** в Jellyfin или дождитесь следующей синхронизации. Если папка смонтирована, zurg может сообщить Jellyfin, что содержимое папки изменилось.

## Можно ли использовать TorBox на Fire TV Stick без локальных загрузок? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Для семьи, которая пользуется приложением Jellyfin на Fire TV Stick, сервер остаётся на вашем компьютере или NAS. Например, если вы запускаете Jellyfin 12 в Docker на ZimaOS, установите TB zurg внутри Jellyfin. В поле **Server URL** укажите адрес, по которому телевизор обращается к Jellyfin. Телевизору нужно только приложение Jellyfin.

Сам фильм остаётся в TorBox. Плагин передаёт видео через ваш сервер на телевизор, поэтому сервер должен работать постоянно. Оставьте место на диске для базы данных Jellyfin, постеров, кэша и временных файлов перекодирования.

Попробуйте один фильм с обычными для вас аудио и субтитрами. Пока он идёт, посмотрите [режим воспроизведения на панели управления Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** означает, что Jellyfin может отправить файл без изменений. Если начинается перекодирование, попробуйте ту же сцену без субтитров. Старому стику могут подойти не все [форматы видео, аудио и субтитров](https://jellyfin.org/docs/general/clients/codec-support/). Сам по себе кэшированный релиз не гарантирует воспроизведение в 4K HDR.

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

1. Установите **Content type** в значение **Movies**.
2. Рядом с **Folders** нажмите **+** и выберите папку `movies` от zurg из таблицы выше.
3. Нажмите **OK**.

То же самое сделайте для **Shows** и папки `shows`. Jellyfin просканирует обе библиотеки и сам подтянет постеры и названия.

### Какой путь должен использовать Jellyfin в Docker? {#which-path-should-jellyfin-use-in-docker}

В Linux, когда оба сервиса работают в Docker, [настройка zurg в Docker](../setup/docker.md) монтирует библиотеку в `/zurg_mnt/zurg`. Добавьте **родительский** каталог в существующие тома Compose для Jellyfin, чтобы монтирование появилось внутри контейнера.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Для сервиса Compose с именем `jellyfin` проверьте, что Jellyfin видит после применения изменений.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Используйте эти же два пути для библиотек. Если хост видит файлы, а контейнер нет, перед пересканированием проверьте [распространение монтирования](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) для родительского каталога. Контейнер zurg делится монтированием через `rshared`, а Jellyfin получает его через `rslave`. Если вы установили zurg напрямую на хост, используйте соответствующие пути хоста из таблицы.

### 3. Пусть zurg сообщает Jellyfin о новых файлах {#3-let-zurg-tell-jellyfin-about-new-things}

1. Откройте панель zurg по адресу `http://localhost:9999/config/`. Рядом с **Jellyfin** нажмите **Connect to Jellyfin**.
2. Введите адрес Jellyfin, например `http://192.168.1.10:8096`, и нажмите **Check Server**. zurg покажет имя вашего сервера и `QuickConnect is enabled`.
3. Нажмите **Start QuickConnect**. zurg покажет шестизначный код.
4. В Jellyfin нажмите на аватар в правом верхнем углу, затем **Quick Connect**. Введите код и нажмите **Authorize**. Jellyfin напишет `You have successfully authenticated your device!`
5. Вернувшись в zurg, строка **Jellyfin** теперь покажет **Connected**.

С этого момента zurg просит Jellyfin сканировать каждую папку, которая меняется. Фильм, который вы добавите в TorBox, через [DMM](../../dmm/torbox.md) или любым другим способом, появится в Jellyfin через минуту-две.

## Способ 2: плагин TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Смотрите на YouTube на [английском](https://youtu.be/TUP29DolBig) или на [бразильском португальском](https://youtu.be/Xzyi15sDje4).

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
| В логе zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` и `Account torbox refused zurg (the account's plan does not include API access)` | Этот ключ на бесплатном тарифе TorBox, либо ваша платная подписка закончилась. Продлите её на TorBox. zurg сам повторит запрос. |
| В Jellyfin пустые библиотеки | zurg ещё читает вашу библиотеку TorBox. Подождите, пока `http://localhost:9999/ready` не покажет `ready`, затем нажмите **Scan All Libraries** в **Dashboard**, **Libraries**. |
| В логе zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin видит папку zurg по другому пути, чем zurg. Так бывает, когда Jellyfin запущен в Docker. Передайте его контейнеру папку по тому же пути, как в шаге 2. |
| В логе zurg: `Jellyfin server is busy` | Jellyfin сейчас выполняет сканирование. Ничего делать не нужно. zurg попробует снова, когда сканирование закончится. |
| Jellyfin пишет `Unknown Quick Connect code` | Код введён с ошибкой или истёк. Нажмите **Start QuickConnect** в zurg ещё раз и используйте новый код. |
| Новая загрузка TorBox не появляется в **TorBox Movies** | Плагин синхронизируется каждые шесть часов. Чтобы синхронизировать сейчас, запустите **Sync TorBox library** в **Scheduled Tasks**. |

### Почему я вижу 429 во время сканирования Jellyfin? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Проверьте хост, который вернул ошибку. Запрос к API TorBox, потоковая передача файла и запрос к вашему собственному серверу могут падать на разных этапах. Не публикуйте API-ключи и полные ссылки на загрузку в сообщениях поддержки.

При ограничении запросов TorBox (rate limit) подождите, пока пройдёт интервал повтора. Другие клиенты с тем же API-ключом используют тот же лимит. Если повторять полное сканирование, пока лимит действует, запросов станет только больше. Посмотрите [лимиты TorBox](../providers/torbox-limits.md) и [настройки сканирования Jellyfin](jellyfin.md). Извлечение глав и изображений trickplay может читать видео, даже когда никто его не смотрит.

TorBox вообще недоступен или проблема только у вас? Проверьте [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Если всё равно не получается, задайте вопрос в форуме **zurg-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [Получение помощи](../../guides/remote-help.md) написано, что нужно указать.

## Вопросы {#questions}

### Есть ли TorBox в бесплатной версии zurg? {#is-torbox-in-the-free-zurg}

Нет. Бесплатная публичная версия zurg работает только с Real-Debrid. TorBox доступен в ночных сборках для спонсоров, и там же плагин TB zurg. [Что даёт спонсорство](../../guides/sponsorship.md) перечисляет остальное.

### Какой тарифный план TorBox нужен? {#which-torbox-plan-do-i-need}

Любой платный тариф. zurg и плагин только читают вашу библиотеку, поэтому лимит одновременных загрузок на тарифе им не мешает. Подробности в разделе [TorBox with zurg](../providers/torbox.md).

### Что-нибудь скачивается на мой диск? {#does-anything-download-to-my-disk}

Ни одной из этих схем не нужна полная локальная копия каждого фильма. Jellyfin всё равно занимает место под метаданные и может писать временные файлы во время воспроизведения.

### Можно ли использовать TorBox и Real-Debrid вместе? {#can-i-use-torbox-and-real-debrid-together}

Да. zurg кладёт все аккаунты в одни и те же папки `movies` и `shows`. Для плагинов нужно ставить по одному на каждый сервис. **RD zurg** — это плагин для Real-Debrid.

### А что насчёт Plex? {#what-about-plex}

Те же папки zurg работают и в Plex Media Server: см. [Библиотека Real-Debrid в Plex](../../guides/real-debrid-plex.md), а в установщике введите `2` для TorBox. Без сервера Plex rex показывает библиотеку во всех приложениях Plex: см. [Смотрите свою библиотеку debrid в Plex на телевизоре](../../rex/debrid-plex-tv.md).
