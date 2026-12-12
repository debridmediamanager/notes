# Guías {#guides}

Cada guía de este sitio, por proyecto.

## General

- [Migrar desde plex_debrid](plex-debrid-migration.md) y revisar una segunda biblioteca antes de cambiar
- [Raspberry Pi y NVIDIA Shield](raspberry-pi-shield.md) para un host Pi y un reproductor Shield
- [Alternativas a NZBDav para Plex](nzbdav-alternatives.md) con primeras lecturas y saltos medidos
- [Sonarr esperando para importar](sonarr-stuck-importing.md) con rutas de Docker y la advertencia de Sample
- [Elige tu configuración](choose-your-setup.md): mapas de rutas y cuándo usar DMM, zurg, rex, Kodi, Stremio, Nuvio o los plugins de Jellyfin/Emby
- [Qué hace cada parte](glossary.md): una línea para cada pieza de DMM, zurg y rex, y las palabras de las guías
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): qué significa esa pantalla verde en Stremio y qué hacer
- [Tu token de API de Real-Debrid](real-debrid-api-token.md): dónde conseguirlo, dónde lo piden DMM y zurg, y qué significan `bad_token` y los demás errores
- [Usenet para principiantes](usenet-for-beginners.md): proveedor, indexador y NZB, qué tienes que comprar y cómo encajan zurg y DMM
- [Una biblioteca de Real-Debrid en Plex](real-debrid-plex.md): las carpetas `movies` y `shows` de zurg en Plex Media Server, por sistema, y los problemas habituales
- [Montar Real-Debrid como unidad](../zurg/guides/mount-real-debrid.md): gratis con la compilación pública de zurg, en Linux, Windows y Docker
- [TorBox con Jellyfin](../zurg/guides/torbox-jellyfin.md): la carpeta de zurg o el plugin TB zurg
- [Reproducir Usenet en Plex](../zurg/guides/usenet-plex.md): zurg lee cada lanzamiento de tu proveedor mientras Plex lo reproduce
- [Reproducir Usenet en Jellyfin](../zurg/guides/usenet-jellyfin.md) con el plugin NZB o un montaje compartido
- [Biblioteca debrid en Plex en tu TV](../rex/debrid-plex-tv.md): rex, sin ningún servidor Plex que guarde los archivos
- [Indexador para Sonarr y Radarr](../dmm/sonarr-radarr-indexer.md): los feeds Torznab y Newznab de DMM con zurg como cliente de descarga
- [Obtener ayuda](remote-help.md) con zurg y rex: dónde preguntar, qué incluir y ayuda remota para patrocinadores
- [Qué te da un patrocinio](sponsorship.md): cada ventaja y dónde configurarla, o cómo ganar las de DMM en el tablero de solicitudes

## DMM

- [Resultados en caché en Prowlarr](../dmm/prowlarr.md) con Sonarr y Radarr
- [Compara los feeds Torznab](../dmm/torznab-comparison.md) usando cuatro películas abiertas
- [Qué es DMM y cómo usarlo](../dmm/index.md): iniciar sesión, buscar, los botones de un release y tu biblioteca
- [DMM Mobile para Android](../dmm/android.md) para teléfonos, tabletas, Android TV y Fire TV
- [DMM en Stremio](../dmm/stremio.md): reproduce en Stremio con el addon DMM Cast, y qué hacer cuando algo falla
- [Prueba DMM Cast junto con Debridio](debridio-to-dmm-cast.md) para elegir un release concreto en Stremio y seguir usando tu addon de descubrimiento.
- [Listas de hashes](../dmm/hashlists.md): encuentra listas compartidas, añádelas a tu biblioteca de debrid y comparte las tuyas
- [TorBox en DMM](../dmm/torbox.md): iniciar sesión, qué hace cada plan, Instant TB, Cast y cómo enviar releases de Usenet a TorBox Pro
- [Botones de DMM en Safari](../dmm/safari.md): la extensión del navegador como userscript en Mac, iPhone y iPad
- [Seerr a través de DMM](../dmm/seerr.md)
- [Indexador para Sonarr y Radarr](../dmm/sonarr-radarr-indexer.md): los feeds Torznab y Newznab de DMM
- [Lista de deseados de DMM](../zurg/guides/dmm-wanted.md): zurg obtiene lo que pulsas en **Want**

## zurg

- [Montar Real-Debrid en Unraid](../zurg/setup/unraid.md) con la plantilla pública de zurg y un montaje de contenedor de medios de solo lectura
- [Montar Real-Debrid como unidad](../zurg/guides/mount-real-debrid.md)
- [TorBox con Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [Transmitir Usenet en Plex](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr y Radarr para Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr y Radarr para torrents](../zurg/guides/sonarr-radarr-torrents.md)
- [Listas en Sonarr y Radarr](../zurg/guides/import-lists.md)
- [Búsquedas de zurg para Sonarr y Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Subtítulos con Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_magic\_\_](../zurg/guides/magic.md)
- [Renombrado](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Un archivo de Docker Compose](../zurg/guides/docker-compose.md): zurg, Plex Media Server y rex en una sola máquina Linux
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Informe de escaneo de bibliotecas de Jellyfin y Emby](../zurg/guides/library-scan-report.md)
- [El addon de Stremio](../zurg/guides/stremio.md)
- [Lista de seguimiento y Seerr](../zurg/guides/acquisition.md)
- [Lista de seguimiento de Plex](../zurg/guides/plex-watchlist.md)
- [Lista de deseados de DMM](../zurg/guides/dmm-wanted.md)
- [Bibliotecas locales](../zurg/guides/local-libraries.md)
- [Android y Google TV](../zurg/guides/android.md)
- [Migrar desde otra herramienta](../zurg/migrate/index.md)

## rex

- [Preguntas sobre rex](../rex/faq.md): antes de instalar
- [rex con tu propia app](../rex/any-source.md)
- [rex con tus addons de Stremio](../rex/stremio.md)
- [rex con zurg](../rex/with-zurg.md)
- [Biblioteca de debrid en Plex en tu TV](../rex/debrid-plex-tv.md): rex sin un servidor de Plex que tenga los archivos
- [rex para Android](../rex/android.md): gratis. Para patrocinadores, [zurg+rex](../zurg/guides/android.md), un servidor de Plex en tu móvil, también conecta tu biblioteca de debrid y de Usenet a rex
- [TV en vivo con rex](../rex/live-tv.md)
- [Música con rex](../rex/music.md)
- [Pasar de Plex a rex](../rex/from-plex.md)
- [Comparte rex con familia y amigos](../rex/sharing.md)
- [Crear addons para rex](../rex/addons.md)
  - [Tutorial: addon de videos caseros](../rex/addon-home-videos.md)
  - [Tutorial: addon de música](../rex/addon-music.md)
  - [Tutorial: addon de IPTV](../rex/addon-iptv.md)
  - [Más sobre tu addon](../rex/addon-more.md)
- [Trae tu historial de vistos](../rex/import-watched.md)
- [Kometa con rex](../rex/kometa.md)
- [Las apps descargan desde tu proveedor](../rex/direct-download.md)
