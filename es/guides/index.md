# Guías por tarea {#guides}

[Reproductores](#players) · [Automatización](#automation) · [Migración](#migration) · [Ayuda](#help)

## Empieza aquí {#general}

- [Elige tu configuración](choose-your-setup.md) según tu reproductor y tus cuentas
- [Qué hace cada pieza](glossary.md) explicado en lenguaje sencillo
- [Usenet para principiantes](usenet-for-beginners.md) explica los proveedores, los indexadores y los NZB
- [Encuentra tu token de API de Real-Debrid](real-debrid-api-token.md) y resuelve los errores de inicio de sesión
- [Revisa qué incluye el patrocinio](sponsorship.md)

## Encuentra y comparte lanzamientos con DMM {#dmm}

- [Iniciar sesión, buscar y añadir una versión](../dmm/index.md)
- [Usar TorBox en DMM](../dmm/torbox.md)
- [Compartir o importar listas de hashes](../dmm/hashlists.md)
- [Usar DMM Mobile en Android y Fire TV](../dmm/android.md)
- [Añadir botones de DMM a Safari](../dmm/safari.md)

## Configura una biblioteca con zurg {#zurg}

- [Instala zurg](../zurg/setup/index.md) en [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) o [Windows](../zurg/setup/windows.md)
- [Añade un proveedor](../zurg/providers/index.md) o [configura Usenet](../zurg/guides/usenet.md)
- [Monta Real-Debrid como una unidad](../zurg/guides/mount-real-debrid.md)
- [Ejecuta zurg, Plex Media Server y rex con Docker Compose](../zurg/guides/docker-compose.md)
- [Usa una Raspberry Pi como host y una NVIDIA Shield como reproductor](raspberry-pi-shield.md)

## Mira en tu reproductor {#players}

### Plex

- **Con Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) o [ajustes y escaneos de Plex](../zurg/guides/plex.md)
- **Con rex** — [Mira tu biblioteca debrid en la app de Plex de tu TV](../rex/debrid-plex-tv.md)

### Jellyfin y Emby {#jellyfin-and-emby}

- [TorBox en Jellyfin](../zurg/guides/torbox-jellyfin.md) o [Usenet en Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Ajustes de Jellyfin](../zurg/guides/jellyfin.md) y [Informes de escaneo de Jellyfin y Emby](../zurg/guides/library-scan-report.md)

### Stremio

- [Envía un release desde DMM](../dmm/stremio.md) o [usa DMM Cast junto con Debridio](debridio-to-dmm-cast.md)
- [Busca en Usenet con el addon de Stremio de zurg](../zurg/guides/stremio.md)

## Ejecuta rex para apps de Plex {#rex}

- [Lee las preguntas frecuentes de rex](../rex/faq.md) antes de instalar
- [Explora los addons de la comunidad para IPTV, medios locales y video web](../rex/community-addons.md)
- Conecta [tu propia app](../rex/any-source.md), [addons de Stremio](../rex/stremio.md) o [zurg](../rex/with-zurg.md)
- Ejecuta [rex para Android](../rex/android.md) o [zurg+rex para Android y Google TV](../zurg/guides/android.md)
- Añade [TV en vivo](../rex/live-tv.md) o [música](../rex/music.md)
- [Comparte rex](../rex/sharing.md) o [deja que las apps descarguen directamente desde tu proveedor](../rex/direct-download.md)

## Automatiza búsquedas y solicitudes {#automation}

### Indexadores y clientes de descarga {#indexers-and-download-clients}

- [Añade DMM como indexador](../dmm/sonarr-radarr-indexer.md), [filtra los resultados en caché en Prowlarr](../dmm/prowlarr.md) o [compara los feeds de Torznab](../dmm/torznab-comparison.md)
- Usa zurg como cliente de descargas para [torrents](../zurg/guides/sonarr-radarr-torrents.md) o [Usenet](../zurg/guides/sonarr-radarr.md)
- [Deja que zurg busque para Sonarr y Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Sigue listas en Sonarr y Radarr](../zurg/guides/import-lists.md)
- [Configura Whisparr](../zurg/guides/whisparr.md)

### Listas de seguimiento y solicitudes {#watchlists-and-requests}

- [Usa la lista de deseados de DMM](../zurg/guides/dmm-wanted.md) o [envía las solicitudes de Seerr a DMM](../dmm/seerr.md)
- [Conecta tu lista de seguimiento de Plex](../zurg/guides/plex-watchlist.md) o [usa tus propios indexadores con Seerr y zurg](../zurg/guides/acquisition.md)

## Organiza tu biblioteca {#organize-your-library}

- [Organizar archivos en `__magic__`](../zurg/guides/magic.md) o [renombrar archivos y releases](../zurg/guides/renaming.md)
- [Exportar e importar bibliotecas debrid locales](../zurg/guides/local-libraries.md)
- [Añadir subtítulos con Bazarr](../zurg/guides/subtitles.md) o [crear colecciones con Kometa y rex](../rex/kometa.md)

## Compara herramientas y mueve una biblioteca {#migration}

- [Compara zurg con otros servidores](../zurg/compare.md) o [compara las alternativas de NZBDav para Plex](nzbdav-alternatives.md)
- [Pásate desde plex_debrid](plex-debrid-migration.md)
- [Planifica tu migración a zurg](../zurg/migrate/index.md) antes de cambiar desde [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) o [streamnzb](../zurg/migrate/streamnzb.md)
- [Pásate de Plex a rex](../rex/from-plex.md) y [trae tu historial de visualización](../rex/import-watched.md)

## Crea un addon de rex {#build-a-rex-addon}

- [Aprende cómo funcionan los addons](../rex/addons.md)
- Sigue un tutorial para [videos caseros](../rex/addon-home-videos.md), [música](../rex/addon-music.md) o [IPTV](../rex/addon-iptv.md)
- [Añade subtítulos, capítulos y listas de reproducción](../rex/addon-more.md)

## Solución de problemas y ayuda {#help}

- [Stremio dice «Torrent is being downloaded to debrid»](torrent-being-downloaded-to-debrid.md)
- [Sonarr dice «Downloaded - Waiting to Import»](sonarr-stuck-importing.md)
- [Pide ayuda con DMM, zurg o rex](remote-help.md)
