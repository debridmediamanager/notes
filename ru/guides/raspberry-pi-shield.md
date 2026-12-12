# Real-Debrid с Raspberry Pi и NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Если на вашем Pi уже работает Plex Media Server, запускайте zurg на этом Pi. Plex сканирует смонтированную папку, а плеер Plex работает на Shield. Пока вы смотрите, Pi должен оставаться включенным.

Если **Plex Media Server работает на Shield**, остановитесь. Путь вроде `/mnt/zurg/movies` на вашем Pi принадлежит Pi. Он не появится автоматически в выборе папок на Shield. [Руководство Plex по Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) объясняет роль сервера. Приведенные ниже шаги описывают Pi как хост, а Shield как плеер.

## Проверьте Pi перед вводом токена {#check-the-pi-before-entering-a-token}

Используйте новый каталог на машине с [64-разрядной Raspberry Pi OS](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Для этих команд нужны `curl` и `unzip`. Сначала проверьте систему.

```bash
uname -m
getconf LONG_BIT
```

Продолжайте загрузку, только если видите `aarch64` и `64`. Для 32-разрядной системы нужна другая сборка. [Все публичные сборки](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

SHA-256 для этого именно архива: `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Если значение отличается, остановитесь.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

Версия должна быть `v1.0.2`. При первом запуске zurg создаёт `config.yml`, загружает rclone и останавливается на сообщении `Update ./config.yml with your Real-Debrid token, then rerun zurg.`. Это подсказка для настройки.

## Завершите настройку сервера {#finish-the-server-setup}

1. Откройте [Подключение Real-Debrid как диска](../zurg/guides/mount-real-debrid.md) и выберите Linux. Выполните шаг 1 для FUSE. У вас уже есть сборка ARM64, поэтому пропустите загрузку из шага 2 и продолжайте с шага 3. Держите токен Real-Debrid на Pi.
2. Прежде чем добавлять библиотеку, проверьте, что пользователь, от имени которого работает Plex, может открыть фильм в `/mnt/zurg/movies`. Если папка пустая, сначала проверьте монтирование.
3. [Добавьте папки с фильмами и сериалами в Plex](real-debrid-plex.md#3-add-the-folders-in-plex). На Shield выберите этот сервер в плеере Plex. Попробуйте один фильм с обычными для вас аудио- и субтитрами.

**Покрытие тестами, 12 декабря 2026.** Мы проверили контрольную сумму релиза и запустили сборку ARM64 под эмуляцией Linux ARM вплоть до завершения первого запуска. Она записала пример конфигурации и загрузила бинарный файл rclone ARM64. Тест папок Plex проводился на отдельной машине с Linux. Физический Pi, Shield и воспроизведение в 4K мы не проверяли. Эта проверка охватывает установку до запроса токена.
