# Fonctionnalités et capacités de Jellyfin {#jellyfin-features--capabilities}

Pour une bibliothèque Usenet, [choisissez entre le plugin NZB et un dossier monté](usenet-jellyfin.md).

## Paramètres d'analyse pour un montage zurg {#scan-settings-for-a-zurg-mount}

Pour chaque bibliothèque alimentée par zurg, ouvrez **Tableau de bord → Bibliothèques → Gérer la bibliothèque**. Ces paramètres contrôlent la fréquence à laquelle Jellyfin lit les médias en arrière-plan. L'extraction d'images et l'analyse des intros peuvent lire la vidéo depuis votre fournisseur même lorsque personne ne regarde.

Lancez le [rapport d'analyse](library-scan-report.md) pour voir ces paramètres et les planifications des tâches sur votre serveur.

| Paramètre | Valeur à définir pour un montage zurg |
|---|---|
| **Enable trickplay image extraction** | Désactivez-le pour éviter de générer des aperçus de recherche. Si vous voulez des aperçus, laissez l'extraction activée, désactivez **Extract trickplay images during the library scan**, puis lancez **Generate Trickplay Images** pendant une période calme. |
| **Enable chapter image extraction** | Désactivez-le pour éviter de générer des vignettes de chapitres. Si vous voulez des vignettes, désactivez **Extract chapter images during the library scan** et planifiez **Extract Chapter Images** séparément. |
| **Enable real time monitoring** | Désactivez-le pour un montage rclone. Un zurg connecté peut indiquer à Jellyfin quels chemins ont changé. |
| **Intro Skipper**, si installé | Vérifiez **Detect and Analyze Media Segments** dans **Tableau de bord → Tâches planifiées**. Donnez à l'analyse des intros et des génériques sa propre période calme si vous l'utilisez. |
| **Scan Media Library** dans **Tableau de bord → Tâches planifiées** | Gardez une analyse périodique comme solution de secours pour les changements que Jellyfin aurait manqués. Choisissez une heure calme pour cette tâche à l'échelle du serveur. |

Suivez les [paramètres des images de chapitres](https://jellyfin.org/docs/general/server/metadata/chapter-images/), les [remarques sur la surveillance en temps réel](https://jellyfin.org/docs/general/administration/troubleshooting/#real-time-monitoring) et le [guide des tâches planifiées](https://jellyfin.org/docs/general/server/tasks/) de Jellyfin pour voir toutes les options. Le [guide d'installation d'Intro Skipper](https://github.com/intro-skipper/intro-skipper/wiki/Installation) explique la tâche d'analyse de ce plugin.

## Configuration et stockage {#configuration--storage}
- Clés de configuration ([`config.md`](../reference/config.md), `config.example.yml`) : `jellyfin_server_url` (chaîne, valeur par défaut `""`), `jellyfin_token` (chaîne, valeur par défaut `""`). Les deux sont livrées commentées dans `config.example.yml` et absentes de `config.simple.yml`. `mount_path` doit être défini, sinon l'analyse des médias (Jellyfin compris) est désactivée (`pkg/scan/scanner.go`).
- Les valeurs sont enregistrées dans `config.yml` via le tableau de bord (`updateConfigFileAtomic`) ; il n'existe pas de fichier de données Jellyfin séparé. Les champs et leurs fonctions utilitaires `Get`/`Set` se trouvent sur `zurgConfig` dans `internal/config/config.go` ; `ZurgConfigV1` (`internal/config/filters.go`) intègre directement cette structure.

## Authentification et validation du serveur (QuickConnect) {#authentication--server-validation-quickconnect}
- Flux du tableau de bord QuickConnect :
  - `/jellyfin/check-server` vérifie que le serveur est joignable via `System/Info/Public` et renvoie la version, le nom et la disponibilité de QuickConnect (`HandleJellyfinCheckServer`, `pkg/jellyfin/auth.go:CheckServerReachable/CheckQuickConnectEnabled`).
  - `/jellyfin/auth` lance QuickConnect (`InitiateQuickConnect`), crée une session d'authentification liée au cookie (`pkg/jellyfin/auth_session.go`) et démarre l'interrogation en arrière-plan.
  - `/jellyfin/auth/status` renvoie l'état de fin ou l'erreur pendant l'interrogation de `/QuickConnect/Connect` + `/Users/AuthenticateWithQuickConnect` (`PollForQuickConnectAuth`, 60 tentatives espacées de 5 s avant l'expiration du délai).
  - `/jellyfin/server` enregistre l'URL et le token du serveur dans la config, réinitialise le client Jellyfin et renvoie un succès ou un avertissement si la réinitialisation a échoué (`HandleJellyfinServerSelect`).
  - `/jellyfin/logout` vide la config, réinitialise le scanner sans Jellyfin et supprime le statut du tableau de bord mis en cache (`JellyfinStatusFetcher.ClearCache`).
- Le gestionnaire de sessions d'authentification suit les sessions QuickConnect, stocke le secret, le code, le token et les infos utilisateur, puis nettoie après 10 minutes (balayage toutes les 5 minutes) et expose des getters thread-safe (`pkg/jellyfin/auth_session.go` ; instance globale dans `auth_global.go`).
- Les helpers QuickConnect de `pkg/jellyfin/auth.go` envoient l'en-tête standard `Authorization: MediaBrowser …` et s'exécutent avec la vérification TLS désactivée pour tolérer les certificats auto-signés (`newHTTPClient`). Le client de scan ne le fait pas : `mediabrowser.NewCore` crée un `http.Client` simple avec un timeout de 30 s (`pkg/mediabrowser/core.go`). Un serveur derrière un certificat auto-signé est donc bien appairé et validé, mais ses appels de section et de rafraîchissement échouent sur TLS.
- Le point de terminaison de validation du token `/System/Info` sert à confirmer les identifiants avant de les enregistrer (`ValidateToken`).

## Capacités du client Jellyfin (`pkg/jellyfin/client.go`) {#jellyfin-client-capabilities-pkgjellyfinclientgo}
- `Client` est une fine enveloppe autour du `mediabrowser.Core` intégré (`pkg/mediabrowser/core.go`), partagé avec `pkg/emby` car les deux serveurs descendent de la même base de code. Sa seule méthode propre est `GetSections` ; le scan (`ProcessJob`), les activités, l'état du serveur, le cycle de vie, la file d'attente, l'en-tête d'authentification et le suivi des tâches bloquées viennent tous du core.
- Authentification : les appels à Jellyfin envoient l'en-tête standard `Authorization: MediaBrowser … Token="<token>"`. Le client d'Emby envoie `X-Emby-Token` à la place.
- Cycle de vie : `NewClientWithLogger` construit le core (supprime les slashes finaux, affiche un avertissement et renvoie nil si l'URL *ou* le token est vide). Ensuite, `StartWorker` démarre le worker de scan dynamique sauf si `GO_TEST_MODE=1`. `Close` arrête le worker et la file.
- File de scan : file de jobs dynamique + `common.DefaultWorkerConfig`. `GetJobQueueSize` est ce que lit le tableau de bord (via `MediaScanner.GetQueueSizes`). `GetJobQueue` est un stub de compatibilité qui renvoie une tranche de jobs vides dimensionnée à la taille de la file.
- Détection de charge et de blocage : `CheckServerLoad` interroge `/ScheduledTasks`, surveille les tâches en cours dont le nom contient « scan », suit le nombre de blocages par tâche et signale le serveur comme occupé quand des scans sont actifs. `IsJobStuck` signale les tâches qui dépassent le seuil de blocage.
- Suivi des activités : `GetRunningTasks` renvoie des structures `TaskActivity` détaillées avec ID, Name, State, Progress (issu de `CurrentProgressPercentage`), Description et statut de blocage, pour l'affichage du tableau de bord.
- État du serveur : `GetServerStatus` interroge `/Sessions` pour compter les sessions de streaming actives, les transcodages (vidéo/audio non direct) et l'usage de bande passante, pour le tableau de bord.
- Découverte des bibliothèques : `GetSections` appelle `/Library/VirtualFolders` et renvoie des sections avec ID/Title/Paths (chaque dossier de la bibliothèque)/Type. Il complète chacune avec un nombre d'éléments via `Items?ParentId=<id>&Recursive=true&Limit=0`.
- Rafraîchissement : `ProcessJob` signale chaque chemin modifié d'un job dans un seul `POST /Library/Media/Updated`, chaque chemin du corps étant exactement tel que le serveur le voit sur son propre système de fichiers. Un job sans chemin rafraîchit toute la bibliothèque avec `POST /Items/{id}/Refresh`. Il renvoie `ServerBusyError` en cas de 503, une erreur « library may have been deleted » en cas de 404, et le corps de la réponse pour tout autre 4xx/5xx. `RefreshSection` ajoute des jobs à la file.
- Utilitaires : `FindSectionNormalized` fait la correspondance par préfixe de chemin (le premier trouvé gagne) et renvoie le chemin avec son préfixe réécrit à la casse de l'emplacement de la bibliothèque. Le test de préfixe ne tient pas compte de la casse sur macOS et Windows, et il est exact ailleurs (`pkg/common/pathutil.go`).

## Intégration du scanner de médias (`pkg/scan/scanner.go`) {#media-scanner-integration-pkgscanscannergo}
- Initialise le client Jellyfin lorsque `mount_path`, l'URL du serveur et le token sont présents ; journalise la réussite et garde le client à nil en cas d'échec. Pas de boucle de nouvelle tentative (contrairement à Plex), mais une réinitialisation manuelle est possible.
- `TriggerScan` envoie l'analyse à Jellyfin en même temps que les autres serveurs ; `triggerJellyfinScan` résout les sections via `FindSectionNormalized` en utilisant des chemins préfixés par `mount_path` et envoie les chemins modifiés de chaque section dans une seule requête (Plex en reçoit un par requête).
- `GetQueueSizes` renvoie ensemble les longueurs de file d'attente de Plex, Jellyfin et Emby, en utilisant -1 pour un serveur qui n'est pas connecté.
- `ReinitializeJellyfinClient` ferme le client existant et en reconstruit un avec la configuration actuelle (utilisé après l'authentification du tableau de bord et à la déconnexion).

## Tableau de bord et routes {#dashboard--routes}
- Le routeur expose les endpoints Jellyfin suivants : `/jellyfin/check-server`, `/jellyfin/auth`, `/jellyfin/auth/status`, `/jellyfin/server`, `/jellyfin/logout`, `/jellyfin/scan/{sectionID}`, `/jellyfin/scan-all` (`internal/handlers/router.go`).
- La fenêtre modale du dashboard (templates/scripts) pilote QuickConnect, affiche le statut et les erreurs, et enregistre ou supprime les identifiants. La taille de la file d'attente, les cartes de bibliothèque avec leurs boutons de scan et les activités du serveur apparaissent dans `dashboard.tmpl`.
- `JellyfinStatusFetcher` (`internal/handlers/dashboard/mediabrowser_status.go`) remplit le JSON du dashboard à partir d'un cache en arrière-plan, sans bloquer la page. Il valide le token, marque la connectivité, remplit la liste des bibliothèques (ID/Name/Paths/Type/ItemCount), et récupère les tâches en cours ainsi que les compteurs de sessions, de transcodages et de bande passante. Les activités et les sessions sont actualisées toutes les 30s ; la récupération complète, bibliothèques comprises, toutes les 5 minutes. `response.go` renvoie la copie en cache (`JellyfinServerInfo`, `jellyfin_queue_size`).
- Les endpoints de scan de bibliothèque (`HandleJellyfinScan`, `HandleJellyfinScanAll`) lancent un rafraîchissement complet de la bibliothèque, sans chemin, pour une section précise ou pour toutes les sections, comme le font les équivalents Plex. Ils renvoient 503 si aucun client Jellyfin n'est configuré (`internal/handlers/dashboard/dashboard.go`).
- On peut aussi écrire `jellyfin_server_url` et `jellyfin_token` via les handlers génériques de mise à jour de configuration, donc sans passer par la fenêtre modale QuickConnect (`handlers["jellyfin_server_url"]`/`["jellyfin_token"]` dans `dashboard.go` ; `updateJellyfinServerURL` dans `scripts.tmpl`).

## Effets de bord sur la bibliothèque et actualisation {#library-side-effects--refresh}
- Tout effet de bord sur la bibliothèque (changements d'affectation de répertoire, synchronisation STRM, réparations) appelle `MediaScanner.TriggerScan`, qui inclut les rafraîchissements Jellyfin lorsque le client est connecté (`internal/torrent/hooks.go:TriggerLibrarySideEffects` → `pkg/scan/scanner.go`).
- Ce même appel commence par oublier les entrées du cache de répertoires rclone VFS concernées, afin que le scan de Jellyfin voie le changement plutôt qu'une liste mise en cache pendant des heures.
- La synchronisation STRM et les hooks `on_library_update` s'exécutent en parallèle du déclenchement du scan (le hook est temporisé de 500 ms et dédupliqué) ; Jellyfin reçoit des chemins de bibliothèque préfixés par mount_path dans les tâches de rafraîchissement.

## Divers {#miscellaneous}
- Emby est une intégration sœur avec ses propres clés de config (`emby_server_url`, `emby_token`) et le même cœur partagé, mais sans QuickConnect : tu te connectes avec une clé API, ou tu choisis un utilisateur et tu saisis son mot de passe (`/emby/users`, `/emby/auth`). Sa carte du tableau de bord affiche les bibliothèques avec des boutons de scan (`/emby/scan/{sectionID}`, `/emby/scan-all`), ainsi que les activités et les sessions, comme pour Jellyfin (`EmbyStatusFetcher`).
- `pkg/jellyfin/windows_path_test.go` vérifie qu'un chemin Windows reste hors de l'URL de la requête et arrive dans le corps sans être modifié ; `find_section_test.go` couvre la correspondance par préfixe.
