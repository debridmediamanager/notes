# Quelle est la meilleure façon d'utiliser TorBox avec Jellyfin ? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Si vous regardez uniquement dans Jellyfin 12, utilisez le [plugin TB zurg](#way-2-the-tb-zurg-plugin). Il fonctionne à l'intérieur de Jellyfin et n'a besoin ni de rclone, ni de dossier monté, ni d'un service zurg séparé. Si Plex, Infuse ou les applications arr ont besoin des mêmes fichiers, choisissez [le dossier monté de zurg](#way-1-zurgs-folder).

Les deux méthodes nécessitent un [parrainage DMM](../../guides/sponsorship.md) et un abonnement payant TorBox. **TorBox Essential suffit.** Pour la méthode du dossier monté, utilisez la version nightly réservée aux parrains de zurg. La version publique gratuite ne prend en charge que Real-Debrid.

| | Dossier de zurg | Plugin TB zurg |
|---|---|---|
| Ce qui tourne | zurg à côté de Jellyfin | Uniquement Jellyfin |
| Les autres applications peuvent lire la bibliothèque (Plex, Infuse, Sonarr et Radarr) | Oui | Non |
| Les nouveaux téléchargements TorBox arrivent dans Jellyfin | Après que zurg a détecté un changement et a notifié Jellyfin | À la prochaine synchronisation, toutes les six heures |
| Prérequis | Jellyfin sur la même machine que zurg | Jellyfin 12 |

## Le plugin peut-il trouver un film en dehors de ma bibliothèque TorBox ? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

Le plugin synchronise votre bibliothèque. Pour ajouter un film, recherchez-le dans [DMM](../../dmm/torbox.md), choisissez **Instant TB** sur une version déjà en cache et vérifiez qu'elle apparaît dans TorBox. Lancez ensuite **Sync TorBox library** dans Jellyfin, ou attendez la prochaine synchronisation. Avec un dossier monté, zurg peut prévenir Jellyfin quand le dossier change.

## Puis-je utiliser TorBox sur un Fire TV Stick sans téléchargements en local ? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Pour une famille qui utilise l'application Jellyfin sur un Fire TV Stick, gardez le serveur sur votre ordinateur ou votre NAS. Par exemple, si vous faites tourner Jellyfin 12 dans Docker sur ZimaOS, installez TB zurg dans Jellyfin. Réglez **Server URL** sur l'adresse que la TV utilise pour joindre Jellyfin. La TV n'a besoin que de l'application Jellyfin.

Le film complet reste dans TorBox. Le plugin envoie la vidéo à la TV en passant par votre serveur, donc le serveur doit rester allumé. Prévoyez de la place disque pour la base de données de Jellyfin, les jaquettes, le cache et les éventuels fichiers temporaires de transcodage.

Essayez un film avec vos audios et sous-titres habituels. Pendant la lecture, regardez [le mode de lecture dans le tableau de bord de Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** signifie que Jellyfin peut envoyer ce fichier sans le modifier. S'il transcode, essayez la même scène sans sous-titres. Un stick plus ancien peut avoir besoin d'[autres formats vidéo, audio ou de sous-titres](https://jellyfin.org/docs/general/clients/codec-support/). Une version déjà en cache ne garantit pas à elle seule une lecture en 4K HDR.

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

Dans Jellyfin, ouvrez **Dashboard**, puis **Libraries**, et appuyez sur **Add Media Library** :

1. Réglez **Content type** sur **Movies**.
2. À côté de **Folders**, appuyez sur **+** et choisissez le dossier `movies` de zurg indiqué dans le tableau ci-dessus.
3. Appuyez sur **OK**.

Faites de même avec **Shows** et le dossier `shows`. Jellyfin analyse les deux et récupère automatiquement les affiches et les titres.

### Quel chemin Jellyfin doit-il utiliser dans Docker ? {#which-path-should-jellyfin-use-in-docker}

Sous Linux, avec les deux services dans Docker, la [configuration Docker de zurg](../setup/docker.md) monte le point de montage sur `/zurg_mnt/zurg`. Ajoutez le **dossier parent** aux volumes Compose existants de Jellyfin pour que le montage apparaisse dans le conteneur.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Avec un service Compose nommé `jellyfin`, vérifiez ce que voit Jellyfin après avoir appliqué la modification.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Utilisez ces deux mêmes chemins pour les bibliothèques. Si l'hôte voit les fichiers mais pas le conteneur, vérifiez la [propagation de montage](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) du dossier parent avant de relancer l'analyse. Le conteneur zurg partage le montage via `rshared`, et Jellyfin le reçoit via `rslave`. Si vous avez installé zurg directement sur l'hôte, utilisez à la place les chemins correspondants de l'hôte indiqués dans le tableau.

### 3. Laisser zurg prévenir Jellyfin des nouveautés {#3-let-zurg-tell-jellyfin-about-new-things}

1. Ouvrez le tableau de bord de zurg à l'adresse `http://localhost:9999/config/`. À côté de **Jellyfin**, appuyez sur **Connect to Jellyfin**.
2. Saisissez l'adresse de Jellyfin, par exemple `http://192.168.1.10:8096`, puis appuyez sur **Check Server**. zurg affiche le nom de votre serveur et `QuickConnect is enabled`.
3. Appuyez sur **Start QuickConnect**. zurg affiche un code à six chiffres.
4. Dans Jellyfin, appuyez sur votre photo de profil en haut à droite, puis sur **Quick Connect**. Saisissez le code et appuyez sur **Authorize**. Jellyfin affiche `You have successfully authenticated your device!`
5. De retour dans zurg, la ligne **Jellyfin** affiche maintenant **Connected**.

À partir de là, zurg demande à Jellyfin de analyser chaque dossier qui change. Un film que vous ajoutez à TorBox, depuis [DMM](../../dmm/torbox.md) ou ailleurs, apparaît dans Jellyfin une minute ou deux plus tard.

## Méthode 2 : le plugin TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Regardez sur YouTube en [anglais](https://youtu.be/TUP29DolBig) ou en [portugais brésilien](https://youtu.be/Xzyi15sDje4).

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

| Ce que vous voyez | Que faire |
|---|---|
| Log zurg : `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` et `Account torbox refused zurg (the account's plan does not include API access)` | Cette clé est sur l'offre gratuite de TorBox, ou votre offre payante est arrivée à échéance. Renouvelez-la sur TorBox. zurg redemande tout seul. |
| Les bibliothèques de Jellyfin sont vides | zurg est encore en train de lire votre bibliothèque TorBox. Attendez que `http://localhost:9999/ready` affiche `ready`, puis appuyez sur **Scan All Libraries** sous **Dashboard**, **Libraries**. |
| Log zurg : `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin voit le dossier de zurg à un autre chemin que zurg. C'est ce qui se passe quand Jellyfin tourne dans Docker. Donnez à son conteneur le dossier au même chemin, comme à l'étape 2. |
| Log zurg : `Jellyfin server is busy` | Jellyfin est en plein milieu d'un scan. Rien à faire. zurg réessaie quand il a fini. |
| Jellyfin affiche `Unknown Quick Connect code` | Le code a été mal saisi ou a expiré. Appuyez à nouveau sur **Start QuickConnect** dans zurg et utilisez le nouveau code. |
| Un nouveau téléchargement TorBox n'apparaît pas dans **TorBox Movies** | Le plugin se synchronise toutes les six heures. Lancez **Sync TorBox library** sous **Scheduled Tasks** pour synchroniser tout de suite. |

### Pourquoi est-ce que je vois une erreur 429 pendant un scan Jellyfin ? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Vérifiez l'hôte qui a renvoyé l'erreur. Une requête à l'API TorBox, un flux de fichier et une requête vers votre propre serveur peuvent échouer à des endroits différents. Ne publiez pas vos clés API ni les liens de téléchargement complets dans vos messages de support.

Pour une limite de débit TorBox, laissez passer l'intervalle de nouvelle tentative. Les autres clients qui utilisent la même clé API partagent le même quota. Relancer un scan complet pendant que la limite est active ajoute des requêtes. Consultez [les limites TorBox](../providers/torbox-limits.md) et [les paramètres de scan de Jellyfin](jellyfin.md). L'extraction des chapitres et des images trickplay peut lire la vidéo même si personne ne la regarde.

TorBox lui-même est-il en panne ? Consultez [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Toujours bloqué ? Posez la question dans le forum **zurg-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../../guides/remote-help.md) indique ce qu'il faut inclure.

## Questions

### TorBox fait-il partie de zurg gratuit ? {#is-torbox-in-the-free-zurg}

Non. Le zurg public gratuit ne fonctionne qu'avec Real-Debrid. TorBox est présent dans les versions nightly réservées aux sponsors, de même que le plugin zurg TB. [Ce qu'un sponsoring vous apporte](../../guides/sponsorship.md) détaille le reste.

### Quelle formule TorBox me faut-il ? {#which-torbox-plan-do-i-need}

N'importe quel abonnement payant convient. zurg et le plugin se contentent de lire votre bibliothèque, donc le nombre de téléchargements simultanés de l'abonnement ne les limite pas. [TorBox avec zurg](../providers/torbox.md) donne tous les détails.

### Quelque chose se télécharge-t-il sur mon disque ? {#does-anything-download-to-my-disk}

Aucune de ces configurations ne nécessite une copie locale complète de chaque film. Jellyfin utilise tout de même de l'espace pour les métadonnées et peut écrire des fichiers temporaires pendant la lecture.

### Puis-je utiliser TorBox et Real-Debrid ensemble ? {#can-i-use-torbox-and-real-debrid-together}

Oui. zurg place chaque compte dans les mêmes dossiers `movies` et `shows`. Avec les plugins, installez-en un par service. **RD zurg** est celui de Real-Debrid.

### Et Plex ? {#what-about-plex}

Les mêmes dossiers zurg fonctionnent dans Plex Media Server : voir [Une bibliothèque Real-Debrid dans Plex](../../guides/real-debrid-plex.md), et tapez `2` pour TorBox dans l'installateur. Sans serveur Plex, rex affiche la bibliothèque dans toutes les applications Plex : voir [Regarder votre bibliothèque debrid dans Plex sur votre TV](../../rex/debrid-plex-tv.md).
