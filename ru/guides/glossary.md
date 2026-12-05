# Что делает каждая часть {#what-each-piece-does}

Названия сами по себе не говорят, что каждая из них делает, поэтому вот по одной строке на каждую. Всё, что не отмечено **For sponsors**, бесплатно. Чтобы понять, какие из них вам нужны, используйте [Выберите вашу настройку](choose-your-setup.md).

## Три проекта {#the-three-projects}

| Название | Что делает |
|---|---|
| [DMM](https://debridmediamanager.com) (Debrid Media Manager) | Сайт для поиска релизов и добавления их в ваш аккаунт debrid. Также ищет по Usenet и Easynews |
| [zurg](../zurg/index.md) | Все аккаунты debrid и Usenet как одна библиотека. Plex, Jellyfin и Emby читают её как папку, Infuse и Kodi через WebDAV, а rex получает её напрямую. Актуальные сборки доступны только спонсорам |
| [rex](../rex/index.md) | Медиасервер для приложений Plex, у которого нет собственных файлов. zurg или дополнение сообщает ему, что есть в наличии. Бесплатно для личного использования |

## Просмотр прямо из DMM {#watching-straight-from-dmm}

Сервер для любого из них не нужен.

| Название | Что делает |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | Аддон для Stremio, который воспроизводит релизы из вашего аккаунта debrid или Easynews. Работает и в Nuvio |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | Просмотр, поиск и воспроизведение из вашего аккаунта debrid или Easynews прямо в Kodi |
| [DMM Mobile](https://debridmediamanager.com/mobile) | Приложение DMM: фильмы и сериалы из вашего аккаунта debrid можно смотреть на телефоне, планшете или ТВ на Android, а также на iPhone или iPad через AltStore или SideStore |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | Кнопка в DMM, которая открывает файл в вашем плеере, например VLC или Infuse |

## Подключаем rex {#feeding-rex}

| Name | What it does |
|---|---|
| [rex-stremio](../rex/stremio.md) | Превращает ваши аддоны Stremio в библиотеки rex, чтобы они воспроизводились в приложениях Plex |
| [rex addons](../rex/addons.md) | Небольшие программы, которые дают rex что-то для воспроизведения: домашние видео, музыку, IPTV или всё, что вы напишете сами |
| [rex-live-sports](../rex/live-tv.md) | Аддон rex, который добавляет каналы живого спорта и программу передач в Live TV приложений Plex |
| [rex-direct](../rex/any-source.md#rex-direct) | Даёт вашему rex собственный защищённый адрес, чтобы приложения Plex могли достучаться до него вне дома |
| [rex для Android](../rex/android.md) | rex и его аддоны на телефоне или ТВ-приставке на Android, без компьютера |
| [zurg+rex for Android](../zurg/guides/android.md) | Сервер Plex на вашем телефоне: zurg и rex вместе на одном устройстве Android, с вашей библиотекой debrid и Usenet. Для спонсоров |

## Внутри Jellyfin и Emby {#inside-jellyfin-and-emby}

| Название | Что делает |
|---|---|
| [Debrid plugins](https://debridmediamanager.com/jellyfin) (RD zurg, AD zurg, TB zurg, PM zurg, OC zurg, DL zurg) | Один плагин на каждого провайдера debrid: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud и Debrid-Link. Твоя библиотека debrid появляется в Jellyfin или [Emby](https://debridmediamanager.com/emby) без приложения zurg и без монтирования. Для спонсоров |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | Плагин для Jellyfin, который стримит NZB через твой собственный аккаунт Usenet. Для спонсоров |

## Добавляем тайтлы для вас {#adding-titles-for-you}

| Название | Что делает |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | Фетчер zurg: он берёт тайтлы из вашего списка Plex watchlist, списка желаемого или Seerr, ищет их через Torznab и Newznab DMM и отслеживает, пока каждый не появится. Для спонсоров |
| [Wanted](../zurg/guides/dmm-wanted.md) | Нажмите **Want** в DMM, и ваш zurg скачает его, включая новые серии. Для спонсоров |
| [Seerr через DMM](../dmm/seerr.md) | Запросы семьи в Seerr попадают в ваш список желаемого. Для спонсоров |
| [Torznab](https://debridmediamanager.com/torznab) и [Newznab](https://debridmediamanager.com/newznab) | DMM как индексатор для Sonarr, Radarr и Prowlarr. Для спонсоров |
| zurg как клиент загрузки | zurg отвечает Sonarr и Radarr как qBittorrent для [торрентов](../zurg/guides/sonarr-radarr-torrents.md) и как SABnzbd для [Usenet](../zurg/guides/sonarr-radarr.md), поэтому ничего из этого запускать не нужно. Для спонсоров |
| [Стриминговый аддон zurg для Stremio](../zurg/guides/stremio.md) | Ищет в Usenet, когда вы нажимаете play в Stremio, и стримит через zurg. Для спонсоров |
| [`__magic__`](../zurg/guides/magic.md) | Папка zurg, которую вы настраиваете сами или доверяете Sonarr и Radarr. Для спонсоров |

## Остальное в DMM {#the-rest-of-dmm}

| Название | Что делает |
|---|---|
| [Usenet tab](usenet-for-beginners.md#where-dmm-fits) | Отправляет релиз из Usenet в вашу библиотеку Real-Debrid, без аккаунта Usenet. Спонсоры идут первыми и получают больший дневной лимит |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | Кнопка на релизах, которые есть у вашего TorBox, но нет у Real-Debrid: она отправляет релиз из TorBox в Real-Debrid. Чтобы её увидеть, войдите в оба аккаунта |
| [Request board](https://debridmediamanager.com/requests) | Запросите релиз, которого нет в Real-Debrid. Другой пользователь DMM переносит его в вашу библиотеку. Выполните 10 запросов и получите 7 дней бонусов спонсора DMM |
| [Списки хешей](https://debridmediamanager.com/hashlists) | Делитесь списком релизов, чтобы другие могли добавить их в свои аккаунты |
| Расширение для браузера | Добавляет кнопки DMM на сайты с фильмами и сериалами и рядом с magnet-ссылками. Для [Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/) и [Safari](../dmm/safari.md) |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | Сайт спонсорства. Станьте спонсором там, привяжите свой взнос Patreon или GitHub Sponsors и получите свой ключ API DMM. [Что даёт спонсорство](sponsorship.md) |

## Слова, которые вы встретите в гайдах {#words-youll-see-in-the-guides}

| Слово | Что это значит |
|---|---|
| Release | Один экземпляр фильма, серии или сезона, как его опубликовал кто-то. У тайтла обычно много релизов в разном качестве |
| Debrid provider | Платный сервис, который скачивает для вас торренты и позволяет их стримить: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud, Debrid-Link |
| Cached | Провайдер уже имеет этот релиз, поэтому он сразу запускается |
| Usenet | Другое место, где берутся релизы. Используйте свой аккаунт Usenet, пусть это сделают TorBox Pro или Easynews, или попросите DMM отправить результат в Real-Debrid |
| Easynews | Платный сервис Usenet с собственным поиском, который воспроизводит файлы прямо через веб |
| NZB | Небольшой файл, который указывает, где находится релиз Usenet, так же как торрент-файл делает это для торрентов |
| News server | Место, где хранятся посты Usenet. Провайдер Usenet продаёт вам логин к такому серверу, а zurg читает из него релизы |
| Indexer | Поисковый сайт для релизов. Sonarr и Radarr используют его, чтобы что-то найти |
| Sonarr, Radarr и Prowlarr | Приложения, которые получают тайтлы за вас: Sonarr для сериалов, Radarr для фильмов. Prowlarr хранит их индексаторы в одном месте |
| Seerr | Сайт заявок для семьи и друзей. Overseerr и Jellyseerr работают так же |
| Stremio, Nuvio и Kodi | Приложения-медиаплееры. Аддоны дают им, что воспроизвести. Nuvio принимает аддоны Stremio |
| DMM API key | Ключ спонсора от gatekeeper. Вставляйте его туда, где этого просит гайд, и храните в секрете, как пароль |
| Nightly | Самая новая сборка zurg или rex, которая собирается каждую ночь. Ночные сборки zurg доступны спонсорам |
| WebDAV | Способ делиться файлами через веб. Infuse, Kodi и многие ТВ-плееры могут его открыть |
| Mount | Делает папку zurg похожей на локальный диск, чтобы Plex, Jellyfin или Emby могли её просканировать |
| rclone | Инструмент, который zurg использует для монтирования. Настройка zurg ставит его за вас |
| `.strm` | Небольшой файл, который содержит ссылку вместо видео, для плееров вроде Kodi |
| Source | Всё, что сообщает rex, что у него есть, и отдаёт файлы: zurg, rex-stremio или аддон |
| Claim | Привязка rex к аккаунту Plex, чтобы он мог показывать тайтлы и постеры, а приложения Plex могли его найти |
| Plex Media Server и приложения Plex | Сервер хранит вашу библиотеку. Приложения на телевизоре и телефоне её воспроизводят. rex заменяет сервер, а не приложения |

## Как части связаны между собой {#how-the-pieces-connect}

1. **Найти:** DMM ищет торренты и Usenet. Релиз вы добавляете сами, либо его добавляют за вас Wanted, Seerr, Sonarr и Radarr.
2. **Сохранить:** релиз хранится в вашем аккаунте debrid или у вашего провайдера Usenet. Ничего не скачивается на ваш компьютер.
3. **Играть без сервера:** DMM Cast, аддон для Kodi, DMM Mobile и DMM Watch воспроизводят его прямо оттуда.
4. **Или собрать библиотеку:** zurg превращает всё, что есть в ваших аккаунтах, в одну библиотеку. Plex, Jellyfin и Emby читают её как папку, а rex показывает её во всех приложениях Plex.
