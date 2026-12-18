# Руководства по задачам {#guides}

[Плееры](#players) · [Автоматизация](#automation) · [Миграция](#migration) · [Помощь](#help)

## С чего начать {#general}

- [Выберите вариант настройки](choose-your-setup.md) в зависимости от вашего плеера и аккаунтов
- [Что делает каждая часть](glossary.md) простыми словами
- [Usenet для начинающих](usenet-for-beginners.md): там объясняется, что такое провайдеры, индексаторы и NZB
- [Найдите свой API-токен Real-Debrid](real-debrid-api-token.md) и разберитесь с ошибками входа
- [Посмотрите, что входит в спонсорскую поддержку](sponsorship.md)

## Поиск и обмен релизами в DMM {#dmm}

- [Войдите, найдите релиз и добавьте его](../dmm/index.md)
- [Использование TorBox в DMM](../dmm/torbox.md)
- [Публикация и импорт хеш-списков](../dmm/hashlists.md)
- [Использование DMM Mobile на Android и Fire TV](../dmm/android.md)
- [Добавление кнопок DMM в Safari](../dmm/safari.md)

## Настройка библиотеки с zurg {#zurg}

- [Установите zurg](../zurg/setup/index.md) на [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) или [Windows](../zurg/setup/windows.md)
- [Добавьте провайдера](../zurg/providers/index.md) или [настройте Usenet](../zurg/guides/usenet.md)
- [Подключите Real-Debrid как диск](../zurg/guides/mount-real-debrid.md)
- [Запустите zurg, Plex Media Server и rex с помощью Docker Compose](../zurg/guides/docker-compose.md)
- [Используйте Raspberry Pi как хост, а NVIDIA Shield как плеер](raspberry-pi-shield.md)

## Просмотр в плеере {#players}

### Plex

- **С Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) или [настройки Plex и сканирование](../zurg/guides/plex.md)
- **С rex** — [Смотрите свою debrid-библиотеку в приложении Plex на телевизоре](../rex/debrid-plex-tv.md)

### Jellyfin и Emby {#jellyfin-and-emby}

- [TorBox в Jellyfin](../zurg/guides/torbox-jellyfin.md) или [Usenet в Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Настройки Jellyfin](../zurg/guides/jellyfin.md) и [отчёты о сканировании библиотек Jellyfin и Emby](../zurg/guides/library-scan-report.md)

### Stremio

- [Передать релиз из DMM](../dmm/stremio.md) или [используйте DMM Cast вместе с Debridio](debridio-to-dmm-cast.md)
- [Ищите в Usenet через аддон zurg для Stremio](../zurg/guides/stremio.md)

## Запуск rex для приложений Plex {#rex}

- [Прочитайте FAQ по rex](../rex/faq.md) перед установкой
- [Изучите аддоны сообщества для IPTV, локальных медиа и веб-видео](../rex/community-addons.md)
- Подключите [своё приложение](../rex/any-source.md), [аддоны Stremio](../rex/stremio.md) или [zurg](../rex/with-zurg.md)
- Запустите [rex для Android](../rex/android.md) или [zurg+rex для Android и Google TV](../zurg/guides/android.md)
- Добавьте [ТВ в прямом эфире](../rex/live-tv.md) или [музыку](../rex/music.md)
- [Поделитесь rex](../rex/sharing.md) или [разрешите приложениям загружать напрямую у вашего провайдера](../rex/direct-download.md)

## Автоматизация поиска и запросов {#automation}

### Индексаторы и клиенты загрузки {#indexers-and-download-clients}

- [Добавьте DMM как индексатор](../dmm/sonarr-radarr-indexer.md), [фильтруйте кешированные результаты в Prowlarr](../dmm/prowlarr.md) или [сравните ленты Torznab](../dmm/torznab-comparison.md)
- Используйте zurg как клиент загрузки для [торрентов](../zurg/guides/sonarr-radarr-torrents.md) или [Usenet](../zurg/guides/sonarr-radarr.md)
- [Позвольте zurg искать для Sonarr и Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Подключайте списки в Sonarr и Radarr](../zurg/guides/import-lists.md)
- [Настройте Whisparr](../zurg/guides/whisparr.md)

### Списки отслеживания и запросы {#watchlists-and-requests}

- [Использовать список желаемого DMM](../zurg/guides/dmm-wanted.md) или [отправлять запросы Seerr в DMM](../dmm/seerr.md)
- [Подключить ваш список просмотра Plex](../zurg/guides/plex-watchlist.md) или [использовать собственные индексаторы с Seerr и zurg](../zurg/guides/acquisition.md)

## Организация библиотеки {#organize-your-library}

- [Организация файлов в `__magic__`](../zurg/guides/magic.md) или [переименование файлов и релизов](../zurg/guides/renaming.md)
- [Экспорт и импорт локальных debrid-библиотек](../zurg/guides/local-libraries.md)
- [Добавление субтитров через Bazarr](../zurg/guides/subtitles.md) или [создание коллекций с Kometa и rex](../rex/kometa.md)

## Сравнение инструментов и перенос библиотеки {#migration}

- [Сравните zurg с другими серверами](../zurg/compare.md) или [сравните альтернативы NZBDav для Plex](nzbdav-alternatives.md)
- [Перейдите с plex_debrid](plex-debrid-migration.md)
- [Спланируйте переход на zurg](../zurg/migrate/index.md) перед тем, как отказаться от [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) или [streamnzb](../zurg/migrate/streamnzb.md)
- [Перейдите с Plex на rex](../rex/from-plex.md) и [перенесите историю просмотров](../rex/import-watched.md)

## Создание аддона для rex {#build-a-rex-addon}

- [Узнайте, как работают дополнения](../rex/addons.md)
- Следуйте руководству по [домашним видео](../rex/addon-home-videos.md), [музыке](../rex/addon-music.md) или [IPTV](../rex/addon-iptv.md)
- [Добавляйте субтитры, главы и плейлисты](../rex/addon-more.md)

## Устранение неполадок и помощь {#help}

- [Stremio пишет «Torrent is being downloaded to debrid»](torrent-being-downloaded-to-debrid.md)
- [Sonarr пишет «Downloaded - Waiting to Import»](sonarr-stuck-importing.md)
- [Получить помощь по DMM, zurg или rex](remote-help.md)
