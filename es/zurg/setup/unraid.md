# Montar Real-Debrid en Unraid {#mount-real-debrid-on-unraid}

La plantilla de zurg usa la versión pública de Real-Debrid. Sirve tu biblioteca por WebDAV. Un montaje rclone en el host le da a Plex o Jellyfin una carpeta que puede escanear. Necesitas tener Docker habilitado, rclone instalado en el host de Unraid y tu [token de API de Real-Debrid](https://real-debrid.com/apitoken).

Si la terminal del host no puede ejecutar `rclone version`, instala el [plugin Rclone de Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) desde la pestaña **Apps**.

## Instalar la plantilla {#install-the-template}

Para una instalación nueva, abre la terminal de Unraid y guarda la plantilla en el dispositivo de arranque. La comprobación de archivos conserva cualquier configuración de una instalación anterior.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Abre **Docker → Add Container → Select a template**. En **User templates**, elige **zurg**. Introduce el token en **Real-Debrid API Token**, deja **Appdata** en almacenamiento persistente y haz clic en **Apply**. Estos comandos usan la configuración WebDAV predeterminada de la plantilla, que permite el acceso sin usuario ni contraseña. El puerto predeterminado del host es 9999. Mantenlo dentro de tu LAN de confianza. Si eliges otro puerto, úsalo en los comandos de abajo.

Desde la terminal de Unraid, comprueba que zurg puede servir un archivo antes de montar nada.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Montar en el host {#mount-on-the-host}

Ejecuta lo siguiente como root en la terminal de Unraid. El punto de montaje debe estar vacío. La opción `--allow-other` de FUSE permite que el usuario del contenedor de medios lea el montaje. Root puede usar esa opción directamente. Un servicio de rclone que no sea root necesita ser propietario del punto de montaje y tener una línea `user_allow_other` en `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

El primer listado debería mostrar un dispositivo de caracteres (con una `c` al principio). Si el último comando muestra **private**, haz que solo el directorio padre dedicado sea un montaje compartido antes de añadir la ruta al contenedor de medios.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Inicia el montaje de solo lectura. Con la caché de archivos VFS desactivada, rclone transmite los medios sin guardar una copia en tu pool.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Cuando `cat /mnt/addons/zurg-media/zurg/version.txt` muestre el mismo texto que la comprobación HTTP, el montaje ya puede leer zurg. Antes de añadir una biblioteca de medios, lista `/mnt/addons/zurg-media/zurg/__all__` y espera a que aparezca un release que sepas que tu cuenta tiene. El archivo de versión puede aparecer mientras zurg todavía está cargando títulos. Al reiniciar, inicia primero el array y luego zurg. Repite los pasos del host y comprueba el archivo montado antes de iniciar el contenedor de medios. Si montas manualmente, desactiva el inicio automático del contenedor de medios. Si se inició antes de que hicieras compartido el directorio padre, deténlo y vuelve a iniciarlo después de verificar el archivo.

## Dar a Plex o Jellyfin la carpeta {#give-plex-or-jellyfin-the-folder}

Edita el contenedor del **servidor multimedia** en la pestaña Docker. Añade un **Path** con host path `/mnt/addons/zurg-media`, container path `/media/zurg-library` y access mode **Read Only - Slave**. Aplica la edición. Al enlazar el padre, el contenedor puede ver un montaje de rclone que vuelve a aparecer después de que el contenedor arranque.

En Plex o Jellyfin, elige `/media/zurg-library/zurg/movies` para películas y `/media/zurg-library/zurg/shows` para series. Para verificar el mapeo desde dentro del contenedor, sustituye `plex` por su nombre en Docker.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Dimensionar la caché en un pool pequeño {#size-the-cache-on-a-small-pool}

Mantén `--vfs-cache-mode off` si la reproducción y el salto en el tiempo funcionan bien para tus clientes. Si necesitas una caché de lectura en disco, detén la reproducción, desmonta con `umount /mnt/addons/zurg-media/zurg` y repite el comando de montaje con las siguientes opciones en lugar de `--vfs-cache-mode off`:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Usa el nombre real de tu pool en lugar de `cache`. Elige un presupuesto que deje espacio para appdata y para los flujos activos. El ejemplo de 2 GiB es un objetivo de limpieza. Los archivos abiertos pueden hacer que la caché supere ese tamaño hasta que termine la reproducción. [Caché de archivos VFS de rclone](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
