# Как смонтировать Real-Debrid как диск? {#how-do-i-mount-real-debrid-as-a-drive}

Используйте **zurg**. Он показывает всё, что есть в вашем аккаунте Real-Debrid, как папку. В Windows это диск `Z:`. Внутри лежат `movies` и `shows`, уже разложенные по местам. Plex, Jellyfin, файловый менеджер или любой плеер открывают файлы как с обычного диска. Ничего заранее не скачивается. Каждый файл стримится из Real-Debrid в момент чтения. Публичная сборка zurg **бесплатна для Real-Debrid**. Она сама скачивает rclone, так что больше ничего настраивать не нужно.

Спонсоры вместо неё получают ночные сборки zurg. В них в ту же папку добавляются TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud и Usenet. Также для них есть установщик, который выполняет все шаги ниже. См. [Установка](../setup/index.md) и [Что даёт спонсорство](../../guides/sponsorship.md).

## Что понадобится {#what-you-need}

- Премиум-аккаунт Real-Debrid и его API-токен. [Ваш API-токен Real-Debrid](../../guides/real-debrid-api-token.md) подскажет, где его найти.
- Компьютер, который постоянно включён. Подходят Linux или Windows 10 и 11. Подходит и Linux с Docker.
- FUSE, который позволяет программе отображаться как диск. В Linux это пакет `fuse3`. В Windows это [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Установите FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Plex или Jellyfin работает от другого пользователя? Один раз разрешите другим пользователям читать диск:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Скачайте zurg и запустите один раз.** На ARM-машине берите `linux-arm64` вместо `linux-amd64`.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

При первом запуске создаётся `config.yml`, rclone скачивается в `bin/`, и программа останавливается с сообщением `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Добавьте токен и включите монтирование.** Откройте `config.yml` командой `nano config.yml`. Замените `YOUR_RD_API_TOKEN_HERE` на свой токен. Затем добавьте в конец две строки, каждую с новой строки:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Создайте папку и отдайте её себе:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Запустите zurg.**

```bash
./zurg
```

Во втором терминале `ls /mnt/zurg` покажет `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` и `version.txt`. `ls /mnt/zurg/movies` покажет ваши фильмы. Остановить zurg можно через `Ctrl+C`.

**5. Пусть работает постоянно.** Сделайте zurg службой, которая запускается вместе с компьютером. Создайте `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

Последняя строка не даёт zurg остановиться, когда вы вышли из системы.

+++ Windows

**1. Установите WinFsp** с сайта [winfsp.dev](https://winfsp.dev/rel/). Если установщик попросит, перезагрузите компьютер.

**2. Скачайте zurg и запустите один раз.** Скачайте `zurg-v1.0.1-windows-amd64.zip` из [релизов zurg](https://github.com/debridmediamanager/zurg-public/releases) и распакуйте в папку, которая принадлежит вам, например `C:\zurg`. Откройте PowerShell в этой папке:

```powershell
.\zurg.exe
```

При первом запуске создаётся `config.yml`, `rclone.exe` скачивается в `bin\`, и программа останавливается с сообщением `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Замените `config.yml`** этим содержимым, вместо `YOUR_RD_API_TOKEN` подставьте свой токен:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Оставьте кавычки вокруг `"Z:"` и параметр `--links`. В [заметках zurg для Windows](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) объясняется, зачем нужны оба.

**4. Запустите zurg** с собственного рабочего стола, а не из службы или удалённого сеанса:

```powershell
.\zurg.exe
```

Диск `Z:` появится в Проводнике с папками `movies` и `shows`. Чтобы zurg запускался при входе в систему, следуйте инструкции [Запуск в фоновом режиме](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

В Linux с Docker в репозитории zurg есть файл compose, который запускает zurg и rclone вместе.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Замените `yourtoken` на свой токен Real-Debrid и сохраните. Затем:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

Последняя команда покажет ваши фильмы. Нужна другая папка, а не `/mnt/zurg`? Сначала поменяйте её в строке `/mnt/zurg:/data:rshared` файла `docker-compose.yml`. Контейнеру, который читает диск, например Plex, нужен режим `rslave`, например `/mnt/zurg:/mnt/zurg:rslave`.

+++

На Mac сначала установите macFUSE, как показано в [zurg на macOS](../setup/macos.md#step-1-install-macfuse). Тогда диск будет `/Volumes/Zurg`.

## Использование диска {#use-the-drive}

- **Plex или Jellyfin**: добавьте `movies` как библиотеку фильмов, а `shows` как библиотеку сериалов. [Библиотека Real-Debrid в Plex](../../guides/real-debrid-plex.md) подробно описывает настройку Plex.
- **Infuse, Kodi и другие плееры с WebDAV** могут обойтись без диска и читать `http://<zurg's IP>:9999/dav/` напрямую.
- **Панель zurg** находится по адресу `http://localhost:9999/config/`.

Всё, что вы добавляете в Real-Debrid через [DMM](../../dmm/index.md) или любым другим способом, появляется в папках само собой.

## Если что-то не работает {#when-something-is-wrong}

| Что вы видите | Что делать |
|---|---|
| Лог zurg: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | Токен неверный или обрезан. Скопируйте его заново с [real-debrid.com/apitoken](https://real-debrid.com/apitoken) в `config.yml`. |
| Лог zurg: `Config failed to load` | В `config.yml` опечатка. Частая причина: строка приклеилась к концу предыдущей. У каждой настройки должна быть своя строка. |
| zurg работает, но папка или диск остаются пустыми | Не хватает `rclone_enabled: true`. Без него zurg раздаёт WebDAV и ничего не монтирует. Добавьте строку и перезапустите zurg. |
| В Linux Plex видит пустую папку | Plex запущен от другого пользователя. Добавьте `user_allow_other` в `/etc/fuse.conf`, как в шаге 1, и перезапустите zurg. |
| В Docker контейнер Plex теряет папку после перезапуска zurg | Передайте папку этому контейнеру с `rslave`, как описано выше. |

### Панель не открывается, а проверка сети постоянно повторяется {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

Если в логе повторяется `No reachable hosts found. Trying again in 5 minutes.`, публичная сборка для Linux ждёт результата своего стартового сетевого теста. Смотрите `logs/zurg.log` при установке без Docker или `docker compose logs zurg` при работе через Docker. С сетевыми настройками по умолчанию из этого руководства можно запустить тест отдельно и дать zurg использовать его результат. Команда берёт системные настройки DNS и переменную окружения `PROXY`. Если вы задали прокси или DNS-серверы в `config.yml`, команда может проверять другой маршрут.

В любом варианте дождитесь строки `Network test completed!`. В строке `Server list tested` проверьте пронумерованные хосты для той версии IP, которую вы используете. Отдельная команда работает без токена вашего аккаунта, поэтому ноль доступных гео-хостов здесь ожидаем. Если тест переходит к проверке задержки, ищите количество хостов в строках `Found`.

**Linux без Docker (v1.0.0 или v1.0.1)**

1. Остановите zurg. Для службы Linux из шага 5 выполните `systemctl --user stop zurg`. Если вы запускали zurg в терминале, нажмите `Ctrl+C`.
2. Из обычной рабочей директории zurg (в этом руководстве это `cd ~/zurg`) выполните `./zurg network-test` от того же пользователя. Результаты будут записаны в `data/`.
3. Запустите zurg обычным способом (`systemctl --user start zurg` для службы или `./zurg` в терминале). Проверьте в `logs/zurg.log` строку `Using cached network test results` и откройте дашборд. Если повторные попытки продолжаются, при обращении за помощью приложите количество хостов или сообщение о переходе к запасной проверке из `logs/network-test.log`.

**Docker Compose (публичная v1.0.1)**

Выполняйте эти команды из директории, где лежит Compose-файл, которым вы запускали zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

Одноразовый контейнер выведет в терминал пронумерованное количество хостов и запишет результаты в том `zurgdata` службы, в `/app/data`. В логе службы при последнем запуске ищите строку `Using cached network test results`. Нажмите `Ctrl+C`, чтобы выйти из просмотра логов, и откройте дашборд. Если запуск по-прежнему повторяется, при обращении за помощью приложите количество хостов или сообщение о запасной проверке из вывода одноразовой команды.

Оставьте интервал теста по умолчанию в 24 часа, чтобы работающая служба могла проверять региональные хосты с вашим аккаунтом. Если при следующем перезапуске снова возникнет зависание, повторите описанные шаги.

Всё ещё не получается? Спросите на форуме **zurg-support** в [Discord](https://discord.com/invite/7u4YjMThXP). В [инструкции по получению помощи](../../guides/remote-help.md) написано, что нужно указать.

## Вопросы {#questions}

### Zurg бесплатный? {#is-zurg-free}

Для Real-Debrid да. Публичная сборка zurg v1.0.1 бесплатна и работает только с Real-Debrid. TorBox, другие debrid-сервисы и Usenet есть в ночных сборках для [спонсоров](https://gatekeeper.debridmediamanager.com/).

### Файлы скачиваются на мой компьютер? {#do-the-files-download-to-my-computer}

Нет. Файлы остаются на Real-Debrid. Плеер читает только ту часть, которую воспроизводит, так же, как с локального диска.

### Нужно ли устанавливать rclone? {#do-i-need-to-install-rclone}

Нет. При первом запуске zurg скачивает rclone и сам его запускает.

### Работает ли это с TorBox? {#does-it-work-with-torbox}

Да, в ночных сборках для спонсоров. См. [TorBox с Jellyfin](torbox-jellyfin.md) или [TorBox с zurg](../providers/torbox.md).

### Можно ли смотреть в Plex без запуска Plex Media Server? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Да, с rex. Это медиасервер, который не хранит никаких файлов, и каждое приложение Plex видит его как сервер Plex. См. [Смотрите свою debrid-библиотеку в Plex на телевизоре](../../rex/debrid-plex-tv.md).
