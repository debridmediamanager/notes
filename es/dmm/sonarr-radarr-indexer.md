# ¿Qué indexador debo usar en Sonarr y Radarr para debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Usa **DMM como indexador** y **zurg como cliente de descargas**. DMM busca lanzamientos. zurg recibe una solicitud de descarga, la añade a tu proveedor y pone los archivos disponibles para importarlos. Ambas funciones requieren un [patrocinio](../guides/sponsorship.md).

Por ejemplo, una búsqueda en Radarr con `/rd/cached` devuelve los lanzamientos que DMM tiene registrados como en caché en Real-Debrid. Con `/rd` también ves los lanzamientos que no están en caché. Un acierto de caché describe lo que DMM sabe en el momento de la búsqueda. El proveedor, aun así, tiene que aceptar la descarga.

## ¿Qué feed? {#which-feed}

Cada feed es una URL. Pon la de tu servicio en Sonarr, Radarr o Prowlarr:

| Tu servicio | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Los feeds de Real-Debrid, AllDebrid y Debrid-Link salen de los registros propios de DMM. TorBox, Premiumize y Offcloud necesitan que antes vincules tu clave de ese servicio: en la [página Torznab](https://debridmediamanager.com/torznab) de DMM usa **Link a provider key**.

Cada release en caché muestra **100 seeders**. Si quitas `/cached` de la URL, obtienes todos los releases que DMM conoce, primero los que están en caché. Un release que no está en caché tiene que descargarse en tu servicio debrid antes de poder reproducirse. La [página Torznab](https://debridmediamanager.com/torznab) de DMM enumera más combinaciones.

## Lo que necesitas {#what-you-need}

- **Un patrocinio.** Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Así obtienes tu clave de API de DMM. La misma clave de 64 caracteres funciona para Torznab y Newznab.
- **zurg como cliente de descarga.** zurg responde a Sonarr y Radarr como qBittorrent para torrents y como SABnzbd para Usenet. Ambos están en las compilaciones nocturnas de zurg, que vienen incluidas con el mismo patrocinio.

## Añade el feed a Sonarr o Radarr {#add-the-feed-to-sonarr-or-radarr}

1. En Sonarr o Radarr abre **Settings**, luego **Indexers**, y pulsa **+**.
2. Elige **Torznab**.
3. Rellena:
   - **Name**: `DMM`
   - **URL**: el feed de tu servicio de la tabla de arriba
   - **API Path**: `/api`
   - **API Key**: tu clave API de DMM
4. Pulsa **Test**. Una marca verde significa que DMM respondió. Pulsa **Save**.

Para Usenet elige **Newznab** en el paso 2 y usa `https://debridmediamanager.com/api/newznab` como URL. Lo demás es igual.

**¿Prefieres Prowlarr?** Abre **Indexers**, pulsa **Add Indexer** y elige **Generic Torznab**. Rellena **Url**, **API Path** y **API Key** de la misma manera, pulsa **Test** y guarda. Prowlarr luego pasa el feed a Sonarr y Radarr por sí mismo.

## Añade zurg como cliente de descarga {#add-zurg-as-the-download-client}

El indexador encuentra los releases. zurg es lo que los pone en tu cuenta de debrid y permite que Sonarr y Radarr los importen sin copiar nada.

- Torrents: [Sonarr y Radarr con torrents](../zurg/guides/sonarr-radarr-torrents.md). zurg responde como un qBittorrent.
- Usenet: [Sonarr y Radarr para Usenet](../zurg/guides/sonarr-radarr.md). zurg responde como un SABnzbd.

Con las dos cosas configuradas, una descarga del feed de Real-Debrid estaba en la biblioteca de Radarr 10 segundos después de enviarla.

## ¿Dónde se detuvo la solicitud? {#where-did-the-request-stop}

1. **Búsqueda.** Revisa el historial del indexador en la aplicación que envió la solicitud. Un `429` de Torznab de DMM significa que se alcanzó un límite de solicitudes. Los [límites de Torznab](https://debridmediamanager.com/torznab) normalmente permiten 20 búsquedas por minuto por patrocinio. Una clave compartida por Sonarr y Radarr tiene un único presupuesto. Pausa las búsquedas repetidas y deja que pase la ventana antes de volver a intentar un título.
2. **Caché.** Si la búsqueda funcionó pero devolvió resultados vacíos, compara el mismo título con y sin `/cached`. Si aparece un resultado solo en el feed más amplio, es que el filtro de caché lo excluyó. Si ambos están vacíos, revisa el título, el proveedor y los demás filtros.
3. **Envío.** Si la versión apareció pero el cliente la rechazó, compara el historial del cliente de descargas y el registro de zurg en el momento de la solicitud. Comprueba qué servicio informó del error antes de cambiar la configuración del indexador.
4. **Importación.** Si el cliente terminó la descarga, revisa la ruta indicada cola de Sonarr o Radarr. El proceso de importación debe poder ver y leer esa ruta. En Docker, comprueba la ruta dentro del contenedor que realiza la importación. Consulta [la guía de importación de torrents](../zurg/guides/sonarr-radarr-torrents.md).

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| **Test** dice `Invalid API Key` | La clave API de DMM está mal o incompleta. Cópiala de nuevo desde la página [Torznab](https://debridmediamanager.com/torznab) de DMM o desde [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM también rechaza una clave cuyo patrocinio ha caducado. Renuévalo en gatekeeper. |
| `Invalid API Key` en el feed de TorBox, Premiumize u Offcloud, aunque la clave funcione en los demás | Tu clave de ese servicio no está vinculada. DMM responde `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Vincúlala en **Link a provider key** de la [página Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | La URL termina en `/api`. Sonarr y Radarr añaden la **API Path** por su cuenta. Quita `/api` de la URL. |

¿Sigues atascado? Pregunta en el foro **dmm-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Pedir ayuda](../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿Necesito Prowlarr? {#do-i-need-prowlarr}

No. Añade el feed directamente a Sonarr y Radarr. Prowlarr solo te ahorra escribirlo dos veces.

### ¿Necesito otros indexadores? {#do-i-need-other-indexers}

No para empezar. Más adelante puedes añadir tus propios indexadores de torrents junto a DMM. Un lanzamiento de ellos pasa por zurg de la misma forma.

### ¿Funciona Seerr con esto? {#does-seerr-work-with-this}

Sí. Seerr, Overseerr y Jellyseerr también pueden usar DMM en lugar de Sonarr y Radarr. Consulta [Seerr a través de DMM](seerr.md).

### ¿Hay un indexador gratuito de DMM? {#is-there-a-free-indexer-from-dmm}

Los feeds son una ventaja para patrocinadores. Sin uno, busca en [DMM](https://debridmediamanager.com) directamente y añade los lanzamientos a tu cuenta de debrid desde allí. Con Real-Debrid, la versión pública gratuita de zurg después [los monta como una unidad](../zurg/guides/mount-real-debrid.md) para Plex.
