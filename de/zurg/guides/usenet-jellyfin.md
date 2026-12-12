# Wie streame ich Usenet in Jellyfin, ohne das ganze Release herunterzuladen? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

Wenn du nur in Jellyfin schaust, liest das **NZB zurg**-Plugin einen Ordner mit NZB-Dateien und fügt Filme und Episoden zu Jellyfin hinzu. Drückt jemand auf Play, holt der Server die Teile des Videos, die der Player braucht. Das Plugin speichert dekodierte Artikel im Arbeitsspeicher. Du brauchst also weder das eingebundene Laufwerk noch einen separaten Downloader.

Wenn auch Plex, Infuse oder die arr-Apps diese Bibliothek nutzen sollen, [betreibe zurg zusammen mit Jellyfin](#share-the-library-with-other-apps). Beide Setups brauchen [Sponsor-Zugang](../../guides/sponsorship.md), einen News-Provider und NZB-Dateien. Eine NZB sagt dem Server, wo die Artikel zu finden sind. Sie enthält kein Video.

## Einen NZB mit dem Jellyfin-Plugin ausprobieren {#try-one-nzb-with-the-jellyfin-plugin}

Beginne mit einem Video, für das du die Erlaubnis zum Streamen hast. Wähle ein einfaches Video oder ein unkomprimiertes, unverschlüsseltes Archiv. Dieses Plugin überspringt komprimierte oder verschlüsselte Archivteile und kann fehlende Artikel nicht mit PAR2 reparieren.

1. Lege die NZB in einen Ordner, den Jellyfin lesen kann. Bei Docker verwendest du den Pfad **innerhalb des Jellyfin-Containers**. Wenn du zum Beispiel den Host-Ordner auf `/nzbs` abbildest, trägst du im Plugin `/nzbs` ein.
2. Kopiere auf [DMMs Jellyfin-Seite](https://debridmediamanager.com/jellyfin) die **Repository URL**. Sie enthält deinen DMM-API-Schlüssel. Halte sie von Screenshots und Support-Beiträgen fern.
3. Öffne in Jellyfin 12 **Dashboard → Plugins → Manage Repositories → New Repository**. Gib ihm den Namen `zurg for Jellyfin`, füge die URL ein und speichere. Installiere unter **Available** **NZB zurg** und starte Jellyfin neu.
4. Öffne **Dashboard → Plugins → NZB zurg**. Trage Newshost, Port, TLS-Einstellung, Benutzername und Passwort deines Anbieters ein. Lass genug Verbindungen frei für andere Clients, die das Konto nutzen.
5. Setze **NZB directory** auf den Ordner aus Schritt 1. Setze **Server URL** auf die Adresse, über die dein Player Jellyfin erreicht. Auf einem Fernseher verweist `localhost` auf den Fernseher selbst. Speichere die Einstellungen.
6. Führe unter **Dashboard → Scheduled Tasks** die Aufgabe **Sync Usenet library** aus. Suche deinen Titel unter **Usenet Movies** oder **Usenet Shows**, den Standardnamen der Bibliotheken. Öffne ihn, starte die Wiedergabe und spule vor.

Behalte die NZB im Ordner. Standardmäßig entfernt das Plugin einen Eintrag aus der Bibliothek, wenn seine NZB verschwindet. Um sofort eine andere NZB zu übernehmen, führe die Aufgabe erneut aus. Die automatische Synchronisierung läuft alle sechs Stunden.

## Die Bibliothek mit anderen Apps teilen {#share-the-library-with-other-apps}

Verwende [zurgs Usenet-Einrichtung](usenet.md), wenn mehrere Apps dieselben Dateien brauchen oder wenn du Archivreparatur benötigst. Gib zurg deine Newsserver-Einstellungen und lege die NZB direkt in seinem Ordner `nzbs` ab. Sobald die Version im eingebundenen Ordner `movies` oder `shows` erscheint, füge diesen Ordner der passenden Jellyfin-Bibliothek hinzu. Bei Docker solltest du sicherstellen, dass Jellyfin die Einbindung sehen kann. Prüfe die [Scan-Einstellungen von Jellyfin](jellyfin.md), bevor du eine große Sammlung hinzufügst.

Wähle für jede Sammlung nur einen Weg, damit zwei Bibliotheken nicht denselben Film zeigen. Egal welchen Weg du nimmst, müssen Jellyfin und der Dienst, der das Video liefert, während der Wiedergabe erreichbar sein. Jellyfin kann trotzdem Speicherplatz für Cover-Bilder oder Transkodierung brauchen.

## Wann sollte ich einen NZB an Real-Debrid schicken? {#when-should-i-send-an-nzb-to-real-debrid}

Wenn du bereits aus einer Real-Debrid-Bibliothek streamst und die Version dort haben möchtest, lade deine NZB über [DMMs Transfers-Seite](https://debridmediamanager.com/transfers) hoch. Warte, bis die Übertragung abgeschlossen ist, bevor du in dieser Bibliothek nach dem Ergebnis suchst. Wenn du eine vollständige Kopie brauchst, die auch offline abspielbar ist, verwende einen herkömmlichen Downloader und zeige Jellyfin auf die fertigen Dateien.

[Usenet für Einsteiger](../../guides/usenet-for-beginners.md) erklärt den Unterschied zwischen einem News-Provider und einem Indexer.
