# Quel indexeur dois-je utiliser dans Sonarr et Radarr pour le debrid ? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Utilisez le **flux Torznab de DMM** avec **zurg** comme client de téléchargement. Ce flux liste les versions que votre service debrid a déjà en cache. Sonarr ou Radarr en récupère une et zurg la place dans votre compte debrid. L'épisode ou le film est importé quelques secondes plus tard. Rien ne se télécharge, et une récupération n'attend jamais un torrent sans seeders. Pour Usenet, le flux **Newznab** de DMM fait le même travail. Les deux flux sont réservés aux [sponsors de DMM](../guides/sponsorship.md) et demandent votre clé API DMM.

## Quel flux ? {#which-feed}

Chaque flux est une URL. Mettez celle de votre service dans Sonarr, Radarr ou Prowlarr :

| Votre service | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Les flux Real-Debrid, AllDebrid et Debrid-Link viennent des propres archives de DMM. Pour TorBox, Premiumize et Offcloud, il faut d'abord lier votre clé de ce service : sur la [page Torznab](https://debridmediamanager.com/torznab) de DMM, utilisez **Link a provider key**.

Chaque release en cache affiche **100 seeders**. Retirez `/cached` de l'URL pour obtenir toutes les releases connues de DMM, celles en cache en premier. Une release qui n'est pas en cache doit alors être téléchargée sur votre service debrid avant de pouvoir être lue. La [page Torznab](https://debridmediamanager.com/torznab) de DMM liste d'autres combinaisons.

## Ce dont vous avez besoin {#what-you-need}

- **Un parrainage.** Devenez parrain sur [gatekeeper](https://gatekeeper.debridmediamanager.com/). Cela vous donne votre clé API DMM. La même clé de 64 caractères fonctionne pour Torznab et Newznab.
- **zurg comme client de téléchargement.** zurg répond à Sonarr et Radarr comme un qBittorrent pour les torrents et comme un SABnzbd pour Usenet. Les deux sont dans les builds nightly de zurg, qui sont accessibles avec le même parrainage.

## Ajouter le flux à Sonarr ou Radarr {#add-the-feed-to-sonarr-or-radarr}

1. Dans Sonarr ou Radarr, ouvrez **Settings**, puis **Indexers**, et appuyez sur **+**.
2. Choisissez **Torznab**.
3. Remplissez :
   - **Name** : `DMM`
   - **URL** : le flux de votre service depuis le tableau ci-dessus
   - **API Path** : `/api`
   - **API Key** : votre clé API DMM
4. Appuyez sur **Test**. Une coche verte signifie que DMM a répondu. Appuyez sur **Save**.

Pour Usenet, choisissez **Newznab** à l'étape 2 et utilisez `https://debridmediamanager.com/api/newznab` comme URL. Le reste est identique.

**Vous utilisez Prowlarr à la place ?** Ouvrez **Indexers**, appuyez sur **Add Indexer** et choisissez **Generic Torznab**. Remplissez **Url**, **API Path** et **API Key** de la même façon, appuyez sur **Test** puis enregistrez. Prowlarr transmet ensuite le flux à Sonarr et Radarr lui-même.

## Ajouter zurg comme client de téléchargement {#add-zurg-as-the-download-client}

L'indexeur trouve les releases. zurg les place dans ton compte debrid et permet à Sonarr et Radarr de les importer sans rien copier.

- Torrents : [Sonarr et Radarr avec des torrents](../zurg/guides/sonarr-radarr-torrents.md). zurg répond comme un qBittorrent.
- Usenet : [Sonarr et Radarr pour Usenet](../zurg/guides/sonarr-radarr.md). zurg répond comme un SABnzbd.

Une fois les deux configurés, une release récupérée depuis le flux Real-Debrid était dans la bibliothèque de Radarr 10 secondes après son envoi.

## Quand quelque chose ne va pas {#when-something-is-wrong}

| Ce que vous voyez | Quoi faire |
|---|---|
| **Test** affiche `Invalid API Key` | La clé API de DMM est fausse ou incomplète. Copiez-la à nouveau depuis la [page Torznab](https://debridmediamanager.com/torznab) de DMM ou depuis [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM refuse aussi une clé dont le parrainage a expiré. Renouvelez-le sur gatekeeper. |
| `Invalid API Key` sur le flux TorBox, Premiumize ou Offcloud, alors que la clé fonctionne avec les autres | Votre clé pour ce service n'est pas liée. DMM répond `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Liez-la sous **Link a provider key** sur la [page Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | L'URL se termine par `/api`. Sonarr et Radarr ajoutent eux-mêmes le **API Path**. Retirez `/api` de l'URL. |
| Une recherche ne trouve rien | DMM n'a pas encore de version en cache de ce titre sur votre service. Essayez l'URL sans `/cached`, ou cherchez le titre sur [DMM](https://debridmediamanager.com). |
| Les envois échouent ou ne s'importent jamais | Cela vient du client de téléchargement. Voir le dépannage sur [Sonarr et Radarr avec les torrents](../zurg/guides/sonarr-radarr-torrents.md). |

Toujours bloqué ? Posez la question dans le forum **dmm-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../guides/remote-help.md) indique quoi inclure.

## Questions

### Ai-je besoin de Prowlarr ? {#do-i-need-prowlarr}

Non. Ajoutez le flux directement dans Sonarr et Radarr. Prowlarr vous évite seulement de le saisir deux fois.

### Ai-je besoin d'autres indexeurs ? {#do-i-need-other-indexers}

Pas pour commencer. Plus tard, vous pourrez ajouter vos propres indexeurs de torrents à côté de DMM. Une release venant d'eux passe par zurg exactement de la même façon.

### Seerr fonctionne-t-il avec ça ? {#does-seerr-work-with-this}

Oui. Seerr, Overseerr et Jellyseerr peuvent aussi utiliser DMM à la place de Sonarr et Radarr. Voir [Seerr via DMM](seerr.md).

### Existe-t-il un indexeur gratuit fourni par DMM ? {#is-there-a-free-indexer-from-dmm}

Les flux sont un avantage réservé aux sponsors. Sans cela, faites vos recherches directement sur [DMM](https://debridmediamanager.com) et ajoutez les versions à votre compte debrid depuis là. Avec Real-Debrid, la version publique gratuite de zurg [les monte ensuite comme un lecteur](../zurg/guides/mount-real-debrid.md) pour Plex.
