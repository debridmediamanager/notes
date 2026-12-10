# Configuration {#setup}

L'installeur binaire est le chemin le plus court sous Linux, macOS et Windows. Docker reste disponible sur un hôte Linux lorsqu'un conteneur convient mieux. Docker Desktop sur macOS et Windows exécute les conteneurs dans une VM, donc le montage ne peut pas apparaître dans le Finder ou l'Explorateur, et rex ne peut pas atteindre zurg : utilisez le binaire dans ce cas.

## Installateurs en une ligne {#one-line-convenience-installers}

Le programme d'installation télécharge une version nightly réservée aux sponsors. Devenez d'abord sponsor sur [gatekeeper](https://gatekeeper.debridmediamanager.com/). Votre compte GitHub obtient ainsi l'accès.

Pour une nouvelle installation pour sponsor, choisissez la commande correspondant à votre hôte :

+++ Linux et macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker sur Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
Dans PowerShell :
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

Le bootstrap vérifie les prérequis de la plateforme, se connecte à GitHub pour l'accès sponsor, télécharge le build correspondant et lance le sélecteur de fournisseur. Les binaires et configurations existants sont conservés. Chaque guide ci-dessous couvre aussi la procédure manuelle complète.

- [Linux](linux.md)
- [Docker](docker.md) (hôtes Linux)
- [Unraid](unraid.md) (modèle public Real-Debrid)
- [macOS](macos.md)
- [Windows](windows.md)

Une fois zurg installé, [Fournisseurs](../providers/index.md) explique comment le connecter à un compte. Il existe une page par service, avec l'identifiant, l'entrée `config.yml` et ce que fait ce service de différent. Ces pages sont rédigées pour Docker. Pour une installation par binaire, l'entrée `config.yml` du fournisseur et les étapes du Dashboard sont identiques. `./zurg service restart` (`.\zurg.exe service restart` sous Windows) remplace `docker compose restart zurg`. La ligne `docker compose run --rm zurg setup` devient `./zurg setup` (`.\zurg.exe setup` sous Windows), avec les mêmes options, à l'exception de `--no-service --skip-downloads --mount-path /zurg_mnt/zurg` propres au conteneur. Une option `--…-file` désigne alors un fichier sur votre machine au lieu d'un fichier situé sous `/config`.
