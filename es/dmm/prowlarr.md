# ¿Cómo consigo resultados de debrid en caché en Prowlarr? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Añade **Generic Torznab** en Prowlarr. Para Real-Debrid, pega `https://debridmediamanager.com/api/torznab/rd/cached` en **Url** y tu clave de API de DMM en **API Key**. La terminación `/cached` limita este feed a las versiones que DMM tiene registradas como cacheadas.

Prowlarr gestiona el indexador en Sonarr y Radarr. Si solo usas una de las dos aplicaciones, puedes [añadir DMM directamente](sonarr-radarr-indexer.md). En cualquier caso, usa un cliente de descarga independiente, como [zurg](../zurg/guides/sonarr-radarr-torrents.md), para las descargas.

## Mira la configuración {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Míralo en YouTube en [inglés](https://youtu.be/Kol1vlQkDk4) o en [portugués brasileño](https://youtu.be/chyWrwBz2yg).

## 1. Añade el feed {#1-add-the-feed}

1. Consigue tu clave de API de DMM en la [página de Torznab](https://debridmediamanager.com/torznab). Necesitas un [patrocinio](../guides/sponsorship.md) activo.
2. En Prowlarr abre **Indexers**, pulsa **Add Indexer** y busca **Generic Torznab**. Selecciona el resultado de torrent.

![Ventana Add Indexer de Prowlarr filtrada a una sola fila Generic Torznab](../assets/prowlarr/pick.webp)

3. Ponle al feed un nombre reconocible, como `DMM RD cached`. Deja **Enable** activado. Usa el perfil de sincronización **Standard** y deja **Tags** en blanco para la primera prueba.
4. Elige una URL. Si **API Path** está visible, déjalo en `/api`. Prowlarr añade esa ruta a la URL.

| Proveedor | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

En el caso de TorBox, primero usa **Link a provider key** en la página Torznab de DMM. El campo de Prowlarr sigue pidiendo tu clave de DMM. [Otros proveedores y opciones de feed](sonarr-radarr-indexer.md#which-feed)

![Ajustes de Generic Torznab con un nombre de ejemplo, el feed de Real-Debrid y una clave de marcador de posición](../assets/prowlarr/feed.webp)

5. Introduce la clave, pulsa **Test** y guarda cuando la prueba tenga éxito. La captura usa un marcador de posición. No incluyas tu clave real en las capturas de pantalla.
6. En **Search**, busca un título y comprueba qué indexador ha aportado cada resultado. Otros indexadores activados pueden seguir devolviendo versiones no cacheadas. [Compara los dos feeds de DMM](torznab-comparison.md) si esperabas un número distinto de resultados.

## 2. Conecta Sonarr y Radarr {#2-connect-sonarr-and-radarr}

Abre **Settings** → **Apps**. Si una app ya está conectada, revisa sus ajustes en lugar de añadirla de nuevo. Si no, pulsa **+** debajo de **Applications** y selecciona la app.

| Campo | Qué va ahí |
|---|---|
| Prowlarr Server | La dirección que usa la otra app para llegar a Prowlarr |
| Sonarr Server or Radarr Server | La dirección que usa Prowlarr para llegar a esa app |
| API Key | La clave propia de la app receptora, en **Settings** → **General** |

En una red Docker compartida con servicios llamados `prowlarr`, `sonarr` y `radarr`, usamos `http://prowlarr:9696`, `http://sonarr:8989` y `http://radarr:7878`. Usa los nombres y puertos internos de tu propia red. En contenedores separados, `localhost` apunta al propio contenedor que hace la llamada.

En instalaciones nuevas usamos **Full Sync**. Así Prowlarr puede sobrescribir los cambios que hagas a sus indexadores dentro de Sonarr o Radarr. Revisa [las opciones de sincronización de Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) antes de cambiar una instalación existente. Prueba y guarda cada app.

![Prowlarr mostrando Sonarr y Radarr en Applications, cada uno con Full Sync](../assets/prowlarr/apps.webp)

## 3. Comprueba ambos extremos {#3-check-both-ends}

Pulsa **Sync App Indexers** en Prowlarr. Abre **Settings** → **Indexers** en Sonarr y Radarr. Busca `DMM RD cached (Prowlarr)` y prueba ese indexador. Una prueba correcta en Prowlarr solo comprueba la primera conexión.

Si la entrada no aparece, revisa la conexión con la app y las etiquetas (tags) de la app y del indexador. Si la entrada pasa su prueba pero una descarga terminada se queda en la cola, [revisa la ruta de importación](../guides/sonarr-stuck-importing.md).

**Probado el 12 de diciembre de 2026.** Prowlarr 2.5.2.5491 devolvió cinco resultados para *Sintel*, cada uno con 100 seeders. Radarr encontró los mismos cinco a través de Prowlarr. La fuente sincronizada pasó las pruebas en Sonarr 4.0.20.3014 y Radarr 6.3.0.10514. La prueba usó la fuente en vivo de Real-Debrid a través de un relé local que proporcionó la clave de prueba. Ambas URL devolvieron sus capacidades Torznab. No hicimos ninguna búsqueda en TorBox ni enviamos una descarga.
