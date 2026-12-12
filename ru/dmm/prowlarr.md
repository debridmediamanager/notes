# Как получить кэшированные результаты debrid в Prowlarr? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Добавьте **Generic Torznab** в Prowlarr. Для Real-Debrid вставьте `https://debridmediamanager.com/api/torznab/rd/cached` в поле **Url**, а ваш ключ API DMM в поле **API Key**. Окончание `/cached` ограничивает этот фид релизами, которые DMM отметил как кэшированные.

Prowlarr управляет индексатором в Sonarr и Radarr. Если вы используете только одно приложение, можно [добавить DMM напрямую](sonarr-radarr-indexer.md). В любом случае для загрузок используйте отдельный клиент, например [zurg](../zurg/guides/sonarr-radarr-torrents.md).

## Посмотрите настройку {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Смотрите на YouTube на [английском](https://youtu.be/Kol1vlQkDk4) или [бразильском португальском](https://youtu.be/chyWrwBz2yg).

## 1. Добавьте фид {#1-add-the-feed}

1. Получите свой API-ключ DMM на [странице Torznab](https://debridmediamanager.com/torznab). Для этого нужна активная [спонсорская подписка](../guides/sponsorship.md).
2. В Prowlarr откройте **Indexers**, нажмите **Add Indexer** и найдите **Generic Torznab**. Выберите результат с торрентами.

![Окно Add Indexer в Prowlarr, отфильтрованное до одной строки Generic Torznab](../assets/prowlarr/pick.webp)

3. Дайте фиду понятное имя, например `DMM RD cached`. Оставьте **Enable** включённым. Для первой проверки используйте профиль синхронизации **Standard** и оставьте **Tags** пустым.
4. Выберите один URL. Если поле **API Path** видно, оставьте в нём `/api`. Prowlarr добавит этот путь к URL.

| Провайдер | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

Для TorBox сначала воспользуйтесь **Link a provider key** на странице Torznab в DMM. В поле Prowlarr всё равно вводится ваш ключ DMM. [Другие провайдеры и параметры фида](sonarr-radarr-indexer.md#which-feed)

![Настройки Generic Torznab с примерным именем, фидом Real-Debrid и ключом-заглушкой](../assets/prowlarr/feed.webp)

5. Введите ключ, нажмите **Test** и сохраните, когда проверка пройдёт успешно. На скриншоте стоит заглушка. Не показывайте свой настоящий ключ на скриншотах.
6. В разделе **Search** найдите один тайтл и проверьте, какой индексатор отдал каждый результат. Другие включённые индексаторы всё равно могут возвращать некэшированные релизы. Если вы ожидали другое количество результатов, [сравните два фида DMM](torznab-comparison.md).

## 2. Подключите Sonarr и Radarr {#2-connect-sonarr-and-radarr}

Откройте **Settings** → **Apps**. Если приложение уже подключено, проверьте его настройки, а не добавляйте его второй раз. Иначе нажмите **+** под **Applications** и выберите приложение.

| Поле | Что указать |
|---|---|
| Prowlarr Server | Адрес, по которому другое приложение обращается к Prowlarr |
| Sonarr Server or Radarr Server | Адрес, по которому Prowlarr обращается к этому приложению |
| API Key | Собственный ключ принимающего приложения из **Settings** → **General** |

В общей сети Docker, где сервисы называются `prowlarr`, `sonarr` и `radarr`, мы использовали `http://prowlarr:9696`, `http://sonarr:8989` и `http://radarr:7878`. Используйте имена и внутренние порты вашей сети. В отдельных контейнерах `localhost` указывает обратно на вызывающий контейнер.

В новых приложениях мы использовали **Full Sync**. Этот режим позволяет Prowlarr перезаписывать изменения, которые вы вносите в индексаторы внутри Sonarr или Radarr. Перед изменением существующей установки изучите [параметры синхронизации Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide). Проверьте и сохраните каждое приложение.

![Prowlarr с Sonarr и Radarr в разделе Applications, у каждого включён Full Sync](../assets/prowlarr/apps.webp)

## 3. Проверьте обе стороны {#3-check-both-ends}

Нажмите **Sync App Indexers** в Prowlarr. Откройте **Settings** → **Indexers** в Sonarr и Radarr. Найдите `DMM RD cached (Prowlarr)` и проверьте этот индексатор. Успешный тест в Prowlarr сам по себе проверяет только первое подключение.

Если записи нет, проверьте подключение приложения и любые теги у приложения и индексатора. Если запись проходит тест, но завершённая загрузка остаётся в очереди, [проверьте путь импорта](../guides/sonarr-stuck-importing.md).

**Проверено 12 декабря 2026.** Prowlarr 2.5.2.5491 вернул пять результатов по запросу *Sintel*, у каждого было по 100 сидеров. Radarr нашёл те же пять через Prowlarr. Синхронизированная лента прошла тесты в Sonarr 4.0.20.3014 и Radarr 6.3.0.10514. Тест использовал живую ленту Real-Debrid через локальный релей, который подставлял тестовый ключ. Оба URL вернули свои возможности Torznab. Поиск в TorBox и отправку загрузки мы не проводили.
