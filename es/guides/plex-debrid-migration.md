# Cómo pasar de plex_debrid sin perder tu biblioteca de Plex {#moving-from-plex_debrid-without-losing-your-plex-library}

Si quieres seguir usando **Plex Media Server**, añade una segunda biblioteca que apunte a la carpeta montada de zurg. Mantén tu biblioteca anterior intacta hasta que puedas reproducir y avanzar en la nueva. Puedes probarlo con la [build gratuita de Real-Debrid](../zurg/guides/mount-real-debrid.md).

El [repositorio original de plex_debrid](https://github.com/itsToggle/plex_debrid) se archivó en mayo de 2024. Antes de cambiar, revisa qué tareas hace por ti.

| Lo que usas hoy | Lo que lo sustituye |
|---|---|
| Una unidad que Plex escanea | zurg expone tu biblioteca del proveedor, y rclone la monta para Plex. |
| Peticiones desde Plex Watchlist | [La adquisición desde Watchlist](../zurg/guides/plex-watchlist.md) es una configuración aparte. Un montaje por sí solo no descarga una película solicitada. |
| Peticiones desde Sonarr o Radarr | [DMM encuentra las versiones y zurg se encarga de la descarga](../dmm/sonarr-radarr-indexer.md). Esta ruta requiere patrocinio. |
| Apps de Plex, sin necesidad de mantener una unidad montada | [Prueba rex junto a Plex](../rex/from-plex.md). Toma una biblioteca de una fuente compatible. Tu servidor antiguo puede seguir gestionando los archivos locales. |

## Probar una segunda biblioteca {#test-a-second-library}

1. **Registra la ruta anterior.** Guarda tu configuración actual y anota una película que se reproduzca ahora, su ruta de archivo y un punto a mitad de camino. Deja conectada la unidad antigua. Mantén desactivado el [vaciado automático de la papelera](https://support.plex.tv/articles/200289326-emptying-library-trash/) durante la migración.
2. **Elige un punto de montaje distinto.** Sigue [Montar Real-Debrid como unidad](../zurg/guides/mount-real-debrid.md). Si otro servicio ya usa la ruta de ejemplo o el puerto, resuelve primero ese conflicto. Comprueba que la película seleccionada esté en la nueva carpeta `movies`. En Docker, mira desde dentro del contenedor de Plex.
3. **Crea una biblioteca de Películas temporal** llamada `zurg test` usando [Añadir biblioteca](real-debrid-plex.md#3-add-the-folders-in-plex). Apúntala solo a la nueva carpeta de películas. No cambies las rutas de tu biblioteca de producción.
4. **Abre la película desde la nueva biblioteca.** Usa la barra lateral de bibliotecas para que un resultado de búsqueda combinado no te lleve de vuelta a la copia antigua. Reproduce la película, salta a la mitad y comprueba una escena cerca del final. Después, vuelve a reproducir la copia antigua.
5. **Compara antes de cambiar.** Si conservas series de TV, comprueba al menos una serie con varios episodios. Busca títulos que falten, coincidencias incorrectas y pistas que no se reproduzcan. Sigue usando la biblioteca antigua si alguna comprobación falla.

Si también automatizas las solicitudes, elige una herramienta para cada lista de seguimiento. Pausa la automatización antigua antes de probar una nueva solicitud. Mantén el montaje antiguo funcionando de forma independiente hasta que hayas verificado la nueva ruta.

## Si necesitas volver atrás {#if-you-need-to-go-back}

Selecciona la biblioteca original. Si cambiaste el manejador de solicitudes, pausa el nuevo antes de reanudar el anterior. No toques los archivos multimedia ni la cuenta del proveedor. Una segunda biblioteca de Plex tiene sus propias entradas, así que revisa las coincidencias y el estado de visualización antes de retirar nada.

## Lo que verificamos {#what-we-verified}

El 12 de diciembre de 2026, Plex Media Server 1.43.6.11212 indexó la misma película generada en dos bibliotecas con carpetas separadas de solo lectura. Ambas rutas devolvieron los 65.536 bytes esperados al principio, en la mitad y al final. Eso comprueba el método de bibliotecas en paralelo. No prueba tu proveedor, la automatización de la watchlist ni el historial de reproducción.
