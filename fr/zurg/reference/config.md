# Documentation de configuration de zurg {#zurg-configuration-documentation}

Ce document détaille toutes les options de configuration disponibles pour zurg. Configurez ces options dans votre fichier `config.yml`.

> **Astuce :** La plupart des paramètres peuvent être configurés depuis le **Dashboard** à l'adresse `http://localhost:9999/config/`. L'interface web permet de consulter et modifier les paramètres plus facilement, sans éditer directement le fichier de configuration.

## Migrer depuis une configuration antérieure à `providers` {#migrating-from-a-pre-providers-config}

Si ton fichier de config a été écrit avant l'arrivée du support multi-comptes, il démarre toujours : les clés de premier niveau `token:`, `download_tokens:` et `strm_link_token:` sont lues comme la seule chose qu'elles pouvaient décrire, à savoir un seul compte Real-Debrid, et le démarrage affiche un avertissement indiquant qu'elles sont obsolètes. Les déplacer dans une entrée `providers` est le seul changement que ton fichier de config demande, à faire quand tu le souhaites : aucune autre clé n'a été renommée, changée de type ou supprimée.

Ce n'est toutefois pas la seule chose qui change. Quelques directives gardent leur nom et leur valeur, mais décident de quelque chose d'un peu différent, parce que le code qui les lit a changé. Elles sont regroupées dans [Ce qui change d'autre lors de la mise à jour](#what-else-changes-when-you-upgrade) ci-dessous, à lire si tu filtres sur les archives, sur les tags, ou sur la date d'ajout d'une release.

### Le seul changement à faire {#the-one-change-to-make}

A single Real-Debrid account used to be three top-level keys. All three now live inside one `providers` entry.

Before:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

After:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

Supprime les anciennes clés une fois qu'elles ont été déplacées. Si elles restent à côté d'un bloc `providers` qui configure déjà Real-Debrid, elles sont ignorées et le démarrage affiche un avertissement à leur sujet. Ainsi, les deux ne peuvent jamais être en désaccord sans qu'on le remarque sur le jeton actif. Rien d'autre dans ton fichier n'a besoin d'être modifié : chaque autre clé garde son nom et sa signification. Une configuration dont le seul identifiant était `token:` n'a besoin que de cette modification.

Tu n'es pas obligé de le faire. Une configuration non migrée démarre quand même : les trois clés sont lues comme un seul compte Real-Debrid nommé `realdebrid`, et au démarrage, l'application indique les clés qu'elle a lues et ce que tu dois écrire à la place. Elles sont obsolètes, pas prises en charge : les nouvelles fonctionnalités de compte ne sont accessibles qu'à partir d'une entrée `providers`.

Les variables d'environnement `TOKEN` et `RD_TOKEN` fonctionnent toujours et créent toujours automatiquement une configuration au premier lancement.

### Ce qui est devenu possible et qui peut vous intéresser {#what-became-possible-that-you-may-want}

Rien de tout ça n'est obligatoire. Voici ce que le bloc `providers` t'apporte :

| Désormais disponible | Où |
|---|---|
| Les backends TorBox, AllDebrid et Usenet, en plus de Real-Debrid ou à sa place | [Comptes](#accounts) |
| Plusieurs comptes du même service, distingués par `name` | [Comptes](#accounts) |
| `disabled: true` pour mettre un compte en pause sans supprimer ses identifiants | [Comptes](#accounts) |
| `watchlist: true` pour choisir le compte sur lequel les nouveaux ajouts de torrents sont essayés en premier | [Comptes](#accounts) |
| Filtres de répertoires `provider:` / `not_provider:`, et répertoires par compte | [Directories](#7-directories--filters) |
| `rd_cdn_host_preference` et `tb_cdn_host_preference` pour choisir le CDN par service | [Sélection du CDN et de l'hébergeur](#cdn--host-selection) |

Deux petits changements à connaître :

- `cdn_host_preference` fonctionne toujours et désigne toujours Real-Debrid. C'est maintenant un alias de `rd_cdn_host_preference`, qui l'emporte si les deux sont définis.
- Les identifiants Plex issus du flux d'authentification du Dashboard sont désormais enregistrés dans `config.yml` sous `plex_server_url` et `plex_token`. Ils étaient auparavant dans `data/plex.json`.

### Migrer à la main ou via le tableau de bord {#migrating-by-hand-vs-by-dashboard}

Le Dashboard peut le faire pour vous. Une config non migrée se charge, donc l'éditeur des providers est accessible, et il affiche le compte Real-Debrid sous lequel vos clés de premier niveau ont été lues. Enregistrer un compte déplace ces clés dans le bloc `providers` sur le disque. Modifier le fichier à la main puis redémarrer fait la même chose, et c'est la seule option si la config ne se charge pas du tout.

Une chose que le Dashboard n'accepte plus : `POST /config` acceptait avant `token`, `download_tokens` et `strm_link_token` comme clés de premier niveau, et répond maintenant `400 Unknown config option`. Les identifiants se modifient désormais par compte. Tout script qui gère ces trois clés doit être mis à jour.

### Ce qui change d'autre lors de la mise à niveau {#what-else-changes-when-you-upgrade}

Chaque directive ci-dessous garde son nom, son type et sa valeur. Ce qui a changé, c'est le code qui les lit : la même configuration peut donc donner un résultat différent. Rien ici ne demande de modifier quoi que ce soit. C'est simplement ce à quoi vous attendre, et ce qu'il faudra changer seulement si vous n'êtes pas d'accord avec ce comportement.

**Chaque condition d'une entrée de filtre doit être vérifiée.** Avant, elles étaient testées dans un ordre fixe et la première qui était vraie faisait correspondre l'entrée. `has_episodes` décidait seul pour l'entrée, donc `has_episodes` combiné à `tags_match_any` dans une même entrée rangeait toutes les séries, quels que soient leurs tags. Une entrée qui associe des conditions exige maintenant qu'elles soient toutes vraies. Un dossier qui comptait sur une entrée correspondant à l'une ou l'autre de deux conditions doit les écrire en deux entrées, ou sous `or:`. Une entrée avec un `id` reste décidée par celui-ci, après `provider` et `not_provider`.

**Les filtres voient maintenant à l'intérieur des archives.** `any_file_inside_regex`, `any_file_inside_contains`, `any_file_inside_size_gte`/`_lte`, leurs formes `not_`, `has_episodes` et `is_music` étaient évalués sur l'archive elle-même : une entrée nommée `Show.part01.rar`, de la taille d'un volume. Une fois que zurg a listé une archive, ils sont évalués sur son contenu : les vrais noms de fichiers, leurs vraies tailles, et volontairement *pas* la taille de l'archive elle-même, qui écrasait tout ce qu'elle contenait. Un pack de saison qui apparaissait comme un seul énorme fichier correspond maintenant à `has_episodes`. `any_file_inside_regex: /\.mkv$/i` commence à correspondre là où il échouait avant, et `any_file_inside_not_regex` cesse de correspondre là où il passait. Par ailleurs, une release dont tous les fichiers sont `.rar`/`.r00`/`.par2` atteint désormais les filtres, alors qu'elle partait directement vers `__unplayable__`.

Ce changement arrive release par release plutôt que d'un coup : il ne s'applique qu'aux archives que zurg a déjà listées, et les listings écrits par un ancien analyseur sont ignorés, si bien qu'une release bascule la première fois qu'on l'ouvre. Si un dossier dépend de l'ancienne lecture, exprimez-le avec `regex`/`not_regex` sur le nom de l'archive, qui correspondent toujours au nom de la release.

**Les filtres de tags n'attrapent plus les releases jamais analysées.** Les tags `zurg_*` viennent de ffprobe. Quand rien n'avait pu être analysé, chaque table de niveaux aboutissait au bas de l'échelle et la release recevait quand même `zurg_sdr`, `zurg_very_low_video_bitrate`, `zurg_very_low_audio_bitrate` et `zurg_0to20mins_duration`, qui décrivaient un fichier que personne n'avait mesuré. Ces tags ne sont plus émis. Un filtre qui nomme l'un de ces quatre changera donc de sens pour les releases non analysables : `has_tag`/`tags_match_all`/`tags_match_any` ne les attrapent plus, et, c'est la direction à vérifier, `not_has_tag`, `tags_missing_all` et `tags_missing_any` **commencent** à les attraper. Les filtres qui nomment les autres niveaux ne sont pas touchés.

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` lisent une date plus ancienne pour les doublons.** Quand une même release est présente plusieurs fois, l'entrée indique maintenant la date d'ajout la plus ancienne et non la première rencontrée, si bien qu'une seconde copie d'une vieille release ne la fait plus paraître récemment ajoutée. Un dossier de type `recent` peut donc abandonner une release qu'il gardait auparavant.

**Le montage met en cache les listings de dossiers pendant 12 heures.** `check_for_changes_every_secs` réglait autrefois `--dir-cache-time` de rclone, si bien que les listings expiraient toutes les 15 secondes par défaut. Ils restent maintenant valides 12 h, et zurg oublie explicitement les entrées concernées chaque fois que la bibliothèque change, ce qui garde les scans du serveur multimédia rapides. Pour revenir en arrière, surchargez directement le réglage : `rclone_extra_args` l'emporte sur tout drapeau intégré, sauf ceux de la télécommande, de l'union et de WebDAV, qu'il refuse :

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**Chaque compte reçoit un dossier `__<account>__`.** Il est créé à partir du bloc `providers` et non de `directories`, contient tout ce que détient ce compte, ignore vos filtres de dossiers et fixe les lectures à ce compte. `directories` ne peut pas le supprimer. Avec plusieurs comptes, il est listé à la racine du montage. Les builds antérieurs à la nightly 2026.10.24.0551 listaient aussi le dossier d'un compte unique à cet endroit ; à partir de cette nightly, il n'apparaît plus dans la liste racine du montage, car `__all__` représente la même bibliothèque. Les chemins HTTP et WebDAV directs, comme `/http/__realdebrid__/`, répondent toujours. Via le montage, `__<name>__` ne se résout plus non plus : pointez toute bibliothèque ou tout script qui utilisait `__<name>__` vers `__all__`.

**Deux releases qui partageaient un nom sont maintenant deux entrées.** Elles se fusionnaient auparavant, faisant silencieusement entrer les fichiers de l'une dans l'autre. Celle qui ne garde pas le nom nu reçoit en suffixe six caractères de son info hash : `Movie.2024 {a1b2c3}`. Cette chaîne suffixée est celle que `regex`, `not_regex`, `contains` et `not_contains` comparent, donc un motif ancré ne la trouvera plus. Par ailleurs, les entrées désambiguïsées par un nom de base en double sont renommées une fois lors de la mise à niveau, passant d'un identifiant de fichier attribué par le compte à un tag dérivé du chemin.

**Les fichiers `.strm` changent de forme.** Avec `serve_strm_files`, chaque `.strm` servi par le montage change de contenu et de taille annoncée : l'URL désigne désormais l'entrée de la bibliothèque et non le lien d'un seul compte, si bien qu'elle bascule en cas de panne et survit aux réparations. Un serveur multimédia voit donc chaque `.strm` changer. Avec `save_strm_files`, les fichiers déjà écrits sont réécrits sur place, sous les mêmes noms, la première fois que zurg démarre, et un serveur multimédia récupère la nouvelle URL à son prochain scan. La nouvelle forme est signée avec un secret stocké dans `data/strm_secret` ; si ce fichier ne peut pas être écrit, zurg journalise un avertissement et démarre quand même, mais les liens cessent de se résoudre au prochain redémarrage. Ne l'ignorez pas.

**`load_dumped_torrents` ne charge pas un `dump/` d'avant la mise à niveau.** Les torrents en cache portent désormais le compte dont ils proviennent, et ceux sans cette estampille sont ignorés. Le cache principal se réimporte depuis le compte au prochain rafraîchissement ; `dump/` n'a pas de compte derrière lui, il arrive donc vide, avec un avertissement dans le journal. Réexportez depuis une instance en marche si vous en avez besoin.

**La réparation emprunte une autre voie quand `restrict_repair_to_cached` et `only_full_torrent_repair` sont à false.** Ces deux clés ne changent pas quand elles valent `true`. Désactivées, c'est la valeur par défaut, les stratégies par fichier et par lots sont remplacées par un seul ré-ajout désignant les fichiers cassés. Même intention, requêtes différentes adressées au compte.

**Points plus mineurs.** `ignore_renames` décide maintenant aussi du nom du `.zurgtorrent` sur le disque (il se migre lui-même au chargement). `retries_until_failed` borne désormais les tentatives pour le fair usage de Real-Debrid, qui étaient auparavant infinies. `auto_analyze_new_torrents: false` et un `ffprobe_binary` absent ne suppriment plus le nettoyage du cache, qui était sauté avec l'analyse. Un filtre de taille qui exclut le premier volume d'une archive masque maintenant toute l'archive, au lieu de retomber sur un volume ultérieur. Les ressources statiques non authentifiées passent de `/static/css/*` à `/static/*` ; aucune route précédemment protégée n'est devenue publique.

## Configuration Windows {#windows-configuration}

Lors de l'exécution de zurg sous Windows, les chemins doivent être écrits différemment :

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Points clés pour Windows :**
- Mettez des guillemets autour de tous les chemins
- Pour `mount_path` : utilisez une lettre de lecteur comme `P:\` (échappée en `P:\\` dans le YAML) ou `P:/`
- Pour les chemins vers les binaires : les barres obliques `/` fonctionnent et évitent les problèmes d'échappement
- Assurez-vous que l'extension `.exe` est incluse pour les exécutables

## 1. L'essentiel (à configurer en premier) {#1-essentials-setup-first}

Ce sont les options indispensables pour démarrer le serveur.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `zurg` | string | *(obligatoire)* | Identifiant de version de la configuration. Doit être défini à `v1` ; toute autre valeur (y compris une clé absente) fait échouer le chargement. |
| `providers` | list | *(obligatoire)* | Vos comptes debrid et Usenet, une entrée par compte. Voir [Comptes](#accounts) ci-dessous. Les anciennes clés de premier niveau `token`, `download_tokens` et `strm_link_token`, qui précèdent `providers`, sont obsolètes : elles fonctionnent toujours, comme un seul compte Real-Debrid, et le démarrage affiche un avertissement. Un bloc `providers` qui configure déjà Real-Debrid prend le pas, et la clé orpheline est ignorée. |
| `mount_path` | string | dépend de l'OS | Le chemin du système de fichiers où se trouve votre montage rclone. Zurg s'en sert pour indiquer aux serveurs multimédia (Plex, Jellyfin, Emby) où trouver les fichiers. Il sert aussi de point de montage lorsque `rclone_enabled` vaut true. Par défaut `/mnt/zurg` (Linux), `/Volumes/Zurg` (macOS) ou `Z:` (Windows). Les utilisateurs de Docker doivent le définir à `/zurg_mnt/zurg`, avec le montage de volume `/zurg_mnt:/zurg_mnt:rshared` (voir [docker.md](../setup/docker.md)). Lorsque le serveur multimédia voit le montage à un autre endroit, par exemple Plex dans Docker avec le montage sur `/zurg` alors que zurg monte `/mnt/zurg`, voir [Le serveur multimédia voit le montage à un autre chemin](#media-server-sees-the-mount-at-another-path). |
| `base_url` | string | `""` | L'URL joignable depuis l'extérieur de votre instance zurg. Elle est intégrée dans les fichiers STRM pour que les serveurs multimédia puissent diffuser le contenu. Si elle n'est pas définie, les fichiers `.strm` servis via WebDAV utilisent l'adresse à laquelle le lecteur a interrogé zurg, et ceux écrits sur le disque (`save_strm_files`) indiquent `localhost`, ce qui ne fonctionnera pas depuis d'autres appareils. Utilisez votre IP Tailscale, votre IP locale ou un domaine passant par un reverse proxy. Exemple : `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### Comptes {#accounts}

Chaque entrée de `providers` correspond à un compte. Vous pouvez en faire tourner autant que vous voulez en parallèle : Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link et Offcloud ensemble, ou plusieurs comptes sur le même service.

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `type` | string | *(obligatoire)* | Le backend utilisé par le compte : `realdebrid`, `torbox`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`, `nzb` ou `torbox_nzb` ([Usenet hébergé par TorBox](../providers/torbox-nzb.md)). |
| `name` | string | valeur de `type` | Distingue ce compte des autres du même type. C'est le nom utilisé par le filtre `provider`, le [répertoire par compte](#per-account-directories), les chemins de cache et le tableau de bord. Les noms doivent être uniques entre les entrées, et `e` est réservé au routage des liens STRM. |
| `token` | string | *(obligatoire)* | Le jeton API ou la clé du compte. Vous obtenez un jeton Real-Debrid sur http://real-debrid.com/?id=20475782, un jeton TorBox sur https://torbox.app/settings, un jeton AllDebrid sur https://alldebrid.com/apikeys?uid=1kk5i. Non utilisé par `nzb`, qui s'authentifie via `nntp` à la place. Un jeton Real-Debrid peut aussi être fourni via la variable d'environnement `TOKEN` ou `RD_TOKEN` pour créer automatiquement une configuration au premier lancement. |
| `download_tokens` | list | `[]` | **Real-Debrid et AllDebrid :** jetons API de secours pour le même service, utilisés lorsque la bande passante du jeton actif est épuisée. Ils utilisent le catalogue de cette entrée, y compris un [catalogue local](#local-debrid-catalogs), sans importer les bibliothèques de torrents des comptes supplémentaires. **TorBox :** accepté, mais la rotation ne remappe pas les identifiants de torrents et de fichiers propres à chaque compte ; utilisez des entrées `providers` distinctes pour des comptes différents. Non utilisé par NZB. Premiumize, Debrid-Link et Offcloud exigent des entrées de compte séparées, car leurs identifiants de fichiers stockés appartiennent au compte qui a établi la liste. |
| `strm_link_token` | string | `""` | Un jeton API distinct qui résout les lectures arrivant sur le point de terminaison `/strm/`, afin qu'un lecteur ouvrant un `.strm` ne consomme pas le jeton utilisé par le montage en direct. Revient à `token` s'il n'est pas défini. **Real-Debrid et AllDebrid**, les deux backends qui font tourner leurs identifiants, et donc les deux pour lesquels épingler le trafic `.strm` sur une clé dédiée a un sens. Accepté et inutilisé sur les entrées `torbox` et `nzb`. Premiumize, Debrid-Link et Offcloud n'acceptent ici que le `token` propre au compte. |
| `disabled` | bool | `false` | Garde un compte dans la configuration sans le charger. Si toutes les entrées sont désactivées, le chargement échoue. |
| `watchlist` | bool | `false` | Marque le compte essayé en premier pour les nouveaux ajouts de torrents. Cela couvre les points de terminaison du client de téléchargement et les indexeurs Torznab de l'acquisition. Au plus une entrée peut le définir, et jamais une entrée `nzb` ou `torbox_nzb`. Si aucune n'est définie, le premier compte capable d'ajouter des torrents est utilisé. Les NZB de l'acquisition vont au backend Usenet et jamais à ce compte. Voir [Watchlist](#watchlist). |
| `add_torrents` | bool | `true` | Indique si ce compte reçoit de nouveaux torrents, qu'il s'agisse de ceux transmis aux points de terminaison du client de téléchargement ou de ceux que l'acquisition prend auprès des indexeurs Torznab. Mettez `false` pour un compte d'archive, ou un compte dont le quota est déjà réservé : il continue à servir et à lire sa bibliothèque, mais on n'y ajoute plus rien de nouveau. **L'ordre de la liste `providers:` est l'ordre dans lequel les comptes qui acceptent des ajouts sont essayés**, donc cette clé et cet ordre se lisent ensemble ; un compte marqué `watchlist: true` est essayé en premier, quelle que soit sa position. `false` ne peut pas être combiné avec `watchlist: true` sur la même entrée. Sur une entrée `nzb` ou `torbox_nzb`, la clé est ignorée avec un avertissement au démarrage, puisque ces entrées ne reçoivent jamais de torrent. Voir [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). |
| `cached_only` | bool | `false` | **`torbox_nzb` uniquement.** Envoie chaque NZB avec `add_only_if_cached` de TorBox, afin que TorBox n'accepte qu'une version qu'il possède déjà. Un échec ne laisse rien sur le compte, apparaît comme échoué avec la raison, et compte tout de même comme l'un des 60 envois par heure. Désactivé, TorBox récupère ce qu'on lui donne. Ignoré avec un avertissement au démarrage sur tous les autres types ; les récupérations de torrents utilisent [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). Voir [Usenet hébergé par TorBox](../providers/torbox-nzb.md). |
| `warm_connections` | int | `1` | Le nombre de connexions que ce compte garde ouvertes et initialisées **vers chaque hôte qu'il utilise**, pour qu'une lecture n'ait pas à en ouvrir une. Plafonné à 4. `-1` n'en garde aucune. Ignoré sur une entrée `nzb`, dont le plancher est par compte et se trouve dans [`nntp.warm_connections`](../guides/usenet.md). Voir [connexions préchauffées](#warm-connections). |
| `library` | block | *(aucun)* | Conserve le catalogue de ce compte dans des fichiers `.zurgtorrent` locaux au lieu de le garder sur le compte, ou déplace dans un tel catalogue ses versions terminées. Voir [Catalogues debrid locaux](#local-debrid-catalogs). |
| `nntp` | block | *(obligatoire pour `nzb`)* | Identifiants du serveur de news. Obligatoire pour le type `nzb` et ignoré par tous les autres types. |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### Quand un compte refuse sa clé {#when-an-account-refuses-its-key}

Si un service refuse la clé d'un compte, les autres comptes se chargent et servent sans elle. Cela concerne un token Real-Debrid révoqué ou mal saisi, une clé AllDebrid supprimée, et un compte TorBox en plan gratuit, qui ne peut pas lister ses torrents via l'API (voir [Limites de TorBox](../providers/torbox-limits.md#account-limits)). zurg le consigne une seule fois, sous la forme `Account <name> refused zurg (<reason>)`, et la carte de ce compte sur le tableau de bord affiche `Refused:` avec la raison. `/stats` contient la même raison dans `user_infos[].refused`.

Les releases du compte restent dans la bibliothèque telles quelles, mais elles ne peuvent pas être lues. Rien n'est supprimé ni réparé, donc un serveur multimédia ne voit pas les fichiers disparaître. zurg redemande au compte toutes les 10 minutes. Dès qu'il répond, zurg le liste à nouveau et consigne `Account <name> accepts zurg's key again`.

Le paramètre `download_tokens` de TorBox n'offre pas le mécanisme de lecture de secours entre comptes que permettent les liens verrouillés de RD et AD. Son résolveur change la clé API tout en conservant les identifiants de torrent et de fichier de la source existante. Des entrées de fournisseur TorBox séparées gardent les identifiants et le catalogue de chaque compte indépendants. Pour une bibliothèque locale, placez les manifestes portables dans le répertoire source propre à chaque entrée.

#### Seeding TorBox {#torbox-seeding}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `tb_seed_torrents` | string | `never` | Indique si les torrents que zurg ajoute à un compte TorBox doivent être seedés. `never` désactive le seed pour chaque ajout. `auto` laisse le choix au réglage de seed de ton compte TorBox. `always` active le seed pour chaque ajout. S'applique à tous les comptes TorBox de la configuration, et au prochain ajout dès que tu modifies la valeur. Toute autre valeur empêche zurg de démarrer. |

```yaml
tb_seed_torrents: never
```

Laisse-le sur `never` sauf si tu en as besoin. Il sert surtout aux trackers privés qui comptent ton ratio. Une release récupérée via l'endpoint [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) sous forme de fichier `.torrent` est ajoutée avec ce réglage. Donc avec `always` (ou `auto` sur un compte configuré pour seeder), TorBox renvoie le fichier vers l'essaim du tracker. L'importer dans Sonarr ou Radarr n'y change rien : un téléchargement terminé que le client supprime reste sur le compte.

**Un torrent en seed occupe un de tes slots actifs tant qu'il seede.** TorBox compte un torrent en seed de la même façon qu'un torrent en cours de téléchargement. Tes forfaits permettent 3, 5 ou 10 torrents en même temps (Essential, Standard, Pro), et le seed peut durer jusqu'à 24 heures, 14 jours ou 30 jours. Une fois que tous les slots sont occupés par des torrents en seed, les nouveaux ajouts et les réparations sur ce compte restent bloqués jusqu'à ce qu'un slot se libère, soit quand le temps de seed d'un torrent est écoulé, soit quand tu le supprimes sur TorBox. Le seed compte aussi comme de l'upload dans les limites d'usage équitable de TorBox. Avec `never`, rien de tout cela ne se produit, et c'est pour ça que c'est la valeur par défaut.

`auto` n'envoie aucune préférence de seed à TorBox, donc c'est le réglage de seed de ton compte qui s'applique. Sur un compte où personne ne l'a modifié, c'est l'option Auto de TorBox. `always` et `never` remplacent le réglage du compte pour les torrents ajoutés par zurg, et ne touchent à rien d'autre sur le compte.

#### Comptes Usenet {#usenet-accounts}

Le type `nzb` relève d'Usenet et non d'un service debrid : les fichiers `.nzb` déposés dans le répertoire `nzbs/` deviennent des torrents dans la bibliothèque, et les lectures sont assurées en récupérant les articles depuis votre serveur de news et en les décodant à la demande. Une seule entrée `nzb` activée est prise en charge, car les deux analyseraient le même répertoire ; les serveurs de news supplémentaires vont sous le `nntp.servers` de cette entrée, où ils servent la même bibliothèque plutôt qu'une seconde copie de celle-ci. Une entrée `nzb` placée à côté d'une entrée [`torbox_nzb`](../providers/torbox-nzb.md) est refusée pour la même raison ; faites tourner ce type dans une instance à part, avec son propre répertoire de travail.

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `host` | string | *(obligatoire)* | Le nom d'hôte du serveur de news, par exemple `news.example.com`. |
| `port` | int | `563` avec TLS, `119` sans | Le port du serveur de news. |
| `tls` | bool | `false` | Enveloppe la connexion dans TLS. |
| `username` | string | `""` | Le nom d'utilisateur du compte. |
| `password` | string | `""` | Le mot de passe du compte. |
| `connections` | int | `8` | Le nombre de connexions simultanées autorisées pour le compte. Zurg lit à ce nombre : une connexion ne transporte qu'une fraction du débit d'un forfait, donc le streaming sature l'allocation au lieu de récupérer un article à la fois. Dépasser ce que le forfait permet entraîne des connexions refusées ; réglez-le donc sur la valeur réelle. |
| `pipeline_depth` | int | `4` | Le nombre d'articles que zurg demande en même temps sur une connexion. La limite est de 8. Mettez `1` pour un serveur qui ne gère pas plusieurs commandes en vol. zurg descend à 1 de lui-même, avec un avertissement, lorsque les lots continuent de se couper. |
| `warm_connections` | int | `4` | Le nombre de connexions parmi `connections` maintenues ouvertes, inactives et authentifiées, pour qu'une lecture n'attende jamais un établissement de connexion. Jamais plus que `connections`. `-1` n'en garde aucune, pour un forfait facturé au temps de connexion ou un serveur qui n'apprécie pas les clients inactifs. Voir [connexions chaudes](#warm-connections). |
| `socket_receive_buffer_kb` | int | non défini | Fixe le tampon de réception du noyau de chaque connexion à ce nombre de KiB. Laissez-le non défini. Un tampon fixé est un tampon que le noyau cesse d'ajuster. Sous Linux, cela maintient la fenêtre de réception autour de 64 KiB et coûte l'essentiel du débit du compte sur une liaison ayant une certaine latence. Il existe pour les noyaux qui n'ajustent jamais ou dont le plafond est réglé trop bas. |
| `cache_size_mb` | int | `512` | La quantité de données d'articles décodées conservée en mémoire, pour l'ensemble des fichiers lus et non par fichier. |
| `priority`, `backup`, `backbone` | | | La façon dont ce compte est sollicité à côté de ceux sous `servers`. Ils ont la même signification ici que [là-bas](#more-than-one-news-server). |
| `servers` | list | `[]` | Des comptes de news supplémentaires vers lesquels basculer, article par article. Voir [plusieurs serveurs de news](#more-than-one-news-server). |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### Plusieurs serveurs de news {#more-than-one-news-server}

Le taux de rétention dépend de chaque fournisseur : un article qu'un serveur a supprimé est très souvent encore disponible sur un autre. Sans second compte, la seule façon de récupérer un article perdu est le PAR2, qui impose de relire la **totalité de la release**. Un second serveur fait donc la différence entre récupérer un seul article et tout relire.

Les clés ci-dessus décrivent le premier compte. Tout ce qui se trouve sous `servers` correspond à un compte supplémentaire, sollicité selon sa `priority` : les comptes ayant le même numéro se partagent la charge, un numéro plus élevé n'est sollicité que si les comptes de numéro inférieur n'ont pas pu fournir l'article, et les comptes `backup` passent en dernier. Une configuration existante avec un seul serveur continue de fonctionner sans modification.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `name` | string | valeur de `host` | Donne un nom au compte dans les journaux. |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | Comme ci-dessus. Chaque compte dispose de sa propre allocation de connexions. Le pipelining et le tampon de réception sont définis par compte, car la tolérance à ces réglages dépend du serveur. |
| `priority` | int | `0` | Qui est sollicité en premier, du plus petit au plus grand. Les comptes partageant une même priorité forment un groupe : chaque requête est envoyée à l'un d'eux au hasard, pondéré par le nombre de connexions libres de chacun. Ainsi, en régime normal, le trafic se répartit selon le rapport de leurs `connections`, et un compte lent, qui garde ses connexions plus longtemps, en reçoit moins. Un article qu'un compte ne possède pas est demandé aux autres. Un compte qui accepte les connexions puis laisse plusieurs requêtes successives expirer est mis de côté pendant une minute, puis deux, jusqu'à une demi-heure, pendant que les autres assurent le service ; il est ensuite testé avec une seule requête à la fois jusqu'à ce qu'il réponde. Pendant cette pause, le fait que les autres comptes disent ne pas avoir l'article n'est pas considéré comme définitif. Un compte qui refuse huit articles d'une même release d'affilée est sollicité en dernier pour le reste de cette release. La carte de trafic du tableau de bord et une ligne de journal toutes les heures affichent la part de chaque compte et les pauses éventuelles. La répartition engendre quelques connexions supplémentaires par rapport au remplissage d'un seul compte : chaque compte conserve ses propres connexions préchargées et les complète. Ainsi, une rafale de N lectures simultanées ouvre environ 2N connexions sur deux comptes, au lieu de N sur un seul. zurg journalise un avertissement lorsque cela commence, puis une ligne lorsque le compte répond à nouveau. |
| `backup` | bool | `false` | Marque un compte à forfait (block), consulté seulement une fois que tous les comptes principaux ont répondu « *no such article* », ont envoyé une copie dont la somme de contrôle est incorrecte, ont dépassé le délai ou sont injoignables. Un compte principal simplement **occupé** ne suffit pas : zurg attend plutôt que de consommer des octets facturés pour obtenir ce qu'un compte illimité aurait fourni. |
| `backbone` | string | `""` | La réserve d'articles vers laquelle ce compte pointe. Deux comptes sur un même backbone détiennent les mêmes articles : dès que l'un a signalé qu'il ne possède pas un article, ou l'a envoyé avec une somme de contrôle incorrecte, l'autre est ignoré au lieu de se voir poser la même question. |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

Le recensement qui détermine si une release doit être réparée interroge chaque compte avant de déclarer un article manquant. Ainsi, une release dont un fournisseur a des trous ne déclenche pas une reconstruction PAR2 si un autre fournisseur peut encore la servir.

Une clé de premier niveau détermine ce que laissent derrière elles les réparations :

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `par2_patch_cache_mb` | int | `512` | Espace maximal que les octets reconstruits par la réparation PAR2 peuvent occuper dans `data/par2/`. Ces octets sont la seule chose qu'un lecteur ne peut plus redemander au serveur de news, car les articles qui les portaient n'existent plus. Les conserver évite donc qu'un redémarrage n'impose de relire toute la release pour retrouver les mêmes quelques mégaoctets. Seules les plages des articles disparus sont stockées, soit quelques mégaoctets par release endommagée ; les releases entières sont supprimées, en commençant par la moins récemment utilisée, lorsque le budget est dépassé. Une valeur négative désactive la persistance et conserve les réparations en mémoire pendant toute la durée du processus. |

Deux options déterminent ensuite le coût en mémoire d'un NZB analysé :

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `nzb_segments` | string | `mmap` sous Linux/macOS/BSD, `resident` sous Windows | Détermine la manière dont la liste des articles d'un NZB analysé est conservée. **Nécessite un redémarrage.** `mmap` écrit les listes dans `data/nzb-index/<id>.bin` et mappe ce fichier à la demande : les octets vivent alors dans le cache de pages au lieu du tas de zurg. `reparse` libère la mémoire une fois la release stabilisée et relit le NZB sur le disque lorsqu'une lecture ou une réparation en a besoin, sans aucun coût disque. `resident` conserve tous ces éléments en mémoire pendant toute la durée du processus, **le comportement précédent**, celui de toutes les versions antérieures. Toute valeur non reconnue prend la valeur par défaut et est signalée dans un avertissement au démarrage ; le mode réellement appliqué est journalisé au démarrage dans tous les cas. |
| `nzb_segments_idle_secs` | int | `120` | Durée pendant laquelle la liste des articles d'une release est conservée après la dernière lecture, dans les modes paresseux. **Nécessite un redémarrage.** Un nettoyage s'exécute toutes les 30 secondes : 10 est donc le plus petit délai que celui-ci peut respecter, et il constitue la limite minimale du tableau de bord. Sans effet sous `resident`, qui ne libère jamais rien. `0` applique la valeur par défaut. |

Le compromis mérite d'être énoncé clairement, car ce n'est pas le classique mémoire contre vitesse. Un listage (une mise à jour de bibliothèque, une vérification d'empreinte, un *arr qui demande si une tâche est terminée) ne touche jamais un article, quel que soit le mode : le nom d'un fichier, sa taille et son nombre d'articles sont fournis par l'entrée elle-même. Ce que coûtent les modes paresseux, c'est la *première* lecture d'une release que rien n'a touchée depuis `nzb_segments_idle_secs`. Ce qu'ils permettent d'économiser, c'est la mémoire que occupent les listes d'articles le reste du temps. Mesures sur une release de 60 fichiers et 30 000 segments (Apple M3 Pro) :

| | mémoire par release, au repos | première lecture d'une release inactive | par article sur le chemin de lecture |
|---|---|---|---|
| `resident` | 1,74 Mo (58 o/segment) | — | 6 ns |
| `reparse` | 21,3 ko (0,71 o/segment) | 39 ms | 52 ns |
| `mmap` | 16,6 ko (0,55 o/segment) | 0,27 ms | 63 ns |

Les deux tiers du rechargement en `mmap` correspondent au calcul de somme de contrôle sur l'index qui vient d'être mappé ; le mappage lui-même ne prend que 0,08 ms. Ce coût en vaut la peine : sans lui, un seul octet corrompu dans une arène serait servi comme un identifiant de message que personne n'a jamais publié. Le serveur de news répondrait alors qu'il s'agit d'un article mort, et chaque couche supérieure considérerait la release comme endommagée.

Sur une bibliothèque réelle (2 636 NZB, 27,6 millions de segments), le même binaire exécuté trois fois sur le même corpus, au repos après un scan :

| | résident (RSS) | tas actif | CPU au repos | ouverture à froid, p50 | index sur disque |
|---|---|---|---|---|---|
| `resident` | 2 921 Mo | 2 677 Mo | 23 % | 806 ms | — |
| `reparse` | 1 188 Mo | 987 Mo | 31 % | 1 018 ms | — |
| `mmap` | **1 135 Mo** | **921 Mo** | 23 % | **694 ms** | 1 456 Mo |

Les ouvertures à chaud, le débit de streaming et le temps de démarrage étaient indiscernables d'un mode à l'autre. `mmap` est le mode par défaut partout où un mappage réel est disponible, car il l'emporte sur tous les autres critères sauf le disque, y compris à l'ouverture à froid : mapper une arène déjà écrite est un simple appel système, alors que réanalyser le NZB représente plusieurs mégaoctets de XML. Il coûte environ 55 octets de disque par article et une écriture supplémentaire par release au moment du scan ; l'index est réécrit chaque fois que le NZB change et supprimé lorsque le NZB disparaît. Choisissez `reparse` sur une machine où `data/` ne doit pas grossir. Sous Windows, il n'existe pas de mappage : l'index serait chargé dans le tas, ce qui revient à la mémoire résidente *plus* un rechargement. Le défaut y reste donc `resident`, et `reparse` est le mode paresseux à privilégier.

## 2. Intégration au serveur multimédia {#2-media-server-integration}

Connectez zurg à votre serveur multimédia pour que les mises à jour de la bibliothèque, la correspondance des métadonnées et la surveillance de la liste de suivi fonctionnent automatiquement.

### Premiumize, Debrid-Link et Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

Ces backends permettent de parcourir la bibliothèque, de lire les fichiers en streaming et en redirection, d'utiliser STRM, d'ajouter des magnets, d'envoyer des fichiers `.torrent` et de supprimer des éléments. Chaque compte apparaît aussi dans son propre dossier `__<name>__`. Ajoute tes comptes depuis le tableau de bord ou avec `zurg setup` ; la configuration sans interaction accepte `--premiumize-token-file`, `--debridlink-token-file` et `--offcloud-token-file`, ou `PREMIUMIZE_TOKEN`, `DEBRIDLINK_TOKEN` et `OFFCLOUD_TOKEN`.

Premiumize monte les transferts terminés et les fichiers du cloud conservés après le vidage de la liste des transferts. Les dossiers imbriqués gardent leurs chemins. Les hashes fournis via zurg sont enregistrés dans `data/premiumize/<account>/sources.json`, pour que la correspondance entre comptes survive à un redémarrage ou au vidage des transferts terminés. Un contenu cloud importé sans hash enregistré reste lisible en streaming, mais il ne peut pas être réparé par hash ni associé à un autre compte par hash. Supprimer un transfert Premiumize via zurg supprime aussi les fichiers appartenant à ce transfert. Le stockage cloud et les quotas d'usage raisonnable restent les limites propres au compte.

Debrid-Link liste le seedbox avec pagination et résout chaque fichier par son ID. Son ancien point de terminaison de cache n'est plus utilisé ; un ajout en mode cache uniquement ne peut confirmer un hit qu'à partir de la réponse de l'ajout. Les échecs liés aux quotas quotidiens d'ajouts et de trafic sont signalés comme limites du compte. Le backend fait une pause après un refus pour cause de flood.

Offcloud résout les handles de fichiers via le point de terminaison cloud explore. Les tailles de fichiers sont vérifiées auprès du serveur de livraison, et les métadonnées de torrent en cache fournissent les chemins de dossiers lorsqu'une correspondance est sans ambiguïté. Une liste de fichiers ambiguë est signalée comme erreur. Les magnets mal formés sont rejetés avant l'envoi.

Les URL de livraison sont rafraîchies quand leur cache expire ou qu'une lecture les invalide. Garde les URL générées et l'accès STRM privés ; les quotas du fournisseur appartiennent au compte qui sert les octets. Ces trois backends utilisent un seul identifiant par entrée de compte et ne passent pas par les ID de fichiers d'un autre compte.

### Le serveur multimédia voit le montage à un autre chemin {#media-server-sees-the-mount-at-another-path}

Une analyse indique le dossier modifié tel que le serveur multimédia le voit. zurg le construit à partir de `mount_path`, donc `/mnt/zurg/movies/<release>`, et l'envoie à la section de bibliothèque dont le dossier correspond au début de ce chemin. Quand aucun dossier de section ne correspond, parce que le serveur tourne dans un conteneur qui voit le montage à un autre endroit, zurg prend le dossier de premier niveau de la release (`movies`) et cherche l'unique dossier de section qui se termine par `/movies`, par exemple `/zurg/movies`. L'analyse est alors envoyée à cette section avec le chemin réécrit sur son dossier : `/zurg/movies/<release>`. Cela vaut pour Plex, Jellyfin et Emby, et ne nécessite aucun réglage.

Si deux dossiers de section se terminent par le même répertoire, par exemple `/zurg/movies` et `/zurg4k/movies`, zurg ne devine pas entre les deux : il journalise un avertissement qui les nomme tous deux et n'envoie aucune analyse pour ce répertoire. Donnez des noms différents aux dossiers, ou montez la bibliothèque au même chemin dans le conteneur que `mount_path`, qui est toujours vérifié en premier.

### Intégration Plex {#plex-integration}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `plex_server_url` | string | `""` | URL de votre serveur Plex. Requis pour la correspondance et les analyses Plex. La liste de suivi (watchlist) Plex n'a besoin que de `plex_token`. Exemple : `http://localhost:32400`. La connexion Plex du tableau de bord l'écrit pour le serveur que vous choisissez. Un rex choisi là-bas est aussi écrit dans `rex_url` ; lorsque rex est le serveur Plex, zurg ne fait aucune correspondance Plex, aucune correction de saison, aucune sauvegarde Plex et aucun nettoyage de la corbeille, car rex ne conserve pas de base de données Plex et prend pour chaque titre ce que lui donne zurg (voir [plex.md](../guides/plex.md#when-the-plex-server-is-rex)). |
| `plex_token` | string | `""` | Votre jeton d'authentification Plex. Requis avec `plex_server_url`. |
| `plex_scan_check_url` | string | valeur de `plex_server_url` | Le serveur Plex que zurg interroge pour savoir si une analyse de bibliothèque est en cours avant de redémarrer le montage. Il attend tant qu'une analyse tourne. Un montage qui disparaît au milieu d'une analyse pousse Plex à mettre à la corbeille tout ce qu'il n'a pas pu voir. Définissez cette option sur une instance qui n'exécute aucune intégration Plex propre. Le cas habituel est une instance par fournisseur. Définir `plex_server_url` sur cette instance activerait aussi la correspondance Plex. |
| `plex_scan_check_token` | string | valeur de `plex_token` | Le jeton pour `plex_scan_check_url`. |
| `plex_match_every_mins` | int | `1440` | Fréquence (en minutes) à laquelle zurg analyse votre bibliothèque Plex pour faire correspondre les torrents aux éléments Plex. Cela permet des fonctionnalités comme l'affichage des torrents correspondant à chaque média Plex. Minimum 1 ; `0` revient à la valeur par défaut. Nécessite que `mount_path` soit défini. |
| `plex_watchlist_enabled` | bool | `false` | Ancienne écriture de `watchlist.enabled` (voir [Watchlist](#watchlist)) ; toujours prise en compte. |
| `plex_watchlist_check_every_secs` | int | — | Ancienne écriture de `watchlist.check_every_secs` ; toujours prise en compte lorsque le bloc n'en définit pas. |
| `watchlist_quality` | string | `"best"` | Ancienne écriture de `watchlist.quality` ; toujours prise en compte lorsque le bloc n'en définit pas. |
| `plex_settings_policy` | string | `"guard"` | Jusqu'où zurg peut aller pour corriger les préférences Plex qui comptent pour un montage debrid. Une des valeurs `off` (ne rien toucher), `warn` (tout signaler, ne rien changer), `guard` (corriger uniquement les réglages dont une mauvaise valeur fait perdre une bibliothèque, et signaler le reste) ou `enforce` (corriger aussi les réglages qui obligent Plex à décoder des fichiers entiers pour un résultat que personne ne voit). Tout ce qui est lié à une fonctionnalité visible — Skip Intro, Skip Credits, aperçus de défilement, images de chapitres, nivellement du volume, analyse sonore — est seulement signalé. Voir [Réglages Plex](../guides/plex.md#recommended-plex-settings). |
| `plex_settings_ignore` | list | — | Identifiants de préférences Plex que zurg laisse tranquilles quelle que soit la politique, sans tenir compte de la casse. Cela se fait par réglage et non par niveau : désactiver l'un n'abandonne pas ceux qui se trouvent à côté. Un identifiant ne correspondant à aucun réglage connu de zurg est signalé au démarrage et ne change rien. L'interrupteur **Let Plex Empty Its Own Trash** du tableau de bord écrit `autoEmptyTrash` dans cette liste. Voir [Exclure un seul réglage](../guides/plex.md#opting-out-of-one-setting). |

> **Note :** Plex se configure au mieux via le flux d'authentification du tableau de bord (interface web) ; celui-ci écrit `plex_server_url` et `plex_token` dans `config.yml`. Les clés ci-dessus restent prises en charge pour une configuration manuelle.

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg peut alimenter une [rex](../../rex/with-zurg.md), un serveur média pour les applications officielles Plex qui lit chaque fichier depuis zurg.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | URL de la rex qui construit sa bibliothèque à partir de ce zurg, par exemple `http://192.168.1.20:32400`. Choisir une rex dans la connexion Plex du tableau de bord définit cette valeur sur l'adresse à laquelle rex récupère les sources (son adresse LAN ou Tailscale, en HTTP simple), et le flux démarre sans redémarrage ; vous pouvez aussi la définir à la main pour alimenter une rex sans vous connecter à Plex. zurg pousse alors sa bibliothèque vers rex : chaque fichier vidéo d'un répertoire configuré, chaque fichier audio dans un répertoire défini avec `rex_music` et les bandes dessinées dans un répertoire défini avec `rex_photos`, avec son chemin, sa taille, son identifiant IMDb et les détails média lus par ffprobe, une fois la bibliothèque chargée, toutes les `rex_snapshot_every_hours` heures, et à chaque ajout, analyse, renommage, déplacement ou suppression d'une release. rex ne peut pas lire un fichier avant que ffprobe ne l'ait analysé ; définir `rex_url` active donc `auto_analyze_new_torrents` quelle que soit la valeur de cette clé, et analyse le reste de la bibliothèque une fois chargée, puis chaque jour. Chaque sondage lit depuis le compte qui détient la release ; gardez donc les répertoires restreints, et omettez les filtres `tags_*` (avec l'un d'eux, chaque release du compte est analysée) si vous ne voulez pas, sur votre trafic, une bibliothèque que vous ne regardez jamais. Une actualisation recherche aussi l'identifiant IMDb de chaque nouvelle release via `dmm_api_key` avant de la classer (voir `dmm_api_key` pour la façon dont les releases sont placées). Les sous-titres qu'un \*arr ou Bazarr écrit à côté d'une vidéo dans `__magic__` sont envoyés à rex avec elle (voir [magic.md](../guides/magic.md)). zurg indique à rex où lire les fichiers : son WebDAV à `http://<address>:<port>/dav`, avec `username` et `password` lorsqu'ils sont définis. L'adresse est `host` lorsqu'il s'agit d'une seule adresse. Sinon, c'est l'adresse depuis laquelle sort la connexion de zurg vers rex. Dans un conteneur, il s'agit de l'adresse propre du conteneur, que rex n'atteint que lorsqu'il tourne sur la même machine Linux. Avec Docker Desktop sur Windows ou macOS, installez plutôt zurg nativement. Sous Linux, avec rex sur une autre machine, donnez au conteneur zurg `network_mode: host`. zurg écrit `rex reads zurg's files from <url>` dans son journal, et affiche un avertissement lorsque rex signale qu'il ne peut pas atteindre cette adresse (rex nightly avec la vérification). Une rex indisponible est réessayée, puis reçoit la bibliothèque complète ; rien n'attend qu'elle réponde. Aucun scan Plex n'est envoyé lorsque `plex_server_url` correspond à cette même rex. Après chaque instantané, puis toutes les dix minutes, zurg lit les Fix Matches faits dans rex pour ses releases et conserve chacun comme l'identifiant défini à la main pour cette release, sauf si vous en avez défini un autre depuis la page de gestion ; DMM place alors la release selon cet identifiant. Pour donner à un répertoire ses propres bibliothèques dans rex, définissez [`rex_shows`, `rex_movies`, `rex_music` ou `rex_photos`](#directory-options) sur ce répertoire. Laissez `rex_url` vide si vous n'utilisez pas rex. |
| `rex_feed_token` | string | `""` | Uniquement pour une rex démarrée avec `REX_FEED_TOKEN` : le même jeton, que zurg envoie alors à chaque envoi. Laissez-le vide pour une rex démarrée sans jeton. |
| `rex_source` | string | `"zurg"` | Le nom de source sous lequel rex connaît ce zurg. Donnez à chaque zurg qui alimente la même rex son propre nom. |
| `rex_snapshot_every_hours` | int | `6` | Fréquence à laquelle la bibliothèque complète est à nouveau poussée vers rex, ce qui répare ce qu'un envoi manqué a laissé derrière lui. La valeur par défaut convient à toutes les configurations. |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### Watchlist

Ajoutez quelque chose à votre watchlist Plex et zurg le récupère. Chaque nouvel élément de la liste est recherché sur vos indexeurs. Un indexeur Newznab fournit un NZB. Il est déposé dans le backend Usenet exactement comme une capture Sonarr ou une lecture Stremio. Les trois partagent les mêmes règles de nommage afin de se retrouver les captures des autres au lieu de les dupliquer. Un indexeur Torznab fournit un torrent. Il n'est ajouté à un compte debrid que si ce compte l'a déjà en cache. `prefer` décide lequel est essayé en premier parmi les releases de même résolution. Un film devient une seule release. Une série est acquise saison par saison, et les packs de saison passent avant les épisodes isolés. Une saison pour laquelle personne n'a publié de pack retombe sur les épisodes isolés trouvés par la recherche, la meilleure release pour chacun. L'élément ne quitte la watchlist qu'une fois la release correspondante vérifiée, et seulement si `remove_after_grab` le permet. Les échecs restent sur la liste. Ils sont retentés après 5, 10 et 15 minutes, puis après une heure, puis à intervalles de plus en plus espacés, et un titre en échec depuis deux semaines est mis en pause jusqu'à ce que vous le reprenniez sur la page d'acquisition. Voir [persistance et reprise](../guides/acquisition.md#persistence-and-recovery).

Il faut un `plex_token` et au moins un indexeur. Sans liste propre, il emprunte celle de l'addon Stremio. Le moniteur communique avec le service cloud de Plex, donc `plex_server_url` n'est pas requis. Les NZB nécessitent un fournisseur `nzb` ou `torbox_nzb` sur la même instance. Les torrents nécessitent un compte debrid qui les accepte. L'un ou l'autre suffit.

Chaque option ci-dessous se trouve sur la page de configuration sous **Plex Watchlist**, liste des indexeurs comprise. Le tableau de bord écrit ce bloc plutôt que les anciennes clés plates, et désactiver le moniteur là-bas efface aussi `plex_watchlist_enabled`, car cette clé est combinée au commutateur. `remove_after_grab` et `only_new_items` nécessitent un redémarrage. Une entrée `acquisition.sources` de `type: plex_watchlist` remplace le commutateur de ce bloc, `check_every_secs`, `remove_after_grab` et `only_new_items`, même lorsque l'entrée est désactivée. Réglez donc ces valeurs sur l'entrée si vous en avez une ; si elles en sont absentes, ce sont les valeurs par défaut qui s'appliquent, et non celles indiquées ici.

| Option | Type | Par défaut | Description |
|--------|------|---------|-------------|
| `enabled` | bool | `false` | Démarre le moniteur. L'ancienne clé `plex_watchlist_enabled` reste prise en compte. |
| `check_every_secs` | int | `60` | Fréquence d'interrogation de la watchlist sur le service cloud de Plex. |
| `indexers` | list | `[]` | Indexeurs à interroger, chacun avec `name`, `url`, `api_key` et, en option, `api_path` et `type`. `type: torznab` désigne un indexeur de torrents. Absent, la valeur est `newznab`. Une entrée sans `url` ou sans `api_key` n'est pas interrogée. Dans `acquisition.indexers`, un indexeur Torznab qui n'exige aucune clé, comme Zilean, peut omettre `api_key`, et zurg signale au démarrage les entrées qu'il n'interroge pas. Même structure que `stremio.indexers`, qui est reprise intégralement lorsque cette liste est vide. |
| `prefer` | string | `"usenet"` | Le type essayé en premier lorsqu'un NZB et un torrent de même résolution pourraient convenir. La résolution décide d'abord, donc un torrent en 2160p passe avant un NZB en 1080p. `usenet` essaie les NZB en premier, `torrents` les torrents en premier, et `best` laisse le seul classement décider. Voir [Newznab et Torznab](../guides/acquisition.md#newznab-and-torznab). |
| `max_size_gb` | int | `0` | Les releases plus volumineuses sont écartées pour les films et les épisodes isolés, ainsi que les packs de saison dont un épisode dépasse cette taille. `0` signifie aucune limite, donc `best` prend un remux de disque complet. zurg vérifie à nouveau la taille dans le NZB lui-même, si bien qu'une publication dont l'indexeur n'a pas indiqué la taille, ou l'a indiquée de façon erronée, est soumise à la même limite. Un torrent dont l'indexeur n'a pas indiqué la taille est accepté. |
| `max_season_size_gb` | int | `0` | Plafond pour chaque saison qu'un pack de saison contient, par saison désignée. `0` signifie aucune limite : un pack n'est soumis qu'à `max_size_gb` par épisode, lorsque cette valeur est définie, de sorte que le remux d'une longue saison compte toujours. |
| `quality` | string | `"best"` | Release retenue : `best` (résolution d'abord, puis taille), `4k`, `1080p`, `720p` (préfère cette résolution, sinon revient à best) ou `smallest`. L'ancienne clé `watchlist_quality` reste prise en compte. Une seule valeur ici ; seul `acquisition.quality` accepte une liste (voir [Sources d'acquisition](#acquisition-sources)). |
| `remove_after_grab` | bool | `true` | Retire un titre de votre watchlist Plex une fois la release récupérée par zurg vérifiée. Un titre dont la release était déjà dans la bibliothèque reste sur la liste. Plex ne conserve aucune trace d'une entrée retirée ; mettez `false` si vous voulez garder la liste. |
| `only_new_items` | bool | `true` | Au premier lancement, les éléments déjà présents dans la liste sont laissés de côté et seuls ceux ajoutés ensuite sont récupérés. `false` parcourt aussi la liste existante. S'applique une seule fois par source, à sa première exécution. |

`exclude_words` n'a pas de copie dans ce bloc. Pour écarter des mots comme `DV` ou `HDR10+` des récupérations de la watchlist, ajoutez un bloc `acquisition:` ne contenant que `exclude_words`, ou réglez **Exclude Words** sur la page de configuration du tableau de bord, qui écrit ce bloc (`POST /config` avec la clé `acquisition_exclude_words` ; `acquisition_prefer_words` pour `prefer_words`). Tous les réglages ci-dessus s'appliquent toujours. Voir [exclure des releases par leur nom](../guides/acquisition.md#excluding-releases-by-name).

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### Sources d'acquisition {#acquisition-sources}

`acquisition.sources` liste les services pour lesquels zurg acquiert du contenu, chacun sur la file d'attente partagée décrite dans [sources d'acquisition](../guides/acquisition.md). Les réglages de recherche (`indexers`, `quality`, `prefer`, `max_size_gb`, `max_season_size_gb`) se trouvent à côté de `sources` dans le bloc `acquisition:` et reprennent les valeurs du bloc `watchlist:` au-dessus si absents. Seul `acquisition.quality` accepte aussi une liste de résolutions, comme `[1080p, 4k]` : chaque film et chaque épisode de série de la liste de souhaits DMM est alors conservé en une copie par résolution, tandis que chaque autre source prend la résolution la plus élevée de la liste comme unique `quality`. Voir [une copie par résolution](../guides/acquisition.md#a-copy-at-each-of-several-resolutions).

Le bloc accepte aussi `concurrency` (par défaut `8`, de `1` à `200`), le nombre de titres recherchés, vérifiés et placés en même temps, et `indexer_concurrency` (par défaut `3`, de `1` à `16`), le nombre d'appels simultanés vers un même indexeur ; gardez cette dernière valeur basse lorsqu'une clé d'indexeur est partagée.

`pause_while_streaming` (booléen, par défaut `false`) ne lance aucune nouvelle tâche d'acquisition pendant que zurg diffuse un film ou un épisode, ni pendant dix secondes après la dernière lecture. Les tâches déjà en cours se terminent. **Nécessite un redémarrage.** Voir [suspendre les téléchargements pendant le visionnage](../guides/acquisition.md#pausing-downloads-while-you-watch).

`best_first` ne concerne que le bloc `acquisition:` et est désactivé par défaut. Activé, il fait suivre à la première capture d'une source `radarr` ou `sonarr` l'ordre de préférence du profil de qualité. La meilleure résolution autorisée passe en premier. Tout ce qui atteint ou dépasse le seuil (cutoff) compte comme le seuil. Lorsqu'une version échoue, zurg descend dans le profil. Désactivé, un film prend la version autorisée la moins coûteuse à vérifier, et une série prend celle que `quality` classe en premier. La passe de mise à niveau vise ensuite le seuil. La meilleure version est plus souvent un grand ensemble d'archives, donc le premier fichier arrive généralement plus tard. Voir [prendre d'abord la meilleure version du profil](../guides/acquisition.md#taking-the-profiles-best-first).

`upgrades` ne concerne que le bloc `acquisition:` et est activé par défaut ; `upgrades: false` le désactive. Un film de la liste de souhaits DMM dont la version annonce une résolution inférieure à celle visée par `quality` reste sur la liste, et zurg récupère une meilleure version dès qu'elle sort. L'ancienne copie est supprimée si zurg l'avait récupérée (un torrent du compte auquel zurg l'a ajouté, ou un NZB du dossier de surveillance), et conservée si elle était déjà la vôtre. Voir [liste de souhaits DMM](../guides/acquisition.md#dmm-wanted-list).

`exclude_dv_only` (booléen, par défaut `false`) ignore les [versions Dolby Vision sans étiquette HDR](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr). Retirez DV de `exclude_words` pour autoriser les hybrides.

`exclude_disc_images` (booléen, par défaut `false`) ignore les [disques complets](../guides/acquisition.md#excluding-full-discs) d'après le nom de la version, et vérifie les fichiers sélectionnés après une capture.

`exclude_words` (liste, vide par défaut) existe aussi et n'a pas de repli sur `watchlist:`. Une version dont le nom contient l'un de ces mots n'est jamais prise, quelle que soit la source. La correspondance se fait sur le mot entier et ignore la casse, donc `DV` ne capture pas `DVDRip`. `DV`, `DoVi` et `Dolby Vision` comptent pour un seul mot, de même que `HDR10+` et `HDR10Plus`. `HDR10` et `HDR10+` sont des mots différents. Une entrée sans lettre ni chiffre est refusée au démarrage. Les règles complètes et leur combinaison avec les profils Radarr et Sonarr sont décrites dans [exclure des versions par leur nom](../guides/acquisition.md#excluding-releases-by-name).

`require_words` (liste, vide par défaut) fait l'inverse : une capture automatique ne prend qu'une version dont le nom contient au moins un de ces mots, avec la même correspondance. Pour les remux uniquement, réglez `require_words: [REMUX]`. Cela désactive aussi le repli de flux pour les films. **Require Words** sur le tableau de bord le modifie dès la recherche suivante, sans redémarrage. Voir [exiger des mots dans les noms de versions](../guides/acquisition.md#requiring-words-in-release-names).

`prefer_words` (liste, vide par défaut) se trouve à côté, avec la même correspondance, et sans repli non plus. Une version dont le nom contient l'un de ces mots, comme un groupe de release, passe en premier parmi les versions de sa résolution, celle du premier mot avant celle du second. Cela ne passe jamais avant une résolution, et si aucune version ne contient ces mots, zurg prend ce qu'il aurait pris de toute façon. Voir [préférer des versions par leur nom](../guides/acquisition.md#preferring-releases-by-name).

`rank_groups` (booléen, par défaut `true`) classe les versions d'une résolution selon la qualité habituelle des versions de leur groupe, d'après les niveaux des [TRaSH Guides](https://trash-guides.info/) : les groupes de Tier 01 en premier, les groupes que TRaSH juge de faible qualité en dernier. Il intervient après `prefer_words` et, pour Usenet, après le téléchargement le moins coûteux, et ne place jamais une version devant une meilleure résolution. `check_streams` (booléen, par défaut `true`) lit les flux d'une version et la écarte lorsqu'ils contredisent son nom, par exemple un nom HDR sur une image 8 bits, ou un nom audio sans perte alors que seul de l'AC-3 est présent. Mettez l'un ou l'autre à `false` pour le désactiver. `rank_groups` ne s'applique pas avec `quality: smallest`, ni aux sources `radarr` et `sonarr`, dont les profils classent déjà les versions ; `check_streams` s'applique à toutes les sources. Voir [classer les versions par groupe](../guides/acquisition.md#ranking-releases-by-group) et [versions qui ne correspondent pas à leur nom](../guides/acquisition.md#releases-that-are-not-what-their-names-say).

`report_history` (booléen, par défaut `true`) indique à la liste de souhaits DMM ce qui est arrivé à chaque titre demandé : chaque version prise par zurg, chaque version récupérée ou essayée puis refusée avec la raison, et, pour une série, les épisodes diffusés que zurg possède et ceux qui lui manquent. Il envoie les noms de versions, les tailles, les dates de publication, les hashs de torrents et le SHA-256 de chaque NZB, jamais le nom d'un indexeur, un lien, le nom d'un compte ou un chemin. `upload_nzbs` (booléen, par défaut `true`) envoie à DMM un NZB que zurg a pris chez l'un de vos indexeurs lorsque DMM le demande, après avoir retiré tout sauf les fichiers, leurs articles et le mot de passe. Voir [ce que zurg indique à DMM](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title).

`youtube` (désactivé par défaut) diffuse un film de la liste de souhaits DMM qu'aucun indexeur ne propose, depuis la mise en ligne YouTube de son studio : `cookies` (un fichier de cookies d'un compte connecté, obligatoire), `ytdlp_binary` (par défaut `yt-dlp`), `js_runtime` (par défaut `node`), `channels` (identifiants de chaînes ; par défaut les chaînes des studios philippins) et `searches_per_hour` (par défaut 20). Lu au démarrage. Voir [diffuser un film depuis YouTube](../guides/acquisition.md#streaming-a-film-from-youtube).

Réglez `acquisition.max_nzb_age_days` sur un nombre positif de jours pour ignorer les publications Usenet plus anciennes que votre durée de rétention avant de les télécharger. La valeur par défaut (`0`) ne fixe aucune limite. Les torrents et les NZB sans date de publication connue restent éligibles.

`audio_languages` et `subtitle_languages` (listes, vides par défaut) existent aussi et n'ont pas de repli sur `watchlist:`. Une version n'est prise que si elle possède une piste audio, ou une piste de sous-titres, dans l'une des langues listées, lue dans ses flux et non dans son nom ; les langues placées en premier dans une liste passent avant les autres. Indiquez des codes ISO 639 (`en`, `eng`, `de`, `ger`), avec un sous-tag pour une version doublée (`es-419` pour l'espagnol latino, `es-ES` pour le castillan, `pt-BR`, `fr-CA`, `yue` pour le cantonais, `zh-Hant` pour le chinois traditionnel), ou `original` pour la langue dans laquelle TMDB indique que le titre a été réalisé, ce qui nécessite `dmm_api_key`. `audio_or_subtitles: true` (par défaut false) accepte une version possédant l'audio ou les sous-titres, au lieu des deux. Par défaut, les langues inconnues passent. Réglez `strict_languages: true` pour exiger une correspondance confirmée dans chaque vidéo principale analysée après la capture. Sans sonde vidéo exploitable, la capture est alors refusée. Voir [choisir selon la langue audio et les sous-titres](../guides/acquisition.md#choosing-by-audio-and-subtitle-language).

| Option | Type | Défaut | Description |
|--------|------|--------|-------------|
| `name` | string | obligatoire | Lettres, chiffres, `_` et `-`, unique. Identifie la file sauvegardée de la source, donc gardez-le stable. |
| `type` | string | obligatoire | `plex_watchlist`, `dmm`, `seerr`, `radarr` ou `sonarr`. `dmm` est votre [liste de souhaits DMM](../guides/acquisition.md#dmm-wanted-list), lue avec `dmm_api_key` et ajoutée sous le nom `dmm-wanted` dès que cette clé est définie ; écrivez `enabled: false` pour la désactiver. Une seule au maximum. |
| `enabled` | bool | `false` | Une source désactivée reste dans le fichier et n'est pas interrogée. Une source `radarr` ou `sonarr` désactivée est tout de même lue, en lecture seule, par la vue des doublons de la page de gestion ([vue des doublons](../guides/acquisition.md#finding-duplicate-releases)). Avec son `url` et son `api_key` renseignés, zurg lui demande comment elle importe depuis les points de terminaison de client de téléchargement de zurg, et rien d'autre ; voir [vérifier un \*arr qui n'utilise zurg que comme client de téléchargement](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client). |
| `check_every_secs` | int | `60` | Fréquence d'interrogation de la source. |
| `url` | string | | `seerr`, `radarr` et `sonarr` : l'URL de base HTTP(S) du service, sans identifiants, requête ni fragment. Une URL de base et un `/api/v1` final (Seerr) ou `/api/v3` (Radarr, Sonarr) sont acceptés. |
| `api_key` | string | | `seerr`, `radarr` et `sonarr` : la clé API du service. Envoyée dans un en-tête, jamais dans une URL, et masquée dans les journaux et configurations partagés. |
| `library_path` | string | `mount_path` + `/__magic__` | `radarr` et `sonarr` uniquement : l'emplacement où l'\*arr voit le répertoire `__magic__` de zurg, par exemple `/data/zurg/__magic__` pour un conteneur qui monte zurg sur `/data/zurg`. Un dossier de film ou de série placé sous ce chemin est déposé au même chemin relatif dans `__magic__` ; un dossier ailleurs est ignoré. Doit être absolu ; les chemins Windows comme `Z:\__magic__` sont acceptés. zurg compare aussi ce chemin à l'emplacement où l'\*arr voit le dossier de téléchargement d'un client de téléchargement zurg, et signale une disposition qui rend les imports des copies ; voir [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `remove_after_grab` | bool | `true` | `plex_watchlist` uniquement ; sans effet pour `seerr`, `radarr` et `sonarr`. |
| `only_new_items` | bool | `true` | `plex_watchlist` uniquement ; sans effet pour `seerr`, `radarr` et `sonarr`, dont les éléments demandés constituent toujours du travail à faire. |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Maintenance de la bibliothèque Plex (même hôte uniquement) {#plex-library-maintenance-same-host-only}

Ces fonctions nécessitent que Plex soit installé sur la même machine que zurg, car elles lisent directement son fichier de base de données. `plex_server_url` est souvent un autre hôte ou un autre conteneur, et aucun point de terminaison HTTP ne peut fournir ce fichier. Elles sont donc pilotées par un chemin explicite et restent désactivées tant que vous n'en avez pas défini un.

zurg ne fait que **lire** cette base de données, via un accès en lecture seule. Il ne l'écrit jamais et n'arrête jamais Plex. Le seul fichier qu'il crée est un instantané dans son propre dossier `data/plex-backups/`, jamais dans le répertoire de Plex.

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `plex_database_path` | string | `""` | Chemin complet vers `com.plexapp.plugins.library.db`. Une valeur vide désactive toutes les fonctions de cette section. Si rex est le serveur Plex, zurg ne fait aucun instantané et ne lance aucun nettoyage de la corbeille, car rex n'a pas de base de données de ce type. |
| `plex_sqlite_binary` | string | emplacement d'installation de Plex : `/usr/lib/plexmediaserver/Plex SQLite` sous Linux, `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite` sous macOS, `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` sous Windows | Plex embarque sa propre version de SQLite. Un `sqlite3` standard peut échouer sur cette base de données, voire l'endommager. |
| `plex_backups_keep` | int | `5` | Nombre d'instantanés conservés. Chacun a la taille de la base de données entière. Une valeur explicite de `0` observe sans jamais faire d'instantané. |
| `plex_backups_every_mins` | int | `15` | Délai minimal entre deux instantanés, pour qu'un zurg qui redémarre en boucle ne copie pas la base à chaque redémarrage. |
| `plex_trash_sweep_every_mins` | int | non défini (voir la note) | Fréquence de suppression des entrées Plex dont les fichiers ont disparu du montage. Si la valeur n'est pas définie, zurg décide : la suppression tourne toutes les 60 minutes lorsque rien d'autre ne vide la corbeille de Plex, et s'arrête lorsque Plex la vide encore. Une valeur explicite de `0` désactive la suppression de zurg et vous laisse la corbeille à gérer (le tableau de bord affiche la valeur non définie comme un champ **Auto** vide, et `0` comme `0`) ; une valeur négative désactive entièrement le nettoyage, réparation comprise. `0` ne rend **pas** à Plex le vidage de sa propre corbeille, ce qui relève de `plex_settings_ignore` et de l'interrupteur **Let Plex Empty Its Own Trash** du tableau de bord. Voir [Qui vide la corbeille](../guides/plex.md#who-empties-the-trash). |
| `plex_trash_sweep_max_items` | int | `50` | Nombre maximal d'entrées qu'un nettoyage peut supprimer. Si ce seuil est dépassé, le nettoyage est interrompu sans rien supprimer. |
| `plex_trash_sweep_max_percent` | int | `10` | Part maximale d'une bibliothèque Plex qu'un nettoyage peut supprimer, en pourcentage de ses films et épisodes, éléments en corbeille compris, arrondie au supérieur afin qu'une bibliothèque de deux éléments ou plus puisse en perdre un. Une bibliothèque qui dépasse sa part, ou dont toutes les entrées sont supprimables (y compris une bibliothèque d'un seul élément), conserve toutes ses entrées pour ce nettoyage, les autres bibliothèques étant nettoyées normalement. |
| `plex_trash_sweep_min_age_days` | int | `14` | Durée pendant laquelle une entrée garde son icône rouge de corbeille avant que le nettoyage ne puisse la supprimer. C'est la valeur de repli pour les entrées sur lesquelles zurg n'a pas de verdict. Une version que zurg sait définitivement morte est supprimée sans attendre, tandis qu'une version encore en cours de réparation reste en place quel que soit son âge. Une valeur explicite de `0` supprime dès que les autres garde-fous le permettent. |

**Pourquoi des instantanés**, alors que Plex réalise déjà une sauvegarde chaque nuit : le danger vient d'un montage perturbé pendant que Plex analyse une bibliothèque, ce qui peut la vider en quelques secondes. Une sauvegarde nocturne peut alors dater de 24 heures, alors qu'un instantané pris juste avant que zurg ne touche au montage ne date que de quelques secondes.

#### Ce que le nettoyage de la corbeille ne supprimera jamais {#what-the-trash-sweep-will-never-remove}

La corbeille de Plex n'est pas une liste d'éléments que l'on peut supprimer. C'est une liste de candidats, et une grande partie d'entre eux sont faux :

- **Un élément qui a encore un fichier.** Plex marque un film entier comme supprimé dès qu'une seule de ses versions disparaît, donc un élément mis à la corbeille a souvent des versions qui fonctionnent encore. Le balayage supprime plutôt la version fantôme, ce qui fait ressortir l'élément de la corbeille avec ses collections, ses illustrations, son état de lecture et son `added_at` intacts. Si cette réparation échoue pour une raison quelconque, l'élément est **laissé tel quel** : il reste dans votre bibliothèque avec son icône de corbeille. Il n'est jamais supprimé.
- **Une série ou une saison dont les épisodes sont encore là.** Ceux-ci n'ont aucun fichier, donc rien dans le montage ne peut justifier d'en supprimer un.
- **Tout élément dont le fichier n'a pas été confirmé individuellement comme manquant**, juste avant sa suppression.

La suppression se fait élément par élément, et non avec `emptyTrash` de Plex. `emptyTrash` agit sur toute la section et supprimerait exactement les entrées ci-dessus, ce que le balayage ne doit justement jamais faire.

#### Bibliothèques qui ne sont pas sur le montage zurg {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` est un réglage unique pour tout le serveur Plex. Le désactiver pour le point de montage de zurg arrête donc aussi le vidage de la corbeille de toutes les autres bibliothèques du serveur, y compris celles sur un disque local ou un NAS. La balayage par élément ne peut pas s'en charger : zurg ne peut pas garantir qu'un fichier situé sur un autre disque a bel et bien disparu.

Chaque fois que le balayage supprime des entrées (`plex_trash_sweep_every_mins` non défini pendant que zurg laisse `autoEmptyTrash` désactivé, ou défini au-dessus de `0`), chaque passage appelle aussi **Empty Trash** de Plex pour chaque section de bibliothèque qui a quelque chose dans sa corbeille et **aucun emplacement sur, au-dessus ou en dessous de `mount_path`**. Ces sections retrouvent ainsi ce que `autoEmptyTrash` faisait pour elles avant zurg. Cette action est soumise aux mêmes garde-fous que le reste du balayage : elle n'a pas lieu pendant qu'une analyse Plex est en cours (la vérification est refaite juste avant), et seulement après l'instantané de la base de données. Une section est laissée intacte pour le passage dans les cas suivants :

- l'un de ses dossiers ne peut pas être listé ou ne contient rien, ce qui correspond à un disque démonté ;
- un élément de sa corbeille a encore un fichier accessible en lecture, ou un fichier que zurg ne peut pas lire ;
- l'un de ses dossiers se trouve sur le point de montage d'une autre instance de zurg (un `version.txt` au niveau de ce dossier ou au-dessus), que cette instance protège elle-même.

zurg ne supprime jamais, élément par élément et d'après ses propres vérifications de fichiers, les éléments situés sur un autre disque. Une **section mixte**, avec un emplacement sur le point de montage de zurg et un autre ailleurs, reste gérée par le balayage par élément : ses entrées situées sur l'autre disque restent donc dans la corbeille. Pour régler cela, créez une bibliothèque distincte pour ce disque ou videz la corbeille manuellement. `plex_trash_sweep_max_items`, `plex_trash_sweep_max_percent` et `plex_trash_sweep_min_age_days` ne s'appliquent qu'au balayage par élément ; le Empty Trash de Plex vide d'un coup la corbeille complète de la section et n'a pas de limite d'âge. zurg lit chaque dossier à partir du chemin que Plex enregistre : si Plex tourne dans un conteneur qui voit d'autres chemins que zurg, ces sections sont laissées intactes. Seules les sections de films et de séries sont vidées.

#### zurg sait déjà s'il va revenir {#zurg-already-knows-whether-it-is-coming-back}

Pour chaque fichier absent, le sweep consulte d'abord l'état de réparation de zurg avant de faire appel au minuteur.

| Verdict de zurg | Le sweep |
|---|---|
| le fichier est toujours lisible (les filtres le masquent du montage) | revient à la fenêtre d'âge |
| cassé, et la réparation n'a pas abandonné | **garde l'entrée**, quelle que soit la durée de la réparation |
| cassé avec une raison de non-réparabilité définitive (infringing, invalid, not allowed, …) | **la supprime immédiatement**, car attendre ne la fera pas revenir |
| aucun verdict : le torrent a quitté le compte entièrement, ou le chemin ne se résout pas | revient à la fenêtre d'âge |

Un élément avec plusieurs versions est jugé comme un tout : si une seule version est encore en réparation, elle garde toute l'entrée, et une entrée n'est considérée comme morte que lorsque toutes ses versions le sont. Un échec de recherche ne donne jamais le droit de supprimer : tout ce que zurg ne peut pas confirmer est traité par la fenêtre d'âge ci-dessous, comme avant.

#### L'icône de la corbeille est un statut, donc la suppression attend {#the-trash-icon-is-a-status-so-removal-waits}

Plex a trois états, et seul le du milieu se voit comme un problème :

| État | Ce que tu vois |
|---|---|
| En ligne | une entrée normale qui se lit |
| **Mis à la corbeille** | l'entrée est **toujours dans ta bibliothèque et toujours comptée**, grisée avec une **icône de corbeille rouge**, et elle ne se lit pas |
| Purgé | rien : l'entrée a complètement disparu de Plex |

L'icône de corbeille est le seul signal que du contenu a disparu, et purger l'entrée supprime aussi ce signal : l'élément n'a plus l'air cassé, il n'existe plus tout simplement. Une entrée sur laquelle zurg n'a pas de verdict est donc laissée tranquille tant qu'elle n'a pas porté l'icône pendant `plex_trash_sweep_min_age_days`. Cette période te laisse le temps de la voir et de la récupérer à nouveau ; ce qui reste cassé après coup était un déchet qui méritait d'être nettoyé.

Elle sert aussi de troisième couche de sécurité, en plus des plafonds et de la sonde de montage : un problème de montage passager se règle tout seul bien avant la fin de la période.

Le délai de grâce ne concerne **que la suppression**. Une réparation remet un élément lisible dans ta bibliothèque, donc elle a lieu au prochain balayage dans tous les cas : attendre laisserait un élément qui fonctionne porter une icône de corbeille pour rien.

Aucun de ces états ne touche aux fichiers. Le fichier avait déjà disparu du montage, c'est ce qui a créé la pierre tombale, et rien n'est jamais supprimé de ton compte debrid.

#### Quand il refuse de s'exécuter {#when-it-refuses-to-run}

- zurg ne gère pas rclone (`rclone_enabled: false`) — il ne peut pas garantir un montage qu'il ne possède pas, donc « le fichier est absent » ne veut rien dire.
- rclone ne tourne pas, ou le montage ne se lit pas. La sonde ouvre et lit un fichier au lieu d'appeler `stat`, car un `stat` répond à partir du cache de répertoires de rclone et continue de réussir longtemps après l'arrêt des lectures.
- Plex est en train de scanner. Un scan en cours décide encore de ce qui manque.
- Un plafond serait dépassé. C'est le plus important : **un montage vide mais lisible passe toutes les autres vérifications**, et fait paraître toute la bibliothèque supprimée. Dépasser `plex_trash_sweep_max_items` annule complètement le balayage et ne supprime rien. Une bibliothèque qui compte plus d'entrées supprimables que sa part `plex_trash_sweep_max_percent`, ou dont toutes les entrées sont supprimables, conserve toutes ses entrées pour ce balayage pendant que les autres bibliothèques sont balayées. Dans les deux cas, le journal l'indique.

Un instantané est pris avant toute suppression, et un échec de l'instantané annule le balayage.

> **Pour le désactiver :** définissez `plex_trash_sweep_every_mins: 0` (supprimer la clé n'est pas la même chose : zurg décide alors selon que Plex vide ou non sa propre corbeille). La modification nécessite un redémarrage de zurg. Cela désactive uniquement la suppression par zurg. Pour que Plex vide à nouveau sa propre corbeille, utilisez l'interrupteur **Let Plex Empty Its Own Trash** sur le tableau de bord, ou ajoutez `autoEmptyTrash` à `plex_settings_ignore`.

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

C'est à cet emplacement que le paquet Linux stocke la base de données. Sous macOS et Windows, écrivez le chemin complet, car zurg n'interprète pas `~` ni `%LOCALAPPDATA%`. `plex_sqlite_binary` pointe déjà par défaut vers l'emplacement d'installation de Plex sur chaque système.

| Plex sous | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Mettez un chemin Windows entre guillemets simples en YAML pour que ses antislashs restent tels quels.

> **Réglage Plex associé, hors de zurg :** désactivez **Paramètres → Bibliothèque → Vider la corbeille automatiquement après chaque analyse** dans Plex. Il est activé par défaut dans Plex et n'est pas sûr sur un montage zurg : un scan qui rencontre un montage brièvement illisible supprime définitivement la bibliothèque au lieu de la placer dans la corbeille, où elle reviendrait avec le montage. zurg le désactive lui-même avec la politique par défaut `guard`, et l'indique sur le tableau de bord et dans le journal. Si vos fichiers changent de dossier de bibliothèque et que vous avez besoin de ce nettoyage, l'interrupteur **Let Plex Empty Its Own Trash** de la page de configuration le rend à Plex, à vos risques.

### Autres intégrations {#other-integrations}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `jellyfin_server_url` | string | `""` | URL de votre serveur Jellyfin. Active les notifications de rafraîchissement de la bibliothèque lorsque zurg détecte des changements. Exemple : `http://localhost:8096` |
| `jellyfin_token` | string | `""` | Jeton d'API Jellyfin pour l'authentification. |
| `emby_server_url` | string | `""` | URL de votre serveur Emby. Active les notifications de rafraîchissement de la bibliothèque lorsque zurg détecte des changements. Exemple : `http://localhost:8096` |
| `emby_token` | string | `""` | Jeton d'API Emby pour l'authentification. |
| `dmm_api_key` | string | `""` | Votre clé d'API DMM, que [gatekeeper](https://gatekeeper.debridmediamanager.com/) affiche une fois que vous êtes sponsor. zurg s'en sert pour compléter l'identifiant IMDb des releases qui n'en ont pas (ou seulement le marqueur d'absence d'OpenSubtitles), en partant de la preuve la plus exacte vers la moins exacte : le titre pour lequel [acquisition](../guides/acquisition.md) a récupéré la release (qui conserve aussi ses identifiants TMDB et TVDB), une balise `imdb-tt…` dans le nom de la release (lues même sans clé), la correspondance établie par DMM pour le hash exact de la release, 500 hashes par requête, puis l'identification par DMM du nom de la release, celle qu'utilise sa page de bibliothèque, 500 noms par requête. Les releases Usenet ne sont identifiées que par leur nom. Une release que DMM ne peut pas nommer garde un identifiant vide, afin que le matcher de Plex puisse le compléter. Un identifiant défini par zurg lui-même (ni à la main, ni issu d'une récupération) est comparé à la correspondance DMM du hash exact de la release une fois par semaine, au démarrage et lors de la passe de placement toutes les dix minutes ; il retient la réponse de DMM lorsqu'elle nomme un autre titre et que le placement DMM indique que la réponse est sûre : DMM nomme le titre de la réponse et la place comme elle-même, et soit l'ancien identifiant se place comme le même titre (l'identifiant d'un épisode comme celui de sa série), soit le nom de la release se place comme la réponse, du même type que l'ancien identifiant, alors que l'ancien identifiant se place comme lui-même et que les deux ne sont pas des titres de même nom à un an d'écart. Sinon l'identifiant est conservé, de sorte qu'une release n'est jamais déplacée vers un remake, un reboot ou un film de même nom, de l'identifiant d'une série vers celui d'un arc, ni d'un film vers une série. La correspondance DMM tient compte des verdicts de conservation et de rejet de ses utilisateurs, de sorte qu'un identifiant d'abord deviné à tort est corrigé dès que DMM en sait davantage. Une release récupérée par acquisition est aussi soumise à DMM par son seul nom : lorsque DMM la nomme d'un autre titre que celui pour lequel elle a été récupérée, et que les deux ne sont ni deux films ni des titres de même nom, zurg donne à la release l'identifiant que DMM nomme et la place comme ce titre. Avec une clé de sponsor, une analyse demande aussi à DMM les détails média que d'autres zurg ont déjà partagés pour le hash d'une release, et les utilise pour chaque fichier dont le chemin et la taille correspondent, au lieu de le télécharger avec ffprobe. Uniquement avec une clé de sponsor, zurg partage et réutilise aussi les sondages des fichiers Usenet et des membres d'archives. Il envoie le nom de base d'origine, la taille décodée exacte, les détails des flux et une clé de contenu. Il omet l'URL de lecture et le nom personnalisé. La clé est le hash d'information du torrent pour une archive torrent, ou un hash du Message-ID du premier article pour Usenet. Les archives Usenet utilisent la clé du premier volume. DMM conserve le premier résultat pour chaque clé et chaque taille. zurg regroupe jusqu'à 100 sondages par requête et envoie au plus six requêtes par minute. Avec `rex_url` ou `magic.placement` défini, zurg demande aussi à DMM de placer chaque release, 100 releases par requête : qu'il s'agisse d'un film ou d'une série, les identifiants IMDb et TMDB du film ou de la série (et l'identifiant TVDB d'une série), ainsi que la saison et l'épisode TMDB de chaque vidéo, avec l'identifiant TMDB de l'épisode et, lorsque DMM les connaît, son identifiant TVDB (ou son identifiant IMDb si TVDB n'en a pas), grâce auxquels rex retrouve l'épisode dans Plex. Le gestionnaire de torrents affiche le placement de chaque release, avec un bouton Place again, et liste sous son filtre Unplaced ce que rien n'a placé ; son **Hold 5s: Place N Visible Again** demande à nouveau, en une seule passe en arrière-plan, le placement de chaque release affichée. Une barre à cet endroit et sur le tableau de bord compte les releases placées, non placées et en attente pendant qu'une passe s'exécute. Avec `rex_url` défini, zurg envoie le placement à rex avec chaque fichier, afin que rex puisse classer un épisode là où TMDB le situe au lieu de lire le numéro dans son nom ; un rafraîchissement place les releases qu'il ajoute avant de les classer, dans la même minute d'attente de leurs identifiants. Chaque requête de placement est attendue pendant 10 secondes, ou 25 millisecondes par fichier pour une grosse release, afin qu'un épisode parmi des centaines ne soit pas coupé. Le démarrage place le reste de la bibliothèque, et toutes les dix minutes zurg place ce qui a changé, y compris les nouvelles releases : une release associée à un autre identifiant ou renommée par son compte, ou une release contenant des fichiers sur lesquels DMM n'a pas été interrogé, dont un fichier que vous avez renommé. Une release que DMM n'a pas pu nommer, ou une vidéo qu'il n'a pas pu numéroter, est soumise à nouveau un jour plus tard. Une release dont les vidéos se trouvent dans des archives est placée d'après les membres des archives : tant que l'analyseur en cours n'a pas listé un ensemble d'archives, une release qui ne montre aucune vidéo n'est pas soumise et conserve le placement qu'elle a, et sur Usenet zurg liste un tel ensemble en arrière-plan, y compris un ensemble qu'un ancien analyseur a listé sans nommer de vidéo. Si ni l'un ni l'autre n'est défini, rien n'est placé et la colonne de placement du gestionnaire de torrents l'indique. Sans cette clé, ou tant que DMM la refuse, zurg place lui-même chaque release d'après son nom : le titre via la recherche de titres ouverte de DMM, une recherche par seconde pour chaque titre, et la saison et l'épisode d'une série d'après les noms de fichiers (`S01E02`, `1x02`). Il trouve moins de titres que DMM et numérote les épisodes comme les fichiers les nomment, et non comme TMDB le fait, ce qui diffère pour les animés et les longues séries. Un identifiant IMDb que vous définissez comme External ID d'une release est pris comme titre au lieu de lancer une recherche. Un nom sans année, sans épisode ni qualité pour terminer son titre n'est pas recherché, et un nom qui n'a rien placé n'est pas recherché à nouveau. Une clé refusée est réessayée un jour plus tard ; dès que DMM l'accepte, DMM place à nouveau ces releases. Les instantanés de torrents ordinaires et les paires hash et identifiant IMDb que le matcher de Plex trouve sont toujours envoyés à DMM, avec ou sans cette clé. Ils incluent la clé lorsqu'elle est configurée. La clé lit aussi votre [liste de souhaits DMM](../guides/acquisition.md#dmm-wanted-list) et récupère ce qui s'y trouve, et lorsqu'aucun indexeur n'est déclaré nulle part, acquisition interroge les propres indexeurs Usenet et torrent de DMM. |

Pour une collection de films dont les noms de fichiers vidéo portent des années indépendantes et ne contiennent pas de marqueurs d'épisode explicites, le placement rex identifie chaque film d'après son propre nom de fichier, au lieu d'attribuer à chaque fichier l'identifiant du premier film de la collection. Les placements existants, à l'échelle de la release, sont réexaminés par la passe de placement habituelle ; il n'est pas nécessaire de supprimer ni de rajouter le torrent. Sans clé de sponsor, chaque film utilise la même recherche titre exact/année qu'un film ordinaire, de sorte qu'un film absent de ces résultats reste non identifié plutôt que d'emprunter l'identifiant d'un autre film.

Un rip de disque Blu-ray complet placé comme un seul film (un dossier `BDMV/STREAM` contenant des flux `.m2ts`) est envoyé à rex comme ce film, une seule fois : lorsqu'un flux contient au moins la moitié de la vidéo de la release, comme le classe `__movies__`, ce flux est le film et les autres flux sont ses bonus (`kind: extra`, `extra_type: other`), afin que rex affiche un seul film avec eux comme clips, au lieu d'une ligne par flux. Un disque qui découpe son film en nombreux petits segments, un pack de films, ou un film en deux ou trois parties, sont traités comme auparavant.

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. Lecture et structure des fichiers {#3-playback--file-structure}

Contrôle les fichiers que votre serveur multimédia voit et la manière dont le contenu est diffusé en streaming.

### Mode streaming {#streaming-mode}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `disable_stream_proxy` | bool | `false` | Quand la valeur est true, une lecture du **mount** redirige vers l'URL de téléchargement propre au compte au lieu de passer par zurg. Le client doit alors joindre directement le fournisseur. **Les URL TorBox contiennent la clé API complète : n'activez cette option que pour les clients à qui vous donneriez cette clé.** Sans effet pour les octets assemblés localement, comme pour Usenet. |
| `redirect_providers` | list | `[]` | La même redirection, mais uniquement pour les fournisseurs listés : chaque entrée est un type de fournisseur (`torbox`, `realdebrid`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`) ou le `name` d'un compte, et le reste continue de passer par le proxy. Real-Debrid signale un compte dont les liens sont ouverts depuis plusieurs adresses en même temps : un mount partagé peut donc passer par le proxy pour Real-Debrid tout en distribuant des liens TorBox. Un lien TorBox contient la clé API du compte, donc un client qui reçoit la redirection détient cette clé ; ne transmettez les liens TorBox qu'aux clients à qui vous donneriez la clé. Un type couvre tous les comptes de ce type, et un compte sans `name` prend le nom de son type : `[realdebrid]` redirige donc chaque compte Real-Debrid. `disable_stream_proxy: true` redirige tous les fournisseurs quoi qu'il arrive, et un backend servi localement n'est jamais redirigé. Comme `disable_stream_proxy`, cette option ne concerne que les lectures du mount : un `.strm` reçoit toujours le lien propre au fournisseur, donc une bibliothèque servie par des fichiers `.strm` n'en profite pas (voir [Ce que `disable_stream_proxy` touche et ce qu'il ne touche pas](#what-disable_stream_proxy-does-and-does-not-reach)). |
| `serve_strm_files` | bool | `false` | Quand la valeur est true, zurg sert des fichiers `.strm` à la place des vrais fichiers vidéo dans le mount WebDAV. Jellyfin, Emby et Kodi lisent le fichier `.strm` pour obtenir l'URL de streaming. Les bibliothèques films et séries de Plex ne lisent pas du tout les fichiers `.strm` : laissez donc cette option désactivée pour Plex et pointez plutôt ses bibliothèques vers les fichiers vidéo montés, idéalement `__magic__/__movies__` et `__magic__/__shows__`, que [`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) classe sous des noms que Plex reconnaît. **Important :** une fois activée, les vrais fichiers vidéo sont masqués et remplacés par des entrées `.strm`. |
| `save_strm_files` | bool | `false` | Quand la valeur est true, zurg écrit des fichiers `.strm` dans un répertoire `strm/` placé à côté du binaire zurg. Utile si vous voulez des fichiers STRM persistants sur le disque (par exemple pour un import manuel dans un serveur multimédia). Utilise `base_url` pour les URL contenues dans les fichiers. Seuls les fichiers qu'un lecteur peut ouvrir reçoivent un `.strm` : vidéo et audio reconnus, plus tout ce que nomme `addl_playable_extensions`. Les sous-titres, affiches, NFO et volumes PAR2 restent donc hors de l'export, et ceux qu'une ancienne version aurait écrits dans ce répertoire sont supprimés au prochain parcours de la release. Un `.strm` dont l'URL ne correspond plus, parce que `base_url` a changé ou qu'une ancienne version l'a écrit, est réécrit sur place au prochain démarrage, ou immédiatement si `base_url` est modifié depuis le tableau de bord. Les fichiers déjà conformes ne sont pas touchés, afin qu'un serveur multimédia ne relise pas tout le dossier à chaque analyse. |
| `strm_placed_names` | bool | `false` | Avec `save_strm_files`, `magic.placement` et une `dmm_api_key` de sponsor, enregistre aussi un `.strm` pour chaque release [que `__magic__` classe par titre](../guides/magic.md#__movies__-and-__shows__-sorted-by-title), sous les noms sous lesquels elle est classée, avec son `.nfo` à côté : `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` et `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm` (`__anime__` aussi avec `magic.anime`). Pointez une bibliothèque Films de Jellyfin ou Emby sur `strm/__magic__/__movies__` et une bibliothèque Séries sur `strm/__magic__/__shows__`, plutôt que sur tout `strm/`, qui contient aussi chaque release sous son propre nom. Chaque `.strm` contient la même URL que celui portant le nom de la release, et l'arborescence suit les dossiers triés : un titre replacé est déplacé, une meilleure release reprend le nom, un fichier supprimé via le mount ou dont la release quitte la bibliothèque perd son `.strm`, et un dossier resté vide disparaît. Ce qui n'a été classé par rien reste uniquement dans les dossiers nommés d'après la release, et un fichier qu'un serveur multimédia enregistre ici (illustration, son propre `.nfo`) n'est pas touché. Désactivée, ou avec `magic.placement` ou la clé absente, l'arborescence est supprimée au prochain démarrage. Deux releases d'un même film ou épisode forment un seul `.strm`, celui de la meilleure release, comme dans `__magic__`. |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**Gardez les lectures du mount passées par le proxy (valeur par défaut) pour une lecture partagée sur debrid.** Real-Debrid suit l'IP publique de chaque téléchargeur ; une utilisation de ce compte depuis plusieurs IP publiques déclenche un avertissement de partage, même quand le téléchargement réussit. Gardez toutes les utilisations de ce compte sur une seule IP publique, y compris les sondes et conversions côté serveur, pas seulement les téléchargements des lecteurs. Les URL de téléchargement TorBox contiennent la clé API complète dans `?token=` : une redirection donne donc à chaque client et à chaque utilisateur partagé l'accès au compte, suppression comprise, et les journaux du lecteur ou l'historique du navigateur peuvent la conserver. Ne transmettez pas de liens TorBox à des clients non fiables.

Ces risques s'appliquent à la fois aux redirections du mount avec `disable_stream_proxy: true` et aux redirections `/strm/`. Garder `disable_stream_proxy: false` ne rend **pas** la lecture des `.strm` passée par le proxy, ni sûre pour un partage à distance.

#### Ce que fait et ne fait pas `disable_stream_proxy` {#what-disable_stream_proxy-does-and-does-not-reach}

Elle régit le montage. Elle n'atteint pas le point de terminaison `/strm/`, quel que soit le backend :

| Lecture via | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| Montage, proxy activé (par défaut) | proxifié via zurg | proxifié |
| Montage, proxy désactivé | `302` vers l'URL du compte | proxifié — il n'existe aucune URL vers laquelle rediriger |
| Un fichier `.strm`, quel que soit le réglage | `307` vers l'URL du compte | proxifié |

Un `.strm` est ouvert par un lecteur avec lequel zurg n'a aucune session, donc le point de terminaison ne peut que fournir une URL que le lecteur peut récupérer lui-même : activer le proxy ne fait pas repasser ce trafic par zurg. La conséquence à connaître : les lectures qui arrivent depuis des fichiers `.strm` ne donnent lieu à aucun suivi de bande passante, à aucun basculement en cours de flux vers un autre compte, ni à aucune détection de liens cassés, alors qu'une lecture via montage bénéficie de tout cela. Une bibliothèque servie principalement via `.strm` ne voit donc pas grand-chose de `disable_stream_proxy`, quel que soit le réglage.

`serve_strm_files` et `disable_stream_proxy` sont indépendants, contrairement à ce que disaient les anciennes versions de cette page. Un `.strm` est servi comme du texte avant même qu'une décision de streaming soit prise, donc les deux peuvent être activés ensemble. Toutefois, avec `serve_strm_files` activé, chaque lecture arrive au point de terminaison `/strm/`, c'est-à-dire exactement la ligne du tableau où `disable_stream_proxy` ne change rien.

Lors de la lecture d'un `.strm` monté, zurg vérifie d'abord le nom de fichier généré.
Par exemple, `Interview.strm` ouvre `Interview.mkv` même si
`Interview 2.mkv` se trouve dans le même dossier. Les anciens liens utilisant le nom complet du fichier média ou un préfixe plus court fonctionnent toujours, tant qu'ils identifient un seul fichier.
Si deux fichiers génèrent le même nom de lien, donnez à l'un d'eux un nom distinct avant d'ouvrir le lien.

### Filtrage et détection des fichiers {#file-filtering--detection}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | Extensions de fichiers que zurg doit traiter comme des médias lisibles, en plus des formats vidéo/audio intégrés. Les points, les guillemets et la casse sont normalisés par le tableau de bord. Ajoutez des extensions comme `m3u` ou `cbz` si vous voulez que ces fichiers soient visibles et sélectionnables. |
| `force_select_playable_files` | bool | `false` | Quand la valeur est true, zurg sélectionne automatiquement tous les fichiers lisibles d'un torrent, même s'ils n'étaient pas sélectionnés à l'origine. Fonctionne avec les extensions vidéo intégrées et avec `addl_playable_extensions`. Utile quand des torrents contiennent des fichiers vidéo non sélectionnés auxquels vous voulez accéder. |
| `delete_torrent_if_extensions_found` | list | `[]` | Si un fichier d'un torrent possède l'une de ces extensions, le torrent entier est supprimé de RD. Utile pour supprimer automatiquement les torrents contenant du contenu indésirable, comme des archives `.rar` (pas celles extraites par RD) ou des fichiers `.zipx`. |
| `stream_compressed_archives` | bool | `true` | Diffuse un fichier contenu dans une archive compressée en le décodant au fur et à mesure de sa lecture. Le décodeur utilise une fenêtre de taille limitée en mémoire. Mettez `false` pour refuser les archives compressées comme le faisaient les anciennes versions. |

Les formats lisibles intégrés sont `.avi`, `.flv`, `.m2ts`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpg`, `.mpeg`, `.ts`, `.webm`, `.wmv`, `.mp3`, `.flac`, `.m4a` et `.m4b`.

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### Métadonnées et nommage {#metadata--naming}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `retain_folder_name_extension` | bool | `false` | **Déprécié, sera supprimé.** Quand c'est true, le nom du dossier est le `Name` du compte tel quel, extension comprise, au lieu de `OriginalName` avec `.mp4` puis `.mkv` retirés en fin de nom. Ça ne s'applique que quand `Name` contient `OriginalName` comme sous-chaîne ; partout ailleurs, le retrait se fait quand même. `retain_rd_torrent_name` est vérifié en premier et le masque complètement. |
| `retain_rd_torrent_name` | bool | `false` | **Déprécié, sera supprimé.** Quand c'est true, le nom du dossier est le `Name` du compte (le `filename` de Real-Debrid) ; quand c'est false, c'est `OriginalName` (`original_filename`), le nom déclaré par le torrent lui-même. Ça compte pour un pack avec un seul fichier sélectionné : Real-Debrid réduit `filename` au nom de base de ce fichier, alors que `original_filename` reste le nom du pack. Donc **`false` donne le nom du pack et `true` donne le nom du fichier individuel**. |
| `ignore_renames` | bool | `false` | Quand c'est true, zurg ignore toutes les métadonnées de renommage dans les torrents et utilise les noms de fichiers d'origine. Activez ça si les fichiers renommés posent problème à la correspondance de votre serveur média. Pas déprécié. |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

Les deux options dépréciées indexent la bibliothèque sur `Name`, que le compte réécrit
en coulisse ; les valeurs par défaut l'indexent sur le nom déclaré par le torrent, que le
compte laisse tranquille. Activer l'une ou l'autre affiche un avertissement au démarrage, et sur
une instance qui sert Sonarr ou Radarr (un bloc `sabnzbd:` ou `qbittorrent:`), les
valeurs par défaut sont les seules correctes — une clé d'accès qui change après un import
fait perdre la release. Le comportement ne change pas dans cette version : personne ne voit ses noms de dossiers bouger.
`docs/naming.txt` contient l'ensemble complet des règles de nommage.

### Écritures sur le montage {#mount-writes}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `dav_allow_rename` | bool | `true` | Quand la valeur est false, un WebDAV MOVE passant par le montage est refusé avec un 403. Activé par défaut : renommer un torrent ou un fichier est précisément à quoi sert le montage en écriture, et ça ne détruit rien. |

**Un WebDAV DELETE passant par le montage est toujours accepté : il n'existe aucune clé pour ça.** Il supprime un fichier de la bibliothèque et, une fois qu'il ne reste plus rien, la release de chaque compte debrid qui la contient. Sachez ce que ça coûte avant de brancher un programme d'écriture sur le montage : rclone envoie un fichier écrasé sous forme de DELETE suivi d'un PUT. Donc tout ce qui réécrit un fichier sur place (un écrivain de `.nfo`, un passage de trickplay, un renommage \*arr, un `touch` malencontreux) supprime le contenu au lieu de le remplacer. Et le montage utilise les propres identifiants de rclone, si bien que l'authentification ne peut pas distinguer les deux cas. Seul le refus de la moitié PUT empêche cette séquence de se terminer silencieusement. `mount_read_only: true` est ce qui empêche un DELETE d'atteindre zurg.

Une écriture refusée répond **403** et journalise la clé de config qui l'autoriserait. Ainsi, un client dont l'écriture ne fonctionne plus indique la raison dans `logs/zurg.log`.

Une conséquence à connaître : quand un programme écrit via le montage FUSE, le cache VFS de rclone garde la copie modifiée et réessaie l'envoi refusé selon un backoff. Le montage affiche le fichier modifié localement tant que cette entrée de cache n'est pas supprimée, alors que le fichier côté serveur reste intact pendant tout ce temps. `mount_read_only: true` évite complètement ce problème en faisant échouer l'écriture au niveau du noyau, avant que rclone ne mette quoi que ce soit en cache.

```yaml
dav_allow_rename: true
```

Voir aussi `mount_read_only`, qui fait refuser l'écriture par le noyau avant qu'elle n'atteigne zurg.

### Cache de la liste des répertoires {#directory-listing-cache}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | Lorsque la valeur est true, chaque listing de répertoire est recalculé entièrement à chaque requête. Laisse-le désactivé : avec l'option activée, un `PROPFIND Depth:1` de `__all__` recalcule toute la bibliothèque à chaque demande (mesuré à 59 ms pour 6,120 releases, 121 ms pour 2,636 releases Usenet, 148 ms pour `__magic__/__all__`), et un scan du serveur média redemande le même listing encore et encore. |

```yaml
disable_listing_cache: false
```

Le cache garde le dernier rendu de chaque répertoire de premier niveau, un par variante de montage (`/dav`, `/infuse`, `/http`), et le renvoie jusqu'à ce que la bibliothèque change. Ce qui compte comme un changement n'est pas une supposition : ce sont exactement les événements qui font déjà oublier à rclone sa propre copie en cache du même listing (une release ajoutée, supprimée, renommée, reclassée, un fichier qui casse ou qui se répare), et rclone garde ces listings pendant **douze heures**. Donc un listing servi d'ici n'est jamais plus ancien que celui que le montage sert déjà, et il y a en plus un plafond strict de 60 secondes, par précaution.

`__magic__/__all__` (le miroir, et le seul listing de l'espace de noms qui vaut la peine d'être mis en cache, puisque la racine au-dessus ne contient que le miroir et quelques entrées) suit en plus le layout stocké. Donc un import \*arr invalide ce seul listing et laisse intact le rendu de tous les autres répertoires. `__downloads__` et les requêtes `Depth: 0` ne sont pas mises en cache du tout.

Les réponses portent un en-tête `X-Zurg-Listing: hit` ou `miss`, pour qu'une installation en service puisse être mesurée :

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`, un répertoire que vous pouvez organiser {#__magic__-a-directory-you-can-organise}

Chaque autre répertoire est un filtre enregistré — une version se trouve dans `movies` parce qu'elle correspond au filtre movies — donc il n'existe nulle part dans la bibliothèque où *placer* quelque chose. `__magic__` fait exception : `__magic__/__all__` est une copie exacte de `__all__` et la racine à côté vous appartient, et tout élément peut être déplacé hors du miroir vers n'importe quel autre emplacement de l'espace de noms. Un déplacement réécrit une ligne de `data/magic.journal`, compactée dans `data/magic.json` ; aucun octet ne bouge, aucun torrent n'est renommé, et les lignes sont indexées sur le hachage de contenu de la version, de sorte qu'une réparation qui reconstruit la version ne fait pas perdre le lieu où vous l'avez rangée. C'est ce qui permet à Radarr et Sonarr d'importer par renommage plutôt que par copie.

Le guide complet, incluant ce qui survit à une réparation et ce que signifie chaque refus, se trouve dans [docs/magic.md](../guides/magic.md).

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `magic.enabled` | bool | `false` | Sert `__magic__`. Désactivé par défaut : c'est une arborescence accessible en écriture, et un \*arr pointant sur la mauvaise racine peut réorganiser une bibliothèque. Sans aucun déplacement, son propre `__all__` se lit exactement comme celui de la bibliothèque. |
| `magic.placement` | bool | `false` | Avec un `dmm_api_key` de sponsor, classe dans `__movies__` et `__shows__`, selon ce que DMM a placé comme tel, chaque version que Sonarr et Radarr ne gèrent pas, en tant que placements propres, ce qui la retire de `__all__` (voir [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Désactivé par défaut, afin qu'un outil lisant `__all__` continue de trouver ses versions. Désactivé à nouveau, le prochain démarrage reprend chaque version classée par zurg et la remet dans `__all__` ; ce qu'un \*arr ou un client a placé reste en place. Nécessite un redémarrage. |
| `magic.anime` | bool | `false` | Avec `magic.placement`, classe dans `__anime__` plutôt que dans `__shows__` les séries que DMM a placées comme anime (TMDB les liste comme animation, en japonais, produites au Japon), afin qu'un serveur multimédia puisse les garder dans une bibliothèque distincte (voir [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Les films, y compris les films d'animation, restent dans `__movies__`. Activer ou désactiver cette option déplace ces séries entre `__shows__` et `__anime__`, donc entre les bibliothèques de votre serveur multimédia. Définie sans `magic.enabled` ni `magic.placement`, elle ne fait rien, et zurg le signale au démarrage. Nécessite un redémarrage. |
| `magic.allow_delete` | bool | `false` | Lorsqu'elle est à true, une requête DELETE sur un **fichier** sous `__magic__` supprime aussi le contenu, comme une requête DELETE sur le point de montage le fait toujours. Désactivée par défaut, une suppression ne fait que masquer : l'entrée quitte `__magic__` mais reste dans `__all__` et dans chaque répertoire de filtre. Un dossier de version ou un répertoire ne supprime jamais de contenu, quelle que soit la valeur de cette option — Sonarr supprime le dossier de tâche après chaque import. Supprimer une vidéo ou une entrée à l'intérieur d'une archive supprime aussi toute sa version, une fois que plus rien sous `__magic__` n'en utilise une partie. |
| `magic.sidecar_max_mb` | int | `32` | La plus grande taille d'un fichier unique autre qu'un fichier vidéo ou audio qu'un client peut `PUT` dans `__magic__`. Au-delà, l'écriture est refusée avec **413**. Les fichiers multimédias sont acceptés quelle que soit leur taille : c'est un \*arr qui importe par copie, et les refuser perd le fichier (voir ci-dessous). |
| `magic.sidecar_budget_mb` | int | `2048` | La taille maximale que l'ensemble de l'arborescence des fichiers annexes peut atteindre. Au-delà, une écriture est refusée avec **507 Insufficient Storage**, ce que ne dit pas 413 : supprimer quelque chose fait réussir la même requête. Le total est mesuré en parcourant l'arborescence au démarrage, de sorte qu'un redémarrage ne rend pas l'espace disponible à une arborescence déjà pleine, et à nouveau avant tout refus — l'arborescence est le même répertoire `data/local` dans lequel écrit le point de montage de zurg, donc un fichier supprimé là sans que zurg le sache ne doit pas continuer d'être comptabilisé. Zéro ou une valeur négative prend la valeur par défaut ; il n'existe aucun moyen de demander l'absence de plafond. |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` ne s'applique pas ici, pas plus que le chemin de suppression sans contrôle du point de montage. Ceux-ci couvrent les routes qui renomment et détruisent ce que le compte debrid détient ; une écriture sous `__magic__` n'atteint aucun compte. `mount_read_only: true` prime toujours sur tout, au niveau du noyau.

Deux points à connaître. Les répertoires de filtre ne sont volontairement pas modifiés, donc une version que vous avez déplacée à l'intérieur de `__magic__` figure toujours dans `recent` et `movies` sous son nom d'origine — pointez un serveur multimédia sur `__magic__` **ou** sur les filtres, pas sur les deux. Et tout élément réellement nouveau écrit dans le point de montage (un `.nfo`, un sous-titre, une affiche) atterrit dans le `data/local` propre à zurg et est fusionné dans la liste, c'est pourquoi les fichiers annexes placés à côté d'une version fonctionnent simplement.

#### Fichiers annexes, et à quoi servent les deux limites {#sidecar-files-and-what-the-two-caps-are-for}

Le montage intégré est une union dont le premier amont est `data/local`. Ainsi, quand un programme crée un nouveau fichier sur le montage, rclone l'écrit là et zurg n'est jamais sollicité. Rien ne limite cette arborescence, sauf si [`union_writable: server`](#rclone-settings) inverse l'ordre de l'union. Dans ce cas, la création arrive à zurg sous forme de `PUT` et est refusée en dehors de `__magic__`. À l'intérieur de `__magic__`, elle est bornée par les deux plafonds, sauf pour les médias. Un fichier vidéo ou audio plus gros que `sidecar_max_mb` est accepté sans être décompté de `sidecar_budget_mb`, et un fichier plus petit doit seulement tenir dans ce budget. En effet, rclone a déjà indiqué à l'\*arr que la copie était réussie. Un envoi refusé restait donc dans son cache d'écriture, disparaissait au redémarrage, et l'\*arr supprimait l'épisode. Une copie d'un fichier que la bibliothèque détient est retransformée en placement dans les minutes qui suivent si elle dépasse `sidecar_max_mb`, avec [quelques exceptions](../guides/magic.md#copies-an-arr-made-instead-of-moving), comme avec l'ordre par défaut. Les [contrôles de disque](cli.md#zurg-doctor) de `zurg doctor` signalent le reste.

Avec l'ordre par défaut, les deux plafonds visent l'autre type de client : celui qui monte `/dav` directement, sans union devant lui. Ces clients envoient à zurg le `PUT`, et zurg écrit le corps dans `data/local/__magic__/<path>`, le répertoire même que l'union sert. Les deux vues affichent ainsi un seul répertoire et non deux. Sans borne, cela ferait de `/dav` un espace de stockage général accessible en WebDAV. C'est précisément ce que `sidecar_max_mb` et `sidecar_budget_mb` empêchent, pour tout sauf les médias.

Deux règles découlent de ce qu'est `__magic__`. Dans les deux cas, un client peut voir un refus :

- **Le miroir appartient à la bibliothèque.** `__magic__/__all__` et les dossiers de release situés directement à l'intérieur sont calculés. Un `MOVE`, `MKCOL` ou `DELETE` visant l'un d'eux renvoie donc **403** : une ligne à cet endroit serait une seconde adresse pour une release qui en a déjà une. Plus profond se trouve le dossier propre à une release, où une écriture est aussi ordinaire qu'ailleurs. C'est là qu'un \*arr place le `.nfo` à côté d'un fichier qu'il a importé.
- **On n'écrase jamais ce que la bibliothèque renvoie.** Un dossier de release, une entrée de celui-ci et un chemin où un déplacement a placé quelque chose sont tous rendus à partir de la bibliothèque. Un `PUT` ou un `MOVE` d'un vrai fichier par-dessus l'un d'eux renvoie donc **403**. Cela vaut aussi pour un nom à l'intérieur d'un dossier de release que la release ne contient pas : le listing de ce dossier appartient à la release, donc un fichier ajouté parmi ses entrées ne serait listé par personne.
- **Un placement ne détruit jamais un vrai fichier.** Déplacer un élément détenu par la bibliothèque vers un chemin occupé par un sidecar est refusé plutôt qu'écrasé, même avec `Overwrite: T`. Il en va de même pour un répertoire de vrais fichiers déplacé dans l'autre sens : il ne peut pas être renommé vers un chemin que la bibliothèque renvoie, car ses fichiers se retrouveraient dans un dossier qui liste la release et rien d'autre.

Un `DELETE` d'un sidecar le supprime réellement. C'est le seul cas dans `__magic__` où une suppression n'est pas une pierre tombale. Une pierre tombale masque une entrée que la bibliothèque détient encore ailleurs, alors que les octets d'un sidecar ne vivent que dans `data/local` et nulle part ailleurs.

#### La page `__magic__` {#the-__magic__-page}

La page du tableau de bord consacrée à l'espace de noms se trouve à `/magic/`. Elle est liée depuis les liens rapides du tableau de bord dès que `__magic__` est configuré ou servi. C'est là que le tableau est visible, et c'est le seul endroit où deux de ses états sont accessibles.

Elle indique le nombre de lignes stockées (placements, pierres tombales et répertoires, comptés séparément), la taille sur disque du journal et de l'instantané, la part de `sidecar_budget_mb` qu'utilise l'arborescence des sidecars, et la taille de l'ensemble de `data/local`. Ce dernier chiffre est celui à surveiller : un client qui copie au lieu de déplacer y place les octets, donc un `data/local` qui grimpe jusqu'à plusieurs gigaoctets signifie que quelque chose importe dans le mauvais sens. Les lignes sont regroupées par version. Un tableau très volumineux est tronqué sur la page, et la page indique de combien. Les compteurs ci-dessus portent toujours sur la totalité du tableau.

La liste des lignes stockées affiche les mille premières. Or un \*arr laisse une pierre tombale à chaque import, donc sur une bibliothèque bien organisée, la plupart des lignes se trouvent au-delà de ce point. Une boîte de recherche, sur les pages des lignes stockées et des lignes orphelines, permet de retrouver une version par son nom, par un chemin du point de montage ou par son hash. Elle liste alors toutes les lignes enregistrées à son sujet, avec leurs boutons. `data/magic.json` n'est pas un moyen de contourner cela : zurg le réécrit à partir de la mémoire lorsqu'il s'arrête, donc une ligne supprimée à la main de ce fichier pendant que zurg tourne revient.

Trois boutons, qui passent tous par la même opération : une ligne cesse d'exister.

- **Reset** un placement, et le fichier ou le dossier retourne là où la bibliothèque le place.
- **Unhide** une pierre tombale, et l'entrée est de nouveau listée dans `__magic__`. Rien n'a été détruit pour la masquer. Une version présente dans `__all__` qui n'apparaît jamais dans `__magic__/__all__` possède une pierre tombale de version. Les lignes sont indexées sur le hash de la version, donc une version qui a quitté le compte puis y est revenue conserve sa pierre tombale. La supprimer d'abord dans zurg (la page de gestion, un `DELETE`, `magic.allow_delete`) efface cette pierre tombale. Sinon, cherchez-la et dévoilez cette ligne.
- **Delete** une ligne **orpheline**, c'est-à-dire dont la version, ou le fichier qu'elle contient, n'est plus présent dans la bibliothèque. Une telle ligne ne résout vers rien, elle ne peut donc être ni listée, ni déplacée, ni supprimée via le point de montage. Elle est conservée plutôt qu'abandonnée, car une réparation qui restaure la version restaure aussi l'emplacement que vous lui aviez donné. Jusqu'à cette page, il n'existait aucun moyen de les nettoyer. **Clear all dangling rows** les balaie toutes d'un coup.

Les sidecars sont listés également. Ceux que **plus rien ne rattache** sont présentés à part et comptés. Ce sont l'équivalent, pour les sidecars, d'une ligne orpheline : un `.nfo` ou une affiche écrit à côté d'une version qui a depuis quitté la bibliothèque, ou à l'intérieur d'un dossier dont le placement a été oublié. Ils restent servis, car un fichier réel est la dernière chose vers laquelle résout un chemin `__magic__`, et plus rien au-dessus ne revendique le nom. Seule la raison de leur présence a donc disparu. zurg ne supprime jamais ces fichiers : un fichier laissé à côté d'une version supprimée vous appartient toujours, et une réparation qui ramène la version rattache de nouveau le dossier. Un répertoire que vous avez créé vous-même pour des sidecars, via le point de montage plutôt que via zurg, apparaît de la même façon ici, puisque cela ne laisse aucune ligne.

Supprimer un sidecar depuis la page efface réellement le fichier, de la même façon qu'un `DELETE` passant par le point de montage. Chaque bouton modifie ce que le point de montage a mis en cache pour les chemins concernés, car le point de montage conserve une liste de répertoire pendant douze heures lorsque l'interrogation est désactivée.

Si le point de terminaison SABnzbd est activé, la page liste aussi les tâches qui lui ont été confiées : l'identifiant que le client connaît pour chacune, sa catégorie, si la version est déjà arrivée dans la bibliothèque, et le dossier depuis lequel importer une fois qu'elle y est. Sonarr et Radarr suppriment leurs propres tâches. Une tâche en état Failed ou Stuck que ni l'un ni l'autre ne supprimera jamais peut être effacée depuis la page. C'est le cas lorsque zurg n'est plus leur client de téléchargement. Voir [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side).

Les blocs `magic:` et `sabnzbd:` sont modifiables en entier depuis la [page de configuration](#sabnzbd-the-download-client-sonarr-and-radarr-see), et tous deux affichent **Restart Required**, ce qui signifie exactement cela : les routes qui servent `__magic__` et le point de terminaison SABnzbd sont enregistrées une seule fois, au démarrage, à partir de ces valeurs. Activer l'un ou l'autre écrit la valeur dans `config.yml` sans rien changer à l'exécution en cours qui a répondu. La page `__magic__` le précise également, plutôt que d'afficher un espace de noms vide.

### `sabnzbd`, le client de téléchargement que voient Sonarr et Radarr {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg peut répondre à Sonarr et Radarr comme s'il était un SABnzbd. Ils lui transmettent un NZB, il écrit le fichier dans `nzbs/` pour le backend Usenet, et une fois la release dans la bibliothèque, la tâche passe à **Completed** avec un dossier de tâche sous `__magic__/__all__` à importer. Il n'y a rien à télécharger pour importer : le \*arr renomme le fichier à l'intérieur du montage, ce qui correspond à une ligne de la table `__magic__`.

Il faut les deux moitiés pour que ce soit utile : un provider `nzb` ou `torbox_nzb` pour lire le NZB, et `magic.enabled` pour disposer d'un endroit où importer. La fonction est désactivée tant qu'on ne la demande pas. La configuration complète, y compris ce qu'il faut mettre dans le \*arr, se trouve dans [docs/sabnzbd.md](../guides/sonarr-radarr.md).

| Option | Type | Valeur par défaut | Description |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | Enregistre le point d'accès sur `/api` et `/sabnzbd/api`. Tant que ce n'est pas activé, ces routes n'existent pas. |
| `sabnzbd.api_key` | string | généré | Seule protection du point d'accès ; seuls les appels `version` et `auth`, qui ne révèlent rien de privé, répondent sans elle. Sonarr et Radarr n'envoient pas d'authentification basique, donc ces routes restent en dehors de celle-ci et la clé joue ce rôle. Laissée vide avec le bloc activé, zurg en génère une et la conserve dans `data/sabnzbd-apikey` pour qu'elle survive à un redémarrage. La clé n'est jamais journalisée ; lisez-la dans ce fichier. |
| `sabnzbd.cors_origins` | list | aucune | Extensions de navigateur autorisées à lire les réponses du point d'accès, sous forme d'origines exactes : `chrome-extension://<id>` ou `moz-extension://<uuid>`. Pour NZB Unity, qui appelle le point d'accès depuis l'origine de son extension. Les sites web, `*` et les caractères génériques sont ignorés avec un avertissement au démarrage. Les appels qui nécessitent la clé API ne changent pas. Voir [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity). |
| `sabnzbd.categories` | list | `[tv, movies]` | Les catégories signalées aux clients. Toutes pointent vers le même répertoire ; cette option sert seulement à éviter qu'un client signale une catégorie introuvable. Ajoutez celles que vous avez configurées dans le \*arr. `*` est toujours signalée également. |
| `sabnzbd.history_limit` | int | `60` | Nombre d'entrées d'historique que lisent Sonarr et Radarr. zurg conserve au-delà de cette limite les tâches terminées dans la file d'attente jusqu'à ce qu'une place se libère, ce qui arrive lorsque le client en supprime une ou lorsqu'une tâche reste non supprimée pendant dix minutes alors que d'autres attendent. Alignez-la sur `DownloadClientHistoryLimit` du client si vous l'avez augmenté. `0` conserve la valeur par défaut de 60 de ces applications. |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | Le répertoire des téléchargements terminés signalé aux clients. Il doit correspondre au chemin **vu par le \*arr**, qui n'est pas celui de zurg lorsque le \*arr tourne dans un conteneur qui monte la bibliothèque ailleurs, et il doit se trouver sur le même volume que les dossiers racines, sinon chaque import est une copie. Voir [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `sabnzbd.import_dropped_nzbs` | bool | activé pour chaque \*arr sous `acquisition.sources` | Transmet à Sonarr un NZB que vous copiez vous-même dans `nzbs/` s'il s'agit d'une série, ou à Radarr s'il s'agit d'un film, afin qu'il soit importé sans passer par Manual Import. Si rien n'est défini, l'option est activée pour Sonarr lorsqu'une source Sonarr est configurée (activée, ou désactivée mais avec son URL et sa clé API), et de même pour Radarr. `true` l'active pour les deux, `false` la désactive. Les NZB déjà présents dans `nzbs/` au moment où elle est activée pour la première fois sont ignorés, et zurg ne supprime jamais un NZB que vous avez déposé. Voir [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand). |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

La clé API est la seule forme d'authentification, donc traitez ce point d'accès comme le reste du port de zurg : sur un réseau de confiance, ou derrière un dispositif qui en assure la protection. L'authentification basique ne peut pas être utilisée ici : les clients ne l'envoient jamais, et une erreur 401 est présentée à l'utilisateur comme un « unable to connect » plutôt que comme un échec d'authentification.

### `qbittorrent`, le client de téléchargement torrent que voient Sonarr et Radarr {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg peut répondre à Sonarr et Radarr comme s'il était un qBittorrent. Ils lui transmettent un magnet ou un `.torrent`, et zurg ajoute l'info hash à un compte debrid. Une fois la release dans la bibliothèque, le torrent passe à **finished** avec un dossier sous `__magic__/__all__` à importer. Rien n'est téléchargé pour l'import. Le \*arr renomme le fichier à l'intérieur du mount, ce qui crée une ligne dans la table `__magic__`.

Deux éléments le rendent utile. Un compte capable d'ajouter des torrents lit le magnet, et `magic.enabled` donne au \*arr un endroit où importer. Il est désactivé tant qu'on ne le demande pas. La configuration complète, y compris ce qu'il faut mettre dans le \*arr, se trouve dans [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md).

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | Enregistre le point d'accès sur `/api/v2` et `/qbittorrent/api/v2`. Tant que cette option est désactivée, aucune de ces routes n'existe. |
| `qbittorrent.api_key` | string | généré | Le verrou du point d'accès, à côté de `username` et `password` du tableau de bord lorsqu'ils sont définis. Les clients l'envoient comme jeton bearer lorsque leur champ **API Key** est renseigné, et l'acceptent comme mot de passe sur `auth/login` lorsqu'il ne l'est pas. Laissé vide avec le bloc activé, zurg en génère une et la conserve dans `data/qbittorrent-apikey` pour qu'elle survive à un redémarrage. La clé n'est jamais journalisée ; lisez-la dans ce fichier. |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | Les catégories signalées aux clients, soit les deux que livrent les \*arrs. Toutes pointent vers le même répertoire, donc cette option ne sert qu'à éviter qu'un client se plaigne d'une catégorie introuvable. |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | Le chemin de sauvegarde signalé aux clients, et le parent de chaque dossier qu'ils importent. Il doit être le chemin que **le \*arr** voit, qui n'est pas celui de zurg lorsque le \*arr tourne dans un conteneur qui monte la bibliothèque ailleurs. Il doit se trouver sur le même volume que les dossiers racines, sinon chaque import est une copie ; voir [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). Définissez `sabnzbd.complete_dir` à la même valeur si vous utilisez les deux points d'accès. |
| `qbittorrent.cached_only` | bool | `true` | N'accepte un grab que sur un compte qui possède déjà le contenu, et le refuse dès l'ajout sinon, soit le seul refus sur lequel Sonarr et Radarr agissent. `false` permet à un grab non mis en cache de télécharger. Laissé non défini alors que `download_timeout_mins` est écrit, il suit l'ancienne règle : `0` correspond à cached-only et toute autre valeur télécharge. Voir [Timeouts and cached-only mode](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode). |
| `qbittorrent.download_timeout_mins` | int | `15` | Uniquement avec `cached_only: false`. Durée pendant laquelle un grab peut rester sans progression (aucun changement d'étape et aucune hausse de la progression) avant que ce compte soit abandonné et que le suivant acceptant les torrents soit essayé. Un nombre négatif n'abandonne jamais. |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

Quinze minutes est une valeur mesurée, non choisie. AllDebrid place un job sain dans sa propre file avec tous les compteurs à zéro avant qu'il ne transfère le moindre octet. Deux essais sur deux y sont restés 580 et 622 secondes. Les captures se trouvent dans [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md).

Le compte vers lequel un grab est envoyé est décidé par [`add_torrents`](#accounts) et par l'ordre de la liste `providers:`. Un grab qui a expiré, ou qu'un compte a abandonné, est supprimé de ce compte avant que le suivant ne soit essayé. Seule une instance que zurg a lui-même ajoutée pour ce grab, et qui n'a jamais abouti, peut être candidate. Aucun autre appel de ce point d'accès ne supprime quoi que ce soit d'un compte debrid.

Le point d'accès vérifie chaque appel lui-même. La clé API l'ouvre, de même que `username` et `password` du tableau de bord lorsqu'ils sont définis, ou la session ouverte par une connexion avec l'un des deux. Traitez ce point d'accès comme le reste du port de zurg : placez-le sur un réseau de confiance ou derrière un élément qui l'est. L'invite d'authentification basique de zurg ne le protège pas, car les clients lisent un 401 comme un échec d'authentification définitif qu'ils ne retentent jamais.

### `arr`, les Radarr et Sonarr auxquels Seerr envoie les demandes {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg peut répondre à Seerr comme un Radarr et un Sonarr minimaux, sur `/arr/radarr`, `/arr/radarr-4k`, `/arr/sonarr` et `/arr/sonarr-4k`. Une demande envoyée par Seerr est mise en file d'attente pour acquisition, avec le profil de qualité du serveur ou celui de la demande. Cela fonctionne à côté de la source `type: seerr`, ou à sa place. La configuration est décrite dans [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr).

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `arr.enabled` | bool | `false` | Enregistre `/arr/*`. Tant que c'est désactivé, aucune route n'existe. |
| `arr.api_key` | string | généré | Le seul verrou des points d'accès, comme pour `sabnzbd` et `qbittorrent`. Laissé vide, zurg en génère une et la conserve dans `data/arr-apikey`. La clé elle-même n'est jamais journalisée. |
| `arr.on_delete` | string | `unwatch` | Ce que fait la suppression d'un média dans Seerr. `unwatch` arrête l'acquisition du titre par zurg et laisse en place ce qu'il a déjà placé. Aucune autre valeur n'est acceptée pour l'instant. |
| `arr.import_from_seerr` | object | aucun | `url` et `api_key` d'un Seerr dont les demandes approuvées encore ouvertes sont mises en file une seule fois, au tout premier démarrage, et, sans `dmm_api_key`, dans lequel les identifiants TMDB des séries et les épisodes sont recherchés tant que ce paramètre est défini. |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### L'addon `stremio` {#the-stremio-addon}

zurg peut être un addon Stremio qui cherche dans vos propres indexeurs Newznab et lit via le backend Usenet. Il lui faut un compte NZB, `nzb` ou [`torbox_nzb`](../providers/torbox-nzb.md), et au moins un indexeur. Avec `torbox_nzb`, une release que TorBox a déjà en cache démarre dans le délai d'attente de l'addon si aucun autre post NZB n'est en attente ; une release non mise en cache doit d'abord être terminée sur TorBox, ce qui prend généralement plus longtemps que ce qu'un lecteur attend. Avec `cached_only: true`, elle est refusée à la place. L'addon est désactivé tant qu'on ne le demande pas. L'installation et ce que fait une lecture sont décrits dans [stremio.md](../guides/stremio.md).

| Option | Type | Défaut | Description |
|--------|------|--------|-------------|
| `stremio.enabled` | bool | `false` | Enregistre les routes de l'addon sous `/stremio/`. Tant que c'est désactivé, elles répondent 404. |
| `stremio.token` | string | généré | Le segment de chemin qui protège toutes les routes de l'addon. C'est toute l'autorisation. Si c'est vide, zurg en génère un et le conserve dans `data/stremio-token`. |
| `stremio.indexers` | list | `[]` | Les points de terminaison Newznab à interroger. Chacun prend `name`, `url`, `api_key` et un `api_path` facultatif. Une entrée avec `type: torznab` est ignorée, car l'addon ne lit que Usenet. |
| `stremio.max_results` | int | `10` | Le nombre de releases conservées par résolution après classement. La limite s'applique par résolution. Chaque palier conserve une répartition allant de sa plus grosse release à sa plus petite. `0` applique la valeur par défaut. |
| `stremio.search_limit` | int | `100` | Le nombre de releases demandées à chaque indexeur par recherche. Toutes les autres limites choisissent parmi ce qui a été demandé ici, c'est donc le plafond de la réponse entière. `0` applique la valeur par défaut. |
| `stremio.max_size_gb` | int | `0` | Écarte les releases plus grosses que cette valeur avant le classement, pour un lecteur qui ne supporte pas les remux. `0`, la valeur par défaut, n'en écarte aucune. Les releases sans taille indiquée sont conservées. |
| `stremio.cache_hours` | int | `24` | Durée pendant laquelle une réponse complète de cinq résultats ou plus est servie depuis `data/stremio-cache` avant que les indexeurs ne soient à nouveau interrogés. Les réponses plus maigres sont conservées moins longtemps. Une réponse vide n'est jamais conservée. `0` applique la valeur par défaut. |

### `mcp`, le point de terminaison pour les agents IA {#mcp-the-endpoint-for-ai-agents}

zurg peut répondre à un agent IA via le Model Context Protocol sur `/mcp` : lire la bibliothèque, comprendre pourquoi une version ne se lit pas, et la réparer. Il est désactivé tant qu'on ne le demande pas et se protège derrière `username` et `password`. Le bloc est lu au démarrage. Pour connecter un client, les jeux d'outils et les actions à confirmer sont décrits dans [mcp.md](mcp.md).

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `mcp.enabled` | bool | `false` | Sert `/mcp`. Tant que c'est désactivé, il répond 404. |
| `mcp.toolsets` | list | `[library, releases, repair]` | Les [groupes d'outils](mcp.md#toolsets) proposés. `all` prend tous les groupes et un nom précédé de `-` en retire un, comme dans `[all, -config, -system]`. Un nom inconnu est ignoré avec un avertissement au démarrage. |
| `mcp.read_only` | bool | `false` | Retire tous les outils qui modifient quoi que ce soit, quel que soit le réglage de `toolsets`. |
| `mcp.allow_unauthenticated` | bool | `false` | Sert `/mcp` sans `username` défini. Sans cette option, zurg refuse, car ces outils suppriment des versions et quiconque peut atteindre le port pourrait les appeler. |
| `mcp.allow_lifecycle` | bool | `false` | Propose les outils qui arrêtent zurg, contrôlent son service ou redémarrent le montage. |
| `mcp.page_limit` | int | `50` | Nombre d'éléments renvoyés par une liste quand l'appelant ne précise pas de limite. La limite maximale est 500. |
| `mcp.max_result_kb` | int | `256` | Taille maximale d'un seul résultat. Une page plus longue est tronquée, et cela est indiqué. |
| `mcp.session_timeout_mins` | int | `30` | Ferme une session inactive depuis ce nombre de minutes. Un nombre négatif la garde jusqu'à l'arrêt de zurg. |

```yaml
mcp:
  enabled: true
```

### Analyse des médias {#media-analysis}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `auto_analyze_new_torrents` | bool | `false` | Lorsque la valeur est true, zurg lance automatiquement ffprobe sur chaque nouveau torrent ajouté pour extraire les métadonnées du média (résolution, codecs, durée, pistes audio et sous-titres). Ces métadonnées alimentent les filtres de répertoires basés sur les tags, comme `zurg_4k`, `zurg_aud_eng` et les tranches de durée. Désactivez cette option si vous n'utilisez pas les filtres basés sur les tags ou si vous voulez réduire l'utilisation du CPU sur les nouveaux ajouts. Toujours active tant que `rex_url` est défini. |
| `ffprobe_binary` | string | `"ffprobe"` | Chemin vers l'exécutable ffprobe. Nécessaire uniquement si ffprobe ne se trouve pas dans le PATH de votre système. Utilisé pour l'analyse des médias. |
| `analysis_workers` | int | `1` | Nombre de releases analysées en parallèle lors d'une passe d'analyse globale : le bouton Analyze & Tag Library du tableau de bord et, lorsque `rex_url` est défini, les passes qui analysent ce qui n'a pas encore été sondé. Chaque worker garde en mémoire le résultat de la sonde d'une release et, sur Usenet, effectue une lecture sur le serveur de news. Plus il y a de workers, plus une grande bibliothèque est traitée rapidement, mais plus la mémoire et le nombre de connexions utilisés augmentent. Zéro ou une valeur négative correspond à la valeur par défaut. Si `dmm_api_key` est défini, une passe demande aussi à DMM les sondes déjà stockées, à raison d'une release au maximum toutes les 3 secondes, quelle que soit la valeur indiquée ici. |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. Santé et réparations (automatisation) {#4-health--repairs-automation}

La section « réglez et oubliez ». Elle contrôle la façon dont zurg maintient votre bibliothèque en bon état, en détectant et en réparant automatiquement les torrents cassés.

| Option | Type | Valeur par défaut | Description |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | Active la réparation automatique des torrents. Si la valeur n'est pas définie, la réparation est activée. Quand un torrent devient indisponible (par exemple, supprimé du cache RD), zurg tente de trouver un remplaçant et de l'ajouter. Sur AllDebrid, zurg redémarre aussi un magnet qui a échoué pour une raison qu'une seconde tentative peut résoudre, comme l'absence de pairs ou une erreur de tracker, au lieu de le laisser en échec. **Important :** une seule instance de zurg doit avoir la réparation activée pour éviter les conflits. Si cette option et `delete_error_torrents` sont toutes les deux désactivées, zurg laisse les torrents en échec exactement tels quels sur le compte et se contente de les consigner dans le journal. |
| `repair_every_mins` | int | `60` | Fréquence (en minutes) à laquelle zurg recherche les torrents cassés à réparer. Des valeurs plus basses détectent les problèmes plus vite, mais augmentent l'utilisation de l'API. |
| `repair_timeout_mins` | int | `30` | Durée maximale (en minutes) d'attente de la fin d'une réparation. Si une réparation dure plus longtemps, le torrent est marqué comme cassé et ignoré jusqu'au prochain cycle de réparation. |
| `stalled_download_mins` | int | `10` | Durée minimale (en minutes) avant qu'un torrent en cours de téléchargement soit considéré comme bloqué. Le seuil réel est `max(GB_downloaded, stalled_download_mins)` : les gros téléchargements disposent donc automatiquement de plus de temps. Augmentez cette valeur pour les torrents lents ou peu semés (par exemple, sur des trackers publics) qui ont besoin de plus de temps pour se terminer. |
| `restrict_repair_to_cached` | bool | `false` | Si la valeur est `true`, zurg n'utilise pour les réparations que les torrents déjà en cache sur Real-Debrid. Les réparations sont alors plus rapides (pas d'attente de téléchargement), mais peuvent échouer si aucune alternative en cache n'existe. Si la valeur est `false`, zurg peut ajouter des torrents non mis en cache, qui doivent être téléchargés. |
| `only_full_torrent_repair` | bool | `false` | Si la valeur est `true`, la réparation réinsère le torrent entier avec sa sélection de fichiers d'origine, ou abandonne. Si cette première étape échoue, le torrent est immédiatement marqué comme cassé, sans passer par les stratégies d'archive et de fichier par fichier qui suivraient autrement. |
| `check_for_changes_every_secs` | int | `15` | Fréquence (en secondes) à laquelle zurg interroge Real-Debrid pour détecter les changements de bibliothèque (nouveaux torrents, torrents supprimés, changements d'état). Des valeurs plus basses signifient des mises à jour plus rapides dans votre serveur multimédia, mais plus d'appels à l'API. |
| `library_resync_every_mins` | int | `10` | Fréquence à laquelle la vérification des changements est reconstruite à partir d'une liste complète au lieu d'une simple sonde légère. C'est un filet de sécurité qui détecte les écarts qu'une sonde pourrait manquer. Ce n'est pas la fréquence d'interrogation de zurg. Real-Debrid suit son propre chemin et ignore cette option. |
| `library_detail` | string | `resident` | `resident` garde les détails des fichiers en mémoire. `lazy` libère les détails inutilisés. `auto` ne libère les détails inutilisés que sous une pression mémoire prolongée. Tous les fournisseurs partagent cette politique à l'échelle de l'instance. Redémarrage requis. Voir [Détail de la bibliothèque](#library-detail). |
| `library_detail_idle_secs` | int | `300` | Durée minimale sans lecture de détail avant que `lazy` ou `auto` puissent libérer une table. Le nettoyage s'exécute toutes les 30 secondes. Ignorée avec `resident` ; les valeurs nulles ou invalides utilisent 300. Redémarrage requis. |
| `downloads_every_mins` | int | `720` | Fréquence (en minutes) à laquelle zurg récupère à nouveau vos téléchargements RD (liens débridés, liens d'hébergeurs de fichiers) et les monte. Il s'agit de téléchargements non torrent depuis RD. |
| `delete_error_torrents` | bool | `false` | Si la valeur est `true`, zurg supprime automatiquement de RD les torrents en état d'erreur (par exemple, les torrents morts qui ne peuvent pas être téléchargés). Votre bibliothèque RD reste propre, mais le torrent est supprimé définitivement. Sur AllDebrid, un magnet en échec que une seconde tentative peut résoudre est redémarré au lieu d'être supprimé, même avec la réparation désactivée, et n'est supprimé que si ce redémarrage ne fonctionne pas. Un torrent Real-Debrid en erreur qui dispose encore d'un lien pour chaque fichier sélectionné est conservé et ajouté à la bibliothèque lorsque son lien est lu, et supprimé seulement lorsque ce n'est pas le cas. |
| `on_library_update` | string | `""` | Une commande shell exécutée chaque fois que zurg détecte des changements dans la bibliothèque. Le chemin de chaque répertoire modifié est passé en argument. Couramment utilisée pour déclencher des analyses de bibliothèque Plex/Jellyfin sur des dossiers précis, afin d'accélérer les mises à jour. Elle s'exécute dans `/bin/sh` (les chemins sont `"$@"`), et dans PowerShell sous Windows (les chemins sont `$args`, voir [Windows](../setup/windows.md#running-a-script-when-the-library-changes)). |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### Réparer sur plusieurs comptes {#repairing-across-accounts}

Chaque autre stratégie de réparation ré-ajoute une release au compte d'où elle vient, ce qui est la bonne forme tant que ce compte peut encore fournir le contenu. C'est la mauvaise forme dans un seul cas.

Les services gardent des caches indépendants. Une release que Real-Debrid a purgée, ou qu'il refuse sur le nom de fichier seul, peut très bien être en cache sur AllDebrid en ce moment, sous le même info hash. La release n'a rien de mauvais. Seul le compte pose problème.

Donc, quand une release a été abandonnée par tous les comptes qui la détiennent, zurg la propose aux comptes configurés qui ne la détiennent pas, dans l'ordre où ils apparaissent dans votre bloc `providers`. Le premier qui l'a déjà en cache la prend, zurg liste ce compte, et la release obtient une seconde copie comme n'importe quelle release multi-comptes : ses propres identifiants de fichiers, ses propres liens, et basculement des lectures entre les deux. Le verdict sur l'entrée s'efface de lui-même dès qu'une copie réparable existe.

Il n'y a aucun réglage. Configurer un second compte, c'est déjà la décision, et zurg le liste, sert depuis lui et bascule les lectures vers lui. Lui demander une release que le premier compte ne peut pas produire relève du même mécanisme. Cela suit `enable_repair` comme toute autre réparation.

Le bouton de réparation d'une release fait aussi cela, et dans le bon ordre : il réessaie d'abord le compte qui détient la release, comme il l'a toujours fait, et ne propose la release ailleurs que si cette tentative échoue. C'est le seul chemin qui fonctionne avec le balayage de réparation totalement désactivé.

Ce qui empêche que cela devienne une boucle d'ajouts, c'est la forme de la proposition plutôt qu'un interrupteur :

- **Un compte ne reçoit jamais que du contenu qu'il détient déjà.** La proposition est un ajout qui est retiré et supprimé à nouveau, sauf si le compte la termine dans les quinze secondes. Un compte qui devrait aller chercher la release sur le swarm est laissé exactement dans l'état où il était, sans avoir consommé de quota de transfert. C'est une réparation, jamais un nouveau téléchargement. `restrict_repair_to_cached` ne contrôle pas cela et n'est jamais lu ici : cette clé concerne la réparation de sa propre copie par un compte, et ce chemin ne fonctionne qu'en cache, quelle que soit sa valeur.
- **Seule une release que rien ne peut servir.** Une release qui fonctionne n'est jamais copiée ailleurs, et il en va de même pour une release que la réparation n'a pas encore abandonnée.
- **Un compte qui refuse est sollicité de moins en moins.** L'attente après un refus commence à un jour et double à chaque refus supplémentaire, jusqu'à environ quinze jours. Une release simplement absente du cache cette semaine sera retrouvée en quelques jours ; une release disparue pour de bon finit par ne plus faire l'objet qu'une question tous les quinze jours. Sans cette dégressivité, l'option toujours active signifierait un ajout quotidien pour chaque release morte sur chaque compte, indéfiniment.
- **Au maximum dix releases par balayage**, donc le premier balayage après l'ajout d'un second compte traite l'arriéré sur plusieurs heures plutôt que d'un seul coup.

Un compte qui détient déjà une copie de la release ne reçoit jamais une seconde instance, quelle que soit la gravité du problème de la copie qu'il détient : ce compte relève des stratégies de réparation elles-mêmes. Sur Real-Debrid, un ajout en double ne télécharge jamais rien. Les releases dont la clé n'est pas un info hash bittorrent, c'est-à-dire la manière dont le backend Usenet identifie les siennes, ne sont jamais proposées à qui que ce soit.

C'est le seul endroit où zurg ajoute du contenu à un compte dont le contenu expire sans qu'on le lui demande. La réparation ne ré-ajoute jamais une release sur un tel compte selon un minuteur, car re-télécharger un contenu que le service a retiré délibérément est précisément le comportement que ces services qualifient d'abus. Une proposition en cache n'est pas cela : rien n'est téléchargé, aucun quota n'est consommé, et le contenu réclamé est déjà dans le cache du service parce qu'un autre utilisateur l'y a placé.

### Détail de la bibliothèque {#library-detail}

**`library_detail: resident` reste la valeur par défaut.** Choisissez un mode et une durée d'inactivité
dans la page de configuration du tableau de bord ou dans `config.yml`. Les deux réglages prennent effet après un redémarrage de zurg ; les enregistrer ne fait pas basculer partiellement une bibliothèque en cours d'exécution. La politique s'applique à tous les fournisseurs de l'instance.

| Mode | Comportement | Compromis |
|---|---|---|
| `resident` | Garde en mémoire les détails de fichiers de chaque release. | Accès prévisible sans rechargement des détails ; mémoire retenue la plus élevée. |
| `lazy` | Libère les détails après `library_detail_idle_secs` sans utilisation. | Réduit la mémoire au repos même quand la RAM est abondante ; accéder à des détails froids entraîne un rechargement. |
| `auto` | Garde les détails tant que la mémoire est abondante et libère les tables inactives les plus anciennes en cas de pression soutenue. | S'adapte aux conditions d'exécution ; ajoute une surveillance de la pression et une latence de rechargement moins prévisible. |

Les noms, tailles, renommages et visibilité restent disponibles pour les listes dans tous les modes. Ouvrir ou réparer un fichier reconstruit les détails libérés à la demande. `auto` ne recharge pas la bibliothèque par anticipation quand la pression retombe : les détails reviennent au fur et à mesure qu'ils sont utilisés et restent en mémoire jusqu'à ce que la pression et la fenêtre d'inactivité permettent à nouveau leur libération.

#### Détection automatique de la pression {#automatic-pressure-detection}

`auto` vérifie la mémoire toutes les 30 secondes. Deux relevés au moins à 30 secondes d'intervalle, à **90 %** ou plus d'un budget mesuré, lancent l'éviction, par lots d'au plus **128 tables inactives** par passage. L'éviction continue jusqu'à ce que l'utilisation tombe à **80 %** ou moins, puis fait une pause d'au moins une minute avant d'envisager un nouvel épisode. Les pics brefs ne déclenchent pas l'éviction. La fenêtre d'inactivité configurée s'applique toujours.

C'est la mesure la plus serrée disponible qui guide la décision :

- **Mémoire de l'hôte :** mémoire totale moins mémoire disponible, y compris l'estimation par le système d'exploitation des caches récupérables. Un cache de système de fichiers plein ne signifie pas à lui seul un manque de RAM.
- **Conteneurs Linux et limites de services :** `memory.max` et `memory.high` de cgroup v2, ou `memory.limit_in_bytes` de v1, avec l'utilisation propre de chaque ancêtre visible. Le cache de fichiers froid est déduit. Les limites du conteneur sont relues à l'exécution ; les espaces de noms cgroup privés peuvent masquer des limites au-dessus de la racine visible.
- **Un budget d'exécution explicite :** un `memory_limit_mb` positif, en MiB, est comparé à la mémoire gérée par Go. `GOMEMLIMIT`, s'il est défini, a la priorité ; `GOMEMLIMIT=off` désactive ce signal précis. La pression de l'hôte et du conteneur s'applique toujours. Le plafond automatique de Go, dérivé des caches Usenet, est ignoré, car il augmente avec le tas actif et ne mesure pas la RAM disponible.

Aucun budget supplémentaire n'est nécessaire pour activer `auto` :

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

Sans mesure utilisable, l'éviction automatique est mise en pause. Il s'agit d'une optimisation progressive de la mémoire, **et non d'un plafond strict** : les fichiers actifs, les modifications non enregistrées, les instantanés de récupération et les autres caches peuvent dominer la mémoire, et des pics d'allocation soudains peuvent dépasser le rythme du balayage. `memory_limit_mb` reste une limite souple pour le ramasse-miettes ; la définir en dessous des données actives peut provoquer un ramasse-miettes excessif.

#### Intégrité des données et coût {#data-integrity-and-cost}

L'éviction conserve un **instantané de récupération compressé** en plus du dump `data/*.zurgtorrent` existant. Un rechargement depuis le disque doit correspondre à cet instantané. Si le dump est manquant, endommagé ou remplacé, zurg restaure l'instantané, garde la release en mémoire, puis réessaie d'enregistrer les données récupérées. `auto` réessaie aussi les tables modifiées et inactives une fois la pression terminée, avec une passe d'enregistrement séparée et bornée. Les écritures de fichiers et les changements d'état rétablissent immédiatement la propriété, y compris les écritures passant par un pointeur détenu par un flux à travers une éviction. Les enregistrements échoués laissent les modifications en mémoire et marquées comme modifiées ; les écritures qui se chevauchent ne sont pas validées par un enregistrement plus ancien. Un enregistrement réussi reste nécessaire pour que les modifications survivent à une fermeture du processus.

Mesuré sur un Mac Apple Silicon avec Go 1.26.4, à partir de 500 releases par forme, via les chemins de conversion et de persistance, instantané de récupération inclus :

| Forme | Résident (octets/entrée) | Lazy (octets/entrée) | Réduction | Reconstruction moyenne |
|---|---:|---:|---:|---:|
| Real-Debrid, film, 3 fichiers | 3,662 | 2,845 | 22% | 88 µs |
| Real-Debrid, pack de saison, 24 fichiers | 15,670 | 7,366 | 53% | 371 µs |
| TorBox, 2 fichiers | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid, 1 fichier | 2,580 | 2,516 | 2% | 55 µs |
| Ensemble RAR, 7 volumes | 5,343 | 3,303 | 38% | 109 µs |

Ces chiffres sont la mémoire de tas retenue par release, et non la RSS totale du processus. Les reconstructions lisent des fichiers locaux écrits récemment ; un stockage distant ou froid peut prendre plus de temps. Choisissez `lazy` pour une récupération constante de la mémoire des entrées inactives, ou `auto` pour ne récupérer de la mémoire que sous pression. Gardez `resident` quand un accès prévisible compte plus que la RAM. Les petites releases économisent peu, et l'instantané de récupération consomme volontairement de la mémoire pour protéger les données. Ces mesures décrivent les entrées évincées en `lazy` comme en `auto` ; le mode automatique peut conserver plus d'entrées à un moment donné.

## 5. Réseau et connectivité (technique) {#5-network--connectivity-technical}

Paramètres d'infrastructure qui contrôlent la façon dont zurg se lie au réseau, s'authentifie et se connecte.

### Liaison du serveur {#server-binding}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `host` | string | `"[::]"` | L'interface réseau à laquelle se lier. `[::]` écoute sur toutes les interfaces (IPv4 et IPv6). Utilise `0.0.0.0` pour IPv4 uniquement, ou une IP précise pour limiter l'accès à une seule interface. |
| `port` | string | `"9999"` | Le port sur lequel zurg écoute. La variable d'environnement `PORT`, si elle est définie, remplace cette valeur, ce qui est pratique pour les déploiements en conteneur. |

```yaml
host: "[::]"
port: 9999
```

### Connexions préchauffées {#warm-connections}

Ouvrir une connexion vers un service debrid coûte cher, alors que l'utiliser ne coûte presque rien. Mesuré depuis un hôte en ligne le 2026-08-29, une nouvelle connexion vers un hôte de téléchargement Real-Debrid demande un aller-retour TCP puis 68 à 85 ms de négociation TLS avant qu'un seul octet du fichier ait été demandé. Or le transport HTTP de zurg n'ouvre rien tant qu'une lecture ne le demande pas, et ferme une connexion inutilisée au bout de 90 secondes. Sur une bibliothèque qui n'est pas très sollicitée, la lecture qui suit une période calme paie ce coût sur le chemin du spectateur.

Un plancher de connexions chaudes sort ce coût de ce chemin : chaque compte garde un nombre donné de connexions déjà ouvertes et négociées à l'avance, si bien que le transport en a une de disponible quand une lecture arrive.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `warm_connections` | int | *(non défini)* | Le plancher pour chaque compte qui n'en définit pas un propre. Non défini, chaque backend garde sa valeur par défaut : 1 par hôte pour un compte debrid, 4 par compte pour un compte news. `-1` désactive le préchauffage partout. Le `warm_connections` propre à un compte l'emporte toujours, y compris sur un `-1` global. |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**Le gain dépend de l'hôte, et pour les services debrid il est moindre qu'il n'y paraît.** Une connexion qui n'a rien envoyé est la première que ces services ferment, et ils le font vite. Chronométré depuis un hôte en ligne le 2026-08-29, en laissant une connexion silencieuse ouverte jusqu'à ce qu'on la coupe :

| Hôte | Connexion silencieuse | Après avoir servi une requête |
|---|---|---|
| un hôte de téléchargement Real-Debrid | fermée après 30 s | fermée tout de suite |
| `api.alldebrid.com` | fermée après 15 s | toujours ouverte à 4 min |
| `api.torbox.app` | fermée après 15 s | toujours ouverte à 4 min |
| `api.real-debrid.com` | fermée après 4 s | fermée après 5 s |

Un plancher ne vaut donc la peine que pour un hôte de téléchargement, et guère davantage. L'API de Real-Debrid ne peut pas du tout être préchauffée : aucun plancher ne survit à une coupure au bout de quatre secondes sans générer du trafic pour garder la connexion en vie, ce que zurg ne fera pas. Plutôt que de le supposer, **le plancher mesure** : il ferme ses propres connexions au bout de 15 secondes et vérifie si chacune était encore vivante à ce moment-là. Un hôte qui les ferme systématiquement avant qu'une lecture puisse les utiliser est abandonné, et ses lectures ouvrent de nouvelles connexions comme avant. Rien n'a besoin d'être configuré pour cela, et un plancher inutilisé sur une bibliothèque calme n'est pas pris pour un échec.

Deux autres points à connaître avant de l'augmenter :

- **Le plancher d'un compte debrid s'applique par hôte, celui d'un compte news par compte.** Un compte debrid passe par plusieurs hôtes, un nom d'hôte d'API et un hôte de livraison par lien, et on ne sait lesquels avant qu'un lien ait été généré. Les hôtes gardés chauds sont donc ceux que le compte a réellement utilisés. Au plus 16 sont gardés à la fois, et un hôte inutilisé pendant 10 minutes est retiré. Un compte news correspond à un seul hôte, nommé dans la configuration, et il garde sa session aussi longtemps que son abonnement le permet, ce qui fait que son plancher est celui qui rapporte de façon fiable. Voir [Usenet](../guides/usenet.md).
- **Les connexions chaudes sont de vraies connexions, et elles comptent dans le plafond par hôte que le fournisseur surveille** : 32 sur Real-Debrid et AllDebrid, 20 sur TorBox. C'est pourquoi le plancher debrid est limité à 4 : à cette taille, le plafond reste pratiquement intact, alors qu'un plancher élevé consommerait des sockets qui ne transportent rien.

Pour les comptes debrid, le plancher est désactivé quand `proxy` est défini, car un proxy HTTP ou SOCKS fait que zurg se connecte au proxy et non à l'hôte, et il n'y a alors rien d'utile de l'autre côté à garder ouvert.

### Authentification et proxy {#authentication--proxy}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `username` | string | `""` | Nom d'utilisateur pour l'authentification HTTP basic. Une fois défini, le tableau de bord, WebDAV et l'API propre à zurg le demandent, ainsi que `password`. Les routes SABnzbd, qBittorrent, `/arr`, Stremio, `/strm/` et le partage NZB restent en dehors, avec une clé ou un token qui leur est propre, et `version.txt` et `/ready` restent ouverts pour les contrôles de santé. Laissez vide pour désactiver l'authentification. |
| `password` | string | `""` | Mot de passe pour l'authentification HTTP basic. Doit être défini en même temps que `username`. |
| `frame_ancestors` | list | `[]` | Adresses dont les pages peuvent afficher zurg dans un cadre, pour un tableau de bord comme Homarr ou Organizr. zurg autorise déjà son propre hôte sur n'importe quel port et les autres hôtes de son domaine, donc avec zurg sur `zurg.example.com` ou `192.168.1.20:9999`, un tableau de bord sur `home.example.com` ou `192.168.1.20:7575` n'a besoin de rien ici. Ajoutez une adresse pour une autre adresse, ou pour un autre nom sans domaine public (`nas.lan` ne couvre pas `home.lan`), par exemple `https://home.example.org` ou `http://home.lan:7575`. Les navigateurs ne connaissent aucune forme de cette règle pour une adresse IPv6 : si le tableau de bord est à une telle adresse, comme `http://[fd00::1]:7575`, ouvrez-le ainsi que zurg par un nom d'hôte. Un `*` autorise tous les sites, ce qui permet à une page malveillante de cacher zurg sous ses propres boutons. Si zurg est derrière un reverse proxy qui ne transmet ni `Host` ni `X-Forwarded-Host`, zurg ne connaît pas sa propre adresse : ajoutez alors ici celle du tableau de bord, même sur le même domaine. Nécessite un redémarrage. |
| `proxy` | string | `""` | Fait passer les requêtes de zurg vers vos services debrid par un proxy. Les connexions aux serveurs de news, la liste de suivi Plex et la vérification des mises à jour restent directes. Prend en charge les protocoles `http://`, `https://` et `socks5://`. Avec toute autre valeur, zurg ne démarre pas. Utile si votre FAI bloque ou ralentit le trafic Real-Debrid. Exemple : `socks5://user:pass@host:port`. La variable d'environnement `PROXY` est utilisée lorsque cette clé est vide. |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Paramètres Rclone {#rclone-settings}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `rclone_enabled` | bool | `false` | Lorsqu'il est à true, zurg gère automatiquement un montage rclone. Vous n'avez plus besoin de lancer rclone séparément : zurg démarre le processus rclone, le surveille et le relance au besoin. Le montage utilise `mount_path` comme point de montage. |
| `rclone_binary` | string | `"rclone"` | Chemin vers l'exécutable rclone. Nécessaire uniquement si rclone ne se trouve pas dans le PATH de votre système. |
| `rclone_extra_args` | list | `[]` | Options de ligne de commande supplémentaires transmises à la commande de montage rclone. Utilisez-les pour remplacer les valeurs VFS par défaut de zurg, optimisées par benchmark (voir le tableau ci-dessous). Chaque entrée est une seule chaîne d'option. Les paramètres RC et les options `--union-*`/`--webdav-*` sont refusés : zurg les construit lui-même, et une option ajoutée prendrait le pas sur ce qu'il génère (`union_writable` cesserait de décrire le montage). Sont aussi refusés `--metadata-mapper` et toutes les options se terminant par `-command`, car chacune fait exécuter un programme par rclone ; pour une configuration rclone chiffrée, définissez plutôt `RCLONE_CONFIG_PASS` dans l'environnement de zurg au lieu de `--password-command`. |
| `mount_read_only` | bool | `false` | Lorsqu'il est à true, le montage démarre avec `--read-only` de rclone, si bien que le noyau refuse une écriture avant qu'elle n'atteigne zurg. Rien d'autre ne contrôle une suppression (DELETE) sur le montage, c'est donc le seul moyen d'en refuser une, même si cela ne couvre pas les clients qui s'adressent directement au point de terminaison WebDAV. Cela empêche aussi qu'une écriture accidentelle n'atterrisse dans l'amont local de l'union du montage. Vous pouvez le remplacer option par option avec `rclone_extra_args: ["--read-only=false"]`. |
| `rclone_cache_reclaim` | bool | `true` | Indique si zurg supprime les arborescences du cache VFS laissées par une configuration de montage précédente. rclone nomme son cache d'après la source distante, et ce nom est un hash des amonts de l'union, qui contiennent le chemin absolu de `data/local`. Ainsi, déplacer le répertoire de zurg ou changer `union_writable` renomme le cache et laisse l'ancienne arborescence sans être comptée par aucun plafond ni visitée par aucun nettoyage. Au démarrage du montage, zurg demande au rclone en cours d'exécution quelle arborescence est active, supprime les autres et consigne l'espace libéré. Il n'agit que si l'arborescence active se trouve bien à l'endroit indiqué par rclone, et il ignore complètement ce nettoyage lorsque `rclone_extra_args` définit `--cache-dir`. Avec `rclone_enabled: false`, il supprime `data/rclone-cache` au démarrage, car aucun montage ne l'utilise. Mettez-le à `false` pour conserver toutes les arborescences abandonnées. Voir [Espace disque utilisé par le montage](#disk-the-mount-uses). |
| `union_writable` | string | `"local"` | Détermine vers quel côté de l'union du montage intégré un fichier créé est écrit. `local`, la valeur par défaut, l'écrit directement dans l'amont local (`data/local`) sans que zurg le voie. `server` place l'amont WebDAV en premier, de sorte que la création parvient à zurg : refusée en dehors de `__magic__`, écrite dans `data/local/__magic__` à l'intérieur de celui-ci, et limitée en taille sauf s'il s'agit d'un fichier vidéo ou audio. Une écriture refusée n'atteint jamais le disque : le cache VFS de rclone l'accepte puis réessaie l'envoi selon un délai croissant, si bien qu'elle reste bornée par le plafond du cache et visible dans `logs/rclone.log`, alors que l'ordre local aurait placé des octets sans limite dans `data/local`. Passer à `server` ne modifie que l'emplacement des *nouvelles* créations, rien d'autre : ce que l'ordre local a déjà écrit dans `data/local` y reste jusqu'à ce que vous le supprimiez. La ligne que zurg journalise au démarrage indique le mode actif (`new files go to zurg over WebDAV (union_writable: server)`) ; c'est elle qu'il faut vérifier, et non la présence du chemin `data/local`, qui fait partie de l'union dans les deux ordres. |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### Valeurs par défaut optimisées par benchmark {#benchmark-optimized-defaults}

Zurg utilise des réglages VFS de rclone testés par benchmark et optimisés pour les performances de streaming :

| Réglage | Par défaut | Pourquoi |
|---------|---------|-----|
| `--buffer-size` | 256M | Grand tampon pour un streaming fluide |
| `--vfs-read-chunk-size` | 32M | Durée de montée en charge d'une lecture fraîche. Le premier morceau est récupéré à cette taille, puis double ensuite ; avec 4M, une lecture depuis un décalage froid passait l'essentiel de son temps en dessous du débit de la ligne. Il s'agit d'une taille de requête, pas d'un transfert forcé : rclone cesse de tirer des données dès que le lecteur s'arrête. |
| `--vfs-read-chunk-size-limit` | 512M | Plafond où s'arrête le doublement ci-dessus. Le découpage est activé par défaut, donc cette valeur est un plafond atteint par la montée en charge, et non quelque chose qu'un réglage personnalisé active. |
| `--vfs-read-ahead` | 128M | Compromis entre l'efficacité du tampon et celle de la bande passante |
| `--max-read-ahead` | 1M | Un petit tampon noyau FUSE réduit les petites lectures. Non transmis sous Windows. |
| `--vfs-read-wait` | 5ms | Critique : des valeurs plus élevées provoquent de fortes baisses de performance |
| `--vfs-cache-mode` | full | Cache complet pour de meilleures performances. Ce n'est pas toujours le bon compromis pour un lecteur qui lit le montage via un partage réseau : voir [Quand le cache coûte plus qu'il ne rapporte](#when-the-cache-costs-more-than-it-buys). |
| `--vfs-cache-max-size` | 20G | Plafond strict du cache VFS sur disque. Ce n'est pas une clé de configuration ; remplacez-la avec `rclone_extra_args`. |
| `--vfs-cache-min-free-space` | 30G, à partir de rclone 1.64 | Arrête la mise en cache avant que le disque du cache ne soit plein. Les versions plus anciennes de rclone n'ont pas cet indicateur et refusent de démarrer avec un indicateur inconnu ; zurg ne le passe donc pas en dessous de la 1.64 et l'indique dans le journal. |
| `--vfs-cache-max-age` | 72h | Durée de conservation d'un fichier mis en cache et non utilisé. « Non utilisé » est le mot clé, et un serveur multimédia laisse rarement quoi que ce soit non utilisé : voir [Espace disque utilisé par le montage](#disk-the-mount-uses). |
| `--vfs-cache-poll-interval` | 1m | Mises à jour du cache réactives |
| `--vfs-fast-fingerprint` | activé, à partir de rclone 1.59 | Identifie les fichiers sans les hacher. Désactivé en dessous de la 1.59, avec une ligne dans le journal, pour la même raison. |
| `--dir-cache-time` | 12h | Les listings sont conservés pendant des heures ; zurg oublie les entrées concernées via l'API RC lorsque la bibliothèque change, afin que les analyses du serveur multimédia restent rapides |
| `--attr-timeout` | 60s | Les fichiers de la bibliothèque sont immuables, et les changements d'état oublient explicitement les entrées concernées. Limité pour qu'une taille obsolète ne survive pas à une passe d'analyse. |
| `--poll-interval` | 0 | La surveillance des changements est le travail de zurg, pas de rclone |
| `--timeout` | 5m | Délai d'inactivité des E/S |
| `--no-modtime` / `--no-checksum` | activé | Aucun des deux n'a de sens pour une bibliothèque debrid, et les demander coûte des requêtes |
| `--async-read` | valeur par défaut de rclone (activée), non transmise | Zurg ne met pas cet indicateur sur la ligne de commande, et rclone le définit par défaut à true : le montage lit donc de façon asynchrone, et toutes les mesures de cette page ont été faites ainsi. Un champ de réglage prétendait autrefois le désactiver ; il se contentait d'ajouter l'indicateur seul, qui reprend la valeur par défaut déjà en vigueur. Pour réellement le désactiver : `rclone_extra_args: ["--async-read=false"]`. |
| `--low-level-retries` | 3 | Le téléchargeur VFS de rclone redémarre déjà une lecture ayant échoué dix fois par ouverture, et chaque redémarrage est retenté par le pacer du backend ce nombre de fois. Avec la valeur par défaut de rclone, 10, cela fait 100 requêtes pour une seule ouverture d'un fichier auquel zurg répond volontairement 503. |
| `--retries` | 1 | Budget de la commande entière ; pour un montage qui ne se termine jamais, cela ne fait que multiplier un échec au démarrage |
| `--vfs-handle-caching` | 0, à partir de rclone 1.74 | rclone 1.74 a commencé à garder les téléchargeurs d'un fichier actifs pendant cinq secondes après la dernière fermeture ; toucher un fichier coûte donc cinq secondes de ce que la liaison peut transporter, et non de ce qui a été lu. Mesuré sur un serveur à 50 Mo/s, une lecture de 1 MiB a tiré 245 à 250 MiB au lieu de 3 à 6 MiB, et un parcours de vingt fichiers est passé de 80 MiB à 4,2 GiB. Cette période de grâce existe pour `serve nfs`, que zurg ne lance jamais. Les versions plus anciennes de rclone n'ont pas cet indicateur et refusent de démarrer avec un indicateur inconnu ; zurg demande donc d'abord la version du binaire et ne passe rien en dessous de la 1.74. |
| `--log-file-max-size`, `--log-file-max-backups` | 10M et 20, à partir de rclone 1.71 | Sinon, rclone ajoute en permanence à `logs/rclone.log`, et la rotation des journaux de zurg ne le touche jamais : celui d'une installation a atteint 8,6 Go. rclone le fait pivoter dans des fichiers `rclone-<time>.log`, en en conservant 20 (la taille est arrondie au MiB supérieur). Les versions plus anciennes de rclone n'ont pas cet indicateur ; zurg demande donc la version du binaire et ne passe rien en dessous de la 1.71. Quelle que soit la version, un `rclone.log` de plus de 10 MiB est tronqué à son dernier 1 MiB avant le démarrage de rclone, ce qui vide un journal ayant grossi avant la rotation ou sous une version de rclone trop ancienne pour la faire. |
| `--log-level` | NOTICE | Verbosité propre à rclone, toujours transmise |
| `--cache-dir` | `data/rclone-cache` | Résolu par rapport au répertoire de travail |
| `--log-file` | `logs/rclone.log` | Résolu par rapport au répertoire de travail |

`--vfs-cache-max-size`, `--vfs-cache-min-free-space`, `--low-level-retries`, `--retries`, `--vfs-handle-caching`, `--log-file-max-size`, `--log-file-max-backups`, `--log-level`, `--cache-dir` et `--log-file` sont des constantes dans `internal/rclone/manager.go` ; toutes les autres lignes proviennent de `tuneVFSOptions` dans `internal/rclone/tuning.go`, y compris `--vfs-cache-max-age` et `--vfs-cache-poll-interval`, malgré leurs noms.

### Disque utilisé par le montage {#disk-the-mount-uses}

`--vfs-cache-mode full` signifie qu'un fichier lu via le montage est téléchargé **en entier** dans `data/rclone-cache` et y reste après la fin de la lecture. Ce n'est pas un tampon de lecture temporaire qui se vide quand la vidéo s'arrête. Sans intervention, le cache grossit jusqu'à `--vfs-cache-max-size`, qui vaut **20G** par défaut, et y reste.

Deux limites sont censées borner ce cache, mais en pratique une seule fonctionne :

- `--vfs-cache-max-size` (20G) est la vraie limite. Augmentez-la sans dépasser la moitié de l'espace libre du disque sur lequel se trouve `data/`. Elle était à 256G jusqu'au 2026-11-03, ce qui, sur un disque système classique, revenait à le remplir jusqu'au bout.
- `--vfs-cache-max-age` (72h) supprime un fichier que personne n'a touché depuis trois jours. rclone mesure cela à partir de son propre enregistrement dans `data/rclone-cache/vfsMeta/`, et non à partir de l'atime du système de fichiers, et **tout ce qui lit la bibliothèque rafraîchit cet enregistrement**. Un serveur Plex avec des tâches planifiées activées lit chaque fichier en cache pendant sa fenêtre de maintenance nocturne. Ainsi, le 2026-09-09, une instance dont le cache contenait 362 fichiers affichait pour chacun d'eux un ATime de ce même matin. Rien n'avait été purgé depuis des mois, et rien ne le serait jamais. Ne comptez pas sur la suppression par âge ; comptez sur le plafond de taille.

Modifiez ce plafond avec `rclone_extra_args` :

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space` (30G par défaut) arrête la mise en cache lorsque le disque n'a plus que cette quantité d'espace libre. Gardez-le bien au-dessus de zéro sur un disque partagé avec d'autres applications.

zurg surveille la même chose de son côté. Chaque minute, il lit la quantité d'espace libre sur le disque qui contient son répertoire `data`, et sur le disque vers lequel pointe `--cache-dir` si vous avez déplacé le cache. Lorsque moins de 10 GiB sont libres, il journalise un avertissement une seule fois et affiche une bannière sur le tableau de bord jusqu'à ce que de la place se libère, et `zurg doctor` affiche le même message. Ce seuil est inférieur au plancher de 30G de rclone : en dessous, rclone libère déjà autant qu'il peut de son cache, donc ce qui continue à remplir le disque est autre chose.
Avec `rclone_enabled: false` ou `serve_strm_files: true`, aucune vidéo n'arrive sur ce disque, donc zurg n'avertit qu'en dessous de 2 GiB, l'espace dont ont besoin son propre état de bibliothèque et ses caches.
La bannière liste aussi tout fichier de `data/local` plus grand que `magic.sidecar_max_mb` que zurg n'a pas pu retransformer en placement (voir [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving)). zurg ne supprime jamais ces fichiers de lui-même ; la bannière propose un bouton Delete pour chacun, et un bouton pour tous.

Pour récupérer le cache à la main, arrêtez d'abord zurg, puis videz les deux arborescences :

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

Mesurez-le avec `du -sh data/rclone-cache`. Les entrées partiellement téléchargées sont des fichiers creux, donc une taille qui compte les octets apparents indique bien plus que ce que le disque contient réellement.

#### Quand le cache coûte plus qu'il ne rapporte {#when-the-cache-costs-more-than-it-buys}

`full` est le bon réglage par défaut pour un serveur multimédia sur le même hôte : il lit un fichier une seule fois, et tout ce qui suit est local. Ce n'est pas automatiquement le bon choix pour un lecteur matériel qui lit le point de montage via un partage de fichiers.

Avec `full`, une lecture doit d'abord être écrite sur le disque avant d'atteindre le lecteur, et ce qui est récupéré est le fichier entier plutôt que la partie en cours de lecture. Ajoutez un partage par-dessus, et un seul disque sert le lecteur pendant que rclone écrit encore dessus. Un lecteur Zidoo qui lisait un partage Windows saccadait à chaque titre jusqu'à ce que le cache soit désactivé, puis lisait correctement ensuite (signalé le 2026-08-30). Le mécanisme ci-dessus est la lecture la plus plausible de ce rapport, et non quelque chose qui a été mesuré ici. Considérez-le donc comme la première chose à essayer lorsqu'un client en lecture directe saccade sur un montage qu'un serveur multimédia sur le même hôte lit sans problème :

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

Ce que cela coûte est réel. Sans copie locale, un saut dans la vidéo relit depuis le fournisseur, une deuxième lecture retélécharge le fichier, et rien ne survit à un redémarrage. Cela change aussi ce que le montage accepte comme écriture. Ne touchez donc pas au réglage par défaut sur un hôte où un \*arr importe via le montage. Voir [qbittorrent.md](../guides/sonarr-radarr-torrents.md).

#### Caches orphelins après un déplacement {#caches-stranded-by-a-move}

rclone nomme son cache d'après le remote qu'il met en cache, et ce nom contient un hash de la configuration de ce remote. Le remote de zurg est un union dont les upstreams intègrent le chemin absolu de `data/local`, donc le nom change dès que la configuration change :

| Upstreams de l'union | Arborescence du cache |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg déplacé) | `vfs/zurg{Psid2}` |

rclone ne comptabilise que l'arborescence qu'il utilise. Une arborescence sous un ancien nom n'est rattachée à aucun plafond, n'est visitée par aucun nettoyeur et n'est supprimée par personne. Déplacer le dossier de zurg, ou un disque externe qui revient sous un nouveau point de montage, laisse donc un cache entier derrière lui. Après plusieurs déplacements de ce type, une installation avec un plafond de 256G finit par occuper plusieurs téraoctets.

Zurg récupère ces arborescences au démarrage du montage : il demande à rclone en cours d'exécution quelle arborescence est active, supprime les autres et consigne l'espace libéré dans les logs. Il ne fait rien tant que l'arborescence active ne se trouve pas sur le disque à l'emplacement indiqué par rclone, et il ignore complètement ce nettoyage si `rclone_extra_args` définit `--cache-dir`, car un dossier que vous avez choisi peut être partagé avec un autre zurg. Avec `rclone_enabled: false`, tout `data/rclone-cache` est inutilisé : zurg le supprime donc au démarrage, selon les mêmes deux règles. Définissez `rclone_cache_reclaim: false` pour désactiver ce comportement et conserver tous les caches.

Quatre options supplémentaires sont ajoutées selon la plateforme, toutes sous Linux : `--allow-non-empty` est toujours ajouté, `--allow-other` seulement lorsque zurg tourne en root ou que `/etc/fuse.conf` contient `user_allow_other` (sinon zurg affiche un avertissement et monte avec son propre utilisateur), et `--uid` et `--gid` seulement lorsque les identifiants de l'utilisateur en cours d'exécution peuvent être lus. `--max-read-ahead` est passé partout sauf sous Windows, et `--read-only` chaque fois que [`mount_read_only`](#rclone-settings) est activé.

Les valeurs de tampon et d'attente de lecture ont été déterminées par des tests de performance sur une connexion de 600 Mbps, avec un débit d'environ 533 Mbps à cache froid et un TTFB d'environ 235 ms. La taille des blocs de lecture a été mesurée à nouveau plus tard sur un hôte d'environ 70 MB/s : en tests appariés et entrelacés, le débit médian est passé de 49,1 à 56,5 MB/s sur Real-Debrid lorsque la taille est passée de 4M à 32M, et le même effet a été constaté sur TorBox.

**Remplacer les valeurs par défaut** à l'aide de `rclone_extra_args` :
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

Les options RC (`--rc`, `--rc-addr` et toute autre option commençant par `rc-`) sont refusées : zurg fait tourner lui-même la télécommande de rclone pour invalider le cache VFS lorsque la bibliothèque change.

### User Agent et réseau {#user-agent--network}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `user_agent` | string | Chrome UA | User-Agent HTTP partagé pour les fournisseurs, les indexeurs, ffprobe et les intégrations sortantes. Vide restaure l'agent navigateur générique par défaut ; les valeurs personnalisées explicites sont envoyées telles quelles. Nécessite un redémarrage. Voir [identité des requêtes sortantes](outbound-identity.md). |
| `omit_user_agent` | boolean | `false` | Supprime le User-Agent HTTP, en remplaçant `user_agent`. Les requêtes vers l'API et le CDN de GitHub et TorBox conservent l'agent configuré ou par défaut, car ces serveurs peuvent refuser les requêtes sans lui. Nécessite un redémarrage. |
| `outbound_client_name` | string | `"Media Client"` | Nom du produit ou du client pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `outbound_client_id` | string | `"media-client"` | Identifiant du client Plex, y compris la connexion pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `outbound_client_version` | string | `"1.0"` | Version du client pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `outbound_device_name` | string | `"Media Client"` | Nom de l'appareil pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `outbound_device_id` | string | `"media-client"` | Identifiant de l'appareil Jellyfin/Emby pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `outbound_platform` | string | `"Desktop"` | Plateforme Plex pour les intégrations avec les serveurs multimédias, lorsque c'est pris en charge. Vide restaure la valeur par défaut. Nécessite un redémarrage. |
| `force_ipv6` | bool | `false` | Force tous les tests réseau de zurg et la sélection des hôtes à utiliser IPv6. Activez cette option si votre réseau a une meilleure connectivité IPv6 vers les serveurs RD (par exemple, certains FAI limitent l'IPv4 mais pas l'IPv6). |
| `unrestrict_ip` | string | `""` | L'adresse IP à transmettre à RD lors du débridage des liens de téléchargement. Utile dans les configurations multi-réseaux où vous voulez que les téléchargements soient générés pour une IP précise (par exemple, l'IP de sortie d'un VPN) plutôt que pour l'IP sur laquelle tourne zurg. |
| `dns_servers` | list | `[]` (DNS système) | Serveurs DNS personnalisés pour résoudre les noms d'hôte RD. Utile si le DNS de votre système est lent, peu fiable ou bloqué par votre FAI. Laissez vide pour utiliser le résolveur système. Le port doit être inclus (par exemple, `1.1.1.1:53`). |
| `network_test_every_mins` | int | `1440` | Fréquence (en minutes) à laquelle zurg relance le test de latence réseau pour trouver les serveurs de téléchargement RD les plus rapides. Ne peut pas être désactivé : les valeurs `<= 0` sont traitées comme `1440`. Les résultats sont mis en cache dans `data/network_test_results.json` et `data/network_test_timestamp` ; au redémarrage, si le cache est assez récent, le test réseau est ignoré. |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### Partage public de NZB {#public-nzb-sharing}

Un partage NZB est une URL que le destinataire récupère. Elle ne sert donc que s'il peut atteindre cet hôte, ce qu'un zurg derrière un NAT domestique ne peut pas garantir. Ces deux clés font passer cette URL par un service [zrok](https://zrok.io) à la place : zurg se connecte au service en sortie et sert le partage à travers cette connexion. Ainsi, **aucun port local ne s'ouvre** et rien de nouveau ne répond sur cet hôte. Le tunnel ne transporte que les deux routes de partage protégées par jeton, jamais le tableau de bord ni la bibliothèque.

Si les deux clés sont vides et qu'aucun environnement n'est activé dans `data/zrok`, le partage reste sur le réseau où se trouve déjà cet hôte, sans se connecter à rien. C'est la valeur par défaut. Retenez la seconde moitié : une fois qu'un environnement a été *activé*, un `zrok_account_token` vide ne signifie plus « local uniquement ». L'activation est ce qui active le partage, et elle persiste. Pour désactiver à nouveau le partage public, il faut supprimer `data/zrok`.

Créer, servir et révoquer des partages fonctionnent de la même façon dans les deux cas : le jeton de partage dans le chemin sert d'autorisation sur l'URL locale comme sur l'URL publique.

L'URL publique survit à un redémarrage : le partage côté service est retrouvé et rattaché, et non recréé. Ce qu'elle ne survit pas, c'est une nouvelle activation. Un nouvel environnement reçoit un nouveau partage, et les URL distribuées sous l'ancien cessent de fonctionner. Cela arrive quand vous supprimez `data/zrok`, et aussi si l'identité enregistrée là-dedans disparaît ou devient illisible, puisque réactiver est alors le seul moyen de revenir en arrière.

Supprimer `data/zrok` à la main laisse aussi cet environnement, et le partage qui s'y trouve, enregistrés sur le compte zrok. L'identité qui aurait pu les libérer est justement ce que vous venez d'effacer. Si ce désordre vous gêne, nettoyez-les depuis la console zrok. Ce n'est pas non plus un moyen de couper le partage à chaud : un zurg en cours d'exécution garde la connexion sur laquelle il sert déjà, donc l'ancienne URL continue de fonctionner jusqu'au redémarrage du processus. zurg libère lui-même un environnement chaque fois qu'il en remplace un. Il refuse de remplacer celui qu'il n'a pas pu libérer faute d'atteindre le service, ou celui dont il trouve les fichiers sur le disque sans pouvoir les lire, car activer par-dessus abandonnerait un environnement actif à chaque redémarrage.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `zrok_account_token` | string | `""` | Le jeton d'activation zrok qui active le partage public. Gratuit sur [myzrok.io](https://myzrok.io) pour le service hébergé ; sur votre propre contrôleur si vous l'auto-hébergez. Il n'est nécessaire que pour la **première activation** : l'activation le consomme une fois et enregistre le jeton, avec l'identité de l'environnement, dans `data/zrok`. Chaque appel suivant s'authentifie à partir de cette copie enregistrée. La clé peut donc être retirée de `config.yml` ensuite, et le partage public reviendra quand même au redémarrage suivant. Attention à ce que cela implique pour le secret : retirer la clé de la configuration ne retire pas le jeton de l'hôte. Deux raisons de la laisser malgré tout : une activation qui a *échoué* (jeton refusé, service injoignable) n'est pas terminée, et la nouvelle tentative a besoin de la clé ; et toute *réactivation* ultérieure en a aussi besoin, donc une instance à qui l'on a retiré la clé, puis dont l'identité dans `data/zrok` a disparu, ne peut pas s'en sortir seule. Un jeton renouvelé est pris en compte à partir d'ici et appliqué à l'environnement enregistré, en conservant l'identité et l'URL publique. |
| `zrok_api_endpoint` | string | `""` | Le service zrok à contacter, pour les déploiements auto-hébergés. Vide, le SDK utilise sa valeur par défaut, `https://api-v2.zrok.io` (le service hébergé). Lu **uniquement au moment de l'activation** : dès que `data/zrok` contient un environnement activé, c'est le point de terminaison enregistré là-bas qui prime. Pour faire pointer un zurg déjà activé vers un autre service, il faut donc supprimer `data/zrok` puis réactiver. C'est d'ailleurs la bonne façon de faire, car une identité appartient au service qui l'a émise. Cela ne remplace pas `zrok_account_token` : la première activation a toujours besoin d'un jeton venant du service nommé ici. La variable d'environnement `ZROK2_API_ENDPOINT` du SDK l'emporte sur cette clé à ce même moment. |

La joignabilité se joue différemment pour un service auto-hébergé, et une seule des deux parties vous appartient : **ce zurg** atteint l'API du contrôleur (une adresse tailnet suffit), tandis que **vos destinataires** atteignent l'interface web du service. Un service joignable seulement sur votre propre tailnet distribue donc des URL de partage que seul votre tailnet peut ouvrir.

Deux autres points doivent concorder avec un service auto-hébergé. L'URL de partage est celle que le service annonce pour son interface web, et un hôte nu sans schéma est supposé être en `https`. Une interface qui sert du HTTP simple a donc besoin d'un TLS devant elle, ou d'une URL annoncée qui porte son propre schéma et port. Ensuite, le partage est créé dans le namespace que résout le SDK zrok, soit `public` sauf si la variable `ZROK2_DEFAULT_NAMESPACE` du SDK dit autre chose. zurg n'en fixe aucun, donc un service dont le namespace porte un autre nom doit le lui indiquer par cette variable.

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. Performances et réglages (avancé) {#6-performance--tuning-advanced}

Ces réglages sont rarement modifiés, sauf pour le débogage ou pour optimiser votre configuration réseau.

### Caches de lecture persistants {#persistent-read-caches}

Deux caches d'octets survivent à un redémarrage. Les deux sont partagés par toute l'instance et ont chacun leur propre budget disque en MiB. Une modification ne prend effet qu'après un redémarrage.

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | Articles Usenet décodés conservés dans `data/bytecache/articles/` : les 8 premiers et les 8 derniers MiB de chaque fichier lu par un client, le premier et le dernier article de chaque fichier, ainsi que les en-têtes et index d'archives. Ce sont eux qu'un scan ou un listing relit après un redémarrage. Ce que la lecture, les seeks et les copies lisent entre les deux reste en mémoire et n'est jamais écrit sur le disque. `0` désactive ce cache. |
| `archive_decoded_disk_cache_mb` | int | `512` | Blocs d'archive décompressés conservés dans `data/bytecache/decoded/`. Un seek en arrière ou un redémarrage ne redécode pas l'entrée depuis le début. Le même budget est à nouveau utilisé pour `data/bytecache/decoded-tails/`, qui conserve les 8 derniers MiB d'une entrée compressée dès que quelque chose l'a demandée. `0` désactive les deux. |

Les enregistrements les moins récemment utilisés sont supprimés en premier lorsqu'un budget est plein. [persistent-caches.md](../internals/persistent-caches.md) décrit tous les caches qui survivent à un redémarrage.

### Plafond de mémoire {#memory-ceiling}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `memory_limit_mb` | int | `0` | Un plafond souple, en MiB, sur la mémoire qu'utilise le runtime Go de zurg. `0` ou non défini : une entrée `nzb` en reçoit un calculé à partir de son `cache_size_mb` et de la mémoire qu'elle garde pour les données PAR2 reconstruites (pas `par2_patch_cache_mb`, qui est sur disque) plus 256 MiB, ce qui monte et descend ensuite avec la bibliothèque ; sans entrée `nzb`, il n'y en a aucun. Un nombre que vous définissez est utilisé tel quel et n'est jamais adapté, donc gardez-le au-dessus de ce que zurg retient réellement, sinon il passe son temps à collecter les déchets. `-1` désactive le plafond. La variable d'environnement `GOMEMLIMIT` l'emporte sur toutes ces options. Redémarrage nécessaire. |

### Sélection du CDN et de l'hébergeur {#cdn--host-selection}

> **Lien connexe :** Le test de latence réseau qui détermine les hôtes les plus rapides s'exécute périodiquement selon [`network_test_every_mins`](#user-agent--network) (par défaut : toutes les 1440 minutes / 24 heures).

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | Contrôle les serveurs de téléchargement RD que zurg privilégie. `auto` utilise ce que RD fournit. `force_cloudflare` réécrit l'hôte vers son jumeau `.cloud`, qui atteint la même machine via Cloudflare, utile lorsque les IP directes sont bloquées. `force_numbered` utilise directement les hôtes numérotés de RD. `force_location_<location>` (par ex. `force_location_syd`, `force_location_fra`) passe par les serveurs d'un pays précis. |
| `cdn_host_preference` | string | — | Alias hérité de `rd_cdn_host_preference`, conservé pour la compatibilité et réservé à Real-Debrid. Si les deux sont définis, celui explicite prime. |
| `tb_cdn_host_preference` | string | `"auto"` | Région du CDN TorBox. `auto` laisse le choix à TorBox ; `force_location_<region>` sert les téléchargements depuis cette région. Seules les régions annonçant actuellement un nœud de distribution peuvent être forcées, et la liste de sélection du tableau de bord ne propose que celles-là. Pas de repli sur la clé héritée : ses valeurs sont des codes de localisation Real-Debrid et n'ont aucun sens ici. |
| `number_of_hosts` | int | `0` (tous) | Limite zurg aux N hôtes de téléchargement les plus rapides. Après un test de vitesse des hôtes disponibles, zurg n'utilise que les N premiers. Mettez `0` pour utiliser tous les hôtes disponibles. Une valeur comme `3` réduit la répartition des connexions, mais garantit que vous utilisez toujours les serveurs les plus rapides. |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` et `force_location_*` s'excluent mutuellement.** RD ne publie un jumeau `.cloud` que pour ses hôtes numérotés : mesuré le 2026-08-09, les 25 sous-domaines numérotés en ont un et aucun des 22 sous-domaines propres à un pays n'en a. Un compte dont Cloudflare est activé dans les paramètres de son compte RD reçoit donc toujours un hôte numéroté, et aucune préférence de localisation ne peut être respectée pour lui. Zurg le détecte à partir du lien qu'il débloque au démarrage, ignore le sondage géographique qui ne peut pas aboutir, et journalise la raison si une localisation est tout de même configurée.

> **Note sur la vérification de `force_location_*` :** Avec une préférence de géolocalisation comme `force_location_nyk`, l'endpoint d'API RD `/rest/1.0/downloads` normalise les URL de téléchargement vers des serveurs numérotés (par ex. `128-4.download.real-debrid.com`), alors que la réponse de déblocage contenait en réalité un serveur géographique (par ex. `nyk7-4.download.real-debrid.com`). Le code de téléchargement lui-même embarque le serveur numéroté (par ex. le code `...4128` correspond au serveur `128-4`). Pour vérifier que le routage géographique fonctionne, consultez les journaux de zurg ou la réponse brute de déblocage : ne **vous fiez pas** à l'API de téléchargements de RD.

### Limites de débit {#rate-limits}

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `api_rate_limit_per_minute` | int | `250` | Nombre maximum d'appels API par minute vers chaque compte debrid ; la liste des torrents de Real-Debrid a sa propre limite, indiquée ci-dessous. Les services imposent leurs propres limites, et ce réglage évite que zurg soit bloqué pendant un moment. Ne l'augmentez que si vous savez que votre compte le permet. AllDebrid ne reçoit jamais plus de 500 appels par minute. |
| `torrents_rate_limit_per_minute` | int | `75` | Nombre maximum d'appels API RD par minute, spécifiquement pour l'endpoint `/torrents` utilisé pour récupérer votre liste de torrents. Ce réglage est séparé car la liste des torrents est l'appel API le plus fréquent et a sa propre dynamique de limitation. |
| `fetch_torrents_page_size` | int | `5000` | Nombre de torrents récupérés par page lors de la synchronisation de votre bibliothèque RD. 5000 est aussi la valeur maximale que Real-Debrid accepte, donc une valeur plus élevée sera ramenée à ce plafond. Une valeur plus petite signifie davantage d'appels avec des réponses plus légères. |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### Vérification des liens {#link-verification}

| Option | Type | Par défaut | Description |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | Contrôle la façon dont zurg vérifie que les liens de téléchargement sont toujours valides. Si faux, zurg utilise une requête `HEAD` (légère, aucune donnée transférée). Si vrai, zurg utilise un en-tête `Range` (`GET bytes=0-0`) qui ne télécharge qu'1 octet. Activez cette option si votre réseau ou les serveurs RD ne répondent pas correctement aux requêtes HEAD, ce qui provoque de fausses erreurs de liens. |

```yaml
use_range_verification: false
```

### Délais d'attente et nouvelles tentatives {#timeouts--retries}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `api_timeout_secs` | int | `60` | Nombre maximal de secondes d'attente pour qu'un appel à l'API debrid réponde, et pour se connecter à un serveur de news. Augmentez cette valeur si votre connexion est lente et que les appels expirent. |
| `download_timeout_secs` | int | `15` | Nombre maximal de secondes d'attente pour un hébergeur de téléchargement lors des vérifications de liens et des tests de vitesse, et durée pendant laquelle un serveur de news peut rester silencieux pendant la connexion ou l'envoi d'un article. La lecture depuis un hébergeur debrid n'est pas limitée par cette valeur. |
| `retries_until_failed` | int | `2` | Nombre de nouvelles tentatives d'un appel API échoué avant d'abandonner et de le marquer comme en échec. Des valeurs plus élevées ajoutent de la résilience face aux pannes temporaires de RD, mais ralentissent la détection des échecs. |
| `retry_503_errors` | bool | `false` | Si true, relance les requêtes qui reçoivent une réponse 503 (Service Unavailable) de RD. RD renvoie 503 pendant les opérations de maintenance ou en cas de surcharge. Activez cette option si vous rencontrez fréquemment des erreurs 503 qui se résolvent d'elles-mêmes rapidement. |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### Téléchargements et débogage {#downloads--debugging}

| Option | Type | Par défaut | Description |
|--------|------|------------|-------------|
| `get_downloads_limit` | int | `1000` | Nombre maximum d'entrées de téléchargement (hors torrents) à conserver pour chaque compte Real-Debrid, AllDebrid et TorBox, les plus récentes en premier. `-1` signifie aucune limite (tout récupérer), `0` n'en garde aucune, et un nombre positif fixe la limite (pour Real-Debrid, par pages entières de 250). C'est utile si vous utilisez la fonction de débridage direct de liens du service et que vous voulez voir ces fichiers dans zurg. zurg garde la liste en mémoire et elle grossit avec l'ancienneté du compte, donc ne mettez `-1` que si vous avez besoin de téléchargements d'hébergeurs plus anciens que les mille plus récents dans `__downloads__`. Si la clé est absente, la valeur est `1000` ; un `0` explicite est respecté comme « ne mettre aucun en cache » et déclenche un avertissement au démarrage, car il s'agit généralement d'une ancienne configuration écrite avant que `0` ne change de sens. |
| `load_dumped_torrents` | bool | `false` | Lorsqu'elle est à true, charge les données des torrents depuis le dossier `dump/` et ses sous-dossiers au démarrage. C'est un mécanisme de récupération : si zurg a déjà vidé l'état des torrents (par exemple lors d'un plantage), l'activer restaure cet état sans tout récupérer à nouveau depuis RD. |
| `log_requests` | bool | `false` | Lorsqu'elle est à true, journalise des statistiques détaillées pour chaque demande de téléchargement (chemin du fichier, temps de réponse, octets servis). Utile pour déboguer des problèmes de streaming ou comprendre les schémas d'accès. Génère un volume de journaux important : à désactiver en production. |
| `log_level` | string | `DEBUG` | Niveau de détail des journaux : `DEBUG`, `INFO`, `WARN`, `ERROR` ou `FATAL`. Le modifier depuis le tableau de bord prend effet immédiatement, sans redémarrage, et règle en une fois le niveau de chaque composant. Elle remplace la variable d'environnement `LOG_LEVEL`, donc le contrôle du tableau de bord fonctionne toujours sur un conteneur qui en embarque une ; omettez la clé pour laisser le choix à `LOG_LEVEL`. Une valeur qui ne correspond à aucun niveau est ignorée avec un avertissement au démarrage plutôt que de faire échouer l'application. |
| `disable_update_check` | bool | `false` | Au démarrage, zurg interroge GitHub pour connaître la dernière version publique, au maximum une fois par jour, et journalise une ligne si elle est sortie après la création de votre build. `true` arrête ces vérifications. |
| `traffic_alert_gb` | int | `0` | Avertit lorsqu'un compte debrid fait transiter plus de ce nombre de GiB via zurg en une journée (la journée se réinitialise à 00h05 CET, comme le quota de Real-Debrid). L'avertissement nomme les fichiers qui ont le plus sollicité le réseau durant l'heure en cours et ceux qui les ont lus, afin qu'un scan de bibliothèque ou un client qui télécharge des fichiers entiers apparaisse pendant qu'il se produit. zurg journalise aussi un résumé des plus gros fichiers de l'heure écoulée en début de chaque heure, ainsi qu'une ligne pour toute lecture unique d'au moins 1 GiB, que l'alerte soit définie ou non. `0` désactive l'alerte. |
| `traffic_alert_webhook` | string | — | Un webhook Discord vers lequel l'alerte de trafic est également publiée. Gardez-le privé : toute personne possédant l'URL peut publier dans ce canal. |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### Envoyer les logs au support {#sending-logs-to-support}

**Export Logs** sur le tableau de bord et `zurg support` envoient votre journal et votre configuration, tous deux anonymisés, au serveur de support de DMM, `logs.debridmediamanager.com`, et vous donnent un code à coller dans votre fil de support. Il n'existe aucun réglage pour cela. Si ce serveur est injoignable ou refuse l'envoi, les fichiers partent sur des hébergeurs de paste publics, essayés dans cet ordre : `paste.c-net.org`, `temp.sh`, `0x0.st`. Si votre pare-feu ne laisse zurg atteindre que certains hôtes, autorisez `logs.debridmediamanager.com`.

Un hôte qui répond 403 a refusé cette machine. zurg l'ignore donc pendant 24 heures, y compris `logs.debridmediamanager.com`. **Download Logs** sur le tableau de bord vous donne les mêmes fichiers anonymisés sans les envoyer ailleurs.

### Variables d'environnement {#environment-variables}

`config.yml` contient les paramètres. Ces variables sont aussi lues :

| Variable | Ce qu'elle fait |
|----------|-----------------|
| `TOKEN` ou `RD_TOKEN`, `MOUNT_PATH` | Renseignent le token Real-Debrid et le point de montage lorsque zurg crée `config.yml`. Ignorées une fois le fichier créé. |
| `PORT` | Remplace `port`. |
| `PROXY` | Utilisée lorsque `proxy` est vide. |
| `LOG_LEVEL` | Utilisée lorsque `log_level` est vide. |
| `GOMEMLIMIT` | Remplace `memory_limit_mb`. |
| `GITHUB_TOKEN` ou `GH_TOKEN` | Permet à `zurg update` de se connecter à GitHub lorsque la CLI GitHub ne l'est pas. Voir [cli.md](cli.md). |
| `OPENSUBTITLES_API_KEY` | Au démarrage, cherche l'identifiant IMDb des versions qui n'en ont pas encore, à partir du hash du fichier, sur OpenSubtitles. |

## 7. Dossiers et filtres {#7-directories--filters}

Définissez des dossiers virtuels qui organisent vos torrents selon des règles de filtre flexibles. Chaque dossier apparaît comme un dossier dans votre montage et n'affiche que les torrents correspondant à ses filtres.

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Trouver un fichier de fournisseur dans Shows {#find-a-provider-file-in-shows}

Utilisez l'authentification habituelle du tableau de bord de zurg pour cette requête en lecture seule.

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

Indiquez le hachage hexadécimal complet du torrent (40 chiffres), le nom du compte configuré (`provider`, sensible à la casse) et le `file_id` numérique de ce compte. TorBox peut numéroter les fichiers à partir de zéro. Deux comptes peuvent utiliser le même numéro pour des fichiers différents dans une version fusionnée.

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

Utilisez `path` tel que renvoyé, déjà échappé pour WebDAV. Il suit les renommages actuels des versions et des fichiers, les filtres de répertoires et `serve_strm_files`. Cette requête ne regarde que le répertoire nommé `shows`. Elle lit la bibliothèque locale sans ouvrir de fichiers ni contacter un fournisseur. Elle ne vérifie pas la disponibilité de la lecture.

Une requête mal formée renvoie 400. Un compte, une version ou un fichier visible introuvable renvoie 404, de même qu'une archive virtuelle sans correspondance directe de fichier. Si plusieurs entrées correspondent à l'ID ou partagent le même nom visible, la requête renvoie 409.

### Options des dossiers {#directory-options}

| Option | Type | Défaut | Description |
|--------|------|---------|-------------|
| `group` | string | le nom du dossier lui-même | Les dossiers qui partagent un groupe se disputent chaque torrent : il atterrit dans le premier dont les filtres correspondent, et dans aucun autre de ce groupe. Les dossiers de groupes différents ont chacun leur propre copie. **Assign** sur la page de gestion d'une release l'ajoute aussi à ce dossier, y compris dans le même groupe ; **Unassign** l'en retire. |
| `group_order` | int | `0` (traité comme `1`) | Priorité au sein du groupe — la plus petite passe en premier. En cas d'égalité, le nom du dossier départage. |
| `filters` | list | `[]` | Les règles qui décident de ce qui appartient ici. Un torrent correspond au dossier si **au moins une** entrée de la liste correspond. Une liste vide ou absente correspond à tous les torrents. |
| `only_show_the_biggest_file` | bool | `false` | N'affiche que le plus gros fichier de chaque torrent, en masquant les échantillons, les bonus et les fichiers annexes. |
| `only_show_files_with_size_lte` | int | `0` (désactivé) | Masque les fichiers plus grands que ce nombre d'octets. |
| `only_show_files_with_size_gte` | int | `0` (désactivé) | Masque les fichiers plus petits que ce nombre d'octets. |
| `rex_shows` | string | `""` (aucun) | Avec `rex_url` : le titre d'une bibliothèque de séries TV dans rex qui affiche les épisodes de ce dossier. |
| `rex_movies` | string | `""` (aucun) | Avec `rex_url` : le titre d'une bibliothèque de films dans rex qui affiche les films de ce dossier, ainsi que tout fichier que rex ne parvient pas à identifier comme un épisode. |
| `rex_music` | string | `""` (aucun) | Avec `rex_url` : le titre d'une bibliothèque musicale dans rex qui affiche les fichiers audio de ce dossier (`.flac`, `.mp3`, `.m4a`, `.m4b`), livres audio compris. Sans elle, aucun fichier audio n'est envoyé à rex. |
| `rex_photos` | string | `""` (aucun) | Avec `rex_url` : le titre d'une bibliothèque Photos dans rex qui affiche les bandes dessinées de ce dossier (`.cbz`, `.cbr`), chacune étant un album de ses pages, que Plex Web parcourt et lit sous forme de diaporama. Plex pour Android n'affiche aucune bibliothèque de photos. Les BD restent des fichiers sur le montage. |

Un fichier explicitement forcé visible dans zurg ignore les trois options de visibilité.

Pour les collections de films, laissez `only_show_the_biggest_file: false` pour
exposer chaque film. Le mettre à `true` masque volontairement les films plus
petits en plus des bonus, et le flux rex suit les mêmes règles de visibilité que
ce dossier. Si un coffret apparaît complet dans `__all__` mais incomplet dans un
dossier configuré, vérifiez ces options de visibilité ainsi que les filtres et la
priorité de groupe avant de modifier la détection des épisodes. Les dossiers
basés sur des tags peuvent passer devant `movies` même lorsque le torrent est
correctement reconnu comme une collection de films.

Définissez `rex_music` sur un dossier pour afficher son audio dans une bibliothèque musicale de ce titre : chaque fichier est une piste nommée d'après ses propres tags (titre, album, artiste de l'album, date, numéros de piste et de disque), et une piste sans titre s'affiche « Track N » plutôt que sous son nom de fichier. Un livre audio `.m4b` conserve ses chapitres. Rien n'identifie encore la musique : les pistes n'affichent que ce que disent leurs tags. Dans rex, activez « Store track progress » dans les paramètres avancés de la bibliothèque pour qu'un lecteur de livres audio reprenne là où il s'est arrêté.

Définissez `rex_shows` et/ou `rex_movies` sur un dossier pour lui donner sa propre bibliothèque dans rex ; les autres dossiers restent dans Movies et TV Shows. Un dossier qui ne définit qu'une seule des deux options garde le reste de ses fichiers dans Movies ou TV Shows. Redémarrez zurg après les avoir modifiées ; rex déplace alors les fichiers qu'il affiche déjà vers la nouvelle bibliothèque, historique de visionnage compris. Une bibliothèque supprimée dans Plex reste supprimée et ses fichiers retournent dans Movies et TV Shows, jusqu'à ce que vous la rajoutiez avec Add Library. zurg avertit au démarrage d'un titre vide ou d'un nom de dossier contenant un `/`, et l'ignore ; lorsque rex refuse de créer une bibliothèque, zurg consigne une fois la raison donnée par rex.

Pour les bandes dessinées, définissez `rex_photos` sur un dossier dont les filtres les sélectionnent. zurg lit la liste des pages de chaque BD une seule fois, en arrière-plan, et envoie ses pages à rex dès qu'il les a ; une BD que Real-Debrid a regroupée avec d'autres dans une même archive est lue à l'intérieur de celle-ci. Un album porte le nom du dossier de la release et du fichier BD, extension `.cbz` comprise.

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### Conditions de filtre {#filter-conditions}

| Condition | Type | Description |
|-----------|------|-------------|
| `id` | string | L'ID du torrent. Décisif : rien d'autre dans la même entrée n'est pris en compte. |
| `regex` | string | Le nom du torrent correspond au motif. |
| `not_regex` | string | Le nom du torrent ne correspond pas au motif. |
| `contains` | string | Le nom du torrent contient le texte (insensible à la casse). |
| `contains_strict` | string | Le nom du torrent contient le texte (sensible à la casse). |
| `not_contains` | string | Le nom du torrent ne contient pas le texte (insensible à la casse). |
| `not_contains_strict` | string | Le nom du torrent ne contient pas le texte (sensible à la casse). |
| `size_gte` | int | La taille totale du torrent est d'au moins ce nombre d'octets. |
| `size_lte` | int | La taille totale du torrent est d'au plus ce nombre d'octets. |
| `any_file_inside_regex` | string | Au moins un fichier du torrent correspond au motif. |
| `any_file_inside_not_regex` | string | Au moins un fichier du torrent ne correspond pas au motif. |
| `any_file_inside_contains` | string | Au moins un fichier contient le texte (insensible à la casse). |
| `any_file_inside_contains_strict` | string | Au moins un fichier contient le texte (sensible à la casse). |
| `any_file_inside_not_contains` | string | Au moins un fichier ne contient pas le texte (insensible à la casse). |
| `any_file_inside_not_contains_strict` | string | Au moins un fichier ne contient pas le texte (sensible à la casse). |
| `any_file_inside_size_gte` | int | Au moins un fichier fait au moins ce nombre d'octets. |
| `any_file_inside_size_lte` | int | Au moins un fichier fait au plus ce nombre d'octets. |
| `added_within_hours` | int | Le torrent a été ajouté il y a moins de ce nombre d'heures. Il quitte le répertoire dans la minute qui suit le moment où il devient plus vieux que cela. |
| `added_within_days` | int | Le torrent a été ajouté il y a moins de ce nombre de jours. Il quitte le répertoire de la même façon. |
| `added_after` | string | Le torrent a été ajouté à cette date ou après. Format `YYYY-MM-DD` ou `YYYY-MM-DD HH:MM`. |
| `added_before` | string | Le torrent a été ajouté avant cette date, mêmes formats. Associé à `added_after`, les deux conditions doivent être vraies. |
| `has_episodes` | bool | Détection d'épisodes : marqueurs de saison/épisode ou hachages CRC dans le nom du torrent ou des fichiers, numéro de saison seul (`S03`), d'épisode (`E06`) ou `1x02` dans le nom du torrent, ou une série de fichiers numérotés. Un torrent dont le plus gros fichier fait au moins 5 fois le second est considéré comme un film avec des bonus et rejeté, de même qu'un pack de films : chaque vidéo portant une année différente (une année entre crochets l'emporte sur une année dans une balise de l'uploader), ou 2 à 10 vidéos de 8 Go ou plus sans année dans leur nom. |
| `is_music` | bool | Au moins un fichier se termine par `.m3u`, `.mp3`, `.flac`, `.m4a` ou `.m4b`. |
| `has_tag` | string | Le torrent porte ce tag. Agit comme un verrou : sans lui, rien d'autre dans l'entrée ne peut correspondre. |
| `not_has_tag` | string | Le torrent ne porte pas ce tag, et agit de la même façon comme verrou. |
| `tags_match_all` | list | Tous les tags listés sont présents (insensible à la casse). |
| `tags_match_any` | list | Au moins un des tags listés est présent. |
| `tags_missing_all` | list | Aucun des tags listés n'est présent. |
| `tags_missing_any` | list | Au moins un des tags listés est absent. |
| `provider` | string | La version est détenue par ce compte, désigné par son `name` dans le bloc providers. C'est un verrou, pas une correspondance : combiné à une autre condition, les deux doivent être vraies. Seul, il place tout le compte dans le répertoire. |
| `not_provider` | string | Aucun compte détenant la version n'est celui-ci. Agit de la même façon comme verrou. |
| `and` | list | Chaque condition imbriquée doit correspondre. |
| `or` | list | Au moins une condition imbriquée doit correspondre. |

Les tags proviennent de l'analyse média — voir [tags.md](tags.md) pour la liste complète.

Les motifs s'écrivent `/expression/flags`, où les flags peuvent être `i` (insensible à la casse), `m` (multiligne), `s` (le point correspond aux sauts de ligne) et `x` (étendu). Une valeur sans barres obliques est compilée comme une expression régulière Go simple.

Chaque condition d'une même entrée de filtre doit être vraie : `has_episodes: true` et `tags_match_any: [zurg_aud_cze]` dans la même entrée ne correspondent qu'aux émissions avec une piste audio tchèque. Écrivez des entrées séparées, ou un bloc `or:`, lorsqu'une seule d'entre elles doit suffire. L'exception est `id` : une entrée qui en contient une correspond à ce torrent quelles que soient ses autres conditions, `provider` et `not_provider` mis à part, donc donnez-lui une entrée à part. Un bloc `and:` explicite a le même sens qu'une seule entrée et se lit mieux lorsqu'il est long :

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### Dossiers par compte {#per-account-directories}

Parallèlement à `__all__`, chaque compte configuré reçoit son propre répertoire, portant son nom : `__realdebrid__`, `__torbox__`, `__alldebrid__`, `__nzb__`. Ils ne sont pas configurés ; ils apparaissent parce que le compte existe, et disparaissent lorsqu'il est supprimé.

Avec un seul compte configuré, son répertoire contient exactement ce que contient `__all__`. Il est donc exclu de la liste de premier niveau du point de montage : un scanner ou `find` parcourant le montage lirait sinon la bibliothèque deux fois. Sur un montage rclone, il n'apparaît plus du tout ; pointez donc une bibliothèque média vers `__all__` à la place. Les requêtes WebDAV et HTTP directes vers ce chemin fonctionnent toujours.

Chacun contient tout ce que détient ce compte et, contrairement à un répertoire filtré, il détermine aussi où vont les lectures. Une release détenue par deux comptes n'est qu'une seule entrée dans la bibliothèque ; sans cela, chaque copie serait diffusée depuis le compte qui arrive en premier dans le bloc `providers` :

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

L'épinglage exclut les autres comptes au lieu de simplement privilégier celui qui est nommé. Il n'y a pas de bascule silencieuse : si TorBox ne peut pas servir le fichier, la lecture sous `__torbox__` échoue au lieu de répondre discrètement avec les octets de Real-Debrid. Les lectures ailleurs dans le montage ne sont pas affectées et basculent toujours normalement.

Deux conséquences découlent du fait que les comptes ne détiennent pas un contenu identique :

- Un répertoire ne liste que les fichiers que son compte détient réellement. Si TorBox a téléchargé une partie d'une release que Real-Debrid possède en entier, `__torbox__` n'affiche que cette partie.
- L'état cassé est évalué par compte. Un fichier mort sur Real-Debrid mais sain sur TorBox renvoie une 404 sous `__realdebrid__` et se lit sous `__torbox__`, tandis que le reste du montage continue de le servir.

Le répertoire porte le `name` du compte, qui vaut par défaut son `type`. Deux comptes sur un même service doivent avoir des noms distincts (`rd-main`, `rd-backup`) et reçoivent chacun un répertoire. Le backend Usenet s'appelle `nzb` par défaut, il apparaît donc sous `__nzb__` ; définissez `name: usenet` sur cette entrée de fournisseur si vous préférez parcourir `__usenet__`.

Vous pouvez renommer un compte plus tard. zurg voit les mêmes releases listées sous le nouveau nom et les y déplace. L'ancien répertoire disparaît avec l'ancien nom. Si un serveur média lit ce répertoire, pointez-le vers le nouveau avant de renommer.

Comme la même release apparaît sous chaque compte qui la détient, ainsi que dans vos répertoires filtrés, pointez un serveur média sur une partie du montage plutôt que sur l'ensemble, sinon il scannera plusieurs fois le même contenu.

Un compte nommé comme un répertoire déjà utilisé par zurg (`all`, `unplayable`, `dump`, `downloads`) ne reçoit aucun répertoire par compte, et zurg journalise un avertissement au démarrage plutôt que de remplacer le répertoire existant.

### Catalogues debrid locaux {#local-debrid-catalogs}

Chaque entrée de fournisseur debrid accepte un bloc `library` optionnel :

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` vaut `provider` par défaut. Avec `local`, ce sont les fichiers `.zurgtorrent` portables qui gèrent l'appartenance, et la lecture utilise les identifiants de ce compte. `path` vaut `torrents/<resolved-account-name>` par défaut et doit rester sous `torrents/`. zurg ne crée pas ce dossier : créez-le vous-même, afin qu'un partage non monté soit attendu au lieu d'être lu comme une bibliothèque vide. Un même dossier source ne peut pas appartenir à deux comptes activés. Les fournisseurs NZB conservent leur bibliothèque `nzbs/` existante.

Dans cet exemple, les deux jetons RD alimentent le même catalogue dans `torrents/rd-local/`. Le second jeton ne nécessite ni entrée de fournisseur ni dossier, et sa bibliothèque de torrents n'est pas importée. `download_tokens` garde son comportement de repli en cas de bande passante insuffisante ; il ne force pas chaque téléchargement à passer par le second jeton. Deux entrées de fournisseur `local` distinctes possèdent en revanche deux dossiers de catalogue différents, même si ce sont toutes deux des Real-Debrid. Les identifiants restent dans la configuration et ne sont jamais exportés dans les fichiers portables.

Voir [bibliothèques portables](../guides/local-libraries.md) pour l'export hors ligne, la migration depuis `dump/`, la sémantique du partage et les limites de lecture.

#### Déporter un compte en ligne vers une bibliothèque locale {#offloading-an-online-account-into-a-local-library}

Un compte Real-Debrid ou AllDebrid qui possède son catalogue (pas de `source`, ou `source: provider`) peut déplacer ses releases terminées dans une bibliothèque locale et les supprimer du compte, ce qui libère leurs emplacements :

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| Clé | Défaut | Signification |
|---|---|---|
| `library.offload_to` | aucun | Nom d'une entrée `source: local` activée, du même type. Seuls les comptes `realdebrid` et `alldebrid` l'acceptent, car seuls leurs liens continuent de fonctionner après la suppression du torrent. Elle ne peut pas désigner le compte lui-même. |
| `library.offload_after_mins` | `30` | Durée pendant laquelle une release doit avoir été complète sur le compte avant d'être déplacée automatiquement. Elle est comptée à partir du moment où zurg l'a vue complète pour la première fois, donc un redémarrage relance l'attente. Nécessite `offload_to`. |

Une release n'est déplacée que si chaque fichier a un lien qu'un autre compte peut utiliser, si rien ne la répare ou ne la télécharge, si aucun job Sonarr ou Radarr dans l'endpoint qBittorrent ne la mentionne encore, et si le déplacement conserve son nom de dossier et chacun des répertoires dans lesquels elle se trouve. Son dossier reste à sa place et aucun scan du serveur multimédia n'est lancé. La page de la release dans le tableau de bord permet de déplacer une seule release à la main, avec ou sans `offload_to`. Voir [bibliothèques portables](../guides/local-libraries.md#offload-an-online-account-into-a-local-library) pour l'ordre des étapes, ce qui se passe en cas d'échec, et comment la lecture locale sur un token partagé est protégée.
