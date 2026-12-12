# guides zurg {#guides}

Nouveau sur zurg ? [Installez-le sur votre hôte](../setup/index.md) et [ajoutez un fournisseur](../providers/index.md) d'abord.

## Configurer la bibliothèque {#set-up-the-library}

- [Monter Real-Debrid comme un lecteur](mount-real-debrid.md)
- [Connecter votre compte Usenet et ajouter des NZB](usenet.md)
- [Lancer zurg, Plex et rex avec Docker Compose](docker-compose.md)
- [Lancer zurg+rex sur Android et Google TV](android.md)

## Connecter un lecteur {#connect-a-player}

- **Plex** — [Real-Debrid dans Plex](../../guides/real-debrid-plex.md), [Usenet dans Plex](usenet-plex.md), [Paramètres de Plex et analyses](plex.md) ou [rex avec zurg](../../rex/with-zurg.md)
- **Jellyfin et Emby** — [TorBox dans Jellyfin](torbox-jellyfin.md), [Usenet dans Jellyfin](usenet-jellyfin.md), [Paramètres de Jellyfin](jellyfin.md) ou [Rapports d'analyse de bibliothèque Jellyfin et Emby](library-scan-report.md)
- **Stremio** — [Rechercher sur Usenet avec l'addon zurg](stremio.md)

## Automatiser les recherches et les imports {#automation}

- **Recherche Sonarr et Radarr.** Configurez zurg comme client de téléchargement pour les [torrents](sonarr-radarr-torrents.md) ou [Usenet](sonarr-radarr.md). [Ajoutez DMM comme indexeur](../../dmm/sonarr-radarr-indexer.md) ou [suivez une liste](import-lists.md).
- **Recherches zurg.** [Laissez zurg trouver les releases](sonarr-radarr-fetch.md) pour les titres que vous suivez dans Sonarr et Radarr.
- [Configurer Whisparr](whisparr.md)
- [Dépanner un import Sonarr bloqué](../../guides/sonarr-stuck-importing.md)

## Suivre les listes de suivi et les demandes {#follow-watchlists-and-requests}

- [Récupérer votre liste de souhaits DMM](dmm-wanted.md)
- [Connecter votre liste de suivi Plex](plex-watchlist.md)
- [Utiliser vos propres indexeurs pour les listes de suivi et Seerr](acquisition.md) ou [envoyer les demandes Seerr vers DMM](../../dmm/seerr.md)

## Organiser les fichiers et les sous-titres {#organize-files-and-subtitles}

- [Organiser les fichiers dans `__magic__`](magic.md)
- [Renommer une version ou un fichier](renaming.md)
- [Exporter et importer les bibliothèques locales](local-libraries.md)
- [Ajouter des sous-titres avec Bazarr](subtitles.md)
