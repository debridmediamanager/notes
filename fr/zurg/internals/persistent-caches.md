# Caches de lecture persistants {#persistent-read-caches}

Les entrées importées depuis des NZB, Real-Debrid, AllDebrid et TorBox conservent toutes leur état de bibliothèque dans `data/*.zurgtorrent`. Ces fichiers décrivent la bibliothèque. Les caches de préparation de lecture et d'octets se trouvent à côté, si bien que modifier ou vider un cache dérivé ne réécrit pas la bibliothèque et ne fait pas perdre les tags, les noms ni les associations de comptes.

## Ce qui survit à un redémarrage {#what-survives-a-restart}

| Cache | Emplacement | Travail évité |
| --- | --- | --- |
| Manifestes de documents NZB | `data/nzb-manifests/` | Analyser à nouveau du XML inchangé pour retrouver noms, tailles, classification de récupération, mots de passe et nombre de segments |
| Index d'articles NZB | `data/nzb-index/` | Reconstruire les références d'articles ; utilisé par les modes `mmap` et `resident` |
| Articles Usenet décodés | `data/bytecache/articles/` | Récupérer et décoder en yEnc un article déjà lu |
| Dispositions d'archives | `data/archive-layouts/` | Relire les en-têtes d'archives pour reconstruire les plages de volumes, les entrées imbriquées et les décalages ZIP appris |
| Blocs d'archives décompressés | `data/bytecache/decoded/` | Décoder à nouveau pour atteindre les plages d'octets conservées après un redémarrage ou une recherche en arrière |
| État des fournisseurs | `data/provider-cache/` | Reconstruire une fenêtre de téléchargements RD inchangée ou récupérer une table de régions TorBox fraîche |
| Liens de livraison | `data/linkcache/` | Résoudre à nouveau une URL encore valide |

Les dispositions d'archives prennent en charge les entrées RAR/ZIP stockées et compressées, les sources imbriquées, les plages chiffrées et les archives fractionnées prises en charge. Elles contiennent des références de source et des décalages, et non des lecteurs HTTP actifs. Les URL actuelles des fournisseurs sont rattachées lors de la restauration. Les dispositions incomplètes dont des volumes manquent sont reconstruites depuis la source. Les décalages de charge utile ZIP appris sont enregistrés après la première lecture, sans récupérer par anticipation un en-tête pour chaque entrée pendant la liste d'un répertoire.

Les manifestes NZB sont vérifiés par rapport à la taille du fichier source, à son heure de modification en nanosecondes et à la version de l'analyseur, ainsi que par rapport à un hachage de ce que dit le NZB. À chaque démarrage, les 16 KiB du début et de la fin de chaque NZB sont lus pour cette vérification, ainsi que l'intégralité de ceux qui ont changé de quelque manière que ce soit depuis (leur mode, par exemple). Ce qu'une version antérieure a enregistré ne comporte pas de hachage. Au premier démarrage, chaque NZB est analysé une fois et comparé : ce qui a été sauvegardé est conservé, et reçoit un hachage, sauf si les identifiants de messages montrent qu'il s'agit d'un autre NZB de même taille et de même date. `mmap` restaure immédiatement les métadonnées et mappe l'index d'articles au besoin. `resident` charge cet index en mémoire tas. `reparse` restaure immédiatement les métadonnées mais analyse encore le XML lorsque les références d'articles sont nécessaires. Les bibliothèques existantes construisent leurs manifestes lors de leur premier scan avec cette version ; la sauvegarde au démarrage s'applique aux scans suivants et aux redémarrages.

Les requêtes simultanées AllDebrid et TorBox pour un même compte/fichier non mis en cache partagent désormais une seule résolution. Annuler l'appel d'un demandeur n'annule pas la résolution d'un autre demandeur. RD conserve sa mutualisation existante. TorBox utilise les noms et tailles de catalogue connus lors de la résolution d'un fichier au lieu de les récupérer à nouveau.

Les enregistrements de détails des fournisseurs dans `data/info/` sont mémorisés après le premier décodage JSON par processus. Chaque réutilisation vérifie l'identité, la taille et l'heure de modification du fichier, puis renvoie une copie indépendante. Les fichiers de bibliothèque et de détails sont remplacés de façon atomique.

## Budgets de stockage {#storage-budgets}

Ces paramètres optionnels de premier niveau sont exprimés en MiB et prennent effet après un redémarrage :

```yaml
nzb_article_disk_cache_mb: 512
archive_decoded_disk_cache_mb: 512
```

Par défaut, chaque cache est limité à 512 MiB pour l'ensemble de l'instance. Zéro désactive ce cache ; les valeurs négatives sont traitées comme zéro. Les budgets comptent les octets des enregistrements, sommes de contrôle comprises, et non le surcoût d'allocation du système de fichiers. Les enregistrements les plus anciens et inutilisés sont supprimés à mesure que de nouveaux arrivent. Réduire un budget réduit le cache existant lors de l'initialisation. Le désactiver laisse les fichiers existants disponibles pour une suppression manuelle.

Le cache d'articles vient en complément du cache RAM existant. Le cache d'archives conserve des blocs décodés de 64 KiB et vient en complément de la fenêtre glissante de 64 MiB en RAM de chaque décodeur. Aucun de ces caches ne précharge la bibliothèque. Une lecture en dehors des blocs décodés conservés doit encore être décodée depuis le début de l'entrée compressée. Le cache VFS de rclone est séparé et continue de servir les plages complètes déjà en cache sans passer par ces chemins ; ces caches profitent aussi aux lectures HTTP/WebDAV directes.

Une entrée compressée ne peut être décodée que depuis son début. Une lecture située loin dans l'entrée revient donc à récupérer d'abord toute l'archive. zurg retient une telle lecture pendant 20 secondes, puis répond `503` plutôt que de laisser le client sans réponse. Ce que le décodage a atteint est conservé : un lecteur qui retente une recherche vers l'avant avance donc un peu plus à chaque fois. Une lecture refusée près de la fin d'une entrée lance aussi un seul décodage en arrière-plan de cette entrée, une entrée à la fois, qui conserve les 8 MiB de fin de l'entrée dans `data/bytecache/decoded-tails/`. Ensuite, la fin du fichier se lit tout de suite, ce que demande un serveur multimédia lorsqu'il analyse un fichier. Ce stockage utilise en plus un budget égal à `archive_decoded_disk_cache_mb`, et il est désactivé avec lui.

Les métadonnées dérivées grandissent avec la bibliothèque et ne sont pas comptées dans ces budgets d'octets. Les scans NZB suppriment les manifestes et les index d'articles des documents retirés. Les anciennes révisions de structure d'archive peuvent être supprimées lorsque l'instance est arrêtée ; elles sont jetables et seront reconstruites au besoin.

## Validation et récupération {#validation-and-recovery}

Les nouveaux enregistrements de métadonnées et les blobs d'octets portent des sommes de contrôle. Les enregistrements endommagés et les écritures de cache échouées reviennent à la source. Les enregistrements d'articles n'entrent dans le cache disque qu'après une récupération complète réussie, et ne sont écrits qu'une fois l'article remis à la lecture qui l'a récupéré, de sorte qu'une lecture n'attend jamais le cache. En cas de rafale, ce sont les écritures qui attendent les unes les autres, et non les lectures qui attendent les écritures. Ce n'est que lorsque les enregistrements en attente occuperaient plus de 64 Mo de mémoire, derrière un disque plus lent que le serveur de news, que d'autres enregistrements sont abandonnés ; un enregistrement abandonné est récupéré à nouveau la prochaine fois qu'il est demandé. L'identité d'un article inclut la révision du NZB, la configuration du serveur, le fichier et le segment ; l'identité d'une archive inclut les références de source actuelles, les tailles, la configuration du compte, le mot de passe et la version du format. Le remplacement d'une source NZB invalide aussi les dispositions d'archives et les octets décodés.

L'empreinte de la source locale suppose qu'un remplacement modifie la taille ou la date de modification. Elle évite délibérément de hacher l'intégralité du XML à chaque démarrage. Pour conserver les deux lors d'un remplacement, il faut supprimer les caches dérivés associés.

Les instantanés RD ne sont acceptés que pour le même token et la même limite de téléchargement configurée, dans un délai d'une heure, et après qu'un test en direct a confirmé l'entrée la plus récente et le nombre total. Une liste modifiée déclenche une réconciliation complète. Les tables de régions TorBox conservent leur durée de vie existante de six heures. Les durées de vie des URL de livraison et la gestion des échecs des fournisseurs sont inchangées : une disposition chaude ouvre sa charge utile avant de valider la réussite HTTP, ce qui permet à une URL révoquée de suivre le chemin normal de résolution et de nouvelle tentative.

Les modifications des liens de livraison déclenchent un vidage disque regroupé environ une seconde plus tard. La nouvelle tentative toutes les cinq minutes et le vidage à l'arrêt sont conservés. Le remplacement atomique empêche les lecteurs de voir des enregistrements partiellement écrits ; ce n'est pas une garantie fsync contre une coupure de courant. Les nouveaux fichiers de cache utilisent le mode `0600` sous Unix, car les liens et les dispositions d'archives chiffrées peuvent contenir des identifiants ou des clés dérivées. Sous Windows, ce sont les ACL du répertoire parent qui sont utilisées à la place des bits de permission Unix.

## Sauvegardes avec caches chauds {#backups-with-warm-caches}

La sauvegarde par défaut conserve toujours l'état de référence. Pour inclure aussi les caches dérivés et le cache VFS local de rclone de l'instance :

```sh
./zurg backup --include-caches --out warm.zurgbackup
```

Ça peut être beaucoup plus gros qu'une sauvegarde standard. Elle inclut les racines listées plus haut, les caches de nommage, de taille et de PAR2 des NZB, ainsi que l'état des tests réseau. Les logs et les snapshots de la base de données Plex restent exclus. Les caches rclone situés en dehors de `data/rclone-cache/` ne sont pas inclus. Arrête l'instance quand un snapshot cohérent des caches actifs compte vraiment.

Restaure avec l'instance arrêtée en utilisant `./zurg restore-backup warm.zurgbackup`.
Les sauvegardes conservent les timestamps source en nanosecondes, pour que les NZB inchangés puissent garder leurs index et leurs manifestes. Les caches restaurés passent quand même par les vérifications normales de validation et d'expiration. Les sauvegardes contiennent les tokens et les identifiants en cache présents dans la config.

## Vérifications reproductibles {#reproducible-checks}

`BenchmarkParsedDocumentStartup` compare le parsing XML avec chaque mode de restauration du manifeste, sur 60 fichiers et 30,000 segments. `BenchmarkDetailJSONRefresh` compare le chemin de lecture JSON avec un accès mémoïsé, pour un enregistrement de 1,000 fichiers. Ce sont tous deux des benchmarks locaux sur système de fichiers à chaud, et non des mesures de démarrage de production de bout en bout.

Mesuré sur un Apple M3 Pro avec trois runs de 500 ms le 2026-09-05 (médiane par opération) :

| Opération | Temps | Octets alloués |
| --- | ---: | ---: |
| Parser le XML NZB | 43.49 ms | 20.27 MB |
| Restaurer les métadonnées en mode `mmap` | 0.224 ms | 59 KB |
| Restaurer les métadonnées et l'index d'articles résident | 0.577 ms | 1.79 MB |
| Restaurer les métadonnées en mode `reparse` | 0.199 ms | 59 KB |
| Lire/décoder un enregistrement de détails du fournisseur | 0.538 ms | 784 KB |
| Réutiliser l'enregistrement de détails avec une vérification stat et une copie | 0.0084 ms | 59 KB |

Le cas de décodage des détails vide le nouveau mémo avant chaque appel et inclut son coût de remplissage. Ces chiffres comparent les deux chemins d'accès actuels ; ils n'estiment pas la latence réseau et n'extrapolent pas un temps de démarrage pour toute la bibliothèque.

Les tests de non-régression couvrent la réutilisation après redémarrage, la corruption, les changements de source, l'isolation des comptes, la résolution concurrente, l'identité des octets au début, au milieu et à la fin, les seeks en arrière au-delà de la fenêtre RAM, et la révocation des URL après la restauration du layout.

```sh
go test ./...
go test -race ./internal/debrid ./internal/nzb ./internal/rarstream ./internal/universal ./pkg/cachefile ./pkg/diskcache
go test ./internal/nzb ./internal/torrent -run '^$' -bench 'Benchmark(ParsedDocumentStartup|DetailJSONRefresh)$' -benchmem
make integration-test
```

La cible d'intégration nécessite ses comptes de test live documentés et ses dépendances d'hôte. Un script d'intégration ignoré ne vérifie pas une modification du cache.
