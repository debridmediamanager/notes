# Guides par tâche {#guides}

[Lecteurs](#players) · [Automatisation](#automation) · [Migration](#migration) · [Aide](#help)

## Pour commencer {#general}

- [Choisir votre configuration](choose-your-setup.md) selon votre lecteur et vos comptes
- [Ce que fait chaque élément](glossary.md), expliqué simplement
- [Usenet pour les débutants](usenet-for-beginners.md) explique les fournisseurs, les indexeurs et les NZB
- [Trouver votre jeton API Real-Debrid](real-debrid-api-token.md) et résoudre les erreurs de connexion
- [Vérifier ce que comprend le parrainage](sponsorship.md)

## Trouver et partager des versions avec DMM {#dmm}

- [Se connecter, rechercher et ajouter une version](../dmm/index.md)
- [Utiliser TorBox dans DMM](../dmm/torbox.md)
- [Partager ou importer des listes de hashs](../dmm/hashlists.md)
- [Utiliser DMM Mobile sur Android et Fire TV](../dmm/android.md)
- [Ajouter les boutons DMM à Safari](../dmm/safari.md)

## Configurer une bibliothèque avec zurg {#zurg}

- [Installer zurg](../zurg/setup/index.md) sur [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) ou [Windows](../zurg/setup/windows.md)
- [Ajouter un fournisseur](../zurg/providers/index.md) ou [configurer Usenet](../zurg/guides/usenet.md)
- [Monter Real-Debrid comme un lecteur](../zurg/guides/mount-real-debrid.md)
- [Lancer zurg, Plex Media Server et rex avec Docker Compose](../zurg/guides/docker-compose.md)
- [Utiliser un Raspberry Pi comme hôte et un NVIDIA Shield comme lecteur](raspberry-pi-shield.md)

## Regarder dans votre lecteur {#players}

### Plex

- **Avec Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) ou [Réglages et analyses de Plex](../zurg/guides/plex.md)
- **Avec rex** — [Regardez votre bibliothèque debrid dans l'application Plex sur votre TV](../rex/debrid-plex-tv.md)

### Jellyfin et Emby {#jellyfin-and-emby}

- [TorBox dans Jellyfin](../zurg/guides/torbox-jellyfin.md) ou [Usenet dans Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Paramètres de Jellyfin](../zurg/guides/jellyfin.md) et [Rapports de scan Jellyfin et Emby](../zurg/guides/library-scan-report.md)

### Stremio

- [Caster une version depuis DMM](../dmm/stremio.md) ou [utiliser DMM Cast avec Debridio](debridio-to-dmm-cast.md)
- [Rechercher sur Usenet avec l’addon Stremio de zurg](../zurg/guides/stremio.md)

## Utiliser rex pour les applis Plex {#rex}

- [Lisez la FAQ de rex](../rex/faq.md) avant l'installation
- [Découvrez les addons communautaires pour l'IPTV, les médias locaux et les vidéos web](../rex/community-addons.md)
- Connectez [votre propre application](../rex/any-source.md), des [addons Stremio](../rex/stremio.md) ou [zurg](../rex/with-zurg.md)
- Lancez [rex pour Android](../rex/android.md) ou [zurg+rex pour Android et Google TV](../zurg/guides/android.md)
- Ajoutez de la [TV en direct](../rex/live-tv.md) ou de la [musique](../rex/music.md)
- [Partagez rex](../rex/sharing.md) ou [laissez les applications télécharger directement depuis votre fournisseur](../rex/direct-download.md)

## Automatiser les recherches et les demandes {#automation}

### Indexeurs et clients de téléchargement {#indexers-and-download-clients}

- [Ajouter DMM comme indexeur](../dmm/sonarr-radarr-indexer.md), [filtrer les résultats en cache dans Prowlarr](../dmm/prowlarr.md) ou [comparer les flux Torznab](../dmm/torznab-comparison.md)
- Utilisez zurg comme client de téléchargement pour les [torrents](../zurg/guides/sonarr-radarr-torrents.md) ou [Usenet](../zurg/guides/sonarr-radarr.md)
- [Laissez zurg chercher pour Sonarr et Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Suivre des listes dans Sonarr et Radarr](../zurg/guides/import-lists.md)
- [Configurer Whisparr](../zurg/guides/whisparr.md)

### Listes de suivi et demandes {#watchlists-and-requests}

- [Utiliser la liste de souhaits DMM](../zurg/guides/dmm-wanted.md) ou [envoyer les requêtes Seerr vers DMM](../dmm/seerr.md)
- [Connecter votre liste de suivi Plex](../zurg/guides/plex-watchlist.md) ou [utiliser vos propres indexeurs avec Seerr et zurg](../zurg/guides/acquisition.md)

## Organiser votre bibliothèque {#organize-your-library}

- [Ranger les fichiers dans `__magic__`](../zurg/guides/magic.md) ou [renommer les fichiers et les releases](../zurg/guides/renaming.md)
- [Exporter et importer les bibliothèques debrid locales](../zurg/guides/local-libraries.md)
- [Ajouter des sous-titres avec Bazarr](../zurg/guides/subtitles.md) ou [créer des collections avec Kometa et rex](../rex/kometa.md)

## Comparer les outils et migrer une bibliothèque {#migration}

- [Comparer zurg avec d'autres serveurs](../zurg/compare.md) ou [comparer les alternatives à NZBDav pour Plex](nzbdav-alternatives.md)
- [Passer de plex_debrid](plex-debrid-migration.md)
- [Préparez votre migration vers zurg](../zurg/migrate/index.md) avant de passer depuis [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) ou [streamnzb](../zurg/migrate/streamnzb.md)
- [Passer de Plex à rex](../rex/from-plex.md) et [récupérer votre historique de visionnage](../rex/import-watched.md)

## Créer un addon rex {#build-a-rex-addon}

- [Découvrir le fonctionnement des addons](../rex/addons.md)
- Suivre un tutoriel pour les [vidéos personnelles](../rex/addon-home-videos.md), la [musique](../rex/addon-music.md) ou l'[IPTV](../rex/addon-iptv.md)
- [Ajouter des sous-titres, des chapitres et des listes de lecture](../rex/addon-more.md)

## Dépannage et aide {#help}

- [Stremio affiche « Torrent is being downloaded to debrid »](torrent-being-downloaded-to-debrid.md)
- [Sonarr affiche « Downloaded - Waiting to Import »](sonarr-stuck-importing.md)
- [Obtenir de l'aide pour DMM, zurg ou rex](remote-help.md)
