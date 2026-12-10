# Quelle configuration dois-je utiliser ? {#which-setup-should-i-use}

**[Trouvez votre configuration avec le questionnaire interactif](https://debridmediamanager.com/choose-your-setup).** Répondez à quelques questions sur vos comptes de lecteur et votre hébergement. Il vous donne les itinéraires, les prérequis et les liens de configuration. Aucune connexion nécessaire.

Vous ne savez pas ce que signifie un nom ? [Ce que fait chaque élément](glossary.md) donne une ligne pour chacun.

**Commencez par l'application dans laquelle vous voulez regarder.** Vous n'avez pas besoin de tous les éléments. DMM vous aide à choisir les versions. Un fournisseur fournit les fichiers. zurg peut les transformer en une bibliothèque partagée. rex présente une bibliothèque aux applications Plex. Certains itinéraires sautent un élément.

Cette carte couvre les itinéraires pris en charge, vérifiés le **10 novembre 2026**. Elle inclut des alternatives externes qui suppriment une étape. Les addons et appareils tiers peuvent toujours différer. Suivez le guide lié et ses limites testées.

## Choisissez selon ce que vous utilisez déjà {#pick-by-what-you-already-use}

Sur téléphone, faites glisser un tableau vers la gauche pour voir toutes ses colonnes.

| J'ai / je veux… | Choisir cette voie | Pourquoi la choisir ? | Ce que vous acceptez |
|---|---|---|---|
| Stremio ou Nuvio et un compte debrid ou Easynews ; pas de serveur à maintenir | **[DMM Cast](../dmm/stremio.md) → Stremio ou Nuvio**, ou votre addon de flux existant | Regarder via votre compte sans faire tourner zurg, rex ou un serveur multimédia | L'addon et le fournisseur doivent fournir un flux lisible ; l'appareil gère la lecture |
| Kodi et un compte debrid, Easynews ou TorBox Pro | **Addon Kodi de DMM → votre compte** | Parcourir, rechercher et lire dans Kodi ; appairer depuis votre téléphone. La bibliothèque TorBox de l'addon inclut les téléchargements NZB hébergés | Kodi s'occupe de la lecture. Une liste de souhaits d'un sponsor nécessite toujours zurg pour traiter les demandes |
| Un seul film à regarder dans mon lecteur habituel | **DMM Watch → lecteur externe** | Aucun serveur de bibliothèque nécessaire | Installer un lecteur pris en charge et choisir un fichier qu'il peut lire |
| Infuse, Kodi ou un autre lecteur WebDAV | **WebDAV du fournisseur** sans hôte ; **zurg → lecteur WebDAV** lorsqu'un hôte peut rester allumé | Parcourir une bibliothèque cloud sans Plex, Jellyfin, Emby ni rex | Real-Debrid, AllDebrid, Premiumize, TorBox et Debrid-Link servent leur propre WebDAV, avec leur propre organisation des dossiers. Offcloud n'en propose pas, il faut donc zurg. zurg nécessite un hôte qui reste allumé pendant que vous regardez |
| Kodi ou un autre lecteur important des fichiers `.strm` | **[zurg → export STRM](../zurg/reference/config.md#streaming-mode) → lecteur compatible** | Importer une bibliothèque cloud via des URL de flux, sans monter de système de fichiers | Garder zurg en marche à l'adresse `base_url` accessible et partager le répertoire `strm/` exporté avec le lecteur. La lecture debrid redirige vers le fournisseur. Vérifiez les règles d'IP et de jeton dans les réglages liés |
| Serveur Plex Media Server déjà fonctionnel | **zurg → dossier monté → Plex Media Server → appli Plex** | Garder votre serveur, ses bibliothèques et vos habitudes | Faire tourner zurg et un montage de système de fichiers en parallèle du serveur ; les analyses lisent des fichiers distants |
| Applis Plex, mais sans envie de maintenir une bibliothèque montée | **zurg → rex → appli Plex** | zurg fournit la bibliothèque à rex sans montage ni Plex Media Server | Les deux services restent en marche ; vérifiez la compatibilité des applis de rex et les consignes de compte |
| Addons Stremio, mais je préfère les applis Plex | **Addons → rex-stremio → rex → appli Plex** | Transformer les catalogues d'addons en bibliothèques Plex ; zurg est facultatif | Faire tourner rex et rex-stremio ; les addons de flux doivent renvoyer des URL lisibles, pas des torrents bruts |
| Jellyfin est le moyen d'accès de mes lecteurs à la bibliothèque | **Plugin du fournisseur dans Jellyfin → client compatible** | Aucun service zurg séparé ni montage | Jellyfin 12 et le ou les plugins correspondants ; les plugins ont leurs propres limites d'archives |
| Emby est le moyen d'accès de mes lecteurs à la bibliothèque | **Plugin du fournisseur dans Emby → client compatible** | Tout reste dans le serveur Emby existant | Utiliser une version d'Emby prise en charge ; ces six plugins couvrent debrid, pas Usenet direct |
| Jellyfin/Emby plus des consommateurs ayant besoin de leur propre accès système de fichiers/WebDAV | **zurg → montage → Jellyfin/Emby** | Une même bibliothèque peut servir plusieurs consommateurs | Maintenir le montage et les chemins du serveur ; les autres consommateurs peuvent utiliser zurg directement |
| Fichiers NZB, mon propre compte Usenet et Jellyfin | **Plugin NZB dans Jellyfin → client compatible** | Diffuser des NZB sans service zurg séparé | Accès NNTP et version de Jellyfin prise en charge ; le plugin exclut les membres d'archive compressés ou chiffrés et ne répare pas avec PAR2 |
| Un lecteur matériel qui lit des partages SMB | **zurg → montage → partage SMB de l'hôte → lecteur** | Garder le navigateur de fichiers natif du lecteur et sa lecture | L'hôte fournit le SMB ; zurg lui-même fournit du WebDAV, pas un serveur SMB |
| Mon propre compte Usenet et Stremio | **Indexeur Newznab → addon Stremio de zurg → Stremio** | Rechercher au moment de la lecture et diffuser via votre compte de news | Un zurg en marche, l'accès à un indexeur et des identifiants NNTP ; un autre appareil a besoin d'une adresse HTTPS accessible pour l'addon |
| Un appareil Android/Google TV, sans autre ordinateur | **zurg+rex Android → lecteur sur cet appareil, ou les applis Plex dessus et autour de votre domicile** | Faire tourner zurg et rex sur un appareil Android, votre propre serveur Plex sur votre téléphone ou votre box TV, pour cet écran et les applis Plex autour de votre domicile | Accès sponsor, installation latérale et fonctionnement en arrière-plan ; Usenet nécessite Android 64 bits ; les NZB hébergés TorBox ne sont pas disponibles sur Android |
| Un appareil Android/Google TV et des addons Stremio, YouTube, Spotify ou des fichiers sur un NAS | **rex pour Android → les applis Plex dessus et autour de votre domicile** | rex et ses addons sur l'appareil, gratuits et sans ordinateur | Installation latérale et fonctionnement en arrière-plan ; les addons de flux doivent renvoyer des URL lisibles, pas des torrents bruts ; les fichiers sur un NAS nécessitent un addon que vous écrivez. Pour votre bibliothèque debrid et Usenet, les sponsors utilisent zurg+rex (la ligne ci-dessus) |
| Fichiers déjà présents sur un disque/NAS | **Serveur multimédia existant ou lecteur réseau** ; **source HTTP → rex** si vous voulez rex | Continuer à utiliser les fichiers que vous possédez ; aucun compte debrid ou Usenet nécessaire | rex a besoin de métadonnées soumises via son API de flux et d'un accès HTTP aux fichiers ; le producteur de flux et le serveur de fichiers peuvent être séparés. rex ne parcourt pas les disques |
| Médias HTTP diffusables ou mon propre serveur HTTP | **Source HTTP + flux rex → rex → applis Plex**, ou un lecteur compatible directement | Utiliser une source existante sans debrid ni zurg | rex a besoin d'un producteur de flux qui envoie l'identité et les détails du média ; une simple URL ne fournit pas ces métadonnées |

Commencer ici : [DMM Cast](https://debridmediamanager.com/stremio/) · [Kodi](https://debridmediamanager.com/kodi) · [Réglages DMM](https://debridmediamanager.com/settings) · [Installation de zurg](../zurg/setup/index.md) · [rex avec zurg](../rex/with-zurg.md) · [rex avec les addons Stremio](../rex/stremio.md) · [Plugins Jellyfin](https://debridmediamanager.com/jellyfin) · [Plugins Emby](https://debridmediamanager.com/emby) · [Addon Stremio de zurg](../zurg/guides/stremio.md) · [zurg+rex sur Android](../zurg/guides/android.md) · [rex pour Android](../rex/android.md) · [rex avec n'importe quelle source](../rex/any-source.md).

Le lien Cast commence par Real-Debrid. Utilisez la page d'installation pour [TorBox](https://debridmediamanager.com/stremio-torbox/), [AllDebrid](https://debridmediamanager.com/stremio-alldebrid/), [Premiumize](https://debridmediamanager.com/stremio-premiumize/), [Offcloud](https://debridmediamanager.com/stremio-offcloud/), [Debrid-Link](https://debridmediamanager.com/stremio-debridlink/) ou [Easynews](https://debridmediamanager.com/stremio-easynews/) si vous utilisez ce compte. Cast désigne ici l'**addon DMM**, et non Chromecast ni la duplication d'écran. Nuvio utilise le même addon : collez le lien de l'addon depuis la page Cast dans Nuvio.

## La carte de lecture {#the-playback-map}

Les flèches signifient « fournit une bibliothèque ou un flux lisible à ». Ce ne sont pas des schémas de routage de paquets : selon la route, le lecteur peut récupérer les données auprès du fournisseur, ou le serveur peut transporter les octets lui-même.

[Ouvrir la carte de lecture en grand format](../assets/setup-routes/playback.svg) pour zoomer ou l'enregistrer.

```mermaid
flowchart TD
    A[Debrid account] --> B[DMM Cast]
    E[Easynews account] --> B
    B --> C[Stremio]
    A --> K[DMM Kodi addon]
    E --> K
    K --> KD[Kodi]
    A --> D[Provider WebDAV, when offered]
    D --> W[WebDAV or SMB player]
    D --> KD
    A --> V[DMM Watch]
    E --> V
    V --> F[External player]
    A --> Z[zurg]
    N[Own Usenet account] --> Z
    T2[TorBox hosted NZBs] --> Z
    T2 --> TC[TorBox Cast]
    TC --> C
    T2 --> K
    Z --> W[WebDAV or SMB player]
    Z --> F
    Z --> KD
    Z --> ZA[Stremio NZB search addon]
    ZA --> C
    Z --> M[Filesystem mount]
    M --> SMB[Host SMB share]
    SMB --> W
    M --> S[Plex Media Server, Jellyfin or Emby]
    S --> P[Compatible server clients]
    Z --> R[rex]
    T[Stremio catalogs and URL stream addons] --> X[rex-stremio]
    X --> R
    H[Other HTTP source with rex feed] --> R
    R --> Q[Plex apps]
```

La branche de recherche NZB de Stremio a besoin d'un compte NZB (`nzb`, ou `torbox_nzb` pour les releases que TorBox possède déjà) et d'un indexeur Newznab. Les NZB hébergés sur TorBox peuvent aussi être lus via TorBox Cast ou l'addon Kodi, sans zurg. La branche mount-to-SMB nécessite un partage séparé configuré sur l'hôte.

Deux routes plus petites méritent d'être gardées à part :

[Ouvrir la carte des plugins en grand format](../assets/setup-routes/plugins.svg).

```mermaid
flowchart LR
    D[Debrid account] --> J[Plugin inside Jellyfin or Emby]
    J --> A[Compatible server clients]
    U[NZBs and own news account] --> N[NZB plugin inside Jellyfin]
    N --> F[Compatible Jellyfin clients]
```

Les plugins sont des intégrations séparées. Le mot « zurg » dans le nom d'un plugin ne veut **pas** dire que tu dois faire tourner l'application zurg. Il ne promet pas non plus les mêmes fonctionnalités. La bibliothèque de torrents du plugin TorBox est séparée du backend NZB hébergé de zurg.

## Choisissez d'où viennent les fichiers {#choose-where-the-files-come-from}

Un **indexeur** trouve les releases. Un **torrent ou NZB** décrit comment en récupérer une. Un **fournisseur** fournit les données. Un **lecteur** les décode. L'accès à l'un ne donne pas accès aux autres.

| Entrée | Qui obtient/sert la vidéo ? | Ce qu'il te faut | Quand c'est utile |
|---|---|---|---|
| Torrent en cache, magnet ou fichier torrent | Ton fournisseur debrid | Un compte pris en charge par l'intégration que tu as choisie | Souvent l'attente la plus courte quand la release exacte est déjà disponible |
| Torrent non mis en cache | Le fournisseur debrid le télécharge d'abord | Un compte qui accepte le torrent, des sources disponibles et de la place dans ses limites | Une release qui te plaît n'est pas en cache ; attends-toi à un délai et à un échec possible |
| NZB, avec tes propres comptes news | Le backend **Usenet direct** de zurg, ou le plugin NZB de Jellyfin, lit les articles au besoin | Des NZB, un accès NNTP et l'intégration que tu as choisie ; un accès indexeur si tu veux faire des recherches | Choisis tes fournisseurs/backbones, utilise des comptes de secours, évite de stocker les vidéos entières en local |
| NZB, via le service hébergé de TorBox | **TorBox le récupère et le répare**, puis sert les fichiers terminés | TorBox Pro ; envoie via DMM ou le backend **TorBox hosted NZB** de zurg | Tu veux des NZB sans gérer les identifiants de ton serveur news ni le décodage en local |
| Résultat Usenet de DMM envoyé à Real-Debrid | Le service de transfert hébergé de DMM le récupère et le transmet à **ta bibliothèque Real-Debrid** | Real-Debrid et un quota de transfert DMM disponible | Tu regardes déjà via RD et tu veux cette release là-bas ; pas besoin de compte NNTP personnel |
| Résultat de recherche Easynews | Easynews sert un téléchargement/flux HTTP direct | Ton propre compte Easynews | Regarder ou caster depuis DMM, ou utiliser la route Easynews Cast/Kodi, sans construire une bibliothèque NZB |
| Lien de téléchargement HTTP(S) direct | Une source HTTP ou un lecteur compatible, ou un fournisseur qui prend en charge ce téléchargement | Accès à l'URL média réelle ; un compte fournisseur adapté si tu l'importes ou la débloques là-bas | Tu as déjà une URL de fichier plutôt qu'un torrent/NZB |
| Fichiers sur ton disque ou NAS | Ton serveur de fichiers/médias | Stockage local et un lecteur qui peut y accéder | Propriété hors ligne, vidéos personnelles, ou conservation d'une collection existante |

zurg prend en charge **Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud et Debrid-Link**. Tu peux combiner plusieurs comptes dans une même bibliothèque. Les caches, les quotas et la disponibilité des fichiers restent différents. Un badge « en cache » est une indication, pas une garantie de lecture. Voir [fournisseurs](../zurg/providers/index.md).

### « Usenet sans compte Usenet » : quelle voie ? {#usenet-without-a-usenet-account-which-route}

[Ouvre la carte Usenet en taille réelle](../assets/setup-routes/usenet.svg).

```mermaid
flowchart TD
    N[NZB or Usenet search result] --> O{Who fetches it?}
    O --> A[Your news accounts]
    A --> J[Jellyfin NZB plugin]
    J --> F[Compatible Jellyfin clients]
    A --> Z[zurg direct Usenet]
    Z --> V[Your chosen zurg playback route]
    O --> T[TorBox Pro hosted Usenet]
    T --> B[TorBox completed files]
    B --> C[DMM TorBox Cast, the Kodi addon or zurg hosted NZB library]
    O --> D[DMM hosted transfer]
    D --> R[Your Real-Debrid library]
    R --> P[Your chosen RD playback route]
```

**Choisis TorBox hosted NZBs** quand tu veux que TorBox télécharge et répare. DMM lui envoie le NZB. Les nightlies actuelles de zurg utilisent le type de provider `torbox_nzb` et acceptent les NZB du répertoire de surveillance et de l'interface SABnzbd. [TorBox hébergé Usenet](../zurg/providers/torbox-nzb.md) explique sa configuration dans zurg. Un cache miss doit finir avant la lecture. Les téléchargements partagent les slots avec les torrents. Les fichiers conservés peuvent expirer, et zurg ne promet pas de récupérer à nouveau une release expirée. Garde le NZB pour une future récupération.

**Choisis direct Usenet** quand zurg doit lire via tes propres comptes de news, y compris les comptes de secours ou de blocs. Il utilise `nzb` avec des identifiants NNTP. Un identifiant de serveur de news TorBox va aussi ici. C'est séparé de TorBox hosted NZBs. Voir [TorBox NNTP](../zurg/providers/torbox-news-server.md) et [ses offres](https://torbox.app/pricing).

**Une instance zurg utilise soit `nzb`, soit `torbox_nzb`.** Les deux gèrent le répertoire de surveillance des NZB. Lance les deux avec des instances et des répertoires de travail séparés. Avec `dmm_api_key` sur les deux, [désactive la source `dmm-wanted` sur l'une](../zurg/guides/dmm-wanted.md#two-zurgs-on-one-key), sinon chaque titre Wanted est récupéré deux fois. Les deux peuvent cohabiter avec des providers torrent. L'addon Stremio de zurg envoie son choix vers le compte NZB que l'instance possède. Avec `torbox_nzb`, seule une release déjà détenue par TorBox démarre pendant l'attente de l'addon, et seulement si aucun autre envoi NZB n'attend.

**Choisis DMM → Real-Debrid** quand tu veux la release dans ta bibliothèque RD. C'est un transfert hébergé avec files d'attente et quotas. Un job non mis en cache prend du temps. Cela n'ajoute pas de support NNTP natif à Real-Debrid ni aux autres providers debrid. Le résultat DMM et [la page Transfers](https://debridmediamanager.com/transfers) affichent la progression.

Avec Easynews, **Watch** et **Cast** lisent ses fichiers HTTP, et **Download NZB** enregistre le NZB de la release. **Send to zurg** envoie ce NZB sur ta liste de souhaits de sponsor. Cela demande un backend NZB configuré. Un login Easynews dans DMM ne configure pas le compte NZB de zurg.

### Et les liens HTTP ? {#what-about-http-links}

DMM dans la boîte de dialogue **Add** de TorBox accepte les liens HTTP(S) directs comme téléchargements web. zurg les expose dans `__downloads__`. Un élément présent là-bas n'est pas automatiquement un élément de bibliothèque rex identifié. Les téléchargements non restreints de Real-Debrid peuvent aussi y apparaître. DMM TorBox Cast inclut les téléchargements web et Usenet terminés, ainsi que les torrents. Une page web peut quand même nécessiter une autre intégration, à cause des connexions, des URL qui expirent, du DRM ou de son propre lecteur.

**rex prend en charge les médias HTTP(S) diffusables via son API de flux.** Une [source ou un addon](../rex/any-source.md) envoie l'adresse du média et ses métadonnées. rex les rend ensuite disponibles dans les applications Plex. Le serveur de fichiers et le producteur de flux peuvent être séparés. Aucun compte zurg ou debrid n'est nécessaire. [rex-stremio](../rex/stremio.md) fait cela pour les addons Stremio compatibles. Les magnets bruts et les flux torrent uniquement ne fonctionnent pas. HLS nécessite la configuration FFmpeg de rex. rex utilise l'identité fournie par sa source.

## Décidez comment les titres sont ajoutés {#decide-how-titles-get-added}

La lecture et l'acquisition sont deux choix distincts. Vous pouvez changer la façon dont un titre est demandé sans remplacer l'application avec laquelle vous le regardez.

| Comment vous choisissez les titres | Itinéraire | Pourquoi l'utiliser ? |
|---|---|---|
| Choisir la version exacte | Recherche/bibliothèque DMM → fournisseur ; ou un NZB → votre backend NZB sélectionné | Contrôler vous-même l'édition, la taille et la version |
| Appuyer sur Want, ou suivre une liste Trakt/MDBList | [DMM Wanted](../zurg/guides/dmm-wanted.md) → acquisition zurg | Films et nouveaux épisodes automatiques sans faire tourner Sonarr/Radarr ; parrainage requis |
| Demandes familiales dans Seerr/Overseerr/Jellyseerr | [Seerr via DMM](../dmm/seerr.md) → Wanted → zurg, ou [l'adaptateur Seerr de zurg](../zurg/guides/acquisition.md) → acquisition zurg | Interface de demande familière sans serveur arr ; parrainage requis. Seerr doit être configuré avec un serveur Plex, Jellyfin ou Emby |
| Vous avez déjà une liste de suivi Plex | [Liste de suivi Plex](../zurg/guides/plex-watchlist.md) → acquisition zurg | Continuer à ajouter des titres dans Plex et laisser zurg chercher via vos indexeurs configurés |
| Vous voulez un suivi détaillé et des profils de qualité dans Sonarr/Radarr | DMM ou vos indexeurs → arr → interface de client de téléchargement zurg → bibliothèque | Garder les décisions et le flux d'import d'arr ; davantage de services et de configuration des chemins |
| Vous voulez choisir uniquement au moment d'appuyer sur Play | DMM Cast/Kodi, un autre addon de streaming, ou la recherche Stremio de zurg | Inutile de constituer à l'avance une bibliothèque gérée de chaque titre |

Pour l'itinéraire arr recommandé avec DMM + zurg, **DMM est l'indexeur et zurg est le client de téléchargement**. DMM propose [Torznab](https://debridmediamanager.com/torznab) et [Newznab](https://debridmediamanager.com/newznab). Les deux nécessitent un parrainage actif. Prowlarr est facultatif. zurg fournit des interfaces [qBittorrent](../zurg/guides/sonarr-radarr-torrents.md) et [SABnzbd](../zurg/guides/sonarr-radarr.md). Vous n'avez pas besoin de ces applications de téléchargement en plus de zurg. [zurg peut aussi lancer la recherche pour arr](../zurg/guides/sonarr-radarr-fetch.md).

Si vous voulez des **copies locales complètes**, téléchargez les fichiers depuis votre fournisseur ou depuis zurg. Vous pouvez aussi utiliser la fonction de téléchargement hors ligne d'un lecteur, ou un gestionnaire de téléchargement classique et une bibliothèque sur disque. Vérifiez vos quotas, et lisez les fichiers enregistrés sans connexion réseau. Les fichiers virtuels de zurg, les liens `.strm` et les [catalogues debrid locaux](../zurg/guides/local-libraries.md) ne sont pas des copies hors ligne. Les catalogues locaux ne stockent que des enregistrements. La lecture dépend toujours du fournisseur.

## Les compromis importants avant l'installation {#the-tradeoffs-that-matter-before-installing}

| Question | Ce qui change ton choix |
|---|---|
| Une autre machine doit-elle rester allumée ? | Les routes Cast/Kodi hébergées, le WebDAV des fournisseurs et DMM Watch n'ont pas besoin de ton propre serveur. zurg, rex, rex-stremio et les plugins de serveur multimédia ont besoin de leur hôte pendant que tu regardes. Sur un appareil Android, zurg+rex fait tourner zurg et rex, et rex pour Android fait tourner rex avec ses addons, y compris les addons Stremio ; rex-stremio et les plugins de serveur multimédia ont toujours besoin d'un hôte classique. Un hébergement loué ou géré change qui fait tourner le service, pas la route elle-même. |
| Ta TV va-t-elle lire le fichier ? | Les routes WebDAV et addons dépendent des codecs, de l'audio et des sous-titres que le lecteur gère. zurg transmet les octets ; ce n'est pas un transcodeur vidéo. Plex Media Server, Jellyfin, Emby ou rex avec FFmpeg peuvent convertir si besoin, avec le matériel et les capacités du serveur ou de l'application adaptés. |
| Quel espace disque ? | Le streaming évite de stocker toute la collection. Prévois de la place pour les bases de données, les visuels, les caches et tout travail de réparation, de transcodage ou de téléchargement hors ligne. « Pas de téléchargement complet au départ » ne veut pas dire zéro espace disque utilisé. |
| Qui paie la bande passante ? | Les quotas de trafic des fournisseurs s'appliquent toujours. Un proxy serveur transporte le trafic de lecture et utilise sa bande passante sortante ; la lecture directe déplace la connexion vers le spectateur. L'analyse de la bibliothèque peut aussi lire les fichiers distants. |
| Est-ce que ça marche hors de chez toi ? | Les addons hébergés évitent d'exposer ton propre serveur. Les services auto-hébergés ont besoin d'une adresse accessible de façon sécurisée ; une adresse LAN seule ne fonctionnera pas à distance. Voir [accès distant à rex](../rex/any-source.md#use-it-outside-your-home-optional) et le [guide HTTPS de Stremio](../zurg/guides/stremio.md#installing-it-on-another-device). |
| La famille peut-elle l'utiliser en même temps ? | Vérifie les règles d'IP et de connexions simultanées de ton fournisseur, ainsi que le modèle de partage du serveur. L'utilisation de Real-Debrid doit rester sur une seule IP publique ; des liens directs vers différents foyers peuvent enfreindre cette règle, même quand une bibliothèque centrale les a fournis. N'active pas les redirections sans comprendre d'où viennent les téléchargements. |
| Qu'est-ce que je paie ? | Garde séparés les abonnements aux fournisseurs, l'accès aux indexeurs, le parrainage DMM, l'hébergement et les achats de lecteur ou de serveur. Le site basique de DMM et rex pour usage personnel sont gratuits ; c'est aussi le cas de [rex pour Android](../rex/android.md). zurg+rex, qui connecte aussi ta bibliothèque debrid et Usenet à rex sur Android, est réservé aux sponsors. Les nightlies actuelles de zurg et la distribution des plugins de DMM sont des avantages sponsors ; Wanted et les API des indexeurs de DMM demandent aussi un parrainage. rex-stremio n'en a pas besoin. [Ce que donne un parrainage](sponsorship.md) liste tous les avantages et indique où les configurer. |
| Une entrée du catalogue garantit-elle la lecture ? | Non. Les catalogues des addons décrivent les titres ; les fichiers cloud peuvent expirer ; les torrents peuvent manquer de sources ; les articles Usenet peuvent être absents. Choisis la route dont le comportement en cas d'échec et d'attente te convient. |

Un client serveur compatible peut aussi être une application tierce. [Infuse se connecte à Plex, Emby et Jellyfin](https://support.firecore.com/hc/en-us/articles/360006462093-Streaming-from-Plex-Emby-and-Jellyfin). Tu n'as peut-être pas besoin d'un montage zurg séparé. Vérifie le plugin et le client ensemble.

Infuse prend en charge [WebDAV et autres partages réseau](https://support.firecore.com/hc/en-us/articles/215090977-Streaming-From-a-Mac-PC-or-NAS). Un fichier `.strm` donne une URL à un lecteur compatible comme Kodi. Ce n'est pas un remplacement universel de montage. Vérifie le client et attends-toi à un comportement différent pour le proxy et le basculement. N'utilise pas `.strm` comme configuration normale de Plex Media Server.

Il existe aussi une [ancienne version gratuite de zurg](https://github.com/debridmediamanager/zurg-public/releases). Elle ne fonctionne qu'avec Real-Debrid et utilise un format de configuration différent. Les routes multi-fournisseurs Usenet et Android décrites ici utilisent les nightlies réservées aux sponsors.

**rex a sa propre limite de compatibilité.** C'est un serveur d'application Plex indépendant. Ce n'est ni Plex Media Server ni un plugin Plex. Consulte sa [FAQ](../rex/faq.md) pour les appareils testés, le transcodage, l'utilisation à distance et la recommandation de compte neuf. Un serveur Plex classique peut tourner à côté de rex.

## Besoins qui peuvent changer la voie {#needs-that-can-change-the-route}

| J'ai aussi besoin de… | Quoi choisir ou vérifier |
|---|---|
| Fichiers locaux et titres cloud ensemble | Garde ton serveur Plex/Jellyfin/Emby existant et ajoute le mount ou le plugin correspondant. rex peut combiner plusieurs sources de flux, y compris une source HTTP pour les fichiers locaux ; il a toujours besoin de leurs métadonnées. |
| Fichiers de sous-titres automatiques | Les sous-titres fournis par le lecteur ou intégrés peuvent suffire. Pour un workflow arr, [Bazarr avec zurg](../zurg/guides/subtitles.md) écrit des fichiers sidecar locaux à côté des vidéos virtuelles ; ces sidecars n'arrivent pas jusqu'à DMM Cast, l'addon Kodi, DMM Watch ou l'addon Stremio de zurg ; ils arrivent jusqu'à Kodi comme source WebDAV de zurg. rex propose aussi Search Subtitles sans Bazarr. |
| Mon historique de visionnage lors d'un changement de serveur | Lis [passer depuis Plex](../rex/from-plex.md) et [importer l'état de visionnage](../rex/import-watched.md) avant de changer ; changer de source ne migre pas automatiquement l'historique de chaque app. |
| Partager une sélection avec quelqu'un qui a son propre compte | Les hashlists DMM partagent des choix de releases que d'autres peuvent ajouter à leurs comptes. Elles ne transfèrent pas tes identifiants et n'hébergent pas la lecture. Partager un serveur est une autre démarche, soumise à ses règles de partage et à celles du fournisseur. |
| Un VPS ou un hôte distant à bande passante limitée | Vérifie si la route fait proxy ou redirige la lecture. [Les paramètres de téléchargement direct de rex](../rex/direct-download.md) expliquent ses options ; les redirections changent l'IP publique du downloader et peuvent exposer les URL des fournisseurs. |

## Autres médias et configurations existantes {#other-media-and-existing-setups}

- **Musique :** les [sources musicales de rex](../rex/music.md) alimentent Plexamp et les applications Plex compatibles. Une source peut être un addon ou zurg configuré pour la musique. Ne pars pas du principe qu'un addon films/séries fournit aussi de la musique. [DMM Music](https://debridmediamanager.com/music) est une preuve de concept pour Real-Debrid uniquement, pas une application musicale complète.
- **TV en direct :** la [route TV en direct de rex](../rex/live-tv.md) fournit des chaînes et un guide dans les applications documentées. Les chaînes en direct de rex-stremio forment plutôt une bibliothèque de chaînes ; ce n'est pas la même interface de guide. Vérifie la disponibilité des sources. rex ne fournit pas d'enregistrement DVR.
- **Vidéos perso, enregistrements et photos :** utilise un serveur multimédia existant, ou une [source rex que tu contrôles](../rex/addons.md). Le [tutoriel vidéos perso](../rex/addon-home-videos.md) montre cette seconde option. zurg peut aussi fournir des bandes dessinées à rex sous forme de photos ; le support varie selon les applications.
- **Addons Kodi/Stremio existants :** si le tien t'offre déjà l'expérience que tu veux, garde-le. DMM peut servir à sélectionner et gérer les releases sans remplacer ton lecteur. Le support des fournisseurs, de Usenet et de HTTP varie selon les addons ; la route DMM ne garantit pas la compatibilité avec tous les addons.
- **Un autre montage/téléchargeur debrid déjà installé :** consulte les [choix de migration](../zurg/migrate/index.md) avant de changer. Une installation qui fonctionne n'a pas besoin d'une couche supplémentaire juste parce qu'elle existe.
- **Applications natives en cours de développement :** Usenet TV n'est pas une configuration publiée sur un store d'applications que je recommande ici. Yomu TV est un projet séparé de lecture/livres audio, pas une route pour cette pile films/séries. Aucune des deux n'est nécessaire pour les routes ci-dessus.

## Cinq points de départ courants {#five-common-starting-points}

1. **« J’ai Stremio ou Nuvio et RD. »** Commence par DMM Cast. Ajoute zurg seulement si tu veux une bibliothèque partagée, de l’automatisation ou un autre client qui en a besoin.
2. **« J’ai TorBox Pro et je veux les NZB de ce post. »** Envoie le NZB à TorBox via DMM. Utilise TorBox Cast pour regarder dans Stremio ou Nuvio, l’addon Kodi pour regarder dans Kodi, ou le backend NZB hébergé de zurg pour alimenter la route bibliothèque/lecteur de ton choix.
3. **« J’ai déjà Jellyfin. »** Commence par le plugin de ton fournisseur. Choisis zurg séparé si tu as besoin de son système de fichiers partagé, de l’automatisation ou de capacités backend plus larges.
4. **« Je veux les applis Plex, pas de montages, et mes addons existants. »** Utilise rex-stremio avec rex. Utilise plutôt zurg comme source si ce que tu veux exposer est ta bibliothèque debrid/Usenet gérée. Les deux sources peuvent alimenter le même rex.
5. **« J’ai des comptes news et je veux Sonarr/Radarr. »** Utilise DMM Newznab ou tes indexeurs existants, la route NZB/SABnzbd de zurg et une route de lecture du premier tableau. Pour des fichiers locaux permanents, choisis un téléchargeur classique ou enregistre explicitement des copies complètes : les imports virtuels seuls ne sont pas des fichiers hors ligne.

Tu hésites encore ? Dis-nous **ton appareil ou ton lecteur, tes comptes existants, si un hôte peut rester allumé, et si tu veux une lecture à la demande ou une bibliothèque automatique**. Ces réponses déterminent généralement la route. [Obtenir de l’aide](remote-help.md) explique où poser tes questions.
