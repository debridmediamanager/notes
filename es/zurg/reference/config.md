# Documentación de configuración de zurg {#zurg-configuration-documentation}

Este documento detalla todas las opciones de configuración disponibles para zurg. Configura estas opciones en tu archivo `config.yml`.

> **Consejo:** La mayoría de los ajustes se pueden configurar desde el **Dashboard** en `http://localhost:9999/config/`. La interfaz web ofrece una forma más sencilla de ver y modificar los ajustes sin tener que editar el archivo de configuración directamente.

## Migrar desde una configuración anterior a `providers` {#migrating-from-a-pre-providers-config}

Si tu configuración se escribió antes de que llegara el soporte para varias cuentas, sigue arrancando: las claves de nivel superior `token:`, `download_tokens:` y `strm_link_token:` se leen como lo único que podían describir: una sola cuenta de Real-Debrid. Al iniciar, se muestra una advertencia indicando que están obsoletas. Mover estas claves a una entrada de `providers` es el único cambio que necesita tu archivo de configuración, y puedes hacerlo cuando quieras. No se ha renombrado, cambiado de tipo ni eliminado ninguna otra clave.

Sin embargo, no es lo único que cambia. Algunas directivas mantienen su nombre y su valor, pero ahora deciden algo un poco distinto, porque el código que las lee cambió de lugar. Están recogidas en [Qué más cambia al actualizar](#what-else-changes-when-you-upgrade) más abajo. Vale la pena leerlo si filtras por archivos comprimidos, por etiquetas o por la fecha en que se añadió un lanzamiento.

### El único cambio que hay que hacer {#the-one-change-to-make}

Una sola cuenta de Real-Debrid solía ocupar tres claves de nivel superior. Ahora las tres van dentro de una única entrada `providers`.

Antes:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

Después:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

Borra las claves antiguas una vez movidas. Si las dejas junto a un bloque `providers` que ya configura Real-Debrid, se ignoran y el arranque muestra una advertencia sobre ellas, así que los dos nunca pueden discrepar en silencio sobre qué token está activo. El resto del archivo no necesita cambios: todas las demás claves conservan su nombre y significado, y una configuración cuyo único credencial era `token:` solo necesita esta edición.

No estás obligado a hacerlo. Una configuración sin migrar sigue arrancando: las tres claves se leen como una cuenta de Real-Debrid llamada `realdebrid`, y el arranque indica qué claves leyó y qué escribir en su lugar. Están obsoletas, no son compatibles: las nuevas funciones de cuenta solo están disponibles desde una entrada `providers`.

Las variables de entorno `TOKEN` / `RD_TOKEN` siguen funcionando y siguen creando una configuración automáticamente en el primer arranque.

### Lo que se volvió posible y que quizá quieras {#what-became-possible-that-you-may-want}

Nada de esto es obligatorio. Esto es lo que te da el bloque `providers`:

| Ya disponible | Dónde |
|---|---|
| Backends de TorBox, AllDebrid y Usenet, junto a Real-Debrid o en su lugar | [Cuentas](#accounts) |
| Varias cuentas del mismo servicio, diferenciadas por `name` | [Cuentas](#accounts) |
| `disabled: true` para dejar en pausa una cuenta sin borrar sus credenciales | [Cuentas](#accounts) |
| `watchlist: true` para elegir con qué cuenta se prueban primero las nuevas adiciones de torrents | [Cuentas](#accounts) |
| Filtros de directorio `provider:` / `not_provider:` y directorios por cuenta | [Directorios](#7-directories--filters) |
| `rd_cdn_host_preference` y `tb_cdn_host_preference` para elegir el CDN por servicio | [CDN y selección de host](#cdn--host-selection) |

Dos cambios menores que conviene conocer:

- `cdn_host_preference` sigue funcionando y sigue significando Real-Debrid. Ahora es un alias de `rd_cdn_host_preference`, que tiene prioridad si se definen ambos.
- Las credenciales de Plex del flujo de autenticación del Dashboard se guardan ahora en `config.yml` como `plex_server_url` y `plex_token`. Antes estaban en `data/plex.json`.

### Migrar a mano vs. desde el panel {#migrating-by-hand-vs-by-dashboard}

El Dashboard puede terminarlo por ti. Una configuración sin migrar se carga, así que el editor de providers es accesible y lista la cuenta de Real-Debrid con la que se leyeron tus claves de nivel superior. Al guardar cualquier cuenta, esas claves se mueven al bloque `providers` en disco. Editar el archivo a mano y reiniciar hace lo mismo, y es la única opción si la configuración no carga del todo.

Una cosa que el Dashboard ya no acepta: `POST /config` antes aceptaba `token`, `download_tokens` y `strm_link_token` como claves de nivel superior, y ahora responde `400 Unknown config option`. Las credenciales ahora se editan por cuenta. Cualquier script que maneje esas tres necesita actualizarse.

### Qué más cambia al actualizar {#what-else-changes-when-you-upgrade}

Cada directiva de abajo conserva su nombre, tipo y valor. Lo que cambió es el código que las lee, así que la misma configuración puede producir un resultado distinto. No hace falta editar nada aquí: esto es lo que cabe esperar, y qué cambiar solo si no estás de acuerdo con ello.

**Cada condición de una entrada de filtro debe cumplirse.** Antes se comprobaban en un orden fijo y la primera que se cumpliera determinaba la entrada, y `has_episodes` decidía la entrada por sí solo, así que `has_episodes` junto con `tags_match_any` en una misma entrada clasificaba todas las series sin importar sus etiquetas. Ahora, una entrada que combina condiciones necesita que se cumplan todas. Un directorio que dependía de que una entrada coincidiera con cualquiera de dos condiciones necesita dos entradas separadas, o bajo `or:`. Una entrada con un `id` sigue decidida por él, después de `provider` y `not_provider`.

**Los filtros ahora miran dentro de los archivos comprimidos.** `any_file_inside_regex`, `any_file_inside_contains`, `any_file_inside_size_gte`/`_lte`, sus formas `not_`, `has_episodes` e `is_music` solían evaluarse contra el propio archivo comprimido: una entrada llamada `Show.part01.rar`, con el tamaño de su volumen. Ahora, una vez que zurg ha listado un archivo comprimido, se evalúan contra su contenido: los nombres de archivo reales, sus tamaños reales y, a propósito, *no* el tamaño del propio archivo comprimido, que eclipsaba todo lo que había dentro. Un pack de temporada que aparecía como un único archivo enorme ahora coincide con `has_episodes`; `any_file_inside_regex: /\.mkv$/i` empieza a coincidir donde antes fallaba, y `any_file_inside_not_regex` deja de coincidir donde antes pasaba. Por otra parte, una versión en la que todos los archivos son `.rar`, `.r00` o `.par2` ya llega a los filtros, cuando antes iba directamente a `__unplayable__`.

Esto llega release a release, no todo de una vez: solo se aplica a los archivos que zurg ya ha listado, y los listados escritos por un parser anterior se descartan, así que un release se mueve la primera vez que algo lo abre. Si alguno de tus directorios depende de la lectura antigua, exprésalo sobre el nombre del archivo con `regex`/`not_regex`, que siguen coincidiendo con el nombre del release.

**Los filtros de etiquetas ya no detectan los lanzamientos que nunca se pudieron analizar.** Las etiquetas `zurg_*` vienen de ffprobe. Cuando no se pudo analizar nada, todas las tablas de niveles acababan en el valor más bajo y, aun así, el lanzamiento recibía las etiquetas `zurg_sdr`, `zurg_very_low_video_bitrate`, `zurg_very_low_audio_bitrate` y `zurg_0to20mins_duration`, que describían un archivo que nadie había medido. Esas etiquetas ya no se generan. Un filtro que mencione una de esas cuatro cambia de significado para los lanzamientos que no se pueden analizar: `has_tag`, `tags_match_all` y `tags_match_any` dejan de detectarlos, y, es lo que conviene revisar, `not_has_tag`, `tags_missing_all` y `tags_missing_any` **empiezan** a detectarlos. Los filtros que mencionan cualquier otro nivel no se ven afectados.

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` leen una marca de tiempo más antigua para los duplicados.** Cuando una misma versión aparece más de una vez, la entrada ahora muestra la hora de adición más temprana en lugar de la primera que se vio, así que una segunda copia de una versión antigua ya no hace que parezca recién añadida. Un directorio tipo `recent` puede dejar de incluir una versión que antes sí mostraba.

**El montaje guarda en caché los listados de directorios durante 12 horas.** `check_for_changes_every_secs` solía establecer `--dir-cache-time` de rclone, de modo que los listados caducaban cada 15 segundos por defecto. Ahora se mantienen 12h y zurg olvida explícitamente las entradas afectadas cada vez que cambia la biblioteca, lo que mantiene caliente la caché para los escaneos del servidor multimedia. Para volver atrás, sobrescríbelo directamente: `rclone_extra_args` tiene prioridad sobre cualquier flag integrado, salvo los de control remoto, union y WebDAV, que se rechazan.

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**Cada cuenta tiene un directorio `__<account>__`.** Se crea a partir del bloque `providers` y no del de `directories`, contiene todo lo que tiene esa cuenta, ignora tus filtros de directorios y fija las lecturas a esa cuenta. `directories` no puede ocultarlo. Con más de una cuenta aparece en la raíz del montaje. Las versiones anteriores a la nightly 2026.10.24.0551 también mostraban ahí la carpeta de una sola cuenta; a partir de esa nightly se omite de la lista de la raíz del montaje, porque `__all__` es la misma biblioteca. Las rutas HTTP y WebDAV directas, como `/http/__realdebrid__/`, siguen respondiendo. A través del montaje tampoco se resuelve ya, así que cualquier biblioteca o script que usara `__<name>__` debe apuntar a `__all__`.

**Dos lanzamientos que compartían nombre ahora son dos entradas.** Antes se fusionaban en una sola, y los archivos de un lanzamiento se mezclaban en silencio con los del otro. Al que no conserva el nombre original se le añaden seis caracteres de su info hash como sufijo: `Movie.2024 {a1b2c3}`. Esa cadena con sufijo es la que comparan `regex`, `not_regex`, `contains` y `not_contains`, así que un patrón con anclas no la encontrará. Por otro lado, las entradas diferenciadas por un nombre base duplicado se renombran una sola vez al actualizar, pasando de un id de archivo generado por la cuenta a una etiqueta derivada de la ruta.

**Los archivos `.strm` cambian de forma.** Con `serve_strm_files`, cada `.strm` que sirve el montaje cambia su contenido y el tamaño que se informa. La URL ahora apunta a la entrada de la biblioteca y no al enlace de una sola cuenta, así que sigue funcionando si falla un proveedor o tras una reparación. Un servidor multimedia ve cambiar cada `.strm`. Con `save_strm_files`, los archivos ya escritos se reescriben en su sitio con los mismos nombres la primera vez que arranca zurg, y el servidor multimedia recoge la nueva URL en su siguiente escaneo. La nueva forma va firmada con una clave secreta guardada en `data/strm_secret`. Si no se puede escribir ese archivo, zurg registra una advertencia y arranca igualmente, pero los enlaces dejan de resolverse tras el próximo reinicio. Conviene no ignorarlo.

**`load_dumped_torrents` no cargará un `dump/` anterior a la actualización.** Los torrents en caché ahora llevan la cuenta de la que vienen, y los que no tienen esa marca se omiten. La caché principal se vuelve a importar desde la cuenta en la siguiente actualización; `dump/` no tiene ninguna cuenta detrás, así que queda vacío y aparece un aviso en el log. Si lo necesitas, vuelve a exportarlo desde una instancia en ejecución.

**La reparación sigue otra ruta cuando `restrict_repair_to_cached` y `only_full_torrent_repair` están en false.** Ambas claves no cambian cuando están en `true`. Con ellas desactivadas —el valor por defecto— las estrategias por archivo y por lotes se sustituyeron por una única readición que nombra los archivos rotos. La intención es la misma, pero las peticiones a la cuenta son distintas.

**Cambios menores.** `ignore_renames` ahora también decide el nombre del `.zurgtorrent` en disco (se migra solo al cargarlo). `retries_until_failed` ahora limita los reintentos por uso justo de Real-Debrid, que antes se repetían sin límite. `auto_analyze_new_torrents: false` y un `ffprobe_binary` que falta ya no impiden la limpieza de caché, que antes se omitía junto con el análisis. Un filtro de tamaño que excluye el primer volumen de un archivo comprimido ahora oculta ese archivo comprimido por completo en lugar de recurrir a un volumen posterior. Los recursos estáticos sin autenticación pasaron de `/static/css/*` a `/static/*`; ninguna ruta que antes estaba protegida es ahora pública.

## Configuración de Windows {#windows-configuration}

Al ejecutar zurg en Windows, las rutas deben escribirse de otra forma:

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Puntos clave para Windows:**
- Usa comillas alrededor de todas las rutas
- Para `mount_path`: usa una letra de unidad como `P:\` (escrita como `P:\\` en YAML) o `P:/`
- Para las rutas de los binarios: las barras diagonales `/` funcionan y evitan problemas de escape
- Asegúrate de incluir la extensión `.exe` en los ejecutables

## 1. Lo esencial (primero la instalación) {#1-essentials-setup-first}

Estas son las opciones imprescindibles para poner el servidor en marcha.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `zurg` | string | *(obligatorio)* | Identificador de la versión de la configuración. Debe establecerse en `v1`; cualquier otro valor (incluida una clave ausente) hace que la carga falle. |
| `providers` | list | *(obligatorio)* | Tus cuentas de debrid y de Usenet, una entrada por cada una. Consulta [Cuentas](#accounts) más abajo. Las claves antiguas de nivel superior `token`, `download_tokens` y `strm_link_token`, de antes de que existiera `providers`, están obsoletas: siguen cargándose, como una única cuenta de Real-Debrid, y al arrancar aparece una advertencia. Si un bloque `providers` ya configura Real-Debrid, prevalece y la clave suelta se ignora. |
| `mount_path` | string | Depende del sistema operativo | La ruta del sistema de archivos donde está tu montaje de rclone. Zurg la usa para indicar a los servidores multimedia (Plex, Jellyfin, Emby) dónde encontrar los archivos. También se usa como punto de montaje cuando `rclone_enabled` es true. Por defecto es `/mnt/zurg` (Linux), `/Volumes/Zurg` (macOS) o `Z:` (Windows). Los usuarios de Docker deben poner esto en `/zurg_mnt/zurg` con el volumen `/zurg_mnt:/zurg_mnt:rshared` (consulta [docker.md](../setup/docker.md)). Si el servidor multimedia ve el montaje en otra ruta, por ejemplo Plex en Docker con el montaje en `/zurg` mientras zurg monta en `/mnt/zurg`, consulta [El servidor multimedia ve el montaje en otra ruta](#media-server-sees-the-mount-at-another-path). |
| `base_url` | string | `""` | La URL de tu instancia de zurg accesible desde fuera. Se incrusta en los archivos STRM para que los servidores multimedia puedan reproducir el contenido. Si no se define, los archivos `.strm` servidos por WebDAV usan la dirección por la que el cliente se conectó a zurg, y los que se escriben en disco (`save_strm_files`) dicen `localhost`, que no funcionará desde otros dispositivos. Usa tu IP de Tailscale, tu IP de LAN o un dominio con proxy inverso. Ejemplo: `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### Cuentas {#accounts}

Cada entrada en `providers` es una cuenta. Pueden funcionar cuantas quieras a la vez: Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link y Offcloud juntos, o varias cuentas del mismo servicio.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `type` | string | *(obligatorio)* | Qué backend usa la cuenta: `realdebrid`, `torbox`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`, `nzb` o `torbox_nzb` ([Usenet alojado en TorBox](../providers/torbox-nzb.md)). |
| `name` | string | valor de `type` | Distingue esta cuenta de otras del mismo tipo. Es el nombre que usan el filtro `provider`, el [directorio por cuenta](#per-account-directories), las rutas de caché y el panel. Los nombres deben ser únicos entre entradas, y `e` está reservado para el enrutado de enlaces STRM. |
| `token` | string | *(obligatorio)* | El token o clave de API de la cuenta. Puedes obtener uno de Real-Debrid en http://real-debrid.com/?id=20475782, uno de TorBox en https://torbox.app/settings, y uno de AllDebrid en https://alldebrid.com/apikeys?uid=1kk5i. No se usa con `nzb`, que se autentica mediante `nntp`. Un token de Real-Debrid también puede indicarse con la variable de entorno `TOKEN` o `RD_TOKEN` para crear automáticamente una configuración en la primera ejecución. |
| `download_tokens` | list | `[]` | **Real-Debrid y AllDebrid:** tokens de API de respaldo para el mismo servicio, que se usan cuando se agota el ancho de banda permitido del token activo. Usan el catálogo de esta entrada, incluido un [catálogo local](#local-debrid-catalogs), sin importar las bibliotecas de torrents de las cuentas adicionales. **TorBox:** se acepta, pero la rotación no reasigna los IDs de torrents/archivos específicos de cada cuenta; usa entradas de proveedor separadas para cuentas diferentes. No se usa con NZB. Premiumize, Debrid-Link y Offcloud requieren entradas de cuenta separadas porque sus IDs de archivo almacenados pertenecen a la cuenta que hizo el listado. |
| `strm_link_token` | string | `""` | Un token de API independiente que resuelve las lecturas que llegan al endpoint `/strm/`, de modo que un reproductor que abre un `.strm` no gaste el token que usa el montaje en vivo. Si no se define, se usa `token`. **Real-Debrid y AllDebrid:** los dos backends que rotan credenciales, y por tanto los dos donde fijar el tráfico `.strm` a una clave propia tiene sentido. Se acepta pero no se usa en entradas `torbox` y `nzb`. Premiumize, Debrid-Link y Offcloud solo aceptan aquí el propio `token` de la cuenta. |
| `disabled` | bool | `false` | Mantiene una cuenta en la configuración sin cargarla. Si todas las entradas están deshabilitadas, la carga falla. |
| `watchlist` | bool | `false` | Marca la cuenta que se prueba primero para nuevas adiciones de torrents. Esto incluye los endpoints del cliente de descargas y los indexadores Torznab de acquisition. Como máximo una entrada puede tenerlo, y nunca una de tipo `nzb` o `torbox_nzb`. Si ninguna lo tiene, se usa la primera cuenta que pueda añadir torrents. Los NZB de acquisition van al backend de Usenet y nunca a esta cuenta. Consulta [Watchlist](#watchlist). |
| `add_torrents` | bool | `true` | Si a esta cuenta se le ofrecen nuevos torrents en absoluto: los que reciben los endpoints del cliente de descargas y los que acquisition toma de indexadores Torznab. Ponlo en `false` para una cuenta de archivo, o para una cuya cuota ya esté comprometida: seguirá sirviendo y leyendo su biblioteca, pero nunca se le añadirá nada nuevo. **El orden de la lista `providers:` es el orden en que se prueban las cuentas que sí aceptan adiciones**, así que esta clave y ese orden se leen juntos; una cuenta marcada con `watchlist: true` se prueba primero esté donde esté. `false` no puede combinarse con `watchlist: true` en la misma entrada. En una entrada `nzb` o `torbox_nzb` la clave se ignora con una advertencia al arrancar, ya que nunca reciben un torrent. Consulta [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). |
| `cached_only` | bool | `false` | **Solo `torbox_nzb`.** Envía cada NZB con `add_only_if_cached` de TorBox, de modo que TorBox solo acepte una publicación que ya tenga en caché. Si no la tiene, nada queda en la cuenta, aparece como fallida con el motivo, y aun así cuenta como una de las 60 publicaciones por hora. Desactivado, TorBox descarga lo que se le dé. En cualquier otro tipo se ignora con una advertencia al arrancar; las descargas de torrents usan [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). Consulta [Usenet alojado en TorBox](../providers/torbox-nzb.md). |
| `warm_connections` | int | `1` | Cuántas conexiones mantiene esta cuenta abiertas y con el handshake completado **hacia cada host que haya estado usando**, para que una lectura no tenga que abrir una. Máximo 4. `-1` no mantiene ninguna. Se ignora en una entrada `nzb`, cuyo mínimo es por cuenta y se configura en [`nntp.warm_connections`](../guides/usenet.md). Consulta [conexiones calientes](#warm-connections). |
| `library` | block | *(ninguno)* | Mantiene el catálogo de esta cuenta en archivos `.zurgtorrent` locales en lugar de en la cuenta, o mueve sus lanzamientos terminados a un catálogo de ese tipo. Consulta [Catálogos debrid locales](#local-debrid-catalogs). |
| `nntp` | block | *(obligatorio para `nzb`)* | Credenciales del servidor de noticias. Obligatorio para el tipo `nzb` e ignorado por todos los demás tipos. |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### Cuando una cuenta rechaza su clave {#when-an-account-refuses-its-key}

Si un servicio rechaza la clave de una cuenta, las demás cuentas se cargan y siguen sirviendo sin ella. Esto incluye un token de Real-Debrid que fue revocado o escrito mal, una clave de AllDebrid que fue eliminada, y una cuenta de TorBox en el plan gratuito, que no puede listar sus torrents a través de la API (consulta [límites de TorBox](../providers/torbox-limits.md#account-limits)). zurg lo registra una vez, como `Account <name> refused zurg (<reason>)`, y la tarjeta de esa cuenta en el panel muestra `Refused:` con el motivo. `/stats` incluye el mismo motivo en `user_infos[].refused`.

Los releases de la cuenta se mantienen en la biblioteca tal como estaban, pero no se pueden reproducir. No se borra ni se repara nada, así que el servidor multimedia no ve cómo desaparecen. zurg vuelve a consultar la cuenta cada 10 minutos. Cuando responde, zurg la vuelve a listar y registra `Account <name> accepts zurg's key again`.

La opción `download_tokens` de TorBox no ofrece el respaldo de reproducción entre cuentas que sí permiten los enlaces bloqueados de RD y AD. Su resolutor cambia la clave de API pero conserva los IDs de torrent y de archivo de la fuente existente. Las entradas de proveedor de TorBox por separado mantienen los IDs y el catálogo de cada cuenta de forma independiente. Para una biblioteca local, coloca los manifiestos portables en el directorio de origen de cada entrada.

#### Seeding de TorBox {#torbox-seeding}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `tb_seed_torrents` | string | `never` | Si los torrents que zurg añade a una cuenta de TorBox se siembran. `never` desactiva la siembra en cada adición. `auto` deja la decisión a la configuración de siembra de tu cuenta de TorBox. `always` activa la siembra en cada adición. Se aplica a todas las cuentas de TorBox de la configuración, y a la siguiente adición en cuanto se cambie. Cualquier otro valor impide que zurg arranque. |

```yaml
tb_seed_torrents: never
```

Déjalo en `never` a menos que lo necesites. Está pensado para los trackers privados que cuentan tu ratio. Una release obtenida a través del endpoint
[`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see)
como archivo `.torrent` se añade con este ajuste, así que con `always` (o `auto` en una cuenta configurada para sembrar) TorBox lo sube de nuevo al enjambre del tracker. Importarlo en Sonarr o Radarr no evita eso: una descarga terminada que el cliente elimina se queda en la cuenta.

**Un torrent en siembra ocupa una de las ranuras activas de tu plan mientras siembra.** TorBox cuenta un torrent que está sembrando igual que uno que se está descargando. Sus planes permiten 3, 5 o 10 a la vez (Essential, Standard, Pro) y siembran hasta 24 horas, 14 días o 30 días. Cuando todas las ranuras están ocupadas por torrents sembrando, las nuevas descargas y reparaciones de esa cuenta se quedan paradas hasta que se libere una, ya sea cuando se agote el tiempo de siembra de un torrent o cuando lo borres en TorBox. La siembra también cuenta como subida para los límites de uso justo de TorBox. Con `never` nada de esto pasa, por eso es el valor por defecto.

`auto` no envía a TorBox ninguna preferencia de siembra, así que se aplica lo que diga la configuración de siembra de tu cuenta. En una cuenta donde nadie la haya cambiado, eso es el Auto propio de TorBox. `always` y `never` sobrescriben la configuración de la cuenta solo para los torrents que zurg añade y no tocan el resto de la cuenta.

#### Cuentas de Usenet {#usenet-accounts}

El tipo `nzb` no es un servicio debrid, sino Usenet: los archivos `.nzb` que se dejan en el directorio `nzbs/` se convierten en torrents de la biblioteca, y las lecturas se resuelven pidiendo artículos a tu servidor de noticias y decodificándolos bajo demanda. Solo se admite una entrada `nzb` habilitada, porque ambas escanearían el mismo directorio. Los servidores de noticias adicionales van en `nntp.servers` de esa entrada, donde sirven la misma biblioteca en lugar de una segunda copia. Una entrada `nzb` junto a una [`torbox_nzb`](../providers/torbox-nzb.md) también se rechaza por la misma razón: ejecuta ese tipo en una instancia propia, con su propio directorio de trabajo.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `host` | string | *(obligatorio)* | El nombre de host del servidor de noticias, por ejemplo `news.example.com`. |
| `port` | int | `563` con TLS, `119` sin TLS | El puerto del servidor de noticias. |
| `tls` | bool | `false` | Envuelve la conexión en TLS. |
| `username` | string | `""` | El nombre de usuario de la cuenta. |
| `password` | string | `""` | La contraseña de la cuenta. |
| `connections` | int | `8` | El número de conexiones simultáneas que permite la cuenta. Zurg lee con este número: una conexión aporta solo una fracción del ancho de banda del plan, así que el streaming satura el cupo en lugar de pedir un artículo a la vez. Superar lo que permite el plan hace que se rechacen conexiones, así que pon la cifra real. |
| `pipeline_depth` | int | `4` | Cuántos artículos pide zurg a la vez por una misma conexión. El máximo es 8. Ponlo en `1` si el servidor no soporta varios comandos en vuelo. Zurg baja a 1 por sí mismo, con una advertencia, cuando los lotes se siguen cortando. |
| `warm_connections` | int | `4` | Cuántas de las `connections` se mantienen abiertas, inactivas y con sesión iniciada, para que una lectura nunca espere a abrir una conexión nueva. Nunca más que `connections`. `-1` no mantiene ninguna, para planes que cobran por tiempo de conexión o servidores que no toleran clientes inactivos. Consulta [conexiones calientes](#warm-connections). |
| `socket_receive_buffer_kb` | int | sin definir | Fija el buffer de recepción del kernel de cada conexión en este número de KiB. Déjalo sin definir. Un buffer fijo es uno que el kernel deja de ajustar. En Linux eso mantiene la ventana de recepción cerca de 64 KiB y cuesta la mayor parte del rendimiento de la cuenta en un enlace con cierta latencia. Existe para kernels que nunca ajustan o cuyo límite está configurado demasiado bajo. |
| `cache_size_mb` | int | `512` | Cuántos datos de artículos decodificados se guardan en memoria, compartidos entre todos los archivos que se leen y no por archivo. |
| `priority`, `backup`, `backbone` | | | Cómo se usa esta cuenta junto a las de `servers`. Significan lo mismo aquí que [allí](#more-than-one-news-server). |
| `servers` | list | `[]` | Cuentas de noticias adicionales a las que recurrir, artículo a artículo. Consulta [más de un servidor de noticias](#more-than-one-news-server). |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### Más de un servidor de noticias {#more-than-one-news-server}

Retención es por proveedor: un artículo que un servidor ya ha dado de baja suele seguir estando en otro. Sin una segunda cuenta, la única forma de recuperar un artículo caído es PAR2, y eso cuesta leer el **release completo**. Por eso un segundo servidor marca la diferencia entre descargar un artículo y volver a leerlo todo.

Las claves de arriba describen la primera cuenta. Todo lo que esté bajo `servers` es una cuenta adicional, a la que se pregunta según su `priority`: las cuentas con el mismo número comparten la carga, un número mayor se consulta cuando las de número menor no han podido entregar el artículo, y las cuentas `backup` van al final. Una configuración de un solo servidor sigue funcionando sin cambios.

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `name` | string | valor de `host` | Identifica la cuenta en los logs. |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | Igual que arriba. Cada cuenta tiene su propio número de conexiones. El pipelining y el búfer de recepción se configuran por cuenta, porque la tolerancia a ellos depende del servidor. |
| `priority` | int | `0` | A quién se pregunta primero, de menor a mayor. Las cuentas con la misma prioridad forman un grupo: cada petición va a una de ellas al azar, ponderada por el número de conexiones libres que tenga cada una. Así, el tráfico constante se reparte en proporción a sus `connections`, y una cuenta lenta, que mantiene sus conexiones más tiempo, recibe menos peticiones. Si una cuenta no tiene un artículo, se pregunta a las demás. Una cuenta que acepta los logins pero deja que varias peticiones seguidas caduquen queda apartada un minuto, luego dos, hasta media hora, mientras las demás sirven, y después se prueba con una petición cada vez hasta que responde. Mientras está apartada, que las demás digan que no tienen un artículo no se considera definitivo. Una cuenta que rechaza ocho artículos seguidos de un mismo release se consulta la última para el resto de ese release. La tarjeta de tráfico del panel y una línea de log por hora muestran la parte de cada cuenta y cualquier pausa. Repartir la carga cuesta algunos logins más que llenar primero una sola cuenta: cada cuenta mantiene sus propias conexiones calientes y las repone, así que una ráfaga de N lecturas concurrentes abre unas 2N conexiones entre dos cuentas, en lugar de N en una. zurg registra un aviso cuando esto empieza y una línea cuando vuelve a responder. |
| `backup` | bool | `false` | Marca una cuenta de bloque, que solo se consulta cuando todas las principales han respondido *no such article*, han enviado una copia con un checksum incorrecto, se les ha agotado el tiempo o no se ha podido conectar con ellas. Que una principal esté **ocupada** no basta: zurg espera a que se libere en lugar de gastar bytes medidos en algo que una cuenta ilimitada podría servir. |
| `backbone` | string | `""` | El spool de artículos al que resuelve esta cuenta. Dos cuentas en el mismo backbone tienen los mismos artículos, así que, en cuanto una dice que no tiene un artículo, o lo envía con un checksum incorrecto, la otra se omite en lugar de hacerle la misma pregunta. |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

El censo que decide si un release necesita reparación pregunta a todas las cuentas antes de dar un artículo por perdido. Así, un release con huecos en un proveedor no dispara una reconstrucción con PAR2 cuando otro proveedor todavía puede servirlo.

Una clave de primer nivel controla lo que dejan las reparaciones:

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `par2_patch_cache_mb` | int | `512` | Cuánto espacio de `data/par2/` pueden ocupar los bytes reconstruidos por la reparación con PAR2. Esos bytes son lo único que un lector no puede volver a pedir al servidor de noticias, porque los artículos que los contenían ya no están. Guardarlos evita que un reinicio obligue a releer el release completo para recuperar los mismos megas. Solo se almacenan los tramos de los artículos caídos, que suponen unos pocos megas por release dañado. Cuando se supera el presupuesto se descartan releases completos, empezando por los menos usados recientemente. Un valor negativo desactiva la persistencia y mantiene las reparaciones en memoria mientras dure el proceso. |

Y otras dos controlan cuánta memoria ocupa un NZB ya analizado:

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `nzb_segments` | string | `mmap` en Linux/macOS/BSD, `resident` en Windows | Cómo se conserva la lista de artículos de un NZB analizado. **Requiere reiniciar.** `mmap` escribe las listas en `data/nzb-index/<id>.bin` y mapea ese archivo cuando hace falta, así que los datos viven en la caché de páginas y no en el heap de zurg. `reparse` las libera cuando el release se ha estabilizado y vuelve a leer el NZB desde disco cuando una lectura o una reparación las necesita, sin ocupar nada de disco. `resident` mantiene todas en memoria mientras dure el proceso: **el comportamiento anterior**, el que tenían todas las versiones previas. Cualquier valor no reconocido usa el valor por defecto y se indica en un aviso al arrancar. En cualquier caso, el modo que está activo se registra al arrancar. |
| `nzb_segments_idle_secs` | int | `120` | Cuánto tiempo se conserva la lista de artículos de un release después de la última lectura, con los modos perezosos. **Requiere reiniciar.** Una revisión se ejecuta cada 30 segundos, así que 10 es la ventana más corta que puede cumplir y el mínimo del panel. Se ignora con `resident`, que nunca libera nada. `0` usa el valor por defecto. |

El intercambio merece explicarse con claridad, porque no es el habitual de memoria por velocidad. Un listado (una actualización de la biblioteca, una comprobación de huellas o un *arr que pregunta si un trabajo se ha estabilizado) nunca toca un artículo en ningún modo: el nombre de un archivo, su tamaño y su número de artículos se responden desde la propia entrada. Lo que cuestan los modos perezosos es la *primera* lectura de un release que nadie ha tocado durante `nzb_segments_idle_secs`, y lo que ahorran es el heap que ocupan las listas de artículos el resto del tiempo. Medido en un release de 60 archivos y 30.000 segmentos (Apple M3 Pro):

| | heap por release, estabilizado | primera lectura de un release inactivo | por artículo en la ruta de lectura |
|---|---|---|---|
| `resident` | 1,74 MB (58 B/segmento) | — | 6 ns |
| `reparse` | 21,3 kB (0,71 B/segmento) | 39 ms | 52 ns |
| `mmap` | 16,6 kB (0,55 B/segmento) | 0,27 ms | 63 ns |

Dos tercios de la recarga con `mmap` corresponden al checksum del índice que acaba de mapear. El mapeo en sí tarda 0,08 ms. Y el checksum merece la pena: sin esa comprobación, un solo byte incorrecto dentro de una arena se serviría como un message id que nadie publicó. El servidor de noticias lo respondería como artículo caído, y todas las capas superiores lo interpretarían como daño en el release.

Y en una biblioteca real (2.636 NZB, 27,6 millones de segmentos), con el mismo binario ejecutado tres veces sobre el mismo corpus, en reposo tras un escaneo:

| | resident set | heap vivo | CPU en reposo | apertura en frío, p50 | índice en disco |
|---|---|---|---|---|---|
| `resident` | 2.921 MB | 2.677 MB | 23 % | 806 ms | — |
| `reparse` | 1.188 MB | 987 MB | 31 % | 1.018 ms | — |
| `mmap` | **1.135 MB** | **921 MB** | 23 % | **694 ms** | 1.456 MB |

Las aperturas en caliente, el throughput de streaming y el tiempo de arranque no mostraron diferencias. `mmap` es el valor por defecto donde hay un mapeo real porque gana en todo menos en disco, incluida la apertura en frío: mapear una arena ya escrita es una llamada al sistema, mientras que volver a analizar el NZB son megas de XML. Cuesta unos 55 bytes de disco por artículo y una escritura extra por release durante el escaneo. El índice se reescribe cada vez que cambia el NZB y se elimina cuando desaparece. Elige `reparse` en un host donde `data/` no pueda crecer. En Windows no hay mapeo: el índice se leería en el heap, lo que equivale a memoria residente *más* una recarga. Por eso el valor por defecto allí sigue siendo `resident`, y el modo perezoso que merece la pena elegir es `reparse`.

## 2. Integración con servidores multimedia {#2-media-server-integration}

Conecta zurg a tu servidor de medios para que las actualizaciones de la biblioteca, la coincidencia de metadatos y la monitorización de la lista de seguimiento funcionen automáticamente.

### Premiumize, Debrid-Link y Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

Estos backends permiten explorar la biblioteca, hacer lecturas en streaming o redirigidas, STRM, añadir magnets, subir archivos `.torrent` y borrar. Cada cuenta también aparece en su propio directorio `__<name>__`. Añade cuentas desde el panel o con `zurg setup`; la configuración desatendida acepta `--premiumize-token-file`, `--debridlink-token-file` y `--offcloud-token-file`, o `PREMIUMIZE_TOKEN`, `DEBRIDLINK_TOKEN` y `OFFCLOUD_TOKEN`.

Premiumize monta las transferencias completadas y los archivos de la nube que se conservan después de limpiar la lista de transferencias. Las carpetas anidadas mantienen sus rutas. Los hashes que pasas por zurg se guardan en `data/premiumize/<account>/sources.json`, así que la coincidencia entre cuentas sobrevive a un reinicio o a limpiar las transferencias completadas. El contenido importado de la nube sin un hash registrado sigue haciendo streaming, pero no se puede reparar por hash ni emparejar con otra cuenta por hash. Borrar una transferencia de Premiumize desde zurg también borra los archivos que pertenecen a esa transferencia. El almacenamiento en la nube y las cuotas de uso justo siguen siendo los límites de la propia cuenta.

Debrid-Link lista el seedbox con paginación y resuelve cada archivo por su ID. No usa el endpoint de caché retirado; una añadida solo con caché solo puede confirmar un acierto a partir de la respuesta de la añadida. Los fallos por cuota diaria de añadidas y de tráfico se reportan como límites de la cuenta. El backend se pausa después de un rechazo por flood.

Offcloud resuelve los identificadores de archivo a través del endpoint de exploración de la nube. Los tamaños de archivo se comprueban con el servidor de entrega, y los metadatos de torrent en caché aportan las rutas de carpeta cuando se pueden emparejar sin ambigüedad. Un listado de archivos ambiguo se reporta como error. Los magnets mal formados se rechazan antes de enviarse.

Las URLs de entrega se renuevan cuando caduca su caché o cuando una lectura las invalida. Mantén privadas las URLs generadas y el acceso STRM; las cuotas del proveedor pertenecen a la cuenta que sirve los bytes. Estos tres backends usan una sola credencial por entrada de cuenta y no rotan con los identificadores de archivo de otra cuenta.

### El servidor de medios ve el montaje en otra ruta {#media-server-sees-the-mount-at-another-path}

Un escaneo indica la carpeta que cambió, tal como la ve el servidor de medios. zurg la construye a partir de `mount_path`, es decir, `/mnt/zurg/movies/<release>`, y la envía a la sección de la biblioteca cuya carpeta es el inicio de esa ruta. Cuando ninguna carpeta de sección coincide, porque el servidor se ejecuta en un contenedor que ve el montaje en otra ubicación, zurg toma el directorio superior del release (`movies`) y busca la única carpeta de sección que termine en `/movies`, por ejemplo `/zurg/movies`. El escaneo se envía a esa sección con la ruta reescrita sobre su carpeta: `/zurg/movies/<release>`. Esto se aplica por igual a Plex, Jellyfin y Emby, y no necesita ninguna configuración.

Si dos carpetas de sección terminan en el mismo directorio, por ejemplo `/zurg/movies` y `/zurg4k/movies`, zurg no adivina entre ellas: registra una advertencia que nombra ambas y no envía ningún escaneo para ese directorio. Dale a las carpetas nombres distintos, o monta la biblioteca en la misma ruta dentro del contenedor que `mount_path`, que siempre se compara primero.

### Integración con Plex {#plex-integration}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `plex_server_url` | string | `""` | URL de tu servidor Plex. Es obligatoria para las coincidencias y los escaneos de Plex. La watchlist solo necesita `plex_token`. Ejemplo: `http://localhost:32400`. El inicio de sesión de Plex en el panel escribe esta clave para el servidor que elijas. Si eliges un rex allí, también se escribe en `rex_url`; con rex como servidor de Plex, zurg no hace coincidencias con Plex, ni corrección de temporadas, ni copias de seguridad de Plex, ni limpieza de la papelera, ya que rex no guarda una base de datos de Plex y toma de zurg qué es cada título (ver [plex.md](../guides/plex.md#when-the-plex-server-is-rex)). |
| `plex_token` | string | `""` | Tu token de autenticación de Plex. Es obligatorio junto con `plex_server_url`. |
| `plex_scan_check_url` | string | valor de `plex_server_url` | El servidor de Plex al que zurg pregunta si hay un escaneo de biblioteca en curso antes de reiniciar el montaje. Mientras lo haya, zurg espera. Si el montaje desaparece en mitad de un escaneo, Plex manda a la papelera todo lo que no pudo ver. Configúralo en una instancia que no tenga su propia integración con Plex. Lo habitual es una instancia por proveedor. Poner aquí `plex_server_url` también activaría las coincidencias con Plex. |
| `plex_scan_check_token` | string | valor de `plex_token` | El token para `plex_scan_check_url`. |
| `plex_match_every_mins` | int | `1440` | Cada cuántos minutos zurg escanea tu biblioteca de Plex para hacer coincidir los torrents con los elementos de Plex. Así puedes ver qué torrents corresponden a cada medio de Plex. Mínimo 1; `0` usa el valor por defecto. Requiere que `mount_path` esté configurado. |
| `plex_watchlist_enabled` | bool | `false` | Forma antigua de escribir `watchlist.enabled` (ver [Watchlist](#watchlist)); sigue funcionando. |
| `plex_watchlist_check_every_secs` | int | — | Forma antigua de escribir `watchlist.check_every_secs`; sigue funcionando cuando el bloque no define una. |
| `watchlist_quality` | string | `"best"` | Forma antigua de escribir `watchlist.quality`; sigue funcionando cuando el bloque no define una. |
| `plex_settings_policy` | string | `"guard"` | Hasta dónde puede llegar zurg al corregir las preferencias de Plex que importan para un montaje debrid. Uno de `off` (no toca nada), `warn` (informa de todo, no cambia nada), `guard` (corrige solo los ajustes cuyo valor incorrecto hace perder una biblioteca, e informa del resto) o `enforce` (corrige además los ajustes que hacen que Plex decodifique archivos completos para un resultado que nadie ve). Todo lo que tenga detrás una función visible —Skip Intro, Skip Credits, previsualizaciones al desplazarse, imágenes de capítulos, nivelación de volumen, análisis sónico— solo se informa, nunca se cambia. Ver [Ajustes de Plex](../guides/plex.md#recommended-plex-settings). |
| `plex_settings_ignore` | list | — | Ids de preferencias de Plex que zurg deja intactas, sea cual sea la política, sin distinguir mayúsculas. Es por ajuste y no por nivel, así que excluir uno no te hace perder los que tiene al lado. Un id que no corresponde a ningún ajuste conocido por zurg se avisa al arrancar y no cambia nada. El interruptor **Let Plex Empty Its Own Trash** del panel escribe `autoEmptyTrash` en esta lista. Ver [Excluir un ajuste](../guides/plex.md#opting-out-of-one-setting). |

> **Nota:** Plex se configura mejor desde el Panel (interfaz web) con su flujo de autenticación, que escribe `plex_server_url` y `plex_token` en `config.yml`. Las claves de arriba siguen siendo compatibles para la configuración manual.

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg puede alimentar una [rex](../../rex/with-zurg.md), un servidor de medios para las apps oficiales de Plex que lee cada archivo desde zurg.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | URL de la rex que construye su biblioteca a partir de este zurg, por ejemplo `http://192.168.1.20:32400`. Al elegir una rex en el inicio de sesión de Plex del dashboard, se configura con la dirección a la que rex toma las fuentes (su dirección LAN o Tailscale, en HTTP plano), y el feed empieza sin reiniciar; configúralo a mano para alimentar una rex sin iniciar sesión en Plex. zurg entonces envía su biblioteca a rex: cada archivo de vídeo de un directorio configurado, cada archivo de audio en uno con `rex_music` y los cómics en uno con `rex_photos`, con su ruta, tamaño, id de IMDb y los detalles de medios que leyó ffprobe, una vez cargada la biblioteca, cada `rex_snapshot_every_hours`, y cada vez que se añade, analiza, renombra, mueve o elimina un release. rex no puede reproducir un archivo antes de que ffprobe lo haya analizado, así que al configurar `rex_url` se activa `auto_analyze_new_torrents` sin importar lo que diga esa clave, y se analiza el resto de la biblioteca una vez cargada y luego a diario. Cada sondeo lee desde la cuenta que tiene el release, así que mantén los directorios acotados y deja fuera los filtros `tags_*` (con cualquiera de ellos se analizaría cada release de la cuenta) si no quieres que tu tráfico incluya una biblioteca que nunca ves. Al actualizar, también se busca el id de IMDb de cada release nuevo mediante `dmm_api_key` antes de archivarlo (consulta `dmm_api_key` para ver cómo se colocan los releases). Los subtítulos que escriben un \*arr o Bazarr junto a un vídeo en `__magic__` se envían a rex junto con él (consulta [magic.md](../guides/magic.md)). zurg le indica a rex dónde leer los archivos: su WebDAV en `http://<address>:<port>/dav`, con `username` y `password` cuando están configurados. La dirección es `host` cuando es una sola dirección. Si no, es la dirección desde la que sale la conexión de zurg a rex. Dentro de un contenedor, esa es la dirección propia del contenedor, a la que rex solo llega si se ejecuta en la misma máquina Linux. Con Docker Desktop en Windows o macOS, instala zurg de forma nativa. En Linux, con rex en otra máquina, asigna al contenedor de zurg `network_mode: host`. zurg registra `rex reads zurg's files from <url>` y avisa cuando rex informa que no puede alcanzar esa dirección (rex nightly con la comprobación). Una rex caída se reintenta y luego recibe la biblioteca completa; nada espera por ella. No se envía ningún escaneo de Plex mientras `plex_server_url` sea esta misma rex. Después de cada snapshot y cada diez minutos, zurg lee las correcciones de coincidencia (Fix Matches) hechas en rex para sus releases y guarda cada una como el id del release establecido a mano, salvo que hayas configurado uno en la página de gestión desde entonces; DMM entonces coloca el release según ese id. Para dar a un directorio sus propias bibliotecas en rex, configura [`rex_shows`, `rex_movies`, `rex_music` o `rex_photos`](#directory-options) en él. Deja `rex_url` vacío si no ejecutas rex. |
| `rex_feed_token` | string | `""` | Solo para una rex iniciada con `REX_FEED_TOKEN`: el mismo token, que zurg envía con cada envío. Déjalo vacío para una rex iniciada sin token. |
| `rex_source` | string | `"zurg"` | El nombre de fuente con el que rex conoce este zurg. Pon a cada zurg que alimente la misma rex su propio nombre. |
| `rex_snapshot_every_hours` | int | `6` | Con qué frecuencia se vuelve a enviar la biblioteca completa a rex, lo que corrige lo que dejó un envío perdido. El valor por defecto sirve para cualquier configuración. |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### Watchlist

Agrega algo a tu lista de seguimiento de Plex y zurg lo busca. Cada elemento nuevo de la lista se busca en tus indexadores. Un indexador Newznab da un NZB. Se mete en el backend de Usenet exactamente igual que una descarga de Sonarr o una reproducción de Stremio. Los tres comparten las reglas de nombres para encontrar las descargas de los demás y no duplicarlas. Un indexador Torznab da un torrent. Solo se añade a una cuenta de debrid cuando esa cuenta ya lo tiene en caché. `prefer` decide cuál de los dos se prueba primero entre releases de la misma resolución. Una película se convierte en un solo release. Una serie se adquiere temporada por temporada, y los packs de temporada van antes que los episodios sueltos. Si nadie publicó un pack de una temporada, se recurre a los episodios sueltos que encontró la búsqueda, el mejor release de cada uno. El elemento sale de la lista de seguimiento solo cuando el release correspondiente ha sido comprobado y únicamente si `remove_after_grab` lo permite. Los fallos se quedan en la lista. Se reintentan a los 5, 10 y 15 minutos, luego a la hora, y después cada vez más espaciados. Un título que lleva dos semanas fallando se aparca hasta que lo reanudes en la página de adquisición. Consulta [persistencia y recuperación](../guides/acquisition.md#persistence-and-recovery).

Necesita un `plex_token` y al menos un indexador. Si no tiene lista propia, toma la del addon de Stremio. El monitor se conecta al servicio en la nube de Plex, así que `plex_server_url` no es obligatorio. Los NZB necesitan un proveedor `nzb` o `torbox_nzb` en la misma instancia. Los torrents necesitan una cuenta de debrid que los acepte. Basta con uno de los dos.

Todas las opciones de abajo están en la página de configuración, en **Plex Watchlist**, incluida la lista de indexadores. El dashboard escribe este bloque en lugar de las claves planas antiguas, y al desactivar el monitor ahí también se borra `plex_watchlist_enabled`, porque esa clave se suma al interruptor. `remove_after_grab` y `only_new_items` requieren reiniciar. Una entrada `acquisition.sources` con `type: plex_watchlist` sustituye el interruptor de este bloque, `check_every_secs`, `remove_after_grab` y `only_new_items`, incluso cuando la entrada está desactivada. Así que configúralos en la entrada si tienes una; si no los pones allí, toman los valores por defecto y no los de aquí.

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `enabled` | bool | `false` | Inicia el monitor. La clave antigua `plex_watchlist_enabled` sigue contando. |
| `check_every_secs` | int | `60` | Cada cuánto se consulta la lista de seguimiento en el servicio en la nube de Plex. |
| `indexers` | list | `[]` | Indexadores donde buscar, cada uno con `name`, `url`, `api_key` y opcionalmente `api_path` y `type`. `type: torznab` marca un indexador de torrents. Si no aparece, se asume `newznab`. Una entrada sin `url` o sin `api_key` no se busca. En `acquisition.indexers`, un indexador Torznab que no pide clave, como Zilean, puede dejar `api_key` fuera, y zurg avisa al arrancar de las entradas que no busca. Tiene la misma forma que `stremio.indexers`, que se toma completa cuando esta lista está vacía. |
| `prefer` | string | `"usenet"` | Qué tipo se prueba primero cuando un NZB y un torrent de la misma resolución podrían servir. La resolución decide primero, así que un torrent 2160p va antes que un NZB 1080p. `usenet` prueba primero los NZB, `torrents` prueba primero los torrents, y `best` deja que decida solo el ranking. Consulta [Newznab y Torznab](../guides/acquisition.md#newznab-and-torznab). |
| `max_size_gb` | int | `0` | Los releases más grandes que esto se descartan para películas y episodios sueltos, y los packs de temporada que superen esto por episodio. `0` significa sin límite, así que `best` se queda con un remux de disco completo. zurg vuelve a comprobar el tamaño en el propio NZB, así que una publicación cuyo tamaño el indexador no indicó, o indicó mal, también se somete al límite. Un torrent cuyo tamaño el indexador no indicó se acepta. |
| `max_season_size_gb` | int | `0` | Un tope para cada temporada que contiene un pack de temporada, por cada temporada que nombra. `0` significa sin tope: un pack solo se limita por `max_size_gb` por episodio, cuando está definido, así que el remux de una temporada larga también cuenta. |
| `quality` | string | `"best"` | Qué release gana: `best` (primero la resolución, luego el tamaño), `4k`, `1080p`, `720p` (prefiere esa resolución y recurre a best) o `smallest`. La clave antigua `watchlist_quality` sigue contando. Un solo valor aquí; solo `acquisition.quality` acepta una lista (consulta [Fuentes de adquisición](#acquisition-sources)). |
| `remove_after_grab` | bool | `true` | Quita un título de tu lista de seguimiento de Plex una vez comprobado el release que zurg descargó para él. Un título cuyo release ya estaba en la biblioteca se queda. Plex no guarda registro de una entrada eliminada, así que pon `false` si quieres conservar la lista. |
| `only_new_items` | bool | `true` | En la primera ejecución deja en paz lo que ya está en la lista de seguimiento y solo descarga lo que se añada después. `false` procesa también la lista existente. Se aplica una vez por fuente, en su primera ejecución. |

`exclude_words` no tiene copia en este bloque. Para evitar en las descargas de la lista de seguimiento palabras como `DV` o `HDR10+`, añade un bloque `acquisition:` que contenga solo `exclude_words`, o define **Exclude Words** en la página de configuración del dashboard, que escribe ese bloque (`POST /config` con la clave `acquisition_exclude_words`; `acquisition_prefer_words` para `prefer_words`). Todas las opciones de arriba siguen aplicándose. Consulta [excluir releases por nombre](../guides/acquisition.md#excluding-releases-by-name).

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### Fuentes de adquisición {#acquisition-sources}

`acquisition.sources` enumera los servicios para los que zurg adquiere contenido, cada uno en la cola compartida descrita en [fuentes de adquisición](../guides/acquisition.md). Los ajustes de búsqueda (`indexers`, `quality`, `prefer`, `max_size_gb`, `max_season_size_gb`) están junto a `sources` en el bloque `acquisition:` y recurren al bloque `watchlist:` superior. Solo `acquisition.quality` también acepta una lista de resoluciones, como `[1080p, 4k]`: cada película y episodio de serie de la lista de deseados de DMM se conserva entonces en una copia por cada una de ellas, mientras que cualquier otra fuente toma la resolución más alta de la lista como su única `quality`. Consulta [una copia en cada una de varias resoluciones](../guides/acquisition.md#a-copy-at-each-of-several-resolutions).

El bloque también acepta `concurrency` (por defecto `8`, de `1` a `200`), que indica cuántos títulos se buscan, verifican y colocan a la vez, e `indexer_concurrency` (por defecto `3`, de `1` a `16`), que indica cuántas llamadas se hacen a un mismo indexador simultáneamente; mantén este último bajo cuando una clave de indexador se comparta.

`pause_while_streaming` (booleano, por defecto `false`) no inicia nuevos trabajos de adquisición mientras zurg está sirviendo una película o episodio, o durante diez segundos después de la última lectura. Los trabajos que ya están en marcha terminan. **Requiere reiniciar.** Consulta [pausar las descargas mientras ves](../guides/acquisition.md#pausing-downloads-while-you-watch).

`best_first` pertenece únicamente al bloque `acquisition:` y viene desactivado por defecto. Activado, hace que la primera descarga de una fuente `radarr` o `sonarr` siga el orden de preferencia del perfil de calidad. La mejor resolución permitida va primero. Cualquier versión igual o superior al corte cuenta como el corte. Cuando una versión falla, zurg baja en el perfil. Cuando está desactivado, una película toma la versión permitida más barata de verificar. Una serie toma la que `quality` clasifica primero. La pasada de mejoras se dirige después hacia el corte. La mejor versión es con más frecuencia un conjunto grande de archivos comprimidos, así que el primer archivo tiende a llegar más tarde. Consulta [tomar primero lo mejor del perfil](../guides/acquisition.md#taking-the-profiles-best-first).

`upgrades` pertenece únicamente al bloque `acquisition:` y viene activado por defecto; `upgrades: false` lo desactiva. Una película de la lista de deseados de DMM cuya versión indica una resolución inferior a la que busca `quality` permanece en la lista, y zurg obtiene una versión mejor cuando sale una. La copia anterior se elimina si zurg la obtuvo (un torrent de la cuenta a la que zurg lo añadió, o un NZB del directorio de vigilancia), y se conserva si ya era tuya. Consulta [lista de deseados de DMM](../guides/acquisition.md#dmm-wanted-list).

`exclude_dv_only` (booleano, por defecto `false`) omite las [versiones Dolby Vision sin etiqueta HDR](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr). Quita DV de `exclude_words` para permitir los híbridos.

`exclude_disc_images` (booleano, por defecto `false`) omite los [discos completos](../guides/acquisition.md#excluding-full-discs) por el nombre de la versión y comprueba los archivos seleccionados tras una descarga.

`exclude_words` (lista, por defecto vacía) también está ahí y no tiene un valor heredado de `watchlist`. Nunca se toma una versión cuyo nombre contenga una de estas palabras, desde cualquier fuente. La coincidencia es por palabra completa e ignora mayúsculas, así que `DV` no atrapa `DVDRip`. `DV`, `DoVi` y `Dolby Vision` cuentan como una sola palabra, y lo mismo `HDR10+` y `HDR10Plus`. `HDR10` y `HDR10+` son palabras distintas. Una entrada sin ninguna letra ni dígito se rechaza al arrancar. Las reglas completas y cómo se combinan con los perfiles de Radarr y Sonarr están en [excluir versiones por nombre](../guides/acquisition.md#excluding-releases-by-name).

`require_words` (lista, por defecto vacía) es lo contrario: una descarga automática solo toma una versión cuyo nombre contenga al menos una de estas palabras, con la misma coincidencia. Para remuxes únicamente, usa `require_words: [REMUX]`. También desactiva el respaldo de streaming de películas. **Require Words** en el panel lo cambia a partir de la siguiente búsqueda, sin reiniciar. Consulta [exigir palabras en los nombres de versión](../guides/acquisition.md#requiring-words-in-release-names).

`prefer_words` (lista, por defecto vacía) está junto a él, con la misma coincidencia, y tampoco tiene respaldo en `watchlist`. Una versión cuyo nombre contenga una de estas palabras, como un grupo de lanzamiento, va primero entre las versiones de su resolución, primero las de la primera palabra y después las de la segunda. Nunca va por delante de una resolución, y cuando ninguna versión tiene alguna de las palabras, zurg toma lo que habría tomado de todos modos. Consulta [preferir versiones por nombre](../guides/acquisition.md#preferring-releases-by-name).

`rank_groups` (booleano, por defecto `true`) ordena las versiones de una resolución según lo buenas que suelen ser las de su grupo de lanzamiento, según los niveles de [TRaSH Guides](https://trash-guides.info/): los grupos del Tier 01 primero y los que TRaSH califica como de baja calidad al final. Va después de `prefer_words` y, en Usenet, después de la descarga más barata, y nunca pone una versión por delante de una mejor resolución. `check_streams` (booleano, por defecto `true`) lee los streams de una versión y la descarta cuando contradicen su nombre, como un nombre HDR sobre una imagen de 8 bits o un nombre de audio sin pérdida sobre AC-3 solo. Pon cualquiera de los dos en `false` para desactivarlo. `rank_groups` no se aplica con `quality: smallest`, ni a las fuentes `radarr` y `sonarr`, cuyos perfiles ya ordenan las versiones; `check_streams` se aplica a todas las fuentes. Consulta [ordenar versiones por grupo](../guides/acquisition.md#ranking-releases-by-group) y [versiones que no son lo que dicen sus nombres](../guides/acquisition.md#releases-that-are-not-what-their-names-say).

`report_history` (booleano, por defecto `true`) informa a la lista de deseados de DMM de lo que pasó con cada título: cada versión que zurg tomó, cada versión que obtuvo o intentó y rechazó con el motivo, y, en una serie que ya ha emitido episodios, los que tiene y los que le faltan. Envía nombres de versión, tamaños, fechas de publicación, hashes de torrent y el SHA-256 de cada NZB, nunca el nombre de un indexador, un enlace, el nombre de una cuenta ni una ruta. `upload_nzbs` (booleano, por defecto `true`) envía a DMM un NZB que zurg tomó de uno de tus indexadores cuando DMM lo pide, quitándole antes todo salvo los archivos, sus artículos y la contraseña. Consulta [lo que zurg le cuenta a DMM](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title).

`youtube` (desactivado por defecto) transmite una película de la lista de deseados de DMM que ningún indexador tiene, desde la subida en YouTube de su propio estudio: `cookies` (un archivo de cookies de una cuenta con sesión iniciada, obligatorio), `ytdlp_binary` (por defecto `yt-dlp`), `js_runtime` (por defecto `node`), `channels` (ids de canal; por defecto los canales de los estudios filipinos) y `searches_per_hour` (por defecto 20). Se lee al arrancar. Consulta [transmitir una película desde YouTube](../guides/acquisition.md#streaming-a-film-from-youtube).

Establece `acquisition.max_nzb_age_days` en un número positivo de días para omitir las publicaciones de Usenet más antiguas que tu periodo de retención antes de descargarlas. El valor por defecto (`0`) no establece ningún límite. Los torrents y los NZB sin fecha de publicación conocida siguen siendo elegibles.

`audio_languages` y `subtitle_languages` (listas, por defecto vacías) también están ahí y no tienen respaldo en `watchlist`. Una versión solo se toma si tiene una pista de audio, o una pista de subtítulos, en uno de los idiomas indicados, leída de sus streams y no de su nombre, y los idiomas anteriores de una lista van primero. Escribe códigos ISO 639 (`en`, `eng`, `de`, `ger`), con una subetiqueta para un doblaje concreto (`es-419` latino, `es-ES` castellano, `pt-BR`, `fr-CA`, `yue` cantonés, `zh-Hant` tradicional), o `original` para el idioma en que TMDB dice que se hizo el título, lo que requiere `dmm_api_key`. `audio_or_subtitles: true` (por defecto false) toma una versión con el audio o con los subtítulos en lugar de con ambos. Por defecto, los idiomas desconocidos pasan. Pon `strict_languages: true` para exigir una coincidencia confirmada en cada vídeo principal analizado tras la descarga. Sin un análisis de vídeo utilizable, la descarga se rechaza entonces. Consulta [elegir por idioma de audio y subtítulos](../guides/acquisition.md#choosing-by-audio-and-subtitle-language).

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `name` | string | obligatorio | Letras, dígitos, `_` y `-`, único. Identifica la cola guardada de la fuente, así que mantenlo estable. |
| `type` | string | obligatorio | `plex_watchlist`, `dmm`, `seerr`, `radarr` o `sonarr`. `dmm` es tu [lista de deseados de DMM](../guides/acquisition.md#dmm-wanted-list), que se lee con `dmm_api_key` y se añade como `dmm-wanted` siempre que esa clave esté definida; escríbelo con `enabled: false` para desactivarlo. Como máximo uno. |
| `enabled` | bool | `false` | Una fuente desactivada se conserva en el archivo y no se consulta. Una fuente `radarr` o `sonarr` desactivada sigue leyéndose, en modo solo lectura, por la vista de duplicados de la página de gestión de [duplicados](../guides/acquisition.md#finding-duplicate-releases), y con `url` y `api_key` definidos zurg le pregunta cómo importa desde los endpoints de cliente de descarga de zurg y nada más; consulta [revisar un \*arr que solo usa zurg como cliente de descarga](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client). |
| `check_every_secs` | int | `60` | Cada cuánto se consulta la fuente. |
| `url` | string | | `seerr`, `radarr` y `sonarr`: la URL base HTTP(S) del servicio, sin credenciales, query ni fragmento. Se aceptan una URL base y un `/api/v1` final (Seerr) o `/api/v3` (Radarr, Sonarr). |
| `api_key` | string | | `seerr`, `radarr` y `sonarr`: la clave API del servicio. Se envía como cabecera, nunca en una URL, y se oculta en los registros y configuraciones compartidos. |
| `library_path` | string | `mount_path` + `/__magic__` | Solo `radarr` y `sonarr`: dónde ve el \*arr el directorio `__magic__` de zurg, por ejemplo `/data/zurg/__magic__` para un contenedor que monta zurg en `/data/zurg`. Una carpeta de película o serie bajo él se coloca en la misma ruta relativa dentro de `__magic__`; una carpeta fuera se omite. Debe ser absoluta; se aceptan rutas de Windows como `Z:\__magic__`. zurg también compara esta ruta con dónde el \*arr ve la carpeta de descargas de un cliente de descarga de zurg, e informa de una disposición que hace que las importaciones sean copias; consulta [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `remove_after_grab` | bool | `true` | Solo `plex_watchlist`; sin efecto para `seerr`, `radarr` y `sonarr`. |
| `only_new_items` | bool | `true` | Solo `plex_watchlist`; sin efecto para `seerr`, `radarr` y `sonarr`, cuyos elementos deseados siempre son trabajo pendiente. |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Mantenimiento de la biblioteca de Plex (solo en el mismo host) {#plex-library-maintenance-same-host-only}

Estos necesitan que Plex esté instalado en la misma máquina que zurg, porque leen directamente su archivo de base de datos. `plex_server_url` suele ser otro host o contenedor, y ningún endpoint HTTP puede entregar ese archivo, así que se controlan con una ruta explícita y permanecen desactivados hasta que configures una.

zurg solo **lee** esta base de datos, a través de un handle de solo lectura. Nunca escribe en ella ni detiene Plex. El único archivo que crea es una copia de seguridad (snapshot) en su propia carpeta `data/plex-backups/`, nunca en el directorio de Plex.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `plex_database_path` | string | `""` | Ruta completa a `com.plexapp.plugins.library.db`. Si está vacía, desactiva todas las funciones de esta sección. Con rex como servidor de Plex, zurg no toma copias de seguridad ni ejecuta la limpieza de la papelera, ya que rex no tiene esa base de datos. |
| `plex_sqlite_binary` | string | donde Plex lo instala: `/usr/lib/plexmediaserver/Plex SQLite` en Linux, `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite` en macOS, `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` en Windows | Plex incluye su propia versión de SQLite. Un `sqlite3` estándar puede fallar con esta base de datos o dañarla. |
| `plex_backups_keep` | int | `5` | Número de copias de seguridad que se conservan. Cada una ocupa el tamaño de la base de datos completa. Un `0` explícito solo observa y nunca toma copias. |
| `plex_backups_every_mins` | int | `15` | Intervalo mínimo entre copias, para que un zurg que se reinicia en bucle no copie la base de datos en cada reinicio. |
| `plex_trash_sweep_every_mins` | int | sin definir (ver nota) | Frecuencia con la que se eliminan las entradas de Plex cuyos archivos ya no están en el mount. Si no la defines, zurg decide: la eliminación se ejecuta cada 60 minutos cuando nada más vacía la papelera de Plex, y se detiene cuando Plex sigue vaciándola. Un `0` explícito desactiva la eliminación propia de zurg y deja la papelera en tus manos (el panel muestra el valor sin definir como un campo **Auto** vacío, y el `0` como `0`). Un valor negativo desactiva por completo la limpieza, incluida la reparación. `0` **no** devuelve a Plex el vaciado de su propia papelera, que se controla con `plex_settings_ignore` y con el interruptor **Let Plex Empty Its Own Trash** del panel. Consulta [Quién vacía la papelera](../guides/plex.md#who-empties-the-trash). |
| `plex_trash_sweep_max_items` | int | `50` | Número máximo de entradas que puede eliminar una limpieza. Si se supera, la limpieza se cancela sin eliminar nada. |
| `plex_trash_sweep_max_percent` | int | `10` | El máximo que una limpieza puede eliminar de una biblioteca de Plex, como porcentaje de sus películas y episodios, incluidos los que están en la papelera, redondeado hacia arriba para que una biblioteca de dos o más elementos pueda perder uno. Una biblioteca que supere su cuota, o en la que todas las entradas sean eliminables (incluida una biblioteca de un solo elemento), conserva todas sus entradas en esa limpieza, y las demás se procesan con normalidad. |
| `plex_trash_sweep_min_age_days` | int | `14` | Tiempo que una entrada conserva su icono rojo de papelera antes de que la limpieza pueda eliminarla. Es el valor de reserva para las entradas sobre las que zurg no tiene veredicto. Un lanzamiento que zurg sabe que está muerto de forma permanente se elimina sin esperar, y uno que todavía está en reparación se queda independientemente de su antigüedad. Un `0` explícito elimina en cuanto lo permitan las demás protecciones. |

**Por qué las copias de seguridad**: Plex ya hace una copia nocturna por su cuenta, pero el peligro es que el mount se altere mientras Plex está escaneando, lo que puede vaciar una biblioteca en segundos. Una copia nocturna puede tener 24 horas de antigüedad en ese momento; una tomada justo antes de que zurg toque el mount tiene segundos.

#### Lo que la limpieza de la papelera nunca eliminará {#what-the-trash-sweep-will-never-remove}

La papelera de Plex no es una lista de cosas que se pueden borrar. Es una lista de candidatos, y una buena parte están mal.

- **Un elemento que todavía tiene archivo.** Plex marca como eliminada una película entera cuando desaparece una sola de sus versiones, así que un elemento en la papelera suele tener versiones que todavía se reproducen. En lugar de borrarlo, el barrido elimina la versión fantasma, y eso hace que el elemento salga de la papelera con sus colecciones, carátulas, estado de visualización y `added_at` intactos. Si esa reparación falla por el motivo que sea, el elemento se **deja tal cual**: se queda en tu biblioteca con su icono de papelera. Nunca se borra.
- **Una serie o temporada cuyos episodios siguen ahí.** Estos no tienen ningún archivo, así que nada del montaje puede justificar quitar uno.
- **Cualquier elemento cuyo archivo no se haya confirmado individualmente como ausente**, justo antes de eliminarlo.

La eliminación se hace por elemento, no con el `emptyTrash` de Plex. `emptyTrash` afecta a toda la sección y se llevaría justo las entradas de arriba, que es lo único que el barrido no debe hacer.

#### Bibliotecas que no están en el montaje de zurg {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` es una opción única para todo el servidor de Plex, así que desactivarla para el montaje de zurg también hace que cada otra biblioteca del servidor deje de vaciar su papelera, incluidas las que están en un disco local o en un NAS. El barrido por elemento no puede ocuparse de esas: zurg no puede garantizar que un archivo de otro disco esté realmente eliminado.

Por eso, siempre que el barrido elimine entradas (`plex_trash_sweep_every_mins` sin definir mientras zurg mantiene `autoEmptyTrash` desactivado, o definido por encima de `0`), cada pasada también llama al **Empty Trash** propio de Plex para cada sección de biblioteca que tenga algo en su papelera y **ninguna ubicación en, por encima o por debajo de `mount_path`**. Así esas secciones recuperan lo que `autoEmptyTrash` hacía por ellas antes de que zurg existiera. Se ejecuta con las mismas protecciones que el resto del barrido: no mientras Plex está escaneando (se vuelve a preguntar justo antes), y solo después de la copia de seguridad de la base de datos. Una sección se deja en paz durante esa pasada cuando:

- una de sus carpetas no se puede listar o no lista nada, que es lo que parece un disco desmontado;
- un elemento de su papelera todavía tiene un archivo que se puede leer, o uno que zurg no puede leer;
- una de sus carpetas está en el montaje de otra instancia de zurg (un `version.txt` en esa ruta o por encima), que esa instancia protege por sí misma.

zurg nunca elimina uno a uno elementos de otro disco a partir de sus propias comprobaciones de archivos. Una **sección mixta**, con una ubicación en el montaje de zurg y otra en otro sitio, se queda con el barrido por elemento, así que sus entradas en el otro disco permanecen en la papelera: dale a ese disco una biblioteca propia, o vacía la papelera a mano. `plex_trash_sweep_max_items`, `plex_trash_sweep_max_percent` y `plex_trash_sweep_min_age_days` solo se aplican al barrido por elemento; el Empty Trash de Plex vacía toda la papelera de la sección de una vez y no tiene límite de antigüedad. zurg lee cada carpeta por la ruta que guarda Plex, así que si Plex está en un contenedor que ve otras rutas que zurg, esas secciones se dejan en paz. Solo se vacían las secciones de películas y series.

#### zurg ya sabe si va a volver {#zurg-already-knows-whether-it-is-coming-back}

Para cada archivo ausente, el barrido consulta primero el estado de reparación que zurg tiene para él, antes de recurrir al temporizador:

| El veredicto de zurg | El barrido |
|---|---|
| el archivo sigue apareciendo (los filtros lo ocultan del montaje) | recurre a la ventana de antigüedad |
| roto, y la reparación no se ha dado por vencida | **mantiene la entrada**, sin importar cuánto tarde la reparación |
| roto con un motivo de reparación imposible de forma permanente (infringing, invalid, not allowed, …) | **la elimina de inmediato**, porque esperar no lo puede devolver |
| sin veredicto: el torrent salió por completo de la cuenta, o la ruta no se resuelve | recurre a la ventana de antigüedad |

Un elemento con varias versiones se evalúa como un conjunto: si una versión todavía está en reparación, se mantiene la entrada completa, y una entrada solo se considera muerta cuando lo están todas las versiones. Un fallo en la consulta nunca es motivo para borrar: todo lo que zurg no puede confirmar se gestiona con la ventana de antigüedad de abajo, igual que antes.

#### El icono de la papelera es un estado, así que la eliminación espera {#the-trash-icon-is-a-status-so-removal-waits}

Plex tiene tres estados, y solo el del medio se ve como un problema:

| Estado | Lo que ves |
|---|---|
| Live | una entrada normal que se reproduce |
| **Trashed** | la entrada **sigue en tu biblioteca y sigue contando**, en gris con un **icono de papelera rojo**, y no se reproduce |
| Purged | nada: la entrada desaparece de Plex por completo |

El icono de papelera es el único aviso que tienes de que el contenido ha desaparecido, y purgar la entrada se lleva ese aviso con ella: el elemento deja de verse roto y simplemente deja de existir. Por eso, una entrada sobre la que zurg no tiene veredicto se deja en paz hasta que haya llevado el icono durante `plex_trash_sweep_min_age_days`. Ese margen es tu oportunidad para verla y volver a adquirirla; lo que siga roto después era basura que convenía eliminar.

También actúa como una tercera capa de seguridad, por debajo de los límites y de la comprobación del mount: un problema transitorio del mount se resuelve solo mucho antes de que pase ese margen.

El periodo de gracia se aplica **solo a la eliminación**. Una reparación devuelve un elemento reproducible a tu biblioteca, así que se hace en la siguiente pasada sin importar nada más: esperar dejaría un elemento que funciona con un icono de papelera sin motivo.

Ninguno de estos estados toca los archivos. El archivo ya había desaparecido del mount, que es lo que causó la lápida, y nunca se borra nada de tu cuenta de debrid.

#### Cuándo se niega a ejecutarse {#when-it-refuses-to-run}

- zurg no está gestionando rclone (`rclone_enabled: false`), así que no puede responder por un montaje que no le pertenece; por eso "el archivo no está" no significa nada.
- rclone no está en marcha, o el montaje no lee. La comprobación abre y lee un archivo en lugar de llamar a `stat`, porque un `stat` se responde desde la caché de directorios de rclone y sigue dando éxito mucho después de que las lecturas hayan dejado de funcionar.
- Plex está escaneando. Un escaneo en curso todavía está decidiendo qué falta.
- Se superaría un límite. Este es el importante: **un montaje que llega vacío pero legible pasa todas las demás comprobaciones** y hace que toda la biblioteca parezca borrada. Si se supera `plex_trash_sweep_max_items`, la limpieza se aborta por completo y no elimina nada. Una biblioteca con más entradas eliminables que su parte de `plex_trash_sweep_max_percent`, o con todas sus entradas eliminables, conserva todas ellas en esa limpieza mientras se limpian las demás bibliotecas. En ambos casos, el registro lo indica.

Antes de eliminar nada se toma una instantánea, y si la instantánea falla, la limpieza se aborta.

> **Para desactivarlo:** establece `plex_trash_sweep_every_mins: 0` (eliminar la clave no es lo mismo: en ese caso zurg decide según si Plex vacía su propia papelera). Cambiarlo requiere reiniciar zurg. Esto solo desactiva la eliminación de zurg. Para que Plex vuelva a vaciar su propia papelera, usa el interruptor **Let Plex Empty Its Own Trash** del panel, o añade `autoEmptyTrash` a `plex_settings_ignore`.

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

Esa ruta es donde el paquete de Linux guarda la base de datos. En macOS y Windows escríbela completa, ya que zurg no expande `~` ni `%LOCALAPPDATA%`. `plex_sqlite_binary` ya tiene por defecto la ubicación donde Plex lo instala en cada sistema.

| Plex en | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Pon una ruta de Windows entre comillas simples en YAML para que sus barras invertidas se mantengan tal cual.

> **Ajuste relacionado de Plex, fuera de zurg:** desactiva en Plex *Settings → Library → Empty trash automatically after every scan*. Plex lo tiene activado por defecto y es peligroso en un montaje de zurg: un escaneo que se encuentre con un montaje brevemente ilegible borra la biblioteca de forma permanente en lugar de dejarla en la papelera, donde volvería al volver el montaje. zurg lo desactiva por sí mismo con la política predeterminada `guard`, y lo indica en el panel y en el registro. Si tus archivos se mueven entre carpetas de biblioteca y necesitas recuperar esa limpieza, el interruptor **Let Plex Empty Its Own Trash** de la página de configuración se la devuelve a Plex, bajo tu propia responsabilidad.

### Otras integraciones {#other-integrations}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `jellyfin_server_url` | string | `""` | URL de tu servidor Jellyfin. Activa las notificaciones de actualización de la biblioteca cuando zurg detecta cambios. Ejemplo: `http://localhost:8096` |
| `jellyfin_token` | string | `""` | Token de API de Jellyfin para la autenticación. |
| `emby_server_url` | string | `""` | URL de tu servidor Emby. Activa las notificaciones de actualización de la biblioteca cuando zurg detecta cambios. Ejemplo: `http://localhost:8096` |
| `emby_token` | string | `""` | Token de API de Emby para la autenticación. |
| `dmm_api_key` | string | `""` | Tu clave de API de DMM, que [gatekeeper](https://gatekeeper.debridmediamanager.com/) muestra una vez que patrocinas. zurg la usa para completar el id de IMDb de las versiones que no lo tienen (o que solo tienen la marca de fallo de OpenSubtitles), según la evidencia más exacta a la menos exacta: el título para el que [acquisition](../guides/acquisition.md) buscó la versión (que también conserva sus ids de TMDB y TVDB), una etiqueta `imdb-tt…` en el nombre de la versión (ambas se leen incluso sin clave), el mapeo que hace DMM del hash exacto de la versión, 500 hashes por solicitud, y después la identificación que hace DMM del nombre de la versión, el mismo que usa su página de biblioteca, 500 nombres por solicitud. Las versiones de Usenet se identifican solo por nombre. Una versión que DMM no puede nombrar mantiene un id vacío, para que el comparador de Plex pueda completarlo. Un id que zurg asignó por sí mismo (no a mano ni desde una adquisición) se compara con el mapeo que hace DMM del hash exacto de la versión una vez por semana, al iniciar y en la pasada de colocación de diez minutos, y se toma la respuesta de DMM cuando nombra otro título y su colocación se muestra segura: DMM nombra el título de la respuesta y la coloca como sí misma, y el id anterior se coloca como el mismo título (el id de un episodio como el de su serie), o el nombre de la versión se coloca como la respuesta, del mismo tipo que el id anterior, mientras el id anterior se coloca como sí mismo y ambos no son títulos del mismo nombre separados por un año. En los demás casos el id se conserva, de modo que una versión nunca se traslada a un remake, un reinicio o una película con el mismo nombre, ni de el id de una serie al de un arco, ni de una película a una serie. El mapeo de DMM tiene en cuenta los votos de conservar y descartar de sus usuarios, así que un id que se adivinó mal primero se corrige una vez que DMM lo sabe mejor. Una versión que adquisition obtuvo también se consulta solo por su nombre: cuando DMM la nombra con un título distinto al que se obtuvo, y los dos no son ambos películas ni títulos del mismo nombre, zurg asigna a la versión el id que nombra DMM y la coloca como ese título. Con una clave de patrocinador, un análisis también pide a DMM los detalles de medios que otros zurg ya compartieron para el hash de una versión, y los toma para cada archivo cuyo ruta y tamaño coincidan, en lugar de descargarlo con ffprobe. Solo con una clave de patrocinador, zurg también comparte y reutiliza las sondas para archivos de Usenet y miembros de archivos comprimidos. Envía el nombre base original, el tamaño decodificado exacto, los detalles de las pistas y una clave de contenido. Omite la URL de reproducción y el nombre personalizado. La clave es el info hash del torrent para un archivo de torrent, o un hash del Message-ID del primer artículo para Usenet. Los archivos de Usenet usan la clave del primer volumen. DMM conserva el primer resultado para cada clave y tamaño. zurg envía hasta 100 sondas por solicitud y como máximo seis solicitudes por minuto. Con `rex_url` o `magic.placement` configurados, zurg también pide a DMM que coloque cada versión, 100 versiones por solicitud: si es una película o una serie, los ids de IMDb y TMDB de la película o serie (y el id de TVDB de una serie), y la temporada y el episodio de TMDB de cada video, con el id de TMDB del episodio y, cuando DMM los conoce, su id de TVDB (o su id de IMDb cuando TVDB no lo tiene), que rex usa para encontrar el episodio en Plex. El Torrent Manager muestra la colocación de cada versión, con un botón Place again, y enumera lo que nada colocó bajo su filtro Unplaced, cuyo **Hold 5s: Place N Visible Again** vuelve a consultar en una sola pasada, en segundo plano, todas las versiones que muestra; una barra allí y en el panel cuenta las versiones colocadas, sin colocar y en espera mientras se ejecuta una pasada. Con `rex_url` configurado, zurg envía la colocación a rex junto con cada archivo, para que rex pueda archivar un episodio donde TMDB lo tiene en lugar de leer el número de su nombre, y una actualización coloca las versiones que añade antes de archivarlas, dentro del mismo minuto que espera a sus ids; cada solicitud de colocación espera 10 segundos, o 25 milisegundos por archivo en una versión grande, para que uno de cientos de episodios no se corte. El inicio coloca el resto de la biblioteca, y cada diez minutos zurg coloca lo que cambió, incluidas las versiones nuevas: una versión asociada a otro id o renombrada por la cuenta a la que pertenece, o una que tiene archivos sobre los que DMM no fue consultado, entre ellos un archivo que renombraste. Una versión que DMM no pudo nombrar, o un video al que no pudo asignar número, se vuelve a consultar un día después. Una versión cuyos videos están dentro de archivos comprimidos se coloca según sus miembros: hasta que el analizador en ejecución haya listado un conjunto de archivos, una versión que no muestra ningún video no se consulta y conserva la colocación que tiene, y en Usenet zurg lista ese conjunto en segundo plano, incluido uno que un analizador anterior listó sin nombrar un video. Sin ninguna de las dos opciones configurada, nada se coloca y la columna de colocación del Torrent Manager lo indica. Sin esta clave, o mientras DMM la rechaza, zurg coloca cada versión por sí mismo a partir de su nombre: el título mediante la búsqueda abierta de títulos de DMM, una búsqueda por segundo para cada título, y la temporada y el episodio de una serie a partir de los nombres de sus archivos (`S01E02`, `1x02`). Encuentra menos títulos que DMM y numera los episodios como los nombran los archivos, no como lo hace TMDB, lo que difiere en anime y series largas. Un id de IMDb que establezcas como el External ID de una versión se toma como su título en lugar de buscar. Un nombre sin año, episodio ni calidad que cierre su título no se busca, y un nombre que no colocó nada no se vuelve a buscar. Una clave rechazada se vuelve a intentar un día después; una vez que DMM la acepta, DMM vuelve a colocar esas versiones. Las instantáneas ordinarias de torrents y los pares de hash e id de IMDb que encuentra el comparador de Plex siguen enviándose a DMM con o sin esta clave. Incluyen la clave cuando está configurada. La clave también lee tu [lista de deseados de DMM](../guides/acquisition.md#dmm-wanted-list) y busca lo que contiene, y cuando no hay ningún indexador escrito en ningún lugar, acquisition busca en los indexadores propios de DMM para Usenet y torrents. |

Para una colección de películas cuyos nombres de archivo de video llevan años independientes y no tienen marcadores explícitos de episodio, la colocación de rex identifica cada película por su propio nombre de archivo, en lugar de asignar a todos los archivos el ID de la primera película de la colección. Las colocaciones existentes por versión se revisan en la pasada de colocación normal; no es necesario borrar ni volver a añadir el torrent. Sin una clave de patrocinador, cada película usa la misma búsqueda por título exacto y año que una película normal, de modo que una película ausente de esos resultados permanece sin identificar en lugar de tomar el ID de otra película.

Un disco Blu-ray completo, extraído y colocado como una sola película (una carpeta `BDMV/STREAM` con flujos `.m2ts`), se envía a rex como esa película una sola vez: cuando un flujo contiene al menos la mitad del video de la versión, tal como la archiva `__movies__`, ese flujo es la película y los demás flujos son sus extras (`kind: extra`, `extra_type: other`), de modo que rex muestra una película con ellos como clips, en lugar de una fila por flujo. Un disco que divide su película en muchos segmentos cortos, un paquete de películas o una película en dos o tres partes se envía como antes.

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. Reproducción y estructura de archivos {#3-playback--file-structure}

Controla qué archivos ve tu servidor multimedia y cómo se transmite el contenido.

### Modo de streaming {#streaming-mode}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `disable_stream_proxy` | bool | `false` | Cuando es true, una lectura del **mount** redirige a la URL de descarga propia de la cuenta en lugar de pasar por zurg. El cliente debe poder conectar directamente con el proveedor. **Las URLs de TorBox contienen la clave de API completa: actívalo solo para clientes a los que le darías esa clave.** Se ignora para los bytes generados localmente, como los de Usenet. |
| `redirect_providers` | list | `[]` | La misma redirección, pero solo para los proveedores indicados: cada entrada es un tipo de proveedor (`torbox`, `realdebrid`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`) o el `name` de una cuenta, y el resto sigue pasando por el proxy. Real-Debrid marca una cuenta cuyos enlaces se abren desde varias direcciones a la vez, así que un mount compartido puede hacer proxy de esa cuenta mientras entrega enlaces de TorBox. Un enlace de TorBox lleva la clave de API de la cuenta, así que un cliente que recibe la redirección tiene la clave; entrega los enlaces de TorBox solo a clientes a los que le darías la clave. Un tipo abarca todas las cuentas de ese tipo, y una cuenta sin `name` recibe el nombre de su tipo, así que `[realdebrid]` redirige todas las cuentas de Real-Debrid. `disable_stream_proxy: true` redirige todos los proveedores sin excepción, y un backend servido localmente nunca se redirige. Igual que `disable_stream_proxy`, solo afecta a las lecturas del mount: un `.strm` siempre responde con el enlace propio del proveedor, así que una biblioteca servida mediante archivos `.strm` no se beneficia de esta opción (ver [Qué alcanza y qué no alcanza `disable_stream_proxy`](#what-disable_stream_proxy-does-and-does-not-reach)). |
| `serve_strm_files` | bool | `false` | Cuando es true, zurg sirve archivos `.strm` en lugar de los archivos de vídeo reales en el mount WebDAV. Jellyfin, Emby y Kodi leen el archivo `.strm` para obtener la URL de streaming. Las bibliotecas de películas y series de Plex no reproducen archivos `.strm` en absoluto, así que déjalo desactivado para Plex y apunta sus bibliotecas a los archivos de vídeo montados, idealmente `__magic__/__movies__` y `__magic__/__shows__`, que [`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) organiza con nombres que Plex reconoce. **Importante:** cuando está activado, los archivos de vídeo reales quedan ocultos y se sustituyen por entradas `.strm`. |
| `save_strm_files` | bool | `false` | Cuando es true, zurg escribe archivos `.strm` en un directorio `strm/` junto al binario de zurg. Es útil si quieres archivos STRM persistentes en disco (por ejemplo, para importarlos manualmente en un servidor multimedia). Usa `base_url` para las URLs dentro de los archivos. Solo reciben un `.strm` los archivos que un reproductor puede abrir: vídeo y audio reconocidos, más lo que nombre `addl_playable_extensions`. Así los subtítulos, pósters, NFO y volúmenes PAR2 quedan fuera del volcado, y cualquiera que una versión anterior haya escrito allí se elimina la próxima vez que se recorra la versión. Un `.strm` cuya URL ya no coincide, porque cambió `base_url` o lo escribió una versión anterior, se reescribe en el sitio al arrancar, o inmediatamente si cambias `base_url` en el panel. Los archivos que ya coinciden no se tocan, así que un servidor multimedia no vuelve a leer toda la carpeta en cada escaneo. |
| `strm_placed_names` | bool | `false` | Con `save_strm_files`, `magic.placement` y una `dmm_api_key` de patrocinador, guarda también un `.strm` para cada versión de los [archivos `__magic__` ordenados por título](../guides/magic.md#__movies__-and-__shows__-sorted-by-title), con los nombres bajo los que se clasifican, y su `.nfo` al lado: `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` y `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm` (también `__anime__` con `magic.anime`). Apunta una biblioteca de películas de Jellyfin o Emby a `strm/__magic__/__movies__` y una de series a `strm/__magic__/__shows__`, en lugar de a todo `strm/`, que también contiene cada versión con su propio nombre. Cada `.strm` contiene la misma URL que su equivalente con el nombre de la versión, y el árbol sigue a las carpetas ordenadas: un título recolocado se mueve, una versión mejor toma el nombre, un archivo borrado a través del mount o cuya versión sale de la biblioteca pierde su `.strm`, y una carpeta que queda vacía desaparece. Lo que nada colocó permanece solo en las carpetas con el nombre de la versión, y un archivo que un servidor multimedia guarda aquí (carátulas, su propio `.nfo`) no se toca. Si se desactiva, o si `magic.placement` o la clave desaparecen, el árbol se elimina en el siguiente arranque. Dos versiones de la misma película o episodio forman un solo `.strm`, el de la mejor versión, igual que en `__magic__`. |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**Mantén las lecturas del mount con proxy (el valor predeterminado) para la reproducción compartida de debrid.** Real-Debrid registra la IP pública de cada descargador; usar una misma cuenta desde varias IP genera una advertencia de uso compartido aunque la descarga funcione. Mantén todo el uso de esa cuenta en una única IP pública, incluidas las comprobaciones y conversiones del servidor, no solo las descargas de los reproductores. Las URLs de descarga de TorBox contienen la clave de API completa en `?token=`, así que una redirección da a cada cliente y a cada usuario compartido acceso a la cuenta, incluido el borrado; los registros del reproductor y el historial del navegador pueden conservarla. No entregues enlaces de TorBox a clientes que no sean de confianza.

Estos riesgos se aplican tanto a las redirecciones del mount con `disable_stream_proxy: true` como a las redirecciones `/strm/`. Mantener `disable_stream_proxy: false` **no** hace que la reproducción de `.strm` pase por el proxy ni que sea segura para compartir de forma remota.

#### Lo que `disable_stream_proxy` hace y lo que no alcanza {#what-disable_stream_proxy-does-and-does-not-reach}

Gobierna el montaje. No llega al endpoint `/strm/`, en ningún backend:

| La lectura llega por | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| Montaje, proxy activado (predeterminado) | pasa por zurg mediante proxy | mediante proxy |
| Montaje, proxy desactivado | `302` a la URL de la cuenta | mediante proxy: no existe ninguna URL a la que redirigir |
| Un archivo `.strm`, con cualquiera de los dos ajustes | `307` a la URL de la cuenta | mediante proxy |

Un `.strm` lo abre un reproductor con el que zurg no tiene ninguna sesión, así que el endpoint solo puede entregar una URL que el reproductor pueda descargar por su cuenta. Activar el proxy no hace que ese tráfico pase por zurg. La consecuencia que conviene tener presente: las lecturas que llegan desde archivos `.strm` no tienen contabilidad de ancho de banda, ni conmutación por error a otra cuenta durante la reproducción, ni detección de enlaces rotos, todo lo cual sí tiene una lectura del montaje. Por eso, una biblioteca servida sobre todo mediante `.strm` apenas nota el efecto de `disable_stream_proxy`, con uno u otro valor.

`serve_strm_files` y `disable_stream_proxy` son independientes, aunque versiones anteriores de esta página dijeran lo contrario. Un `.strm` se sirve como texto antes de tomar cualquier decisión sobre la reproducción, así que ambos pueden activarse a la vez. Eso sí, con `serve_strm_files` activado, cada reproducción llega al endpoint `/strm/`, justo en la fila de arriba donde `disable_stream_proxy` no cambia nada.

Al leer un `.strm` montado, zurg comprueba primero el nombre de archivo generado. Por ejemplo, `Interview.strm` abre `Interview.mkv` aunque `Interview 2.mkv` esté en la misma carpeta. Los enlaces antiguos que usan el nombre completo del archivo multimedia o un prefijo más corto siguen funcionando siempre que identifiquen un único archivo. Si dos archivos generan el mismo nombre de enlace, cambia el nombre de uno de ellos antes de abrir el enlace.

### Filtrado y detección de archivos {#file-filtering--detection}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | Extensiones de archivo que zurg debe tratar como contenido reproducible, además de los formatos de video y audio integrados. El panel normaliza los puntos, las comillas y las mayúsculas. Añade extensiones como `m3u` o `cbz` si quieres que esos archivos sean visibles y seleccionables. |
| `force_select_playable_files` | bool | `false` | Si es true, zurg selecciona automáticamente todos los archivos reproducibles de un torrent, aunque no estuvieran seleccionados originalmente. Funciona tanto con las extensiones de video integradas como con `addl_playable_extensions`. Es útil cuando un torrent tiene archivos de video sin seleccionar a los que quieres acceder. |
| `delete_torrent_if_extensions_found` | list | `[]` | Si cualquier archivo de un torrent tiene una de estas extensiones, todo el torrent se borra de RD. Es útil para eliminar automáticamente torrents que contengan material no deseado, como archivos `.rar` (no los extraídos por RD) o archivos `.zipx`. |
| `stream_compressed_archives` | bool | `true` | Sirve un archivo empaquetado dentro de un archivo comprimido descodificándolo mientras se lee. El descodificador mantiene una ventana de tamaño limitado en memoria. Ponlo en `false` para rechazar los archivos comprimidos como lo hacían las versiones anteriores. |

Los formatos reproducibles integrados son `.avi`, `.flv`, `.m2ts`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpg`, `.mpeg`, `.ts`, `.webm`, `.wmv`, `.mp3`, `.flac`, `.m4a` y `.m4b`.

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### Metadatos y nombres {#metadata--naming}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `retain_folder_name_extension` | bool | `false` | **Obsoleta — se eliminará.** Cuando es true, el nombre de la carpeta es el `Name` de la cuenta tal cual, con extensión y todo, en lugar de `OriginalName` sin el `.mp4` o `.mkv` final. Solo se aplica cuando `Name` contiene `OriginalName` como subcadena; en el resto de casos el recorte se hace igualmente. `retain_rd_torrent_name` se comprueba primero y lo anula por completo. |
| `retain_rd_torrent_name` | bool | `false` | **Obsoleta — se eliminará.** Cuando es true, el nombre de la carpeta es el `Name` de la cuenta (el `filename` de Real-Debrid); cuando es false, es `OriginalName` (`original_filename`), que es el nombre que el propio torrent declara. Esto importa en un pack con un solo archivo seleccionado: Real-Debrid reduce `filename` al nombre base de ese archivo, pero `original_filename` sigue siendo el nombre del pack, así que **`false` da el nombre del pack y `true` da el nombre del archivo individual**. |
| `ignore_renames` | bool | `false` | Cuando es true, zurg ignora cualquier metadato de renombrado de los torrents y usa los nombres de archivo originales. Actívalo si los archivos renombrados están causando problemas con la detección de tu servidor multimedia. No está obsoleta. |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

Ambas opciones obsoletas usan `Name` como clave de la biblioteca, que la cuenta reescribe por debajo de zurg; los valores por defecto usan el nombre que declara el torrent, que la cuenta no toca. Al activar cualquiera de las dos se registra una advertencia al arrancar, y en una instancia que da servicio a Sonarr o Radarr (un bloque `sabnzbd:` o `qbittorrent:`) los valores por defecto son los únicos correctos: una clave de acceso que cambia tras una importación hace que se pierda el lanzamiento. El comportamiento no cambia en esta versión: los nombres de carpeta de nadie se mueven. `docs/naming.txt` contiene el conjunto completo de reglas de nombrado.

### Escrituras en el montaje {#mount-writes}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `dav_allow_rename` | bool | `true` | Si es false, un MOVE de WebDAV a través del montaje se rechaza con 403. Viene activado por defecto: renombrar un torrent o un archivo es para lo que sirve el montaje escribible y no borra nada. |

**Un DELETE de WebDAV a través del montaje siempre se acepta — no hay ninguna clave para eso.** Elimina un archivo de la biblioteca y, cuando ya no queda nada, el release de todas las cuentas de debrid que lo tenían. Antes de apuntar un programa de escritura al montaje, ten claro lo que eso cuesta: rclone vacía un archivo sobrescrito como DELETE seguido de PUT, así que cualquier cosa que reescriba un archivo en su sitio (un escritor de `.nfo`, un proceso de trickplay, un renombrado de \*arr, un `touch` suelto) en lugar de reemplazarlo borra contenido, y el montaje usa las propias credenciales de rclone, por lo que la autenticación no puede distinguir una cosa de la otra. Solo si se rechaza la mitad PUT se evita que la secuencia se complete sin hacer ruido. `mount_read_only: true` es lo que evita que un DELETE llegue a zurg.

Una escritura rechazada responde **403** y registra la clave de configuración que la permitiría, así que un cliente cuya escritura dejó de funcionar te dirá por qué en `logs/zurg.log`.

Una consecuencia que conviene conocer: cuando un programa escribe a través del montaje FUSE, la caché VFS de rclone conserva la copia modificada y reintenta la subida rechazada con un retroceso progresivo, y el montaje muestra el archivo modificado localmente hasta que se descarta esa entrada de caché. El archivo del lado del servidor no se toca en todo ese tiempo. `mount_read_only: true` evita esto por completo, porque hace que la escritura falle en el kernel, antes de que rclone guarde nada en caché.

```yaml
dav_allow_rename: true
```

Consulta también `mount_read_only`, que hace que el kernel rechace la escritura antes de que llegue a zurg.

### Caché del listado de directorios {#directory-listing-cache}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | Cuando es true, cada listado de directorio se renderiza desde cero en cada petición. Déjalo desactivado: con esta opción activada, un `PROPFIND Depth:1` de `__all__` vuelve a renderizar toda la biblioteca cada vez que se pide (medido en 59 ms para 6,120 releases, 121 ms para 2,636 releases de Usenet, 148 ms para `__magic__/__all__`), y un escaneo del servidor multimedia pide el mismo listado una y otra vez. |

```yaml
disable_listing_cache: false
```

La caché guarda el último renderizado de cada directorio de nivel superior, uno por cada variante de montaje (`/dav`, `/infuse`, `/http`), y lo devuelve hasta que la biblioteca cambie. Lo que cuenta como cambio no es una suposición: es exactamente el conjunto de eventos que ya hacen que rclone olvide su propia copia en caché de ese mismo listado (un release añadido, eliminado, renombrado o reubicado, o un archivo que se rompe o se recupera), y rclone mantiene esos listados durante **doce horas**. Así que un listado servido desde aquí nunca está más desactualizado que el que el montaje ya está sirviendo, y además hay un límite fijo de 60 segundos por si acaso.

`__magic__/__all__` (el espejo, y el único listado del espacio de nombres que merece la pena cachear, ya que la raíz que está encima contiene el espejo y un puñado de filas) además sigue la disposición almacenada, así que una importación de un \*arr invalida ese único listado y deja intacto el renderizado de cualquier otro directorio. `__downloads__` y las peticiones `Depth: 0` no se cachean en absoluto.

Las respuestas incluyen una cabecera `X-Zurg-Listing: hit` o `miss`, así que una instalación en marcha se puede medir:

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`, un directorio que puedes organizar {#__magic__-a-directory-you-can-organise}

Cada otro directorio es un filtro guardado: una versión está en `movies` porque coincide con el filtro de películas, así que no hay ningún lugar en la biblioteca donde *poner* algo. `__magic__` es la excepción: `__magic__/__all__` es una copia exacta de `__all__` y la raíz que está junto a él es tuya, y cualquier cosa se puede mover desde el espejo a cualquier otro lugar del espacio de nombres. Un movimiento reescribe una fila en `data/magic.journal`, compactada en `data/magic.json`; no se mueve ningún byte, no se renombra ningún torrent, y las filas usan como clave el hash de contenido de la versión, de modo que una reparación que reconstruye la versión no pierde dónde pusiste las cosas. Es lo que permite que Radarr y Sonarr importen por renombrado en lugar de por copia.

La documentación completa, incluido qué sobrevive a una reparación y qué significa cada rechazo, está en [docs/magic.md](../guides/magic.md).

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `magic.enabled` | bool | `false` | Sirve `__magic__` en absoluto. Desactivado por defecto: es un árbol con escritura, y un \*arr apuntado a la raíz equivocada puede reorganizar una biblioteca. Si no se ha movido nada, su propio `__all__` se lee exactamente igual que el de la biblioteca. |
| `magic.placement` | bool | `false` | Con un `dmm_api_key` de patrocinador, coloca en `__movies__` y `__shows__` cada versión que Sonarr y Radarr no gestionan, según cómo la clasificó DMM, como ubicaciones propias, lo que la saca de `__all__` (ver [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Desactivado por defecto, para que una herramienta que lea `__all__` siga encontrando sus versiones. Si se desactiva de nuevo, el siguiente arranque retira todas las versiones que zurg colocó y las vuelve a listar en `__all__`; lo que haya colocado un \*arr o un cliente se mantiene. Requiere reinicio. |
| `magic.anime` | bool | `false` | Con `magic.placement`, coloca las series que DMM clasificó como anime (TMDB las lista como animación, en japonés, de Japón) en `__anime__` en lugar de en `__shows__`, para que un servidor multimedia pueda mantenerlas en una biblioteca propia (ver [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Las películas, incluidas las de anime, se quedan en `__movies__`. Activarlo o desactivarlo mueve esas series entre `__shows__` y `__anime__`, y por tanto entre las bibliotecas de tu servidor multimedia. Si se define sin `magic.enabled` y `magic.placement`, no hace nada, y zurg lo indica al arrancar. Requiere reinicio. |
| `magic.allow_delete` | bool | `false` | Si es true, un DELETE de un **archivo** dentro de `__magic__` también borra el contenido, como siempre hace un DELETE en el montaje principal. Desactivado por defecto, un borrado solo oculta: la entrada sale de `__magic__` y permanece en `__all__` y en todos los directorios de filtro. Una carpeta de versión o un directorio nunca borran contenido, independientemente de este valor: Sonarr borra la carpeta del trabajo después de cada importación. Borrar un vídeo o una entrada dentro de un archivo comprimido también borra toda su versión una vez que nada bajo `__magic__` usa ninguna de sus partes. |
| `magic.sidecar_max_mb` | int | `32` | El archivo individual más grande, distinto de un archivo de vídeo o audio, que un cliente puede `PUT` en `__magic__`. Por encima de ese tamaño, la escritura se rechaza con **413**. Los archivos multimedia se aceptan sea cual sea su tamaño: es un \*arr importando por copia, y rechazarlos pierde el archivo (ver más abajo). |
| `magic.sidecar_budget_mb` | int | `2048` | El tamaño máximo que puede crecer todo el árbol de archivos auxiliares. Por encima de él, una escritura se rechaza con **507 Insufficient Storage**, que indica algo que 413 no dice: borrar algo hace que la misma petición tenga éxito. El total se mide recorriendo el árbol al arrancar, de modo que reiniciar no devuelve el margen a un árbol que ya está lleno, y de nuevo antes de cualquier rechazo: el árbol es el mismo directorio `data/local` en el que escribe el propio montaje de zurg, así que un archivo borrado allí a espaldas de zurg no debe seguir contando. Cero o un valor negativo toma el valor por defecto; no hay forma de pedir que no haya límite. |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` no se aplica aquí, y tampoco la ruta de borrado del montaje que no pasa por el control de acceso. Esas cubren las rutas que renombran y destruyen lo que tiene la cuenta de debrid; una escritura bajo `__magic__` no llega a ninguna cuenta. `mount_read_only: true` sigue anulándolo todo, a nivel del kernel.

Dos cosas que conviene saber. Los directorios de filtro no se tocan por diseño, así que una versión que moviste dentro de `__magic__` sigue apareciendo en `recent` y `movies` con su nombre original: apunta un servidor multimedia a `__magic__` **o** a los filtros, no a ambos. Y cualquier cosa realmente nueva que se escriba en el montaje (un `.nfo`, un subtítulo, un póster) acaba en el `data/local` propio de zurg y se fusiona en el listado, por eso los archivos auxiliares junto a una versión simplemente funcionan.

#### Archivos complementarios, y para qué sirven los dos límites {#sidecar-files-and-what-the-two-caps-are-for}

El montaje integrado es una unión cuyo primer upstream es `data/local`, así que cuando un programa crea un archivo nuevo en el montaje, rclone lo escribe ahí y nunca se le pregunta a zurg. Nada limita ese árbol, salvo que [`union_writable: server`](#rclone-settings) invierta el orden de la unión; en ese caso, la creación llega a zurg como un `PUT` y se rechaza fuera de `__magic__`, y dentro de `__magic__` está acotada por los dos límites, excepto para los archivos multimedia. Un archivo de vídeo o audio mayor que `sidecar_max_mb` se acepta y no se descuenta de `sidecar_budget_mb`, mientras que uno más pequeño solo tiene que caber en ese presupuesto. Como rclone ya le ha dicho al \*arr que la copia se completó, una subida rechazada se quedaba en su caché de escritura, desaparecía al reiniciar y el \*arr desvinculaba el episodio. Una copia de un archivo que la biblioteca ya tiene se convierte de nuevo en una colocación en cuestión de minutos cuando es mayor que `sidecar_max_mb`, con [algunas excepciones](../guides/magic.md#copies-an-arr-made-instead-of-moving), igual que con el orden predeterminado. Las [comprobaciones de disco](cli.md#zurg-doctor) de `zurg doctor` avisan del resto.

Con el orden predeterminado, los dos límites son para el otro tipo de cliente: uno que monta `/dav` directamente, sin ninguna unión delante. Esos clientes envían a zurg el `PUT`, y zurg escribe el cuerpo en `data/local/__magic__/<path>`, el mismo directorio que sirve la unión, de modo que ambas vistas muestran un único directorio en lugar de dos. Sin un límite, eso sería un almacén de archivos general accesible por WebDAV, que es lo que `sidecar_max_mb` y `sidecar_budget_mb` evitan para todo excepto los archivos multimedia.

De lo que es `__magic__` se derivan dos reglas, y ambas son rechazos que un cliente puede ver:

- **El espejo es de la biblioteca.** `__magic__/__all__` y las carpetas de lanzamiento que están directamente dentro se calculan, así que un `MOVE`, `MKCOL` o `DELETE` dirigido a cualquiera de ellos devuelve **403**: una fila allí sería una segunda dirección para un lanzamiento que ya tiene una. Más abajo está la carpeta propia de un lanzamiento, donde escribir es tan normal como en cualquier otro sitio; es donde un \*arr deja el `.nfo` junto a un archivo que ha importado.
- **Nada de lo que responde la biblioteca puede sobrescribirse.** Una carpeta de lanzamiento, una entrada de una de ellas y una ruta en la que un movimiento haya colocado algo se generan a partir de la biblioteca, así que un `PUT` o un `MOVE` de un archivo real sobre cualquiera de ellos devuelve **403**. Esto incluye un nombre dentro de una carpeta de lanzamiento que el lanzamiento no tiene: el listado de la carpeta es el del lanzamiento, así que un archivo añadido entre sus entradas no lo listaría nadie.
- **Una colocación nunca destruye un archivo real.** Mover algo que tiene la biblioteca a una ruta ocupada por un archivo auxiliar se rechaza en lugar de sobrescribirlo, incluso con `Overwrite: T`. Lo mismo vale para un directorio de archivos reales movido en sentido contrario: no puede renombrarse a una ruta que responda la biblioteca, porque sus archivos quedarían en una carpeta que lista el lanzamiento y nada más.

Un `DELETE` de un archivo auxiliar lo borra de verdad, y es el único caso dentro de `__magic__` en que borrar no es un marcador de eliminación: un marcador oculta una entrada que la biblioteca sigue teniendo en otro sitio, mientras que los bytes de un archivo auxiliar viven en `data/local` y en ningún otro lugar.

#### La página `__magic__` {#the-__magic__-page}

El panel tiene una página propia para el espacio de nombres, en `/magic/`, enlazada desde los accesos rápidos del panel siempre que `__magic__` esté configurado o servido. Es donde se ve la tabla, y es el único lugar desde el que se llega a dos de sus estados.

Muestra cuántas filas hay almacenadas (placements, tombstones y directorios, contados por separado), cuánto ocupan en disco el journal y la snapshot, cuánto del `sidecar_budget_mb` está usando el árbol de sidecars, y el tamaño de todo `data/local`. Ese último número es el que hay que vigilar: un cliente que copia en vez de mover deja ahí los bytes, así que un `data/local` que crece hasta gigabytes significa que algo está importando al revés. Las filas se agrupan por release; una tabla muy grande se trunca en la página y se indica cuántas filas faltan, pero los contadores de arriba siempre son del total de la tabla.

La lista de filas almacenadas muestra las primeras mil filas, y un \*arr deja un tombstone en cada importación, así que en una biblioteca organizada la mayoría de las filas quedan más allá de ese punto. Un cuadro de búsqueda en las páginas de filas almacenadas y de filas colgadas encuentra un release por nombre, por una ruta dentro del mount o por su hash, y lista todas las filas almacenadas de ese release con sus botones. `data/magic.json` no sirve como alternativa: zurg lo escribe desde memoria al detenerse, así que una fila borrada a mano de ese archivo mientras zurg está en marcha vuelve a aparecer.

Hay tres botones, y todos pasan por la misma operación: que una fila deje de existir.

- **Reset** de un placement: el archivo o la carpeta vuelve a donde la biblioteca lo pone.
- **Unhide** de un tombstone: la entrada vuelve a aparecer listada en `__magic__`. No se destruyó nada para ocultarla. Un release en `__all__` que nunca aparece en `__magic__/__all__` tiene un tombstone de release. Las filas se indexan por el hash del release, así que uno que salió de la cuenta y volvió conserva su tombstone; eliminarlo antes en zurg (la página de gestión, un `DELETE`, `magic.allow_delete`) lo borra. Búscalo y haz unhide de esa fila.
- **Delete** de una fila **colgada**: aquella cuyo release, o cuyo archivo dentro del release, la biblioteca ya no tiene. Una fila así no resuelve a nada, así que no se puede listar, mover ni borrar a través del mount, y se conserva en lugar de descartarla, porque una reparación que restaure el release restaura también el sitio donde lo pusiste. Hasta esta página no había forma de limpiarla; **Clear all dangling rows** las barre todas de una vez.

Los sidecars también se listan, y los que **ya nada explica** se muestran aparte y se cuentan. Son el equivalente a una fila colgada para los sidecars: un `.nfo` o un póster escrito junto a un release que ya salió de la biblioteca, o dentro de una carpeta cuyo placement se olvidó. Siguen sirviéndose, porque un archivo real es lo último que resuelve una ruta de `__magic__` y ya nada por encima reclama ese nombre; lo único que ha desaparecido es la razón por la que se pusieron ahí. zurg nunca barre uno: un archivo dejado junto a un release borrado sigue siendo tuyo, y una reparación que devuelva el release vuelve a asociar la carpeta. Un directorio que creaste tú para sidecars a través del mount, y no a través de zurg, aparece igual aquí, porque tampoco deja ninguna fila.

Borrar un sidecar desde la página elimina el archivo de verdad, igual que lo haría un `DELETE` a través del mount. Cada botón cambia lo que el mount tiene en caché para las rutas afectadas, porque el mount mantiene un listado de directorio durante doce horas con el polling desactivado.

Si el endpoint de SABnzbd está activado, la página también lista los trabajos que le han entregado: el id por el que los conoce el cliente, su categoría, si el release ya llegó a la biblioteca y la carpeta desde la que importar cuando llegue. Sonarr y Radarr eliminan sus propios trabajos. Un trabajo en estado Failed o Stuck que ninguno de ellos va a eliminar nunca puede limpiarse desde la página. Eso ocurre cuando zurg ya no es su cliente de descargas. Ver [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side).

Los bloques `magic:` y `sabnzbd:` son editables por completo desde la [página de configuración](#sabnzbd-the-download-client-sonarr-and-radarr-see), y ambos indican **Restart Required**, y lo dicen en sentido literal: las rutas que sirven `__magic__` y el endpoint de SABnzbd se registran una sola vez, al arrancar, a partir de esos valores. Activar cualquiera de los dos lo escribe en `config.yml` y no cambia nada de la ejecución que está respondiendo; la página de `__magic__` también lo dice, en lugar de mostrar un espacio de nombres vacío.

### `sabnzbd`, el cliente de descargas que ven Sonarr y Radarr {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg puede responder a Sonarr y Radarr como si fuera un SABnzbd. Ellos le pasan un NZB, zurg escribe el archivo en `nzbs/` para el backend de Usenet, y cuando el lanzamiento ya está en la biblioteca, el trabajo aparece como **Completed** con una carpeta de trabajo en `__magic__/__all__` desde la que importar. No hay que descargar nada para importar: el \*arr renombra el archivo dentro del montaje, lo cual es una fila en la tabla `__magic__`.

Para que sea útil hacen falta las dos cosas: un proveedor `nzb` o `torbox_nzb` que lea el NZB, y `magic.enabled` para tener de dónde importar. Está desactivado hasta que lo pidas. La configuración completa, incluido lo que hay que poner en el \*arr, está en [docs/sabnzbd.md](../guides/sonarr-radarr.md).

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | Registra el endpoint en `/api` y `/sabnzbd/api`. Mientras esté desactivado, ninguna de las dos rutas existe. |
| `sabnzbd.api_key` | string | generada | Es la única barrera del endpoint; solo las llamadas `version` y `auth`, que no revelan nada privado, responden sin ella. Sonarr y Radarr no envían autenticación básica, así que estas rutas quedan fuera de ella y la clave API hace su papel. Si se deja vacía con el bloque activado, zurg genera una y la guarda en `data/sabnzbd-apikey` para que sobreviva a un reinicio. La clave nunca se escribe en el registro; léela de ese archivo. |
| `sabnzbd.cors_origins` | list | ninguna | Extensiones de navegador autorizadas a leer las respuestas del endpoint, como orígenes exactos: `chrome-extension://<id>` o `moz-extension://<uuid>`. Es para NZB Unity, que llama al endpoint desde el origen de su propia extensión. Los sitios web, `*` y los comodines se ignoran con una advertencia al arrancar. Las llamadas que necesitan la clave API no cambian. Consulta [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity). |
| `sabnzbd.categories` | list | `[tv, movies]` | Las categorías que se informan a los clientes. Todas apuntan al mismo directorio, así que esto sirve solo para que un cliente no avise de una categoría que no encuentra. Añade lo que hayas configurado en el \*arr. `*` se informa siempre. |
| `sabnzbd.history_limit` | int | `60` | Cuántas entradas del historial leen Sonarr y Radarr. zurg retiene los trabajos terminados por encima de este límite en la cola hasta que se libere un hueco, lo que ocurre cuando el cliente borra uno o cuando un trabajo lleva diez minutos sin borrarse mientras hay trabajos en espera. Iguálalo a `DownloadClientHistoryLimit` del cliente si lo subiste. `0` mantiene su valor por defecto de 60. |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | El directorio de completados que se informa a los clientes. Debe ser la ruta **que ve el \*arr**, que no es la de zurg cuando el \*arr corre en un contenedor que monta la biblioteca en otro sitio, y debe estar en el mismo volumen que las carpetas raíz, o cada importación será una copia. Consulta [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `sabnzbd.import_dropped_nzbs` | bool | activado para cada \*arr en `acquisition.sources` | Envía a Sonarr si es una serie o a Radarr si es una película un NZB que copies tú mismo en `nzbs/`, para que se importe sin Importación manual. Si no se define, está activado para Sonarr cuando hay una fuente de Sonarr configurada (habilitada, o desactivada pero con su URL y clave API), y lo mismo para Radarr. `true` lo activa para ambos, `false` lo desactiva. Los NZB que ya estén en `nzbs/` cuando se activa por primera vez no se tocan, y zurg nunca borra un NZB que hayas añadido tú. Consulta [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand). |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

La clave API es toda la autenticación, así que trata el endpoint como tratas el resto del puerto de zurg: en una red de confianza, o detrás de algo que lo sea. No se puede usar autenticación básica con él, porque los clientes nunca la envían, y un 401 se muestra al usuario como "unable to connect" en lugar de como un fallo de autenticación.

### `qbittorrent`, el cliente de descargas de torrents que ven Sonarr y Radarr {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg puede responder a Sonarr y Radarr como si fuera un qBittorrent. Ellos le pasan un magnet o un `.torrent` y zurg añade el info hash a una cuenta de debrid. Cuando el release está en la biblioteca, el torrent aparece como **finished** con una carpeta bajo `__magic__/__all__` desde la que importar. No hay que descargar nada para importar. El \*arr renombra el archivo dentro del montaje y eso es una fila en la tabla `__magic__`.

Hacen falta dos cosas para que esto sea útil. Una cuenta que pueda añadir torrents que lea el magnet, y `magic.enabled`, que le da al \*arr un sitio desde el que importar. Está desactivado hasta que se pida. La configuración completa, incluido qué poner en el \*arr, está en [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md).

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | Registra el endpoint en `/api/v2` y `/qbittorrent/api/v2`. Mientras esté desactivado, ninguna de las dos rutas existe. |
| `qbittorrent.api_key` | string | generada | El control de acceso al endpoint, junto con `username` y `password` del dashboard cuando están definidos. Los clientes la envían como bearer token cuando su campo **API Key** está relleno, y la aceptan como contraseña en `auth/login` cuando no lo está. Si se deja vacía con el bloque activado, zurg genera una y la guarda en `data/qbittorrent-apikey` para que sobreviva a un reinicio. La clave nunca se registra en el log; léela de ese archivo. |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | Las categorías que se muestran a los clientes, las dos que traen los \*arr de serie. Todas apuntan al mismo directorio, así que esto solo sirve para que un cliente no avise de una categoría que no encuentra. |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | La ruta de guardado que se muestra a los clientes, y la carpeta padre de todas las carpetas desde las que importan. Debe ser la ruta que ve **el \*arr**, que no es la de zurg cuando el \*arr corre en un contenedor que monta la biblioteca en otro sitio. Tiene que estar en el mismo volumen que las carpetas raíz, o cada importación será una copia; consulta [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). Si usas los dos endpoints, pon `sabnzbd.complete_dir` con el mismo valor. |
| `qbittorrent.cached_only` | bool | `true` | Acepta un grab solo en una cuenta que ya tenga el contenido, y lo rechaza dentro de la propia adición si no lo tiene. Es el único rechazo al que Sonarr y Radarr reaccionan. `false` permite que un grab no cacheado se descargue. Si se deja sin definir mientras `download_timeout_mins` está escrito, sigue la regla antigua: `0` es solo cacheado y cualquier otro valor descarga. Consulta [Timeouts and cached-only mode](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode). |
| `qbittorrent.download_timeout_mins` | int | `15` | Solo con `cached_only: false`. Cuánto puede estar un grab sin movimiento (sin cambio de etapa y sin subida del progreso) antes de descartar esa cuenta y probar la siguiente que acepte torrents. Un número negativo nunca descarta. |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

Quince minutos es una cifra medida, no elegida a ojo. AllDebrid deja un trabajo sano en su propia cola con todos los contadores a cero antes de mover un solo byte. Dos de dos ejecuciones se quedaron ahí 580 y 622 segundos. Las capturas están en [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md).

A qué cuenta va un grab lo deciden [`add_torrents`](#accounts) y el orden de la lista `providers:`. Un grab que caducó o que una cuenta descartó se borra de esa cuenta antes de probar la siguiente. Solo es candidata una instancia que zurg añadió para ese grab y que nunca terminó. Ninguna otra llamada de este endpoint borra nada de una cuenta de debrid.

El endpoint comprueba cada llamada por su cuenta. La clave de API lo abre, y también lo abren el `username` y `password` del dashboard cuando están definidos, o la sesión que inicia un login con cualquiera de los dos. Trata el endpoint igual que el resto del puerto de zurg. Ponlo en una red de confianza o detrás de algo que lo sea. El aviso de autenticación básica de zurg no está delante, porque los clientes tratan un 401 como un fallo de autenticación definitivo y nunca lo reintentan.

### `arr`, los Radarr y Sonarr a los que Seerr envía las solicitudes {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg puede responder a Seerr como un Radarr y un Sonarr mínimos, en `/arr/radarr`, `/arr/radarr-4k`, `/arr/sonarr` y `/arr/sonarr-4k`. Una solicitud que envía Seerr se pone en cola para su adquisición, con el perfil de calidad del servidor o el de la solicitud. Funciona junto al origen `type: seerr` o en lugar de él. La configuración está en [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr).

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `arr.enabled` | bool | `false` | Registra `/arr/*`. Mientras esté desactivada, no existe ninguna ruta. |
| `arr.api_key` | string | generada | La única barrera de los endpoints, igual que en `sabnzbd` y `qbittorrent`. Si se deja vacía, zurg genera una y la guarda en `data/arr-apikey`. La clave en sí nunca se registra en el log. |
| `arr.on_delete` | string | `unwatch` | Qué hace al eliminar contenido en Seerr. `unwatch` deja de adquirir el título en zurg y conserva lo que ya se colocó. Por ahora no se acepta ningún otro valor. |
| `arr.import_from_seerr` | object | ninguno | `url` y `api_key` de un Seerr cuyas solicitudes aprobadas y abiertas se ponen en cola una sola vez, en el primer arranque y, sin `dmm_api_key`, en el que se buscan los ids de TMDB de las series y sus episodios mientras esté configurado. |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### El addon `stremio` {#the-stremio-addon}

zurg puede funcionar como un addon de Stremio que busca en tus propios indexadores Newznab y reproduce a través del backend de Usenet. Necesita una cuenta NZB, `nzb` o [`torbox_nzb`](../providers/torbox-nzb.md), y al menos un indexador. Con `torbox_nzb`, una versión que TorBox ya tiene empieza dentro del tiempo de espera del addon si no hay otra publicación NZB en espera; una que no está en caché tiene que terminar primero en TorBox, lo que normalmente tarda más de lo que espera un reproductor. Con `cached_only: true`, esa reproducción se rechaza en su lugar. Está desactivado hasta que lo actives. La configuración y lo que pasa al reproducir están en [stremio.md](../guides/stremio.md).

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `stremio.enabled` | bool | `false` | Registra las rutas del addon bajo `/stremio/`. Mientras está desactivado, responden 404. |
| `stremio.token` | string | generado | El segmento de ruta que protege todas las rutas del addon. Es toda la autorización. Si se deja vacío, zurg genera uno y lo guarda en `data/stremio-token`. |
| `stremio.indexers` | list | `[]` | Endpoints Newznab donde buscar. Cada uno acepta `name`, `url`, `api_key` y un `api_path` opcional. Una entrada con `type: torznab` se omite, ya que el addon solo reproduce Usenet. |
| `stremio.max_results` | int | `10` | Cuántas versiones conserva cada resolución después de clasificarlas. El límite es por resolución. Cada nivel conserva una selección que va desde su versión más grande hasta la más pequeña. `0` usa el valor por defecto. |
| `stremio.search_limit` | int | `100` | Cuántas versiones se piden a cada indexador por búsqueda. Todos los demás límites eligen entre lo que se pidió, así que es el techo de toda la respuesta. `0` usa el valor por defecto. |
| `stremio.max_size_gb` | int | `0` | Descarta las versiones más grandes que este valor antes de clasificarlas, para reproductores que no soportan un remux. `0`, el valor por defecto, no descarta ninguna. Las versiones sin tamaño indicado se conservan. |
| `stremio.cache_hours` | int | `24` | Cuánto tiempo se sirve una respuesta completa de cinco o más resultados desde `data/stremio-cache` antes de volver a consultar los indexadores. Las respuestas más escasas se guardan menos tiempo. Una respuesta vacía nunca se guarda. `0` usa el valor por defecto. |

### `mcp`, el endpoint para agentes de IA {#mcp-the-endpoint-for-ai-agents}

zurg puede responder a un agente de IA a través del Model Context Protocol en `/mcp`: leer la biblioteca, averiguar por qué una versión no se reproduce y repararla. Está desactivado hasta que se pida, y va detrás de `username` y `password`. El bloque se lee al arrancar. Para conectar un cliente, los conjuntos de herramientas y lo que hay que confirmar, consulta [mcp.md](mcp.md).

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `mcp.enabled` | bool | `false` | Sirve `/mcp`. Mientras esté desactivado, responde 404. |
| `mcp.toolsets` | list | `[library, releases, repair]` | Los [grupos de herramientas](mcp.md#toolsets) que se ofrecen. `all` incluye todos los grupos y un nombre con `-` delante deja uno fuera, como en `[all, -config, -system]`. Un nombre desconocido se ignora con una advertencia al arrancar. |
| `mcp.read_only` | bool | `false` | Oculta todas las herramientas que cambian algo, sin importar lo que diga `toolsets`. |
| `mcp.allow_unauthenticated` | bool | `false` | Sirve `/mcp` aunque no haya un `username` configurado. Si no se activa, zurg lo rechaza, porque estas herramientas borran releases y cualquiera que pueda llegar al puerto podría llamarlas. |
| `mcp.allow_lifecycle` | bool | `false` | Ofrece las herramientas que detienen zurg, controlan su servicio o reinician el montaje. |
| `mcp.page_limit` | int | `50` | Cuántos elementos devuelve un listado cuando quien llama no indica un límite. El tope es 500. |
| `mcp.max_result_kb` | int | `256` | El tamaño máximo de un solo resultado. Una página más larga se recorta y se indica que ocurrió. |
| `mcp.session_timeout_mins` | int | `30` | Cierra una sesión inactiva durante este tiempo. Un número negativo la mantiene hasta que zurg se detiene. |

```yaml
mcp:
  enabled: true
```

### Análisis de medios {#media-analysis}

| Opción | Tipo | Por defecto | Descripción |
|--------|------|---------|-------------|
| `auto_analyze_new_torrents` | bool | `false` | Cuando es true, zurg ejecuta ffprobe automáticamente en cada torrent recién añadido para extraer los metadatos del medio (resolución, códecs, duración, pistas de audio y subtítulos). Estos metadatos alimentan los filtros de directorio basados en etiquetas como `zurg_4k`, `zurg_aud_eng` y los niveles de duración. Desactívalo si no usas filtros basados en etiquetas o si quieres reducir el uso de CPU en las nuevas adiciones. Siempre está activo mientras `rex_url` esté configurado. |
| `ffprobe_binary` | string | `"ffprobe"` | Ruta al ejecutable de ffprobe. Solo hace falta si ffprobe no está en el PATH de tu sistema. Se usa para el análisis de medios. |
| `analysis_workers` | int | `1` | Cuántos lanzamientos analiza a la vez pasada de análisis completo: el botón Analyze & Tag Library del panel y, con `rex_url` configurado, las pasadas que analizan lo que todavía no se ha analizado. Cada worker mantiene en memoria el análisis de un lanzamiento y, en Usenet, una lectura del servidor de noticias, así que más workers terminan antes una biblioteca grande, pero usan más memoria y conexiones. Cero o menos es el valor por defecto. Con `dmm_api_key` configurada, una pasada también pide a DMM los análisis guardados, como máximo un lanzamiento cada 3 segundos, sin importar lo que indique este valor. |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. Salud y reparaciones (automatización) {#4-health--repairs-automation}

La sección de "configúralo y olvídate". Controla cómo zurg mantiene sana tu biblioteca detectando y arreglando automáticamente los torrents rotos.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | Activa la reparación automática de torrents. Si no se define, está activada. Cuando un torrent deja de estar disponible (por ejemplo, porque se ha eliminado de la caché de RD), zurg intentará encontrar un reemplazo y añadirlo. En AllDebrid, además, reinicia un magnet que ha fallado por un motivo que un segundo intento puede arreglar, como falta de peers o un error del tracker, en lugar de dejarlo fallido. **Importante:** solo una instancia de zurg debe tener la reparación activada para evitar conflictos. Si esta opción y `delete_error_torrents` están desactivadas, zurg deja los torrents fallidos tal cual en la cuenta y solo los registra en el log. |
| `repair_every_mins` | int | `60` | Cada cuántos minutos zurg busca torrents rotos que necesitan reparación. Valores más bajos detectan los problemas antes, pero aumentan el uso de la API. |
| `repair_timeout_mins` | int | `30` | Tiempo máximo (en minutos) que zurg espera a que termine una reparación. Si una reparación tarda más, el torrent se marca como roto y se omite hasta el siguiente ciclo de reparación. |
| `stalled_download_mins` | int | `10` | Minutos mínimos antes de considerar que una descarga en curso está estancada. El umbral real es `max(GB_downloaded, stalled_download_mins)`, así que las descargas grandes tienen más tiempo automáticamente. Auméntalo para torrents lentos o con pocos seeders (por ejemplo, en trackers públicos) que necesitan más tiempo para completarse. |
| `restrict_repair_to_cached` | bool | `false` | Si es true, zurg solo usa para las reparaciones torrents que ya están en caché de Real-Debrid. Así las reparaciones son más rápidas (no hay que esperar descargas), pero pueden fallar si no existe una alternativa en caché. Si es false, zurg puede añadir torrents no cacheados que tardarán en descargarse. |
| `only_full_torrent_repair` | bool | `false` | Si es true, la reparación vuelve a insertar el torrent completo con su selección original de archivos o se rinde. Si ese primer paso falla, el torrent se marca como roto de inmediato, sin pasar por las estrategias de archivo comprimido ni por archivo individual que seguirían en otro caso. |
| `check_for_changes_every_secs` | int | `15` | Cada cuántos segundos zurg consulta Real-Debrid para detectar cambios en la biblioteca (torrents nuevos, eliminados o cambios de estado). Valores más bajos significan actualizaciones más rápidas en tu servidor multimedia, pero más llamadas a la API. |
| `library_resync_every_mins` | int | `10` | Cada cuántos minutos se reconstruye la comprobación de cambios a partir de un listado completo en lugar de una sondeo ligero. Es una red de seguridad que detecta desajustes que una sonda podría pasar por alto. No es la frecuencia con la que zurg consulta. Real-Debrid sigue su propio camino e ignora esta opción. |
| `library_detail` | string | `resident` | `resident` mantiene los detalles de los archivos en memoria. `lazy` libera los detalles inactivos. `auto` libera los detalles inactivos solo bajo presión de memoria sostenida. Todos los proveedores comparten esta política a nivel de instancia. Requiere reiniciar. Consulta [Detalle de la biblioteca](#library-detail). |
| `library_detail_idle_secs` | int | `300` | Tiempo mínimo sin lecturas de detalle antes de que `lazy` o `auto` puedan liberar una tabla. La limpieza se ejecuta cada 30 segundos. Lo ignora `resident`; los valores cero o no válidos usan 300. Requiere reiniciar. |
| `downloads_every_mins` | int | `720` | Cada cuántos minutos zurg vuelve a obtener tus descargas de RD (enlaces desbloqueados y enlaces de file locker) y las monta. Son descargas que no son torrents desde RD. |
| `delete_error_torrents` | bool | `false` | Si es true, zurg elimina automáticamente de RD los torrents que están en estado de error (por ejemplo, torrents muertos que no se pueden descargar). Mantiene tu biblioteca de RD limpia, pero el torrent se borra de forma permanente. En AllDebrid, un magnet fallido que un segundo intento puede arreglar se reinicia en lugar de borrarse, incluso con la reparación desactivada, y solo se borra si ese reinicio no ayuda. Un torrent de Real-Debrid en error que aún tiene un enlace para cada archivo seleccionado se conserva y se añade a la biblioteca cuando su enlace se reproduce, y solo se borra si no lo hace. |
| `on_library_update` | string | `""` | Un comando de shell que se ejecuta cada vez que zurg detecta cambios en la biblioteca. La ruta de cada directorio cambiado se pasa como argumento. Se usa normalmente para lanzar escaneos de la biblioteca de Plex/Jellyfin en carpetas concretas y actualizar más rápido. Se ejecuta en `/bin/sh` (las rutas son `"$@"`), y en PowerShell en Windows (las rutas son `$args`, consulta [Windows](../setup/windows.md#running-a-script-when-the-library-changes)). |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### Reparar entre cuentas {#repairing-across-accounts}

Cada otra estrategia de reparación vuelve a añadir un release a la cuenta de la que salió, y eso es lo correcto mientras esa cuenta siga pudiendo producir el contenido. Para un caso concreto, en cambio, no es lo correcto.

Los servicios mantienen cachés independientes. Un release que Real-Debrid ha purgado, o que rechaza solo por el nombre del archivo, puede estar en caché en AllDebrid en este mismo momento, bajo el mismo info hash. El release no tiene nada malo. Lo que falla es la cuenta.

Así que cuando todas las cuentas que tienen un release han renunciado a él, zurg lo ofrece a las cuentas configuradas que no lo tienen, en el orden en que aparecen en tu bloque `providers`. La primera que ya lo tiene en caché lo acepta, zurg lista esa cuenta y el release gana una segunda copia como cualquier release de varias cuentas: sus propios ids de archivo, sus propios enlaces y failover de lectura entre las dos. El veredicto de la entrada se borra solo en cuanto exista una copia que se pueda reparar.

No hay ningún ajuste. Configurar una segunda cuenta es la decisión, y zurg ya la lista, sirve desde ella y hace failover de lecturas hacia ella. Preguntarle por un release que la primera cuenta no puede producir es lo mismo dentro de ese esquema. Sigue a `enable_repair` como cualquier otra reparación.

El botón de reparación de un release también hace esto, y en el orden correcto: primero reintenta la cuenta que tiene el release, exactamente como siempre, y solo ofrece el release a otras cuentas si ese intento falla. Es el único camino que funciona con el barrido de reparación completamente desactivado.

Lo que evita que esto se convierta en un bucle de añadidos es la forma de la oferta, no un interruptor:

- **A una cuenta solo se le entrega contenido que ya tiene.** La oferta es un añadido que se retira y se borra otra vez salvo que la cuenta lo complete en quince segundos. Una cuenta que tendría que descargar el release desde el swarm queda exactamente como la encontró, sin gastar cuota de transferencia. Esto es una reparación, nunca una nueva descarga. `restrict_repair_to_cached` no controla esto y nunca se lee aquí: esa clave es sobre una cuenta que repara su propia copia, y este camino es solo para caché sea cual sea su valor.
- **Solo un release que nada puede servir.** Un release que funciona nunca se copia, ni tampoco uno al que la reparación todavía no haya renunciado.
- **Una cuenta que dice que no se le pregunta cada vez menos.** La espera tras un fallo empieza en un día y se duplica con cada nuevo fallo, hasta unas dos semanas. Un release que solo está fuera de caché esta semana se vuelve a encontrar en cuestión de días; uno que se ha ido para siempre se convierte en una consulta quincenal. Sin ese decaimiento, always-on significaría un añadido diario para cada release muerto en cada cuenta, para siempre.
- **Como máximo diez releases por barrido**, así que el primer barrido tras añadir una segunda cuenta procesa el trabajo acumulado a lo largo de horas y no en una sola ráfaga.

Una cuenta que ya tiene una copia del release nunca recibe una segunda instancia de él, por muy rota que esté la copia que tiene: las estrategias de reparación se ocupan de esa cuenta, y en Real-Debrid un añadido duplicado nunca llega a descargarse. Los releases cuya clave no es un info hash de bittorrent, que es como el backend de Usenet identifica los suyos, nunca se ofrecen a nadie.

Este es el único punto en el que zurg añade contenido a una cuenta cuyo contenido caduca sin que nadie lo pida. La reparación no vuelve a añadir un release a una cuenta así por temporizador, porque volver a descargar contenido que el servicio ha retirado deliberadamente es el patrón que esos servicios llaman abuso. Una oferta en caché no es eso: no se descarga nada, no se gasta cuota, y el contenido que se reclama ya está en la caché del servicio porque alguien más lo puso allí.

### Detalle de la biblioteca {#library-detail}

**`library_detail: resident` sigue siendo el valor por defecto.** Elige un modo y el tiempo de inactividad en la página de configuración del panel o en `config.yml`. Ambos ajustes se aplican tras reiniciar zurg; guardarlos no cambia parcialmente una biblioteca que ya está en marcha. La política se aplica a todos los proveedores de la instancia.

| Modo | Comportamiento | Compromiso |
|---|---|---|
| `resident` | Mantiene en memoria los detalles de archivos de cada release. | Acceso predecible y sin recargas de detalles; mayor memoria retenida. |
| `lazy` | Libera los detalles tras `library_detail_idle_secs` sin uso. | Reduce la memoria en reposo aunque haya RAM de sobra; acceder a detalles fríos implica una recarga. |
| `auto` | Mantiene los detalles mientras haya memoria disponible y libera las tablas inactivas más antiguas cuando hay presión sostenida. | Responde a las condiciones en tiempo de ejecución; añade monitorización de presión y una latencia de recarga menos predecible. |

Los nombres, tamaños, renombrados y visibilidad siguen disponibles para los listados en todos los modos. Al abrir o reparar un archivo, los detalles liberados se reconstruyen bajo demanda. `auto` no recarga toda la biblioteca de golpe cuando la presión termina: los detalles vuelven a cargarse según se usen y permanecen residentes hasta que la presión y la ventana de inactividad permitan volver a liberarlos.

#### Detección automática de presión {#automatic-pressure-detection}

`auto` muestrea cada 30 segundos. Dos lecturas, separadas al menos 30 segundos entre sí, iguales o superiores al **90%** de un presupuesto medido inician el desalojo, en lotes de como máximo **128 tablas inactivas** por barrido. El desalojo continúa hasta que el uso llega al **80%** o menos, y luego hace una pausa de al menos un minuto antes de considerar un nuevo episodio. Los picos breves no inician el desalojo. La ventana de inactividad configurada siempre se aplica.

La lectura más ajustada disponible es la que decide:

- **Memoria del host:** total menos memoria disponible, incluyendo la estimación del sistema operativo sobre las cachés recuperables. Una caché de archivos llena por sí sola no es escasez de RAM.
- **Contenedores Linux y límites de servicio:** `memory.max` y `memory.high` de cgroup v2, o `memory.limit_in_bytes` de v1, junto con el uso propio de cada ancestro visible. La caché de archivos fría se descuenta. Los límites del contenedor se releen en tiempo de ejecución; los namespaces de cgroup privados pueden ocultar límites por encima de la raíz visible.
- **Un presupuesto de ejecución explícito:** un `memory_limit_mb` positivo, en MiB, se compara con la memoria gestionada por Go. `GOMEMLIMIT`, si está definido, tiene prioridad; `GOMEMLIMIT=off` desactiva esta señal concreta. La presión del host y del contenedor sigue aplicando. El límite automático de Go derivado de las cachés de Usenet se ignora, porque sube junto con el heap activo y no mide la RAM disponible.

No se necesita ningún presupuesto adicional para activar `auto`:

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

Sin una medición utilizable, el desalojo automático se pausa. Esto es una optimización de memoria gradual, **no un límite de memoria estricto**: los archivos activos, los cambios sin guardar, las instantáneas de recuperación y otras cachés pueden dominar la memoria, y los picos repentinos de asignación pueden superar al barrido. `memory_limit_mb` sigue siendo un límite blando del recolector; ponerlo por debajo de los datos en vivo puede provocar una recolección de basura excesiva.

#### Integridad de datos y costo {#data-integrity-and-cost}

Al desalojar, se conserva una **instantánea de recuperación comprimida** además del volcado existente `data/*.zurgtorrent`. Al recargar desde disco, debe coincidir con esa instantánea. Si el volcado falta, está dañado o ha sido reemplazado, zurg restaura la instantánea, mantiene el release en memoria y vuelve a intentar guardar los datos recuperados. `auto` también vuelve a intentar guardar las tablas sucias inactivas cuando la presión ha terminado, con una pasada de guardado aparte y acotada. Las escrituras de archivos y los cambios de estado recuperan la propiedad de inmediato, incluidas las escrituras a través de un puntero que un stream mantiene durante el desalojo. Los guardados fallidos dejan los cambios en memoria y marcados como pendientes. Las escrituras solapadas no son confirmadas por un guardado anterior. Aun así, hace falta un guardado exitoso para que los cambios sobrevivan al cierre del proceso.

Medido en un Mac con Apple Silicon y Go 1.26.4, usando 500 releases por tipo a través de las rutas de conversión y persistencia, incluida la instantánea de recuperación:

| Tipo | Bytes resident/entrada | Bytes lazy/entrada | Reducción | Reconstrucción media |
|---|---:|---:|---:|---:|
| Película de Real-Debrid, 3 archivos | 3,662 | 2,845 | 22% | 88 µs |
| Pack de temporada de Real-Debrid, 24 archivos | 15,670 | 7,366 | 53% | 371 µs |
| TorBox, 2 archivos | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid, 1 archivo | 2,580 | 2,516 | 2% | 55 µs |
| Conjunto RAR, 7 volúmenes | 5,343 | 3,303 | 38% | 109 µs |

Estas son cifras de heap retenido por release, no el RSS de todo el proceso. Las reconstrucciones leen archivos locales escritos recientemente; el almacenamiento frío o remoto puede tardar más. Elige `lazy` para una recuperación de memoria idle constante, o `auto` para recuperarla solo bajo presión. Mantén `resident` cuando el acceso predecible importe más que la RAM. Los releases pequeños ahorran poco, y la instantánea de recuperación gasta memoria a propósito para proteger los datos. Estas medidas describen las entradas desalojadas tanto en `lazy` como en `auto`; el modo automático puede retener más entradas en un momento dado.

## 5. Red y conectividad (técnico) {#5-network--connectivity-technical}

Ajustes de infraestructura que controlan cómo zurg se enlaza, se autentica y se conecta a la red.

### Enlace del servidor {#server-binding}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `host` | string | `"[::]"` | La interfaz de red a la que se conecta. `[::]` escucha en todas las interfaces (IPv4 e IPv6). Usa `0.0.0.0` si solo quieres IPv4, o una IP específica para restringir el acceso a una sola interfaz. |
| `port` | string | `"9999"` | El puerto en el que escucha zurg. Si defines la variable de entorno `PORT`, reemplaza este valor, lo cual es útil en despliegues con contenedores. |

```yaml
host: "[::]"
port: 9999
```

### Conexiones precalentadas {#warm-connections}

Abrir una conexión a un servicio debrid es caro, y usarla casi no cuesta nada. Medido desde un host real el 2026-08-29, una conexión nueva a un host de descarga de Real-Debrid cuesta un viaje de ida y vuelta TCP y después 68–85 ms de handshake TLS antes de que se pida un solo byte del archivo. Además, el transporte HTTP de zurg no abre nada hasta que una lectura lo necesita, y cierra una conexión sin uso pasados 90 segundos. En una biblioteca que no está muy ocupada, la lectura que llega después de un rato de calma paga ese coste en el camino del propio espectador.

Un suelo caliente saca eso de ese camino: cada cuenta mantiene un número fijo de conexiones ya marcadas y con el handshake hecho antes de que haya demanda, de modo que el transporte tiene una lista para usar cuando llega una lectura.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `warm_connections` | int | *(sin definir)* | El suelo para cada cuenta que no indique el suyo propio. Si no se define, cada backend conserva su valor por defecto: 1 por host para una cuenta debrid, 4 por cuenta para una cuenta de noticias. `-1` desactiva el precalentamiento en todas partes. El `warm_connections` propio de una cuenta siempre tiene prioridad, incluso sobre un `-1` global. |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**Cuánto aporta depende del host, y en los servicios debrid aporta menos de lo que parece.** Una conexión que no ha enviado nada es lo primero que estos servicios cierran, y lo hacen rápido. Medido desde un host real el 2026-08-29, manteniendo abierta una conexión en silencio y esperando a que el servidor la cortara:

| Host | Conexión en silencio | Tras servir una petición |
|---|---|---|
| un host de descarga de Real-Debrid | cerrada tras 30 s | cerrada enseguida |
| `api.alldebrid.com` | cerrada tras 15 s | todavía abierta a los 4 min |
| `api.torbox.app` | cerrada tras 15 s | todavía abierta a los 4 min |
| `api.real-debrid.com` | cerrada tras 4 s | cerrada tras 5 s |

Así que el suelo merece la pena para un host de descarga y poco más, y la API de Real-Debrid no se puede precalentar en absoluto: ningún suelo gana a un corte de cuatro segundos sin generar tráfico para mantener viva la conexión, cosa que zurg no hace. En lugar de suponerlo, **el suelo mide**: cierra sus propias conexiones a los 15 segundos y comprueba si cada una seguía viva en ese momento. Si un host sigue cerrándolas antes de que una lectura pueda usarlas, se deja de precalentar ahí y sus lecturas vuelven a abrir conexión como antes. No hace falta configurar nada para eso, y un suelo sin uso en una biblioteca tranquila no se confunde con un fallo.

Dos cosas más que conviene saber antes de subirlo:

- **El suelo de una cuenta debrid es por host, el de una cuenta de noticias es por cuenta.** Una cuenta debrid se conecta a varios hosts: un nombre de host de la API y un host de entrega por cada enlace, y cuáles son no se sabe hasta que se genera un enlace. Por eso se mantienen calientes los hosts que la cuenta ha usado de verdad. Como máximo se mantienen 16 a la vez, y se retira el que lleve 10 minutos sin uso. Una cuenta de noticias usa un único host, indicado en la configuración, y mantiene su sesión mientras lo permita el plan, por eso su suelo es el que de forma fiable compensa. Consulta [Usenet](../guides/usenet.md).
- **Las conexiones precalentadas son conexiones reales y cuentan contra el límite por host que el proveedor controla**: 32 en Real-Debrid y AllDebrid, 20 en TorBox. Por eso el suelo debrid está limitado a 4: un suelo de ese tamaño deja casi intacto el límite, mientras que uno grande lo gastaría en sockets que no transportan nada.

En las cuentas debrid el suelo queda desactivado cuando se define `proxy`, porque un proxy HTTP o SOCKS hace que zurg conecte con el proxy en lugar de con el host, y no hay nada al otro lado que merezca la pena mantener abierto.

### Autenticación y proxy {#authentication--proxy}

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|---------|-------------|
| `username` | string | `""` | Nombre de usuario para la autenticación básica HTTP. Con este campo definido, el panel, WebDAV y la propia API de zurg lo exigen junto con `password`. Las rutas de SABnzbd, qBittorrent, `/arr`, Stremio, `/strm/` y las de compartir NZB quedan fuera de esta autenticación y tienen su propia clave o token, mientras que `version.txt` y `/ready` siguen abiertos para las comprobaciones de estado. Déjalo vacío para desactivar la autenticación. |
| `password` | string | `""` | Contraseña para la autenticación básica HTTP. Debe definirse junto con `username`. |
| `frame_ancestors` | list | `[]` | Direcciones cuyas páginas pueden mostrar zurg dentro de un marco, por ejemplo para un panel como Homarr u Organizr. zurg ya permite su propio host en cualquier puerto y los demás hosts de su dominio, así que si zurg está en `zurg.example.com` o `192.168.1.20:9999` y el panel en `home.example.com` o `192.168.1.20:7575`, no hace falta nada aquí. Añade una dirección si el panel está en otra dirección, o en otro nombre sin dominio público (`nas.lan` no cubre `home.lan`), por ejemplo `https://home.example.org` o `http://home.lan:7575`. Los navegadores no conocen ninguna forma de esta regla para una dirección IPv6: si el panel está en una, como `http://[fd00::1]:7575`, abre tanto el panel como zurg mediante un nombre de host. Un `*` permite cualquier sitio, lo que permite que una página hostil oculte zurg bajo sus propios botones. Si zurg está detrás de un proxy inverso que no reenvía ni `Host` ni `X-Forwarded-Host`, zurg no sabe cuál es su propia dirección, así que añade aquí la del panel incluso si están en el mismo dominio. Requiere reiniciar. |
| `proxy` | string | `""` | Envía las peticiones de zurg a tus servicios debrid a través de un proxy. Las conexiones al servidor de noticias, la lista de seguimiento de Plex y la comprobación de actualizaciones siguen siendo directas. Admite los protocolos `http://`, `https://` y `socks5://`. Con cualquier otro valor zurg no arranca. Resulta útil si tu proveedor de internet bloquea o limita el tráfico de Real-Debrid. Ejemplo: `socks5://user:pass@host:port`. Si este campo está vacío se usa la variable de entorno `PROXY`. |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Ajustes de rclone {#rclone-settings}

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `rclone_enabled` | bool | `false` | Cuando es true, zurg gestiona un montaje de rclone automáticamente. Así no hace falta ejecutar rclone por separado: zurg lo inicia, lo supervisa y lo reinicia cuando sea necesario. El montaje usa `mount_path` como punto de montaje. |
| `rclone_binary` | string | `"rclone"` | Ruta al ejecutable de rclone. Solo hace falta si rclone no está en el PATH de tu sistema. |
| `rclone_extra_args` | list | `[]` | Flags adicionales de línea de comandos que se pasan al comando de montaje de rclone. Úsalo para sustituir los valores VFS por defecto optimizados con benchmarks de zurg (ver la tabla de abajo). Cada entrada es una sola cadena de flag. Los ajustes RC y los flags `--union-*`/`--webdav-*` del backend no se aceptan: zurg los construye él mismo, y un flag tendría prioridad sobre lo que construye (`union_writable` dejaría de describir el montaje). Tampoco se aceptan `--metadata-mapper` ni ningún flag que termine en `-command`, porque cada uno hace que rclone ejecute un programa. Para una configuración de rclone cifrada, define `RCLONE_CONFIG_PASS` en el entorno de zurg en lugar de usar `--password-command`. |
| `mount_read_only` | bool | `false` | Cuando es true, el montaje se inicia con `--read-only` de rclone, así que el kernel rechaza una escritura antes de que llegue a zurg. Nada más bloquea un DELETE sobre el montaje, por eso esta es la única forma de rechazarlo, aunque no cubre a los clientes que hablen directamente con el endpoint WebDAV. Además, evita que una escritura accidental acabe en el upstream local de la unión del montaje. Puedes sobrescribirlo por flag con `rclone_extra_args: ["--read-only=false"]`. |
| `rclone_cache_reclaim` | bool | `true` | Indica si zurg borra los árboles de caché de VFS que dejó una configuración anterior del montaje. rclone nombra su caché a partir del remote, y ese nombre se calcula a partir de los upstreams de la unión, que contienen la ruta absoluta de `data/local`. Por eso, si mueves el directorio de zurg o cambias `union_writable`, el nombre de la caché cambia y el árbol antiguo queda abandonado, fuera del cálculo del límite y sin que ningún limpiador lo revise. Al iniciar el montaje, zurg pregunta a rclone en ejecución qué árbol está activo y elimina el resto, registrando lo que liberó. Solo actúa si el árbol activo está donde rclone indica, y omite la limpieza por completo cuando `rclone_extra_args` define `--cache-dir`. Con `rclone_enabled: false` borra `data/rclone-cache` al iniciar, ya que ningún montaje lo usa. Ponlo en `false` si quieres conservar todos los árboles abandonados. Consulta [Disco que usa el montaje](#disk-the-mount-uses). |
| `union_writable` | string | `"local"` | Indica a qué lado de la unión del montaje integrado se escribe un archivo nuevo. `local`, el valor por defecto, lo escribe directamente en el upstream local (`data/local`) sin que zurg lo vea. `server` pone primero el upstream WebDAV, de modo que la creación llega a zurg: se rechaza fuera de `__magic__`, se escribe en `data/local/__magic__` dentro de él y tiene un límite de tamaño salvo que sea un archivo de vídeo o audio. Una escritura rechazada nunca llega al disco: la caché VFS de rclone la acepta y reintenta la subida con un retroceso, así que queda acotada por el límite de la caché y es visible en `logs/rclone.log`. Con el orden local, en cambio, esos bytes sin límite acabarían en `data/local`. Cambiar a `server` solo afecta a dónde se crean los archivos *nuevos*, nada más: lo que el orden local ya escribió en `data/local` se queda hasta que lo borres. La línea que zurg registra al arrancar indica el modo activo (`new files go to zurg over WebDAV (union_writable: server)`), así que es lo que conviene comprobar, no la mera presencia de la ruta `data/local`, que forma parte de la unión en cualquiera de los dos órdenes. |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### Valores predeterminados optimizados por benchmark {#benchmark-optimized-defaults}

Zurg usa ajustes de VFS de rclone probados con benchmarks y optimizados para el rendimiento en streaming:

| Ajuste | Por defecto | Motivo |
|--------|-------------|--------|
| `--buffer-size` | 256M | Buffer grande para un streaming fluido |
| `--vfs-read-chunk-size` | 32M | Cuánto tarda en acelerarse una lectura nueva. El primer fragmento se pide con este tamaño y luego se duplica, así que con 4M una lectura desde un desplazamiento frío pasaba casi todo el tiempo por debajo de la velocidad de línea. Es un tamaño de petición, no una transferencia forzada: rclone sigue dejando de descargar cuando el lector deja de leer. |
| `--vfs-read-chunk-size-limit` | 512M | Hasta dónde llega la duplicación anterior. El troceado está activado por defecto, así que este valor es un techo que la aceleración alcanza, no algo que un ajuste active. |
| `--vfs-read-ahead` | 128M | Equilibrio entre eficiencia de buffer y de ancho de banda |
| `--max-read-ahead` | 1M | Un buffer pequeño del kernel de FUSE reduce las lecturas pequeñas. No se pasa en Windows. |
| `--vfs-read-wait` | 5ms | Crítico: valores más altos causan ralentizaciones graves |
| `--vfs-cache-mode` | full | Caché completa para el mejor rendimiento. No siempre es la mejor opción para un reproductor que lee el montaje por un recurso compartido; consulta [Cuándo la caché cuesta más de lo que aporta](#when-the-cache-costs-more-than-it-buys). |
| `--vfs-cache-max-size` | 20G | Límite máximo de la caché VFS en disco. No es una clave de configuración; sobrescríbela con `rclone_extra_args`. |
| `--vfs-cache-min-free-space` | 30G, en rclone 1.64+ | Deja de cachear antes de que el disco de caché se llene. Las versiones anteriores de rclone no tienen este flag y se niegan a arrancar con un flag desconocido, así que zurg lo omite por debajo de la 1.64 y lo indica en el log. |
| `--vfs-cache-max-age` | 72h | Cuánto tiempo se conserva un archivo cacheado que no se toca. Lo importante es «no se toca», y un servidor de medios casi nunca deja nada sin tocar; consulta [Disco que usa el montaje](#disk-the-mount-uses). |
| `--vfs-cache-poll-interval` | 1m | Actualizaciones de caché ágiles |
| `--vfs-fast-fingerprint` | activado, en rclone 1.59+ | Identifica archivos sin calcular su hash. Se deja desactivado por debajo de la 1.59, con una línea en el log, por el mismo motivo. |
| `--dir-cache-time` | 12h | Los listados se mantienen durante horas; zurg olvida las entradas afectadas mediante la API RC cuando cambia la biblioteca, así que los escaneos del servidor de medios siguen rápidos |
| `--attr-timeout` | 60s | Los archivos de la biblioteca son inmutables, y los cambios de estado olvidan explícitamente las entradas afectadas. Acotado para que un tamaño obsoleto no sobreviva a una pasada de escaneo. |
| `--poll-interval` | 0 | El sondeo de cambios es tarea de zurg, no de rclone |
| `--timeout` | 5m | Tiempo de espera de IO por inactividad |
| `--no-modtime` / `--no-checksum` | activado | Ninguno tiene sentido para una biblioteca debrid, y pedirlos cuesta peticiones |
| `--async-read` | valor por defecto de rclone (activado), no se pasa | Zurg no pone este flag en la línea de comandos, y rclone lo tiene en true por defecto, así que el montaje lee de forma asíncrona y todas las cifras de esta página se midieron así. Un campo de ajuste llegó a afirmar que lo desactivaba; lo único que hacía era añadir el flag suelto, que establece el valor que ya tenía por defecto. Para desactivarlo de verdad: `rclone_extra_args: ["--async-read=false"]`. |
| `--low-level-retries` | 3 | El descargador VFS de rclone ya reinicia una lectura fallida diez veces por apertura, y cada reinicio lo reintenta el pacer del backend este número de veces. Con el valor por defecto de rclone, 10, serían 100 peticiones por una sola apertura de un archivo al que zurg responde 503 a propósito. |
| `--retries` | 1 | Presupuesto de todo el comando; en un montaje que nunca termina solo multiplica un fallo de arranque |
| `--vfs-handle-caching` | 0, en rclone 1.74+ | rclone 1.74 empezó a mantener vivos los descargadores de un archivo durante cinco segundos tras el último cierre, así que tocar un archivo cuesta cinco segundos de lo que el enlace sea capaz de transportar, y no de lo que se leyó: medido contra un servidor de 50 MB/s, una lectura de 1 MiB descargaba 245-250 MiB en lugar de 3-6 MiB, y un barrido de veinte archivos pasó de 80 MiB a 4,2 GiB. El periodo de gracia existe para `serve nfs`, que zurg nunca ejecuta. Las versiones anteriores de rclone no tienen este flag y se niegan a arrancar con un flag desconocido, así que zurg pregunta primero la versión del binario y no pasa nada por debajo de la 1.74. |
| `--log-file-max-size`, `--log-file-max-backups` | 10M y 20, en rclone 1.71+ | Sin estos flags, rclone añade datos a `logs/rclone.log` indefinidamente, y la rotación de logs propia de zurg nunca lo toca: el de una instalación llegó a 8,6 GB. rclone lo rota en archivos `rclone-<time>.log`, conservando 20 (redondeando el tamaño hacia arriba a MiB completos). Las versiones anteriores de rclone no tienen este flag, así que zurg pregunta la versión del binario y no pasa nada por debajo de la 1.71. Sea cual sea la versión, un `rclone.log` de más de 10 MiB se recorta a su último 1 MiB antes de que arranque rclone, lo que vacía un log que creció antes de la rotación o con una versión de rclone demasiado antigua para rotar. |
| `--log-level` | NOTICE | Nivel de detalle del propio rclone, siempre se pasa |
| `--cache-dir` | `data/rclone-cache` | Se resuelve respecto al directorio de trabajo |
| `--log-file` | `logs/rclone.log` | Se resuelve respecto al directorio de trabajo |

`--vfs-cache-max-size`, `--vfs-cache-min-free-space`, `--low-level-retries`, `--retries`, `--vfs-handle-caching`, `--log-file-max-size`, `--log-file-max-backups`, `--log-level`, `--cache-dir` y `--log-file` son constantes en `internal/rclone/manager.go`; el resto de filas proceden de `tuneVFSOptions` en `internal/rclone/tuning.go`, incluidos `--vfs-cache-max-age` y `--vfs-cache-poll-interval`, pese a sus nombres.

### Disco que usa el montaje {#disk-the-mount-uses}

`--vfs-cache-mode full` significa que un archivo leído a través del montaje se descarga **por completo** en `data/rclone-cache` y se conserva allí después de terminar la reproducción. No es un búfer temporal de reproducción que se vacía cuando se detiene el video. Si no se hace nada, la caché crece hasta `--vfs-cache-max-size`, que por defecto es **20G**, y se queda en ese tamaño.

Hay dos límites pensados para acotarla, pero en la práctica solo uno funciona:

- `--vfs-cache-max-size` (20G) es el límite real. Súbelo a no más de la mitad del espacio libre del disco donde está `data/`. Hasta el 2026-11-03 estaba en 256G, lo que en un disco del sistema típico significaba llenarlo hasta el fondo.
- `--vfs-cache-max-age` (72h) expulsa un archivo que nadie ha tocado durante tres días. rclone mide esto con su propio registro en `data/rclone-cache/vfsMeta/`, no con el atime del sistema de archivos, y **cualquier cosa que lea la biblioteca lo renueva**. Un servidor Plex con tareas programadas activadas lee todos los archivos en caché durante su ventana de mantenimiento nocturno. Así, el 2026-09-09, una instancia cuya caché tenía 362 archivos mostraba un ATime de esa misma mañana en todos ellos. Ningún archivo había caducado en meses, y nunca caducaría. No cuentes con la expulsión por antigüedad; planifica en torno al límite de tamaño.

Para cambiar el límite, usa `rclone_extra_args`:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space` (30G por defecto) detiene la caché cuando el disco se queda con menos de esa cantidad libre. Mantenlo muy por encima de cero en un disco que compartas con otras cosas.

zurg vigila el mismo dato por su cuenta. Cada minuto comprueba cuánto espacio libre queda en el disco que contiene su directorio `data`, y en el disco al que apunta `--cache-dir` si moviste la caché. Si hay menos de 10 GiB libres, registra un aviso una sola vez y muestra un banner en el panel hasta que haya espacio otra vez; `zurg doctor` dice lo mismo. Ese umbral está por debajo del mínimo de 30G de rclone: por debajo de él, rclone ya está liberando lo que puede de su caché, así que lo que sigue llenando el disco es otra cosa. Con `rclone_enabled: false` o `serve_strm_files: true` no llega ningún video a ese disco, así que zurg solo avisa por debajo de 2 GiB, el espacio que necesitan su estado de biblioteca y sus cachés. El banner también muestra cualquier archivo de `data/local` más grande que `magic.sidecar_max_mb` que zurg no pudo convertir de nuevo en una ubicación (ver [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving)). zurg nunca borra esos archivos por su cuenta; el banner tiene un botón Delete para cada uno y otro para todos.

Para liberar la caché a mano, detén primero zurg y luego vacía ambos árboles:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

Mídela con `du -sh data/rclone-cache`. Las entradas descargadas parcialmente son archivos dispersos (sparse), así que una medición que cuente los bytes aparentes dará un valor muy superior a lo que realmente ocupa en el disco.

#### Cuando la caché cuesta más de lo que aporta {#when-the-cache-costs-more-than-it-buys}

Un `full` es la opción por defecto correcta para un servidor multimedia en el mismo host: lee un archivo una sola vez, y todo lo que viene después es local. No es automáticamente lo correcto para un reproductor de hardware que lee el mount a través de un recurso compartido de archivos.

Con `full`, una lectura tiene que quedar escrita en disco antes de llegar al lector, y lo que se descarga es el archivo entero, no la parte que se está viendo. Pon un recurso compartido delante de eso y un solo disco está sirviendo al reproductor mientras rclone todavía le escribe. Un reproductor Zidoo que leía un recurso compartido de Windows se entrecortaba en cada título hasta que se desactivó la caché, y reproducía bien después (reportado el 2026-08-30). El mecanismo de arriba es la lectura plausible de ese reporte y no algo medido aquí, así que tómalo como lo primero que probar cuando un cliente que lee directamente se entrecorta en un mount que un servidor multimedia en el mismo host reproduce sin problemas:

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

Lo que se pierde es real. Sin copia local, un seek vuelve a leer desde el proveedor, una segunda reproducción descarga el archivo otra vez, y nada sobrevive a un reinicio. También cambia lo que el mount acepta como escritura, así que deja el valor por defecto en un host donde un \*arr importa a través del mount; consulta [qbittorrent.md](../guides/sonarr-radarr-torrents.md).

#### Cachés abandonadas tras un traslado {#caches-stranded-by-a-move}

rclone nombra su caché según el remoto que está almacenando en caché, y ese nombre lleva un hash de la configuración del remoto. El remoto de zurg es un union cuyos upstreams incluyen la ruta absoluta de `data/local`, así que el nombre cambia cuando cambia la configuración:

| Upstreams del union | Árbol de caché |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg movido) | `vfs/zurg{Psid2}` |

rclone solo contabiliza el árbol que está usando. Un árbol con un nombre antiguo no cuenta para ningún límite, ningún limpiador lo revisa y nada lo borra. Así que mover el directorio de zurg, o un disco externo que vuelve con otro punto de montaje, deja una caché entera abandonada. Varios cambios de este tipo es lo que hace que una instalación con un límite de 256G acabe ocupando varios terabytes.

Zurg recupera esos árboles al iniciar el montaje: le pregunta al rclone en ejecución qué árbol está activo y borra el resto, registrando lo que liberó. No hace nada a menos que el árbol activo esté en disco donde rclone dice que está, y omite la limpieza por completo cuando `rclone_extra_args` define `--cache-dir`, ya que un directorio que tú elegiste puede compartirse con otro zurg. Con `rclone_enabled: false` nada usa `data/rclone-cache`, así que zurg lo borra al iniciar con las mismas dos reglas. Pon `rclone_cache_reclaim: false` para desactivarlo y conservar todas las cachés.

En Linux, la plataforma añade cuatro opciones más: `--allow-non-empty` siempre, `--allow-other` solo cuando zurg se ejecuta como root o `/etc/fuse.conf` tiene `user_allow_other` (si no, zurg avisa y monta para su propio usuario), y `--uid` y `--gid` solo cuando se pueden leer los ids del usuario que ejecuta zurg. `--max-read-ahead` se pasa en todas las plataformas excepto Windows, y `--read-only` siempre que [`mount_read_only`](#rclone-settings) esté activado.

Los valores del buffer y del tiempo de espera de lectura se determinaron mediante pruebas de rendimiento en una conexión de 600 Mbps, logrando unos ~533 Mbps con caché fría y unos ~235 ms de TTFB. El tamaño del fragmento de lectura se volvió a medir después en un host de ~70 MB/s: emparejado e intercalado, la mediana de rendimiento pasó de 49.1 a 56.5 MB/s en Real-Debrid al subirlo de 4M a 32M, y en TorBox se comportó de forma parecida.

**Sobrescribir los valores por defecto** con `rclone_extra_args`:
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

Las opciones RC (`--rc`, `--rc-addr` y cualquier otra que empiece por `rc-`) se rechazan: zurg ejecuta el control remoto de rclone por sí mismo para invalidar la caché VFS cuando cambia la biblioteca.

### User Agent y red {#user-agent--network}

| Opción | Tipo | Valor predeterminado | Descripción |
|--------|------|---------|-------------|
| `user_agent` | string | UA de Chrome | User-Agent HTTP compartido para proveedores, indexadores, ffprobe e integraciones salientes. Si queda en blanco, se restaura el User-Agent genérico de navegador; los valores personalizados explícitos se envían tal como se escriben. Requiere reinicio. Consulta [identidad de las peticiones salientes](outbound-identity.md). |
| `omit_user_agent` | boolean | `false` | Omite el User-Agent HTTP, anulando `user_agent`. Las peticiones a la API/CDN de GitHub y TorBox conservan el agente configurado o predeterminado, porque esos servidores pueden rechazar peticiones sin él. Requiere reinicio. |
| `outbound_client_name` | string | `"Media Client"` | Nombre del producto o cliente para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `outbound_client_id` | string | `"media-client"` | Identificador de cliente de Plex, incluido el inicio de sesión para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `outbound_client_version` | string | `"1.0"` | Versión del cliente para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `outbound_device_name` | string | `"Media Client"` | Nombre del dispositivo para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `outbound_device_id` | string | `"media-client"` | Identificador de dispositivo de Jellyfin/Emby para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `outbound_platform` | string | `"Desktop"` | Plataforma de Plex para las integraciones con servidores multimedia, donde sea compatible. Si queda en blanco, se restaura el valor predeterminado. Requiere reinicio. |
| `force_ipv6` | bool | `false` | Obliga a que todas las pruebas de red de zurg y la selección de hosts usen IPv6. Actívalo si tu red tiene mejor conectividad IPv6 con los servidores de RD (por ejemplo, algunos ISP limitan IPv4 pero no IPv6). |
| `unrestrict_ip` | string | `""` | La dirección IP que se pasa a RD al desbloquear los enlaces de descarga. Resulta útil en configuraciones con varias redes, donde quieres que las descargas se generen para una IP concreta (por ejemplo, la IP de salida de una VPN) en lugar de la IP en la que se ejecuta zurg. |
| `dns_servers` | list | `[]` (DNS del sistema) | Servidores DNS personalizados para resolver los nombres de host de RD. Es útil si el DNS del sistema es lento, poco fiable o está bloqueado por tu ISP. Déjalo vacío para usar el resolutor del sistema. Debe incluir el puerto (por ejemplo, `1.1.1.1:53`). |
| `network_test_every_mins` | int | `1440` | Cada cuántos minutos zurg vuelve a ejecutar la prueba de latencia de red para encontrar los servidores de descarga de RD más rápidos. No se puede desactivar: los valores `<= 0` se tratan como `1440`. Los resultados se guardan en caché en `data/network_test_results.json` y `data/network_test_timestamp`; al reiniciar, si la caché es lo bastante reciente, se omite la prueba de red. |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### Compartir NZB públicos {#public-nzb-sharing}

Un recurso compartido de NZB es una URL que el destinatario descarga, así que solo sirve si puede llegar a este host. Un zurg detrás de un NAT doméstico no puede garantizar eso. Estas dos claves dirigen esa URL a través de un servicio de [zrok](https://zrok.io): zurg se conecta al servicio de forma saliente y sirve el recurso compartido por esa conexión, así que **no se abre ningún puerto local** y nada nuevo responde en este host. Por el túnel solo viajan las dos rutas de recurso compartido protegidas por token, nunca el panel ni la biblioteca.

Si ambas están vacías y no hay ningún entorno habilitado en `data/zrok`, el recurso compartido sigue en la red en la que ya está este host, sin conectarse a ningún sitio. Ese es el valor por defecto. Ojo con la segunda parte: una vez que *se ha* habilitado un entorno, un `zrok_account_token` vacío ya no significa solo local, porque la habilitación es la que activa el recurso compartido y queda guardada. Para desactivar otra vez el recurso compartido público, hay que eliminar `data/zrok`.

Crear, servir y revocar recursos compartidos funciona igual en ambos casos. El token del recurso compartido en la ruta es la autorización tanto en la URL local como en la pública.

La URL pública sobrevive a un reinicio: el recurso compartido del lado del servicio se busca y se vuelve a enlazar, en lugar de crearse de nuevo. Lo que no sobrevive es volver a habilitar. Un entorno nuevo recibe un recurso compartido nuevo, y las URL entregadas con el anterior dejan de resolverse. Eso pasa al eliminar `data/zrok`, y también si la identidad guardada ahí desaparece o no se puede leer, porque volver a habilitar es la única forma de recuperarse en ese caso.

Eliminar `data/zrok` a mano tampoco desregistra el entorno ni el recurso compartido que contiene de la cuenta de zrok. La identidad que podría haberlos liberado es justo la que acabas de borrar, así que, si el desorden te importa, límpialos desde la consola de zrok. Tampoco sirve para desactivar el recurso compartido en caliente: un zurg en ejecución mantiene la conexión por la que ya está sirviendo, así que la URL antigua sigue funcionando hasta que se reinicie el proceso. zurg libera un entorno por sí mismo cada vez que reemplaza uno, y se niega a reemplazar uno si no puede contactar con el servicio para liberarlo, o si encuentra archivos suyos en disco que no puede leer, ya que habilitar encima de eso abandonaría un entorno activo en cada arranque.

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `zrok_account_token` | string | `""` | El token de habilitación de zrok que activa el recurso compartido público. Es gratis en [myzrok.io](https://myzrok.io) para el servicio alojado; si te autoalojas, sale de tu propio controlador. Solo hace falta para la **primera habilitación**: al habilitar, el token se canjea una vez y se guarda, junto con la identidad del entorno, en `data/zrok`. Todas las llamadas posteriores se autentican con esa copia guardada, así que la clave puede quitarse de `config.yml` después y el recurso compartido público seguirá arrancando en el siguiente reinicio. Ojo con lo que eso implica para el secreto: quitar la clave de la configuración no quita el token del host. Hay dos razones para dejarla de todos modos: una habilitación que *falló* (un token rechazado, un servicio inalcanzable) no está completada, y el reintento necesita la clave; y cualquier *re*-habilitación posterior también la necesita, así que una instancia a la que se le quitó la clave y que luego pierde la identidad en `data/zrok` no puede recuperarse por sí sola. Un token rotado se toma desde aquí y se aplica al entorno guardado, manteniendo intactas la identidad y la URL pública. |
| `zrok_api_endpoint` | string | `""` | El servicio de zrok con el que se habla, para despliegues autoalojados. Si está vacío, se mantiene el valor por defecto del SDK, `https://api-v2.zrok.io` (el servicio alojado). Se lee **solo en el momento de habilitar**: una vez que `data/zrok` contiene un entorno habilitado, manda el endpoint guardado ahí, así que apuntar un zurg ya habilitado a otro servicio significa eliminar `data/zrok` y volver a habilitar. La identidad pertenece al servicio que la emitió, así que de todos modos esa es la forma honesta de hacerlo. No sustituye a `zrok_account_token`: la primera habilitación sigue necesitando un token del servicio que aquí se indica. La variable de entorno propia del SDK, `ZROK2_API_ENDPOINT`, tiene prioridad sobre esta clave en ese mismo momento. |

La accesibilidad se reparte de dos formas distintas en un servicio autoalojado, y solo una de ellas es tuya. **Este zurg** se conecta a la API del controlador; basta con una dirección de tailnet para eso. **Tus destinatarios** se conectan al frontend del servicio. Así que un servicio accesible solo dentro de tu propio tailnet entrega URL de recurso compartido que solo tu propio tailnet puede abrir.

Hay otras dos cosas que un servicio autoalojado tiene que cuadrar. La URL del recurso compartido es la que el servicio anuncia para su frontend, y un host sin esquema se asume como `https`. Así que un frontend que sirve HTTP plano necesita TLS delante, o una URL anunciada que incluya su propio esquema y puerto. Y el recurso compartido se crea en el namespace que resuelve el SDK de zrok, que es `public` salvo que la propia variable `ZROK2_DEFAULT_NAMESPACE` del SDK diga otra cosa. zurg no fija ninguno de los dos, así que un servicio cuyo namespace tenga otro nombre tiene que indicarlo mediante esa variable.

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. Rendimiento y ajuste (avanzado) {#6-performance--tuning-advanced}

Estos ajustes casi nunca se tocan, salvo que estés depurando o optimizando para las condiciones de tu red concreta.

### Cachés de lectura persistentes {#persistent-read-caches}

Dos cachés de bytes sobreviven a un reinicio. Ambas se comparten en toda la instancia y cada una tiene su propio presupuesto de disco en MiB. Los cambios surten efecto después de reiniciar.

| Opción | Tipo | Valor por defecto | Descripción |
|--------|------|-------------------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | Artículos Usenet decodificados que se guardan en `data/bytecache/articles/`: los primeros y últimos 8 MiB de cada archivo que lee un cliente, el primer y último artículo de cada archivo, y las cabeceras e índices de los archivos comprimidos. Son lo que un escaneo o un listado vuelve a leer tras un reinicio. Lo que leen la reproducción, los saltos y las copias entre medias se queda en memoria y nunca se escribe en disco. `0` lo desactiva. |
| `archive_decoded_disk_cache_mb` | int | `512` | Bloques de archivo descomprimidos que se guardan en `data/bytecache/decoded/`. Un salto hacia atrás o un reinicio no vuelven a descodificar la entrada desde el principio. Se usa otro presupuesto de igual tamaño para `data/bytecache/decoded-tails/`, que guarda los últimos 8 MiB de una entrada comprimida una vez que algo la ha pedido. `0` desactiva ambas. |

Cuando un presupuesto se llena, primero se eliminan los registros más antiguos que no se han usado. [persistent-caches.md](../internals/persistent-caches.md) explica todas las cachés que sobreviven a un reinicio.

### Límite de memoria {#memory-ceiling}

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `memory_limit_mb` | int | `0` | Un límite blando, en MiB, sobre la memoria que usa el runtime de Go de zurg. Con `0` o sin definir, si hay una entrada `nzb` se calcula a partir de su `cache_size_mb` y la memoria que guarda para los datos PAR2 reconstruidos (no `par2_patch_cache_mb`, que es disco), más 256 MiB, y ese valor sube y baja según la biblioteca; sin entrada `nzb` no hay límite. Un número que tú pongas se usa tal cual y nunca se adapta, así que ponlo por encima de lo que zurg realmente retiene, o pasará el tiempo recogiendo basura. `-1` desactiva el límite. La variable de entorno `GOMEMLIMIT` tiene prioridad sobre todas estas. Requiere reiniciar. |

### Selección de CDN y host {#cdn--host-selection}

> **Relacionado:** La prueba de latencia de red que determina los hosts más rápidos se ejecuta periódicamente según [`network_test_every_mins`](#user-agent--network) (por defecto: cada 1440 minutos / 24 horas).

| Opción | Tipo | Por defecto | Descripción |
|--------|------|-------------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | Controla qué servidores de descarga de RD prefiere zurg. `auto` usa lo que RD proporcione. `force_cloudflare` reescribe el host a su gemelo `.cloud`, que llega a la misma máquina a través de Cloudflare; es útil cuando las IP directas están bloqueadas. `force_numbered` usa directamente los hosts numerados de RD. `force_location_<location>` (por ejemplo, `force_location_syd` o `force_location_fra`) enruta a través de los servidores de un país concreto. |
| `cdn_host_preference` | string | — | Alias heredado de `rd_cdn_host_preference`, que se mantiene por compatibilidad y solo para Real-Debrid. Si se configuran ambos, prevalece la opción explícita. |
| `tb_cdn_host_preference` | string | `"auto"` | Región de CDN de TorBox. `auto` deja que TorBox elija por su cuenta; `force_location_<region>` sirve las descargas desde esa región. Solo se pueden forzar las regiones que actualmente anuncian un nodo de entrega, y el selector del panel muestra exactamente esas. No se recurre a la clave heredada, porque sus valores son códigos de ubicación de Real-Debrid y aquí no significan nada. |
| `number_of_hosts` | int | `0` (todos) | Limita zurg a los N hosts de descarga más rápidos. Tras probar la velocidad de los hosts disponibles, zurg solo usa los N primeros. Ponlo en `0` para usar todos los hosts disponibles. Un valor como `3` reduce la dispersión de conexiones, pero garantiza que siempre uses los servidores más rápidos. |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` y `force_location_*` son mutuamente excluyentes.** RD publica un gemelo `.cloud` solo para sus hosts numerados: medido el 2026-08-09, los 25 subdominios numerados tienen uno y ninguno de los 22 específicos de país lo tiene. Así que una cuenta con Cloudflare activado en los ajustes de su cuenta de RD siempre recibe un host numerado, y no se puede respetar ninguna preferencia de ubicación para ella. Zurg lo detecta a partir del enlace que desbloquea al arrancar, omite las pruebas de geolocalización que no pueden funcionar y registra el motivo si aun así hay una ubicación configurada.

> **Nota sobre la verificación de `force_location_*`:** Cuando usas una preferencia de geolocalización como `force_location_nyk`, el endpoint de la API `/rest/1.0/downloads` de RD normaliza las URL de descarga a servidores numerados (por ejemplo, `128-4.download.real-debrid.com`), aunque la respuesta real del desbloqueo devolviera un servidor geográfico (por ejemplo, `nyk7-4.download.real-debrid.com`). El propio código de descarga incrusta el servidor numerado (por ejemplo, el código `...4128` corresponde al servidor `128-4`). Para comprobar que el enrutamiento geográfico funciona, mira los logs de zurg o la respuesta sin procesar del desbloqueo; **no** te fíes de la API de descargas de RD.

### Límites de tasa {#rate-limits}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `api_rate_limit_per_minute` | int | `250` | Número máximo de llamadas a la API por minuto a cada cuenta debrid; el listado de torrents de Real-Debrid tiene su propio límite, más abajo. Los servicios aplican sus propios límites, y esto evita que zurg quede bloqueado durante un tiempo. Auméntalo solo si sabes que tu cuenta lo permite. A AllDebrid nunca se le piden más de 500 por minuto. |
| `torrents_rate_limit_per_minute` | int | `75` | Número máximo de llamadas a la API de RD por minuto, específicamente para el endpoint `/torrents` que se usa para obtener tu lista de torrents. Va por separado porque listar torrents es la llamada a la API más frecuente y tiene su propia dinámica de límites. |
| `fetch_torrents_page_size` | int | `5000` | Cuántos torrents se obtienen por página al sincronizar tu biblioteca de RD. 5000 es también el máximo que Real-Debrid acepta, así que un valor mayor se recorta a ese número. Un valor menor implica más llamadas con respuestas más pequeñas. |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### Verificación de enlaces {#link-verification}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | Controla cómo zurg verifica que los enlaces de descarga siguen siendo válidos. Cuando es false, zurg usa una petición `HEAD` (ligera, no transfiere datos). Cuando es true, usa una cabecera `Range` (`GET bytes=0-0`), que descarga solo 1 byte. Actívalo si tu red o los servidores de RD no responden bien a las peticiones HEAD, lo que provoca fallos falsos en los enlaces. |

```yaml
use_range_verification: false
```

### Tiempos de espera y reintentos {#timeouts--retries}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `api_timeout_secs` | int | `60` | Segundos máximos de espera para que responda una llamada a la API del debrid, y para conectarse a un servidor de noticias. Aumenta este valor si tienes una conexión lenta y las llamadas se agotan por tiempo. |
| `download_timeout_secs` | int | `15` | Segundos máximos de espera a un host de descarga en las comprobaciones de enlaces y en las pruebas de velocidad, y tiempo máximo que puede quedarse en silencio un servidor de noticias mientras inicia sesión o envía un artículo. La reproducción desde un host de debrid no está limitada por este valor. |
| `retries_until_failed` | int | `2` | Cuántas veces se reintenta una llamada a la API fallida antes de rendirse y marcarla como fallida. Valores más altos añaden resistencia ante caídas transitorias de RD, pero retrasan la detección de fallos. |
| `retry_503_errors` | bool | `false` | Si es true, reintenta las peticiones que reciben una respuesta 503 (Service Unavailable) de RD. RD devuelve 503 durante mantenimientos o sobrecarga. Actívalo si tienes errores 503 frecuentes que se resuelven solos rápidamente. |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### Descargas y depuración {#downloads--debugging}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|---------|-------------|
| `get_downloads_limit` | int | `1000` | Número máximo de entradas de descarga (no torrents) que se conservan de cada cuenta de Real-Debrid, AllDebrid y TorBox, de la más reciente a la más antigua. `-1` significa sin límite (obtener todas), `0` no conserva ninguna, y un número positivo lo limita (en Real-Debrid, por páginas completas de 250). Es útil si usas la función de desbloqueo de enlaces directos del servicio y quieres ver esos archivos en zurg. zurg mantiene la lista en memoria y crece con la antigüedad de la cuenta, así que usa `-1` solo si necesitas descargas de hosters más antiguas que las mil más recientes en `__downloads__`. Si omites la clave, se usa `1000`; un `0` explícito se respeta como "no cachear nada" y genera una advertencia al arrancar, porque normalmente es una configuración escrita antes de que `0` cambiara de significado. |
| `load_dumped_torrents` | bool | `false` | Si es true, carga los datos de torrents desde la carpeta `dump/` y sus subcarpetas al arrancar. Es un mecanismo de recuperación: si zurg ha volcado previamente el estado de los torrents (por ejemplo, durante un fallo), activar esta opción restaura ese estado sin volver a pedir todo a RD. |
| `log_requests` | bool | `false` | Si es true, registra estadísticas detalladas de cada solicitud de descarga (ruta del archivo, tiempo de respuesta, bytes servidos). Es útil para depurar problemas de streaming o entender patrones de acceso. Genera mucho volumen de log: desactívala en producción. |
| `log_level` | string | `DEBUG` | Nivel de detalle del log: `DEBUG`, `INFO`, `WARN`, `ERROR` o `FATAL`. Si lo cambias desde el panel, el cambio surte efecto de inmediato: sin reinicio, y se aplica a todos los componentes a la vez. Sobrescribe la variable de entorno `LOG_LEVEL`, así que el control del panel sigue funcionando en un contenedor que ya trae una definida; omite la clave para devolver la elección a `LOG_LEVEL`. Un valor que no corresponde a ningún nivel se ignora con una advertencia al arrancar, en lugar de detener el programa. |
| `disable_update_check` | bool | `false` | Al arrancar, zurg consulta en GitHub la versión pública más reciente, como máximo una vez al día, y registra una línea si salió después de la fecha de compilación de tu versión. `true` detiene las consultas. |
| `traffic_alert_gb` | int | `0` | Avisa cuando una cuenta debrid mueve más de estos GiB a través de zurg en un día (el día se reinicia a las 00:05 CET, igual que la cuota de Real-Debrid). El aviso indica los archivos que más tráfico generaron en esta hora y quién los leyó, para que un escaneo de la biblioteca o un cliente que descarga archivos completos se vea mientras ocurre. zurg también registra un resumen de los archivos más grandes de la hora al inicio de cada hora, y una línea por cada lectura individual de 1 GiB o más, tenga o no activada la alerta. `0` desactiva la alerta. |
| `traffic_alert_webhook` | string | — | Un webhook de Discord al que también se envía la alerta de tráfico. Mantenlo privado: cualquiera que tenga la URL puede publicar en ese canal. |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### Enviar registros al soporte {#sending-logs-to-support}

**Export Logs** en el panel y `zurg support` envían tu registro y tu configuración, ya censurados, al servidor de soporte de DMM en `logs.debridmediamanager.com`, y te dan un código para pegar en tu hilo de soporte. No hay ninguna opción para desactivarlo. Si ese servidor no responde o rechaza la subida, los archivos se envían a servicios de pegado públicos, en este orden: `paste.c-net.org`, `temp.sh`, `0x0.st`. Si tu firewall solo deja salir a zurg hacia algunos servidores, permite `logs.debridmediamanager.com`.

Un servidor que responde 403 ha rechazado esta máquina, así que zurg lo omite durante las siguientes 24 horas, incluido `logs.debridmediamanager.com`. **Download Logs** en el panel te da los mismos archivos censurados sin enviarlos a ningún sitio.

### Variables de entorno {#environment-variables}

`config.yml` guarda los ajustes. También se leen estas variables:

| Variable | Qué hace |
|----------|----------|
| `TOKEN` o `RD_TOKEN`, `MOUNT_PATH` | Rellenan el token de Real-Debrid y el montaje cuando zurg crea `config.yml`. Se ignoran una vez que el archivo existe. |
| `PORT` | Sobrescribe `port`. |
| `PROXY` | Se usa cuando `proxy` está vacío. |
| `LOG_LEVEL` | Se usa cuando `log_level` está vacío. |
| `GOMEMLIMIT` | Sobrescribe `memory_limit_mb`. |
| `GITHUB_TOKEN` o `GH_TOKEN` | Inicia sesión en GitHub para `zurg update` cuando no lo hace la GitHub CLI. Consulta [cli.md](cli.md). |
| `OPENSUBTITLES_API_KEY` | Al arrancar, busca el id de IMDb de los lanzamientos que todavía no lo tienen, usando el hash del archivo en OpenSubtitles. |

## 7. Directorios y filtros {#7-directories--filters}

Define directorios virtuales que organizan tus torrents según reglas de filtro flexibles. Cada directorio aparece como una carpeta en tu montaje y solo muestra los torrents que cumplen sus filtros.

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Buscar un archivo de proveedor en Shows {#find-a-provider-file-in-shows}

Usa la autenticación habitual del panel de zurg para esta solicitud de solo lectura.

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

Indica el hash completo de torrent de 40 dígitos hexadecimales, el nombre de la cuenta configurada (`provider`, distingue entre mayúsculas y minúsculas) y el `file_id` numérico de esa cuenta. TorBox puede numerar los archivos desde cero. Dos cuentas pueden usar el mismo número para archivos distintos dentro de un lanzamiento combinado.

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

Usa `path` tal como se devuelve, ya escapado para WebDAV. Sigue los cambios de nombre actuales de lanzamientos y archivos, los filtros de directorios y `serve_strm_files`. Esta consulta busca solo en el directorio llamado `shows`. Lee la biblioteca local sin abrir archivos ni contactar con ningún proveedor. No comprueba si la reproducción está disponible.

Una solicitud mal formada devuelve 400. Una cuenta, un lanzamiento o un archivo visible que no existan devuelven 404, al igual que un archivo virtual comprimido sin asignación directa de archivo. Si varias entradas coinciden con el ID o comparten el nombre visible, la respuesta es 409.

### Opciones de directorio {#directory-options}

| Opción | Tipo | Predeterminado | Descripción |
|--------|------|----------------|-------------|
| `group` | string | el propio nombre del directorio | Los directorios que comparten grupo compiten por cada torrent: este cae en el primero cuyos filtros coincidan y en ningún otro del grupo. Los directorios de grupos distintos reciben cada uno su propia copia. **Assign** en la página de gestión de un lanzamiento lo añade también a ese directorio, incluso en el mismo grupo; **Unassign** lo quita. |
| `group_order` | int | `0` (se trata como `1`) | Prioridad dentro del grupo: el valor más bajo va primero. En caso de empate, se desempata por el nombre del directorio. |
| `filters` | list | `[]` | Las reglas que deciden qué pertenece aquí. Un torrent coincide con el directorio si **alguna** entrada de la lista coincide. Una lista vacía o ausente coincide con todos los torrents. |
| `only_show_the_biggest_file` | bool | `false` | Muestra solo el archivo más grande de cada torrent, ocultando muestras, extras y archivos auxiliares. |
| `only_show_files_with_size_lte` | int | `0` (desactivado) | Oculta los archivos mayores que este número de bytes. |
| `only_show_files_with_size_gte` | int | `0` (desactivado) | Oculta los archivos menores que este número de bytes. |
| `rex_shows` | string | `""` (ninguno) | Junto con `rex_url`: el título de una biblioteca de series en rex que muestra los episodios de este directorio. |
| `rex_movies` | string | `""` (ninguno) | Junto con `rex_url`: el título de una biblioteca de películas en rex que muestra las películas de este directorio, y cualquier archivo que rex no pueda identificar como episodio. |
| `rex_music` | string | `""` (ninguno) | Junto con `rex_url`: el título de una biblioteca de música en rex que muestra los archivos de audio de este directorio (`.flac`, `.mp3`, `.m4a`, `.m4b`), incluidos los audiolibros. Sin ella, ningún archivo de audio va a rex. |
| `rex_photos` | string | `""` (ninguno) | Junto con `rex_url`: el título de una biblioteca de fotos en rex que muestra los cómics (`.cbz`, `.cbr`) de este directorio, cada uno como un álbum de sus páginas, que Plex Web recorre y reproduce como una presentación de diapositivas. Plex para Android no muestra bibliotecas de fotos. Los cómics siguen siendo archivos en el montaje. |

Un archivo forzado explícitamente a visible en zurg ignora las tres opciones de visibilidad.

En las colecciones de películas, deja `only_show_the_biggest_file: false` para exponer todas las películas. Ponerlo en `true` oculta a propósito las películas más pequeñas, además de los extras, y el feed de rex sigue las mismas reglas de visibilidad que ese directorio. Si una caja de películas aparece completa en `__all__` pero incompleta en un directorio configurado, revisa estas opciones de visibilidad y los filtros y la prioridad del grupo antes de cambiar la detección de episodios. Los directorios basados en etiquetas pueden tener prioridad sobre `movies` aunque el torrent se reconozca correctamente como colección de películas.

Configura `rex_music` en un directorio para mostrar su audio en una biblioteca de música con ese título: cada archivo es una pista con el nombre de sus propias etiquetas (título, álbum, artista del álbum, fecha, números de pista y de disco), y una sin título aparece como "Track N" en lugar de su nombre de archivo. Un audiolibro `.m4b` conserva sus capítulos. Todavía no se identifica nada de la música, así que las pistas muestran solo lo que digan sus etiquetas. En rex, activa "Store track progress" en la configuración avanzada de la biblioteca para que un reproductor de audiolibros retome donde se quedó.

Configura `rex_shows` y/o `rex_movies` en un directorio para darle su propia biblioteca en rex; los demás directorios siguen en Películas y Series. Un directorio que configure solo una de ellas mantiene el resto de sus archivos en Películas o Series. Reinicia zurg después de cambiarlas; rex entonces mueve a la nueva biblioteca los archivos que ya mostraba, incluido el historial de visualización. Una biblioteca que borres en Plex se queda borrada y sus archivos vuelven a Películas y Series, hasta que la vuelvas a añadir con Add Library. zurg avisa al arrancar si un título está en blanco o si un nombre de directorio contiene un `/`, y lo omite; cuando rex no crea una biblioteca, zurg registra una vez el motivo que da rex.

Para los cómics, configura `rex_photos` en un directorio cuyos filtros los seleccionen. zurg lee la lista de páginas de cada cómic una sola vez, en segundo plano, y envía a rex sus páginas cuando las tiene; un cómic que Real-Debrid empaquetó en un archivo junto con otros se lee desde dentro de él. Un álbum recibe el nombre de la carpeta del lanzamiento y del archivo del cómic, con `.cbz` incluido.

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### Condiciones de filtro {#filter-conditions}

| Condición | Tipo | Descripción |
|-----------|------|-------------|
| `id` | string | El ID del torrent. Decisivo: no se tiene en cuenta nada más de la misma entrada. |
| `regex` | string | El nombre del torrent coincide con el patrón. |
| `not_regex` | string | El nombre del torrent no coincide con el patrón. |
| `contains` | string | El nombre del torrent contiene el texto (sin distinguir mayúsculas). |
| `contains_strict` | string | El nombre del torrent contiene el texto (distinguiendo mayúsculas). |
| `not_contains` | string | El nombre del torrent no contiene el texto (sin distinguir mayúsculas). |
| `not_contains_strict` | string | El nombre del torrent no contiene el texto (distinguiendo mayúsculas). |
| `size_gte` | int | El tamaño total del torrent es de al menos esta cantidad de bytes. |
| `size_lte` | int | El tamaño total del torrent es de como máximo esta cantidad de bytes. |
| `any_file_inside_regex` | string | Algún archivo del torrent coincide con el patrón. |
| `any_file_inside_not_regex` | string | Algún archivo del torrent no coincide con el patrón. |
| `any_file_inside_contains` | string | Algún archivo contiene el texto (sin distinguir mayúsculas). |
| `any_file_inside_contains_strict` | string | Algún archivo contiene el texto (distinguiendo mayúsculas). |
| `any_file_inside_not_contains` | string | Algún archivo no contiene el texto (sin distinguir mayúsculas). |
| `any_file_inside_not_contains_strict` | string | Algún archivo no contiene el texto (distinguiendo mayúsculas). |
| `any_file_inside_size_gte` | int | Algún archivo tiene al menos esta cantidad de bytes. |
| `any_file_inside_size_lte` | int | Algún archivo tiene como máximo esta cantidad de bytes. |
| `added_within_hours` | int | El torrent se añadió dentro de estas horas. Sale del directorio en menos de un minuto después de hacerse más antiguo. |
| `added_within_days` | int | El torrent se añadió dentro de estos días. Sale de la misma forma. |
| `added_after` | string | El torrent se añadió en esta fecha o después. Formato `YYYY-MM-DD` o `YYYY-MM-DD HH:MM`. |
| `added_before` | string | El torrent se añadió antes de esta fecha, con los mismos formatos. Si se combina con `added_after`, ambas condiciones deben cumplirse. |
| `has_episodes` | bool | Detección de episodios: marcadores de temporada/episodio o hashes CRC en los nombres del torrent o de los archivos, un número de temporada suelto (`S03`), de episodio (`E06`) o `1x02` en el nombre del torrent, o una serie de archivos numerados. Un torrent cuyo archivo más grande mide al menos 5 veces más que el segundo más grande se interpreta como una película con extras y se rechaza, y también se rechaza un pack de películas: cada vídeo con un año distinto (un año entre corchetes tiene prioridad sobre uno en la etiqueta de quien lo subió), o de 2 a 10 vídeos de 8 GB o más sin año en sus nombres. |
| `is_music` | bool | Algún archivo termina en `.m3u`, `.mp3`, `.flac`, `.m4a` o `.m4b`. |
| `has_tag` | string | El torrent tiene esta etiqueta. Actúa como filtro: sin ella, ningún otro elemento de la entrada puede coincidir. |
| `not_has_tag` | string | El torrent no tiene esta etiqueta, y funciona como filtro de la misma forma. |
| `tags_match_all` | list | Están presentes todas las etiquetas de la lista (sin distinguir mayúsculas). |
| `tags_match_any` | list | Está presente al menos una de las etiquetas de la lista. |
| `tags_missing_all` | list | No está presente ninguna de las etiquetas de la lista. |
| `tags_missing_any` | list | Falta al menos una de las etiquetas de la lista. |
| `provider` | string | La versión está en esta cuenta, identificada por su `name` en el bloque de proveedores. Es un filtro, no una coincidencia: combinada con otra condición, ambas deben cumplirse. Por sí sola, pone en el directorio toda la cuenta. |
| `not_provider` | string | Ninguna cuenta que tenga la versión es esta. Funciona como filtro de la misma forma. |
| `and` | list | Cada condición anidada debe coincidir. |
| `or` | list | Al menos una condición anidada debe coincidir. |

Las etiquetas provienen del análisis de medios; consulta [tags.md](tags.md) para ver la lista completa.

Los patrones se escriben `/expression/flags`, donde los modificadores pueden ser cualquiera de estos: `i` (sin distinguir mayúsculas y minúsculas), `m` (multilínea), `s` (el punto coincide con el salto de línea) y `x` (extendido). Un valor sin barras se compila como una expresión regular de Go simple.

Cada condición de una entrada de filtro tiene que cumplirse: `has_episodes: true` y `tags_match_any: [zurg_aud_cze]` en la misma entrada solo coinciden con series que tengan audio en checo. Escribe entradas separadas, o un bloque `or:`, cuando baste con que se cumpla cualquiera de ellas. La excepción es `id`: una entrada con `id` coincide con ese torrent sin importar sus demás condiciones, salvo `provider` y `not_provider`, así que dale una entrada propia. Un bloque `and:` explícito significa lo mismo que una sola entrada y resulta más claro cuando es largo.

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### Directorios por cuenta {#per-account-directories}

Junto a `__all__`, cada cuenta configurada tiene su propio directorio, con el nombre de la cuenta: `__realdebrid__`, `__torbox__`, `__alldebrid__`, `__nzb__`. No se configuran: aparecen porque la cuenta existe y desaparecen cuando se elimina.

Si solo hay una cuenta configurada, su directorio contiene exactamente lo mismo que `__all__`, así que se omite del listado de primer nivel del montaje. Si no, un escáner o `find` que recorriera el montaje leería toda la biblioteca dos veces. En un montaje de rclone ya no aparece en absoluto, así que apunta la biblioteca multimedia a `__all__`. Las peticiones WebDAV y HTTP directas a esa ruta siguen funcionando.

Cada uno contiene lo que tiene esa cuenta y, a diferencia de un directorio filtrado, también decide adónde van las lecturas. Un lanzamiento que tienen dos cuentas es una sola entrada en la biblioteca, así que, sin esto, cada copia se reproduciría desde la cuenta que vaya primero en el bloque `providers`:

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

El anclaje excluye a las demás cuentas en lugar de solo preferir la nombrada. No hay conmutación silenciosa: si TorBox no puede servir el archivo, la lectura bajo `__torbox__` falla en lugar de responder en silencio con los bytes de Real-Debrid. Las lecturas en el resto del montaje no se ven afectadas y siguen haciendo conmutación normal.

De que las cuentas no tengan contenido idéntico se derivan dos consecuencias:

- Un directorio lista solo los archivos que su cuenta realmente tiene. Si TorBox ha descargado parte de un lanzamiento que Real-Debrid tiene completo, `__torbox__` muestra solo esa parte.
- La rotura se juzga por cuenta. Un archivo muerto en Real-Debrid pero sano en TorBox da un 404 bajo `__realdebrid__` y se reproduce bajo `__torbox__`, mientras el resto del montaje lo sigue sirviendo.

El directorio toma el nombre del `name` de la cuenta, que por defecto es su `type`. Dos cuentas del mismo servicio necesitan nombres distintos (`rd-main`, `rd-backup`) y reciben un directorio cada una. El backend de Usenet es `nzb` por defecto, así que aparece como `__nzb__`; pon `name: usenet` en esa entrada del proveedor si prefieres explorar `__usenet__`.

Puedes renombrar una cuenta más adelante. zurg verá los mismos lanzamientos listados con el nuevo nombre y los moverá allí. El directorio antiguo desaparece con el nombre antiguo. Si un servidor multimedia lee ese directorio, apúntalo al nuevo antes de renombrar.

Como el mismo lanzamiento aparece bajo cada cuenta que lo tenga, además de en tus directorios filtrados, apunta el servidor multimedia a una parte del montaje y no a todo, o escaneará el mismo contenido varias veces.

Una cuenta cuyo nombre coincida con un directorio que zurg ya usa (`all`, `unplayable`, `dump`, `downloads`) no recibe directorio propio, y zurg registra una advertencia al arrancar en lugar de reemplazar el existente.

### Catálogos locales de debrid {#local-debrid-catalogs}

Cada entrada de proveedor debrid acepta un bloque `library` opcional:

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` por defecto es `provider`. Con `local`, los archivos `.zurgtorrent` portables
determinan la pertenencia y la reproducción usa las credenciales de esta cuenta. `path` por defecto es
`torrents/<resolved-account-name>` y debe permanecer dentro de `torrents/`. zurg no lo crea:
crea la carpeta tú mismo, para que un recurso compartido que no está montado se espere en lugar de leerse como una
biblioteca vacía. El mismo directorio de origen no puede pertenecer a dos cuentas habilitadas. Los proveedores NZB conservan
su biblioteca `nzbs/` existente.

En este ejemplo, ambos tokens de RD sirven el mismo catálogo en `torrents/rd-local/`.
El segundo token no necesita entrada de proveedor ni directorio, y su biblioteca de torrents
no se importa. `download_tokens` mantiene su comportamiento de respaldo por ancho de banda; no obliga a que
todas las descargas pasen por el segundo token. Dos entradas de proveedor local separadas, en cambio, son dueñas de dos
directorios de catálogo distintos, incluso si ambas son Real-Debrid. Las credenciales se quedan en la configuración
y nunca se exportan a los archivos portables.

Consulta [bibliotecas portables](../guides/local-libraries.md) para la exportación sin conexión, la migración
desde `dump/`, la semántica de compartición y los límites de reproducción.

#### Trasladar una cuenta online a una biblioteca local {#offloading-an-online-account-into-a-local-library}

Una cuenta de Real-Debrid o AllDebrid que sea dueña de su catálogo (sin `source`, o con `source: provider`) puede mover sus releases terminadas a una biblioteca local y borrarlas de la cuenta, lo que libera sus espacios:

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| Clave | Por defecto | Significado |
|---|---|---|
| `library.offload_to` | ninguno | Nombre de una entrada `source: local` habilitada del mismo tipo. Solo las cuentas `realdebrid` y `alldebrid` lo aceptan, ya que solo sus enlaces siguen funcionando después de borrar el torrent. No puede apuntar a la propia cuenta. |
| `library.offload_after_mins` | `30` | Cuánto tiempo debe llevar completa una release en la cuenta antes de moverse automáticamente. Se cuenta desde que zurg la vio completa por primera vez, así que al reiniciar la espera vuelve a empezar. Requiere `offload_to`. |

Una release solo se mueve cuando todos sus archivos tienen un enlace que otra cuenta podría canjear, nada la está reparando o descargando, ningún trabajo de Sonarr o Radarr en el endpoint de qBittorrent todavía la lista, y al moverla se mantiene el nombre de su carpeta y cada directorio en el que está. Su carpeta se queda donde estaba y no se inicia ningún escaneo del servidor de medios. La página de la release en el dashboard puede mover una release a mano, con o sin `offload_to`. Consulta [bibliotecas portátiles](../guides/local-libraries.md#offload-an-online-account-into-a-local-library) para ver el orden de los pasos, qué pasa cuando uno falla y cómo se protege la reproducción local con un token compartido.
