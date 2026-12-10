# Monter Real-Debrid sur Unraid {#mount-real-debrid-on-unraid}

Le modèle zurg utilise la version publique de zurg pour Real-Debrid. Il expose ta bibliothèque en WebDAV. Un montage rclone sur l'hôte donne à Plex ou Jellyfin un dossier qu'ils peuvent scanner. Il faut que Docker soit activé, que rclone soit installé sur l'hôte Unraid, et ton [jeton API Real-Debrid](https://real-debrid.com/apitoken).

Si le terminal de l'hôte ne parvient pas à exécuter `rclone version`, installe le [plugin Rclone de Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) depuis l'onglet **Apps**.

## Installer le modèle {#install-the-template}

Pour une installation neuve, ouvrez le terminal Unraid et enregistrez le modèle sur le périphérique de démarrage. La vérification des fichiers conserve les réglages d'une installation précédente.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Ouvrez **Docker → Add Container → Select a template**. Sous **User templates**, choisissez **zurg**. Saisissez le jeton dans **Real-Debrid API Token**, laissez **Appdata** sur un stockage persistant, puis cliquez sur **Apply**. Ces commandes utilisent les réglages WebDAV par défaut du modèle, qui permettent l'accès sans nom d'utilisateur ni mot de passe. Le port hôte par défaut est 9999. Gardez-le sur votre LAN de confiance. Si vous choisissez un autre port, utilisez-le dans les commandes ci-dessous.

Depuis le terminal Unraid, vérifiez que zurg peut servir un fichier avant de monter quoi que ce soit.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Monter sur l'hôte {#mount-on-the-host}

Lancez ce qui suit en tant que root dans le terminal Unraid. Le point de montage doit être vide. Le flag `--allow-other` de FUSE permet à l'utilisateur du conteneur média de lire le montage. Root peut utiliser ce flag directement. Un service rclone qui ne tourne pas en root a besoin d'être propriétaire du point de montage et d'une ligne `user_allow_other` dans `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

La première liste doit afficher un périphérique caractère (une lettre `c` en début de ligne). Si la dernière commande affiche **private**, rendez seulement le répertoire parent dédié partagé (shared) avant d'ajouter le chemin au conteneur média.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Démarrez le montage en lecture seule. Avec le cache de fichiers VFS désactivé, rclone diffuse les médias sans placer de copie sur votre pool.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Une fois que `cat /mnt/addons/zurg-media/zurg/version.txt` affiche le même texte que la vérification HTTP, le montage peut lire zurg. Avant d'ajouter une bibliothèque média, listez `/mnt/addons/zurg-media/zurg/__all__` et attendez qu'apparaisse une release que vous savez présente sur votre compte. Le fichier de version peut apparaître alors que zurg charge encore les titres. Au redémarrage, démarrez d'abord l'array puis zurg. Refaites les étapes côté hôte et vérifiez le fichier monté avant de démarrer le conteneur média. Désactivez le démarrage automatique du conteneur média si vous montez manuellement. S'il a démarré avant que vous ayez rendu le parent partagé, arrêtez-le puis relancez-le après avoir vérifié le fichier.

## Donner le dossier à Plex ou Jellyfin {#give-plex-or-jellyfin-the-folder}

Modifiez le conteneur du **serveur multimédia** dans l'onglet Docker. Ajoutez un **Path** avec le chemin hôte `/mnt/addons/zurg-media`, le chemin dans le conteneur `/media/zurg-library`, et le mode d'accès **Read Only - Slave**. Appliquez la modification. Lier le dossier parent permet au conteneur de voir un montage rclone qui revient après le démarrage du conteneur.

Dans Plex ou Jellyfin, choisissez `/media/zurg-library/zurg/movies` pour les films et `/media/zurg-library/zurg/shows` pour les séries. Pour vérifier le mappage depuis l'intérieur du conteneur, remplacez `plex` par son nom Docker.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Dimensionner le cache sur un petit pool {#size-the-cache-on-a-small-pool}

Gardez `--vfs-cache-mode off` si la lecture et le déplacement dans les fichiers fonctionnent pour vos clients. Si vous avez besoin d'un cache de lecture sur disque, arrêtez la lecture, démontez avec `umount /mnt/addons/zurg-media/zurg`, puis relancez la commande de montage en remplaçant `--vfs-cache-mode off` par les options suivantes :

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Remplacez `cache` par le nom réel de votre pool. Choisissez un budget qui laisse de la place pour appdata et les flux actifs. L'exemple de 2 GiB est une cible de nettoyage. Les fichiers ouverts peuvent faire dépasser cette taille au cache jusqu'à la fin de la lecture. [Mise en cache des fichiers VFS de rclone](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
