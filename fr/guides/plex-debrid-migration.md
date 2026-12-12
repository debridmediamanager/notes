# Passer de plex_debrid sans perdre votre bibliothèque Plex {#moving-from-plex_debrid-without-losing-your-plex-library}

Si vous voulez garder **Plex Media Server**, ajoutez-lui une deuxième bibliothèque pointant vers le dossier monté par zurg. Gardez votre ancienne bibliothèque intacte tant que vous ne pouvez pas lire et avancer dans la nouvelle. Vous pouvez essayer cela avec le [build gratuit Real-Debrid](../zurg/guides/mount-real-debrid.md).

Le [dépôt plex_debrid d'origine](https://github.com/itsToggle/plex_debrid) a été archivé en mai 2024. Avant de passer à autre chose, vérifiez les tâches qu'il effectue pour vous.

| Ce que vous utilisez aujourd'hui | Ce qui prend le relais |
|---|---|
| Un lecteur que Plex analyse | zurg expose votre bibliothèque de fournisseur, et rclone la monte pour Plex. |
| Les demandes depuis Plex Watchlist | [L'acquisition depuis Watchlist](../zurg/guides/plex-watchlist.md) est une configuration à part. Un montage seul ne récupérera pas un film demandé. |
| Les demandes depuis Sonarr ou Radarr | [DMM trouve les releases et zurg gère le téléchargement](../dmm/sonarr-radarr-indexer.md). Cette voie nécessite un parrainage. |
| Les applications Plex, sans avoir besoin de garder un lecteur monté | [Essayez rex à côté de Plex](../rex/from-plex.md). Il prend une bibliothèque depuis une source compatible. Votre ancien serveur peut toujours gérer les fichiers locaux. |

## Tester une deuxième bibliothèque {#test-a-second-library}

1. **Sauvegardez l'ancien chemin.** Enregistrez votre configuration actuelle et notez un film qui fonctionne aujourd'hui, son chemin de fichier et un point situé à mi-parcours. Laissez l'ancien lecteur connecté. Gardez le [vidage automatique de la corbeille](https://support.plex.tv/articles/200289326-emptying-library-trash/) désactivé pendant le déménagement.
2. **Choisissez un autre point de montage.** Suivez [Monter Real-Debrid comme un lecteur](../zurg/guides/mount-real-debrid.md). Si un autre service utilise déjà le chemin ou le port d'exemple, réglez d'abord ce conflit. Vérifiez que le film choisi se trouve dans le nouveau dossier `movies`. Avec Docker, vérifiez depuis l'intérieur du conteneur Plex.
3. **Créez une bibliothèque Films temporaire** nommée `zurg test`, en suivant [Ajouter une bibliothèque](real-debrid-plex.md#3-add-the-folders-in-plex). Pointez-la uniquement vers le nouveau dossier de films. Ne modifiez pas les chemins de votre bibliothèque de production.
4. **Ouvrez le film depuis la nouvelle bibliothèque.** Passez par la barre latérale des bibliothèques pour qu'un résultat de recherche combiné ne vous ramène pas vers l'ancienne copie. Lancez le film, allez au milieu et vérifiez une scène proche de la fin. Relancez ensuite l'ancienne copie.
5. **Comparez avant de basculer.** Si vous gardez des séries, vérifiez au moins une série avec plusieurs épisodes. Cherchez les titres manquants, les correspondances incorrectes et les pistes qui ne se lisent pas. Continuez à utiliser l'ancienne bibliothèque si un seul contrôle échoue.

Si vous automatisez aussi les demandes, choisissez un seul outil pour gérer chaque watchlist. Mettez en pause l'ancienne automatisation avant de tester une nouvelle demande. Gardez l'ancien montage en marche de façon indépendante jusqu'à ce que vous ayez vérifié le nouveau chemin.

## Si vous devez revenir en arrière {#if-you-need-to-go-back}

Sélectionnez la bibliothèque d'origine. Si vous avez modifié le gestionnaire de requêtes, mettez le nouveau en pause avant de réactiver l'ancien. Ne touchez pas aux médias ni au compte du fournisseur. Une deuxième bibliothèque Plex a ses propres entrées, alors vérifiez les correspondances et l'état de lecture avant de retirer quoi que ce soit.

## Ce que nous avons vérifié {#what-we-verified}

Le 12 décembre 2026, Plex Media Server 1.43.6.11212 a indexé le même film généré dans deux bibliothèques, avec des dossiers distincts en lecture seule. Les deux chemins ont renvoyé les 65 536 octets attendus au début, au milieu et à la fin. Cela valide la méthode des bibliothèques côte à côte. Cela ne teste ni votre fournisseur, ni l'automatisation de la watchlist, ni l'historique de visionnage.
