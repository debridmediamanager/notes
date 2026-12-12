# Какой индексатор использовать в Sonarr и Radarr для debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Используйте **DMM как индексатор**, а **zurg как клиент загрузки**. DMM ищет релизы. zurg получает запрос на загрузку, добавляет его в вашего провайдера и делает файлы доступными для импорта. Обе функции требуют [спонсорства](../guides/sponsorship.md).

Например, поиск в Radarr с `/rd/cached` возвращает релизы, которые DMM отметил как закэшированные на Real-Debrid. С `/rd` вы также увидите незакэшированные релизы. Попадание в кэш отражает то, что DMM знает на момент поиска. Провайдер всё равно должен принять запрос на загрузку.

## Какой фид {#which-feed}

Каждый канал — это URL. Вставьте тот, что относится к вашему сервису, в Sonarr, Radarr или Prowlarr:

| Ваш сервис | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Каналы Real-Debrid, AllDebrid и Debrid-Link берутся из собственных записей DMM. Для TorBox, Premiumize и Offcloud сначала нужно привязать ключ вашего сервиса: на странице [Torznab](https://debridmediamanager.com/torznab) в DMM нажмите **Link a provider key**.

У каждого кэшированного релиза указано **100 seeders**. Уберите `/cached` из URL, и вы получите все релизы, которые знает DMM, сначала кэшированные. Некэшированный релиз сначала загрузится на ваш debrid-сервис и только потом начнёт воспроизводиться. На странице [Torznab](https://debridmediamanager.com/torznab) в DMM есть и другие комбинации.

## Что понадобится {#what-you-need}

- **Спонсорство.** Станьте спонсором на [gatekeeper](https://gatekeeper.debridmediamanager.com/). Это даст вам API-ключ DMM. Тот же 64-символьный ключ работает для Torznab и Newznab.
- **zurg как клиент загрузки.** zurg отвечает Sonarr и Radarr как qBittorrent для торрентов и как SABnzbd для Usenet. Оба режима есть в ночных сборках zurg, которые входят в то же спонсорство.

## Добавьте фид в Sonarr или Radarr {#add-the-feed-to-sonarr-or-radarr}

1. В Sonarr или Radarr откройте **Settings**, затем **Indexers**, и нажмите **+**.
2. Выберите **Torznab**.
3. Заполните:
   - **Name**: `DMM`
   - **URL**: лента для вашего сервиса из таблицы выше
   - **API Path**: `/api`
   - **API Key**: ваш API-ключ DMM
4. Нажмите **Test**. Зелёная галочка означает, что DMM ответил. Нажмите **Save**.

Для Usenet на шаге 2 выберите **Newznab** и используйте `https://debridmediamanager.com/api/newznab` в качестве URL. Остальное так же.

**Используете Prowlarr?** [Добавьте ленту и подключите каждое приложение](prowlarr.md). Как только синхронизация пройдёт, проверьте запись в Sonarr и Radarr. [Сравните полную и кэшированную ленты](torznab-comparison.md), если некоторых результатов не хватает.

## Добавьте zurg как клиент загрузки {#add-zurg-as-the-download-client}

Индексатор находит релизы. zurg помещает их в ваш аккаунт debrid и позволяет Sonarr и Radarr импортировать их без копирования.

- Торренты: [Sonarr и Radarr с торрентами](../zurg/guides/sonarr-radarr-torrents.md). zurg отвечает как qBittorrent.
- Usenet: [Sonarr и Radarr для Usenet](../zurg/guides/sonarr-radarr.md). zurg отвечает как SABnzbd.

Когда оба варианта настроены, релиз из ленты Real-Debrid появился в библиотеке Radarr через 10 секунд после отправки.

## Где остановился запрос? {#where-did-the-request-stop}

1. **Поиск.** Проверьте историю индексатора в приложении, которое отправило запрос. Код `429` в Torznab от DMM означает, что достигнут лимит запросов. [Лимиты Torznab](https://debridmediamanager.com/torznab) обычно позволяют 20 поисков в минуту на одно спонсорство. Ключ, который используют Sonarr и Radarr, имеет один общий бюджет. Приостановите повторные поиски и дайте окну времени сбрасываться, прежде чем повторять запрос по одному названию.
2. **Кэш.** Если поиск прошёл успешно, но результатов нет, сравните один и тот же тайтл с `/cached` и без него. Если результат есть только в общей выдаче, значит, фильтр кэша его исключил. Если пусто в обоих случаях, проверьте название, провайдера и другие фильтры.
3. **Захват.** Если релиз найден, но клиент его отверг, сравните историю загрузок клиента и журнал zurg на момент запроса. Прежде чем менять настройки индексатора, определите, какой сервис сообщил об ошибке.
4. **Импорт.** Если загрузка в клиенте завершилась, посмотрите путь, указанный в очереди Sonarr или Radarr. Процессу импорта нужно видеть этот путь и иметь доступ на чтение. В Docker проверьте путь внутри контейнера, который выполняет импорт. Если Sonarr показывает [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md), сравните оба пути. См. [руководство по импорту торрентов](../zurg/guides/sonarr-radarr-torrents.md).

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| **Test** выдаёт `Invalid API Key` | Ключ API для DMM неверный или обрезан. Скопируйте его заново со страницы DMM [Torznab](https://debridmediamanager.com/torznab) или с [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM также не принимает ключ, если срок вашего спонсорства истёк. Продлите его на gatekeeper. |
| `Invalid API Key` на ленте TorBox, Premiumize или Offcloud, хотя ключ работает для остальных | Ваш ключ для этого сервиса не привязан. DMM отвечает `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Привяжите его в разделе **Link a provider key** на странице [Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | URL заканчивается на `/api`. Sonarr и Radarr сами добавляют **API Path**. Уберите `/api` из URL. |

Всё ещё не получается? Задайте вопрос на форуме **dmm-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [разделе о получении помощи](../guides/remote-help.md) написано, что нужно указать.

## Вопросы {#questions}

### Нужен ли мне Prowlarr? {#do-i-need-prowlarr}

Нет. Добавляйте фид сразу в Sonarr и Radarr. Prowlarr только избавляет от необходимости вводить его дважды.

### Нужны ли мне другие индексаторы? {#do-i-need-other-indexers}

Пока не будем, но позже вы сможете добавить собственные торрент-индексаторы рядом с DMM. Релиз из них пойдёт через zurg так же, как и остальные.

### Работает ли с этим Seerr? {#does-seerr-work-with-this}

Да. Seerr, Overseerr и Jellyseerr также могут использовать DMM вместо Sonarr и Radarr. См. [Seerr через DMM](seerr.md).

### Есть ли бесплатный индексатор от DMM? {#is-there-a-free-indexer-from-dmm}

Фиды доступны как бонус для спонсоров. Без него ищите релизы прямо на [DMM](https://debridmediamanager.com) и добавляйте их в свой аккаунт debrid оттуда. Если вы используете Real-Debrid, бесплатная публичная сборка zurg затем [монтирует их как диск](../zurg/guides/mount-real-debrid.md) для Plex.
