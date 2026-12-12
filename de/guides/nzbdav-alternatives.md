# Welche NZBDav-Alternative sollte ich für Plex nehmen? {#which-nzbdav-alternative-should-i-use-for-plex}

**Behalte NZBDav, wenn lange Streams mit hoher Bitrate bei dir schon funktionieren.** In unserem Test im November hatte es die höchste gemessene anhaltende Lesegeschwindigkeit und hat alle acht Prüfungen zur Dateiverarbeitung bestanden. Wenn das Vorspulen dein größter Ärger ist, probier AltMount zusätzlich aus. Wenn du einen Ordner für Usenet- und Debrid-Bibliotheken willst, schau dir [zurg mit Plex](../zurg/guides/usenet-plex.md) an. Dessen Sponsor-Build hat neue Dateien schnell geöffnet, hatte aber bei langen Lesevorgängen tiefere Einbrüche.

## Was wir gemessen haben {#what-we-measured}

Diese vier der sechs Anwendungen stammen aus [Runde 14 unseres öffentlichen Benchmarks](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md). Wir entwickeln zurg. Wir haben jede Anwendung einzeln auf demselben Vier-Kern-Host mit zehn News-Verbindungen am 1. und 2. November 2026 getestet.

| Anwendung | Erste MiB nach dem Import | Erstes Byte nach einem Seek | Anhaltendes Lesen | Langsame Sekunden |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197,1 ms | 219 ms | 60,58 MB/s | 43,76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24,3 ms | 175 ms | 57,37 MB/s | 39,72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155,3 ms | 574 ms | 57,73 MB/s | 44,10 MB/s |
| [zurg](../zurg/index.md) | 2,5 ms | 517 ms | 47,78 MB/s | 6,33 MB/s |

Die ersten beiden Spalten sind Wartezeiten. Niedriger ist besser. Die letzten beiden zeigen, wie schnell die Anwendung Bytes geliefert hat. Höher ist besser.

- **Erstes Lesen** beginnt nach dem Import. Ein Server kann während des Imports den Anfang bereits geladen haben. Plex kann trotzdem Zeit damit verbringen, die Datei zu prüfen oder einen Transcode zu starten.
- **Seek** misst Sprünge in bisher nicht gelesene Daten. Bei nur 6 bis 11 Sprüngen pro Ziel sind 175 und 219 ms als nahezu gleich zu betrachten.
- **Anhaltendes Lesen** ist der Median über fünf abspielbare Einträge. Die ersten drei Geschwindigkeiten liegen innerhalb der 9,1 % Schwankung, die zwischen Wiederholungsläufen auftrat.
- **Langsame Sekunden** ist das fünfte Perzentil der Lesegeschwindigkeiten pro Sekunde, zusammengefasst über diese Einträge. Zum Vergleich: Ein Stream mit 80 Mb/s braucht etwa 10 MB/s. Ein Puffer kann einen kurzen Einbruch abfangen.

Die getestete zurg-Revision lieferte für ein fehlendes Archivvolumen Nullen. Eine spätere Revision hat das unvollständige Set in einer separaten Prüfung abgelehnt. Die Tabelle behält die ursprünglichen Messungen bei. Die getesteten Builds und einzelnen Läufe finden Sie in den [Rohergebnissen](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14).

## Einen Titel vergleichen, bevor du wechselst {#compare-one-title-before-switching}

Verwende eine Datei, die du abspielen darfst. Behalte deine bestehende Bibliothek bei. Verwende für beide Tests dasselbe Newskonto, dieselbe Verbindungsgrenze, dieselbe Datei, denselben Player, dieselbe Qualität und dieselben Untertitel-Einstellungen. Starte immer nur einen Server, damit sie sich nicht um Verbindungen streiten.

1. Miss den Import separat. Miss dann die Zeit vom Drücken auf Play bis zum ersten sichtbaren Bild.
2. Springe zu einem noch nicht gesehenen Abschnitt. Miss, wie lange es dauert, bis wieder Video zu sehen ist.
3. Spiele einen anspruchsvollen Abschnitt mehrere Minuten lang ab. Notiere jede Pufferung und ob Plex transkodiert.
4. Wiederhole das mit einer zweiten Datei. Notiere einen fehlgeschlagenen Import oder ein fehlendes Segment auch dann, wenn die nächste Datei funktioniert.

Wenn das Problem nur bei einer Untertitelspur oder nur beim Transkodieren auftritt, prüfe zuerst die Einstellungen von Player und Server, bevor du den Usenet-Reader änderst. Die Tabelle misst nur den Reader.
