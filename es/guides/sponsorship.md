# Lo que te da un patrocinio {#what-a-sponsorship-gives-you}

DMM y rex son gratuitos. Los patrocinios los mantienen gratuitos y pagan el alojamiento y el desarrollo, incluido zurg. Esta página enumera cada ventaja y dónde configurarla.

Hazte patrocinador en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Inicia sesión allí para ver tu clave de API de DMM. **Open DMM with this key** la vincula en ese navegador. Añade la misma clave en los demás servicios que la pidan. Mantenla en privado, porque funciona como una contraseña.

Las ventajas siguen al patrocinio. Cuando este termina, DMM deja de aplicarlas en la siguiente petición. Los plugins de Jellyfin y Emby que ya tengas instalados siguen funcionando, pero las nuevas descargas y actualizaciones se detienen. Gatekeeper revoca el acceso a zurg y el rol de Discord en su siguiente comprobación. **Reset key** deja sin efecto la clave antigua en todas partes a la vez.

## zurg

| Lo que obtienes | Dónde |
|---|---|
| Compilaciones nocturnas con todos los proveedores y Usenet, además de la imagen de Docker | [configuración de zurg](../zurg/setup/index.md) después de aceptar la invitación de GitHub |
| Ejecutar la app de Android de zurg+rex, un servidor de Plex en tu teléfono (acceso de patrocinador de zurg 2.0; la app en sí es una descarga gratuita) | [guía de Android](../zurg/guides/android.md) después de aceptar la invitación de GitHub |
| El código fuente completo de zurg | El repositorio privado en GitHub |
| Cada versión nombrada para rex y Plex | `dmm_api_key` en la [configuración de zurg](../zurg/reference/config.md) |
| Detalles de medios de DMM sin leer antes el archivo, y comprobaciones de idioma antes de añadir una versión | Nada más que `dmm_api_key` |
| Las carpetas `__magic__` ordenadas automáticamente cuando está activado | [\_\_magic\_\_](../zurg/guides/magic.md) |
| Tu lista de deseados de DMM, que zurg obtiene | [Lista de deseados de DMM](../zurg/guides/dmm-wanted.md) |
| Los indexadores de Usenet y torrent de DMM, buscados cuando no tienes ninguno propio | `dmm_api_key` más un proveedor de Usenet o una cuenta debrid que pueda añadir torrents |
| Versiones elegidas según el idioma original de cada título | `original` en [idiomas de audio y subtítulos](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) |
| Una película deseada que ningún indexador tiene se transmite desde su subida oficial a YouTube | [Transmitir una película desde YouTube](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

Las funciones de `dmm_api_key` necesitan una compilación nocturna de zurg. La compilación pública gratuita no las incluye.

## DMM

| Qué obtienes | Dónde |
|---|---|
| Una lista de deseados que zurg busca con los episodios nuevos y las mejoras. Llénala desde DMM o Kodi o listas de Trakt, MDBList, TMDB y Simkl, o desde una copia de seguridad de Radarr o Sonarr | [lista de deseados de DMM](../zurg/guides/dmm-wanted.md) |
| Las peticiones de Seerr, Overseerr o Jellyseerr llegan a tu lista de deseados | [Seerr a través de DMM](../dmm/seerr.md) |
| Cualquier resultado de Easynews enviado a tu zurg con un solo clic | Los resultados de Easynews en una página de película o serie de DMM |
| DMM como indexador Newznab para Usenet | La [página de Newznab](https://debridmediamanager.com/newznab) de DMM |
| DMM como indexador Torznab con feeds solo en caché para Real-Debrid, AllDebrid, Debrid-Link, TorBox, Premiumize y Offcloud | La [página de Torznab](https://debridmediamanager.com/torznab) de DMM. TorBox, Premiumize y Offcloud también necesitan su clave de servicio vinculada |
| Siete plugins de Jellyfin para bibliotecas debrid y Usenet, y seis plugins de Emby para bibliotecas debrid, sin nada montado | Las páginas de [Jellyfin](https://debridmediamanager.com/jellyfin) y [Emby](https://debridmediamanager.com/emby) de DMM |
| Diez streams adicionales por título en Stremio Cast y Kodi en lugar de cinco | Ajustes de DMM para Real-Debrid, TorBox y AllDebrid; la página Cast de cada proveedor para los demás |
| Los envíos de NZB van primero, con 2 TB de Usenet al día en lugar de 300 GB | La pestaña Usenet de DMM |
| La misma prioridad y cuota para Sonarr y Radarr | Tu clave API de DMM después de tu token de Real-Debrid en API Key, como muestra la [página de SABnzbd](https://debridmediamanager.com/sabnzbd) de DMM. Deja Password vacío |
| Tres subidas de torrents a Real-Debrid a la vez, en lugar de una | Los botones de subida en los resultados de búsqueda y en la biblioteca de DMM |
| Add to DMM Wanted y una carpeta Wanted dentro de Kodi | Vincula Kodi desde la [página de Kodi](https://debridmediamanager.com/kodi) de DMM |
| La API de DMM para nombres de releases, comprobaciones de caché, datos de medios y metadatos | [documentación de la API](https://debridmediamanager.com/api-docs) |

## rex

rex es gratis y no necesita patrocinio, también en Android: [rex para Android](../rex/android.md) ejecuta rex y sus complementos en un teléfono o en una caja de TV. Los patrocinadores también reciben zurg+rex (en la tabla de arriba), que conecta su biblioteca de debrid y Usenet con rex en el dispositivo. Con una clave, [rex-stremio](../rex/stremio.md) añade streams de debrid de torrents que DMM ya tiene analizados, en segundos en vez de analizar cada uno por separado. Pégala en el campo **DMM** de rex-stremio. Comparte sus análisis de archivos torrent con DMM, a menos que lo desactives.

## Ayuda {#help}

| Lo que obtienes | Dónde |
|---|---|
| Ayuda remota gratis con zurg y rex en tu propia terminal mientras miras | [Obtener ayuda](remote-help.md) |
| El rol Sponsor en Discord | Conecta Discord en gatekeeper |

## Gánalo sin pagar {#earn-it-without-paying}

Completa solicitudes en el [tablero de solicitudes](https://debridmediamanager.com/requests) de DMM. Cada 10 solicitudes te dan 7 días de las ventajas de DMM mencionadas arriba. Solo cuenta una completada por la misma persona cada día. Vincula la clave de una cuenta gratuita de gatekeeper en el tablero para reclamarlos.

El tiempo ganado abre la tabla de DMM mencionada arriba. No abre el nightly de zurg, el código fuente, el rol de Discord, la ayuda remota ni la app de Android. Eso requiere un patrocinio de pago. Las funciones de `dmm_api_key` también necesitan un nightly.

¿Atascado? Pregunta en el foro **dmm-support** de [Discord](https://discord.com/invite/7u4YjMThXP).
