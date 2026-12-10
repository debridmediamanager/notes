# Informe de escaneo de Jellyfin y Emby {#jellyfin-and-emby-scan-report}

Cuando el tráfico del proveedor sube mientras nadie está mirando, revisa qué bibliotecas pueden generar miniaturas o detectar intros. El informe enumera las rutas y ajustes de cada biblioteca, seguidos de los horarios de tareas de todo el servidor. Hace dos peticiones a la API de solo lectura.

Guarda el [script de informe de escaneo](../../assets/tools/library-scan-report.py). Ejecútalo desde un ordenador con Python 3.7 o posterior e introduce la clave API de tu servidor de medios cuando te la pida. Este ejemplo se conecta a un servidor en la misma máquina.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Usa el puerto y la ruta base de tu servidor si son distintos. Para un servidor remoto, usa su dirección HTTPS. En Windows con el lanzador de Python, usa `py -3` en lugar de `python3`.

1. Busca la biblioteca cuya ruta está en el montaje de zurg. `Trickplay images`, `Chapter images / preview thumbnails` y `Intro marker detection` pueden leer el vídeo en segundo plano. Un ajuste marcado como `during scans` controla cuándo se ejecuta la función activada correspondiente. Si falta una línea, el servidor no informó de ese interruptor para esta biblioteca.
2. Revisa `Server-wide tasks` para la tarea de imágenes, intros o segmentos multimedia correspondiente. El informe muestra todas las tareas que devuelve el servidor, incluidas las de plugins. Los horarios diarios y semanales usan el reloj del servidor. Si procesa tus archivos depende de los ajustes de la biblioteca y de los proveedores instalados. Una tarea con `no automatic triggers` puede ejecutarse igualmente de forma manual.
3. En el panel del servidor, desactiva las funciones de biblioteca que no uses o mueve sus tareas programadas a una hora tranquila. Vuelve a ejecutar el informe para comprobar el cambio. Consulta la [configuración de escaneo de Jellyfin](jellyfin.md#scan-settings-for-a-zurg-mount) para los controles de un montaje de zurg.

Probado con Jellyfin 12.0.0 y Emby 4.10.0.40.
