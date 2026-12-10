# zurg

zurg réunit vos comptes debrid et votre bibliothèque Usenet dans un seul dossier virtuel. Il ne stocke aucune vidéo en local. Rien n'est téléchargé tant qu'un lecteur ne le demande pas. Un remux de 60 Go n'occupe donc pas 60 Go d'espace disque en local.

Quatre vues de la même bibliothèque :

| Point de terminaison | Pour |
|---|---|
| `/dav/` | WebDAV, ce que rclone monte |
| `/http/` | Navigateur de répertoires HTML |
| `/infuse/` | Variante WebDAV adaptée aux particularités d'Infuse |
| `/strm/` | URLs signées dans des fichiers `.strm`, pour les lecteurs qui veulent une URL plutôt qu'un montage |

[Comparez zurg avec Decypharr, NzbDav, AltMount et Warpbox](compare.md) pour la réparation, les performances de lecture Usenet et la prise en charge des fournisseurs.

## Configuration {#setup}

[Choisissez votre configuration](../guides/choose-your-setup.md) compare la lecture, les fournisseurs et l'acquisition. Une fois votre parcours choisi, installez zurg sur votre hôte.

- [Linux](setup/linux.md) — FUSE 3 et démarrage automatique avec systemd
- [Docker](setup/docker.md) — un hôte Linux avec un montage visible depuis l'hôte
- [macOS](setup/macos.md) — macFUSE et démarrage automatique avec launchd
- [Windows](setup/windows.md) — WinFsp et une tâche avec lettre de lecteur

## Fournisseurs {#providers}

Pointez zurg vers un compte. Chaque page explique l'identifiant et l'entrée `config.yml`. Les exemples utilisent Docker. Une installation binaire utilise la même entrée de configuration. Consultez [Installation](setup/index.md) pour les commandes.

| Page | Ce qui la distingue |
|---|---|
| [Real-Debrid](providers/realdebrid.md) | Sélection par fichier, `__downloads__`, choix de l'hôte CDN, un jeton `.strm` distinct |
| [TorBox](providers/torbox.md) | Une requête par rafraîchissement de la bibliothèque, et un plafond de slots actifs plutôt qu'un plafond de bande passante |
| [AllDebrid](providers/alldebrid.md) | Les listes de fichiers arrivent depuis leur propre endpoint, donc un premier scan se remplit progressivement |
| [Premiumize](providers/premiumize.md) | Les transferts terminés plus les fichiers restés dans le cloud, avec leurs dossiers intacts |
| [Debrid-Link](providers/debridlink.md) | La liste du seedbox contient tous les fichiers, et il n'y a pas de vérification de cache |
| [Offcloud](providers/offcloud.md) | Tailles vérifiées auprès du serveur de livraison, chemins de dossiers issus des métadonnées en cache |
| [Usenet](providers/usenet.md) | Le type `nzb` comme entrée de fournisseur. Pas de jeton, mais un dossier de surveillance à la place |
| [Limites de TorBox](providers/torbox-limits.md) | Les chiffres mesurés derrière le throttling de TorBox, et la façon dont zurg s'y adapte |
| [Serveur de news TorBox](providers/torbox-news-server.md) · [Serveur de news ElfHosted](providers/elfhosted-news-server.md) | Ce que sont les comptes Usenet fournis, côté réseau |

[La page commune](providers/index.md) présente les trois façons d'ajouter un compte dans Docker, ainsi que les règles appliquées par le chargeur de configuration.

## Guides

Travailler avec la bibliothèque.

- [Usenet](guides/usenet.md) — le backend `nzb` de bout en bout : comptes news, NZB, le montage, Plex
- [Sonarr et Radarr pour Usenet](guides/sonarr-radarr.md) — les \*arrs cherchent et zurg répond comme un SABnzbd, donc les imports ne sont qu'un renommage et pas un téléchargement
- [Sonarr et Radarr pour les torrents](guides/sonarr-radarr-torrents.md) — la même chose, avec zurg qui répond comme un qBittorrent ; Prowlarr aussi
- [zurg cherche pour Sonarr et Radarr](guides/sonarr-radarr-fetch.md). Radarr et Sonarr gardent la liste, et zurg trouve et place la release. Ni indexeurs ni client de téléchargement dans aucun des deux.
- [`__magic__`](guides/magic.md) — le seul dossier dont la disposition est enregistrée, donc à toi de l'organiser, avec ta bibliothèque classée par titre pour Kodi et Plex
- [Renommage](guides/renaming.md) — renomme une release ou un fichier n'importe où dans la bibliothèque. Un déplacement est refusé et la page explique pourquoi
- [Plex](guides/plex.md) — ce que zurg fait avec un token Plex, et ce qu'il ne fait volontairement pas
- [Jellyfin](guides/jellyfin.md) — la même chose, pour Jellyfin
- [rex avec zurg](../rex/with-zurg.md) — un serveur média pour les apps Plex qui ne possède aucun fichier, alimenté par zurg depuis ton compte debrid. Plus d'infos dans [rex](../rex/index.md)
- [L'addon Stremio](guides/stremio.md) — Stremio cherche dans tes propres indexeurs et lit directement depuis le backend Usenet
- [Watchlist et Seerr](guides/acquisition.md) récupèrent ce que tu demandes via tes propres indexeurs
- [La watchlist Plex](guides/plex-watchlist.md) est le côté Plex de tout ça
- [La wanted list de DMM](guides/dmm-wanted.md) récupère ce sur quoi tu cliques Want dans DMM, sans rien d'autre à configurer
- [Bibliothèques locales](guides/local-libraries.md) lit une liste partagée de releases via ton propre compte
- [Android et Google TV](guides/android.md) fait tourner toute la bibliothèque sur un téléphone ou une box TV

## Migration {#migrating}

Déplacez une bibliothèque existante vers zurg sans la retélécharger ni relancer un scan.

- [Depuis AltMount](migrate/altmount.md)
- [Depuis decypharr](migrate/decypharr.md)
- [Depuis InfiniDysk](migrate/infinidysk.md)
- [Depuis nzbdav](migrate/nzbdav.md)
- [Depuis streamnzb](migrate/streamnzb.md)

## Référence {#reference}

- [Configuration](reference/config.md) — chaque option de `config.yml`
- [Ligne de commande](reference/cli.md) liste chaque commande et chaque option que le binaire accepte
- [Identité sortante](reference/outbound-identity.md) explique ce que zurg indique aux services qu'il appelle à son sujet
- [Serveur MCP](reference/mcp.md) permet à un agent IA de piloter zurg via le Model Context Protocol
- [Tags](reference/tags.md) — ce qui est appliqué à un torrent, et pourquoi
- [Journal des modifications](reference/changelog.md) — ce qui a changé, et quand

## Fonctionnement interne {#internals}

Comment zurg est construit, ce qu'on a mesuré et les notes de conception derrière les parties délicates.

- [Architecture](internals/architecture.md) — la forme générale et les invariants faciles à casser
- [Base Debrid](internals/debrid-baseline.md) — ce que coûte zurg et sa rapidité sur RD, AD et TorBox
- [Cycle de vie d'un torrent](internals/torrent-lifecycle.md) — ce que chaque compte indique réellement pendant un téléchargement, mesuré en direct
- [Contrat du client SABnzbd](internals/sabnzbd-client-contract.md) — les formats exacts attendus par Sonarr et Radarr
- [Nettoyage de la corbeille Plex](internals/plex-trash-sweep.md) · [Régression du délai d'expiration du flux](internals/stream-timeout-regression.md) · [Interface de configuration des répertoires](internals/uiux.md)
- [Tests E2E](internals/e2e-test.md) · [Notes sur l'API Real-Debrid](internals/realdebrid-behavior.md)
- [Contrat du client qBittorrent](internals/qbittorrent-client-contract.md) · [Caches persistants](internals/persistent-caches.md)
- [Nommage](internals/naming.md) · [Refus de rclone move](internals/rclone-move-refusal.md)

---

zurg est distribué aux sponsors : [GitHub Releases](https://github.com/debridmediamanager/zurg/releases)
· [Sponsor](https://gatekeeper.debridmediamanager.com/) · [Discord](https://discord.com/invite/7u4YjMThXP)
