# Comment monter Real-Debrid comme un lecteur ? {#how-do-i-mount-real-debrid-as-a-drive}

Utilisez **zurg**. Il affiche tout ce qui se trouve dans votre compte Real-Debrid sous forme de dossier. Sous Windows, c'est le lecteur `Z:`. À l'intérieur, on trouve `movies` et `shows`, déjà triés. Plex, Jellyfin, un gestionnaire de fichiers ou n'importe quel lecteur ouvre les fichiers comme un disque classique. Rien n'est téléchargé au préalable. Chaque fichier est diffusé depuis Real-Debrid au moment où il est lu. La version publique de zurg est **gratuite pour Real-Debrid**. Elle télécharge rclone toute seule, donc il n'y a rien d'autre à installer.

Les sponsors reçoivent à la place les builds nightly de zurg. Ils ajoutent TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud et Usenet au même dossier. Ils disposent aussi d'un installateur qui effectue toutes les étapes ci-dessous. Voir [Configuration](../setup/index.md) et [Ce que vous apporte un sponsoring](../../guides/sponsorship.md).

## Ce dont vous avez besoin {#what-you-need}

- Un compte Real-Debrid premium et son jeton API. [Votre jeton API Real-Debrid](../../guides/real-debrid-api-token.md) indique où le trouver.
- Un ordinateur qui reste allumé. Linux ou Windows 10 et 11 fonctionnent. Linux avec Docker convient aussi.
- FUSE, qui permet à un programme d'apparaître comme un lecteur. Sous Linux, c'est le paquet `fuse3`. Sous Windows, c'est [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Installez FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Plex ou Jellyfin tourne sous un autre utilisateur ? Autorisez les autres utilisateurs à lire le lecteur une fois :

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Téléchargez zurg et lancez-le une fois.** Prenez `linux-arm64` au lieu de `linux-amd64` sur une machine ARM.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

La première exécution crée `config.yml`, télécharge rclone dans `bin/` et s'arrête avec `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Ajoutez votre jeton et activez le montage.** Ouvrez `config.yml` avec `nano config.yml`. Remplacez `YOUR_RD_API_TOKEN_HERE` par votre jeton. Puis ajoutez ces deux lignes à la fin, chacune sur sa propre ligne :

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Créez le dossier et attribuez-le à votre utilisateur :

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Lancez zurg.**

```bash
./zurg
```

Dans un second terminal, `ls /mnt/zurg` affiche `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` et `version.txt`. `ls /mnt/zurg/movies` affiche vos films. Arrêtez zurg avec `Ctrl+C`.

**5. Gardez-le en marche.** Faites de zurg un service qui démarre avec l'ordinateur. Créez `~/.config/systemd/user/zurg.service` :

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

La dernière ligne garde zurg en marche quand vous êtes déconnecté.

+++ Windows

**1. Installez WinFsp** depuis [winfsp.dev](https://winfsp.dev/rel/). Redémarrez si son installateur le demande.

**2. Téléchargez zurg et lancez-le une fois.** Téléchargez `zurg-v1.0.1-windows-amd64.zip` depuis [les versions de zurg](https://github.com/debridmediamanager/zurg-public/releases) et extrayez-le dans un dossier qui vous appartient, comme `C:\zurg`. Ouvrez PowerShell dans ce dossier :

```powershell
.\zurg.exe
```

La première exécution crée `config.yml`, télécharge `rclone.exe` dans `bin\` et s'arrête avec `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Remplacez `config.yml`** par ce contenu, avec votre jeton à la place de `YOUR_RD_API_TOKEN` :

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Gardez les guillemets autour de `"Z:"` et gardez `--links`. [Les notes Windows de zurg](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) expliquent les deux.

**4. Lancez zurg** depuis votre propre bureau, pas depuis un service ni une session distante :

```powershell
.\zurg.exe
```

Le lecteur `Z:` apparaît dans l'Explorateur avec `movies` et `shows`. Pour lancer zurg à l'ouverture de session, suivez [Exécuter en arrière-plan](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

Sous Linux avec Docker, le dépôt de zurg contient un fichier compose qui lance zurg et rclone côte à côte.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Remplacez `yourtoken` par votre jeton Real-Debrid et enregistrez. Puis :

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

La dernière commande affiche vos films. Un autre dossier que `/mnt/zurg` ? Changez-le d'abord sur la ligne `/mnt/zurg:/data:rshared` de `docker-compose.yml`. Un conteneur qui lit le lecteur, comme Plex, doit l'avoir avec `rslave`, par exemple `/mnt/zurg:/mnt/zurg:rslave`.

+++

Sur Mac, installez d'abord macFUSE comme l'indique [zurg sur macOS](../setup/macos.md#step-1-install-macfuse). Le lecteur est alors `/Volumes/Zurg`.

## Utiliser le lecteur {#use-the-drive}

- **Plex ou Jellyfin** : ajoutez `movies` comme bibliothèque de films et `shows` comme bibliothèque de séries TV. [Une bibliothèque Real-Debrid dans Plex](../../guides/real-debrid-plex.md) explique la marche à suivre pour Plex.
- **Infuse, Kodi et les autres lecteurs WebDAV** peuvent se passer du lecteur et lire directement `http://<zurg's IP>:9999/dav/`.
- **Le tableau de bord de zurg** se trouve à l'adresse `http://localhost:9999/config/`.

Ce que vous ajoutez à Real-Debrid depuis [DMM](../../dmm/index.md) ou ailleurs apparaît tout seul dans les dossiers.

## Quand quelque chose ne va pas {#when-something-is-wrong}

| Ce que vous voyez | Quoi faire |
|---|---|
| Journal de zurg : `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | Le jeton est erroné ou tronqué. Copiez-le à nouveau depuis [real-debrid.com/apitoken](https://real-debrid.com/apitoken) dans `config.yml`. |
| Journal de zurg : `Config failed to load` | `config.yml` contient une faute de frappe. Un cas fréquent : une ligne collée à la fin de la ligne précédente. Chaque réglage doit avoir sa propre ligne. |
| zurg tourne, mais le dossier ou le lecteur reste vide | `rclone_enabled: true` manque. Sans lui, zurg sert du WebDAV et ne monte rien. Ajoutez-le et relancez zurg. |
| Sous Linux, Plex voit un dossier vide | Plex tourne avec un autre utilisateur. Ajoutez `user_allow_other` dans `/etc/fuse.conf` comme à l'étape 1, puis redémarrez zurg. |
| Avec Docker, le conteneur de Plex perd le dossier après un redémarrage de zurg | Donnez à ce conteneur le dossier avec `rslave`, comme indiqué plus haut. |

### Le tableau de bord ne s'ouvre jamais et le test réseau continue de réessayer {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

Si le journal répète `No reachable hosts found. Trying again in 5 minutes.`, la version Linux publique attend son test réseau de démarrage. Lisez `logs/zurg.log` sur une installation native, ou `docker compose logs zurg` avec Docker. Avec les réglages réseau par défaut de ce guide, vous pouvez lancer le test séparément et laisser zurg utiliser le résultat. La commande utilise les paramètres DNS du système et la variable d'environnement `PROXY`. Si vous définissez un proxy ou des serveurs DNS dans `config.yml`, la commande peut tester un autre chemin.

Dans les deux cas, attendez `Network test completed!`. Dans la ligne `Server list tested`, vérifiez les hôtes numérotés pour la version IP que vous utilisez. La commande autonome s'exécute sans votre jeton de compte, donc zéro hôte géographique accessible est normal. Si elle revient à un test de latence, cherchez plutôt les nombres d'hôtes `Found`.

**Linux natif (v1.0.0 ou v1.0.1)**

1. Arrêtez zurg. Pour le service Linux de l'étape 5, exécutez `systemctl --user stop zurg`. Si vous l'avez lancé dans un terminal, appuyez sur `Ctrl+C`.
2. Depuis le répertoire de travail habituel de zurg (`cd ~/zurg` pour ce guide), exécutez `./zurg network-test` avec le même utilisateur. Il écrit les résultats dans `data/`.
3. Démarrez zurg de la façon habituelle (`systemctl --user start zurg` pour le service, ou `./zurg` dans le terminal). Vérifiez dans `logs/zurg.log` la ligne `Using cached network test results` et ouvrez le tableau de bord. S'il réessaie toujours, incluez les nombres d'hôtes ou le message de repli de `logs/network-test.log` lorsque vous demandez de l'aide.

**Docker Compose (v1.0.1 publique)**

Exécutez ces commandes depuis le répertoire qui contient le fichier Compose que vous avez utilisé pour démarrer zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

Le conteneur ponctuel affiche les nombres d'hôtes numérotés dans votre terminal et écrit les résultats dans le volume `zurgdata` du service, monté sur `/app/data`. Dans le journal du service, cherchez `Using cached network test results` au dernier démarrage. Appuyez sur `Ctrl+C` pour quitter l'affichage du journal et ouvrir le tableau de bord. Si le démarrage réessaie toujours, incluez les nombres d'hôtes ou le message de repli du terminal de la commande ponctuelle lorsque vous demandez de l'aide.

Conservez l'intervalle de test par défaut de 24 heures afin que le service en cours d'exécution puisse vérifier les hôtes régionaux avec votre compte. Si un redémarrage ultérieur se bloque encore, répétez les étapes.

Toujours bloqué ? Posez votre question dans le forum **zurg-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../../guides/remote-help.md) indique ce qu'il faut inclure.

## Questions

### zurg est-il gratuit ? {#is-zurg-free}

Pour Real-Debrid, oui. La version publique de zurg, la v1.0.1, est gratuite et ne gère que Real-Debrid. TorBox, les autres services debrid et Usenet sont dans les versions nightly réservées aux [sponsors](https://gatekeeper.debridmediamanager.com/).

### Les fichiers se téléchargent-ils sur mon ordinateur ? {#do-the-files-download-to-my-computer}

Non. Les fichiers restent sur Real-Debrid. Un lecteur ne lit que la partie qu'il est en train de jouer, comme s'il lisait depuis un disque local.

### Dois-je installer rclone ? {#do-i-need-to-install-rclone}

Non. zurg télécharge rclone lors de son premier lancement et le démarre lui-même.

### Ça marche avec TorBox ? {#does-it-work-with-torbox}

Oui, dans les versions nightly pour les sponsors. Voir [TorBox avec Jellyfin](torbox-jellyfin.md) ou [TorBox avec zurg](../providers/torbox.md).

### Peut-on regarder dans Plex sans faire tourner Plex Media Server ? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Oui, avec rex. C'est un serveur multimédia qui ne possède aucun fichier, et toutes les applications Plex le voient comme un serveur Plex. Voir [Regarder votre bibliothèque debrid dans Plex sur votre TV](../../rex/debrid-plex-tv.md).
