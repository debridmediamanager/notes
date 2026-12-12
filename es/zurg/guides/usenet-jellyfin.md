# ¿Cómo transmito Usenet en Jellyfin sin descargar la publicación completa? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

Si solo ves contenido en Jellyfin, el plugin **NZB zurg** lee una carpeta de archivos NZB y añade películas y episodios a Jellyfin. Cuando alguien pulsa reproducir, el servidor descarga las partes del vídeo que necesita el reproductor. El plugin guarda en memoria los artículos ya decodificados en caché. Así no necesitas la unidad montada ni un descargador aparte.

Si también quieres que Plex, Infuse o las apps de la familia arr usen esa biblioteca, [ejecuta zurg junto con Jellyfin](#share-the-library-with-other-apps). Las dos configuraciones necesitan [acceso de patrocinador](../../guides/sponsorship.md), un proveedor de Usenet (news) y archivos NZB. Un NZB indica al servidor dónde encontrar los artículos. No contiene ningún vídeo.

## Prueba un NZB con el plugin de Jellyfin {#try-one-nzb-with-the-jellyfin-plugin}

Empieza con un vídeo que tengas permiso para transmitir. Elige un vídeo normal o un archivo sin comprimir y sin cifrar. Este plugin omite los archivos comprimidos o cifrados y no puede reparar artículos que falten con PAR2.

1. Pon el NZB en una carpeta a la que Jellyfin pueda acceder. Con Docker, usa la ruta **dentro del contenedor de Jellyfin**. Por ejemplo, si asignas la carpeta del host a `/nzbs`, introduce `/nzbs` en el plugin.
2. En la [página de Jellyfin de DMM](https://debridmediamanager.com/jellyfin), copia la **Repository URL**. Contiene tu clave de API de DMM. No la incluyas en capturas de pantalla ni en publicaciones de soporte.
3. En Jellyfin 12, abre **Dashboard → Plugins → Manage Repositories → New Repository**. Ponle el nombre `zurg for Jellyfin`, pega la URL y guarda. En **Available**, instala **NZB zurg** y reinicia Jellyfin.
4. Abre **Dashboard → Plugins → NZB zurg**. Introduce el host del proveedor de noticias, el puerto, la configuración de TLS, el usuario y la contraseña que te haya dado tu proveedor. Deja suficientes conexiones libres para cualquier otro cliente que use la cuenta.
5. Pon **NZB directory** en la carpeta del paso 1. Pon **Server URL** en la dirección que tu reproductor usa para llegar a Jellyfin. En una TV, `localhost` apunta a la propia TV. Guarda la configuración.
6. En **Dashboard → Scheduled Tasks**, ejecuta **Sync Usenet library**. Busca tu título en **Usenet Movies** o **Usenet Shows**, los nombres predeterminados de las bibliotecas. Ábrelo, pulsa reproducir y avanza en la línea de tiempo.

Mantén el NZB en la carpeta. De forma predeterminada, el plugin elimina un elemento de la biblioteca cuando desaparece su NZB. Para que detecte otro NZB de inmediato, ejecuta la tarea de nuevo. La sincronización automática se ejecuta cada seis horas.

## Comparte la biblioteca con otras apps {#share-the-library-with-other-apps}

Usa la [configuración de Usenet de zurg](usenet.md) si varias apps necesitan los mismos archivos o si necesitas reparación de archivos comprimidos. Dale a zurg los datos de tu servidor de noticias y pon el NZB directamente en su carpeta `nzbs`. Cuando el lanzamiento aparezca en la carpeta montada `movies` o `shows`, añade esa carpeta a la biblioteca de Jellyfin que corresponda. En Docker, asegúrate de que Jellyfin pueda ver el montaje. Revisa los [ajustes de escaneo de Jellyfin](jellyfin.md) antes de añadir una colección grande.

Elige una ruta para cada colección para que dos bibliotecas no muestren la misma película. Con cualquiera de las dos rutas, Jellyfin y el servicio que suministra el vídeo deben estar disponibles durante la reproducción. Jellyfin sigue pudiendo usar espacio en disco para las carátulas o la transcodificación.

## ¿Cuándo debo enviar un NZB a Real-Debrid? {#when-should-i-send-an-nzb-to-real-debrid}

Si ya ves contenido desde una biblioteca de Real-Debrid y quieres que la versión esté allí, usa la página [Transfers de DMM](https://debridmediamanager.com/transfers) para subir tu NZB. Espera a que la transferencia termine antes de buscar el resultado en esa biblioteca. Si necesitas una copia completa que se reproduzca sin conexión, usa un descargador convencional y apunta Jellyfin a los archivos ya descargados.

[Usenet para principiantes](../../guides/usenet-for-beginners.md) explica la diferencia entre un proveedor de noticias y un indexador.
