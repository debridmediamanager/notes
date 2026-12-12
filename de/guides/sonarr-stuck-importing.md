# Sonarr zeigt Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

Öffne **Activity** → **Queue** und fahre mit der Maus über das gelbe Download-Symbol. Lies die Meldung unter dem Titel. In unserem Test war der Fortschrittsbalken voll, aber Sonarr konnte das Verzeichnis nicht öffnen, das der Download-Client gemeldet hat. Den Indexer zu ändern hätte an diesem Pfad nichts geändert.

![Sonarr-Warteschlange mit vollem Fortschrittsbalken und einer Warnung, dass im gemeldeten Verzeichnis keine Dateien infrage kamen](../assets/prowlarr/warning.webp)

## 1. Den Pfad finden, den Sonarr sieht {#1-find-the-path-that-sonarr-sees}

Wir haben `No files found are eligible for import in /client/complete/…` gesehen. Es gibt mehrere mögliche Ursachen. Prüfe das Verzeichnis innerhalb von Sonarr, bevor du etwas änderst.

| Ort in unserem Test | Pfad |
|---|---|
| Verzeichnis, das der Download-Client meldet | `/client/complete/` |
| Dieselben Dateien im Sonarr-Container | `/downloads/` |
| Endgültige Bibliothek in Sonarr | `/tv/` |

Verwende für Docker den Containernamen und den Dienstbenutzer deiner Installation. Unser LinuxServer-Image läuft Sonarr als `abc`. Diese Befehle lesen nur die eingebundenen Verzeichnisse.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Schau auch in das Release-Verzeichnis hinein. Kann dieser Benutzer die Videodatei öffnen und in die Zielbibliothek schreiben? Wenn keiner der beiden Eingabepfade die Datei enthält, prüfe zuerst das Volume-Mount und den Download-Client. Ein Pfad-Mapping übersetzt nur einen Namen. Es kann keine fehlenden Dateien erscheinen lassen.

## 2. Eine Abweichung beheben {#2-fix-one-mismatch}

Wenn beide Container auf demselben Host laufen, ist es besser, in jedem Container dasselbe Verzeichnis unter demselben Pfad einzubinden. Wenn die beiden Anwendungen unterschiedliche Pfade verwenden müssen, öffne **Settings** → **Download Clients** → **Remote Path Mappings** und drücke auf **+**.

| Feld | Unser Beispiel | Dein Wert |
|---|---|---|
| Host | `192.168.0.1` | Wähle den Host aus, den der Download-Client in Sonarr verwendet. |
| Remote Path | `/client/complete/` | Das Präfix, das der Client für fertige Dateien meldet. |
| Local Path | `/downloads/` | Das Präfix, unter dem Sonarr dieselben Dateien sieht. |

![Ein Pfad-Mapping in Sonarr, das das Präfix des Download-Clients in das Download-Verzeichnis des Containers übersetzt](../assets/prowlarr/mapped.webp)

Speichere das Mapping. Lass den Download in der Warteschlange, während Sonarr den Client erneut prüft. Der lokale Pfad ist das Eingangsverzeichnis. Würdest du ihn auf die endgültige `/tv/`-Bibliothek zeigen lassen, würde Sonarr am falschen Ort suchen.

## 3. Prüfen, was sich geändert hat {#3-check-what-changed}

- **Die Warnung nennt noch den alten Pfad.** Vergleiche Host- und Remote-Präfix mit der Client-Konfiguration. Prüfe, ob ein zweiter Download-Client einen anderen Pfad meldet.
- **Die Warnung zeigt jetzt Sample.** Sonarr hat eine Datei gefunden und abgelehnt. Prüfe ihre Laufzeit und ob du die komplette Episode hast. Unser 65-Sekunden-Testclip hat diese Warnung für eine 50-minütige Episode ausgelöst.
- **Die Warteschlange leert sich.** Prüfe die Episode in der Serienbibliothek und bestätige, dass sich die Datei abspielen lässt. Eine leere Warteschlange allein beweist keinen erfolgreichen Import.

Wenn du zurg nutzt, [prüfe das Torrent-Setup](../zurg/guides/sonarr-radarr-torrents.md), bevor du ein Beispiel für einen Pfad kopierst. Halte den Download-Pfad getrennt von deinem Bibliotheks-Root.

## Was wir geprüft haben {#what-we-verified}

Am 12. Dezember 2026 haben wir Sonarr 4.0.20.3014 in Docker mit einem simulierten qBittorrent-Client und generiertem Video laufen lassen. Wir haben das fehlende Verzeichnis nachgestellt, die Warnung festgehalten und das Mapping angewendet. Nachdem Sonarr den kurzen Clip als Sample erkannt hatte, wurde ein 50 Minuten langes Testvideo in Staffel 1 importiert. Wir haben den Bibliothekseintrag geprüft und jedes Byte mit der Eingabedatei verglichen. Für eine zweite Episode in voller Länge haben wir das fehlende Verzeichnis erneut nachgestellt. Allein durch Ändern des Mappings wurde die Warteschlange geleert und eine byte-identische Datei importiert. Ein Provider-Download war nicht beteiligt.
