# Comparaison de zurg, Decypharr, NzbDav, AltMount et Warpbox {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## Que se passe-t-il quand un fichier cesse de se lire ? {#what-happens-when-a-file-stops-playing}

Un torrent peut continuer à apparaître dans un compte Real-Debrid alors que ses liens de fichiers ont cessé de fonctionner. zurg vérifie un lien d'échantillon avant de marquer les fichiers comme lisibles. Son worker de réparation peut rajouter une release. Lorsque la réparation est activée et qu'aucun des comptes qui contiennent un torrent ne parvient à le récupérer, zurg propose son hash aux autres comptes configurés et conserve une copie si l'un d'eux l'a déjà en cache. Un échec permanent donne aussi à la purge de la corbeille Plex de zurg une raison de supprimer l'entrée manquante de la bibliothèque sans attendre le délai de grâce habituel. [Guide Real-Debrid](providers/realdebrid.md) · [Réparation et récupération inter-comptes](internals/architecture.md#repair) · [Purge de la corbeille Plex](internals/plex-trash-sweep.md)

Un ajout sur Real-Debrid peut renvoyer `451 infringing_file` pour deux raisons différentes. zurg vérifie le nom de la release par rapport aux règles de nommage de fichiers connues du fournisseur. Son point de terminaison compatible qBittorrent peut refuser immédiatement une récupération correspondante afin que Sonarr ou Radarr puissent essayer une autre release. Une rafale d'ajouts sur le compte peut produire la même réponse pour un nom sans problème. Dans ce cas, zurg attend avant de réessayer. [Limites de Real-Debrid](providers/realdebrid.md#limits-worth-knowing)

| Serveur | À qui il convient |
|---|---|
| zurg nightly | Monte les fichiers de comptes debrid et d'Usenet ensemble. Utilisez le point de terminaison compatible qBittorrent pour les récupérations de torrents et le point de terminaison compatible SABnzbd pour les NZB. [Guides des fournisseurs](index.md#providers) |
| Decypharr | Gère debrid et Usenet dans une seule passerelle avec les API qBittorrent et SABnzbd pour les arrs. Son montage dispose de répertoires séparés pour les tâches torrent et NZB. [Decypharr](https://github.com/sirrobot01/decypharr) · [Disposition du montage](migrate/decypharr.md) |
| NzbDav | Parcourt les NZB via WebDAV et les soumet via une API compatible SABnzbd. Ses vérifications de santé peuvent déclencher le remplacement d'un contenu retiré d'un fournisseur de news. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Disposition du montage](migrate/nzbdav.md) |
| AltMount | Monte une bibliothèque Usenet sous forme de système de fichiers virtuel. Si vous l'utilisez déjà pour des packs de saisons ou des RAR stockés, comparez ses performances sur ces types d'archives dans le tableau ci-dessous. [AltMount](https://github.com/kipsilabs/altmount) · [Disposition du montage](migrate/altmount.md) |
| Warpbox | Expose une bibliothèque TorBox via WebDAV. Il met en cache les liens de téléchargement et met en file d'attente les requêtes API lorsqu'une analyse ouvre de nombreux fichiers. [Warpbox](https://github.com/mainlink0435/warpbox) |

Pour un compte TorBox, zurg budgète également les requêtes API et met en file d'attente les connexions excédentaires vers chaque hôte CDN. Ces limites couvrent des opérations différentes. Un `429` lors de la résolution d'un lien peut imposer d'attendre la période de refroidissement du compte. [Limites de TorBox](providers/torbox.md#limits-worth-knowing)

## Performances de lecture Usenet {#usenet-read-performance}

DMM a mesuré les builds du round 11 les 7 et 8 septembre 2026 sur quatre cœurs dédiés, avec dix connexions NNTP par cible. Le « cold open » mesure le temps nécessaire pour lire le premier mégaoctet. Ce sont les médianes publiées pour les cinq entrées servies par le plus de cibles. Decypharr en a servi quatre. Le tableau présente les quatre serveurs de cette comparaison qui ont participé au round. Le rapport inclut aussi InfiniDysk et un lecteur NNTP direct. Warpbox n'était pas inclus dans ce test. [Méthodes, builds et résultats du round 11](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| Build de septembre | Lecture séquentielle (MB/s) | Cold open (s) | Lecture RAR stocké (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (testé sous le nom NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg a enregistré la médiane de débit séquentiel la plus élevée et le cold open médian le plus court. AltMount était le plus rapide sur le RAR stocké. Pour l'entrée de fichier endommagé, le harnais a relu à chaque montage un fichier sain déjà présent dans le cache. Cette lecture à chaud entre dans le calcul des médianes publiées. Pour comparer avec des charges de travail proches de votre bibliothèque, utilisez les lignes de chaque release. [Corrections et résultats bruts](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## zurg public ou nightly sponsor ? {#public-zurg-or-sponsor-nightly}

La version publique v1.0.1 conserve la prise en charge du montage et de la réparation de zurg pour Real-Debrid. Choisissez la version nightly du sponsor si vous avez besoin d'autres fournisseurs debrid, d'Usenet direct, ou des interfaces qBittorrent et SABnzbd décrites plus haut. Pour les NZB protégés par mot de passe, la version nightly peut diffuser les fichiers non compressés contenus dans des archives RAR5 chiffrées, y compris celles dont les en-têtes sont chiffrés, à condition que le NZB contienne le mot de passe. Elle prend aussi en charge les ensembles 7z non compressés avec en-têtes chiffrés. Elle refuse le chiffrement RAR4 et les ensembles 7z dont seul le contenu est chiffré. [Notes de version publiques v1.0.1](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Guide Usenet](guides/usenet.md)
