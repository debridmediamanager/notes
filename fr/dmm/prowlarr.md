# Comment obtenir des résultats debrid en cache dans Prowlarr ? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Ajoutez **Generic Torznab** dans Prowlarr. Pour Real-Debrid, collez `https://debridmediamanager.com/api/torznab/rd/cached` dans **Url** et votre clé API DMM dans **API Key**. La fin `/cached` limite ce flux aux versions que DMM a enregistrées comme étant en cache.

Prowlarr gère l'indexeur dans Sonarr et Radarr. Si vous n'utilisez qu'une seule de ces applications, vous pouvez [ajouter DMM directement](sonarr-radarr-indexer.md). Dans les deux cas, utilisez un client de téléchargement séparé, comme [zurg](../zurg/guides/sonarr-radarr-torrents.md), pour les récupérations.

## Regarder la configuration {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Regardez sur YouTube en [anglais](https://youtu.be/Kol1vlQkDk4) ou en [portugais brésilien](https://youtu.be/chyWrwBz2yg).

## 1. Ajouter le flux {#1-add-the-feed}

1. Récupérez votre clé API DMM depuis la [page Torznab](https://debridmediamanager.com/torznab). Vous devez avoir un [parrainage](../guides/sponsorship.md) actif.
2. Dans Prowlarr, ouvrez **Indexers**, appuyez sur **Add Indexer** et recherchez **Generic Torznab**. Sélectionnez le résultat torrent.

![Fenêtre Add Indexer de Prowlarr filtrée sur une seule ligne Generic Torznab](../assets/prowlarr/pick.webp)

3. Donnez au flux un nom reconnaissable comme `DMM RD cached`. Laissez **Enable** activé. Utilisez le profil de synchronisation **Standard** et laissez **Tags** vide pour le premier test.
4. Choisissez une seule URL. Si **API Path** est visible, laissez-le sur `/api`. Prowlarr ajoute ce chemin à l'URL.

| Fournisseur | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

Pour TorBox, utilisez d'abord **Link a provider key** sur la page Torznab de DMM. Le champ dans Prowlarr accepte toujours votre clé DMM. [Autres fournisseurs et options de flux](sonarr-radarr-indexer.md#which-feed)

![Paramètres Generic Torznab avec un exemple de nom, le flux Real-Debrid et une clé factice](../assets/prowlarr/feed.webp)

5. Saisissez la clé, appuyez sur **Test** et enregistrez une fois le test réussi. La capture d'écran utilise une clé factice. Ne montrez jamais votre vraie clé dans une capture d'écran.
6. Dans **Search**, recherchez un titre et vérifiez quel indexeur a fourni chaque résultat. Les autres indexeurs activés peuvent encore renvoyer des versions non mises en cache. [Comparez les deux flux DMM](torznab-comparison.md) si le nombre de résultats ne correspond pas à vos attentes.

## 2. Connecter Sonarr et Radarr {#2-connect-sonarr-and-radarr}

Ouvrez **Settings** → **Apps**. Si une application est déjà connectée, vérifiez plutôt ses paramètres au lieu de l'ajouter une deuxième fois. Sinon, appuyez sur **+** sous **Applications** et sélectionnez l'application.

| Champ | Ce qu'on y met |
|---|---|
| Prowlarr Server | L'adresse que l'autre application utilise pour joindre Prowlarr |
| Sonarr Server ou Radarr Server | L'adresse que Prowlarr utilise pour joindre cette application |
| API Key | La clé API de l'application qui reçoit, à prendre dans **Settings** → **General** |

Sur un réseau Docker partagé avec les services nommés `prowlarr`, `sonarr` et `radarr`, nous avons utilisé `http://prowlarr:9696`, `http://sonarr:8989` et `http://radarr:7878`. Utilisez les noms et les ports internes de votre réseau. Dans des conteneurs séparés, `localhost` renvoie vers le conteneur qui fait l'appel.

Dans les applications neuves, nous avons utilisé **Full Sync**. Il permet à Prowlarr d'écraser les modifications que vous faites à ses indexeurs dans Sonarr ou Radarr. Consultez les [options de synchronisation de Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) avant de modifier une installation existante. Testez et enregistrez chaque application.

![Prowlarr affichant Sonarr et Radarr sous Applications, chacun utilisant Full Sync](../assets/prowlarr/apps.webp)

## 3. Vérifier les deux extrémités {#3-check-both-ends}

Appuyez sur **Sync App Indexers** dans Prowlarr. Ouvrez **Settings** → **Indexers** dans Sonarr et Radarr. Cherchez `DMM RD cached (Prowlarr)` et testez cet indexeur. Un test réussi dans Prowlarr seul ne vérifie que la première connexion.

Si l'entrée est absente, vérifiez la connexion à l'application ainsi que les tags de l'application et de l'indexeur. Si l'entrée réussit son test mais qu'un téléchargement terminé reste dans la file d'attente, [vérifiez le chemin d'importation](../guides/sonarr-stuck-importing.md).

**Testé le 12 décembre 2026.** Prowlarr 2.5.2.5491 a renvoyé cinq résultats pour *Sintel*, chacun avec 100 seeders. Radarr a trouvé les mêmes cinq via Prowlarr. Le flux synchronisé a réussi ses tests dans Sonarr 4.0.20.3014 et Radarr 6.3.0.10514. Le test utilisait le flux Real-Debrid en direct, via un relais local qui fournissait la clé de test. Les deux URL ont renvoyé leurs capacités Torznab. Nous n'avons pas effectué de recherche TorBox ni soumis de téléchargement.
