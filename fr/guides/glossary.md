# Ce que fait chaque pièce {#what-each-piece-does}

Les noms ne disent pas à quoi chacun sert, donc voici une ligne pour chacun. Tout ce qui n'est pas marqué **For sponsors** est gratuit. Pour savoir lesquels vous faut, utilisez [Choisissez votre configuration](choose-your-setup.md).

## Les trois projets {#the-three-projects}

| Nom | Ce que ça fait |
|---|---|
| [DMM](https://debridmediamanager.com) (Debrid Media Manager) | Un site pour trouver des releases et les ajouter à ton compte debrid. Il cherche aussi sur Usenet et Easynews |
| [zurg](../zurg/index.md) | Tous les comptes debrid et Usenet réunis en une seule bibliothèque. Plex, Jellyfin et Emby la lisent comme un dossier, Infuse et Kodi via WebDAV, et rex y accède directement. Les versions actuelles sont réservées aux sponsors |
| [rex](../rex/index.md) | Un serveur média pour les applis Plex, sans fichiers à lui. zurg ou un addon lui indique ce qui existe. Gratuit pour un usage personnel |

## Regarder directement depuis DMM {#watching-straight-from-dmm}

Aucun serveur n'est nécessaire pour aucun de ces outils.

| Nom | Ce qu'il fait |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | Un addon Stremio qui lit les releases de votre compte debrid ou Easynews. Il fonctionne aussi dans Nuvio |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | Parcourez, recherchez et lisez les contenus de votre compte debrid ou Easynews directement dans Kodi |
| [DMM Mobile](https://debridmediamanager.com/mobile) | L'application de DMM : les films et séries de votre compte debrid, lus sur un téléphone, une tablette ou une TV Android, ou sur un iPhone ou un iPad via AltStore ou SideStore |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | Un bouton dans DMM qui ouvre un fichier dans votre propre lecteur, comme VLC ou Infuse |

## Alimenter rex {#feeding-rex}

| Nom | Ce que ça fait |
|---|---|
| [rex-stremio](../rex/stremio.md) | Transforme vos addons Stremio en bibliothèques rex, pour qu'ils se lisent dans les applis Plex |
| [rex addons](../rex/addons.md) | Petits programmes qui donnent à rex quelque chose à lire : vidéos personnelles, musique, IPTV, ou tout ce que vous écrivez |
| [rex-live-sports](../rex/live-tv.md) | Un addon rex qui met des chaînes de sport en direct et un guide dans la Live TV des applis Plex |
| [rex-direct](../rex/any-source.md#rex-direct) | Donne à votre rex sa propre adresse sécurisée, pour que les applis Plex y accèdent depuis l'extérieur de chez vous |
| [rex pour Android](../rex/android.md) | rex et ses addons sur un téléphone ou une box TV Android, sans ordinateur |
| [zurg+rex for Android](../zurg/guides/android.md) | Un serveur Plex sur votre téléphone : zurg et rex ensemble sur un seul appareil Android, avec votre bibliothèque debrid et Usenet. Réservé aux sponsors |

## Dans Jellyfin et Emby {#inside-jellyfin-and-emby}

| Nom | Ce que ça fait |
|---|---|
| [Plugins debrid](https://debridmediamanager.com/jellyfin) (RD zurg, AD zurg, TB zurg, PM zurg, OC zurg, DL zurg) | Un plugin par fournisseur debrid : Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud et Debrid-Link. Ta bibliothèque debrid apparaît dans Jellyfin ou [Emby](https://debridmediamanager.com/emby) sans appli zurg ni montage. Pour les sponsors |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | Un plugin Jellyfin qui diffuse les NZB via ton propre compte Usenet. Pour les sponsors |

## Ajouter des titres pour vous {#adding-titles-for-you}

| Nom | Ce qu'il fait |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | Le récupérateur de zurg : il prend les titres de votre watchlist Plex, de votre liste de souhaits ou de Seerr, les trouve via le Torznab et le Newznab de DMM, et suit chacun jusqu'à son arrivée. Pour les sponsors |
| [Wanted](../zurg/guides/dmm-wanted.md) | Appuyez sur **Want** dans DMM et votre zurg le récupère, nouveaux épisodes inclus. Pour les sponsors |
| [Seerr via DMM](../dmm/seerr.md) | Les demandes de la famille dans Seerr vont dans votre liste de souhaits. Pour les sponsors |
| [Torznab](https://debridmediamanager.com/torznab) et [Newznab](https://debridmediamanager.com/newznab) | DMM comme indexeur pour Sonarr, Radarr et Prowlarr. Pour les sponsors |
| zurg comme client de téléchargement | zurg répond à Sonarr et Radarr comme qBittorrent pour les [torrents](../zurg/guides/sonarr-radarr-torrents.md) et comme SABnzbd pour l'[Usenet](../zurg/guides/sonarr-radarr.md), donc vous n'avez besoin d'aucun des deux. Pour les sponsors |
| [Addon Stremio de zurg](../zurg/guides/stremio.md) | Cherche sur Usenet quand vous appuyez sur lecture dans Stremio et le diffuse via zurg. Pour les sponsors |
| [`__magic__`](../zurg/guides/magic.md) | Un dossier zurg que vous organisez vous-même, ou que Sonarr et Radarr organisent pour vous. Pour les sponsors |

## Le reste de DMM {#the-rest-of-dmm}

| Nom | Ce que ça fait |
|---|---|
| [Onglet Usenet](usenet-for-beginners.md#where-dmm-fits) | Envoie une release Usenet vers ta bibliothèque Real-Debrid, sans compte Usenet. Les sponsors passent en premier et ont un quota quotidien plus élevé |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | Un bouton sur les releases présentes sur ton TorBox mais pas sur ton Real-Debrid : il envoie la release de TorBox vers Real-Debrid. Connecte-toi aux deux pour le voir |
| [Tableau des demandes](https://debridmediamanager.com/requests) | Demande une release que Real-Debrid n'a pas. Un autre utilisateur de DMM la déplace dans ta bibliothèque. Honore 10 demandes et tu obtiens 7 jours des avantages sponsor de DMM |
| [Listes de hash](https://debridmediamanager.com/hashlists) | Partage une liste de releases pour que d'autres puissent les ajouter à leurs propres comptes |
| Extension de navigateur | Ajoute des boutons DMM sur les sites de films et de séries, et à côté des liens magnet. Pour [Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/) et [Safari](../dmm/safari.md) |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | Le site des sponsors. Deviens sponsor là-bas, lie ton engagement Patreon ou GitHub Sponsors et récupère ta clé API DMM. [Ce que donne un sponsoring](sponsorship.md) |

## Les mots que vous verrez dans les guides {#words-youll-see-in-the-guides}

| Mot | Ce que ça veut dire |
|---|---|
| Release | Une copie d'un film, d'un épisode ou d'une saison, telle qu'elle a été publiée par quelqu'un. Un titre en a en général plusieurs, en différentes qualités |
| Debrid provider | Un service payant qui télécharge les torrents à ta place et te permet de les streamer : Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud, Debrid-Link |
| Cached | Le provider a déjà la release, donc elle se lance tout de suite |
| Usenet | Un autre endroit où trouver des releases. Utilise ton propre compte Usenet, laisse TorBox Pro ou Easynews s'en charger, ou demande à DMM d'envoyer un résultat à Real-Debrid |
| Easynews | Un service Usenet payant avec sa propre recherche, qui lit les fichiers directement sur le web |
| NZB | Un petit fichier qui indique où se trouve une release Usenet, comme un fichier torrent le fait pour les torrents |
| News server | Le serveur où sont stockés les posts Usenet. Un provider Usenet te vend un identifiant pour y accéder, et zurg lit les releases à partir de là |
| Indexer | Un site de recherche de releases. Sonarr et Radarr s'en servent pour trouver des choses |
| Sonarr, Radarr et Prowlarr | Des applis qui récupèrent des titres à ta place : Sonarr pour les séries, Radarr pour les films. Prowlarr regroupe leurs indexers à un seul endroit |
| Seerr | Un site de demandes pour la famille et les amis. Overseerr et Jellyseerr fonctionnent de la même façon |
| Stremio, Nuvio et Kodi | Des applis lecteurs multimédias. Les addons leur fournissent des choses à lire. Nuvio accepte les addons Stremio |
| DMM API key | Une clé de sponsor donnée par gatekeeper. Colle-la là où un guide le demande, et garde-la privée comme un mot de passe |
| Nightly | La build la plus récente de zurg ou de rex, générée chaque nuit. Les nightlies de zurg sont réservées aux sponsors |
| WebDAV | Une façon de partager des fichiers sur le web. Infuse, Kodi et beaucoup de lecteurs TV peuvent s'y connecter |
| Mount | Fait apparaître le dossier de zurg comme un disque local, pour que Plex, Jellyfin ou Emby puissent le scanner |
| rclone | L'outil que zurg utilise pour créer le mount. L'installation de zurg le récupère pour toi |
| `.strm` | Un petit fichier qui contient un lien à la place de la vidéo, pour des lecteurs comme Kodi |
| Source | Tout ce qui indique à rex ce qu'il possède et qui sert les fichiers : zurg, rex-stremio ou un addon |
| Claim | Associer rex à un compte Plex, pour qu'il affiche les titres et les affiches et que les applis Plex puissent le trouver |
| Plex Media Server vs Plex apps | Le serveur contient ta bibliothèque. Les applis sur ta TV et ton téléphone la lisent. rex remplace le serveur, pas les applis |

## Comment les pièces s'articulent {#how-the-pieces-connect}

1. **Trouver :** DMM recherche des torrents et du Usenet. Vous ajoutez une release vous-même, ou Wanted, Seerr, Sonarr et Radarr l'ajoutent pour vous.
2. **Stocker :** la release reste dans votre compte debrid ou chez votre fournisseur Usenet. Rien n'est téléchargé sur votre machine.
3. **Lire sans serveur :** DMM Cast, l'addon Kodi, DMM Mobile et DMM Watch la lisent directement depuis là.
4. **Ou créer une bibliothèque :** zurg transforme tout ce qui se trouve dans vos comptes en une seule bibliothèque. Plex, Jellyfin et Emby la lisent comme un dossier, et rex l'affiche dans toutes les applications Plex.
