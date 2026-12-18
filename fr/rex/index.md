# rex

[rex](https://rex.debridmediamanager.com/fr/) est un serveur multimédia pour les applications officielles de Plex. Une source indique à rex ce qu'il y a dans votre bibliothèque, puis lui fournit les fichiers quand vous appuyez sur lecture. rex est gratuit pour un usage personnel. Son [code source](https://github.com/debridmediamanager/rex) est public sous la licence PolyForm Noncommercial.

Lisez la [FAQ](faq.md) avant d'installer, ou découvrez [à quoi ressemble une bibliothèque debrid dans l'application Plex sur votre TV](debrid-plex-tv.md).

## Choisir une source {#sources}

rex fonctionne sous Linux, macOS et Windows. Choisissez le guide correspondant à la source qui alimente votre bibliothèque.

- [Addons communautaires](community-addons.md) apportent des chaînes IPTV, des fichiers locaux et des vidéos web.
- [Votre propre application](any-source.md) envoie les informations de la bibliothèque via l'API de flux et diffuse les fichiers en HTTP.
- [Addons Stremio](stremio.md) fournissent des catalogues et des flux via rex-stremio.
- [zurg](with-zurg.md) fournit une bibliothèque debrid ou Usenet.

Vous utilisez Docker sous Linux ? Les guides [votre propre application](any-source.md#run-rex-in-docker) et [zurg](with-zurg.md#run-rex-in-docker) incluent des exemples Compose.

## Lancer rex sur Android {#run-rex-on-android}

- [rex pour Android](android.md) fait tourner rex et ses addons sur un téléphone, une tablette ou un boîtier TV.
- [zurg+rex pour Android et Google TV](../zurg/guides/android.md) connecte les bibliothèques debrid et Usenet pour les sponsors.

## Déplacer ou agrandir votre bibliothèque {#move-or-expand-your-library}

- [Passer de Plex à rex](from-plex.md) et [importer votre historique de visionnage](import-watched.md)
- [Ajouter la TV en direct et un guide des chaînes](live-tv.md)
- [Ajouter de la musique pour Plexamp et les applications Plex](music.md)
- [Créer des collections et des badges sur les affiches avec Kometa](kometa.md)

## Partager et lire {#share-and-play}

- [Partager rex avec votre famille et vos amis](sharing.md)
- [Laisser les applications télécharger directement depuis votre fournisseur](direct-download.md)

## Créer un addon {#build-an-addon}

[Apprenez comment fonctionnent les addons rex](addons.md), puis créez-en un en Python.

- [Tutoriel vidéos personnelles](addon-home-videos.md)
- [Tutoriel musique](addon-music.md)
- [Tutoriel IPTV](addon-iptv.md)

[Ajoutez des sous-titres, des bonus, des chapitres, des collections et des listes de lecture](addon-more.md) à votre addon.
