# TorBox alojado Usenet {#torbox-hosted-usenet}

`type: torbox_nzb`

Con un plan TorBox Pro, TorBox hace la parte de Usenet por ti. zurg publica los archivos `.nzb` de su directorio de vigilancia en tu cuenta de TorBox. TorBox descarga cada release, la repara y la sirve como cualquier otra descarga de TorBox. zurg muestra lo que TorBox ha descargado en el montaje junto a todo lo demás. No necesitas una cuenta de servidor de noticias y ningún artículo de Usenet se decodifica en tu máquina.

Esto no es el [servidor de noticias de TorBox](torbox-news-server.md). Ese es un inicio de sesión para el backend `nzb`, que lee los artículos por sí mismo y se explica en [Usenet](usenet.md). Tampoco es una entrada `torbox`. Esa lista tus torrents, y la página de [TorBox](torbox.md) la explica.

## Lo que necesitas {#what-you-need}

- **Un plan TorBox Pro.** Un plan inferior no acepta NZB.
- **Tu clave API de TorBox** desde [torbox.app/settings](https://torbox.app/settings).
  Es la misma clave que usa una entrada `torbox`.
- **Una versión nightly reciente de zurg.** Las nightly requieren una suscripción de patrocinio activa.
- **Un host normal.** zurg+rex en Android, un servidor Plex en tu teléfono, no tiene backend `torbox_nzb`. En un dispositivo Android, reproduce los NZB alojados en TorBox a través de TorBox Cast de DMM o del addon de Kodi.

## Configúrala {#configure-it}

La entrada acepta un `token`; no hay bloque `nntp`. No se puede definir `watchlist` en ella, porque una cuenta NZB no puede añadir torrents.

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

En una instalación nueva del contenedor, guarda primero tu clave en `~/zurg/secrets/torbox` y luego deja que el setup la lea.

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

En una instalación que ya tiene un `config.yml` también puedes usar **Add provider** en el Dashboard, en `http://localhost:9999/config/`, y elegir `torbox_nzb`. En cualquiera de los dos casos, reinicia zurg.

```bash
docker compose restart zurg
```

## Cómo entran los NZB {#how-nzbs-get-in}

Todo lo que llega a una entrada `nzb` llega a esta de la misma manera; la acción TorBox de DMM es el único camino que se salta zurg.

- **El directorio de vigilancia.** Suelta un archivo en `nzbs/` junto a la configuración (`~/zurg/nzbs/` en el host, `/config/nzbs/` en el contenedor). zurg lo envía a TorBox.
- **Sonarr y Radarr** a través del endpoint compatible con SABnzbd de zurg. Consulta [Sonarr and Radarr for Usenet](../guides/sonarr-radarr.md).
- **Adquisición.** Los indexadores Newznab, DMM Wanted y las watchlists lo alimentan. Consulta [Acquisition](../guides/acquisition.md).
- **La acción TorBox de DMM** sobre un resultado de Usenet envía el NZB directamente a TorBox. La release también aparece en zurg, pero zurg no guarda ningún NZB de ella, así que el botón de reparación no puede volver a descargarla una vez que TorBox la elimine.

Si TorBox no puede obtener un post, se lo notifica a Sonarr o Radarr como una descarga fallida. El cliente pone la release en la lista de bloqueo y vuelve a buscar.

## Qué difiere de `nzb` {#what-differs-from-nzb}

- **Sin cuenta de noticias.** No hay una asignación de conexiones que ajustar ni retención de proveedores que considerar. El propio spool de TorBox decide desde dónde se puede descargar una publicación.
- **Aquí no se decodifican artículos.** TorBox descarga la versión completa. La descarga de artículos, la reparación con PAR2, la caché de artículos y las comprobaciones de artículos no se aplican; la caché de disco de archivos decodificados sí. Una descarga se comprueba según si TorBox la ha obtenido.
- **Una caché de 30 días.** Un lanzamiento que otra persona ya descargó en TorBox está listo al instante. TorBox elimina un lanzamiento 30 días después de haberlo almacenado en caché. El botón de reparación del panel lo vuelve a descargar enviando de nuevo su NZB, así que conserva los archivos en `nzbs/`. zurg nunca vuelve a enviarlos por su cuenta, porque TorBox considera abuso las descargas repetidas sin supervisión.
- **Tus descargas se conservan.** Desde el nightly del 28 de diciembre de 2026, al eliminar un lanzamiento, o su NZB de `nzbs/`, también se elimina la descarga que zurg envió a TorBox. Una descarga del mismo NZB que ya estaba en la cuenta antes se conserva y, desde entonces, aparece como lo que es. Antes de cada envío, zurg consulta la cuenta y su cola para distinguir ambos casos. Cuando no puede distinguirlos, solo elimina la descarga una vez que ha fallado o caducado; una que funciona se conserva y mantiene su ranura o su lugar en la cuenta hasta que la borres en TorBox. Esto aplica a los NZB enviados por una versión anterior de zurg y a una descarga que esperó en la cola de TorBox antes de empezar. El registro indica cada una que se conserva.
- **Una ranura por NZB en curso.** Un envío que TorBox todavía está descargando ocupa una de las ranuras activas de tu plan. Una entrada `torbox` con la misma clave usa esas mismas ranuras para sus torrents.
- **60 envíos por hora.** TorBox acepta esa cantidad de NZB nuevos por hora y por clave. Un gran volumen pendiente, como un `nzbs/` completo en el primer arranque, tarda varias horas en procesarse.

## Tomando solo lo que TorBox ya tiene {#taking-only-what-torbox-already-holds}

`cached_only` está desactivado por defecto, y TorBox descarga cada NZB que le llega. Con `cached_only: true`, cada NZB se envía con `add_only_if_cached` de TorBox, así que TorBox solo acepta un release que ya tiene en caché, y ese release está listo en cuanto TorBox muestra sus archivos. Si no lo tiene, TorBox no crea nada: ni descarga, ni entrada en la cola, ni hueco ocupado. El release aparece como fallido con el mensaje "not cached: TorBox does not have this NZB cached and cached_only is on". Sonarr y Radarr ven una descarga fallida en el historial de SABnzbd, así que la añaden a la lista de bloqueo y vuelven a buscar. La adquisición pasa al siguiente release y no cuenta el fallo como información para DMM sobre ese release. Un NZB que tú mismo hayas puesto en `nzbs/` sigue apareciendo como fallido. Un fallo no se vuelve a enviar hasta que cambie el archivo o se reinicie zurg, porque ese intento también gasta uno de los 60 envíos por hora. El botón de reparación del panel siempre envía sin la marca, porque sirve precisamente para que TorBox vuelva a descargar un release.

## Una cuenta NZB por instancia {#one-nzb-account-per-instance}

Una instancia toma una entrada `nzb` o una entrada `torbox_nzb`, nunca ambas. Si pusieras las dos, cada archivo de `nzbs/` aparecería listado dos veces. Para usar ambas, dale a la otra clase una instancia propia con su propio directorio de trabajo. Si ambas tienen `dmm_api_key`, [desactiva la fuente `dmm-wanted` en una de ellas](../guides/dmm-wanted.md#two-zurgs-on-one-key), o cada título de Wanted se pedirá dos veces. Cualquiera de las dos puede convivir con tus cuentas de debrid.

El addon de Stremio de zurg envía su elección a la cuenta NZB que tenga la instancia. Con `torbox_nzb`, si TorBox ya tiene un release, arranca dentro del tiempo de espera del addon siempre que no haya otra publicación NZB en espera. Si no está en caché, TorBox tiene que terminar primero la descarga, y eso tarda más de lo que el reproductor espera.

## Comprueba que funcionó {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

Con una sola cuenta, su propia carpeta se omite del listado raíz del montaje, así que el montaje muestra los mismos archivos bajo `__all__`. El nombre del directorio sigue al nombre de la entrada, que por defecto es su tipo.
