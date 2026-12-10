# Configuración {#setup}

El instalador binario es la forma más corta en Linux, macOS y Windows. Docker sigue disponible en un host Linux cuando un contenedor encaja mejor. Docker Desktop en macOS y Windows ejecuta los contenedores en una VM, así que el montaje no aparece en Finder ni en el Explorador de archivos, y rex no puede llegar a zurg: en esos sistemas usa el binario.

## Instaladores de una línea {#one-line-convenience-installers}

El instalador descarga una compilación nightly para patrocinadores. Primero hazte patrocinador en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Así se le da acceso a tu cuenta de GitHub.

Para una instalación nueva para patrocinadores, elige el comando según el host:

+++ Linux y macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker en Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
En PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

El bootstrap comprueba los requisitos previos de la plataforma, inicia sesión en GitHub para verificar el acceso de patrocinador, descarga la compilación que corresponde y ejecuta el selector de proveedores. Los binarios y las configuraciones que ya existan se conservan. Cada guía de abajo también incluye la ruta manual completa.

- [Linux](linux.md)
- [Docker](docker.md) (hosts Linux)
- [Unraid](unraid.md) (plantilla pública de Real-Debrid)
- [macOS](macos.md)
- [Windows](windows.md)

Una vez instalado zurg, [Proveedores](../providers/index.md) explica cómo apuntarlo a una cuenta. Hay una página por servicio con la credencial, la entrada de `config.yml` y lo que hace diferente ese servicio. Esas páginas están escritas para Docker. En una instalación con binario, la entrada de `config.yml` del proveedor y los pasos del Dashboard son los mismos, y `./zurg service restart` (`.\zurg.exe service restart` en Windows) sustituye a `docker compose restart zurg`. La línea `docker compose run --rm zurg setup` se convierte en `./zurg setup` (`.\zurg.exe setup` en Windows), con las mismas opciones salvo `--no-service --skip-downloads --mount-path /zurg_mnt/zurg` del contenedor. Una opción `--…-file` entonces indica un archivo de tu equipo en lugar de uno dentro de `/config`.
