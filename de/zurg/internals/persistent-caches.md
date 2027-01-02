# Persistente Lese-Caches {#persistent-read-caches}

Importierte NZBs sowie Einträge von Real-Debrid, AllDebrid und TorBox behalten ihren Bibliothekszustand in `data/*.zurgtorrent`. Diese Dateien beschreiben die Bibliothek. Vorbereitungs- und Byte-Caches zum Lesen liegen direkt daneben, sodass das Ändern oder Entfernen eines abgeleiteten Caches die Bibliothek nicht neu schreibt und keine Tags, Namen oder Kontozuordnungen verloren gehen.

## Was einen Neustart übersteht {#what-survives-a-restart}

| Cache | Speicherort | Vermiedene Arbeit |
| --- | --- | --- |
| NZB-Dokument-Manifeste | `data/nzb-manifests/` | Erneutes Parsen unveränderter XML-Dateien für Namen, Größen, Wiederherstellungsklassifizierung, Passwörter und Segmentanzahl |
| NZB-Artikelindizes | `data/nzb-index/` | Wiederaufbau der Artikelreferenzen; wird von den Modi `mmap` und `resident` genutzt |
| Dekodierte Usenet-Artikel | `data/bytecache/articles/` | Erneutes Abrufen und yEnc-Dekodieren eines bereits gelesenen Artikels |
| Archiv-Layouts | `data/archive-layouts/` | Erneutes Lesen der Archiv-Header, um Volume-Bereiche, verschachtelte Einträge und gelernte ZIP-Offsets neu aufzubauen |
| Dekomprimierte Archivblöcke | `data/bytecache/decoded/` | Erneutes Dekodieren, um beibehaltene Byte-Bereiche nach einem Neustart oder einem Rückwärtssprung zu erreichen |
| Provider-Status | `data/provider-cache/` | Wiederaufbau eines unveränderten RD-Download-Fensters oder Abruf einer frischen TorBox-Regionstabelle |
| Liefer-Links | `data/linkcache/` | Erneutes Auflösen einer noch gültigen URL |

Archiv-Layouts unterstützen gespeicherte und komprimierte RAR/ZIP-Einträge, verschachtelte Quellen,
verschlüsselte Bereiche und unterstützte geteilte Archive. Sie enthalten Quellreferenzen und
Offsets, keine aktiven HTTP-Reader. Aktuelle Provider-URLs werden beim Wiederherstellen angehängt.
Unvollständige Layouts mit fehlenden Volumes werden aus der Quelle neu aufgebaut. Gelernte ZIP-Payload-Offsets
werden nach dem ersten Lesen gespeichert, ohne bei einer Verzeichnisauflistung für jeden Eintrag
sofort einen Header abzurufen.

NZB-Manifeste werden anhand der Größe der Quelldatei, der Änderungszeit in Nanosekunden und der Parser-Version
geprüft, außerdem anhand eines Hashes dessen, was die NZB enthält. Bei jedem Start werden dafür die ersten und
letzten 16 KiB jeder NZB gelesen, und zwar vollständig für jede, die sich seitdem auf irgendeine Weise geändert hat
(z. B. ihr Modus). Was eine ältere Version gespeichert hat, besitzt keinen Hash. Beim ersten Start wird jede NZB
einmal geparst und verglichen: Das Gespeicherte bleibt erhalten und erhält einen Hash,
es sei denn, die dortigen Message-IDs zeigen, dass es sich um eine andere NZB mit gleicher Größe und Zeit handelt.
`mmap` stellt die Metadaten sofort wieder her und mappt den Artikelindex bei Bedarf. `resident` lädt diesen Index
in den Heap-Speicher. `reparse` stellt die Metadaten sofort wieder her, parst aber weiterhin die XML, wenn
Artikelreferenzen benötigt werden. Bestehende Bibliotheken erstellen Manifeste während ihres ersten Scans mit dieser
Version; die Zeitersparnis beim Start gilt ab dem nächsten Scan und den nächsten Neustarts.

Gleichzeitige Anfragen von AllDebrid und TorBox für denselbe nicht gecachte Konto/Datei-Paar teilen sich nun eine
einzige Auflösung. Das Abbrechen eines Aufrufers bricht die Auflösung eines anderen Aufrufers nicht ab. RD behält
seine bestehende Zusammenführung bei. TorBox verwendet bekannte Katalognamen und Größen beim Auflösen einer Datei,
statt diese Details erneut abzurufen.

Provider-Detaildatensätze in `data/info/` werden nach dem ersten JSON-Dekodieren pro Prozess zwischengespeichert. Bei
jeder Wiederverwendung werden Dateiidentität, Größe und Änderungszeit geprüft, und es wird eine unabhängige Kopie
zurückgegeben. Bibliotheks- und Detaildateien werden atomar ersetzt.

## Speicherbudgets {#storage-budgets}

Diese optionalen Einstellungen auf oberster Ebene werden in MiB gemessen und greifen erst nach einem Neustart:

```yaml
nzb_article_disk_cache_mb: 512
archive_decoded_disk_cache_mb: 512
```

Jeder Cache ist standardmäßig auf 512 MiB für die gesamte Instanz eingestellt. Null deaktiviert den jeweiligen Cache, negative Werte werden wie null behandelt. Die Budgets zählen die Datensatzbytes inklusive Prüfsummen und nicht den Overhead der Dateisystem-Allokation. Die ältesten ungenutzten Datensätze fliegen raus, sobald neue Datensätze ankommen. Wenn du ein Budget verkleinerst, wird der bestehende Cache beim Start gekürzt. Schaltest du einen Cache aus, bleiben vorhandene Dateien erhalten, du kannst sie also selbst löschen.

Der Artikel-Cache ergänzt den bestehenden RAM-Cache. Der Archiv-Cache hält 64 KiB große dekodierte Blöcke vor und ergänzt das 64 MiB große gleitende RAM-Fenster jedes Decoders. Keiner der beiden Caches lädt die Bibliothek im Voraus herunter. Ein Lesezugriff außerhalb der gespeicherten dekodierten Blöcke muss trotzdem vom Anfang eines komprimierten Eintrags aus dekodiert werden. Rclones VFS-Cache ist davon getrennt und liefert weiterhin vollständig gecachte Bereiche aus, ohne diese Pfade zu nutzen. Diese Caches helfen auch bei direkten HTTP/WebDAV-Zugriffen.

Ein komprimierter Eintrag kann nur vom Anfang aus dekodiert werden. Ein Lesezugriff weit hinten in einem Eintrag bedeutet also, dass zuerst das ganze Archiv geladen wird. zurg hält so einen Zugriff 20 Sekunden lang offen und antwortet danach mit `503`, statt den Client ohne Antwort zu lassen. Was der Decoder bis dahin erreicht hat, bleibt erhalten. Ein Player, der einen Vorwärts-Seek wiederholt, kommt dadurch jedes Mal ein Stück weiter. Ein Zugriff nahe dem Ende eines Eintrags, der abgelehnt wird, startet außerdem eine einzige Hintergrund-Dekodierung dieses Eintrags, immer einen Eintrag nach dem anderen. Dabei werden die letzten 8 MiB des Eintrags in `data/bytecache/decoded-tails/` gespeichert. Danach wird das Dateiende sofort gelesen, was ein Medienserver braucht, wenn er eine Datei analysiert. Dieser Speicher bekommt zusätzlich noch einmal ein Budget in derselben Höhe wie `archive_decoded_disk_cache_mb` und wird zusammen mit diesem abgeschaltet.

Abgeleitete Metadaten wachsen mit der Bibliothek und zählen nicht zu diesen Bytebudgets. NZB-Scans entfernen Manifeste und Artikelindizes für gelöschte Dokumente. Veraltete Revisionen des Archiv-Layouts können bei gestoppter Instanz entfernt werden. Sie sind wegwerfbar und werden bei Bedarf neu erstellt.

## Validierung und Wiederherstellung {#validation-and-recovery}

Neue Metadaten-Einträge und Byte-Blobs tragen Prüfsummen. Beschädigte Einträge und fehlgeschlagene Cache-Schreibvorgänge greifen auf die Quelle zurück. Artikel-Einträge gelangen erst dann in den Disk-Cache, wenn ein Abruf vollständig erfolgreich war, und werden erst geschrieben, nachdem der Artikel an den Lesevorgang übergeben wurde, der ihn geholt hat. Ein Lesevorgang wartet deshalb nie auf den Cache. Bei einem Ansturm warten die Schreibvorgänge aufeinander, nicht die Lesevorgänge auf sie. Nur wenn die wartenden Einträge mehr als 64 MB Speicher belegen würden, weil die Festplatte langsamer ist als der News-Server, werden weitere Einträge verworfen. Ein verworfener Eintrag wird beim nächsten Bedarf erneut abgerufen. Die Artikel-Identität umfasst die NZB-Revision, die Server-Konfiguration, Datei und Segment. Die Archiv-Identität umfasst die aktuellen Quellreferenzen, Größen, die Konto-Konfiguration, das Passwort und die Formatversion. Ein Austausch der NZB-Quelle macht außerdem Archiv-Layouts und dekodierte Bytes ungültig.

Der lokale Quell-Fingerabdruck geht davon aus, dass sich bei einem Austausch Größe oder Änderungszeit ändern. Bewusst wird nicht bei jedem Start das gesamte XML gehasht. Soll bei einem Austausch beides erhalten bleiben, müssen die zugehörigen abgeleiteten Caches entfernt werden.

RD-Snapshots werden nur akzeptiert, wenn sie zum selben Token und zum selben konfigurierten Download-Limit gehören, nicht älter als eine Stunde sind und ein Live-Test den neuesten Eintrag und die Gesamtanzahl bestätigt. Ändert sich die Liste, wird eine vollständige Abstimmung ausgelöst. Die Regionstabellen von TorBox behalten ihre bestehende Gültigkeitsdauer von sechs Stunden. Die Gültigkeitsdauer von Delivery-URLs und die Behandlung von Provider-Fehlern bleiben unverändert: Ein warmes Layout öffnet seine Nutzdaten, bevor es HTTP-Erfolg meldet, sodass eine widerrufene URL den normalen Weg der Neuauflösung und des Wiederholens nimmt.

Änderungen an Delivery-Links lösen nach etwa einer Sekunde einen zusammengefassten Schreibvorgang auf die Festplatte aus. Der Wiederholungsversuch nach fünf Minuten und der Flush beim Herunterfahren bleiben bestehen. Durch das atomare Ersetzen sehen Leser keine teilweise geschriebenen Einträge; das ist jedoch keine fsync-Garantie gegen einen Stromausfall. Neue Cache-Dateien erhalten unter Unix den Modus `0600`, weil Links und verschlüsselte Archiv-Layouts Zugangsdaten oder abgeleitete Schlüssel enthalten können. Unter Windows werden anstelle von Unix-Berechtigungsbits die ACLs des übergeordneten Verzeichnisses verwendet.

## Backups mit warmen Caches {#backups-with-warm-caches}

Das Standard-Backup speichert weiterhin den maßgeblichen Zustand. Um auch die abgeleiteten Caches und den instanzlokalen rclone-VFS-Cache mitzunehmen:

```sh
./zurg backup --include-caches --out warm.zurgbackup
```

Das kann deutlich größer sein als ein Standard-Backup. Es enthält die oben aufgelisteten Wurzelverzeichnisse, die NZB-Namens-, Größen- und PAR2-Caches sowie den Status der Netzwerktests. Logs und Plex-Datenbank-Snapshots bleiben ausgeschlossen. Rclone-Caches außerhalb von `data/rclone-cache/` sind nicht enthalten. Stoppe die Instanz, wenn ein konsistenter Snapshot der aktiven Caches wichtig ist.

Stell das Backup wieder her, während die Instanz gestoppt ist, mit `./zurg restore-backup warm.zurgbackup`.
Backups behalten die Quell-Zeitstempel in Nanosekunden, damit unveränderte NZBs ihre Indizes und Manifeste behalten können. Wiederhergestellte Caches durchlaufen trotzdem die normalen Prüfungen zur Validierung und zum Ablauf. Backups enthalten die Tokens und zwischengespeicherten Zugangsdaten aus der Config.

## Reproduzierbare Prüfungen {#reproducible-checks}

`BenchmarkParsedDocumentStartup` vergleicht das XML-Parsing mit jedem Manifest-Wiederherstellungsmodus, bei 60 Dateien und 30.000 Segmenten. `BenchmarkDetailJSONRefresh` vergleicht den JSON-Lesepfad mit gememoiztem Zugriff für einen Datensatz mit 1.000 Dateien. Beide sind lokale Benchmarks auf einem warmen Dateisystem, keine End-to-End-Messungen des Starts in der Produktion.

Gemessen auf einem Apple M3 Pro mit drei Läufen à 500 ms am 2026-09-05 (Median pro Operation):

| Operation | Zeit | Allokierte Bytes |
| --- | ---: | ---: |
| NZB-XML parsen | 43.49 ms | 20.27 MB |
| Metadaten im `mmap`-Modus wiederherstellen | 0.224 ms | 59 KB |
| Metadaten und residenten Artikelindex wiederherstellen | 0.577 ms | 1.79 MB |
| Metadaten im `reparse`-Modus wiederherstellen | 0.199 ms | 59 KB |
| Provider-Detaildatensatz lesen/dekodieren | 0.538 ms | 784 KB |
| Detaildatensatz mit stat-Check und Kopie wiederverwenden | 0.0084 ms | 59 KB |

Der Detail-Decode-Fall leert den neuen Memo-Cache vor jedem Aufruf und enthält daher auch die Kosten für das Befüllen. Diese Werte vergleichen die beiden aktuellen Zugriffspfade. Sie schätzen keine Netzwerklatenz und rechnen keine Startzeit für die ganze Bibliothek hoch.

Die Regressionstests decken Neustart-Wiederverwendung, Korruption, Quelländerungen, Kontotrennung, gleichzeitige Auflösung, Byte-Identität am Anfang, in der Mitte und am Ende, Rückwärts-Seeks über das RAM-Fenster hinaus und den Widerruf von URLs nach der Wiederherstellung des Layouts ab.

```sh
go test ./...
go test -race ./internal/debrid ./internal/nzb ./internal/rarstream ./internal/universal ./pkg/cachefile ./pkg/diskcache
go test ./internal/nzb ./internal/torrent -run '^$' -bench 'Benchmark(ParsedDocumentStartup|DetailJSONRefresh)$' -benchmem
make integration-test
```

Das Integrationsziel braucht seine dokumentierten Live-Testkonten und Host-Abhängigkeiten. Ein übersprungenes Integrationsskript verifiziert keine Cache-Änderung.
