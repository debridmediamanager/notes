# ¿Cómo puedo reproducir contenido de Usenet en Plex sin descargarlo? {#how-can-i-stream-usenet-in-plex-without-downloading}

Usa **zurg**. Pon un archivo NZB en la carpeta `nzbs` de zurg. En uno o dos segundos el lanzamiento aparece en la carpeta `movies` o `shows` de zurg. Plex lo lee desde ahí como si fuera un archivo en disco. Al pulsar play, zurg descarga solo las partes de esa parte de la película desde tu proveedor de Usenet. Nada espera a que termine una descarga. No necesitas un gestor de descargas como SABnzbd o NZBGet, y un lanzamiento de 60 GB no necesita 60 GB de disco. Usenet está en las compilaciones nocturnas de zurg para los [patrocinadores de DMM](../../guides/sponsorship.md).

Aparte de zurg necesitas dos cosas. Una cuenta de **proveedor de Usenet**, que aloja los archivos. Y **NZBs**, que indican dónde está cada lanzamiento. La pestaña **Usenet** de DMM encuentra NZBs para cualquier película o serie, así que un indexador es opcional. ¿Es tu primera vez con todo esto? [Usenet para principiantes](../../guides/usenet-for-beginners.md) explica las piezas.

¿No tienes cuenta de Usenet? La pestaña **Usenet** de DMM también puede **Send** un lanzamiento a tu cuenta de Real-Debrid. Entonces se reproduce como el resto de tu biblioteca de Real-Debrid, con [la versión gratuita de zurg](mount-real-debrid.md) o [en Plex](../../guides/real-debrid-plex.md).

[Compara NZBDav y otros lectores de Usenet](../../guides/nzbdav-alternatives.md) en cuanto a primeras lecturas, saltos y velocidades sostenidas.

## Mira la configuración {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Míralo en YouTube en [inglés](https://youtu.be/VMk6CyNWWF0) o en [portugués de Brasil](https://youtu.be/Xk5gSjRNwxk).

## Lo que necesitas {#what-you-need}

- **Un patrocinio.** Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Así tu cuenta de GitHub obtiene acceso a la versión nocturna de zurg.
- **Una cuenta de proveedor de Usenet**: la dirección de su servidor, el nombre de usuario, la contraseña y cuántas conexiones permite tu plan.
- **Plex Media Server en la misma máquina que zurg**, ya que Plex lee los archivos desde las carpetas de zurg.

## 1. Instala zurg con tu cuenta de Usenet {#1-install-zurg-with-your-usenet-account}

Cada página de configuración empieza con un instalador de una línea: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) o [Docker](../setup/docker.md). Cuando pregunte `Choose one or more providers in priority order:`, escribe `4` para **Usenet (NZB)**. Después te pedirá lo siguiente:

| Te pregunta | Escribe |
|---|---|
| `Usenet server host:` | El servidor de tu proveedor, por ejemplo `news.example.com` |
| `Usenet username:` | Tu nombre de usuario de Usenet |
| `Usenet password` | Tu contraseña. No se ve mientras escribes. |
| `Usenet port [563]:` | Pulsa Enter. `563` es el puerto cifrado. |
| `Usenet connections [8]:` | El número de conexiones que permite tu plan. zurg lee con ese número, así que si es bajo, la reproducción va lenta. |

¿Ya tienes una cuenta de debrid en zurg? Escribe ambos, por ejemplo `1,4` para Real-Debrid y Usenet. Los dos acaban en las mismas carpetas `movies` y `shows`.

Cuando zurg arranca, comprueba tu cuenta de Usenet. Si no puede iniciar sesión, el registro dice `Cannot reach the news server for nzb:` y el motivo.

## 2. Añade un NZB {#2-add-an-nzb}

1. En [DMM](https://debridmediamanager.com) abre una película o serie y pulsa la pestaña **Usenet**.
2. Pulsa el icono de archivo al final de una fila. Guarda el NZB con el nombre de la publicación.
3. Copia el archivo en la carpeta `nzbs` de la carpeta de zurg. Con Docker, `nzbs` está junto al archivo compose.

El log de zurg dice `Loaded NZB <name>: <n> files` y la publicación aparece en `movies` o `shows`.

Guarda los NZB directamente en `nzbs`. zurg ignora las subcarpetas y los archivos `.nzb.gz`. Más sobre los nombres y las publicaciones raras: [Añadir archivos NZB](usenet.md#3-add-nzb-files).

## 3. Añade las carpetas en Plex {#3-add-the-folders-in-plex}

Añade la carpeta `movies` de zurg a Plex como una biblioteca de **Movies** y la carpeta `shows` como una biblioteca de **TV Shows**, y haz que zurg avise a Plex de los nuevos lanzamientos. [Una biblioteca de Real-Debrid en Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) tiene ambos pasos. Son iguales para Usenet.

## 4. Deja que Sonarr y Radarr lo busquen (opcional) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg actúa como SABnzbd.** Sonarr y Radarr le envían el NZB y importan la versión sin haber descargado nada. Consulta [Sonarr y Radarr para Usenet](sonarr-radarr.md).
- **DMM es el indexador.** El feed Newznab de DMM busca en Usenet para Sonarr, Radarr y Prowlarr con tu clave API de DMM. Consulta [¿Qué indexador debo usar en Sonarr y Radarr?](../../dmm/sonarr-radarr-indexer.md).
- **O zurg busca por su cuenta.** Con tu clave API de DMM en la configuración de zurg, zurg obtiene lo que pulsas en **Want** en DMM. Consulta [Lista de deseados de DMM](dmm-wanted.md).

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| Registro de zurg: `Cannot reach the news server for nzb: ...` | zurg no puede iniciar sesión en tu proveedor. Revisa la dirección del servidor, el usuario y la contraseña. El puerto `563` va con TLS, el puerto `119` sin TLS. |
| Registro de zurg: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | zurg leyó el NZB, pero no puede conectarse a tu proveedor para reproducirlo. Arregla la cuenta como en la fila de arriba. |
| Tu proveedor rechaza las conexiones, por ejemplo `502 Too many connections` | Las conexiones de zurg están configuradas por encima de lo que permite tu plan, o otra app usa el mismo inicio de sesión. Baja `connections` en `config.yml` al número de tu plan. |
| No aparece ninguna línea `Loaded NZB` después de copiar un archivo | El archivo está en una subcarpeta, termina en `.nzb.gz` o no está en la carpeta `nzbs` de zurg. Muévelo directamente a `nzbs`. |
| Un release aparece con un nombre aleatorio, como una cadena de letras y números | zurg nombra un release según su archivo NZB. Renombra el `.nzb` con el nombre del release. La pestaña Usenet de DMM lo guarda con el nombre correcto. |
| La reproducción se entrecorta o un tramo suena en silencio | Faltan piezas del release en tu proveedor. zurg las reconstruye cuando el post tiene archivos de reparación. Un segundo proveedor soluciona la mayoría de estos casos: consulta [un segundo servidor de noticias](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex no encuentra nada | Comprueba que el release está en la carpeta `movies` o `shows` de zurg y, después, pulsa **Scan Library Files** en Plex. |

La tabla completa está en [Usenet con zurg](usenet.md#troubleshooting). ¿Sigues atascado? Pregunta en el foro **zurg-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Pedir ayuda](../../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿Necesito SABnzbd o NZBGet? {#do-i-need-sabnzbd-or-nzbget}

No. zurg reproduce la versión directamente desde tu proveedor. Para Sonarr y Radarr, zurg responde como si fuera el propio SABnzbd.

### ¿Cuánto espacio en disco necesita? {#how-much-disk-does-it-need}

Muy poco. zurg guarda una caché pequeña de las piezas leídas recientemente, de 512 MB por defecto. Nunca guarda lanzamientos completos.

### ¿Necesito un indexador? {#do-i-need-an-indexer}

Para empezar, no. La pestaña **Usenet** de DMM busca NZB para cualquier película o serie. Cualquier indexador Newznab propio también funciona.

### ¿Funciona en Jellyfin, Emby o Infuse? {#does-it-work-in-jellyfin-emby-or-infuse}

Sí. Ambos leen las mismas carpetas `movies` y `shows`. Si solo usas Jellyfin, [configura el plugin de zurg para NZB](usenet-jellyfin.md) sin montaje.

### ¿Puedo verlo sin un servidor de Plex? {#can-i-watch-it-without-a-plex-server}

Sí, con rex. Todas las apps de Plex lo ven como un servidor de Plex, y zurg le envía tu biblioteca de Usenet. Consulta [Ver tu biblioteca de debrid en Plex en tu TV](../../rex/debrid-plex-tv.md).
