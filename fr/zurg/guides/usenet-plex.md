# Comment streamer du Usenet dans Plex sans rien télécharger ? {#how-can-i-stream-usenet-in-plex-without-downloading}

Utilisez **zurg**. Placez un fichier NZB dans le dossier `nzbs` de zurg. En une seconde ou deux, la release apparaît dans le dossier `movies` ou `shows` de zurg. Plex la lit depuis là comme un fichier sur le disque. Quand vous appuyez sur lecture, zurg ne récupère auprès de votre fournisseur Usenet que les morceaux correspondant à la partie du film en cours. Rien n'attend un téléchargement complet. Vous n'avez besoin d'aucun gestionnaire de téléchargement comme SABnzbd ou NZBGet, et une release de 60 Go n'occupe pas 60 Go sur le disque. Usenet est présent dans les builds nightly de zurg pour les [sponsors de DMM](../../guides/sponsorship.md).

Il vous faut deux choses en plus de zurg. Un compte **fournisseur Usenet**, qui héberge les fichiers. Et des **NZB**, qui indiquent où se trouve chaque release. L'onglet **Usenet** de DMM trouve des NZB pour n'importe quel film ou série, donc un indexeur est facultatif. Vous découvrez tout cela ? [Usenet pour les débutants](../../guides/usenet-for-beginners.md) explique les différents éléments.

Pas de compte Usenet ? L'onglet **Usenet** de DMM peut aussi **Send** une release vers votre compte Real-Debrid. Elle se lit alors comme le reste de votre bibliothèque Real-Debrid, avec [la version gratuite de zurg](mount-real-debrid.md) ou [dans Plex](../../guides/real-debrid-plex.md).

[Comparez NZBDav et les autres lecteurs Usenet](../../guides/nzbdav-alternatives.md) pour les premières lectures, les recherches de position et les débits soutenus.

## Regarder la configuration {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Regardez sur YouTube en [anglais](https://youtu.be/VMk6CyNWWF0) ou en [portugais brésilien](https://youtu.be/Xk5gSjRNwxk).

## Ce dont vous avez besoin {#what-you-need}

- **Un parrainage.** Devenez sponsor sur [gatekeeper](https://gatekeeper.debridmediamanager.com/). Cela donne à votre compte GitHub l'accès à la version nightly de zurg.
- **Un compte chez un fournisseur Usenet** : son adresse de serveur, votre nom d'utilisateur, votre mot de passe et le nombre de connexions autorisées par votre abonnement.
- **Plex Media Server sur la même machine que zurg**, car Plex lit les fichiers dans les dossiers de zurg.

## 1. Installer zurg avec votre compte Usenet {#1-install-zurg-with-your-usenet-account}

Chaque page de configuration commence par un installeur d'une ligne : [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) ou [Docker](../setup/docker.md). Quand il demande `Choose one or more providers in priority order:`, tapez `4` pour **Usenet (NZB)**. Il demande ensuite :

| Il demande | Vous tapez |
|---|---|
| `Usenet server host:` | L'adresse du serveur de votre fournisseur, par exemple `news.example.com` |
| `Usenet username:` | Votre nom d'utilisateur Usenet |
| `Usenet password` | Votre mot de passe. Il reste masqué pendant la saisie. |
| `Usenet port [563]:` | Appuyez sur Entrée. `563` est le port chiffré. |
| `Usenet connections [8]:` | Le nombre de connexions autorisées par votre abonnement. zurg lit à ce rythme, donc une valeur basse ralentit la lecture. |

Vous avez déjà un compte debrid dans zurg ? Tapez les deux, par exemple `1,4` pour Real-Debrid et Usenet. Les deux finissent dans les mêmes dossiers `movies` et `shows`.

Au démarrage, zurg vérifie votre compte Usenet. S'il n'arrive pas à se connecter, le journal affiche `Cannot reach the news server for nzb:` suivi de la raison.

## 2. Ajouter un NZB {#2-add-an-nzb}

1. Sur [DMM](https://debridmediamanager.com), ouvrez un film ou une série et appuyez sur l'onglet **Usenet**.
2. Appuyez sur l'icône de fichier au bout d'une ligne. Elle enregistre le NZB, nommé d'après la version.
3. Copiez le fichier dans le dossier `nzbs` du dossier de zurg. Avec Docker, c'est le dossier `nzbs` à côté du fichier compose.

Le journal de zurg affiche `Loaded NZB <name>: <n> files` et la version apparaît sous `movies` ou `shows`.

Gardez les NZB directement dans `nzbs`. zurg ignore les sous-dossiers et les fichiers `.nzb.gz`. Pour en savoir plus sur le nommage et les versions particulières : [Ajouter des fichiers NZB](usenet.md#3-add-nzb-files).

## 3. Ajouter les dossiers dans Plex {#3-add-the-folders-in-plex}

Ajoutez le dossier `movies` de zurg à Plex en tant que bibliothèque **Movies** et `shows` en tant que bibliothèque **TV Shows**, puis laissez zurg prévenir Plex des nouvelles sorties. [Une bibliothèque Real-Debrid dans Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) couvre ces deux étapes. Elles sont identiques pour Usenet.

## 4. Laisser Sonarr et Radarr le récupérer (facultatif) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg agit comme SABnzbd.** Sonarr et Radarr lui envoient le NZB et importent la release sans rien télécharger. Voir [Sonarr et Radarr pour Usenet](sonarr-radarr.md).
- **DMM est l'indexeur.** Le flux Newznab de DMM recherche sur Usenet pour Sonarr, Radarr et Prowlarr avec votre clé API DMM. Voir [Quel indexeur utiliser dans Sonarr et Radarr](../../dmm/sonarr-radarr-indexer.md).
- **Ou zurg fait la recherche tout seul.** Avec votre clé API DMM dans la configuration de zurg, zurg récupère ce sur quoi vous appuyez **Want** dans DMM. Voir [Liste de souhaits DMM](dmm-wanted.md).

## Quand quelque chose ne va pas {#when-something-is-wrong}

| Ce que vous voyez | Quoi faire |
|---|---|
| Journal de zurg : `Cannot reach the news server for nzb: ...` | zurg n'arrive pas à se connecter à votre fournisseur. Vérifiez l'adresse du serveur, le nom d'utilisateur et le mot de passe. Le port `563` va avec TLS, le port `119` sans TLS. |
| Journal de zurg : `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | Le NZB a bien été lu, mais zurg ne peut pas joindre votre fournisseur pour le lire. Corrigez le compte comme dans la ligne ci-dessus. |
| Votre fournisseur refuse les connexions, par exemple `502 Too many connections` | Les connexions de zurg sont réglées plus haut que ce que votre forfait autorise, ou une autre appli utilise le même identifiant. Baissez `connections` dans `config.yml` au nombre prévu par votre forfait. |
| Aucune ligne `Loaded NZB` après avoir copié un fichier | Le fichier est dans un sous-dossier, se termine par `.nzb.gz`, ou n'est pas dans le dossier `nzbs` de zurg. Placez-le directement dans `nzbs`. |
| Une release apparaît avec un nom aléatoire, une suite de lettres et de chiffres | zurg nomme une release d'après son fichier NZB. Renommez le `.nzb` avec le nom de la release. L'onglet Usenet de DMM l'enregistre directement sous le bon nom. |
| La lecture saccade ou un trou est silencieux | Des morceaux de la release ont disparu chez votre fournisseur. zurg les reconstitue quand le post contient des fichiers de réparation. Un second fournisseur règle la plupart de ces cas : voir [un second serveur de news](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex ne trouve rien | Vérifiez que la release est bien dans le dossier `movies` ou `shows` de zurg, puis appuyez sur **Scan Library Files** dans Plex. |

Le tableau complet se trouve dans [Usenet avec zurg](usenet.md#troubleshooting). Toujours bloqué ? Posez la question dans le forum **zurg-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../../guides/remote-help.md) indique quoi inclure.

## Questions

### Faut-il SABnzbd ou NZBGet ? {#do-i-need-sabnzbd-or-nzbget}

Non. zurg lit la release directement depuis ton fournisseur. Pour Sonarr et Radarr, zurg répond lui-même comme un SABnzbd.

### Combien d'espace disque faut-il ? {#how-much-disk-does-it-need}

Très peu. zurg garde un petit cache des morceaux lus récemment, 512 Mo par défaut. Il ne stocke jamais de versions complètes.

### Faut-il un indexeur ? {#do-i-need-an-indexer}

Pas pour commencer. L'onglet **Usenet** de DMM trouve des NZB pour n'importe quel film ou série. Un indexeur Newznab que vous avez déjà chez vous fonctionne aussi.

### Ça marche avec Jellyfin, Emby ou Infuse ? {#does-it-work-in-jellyfin-emby-or-infuse}

Oui. Ils lisent les mêmes dossiers `movies` et `shows`. Pour Jellyfin seul, [configurez le plugin zurg NZB](usenet-jellyfin.md) sans montage.

### Puis-je regarder sans serveur Plex ? {#can-i-watch-it-without-a-plex-server}

Oui, avec rex. Chaque application Plex la voit comme un serveur Plex, et zurg lui envoie votre bibliothèque Usenet. Voir [Regarder votre bibliothèque debrid dans Plex sur votre TV](../../rex/debrid-plex-tv.md).
