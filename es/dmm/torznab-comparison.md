# ¿Qué indexador Torznab debo usar con Real-Debrid? {#which-torznab-indexer-should-i-use-for-real-debrid}

Para Sonarr o Radarr, empieza con el **feed solo de cacheados de DMM** si solo quieres releases que DMM registra actualmente como disponibles en Real-Debrid. Para un título raro sin resultados, revisa el feed completo antes de cambiar el resto de tu configuración. Ambos feeds requieren [patrocinio](../guides/sponsorship.md).

| Tu objetivo | URL a usar | Compromiso |
|---|---|---|
| Evitar esperar a que termine un torrent | `https://debridmediamanager.com/api/torznab/rd/cached` | Menos resultados. Un registro de caché puede quedar desactualizado. |
| Ver qué más está disponible | `https://debridmediamanager.com/api/torznab/rd` | Incluye releases no cacheados. Una descarga puede tardar en terminar o fallar si nadie la comparte. |

DMM es el indexador en ambos casos. Añádelo [directamente a Sonarr o Radarr](sonarr-radarr-indexer.md) o [gestionarlo con Prowlarr](prowlarr.md). Si ya usas Prowlarr, mantén una sola copia del feed allí para poder cambiarlo en un único lugar.

## ¿Qué cambia al añadir /cached? {#what-changes-when-you-add-cached}

Para *Sintel*, la primera página del feed completo de Real-Debrid contenía 100 lanzamientos. Cinco tenían la marca de caché de DMM. El feed filtrado devolvió cinco. Para *Tears of Steel*, el feed completo de AllDebrid devolvió 69 lanzamientos, y el feed filtrado no devolvió ninguno. En ambos casos el indexador funcionaba.

Cada celda muestra **resultados solo en caché / resultados del feed completo** en la primera página. Consultamos DMM el 12 de diciembre de 2026.

| Película | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Revisa tus propios resultados {#check-your-own-results}

1. Elige una película. Usa un solo proveedor para ambas búsquedas y mantén los mismos filtros de categoría y calidad.
2. Ejecuta una búsqueda interactiva usando solo el feed en caché. Anota el número de resultados y comprueba qué indexador los devolvió.
3. Compara con la misma búsqueda usando el feed completo. Si tienes las búsquedas automáticas activadas, usa un perfil de prueba aparte para que un feed más amplio no pueda provocar una descarga no deseada.
4. Busca **100 seeders** en los resultados de DMM. DMM usa este valor como marcador de caché. No cuenta las personas que comparten el archivo. Otros indexadores pueden usar este campo de forma distinta.

Que ambos feeds devuelvan cero dice poco. Revisa el ID de la película, las categorías y la [prueba del indexador](sonarr-radarr-indexer.md#when-something-is-wrong) antes de concluir que el proveedor no tiene nada.

## Cómo lo contamos {#how-we-counted}

Hicimos 24 solicitudes Torznab en vivo. Usamos `t=movie`, un límite de 100 en la primera página e IDs de IMDb `1727587`, `1254207`, `2285752` y `0807840`, en el orden de la tabla. Para cada película y proveedor contamos los elementos RSS del feed completo y después los del feed solo con caché. En las 12 parejas, el recuento filtrado coincidió con el número de elementos marcados con 100 seeders en la primera página completa.

Estos son los registros de DMM de cuatro películas. Una página de 100 puede tener más resultados más allá de ella. No pedimos archivos a los proveedores, no verificamos la reproducción ni medimos su catálogo completo. La muestra es demasiado pequeña para clasificar suscripciones.
