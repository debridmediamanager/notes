# Sonarr dice Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

Abre **Activity** → **Queue** y pasa el cursor sobre el icono amarillo de descarga. Lee el mensaje debajo del título. En nuestra prueba la barra de progreso estaba llena, pero Sonarr no pudo abrir el directorio que el cliente de descarga indicó. Cambiar el indexador no habría cambiado esa ruta.

![Cola de Sonarr con la barra de progreso llena y una advertencia de que no había archivos elegibles en el directorio indicado](../assets/prowlarr/warning.webp)

## 1. Encuentra la ruta que ve Sonarr {#1-find-the-path-that-sonarr-sees}

Vimos `No files found are eligible for import in /client/complete/…`. Puede haber varias causas. Revisa el directorio desde dentro de Sonarr antes de cambiar nada.

| Ubicación en nuestra prueba | Ruta |
|---|---|
| Directorio que informa el cliente de descargas | `/client/complete/` |
| Los mismos archivos dentro del contenedor de Sonarr | `/downloads/` |
| Biblioteca final dentro de Sonarr | `/tv/` |

En Docker, usa el nombre del contenedor y el usuario de servicio de tu instalación. Nuestra imagen de LinuxServer ejecuta Sonarr como `abc`. Estos comandos solo leen los directorios montados.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Mira también dentro del directorio de la publicación. ¿Ese usuario puede abrir el video y escribir en la biblioteca de destino? Si ninguna de las dos rutas de entrada contiene el archivo, revisa primero el montaje de volúmenes y el cliente de descargas. Un mapeo de rutas solo traduce un nombre. No puede hacer que aparezcan archivos que no existen.

## 2. Corrige una discrepancia {#2-fix-one-mismatch}

Cuando ambos contenedores se ejecutan en el mismo host, es preferible montar el mismo directorio en la misma ruta dentro de cada uno. Si las dos aplicaciones deben usar rutas distintas, abre **Settings** → **Download Clients** → **Remote Path Mappings** y pulsa **+**.

| Campo | Nuestro ejemplo | Tu valor |
|---|---|---|
| Host | `192.168.0.1` | Selecciona el host que usa el cliente de descargas en Sonarr. |
| Remote Path | `/client/complete/` | El prefijo que el cliente indica para los archivos completados. |
| Local Path | `/downloads/` | El prefijo donde Sonarr ve esos mismos archivos. |

![Un mapeo de rutas en Sonarr que traduce el prefijo del cliente de descargas al directorio de descargas del contenedor](../assets/prowlarr/mapped.webp)

Guarda el mapeo. Deja la descarga en la cola mientras Sonarr vuelve a comprobar el cliente. La ruta local es el directorio de entrada. Si la apuntas a la biblioteca final `/tv/`, Sonarr buscará en el lugar equivocado.

## 3. Comprueba qué cambió {#3-check-what-changed}

- **La advertencia sigue mostrando la ruta antigua.** Compara el host y el prefijo remoto con la configuración del cliente. Busca un segundo cliente de descarga que informe otra ruta.
- **La advertencia ahora dice Sample.** Sonarr encontró un archivo y lo rechazó. Revisa su duración y comprueba que tienes el episodio completo. Nuestro clip de prueba de 65 segundos causó esta advertencia para un episodio de 50 minutos.
- **La cola se vacía.** Revisa el episodio en la biblioteca de la serie y confirma que el archivo se reproduce. Una cola vacía, por sí sola, no demuestra que la importación haya tenido éxito.

Si usas zurg, [revisa la configuración de torrents](../zurg/guides/sonarr-radarr-torrents.md) antes de copiar cualquier ruta de ejemplo. Mantén la ruta de descarga separada de la raíz de tu biblioteca.

## Lo que verificamos {#what-we-verified}

El 12 de diciembre de 2026 ejecutamos Sonarr 4.0.20.3014 en Docker, con un cliente qBittorrent simulado y un vídeo generado. Reproducimos el directorio que faltaba, capturamos la advertencia y aplicamos el mapeo. Después de que Sonarr identificara el clip corto como una muestra, un vídeo de prueba de 50 minutos se importó en la Temporada 1. Revisamos la entrada de la biblioteca y comparamos cada byte con el archivo de entrada. Para un segundo episodio de duración completa, volvimos a reproducir el directorio que faltaba. Cambiar solo el mapeo vació la cola e importó un archivo idéntico byte a byte. En ningún momento intervino una descarga de proveedor.
