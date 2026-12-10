# Настройка {#setup}

Бинарный установщик — самый короткий путь на Linux, macOS и Windows. Docker по-прежнему доступен на Linux-хосте, если контейнер подходит лучше. Docker Desktop на macOS и Windows запускает контейнеры в виртуальной машине, поэтому монтирование не появится в Finder или Explorer, а rex не сможет достучаться до zurg: там используйте бинарный файл.

## Установщики одной командой {#one-line-convenience-installers}

Установщики скачивают ночную сборку для спонсоров. Сначала станьте спонсором на [gatekeeper](https://gatekeeper.debridmediamanager.com/). Это даст вашему аккаунту GitHub доступ.

Для новой установки спонсорской версии выберите команду для своей системы:

+++ Linux и macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker на Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
В PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

Загрузчик проверяет требования платформы, входит в GitHub для проверки доступа спонсора, скачивает подходящую сборку и запускает выбор провайдера. Уже установленные бинарные файлы и конфигурации сохраняются. В каждом руководстве ниже также описан полный ручной способ установки.

- [Linux](linux.md)
- [Docker](docker.md) (хосты Linux)
- [Unraid](unraid.md) (публичный шаблон Real-Debrid)
- [macOS](macos.md)
- [Windows](windows.md)

Когда zurg установлен, на странице [Провайдеры](../providers/index.md) описано, как подключить его к аккаунту. Для каждого сервиса есть отдельная страница с учетными данными, записью в `config.yml` и описанием того, чем этот сервис отличается. Эти страницы написаны для Docker. При установке из бинарного файла запись провайдера в `config.yml` и шаги в Dashboard те же, а вместо `docker compose restart zurg` используйте `./zurg service restart` (`.\zurg.exe service restart` в Windows). Строка `docker compose run --rm zurg setup` превращается в `./zurg setup` (`.\zurg.exe setup` в Windows) с теми же флагами, кроме флагов контейнера `--no-service --skip-downloads --mount-path /zurg_mnt/zurg`. Флаг вида `--…-file` в этом случае указывает на файл на вашем компьютере, а не на файл в `/config`.
