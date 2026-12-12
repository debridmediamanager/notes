# Как смотреть Usenet в Plex без загрузки? {#how-can-i-stream-usenet-in-plex-without-downloading}

Используйте **zurg**. Положите NZB-файл в папку `nzbs` в zurg. Через секунду-две релиз появляется в папке `movies` или `shows` в zurg. Plex читает его оттуда как обычный файл на диске. При нажатии на воспроизведение zurg загружает от вашего Usenet-провайдера только те части, которые нужны для этого фрагмента фильма. Ничего не ждёт окончания загрузки. Не нужен загрузчик вроде SABnzbd или NZBGet, а релиз на 60 ГБ не требует 60 ГБ места на диске. Usenet есть в ночных сборках zurg для [спонсоров DMM](../../guides/sponsorship.md).

Помимо zurg, нужны две вещи. Аккаунт **Usenet-провайдера**, на серверах которого хранятся файлы. И **NZB**, в которых указано, где находится каждый релиз. На вкладке **Usenet** в DMM можно найти NZB для любого фильма или сериала, поэтому индексатор необязателен. Впервые сталкиваетесь со всем этим? [Usenet для начинающих](../../guides/usenet-for-beginners.md) объясняет, из каких частей всё состоит.

Нет аккаунта Usenet? На вкладке **Usenet** в DMM также можно нажать **Send**, и релиз отправится на ваш аккаунт Real-Debrid. Дальше он воспроизводится так же, как остальная библиотека Real-Debrid, с [бесплатной сборкой zurg](mount-real-debrid.md) или [в Plex](../../guides/real-debrid-plex.md).

[Сравните NZBDav и другие Usenet-читалки](../../guides/nzbdav-alternatives.md) по времени первого чтения, перемоткам и устойчивой скорости.

## Смотрите настройку {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Смотрите на YouTube на [английском](https://youtu.be/VMk6CyNWWF0) или [бразильском португальском](https://youtu.be/Xk5gSjRNwxk).

## Что понадобится {#what-you-need}

- **Спонсорство.** Станьте спонсором на [gatekeeper](https://gatekeeper.debridmediamanager.com/). Это даёт вашему аккаунту GitHub доступ к ночным сборкам zurg.
- **Аккаунт у провайдера Usenet**: адрес сервера, имя пользователя, пароль и количество подключений, которое разрешает ваш тариф.
- **Plex Media Server на той же машине, что и zurg**, потому что Plex читает файлы из папок zurg.

## 1. Установите zurg с вашим аккаунтом Usenet {#1-install-zurg-with-your-usenet-account}

Каждая страница настройки начинается с однострочного установщика: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) или [Docker](../setup/docker.md). Когда он спросит `Choose one or more providers in priority order:`, введите `4` для **Usenet (NZB)**. Затем он попросит ввести следующее:

| Он спрашивает | Вы вводите |
|---|---|
| `Usenet server host:` | Сервер вашего провайдера, например `news.example.com` |
| `Usenet username:` | Ваше имя пользователя Usenet |
| `Usenet password` | Ваш пароль. Во время ввода он скрыт. |
| `Usenet port [563]:` | Нажмите Enter. `563` — это зашифрованный порт. |
| `Usenet connections [8]:` | Количество подключений, которое разрешает ваш тариф. zurg читает в этом количестве потоков, поэтому при малом значении воспроизведение будет медленным. |

Уже есть аккаунт debrid в zurg? Введите оба варианта, например `1,4` для Real-Debrid и Usenet. Оба попадут в одни и те же папки `movies` и `shows`.

Когда zurg запускается, он проверяет ваш аккаунт Usenet. Если не получается войти, в логе появится строка `Cannot reach the news server for nzb:` и причина.

## 2. Добавьте NZB {#2-add-an-nzb}

1. В [DMM](https://debridmediamanager.com) откройте фильм или сериал и нажмите вкладку **Usenet**.
2. Нажмите значок файла в конце строки. Он сохранит NZB-файл с названием релиза.
3. Скопируйте файл в папку `nzbs` в папке zurg. При использовании Docker это папка `nzbs` рядом с файлом compose.

В логе zurg появится строка `Loaded NZB <name>: <n> files`, а релиз окажется в `movies` или `shows`.

Храните NZB-файлы прямо в `nzbs`. zurg пропускает вложенные папки и файлы `.nzb.gz`. Подробнее о названиях и нестандартных релизах: [Add NZB files](usenet.md#3-add-nzb-files).

## 3. Добавьте папки в Plex {#3-add-the-folders-in-plex}

Добавьте папку `movies` из zurg в Plex как библиотеку **Movies**, а папку `shows` как библиотеку **TV Shows**, и настройте zurg так, чтобы он сообщал Plex о новых релизах. [Библиотека Real-Debrid в Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) содержит оба шага. Для Usenet они такие же.

## 4. Пусть Sonarr и Radarr его получат (необязательно) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg выступает как SABnzbd.** Sonarr и Radarr отправляют ему NZB, и релиз импортируется без реальной загрузки. См. [Sonarr и Radarr для Usenet](sonarr-radarr.md).
- **DMM — это индексатор.** Newznab-лента DMM ищет в Usenet для Sonarr, Radarr и Prowlarr по вашему API-ключу DMM. См. [Какой индексатор использовать в Sonarr и Radarr](../../dmm/sonarr-radarr-indexer.md).
- **Или zurg ищет сам.** Если в конфигурации zurg указан ваш API-ключ DMM, zurg забирает то, что вы нажали **Want** в DMM. См. [Список желаемого DMM](dmm-wanted.md).

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| Лог zurg: `Cannot reach the news server for nzb: ...` | zurg не может войти на ваш провайдер. Проверьте адрес сервера, имя пользователя и пароль. Порт `563` работает с TLS, порт `119` без него. |
| Лог zurg: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | NZB прочитан, но zurg не может достучаться до вашего провайдера, чтобы воспроизвести его. Исправьте аккаунт, как в строке выше. |
| Провайдер отказывает в соединении, например `502 Too many connections` | Количество соединений в zurg выше, чем позволяет ваш тариф, или тот же логин использует другое приложение. Уменьшите `connections` в `config.yml` до значения, которое разрешает ваш тариф. |
| После копирования файла нет строки `Loaded NZB` | Файл лежит в подпапке, заканчивается на `.nzb.gz` или не в папке `nzbs` zurg. Перенесите его прямо в `nzbs`. |
| Релиз называется случайным набором букв и цифр | zurg называет релиз по имени его NZB-файла. Переименуйте `.nzb` в название релиза. Вкладка Usenet в DMM сохраняет файл сразу с правильным именем. |
| Воспроизведение тормозит или есть пустой кусок без звука | Части релиза пропали у вашего провайдера. zurg восстанавливает их, если в публикации есть файлы для восстановления. Второй провайдер решает большинство таких проблем: см. [второй новостной сервер](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex ничего не находит | Проверьте, что релиз лежит в папке `movies` или `shows` в zurg, затем нажмите **Scan Library Files** в Plex. |

Полная таблица находится в [Usenet с zurg](usenet.md#troubleshooting). Всё ещё не получается? Спросите на форуме **zurg-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [Получение помощи](../../guides/remote-help.md) написано, что приложить к вопросу.

## Вопросы {#questions}

### Нужен ли SABnzbd или NZBGet? {#do-i-need-sabnzbd-or-nzbget}

Нет. zurg воспроизводит релиз напрямую от вашего провайдера. Для Sonarr и Radarr zurg отвечает как сам SABnzbd.

### Сколько места на диске нужно? {#how-much-disk-does-it-need}

Совсем немного. zurg хранит небольшой кэш недавно прочитанных фрагментов, по умолчанию 512 МБ. Целые релизы он никогда не сохраняет.

### Нужен ли индексатор? {#do-i-need-an-indexer}

Для начала — нет. Вкладка **Usenet** в DMM находит NZB для любого фильма или сериала. Работает и любой собственный индексатор Newznab.

### Работает ли это в Jellyfin, Emby или Infuse? {#does-it-work-in-jellyfin-emby-or-infuse}

Да. Они читают одни и те же папки `movies` и `shows`. Если нужен только Jellyfin, [настройте плагин NZB zurg](usenet-jellyfin.md) без монтирования.

### Можно ли смотреть без сервера Plex? {#can-i-watch-it-without-a-plex-server}

Да, с rex. Каждое приложение Plex видит это как сервер Plex, а zurg передаёт ему вашу библиотеку Usenet. См. [Смотрите свою debrid-библиотеку в Plex на телевизоре](../../rex/debrid-plex-tv.md).
