# Comparación de zurg, Decypharr, NzbDav, AltMount y Warpbox {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## ¿Qué pasa cuando un archivo deja de reproducirse? {#what-happens-when-a-file-stops-playing}

Un torrent puede seguir apareciendo en una cuenta de Real-Debrid después de que sus enlaces de archivo dejen de funcionar. zurg comprueba un enlace de muestra antes de marcar los archivos como reproducibles. Su worker de reparación puede volver a añadir una versión. Cuando la reparación está activada y ninguna de las cuentas que tienen un torrent puede recuperarlo, zurg ofrece su hash a las otras cuentas configuradas y guarda una copia si alguna ya lo tiene en caché. Un fallo permanente también le da a la limpieza de papelera de Plex de zurg un motivo para eliminar la entrada de biblioteca que falta, sin esperar el periodo de gracia habitual. [Guía de Real-Debrid](providers/realdebrid.md) · [Reparación y recuperación entre cuentas](internals/architecture.md#repair) · [Limpieza de papelera de Plex](internals/plex-trash-sweep.md)

Una adición a Real-Debrid puede devolver `451 infringing_file` por dos motivos distintos. zurg comprueba el nombre de la versión frente a las reglas conocidas de nombres de archivo del proveedor. Su endpoint compatible con qBittorrent puede rechazar de inmediato una captura que coincida, para que Sonarr o Radarr prueben otra versión. Una ráfaga de adiciones en la cuenta puede producir la misma respuesta con un nombre limpio. En ese caso, zurg espera antes de volver a intentarlo. [Límites de Real-Debrid](providers/realdebrid.md#limits-worth-knowing)

| Servidor | Para qué encaja |
|---|---|
| zurg nightly | Monta archivos de cuentas debrid y de Usenet a la vez. Usa el endpoint compatible con qBittorrent para las capturas de torrents y el compatible con SABnzbd para los NZB. [Guías de proveedores](index.md#providers) |
| Decypharr | Gestiona debrid y Usenet en una sola pasarela con las APIs de qBittorrent y SABnzbd para los arrs. Su montaje tiene directorios separados para los trabajos de torrent y de NZB. [Decypharr](https://github.com/sirrobot01/decypharr) · [Estructura de montaje](migrate/decypharr.md) |
| NzbDav | Explora NZB por WebDAV y los envía mediante una API compatible con SABnzbd. Sus comprobaciones de estado pueden activar el reemplazo de contenido retirado de un proveedor de noticias. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Estructura de montaje](migrate/nzbdav.md) |
| AltMount | Monta una biblioteca de Usenet como sistema de archivos virtual. Si ya lo usas para packs de temporada o RAR almacenados, compara su rendimiento con esos tipos de archivo en la tabla de abajo. [AltMount](https://github.com/kipsilabs/altmount) · [Estructura de montaje](migrate/altmount.md) |
| Warpbox | Expone una biblioteca de TorBox por WebDAV. Guarda en caché los enlaces de descarga y pone en cola las peticiones a la API cuando un escaneo abre muchos archivos. [Warpbox](https://github.com/mainlink0435/warpbox) |

En una cuenta de TorBox, zurg también reparte el presupuesto de peticiones a la API y pone en cola las conexiones excesivas a cada host de CDN. Esos límites cubren operaciones distintas. Un `429` al resolver un enlace puede obligar a esperar el enfriamiento de la cuenta. [Límites de TorBox](providers/torbox.md#limits-worth-knowing)

## Rendimiento de lectura de Usenet {#usenet-read-performance}

DMM ejecutó la ronda 11 de sus pruebas con compilaciones del 7 al 8 de septiembre de 2026, en cuatro núcleos dedicados y con diez conexiones NNTP por destino. El "cold open" mide el tiempo que tarda en leerse el primer megabyte. Estas son las medianas publicadas para las cinco entradas que sirvieron la mayoría de destinos. Decypharr sirvió cuatro. La tabla muestra los cuatro servidores de esta comparación que participaron en la ronda. El informe también incluye InfiniDysk y un lector NNTP directo. Warpbox quedó fuera de esta prueba. [Métodos, compilaciones y resultados de la ronda 11](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| Compilación de septiembre | Lectura secuencial (MB/s) | Cold open (s) | Lectura de RAR almacenado (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (probado como NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg registró la velocidad secuencial mediana más alta y el cold open mediano más corto. AltMount fue el más rápido con el RAR almacenado. En la entrada de archivo dañado, el arnés volvió a leer en cada montaje un archivo sano que ya estaba en la caché. Esa lectura en caliente influye en las medianas publicadas. Para comparar cargas de trabajo parecidas a tu biblioteca, usa las filas de cada publicación por separado. [Correcciones y resultados sin procesar](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## ¿zurg público o nightly para patrocinadores? {#public-zurg-or-sponsor-nightly}

La versión pública v1.0.1 mantiene el soporte de montaje y reparación de zurg para Real-Debrid. Elige la versión nightly del sponsor si necesitas otros proveedores de debrid, Usenet directo o las interfaces de qBittorrent y SABnzbd descritas arriba. Para los NZB protegidos con contraseña, la nightly puede transmitir archivos sin comprimir dentro de archivos RAR5 cifrados, incluidos los que tienen cabeceras cifradas, siempre que el NZB incluya la contraseña. También admite conjuntos 7z sin comprimir con cabeceras cifradas. Rechaza el cifrado RAR4 y los conjuntos 7z en los que solo están cifrados los contenidos. [Notas de la versión pública v1.0.1](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Guía de Usenet](guides/usenet.md)
