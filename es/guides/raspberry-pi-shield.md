# Real-Debrid con una Raspberry Pi y un NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Si tu **Pi ya ejecuta Plex Media Server**, ejecuta zurg en esa Pi. Plex escanea su carpeta montada. La Shield ejecuta el reproductor de Plex. Deja la Pi encendida mientras miras.

Si **la Shield ejecuta Plex Media Server**, detente aquí. Una ruta como `/mnt/zurg/movies` en tu Pi pertenece a la Pi. No aparecerá automáticamente en el selector de carpetas de la Shield. [La guía de Plex para la Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) explica el rol de servidor. Los pasos de abajo cubren la Pi como host y la Shield como reproductor.

## Revisa la Pi antes de introducir un token {#check-the-pi-before-entering-a-token}

Usa un directorio nuevo en una máquina con [Raspberry Pi OS de 64 bits](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Estos comandos asumen que tienes `curl` y `unzip`. Comprueba primero el sistema.

```bash
uname -m
getconf LONG_BIT
```

Continúa con esta descarga si ves `aarch64` y `64`. Un sistema de 32 bits necesita una versión distinta. [Todas las versiones públicas](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

El SHA-256 de este archivo exacto es `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Detente si no coincide.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

La versión debería ser `v1.0.2`. En el primer arranque, zurg crea `config.yml`, descarga rclone y se detiene en `Update ./config.yml with your Real-Debrid token, then rerun zurg.` Es un aviso de configuración.

## Termina la configuración del servidor {#finish-the-server-setup}

1. Abre [Monta Real-Debrid como una unidad](../zurg/guides/mount-real-debrid.md) y elige Linux. Haz el paso 1 para FUSE. Ya tienes la compilación ARM64, así que omite la descarga del paso 2 y continúa en el paso 3. Guarda tu token de Real-Debrid en la Pi.
2. Antes de añadir una biblioteca, comprueba que el usuario que ejecuta Plex puede abrir una película en `/mnt/zurg/movies`. Si la carpeta está vacía, revisa primero el montaje.
3. [Añade las carpetas de películas y series a Plex](real-debrid-plex.md#3-add-the-folders-in-plex). En el Shield, selecciona ese servidor en el reproductor de Plex. Prueba una película con tus pistas de audio y subtítulos habituales.

**Cobertura de pruebas, 12 de diciembre de 2026.** Verificamos la suma de comprobación de la versión y ejecutamos el binario ARM64 bajo emulación Linux ARM hasta el primer arranque. Escribió la configuración de ejemplo y descargó un binario ARM64 de rclone. La prueba de carpetas de Plex se hizo en una máquina Linux separada. No probamos una Pi física, un Shield ni la reproducción en 4K. Esta comprobación abarca la instalación hasta la solicitud del token.
