# Funciones y capacidades de Jellyfin {#jellyfin-features--capabilities}

Para una biblioteca de Usenet, [elige entre el plugin de NZB y una carpeta montada](usenet-jellyfin.md).

## Ajustes de escaneo para un montaje de zurg {#scan-settings-for-a-zurg-mount}

Para cada biblioteca respaldada por zurg, abre **Dashboard → Libraries → Manage library**. Estos ajustes controlan con qué frecuencia Jellyfin lee los medios en segundo plano. La extracción de imágenes y el análisis de intros pueden leer vídeo de tu proveedor aunque nadie esté viendo nada.

Ejecuta el [informe de escaneo](library-scan-report.md) para ver estos ajustes y los horarios de las tareas en tu servidor.

| Ajuste | Qué configurar para un montaje de zurg |
|---|---|
| **Enable trickplay image extraction** | Desactívalo para evitar generar vistas previas al buscar. Si quieres las vistas previas, deja la extracción activada, desactiva **Extract trickplay images during the library scan** y ejecuta **Generate Trickplay Images** en un momento tranquilo. |
| **Enable chapter image extraction** | Desactívalo para evitar generar miniaturas de capítulos. Si quieres las miniaturas, desactiva **Extract chapter images during the library scan** y programa **Extract Chapter Images** por separado. |
| **Enable real time monitoring** | Desactívalo en un montaje de rclone. Un zurg conectado puede indicarle a Jellyfin qué rutas han cambiado. |
| **Intro Skipper**, si está instalado | Revisa **Detect and Analyze Media Segments** en **Dashboard → Scheduled Tasks**. Dale al análisis de intros y créditos su propio periodo tranquilo si lo usas. |
| **Scan Media Library** en **Dashboard → Scheduled Tasks** | Mantén un escaneo periódico como respaldo para los cambios que Jellyfin no haya detectado. Elige una hora tranquila para esta tarea de todo el servidor. |

Sigue la [configuración de imágenes de capítulos](https://jellyfin.org/docs/general/server/metadata/chapter-images/), las [notas sobre la supervisión en tiempo real](https://jellyfin.org/docs/general/administration/troubleshooting/#real-time-monitoring) y la [guía de tareas programadas](https://jellyfin.org/docs/general/server/tasks/) de Jellyfin para ver todas las opciones. La [guía de instalación de Intro Skipper](https://github.com/intro-skipper/intro-skipper/wiki/Installation) explica la tarea de análisis de ese plugin.

## Configuración y almacenamiento {#configuration--storage}
- Claves de configuración ([`config.md`](../reference/config.md), `config.example.yml`): `jellyfin_server_url` (string, valor por defecto `""`), `jellyfin_token` (string, valor por defecto `""`). Ambas vienen comentadas en `config.example.yml` y no aparecen en `config.simple.yml`. `mount_path` debe estar definido; si no, el escaneo de medios (incluido Jellyfin) queda desactivado (`pkg/scan/scanner.go`).
- Los valores se guardan en `config.yml` desde el panel (`updateConfigFileAtomic`); no existe un archivo de datos aparte para Jellyfin. Los campos y sus helpers `Get`/`Set` están en `zurgConfig`, en `internal/config/config.go`; `ZurgConfigV1` (`internal/config/filters.go`) incluye esa estructura de forma embebida.

## Autenticación y validación del servidor (QuickConnect) {#authentication--server-validation-quickconnect}
- Flujo de QuickConnect del panel:
  - `/jellyfin/check-server` verifica que el servidor responda mediante `System/Info/Public` e informa la versión, el nombre y si QuickConnect está disponible (`HandleJellyfinCheckServer`, `pkg/jellyfin/auth.go:CheckServerReachable/CheckQuickConnectEnabled`).
  - `/jellyfin/auth` inicia QuickConnect (`InitiateQuickConnect`), crea una sesión de autenticación ligada a la cookie (`pkg/jellyfin/auth_session.go`) y arranca el sondeo en segundo plano.
  - `/jellyfin/auth/status` devuelve el estado de finalización o de error mientras sondea `/QuickConnect/Connect` + `/Users/AuthenticateWithQuickConnect` (`PollForQuickConnectAuth`, 60 intentos cada 5 s antes de agotar el tiempo).
  - `/jellyfin/server` guarda la URL del servidor y el token en la configuración, reinicia el cliente de Jellyfin y responde con éxito o con una advertencia si el reinicio falló (`HandleJellyfinServerSelect`).
  - `/jellyfin/logout` borra la configuración, reinicia el escáner sin Jellyfin y descarta el estado del panel en caché (`JellyfinStatusFetcher.ClearCache`).
- El gestor de sesiones de autenticación lleva el registro de las sesiones de QuickConnect, guarda el secreto, el código, el token y la información del usuario, y limpia las sesiones tras 10 minutos (con un barrido cada 5). Además expone getters seguros para hilos (`pkg/jellyfin/auth_session.go`; instancia global en `auth_global.go`).
- Los helpers de QuickConnect de `pkg/jellyfin/auth.go` envían el encabezado estándar `Authorization: MediaBrowser …` y se ejecutan con la verificación TLS desactivada para tolerar certificados autofirmados (`newHTTPClient`). El cliente de escaneo no lo hace: `mediabrowser.NewCore` crea un `http.Client` sencillo con un timeout de 30 s (`pkg/mediabrowser/core.go`), así que un servidor detrás de un certificado autofirmado se empareja y valida bien, pero sus llamadas de secciones y de refresco fallan por TLS.
- El endpoint de validación de tokens `/System/Info` se usa para confirmar las credenciales antes de guardarlas (`ValidateToken`).

## Capacidades del cliente de Jellyfin (`pkg/jellyfin/client.go`) {#jellyfin-client-capabilities-pkgjellyfinclientgo}
- `Client` es una capa fina sobre `mediabrowser.Core` (`pkg/mediabrowser/core.go`), que comparte con `pkg/emby` porque ambos servidores vienen del mismo código base. Su único método propio es `GetSections`. El escaneo (`ProcessJob`), las actividades, el estado del servidor, el ciclo de vida, la cola, la cabecera de autenticación y el seguimiento de tareas atascadas vienen todos del core.
- Autenticación: las llamadas a Jellyfin envían la cabecera estándar `Authorization: MediaBrowser … Token="<token>"`. El cliente de Emby envía `X-Emby-Token` en su lugar.
- Ciclo de vida: `NewClientWithLogger` crea el core (quita las barras finales, avisa y devuelve nil si la URL *o* el token están vacíos). Después, `StartWorker` inicia el worker de escaneo dinámico, salvo que `GO_TEST_MODE=1`. `Close` cierra el worker y la cola.
- Cola de escaneo: cola de trabajos dinámica + `common.DefaultWorkerConfig`. `GetJobQueueSize` es lo que lee el panel (a través de `MediaScanner.GetQueueSizes`). `GetJobQueue` es un stub de compatibilidad que devuelve un slice de trabajos vacíos del tamaño de la cola.
- Detección de carga y de bloqueos: `CheckServerLoad` consulta `/ScheduledTasks`, vigila las tareas en ejecución cuyo nombre contiene "scan", lleva la cuenta de bloqueos por tarea e informa de que está ocupado cuando hay escaneos activos. `IsJobStuck` marca las tareas que superan el umbral de bloqueo.
- Seguimiento de actividad: `GetRunningTasks` devuelve estructuras `TaskActivity` detalladas con ID, Name, State, Progress (tomado de `CurrentProgressPercentage`), Description y el estado de bloqueo, para mostrarlas en el panel.
- Estado del servidor: `GetServerStatus` consulta `/Sessions` para contar las sesiones de streaming activas, las transcodificaciones (vídeo/audio no directos) y el uso de ancho de banda, para mostrarlos en el panel.
- Descubrimiento de bibliotecas: `GetSections` llama a `/Library/VirtualFolders` y devuelve las secciones con ID, Title, Paths (todas las carpetas de la biblioteca), Type, y a cada una le añade un recuento de elementos con `Items?ParentId=<id>&Recursive=true&Limit=0`.
- Actualización: `ProcessJob` informa de todas las rutas cambiadas de un trabajo en un único `POST /Library/Media/Updated`, con cada ruta en el cuerpo tal como la ve el servidor en su propio sistema de archivos. Un trabajo sin ruta actualiza toda la biblioteca con `POST /Items/{id}/Refresh`. Devuelve `ServerBusyError` en caso de 503, un error de "la biblioteca puede haber sido eliminada" en caso de 404, y el cuerpo de la respuesta en cualquier otro 4xx/5xx. `RefreshSection` encola trabajos.
- Funciones auxiliares: `FindSectionNormalized` busca por prefijo de ruta (gana la primera coincidencia) y devuelve la ruta con el prefijo reescrito con las mayúsculas y minúsculas de la ubicación de la biblioteca. La comparación del prefijo no distingue mayúsculas en macOS y Windows, y es exacta en el resto (`pkg/common/pathutil.go`).

## Integración con el escáner de medios (`pkg/scan/scanner.go`) {#media-scanner-integration-pkgscanscannergo}
- Inicializa el cliente de Jellyfin cuando están presentes `mount_path`, la URL del servidor y el token; registra un mensaje de éxito y deja el cliente en nil si hay fallos. No tiene bucle de reintentos (a diferencia de Plex), pero se admite la reinicialización manual.
- `TriggerScan` envía el escaneo a Jellyfin junto con otros servidores; `triggerJellyfinScan` resuelve las secciones mediante `FindSectionNormalized` usando rutas con el prefijo de `mount_path` y envía las rutas modificadas de cada sección en una sola petición (Plex recibe una ruta por petición).
- `GetQueueSizes` devuelve juntas las longitudes de las colas de Plex/Jellyfin/Emby, usando -1 para un servidor que no está conectado.
- `ReinitializeJellyfinClient` cierra el cliente existente, si lo hay, y lo vuelve a construir con la configuración actual (se usa tras la autenticación del panel y al cerrar sesión).

## Panel y rutas {#dashboard--routes}
- El router monta los endpoints de Jellyfin: `/jellyfin/check-server`, `/jellyfin/auth`, `/jellyfin/auth/status`, `/jellyfin/server`, `/jellyfin/logout`, `/jellyfin/scan/{sectionID}`, `/jellyfin/scan-all` (`internal/handlers/router.go`).
- El modal del dashboard (templates/scripts) controla QuickConnect, muestra el estado y los errores, y guarda o elimina las credenciales. El tamaño de la cola, las tarjetas de bibliotecas con sus botones de escaneo y las actividades del servidor aparecen en `dashboard.tmpl`.
- `JellyfinStatusFetcher` (`internal/handlers/dashboard/mediabrowser_status.go`) rellena el JSON del dashboard desde una caché en segundo plano, sin bloquear la página. Valida el token, marca la conectividad, llena la lista de bibliotecas (ID/Name/Paths/Type/ItemCount) y recopila las actividades de las tareas en ejecución, además de los conteos de sesiones, transcodificaciones y ancho de banda. Las actividades y las sesiones se actualizan cada 30s; la carga completa, incluidas las bibliotecas, cada 5 minutos. `response.go` sirve la copia en caché (`JellyfinServerInfo`, `jellyfin_queue_size`).
- Los endpoints de escaneo de bibliotecas (`HandleJellyfinScan`, `HandleJellyfinScanAll`) encolan una actualización de toda la biblioteca sin ruta, tanto para secciones individuales como para todas, igual que los equivalentes de Plex. Devuelven 503 cuando no hay ningún cliente de Jellyfin configurado (`internal/handlers/dashboard/dashboard.go`).
- `jellyfin_server_url` y `jellyfin_token` también se pueden escribir mediante los handlers genéricos de actualización de configuración, así que se pueden establecer sin usar el modal de QuickConnect (`handlers["jellyfin_server_url"]`/`["jellyfin_token"]` en `dashboard.go`; `updateJellyfinServerURL` en `scripts.tmpl`).

## Efectos secundarios en la biblioteca y actualización {#library-side-effects--refresh}
- Cualquier efecto secundario en la biblioteca (cambios en la asignación de directorios, sincronización de STRM, reparaciones) invoca `MediaScanner.TriggerScan`, que incluye las actualizaciones de Jellyfin cuando el cliente está conectado (`internal/torrent/hooks.go:TriggerLibrarySideEffects` → `pkg/scan/scanner.go`).
- Antes de eso, la misma llamada olvida primero las entradas de caché de directorios (dircache) del VFS de rclone afectadas, para que el escaneo de Jellyfin vea el cambio y no un listado guardado en caché durante horas.
- La sincronización de STRM y los hooks `on_library_update` se ejecutan junto con la activación del escaneo (el hook con un retraso de 500 ms y sin duplicados); Jellyfin recibe rutas de biblioteca con el prefijo mount_path en los trabajos de actualización.

## Varios {#miscellaneous}
- Emby es una integración hermana con sus propias claves de configuración (`emby_server_url`, `emby_token`) y el mismo núcleo compartido, pero sin QuickConnect: inicias sesión con una clave de API, o eliges un usuario e introduces una contraseña (`/emby/users`, `/emby/auth`). Su tarjeta del panel muestra las bibliotecas con botones de escaneo (`/emby/scan/{sectionID}`, `/emby/scan-all`), y las actividades y sesiones igual que en Jellyfin (`EmbyStatusFetcher`).
- `pkg/jellyfin/windows_path_test.go` comprueba que una ruta de Windows no aparezca en la URL de la petición y que llegue al cuerpo sin cambios; `find_section_test.go` cubre la coincidencia por prefijo.
