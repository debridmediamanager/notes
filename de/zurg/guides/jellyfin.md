# Jellyfin-Funktionen & Möglichkeiten {#jellyfin-features--capabilities}

Für eine Usenet-Bibliothek: [Wähle zwischen dem NZB-Plugin und einem eingebundenen Ordner](usenet-jellyfin.md).

## Scan-Einstellungen für ein zurg-Mount {#scan-settings-for-a-zurg-mount}

Öffne für jede Bibliothek, die von zurg gespeist wird, **Dashboard → Libraries → Manage library**. Diese Einstellungen steuern, wie oft Jellyfin Medien im Hintergrund einliest. Die Extraktion von Bildern und die Intro-Analyse können Videos von deinem Anbieter lesen, auch wenn gerade niemand zuschaut.

Führe den [Scan-Bericht](library-scan-report.md) aus, um diese Einstellungen und Aufgabenpläne auf deinem Server zu sehen.

| Einstellung | Was du für einen zurg-Mount einstellen solltest |
|---|---|
| **Enable trickplay image extraction** | Schalte sie aus, um das Erzeugen von Spulvorschauen zu vermeiden. Wenn du Vorschauen willst, lass die Extraktion aktiviert, schalte **Extract trickplay images during the library scan** aus und führe **Generate Trickplay Images** in einem ruhigen Zeitfenster aus. |
| **Enable chapter image extraction** | Schalte sie aus, um das Erzeugen von Kapitelminiaturen zu vermeiden. Wenn du Miniaturen willst, schalte **Extract chapter images during the library scan** aus und plane **Extract Chapter Images** separat. |
| **Enable real time monitoring** | Schalte sie für einen rclone-Mount aus. Ein verbundenes zurg kann Jellyfin mitteilen, welche Pfade sich geändert haben. |
| **Intro Skipper**, falls installiert | Prüfe **Detect and Analyze Media Segments** unter **Dashboard → Scheduled Tasks**. Gib der Intro- und Abspann-Analyse ein eigenes ruhiges Zeitfenster, wenn du sie nutzt. |
| **Scan Media Library** unter **Dashboard → Scheduled Tasks** | Behalte einen periodischen Scan als Absicherung für Änderungen, die Jellyfin verpasst hat. Wähle für diese serverweite Aufgabe eine ruhige Uhrzeit. |

Die vollständigen Optionen findest du in Jellyfins [Einstellungen für Kapitelbilder](https://jellyfin.org/docs/general/server/metadata/chapter-images/), den [Hinweisen zur Echtzeitüberwachung](https://jellyfin.org/docs/general/administration/troubleshooting/#real-time-monitoring) und dem [Leitfaden zu geplanten Aufgaben](https://jellyfin.org/docs/general/server/tasks/). Der [Einrichtungsleitfaden für Intro Skipper](https://github.com/intro-skipper/intro-skipper/wiki/Installation) beschreibt die Analyseaufgabe dieses Plugins.

## Konfiguration & Speicher {#configuration--storage}
- Konfigurationsschlüssel ([`config.md`](../reference/config.md), `config.example.yml`): `jellyfin_server_url` (string, Standard `""`), `jellyfin_token` (string, Standard `""`). Beide sind in `config.example.yml` auskommentiert und fehlen in `config.simple.yml`. `mount_path` muss gesetzt sein, sonst ist das Scannen der Medien (inklusive Jellyfin) deaktiviert (`pkg/scan/scanner.go`).
- Die Werte werden über das Dashboard in `config.yml` gespeichert (`updateConfigFileAtomic`). Es gibt keine separate Jellyfin-Datei. Die Felder und ihre `Get`/`Set`-Hilfsfunktionen liegen in `zurgConfig` in `internal/config/config.go`. `ZurgConfigV1` (`internal/config/filters.go`) bettet diese Struktur inline ein.

## Authentifizierung & Serverprüfung (QuickConnect) {#authentication--server-validation-quickconnect}
- Dashboard-QuickConnect-Ablauf:
  - `/jellyfin/check-server` prüft mit `System/Info/Public`, ob der Server erreichbar ist, und meldet Version/Name sowie ob QuickConnect verfügbar ist (`HandleJellyfinCheckServer`, `pkg/jellyfin/auth.go:CheckServerReachable/CheckQuickConnectEnabled`).
  - `/jellyfin/auth` startet QuickConnect (`InitiateQuickConnect`), legt eine an das Cookie gebundene Auth-Session an (`pkg/jellyfin/auth_session.go`) und startet das Polling im Hintergrund.
  - `/jellyfin/auth/status` gibt den Abschluss- bzw. Fehlerstatus zurück, während `/QuickConnect/Connect` + `/Users/AuthenticateWithQuickConnect` abgefragt werden (`PollForQuickConnectAuth`, 60 Versuche im Abstand von 5s, danach Timeout).
  - `/jellyfin/server` speichert Server-URL und Token in der Config, initialisiert den Jellyfin-Client neu und antwortet mit Erfolg oder Warnung, falls die Neuinitialisierung fehlgeschlagen ist (`HandleJellyfinServerSelect`).
  - `/jellyfin/logout` leert die Config, initialisiert den Scanner ohne Jellyfin neu und verwirft den zwischengespeicherten Dashboard-Status (`JellyfinStatusFetcher.ClearCache`).
- Der Auth-Session-Manager verfolgt QuickConnect-Sessions, speichert Secret, Code, Token und Benutzerinfos, räumt nach 10 Minuten auf (geprüft alle 5 Minuten) und stellt thread-sichere Getter bereit (`pkg/jellyfin/auth_session.go`; globale Instanz in `auth_global.go`).
- Die QuickConnect-Helfer in `pkg/jellyfin/auth.go` senden den Standard-Header `Authorization: MediaBrowser …` und laufen mit deaktivierter TLS-Prüfung, damit selbstsignierte Zertifikate funktionieren (`newHTTPClient`). Der Scan-Client macht das nicht: `mediabrowser.NewCore` baut einen einfachen `http.Client` mit 30s-Timeout (`pkg/mediabrowser/core.go`). Ein Server hinter einem selbstsignierten Zertifikat lässt sich also problemlos koppeln und validieren, aber seine Bibliotheks- und Refresh-Aufrufe schlagen wegen TLS fehl.
- Der Token-Validierungs-Endpunkt `/System/Info` wird genutzt, um die Zugangsdaten vor dem Speichern zu bestätigen (`ValidateToken`).

## Jellyfin-Client-Funktionen (`pkg/jellyfin/client.go`) {#jellyfin-client-capabilities-pkgjellyfinclientgo}
- `Client` ist eine dünne Hülle um den eingebetteten `mediabrowser.Core` (`pkg/mediabrowser/core.go`), den sich `pkg/emby` teilt, weil beide Server auf derselben Codebasis aufbauen. Die einzige eigene Methode ist `GetSections`. Scannen (`ProcessJob`), Aktivitäten, Serverstatus, Lebenszyklus, Warteschlange, Auth-Header und die Erkennung hängender Tasks kommen alle aus dem Core.
- Auth: Jellyfin-Aufrufe schicken den üblichen `Authorization: MediaBrowser … Token="<token>"`-Header. Embys Client schickt stattdessen `X-Emby-Token`.
- Lebenszyklus: `NewClientWithLogger` baut den Core. Dabei werden abschließende Schrägstriche entfernt, und es wird gewarnt und nil zurückgegeben, wenn die URL *oder* das Token leer ist. Danach startet `StartWorker` den dynamischen Scan-Worker, außer `GO_TEST_MODE=1` ist gesetzt. `Close` fährt Worker und Warteschlange herunter.
- Scan-Warteschlange: dynamische Job-Warteschlange + `common.DefaultWorkerConfig`. `GetJobQueueSize` ist das, was das Dashboard ausliest (über `MediaScanner.GetQueueSizes`). `GetJobQueue` ist ein Kompatibilitäts-Stub. Er gibt ein Slice leerer Jobs zurück, das so groß ist wie die Warteschlange.
- Last- und Hänger-Erkennung: `CheckServerLoad` fragt `/ScheduledTasks` ab und beobachtet laufende Tasks, deren Name "scan" enthält. Es zählt die Hänger pro Task und meldet busy, wenn Scans aktiv sind. `IsJobStuck` markiert Tasks, die die Hänger-Schwelle überschreiten.
- Aktivitätsverfolgung: `GetRunningTasks` gibt detaillierte `TaskActivity`-Structs zurück. Sie enthalten ID, Name, State, Progress (aus `CurrentProgressPercentage`), Description und den Hänger-Status für die Dashboard-Anzeige.
- Serverstatus: `GetServerStatus` fragt `/Sessions` ab. So zählt es aktive Streaming-Sitzungen, Transkodierungen (nicht-direkte Video-/Audio-Streams) und die Bandbreitennutzung für die Dashboard-Anzeige.
- Bibliothekssuche: `GetSections` ruft `/Library/VirtualFolders` auf und gibt Sections mit ID, Title, Paths (jeder Ordner der Bibliothek) und Type zurück. Jede Section wird um eine Anzahl Einträge ergänzt, über `Items?ParentId=<id>&Recursive=true&Limit=0`.
- Aktualisieren: `ProcessJob` meldet jeden geänderten Pfad eines Jobs in einem einzigen `POST /Library/Media/Updated`. Dabei steht jeder Pfad im Body genau so, wie der Server ihn auf seinem eigenen Dateisystem sieht. Ein Job ohne Pfad aktualisiert die ganze Bibliothek über `POST /Items/{id}/Refresh`. Bei 503 gibt er `ServerBusyError` zurück, bei 404 einen Fehler mit der Meldung "library may have been deleted", und bei jedem anderen 4xx/5xx den Response-Body. `RefreshSection` reiht Jobs in die Warteschlange ein.
- Helfer: `FindSectionNormalized` sucht über den Pfad-Präfix (der erste Treffer gewinnt). Es gibt den Pfad zurück, dessen Präfix auf die Schreibweise des Bibliotheksorts umgeschrieben wurde. Der Präfix-Vergleich ist auf macOS und Windows nicht case-sensitiv, sonst exakt (`pkg/common/pathutil.go`).

## Media-Scanner-Integration (`pkg/scan/scanner.go`) {#media-scanner-integration-pkgscanscannergo}
- Initialisiert den Jellyfin-Client, wenn `mount_path`, Server-URL und Token vorhanden sind. Erfolg wird protokolliert, bei Fehlern bleibt der Client auf nil. Es gibt keine Wiederholungsschleife (anders als bei Plex), aber eine manuelle Neuinitialisierung wird unterstützt.
- `TriggerScan` sendet den Scan zusammen mit den anderen Servern auch an Jellyfin. `triggerJellyfinScan` ermittelt die Bibliotheken über `FindSectionNormalized` mit Pfaden, denen `mount_path` vorangestellt ist, und schickt die geänderten Pfade jeder Bibliothek in einer einzigen Anfrage (Plex bekommt pro Anfrage nur einen Pfad).
- `GetQueueSizes` gibt die Warteschlangenlängen von Plex, Jellyfin und Emby gemeinsam zurück. Für einen Server, der nicht verbunden ist, wird -1 verwendet.
- `ReinitializeJellyfinClient` schließt einen bestehenden Client und baut ihn mit der aktuellen Konfiguration neu auf. Das passiert nach der Dashboard-Authentifizierung und beim Logout.

## Dashboard & Routen {#dashboard--routes}
- Router stellt die Jellyfin-Endpunkte bereit: `/jellyfin/check-server`, `/jellyfin/auth`, `/jellyfin/auth/status`, `/jellyfin/server`, `/jellyfin/logout`, `/jellyfin/scan/{sectionID}`, `/jellyfin/scan-all` (`internal/handlers/router.go`).
- Das Dashboard-Modal (templates/scripts) steuert QuickConnect, zeigt Status und Fehler an und speichert bzw. entfernt Zugangsdaten. Warteschlangengröße, Bibliothekskarten mit Scan-Buttons und Server-Aktivitäten erscheinen in `dashboard.tmpl`.
- `JellyfinStatusFetcher` (`internal/handlers/dashboard/mediabrowser_status.go`) füllt das Dashboard-JSON aus einem Hintergrund-Cache, statt die Seite zu blockieren. Er prüft den Token, markiert die Erreichbarkeit, befüllt die Bibliotheksliste (ID/Name/Paths/Type/ItemCount) und sammelt laufende Task-Aktivitäten sowie die Zähler für Sessions, Transcodes und Bandbreite. Aktivitäten und Sessions werden alle 30 s aktualisiert, der vollständige Abruf inklusive Bibliotheken alle 5 Minuten. `response.go` liefert die gecachte Kopie aus (`JellyfinServerInfo`, `jellyfin_queue_size`).
- Die Scan-Endpunkte für Bibliotheken (`HandleJellyfinScan`, `HandleJellyfinScanAll`) stoßen einen Refresh der gesamten Bibliothek ohne Pfadangabe an, und zwar für einzelne oder alle Bibliotheksbereiche, so wie es die Plex-Gegenstücke tun. Ist kein Jellyfin-Client konfiguriert, antworten sie mit 503 (`internal/handlers/dashboard/dashboard.go`).
- `jellyfin_server_url` und `jellyfin_token` sind auch über die generischen Config-Update-Handler schreibbar. Du kannst sie also setzen, ohne das QuickConnect-Modal zu nutzen (`handlers["jellyfin_server_url"]`/`["jellyfin_token"]` in `dashboard.go`; `updateJellyfinServerURL` in `scripts.tmpl`).

## Bibliotheks-Nebeneffekte & Aktualisierung {#library-side-effects--refresh}
- Alle Bibliotheks-Nebeneffekte (Änderungen an Verzeichniszuweisungen, STRM-Sync, Reparaturen) rufen `MediaScanner.TriggerScan` auf, das Jellyfin-Aktualisierungen einschließt, wenn der Client verbunden ist (`internal/torrent/hooks.go:TriggerLibrarySideEffects` → `pkg/scan/scanner.go`).
- Derselbe Aufruf vergisst zuerst die betroffenen rclone-VFS-dircache-Einträge, damit der Scan von Jellyfin die Änderung sieht und nicht eine Auflistung, die seit Stunden im Cache liegt.
- STRM-Sync und `on_library_update`-Hooks laufen zusammen mit dem Scan-Auslöser (der Hook wird um 500 ms verzögert und dedupliziert); Jellyfin erhält in den Aktualisierungsjobs Bibliothekspfade mit mount_path-Präfix.

## Verschiedenes {#miscellaneous}
Emby ist eine eigene Integration mit eigenen Config-Keys (`emby_server_url`, `emby_token`) und demselben gemeinsamen Kern, aber ohne QuickConnect. Du meldest dich mit einem API-Key an oder wählst einen Benutzer aus und gibst dessen Passwort ein (`/emby/users`, `/emby/auth`). Die Dashboard-Karte zeigt die Bibliotheken mit Scan-Buttons (`/emby/scan/{sectionID}`, `/emby/scan-all`) sowie Aktivitäten und Sitzungen, so wie bei Jellyfin (`EmbyStatusFetcher`).
- `pkg/jellyfin/windows_path_test.go` prüft, dass ein Windows-Pfad nicht in der Request-URL landet und unverändert im Body ankommt. `find_section_test.go` testet den Präfix-Abgleich.
