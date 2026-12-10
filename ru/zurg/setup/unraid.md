# Подключение Real-Debrid на Unraid {#mount-real-debrid-on-unraid}

Шаблон zurg работает с публичной сборкой Real-Debrid. Он отдаёт вашу библиотеку через WebDAV. Монтирование rclone на хосте даёт Plex или Jellyfin папку, которую они могут просканировать. Нужны включённый Docker, установленный на хосте Unraid rclone и ваш [API-токен Real-Debrid](https://real-debrid.com/apitoken).

Если терминал хоста не может выполнить `rclone version`, установите [плагин Rclone от Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) на вкладке **Apps**.

## Установка шаблона {#install-the-template}

Для чистой установки откройте терминал Unraid и сохраните шаблон на загрузочном устройстве. Проверка файлов сохраняет все настройки предыдущей установки.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Откройте **Docker → Add Container → Select a template**. В разделе **User templates** выберите **zurg**. Введите токен в поле **Real-Debrid API Token**, оставьте **Appdata** на постоянном хранилище и нажмите **Apply**. Эти команды используют настройки WebDAV по умолчанию из шаблона, которые разрешают доступ без имени пользователя и пароля. Порт хоста по умолчанию — 9999. Держите его в своей доверенной локальной сети. Если вы выберете другой порт, используйте его в командах ниже.

В терминале Unraid проверьте, что zurg может отдавать файл, прежде чем что-либо монтировать.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Монтирование на хост {#mount-on-the-host}

Выполняйте следующее от root в терминале Unraid. Точка монтирования должна быть пустой. Флаг `--allow-other` у FUSE позволяет пользователю медиаконтейнера читать монтирование. Root может использовать этот флаг напрямую. Службе rclone, которая работает не от root, нужно владеть точкой монтирования и иметь строку `user_allow_other` в `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

В первом выводе списка должно быть символьное устройство (первый символ `c`). Если в последней команде показано **private**, сделайте только выделенный родительский каталог общим монтированием, и только потом добавляйте путь в медиаконтейнер.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Запустите монтирование только для чтения. Пока кэш файлов VFS выключен, rclone передает медиа потоком и не создает копию на вашем пуле.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Когда `cat /mnt/addons/zurg-media/zurg/version.txt` покажет тот же текст, что и HTTP-проверка, монтирование уже может читать zurg. Прежде чем добавлять медиабиблиотеку, выведите список `/mnt/addons/zurg-media/zurg/__all__` и дождитесь релиза, который, как вы знаете, есть в вашем аккаунте. Файл версии может появиться, пока zurg еще загружает названия. После перезагрузки сначала запустите массив и zurg. Повторите шаги на хосте и проверьте смонтированный файл до запуска медиаконтейнера. Если вы монтируете вручную, отключите автозапуск медиаконтейнера. Если он был запущен до того, как вы сделали родительский каталог общим, остановите его и запустите снова после проверки файла.

## Передача папки в Plex или Jellyfin {#give-plex-or-jellyfin-the-folder}

Отредактируйте контейнер **media server** на вкладке Docker. Добавьте **Path** с host path `/mnt/addons/zurg-media`, container path `/media/zurg-library` и режимом доступа **Read Only - Slave**. Примените изменения. Привязка родительского каталога позволяет контейнеру видеть rclone-монтирование, которое снова появляется после запуска контейнера.

В Plex или Jellyfin выберите `/media/zurg-library/zurg/movies` для фильмов и `/media/zurg-library/zurg/shows` для сериалов. Чтобы проверить сопоставление изнутри контейнера, замените `plex` на его имя в Docker.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Настройка кэша на небольшом пуле {#size-the-cache-on-a-small-pool}

Оставьте `--vfs-cache-mode off`, если стриминг и перемотка в ваших клиентах работают нормально. Если нужен дисковый кэш чтения, остановите воспроизведение, размонтируйте командой `umount /mnt/addons/zurg-media/zurg`, затем повторите команду монтирования, подставив вместо `--vfs-cache-mode off` следующие опции:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Вместо `cache` укажите реальное имя вашего пула. Выбирайте бюджет так, чтобы осталось место для appdata и активных стримов. Пример на 2 GiB — это целевой порог очистки. Открытые файлы могут поднять кэш выше этого размера, пока воспроизведение не закончится. [rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
