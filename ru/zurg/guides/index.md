# гайды по zurg {#guides}

Новичок в zurg? Сначала [установите его на свой хост](../setup/index.md) и [добавьте провайдера](../providers/index.md).

## Настройка библиотеки {#set-up-the-library}

- [Подключите Real-Debrid как диск](mount-real-debrid.md)
- [Подключите аккаунт Usenet и добавьте NZB](usenet.md)
- [Запустите zurg, Plex и rex с помощью Docker Compose](docker-compose.md)
- [Запустите zurg+rex на Android и Google TV](android.md)

## Подключение плеера {#connect-a-player}

- **Plex** — [Real-Debrid в Plex](../../guides/real-debrid-plex.md), [Usenet в Plex](usenet-plex.md), [Настройки Plex и сканирование](plex.md) или [rex с zurg](../../rex/with-zurg.md)
- **Jellyfin и Emby** — [TorBox в Jellyfin](torbox-jellyfin.md), [Usenet в Jellyfin](usenet-jellyfin.md), [Настройки Jellyfin](jellyfin.md) или [Отчёты о сканировании библиотеки Jellyfin и Emby](library-scan-report.md)
- **Stremio** — [Поиск по Usenet с дополнением zurg](stremio.md)

## Автоматизация поиска и импорта {#automation}

- **Поиск в Sonarr и Radarr.** Настройте zurg как клиент загрузки для [торрентов](sonarr-radarr-torrents.md) или [Usenet](sonarr-radarr.md). [Добавьте DMM как индексатор](../../dmm/sonarr-radarr-indexer.md) или [подпишитесь на список](import-lists.md).
- **Поиск в zurg.** [Позвольте zurg находить релизы](sonarr-radarr-fetch.md) для тайтлов, которые вы отслеживаете в Sonarr и Radarr.
- [Настройте Whisparr](whisparr.md)
- [Устраните зависание импорта в Sonarr](../../guides/sonarr-stuck-importing.md)

## Отслеживание списков просмотра и запросов {#follow-watchlists-and-requests}

- [Загрузить список желаемого из DMM](dmm-wanted.md)
- [Подключить ваш список просмотра Plex](plex-watchlist.md)
- [Использовать свои индексаторы для списков просмотра и Seerr](acquisition.md) или [отправлять запросы Seerr в DMM](../../dmm/seerr.md)

## Организация файлов и субтитров {#organize-files-and-subtitles}

- [Упорядочить файлы в `__magic__`](magic.md)
- [Переименовать релиз или файл](renaming.md)
- [Экспортировать и импортировать локальные библиотеки](local-libraries.md)
- [Добавить субтитры с помощью Bazarr](subtitles.md)
