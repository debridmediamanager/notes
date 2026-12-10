# Rapport d'analyse de Jellyfin et Emby {#jellyfin-and-emby-scan-report}

Quand le trafic vers le fournisseur augmente alors que personne ne regarde, vérifiez quelles bibliothèques peuvent générer des miniatures ou détecter les intros. Le rapport liste les chemins et les paramètres de chaque bibliothèque, puis les planifications de tâches à l'échelle du serveur. Il effectue deux requêtes API en lecture seule.

Enregistrez le [script de rapport de scan](../../assets/tools/library-scan-report.py). Lancez-le depuis un ordinateur avec Python 3.7 ou une version plus récente, et saisissez la clé API de votre serveur multimédia à l'invite. Cet exemple se connecte à un serveur sur la même machine.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Utilisez le port et le chemin de base propres à votre serveur s'ils diffèrent. Pour un serveur distant, utilisez son adresse HTTPS. Sous Windows avec le lanceur Python, utilisez `py -3` à la place de `python3`.

1. Repérez la bibliothèque dont le chemin se trouve sur le montage zurg. `Trickplay images`, `Chapter images / preview thumbnails` et `Intro marker detection` peuvent lire la vidéo en arrière-plan. Un paramètre marqué `during scans` contrôle le moment où la fonctionnalité correspondante, si elle est activée, s'exécute. Une ligne absente signifie que le serveur n'a pas signalé ce commutateur pour cette bibliothèque.
2. Vérifiez `Server-wide tasks` pour la tâche d'image, d'intro ou de segment média correspondante. Le rapport liste toutes les tâches renvoyées par le serveur, y compris les tâches des plugins. Les heures quotidiennes et hebdomadaires suivent l'horloge du serveur. Le traitement de vos fichiers dépend des paramètres de la bibliothèque et des fournisseurs installés. Une tâche avec `no automatic triggers` peut quand même être lancée manuellement.
3. Dans le tableau de bord du serveur, désactivez les fonctionnalités de bibliothèque que vous n'utilisez pas, ou déplacez leurs tâches planifiées vers une période calme. Relancez le rapport pour vérifier le changement. Consultez les [paramètres de scan de Jellyfin](jellyfin.md#scan-settings-for-a-zurg-mount) pour les réglages d'un montage zurg.

Testé avec Jellyfin 12.0.0 et Emby 4.10.0.40.
