# ¿Cuál es la mejor forma de usar TorBox con Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Si solo ves contenido en Jellyfin 12, usa el [plugin TB zurg](#way-2-the-tb-zurg-plugin). Corre dentro de Jellyfin y no necesita rclone, una carpeta montada ni un servicio zurg aparte. Si Plex, Infuse o las apps de la familia arr necesitan los mismos archivos, elige la [carpeta montada de zurg](#way-1-zurgs-folder).

Las dos rutas necesitan un [patrocinio de DMM](../../guides/sponsorship.md) y un plan de pago de TorBox. **TorBox Essential es suficiente.** Para la ruta montada usa la build nocturna de zurg para patrocinadores. La build pública gratuita solo admite Real-Debrid.

| | Carpeta de zurg | Plugin TB zurg |
|---|---|---|
| Qué se ejecuta | zurg junto a Jellyfin | Solo Jellyfin |
| Otras apps pueden leer la biblioteca (Plex, Infuse, Sonarr y Radarr) | Sí | No |
| Las nuevas descargas de TorBox llegan a Jellyfin | Después de que zurg detecte un cambio y avise a Jellyfin | En la siguiente sincronización, cada seis horas |
| Requisitos | Jellyfin en la misma máquina que zurg | Jellyfin 12 |

## ¿Puede el plugin encontrar una película fuera de mi biblioteca de TorBox? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

El plugin sincroniza tu biblioteca. Para añadir una película, busca en [DMM](../../dmm/torbox.md), elige **Instant TB** en una versión en caché y comprueba que aparece en TorBox. Después ejecuta **Sync TorBox library** en Jellyfin o espera a la siguiente sincronización. Con una carpeta montada, zurg puede avisar a Jellyfin cuando la carpeta cambie.

## ¿Puedo usar TorBox en un Fire TV Stick sin descargas locales? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Para una familia que usa la app de Jellyfin en un Fire TV Stick, mantén el servidor en tu ordenador o NAS. Por ejemplo, si ejecutas Jellyfin 12 en Docker en ZimaOS, instala TB zurg dentro de Jellyfin. Pon **Server URL** en la dirección que usa la TV para llegar a Jellyfin. La TV solo necesita la app de Jellyfin.

La película completa se queda en TorBox. El plugin envía el vídeo a la TV a través de tu servidor, así que el servidor tiene que estar encendido. Deja espacio en disco para la base de datos de Jellyfin, las carátulas, la caché y cualquier archivo temporal de transcodificación.

Prueba una película con tu audio y tus subtítulos habituales. Mientras se reproduce, mira [el modo de reproducción en el panel de Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** significa que Jellyfin puede enviar ese archivo sin cambios. Si transcodifica, prueba la misma escena sin subtítulos. Un Stick más antiguo puede necesitar otros [formatos de vídeo, audio o subtítulos](https://jellyfin.org/docs/general/clients/codec-support/). Que un lanzamiento esté en caché no garantiza por sí solo la reproducción en 4K HDR.

## Forma 1: la carpeta de zurg {#way-1-zurgs-folder}

### Lo que necesitas {#what-you-need}

- **Un patrocinio.** Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Así tu cuenta de GitHub obtiene acceso a la versión nightly de zurg.
- **Un plan de pago de TorBox** y su clave de API desde [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin en la misma máquina que zurg**, ya que Jellyfin lee los archivos de la carpeta de zurg.

### 1. Instala zurg {#1-install-zurg}

Cada página de configuración empieza con un instalador de una sola línea. Cuando pregunte `Choose one or more providers in priority order:`, escribe `2` para TorBox y pega tu clave de API.

| Tu computadora | Instala con | Tu biblioteca aparece en |
|---|---|---|
| Linux | [zurg en Linux](../setup/linux.md) | `/mnt/zurg/movies` y `/mnt/zurg/shows` |
| Windows | [zurg en Windows](../setup/windows.md) | `Z:\movies` y `Z:\shows` |
| Mac | [zurg en macOS](../setup/macos.md) | `/Volumes/Zurg/movies` y `/Volumes/Zurg/shows` |
| Linux con Docker | [zurg en Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` y `/zurg_mnt/zurg/shows` |

Abre `http://localhost:9999/ready` en un navegador. Dirá `ready` cuando zurg haya leído tu biblioteca de TorBox. Entonces las carpetas se llenan.

### 2. Añade las carpetas en Jellyfin {#2-add-the-folders-in-jellyfin}

En Jellyfin abre **Dashboard**, luego **Libraries**, y pulsa **Add Media Library**:

1. Pon **Content type** en **Movies**.
2. Junto a **Folders** pulsa **+** y elige la carpeta `movies` de zurg de la tabla de arriba.
3. Pulsa **OK**.

Haz lo mismo con **Shows** y la carpeta `shows`. Jellyfin escanea ambas y rellena los pósteres y los títulos.

### ¿Qué ruta debe usar Jellyfin en Docker? {#which-path-should-jellyfin-use-in-docker}

En Linux, con ambos servicios en Docker, la [configuración de Docker de zurg](../setup/docker.md) monta en `/zurg_mnt/zurg`. Añade el directorio **padre** a los volúmenes de Compose existentes de Jellyfin para que el montaje aparezca dentro del contenedor.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Con un servicio de Compose llamado `jellyfin`, comprueba qué ve Jellyfin después de aplicar el cambio.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Usa estas mismas dos rutas para las bibliotecas. Si el host ve los archivos y el contenedor no, revisa la [propagación de montaje](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) del directorio padre antes de volver a escanear. El contenedor de zurg comparte el montaje mediante `rshared` y Jellyfin lo recibe mediante `rslave`. Si instalaste zurg directamente en el host, usa las rutas correspondientes del host de la tabla.

### 3. Deja que zurg avise a Jellyfin de las cosas nuevas {#3-let-zurg-tell-jellyfin-about-new-things}

1. Abre el panel de zurg en `http://localhost:9999/config/`. Junto a **Jellyfin** pulsa **Connect to Jellyfin**.
2. Escribe la dirección de Jellyfin, como `http://192.168.1.10:8096`, y pulsa **Check Server**. zurg muestra el nombre de tu servidor y `QuickConnect is enabled`.
3. Pulsa **Start QuickConnect**. zurg muestra un código de seis dígitos.
4. En Jellyfin pulsa tu foto de perfil arriba a la derecha y luego **Quick Connect**. Escribe el código y pulsa **Authorize**. Jellyfin dice `You have successfully authenticated your device!`
5. De vuelta en zurg, la fila **Jellyfin** ya muestra **Connected**.

A partir de ahí, zurg le pide a Jellyfin que escanee cada carpeta que cambie. Una película que añadas a TorBox, desde [DMM](../../dmm/torbox.md) o desde cualquier otro sitio, aparece en Jellyfin uno o dos minutos después.

## Forma 2: el plugin TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Míralo en YouTube en [inglés](https://youtu.be/TUP29DolBig) o en [portugués brasileño](https://youtu.be/Xzyi15sDje4).

### Lo que necesitas {#what-you-need-1}

- **Un patrocinio** y tu clave API de DMM. Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/) y luego pega la clave en **Settings** de DMM.
- **Un plan de pago de TorBox** y su clave API desde [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Añade el repositorio de plugins de DMM {#1-add-dmms-plugin-repository}

1. Abre la [página de Jellyfin](https://debridmediamanager.com/jellyfin) de DMM y copia la **Repository URL**. Contiene tu clave de API de DMM.
2. En Jellyfin abre **Dashboard**, luego **Plugins**, y pulsa **Manage Repositories**.
3. Pulsa **New Repository**. Ponle el nombre `zurg for Jellyfin`, pega la URL y guarda.

### 2. Instala TB zurg {#2-install-tb-zurg}

En la página **Plugins**, pulsa **Available**, abre **TB zurg** e instálalo. Reinicia Jellyfin.

### 3. Conéctalo a TorBox {#3-connect-it-to-torbox}

1. En la página **Plugins**, abre **TB zurg**.
2. Pega tu clave de TorBox en **API key**.
3. Pon **Server URL** en la dirección con la que tus apps llegan a Jellyfin, por ejemplo `http://192.168.1.10:8096`. No uses `localhost`: cada elemento apunta ahí, así que tu TV y tu móvil también tienen que poder llegar a ella.
4. Pulsa **Save**.

### 4. Haz la primera sincronización {#4-run-the-first-sync}

Abre **Dashboard**, luego **Scheduled Tasks**, y ejecuta **Sync TorBox library**. Crea las bibliotecas **TorBox Movies** y **TorBox Shows** y las llena. Una biblioteca de unos 550 torrents tardó menos de dos minutos. Después de eso, la sincronización se ejecuta sola cada seis horas.

El plugin transmite cada archivo a través de tu servidor de Jellyfin, porque un enlace de descarga de TorBox lleva tu clave de API. Tu clave nunca llega a un reproductor.

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| Registro de zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` y `Account torbox refused zurg (the account's plan does not include API access)` | Esa clave está en el plan gratuito de TorBox, o tu plan de pago ha caducado. Renuévala en TorBox. zurg volverá a intentarlo por su cuenta. |
| Las bibliotecas de Jellyfin están vacías | zurg todavía está leyendo tu biblioteca de TorBox. Espera hasta que `http://localhost:9999/ready` diga `ready`, y luego pulsa **Scan All Libraries** en **Dashboard**, **Libraries**. |
| Registro de zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin ve la carpeta de zurg en otra ruta distinta a la de zurg. Eso ocurre cuando Jellyfin está en Docker. Monta la carpeta en el contenedor de Jellyfin en la misma ruta, como en el paso 2. |
| Registro de zurg: `Jellyfin server is busy` | Jellyfin está en medio de un escaneo. No tienes que hacer nada. zurg lo intentará de nuevo cuando termine. |
| Jellyfin dice `Unknown Quick Connect code` | El código se escribió mal o ha caducado. Pulsa **Start QuickConnect** en zurg otra vez y usa el código nuevo. |
| Una nueva descarga de TorBox no aparece en **TorBox Movies** | El plugin se sincroniza cada seis horas. Ejecuta **Sync TorBox library** en **Scheduled Tasks** para sincronizar ahora mismo. |

### ¿Por qué veo un 429 durante un escaneo de Jellyfin? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Revisa el host que devolvió el error. Una petición a la API de TorBox, un stream de archivo y una petición a tu propio servidor pueden fallar en puntos distintos. No incluyas claves de API ni enlaces de descarga completos en los mensajes de soporte.

Si TorBox te aplica un límite de peticiones, espera a que pase el intervalo de reintento. Otros clientes que usan la misma clave de API comparten el cupo. Repetir un escaneo completo mientras el límite está activo añade peticiones. Consulta [límites de TorBox](../providers/torbox-limits.md) y [ajustes de escaneo de Jellyfin](jellyfin.md). La extracción de capítulos e imágenes de trickplay puede leer el vídeo aunque nadie lo esté viendo.

¿Está TorBox caído? Revisa [¿Está TorBox caído o soy yo?](https://debridmediamanager.com/is-torbox-down-or-just-me). ¿Sigues atascado? Pregunta en el foro **zurg-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Cómo pedir ayuda](../../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿TorBox está en el zurg gratuito? {#is-torbox-in-the-free-zurg}

No. El zurg público y gratuito solo funciona con Real-Debrid. TorBox está en las compilaciones nocturnas para patrocinadores, y lo mismo pasa con el plugin de TB para zurg. [Qué te da un patrocinio](../../guides/sponsorship.md) enumera el resto.

### ¿Qué plan de TorBox necesito? {#which-torbox-plan-do-i-need}

Cualquier plan de pago. zurg y el plugin solo leen tu biblioteca, así que el número de descargas simultáneas del plan no los limita. [TorBox con zurg](../providers/torbox.md) tiene los detalles.

### ¿Algo se descarga en mi disco? {#does-anything-download-to-my-disk}

Ninguna de las dos configuraciones necesita una copia local completa de cada película. Jellyfin sí ocupa espacio para los metadatos y puede escribir archivos temporales durante la reproducción.

### ¿Puedo usar TorBox y Real-Debrid a la vez? {#can-i-use-torbox-and-real-debrid-together}

Sí. zurg pone todas las cuentas en las mismas carpetas `movies` y `shows`. Con los plugins, instala uno por servicio. **RD zurg** es el de Real-Debrid.

### ¿Y Plex? {#what-about-plex}

Las mismas carpetas de zurg funcionan en Plex Media Server: consulta [Una biblioteca de Real-Debrid en Plex](../../guides/real-debrid-plex.md), y escribe `2` para TorBox en el instalador. Sin un servidor de Plex, rex muestra la biblioteca en todas las apps de Plex: consulta [Mira tu biblioteca de debrid en Plex en tu TV](../../rex/debrid-plex-tv.md).
