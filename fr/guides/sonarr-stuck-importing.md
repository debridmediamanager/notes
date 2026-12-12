# Sonarr affiche Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

Ouvrez **Activity** → **Queue** et survolez l'icône de téléchargement jaune. Lisez le message sous le titre. Dans notre test, la barre de progression était pleine, mais Sonarr ne parvenait pas à ouvrir le répertoire indiqué par le client de téléchargement. Changer d'indexeur n'aurait pas modifié ce chemin.

![File d'attente de Sonarr avec une barre de progression pleine et un avertissement indiquant qu'aucun fichier n'était éligible dans le répertoire signalé](../assets/prowlarr/warning.webp)

## 1. Trouver le chemin que Sonarr voit {#1-find-the-path-that-sonarr-sees}

Nous avons vu `No files found are eligible for import in /client/complete/…`. Il peut y avoir plusieurs causes. Vérifiez le répertoire depuis l'intérieur de Sonarr avant de modifier quoi que ce soit.

| Emplacement dans notre test | Chemin |
|---|---|
| Répertoire signalé par le client de téléchargement | `/client/complete/` |
| Les mêmes fichiers dans le conteneur Sonarr | `/downloads/` |
| Bibliothèque finale dans Sonarr | `/tv/` |

Pour Docker, utilisez le nom du conteneur et l'utilisateur de service correspondant à votre installation. Notre image LinuxServer exécute Sonarr sous `abc`. Ces commandes se contentent de lire les répertoires montés.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Regardez aussi à l'intérieur du répertoire de la release. Cet utilisateur peut-il ouvrir la vidéo et écrire dans la bibliothèque de destination ? Si aucun des deux chemins d'entrée ne contient le fichier, vérifiez d'abord le montage de volume et le client de téléchargement. Un mappage de chemins ne fait que traduire un nom. Il ne peut pas faire apparaître des fichiers manquants.

## 2. Corriger une incohérence {#2-fix-one-mismatch}

Lorsque les deux conteneurs tournent sur le même hôte, privilégiez le montage du même répertoire au même chemin dans chacun. Si les deux applications doivent utiliser des chemins différents, ouvrez **Settings** → **Download Clients** → **Remote Path Mappings** et appuyez sur **+**.

| Champ | Notre exemple | Votre valeur |
|---|---|---|
| Host | `192.168.0.1` | Sélectionnez l'hôte utilisé par le client de téléchargement dans Sonarr. |
| Remote Path | `/client/complete/` | Le préfixe que le client indique pour les fichiers terminés. |
| Local Path | `/downloads/` | Le préfixe où Sonarr voit ces mêmes fichiers. |

![Un mappage de chemin dans Sonarr qui traduit le préfixe du client de téléchargement vers le répertoire des téléchargements du conteneur](../assets/prowlarr/mapped.webp)

Enregistrez le mappage. Laissez le téléchargement dans la file d'attente pendant que Sonarr vérifie à nouveau le client. Le chemin local est le répertoire d'entrée. Le pointer vers la bibliothèque finale `/tv/` ferait chercher Sonarr au mauvais endroit.

## 3. Vérifier ce qui a changé {#3-check-what-changed}

- **Le avertissement mentionne toujours l'ancien chemin.** Comparez l'hôte et le préfixe distant avec la configuration de votre client. Vérifiez si un second client de téléchargement signale un autre chemin.
- **L'avertissement affiche maintenant Sample.** Sonarr a trouvé un fichier et l'a rejeté. Vérifiez sa durée et que vous disposez de l'épisode complet. Notre extrait de test de 65 secondes a provoqué cet avertissement pour un épisode de 50 minutes.
- **La file d'attente se vide.** Vérifiez l'épisode dans votre bibliothèque de séries et confirmez que le fichier se lit. Une file vide ne prouve pas à elle seule qu'un import a réussi.

Si vous utilisez zurg, [vérifiez la configuration des torrents](../zurg/guides/sonarr-radarr-torrents.md) avant de copier un exemple de chemin. Gardez le dossier de téléchargement séparé de la racine de votre bibliothèque.

## Ce que nous avons vérifié {#what-we-verified}

Le 12 décembre 2026, nous avons fait tourner Sonarr 4.0.20.3014 dans Docker avec un client qBittorrent simulé et une vidéo générée. Nous avons reproduit le répertoire manquant, capturé l'avertissement et appliqué le mapping. Une fois que Sonarr a identifié le court clip comme un échantillon, une vidéo de test de 50 minutes a été importée dans la Saison 1. Nous avons vérifié l'entrée de la bibliothèque et comparé chaque octet avec l'entrée. Pour un deuxième épisode complet, nous avons de nouveau reproduit le répertoire manquant. Il a suffi de modifier le mapping pour vider la file d'attente et importer un fichier identique octet par octet. Aucun téléchargement depuis un fournisseur n'a été impliqué.
