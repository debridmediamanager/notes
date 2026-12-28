# Ce que vous apporte un sponsoring {#what-a-sponsorship-gives-you}

Les DMM et rex sont gratuits. Les parrainages les maintiennent gratuits et financent l'hébergement et le développement, zurg compris. Cette page présente tous les avantages et indique où les configurer.

Devenez parrain sur [gatekeeper](https://gatekeeper.debridmediamanager.com/). Connectez-vous pour voir votre clé API DMM. **Open DMM with this key** la lie dans ce navigateur. Ajoutez la même clé dans les autres services qui la demandent. Gardez-la privée, car elle fonctionne comme un mot de passe.

Les avantages suivent le parrainage. Quand celui-ci se termine, DMM les arrête à la prochaine requête. Les plugins Jellyfin et Emby que vous avez déjà installés continuent de fonctionner, mais les nouveaux téléchargements et mises à jour s'arrêtent. Gatekeeper révoque l'accès à zurg et le rôle Discord lors de sa prochaine vérification. **Reset key** arrête l'ancienne clé partout à la fois.

## zurg

| Ce que vous obtenez | Où |
|---|---|
| Builds nocturnes avec tous les fournisseurs et Usenet, plus l'image Docker | [configuration de zurg](../zurg/setup/index.md) après avoir accepté l'invitation GitHub |
| Faire tourner l'application Android zurg+rex, un serveur Plex sur votre téléphone (accès sponsor zurg 2.0 ; l'application elle-même est un téléchargement gratuit) | [guide Android](../zurg/guides/android.md) après avoir accepté l'invitation GitHub |
| Le code source complet de zurg | Le dépôt privé sur GitHub |
| Chaque version nommée pour rex et Plex | `dmm_api_key` dans la [configuration de zurg](../zurg/reference/config.md) |
| Les détails média DMM sans lire le fichier au préalable, et les vérifications de langue avant l'ajout d'une version | Rien de plus que `dmm_api_key` |
| Les dossiers `__magic__` triés automatiquement une fois activés | [\_\_magic\_\_](../zurg/guides/magic.md) |
| Votre liste de souhaits DMM récupérée par zurg | [liste de souhaits DMM](../zurg/guides/dmm-wanted.md) |
| Les indexeurs Usenet et torrent de DMM interrogés lorsque vous n'en avez aucun à vous | `dmm_api_key` plus un fournisseur Usenet ou un compte debrid capable d'ajouter des torrents |
| Versions choisies selon la langue originale de chaque titre | `original` dans [langues audio et sous-titres](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) |
| Un film souhaité qu'aucun indexeur ne propose, diffusé depuis sa mise en ligne officielle sur YouTube | [Diffuser un film depuis YouTube](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

Les fonctionnalités `dmm_api_key` nécessitent un build nocturne de zurg. Le build public gratuit ne les inclut pas.

## DMM

| Ce que vous obtenez | Où |
|---|---|
| Une liste de souhaits que zurg récupère avec les nouveaux épisodes et les améliorations. Remplissez-la depuis DMM ou Kodi ou des listes Trakt, MDBList, TMDB et Simkl, ou une sauvegarde Radarr ou Sonarr | [Liste de souhaits DMM](../zurg/guides/dmm-wanted.md) |
| Les demandes de Seerr, Overseerr ou Jellyseerr arrivent dans votre liste de souhaits | [Seerr via DMM](../dmm/seerr.md) |
| Tout résultat Easynews envoyé à votre zurg en un clic | Les résultats Easynews sur une page film ou série de DMM |
| DMM comme indexeur Newznab pour Usenet | [Page Newznab](https://debridmediamanager.com/newznab) de DMM |
| DMM comme indexeur Torznab avec des flux en cache uniquement pour Real-Debrid, AllDebrid, Debrid-Link, TorBox, Premiumize et Offcloud | [Page Torznab](https://debridmediamanager.com/torznab) de DMM. TorBox, Premiumize et Offcloud demandent aussi leur clé de service liée |
| Sept plugins Jellyfin pour les bibliothèques debrid et Usenet, et six plugins Emby pour les bibliothèques debrid, sans rien monter | Les pages [Jellyfin](https://debridmediamanager.com/jellyfin) et [Emby](https://debridmediamanager.com/emby) de DMM |
| Dix autres flux par titre dans Stremio Cast et Kodi au lieu de cinq | DMM Settings pour Real-Debrid, TorBox et AllDebrid ; la page Cast de chaque fournisseur pour les autres |
| Les envois NZB passent en premier avec 2 To de Usenet par jour au lieu de 300 Go | L'onglet Usenet de DMM |
| La même priorité et le même quota pour Sonarr et Radarr | Votre clé API DMM après votre jeton Real-Debrid dans API Key, comme le montre la [page SABnzbd](https://debridmediamanager.com/sabnzbd) de DMM. Laissez Password vide |
| Trois envois de torrents vers Real-Debrid en même temps au lieu d'un | Les boutons d'envoi sur les résultats de recherche DMM et dans la bibliothèque |
| Add to DMM Wanted et un dossier Wanted dans Kodi | Associez Kodi sur la [page Kodi](https://debridmediamanager.com/kodi) de DMM |
| L'API DMM pour les noms de releases, les vérifications de cache, les détails des médias et les métadonnées | [Docs API](https://debridmediamanager.com/api-docs) |

## rex

rex est gratuit et ne nécessite aucun parrainage, y compris sur Android : [rex pour Android](../rex/android.md) fait tourner rex et ses addons sur un téléphone ou une box TV. Les sponsors reçoivent aussi zurg+rex (dans le tableau ci-dessus), qui connecte leur bibliothèque debrid et Usenet à rex sur l'appareil. Avec une clé, [rex-stremio](../rex/stremio.md) ajoute les flux debrid des torrents dont DMM possède déjà un probe, en quelques secondes au lieu de tester chacun d'eux. Collez-la dans le champ **DMM** de rex-stremio. Il partage ses probes de fichiers torrent avec DMM, sauf si vous désactivez cette option.

## Aide {#help}

| Ce que vous obtenez | Où |
|---|---|
| Une aide à distance gratuite pour zurg et rex dans votre propre terminal pendant que vous regardez | [Obtenir de l'aide](remote-help.md) |
| Le rôle Sponsor sur Discord | Connectez Discord sur gatekeeper |

## Gagnez-le sans payer {#earn-it-without-paying}

Remplis des demandes sur le [tableau des demandes](https://debridmediamanager.com/requests) de DMM. Toutes les 10 demandes te rapportent 7 jours d'avantages DMM (ceux mentionnés plus haut). Une seule réalisation par personne et par jour compte. Lie la clé d'un compte gatekeeper gratuit sur le tableau pour les récupérer.

Le temps gagné ouvre le tableau DMM ci-dessus. Il n'ouvre pas le nightly de zurg, le code source, le rôle Discord, l'aide à distance ou l'application Android. Ceux-là nécessitent un parrainage payant. Les fonctionnalités `dmm_api_key` nécessitent aussi un nightly.

Bloqué ? Demande sur le forum **dmm-support** sur [Discord](https://discord.com/invite/7u4YjMThXP).
