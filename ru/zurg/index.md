# zurg

zurg объединяет ваши аккаунты debrid и библиотеку Usenet в одну виртуальную папку. Локально видео не хранится. Ничего не загружается, пока плеер не запросит файл. Ремукс на 60 ГБ не занимает на локальном диске 60 ГБ.

Четыре способа доступа к одной и той же библиотеке:

| Эндпоинт | Для чего |
|---|---|
| `/dav/` | WebDAV, который монтирует rclone |
| `/http/` | HTML-браузер директорий |
| `/infuse/` | Вариант WebDAV с учётом особенностей Infuse |
| `/strm/` | Подписанные URL внутри файлов `.strm`, для плееров, которым нужен URL, а не монтирование |

[Сравнение zurg с Decypharr, NzbDav, AltMount и Warpbox](compare.md) по восстановлению, скорости чтения Usenet и поддержке провайдеров.

## Настройка {#setup}

[Выберите конфигурацию](../guides/choose-your-setup.md) сравнивает воспроизведение, провайдеров и получение контента. Когда вы выбрали подход, установите zurg на свой хост.

- [Linux](setup/linux.md) — FUSE 3 и автозапуск через systemd
- [Docker](setup/docker.md) — хост Linux с монтированием, видимым с хоста
- [macOS](setup/macos.md) — macFUSE и автозапуск через launchd
- [Windows](setup/windows.md) — WinFsp и задача с буквой диска

## Провайдеры {#providers}

Подключите zurg к аккаунту. На каждой странице описаны учётные данные и запись в `config.yml`. В примерах используется Docker. Установка из бинарного файла использует ту же запись в конфиге. Команды см. в разделе [Настройка](setup/index.md).

| Страница | Чем она отличается |
|---|---|
| [Real-Debrid](providers/realdebrid.md) | Выбор отдельных файлов, `__downloads__`, выбор CDN-хоста, отдельный токен для `.strm` |
| [TorBox](providers/torbox.md) | Один запрос на обновление библиотеки и ограничение по активным слотам, а не по скорости |
| [AllDebrid](providers/alldebrid.md) | Списки файлов приходят с отдельного эндпоинта, поэтому первое сканирование заполняется постепенно |
| [Premiumize](providers/premiumize.md) | Завершённые загрузки и файлы в облаке, которые остались, с сохранёнными папками |
| [Debrid-Link](providers/debridlink.md) | Список seedbox содержит все файлы, и проверки кэша нет |
| [Offcloud](providers/offcloud.md) | Размеры проверяются на сервере доставки, пути к папкам берутся из кэшированных метаданных |
| [Usenet](providers/usenet.md) | Тип `nzb` как запись провайдера. Токена нет, вместо него каталог наблюдения |
| [Лимиты TorBox](providers/torbox-limits.md) | Измеренные цифры, на которых основано ограничение TorBox, и то, как zurg подстраивается под них |
| [Новостной сервер TorBox](providers/torbox-news-server.md) · [Новостной сервер ElfHosted](providers/elfhosted-news-server.md) | Как устроены встроенные аккаунты Usenet на уровне протокола |

[Общая страница](providers/index.md) описывает три способа добавить аккаунт в Docker и правила, которые проверяет загрузчик конфига.

## Руководства {#guides}

Работа с библиотекой.

- [Usenet](guides/usenet.md) — бэкенд `nzb` от начала до конца: новостные аккаунты, NZB, монтирование, Plex
- [Sonarr & Radarr для Usenet](guides/sonarr-radarr.md) — *arr-сервисы ищут, а zurg отвечает как SABnzbd, поэтому импорт — это переименование, а не загрузка
- [Sonarr & Radarr для торрентов](guides/sonarr-radarr-torrents.md) — то же самое, только zurg отвечает как qBittorrent; Prowlarr тоже
- [zurg ищет для Sonarr & Radarr](guides/sonarr-radarr-fetch.md). Radarr и Sonarr ведут список, а zurg находит и размещает релиз. Ни индексаторов, ни клиента загрузки в них не нужно.
- [`__magic__`](guides/magic.md) — единственная папка, структура которой сохраняется, поэтому вы сами её и упорядочиваете: ваша библиотека раскладывается по названиям для Kodi и Plex
- [Переименование](guides/renaming.md) — переименуйте релиз или файл в любом месте библиотеки. Перемещение отклоняется, и на странице написано почему
- [Plex](guides/plex.md) — что zurg делает с токеном Plex, а чего намеренно не делает
- [Jellyfin](guides/jellyfin.md) — то же самое, но для Jellyfin
- [rex с zurg](../rex/with-zurg.md) — медиасервер для приложений Plex, который не владеет файлами; его наполняет zurg из вашего аккаунта debrid. Подробнее в [rex](../rex/index.md)
- [Дополнение Stremio](guides/stremio.md) — Stremio ищет по вашим индексаторам и воспроизводит напрямую из бэкенда Usenet
- [Watchlist и Seerr](guides/acquisition.md) получают то, что вы запросили, через ваши индексаторы
- [Список желаемого в Plex](guides/plex-watchlist.md) — это сторона Plex для этого
- [Список желаемого в DMM](guides/dmm-wanted.md) получает то, что вы нажали Want в DMM, без дополнительной настройки
- [Локальные библиотеки](guides/local-libraries.md) воспроизводит общий список релизов через ваш аккаунт
- [Android и Google TV](guides/android.md) запускают всю библиотеку на телефоне или ТВ-приставке

## Миграция {#migrating}

Перенесите существующую библиотеку на zurg без повторной загрузки и повторного сканирования.

- [Из AltMount](migrate/altmount.md)
- [Из decypharr](migrate/decypharr.md)
- [Из InfiniDysk](migrate/infinidysk.md)
- [Из nzbdav](migrate/nzbdav.md)
- [Из streamnzb](migrate/streamnzb.md)

## Справочник {#reference}

- [Конфигурация](reference/config.md) — каждая опция в `config.yml`
- [Командная строка](reference/cli.md) перечисляет каждую команду и флаг, которые принимает бинарник
- [Исходящая идентификация](reference/outbound-identity.md) рассказывает, что zurg сообщает о себе сервисам, к которым обращается
- [MCP-сервер](reference/mcp.md) позволяет ИИ-агенту управлять zurg через Model Context Protocol
- [Теги](reference/tags.md) — что присваивается торренту и зачем
- [Журнал изменений](reference/changelog.md) — что и когда изменилось

## Внутреннее устройство {#internals}

Как устроен zurg, что на нём измеряли и заметки по проектным решениям в сложных местах.

- [Архитектура](internals/architecture.md) — общая структура и инварианты, которые легко сломать
- [Базовая настройка Debrid](internals/debrid-baseline.md) — во что обходится zurg и насколько он быстрый на RD, AD и TorBox
- [Жизненный цикл торрента](internals/torrent-lifecycle.md) — что каждый аккаунт реально сообщает во время загрузки, замерено вживую
- [Контракт клиента SABnzbd](internals/sabnzbd-client-contract.md) — точный формат ответов, который ожидают Sonarr и Radarr
- [Очистка корзины Plex](internals/plex-trash-sweep.md) · [Регресс таймаута стрима](internals/stream-timeout-regression.md) · [Интерфейс настройки каталога](internals/uiux.md)
- [E2E-тестирование](internals/e2e-test.md) · [Заметки по Real-Debrid API](internals/realdebrid-behavior.md)
- [Контракт клиента qBittorrent](internals/qbittorrent-client-contract.md) · [Постоянные кэши](internals/persistent-caches.md)
- [Именование](internals/naming.md) · [Отказ rclone move](internals/rclone-move-refusal.md)

---

zurg распространяется спонсорам: [GitHub Releases](https://github.com/debridmediamanager/zurg/releases)
· [Спонсировать](https://gatekeeper.debridmediamanager.com/) · [Discord](https://discord.com/invite/7u4YjMThXP)
