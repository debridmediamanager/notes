# zurg

zurg regroupe tes comptes debrid et ta bibliothèque Usenet dans un seul dossier virtuel. Ton lecteur lit la vidéo au fur et à mesure de la lecture, donc un film de 60 Go n’a pas besoin de 60 Go d’espace disque local.

## Configuration {#setup}

[Choisissez votre configuration](../guides/choose-your-setup.md) si vous hésitez sur l'endroit où faire tourner zurg. Le [guide d'installation](setup/index.md) présente les installeurs et ce dont vous avez besoin pour chaque plateforme.

- **Sur un ordinateur** — [Linux](setup/linux.md), [macOS](setup/macos.md) ou [Windows](setup/windows.md)
- **Dans un conteneur** — [Docker sur Linux](setup/docker.md) ou [Unraid](setup/unraid.md)
- **Sur un téléphone ou une TV** — [zurg+rex pour Android et Google TV](guides/android.md)

## Fournisseurs {#providers}

[Ajoutez un compte](providers/index.md) pendant la configuration, dans le tableau de bord ou dans `config.yml`. Choisissez votre service pour les identifiants et les réglages.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) ou [Offcloud](providers/offcloud.md)
- **Usenet** — [Votre propre serveur de news](providers/usenet.md) ou [Usenet hébergé par TorBox](providers/torbox-nzb.md)

Pour les limites de compte et les serveurs de news fournis, voir [Limites de TorBox](providers/torbox-limits.md), [Serveur de news TorBox](providers/torbox-news-server.md) et [Serveur de news ElfHosted](providers/elfhosted-news-server.md).

## Guides

[Parcourir tous les guides de zurg](guides/index.md) ou choisissez une tâche.

- **Regarder** avec [Plex Media Server](guides/plex.md), [les applications rex et Plex](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) ou [Stremio](guides/stremio.md).
- **Automatiser les demandes** avec [Sonarr et Radarr](guides/index.md#automation), [la liste de souhaits de DMM](guides/dmm-wanted.md) ou [Seerr](guides/acquisition.md).
- **Organiser les fichiers** dans [`__magic__`](guides/magic.md) ou [renommer une version](guides/renaming.md).

## Migration {#migrating}

[Comparer les serveurs multimédias](compare.md) ou [planifier une migration vers zurg](migrate/index.md). Vérifiez ce qui arrive aux chemins de fichiers, à l'historique de visionnage et aux affiches personnalisées avant de changer.

## Référence {#reference}

La [référence de zurg](reference/index.md) couvre la [configuration](reference/config.md), les [commandes](reference/cli.md), les [tags](reference/tags.md), le [serveur MCP](reference/mcp.md), l'[identité sortante](reference/outbound-identity.md) et le [journal des modifications](reference/changelog.md).

| Adresse de la bibliothèque | À quoi elle sert |
|---|---|
| `/dav/` | Clients WebDAV et montages rclone |
| `/http/` | Parcourir la bibliothèque dans un navigateur web |
| `/infuse/` | WebDAV pour Infuse |
| `/strm/` | URL signées dans les fichiers `.strm` |

## Fonctionnement interne {#internals}

[Explorer les composants internes de zurg](internals/index.md) pour l'architecture, les mesures de performance, les protocoles des clients et les tests.

[Télécharger zurg](https://zurg.debridmediamanager.com/fr/download.html) · [Sponsoriser](https://gatekeeper.debridmediamanager.com/) · [Obtenir de l'aide](../guides/remote-help.md)
