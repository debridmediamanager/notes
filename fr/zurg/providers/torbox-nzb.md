# TorBox hébergé Usenet {#torbox-hosted-usenet}

`type: torbox_nzb`

Avec un forfait TorBox Pro, TorBox s'occupe de la partie Usenet à votre place. zurg envoie les fichiers `.nzb` présents dans son répertoire de surveillance vers votre compte TorBox. TorBox récupère chaque version, la répare et la sert comme n'importe quel téléchargement TorBox. zurg affiche dans le montage ce que TorBox a récupéré, à côté du reste. Il n'y a pas de compte de serveur de news et aucun article Usenet n'est décodé sur votre machine.

Ce n'est pas le [serveur de news de TorBox](torbox-news-server.md). Il s'agit d'un identifiant pour le backend `nzb`, qui lit lui-même les articles et qui est décrit sur la page [Usenet](usenet.md). Ce n'est pas non plus une entrée `torbox`. Celle-ci liste vos torrents, et la page [TorBox](torbox.md) la couvre.

## Ce dont vous avez besoin {#what-you-need}

- **Un forfait TorBox Pro.** Un forfait inférieur ne prend pas en charge les NZB.
- **Ta clé d'API TorBox** depuis [torbox.app/settings](https://torbox.app/settings).
  C'est la même clé qu'utilise une entrée `torbox`.
- **Une version nightly récente de zurg.** Les nightlies nécessitent un parrainage actif.
- **Un hôte normal.** zurg+rex Android, un serveur Plex sur ton téléphone, n'a pas de backend `torbox_nzb`. Sur un appareil Android, lis les NZB hébergés sur TorBox via TorBox Cast de DMM ou via l'addon Kodi à la place.

## La configurer {#configure-it}

L'entrée prend un `token` ; il n'y a pas de bloc `nntp`. `watchlist` ne peut pas être défini dessus, car un compte NZB ne peut pas ajouter de torrents.

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

Sur une installation fraîche du conteneur, enregistrez d'abord votre clé dans `~/zurg/secrets/torbox`, puis lancez la configuration pour qu'elle la lise.

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

Sur une installation qui a déjà un `config.yml`, vous pouvez aussi utiliser **Add provider** dans le tableau de bord à l'adresse `http://localhost:9999/config/` et choisir `torbox_nzb`. Redémarrez zurg dans les deux cas.

```bash
docker compose restart zurg
```

## Comment les NZB arrivent {#how-nzbs-get-in}

Tout ce qui arrive dans une entrée `nzb` passe de la même façon par ici. L'action TorBox de DMM est la seule voie qui contourne zurg.

- **Le dossier de surveillance.** Dépose un fichier dans `nzbs/`, à côté de la configuration (`~/zurg/nzbs/` sur l'hôte, `/config/nzbs/` dans le conteneur). zurg l'envoie à TorBox.
- **Sonarr et Radarr** via le point de terminaison compatible SABnzbd de zurg. Voir [Sonarr et Radarr pour Usenet](../guides/sonarr-radarr.md).
- **Acquisition.** Les indexeurs Newznab, DMM Wanted et les listes de suivi y envoient leurs éléments. Voir [Acquisition](../guides/acquisition.md).
- **L'action TorBox de DMM** sur un résultat Usenet envoie le NZB directement à TorBox. La release apparaît aussi dans zurg, mais zurg ne garde aucun NZB pour elle. Le bouton de réparation ne peut donc pas la récupérer à nouveau une fois que TorBox l'a supprimée.

Si TorBox ne peut pas récupérer un post, il est signalé à Sonarr ou Radarr comme un téléchargement échoué. Le client met alors la release sur liste noire et relance la recherche.

## Ce qui diffère de `nzb` {#what-differs-from-nzb}

- **Aucun compte Usenet.** Il n'y a pas de quota de connexion à dimensionner ni de rétention des fournisseurs à évaluer. Le spool de TorBox décide à partir de quoi un post peut être récupéré.
- **Aucun article n'est décodé ici.** TorBox récupère la release complète. La récupération d'articles, la réparation PAR2, le cache d'articles et les vérifications d'articles ne s'appliquent pas ; le cache disque des archives décodées, lui, s'applique toujours. Un téléchargement est vérifié selon que TorBox l'a bien récupéré.
- **Un cache de 30 jours.** Une release déjà récupérée sur TorBox par quelqu'un d'autre est prête immédiatement. TorBox supprime une release 30 jours après l'avoir mise en cache. Le bouton de réparation du tableau de bord la récupère à nouveau en renvoyant son NZB, donc gardez les fichiers dans `nzbs/`. zurg ne renvoie jamais un post de lui-même, car TorBox considère les téléchargements répétés sans surveillance comme un abus.
- **Vos propres téléchargements restent.** Depuis le nightly du 28 décembre 2026, supprimer une release, ou son NZB dans `nzbs/`, supprime aussi le téléchargement que le post de zurg a créé chez TorBox. Un téléchargement du même NZB qui était déjà sur le compte avant reste en place, et il est désormais listé tel qu'il est. Avant chaque post, zurg liste le compte et sa file d'attente pour distinguer les deux. Lorsqu'il ne peut pas les distinguer, il ne supprime le téléchargement qu'après son échec ou son expiration ; un téléchargement qui fonctionne reste en place et conserve son emplacement ou sa place sur le compte jusqu'à ce que vous le supprimiez chez TorBox. C'est le cas pour les NZB postés par un zurg plus ancien, et pour un téléchargement qui a attendu dans la file de TorBox avant de démarrer. Le journal nomme chacun de ceux qui restent.
- **Un slot par NZB en cours.** Un post que TorBox est encore en train de récupérer occupe un des slots actifs de votre forfait. Une entrée `torbox` sur la même clé utilise les mêmes slots pour ses torrents.
- **60 posts par heure.** TorBox accepte ce nombre de nouveaux NZB par heure et par clé. Un gros arriéré, comme un `nzbs/` complet au premier démarrage, se résorbe sur plusieurs heures.

## Ne prendre que ce que TorBox détient déjà {#taking-only-what-torbox-already-holds}

`cached_only` est désactivé par défaut, et TorBox récupère chaque NZB qu'on lui envoie. Avec `cached_only: true`, chaque NZB est envoyé avec `add_only_if_cached` de TorBox : TorBox n'accepte alors qu'une release qu'il a déjà en cache, et elle est prête dès que TorBox liste ses fichiers. En cas d'échec, TorBox ne crée rien : ni téléchargement, ni entrée dans la file d'attente, ni emplacement. La release apparaît comme échouée avec le message « not cached: TorBox does not have this NZB cached and cached_only is on ». Sonarr et Radarr voient un téléchargement échoué dans l'historique SABnzbd, donc ils la mettent sur la liste noire et relancent une recherche. L'acquisition passe à sa release suivante et ne transmet pas cet échec à DMM au sujet de la release. Un NZB que vous avez déposé vous-même dans `nzbs/` reste listé comme échoué. Un échec n'est pas renvoyé tant que le fichier n'a pas changé ou que zurg n'a pas redémarré, car il consomme quand même l'un des 60 envois par heure. Le bouton de réparation du tableau de bord envoie toujours sans l'option, puisqu'il sert justement à demander à TorBox de récupérer de nouveau une release.

## Un compte NZB par instance {#one-nzb-account-per-instance}

Une instance accepte une entrée `nzb` ou une entrée `torbox_nzb`, jamais les deux. Sinon, chacune listerait tous les fichiers de `nzbs/`. Pour utiliser les deux, donnez à l'autre type sa propre instance, avec son propre répertoire de travail. Si `dmm_api_key` est défini sur les deux, [désactivez la source `dmm-wanted` sur l'une des deux](../guides/dmm-wanted.md#two-zurgs-on-one-key), sinon chaque titre de Wanted sera récupéré deux fois. Les deux peuvent rester à côté de vos comptes debrid.

L'addon Stremio de zurg envoie son choix au compte NZB que l'instance utilise. Avec `torbox_nzb`, une release déjà présente chez TorBox démarre dans le délai d'attente de l'addon, si aucune autre publication NZB n'attend. Une release non mise en cache doit d'abord être entièrement traitée par TorBox, ce qui prend plus longtemps qu'un lecteur n'attend.

## Vérifier que ça fonctionne {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

Avec un seul compte, son propre dossier est exclu de la liste racine du montage,
donc le montage affiche les mêmes fichiers sous `__all__`. Le nom du répertoire suit
le nom de l'entrée, qui vaut par défaut son type.
