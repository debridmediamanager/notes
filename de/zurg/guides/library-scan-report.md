# Jellyfin- und Emby-Scanbericht {#jellyfin-and-emby-scan-report}

Wenn der Anbieter-Traffic steigt, obwohl niemand zuschaut, prüfe, welche Bibliotheken Vorschaubilder erzeugen oder Intros erkennen können. Der Bericht listet für jede Bibliothek deren Pfade und Einstellungen auf, danach die serverweiten Aufgabenpläne. Er stellt zwei reine Lese-Anfragen an die API.

Speichere das [Scan-Bericht-Skript](../../assets/tools/library-scan-report.py). Führe es auf einem Computer mit Python 3.7 oder neuer aus und gib den API-Schlüssel deines Medienservers an der Eingabeaufforderung ein. Dieses Beispiel verbindet sich mit einem Server auf demselben Rechner.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Verwende den eigenen Port und Basispfad deines Servers, falls diese abweichen. Bei einem entfernten Server nutze dessen HTTPS-Adresse. Unter Windows mit dem Python-Launcher verwendest du `py -3` anstelle von `python3`.

1. Suche die Bibliothek, deren Pfad auf dem zurg-Mount liegt. `Trickplay images`, `Chapter images / preview thumbnails` und `Intro marker detection` können Videos im Hintergrund lesen. Eine Einstellung mit der Angabe `during scans` steuert, wann die jeweils aktivierte Funktion läuft. Fehlt eine Zeile, hat der Server diesen Schalter für diese Bibliothek nicht gemeldet.
2. Prüfe unter `Server-wide tasks` die passende Aufgabe für Bilder, Intros oder Medien-Segmente. Der Bericht listet jede Aufgabe auf, die der Server zurückgibt, einschließlich Plugin-Aufgaben. Tägliche und wöchentliche Zeiten richten sich nach der Serveruhr. Ob sie deine Dateien verarbeitet, hängt von den Bibliothekseinstellungen und den installierten Anbietern ab. Eine Aufgabe mit `no automatic triggers` kann trotzdem manuell gestartet werden.
3. Schalte im Server-Dashboard die Bibliotheksfunktionen ab, die du nicht nutzt, oder verschiebe deren geplante Aufgaben auf eine ruhige Zeit. Führe den Bericht danach erneut aus, um die Änderung zu prüfen. Die Steuerelemente für einen zurg-Mount findest du in den [Jellyfin-Scan-Einstellungen](jellyfin.md#scan-settings-for-a-zurg-mount).

Getestet mit Jellyfin 12.0.0 und Emby 4.10.0.40.
