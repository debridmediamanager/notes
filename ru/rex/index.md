# rex

[rex](https://rex.debridmediamanager.com/ru/) — это медиасервер для официальных приложений Plex. Источник сообщает rex, что есть в вашей библиотеке, а файлы отдаёт, когда вы нажимаете «воспроизвести». rex бесплатен для личного использования. Его [исходный код](https://github.com/debridmediamanager/rex) открыт по лицензии PolyForm Noncommercial.

Перед установкой [прочитайте FAQ](faq.md) или посмотрите, [как выглядит библиотека debrid в приложении Plex на вашем телевизоре](debrid-plex-tv.md).

## Выберите источник {#sources}

rex работает на Linux, macOS и Windows. Выберите руководство для источника, который поставляет вашу медиатеку.

- [Аддоны сообщества](community-addons.md) подключают IPTV-каналы, локальные файлы и веб-видео.
- [Ваше приложение](any-source.md) передаёт данные о медиатеке через feed API и отдаёт файлы по HTTP.
- [Аддоны Stremio](stremio.md) поставляют каталоги и потоки через rex-stremio.
- [zurg](with-zurg.md) поставляет медиатеку debrid или Usenet.

Используете Docker на Linux? В руководствах [Ваше приложение](any-source.md#run-rex-in-docker) и [zurg](with-zurg.md#run-rex-in-docker) есть примеры Compose.

## Запуск rex на Android {#run-rex-on-android}

- [rex для Android](android.md) запускает rex и его дополнения на телефоне, планшете или ТВ-приставке.
- [zurg+rex для Android и Google TV](../zurg/guides/android.md) подключает библиотеки debrid и Usenet для спонсоров.

## Перенос или расширение библиотеки {#move-or-expand-your-library}

- [Переход с Plex на rex](from-plex.md) и [перенос истории просмотров](import-watched.md)
- [Добавление прямого эфира ТВ и телегида](live-tv.md)
- [Добавление музыки для Plexamp и приложений Plex](music.md)
- [Создание коллекций и значков на постерах с Kometa](kometa.md)

## Общий доступ и воспроизведение {#share-and-play}

- [Поделитесь rex с семьёй и друзьями](sharing.md)
- [Позвольте приложениям скачивать напрямую у вашего провайдера](direct-download.md)

## Создание аддона {#build-an-addon}

[Узнайте, как работают дополнения rex](addons.md), а затем создайте дополнение на Python.

- [Руководство по домашним видео](addon-home-videos.md)
- [Руководство по музыке](addon-music.md)
- [Руководство по IPTV](addon-iptv.md)

[Добавьте субтитры, дополнительные материалы, главы, коллекции и плейлисты](addon-more.md) в своё дополнение.
