# Quelle alternative à NZBDav dois-je utiliser pour Plex ? {#which-nzbdav-alternative-should-i-use-for-plex}

**Gardez NZBDav si les flux longs et à haut débit fonctionnent déjà pour vous.** Lors de notre test de novembre, il affichait le débit de lecture soutenu le plus élevé mesuré et a réussi les huit vérifications de gestion des fichiers. Si la difficulté principale est de passer d'un point à un autre, essayez AltMount en parallèle. Si vous voulez un seul dossier pour les bibliothèques Usenet et debrid, regardez [zurg avec Plex](../zurg/guides/usenet-plex.md). Son build sponsorisé ouvrait les nouveaux fichiers rapidement, mais présentait des baisses plus marquées pendant les lectures longues.

## Ce que nous avons mesuré {#what-we-measured}

Ces quatre applications font partie des six testées dans le [round 14 de notre benchmark public](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md). Nous développons zurg. Nous avons lancé chaque application séparément sur le même hôte à quatre cœurs, avec dix connexions Usenet, les 1er et 2 novembre 2026.

| Application | Premier MiB après l'import | Premier octet après un seek | Lecture soutenue | Secondes lentes |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197,1 ms | 219 ms | 60,58 MB/s | 43,76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24,3 ms | 175 ms | 57,37 MB/s | 39,72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155,3 ms | 574 ms | 57,73 MB/s | 44,10 MB/s |
| [zurg](../zurg/index.md) | 2,5 ms | 517 ms | 47,78 MB/s | 6,33 MB/s |

Lisez les deux premières colonnes comme un temps d'attente : plus c'est bas, mieux c'est. Les deux dernières montrent à quelle vitesse l'application a fourni les octets : plus c'est haut, mieux c'est.

- **Première lecture** commence après l'import. Un serveur peut avoir récupéré le début pendant l'import. Plex peut quand même passer du temps à analyser le fichier ou à démarrer un transcodage.
- **Seek** mesure les sauts vers des données jamais lues. Avec seulement 6 à 11 sauts par cible, considérez 175 et 219 ms comme proches.
- **Lecture soutenue** est la médiane sur cinq entrées lisibles. Les trois premières vitesses se situent dans la variation de 9,1 % observée entre les répétitions.
- **Secondes lentes** correspond au 5e percentile des débits mesurés sur une seconde, résumé sur ces entrées. Pour fixer les idées, un flux de 80 Mb/s demande environ 10 MB/s. Un buffer peut absorber une baisse brève.

La révision de zurg testée renvoyait des zéros pour un volume d'archive manquant. Une révision ultérieure a refusé l'ensemble incomplet lors d'une vérification séparée. Le tableau conserve les mesures d'origine. Consultez les [résultats bruts](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14) pour les builds testés et les lancements individuels.

## Comparer un titre avant de changer {#compare-one-title-before-switching}

Utilisez un fichier que vous avez le droit de lire. Gardez votre bibliothèque existante en place. Utilisez le même compte Usenet, la même limite de connexions, le même fichier, le même lecteur, la même qualité et les mêmes réglages de sous-titres pour les deux tests. Lancez un seul serveur à la fois pour qu'ils ne se disputent pas les connexions.

1. Chronométrez l'import séparément. Puis mesurez le temps entre l'appui sur Play et l'affichage de la première image.
2. Allez à une section non regardée. Chronométrez le temps qu'il faut pour revoir la vidéo.
3. Lisez une section exigeante pendant plusieurs minutes. Notez toute mise en mémoire tampon et si Plex transcode.
4. Recommencez avec un second fichier. Gardez dans vos notes un import échoué ou un segment manquant, même si le fichier suivant fonctionne.

Si le problème n'apparaît qu'avec une seule piste de sous-titres ou seulement pendant le transcodage, testez d'abord les réglages du lecteur et du serveur avant de modifier le lecteur Usenet. Le tableau ne mesure que le lecteur seul.
