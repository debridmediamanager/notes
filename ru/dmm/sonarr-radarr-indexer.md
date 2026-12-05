# Какой индексатор использовать в Sonarr и Radarr для debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Используйте **Torznab-фид DMM** вместе с **zurg** в качестве клиента загрузки. Фид показывает релизы, которые уже есть в кэше вашего debrid-сервиса. Sonarr или Radarr выбирает один из них, а zurg добавляет его в ваш аккаунт debrid. Через несколько секунд эпизод или фильм импортируется. Ничего не скачивается, и захват никогда не ждёт торрент без сидов. Для Usenet тот же самый процесс обеспечивает **Newznab-фид** DMM. Оба фида доступны [спонсорам DMM](../guides/sponsorship.md) и требуют ваш API-ключ DMM.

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
   - **URL**: адрес ленты для вашего сервиса из таблицы выше
   - **API Path**: `/api`
   - **API Key**: ваш API-ключ DMM
4. Нажмите **Test**. Зелёная галочка означает, что DMM ответил. Нажмите **Save**.

Для Usenet на шаге 2 выберите **Newznab** и используйте `https://debridmediamanager.com/api/newznab` как URL. Остальное так же.

**Используете Prowlarr?** Откройте **Indexers**, нажмите **Add Indexer** и выберите **Generic Torznab**. Заполните **Url**, **API Path** и **API Key** так же, нажмите **Test** и сохраните. Дальше Prowlarr сам передаёт ленту в Sonarr и Radarr.

## Добавьте zurg как клиент загрузки {#add-zurg-as-the-download-client}

Индексатор находит релизы. zurg помещает их в ваш аккаунт debrid и позволяет Sonarr и Radarr импортировать их без копирования.

- Торренты: [Sonarr и Radarr с торрентами](../zurg/guides/sonarr-radarr-torrents.md). zurg отвечает как qBittorrent.
- Usenet: [Sonarr и Radarr для Usenet](../zurg/guides/sonarr-radarr.md). zurg отвечает как SABnzbd.

Когда оба варианта настроены, релиз из ленты Real-Debrid появился в библиотеке Radarr через 10 секунд после отправки.

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| **Test** пишет `Invalid API Key` | Ключ DMM API неверный или обрезан. Скопируйте его заново со [страницы Torznab в DMM](https://debridmediamanager.com/torznab) или с [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM также не принимает ключ, у которого истёк срок спонсорства. Продлите его на gatekeeper. |
| `Invalid API Key` в фиде TorBox, Premiumize или Offcloud, хотя ключ работает для других | Ключ для этого сервиса не привязан. DMM отвечает `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Привяжите его в разделе **Link a provider key** на [странице Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | Адрес заканчивается на `/api`. Sonarr и Radarr сами добавляют **API Path**. Уберите `/api` из адреса. |
| Поиск ничего не находит | DMM пока не содержит кэшированного релиза этого названия для вашего сервиса. Попробуйте адрес без `/cached` или найдите название на [DMM](https://debridmediamanager.com). |
| Загрузки не начинаются или не импортируются | Это проблема клиента загрузки. См. раздел по устранению неполадок в [Sonarr и Radarr с торрентами](../zurg/guides/sonarr-radarr-torrents.md). |

Всё ещё не получается? Спросите в форуме **dmm-support** в [Discord](https://discord.com/invite/7u4YjMThXP). [Как получить помощь](../guides/remote-help.md) подскажет, что написать.

## Вопросы {#questions}

### Нужен ли мне Prowlarr? {#do-i-need-prowlarr}

Нет. Добавляйте фид сразу в Sonarr и Radarr. Prowlarr только избавляет от необходимости вводить его дважды.

### Нужны ли мне другие индексаторы? {#do-i-need-other-indexers}

Пока не будем, но позже вы сможете добавить собственные торрент-индексаторы рядом с DMM. Релиз из них пойдёт через zurg так же, как и остальные.

### Работает ли с этим Seerr? {#does-seerr-work-with-this}

Да. Seerr, Overseerr и Jellyseerr также могут использовать DMM вместо Sonarr и Radarr. См. [Seerr через DMM](seerr.md).

### Есть ли бесплатный индексатор от DMM? {#is-there-a-free-indexer-from-dmm}

Фиды доступны как бонус для спонсоров. Без него ищите релизы прямо на [DMM](https://debridmediamanager.com) и добавляйте их в свой аккаунт debrid оттуда. Если вы используете Real-Debrid, бесплатная публичная сборка zurg затем [монтирует их как диск](../zurg/guides/mount-real-debrid.md) для Plex.
