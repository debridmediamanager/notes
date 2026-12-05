# Как смотреть свою debrid-библиотеку в Plex на телевизоре, если файлы не хранятся на сервере Plex? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

Используйте **rex**. Это медиасервер, который не хранит никаких файлов. Приложение Plex на вашем телевизоре, телефоне или компьютере видит rex как ещё один сервер Plex с постерами, сезонами и разделом «Продолжить просмотр». **Источник** сообщает rex, что есть в вашей библиотеке, и отдаёт каждый файл. Когда вы нажимаете «Играть», rex передаёт этот файл из источника потоком. Ничего не сохраняется на машине rex, и диск монтировать не нужно. rex бесплатен для личного использования.

Для библиотеки debrid источником обычно выступает **zurg**. Он читает вашу библиотеку Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud или Usenet и передаёт её в rex. Ночная сборка zurg, которая это делает, поставляется с [спонсорством DMM](../guides/sponsorship.md). zurg — лишь один из возможных источников: rex работает с [любым приложением, которое поддерживает его API ленты](any-source.md), а [rex-stremio](stremio.md) наполняет его из аддонов Stremio бесплатно.

![zurg регистрируется в rex и передаёт ему библиотеку. Приложения Plex воспроизводят через rex, который читает каждый файл из zurg](../assets/rex/how-it-fits.svg)

## Что понадобится {#what-you-need}

| Что понадобится | Зачем |
|---|---|
| Машина, которая всегда включена: Linux, macOS или 64-битная Windows | rex и zurg работают там. Ваш телевизор запускает только приложение Plex |
| 1 ГБ оперативной памяти | rex не хранит медиафайлы. Его библиотека лежит в одном файле базы данных `rex.db` |
| Аккаунт debrid или провайдер Usenet | Там лежат ваши фильмы и сериалы |
| [Спонсорство](https://gatekeeper.debridmediamanager.com/) | Для ночных сборок zurg. Сам rex ничего не стоит |
| Новый бесплатный аккаунт Plex, созданный только для rex | rex получает названия и постеры из Plex, когда он подключён к аккаунту. Открыть к нему доступ можно из этого же аккаунта для вашего собственного |
| Приложение Plex на телевизоре | rex проверяли в Plex для Apple TV. Приложения Plex для Android TV, Google TV, Roku и умных телевизоров пока не тестировались. См. [Какие приложения Plex работают?](faq.md#which-plex-apps-work) |

Нет компьютера? [rex для Android](android.md) запускает rex на приставке Android TV, Google TV или Fire TV бесплатно. Для спонсоров zurg+rex, сервер Plex на телефоне, также подключает вашу библиотеку debrid и Usenet к rex: см. [zurg+rex для Android](../zurg/guides/android.md).

## Как это настроить {#how-to-set-it-up}

[rex с zurg](with-zurg.md) проведёт вас через всё по шагам, с описанием того, что вы должны увидеть после каждого шага. Коротко:

1. **Установите zurg** и подключите к нему свой аккаунт debrid. [Шаг 1](with-zurg.md#step-1-install-zurg).
2. **Установите rex** на той же машине или на другой в вашей сети. [Шаг 2](with-zurg.md#step-2-install-rex).
3. **Добавьте rex в новый аккаунт Plex** и поделитесь им со своим. [Шаг 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Укажите zurg на rex** одной строкой в конфиге zurg, `rex_url`. zurg отправляет rex свою библиотеку и все изменения после этого. [Шаг 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Откройте приложение Plex на телевизоре.** rex будет в списке рядом с вашими другими серверами, с разделами **Movies** и **TV Shows**. [Шаг 5](with-zurg.md#step-5-watch-something).

Предпочитаете контейнеры на Linux? [Запуск rex в Docker](with-zurg.md#run-rex-in-docker) делает то же самое.

## Что вы должны увидеть {#what-you-should-see}

После шага 4 в логе rex видно, как подключается zurg и называется каждый тайтл:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` означает, что zurg ещё не прочитал данные этого файла. Он пришлёт их чуть позже. Большая библиотека заполняется несколько часов, и каждый тайтл появляется по мере поступления. Всё, что вы добавите в свой аккаунт debrid позже, из [DMM](../dmm/index.md) или откуда-либо ещё, появится автоматически.

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| Названия показывают имена файлов, и нет постеров | rex ещё не подключён к аккаунту Plex. Выполните [шаг 3](with-zurg.md#step-3-add-it-to-a-plex-account). Названия уже отправленных тайтлов появятся, как только заявка будет подтверждена. |
| В логе rex есть `held ... no media_info yet`, а библиотека пуста | zurg ещё читает вашу библиотеку. Подождите, пока он закончит. |
| В логе rex есть `waiting for a claim` | Выполните [шаг 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex никогда не пишет в лог `SOURCES zurg registered` | В zurg нет `rex_url`, в нём опечатка или zurg устарел. См. [шаг 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex не видно в приложении Plex на вашем телевизоре | Телевизор должен быть в той же домашней сети, что и rex, и войти в тот аккаунт, с которым rex расшарен. См. [шаг 5](with-zurg.md#step-5-watch-something). |

[Когда что-то идёт не так](with-zurg.md#when-something-is-wrong) на странице rex с zurg содержит полный список. Застряли? Спросите в форуме **rex-support** на [Discord](https://discord.com/invite/7u4YjMThXP). В [Получение помощи](../guides/remote-help.md) написано, что нужно указать.

## Вопросы {#questions}

### Нужен ли мне всё ещё Plex Media Server? {#do-i-still-need-plex-media-server}

Нет. Для этой библиотеки rex заменяет Plex Media Server. Вы можете оставить Plex Media Server для локальных файлов и запускать оба: см. [Переезд с Plex на rex](from-plex.md).

### Нужен ли rclone или смонтированный диск? {#do-i-need-rclone-or-a-mounted-drive}

Нет. rex читает каждый файл из zurg по вашей сети. Только Plex Media Server нужно подключить папку zurg.

### Нужен ли Plex Pass? {#do-i-need-plex-pass}

Нет. Воспроизведение вне дома и конвертация видео работают с бесплатными аккаунтами. См. [Нужен ли Plex Pass?](faq.md#do-i-need-plex-pass)

### Воспроизводит ли он 4K, HDR и Dolby Vision? {#does-it-play-4k-hdr-and-dolby-vision}

Да. rex отдаёт приложению файл как есть. Если телевизор не может его воспроизвести, rex конвертирует его, но только при условии, что настроен FFmpeg. См. [FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Работает ли он с Usenet? {#does-it-work-with-usenet}

Да, через zurg. Настройте zurg для Usenet по инструкции [Stream Usenet in Plex](../zurg/guides/usenet-plex.md) и подключите его к rex так же.

### Безопасно ли это для моего аккаунта Plex? {#is-it-safe-for-my-plex-account}

rex сделан не компанией Plex. Зарегистрируйте его на новом бесплатном аккаунте Plex и поделитесь им со своим, как сказано в шаге 3. См. [Есть ли риск для моего аккаунта Plex?](faq.md#is-my-plex-account-at-risk)
