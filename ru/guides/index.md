# Руководства {#guides}

Каждое руководство на этом сайте, по проектам.

## Общее {#general}

- [Переход с plex_debrid](plex-debrid-migration.md) и проверка второй библиотеки перед переключением
- [Raspberry Pi и NVIDIA Shield](raspberry-pi-shield.md): Pi как хост и Shield как плеер
- [Альтернативы NZBDav для Plex](nzbdav-alternatives.md) с замеренными первым чтением и перемоткой
- [Sonarr ждёт импорта](sonarr-stuck-importing.md): пути в Docker и предупреждение Sample
- [Выберите настройку](choose-your-setup.md): карты маршрутов и когда использовать DMM, zurg, rex, Kodi, Stremio, Nuvio или плагины Jellyfin/Emby
- [Что делает каждая часть](glossary.md): одна строка на каждую часть DMM, zurg и rex и на термины из руководств
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): что означает зелёный экран в Stremio и что делать
- [Ваш API-токен Real-Debrid](real-debrid-api-token.md): где его взять, куда его вводят DMM и zurg, и что значат `bad_token` и другие ошибки
- [Usenet для новичков](usenet-for-beginners.md): провайдер, индексатор и NZB, что нужно купить и как в этом участвуют zurg и DMM
- [Библиотека Real-Debrid в Plex](real-debrid-plex.md): папки `movies` и `shows` от zurg в Plex Media Server для каждой системы и типичные проблемы
- [Смонтируйте Real-Debrid как диск](../zurg/guides/mount-real-debrid.md): бесплатно с публичной сборкой zurg, на Linux, Windows и в Docker
- [TorBox с Jellyfin](../zurg/guides/torbox-jellyfin.md): папка от zurg или плагин TB zurg
- [Стриминг Usenet в Plex](../zurg/guides/usenet-plex.md): zurg читает каждый релиз у вашего провайдера, а Plex его воспроизводит
- [Стриминг Usenet в Jellyfin](../zurg/guides/usenet-jellyfin.md) с плагином NZB или общим монтированием
- [Библиотека debrid в Plex на вашем ТВ](../rex/debrid-plex-tv.md): rex, без Plex-сервера, который хранит файлы
- [Индексатор для Sonarr и Radarr](../dmm/sonarr-radarr-indexer.md): ленты Torznab и Newznab от DMM с zurg в качестве клиента загрузки
- [Получение помощи](remote-help.md) по zurg и rex: где спросить, что указать, и удалённая помощь для спонсоров
- [Что даёт спонсорство](sponsorship.md): все преимущества и где их настроить, или как заработать преимущества DMM на доске запросов

## DMM

- [Кэшированные результаты в Prowlarr](../dmm/prowlarr.md) с Sonarr и Radarr
- [Сравнение лент Torznab](../dmm/torznab-comparison.md) на примере четырёх открытых фильмов
- [Что такое DMM и как им пользоваться](../dmm/index.md): вход, поиск, кнопки у релиза и ваша библиотека
- [DMM Mobile для Android](../dmm/android.md) для телефонов, планшетов, Android TV и Fire TV
- [DMM в Stremio](../dmm/stremio.md): смотрите в Stremio с дополнением DMM Cast и узнайте, что делать, если что-то пошло не так
- [Попробуйте DMM Cast вместе с Debridio](debridio-to-dmm-cast.md), чтобы выбирать конкретный релиз в Stremio и при этом сохранить ваше дополнение для поиска контента.
- [Хеш-списки](../dmm/hashlists.md): находите общие списки, добавляйте их в свою библиотеку debrid и делитесь своими
- [TorBox в DMM](../dmm/torbox.md): вход, что даёт каждый тариф, Instant TB, Cast и отправка релизов Usenet в TorBox Pro
- [Кнопки DMM в Safari](../dmm/safari.md): расширение для браузера как пользовательский скрипт на Mac, iPhone и iPad
- [Seerr через DMM](../dmm/seerr.md)
- [Индексатор для Sonarr и Radarr](../dmm/sonarr-radarr-indexer.md): ленты Torznab и Newznab от DMM
- [Список желаемого в DMM](../zurg/guides/dmm-wanted.md): zurg загружает то, что вы отметили кнопкой **Want**

## zurg

- [Монтирование Real-Debrid на Unraid](../zurg/setup/unraid.md) с публичным шаблоном zurg и примонтированным в контейнер медиа только для чтения
- [Монтирование Real-Debrid как диска](../zurg/guides/mount-real-debrid.md)
- [TorBox с Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [Стриминг Usenet в Plex](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr и Radarr для Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr и Radarr для торрентов](../zurg/guides/sonarr-radarr-torrents.md)
- [Списки в Sonarr и Radarr](../zurg/guides/import-lists.md)
- [Поиск zurg для Sonarr и Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Субтитры с Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_magic\_\_](../zurg/guides/magic.md)
- [Переименование](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Один файл Docker Compose](../zurg/guides/docker-compose.md): zurg, Plex Media Server и rex на одной Linux-машине
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Отчёт о сканировании библиотеки Jellyfin и Emby](../zurg/guides/library-scan-report.md)
- [Аддон Stremio](../zurg/guides/stremio.md)
- [Список просмотра и Seerr](../zurg/guides/acquisition.md)
- [Список просмотра Plex](../zurg/guides/plex-watchlist.md)
- [Список желаемого DMM](../zurg/guides/dmm-wanted.md)
- [Локальные библиотеки](../zurg/guides/local-libraries.md)
- [Android и Google TV](../zurg/guides/android.md)
- [Миграция с другого инструмента](../zurg/migrate/index.md)

## rex

- [Вопросы о rex](../rex/faq.md): перед установкой
- [rex с вашим приложением](../rex/any-source.md)
- [rex с вашими аддонами Stremio](../rex/stremio.md)
- [rex с zurg](../rex/with-zurg.md)
- [Библиотека debrid в Plex на телевизоре](../rex/debrid-plex-tv.md): rex без сервера Plex, на котором лежат файлы
- [rex для Android](../rex/android.md): бесплатно. Для спонсоров [zurg+rex](../zurg/guides/android.md), сервер Plex на телефоне, также подключает вашу библиотеку debrid и Usenet к rex
- [Live TV с rex](../rex/live-tv.md)
- [Музыка с rex](../rex/music.md)
- [Переход с Plex на rex](../rex/from-plex.md)
- [Поделитесь rex с семьёй и друзьями](../rex/sharing.md)
- [Создание аддонов для rex](../rex/addons.md)
  - [Руководство: аддон для домашних видео](../rex/addon-home-videos.md)
  - [Руководство: аддон для музыки](../rex/addon-music.md)
  - [Руководство: аддон для IPTV](../rex/addon-iptv.md)
  - [Больше возможностей вашего аддона](../rex/addon-more.md)
- [Перенос истории просмотров](../rex/import-watched.md)
- [Kometa с rex](../rex/kometa.md)
- [Приложения скачивают у вашего провайдера](../rex/direct-download.md)
