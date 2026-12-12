# ¿Qué alternativa a NZBDav debería usar con Plex? {#which-nzbdav-alternative-should-i-use-for-plex}

**Quédate con NZBDav si los streams largos y de alto bitrate ya te funcionan.** En nuestra prueba de noviembre tuvo la tasa de lectura sostenida medida más alta y pasó las ocho comprobaciones de manejo de archivos. Si lo que más te frustra es saltar hacia adelante, prueba AltMount junto a él. Si quieres una sola carpeta para las bibliotecas de Usenet y de debrid, mira [zurg con Plex](../zurg/guides/usenet-plex.md). Su build de patrocinador abrió los archivos nuevos rápido, pero tuvo caídas más profundas durante las lecturas largas.

## Lo que medimos {#what-we-measured}

Estas son cuatro de las seis aplicaciones de la [ronda 14 de nuestro benchmark público](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md). Nosotros desarrollamos zurg. Ejecutamos cada aplicación por separado en el mismo host de cuatro núcleos, con diez conexiones de noticias, el 1 y el 2 de noviembre de 2026.

| Aplicación | Primer MiB tras la importación | Primer byte tras un seek | Lectura sostenida | Segundos lentos |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197.1 ms | 219 ms | 60.58 MB/s | 43.76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24.3 ms | 175 ms | 57.37 MB/s | 39.72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155.3 ms | 574 ms | 57.73 MB/s | 44.10 MB/s |
| [zurg](../zurg/index.md) | 2.5 ms | 517 ms | 47.78 MB/s | 6.33 MB/s |

Las dos primeras columnas son tiempos de espera. Cuanto menor, mejor. Las dos últimas muestran con qué rapidez la aplicación entregó bytes. Cuanto mayor, mejor.

- **Primera lectura** empieza tras la importación. Es posible que un servidor haya obtenido el inicio durante la importación. Aun así, Plex puede tardar en analizar el archivo o en empezar una transcodificación.
- **Seek** mide los saltos a datos que no se habían leído antes. Con solo 6 a 11 saltos por objetivo, conviene considerar 175 y 219 ms como valores muy parecidos.
- **Lectura sostenida** es la mediana de cinco entradas reproducibles. Las tres primeras velocidades están dentro del 9,1 % de variación que se observó entre ejecuciones repetidas.
- **Segundos lentos** es el percentil 5 de las velocidades de lectura de un segundo, resumido en esas entradas. Para hacerse una idea, un flujo de 80 Mb/s necesita unos 10 MB/s. Un búfer puede cubrir una caída breve.

La revisión de zurg probada devolvía ceros cuando faltaba un volumen del archivo. Una revisión posterior rechazó el conjunto incompleto en una comprobación aparte. La tabla conserva las mediciones originales. Consulta los [resultados sin procesar](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14) para ver las compilaciones probadas y las ejecuciones individuales.

## Compara un título antes de cambiar {#compare-one-title-before-switching}

Usa un archivo que tengas permiso para reproducir. Mantén tu biblioteca existente tal como está. Usa la misma cuenta de noticias, el mismo límite de conexiones, el mismo archivo, reproductor, calidad y ajustes de subtítulos en ambas pruebas. Ejecuta un servidor a la vez para que no compitan por las conexiones.

1. Mide el tiempo de importación por separado. Luego mide desde que pulsas Play hasta que ves el primer fotograma.
2. Salta a una sección que no hayas visto. Mide cuánto tarda en volver a aparecer el vídeo.
3. Reproduce una sección exigente durante varios minutos. Anota cualquier buffering y si Plex está transcodificando.
4. Repite con un segundo archivo. Anota también cualquier importación fallida o segmento que falte, aunque el siguiente archivo funcione.

Si el problema solo ocurre con una pista de subtítulos concreta o solo durante la transcodificación, prueba primero los ajustes del reproductor y del servidor antes de cambiar el lector de Usenet. La tabla solo mide el lector.
