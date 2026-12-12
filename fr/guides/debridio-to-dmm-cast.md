# Essayez DMM Cast avec Debridio {#try-dmm-cast-alongside-debridio}

Si vous utilisez Debridio pour trouver des flux lorsque vous ouvrez un titre, gardez-le installé pendant que vous essayez DMM Cast. Cast vous permet de choisir une version précise sur DMM et de la retrouver ensuite dans Stremio. Si Debridio ne renvoie plus de flux, vous aurez toujours besoin d'un addon de découverte fonctionnel pour les recherches automatiques.

L'exemple ci-dessous utilise Premiumize et Stremio Web. Si vous utilisez Nuvio, vérifiez que votre version accepte les addons Stremio avant de modifier votre configuration.

| Ce que vous voulez faire | Ce qui s'en charge |
| --- | --- |
| Parcourir les titres et appuyer sur Play | Gardez votre lecteur actuel. |
| Trouver automatiquement des versions lorsque vous ouvrez un titre | Gardez un addon de scraping fonctionnel pour la découverte. Cast peut proposer quelques flux supplémentaires, mais il ne lance pas de recherche sur DMM depuis le lecteur. |
| Choisir une version précise | Recherchez sur DMM, choisissez la version et appuyez sur **Cast**. |
| Diffuser le fichier | Votre fournisseur fournit le fichier. Gardez ce compte actif. |

## Essayez d'abord un seul fournisseur {#try-one-provider-first}

1. Ouvrez la [liste des fournisseurs et les étapes d’installation](../dmm/stremio.md#set-it-up). Choisissez **Premiumize** si c’est votre fournisseur. Chaque service a son propre addon. Ne montrez pas l’adresse privée de l’addon dans les captures d’écran ni dans les messages.
2. Sélectionnez **Install (web)** sur la page du fournisseur, puis **Install** dans Stremio Web.
3. Sur DMM, ouvrez un film que vous avez le droit de lire. Choisissez une version déjà disponible sur Premiumize et appuyez sur **Cast (PM)**.
4. Ouvrez le même film dans Stremio. Repérez **DMM Cast PM (Yours)** parmi les flux. Testez la lecture et la navigation dans le film avant de modifier votre configuration. Pour une série, vérifiez aussi le numéro de saison et d’épisode.

![La page Premiumize Cast avec l’adresse privée masquée](../assets/dmm-stremio/01-dmm-cast-page.webp)

![Choix d’une version sur DMM avec Cast (PM)](../assets/dmm-stremio/03-dmm-cast-button.webp)

![Le cast apparaît parmi les flux dans Stremio](../assets/dmm-stremio/04-stremio-streams.webp)

## Vérifiez le résultat {#check-the-result}

- **Seul le raccourci Cast apparaît.** Ouvrez le titre sur DMM et lancez une version (cast). Si DMM n'a aucune version adaptée, essayez votre addon de découverte.
- **La ligne de la bibliothèque manque.** Sur le Board de Stremio, cherchez **DMM PM Movies** et **DMM PM TV Shows** pour les casts, et **DMM PM Library** pour les fichiers de votre compte. Si vous avez choisi **Without catalogs**, les flux fonctionnent toujours. Utilisez l'option d'installation classique pour obtenir les lignes.
- **La lecture échoue.** Essayez le même fichier directement avec votre fournisseur. Si cela échoue aussi, vérifiez le compte et le fichier avant de changer d'addon. Si le fichier se lit là-bas, vérifiez que l'addon correspond bien à ce fournisseur, et consultez [Dépannage de Cast](../dmm/stremio.md).

Pour annuler l'essai, supprimez uniquement l'addon DMM Cast de ce fournisseur dans la liste des addons installés de votre lecteur. Gardez vos fichiers dans la bibliothèque du fournisseur. Vous pouvez garder Cast et un scraper séparé en même temps.

## Résumé en portugais {#resumo-em-português}

Gardez Debridio ou un autre addon de recherche pendant que vous testez DMM Cast dans Stremio. Si vous utilisez Premiumize, choisissez ce fournisseur dans DMM et installez DMM Cast. Gardez l'adresse de l'addon secrète. Dans DMM, choisissez une version disponible et cliquez sur **Cast (PM)**. Ouvrez le titre dans le lecteur et testez l'option **(Yours)** avec un film et un épisode. Pour annuler le test, supprimez uniquement l'addon du lecteur. Les fichiers restent sur le compte du fournisseur.
