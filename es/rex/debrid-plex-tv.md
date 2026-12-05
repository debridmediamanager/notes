# ¿Cómo veo mi biblioteca de debrid en Plex en mi TV sin que un servidor de Plex guarde los archivos? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

Usa **rex**. Es un servidor de medios que no es dueño de ningún archivo. La app de Plex en tu TV, teléfono u ordenador ve a rex como un servidor Plex más, con pósters, temporadas y Continue Watching. Una **fuente** le dice a rex qué hay en tu biblioteca y sirve cada archivo. rex transmite ese archivo desde la fuente cuando pulsas reproducir. No se guarda nada en la máquina de rex y no hay ninguna unidad que montar. rex es gratis para uso personal.

Para una biblioteca debrid, la fuente suele ser **zurg**. Lee tu biblioteca de Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud o Usenet y se la envía a rex. El nightly de zurg que hace esto viene con un [patrocinio de DMM](../guides/sponsorship.md). zurg es una fuente más entre otras: rex acepta [cualquier app que hable su API de feed](any-source.md), y [rex-stremio](stremio.md) la rellena con addons de Stremio gratis.

![zurg se registra en rex y le envía la biblioteca. Las apps de Plex reproducen a través de rex, que lee cada archivo desde zurg](../assets/rex/how-it-fits.svg)

## Lo que necesitas {#what-you-need}

| Necesitas | Por qué |
|---|---|
| Una máquina que se mantenga encendida: Linux, macOS o Windows de 64 bits | rex y zurg se ejecutan ahí. Tu TV solo ejecuta la app de Plex |
| 1 GB de RAM | rex no guarda medios. Su biblioteca está en un único archivo de base de datos, `rex.db` |
| Una cuenta de debrid o un proveedor de Usenet | Ahí es donde viven tus películas y series |
| Un [patrocinio](https://gatekeeper.debridmediamanager.com/) | Para la actualización nocturna de zurg. rex en sí no cuesta nada |
| Una cuenta gratuita nueva de Plex, creada solo para rex | rex obtiene títulos y pósteres de Plex una vez que está en una cuenta. Desde ahí lo compartes con tu propia cuenta |
| La app de Plex en tu TV | rex se ha reproducido en Plex para Apple TV. Las apps de Plex para Android TV, Google TV, Roku y TV inteligentes aún no están probadas. Consulta [¿Qué apps de Plex funcionan?](faq.md#which-plex-apps-work) |

¿No tienes ordenador? [rex para Android](android.md) ejecuta rex en un dispositivo Android TV, Google TV o Fire TV de forma gratuita. Para los patrocinadores, zurg+rex, un servidor de Plex en tu teléfono, también conecta tu biblioteca de debrid y Usenet a rex: consulta [zurg+rex para Android](../zurg/guides/android.md).

## Cómo configurarlo {#how-to-set-it-up}

[rex con zurg](with-zurg.md) te guía paso a paso, con lo que deberías ver después de cada uno. En resumen:

1. **Instala zurg** y conéctale tu cuenta de debrid. [Paso 1](with-zurg.md#step-1-install-zurg).
2. **Instala rex** en la misma máquina o en otra de tu red. [Paso 2](with-zurg.md#step-2-install-rex).
3. **Añade rex a una cuenta nueva de Plex** y compártelo con la tuya. [Paso 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Apunta zurg a rex** con una sola línea en la configuración de zurg, `rex_url`. zurg le envía a rex su biblioteca y todos los cambios que haya después. [Paso 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Abre la app de Plex en tu TV.** rex aparece junto a tus otros servidores, con **Movies** y **TV Shows**. [Paso 5](with-zurg.md#step-5-watch-something).

¿Prefieres contenedores en Linux? [Ejecutar rex en Docker](with-zurg.md#run-rex-in-docker) hace lo mismo.

## Lo que deberías ver {#what-you-should-see}

Después del paso 4, el registro de rex muestra que zurg llega y cada título va apareciendo con su nombre:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` significa que zurg todavía no ha leído los detalles de ese archivo. Los envía un momento después. Una biblioteca grande se llena a lo largo de varias horas, y cada título aparece a medida que llega. Lo que añadas más adelante a tu cuenta de debrid, desde [DMM](../dmm/index.md) o desde cualquier otro sitio, aparece solo.

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| Los títulos muestran nombres de archivo y no tienen pósteres | rex todavía no está en una cuenta de Plex. Haz [paso 3](with-zurg.md#step-3-add-it-to-a-plex-account). Los títulos que ya se enviaron se nombran una vez que llega el claim. |
| El log de rex dice `held ... no media_info yet` y la biblioteca sigue vacía | zurg todavía está leyendo tu biblioteca. Espera a que termine. |
| El log de rex dice `waiting for a claim` | Haz [paso 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex nunca registra `SOURCES zurg registered` en el log | zurg no tiene `rex_url`, tiene una errata o zurg está desactualizado. Consulta [paso 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex no aparece en la app de Plex de tu TV | La TV debe estar en la misma red doméstica que rex y con la sesión iniciada en la cuenta con la que rex está compartido. Consulta [paso 5](with-zurg.md#step-5-watch-something). |

[Cuando algo falla](with-zurg.md#when-something-is-wrong) en la página de rex con zurg tiene la lista completa. ¿Te quedaste atascado? Pregunta en el foro **rex-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Cómo obtener ayuda](../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿Sigo necesitando Plex Media Server? {#do-i-still-need-plex-media-server}

No. rex ocupa su lugar para esta biblioteca. Puedes mantener Plex Media Server para los archivos locales y usar ambos: consulta [Pasar de Plex a rex](from-plex.md).

### ¿Necesito rclone o una unidad montada? {#do-i-need-rclone-or-a-mounted-drive}

No. rex lee cada archivo de zurg a través de tu red. Solo Plex Media Server necesita tener montada la carpeta de zurg.

### ¿Necesito Plex Pass? {#do-i-need-plex-pass}

No. Reproducir fuera de casa y la conversión de vídeo funcionan con cuentas gratuitas. Consulta [¿Necesito Plex Pass?](faq.md#do-i-need-plex-pass)

### ¿Reproduce 4K, HDR y Dolby Vision? {#does-it-play-4k-hdr-and-dolby-vision}

Sí. rex entrega el archivo al app tal cual está. Cuando la TV no puede reproducirlo, rex lo convierte si FFmpeg está configurado. Consulta [las preguntas frecuentes](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### ¿Funciona con Usenet? {#does-it-work-with-usenet}

Sí, a través de zurg. Configura zurg para Usenet con [Transmitir Usenet en Plex](../zurg/guides/usenet-plex.md) y apúntalo a rex de la misma forma.

### ¿Es seguro para mi cuenta de Plex? {#is-it-safe-for-my-plex-account}

rex no lo hace Plex. Regístralo en una cuenta nueva y gratuita de Plex y compártelo con la tuya, como indica el paso 3. Consulta [¿Corre riesgo mi cuenta de Plex?](faq.md#is-my-plex-account-at-risk)
