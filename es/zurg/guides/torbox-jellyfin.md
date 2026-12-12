# ¿Cuál es la mejor forma de usar TorBox con Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Usa **zurg**. Muestra tu biblioteca de TorBox como una carpeta con `movies` y `shows` dentro. Añade esas dos carpetas a Jellyfin como bibliotecas. Todo lo que tengas en tu cuenta de TorBox se reproduce entonces en cualquier app de Jellyfin. Se transmite desde TorBox cuando pulsas reproducir y no se descarga nada antes. zurg también avisa a Jellyfin cuando llega algo nuevo, así que nunca tienes que escanear a mano.

¿Solo usas Jellyfin? El plugin **TB zurg** lleva tu biblioteca de TorBox directamente a Jellyfin, sin carpeta y sin zurg ejecutándose junto a él.

Ambos vienen con un [patrocinio de DMM](../../guides/sponsorship.md). TorBox está en las compilaciones nocturnas de zurg y no en la compilación pública gratuita. El plugin se instala desde DMM. Ambos requieren un plan de pago de TorBox, porque el plan gratuito de TorBox no tiene acceso a la API.

**¿Buscas un título que aún no has añadido?** El plugin muestra tu biblioteca de TorBox. Para encontrar un estreno nuevo, busca en [DMM](../../dmm/torbox.md), elige **Instant TB** en un lanzamiento en caché y comprueba que aparece en TorBox. Después ejecuta **Sync TorBox library** en Jellyfin o espera a la siguiente sincronización. Con una carpeta montada, zurg puede avisar a Jellyfin de los cambios en la carpeta.

| | Carpeta de zurg | Plugin TB zurg |
|---|---|---|
| Qué se ejecuta | zurg junto a Jellyfin | Solo Jellyfin |
| Otras apps pueden leer la biblioteca (Plex, Infuse, Sonarr y Radarr) | Sí | No |
| Las nuevas descargas de TorBox llegan a Jellyfin | zurg avisa a Jellyfin al momento | En la siguiente sincronización, cada seis horas |
| Requisitos | Jellyfin en la misma máquina que zurg | Jellyfin 12 |

## Forma 1: la carpeta de zurg {#way-1-zurgs-folder}

### Lo que necesitas {#what-you-need}

- **Un patrocinio.** Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/). Así tu cuenta de GitHub obtiene acceso a la versión nightly de zurg.
- **Un plan de pago de TorBox** y su clave de API desde [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin en la misma máquina que zurg**, ya que Jellyfin lee los archivos de la carpeta de zurg.

### 1. Instala zurg {#1-install-zurg}

Cada página de configuración empieza con un instalador de una sola línea. Cuando pregunte `Choose one or more providers in priority order:`, escribe `2` para TorBox y pega tu clave de API.

| Tu computadora | Instala con | Tu biblioteca aparece en |
|---|---|---|
| Linux | [zurg en Linux](../setup/linux.md) | `/mnt/zurg/movies` y `/mnt/zurg/shows` |
| Windows | [zurg en Windows](../setup/windows.md) | `Z:\movies` y `Z:\shows` |
| Mac | [zurg en macOS](../setup/macos.md) | `/Volumes/Zurg/movies` y `/Volumes/Zurg/shows` |
| Linux con Docker | [zurg en Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` y `/zurg_mnt/zurg/shows` |

Abre `http://localhost:9999/ready` en un navegador. Dirá `ready` cuando zurg haya leído tu biblioteca de TorBox. Entonces las carpetas se llenan.

### 2. Añade las carpetas en Jellyfin {#2-add-the-folders-in-jellyfin}

En Jellyfin, abre **Dashboard**, luego **Libraries**, y pulsa **Add Media Library**:

1. Pon **Content type** en **Movies**.
2. Junto a **Folders**, pulsa **+** y elige la carpeta `movies` de zurg de la tabla de arriba.
3. Pulsa **OK**.

Haz lo mismo con **Shows** y la carpeta `shows`. Jellyfin escanea las dos y completa los pósters y los títulos.

**¿Jellyfin en Docker?** Dale a su contenedor la carpeta de zurg en la misma ruta que usa zurg, con `rslave`. Por ejemplo `/mnt/zurg:/mnt/zurg:ro,rslave`. Así zurg encuentra la biblioteca de Jellyfin que le corresponde cuando pide un escaneo.

### 3. Deja que zurg avise a Jellyfin de las cosas nuevas {#3-let-zurg-tell-jellyfin-about-new-things}

1. Abre el panel de zurg en `http://localhost:9999/config/`. Junto a **Jellyfin** pulsa **Connect to Jellyfin**.
2. Escribe la dirección de Jellyfin, como `http://192.168.1.10:8096`, y pulsa **Check Server**. zurg muestra el nombre de tu servidor y `QuickConnect is enabled`.
3. Pulsa **Start QuickConnect**. zurg muestra un código de seis dígitos.
4. En Jellyfin pulsa tu foto de perfil arriba a la derecha y luego **Quick Connect**. Escribe el código y pulsa **Authorize**. Jellyfin dice `You have successfully authenticated your device!`
5. De vuelta en zurg, la fila **Jellyfin** ya muestra **Connected**.

A partir de ahí, zurg le pide a Jellyfin que escanee cada carpeta que cambie. Una película que añadas a TorBox, desde [DMM](../../dmm/torbox.md) o desde cualquier otro sitio, aparece en Jellyfin uno o dos minutos después.

## Forma 2: el plugin TB zurg {#way-2-the-tb-zurg-plugin}

### Lo que necesitas {#what-you-need-1}

- **Un patrocinio** y tu clave API de DMM. Patrocina en [gatekeeper](https://gatekeeper.debridmediamanager.com/) y luego pega la clave en **Settings** de DMM.
- **Un plan de pago de TorBox** y su clave API desde [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Añade el repositorio de plugins de DMM {#1-add-dmms-plugin-repository}

1. Abre la [página de Jellyfin](https://debridmediamanager.com/jellyfin) de DMM y copia la **Repository URL**. Contiene tu clave de API de DMM.
2. En Jellyfin abre **Dashboard**, luego **Plugins**, y pulsa **Manage Repositories**.
3. Pulsa **New Repository**. Ponle el nombre `zurg for Jellyfin`, pega la URL y guarda.

### 2. Instala TB zurg {#2-install-tb-zurg}

En la página **Plugins**, pulsa **Available**, abre **TB zurg** e instálalo. Reinicia Jellyfin.

### 3. Conéctalo a TorBox {#3-connect-it-to-torbox}

1. En la página **Plugins**, abre **TB zurg**.
2. Pega tu clave de TorBox en **API key**.
3. Pon **Server URL** en la dirección con la que tus apps llegan a Jellyfin, por ejemplo `http://192.168.1.10:8096`. No uses `localhost`: cada elemento apunta ahí, así que tu TV y tu móvil también tienen que poder llegar a ella.
4. Pulsa **Save**.

### 4. Haz la primera sincronización {#4-run-the-first-sync}

Abre **Dashboard**, luego **Scheduled Tasks**, y ejecuta **Sync TorBox library**. Crea las bibliotecas **TorBox Movies** y **TorBox Shows** y las llena. Una biblioteca de unos 550 torrents tardó menos de dos minutos. Después de eso, la sincronización se ejecuta sola cada seis horas.

El plugin transmite cada archivo a través de tu servidor de Jellyfin, porque un enlace de descarga de TorBox lleva tu clave de API. Tu clave nunca llega a un reproductor.

## Cuando algo va mal {#when-something-is-wrong}

| Lo que ves | Qué hacer |
|---|---|
| Registro de zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` y `Account torbox refused zurg (the account's plan does not include API access)` | Esa clave está en el plan gratuito de TorBox, o tu plan de pago ha caducado. Renuévala en TorBox. zurg vuelve a intentarlo por sí solo. |
| Las bibliotecas de Jellyfin están vacías | zurg todavía está leyendo tu biblioteca de TorBox. Espera hasta que `http://localhost:9999/ready` diga `ready` y, después, pulsa **Scan All Libraries** en **Dashboard**, **Libraries**. |
| Registro de zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin ve la carpeta de zurg en otra ruta distinta a la de zurg. Eso pasa cuando Jellyfin está en Docker. Monta la carpeta en el contenedor de Jellyfin en la misma ruta, como en el paso 2. |
| Registro de zurg: `Jellyfin server is busy` | Jellyfin está en medio de un escaneo. No hay nada que hacer. zurg lo intentará de nuevo cuando termine. |
| Jellyfin dice `Unknown Quick Connect code` | El código se escribió mal o ha caducado. Pulsa de nuevo **Start QuickConnect** en zurg y usa el código nuevo. |
| Una descarga nueva de TorBox no aparece en **TorBox Movies** | El plugin sincroniza cada seis horas. Ejecuta **Sync TorBox library** en **Scheduled Tasks** para sincronizar ahora. |

Si un escaneo coincide con un `429`, comprueba qué servicio lo devolvió. En el caso de TorBox, revisa [los límites del proveedor](../providers/torbox-limits.md) y [la configuración de escaneo en segundo plano de Jellyfin](jellyfin.md) antes de iniciar otro escaneo.

¿Está caído el propio TorBox? Consulta [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). ¿Sigues atascado? Pregunta en el foro **zurg-support** de [Discord](https://discord.com/invite/7u4YjMThXP). [Obtener ayuda](../../guides/remote-help.md) explica qué incluir.

## Preguntas {#questions}

### ¿TorBox está en el zurg gratuito? {#is-torbox-in-the-free-zurg}

No. El zurg público y gratuito solo funciona con Real-Debrid. TorBox está en las compilaciones nocturnas para patrocinadores, y lo mismo pasa con el plugin de TB para zurg. [Qué te da un patrocinio](../../guides/sponsorship.md) enumera el resto.

### ¿Qué plan de TorBox necesito? {#which-torbox-plan-do-i-need}

Cualquier plan de pago. zurg y el plugin solo leen tu biblioteca, así que el número de descargas simultáneas del plan no los limita. [TorBox con zurg](../providers/torbox.md) tiene los detalles.

### ¿Algo se descarga en mi disco? {#does-anything-download-to-my-disk}

No. Jellyfin lee cada archivo de TorBox a través de zurg o del plugin mientras se reproduce.

### ¿Puedo usar TorBox y Real-Debrid a la vez? {#can-i-use-torbox-and-real-debrid-together}

Sí. zurg pone todas las cuentas en las mismas carpetas `movies` y `shows`. Con los plugins, instala uno por servicio. **RD zurg** es el de Real-Debrid.

### ¿Y Plex? {#what-about-plex}

Las mismas carpetas de zurg funcionan en Plex Media Server: consulta [Una biblioteca de Real-Debrid en Plex](../../guides/real-debrid-plex.md), y escribe `2` para TorBox en el instalador. Sin un servidor de Plex, rex muestra la biblioteca en todas las apps de Plex: consulta [Mira tu biblioteca de debrid en Plex en tu TV](../../rex/debrid-plex-tv.md).
