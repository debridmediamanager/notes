# ¿Qué indexador debo usar en Sonarr y Radarr para debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Usa el **feed Torznab de DMM** con **zurg** como cliente de descarga. El feed muestra las versiones que tu servicio debrid ya tiene en caché. Sonarr o Radarr capturan una y zurg la pone en tu cuenta debrid. El episodio o la película se importa unos segundos después. No se descarga nada y una captura nunca espera a un torrent sin seeders. Para Usenet, el feed **Newznab** de DMM hace el mismo trabajo. Ambos feeds son para [patrocinadores de DMM](../guides/sponsorship.md) y requieren tu clave de API de DMM.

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

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| **Test** dice `Invalid API Key` | La API key de DMM está mal o cortada. Cópiala de nuevo desde la [página Torznab](https://debridmediamanager.com/torznab) de DMM o desde [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM también rechaza una key cuyo patrocinio haya caducado. Renuévalo en gatekeeper. |
| `Invalid API Key` en el feed de TorBox, Premiumize u Offcloud, aunque la key funcione en los demás | Tu key de ese servicio no está vinculada. DMM responde `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Vincúlala en **Link a provider key** de la [página Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | La URL termina en `/api`. Sonarr y Radarr añaden el **API Path** por su cuenta. Quita `/api` de la URL. |
| Una búsqueda no encuentra nada | DMM todavía no tiene ningún release en caché de ese título en tu servicio. Prueba la URL sin `/cached`, o busca el título en [DMM](https://debridmediamanager.com). |
| Las descargas fallan o nunca se importan | Eso es el cliente de descarga. Mira la solución de problemas en [Sonarr y Radarr con torrents](../zurg/guides/sonarr-radarr-torrents.md). |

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
