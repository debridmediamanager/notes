# zurg

zurg reúne tus cuentas de debrid y tu biblioteca de Usenet en una sola carpeta virtual. Tu reproductor lee el vídeo mientras se reproduce, así que una película de 60 GB no necesita 60 GB de espacio en disco local.

## Configuración {#setup}

[Elige tu configuración](../guides/choose-your-setup.md) si estás decidiendo dónde ejecutar zurg. La [guía de instalación](setup/index.md) explica los instaladores y lo que necesitas para cada plataforma.

- **En un ordenador** — [Linux](setup/linux.md), [macOS](setup/macos.md) o [Windows](setup/windows.md)
- **En un contenedor** — [Docker en Linux](setup/docker.md) o [Unraid](setup/unraid.md)
- **En un teléfono o TV** — [zurg+rex para Android y Google TV](guides/android.md)

## Proveedores {#providers}

[Añade una cuenta](providers/index.md) durante la configuración, en el panel o en `config.yml`. Elige tu servicio para las credenciales y los ajustes.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) u [Offcloud](providers/offcloud.md)
- **Usenet** — [Tu propio servidor de noticias](providers/usenet.md) o [Usenet alojado de TorBox](providers/torbox-nzb.md)

Para los límites de cuenta y los servidores de noticias incluidos, consulta [límites de TorBox](providers/torbox-limits.md), [servidor de noticias de TorBox](providers/torbox-news-server.md) y [servidor de noticias de ElfHosted](providers/elfhosted-news-server.md).

## Guías {#guides}

[Explora todas las guías de zurg](guides/index.md) o elige una tarea.

- **Ver** con [Plex Media Server](guides/plex.md), [las apps de rex y Plex](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) o [Stremio](guides/stremio.md).
- **Automatizar peticiones** con [Sonarr y Radarr](guides/index.md#automation), [la lista de deseados de DMM](guides/dmm-wanted.md) o [Seerr](guides/acquisition.md).
- **Organizar archivos** en [`__magic__`](guides/magic.md) o [renombrar un lanzamiento](guides/renaming.md).

## Migración {#migrating}

[Compara servidores multimedia](compare.md) o [planifica una migración a zurg](migrate/index.md). Revisa qué pasa con las rutas de archivos, el historial de reproducción y los pósteres personalizados antes de cambiar.

## Referencia {#reference}

La [referencia de zurg](reference/index.md) cubre la [configuración](reference/config.md), los [comandos](reference/cli.md), las [etiquetas](reference/tags.md), el [servidor MCP](reference/mcp.md), la [identidad saliente](reference/outbound-identity.md) y el [registro de cambios](reference/changelog.md).

| Dirección de la biblioteca | Para qué usarla |
|---|---|
| `/dav/` | Clientes WebDAV y montajes de rclone |
| `/http/` | Explorar la biblioteca desde un navegador web |
| `/infuse/` | WebDAV para Infuse |
| `/strm/` | URLs firmadas dentro de archivos `.strm` |

## Internos {#internals}

[Explora los detalles internos de zurg](internals/index.md) para ver la arquitectura, las mediciones de rendimiento, los protocolos de cliente y las pruebas.

[Descarga zurg](https://zurg.debridmediamanager.com/es/download.html) · [Patrocinar](https://gatekeeper.debridmediamanager.com/) · [Obtener ayuda](../guides/remote-help.md)
