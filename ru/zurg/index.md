# zurg

zurg собирает ваши аккаунты debrid и библиотеку Usenet в одну виртуальную папку. Плеер читает видео по мере воспроизведения, поэтому фильму на 60 ГБ не нужно 60 ГБ места на локальном диске.

## Настройка {#setup}

[Выберите настройку](../guides/choose-your-setup.md), если вы решаете, где запускать zurg. В [руководстве по установке](setup/index.md) описаны установщики и то, что нужно для каждой платформы.

- **На компьютере** — [Linux](setup/linux.md), [macOS](setup/macos.md) или [Windows](setup/windows.md)
- **В контейнере** — [Docker на Linux](setup/docker.md) или [Unraid](setup/unraid.md)
- **На телефоне или ТВ** — [zurg+rex для Android и Google TV](guides/android.md)

## Провайдеры {#providers}

[Добавьте аккаунт](providers/index.md) во время настройки, в панели управления или в `config.yml`. Выберите сервис, для которого нужны учётные данные и параметры.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) или [Offcloud](providers/offcloud.md)
- **Usenet** — [свой новостной сервер](providers/usenet.md) или [хостируемый Usenet от TorBox](providers/torbox-nzb.md)

Про лимиты аккаунтов и встроенные новостные серверы читайте в разделах [лимиты TorBox](providers/torbox-limits.md), [новостной сервер TorBox](providers/torbox-news-server.md) и [новостной сервер ElfHosted](providers/elfhosted-news-server.md).

## Руководства {#guides}

[Просмотрите все руководства по zurg](guides/index.md) или выберите задачу.

- **Смотреть** через [Plex Media Server](guides/plex.md), [приложения rex и Plex](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) или [Stremio](guides/stremio.md).
- **Автоматизировать запросы** с помощью [Sonarr и Radarr](guides/index.md#automation), [списка желаемого DMM](guides/dmm-wanted.md) или [Seerr](guides/acquisition.md).
- **Упорядочивать файлы** в [`__magic__`](guides/magic.md) или [переименовать релиз](guides/renaming.md).

## Миграция {#migrating}

[Сравните медиасерверы](compare.md) или [спланируйте переход на zurg](migrate/index.md). Перед переключением проверьте, что происходит с путями к файлам, историей просмотров и пользовательскими постерами.

## Справочник {#reference}

[Справочник zurg](reference/index.md) охватывает [настройку](reference/config.md), [команды](reference/cli.md), [теги](reference/tags.md), [MCP-сервер](reference/mcp.md), [исходящую идентификацию](reference/outbound-identity.md) и [журнал изменений](reference/changelog.md).

| Адрес библиотеки | Для чего использовать |
|---|---|
| `/dav/` | WebDAV-клиенты и монтирования rclone |
| `/http/` | Просмотр библиотеки в веб-браузере |
| `/infuse/` | WebDAV для Infuse |
| `/strm/` | Подписанные URL внутри файлов `.strm` |

## Внутреннее устройство {#internals}

[Изучить внутреннее устройство zurg](internals/index.md) — архитектура, замеры производительности, клиентские протоколы и тесты.

[Скачать zurg](https://zurg.debridmediamanager.com/ru/download.html) · [Поддержать проект](https://gatekeeper.debridmediamanager.com/) · [Получить помощь](../guides/remote-help.md)
