# Comment diffuser du Usenet dans Jellyfin sans télécharger toute la release ? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

Si vous ne regardez que dans Jellyfin, le plugin **NZB zurg** lit un dossier de fichiers NZB et ajoute des films et des épisodes à Jellyfin. Quand quelqu'un appuie sur lecture, le serveur récupère les parties de la vidéo dont le lecteur a besoin. Le plugin met en cache les articles décodés en mémoire. Vous pouvez vous passer du lecteur monté et du téléchargeur séparé.

Si vous voulez aussi que Plex, Infuse ou les applications arr utilisent cette bibliothèque, [faites tourner zurg à côté de Jellyfin](#share-the-library-with-other-apps). Les deux configurations nécessitent un [accès sponsor](../../guides/sponsorship.md), un fournisseur de news et des fichiers NZB. Un NZB indique au serveur où trouver les articles. Il ne contient aucune vidéo.

## Essayez un NZB avec le plugin Jellyfin {#try-one-nzb-with-the-jellyfin-plugin}

Commencez avec une vidéo que vous avez le droit de diffuser. Choisissez une vidéo simple ou une archive non compressée et non chiffrée. Ce plugin ignore les fichiers d'archive compressés ou chiffrés et ne peut pas réparer les articles manquants avec PAR2.

1. Placez le NZB dans un dossier que Jellyfin peut lire. Avec Docker, utilisez le chemin **à l'intérieur du conteneur Jellyfin**. Par exemple, si vous associez le dossier de l'hôte à `/nzbs`, saisissez `/nzbs` dans le plugin.
2. Sur la [page Jellyfin de DMM](https://debridmediamanager.com/jellyfin), copiez l'**URL du dépôt**. Elle contient votre clé API DMM. Ne la montrez pas dans des captures d'écran ni dans des messages de support.
3. Dans Jellyfin 12, ouvrez **Dashboard → Plugins → Manage Repositories → New Repository**. Nommez-le `zurg for Jellyfin`, collez l'URL et enregistrez. Sous **Available**, installez **NZB zurg** puis redémarrez Jellyfin.
4. Ouvrez **Dashboard → Plugins → NZB zurg**. Saisissez l'hôte, le port, le réglage TLS, le nom d'utilisateur et le mot de passe fournis par votre fournisseur de news. Laissez assez de connexions disponibles pour les autres clients qui utilisent le compte.
5. Réglez **NZB directory** sur le dossier de l'étape 1. Réglez **Server URL** sur l'adresse que votre lecteur utilise pour joindre Jellyfin. Sur une TV, `localhost` pointe vers la TV elle-même. Enregistrez les réglages.
6. Dans **Dashboard → Scheduled Tasks**, lancez **Sync Usenet library**. Cherchez votre titre sous **Usenet Movies** ou **Usenet Shows**, les noms de bibliothèques par défaut. Ouvrez-le, appuyez sur lecture et avancez dans la vidéo.

Gardez le NZB dans le dossier. Par défaut, le plugin retire un élément de la bibliothèque lorsque son NZB disparaît. Pour prendre en compte immédiatement un autre NZB, relancez la tâche. La synchronisation automatique s'exécute toutes les six heures.

## Partager la bibliothèque avec d'autres applications {#share-the-library-with-other-apps}

Utilisez la [configuration Usenet de zurg](usenet.md) si plusieurs applications ont besoin des mêmes fichiers ou si vous avez besoin de réparer des archives. Donnez à zurg les paramètres de votre serveur de news et placez le NZB directement dans son dossier `nzbs`. Une fois que la sortie apparaît dans le dossier monté `movies` ou `shows`, ajoutez ce dossier à la bibliothèque Jellyfin correspondante. Avec Docker, vérifiez que Jellyfin voit bien le montage. Consultez les [paramètres d'analyse de Jellyfin](jellyfin.md) avant d'ajouter une grosse collection.

Choisissez une seule méthode pour chaque collection afin que deux bibliothèques n'affichent pas le même film. Quelle que soit la méthode, Jellyfin et le service qui fournit la vidéo doivent être disponibles pendant la lecture. Jellyfin peut quand même utiliser de l'espace disque pour les jaquettes ou le transcodage.

## Quand faut-il envoyer un NZB à Real-Debrid ? {#when-should-i-send-an-nzb-to-real-debrid}

Si vous regardez déjà depuis une bibliothèque Real-Debrid et que vous voulez la version là-bas, utilisez la page [Transfers de DMM](https://debridmediamanager.com/transfers) pour envoyer votre NZB. Attendez que le transfert soit terminé avant de chercher le résultat dans cette bibliothèque. Si vous avez besoin d'une copie complète lisible hors ligne, utilisez un téléchargeur classique et pointez Jellyfin vers les fichiers terminés.

[Usenet pour débutants](../../guides/usenet-for-beginners.md) explique la différence entre un fournisseur de news et un indexeur.
