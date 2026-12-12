# Quelle est la meilleure façon d'utiliser TorBox avec Jellyfin ? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Utilisez **zurg**. Il affiche votre bibliothèque TorBox sous forme de dossier contenant `movies` et `shows`. Ajoutez ces deux dossiers à Jellyfin comme bibliothèques. Tout ce qui se trouve dans votre compte TorBox est alors lisible dans toutes les applications Jellyfin. La lecture se fait en streaming depuis TorBox dès que vous appuyez sur lecture, sans rien télécharger au préalable. zurg prévient aussi Jellyfin dès qu'un nouveau fichier arrive, vous n'avez donc jamais à lancer de scan à la main.

Vous n'utilisez que Jellyfin ? Le plugin **TB zurg** place à la place votre bibliothèque TorBox directement dans Jellyfin, sans dossier ni zurg qui tourne à côté.

Les deux sont proposés avec un [parrainage DMM](../../guides/sponsorship.md). TorBox est présent dans les versions nightly de zurg et absent de la version publique gratuite. Le plugin s'installe depuis DMM. Les deux nécessitent un abonnement TorBox payant, car l'offre gratuite de TorBox n'a pas d'accès API.

**Vous cherchez un titre que vous n'avez pas encore ajouté ?** Le plugin affiche votre bibliothèque TorBox. Pour trouver une nouvelle sortie, faites une recherche dans [DMM](../../dmm/torbox.md), choisissez **Instant TB** sur une sortie en cache et vérifiez qu'elle apparaît dans TorBox. Lancez ensuite **Sync TorBox library** dans Jellyfin, ou attendez la prochaine synchronisation. Avec un dossier monté, zurg peut prévenir Jellyfin dès que le dossier change.

| | Dossier de zurg | Plugin TB zurg |
|---|---|---|
| Ce qui tourne | zurg à côté de Jellyfin | Uniquement Jellyfin |
| Les autres applications peuvent lire la bibliothèque (Plex, Infuse, Sonarr et Radarr) | Oui | Non |
| Les nouveaux téléchargements TorBox arrivent dans Jellyfin | zurg prévient Jellyfin immédiatement | À la prochaine synchronisation, toutes les six heures |
| Prérequis | Jellyfin sur la même machine que zurg | Jellyfin 12 |

## Méthode 1 : le dossier de zurg {#way-1-zurgs-folder}

### Ce dont vous avez besoin {#what-you-need}

- **Un sponsoring.** Devenez sponsor sur [gatekeeper](https://gatekeeper.debridmediamanager.com/). Cela donne à votre compte GitHub l'accès à la version nightly de zurg.
- **Un abonnement TorBox payant** et sa clé API depuis [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin sur la même machine que zurg**, car Jellyfin lit les fichiers depuis le dossier de zurg.

### 1. Installer zurg {#1-install-zurg}

Chaque page d'installation commence par un installateur d'une seule ligne. Quand il vous demande `Choose one or more providers in priority order:`, tapez `2` pour TorBox puis collez votre clé API.

| Votre ordinateur | Installer avec | Votre bibliothèque apparaît à |
|---|---|---|
| Linux | [zurg sur Linux](../setup/linux.md) | `/mnt/zurg/movies` et `/mnt/zurg/shows` |
| Windows | [zurg sur Windows](../setup/windows.md) | `Z:\movies` et `Z:\shows` |
| Mac | [zurg sur macOS](../setup/macos.md) | `/Volumes/Zurg/movies` et `/Volumes/Zurg/shows` |
| Linux avec Docker | [zurg dans Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` et `/zurg_mnt/zurg/shows` |

Ouvrez `http://localhost:9999/ready` dans un navigateur. Il affiche `ready` une fois que zurg a lu votre bibliothèque TorBox. Les dossiers se remplissent alors.

### 2. Ajouter les dossiers dans Jellyfin {#2-add-the-folders-in-jellyfin}

Dans Jellyfin, ouvrez **Dashboard**, puis **Libraries**, et cliquez sur **Add Media Library** :

1. Réglez **Content type** sur **Movies**.
2. À côté de **Folders**, cliquez sur **+** et choisissez le dossier `movies` de zurg dans le tableau ci-dessus.
3. Cliquez sur **OK**.

Faites la même chose avec **Shows** et le dossier `shows`. Jellyfin analyse les deux et remplit les affiches et les titres.

**Jellyfin dans Docker ?** Donnez à son conteneur le dossier de zurg au même chemin que celui utilisé par zurg, avec `rslave`. Par exemple `/mnt/zurg:/mnt/zurg:ro,rslave`. zurg trouve alors la bibliothèque Jellyfin correspondante lorsqu'il demande une analyse.

### 3. Laisser zurg prévenir Jellyfin des nouveautés {#3-let-zurg-tell-jellyfin-about-new-things}

1. Ouvrez le tableau de bord de zurg à l'adresse `http://localhost:9999/config/`. À côté de **Jellyfin**, appuyez sur **Connect to Jellyfin**.
2. Saisissez l'adresse de Jellyfin, par exemple `http://192.168.1.10:8096`, puis appuyez sur **Check Server**. zurg affiche le nom de votre serveur et `QuickConnect is enabled`.
3. Appuyez sur **Start QuickConnect**. zurg affiche un code à six chiffres.
4. Dans Jellyfin, appuyez sur votre photo de profil en haut à droite, puis sur **Quick Connect**. Saisissez le code et appuyez sur **Authorize**. Jellyfin affiche `You have successfully authenticated your device!`
5. De retour dans zurg, la ligne **Jellyfin** affiche maintenant **Connected**.

À partir de là, zurg demande à Jellyfin de analyser chaque dossier qui change. Un film que vous ajoutez à TorBox, depuis [DMM](../../dmm/torbox.md) ou ailleurs, apparaît dans Jellyfin une minute ou deux plus tard.

## Méthode 2 : le plugin TB zurg {#way-2-the-tb-zurg-plugin}

### Ce dont vous avez besoin {#what-you-need-1}

- **Un parrainage** et votre clé API DMM. Parrainez sur [gatekeeper](https://gatekeeper.debridmediamanager.com/), puis collez la clé dans **Settings** de DMM.
- **Un forfait TorBox payant** et sa clé API, à récupérer sur [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Ajouter le dépôt de plugins de DMM {#1-add-dmms-plugin-repository}

1. Ouvrez la [page Jellyfin](https://debridmediamanager.com/jellyfin) de DMM et copiez l'**URL du dépôt**. Elle contient votre clé d'API DMM.
2. Dans Jellyfin, ouvrez **Dashboard**, puis **Plugins**, et appuyez sur **Manage Repositories**.
3. Appuyez sur **New Repository**. Nommez-le `zurg for Jellyfin`, collez l'URL et enregistrez.

### 2. Installer TB zurg {#2-install-tb-zurg}

Sur la page **Plugins**, appuyez sur **Available**, ouvrez **TB zurg** et installez-le. Redémarrez Jellyfin.

### 3. Le connecter à TorBox {#3-connect-it-to-torbox}

1. Sur la page **Plugins**, ouvrez **TB zurg**.
2. Collez votre clé TorBox dans **API key**.
3. Réglez **Server URL** sur l'adresse à laquelle vos applications joignent Jellyfin, par exemple `http://192.168.1.10:8096`. Pas `localhost` : chaque élément pointe vers cette adresse, donc votre TV et votre téléphone doivent pouvoir l'atteindre aussi.
4. Appuyez sur **Save**.

### 4. Lancer la première synchronisation {#4-run-the-first-sync}

Ouvrez **Dashboard**, puis **Scheduled Tasks**, et lancez **Sync TorBox library**. Cela crée les bibliothèques **TorBox Movies** et **TorBox Shows** et les remplit. Une bibliothèque d'environ 550 torrents a pris moins de deux minutes. Ensuite, la synchronisation se lance toute seule toutes les six heures.

Le plugin diffuse chaque fichier via votre serveur Jellyfin, car un lien de téléchargement TorBox contient votre clé API. Votre clé n'arrive jamais jusqu'à un lecteur.

## Quand quelque chose ne va pas {#when-something-is-wrong}

| Ce que vous voyez | Quoi faire |
|---|---|
| Log zurg : `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` et `Account torbox refused zurg (the account's plan does not include API access)` | Cette clé est sur le forfait gratuit de TorBox, ou votre forfait payant est expiré. Renouvelez-le sur TorBox. zurg refait la demande tout seul. |
| Les bibliothèques de Jellyfin sont vides | zurg lit encore votre bibliothèque TorBox. Attendez que `http://localhost:9999/ready` affiche `ready`, puis appuyez sur **Scan All Libraries** sous **Dashboard**, **Libraries**. |
| Log zurg : `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin voit le dossier de zurg à un autre chemin que zurg. Cela arrive avec Jellyfin dans Docker. Donnez à son conteneur le dossier au même chemin, comme à l'étape 2. |
| Log zurg : `Jellyfin server is busy` | Jellyfin est en train de faire un scan. Rien à faire. zurg réessaie quand il a fini. |
| Jellyfin affiche `Unknown Quick Connect code` | Le code a été mal saisi ou a expiré. Appuyez à nouveau sur **Start QuickConnect** dans zurg et utilisez le nouveau code. |
| Un nouveau téléchargement TorBox n'apparaît pas dans **TorBox Movies** | Le plugin se synchronise toutes les six heures. Lancez **Sync TorBox library** sous **Scheduled Tasks** pour synchroniser maintenant. |

Si un scan coïncide avec un `429`, vérifiez quel service l'a renvoyé. Pour TorBox, consultez [les limites du fournisseur](../providers/torbox-limits.md) et [les paramètres de scan en arrière-plan de Jellyfin](jellyfin.md) avant de lancer un autre scan.

TorBox est-il lui-même en panne ? Consultez [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Toujours bloqué ? Posez la question dans le forum **zurg-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../../guides/remote-help.md) indique ce qu'il faut inclure.

## Questions

### TorBox fait-il partie de zurg gratuit ? {#is-torbox-in-the-free-zurg}

Non. Le zurg public gratuit ne fonctionne qu'avec Real-Debrid. TorBox est présent dans les versions nightly réservées aux sponsors, de même que le plugin zurg TB. [Ce qu'un sponsoring vous apporte](../../guides/sponsorship.md) détaille le reste.

### Quelle formule TorBox me faut-il ? {#which-torbox-plan-do-i-need}

N'importe quel abonnement payant convient. zurg et le plugin se contentent de lire votre bibliothèque, donc le nombre de téléchargements simultanés de l'abonnement ne les limite pas. [TorBox avec zurg](../providers/torbox.md) donne tous les détails.

### Quelque chose se télécharge-t-il sur mon disque ? {#does-anything-download-to-my-disk}

Non. Jellyfin lit chaque fichier depuis TorBox via zurg ou le plugin pendant la lecture.

### Puis-je utiliser TorBox et Real-Debrid ensemble ? {#can-i-use-torbox-and-real-debrid-together}

Oui. zurg place chaque compte dans les mêmes dossiers `movies` et `shows`. Avec les plugins, installez-en un par service. **RD zurg** est celui de Real-Debrid.

### Et Plex ? {#what-about-plex}

Les mêmes dossiers zurg fonctionnent dans Plex Media Server : voir [Une bibliothèque Real-Debrid dans Plex](../../guides/real-debrid-plex.md), et tapez `2` pour TorBox dans l'installateur. Sans serveur Plex, rex affiche la bibliothèque dans toutes les applications Plex : voir [Regarder votre bibliothèque debrid dans Plex sur votre TV](../../rex/debrid-plex-tv.md).
