# ¿Cómo monto Real-Debrid como una unidad? {#how-do-i-mount-real-debrid-as-a-drive}

Usa **zurg**. Muestra todo lo que tienes en tu cuenta de Real-Debrid como una carpeta. En Windows es la unidad `Z:`. Dentro están `movies` y `shows`, ya ordenadas. Plex, Jellyfin, un explorador de archivos o cualquier reproductor abre los archivos como si fueran de un disco normal. No se descarga nada primero. Cada archivo se transmite desde Real-Debrid mientras se lee. La versión pública de zurg es **gratuita para Real-Debrid**. Descarga rclone por su cuenta, así que no hay nada más que configurar.

Los patrocinadores reciben en su lugar las compilaciones nocturnas de zurg. Estas añaden TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud y Usenet a la misma carpeta. También incluyen un instalador que hace todos los pasos de abajo. Consulta [Configuración](../setup/index.md) y [Qué te da un patrocinio](../../guides/sponsorship.md).

## Lo que necesitas {#what-you-need}

- Una cuenta premium de Real-Debrid y su token de API. [Tu token de API de Real-Debrid](../../guides/real-debrid-api-token.md) indica dónde encontrarlo.
- Un ordenador que se mantenga encendido. Linux o Windows 10 y 11 sirven. También Linux con Docker.
- FUSE, que permite que un programa aparezca como una unidad. En Linux es el paquete `fuse3`. En Windows es [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Instala FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

¿Plex o Jellyfin se ejecuta con otro usuario? Permite que otros usuarios lean la unidad una vez:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Descarga zurg y ejecútalo una vez.** Usa `linux-arm64` en lugar de `linux-amd64` si tu equipo es ARM.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

La primera ejecución crea `config.yml`, descarga rclone en `bin/` y se detiene con `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Añade tu token y activa el montaje.** Abre `config.yml` con `nano config.yml`. Sustituye `YOUR_RD_API_TOKEN_HERE` por tu token. Luego añade estas dos líneas al final, cada una en su propia línea:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Crea la carpeta y dásela a tu usuario:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Inicia zurg.**

```bash
./zurg
```

En una segunda terminal, `ls /mnt/zurg` muestra `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` y `version.txt`. `ls /mnt/zurg/movies` muestra tus películas. Detén zurg con `Ctrl+C`.

**5. Mantenlo en marcha.** Haz que zurg sea un servicio que arranque con el ordenador. Crea `~/.config/systemd/user/zurg.service`:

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

La última línea mantiene zurg en marcha aunque hayas cerrado sesión.

+++ Windows

**1. Instala WinFsp** desde [winfsp.dev](https://winfsp.dev/rel/). Reinicia si lo pide su instalador.

**2. Descarga zurg y ejecútalo una vez.** Descarga `zurg-v1.0.1-windows-amd64.zip` desde [las versiones de zurg](https://github.com/debridmediamanager/zurg-public/releases) y extráelo en una carpeta tuya, como `C:\zurg`. Abre PowerShell en esa carpeta:

```powershell
.\zurg.exe
```

La primera ejecución crea `config.yml`, descarga `rclone.exe` en `bin\` y se detiene con `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Reemplaza `config.yml`** por este, poniendo tu token en lugar de `YOUR_RD_API_TOKEN`:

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

Mantén las comillas alrededor de `"Z:"` y mantén `--links`. [Las notas de zurg para Windows](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) explican ambas cosas.

**4. Inicia zurg** desde tu propio escritorio, no desde un servicio ni una sesión remota:

```powershell
.\zurg.exe
```

La unidad `Z:` aparece en el Explorador con `movies` y `shows`. Para iniciar zurg al iniciar sesión, sigue [Ejecutarlo en segundo plano](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

En Linux con Docker, el repositorio de zurg incluye un archivo compose que ejecuta zurg y rclone juntos.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Sustituye `yourtoken` por tu token de Real-Debrid y guarda. Después:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

El último comando muestra tus películas. ¿Otra carpeta distinta de `/mnt/zurg`? Cámbiala antes en la línea `/mnt/zurg:/data:rshared` de `docker-compose.yml`. Un contenedor que lee la unidad, como Plex, la necesita con `rslave`, por ejemplo `/mnt/zurg:/mnt/zurg:rslave`.

+++

En Mac, instala primero macFUSE como indica [zurg en macOS](../setup/macos.md#step-1-install-macfuse). La unidad queda entonces en `/Volumes/Zurg`.

## Usa la unidad {#use-the-drive}

- **Plex o Jellyfin**: añade `movies` como biblioteca de películas y `shows` como biblioteca de series. [Una biblioteca de Real-Debrid en Plex](../../guides/real-debrid-plex.md) explica el proceso paso a paso en Plex.
- **Infuse, Kodi y otros reproductores WebDAV** pueden saltarse la unidad y leer `http://<zurg's IP>:9999/dav/` directamente.
- **El panel de zurg** está en `http://localhost:9999/config/`.

Lo que añadas a Real-Debrid desde [DMM](../../dmm/index.md) o desde cualquier otro sitio aparece en las carpetas automáticamente.

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| Registro de zurg: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | El token es incorrecto o está incompleto. Cópialo de nuevo desde [real-debrid.com/apitoken](https://real-debrid.com/apitoken) y pégalo en `config.yml`. |
| Registro de zurg: `Config failed to load` | `config.yml` tiene una errata. Un caso frecuente es una línea pegada al final de la anterior. Cada ajuste necesita su propia línea. |
| zurg se ejecuta, pero la carpeta o la unidad sigue vacía | Falta `rclone_enabled: true`. Sin esa línea, zurg sirve WebDAV y no monta nada. Añádela y vuelve a iniciar zurg. |
| En Linux, Plex ve una carpeta vacía | Plex se ejecuta con otro usuario. Añade `user_allow_other` a `/etc/fuse.conf` como en el paso 1 y reinicia zurg. |
| En Docker, el contenedor de Plex pierde la carpeta después de reiniciar zurg | Da a ese contenedor acceso a la carpeta con `rslave`, como se indicó antes. |

### El panel nunca se abre y la prueba de red sigue reintentándose {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

Si el registro repite `No reachable hosts found. Trying again in 5 minutes.`, la versión pública para Linux está esperando a que termine su prueba de red al arrancar. Lee `logs/zurg.log` en una instalación nativa, o `docker compose logs zurg` si usas Docker. Con los valores de red predeterminados de esta guía, puedes ejecutar la prueba por separado y hacer que zurg use su resultado. El comando usa la configuración DNS del sistema y la variable de entorno `PROXY`. Si configuras un proxy o servidores DNS en `config.yml`, el comando puede probar una ruta distinta.

En cualquiera de las dos configuraciones, espera a que aparezca `Network test completed!`. En la línea `Server list tested`, revisa los hosts numerados para la versión de IP que usas. El comando independiente se ejecuta sin tu token de cuenta, así que es normal que aparezcan cero hosts geográficos accesibles. Si recurre a una comprobación de latencia, busca en su lugar los recuentos de hosts `Found`.

**Linux nativo (v1.0.0 o v1.0.1)**

1. Detén zurg. Si usas el servicio de Linux del paso 5, ejecuta `systemctl --user stop zurg`. Si lo iniciaste en una terminal, pulsa `Ctrl+C`.
2. Desde el directorio de trabajo habitual de zurg (`cd ~/zurg` en esta guía), ejecuta `./zurg network-test` con el mismo usuario. Los resultados se guardan en `data/`.
3. Inicia zurg de la forma habitual (`systemctl --user start zurg` para el servicio, o `./zurg` en la terminal). Busca `Using cached network test results` en `logs/zurg.log` y abre el panel. Si sigue reintentando, incluye los recuentos de hosts o el mensaje de respaldo de `logs/network-test.log` al pedir ayuda.

**Docker Compose (v1.0.1 pública)**

Ejecuta estos comandos desde el directorio que contiene el archivo Compose con el que iniciaste zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

El contenedor de un solo uso muestra en tu terminal los recuentos numerados de hosts y guarda los resultados en el volumen `zurgdata` del servicio, en `/app/data`. En el registro del servicio, busca `Using cached network test results` en el último arranque. Pulsa `Ctrl+C` para salir de la vista del registro y abre el panel. Si el arranque sigue reintentando, incluye los recuentos de hosts o el mensaje de respaldo de la salida en terminal del comando de un solo uso al pedir ayuda.

Deja el intervalo predeterminado de 24 horas para la prueba, así el servicio en ejecución podrá comprobar los hosts regionales con tu cuenta. Si un reinicio posterior vuelve a quedarse atascado, repite los pasos.

¿Sigues bloqueado? Pregunta en el foro **zurg-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Obtener ayuda](../../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿zurg es gratis? {#is-zurg-free}

Para Real-Debrid, sí. La versión pública de zurg v1.0.1 es gratuita y solo cubre Real-Debrid. TorBox, los demás servicios de debrid y Usenet están en las compilaciones nightly para [patrocinadores](https://gatekeeper.debridmediamanager.com/).

### ¿Los archivos se descargan a mi computadora? {#do-the-files-download-to-my-computer}

No. Los archivos siguen en Real-Debrid. Un reproductor lee solo la parte que está reproduciendo, igual que lo haría desde un disco local.

### ¿Necesito instalar rclone? {#do-i-need-to-install-rclone}

No. zurg descarga rclone en su primer arranque y lo inicia por sí solo.

### ¿Funciona con TorBox? {#does-it-work-with-torbox}

Sí, en las compilaciones nocturnas para patrocinadores. Consulta [TorBox con Jellyfin](torbox-jellyfin.md) o [TorBox con zurg](../providers/torbox.md).

### ¿Puedo ver el contenido en Plex sin ejecutar Plex Media Server? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Sí, con rex. Es un servidor de medios que no guarda ningún archivo, y todas las apps de Plex lo ven como un servidor de Plex. Consulta [Ver tu biblioteca debrid en Plex en tu TV](../../rex/debrid-plex-tv.md).
