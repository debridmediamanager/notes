# Comment regarder ma bibliothèque debrid dans Plex sur ma TV sans serveur Plex qui stocke les fichiers ? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

Utilisez **rex**. C'est un serveur multimédia qui ne possède aucun fichier. L'application Plex sur votre TV, votre téléphone ou votre ordinateur voit rex comme un serveur Plex de plus, avec les affiches, les saisons et « Continue Watching ». Une **source** indique à rex ce qui se trouve dans votre bibliothèque et fournit chaque fichier. rex diffuse ce fichier depuis la source lorsque vous appuyez sur lecture. Rien n'est stocké sur la machine de rex et il n'y a aucun disque à monter. rex est gratuit pour un usage personnel.

Pour une bibliothèque debrid, la source est généralement **zurg**. Il lit votre bibliothèque Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud ou Usenet et l'envoie à rex. La nightly de zurg qui fait cela est fournie avec un [sponsoring DMM](../guides/sponsorship.md). zurg n'est qu'une source parmi d'autres : rex accepte [toute application qui parle son API de flux](any-source.md), et [rex-stremio](stremio.md) le remplit gratuitement à partir des addons Stremio.

![zurg s'enregistre auprès de rex et lui envoie la bibliothèque. Les applications Plex lisent via rex, qui lit chaque fichier depuis zurg](../assets/rex/how-it-fits.svg)

## Ce dont vous avez besoin {#what-you-need}

| Il vous faut | Pourquoi |
|---|---|
| Une machine qui reste allumée : Linux, macOS ou Windows 64 bits | rex et zurg tournent là-dessus. Votre TV ne fait tourner que l'application Plex |
| 1 Go de RAM | rex ne garde aucun média. Sa bibliothèque se trouve dans un seul fichier de base de données, `rex.db` |
| Un compte debrid ou un fournisseur Usenet | C'est là que vivent vos films et séries |
| Un [sponsoring](https://gatekeeper.debridmediamanager.com/) | Pour la version nightly de zurg. rex lui-même est gratuit |
| Un compte Plex gratuit tout neuf, créé juste pour rex | rex récupère les titres et les affiches depuis Plex une fois qu'il est sur un compte. Vous le partagez ensuite depuis là avec votre propre compte |
| L'application Plex sur votre TV | rex a été testé avec Plex pour Apple TV. Les applications Plex pour Android TV, Google TV, Roku et les smart TV ne sont pas encore testées. Voir [Quelles applications Plex fonctionnent ?](faq.md#which-plex-apps-work) |

Pas d'ordinateur ? [rex pour Android](android.md) fait tourner rex sur un boîtier Android TV, Google TV ou Fire TV, gratuitement. Pour les sponsors, zurg+rex, un serveur Plex sur votre téléphone, connecte aussi votre bibliothèque debrid et Usenet à rex : voir [zurg+rex pour Android](../zurg/guides/android.md).

## Comment le configurer {#how-to-set-it-up}

[rex avec zurg](with-zurg.md) vous guide pas à pas, avec ce que vous devriez voir après chaque étape. En résumé :

1. **Installez zurg** et reliez-le à votre compte debrid. [Étape 1](with-zurg.md#step-1-install-zurg).
2. **Installez rex** sur la même machine ou sur une autre de votre réseau. [Étape 2](with-zurg.md#step-2-install-rex).
3. **Ajoutez rex à un compte Plex tout neuf** et partagez-le avec le vôtre. [Étape 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Indiquez à zurg où se trouve rex** avec une seule ligne dans la configuration de zurg, `rex_url`. zurg envoie à rex sa bibliothèque, puis chaque changement qui suit. [Étape 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Ouvrez l'application Plex sur votre TV.** rex apparaît à côté de vos autres serveurs, avec **Movies** et **TV Shows**. [Étape 5](with-zurg.md#step-5-watch-something).

Vous préférez les conteneurs sous Linux ? [Exécuter rex dans Docker](with-zurg.md#run-rex-in-docker) fait la même chose.

## Ce que vous devriez voir {#what-you-should-see}

Après l'étape 4, le journal de rex montre que zurg arrive et que chaque titre est nommé :

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` signifie que zurg n'a pas encore lu les détails de ce fichier. Il les envoie un peu plus tard. Une grande bibliothèque se remplit pendant plusieurs heures, et chaque titre apparaît au fur et à mesure de son arrivée. Tout ce que vous ajoutez plus tard à votre compte debrid, depuis [DMM](../dmm/index.md) ou ailleurs, apparaît tout seul.

## Quand quelque chose ne va pas {#when-something-is-wrong}

| Ce que vous voyez | Quoi faire |
|---|---|
| Les titres affichent des noms de fichiers et pas de jaquettes | rex n'est pas encore sur un compte Plex. Faites [étape 3](with-zurg.md#step-3-add-it-to-a-plex-account). Les titres déjà envoyés sont nommés une fois la revendication validée. |
| Le journal de rex indique `held ... no media_info yet` et la bibliothèque reste vide | zurg est toujours en train de lire votre bibliothèque. Attendez qu'il ait fini. |
| Le journal de rex indique `waiting for a claim` | Faites [étape 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| Le journal de rex n'affiche jamais `SOURCES zurg registered` | zurg n'a pas de `rex_url`, elle contient une faute de frappe, ou zurg est obsolète. Voir [étape 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex n'apparaît pas dans l'application Plex de votre TV | La TV doit être sur le même réseau domestique que rex, et connectée au compte avec lequel rex est partagé. Voir [étape 5](with-zurg.md#step-5-watch-something). |

[Quand quelque chose ne va pas](with-zurg.md#when-something-is-wrong) sur la page rex avec zurg contient la liste complète. Bloqué ? Demandez sur le forum **rex-support** sur [Discord](https://discord.com/invite/7u4YjMThXP). [Obtenir de l'aide](../guides/remote-help.md) explique quoi inclure.

## Questions

### Ai-je encore besoin de Plex Media Server ? {#do-i-still-need-plex-media-server}

Non. rex prend sa place pour cette bibliothèque. Vous pouvez garder Plex Media Server pour les fichiers locaux et faire tourner les deux : voir [Passer de Plex à rex](from-plex.md).

### Ai-je besoin de rclone ou d'un lecteur monté ? {#do-i-need-rclone-or-a-mounted-drive}

Non. rex lit chaque fichier de zurg via votre réseau. Seul Plex Media Server a besoin que le dossier de zurg soit monté.

### Ai-je besoin de Plex Pass ? {#do-i-need-plex-pass}

Non. Lecture à distance et conversion vidéo fonctionnent avec des comptes gratuits. Voir [Ai-je besoin de Plex Pass ?](faq.md#do-i-need-plex-pass)

### Est-ce que ça lit la 4K, le HDR et le Dolby Vision ? {#does-it-play-4k-hdr-and-dolby-vision}

Oui. rex transmet le fichier à l'application tel quel. Quand la TV ne peut pas le lire, rex le convertit si FFmpeg est configuré. Voir [la FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Ça marche avec Usenet ? {#does-it-work-with-usenet}

Oui, via zurg. Configurez zurg pour Usenet avec [Diffuser Usenet dans Plex](../zurg/guides/usenet-plex.md) et pointez-le vers rex de la même façon.

### Est-ce sans danger pour mon compte Plex ? {#is-it-safe-for-my-plex-account}

Rex n'est pas fait par Plex. Enregistrez-le sur un compte Plex gratuit neuf et partagez-le avec votre propre compte, comme l'indique l'étape 3. Voir [Mon compte Plex est-il en danger ?](faq.md#is-my-plex-account-at-risk)
