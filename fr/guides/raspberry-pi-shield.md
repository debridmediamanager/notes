# Real-Debrid avec un Raspberry Pi et un NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Si votre **Pi fait déjà tourner Plex Media Server**, lancez zurg sur ce Pi. Plex analyse son dossier monté. La Shield fait tourner le lecteur Plex. Laissez le Pi allumé pendant que vous regardez.

Si **la Shield fait tourner Plex Media Server**, arrêtez-vous ici. Un chemin comme `/mnt/zurg/movies` sur votre Pi appartient au Pi. Il n'apparaîtra pas automatiquement dans le sélecteur de dossiers de la Shield. [Le guide de Plex pour la Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) explique le rôle de serveur. Les étapes ci-dessous décrivent le Pi comme hôte et la Shield comme simple lecteur.

## Vérifier le Pi avant de saisir un token {#check-the-pi-before-entering-a-token}

Utilisez un répertoire neuf sur une machine qui exécute [Raspberry Pi OS 64 bits](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Ces commandes supposent que vous avez `curl` et `unzip`. Vérifiez d'abord le système.

```bash
uname -m
getconf LONG_BIT
```

Poursuivez le téléchargement si vous voyez `aarch64` et `64`. Un système 32 bits nécessite une autre version. [Toutes les versions publiques](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

Le SHA-256 de cette archive exacte est `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Arrêtez-vous s'il est différent.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

La version doit être `v1.0.2`. Au premier démarrage, zurg crée `config.yml`, télécharge rclone et s'arrête sur `Update ./config.yml with your Real-Debrid token, then rerun zurg.` Il s'agit d'une invite de configuration.

## Terminer la configuration du serveur {#finish-the-server-setup}

1. Ouvrez [Monter Real-Debrid comme un lecteur](../zurg/guides/mount-real-debrid.md) et choisissez Linux. Faites l'étape 1 pour FUSE. Vous avez déjà la version ARM64, donc passez le téléchargement de l'étape 2 et continuez à l'étape 3. Gardez votre jeton Real-Debrid sur le Pi.
2. Avant d'ajouter une bibliothèque, vérifiez que l'utilisateur qui exécute Plex peut ouvrir un film dans `/mnt/zurg/movies`. Si le dossier est vide, vérifiez d'abord le montage.
3. [Ajoutez les dossiers films et séries à Plex](real-debrid-plex.md#3-add-the-folders-in-plex). Sur la Shield, sélectionnez ce serveur dans le lecteur Plex. Essayez un film avec vos pistes audio et sous-titres habituelles.

**Couverture des tests, 12 décembre 2026.** Nous avons vérifié la somme de contrôle de la version et exécuté le binaire ARM64 sous émulation Linux ARM jusqu'au premier démarrage. Il a écrit la configuration d'exemple et téléchargé un binaire rclone ARM64. Le test du dossier Plex a été réalisé sur une autre machine Linux. Nous n'avons pas testé un Pi physique, une Shield ni la lecture en 4K. Cette vérification couvre l'installation jusqu'à l'invite du jeton.
