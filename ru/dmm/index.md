# Что такое DMM и как им пользоваться? {#what-is-dmm-and-how-do-i-use-it}

[Debrid Media Manager](https://debridmediamanager.com) (DMM) — это бесплатный сайт для поиска фильмов и сериалов и добавления их в ваш аккаунт debrid: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud или Debrid-Link. Вы входите в этот аккаунт, ищете название и нажимаете **Instant RD** (или кнопку вашего сервиса) у нужного релиза. Он сразу появляется в вашей библиотеке и готов к просмотру прямо в DMM, в Stremio или Kodi, а также в Plex через [zurg](../zurg/index.md).

DMM имеет открытый исходный код и не входит в состав Real-Debrid или других сервисов. Файлы хранятся в вашем сервисе debrid.

[Попробуйте DMM Mobile на Android](android.md), чтобы просматривать библиотеку и воспроизводить её на телефоне, планшете или телевизоре. Уже вошли в систему? [Перейдите к руководствам по плеерам, спискам и автоматизации](#where-to-go-next).

## Посмотрите минутный обзор {#watch-the-one-minute-walkthrough}

Следуйте за *Sintel* от поиска до вашей библиотеки, а затем посмотрите, как воспроизвести его в Stremio. В этом примере используется Premiumize, поэтому кнопка называется **Instant PM**.

<iframe src="https://www.youtube-nocookie.com/embed/B_F9QplC8LI" title="Debrid Media Manager · 60 s" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Смотрите на YouTube на [английском](https://youtu.be/B_F9QplC8LI) или [бразильском португальском](https://youtu.be/p4YGfweur5s).

## Вход {#sign-in}

1. Откройте [debridmediamanager.com](https://debridmediamanager.com) и нажмите на свой сервис: **Login with Real Debrid**, **Login with AllDebrid**, **Login with Torbox**, **Login with Premiumize**, **Login with Offcloud** или **Login with Debrid-Link**.
2. Для Real-Debrid нажмите **Sign in with Real-Debrid**. DMM покажет код: нажмите **Open real-debrid.com/device**, введите код там и подтвердите. Страница DMM завершит вход сама. Также можно вставить свой [API-токен](../guides/real-debrid-api-token.md) в поле **or paste an API key** и нажать **Save API Key**.
3. Для других сервисов следуйте их странице входа. Если там просят API-ключ, скопируйте его из своего аккаунта на этом сервисе, вставьте и нажмите **Save API Key**.

![DMM's sign-in page](../assets/dmm-index/01-sign-in.webp)

Есть ещё один сервис? Откройте **Debrid services** на главной странице DMM и нажмите его кнопку **Login**, например **AllDebrid Login**.

Есть только Easynews? Нажмите **Login with Easynews**. Искать в Easynews и отправлять в Stremio можно, но для библиотеки нужен аккаунт debrid. Спонсоры также могут войти через **Login with DMM key**.

## Поиск фильма или сериала {#search-a-movie-or-show}

1. Введите название в поле **Search movies & shows...** на главной странице. Выберите вариант из подсказок или нажмите **Search**, чтобы увидеть полный список.
2. Нажмите на постер. На странице фильма или сериала показаны релизы, которые нашёл DMM.
3. Нажмите на чип вашего сервиса над результатами (**RD**, **PM** и так далее), чтобы увидеть только релизы, которые уже есть у него.

![Главная страница DMM после входа](../assets/dmm-index/02-home.webp)

## Что означают кнопки у релиза {#what-the-buttons-on-a-release-mean}

![Релизы Sintel в DMM, вход выполнен через Premiumize](../assets/dmm-index/03-results.webp)

| Кнопка | Что делает |
|---|---|
| **Instant RD** (**Instant TB**, **Instant AD**, **Instant PM**, **Instant OC**, **Instant DL**) | Ваш сервис уже имеет этот релиз. Нажмите её, и он сразу окажется в вашей библиотеке. |
| **DL with RD** (**DL with TB** и так далее; **Add to DL** на Debrid-Link) | У вашего сервиса этого релиза пока нет. Нажатие всё равно добавит его, и сервис сначала скачает его. Если хотите посмотреть сразу, выберите кнопку **Instant**. [Почему так происходит](../guides/torrent-being-downloaded-to-debrid.md). |
| **RD (100%)** (**PM (100%)** и так далее) | Релиз есть в вашей библиотеке. Число показывает, насколько продвинулась загрузка. Нажмите, чтобы удалить его из библиотеки. |
| **Check RD** (**Check AD**, **Check DL**) | Спрашивает у этого сервиса, есть ли у него этот релиз в кэше прямо сейчас. |
| **Cast (RD)** (**Cast (PM)** и так далее) | Отправляет релиз в Stremio. См. [DMM в Stremio](stremio.md). |
| **Watch** | Открывает вкладку **Ready to play**. Нажмите **Play**, и откроется ваш плеер. Выбрать плеер можно в **Settings** → **Video player**. |
| **Copy** | Копирует magnet-ссылку релиза и показывает **Magnet link copied.** Если в **Settings** отмечена опция **Download .magnet files instead of copy**, кнопка будет называться **Download** и сохранит файл .magnet. |
| **Report** | Отмечает плохой релиз: **XXX / Porn Content**, **Incorrect IMDB ID**, **Malware / Executable File**, а для сериалов ещё **Tagged for Wrong Season**. |

Вкладка **Usenet** рядом с **Torrents** показывает Usenet-релизы того же тайтла. **NZB** скачивает один из них. Чтобы отправить их в библиотеку, нужен Real-Debrid или TorBox. Есть Easynews? Добавьте его в **Settings**, и он тоже будет искаться здесь.

## Твоя библиотека {#your-library}

Нажмите **Library** на главной странице. Там показан весь список из аккаунтов, под которыми вы вошли: название, размер, статус и дата добавления.

![Поле поиска библиотеки и кнопки](../assets/dmm-index/04-library.webp)

- Ищите через **search by filename/hash/id, supports regex** или сузьте список кнопками **Movies**, **TV shows** и **Others**.
- Нажмите на строку, чтобы открыть её подробности и кнопки **Hashlist**, **Delete**, **Cast** и **Copy**. Значки в конце каждой строки делают то же самое.
- **Backup** сохраняет ваш список в файл `.dmm.json`. **RD Restore** (**PM Restore** и так далее) возвращает сохранённый список обратно.
- **Share List** превращает показанное или выбранное в [список хешей](hashlists.md), которым другие люди могут добавить этот контент в свои аккаунты.
- **Delete List** удаляет всё показанное после подтверждения **Yes, delete!**. Сначала выполните поиск или выберите нужные элементы.

## Куда дальше {#where-to-go-next}

### Управление библиотекой {#manage-your-library}

- [TorBox в DMM](torbox.md) рассказывает о тарифах, Instant TB и Usenet на TorBox Pro.
- [Делитесь списками хешей или импортируйте их](hashlists.md), чтобы сразу добавить целую коллекцию релизов.
- [Добавьте кнопки DMM в Safari](safari.md) на IMDb, Trakt и других сайтах.

### Смотреть в Stremio {#watch-in-stremio}

- [Установите DMM Cast](stremio.md), чтобы воспроизвести релиз, который вы выбрали в DMM.
- [Попробуйте DMM Cast вместе с Debridio](../guides/debridio-to-dmm-cast.md), чтобы сохранить свой аддон для поиска контента.
- [«Torrent is being downloaded to debrid»](../guides/torrent-being-downloaded-to-debrid.md) объясняет зелёный экран и показывает, как найти закэшированный релиз.

### Автоматизация поиска и запросов {#automate-searches-and-requests}

- [Добавьте DMM как индексатор в Sonarr или Radarr](sonarr-radarr-indexer.md) с zurg в качестве клиента загрузки.
- [Находите кэшированные результаты в Prowlarr](prowlarr.md) или [сравните ленты Torznab](torznab-comparison.md).
- [Используйте список желаемого DMM](../zurg/guides/dmm-wanted.md), чтобы zurg загружал названия, которые вы отметили **Want** или на которые подписались на Trakt, MDBList, TMDB или Simkl.
- [Подключите Seerr, Overseerr или Jellyseerr](seerr.md), чтобы отправлять запросы в свой список желаемого.

Индексаторы, список желаемого и интеграция с Seerr требуют активного спонсорства. Используйте свой API-ключ DMM для лент [Torznab](https://debridmediamanager.com/torznab) и [Newznab](https://debridmediamanager.com/newznab). В [Что даёт спонсорство](../guides/sponsorship.md) перечислены возможности и место, где их настроить.

### Как DMM работает с zurg и rex {#how-dmm-works-with-zurg-and-rex}

- **zurg** спрашивает у DMM, какому фильму или эпизоду соответствует каждый файл. Спонсор получает ключ API DMM на [gatekeeper](https://gatekeeper.debridmediamanager.com/). Без него zurg опирается на имена файлов, и совпадает меньше названий. [rex с zurg](../rex/with-zurg.md#why-dmm-places-the-files) объясняет разницу.
- **rex-direct** даёт привязанному rex собственный адрес и сертификат. См. [rex-direct](../rex/any-source.md#rex-direct).

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| **Real-Debrid rejected that API key.** | Токен, который вы вставили, не рабочий. Скопируйте его заново с [real-debrid.com/apitoken](https://real-debrid.com/apitoken) или нажмите **Sign in with Real-Debrid**. Подробнее в [Your Real-Debrid API token](../guides/real-debrid-api-token.md). |
| **That code expired before it was approved. Try again.** | Код Real-Debrid истёк. Нажмите **Sign in with Real-Debrid** ещё раз и подтвердите новый код быстрее. |
| **Your TorBox account is on the free plan, which has no API access. DMM needs a paid TorBox plan.** | Бесплатный тариф TorBox с DMM не работает. Перейдите на платный тариф или войдите через другой сервис. |
| Only **DL with RD** buttons, no **Instant RD** | В вашем сервисе нет кэша для этих релизов. Нажмите одну из кнопок и дождитесь загрузки или попробуйте другой релиз. |

Застряли? Спросите на форуме **dmm-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [Получение помощи](../guides/remote-help.md) описано, что нужно указать.

## Вопросы {#questions}

### Что такое DMM на самом деле? {#what-actually-is-dmm}

Поисковый сайт для вашего аккаунта в debrid-сервисе. Он находит релизы фильма или сериала, показывает, какие из них уже есть в вашем сервисе, и добавляет выбранный вами в аккаунт. Сам DMM никакие файлы не хранит.

### Как им пользоваться? {#how-do-i-use-it}

Войдите в свой debrid-сервис, найдите тайтл, откройте его и нажмите **Instant RD** (или кнопку **Instant** вашего сервиса) у нужного релиза. Затем нажмите **Watch**, отправьте в Stremio или дайте zurg добавить его в Plex.

### DMM делает Real-Debrid? {#is-dmm-made-by-real-debrid}

Нет. DMM — это проект с открытым исходным кодом, который работает с Real-Debrid и пятью другими сервисами. Люди часто ищут его как «Real-Debrid Media Manager».

### Это бесплатно? {#is-it-free}

Да. Нужен свой аккаунт debrid, это платный сервис. Спонсорство DMM добавляет дополнительные возможности, например список желаемого и индексаторы: см. [Что даёт спонсорство](../guides/sponsorship.md).

### Какие сервисы работают? {#which-services-work}

Real-Debrid, AllDebrid, TorBox (платные тарифы), Premiumize, Offcloud и Debrid-Link. Easynews подходит для поиска и трансляции, но не для библиотеки.
