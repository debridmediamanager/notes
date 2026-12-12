# Quel indexeur Torznab utiliser pour Real-Debrid ? {#which-torznab-indexer-should-i-use-for-real-debrid}

Pour Sonarr ou Radarr, commencez par le **flux DMM en cache uniquement** si vous ne voulez que les versions que DMM enregistre actuellement comme disponibles sur Real-Debrid. Pour un titre rare sans résultat, vérifiez le flux complet avant de modifier le reste de votre configuration. Les deux flux nécessitent un [parrainage](../guides/sponsorship.md).

| Votre objectif | URL à utiliser | Compromis |
|---|---|---|
| Éviter d'attendre qu'un torrent se termine | `https://debridmediamanager.com/api/torznab/rd/cached` | Moins de résultats. Un enregistrement de cache peut devenir obsolète. |
| Voir ce qui d'autre est disponible | `https://debridmediamanager.com/api/torznab/rd` | Inclut les versions non mises en cache. Une récupération peut prendre du temps ou échouer si personne ne la seed. |

DMM est l'indexeur dans les deux cas. Ajoutez-le [directement à Sonarr ou Radarr](sonarr-radarr-indexer.md) ou [gérez-le avec Prowlarr](prowlarr.md). Si vous utilisez déjà Prowlarr, gardez une seule copie du flux à cet endroit pour pouvoir le modifier en un seul point.

## Qu'est-ce qui change quand on ajoute /cached ? {#what-changes-when-you-add-cached}

Pour *Sintel*, la première page du flux complet de Real-Debrid contenait 100 versions. Cinq portaient le marqueur de cache de DMM. Le flux filtré en a renvoyé cinq. Pour *Tears of Steel*, le flux complet d'AllDebrid en a renvoyé 69, et le flux filtré n'en a renvoyé aucune. Dans les deux cas, l'indexeur fonctionnait.

Chaque cellule affiche **résultats en cache uniquement / résultats du flux complet** sur la première page. Nous avons interrogé DMM le 12 décembre 2026.

| Film | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Vérifiez vos propres résultats {#check-your-own-results}

1. Choisissez un film. Utilisez un seul fournisseur pour les deux recherches et gardez les mêmes filtres de catégorie et de qualité.
2. Lancez une recherche interactive en utilisant uniquement le flux en cache. Notez le nombre de résultats et vérifiez quel indexeur les a fournis.
3. Comparez avec la même recherche effectuée sur le flux complet. Si les recherches automatiques sont activées, utilisez un profil de test séparé afin qu'un flux plus large ne puisse pas déclencher une capture indésirable.
4. Recherchez **100 seeders** dans les résultats de DMM. DMM utilise cette valeur comme marqueur de cache. Elle ne compte pas les personnes qui partagent le fichier. Les autres indexeurs peuvent utiliser ce champ différemment.

Un zéro sur les deux flux vous en apprend peu. Vérifiez l'ID du film, les catégories et le [test de l'indexeur](sonarr-radarr-indexer.md#when-something-is-wrong) avant de conclure que le fournisseur n'a rien.

## Comment nous avons compté {#how-we-counted}

Nous avons envoyé 24 requêtes Torznab en direct. Nous avons utilisé `t=movie`, une limite de première page de 100, et les identifiants IMDb `1727587`, `1254207`, `2285752` et `0807840`, dans l'ordre du tableau. Pour chaque film et chaque fournisseur, nous avons compté les éléments RSS du flux complet, puis ceux du flux limité aux éléments en cache. Dans les 12 paires, le nombre filtré correspondait au nombre d'éléments marqués avec 100 seeders sur la première page complète.

Ce sont les relevés de DMM pour quatre films. Il peut exister d'autres résultats au-delà d'une page de 100. Nous n'avons pas demandé de fichiers aux fournisseurs, vérifié la lecture ni mesuré leurs catalogues complets. L'échantillon est trop petit pour classer les abonnements.
