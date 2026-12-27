# zurg-Konfigurationsdokumentation {#zurg-configuration-documentation}

Diese Dokumentation beschreibt alle verfügbaren Konfigurationsoptionen für zurg. Trage diese Optionen in deiner `config.yml`-Datei ein.

> **Tipp:** Die meisten Einstellungen kannst du über das **Dashboard** unter `http://localhost:9999/config/` vornehmen. Die Weboberfläche ist einfacher, um Einstellungen anzuzeigen und zu ändern, ohne die Konfigurationsdatei direkt zu bearbeiten.

## Migration von einer Konfiguration vor `providers` {#migrating-from-a-pre-providers-config}

Wenn deine Konfiguration vor der Unterstützung für mehrere Accounts geschrieben wurde, startet sie trotzdem. Die Schlüssel `token:`, `download_tokens:` und `strm_link_token:` auf oberster Ebene werden so gelesen, wie sie nur gemeint sein konnten: als ein einziger Real-Debrid-Account. Beim Start erscheint dann eine Warnung, dass sie veraltet sind. Sie in einen `providers`-Eintrag zu verschieben ist die einzige Änderung, die deine Konfigurationsdatei braucht, und zwar wann immer du dazu kommst. Kein anderer Schlüssel wurde umbenannt, anders typisiert oder entfernt.

Es ist aber nicht die einzige Änderung. Ein paar Direktiven behalten ihren Namen und ihren Wert, entscheiden aber etwas anderes als früher, weil sich der Code, der sie liest, verschoben hat. Diese sind unten unter [Was sich beim Upgrade sonst noch ändert](#what-else-changes-when-you-upgrade) gesammelt. Ein Blick lohnt sich, wenn du nach Archiven, Tags oder dem Zeitpunkt filterst, zu dem ein Release hinzugefügt wurde.

### Die eine Änderung, die du vornehmen musst {#the-one-change-to-make}

Ein einzelnes Real-Debrid-Konto bestand früher aus drei Schlüsseln auf oberster Ebene. Alle drei stehen jetzt in einem einzigen `providers`-Eintrag.

Vorher:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

Nachher:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

Lösch die alten Schlüssel, sobald sie verschoben sind. Bleiben sie neben einem `providers`-Block stehen, der Real-Debrid bereits konfiguriert, werden sie ignoriert, und beim Start erscheint eine Warnung. So können die beiden nie stillschweigend widersprüchlich sein, welcher Token gerade aktiv ist. An deiner Datei musst du sonst nichts ändern. Alle anderen Schlüssel behalten ihren Namen und ihre Bedeutung, und eine Konfiguration, deren einziger Zugang `token:` war, braucht nur diese Änderung.

Du musst das nicht machen. Eine nicht migrierte Konfiguration startet trotzdem: Die drei Schlüssel werden als ein Real-Debrid-Konto namens `realdebrid` gelesen, und beim Start wird angezeigt, welche Schlüssel gelesen wurden und was stattdessen geschrieben werden sollte. Sie sind veraltet, aber nicht mehr unterstützt. Neue Kontofunktionen sind nur über einen `providers`-Eintrag erreichbar.

Die Umgebungsvariablen `TOKEN` / `RD_TOKEN` funktionieren weiterhin und erstellen beim ersten Start weiterhin automatisch eine Konfiguration.

### Was dadurch möglich wird, das du vielleicht willst {#what-became-possible-that-you-may-want}

Nichts davon ist nötig. Das hat dir der `providers`-Block gebracht:

| Jetzt verfügbar | Wo |
|---|---|
| TorBox-, AllDebrid- und Usenet-Backends, zusätzlich zu Real-Debrid oder anstelle davon | [Konten](#accounts) |
| Mehrere Konten desselben Dienstes, unterschieden über `name` | [Konten](#accounts) |
| `disabled: true`, um ein Konto zu pausieren, ohne seine Zugangsdaten zu löschen | [Konten](#accounts) |
| `watchlist: true`, um festzulegen, auf welchem Konto neue Torrent-Hinzufügungen zuerst versucht werden | [Konten](#accounts) |
| `provider:` / `not_provider:`-Verzeichnisfilter und Verzeichnisse pro Konto | [Verzeichnisse](#7-directories--filters) |
| `rd_cdn_host_preference` und `tb_cdn_host_preference` für die CDN-Auswahl pro Dienst | [CDN- & Host-Auswahl](#cdn--host-selection) |

Zwei kleinere Änderungen, die du kennen solltest:

- `cdn_host_preference` funktioniert weiterhin und bezieht sich immer noch auf Real-Debrid. Es ist jetzt ein Alias für `rd_cdn_host_preference`, und dieser hat Vorrang, wenn beide gesetzt sind.
- Plex-Zugangsdaten aus dem Auth-Flow des Dashboards werden als `plex_server_url` und `plex_token` zurück in `config.yml` geschrieben. Früher lagen sie in `data/plex.json`.

### Manuell oder über das Dashboard migrieren {#migrating-by-hand-vs-by-dashboard}

Das Dashboard kann das für dich erledigen. Eine nicht migrierte Konfiguration wird geladen, daher ist der Providers-Editor erreichbar. Dort wird das Real-Debrid-Konto aufgelistet, als dessen Konto deine Schlüssel auf oberster Ebene gelesen wurden. Sobald du ein Konto speicherst, werden diese Schlüssel in den `providers`-Block auf der Festplatte verschoben. Die Datei von Hand zu bearbeiten und neu zu starten bewirkt dasselbe. Das ist außerdem die einzige Option, wenn die Konfiguration gar nicht geladen wird.

Eine Sache akzeptiert das Dashboard nicht mehr: `POST /config` hat früher `token`, `download_tokens` und `strm_link_token` als Schlüssel auf oberster Ebene angenommen. Jetzt antwortet es mit `400 Unknown config option`. Zugangsdaten werden stattdessen pro Konto bearbeitet. Alles, was diese drei Schlüssel per Skript setzt, muss angepasst werden.

### Was sich beim Upgrade sonst noch ändert {#what-else-changes-when-you-upgrade}

Jede Direktive unten behält ihren Namen, ihren Typ und ihren Wert. Geändert hat sich der Code, der sie liest, sodass dieselbe Konfiguration ein anderes Ergebnis liefern kann. Hier muss nichts bearbeitet werden. Das ist nur, was zu erwarten ist, und was du nur ändern solltest, wenn du anderer Meinung bist.

**Jede Bedingung in einem Filtereintrag muss zutreffen.** Sie wurden früher in fester Reihenfolge geprüft, und die erste zutreffende Bedingung hat den Eintrag zugeordnet. `has_episodes` hat den Eintrag allein entschieden. Deshalb hat `has_episodes` zusammen mit `tags_match_any` in einem Eintrag jede Serie einsortiert, unabhängig von ihren Tags. Ein Eintrag, der mehrere Bedingungen kombiniert, braucht jetzt alle davon. Ein Verzeichnis, das sich darauf verlassen hat, dass ein Eintrag bei einer von zwei Bedingungen greift, braucht sie als zwei Einträge oder unter `or:`. Ein Eintrag mit einer `id` wird weiterhin durch diese entschieden, nach `provider` und `not_provider`.

**Filter sehen jetzt in Archive hinein.** `any_file_inside_regex`, `any_file_inside_contains`, `any_file_inside_size_gte`/`_lte`, deren `not_`-Formen, `has_episodes` und `is_music` wurden früher gegen das Archiv selbst ausgewertet, also zum Beispiel gegen einen Eintrag namens `Show.part01.rar` mit der Größe des Volumes. Sobald zurg ein Archiv aufgelistet hat, werden sie gegen seinen Inhalt ausgewertet: die echten Dateinamen, ihre echten Größen und bewusst *nicht* die Größe des Archivs selbst, die alles darin in den Schatten gestellt hat. Ein Staffelpaket, das früher als eine einzige riesige Datei gelesen wurde, trifft jetzt auf `has_episodes` zu. `any_file_inside_regex: /\.mkv$/i` trifft jetzt dort zu, wo es früher gescheitert ist, und `any_file_inside_not_regex` trifft nicht mehr dort zu, wo es früher bestanden hat. Außerdem erreicht ein Release, dessen Dateien alle `.rar`, `.r00` oder `.par2` sind, die Filter überhaupt. Vorher ging es direkt nach `__unplayable__`.

Das greift Release für Release und nicht auf einmal: Es gilt nur für Archive, die zurg bereits aufgelistet hat, und Auflistungen, die ein älterer Parser geschrieben hat, werden verworfen. Ein Release wechselt also beim ersten Öffnen. Falls ein Verzeichnis von dir auf der alten Lesart beruht, formuliere es gegen den Archivnamen mit `regex`/`not_regex`, die weiterhin auf den Release-Namen passen.

**Tag-Filter fangen Releases nicht mehr, die nie geprüft wurden.** Die `zurg_*`-Tags stammen von ffprobe. Wenn sich nichts prüfen ließ, landete jede Stufentabelle auf der untersten Stufe, und das Release bekam trotzdem `zurg_sdr`, `zurg_very_low_video_bitrate`, `zurg_very_low_audio_bitrate` und `zurg_0to20mins_duration` zugewiesen. Diese Werte beschreiben eine Datei, die niemand gemessen hat. Sie werden nicht mehr vergeben. Für einen Filter, der eines dieser vier Tags nennt, ändert sich die Bedeutung bei nicht prüfbaren Releases: `has_tag`, `tags_match_all` und `tags_match_any` fangen sie nicht mehr, und, die Richtung, die du prüfen solltest, `not_has_tag`, `tags_missing_all` und `tags_missing_any` fangen sie **jetzt** ein. Filter, die andere Stufen nennen, bleiben unverändert.

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` lesen für Duplikate einen älteren Zeitstempel.** Ist ein Release mehrfach vorhanden, meldet der Eintrag jetzt die früheste Hinzufügezeit statt der zuerst gesehenen. Eine zweite Kopie eines alten Releases wirkt dadurch nicht mehr wie neu hinzugefügt. Ein Verzeichnis im Stil von `recent` kann deshalb ein Release verlieren, das es vorher behalten hat.

**Der Mount cached Verzeichnislisten für 12 Stunden.** `check_for_changes_every_secs` hat früher rclones `--dir-cache-time` gesetzt, sodass Listen standardmäßig alle 15 Sekunden abliefen. Sie bleiben jetzt 12 Stunden gültig, und zurg verwirft die betroffenen Einträge ausdrücklich, sobald sich die Bibliothek ändert. Das hält Scans des Medienservers warm. Um zurückzugehen, überschreibe es direkt: `rclone_extra_args` setzt sich gegen jedes eingebaute Flag durch, außer gegen die Remote-Control-, Union- und WebDAV-Flags, die es ablehnt:

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**Jedes Konto bekommt ein Verzeichnis `__<account>__`.** Es wird aus dem Block `providers` statt aus `directories` erstellt, enthält alles, was dieses Konto besitzt, ignoriert deine Verzeichnisfilter und bindet Lesezugriffe an dieses Konto. `directories` kann es nicht unterdrücken. Bei mehr als einem Konto wird es im Wurzelverzeichnis des Mounts aufgelistet. Builds vor Nightly 2026.10.24.0551 haben den Ordner eines einzelnen Kontos dort ebenfalls aufgelistet. Ab diesem Nightly wird er aus der Wurzelauflistung des Mounts weggelassen, weil `__all__` dieselbe Bibliothek ist. Direkte HTTP- und WebDAV-Pfade wie `/http/__realdebrid__/` antworten weiterhin. Über den Mount wird `__<name>__` ebenfalls nicht mehr aufgelöst. Richte Bibliotheken oder Skripte, die `__<name>__` verwendet haben, auf `__all__` um.

**Zwei Releases mit demselben Namen sind jetzt zwei Einträge.** Früher wurden sie zusammengeführt, wodurch die Dateien des einen still in die des anderen einflossen. Der Eintrag, der den einfachen Namen nicht behält, bekommt als Suffix sechs Zeichen seines Info-Hashes, etwa `Movie.2024 {a1b2c3}`. Dieser Name mit Suffix ist das, worauf `regex`, `not_regex`, `contains` und `not_contains` zugreifen, sodass ein verankertes Muster ihn verfehlt. Außerdem werden Einträge, die bisher über einen doppelten Basisnamen unterschieden wurden, beim Upgrade einmal umbenannt: von einer vom Konto vergebenen Datei-ID auf ein aus dem Pfad abgeleitetes Tag.

**`.strm`-Dateien ändern ihre Form.** Bei `serve_strm_files` ändern sich Inhalt und gemeldete Größe jeder `.strm`-Datei, die der Mount ausliefert. Die URL verweist jetzt auf den Bibliothekseintrag statt auf den Link eines einzelnen Kontos. Dadurch schaltet sie auf Ausweichquellen um und übersteht Reparaturen. Ein Medienserver sieht jede `.strm` als geändert. Bei `save_strm_files` werden die bereits geschriebenen Dateien beim ersten Start von zurg unter denselben Namen an Ort und Stelle neu geschrieben, und der Medienserver übernimmt die neue URL beim nächsten Scan. Die neue Form wird mit einem Geheimnis unter `data/strm_secret` signiert. Lässt sich das nicht schreiben, protokolliert zurg eine Warnung und startet trotzdem. Die Links funktionieren dann nach dem nächsten Neustart nicht mehr. Das solltest du nicht ignorieren.

**`load_dumped_torrents` lädt kein `dump/` von vor dem Upgrade.** Zwischengespeicherte Torrents tragen jetzt das Konto, aus dem sie stammen, und solche ohne diese Kennzeichnung werden übersprungen. Der Hauptcache importiert beim nächsten Aktualisieren erneut aus dem Konto. `dump/` hat kein Konto dahinter. Es bleibt deshalb leer, und das Log zeigt eine Warnung. Exportiere aus einer laufenden Instanz neu, falls du es brauchst.

**Die Reparatur läuft anders, wenn `restrict_repair_to_cached` und `only_full_torrent_repair` auf false stehen.** Beide Schlüssel bleiben bei `true` unverändert. Im Standard, bei ausgeschalteten Schlüsseln, wurden die Strategien pro Datei und gebündelt durch ein einziges erneutes Hinzufügen ersetzt, das die defekten Dateien benennt. Die Absicht ist dieselbe, die Anfragen an das Konto unterscheiden sich.

**Kleinere Änderungen.** `ignore_renames` bestimmt jetzt auch den Namen der `.zurgtorrent`-Datei auf dem Datenträger, und das migriert sich beim Laden selbst. `retries_until_failed` begrenzt jetzt die Wiederholungen bei der Fair-Usage-Regel von Real-Debrid, die früher endlos wiederholt wurden. `auto_analyze_new_torrents: false` und ein fehlendes `ffprobe_binary` unterdrücken die Bereinigung des Caches nicht mehr, die früher zusammen mit der Analyse übersprungen wurde. Ein Größenfilter, der den ersten Teil eines Archivs ausschließt, blendet jetzt das ganze Archiv aus, statt auf einen späteren Teil zurückzufallen. Die nicht authentifizierten statischen Assets wurden von `/static/css/*` auf `/static/*` erweitert. Keine zuvor geschützte Route ist dadurch öffentlich geworden.

## Windows-Konfiguration {#windows-configuration}

Wenn du zurg unter Windows ausführst, müssen Pfade anders formatiert werden:

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Wichtige Punkte für Windows:**
- Setze alle Pfade in Anführungszeichen
- Für `mount_path`: Verwende einen Laufwerksbuchstaben wie `P:\` (in YAML als `P:\\` geschrieben) oder `P:/`
- Für Pfade zu Programmdateien: Schrägstriche `/` funktionieren und vermeiden Probleme mit dem Escapen
- Stelle sicher, dass bei ausführbaren Dateien die Endung `.exe` im Pfad angegeben ist

## 1. Grundlagen (zuerst einrichten) {#1-essentials-setup-first}

Das sind die unverzichtbaren Einstellungen, damit der Server läuft.

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `zurg` | string | *(erforderlich)* | Kennung der Konfigurationsversion. Muss auf `v1` gesetzt sein; jeder andere Wert (auch wenn der Schlüssel fehlt) lässt das Laden fehlschlagen. |
| `providers` | list | *(erforderlich)* | Deine Debrid- und Usenet-Konten, jeweils ein Eintrag. Siehe unten [Konten](#accounts). Die veralteten Top-Level-Schlüssel `token`, `download_tokens` und `strm_link_token` (vor dem `providers`-Block) werden noch geladen, und zwar als ein einzelnes Real-Debrid-Konto, beim Start erscheint aber eine Warnung. Ein `providers`-Block, der bereits Real-Debrid konfiguriert, hat Vorrang, und der überzählige Schlüssel wird ignoriert. |
| `mount_path` | string | abhängig vom Betriebssystem | Der Dateisystempfad, unter dem dein rclone-Mount liegt. Zurg nutzt diesen Pfad, damit Medienserver (Plex, Jellyfin, Emby) die Dateien finden. Er dient außerdem als Mount-Punkt, wenn `rclone_enabled` auf true steht. Standard ist `/mnt/zurg` (Linux), `/Volumes/Zurg` (macOS) oder `Z:` (Windows). Docker-Nutzer sollten dies auf `/zurg_mnt/zurg` setzen, zusammen mit dem Volume-Mount `/zurg_mnt:/zurg_mnt:rshared` (siehe [docker.md](../setup/docker.md)). Wenn der Medienserver den Mount an einem anderen Pfad sieht, etwa Plex in Docker mit dem Mount unter `/zurg`, während zurg nach `/mnt/zurg` mountet, siehe [Medienserver sieht den Mount an einem anderen Pfad](#media-server-sees-the-mount-at-another-path). |
| `base_url` | string | `""` | Die von außen erreichbare URL deiner zurg-Instanz. Sie wird in die STRM-Dateien eingebettet, damit Medienserver die Inhalte streamen können. Ist sie nicht gesetzt, verwenden `.strm`-Dateien, die über WebDAV ausgeliefert werden, die Adresse, über die der Leser zurg angesprochen hat. Die auf die Festplatte geschriebenen Dateien (`save_strm_files`) verwenden dagegen `localhost`, was von anderen Geräten aus nicht funktioniert. Nutze deine Tailscale-IP, LAN-IP oder eine per Reverse-Proxy erreichbare Domain. Beispiel: `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### Konten {#accounts}

Jeder Eintrag in `providers` ist ein Konto. Beliebig viele können nebeneinander laufen: Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link und Offcloud zusammen, oder mehrere Konten beim selben Dienst.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `type` | string | *(erforderlich)* | Welches Backend das Konto nutzt: `realdebrid`, `torbox`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`, `nzb` oder `torbox_nzb` ([TorBox gehostetes Usenet](../providers/torbox-nzb.md)). |
| `name` | string | Wert von `type` | Unterscheidet dieses Konto von anderen desselben Typs. Es ist der Name, der vom Filter `provider`, vom [Verzeichnis pro Konto](#per-account-directories), von Cache-Pfaden und vom Dashboard verwendet wird. Namen müssen über alle Einträge hinweg eindeutig sein, und `e` ist für das STRM-Link-Routing reserviert. |
| `token` | string | *(erforderlich)* | Der API-Token oder Schlüssel des Kontos. Einen Real-Debrid-Token erhältst du unter http://real-debrid.com/?id=20475782, einen TorBox-Token unter https://torbox.app/settings, einen AllDebrid-Token unter https://alldebrid.com/apikeys?uid=1kk5i. Wird von `nzb` nicht verwendet, da dieser sich stattdessen über `nntp` authentifiziert. Ein Real-Debrid-Token kann auch über die Umgebungsvariable `TOKEN` oder `RD_TOKEN` angegeben werden, damit beim ersten Start automatisch eine Konfiguration erstellt wird. |
| `download_tokens` | list | `[]` | **Real-Debrid und AllDebrid:** Ersatz-API-Tokens für denselben Dienst, die verwendet werden, wenn das Bandbreitenkontingent des aktiven Tokens erschöpft ist. Sie nutzen den Katalog dieses Eintrags, einschließlich eines [lokalen Katalogs](#local-debrid-catalogs), ohne die Torrent-Bibliotheken der zusätzlichen Konten zu importieren. **TorBox:** wird akzeptiert, aber die Rotation ordnet die kontospezifischen Torrent-/Datei-IDs nicht neu zu; verwende für verschiedene Konten separate Provider-Einträge. Wird von NZB nicht verwendet. Premiumize, Debrid-Link und Offcloud benötigen separate Kontoeinträge, weil ihre gespeicherten Datei-IDs zum auflistenden Konto gehören. |
| `strm_link_token` | string | `""` | Ein separater API-Token, der die Lesezugriffe auf den Endpunkt `/strm/` auflöst, damit ein Player beim Öffnen einer `.strm`-Datei nicht den Token verbraucht, über den der Live-Mount streamt. Fällt auf `token` zurück, wenn nicht gesetzt. **Real-Debrid und AllDebrid:** die beiden Backends, die Zugangsdaten rotieren, und daher die beiden, bei denen es sinnvoll ist, den `.strm`-Verkehr an einen eigenen Schlüssel zu binden. Wird bei Einträgen `torbox` und `nzb` akzeptiert, aber nicht verwendet. Premiumize, Debrid-Link und Offcloud akzeptieren hier nur den eigenen `token` des Kontos. |
| `disabled` | bool | `false` | Behält ein Konto in der Konfiguration, ohne es zu laden. Sind alle Einträge deaktiviert, schlägt das Laden fehl. |
| `watchlist` | bool | `false` | Markiert das Konto, das bei neuen Torrent-Hinzufügungen zuerst versucht wird. Dazu gehören die Endpunkte des Download-Clients und die Torznab-Indexer der Acquisition. Höchstens ein Eintrag darf dies setzen, und niemals ein Eintrag `nzb` oder `torbox_nzb`. Ist keiner gesetzt, wird das erste Konto verwendet, das Torrents hinzufügen kann. NZBs der Acquisition gehen an das Usenet-Backend und nie an dieses Konto. Siehe [Watchlist](#watchlist). |
| `add_torrents` | bool | `true` | Ob diesem Konto überhaupt neue Torrents angeboten werden – die, die den Endpunkten des Download-Clients übergeben werden, und die, die die Acquisition von Torznab-Indexern übernimmt. Setze es auf `false` für ein Archivkonto oder eines, dessen Kontingent anderweitig belegt ist: Es liefert und liest weiterhin seine Bibliothek, aber es wird nichts Neues mehr hinzugefügt. **Die Reihenfolge der Liste `providers:` bestimmt die Reihenfolge, in der die Konten versucht werden, die neue Torrents annehmen**, daher werden dieser Schlüssel und diese Reihenfolge zusammen gelesen; ein Konto mit `watchlist: true` wird unabhängig von seiner Position zuerst versucht. `false` lässt sich nicht mit `watchlist: true` im selben Eintrag kombinieren. Bei einem Eintrag `nzb` oder `torbox_nzb` wird der Schlüssel mit einer Warnung beim Start ignoriert, da diese nie Torrents erhalten. Siehe [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). |
| `cached_only` | bool | `false` | **Nur `torbox_nzb`.** Übergibt jede NZB mit `add_only_if_cached` von TorBox, sodass TorBox nur ein Release annimmt, das bereits vorhanden ist. Ein Fehlschlag hinterlässt nichts auf dem Konto, wird als fehlgeschlagen mit Grund aufgelistet und zählt trotzdem als einer der 60 Aufträge pro Stunde. Ist es aus, holt TorBox alles, was ihm übergeben wird. Bei allen anderen Typen wird es mit einer Warnung beim Start ignoriert; Torrent-Grabs verwenden [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). Siehe [TorBox gehostetes Usenet](../providers/torbox-nzb.md). |
| `warm_connections` | int | `1` | Wie viele Verbindungen dieses Konto **zu jedem Host, den es bisher genutzt hat,** geöffnet und per Handshake bereit hält, damit ein Lesezugriff nicht erst eine aufbauen muss. Begrenzt auf 4. `-1` hält keine. Bei einem Eintrag `nzb` wird es ignoriert, da dessen Untergrenze pro Konto gilt und unter [`nntp.warm_connections`](../guides/usenet.md) festgelegt wird. Siehe [Warmverbindungen](#warm-connections). |
| `library` | block | *(keiner)* | Hält den Katalog dieses Kontos in lokalen `.zurgtorrent`-Dateien statt auf dem Konto, oder verschiebt fertige Releases in einen solchen Katalog. Siehe [Lokale Debrid-Kataloge](#local-debrid-catalogs). |
| `nntp` | block | *(erforderlich für `nzb`)* | Zugangsdaten des News-Servers. Erforderlich für den Typ `nzb` und wird von allen anderen Typen ignoriert. |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### Wenn ein Konto seinen Schlüssel ablehnt {#when-an-account-refuses-its-key}

Wenn ein Dienst den Schlüssel eines Kontos ablehnt, werden die anderen Konten weiterhin geladen und ausgeliefert, ohne dieses Konto. Das betrifft ein Real-Debrid-Token, das widerrufen oder falsch eingetippt wurde, einen AllDebrid-Schlüssel, der gelöscht wurde, und ein TorBox-Konto im Gratis-Tarif, das seine Torrents über die API gar nicht auflisten kann (siehe [TorBox-Limits](../providers/torbox-limits.md#account-limits)). zurg protokolliert das einmal als `Account <name> refused zurg (<reason>)`, und die Karte dieses Kontos im Dashboard zeigt `Refused:` mit dem Grund. `/stats` enthält denselben Grund als `user_infos[].refused`.

Die Releases des Kontos bleiben so in der Bibliothek, wie sie waren, können aber nicht abgespielt werden. Es wird nichts gelöscht oder repariert, daher verschwinden die Einträge nicht für den Medienserver. zurg fragt das Konto alle 10 Minuten erneut an. Sobald es antwortet, listet zurg es wieder auf und protokolliert `Account <name> accepts zurg's key again`.

Die Einstellung `download_tokens` bei TorBox bietet nicht die kontenübergreifende Wiedergabe-Ausweichlösung, die RD- und AD-Locked-Links ermöglichen. Ihr Resolver ändert den API-Schlüssel, behält aber die Torrent- und Datei-IDs der bestehenden Quelle bei. Separate TorBox-Provider-Einträge halten die IDs und den Katalog jedes Kontos unabhängig. Für eine lokale Bibliothek legst du die portablen Manifeste im jeweiligen Quellverzeichnis jedes Eintrags ab.

#### TorBox-Seeding {#torbox-seeding}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `tb_seed_torrents` | string | `never` | Ob die Torrents, die zurg zu einem TorBox-Konto hinzufügt, geseedet werden. `never` schaltet das Seeding bei jedem Hinzufügen aus. `auto` überlässt die Entscheidung der Seeding-Einstellung in deinem TorBox-Konto. `always` schaltet das Seeding bei jedem Hinzufügen ein. Gilt für jedes TorBox-Konto in der Konfiguration und wirkt sich auf das nächste Hinzufügen aus, sobald es geändert wird. Jeder andere Wert verhindert, dass zurg startet. |

```yaml
tb_seed_torrents: never
```

Lass es auf `never`, solange du es nicht brauchst. Es ist für private Tracker gedacht, die dein Ratio zählen. Ein Release, das über den [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see)-Endpunkt als `.torrent`-Datei abgerufen wird, wird mit dieser Einstellung hinzugefügt. Bei `always` (oder `auto` bei einem Konto, das auf Seeding eingestellt ist) lädt TorBox es daher zurück in den Swarm des Trackers hoch. Auch das Importieren in Sonarr oder Radarr verhindert das nicht: Ein fertiger Download, den der Client entfernt, bleibt im Konto.

**Ein Seeding-Torrent belegt einen deiner aktiven Slots auf deinem Tarif, solange er seedet.** TorBox zählt einen seedenden Torrent genauso wie einen, der gerade heruntergeladen wird. Die Tarife erlauben 3, 5 oder 10 gleichzeitig (Essential, Standard, Pro) und seeden bis zu 24 Stunden, 14 Tage bzw. 30 Tage. Sobald alle Slots von seedenden Torrents belegt sind, stocken neue Abrufe und Reparaturen auf diesem Konto, bis ein Slot frei wird – entweder wenn die Seeding-Zeit eines Torrents abläuft oder wenn du ihn bei TorBox löschst. Seeding zählt außerdem als Upload auf die Fair-Use-Limits von TorBox. Bei `never` passiert all das nicht, deshalb ist es die Standardeinstellung.

`auto` schickt TorBox gar keine Seeding-Vorgabe, sodass die Seeding-Einstellung deines Kontos gilt. Bei einem Konto, bei dem niemand sie geändert hat, ist das TorBox' eigenes Auto. `always` und `never` überschreiben die Kontoeinstellung für die Torrents, die zurg hinzufügt, und lassen alles andere im Konto unverändert.

#### Usenet-Konten {#usenet-accounts}

Der Typ `nzb` ist kein Debrid-Dienst, sondern Usenet: `.nzb`-Dateien, die in das Verzeichnis `nzbs/` gelegt werden, werden in der Bibliothek zu Torrents, und beim Lesen werden die Artikel bei Bedarf von deinem News-Server geholt und dekodiert. Es wird nur ein aktivierter `nzb`-Eintrag unterstützt, da beide dasselbe Verzeichnis durchsuchen würden. Weitere News-Server gehören stattdessen unter `nntp.servers` dieses Eintrags; sie bedienen dann dieselbe Bibliothek und nicht eine zweite Kopie davon. Ein `nzb`-Eintrag neben einem [`torbox_nzb`](../providers/torbox-nzb.md)-Eintrag wird aus demselben Grund abgelehnt. Betreibe diesen Typ in einer eigenen Instanz mit eigenem Arbeitsverzeichnis.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `host` | string | *(erforderlich)* | Der Hostname des News-Servers, z. B. `news.example.com`. |
| `port` | int | `563` mit TLS, `119` ohne | Der Port des News-Servers. |
| `tls` | bool | `false` | Hüllt die Verbindung in TLS ein. |
| `username` | string | `""` | Der Benutzername des Kontos. |
| `password` | string | `""` | Das Passwort des Kontos. |
| `connections` | int | `8` | Die gleichzeitig erlaubten Verbindungen des Kontos. Zurg liest mit dieser Anzahl. Eine einzelne Verbindung liefert nur einen Bruchteil des Durchsatzes eines Tarifs, deshalb sättigt das Streaming das Kontingent, statt Artikel einzeln zu holen. Wer mehr als der Tarif erlaubt, bekommt Verbindungen verweigert. Setze daher den tatsächlichen Wert. |
| `pipeline_depth` | int | `4` | Wie viele Artikel zurg gleichzeitig auf einer Verbindung anfordert. Die Obergrenze ist 8. Setze den Wert auf `1` für einen Server, der mehrere gleichzeitige Befehle nicht verarbeiten kann. zurg fällt bei wiederholt abbrechenden Stapeln selbstständig auf 1 zurück und gibt eine Warnung aus. |
| `warm_connections` | int | `4` | Wie viele der `connections` offen, untätig und angemeldet gehalten werden, damit ein Lesevorgang nie auf einen Verbindungsaufbau warten muss. Nie mehr als `connections`. `-1` hält keine offen, für einen Tarif, der nach Verbindungszeit abgerechnet wird, oder einen Server, der untätige Clients nicht duldet. Siehe [warme Verbindungen](#warm-connections). |
| `socket_receive_buffer_kb` | int | nicht gesetzt | Fixiert den Kernel-Empfangspuffer jeder Verbindung auf diese Größe in KiB. Lass den Wert ungesetzt. Ein fixierter Puffer wird vom Kernel nicht mehr angepasst. Unter Linux hält das das Empfangsfenster bei etwa 64 KiB und kostet über jede Leitung mit auch nur etwas Latenz den größten Teil des Durchsatzes des Kontos. Die Option existiert für Kernel, die nie abstimmen oder deren Obergrenze zu niedrig gesetzt ist. |
| `cache_size_mb` | int | `512` | Wie viele dekodierte Artikeldaten im Speicher gehalten werden. Die Grenze gilt für alle gelesenen Dateien zusammen, nicht pro Datei. |
| `priority`, `backup`, `backbone` | | | Wie dieses Konto neben den Einträgen unter `servers` angesprochen wird. Die Bedeutung entspricht [dort](#more-than-one-news-server). |
| `servers` | list | `[]` | Weitere News-Konten, auf die artikelweise zurückgegriffen wird. Siehe [mehr als ein News-Server](#more-than-one-news-server). |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### Mehr als ein News-Server {#more-than-one-news-server}

Die Aufbewahrungsdauer gilt pro Anbieter: Ein Artikel, den ein Server bereits gelöscht hat, ist sehr oft noch bei einem anderen vorhanden. Ohne zweites Konto bleibt zur Wiederherstellung eines fehlenden Artikels nur PAR2, und dafür muss das **gesamte Release** einmal komplett gelesen werden. Ein zweiter Server macht also den Unterschied zwischen dem Abrufen eines einzelnen Artikels und dem erneuten Lesen von allem.

Die oben genannten Schlüssel beschreiben das erste Konto. Alles unter `servers` ist ein weiteres Konto, das nach `priority` abgefragt wird: Konten mit derselben Nummer teilen sich die Last, eine höhere Nummer wird gefragt, wenn die niedrigeren den Artikel nicht liefern konnten, und `backup`-Konten kommen zuletzt. Eine bestehende Konfiguration mit nur einem Server funktioniert unverändert weiter.

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `name` | string | Wert von `host` | Beschriftet das Konto in den Logs. |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | Wie oben. Jedes Konto hat sein eigenes Verbindungskontingent. Pipelining und der Empfangspuffer werden pro Konto eingestellt, weil die Verträglichkeit dafür vom Server abhängt. |
| `priority` | int | `0` | Wer zuerst gefragt wird, der niedrigste Wert zuerst. Konten mit derselben Priorität bilden einen Pool: Jede Anfrage geht zufällig an eines von ihnen, gewichtet nach der Anzahl freier Verbindungen. Dauerhafter Verkehr verteilt sich daher im Verhältnis ihrer `connections`, und ein langsames Konto, das seine Verbindungen länger belegt, bekommt weniger Anfragen. Einen Artikel, den ein Konto nicht hat, fragt zurg bei den anderen nach. Ein Konto, das Logins annimmt, dann aber bei mehreren Anfragen hintereinander ein Timeout zulässt, wird eine Minute lang pausiert, danach zwei Minuten, bis zu einer halben Stunde, während die anderen ausliefern. Danach wird es mit jeweils einer Anfrage nach der anderen getestet, bis es antwortet. Solange es pausiert ist, gilt die Meldung der anderen, ihnen fehle ein Artikel, nicht als endgültig. Ein Konto, das acht Artikel eines Releases hintereinander ablehnt, wird für den Rest dieses Releases zuletzt gefragt. Die Traffic-Karte des Dashboards und eine stündliche Logzeile zeigen den Anteil jedes Kontos und eventuelle Pausen. Die Verteilung kostet ein paar Logins mehr, als wenn zuerst ein Konto vollständig gefüllt wird: Jedes Konto hält seine eigenen Warm-Verbindungen und ergänzt sie. Ein Schwall von N gleichzeitigen Lesevorgängen öffnet daher bei zwei Konten etwa 2N Verbindungen statt N bei einem einzelnen. zurg schreibt eine Warnung ins Log, sobald das passiert, und eine Zeile, sobald der Server wieder antwortet. |
| `backup` | bool | `false` | Markiert ein Block-Konto (mit begrenztem Datenvolumen), das erst dann befragt wird, wenn alle primären Konten *kein solcher Artikel* gemeldet, eine Kopie mit fehlerhafter Prüfsumme geliefert, ein Timeout gehabt haben oder nicht erreichbar waren. Dass ein primäres Konto **ausgelastet** ist, reicht nicht: zurg wartet darauf, statt abgerechnete Datenmengen für etwas auszugeben, das ein unbegrenztes Konto geliefert hätte. |
| `backbone` | string | `""` | Der Artikelspeicher, auf den dieses Konto verweist. Zwei Konten auf demselben Backbone halten dieselben Artikel. Hat eines von ihnen einen Artikel als fehlend gemeldet oder mit fehlerhafter Prüfsumme geliefert, wird das andere übersprungen, statt dieselbe Frage erneut zu stellen. |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

Die Bestandsaufnahme, die entscheidet, ob ein Release repariert werden muss, fragt alle Konten, bevor sie einen Artikel als fehlend einstuft. So löst ein Release, bei dem ein Anbieter Lücken hat, keinen PAR2-Wiederaufbau aus, wenn ein anderer Anbieter es noch vollständig liefern kann.

Ein Schlüssel auf oberster Ebene regelt, was Reparaturen hinterlassen:

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `par2_patch_cache_mb` | int | `512` | Wie viel von `data/par2/` die durch PAR2-Reparatur wiederhergestellten Bytes belegen dürfen. Diese Bytes kann ein Leser nicht erneut vom News-Server abrufen, denn die Artikel, die sie enthalten, sind nicht mehr vorhanden. Wird dieser Speicher behalten, kostet ein Neustart nicht das komplette erneute Lesen des Releases, nur um dieselben paar Megabyte zurückzuholen. Gespeichert werden nur die Bereiche der fehlerhaften Artikel, das sind einstellige Megabyte pro beschädigtem Release. Ganze Releases werden, sobald das Budget überschritten ist, nach dem Prinzip „am längsten nicht benutzt zuerst verworfen“ entfernt. Ein negativer Wert schaltet die Speicherung ab, und die Reparaturen bleiben für die Laufzeit des Prozesses im Arbeitsspeicher. |

Zwei weitere Schlüssel bestimmen, was eine geparste NZB im Arbeitsspeicher kostet:

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `nzb_segments` | string | `mmap` unter Linux/macOS/BSD, `resident` unter Windows | Wie die Artikelliste einer geparsten NZB gehalten wird. **Erfordert einen Neustart.** `mmap` schreibt die Listen nach `data/nzb-index/<id>.bin` und lädt diese Datei bei Bedarf als Speicherabbild. Die Bytes liegen dann im Seiten-Cache statt auf dem Heap von zurg. `reparse` gibt sie frei, sobald das Release zur Ruhe gekommen ist, und liest die NZB bei Lese- oder Reparaturbedarf erneut von der Festplatte. Das kostet keinen Speicherplatz. `resident` behält alle Listen für die Laufzeit des Prozesses im Arbeitsspeicher. **Das ist das bisherige Verhalten**, wie es alle früheren Builds hatten. Unbekannte Werte nehmen den Standard, und eine Warnung beim Start nennt sie. Der tatsächlich aktive Modus wird beim Start immer protokolliert. |
| `nzb_segments_idle_secs` | int | `120` | Wie lange die Artikelliste eines Releases nach dem letzten Zugriff behalten wird, bei den trägen Modi. **Erfordert einen Neustart.** Alle 30 Sekunden läuft eine Bereinigung, daher ist 10 das kürzeste Zeitfenster, das sie einhalten kann, und zugleich die Untergrenze im Dashboard. Unter `resident` wird der Wert ignoriert, weil dort nie etwas freigegeben wird. `0` nimmt den Standard. |

Der Kompromiss verdient eine klare Erklärung, denn er ist nicht der übliche Speicher-gegen-Geschwindigkeit-Tausch ist. Eine Auflistung, etwa eine Bibliotheksaktualisierung, eine Fingerabdruckprüfung oder eine *arr-Abfrage, ob ein Auftrag abgeschlossen ist, berührt unter keinem Modus einen Artikel. Name, Größe und Artikelanzahl einer Datei werden direkt aus dem Eintrag beantwortet. Die trägen Modi kosten beim *ersten* Lesen eines Releases, das `nzb_segments_idle_secs` lang nicht berührt wurde, etwas Zeit. Dafür sparen sie den Heap, den die Artikellisten sonst die ganze übrige Zeit belegen. Gemessen an einem Release mit 60 Dateien und 30.000 Segmenten (Apple M3 Pro):

| | Heap pro Release, im Ruhezustand | erstes Lesen eines inaktiven Releases | pro Artikel auf dem Lesepfad |
|---|---|---|---|
| `resident` | 1,74 MB (58 B/Segment) | — | 6 ns |
| `reparse` | 21,3 kB (0,71 B/Segment) | 39 ms | 52 ns |
| `mmap` | 16,6 kB (0,55 B/Segment) | 0,27 ms | 63 ns |

Zwei Drittel des Nachladens bei `mmap` entfallen auf die Prüfsumme über den soeben eingebundenen Index. Das Speicherabbild selbst braucht 0,08 ms. Der Aufwand lohnt sich: Ohne die Prüfsumme würde ein einzelnes fehlerhaftes Byte innerhalb eines Arena-Blocks als Message-ID ausgeliefert, die nie veröffentlicht wurde. Der News-Server beantwortet sie mit „Artikel nicht vorhanden“, und jede darüberliegende Schicht würde das als Beschädigung des Releases werten.

Und auf einer echten Bibliothek, mit 2.636 NZBs und 27,6 Millionen Segmenten, dreimal dasselbe Binary auf demselben Bestand gestartet und nach einem Scan im Leerlauf:

| | Resident Set | Live-Heap | Leerlauf-CPU | kaltes Öffnen, p50 | Index auf der Festplatte |
|---|---|---|---|---|---|
| `resident` | 2.921 MB | 2.677 MB | 23 % | 806 ms | — |
| `reparse` | 1.188 MB | 987 MB | 31 % | 1.018 ms | — |
| `mmap` | **1.135 MB** | **921 MB** | 23 % | **694 ms** | 1.456 MB |

Warme Öffnungen, Streaming-Durchsatz und Startzeit unterschieden sich nicht messbar. `mmap` ist überall dort der Standard, wo echtes Speicherabbild möglich ist, denn es gewinnt bei allem außer dem Festplattenplatz, auch beim kalten Öffnen. Ein geschriebener Arena-Block abzubilden ist ein einziger Systemaufruf, während die NZB erneut zu parsen mehrere Megabyte XML bedeutet. Es kostet etwa 55 Byte Festplattenplatz pro Artikel und einen zusätzlichen Schreibvorgang pro Release beim Scan. Der Index wird neu geschrieben, sobald sich die NZB ändert, und entfernt, sobald die NZB verschwindet. Wähle `reparse` auf einem Host, auf dem `data/` nicht wachsen darf. Unter Windows gibt es kein Speicherabbild. Der Index müsste dort in den Heap eingelesen werden, was den Arbeitsspeicher plus einen Nachlade-Vorgang kostet. Deshalb bleibt der Standard dort `resident`, und `reparse` ist der träge Modus, den man dort wählen sollte.

## 2. Medienserver-Integration {#2-media-server-integration}

Verbinde zurg mit deinem Medienserver, damit Bibliotheksaktualisierungen, Metadaten-Abgleich und Watchlist-Überwachung automatisch funktionieren.

### Premiumize, Debrid-Link und Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

Diese Backends unterstützen das Durchsuchen der Bibliothek, gestreamte und umgeleitete Lesezugriffe, STRM, Magnet-Hinzufügungen, `.torrent`-Uploads und das Löschen. Jedes Konto erscheint außerdem in seinem eigenen Verzeichnis `__<name>__`. Konten fügst du über das Dashboard oder `zurg setup` hinzu. Bei einer unbeaufsichtigten Einrichtung funktionieren `--premiumize-token-file`, `--debridlink-token-file` und `--offcloud-token-file` oder alternativ `PREMIUMIZE_TOKEN`, `DEBRIDLINK_TOKEN` und `OFFCLOUD_TOKEN`.

Premiumize mountet abgeschlossene Transfers und Cloud-Dateien, die nach dem Leeren der Transferliste erhalten bleiben. Verschachtelte Ordner behalten ihre Pfade. Hashes, die du über zurg angibst, werden unter `data/premiumize/<account>/sources.json` gespeichert. So bleibt der Abgleich zwischen Konten auch nach einem Neustart oder dem Leeren abgeschlossener Transfers erhalten. Importierte Cloud-Inhalte ohne gespeicherten Hash werden weiterhin gestreamt, können aber weder über den Hash repariert noch anhand des Hashes einem anderen Konto zugeordnet werden. Wenn du einen Premiumize-Transfer über zurg löschst, werden auch die Dateien gelöscht, die zu diesem Transfer gehören. Cloud-Speicher und Fair-Use-Kontingente bleiben die eigenen Limits deines Kontos.

Debrid-Link listet den Seedbox-Inhalt seitenweise auf und löst jede Datei über ihre ID auf. Der veraltete Cache-Endpunkt wird nicht verwendet. Ein Hinzufügen, das nur aus dem Cache kommen darf, kann einen Treffer nur anhand der Antwort auf das Hinzufügen feststellen. Tägliche Limits bei Hinzufügungen und Traffic werden als Kontolimits gemeldet. Nach einer Flood-Ablehnung pausiert das Backend.

Offcloud löst Dateihandles über den Cloud-Explore-Endpunkt auf. Dateigrößen werden gegen den Delivery-Server geprüft. Zwischengespeicherte Torrent-Metadaten liefern Ordnerpfade, wenn sie eindeutig zugeordnet werden können. Eine mehrdeutige Dateiliste wird als Fehler gemeldet. Fehlerhafte Magnets werden vor dem Absenden abgelehnt.

Delivery-URLs werden aktualisiert, wenn ihr Cache abläuft oder ein Lesezugriff sie ungültig macht. Halte generierte URLs und STRM-Zugriffe privat. Provider-Kontingente gehören dem Konto, das die Bytes ausliefert. Diese drei Backends verwenden pro Kontoeintrag genau eine Zugangsdaten und rotieren nicht über die Datei-IDs eines anderen Kontos.

### Medienserver sieht das Mount unter einem anderen Pfad {#media-server-sees-the-mount-at-another-path}

Ein Scan meldet den geänderten Ordner so, wie der Medienserver ihn sieht. zurg baut den Pfad aus `mount_path`, also `/mnt/zurg/movies/<release>`, und sendet den Scan an die Bibliothekssektion, mit deren Ordner dieser Pfad beginnt. Wenn kein Sektionsordner passt, weil der Server in einem Container läuft, der den Mount an einem anderen Ort sieht, nimmt zurg das oberste Verzeichnis des Releases (`movies`) und sucht den einen Sektionsordner, der auf `/movies` endet, etwa `/zurg/movies`. Der Scan geht dann an diese Sektion, wobei der Pfad auf deren Ordner umgeschrieben wird: `/zurg/movies/<release>`. Das gilt für Plex, Jellyfin und Emby gleichermaßen und braucht keine Einstellung.

Wenn zwei Sektionsordner auf dasselbe Verzeichnis enden, etwa `/zurg/movies` und `/zurg4k/movies`, rät zurg nicht zwischen ihnen: Es schreibt eine Warnung ins Log, die beide nennt, und sendet für dieses Verzeichnis keinen Scan. Gib den Ordnern unterschiedliche Namen oder binde die Bibliothek im Container unter demselben Pfad ein wie `mount_path`. Dieser Abgleich wird immer zuerst versucht.

### Plex-Integration {#plex-integration}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `plex_server_url` | string | `""` | URL deines Plex-Servers. Erforderlich für Plex-Abgleich und Scans. Die Watchlist braucht nur `plex_token`. Beispiel: `http://localhost:32400`. Die Plex-Anmeldung im Dashboard schreibt sie für den Server, den du auswählst. Wenn du dort einen rex auswählst, wird er ebenfalls in `rex_url` geschrieben; mit rex als Plex-Server führt zurg keinen Plex-Abgleich, keine Staffel-Korrektur, keine Plex-Backups und keine Papierkorb-Bereinigung durch, da rex keine Plex-Datenbank führt und die Information zu jedem Titel von zurg übernimmt (siehe [plex.md](../guides/plex.md#when-the-plex-server-is-rex)). |
| `plex_token` | string | `""` | Dein Plex-Authentifizierungstoken. Erforderlich zusammen mit `plex_server_url`. |
| `plex_scan_check_url` | string | Wert von `plex_server_url` | Der Plex-Server, den zurg fragt, ob gerade ein Bibliotheks-Scan läuft, bevor es den Mount neu startet. Solange einer läuft, wartet zurg. Verschwindet der Mount mitten in einem Scan, wirft Plex alles in den Papierkorb, was es nicht sehen konnte. Setze dies auf einer Instanz, die selbst keine Plex-Integration betreibt. Üblicherweise gibt es eine Instanz pro Anbieter. Würdest du dort `plex_server_url` setzen, würde auch der Plex-Abgleich starten. |
| `plex_scan_check_token` | string | Wert von `plex_token` | Das Token für `plex_scan_check_url`. |
| `plex_match_every_mins` | int | `1440` | Wie oft (in Minuten) zurg deine Plex-Bibliothek scannt, um Torrents den Plex-Einträgen zuzuordnen. So lassen sich Funktionen wie die Anzeige, welche Torrents zu welchen Plex-Medien gehören, nutzen. Minimum 1; `0` greift auf den Standardwert zurück. Erfordert, dass `mount_path` gesetzt ist. |
| `plex_watchlist_enabled` | bool | `false` | Alte Schreibweise von `watchlist.enabled` (siehe [Watchlist](#watchlist)); wird weiterhin berücksichtigt. |
| `plex_watchlist_check_every_secs` | int | — | Alte Schreibweise von `watchlist.check_every_secs`; wird weiterhin berücksichtigt, wenn der Block keinen Wert setzt. |
| `watchlist_quality` | string | `"best"` | Alte Schreibweise von `watchlist.quality`; wird weiterhin berücksichtigt, wenn der Block keinen Wert setzt. |
| `plex_settings_policy` | string | `"guard"` | Wie weit zurg gehen darf, um die Plex-Einstellungen zu korrigieren, die für einen Debrid-Mount wichtig sind. Eine von `off` (nichts anfassen), `warn` (alles melden, nichts ändern), `guard` (nur die Einstellungen korrigieren, deren falscher Wert eine Bibliothek kostet, den Rest melden) oder `enforce` (zusätzlich die Einstellungen korrigieren, die dafür sorgen, dass Plex ganze Dateien dekodiert, für ein Ergebnis, das niemand sieht). Alles mit einer sichtbaren Funktion dahinter — Skip Intro, Skip Credits, Vorschau-Scrubbing, Kapitelbilder, Lautstärkeangleichung, Sonic-Analyse — wird nur gemeldet. Siehe [Plex-Einstellungen](../guides/plex.md#recommended-plex-settings). |
| `plex_settings_ignore` | list | — | Plex-Einstellungs-IDs, die zurg unabhängig von der Richtlinie unangetastet lässt, Groß- und Kleinschreibung wird ignoriert. Die Angabe erfolgt pro Einstellung und nicht pro Stufe, sodass das Abwählen einer Einstellung nicht die anderen daneben aufgibt. Eine ID, die keine Einstellung bezeichnet, die zurg kennt, wird beim Start gemeldet und ändert nichts. Der Schalter **Let Plex Empty Its Own Trash** im Dashboard schreibt `autoEmptyTrash` in diese Liste. Siehe [Eine Einstellung abwählen](../guides/plex.md#opting-out-of-one-setting). |

> **Hinweis:** Plex lässt sich am besten über den Authentifizierungsablauf im Dashboard (Web-UI) konfigurieren; dieser schreibt `plex_server_url` und `plex_token` zurück in `config.yml`. Die oben genannten Schlüssel werden weiterhin für die manuelle Konfiguration unterstützt.

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg kann eine [rex](../../rex/with-zurg.md) füllen, einen Medienserver für die offiziellen Plex-Apps, der jede Datei aus zurg einliest.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | URL der rex, die ihre Bibliothek aus diesem zurg aufbaut, zum Beispiel `http://192.168.1.20:32400`. Wenn man im Dashboard bei der Plex-Anmeldung eine rex auswählt, setzt das diesen Wert auf die Adresse, über die rex Quellen annimmt (ihre LAN- oder Tailscale-Adresse, einfaches HTTP), und der Feed startet ohne Neustart. Man kann ihn auch von Hand setzen, um eine rex ohne Plex-Anmeldung zu füttern. zurg schiebt dann seine Bibliothek an rex: jede Videodatei in einem konfigurierten Verzeichnis, jede Audiodatei in einem mit `rex_music` und die Comic-Bücher in einem mit `rex_photos`, jeweils mit Pfad, Größe, IMDb-ID und den Medieninformationen, die ffprobe ausgelesen hat, sobald die Bibliothek geladen ist, alle `rex_snapshot_every_hours` Stunden und immer dann, wenn ein Release hinzugefügt, analysiert, umbenannt, verschoben oder gelöscht wird. rex kann eine Datei erst abspielen, nachdem ffprobe sie analysiert hat. Deshalb schaltet das Setzen von `rex_url` `auto_analyze_new_torrents` unabhängig von dessen Wert ein und analysiert den Rest der Bibliothek, sobald sie geladen ist, danach täglich. Jede Prüfung liest vom Konto, das das Release hält. Halte die Verzeichnisse daher eng und lass `tags_*`-Filter weg (mit einem davon würde jedes Release auf dem Konto analysiert), wenn du keinen Datenverkehr für eine Bibliothek willst, die du nie ansiehst. Ein Refresh sucht außerdem die IMDb-ID jedes neuen Releases über `dmm_api_key` nach, bevor es einsortiert wird (wie Releases einsortiert werden, siehe `dmm_api_key`). Untertitel, die ein \*arr oder Bazarr in `__magic__` neben einem Video ablegt, gehen mit ihm an rex (siehe [magic.md](../guides/magic.md)). zurg teilt rex mit, wo die Dateien zu lesen sind: über sein WebDAV unter `http://<address>:<port>/dav`, mit `username` und `password`, falls gesetzt. Die Adresse ist `host`, wenn es eine einzelne Adresse ist. Andernfalls ist es die Adresse, über die die Verbindung von zurg zu rex nach außen geht. In einem Container ist das die eigene Adresse des Containers, die rex nur erreicht, wenn sie auf derselben Linux-Maschine läuft. Mit Docker Desktop unter Windows oder macOS sollte zurg stattdessen nativ installiert werden. Unter Linux mit rex auf einer anderen Maschine gibt man dem zurg-Container `network_mode: host`. zurg protokolliert `rex reads zurg's files from <url>` und warnt, wenn rex meldet, dass es diese Adresse nicht erreichen kann (rex Nightly mit der Prüfung). Eine rex, die nicht erreichbar ist, wird erneut versucht und danach mit der gesamten Bibliothek beliefert; nichts wartet auf sie. Solange `plex_server_url` auf diese selbe rex zeigt, wird kein Plex-Scan gesendet. Nach jedem Snapshot und alle zehn Minuten liest zurg die in rex für seine Releases vorgenommenen Fix Matches aus und behält jede als die von Hand gesetzte ID des Releases, sofern man seitdem keine auf der Verwaltungsseite gesetzt hat. DMM sortiert das Release dann anhand dieser ID ein. Um einem Verzeichnis eigene Bibliotheken in rex zu geben, setzt man darauf [`rex_shows`, `rex_movies`, `rex_music` oder `rex_photos`](#directory-options). Lass `rex_url` leer, wenn du keine rex betreibst. |
| `rex_feed_token` | string | `""` | Nur für eine rex, die mit `REX_FEED_TOKEN` gestartet wurde: derselbe Token, den zurg dann bei jedem Push mitschickt. Für eine rex ohne Token bleibt er leer. |
| `rex_source` | string | `"zurg"` | Der Quellname, unter dem rex dieses zurg kennt. Jedem zurg, das dieselbe rex füttert, gibt man einen eigenen Namen. |
| `rex_snapshot_every_hours` | int | `6` | Wie oft die gesamte Bibliothek erneut an rex geschickt wird, wodurch alles repariert wird, was ein verpasster Push hinterlassen hat. Der Standardwert passt für jedes Setup. |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### Watchlist

Füge etwas zu deiner Plex-Watchlist hinzu, und zurg holt es. Jeder neue Watchlist-Eintrag wird bei deinen Indexern gesucht. Ein Newznab-Indexer liefert eine NZB. Sie landet im Usenet-Backend genau so, wie ein Sonarr-Grab oder ein Stremio-Abspielvorgang. Alle drei teilen dieselben Benennungsregeln, damit sie die Grabs der anderen finden und nicht doppelt laden. Ein Torznab-Indexer liefert einen Torrent. Er wird nur dann einem debrid-Konto hinzugefügt, wenn dieses Konto ihn bereits im Cache hat. `prefer` legt fest, welche Art zuerst versucht wird, wenn es zwischen Releases derselben Auflösung geht. Ein Film wird zu einem Release. Eine Serie wird Staffel für Staffel geholt, und Staffelpakete kommen vor einzelnen Episoden. Für eine Staffel, zu der niemand ein Paket gepostet hat, greift man auf die einzelnen Episoden zurück, die die Suche gefunden hat, und zwar das beste Release für jede Episode. Der Eintrag verschwindet erst von der Watchlist, wenn das dahinterstehende Release geprüft wurde und `remove_after_grab` es erlaubt. Fehlschläge bleiben auf der Liste. Sie werden nach 5, 10 und 15 Minuten erneut versucht, dann nach einer Stunde und danach in immer größeren Abständen. Ein Titel, der zwei Wochen lang fehlgeschlagen ist, wird geparkt, bis du ihn auf der Acquisition-Seite wieder aktivierst. Siehe [Persistenz und Wiederherstellung](../guides/acquisition.md#persistence-and-recovery).

Es braucht einen `plex_token` und mindestens einen Indexer. Ohne eigene Liste übernimmt es die des Stremio-Addons. Der Monitor spricht mit Plex' Cloud-Dienst, daher ist `plex_server_url` nicht erforderlich. NZBs benötigen einen `nzb`- oder `torbox_nzb`-Provider auf derselben Instanz. Torrents benötigen ein debrid-Konto, das sie annimmt. Eines von beiden reicht.

Jede Option unten findest du auf der Konfigurationsseite unter **Plex Watchlist**, einschließlich der Indexer-Liste. Das Dashboard schreibt diesen Block und nicht die alten flachen Schlüssel. Das Ausschalten des Monitors dort löscht auch `plex_watchlist_enabled`, da dieser Schlüssel in den Schalter eingeht. `remove_after_grab` und `only_new_items` erfordern einen Neustart. Ein `acquisition.sources`-Eintrag mit `type: plex_watchlist` ersetzt den Schalter dieses Blocks sowie `check_every_secs`, `remove_after_grab` und `only_new_items`, auch wenn der Eintrag deaktiviert ist. Setze diese Werte deshalb am Eintrag, wenn du einen hast. Lässt du sie dort weg, gelten die Standardwerte und nicht die hier angegebenen.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `enabled` | bool | `false` | Startet den Monitor. Der alte Schlüssel `plex_watchlist_enabled` zählt weiterhin. |
| `check_every_secs` | int | `60` | Wie oft die Watchlist im Cloud-Dienst von Plex abgefragt wird. |
| `indexers` | list | `[]` | Zu durchsuchende Indexer, jeweils mit `name`, `url`, `api_key` sowie optional `api_path` und `type`. `type: torznab` kennzeichnet einen Torrent-Indexer. Fehlt die Angabe, gilt `newznab`. Ein Eintrag ohne `url` oder ohne `api_key` wird nicht durchsucht. In `acquisition.indexers` kann ein Torznab-Indexer ohne Schlüssel, etwa Zilean, `api_key` weglassen. zurg benennt beim Start die Einträge, die es nicht durchsucht. Die Form entspricht `stremio.indexers`, das vollständig übernommen wird, wenn diese Liste leer ist. |
| `prefer` | string | `"usenet"` | Welche Art zuerst versucht wird, wenn sowohl eine NZB als auch ein Torrent derselben Auflösung infrage kommen. Zuerst entscheidet die Auflösung, daher kommt ein 2160p-Torrent vor einer 1080p-NZB. `usenet` versucht NZBs zuerst, `torrents` versucht Torrents zuerst, und `best` überlässt die Entscheidung allein dem Ranking. Siehe [Newznab und Torznab](../guides/acquisition.md#newznab-and-torznab). |
| `max_size_gb` | int | `0` | Releases, die größer sind, werden bei Filmen und einzelnen Episoden verworfen, bei Staffelpaketen, wenn sie mehr als diesen Wert pro Episode enthalten. `0` bedeutet keine Grenze, daher nimmt `best` auch ein Full-Disc-Remux. zurg prüft die Größe erneut in der NZB selbst, daher wird ein Post, dessen Größe der Indexer nicht oder falsch angegeben hat, ebenfalls an diese Grenze gehalten. Ein Torrent, dessen Größe der Indexer nicht angegeben hat, wird übernommen. |
| `max_season_size_gb` | int | `0` | Eine Obergrenze für jede Staffel, die ein Staffelpaket enthält, pro genannter Staffel. `0` bedeutet keine Grenze: Ein Paket wird nur an `max_size_gb` pro Episode gemessen, sofern dieser Wert gesetzt ist, sodass das Remux einer langen Staffel weiterhin zählt. |
| `quality` | string | `"best"` | Welches Release gewinnt: `best` (zuerst Auflösung, dann Größe), `4k`, `1080p`, `720p` (diese Auflösung bevorzugen, sonst auf best zurückfallen) oder `smallest`. Der alte Schlüssel `watchlist_quality` zählt weiterhin. Hier ist nur ein Wert möglich. Nur `acquisition.quality` nimmt eine Liste an (siehe [Acquisition-Quellen](#acquisition-sources)). |
| `remove_after_grab` | bool | `true` | Entfernt einen Titel von deiner Plex-Watchlist, sobald das von zurg geholte Release dafür geprüft wurde. Ein Titel, dessen Release bereits in der Bibliothek war, bleibt auf der Liste. Plex speichert keinen Verlauf entfernter Einträge. Setze `false`, wenn du die Liste behalten möchtest. |
| `only_new_items` | bool | `true` | Beim ersten Lauf bleibt alles unverändert, was schon auf der Watchlist steht, und es werden nur Einträge geholt, die danach hinzukommen. `false` arbeitet auch die bestehende Liste ab. Gilt einmal pro Quelle, beim ersten Lauf. |

`exclude_words` hat in diesem Block keine Kopie. Um Begriffe wie `DV` oder `HDR10+` von Watchlist-Grabs fernzuhalten, füge einen `acquisition:`-Block mit nur `exclude_words` hinzu, oder setze **Exclude Words** auf der Konfigurationsseite des Dashboards. Das schreibt diesen Block (`POST /config` mit dem Schlüssel `acquisition_exclude_words`; `acquisition_prefer_words` für `prefer_words`). Alle obigen Einstellungen gelten weiterhin. Siehe [Releases nach Namen ausschließen](../guides/acquisition.md#excluding-releases-by-name).

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### Erwerbsquellen {#acquisition-sources}

`acquisition.sources` listet die Dienste auf, für die zurg Inhalte beschafft, jeweils in der gemeinsamen Warteschlange, die unter [Beschaffungsquellen](../guides/acquisition.md) beschrieben ist. Die Sucheinstellungen (`indexers`, `quality`, `prefer`, `max_size_gb`, `max_season_size_gb`) stehen neben `sources` im `acquisition:`-Block und greifen auf den `watchlist:`-Block weiter oben zurück, wenn sie dort nicht gesetzt sind. Nur `acquisition.quality` akzeptiert auch eine Liste von Auflösungen, etwa `[1080p, 4k]`: Jeder Film und jede Serienfolge auf der DMM-Wunschliste wird dann in jeder dieser Auflösungen als Kopie behalten, während jede andere Quelle die höchste Auflösung der Liste als einzige `quality` verwendet. Siehe [eine Kopie in mehreren Auflösungen](../guides/acquisition.md#a-copy-at-each-of-several-resolutions).

Der Block akzeptiert außerdem `concurrency` (Standard `8`, `1` bis `200`), also wie viele Titel gleichzeitig gesucht, geprüft und abgelegt werden, sowie `indexer_concurrency` (Standard `3`, `1` bis `16`), also wie viele Anfragen gleichzeitig an einen Indexer gehen. Halte den zweiten Wert niedrig, wenn ein Indexer-Schlüssel mehrfach verwendet wird.

`pause_while_streaming` (bool, Standard `false`) startet keine neuen Beschaffungsjobs, solange zurg einen Film oder eine Folge ausliefert, sowie noch zehn Sekunden lang nach dem letzten Lesezugriff. Bereits laufende Jobs werden fertig gestellt. **Erfordert einen Neustart.** Siehe [Downloads beim Schauen pausieren](../guides/acquisition.md#pausing-downloads-while-you-watch).

`best_first` gehört ausschließlich zum `acquisition:`-Block und ist standardmäßig deaktiviert. Ist es eingeschaltet, folgt der erste Abruf einer `radarr`- oder `sonarr`-Quelle der Reihenfolge der Präferenzen im Qualitätsprofil. Zuerst kommt die beste erlaubte Auflösung. Alles auf oder über der Cutoff-Grenze zählt als Cutoff. Schlägt ein Release fehl, geht zurg im Profil eine Stufe tiefer. Ist die Option aus, nimmt ein Film das erlaubte Release, dessen Prüfung am wenigsten kostet. Eine Serie nimmt das Release, das `quality` an erster Stelle einordnet. Der Upgrade-Durchlauf strebt danach den Cutoff an. Das beste Release ist häufiger ein großes Archivset, deshalb kommt die erste Datei oft später an. Siehe [das Beste des Profils zuerst nehmen](../guides/acquisition.md#taking-the-profiles-best-first).

`upgrades` gehört ausschließlich zum `acquisition:`-Block und ist standardmäßig aktiviert; `upgrades: false` schaltet es aus. Ein Film auf der DMM-Wunschliste, dessen Release eine Auflösung unter der angestrebten `quality` angibt, bleibt auf der Liste, und zurg holt ein besseres Release, sobald eines erscheint. Die alte Kopie wird entfernt, wenn zurg sie geholt hat (ein Torrent aus dem Konto, dem zurg ihn hinzugefügt hat, oder eine NZB aus dem Überwachungsordner), und bleibt erhalten, wenn sie bereits dir gehörte. Siehe [DMM-Wunschliste](../guides/acquisition.md#dmm-wanted-list).

`exclude_dv_only` (bool, Standard `false`) überspringt [Dolby-Vision-Releases ohne HDR-Kennzeichnung](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr). Entferne DV aus `exclude_words`, um Hybride zuzulassen.

`exclude_disc_images` (bool, Standard `false`) überspringt [komplette Discs](../guides/acquisition.md#excluding-full-discs) anhand des Release-Namens und prüft die ausgewählten Dateien nach einem Abruf.

`exclude_words` (Liste, Standard leer) steht ebenfalls dort und hat keinen Rückgriff auf den `watchlist:`-Block. Ein Release, dessen Name eines dieser Wörter enthält, wird nie übernommen, aus welcher Quelle auch immer. Der Abgleich erfolgt über ganze Wörter und ignoriert Groß- und Kleinschreibung, daher erfasst `DV` nicht `DVDRip`. `DV`, `DoVi` und `Dolby Vision` zählen als ein Wort, ebenso `HDR10+` und `HDR10Plus`. `HDR10` und `HDR10+` sind verschiedene Wörter. Ein Eintrag ohne Buchstaben oder Ziffern wird beim Start abgelehnt. Die vollständigen Regeln und ihr Zusammenspiel mit Radarr- und Sonarr-Profilen stehen unter [Releases nach Name ausschließen](../guides/acquisition.md#excluding-releases-by-name).

`require_words` (Liste, Standard leer) ist das Gegenstück: Ein automatischer Abruf nimmt nur ein Release, dessen Name mindestens eines dieser Wörter enthält, abgeglichen auf die gleiche Weise. Nur für Remuxe setzt du `require_words: [REMUX]`. Das schaltet außerdem den Stream-Rückgriff für Filme ab. **Require Words** im Dashboard ändert die Einstellung ab der nächsten Suche, ohne Neustart. Siehe [Wörter in Release-Namen verlangen](../guides/acquisition.md#requiring-words-in-release-names).

`prefer_words` (Liste, Standard leer) steht daneben, wird auf die gleiche Weise abgeglichen, und hat ebenfalls keinen Rückgriff auf den `watchlist:`-Block. Ein Release, dessen Name eines dieser Wörter enthält, etwa eine Release-Gruppe, steht innerhalb seiner Auflösung an erster Stelle, zuerst das Wort des ersten Eintrags, dann das des zweiten. Es geht nie vor einer besseren Auflösung, und wenn kein Release eines dieser Wörter enthält, nimmt zurg, was es ohnehin genommen hätte. Siehe [Releases nach Name bevorzugen](../guides/acquisition.md#preferring-releases-by-name).

`rank_groups` (bool, Standard `true`) ordnet die Releases einer Auflösung danach, wie gut die Releases ihrer Release-Gruppe in der Regel sind, nach den Stufen von [TRaSH Guides](https://trash-guides.info/): Gruppen aus Tier 01 zuerst, Gruppen, die TRaSH als niedrige Qualität führt, zuletzt. Das wirkt nach `prefer_words` und bei Usenet nach dem günstigeren Download, und es stellt nie ein Release vor eine bessere Auflösung. `check_streams` (bool, Standard `true`) liest die Streams eines Releases aus und verwirft es, wenn sie seinem Namen widersprechen, etwa ein HDR-Name bei einem 8-Bit-Bild oder ein verlustfreier Tonname, wenn nur AC-3 vorhanden ist. Setze eine der beiden Optionen auf `false`, um sie abzuschalten. `rank_groups` greift nicht bei `quality: smallest` oder bei `radarr`- und `sonarr`-Quellen, deren Profile die Releases selbst einordnen; `check_streams` gilt für jede Quelle. Siehe [Releases nach Gruppe einordnen](../guides/acquisition.md#ranking-releases-by-group) und [Releases, die nicht sind, was ihr Name sagt](../guides/acquisition.md#releases-that-are-not-what-their-names-say).

`report_history` (bool, Standard `true`) meldet der DMM-Wunschliste, was mit jedem gewünschten Titel passiert ist: jedes Release, das zurg übernommen hat, jedes Release, das es geholt oder versucht und mit Begründung abgelehnt hat, und bei einer Serie, welche ausgestrahlten Folgen es hat und welche fehlen. Gesendet werden Release-Namen, Größen, Veröffentlichungsdaten, Torrent-Hashes und der SHA-256 jeder NZB, aber nie der Name eines Indexers, ein Link, der Name eines Kontos oder ein Pfad. `upload_nzbs` (bool, Standard `true`) sendet an DMM eine NZB, die zurg von einem deiner Indexer übernommen hat, wenn DMM sie anfordert, wobei vorher alles außer den Dateien, ihren Artikeln und dem Passwort entfernt wird. Siehe [Was zurg DMM über einen Wunschtitel meldet](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title).

`youtube` (standardmäßig aus) streamt einen Film von der DMM-Wunschliste, den kein Indexer führt, direkt vom eigenen YouTube-Upload des Studios: `cookies` (eine Cookies-Datei eines angemeldeten Kontos, Pflichtangabe), `ytdlp_binary` (Standard `yt-dlp`), `js_runtime` (Standard `node`), `channels` (Kanal-IDs; Standard sind die Kanäle der philippinischen Studios) und `searches_per_hour` (Standard 20). Wird beim Start gelesen. Siehe [einen Film von YouTube streamen](../guides/acquisition.md#streaming-a-film-from-youtube).

Setze `acquisition.max_nzb_age_days` auf eine positive Anzahl an Tagen, um Usenet-Beiträge zu überspringen, die älter als dein Aufbewahrungszeitraum sind, bevor sie abgerufen werden. Der Standard (`0`) setzt kein Limit. Torrents und NZBs ohne bekanntes Veröffentlichungsdatum bleiben zulässig.

`audio_languages` und `subtitle_languages` (Listen, Standard leer) stehen ebenfalls dort und haben keinen Rückgriff auf den `watchlist:`-Block. Ein Release wird nur übernommen, wenn es eine Tonspur bzw. eine Untertitelspur in einer der aufgeführten Sprachen hat. Das wird aus den Streams gelesen, nicht aus dem Namen, und frühere Sprachen in einer Liste kommen zuerst. Schreibe ISO-639-Codes (`en`, `eng`, `de`, `ger`), mit einem Untercode für eine bestimmte Synchronisation (`es-419` Lateinamerika, `es-ES` kastilisch, `pt-BR`, `fr-CA`, `yue` Kantonesisch, `zh-Hant` Traditionell), oder `original` für die Sprache, in der der Titel laut TMDB gedreht wurde; das erfordert `dmm_api_key`. `audio_or_subtitles: true` (Standard false) übernimmt ein Release mit entweder Ton oder Untertiteln statt mit beidem. Standardmäßig werden unbekannte Sprachen durchgelassen. Mit `strict_languages: true` ist nach dem Abruf in jedem geprüften Hauptvideo eine bestätigte Übereinstimmung erforderlich. Gibt es keine brauchbare Videoprüfung, wird der Abruf dann abgelehnt. Siehe [Auswahl nach Ton- und Untertitelsprache](../guides/acquisition.md#choosing-by-audio-and-subtitle-language).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `name` | string | erforderlich | Buchstaben, Ziffern, `_` und `-`, eindeutig. Kennzeichnet die gespeicherte Warteschlange der Quelle, daher stabil halten. |
| `type` | string | erforderlich | `plex_watchlist`, `dmm`, `seerr`, `radarr` oder `sonarr`. `dmm` ist deine [DMM-Wunschliste](../guides/acquisition.md#dmm-wanted-list), die mit `dmm_api_key` gelesen und als `dmm-wanted` hinzugefügt wird, sobald dieser Schlüssel gesetzt ist; schreibe `enabled: false`, um sie abzuschalten. Höchstens eine. |
| `enabled` | bool | `false` | Eine deaktivierte Quelle bleibt in der Datei erhalten und wird nicht abgefragt. Eine deaktivierte `radarr`- oder `sonarr`-Quelle wird trotzdem nur lesend von der [Dublettenansicht](../guides/acquisition.md#finding-duplicate-releases) der Verwaltungsseite gelesen. Sind `url` und `api_key` gesetzt, fragt zurg sie nur ab, wie sie über die Download-Client-Endpunkte von zurg importiert, sonst nichts; siehe [einen *arr prüfen, der zurg nur als Download-Client nutzt](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client). |
| `check_every_secs` | int | `60` | Wie oft die Quelle abgefragt wird. |
| `url` | string | | `seerr`, `radarr` und `sonarr`: die HTTP(S)-Basis-URL des Dienstes, ohne Zugangsdaten, Query oder Fragment. Eine URL-Basis sowie ein angehängtes `/api/v1` (Seerr) bzw. `/api/v3` (Radarr, Sonarr) werden akzeptiert. |
| `api_key` | string | | `seerr`, `radarr` und `sonarr`: der API-Schlüssel des Dienstes. Wird als Header gesendet, nie in einer URL, und in geteilten Logs und Konfigurationen unkenntlich gemacht. |
| `library_path` | string | `mount_path` + `/__magic__` | Nur `radarr` und `sonarr`: wo der \*arr das `__magic__`-Verzeichnis von zurg sieht, etwa `/data/zurg/__magic__` für einen Container, der zurg unter `/data/zurg` einbindet. Ein Film- oder Serienordner darunter wird am gleichen relativen Pfad innerhalb von `__magic__` abgelegt; ein Ordner an anderer Stelle wird übersprungen. Muss absolut sein; Windows-Pfade wie `Z:\__magic__` werden akzeptiert. zurg vergleicht ihn außerdem mit dem Ort, an dem der \*arr den Download-Ordner eines zurg-Download-Clients sieht, und meldet ein Layout, das Importe zu Kopien macht; siehe [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `remove_after_grab` | bool | `true` | Nur `plex_watchlist`; ohne Wirkung für `seerr`, `radarr` und `sonarr`. |
| `only_new_items` | bool | `true` | Nur `plex_watchlist`; ohne Wirkung für `seerr`, `radarr` und `sonarr`, deren gewünschte Einträge immer Arbeit bedeuten. |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Plex-Bibliothekswartung (nur gleicher Host) {#plex-library-maintenance-same-host-only}

Diese Funktionen brauchen Plex auf demselben Rechner wie zurg, weil sie die Datenbankdatei direkt lesen. `plex_server_url` zeigt oft auf einen anderen Host oder Container, und kein HTTP-Endpunkt kann diese Datei herausgeben. Deshalb werden sie über einen ausdrücklichen Pfad gesteuert und bleiben ausgeschaltet, bis Sie einen setzen.

zurg liest diese Datenbank nur, über ein schreibgeschütztes Handle. zurg schreibt nie hinein und hält Plex nie an. Die einzige Datei, die zurg anlegt, ist ein Snapshot in seinem eigenen `data/plex-backups/`, niemals im Verzeichnis von Plex.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `plex_database_path` | string | `""` | Vollständiger Pfad zu `com.plexapp.plugins.library.db`. Ein leerer Wert schaltet alle Funktionen in diesem Abschnitt aus. Wenn rex der Plex-Server ist, legt zurg keine Snapshots an und führt keinen Papierkorb-Sweep aus, da rex keine solche Datenbank hat. |
| `plex_sqlite_binary` | string | Installationsort von Plex: `/usr/lib/plexmediaserver/Plex SQLite` unter Linux, `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite` unter macOS, `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` unter Windows | Plex liefert seine eigene SQLite-Version mit. Ein normales `sqlite3` kann bei dieser Datenbank fehlschlagen oder sie beschädigen. |
| `plex_backups_keep` | int | `5` | Anzahl der aufbewahrten Snapshots. Jeder hat die Größe der gesamten Datenbank. Ein explizites `0` beobachtet nur und erstellt nie einen Snapshot. |
| `plex_backups_every_mins` | int | `15` | Mindestabstand zwischen Snapshots, damit ein zurg, das in einer Absturzschleife hängt, die Datenbank nicht bei jedem Neustart kopiert. |
| `plex_trash_sweep_every_mins` | int | nicht gesetzt (siehe Hinweis) | Wie oft Plex-Einträge entfernt werden, deren Dateien aus dem Mount verschwunden sind. Ist der Wert nicht gesetzt, entscheidet zurg selbst: Die Entfernung läuft alle 60 Minuten, wenn sonst niemand den Papierkorb von Plex leert, und pausiert, sobald Plex selbst noch leert. Ein explizites `0` schaltet die eigene Entfernung von zurg aus und überlässt den Papierkorb Ihnen (das Dashboard zeigt „nicht gesetzt“ als leeres Feld **Auto** und `0` als `0`). Ein negativer Wert schaltet den gesamten Sweep aus, einschließlich der Reparatur. `0` gibt das Leeren des Papierkorbs durch Plex selbst **nicht** zurück. Dafür sind `plex_settings_ignore` und der Schalter **Let Plex Empty Its Own Trash** im Dashboard zuständig. Siehe [Wer leert den Papierkorb](../guides/plex.md#who-empties-the-trash). |
| `plex_trash_sweep_max_items` | int | `50` | Höchstzahl an Einträgen, die ein Sweep entfernen darf. Wird sie überschritten, bricht der Sweep ab, ohne etwas zu entfernen. |
| `plex_trash_sweep_max_percent` | int | `10` | Der größtmögliche Anteil einer Plex-Bibliothek, den ein Sweep entfernen darf, in Prozent ihrer Filme und Episoden, einschließlich der im Papierkorb liegenden. Aufgerundet, sodass eine Bibliothek mit zwei oder mehr Einträgen einen verlieren darf. Liegt eine Bibliothek über ihrem Anteil oder sind alle Einträge entfernbar (auch bei einer Bibliothek mit nur einem Eintrag), behält sie in diesem Sweep alle ihre Einträge, und die übrigen Bibliotheken werden trotzdem bearbeitet. |
| `plex_trash_sweep_min_age_days` | int | `14` | Wie lange ein Eintrag sein rotes Papierkorb-Symbol behält, bevor der Sweep ihn entfernen darf. Das ist der Rückfallwert für Einträge, zu denen zurg kein Urteil hat. Ein Release, von dem zurg weiß, dass es dauerhaft tot ist, wird ohne Wartezeit entfernt. Eines, das sich noch in Reparatur befindet, bleibt unabhängig vom Alter erhalten. Ein explizites `0` entfernt, sobald die übrigen Schutzmechanismen es erlauben. |

**Warum Snapshots**: Plex sichert sich bereits jede Nacht selbst. Die Gefahr besteht aber, wenn der Mount während eines Scans von Plex gestört wird, denn dann kann eine Bibliothek in Sekunden leer sein. Ein nächtliches Backup kann in diesem Moment 24 Stunden alt sein. Eines, das kurz bevor zurg den Mount anfasst entstanden ist, ist nur Sekunden alt.

#### Was die Papierkorb-Bereinigung niemals entfernt {#what-the-trash-sweep-will-never-remove}

Der Papierkorb von Plex ist keine Liste mit Dingen, die gelöscht werden dürfen. Es ist eine Liste mit Kandidaten, und ein großer Teil davon ist falsch:

- **Ein Eintrag, der noch eine Datei hat.** Plex markiert einen ganzen Film als gelöscht, sobald eine seiner Versionen verschwindet. Deshalb hat ein Eintrag im Papierkorb oft Versionen, die noch abspielbar sind. Der Sweep entfernt stattdessen die Geister-Version. Dadurch kommt der Eintrag mit Sammlungen, Artwork, Wiedergabestatus und `added_at` wieder aus dem Papierkorb heraus. Schlägt diese Reparatur aus irgendeinem Grund fehl, wird der Eintrag **in Ruhe gelassen**. Er bleibt in deiner Bibliothek mit seinem Papierkorb-Symbol. Er wird **niemals gelöscht**.
- **Eine Serie oder Staffel, deren Episoden noch da sind.** Diese haben selbst gar keine Dateien. Deshalb kann nichts am Mount rechtfertigen, sie zu entfernen.
- **Alles, bei dem der Sweep kurz vor dem Entfernen nicht einzeln bestätigt hat, dass die Datei fehlt.**

Das Entfernen läuft einzeln pro Eintrag und nicht über `emptyTrash` von Plex. `emptyTrash` gilt für den gesamten Bereich und würde genau die oben genannten Einträge erwischen. Das ist genau das, was der Sweep auf keinen Fall tun darf.

#### Bibliotheken, die nicht auf dem zurg-Mount liegen {#libraries-that-are-not-on-the-zurg-mount}

Die Einstellung `autoEmptyTrash` gilt für den ganzen Plex-Server. Wenn du sie für den zurg-Mount ausschaltest, leeren also auch alle anderen Bibliotheken auf dem Server ihren Papierkorb nicht mehr, auch nicht die auf einer lokalen Festplatte oder einem NAS. Der Sweep pro Eintrag kann diese Aufgabe nicht übernehmen, denn ob eine Datei auf einer anderen Festplatte wirklich weg ist, kann zurg nicht bestätigen.

Immer wenn der Sweep Einträge entfernt (`plex_trash_sweep_every_mins` nicht gesetzt, während zurg `autoEmptyTrash` ausgeschaltet lässt, oder auf einen Wert über `0` gesetzt), ruft jeder Durchlauf zusätzlich Plex' eigenes **Empty Trash** für jede Bibliothek-Sektion auf, die etwas im Papierkorb hat und **keinen Speicherort auf, über oder unter `mount_path`** besitzt. So bekommen diese Sektionen zurück, was `autoEmptyTrash` vor zurg für sie erledigt hat. Dabei gelten dieselben Sicherungen wie für den restlichen Sweep: Es läuft nicht, während Plex scannt (das wird direkt davor noch einmal abgefragt), und erst nach dem Datenbank-Snapshot. Eine Sektion bleibt bei einem Durchlauf unberührt, wenn:

- einer ihrer Ordner nicht aufgelistet werden kann oder leer ist, was bei einer ausgehängten Festplatte so aussieht;
- ein Eintrag im Papierkorb noch eine Datei hat, die lesbar ist, oder eine, die zurg nicht lesen kann;
- einer ihrer Ordner auf dem Mount einer anderen zurg-Instanz liegt (eine `version.txt` auf oder über ihm), denn diese Instanz schützt sich selbst.

zurg entfernt Einträge auf einer anderen Festplatte nie einzeln anhand eigener Dateiprüfungen. Eine **gemischte Sektion**, die einen Speicherort auf dem zurg-Mount und einen weiteren woanders hat, bleibt beim Sweep pro Eintrag. Ihre Einträge auf der anderen Festplatte bleiben deshalb im Papierkorb: Gib dieser Festplatte eine eigene Bibliothek oder leere den Papierkorb von Hand. `plex_trash_sweep_max_items`, `plex_trash_sweep_max_percent` und `plex_trash_sweep_min_age_days` gelten nur für den Sweep pro Eintrag. Plex' eigenes Empty Trash leert den Papierkorb der ganzen Sektion auf einmal und kennt keine Altersgrenze. zurg liest jeden Ordner über den Pfad, den Plex speichert. Läuft Plex in einem Container, der andere Pfade sieht als zurg, bleiben diese Sektionen deshalb unberührt. Es werden nur Film- und Serien-Sektionen geleert.

#### zurg weiß bereits, ob etwas zurückkommt {#zurg-already-knows-whether-it-is-coming-back}

Für jede fehlende Datei fragt der Sweep zuerst zurgs eigenen Reparaturstatus ab, bevor er zum Timer greift.

| zurgs Urteil | Der Sweep |
|---|---|
| die Datei ist noch lesbar (die Filter verstecken sie vor dem Mount) | fällt auf das Altersfenster zurück |
| kaputt, und die Reparatur hat noch nicht aufgegeben | **behält den Eintrag**, egal wie lange die Reparatur dauert |
| kaputt mit einem dauerhaft nicht reparierbaren Grund (infringing, invalid, not allowed, …) | **entfernt ihn sofort**, denn Warten bringt ihn nicht zurück |
| kein Urteil: der Torrent ist ganz aus dem Account verschwunden, oder der Pfad lässt sich nicht auflösen | fällt auf das Altersfenster zurück |

Ein Element mit mehreren Versionen wird als Ganzes bewertet: Ist eine Version noch in Reparatur, bleibt der ganze Eintrag erhalten. Ein Eintrag gilt nur dann als tot, wenn alle Versionen tot sind. Ein fehlgeschlagener Abruf ist nie ein Freibrief zum Löschen. Alles, was zurg nicht bestätigen kann, wird wie bisher über das Altersfenster unten behandelt.

#### Das Papierkorb-Symbol ist ein Status, also wartet die Entfernung {#the-trash-icon-is-a-status-so-removal-waits}

Plex kennt drei Zustände, und nur der mittlere fällt als Problem auf:

| Zustand | Was du siehst |
|---|---|
| Aktiv | ein normaler Eintrag, der abspielt |
| **Im Papierkorb** | der Eintrag ist **weiterhin in deiner Bibliothek und wird weiterhin mitgezählt**, ausgegraut mit einem **roten Papierkorb-Symbol**, und lässt sich nicht abspielen |
| Entfernt | nichts — der Eintrag ist komplett aus Plex verschwunden |

Das Papierkorb-Symbol ist der einzige Hinweis, dass Inhalte fehlen. Wenn du den Eintrag entfernst, verschwindet dieser Hinweis gleich mit: Der Eintrag wirkt nicht mehr kaputt, er existiert einfach nicht mehr. Deshalb bleibt ein Eintrag, zu dem zurg kein Urteil hat, unangetastet, bis er `plex_trash_sweep_min_age_days` Tage lang das Symbol getragen hat. In diesem Zeitfenster kannst du ihn sehen und neu beschaffen. Alles, was danach noch kaputt ist, war Müll, den es sich zu entfernen lohnt.

Außerdem ist es eine dritte Sicherheitsebene neben den Limits und dem Mount-Check: Ein vorübergehendes Mount-Problem löst sich lange vor Ablauf des Zeitfensters von selbst.

Die Wartezeit gilt **nur für das Entfernen**. Eine Reparatur bringt ein abspielbares Element zurück in deine Bibliothek, deshalb passiert sie ohnehin beim nächsten Sweep. Warten würde nur bedeuten, dass ein funktionierendes Element ohne Grund das Papierkorb-Symbol trägt.

Keiner dieser Zustände fasst Dateien an. Die Datei war bereits vom Mount verschwunden, und genau das hat den Tombstone ausgelöst. In deinem Debrid-Konto wird nie etwas gelöscht.

#### Wann es sich weigert zu laufen {#when-it-refuses-to-run}

- zurg verwaltet rclone nicht (`rclone_enabled: false`) — es kann für einen Mount, den es nicht besitzt, nicht garantieren, dass er funktioniert. "Die Datei fehlt" bedeutet deshalb nichts.
- rclone läuft nicht, oder der Mount lässt sich nicht lesen. Die Prüfung öffnet und liest eine Datei, statt `stat` aufzurufen, denn ein `stat` wird aus dem Verzeichnis-Cache von rclone beantwortet und meldet noch lange Erfolg, nachdem das Lesen schon nicht mehr funktioniert.
- Plex scannt gerade. Ein laufender Scan entscheidet noch, was fehlt.
- Eine Obergrenze würde überschritten. Das ist der wichtigste Punkt: **Ein Mount, der leer zurückkommt, aber lesbar ist, besteht alle anderen Prüfungen** und lässt die ganze Bibliothek wie gelöscht aussehen. Wird `plex_trash_sweep_max_items` überschritten, bricht die Bereinigung komplett ab und entfernt nichts. Hat eine Bibliothek mehr entfernbare Einträge als ihr Anteil `plex_trash_sweep_max_percent` erlaubt, oder sind alle ihre Einträge entfernbar, behält zurg bei dieser Bereinigung alle davon, während die anderen Bibliotheken weiter bereinigt werden. In beiden Fällen steht das im Log.

Vor dem Entfernen wird immer ein Snapshot angelegt. Schlägt der Snapshot fehl, bricht die Bereinigung ab.

> **So schaltest du es aus:** Setze `plex_trash_sweep_every_mins: 0`. Den Schlüssel einfach zu entfernen ist nicht dasselbe: Dann entscheidet zurg danach, ob Plex seinen Papierkorb selbst leert. Die Änderung wird erst nach einem Neustart von zurg wirksam. Damit wird nur das Entfernen durch zurg abgeschaltet. Damit Plex seinen Papierkorb wieder selbst leert, verwende den Schalter **Let Plex Empty Its Own Trash** im Dashboard oder trage `autoEmptyTrash` in `plex_settings_ignore` ein.

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

Dort legt das Linux-Paket die Datenbank ab. Unter macOS und Windows schreibst du den Pfad vollständig hin, da zurg `~` und `%LOCALAPPDATA%` nicht auflöst. `plex_sqlite_binary` nutzt bereits standardmäßig den Ort, an dem Plex auf dem jeweiligen System installiert wird.

| Plex unter | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Setze einen Windows-Pfad in YAML in einfache Anführungszeichen, damit die Backslashes erhalten bleiben.

> **Verwandte Plex-Einstellung, außerhalb von zurg:** Schalte in Plex unter *Settings → Library → Empty trash automatically after every scan* die Option **aus**. Sie ist in Plex standardmäßig aktiviert und auf einem zurg-Mount riskant: Trifft ein Scan auf einen kurzzeitig nicht lesbaren Mount, löscht Plex die Bibliothek dauerhaft, statt sie im Papierkorb zu belassen, wo sie mit dem Mount wieder auftauchen würde. zurg schaltet diese Option bei der Standardrichtlinie `guard` selbst aus und weist im Dashboard und im Log darauf hin. Wenn deine Dateien zwischen Bibliotheksordnern verschoben werden und du diese Bereinigung wieder brauchst, gibt dir der Schalter **Let Plex Empty Its Own Trash** auf der Konfigurationsseite das Leeren wieder an Plex zurück, auf eigenes Risiko.

### Andere Integrationen {#other-integrations}

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `jellyfin_server_url` | string | `""` | URL deines Jellyfin-Servers. Aktiviert Benachrichtigungen zur Bibliotheksaktualisierung, wenn zurg Änderungen erkennt. Beispiel: `http://localhost:8096` |
| `jellyfin_token` | string | `""` | Jellyfin-API-Token zur Authentifizierung. |
| `emby_server_url` | string | `""` | URL deines Emby-Servers. Aktiviert Benachrichtigungen zur Bibliotheksaktualisierung, wenn zurg Änderungen erkennt. Beispiel: `http://localhost:8096` |
| `emby_token` | string | `""` | Emby-API-Token zur Authentifizierung. |
| `dmm_api_key` | string | `""` | Dein DMM-API-Schlüssel, den [gatekeeper](https://gatekeeper.debridmediamanager.com/) anzeigt, sobald du sponserst. zurg verwendet ihn, um die IMDb-ID von Releases einzutragen, die keine haben (oder nur den Fehlermarker von OpenSubtitles), und zwar nach den genauesten Hinweisen geordnet: der Titel, für den [acquisition](../guides/acquisition.md) das Release geholt hat (der auch seine TMDB- und TVDB-IDs behält), ein `imdb-tt…`-Tag im Releasenamen (beides wird auch ohne Schlüssel gelesen), DMMs Zuordnung des genauen Hashes des Releases, 500 Hashes pro Anfrage, dann DMMs Identifizierung des Releasenamens, so wie ihn die Bibliotheksseite von DMM verwendet, 500 Namen pro Anfrage. Usenet-Releases werden nur anhand des Namens identifiziert. Ein Release, das DMM nicht benennen kann, behält eine leere ID, damit der Plex-Matcher sie ausfüllen kann. Eine ID, die zurg selbst gesetzt hat (nicht von Hand und nicht aus einem Grab), wird einmal pro Woche, beim Start und im Zehn-Minuten-Platzierungsdurchlauf mit DMMs Zuordnung des genauen Hashes des Releases verglichen und übernimmt DMMs Antwort, wenn DMM einen anderen Titel nennt und DMMs Platzierung die Antwort als sicher ausweist: DMM nennt den Titel der Antwort und platziert sie als sich selbst, und entweder platziert sich die alte ID als derselbe Titel (die ID einer Episode als die ihrer Serie), oder der Releasename platziert sich als die Antwort, von der Art der alten ID, während sich die alte ID als sie selbst platziert und die beiden nicht Titel gleichen Namens im Abstand von einem Jahr sind. Andernfalls bleibt die ID erhalten, sodass ein Release niemals zu einem Remake, Reboot oder Film gleichen Namens verschoben wird, nicht von der ID einer Serie zu der eines Arcs und auch nicht von einem Film zu einer Serie. DMMs Zuordnung gewichtet die Behalten- und Verwerfen-Urteile seiner Nutzer, sodass eine zunächst falsch geratene ID korrigiert wird, sobald DMM es besser weiß. Ein von acquisition geholtes Release wird außerdem nur anhand seines Namens bei DMM abgefragt: Nennt DMM es als einen anderen Titel als den, für den es geholt wurde, und sind die beiden weder beide Filme noch Titel gleichen Namens, gibt zurg dem Release die ID, die DMM nennt, und platziert es als diesen Titel. Mit einem Sponsor-Schlüssel fragt eine Analyse bei DMM außerdem nach den Mediendetails, die andere zurgs bereits für den Hash eines Releases geteilt haben, und übernimmt sie für jede Datei, deren Pfad und Größe übereinstimmen, anstatt sie mit ffprobe herunterzuladen. Nur mit einem Sponsor-Schlüssel teilt und verwendet zurg Probes auch für Usenet-Dateien und Archivmitglieder wieder. Es sendet den ursprünglichen Basisnamen, die exakte dekodierte Größe, Stream-Details und einen Inhaltsschlüssel. Die Wiedergabe-URL und der benutzerdefinierte Name werden weggelassen. Der Schlüssel ist der Torrent-Info-Hash bei einem Torrent-Archiv oder ein Hash der Message-ID des ersten Artikels bei Usenet. Usenet-Archive verwenden den Schlüssel des ersten Teils. DMM behält das erste Ergebnis für jeden Schlüssel und jede Größe. zurg bündelt bis zu 100 Probes pro Anfrage und sendet höchstens sechs Anfragen pro Minute. Ist `rex_url` oder `magic.placement` gesetzt, bittet zurg DMM außerdem, jedes Release zu platzieren, 100 Releases pro Anfrage: ob es ein Film oder eine Serie ist, die IMDb- und TMDB-IDs des Films bzw. der Serie (und die TVDB-ID einer Serie), sowie die TMDB-Staffel und -Episode jedes Videos, mit der TMDB-ID der Episode und, sofern DMM sie kennt, ihrer TVDB-ID (oder ihrer IMDb-ID, wenn TVDB keine hat), anhand derer rex die Episode in Plex findet. Der Torrent-Manager zeigt die Platzierung jedes Releases mit einer Schaltfläche Place again an und listet unter seinem Filter Unplaced auf, was nichts platziert hat. Dort fragt **Hold 5s: Place N Visible Again** alle angezeigten Releases in einem Durchlauf im Hintergrund erneut ab. Eine Leiste dort und auf dem Dashboard zählt platzierte, nicht platzierte und wartende Releases, während ein Durchlauf läuft. Ist `rex_url` gesetzt, sendet zurg die Platzierung mit jeder Datei an rex, damit rex eine Episode dort einordnen kann, wo TMDB sie führt, statt die Nummer aus ihrem Namen zu lesen. Eine Aktualisierung platziert die Releases, die sie hinzufügt, bevor sie diese einordnet, innerhalb derselben Minute, in der sie auf deren IDs wartet. Jede Platzierungsanfrage wird 10 Sekunden lang abgewartet, bzw. 25 Millisekunden pro Datei bei einem großen Release, damit nicht eine von hunderten Episoden abgebrochen wird. Der Start platziert den Rest der Bibliothek, und alle zehn Minuten platziert zurg, was sich geändert hat, darunter neue Releases: ein Release, das einer anderen ID zugeordnet oder von seinem Konto umbenannt wurde, oder eines mit Dateien, nach denen DMM nicht gefragt wurde, etwa eine Datei, die du umbenannt hast. Ein Release, das DMM nicht benennen konnte, oder ein Video, dessen Nummer es nicht bestimmen konnte, wird einen Tag später erneut abgefragt. Ein Release, dessen Videos in Archiven liegen, wird anhand der Archivmitglieder platziert: Bis der laufende Parser eine Archivgruppe aufgelistet hat, wird ein Release, das kein Video zeigt, nicht abgefragt und behält seine Platzierung. Bei Usenet listet zurg solche Gruppen im Hintergrund auf, auch wenn ein älterer Parser sie ohne Benennung eines Videos aufgelistet hat. Ist keine der beiden Optionen gesetzt, wird nichts platziert, und die Platzierungsspalte des Torrent-Managers sagt das auch. Ohne diesen Schlüssel oder solange DMM ihn ablehnt, platziert zurg jedes Release selbst anhand seines Namens: den Titel über DMMs offene Titelsuche, eine Suche pro Sekunde für jeden Titel, und Staffel und Episode einer Serie anhand ihrer Dateinamen (`S01E02`, `1x02`). Dabei findet es weniger Titel als DMM und nummeriert Episoden so, wie die Dateien sie benennen, nicht so, wie TMDB es tut, was bei Anime und langen Serien abweicht. Eine IMDb-ID, die du als External ID eines Releases setzt, wird als sein Titel übernommen, statt zu suchen. Ein Name ohne Jahr, Episode oder Qualitätsangabe am Ende seines Titels wird nicht gesucht, und ein Name, der nichts platziert hat, wird nicht erneut gesucht. Ein abgelehnter Schlüssel wird einen Tag später erneut versucht. Sobald DMM ihn annimmt, platziert DMM diese Releases erneut. Gewöhnliche Torrent-Snapshots und die Hash- und IMDb-ID-Paare, die der Plex-Matcher findet, gehen mit oder ohne diesen Schlüssel an DMM. Ist er konfiguriert, sind sie mit ihm versehen. Der Schlüssel liest außerdem deine [DMM-Wunschliste](../guides/acquisition.md#dmm-wanted-list) und holt, was darauf steht. Wenn nirgends ein Indexer eingetragen ist, durchsucht acquisition DMMs eigene Usenet- und Torrent-Indexer. |

Bei einer Filmsammlung, deren Videodateinamen eigenständige Jahreszahlen tragen und keine expliziten Episodenmarkierungen haben, identifiziert die rex-Platzierung jeden Film anhand seines eigenen Dateinamens, statt allen Dateien die ID des ersten Films der Sammlung zu geben. Bestehende Platzierungen auf Release-Ebene werden beim normalen Platzierungsdurchlauf erneut geprüft. Es ist nicht nötig, den Torrent zu löschen oder neu hinzuzufügen. Ohne Sponsor-Schlüssel verwendet jeder Film dieselbe exakte Titel-/Jahr-Suche wie ein gewöhnlicher Film. Ein Film, der in diesen Suchergebnissen fehlt, bleibt daher unidentifiziert, statt sich die ID eines anderen Films zu leihen.

Eine vollständige Blu-ray-Disc-Kopie, die als ein Film platziert wird (ein Ordner `BDMV/STREAM` mit `.m2ts`-Streams), wird einmal als dieser Film an rex übergeben: Enthält ein Stream mindestens die Hälfte des Videos des Releases, wie `__movies__` ihn einordnet, ist dieser Stream der Film, und die anderen Streams sind seine Extras (`kind: extra`, `extra_type: other`). So zeigt rex einen Film mit ihnen als Clips, statt eine Zeile pro Stream. Eine Disc, die ihren Film in viele kurze Segmente zerschneidet, ein Paket aus mehreren Filmen oder ein Film in zwei oder drei Teilen wird wie bisher behandelt.

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. Wiedergabe & Dateistruktur {#3-playback--file-structure}

Steuert, welche Dateien dein Medienserver sieht und wie Inhalte gestreamt werden.

### Streaming-Modus {#streaming-mode}

| Option | Type | Default | Beschreibung |
|--------|------|---------|--------------|
| `disable_stream_proxy` | bool | `false` | Wenn true, leitet ein **Mount**-Lesevorgang auf die eigene Download-URL des Kontos weiter, statt über zurg zu laufen. Der Client muss den Anbieter dann direkt erreichen. **TorBox-URLs enthalten den vollständigen API-Schlüssel: nur für Clients aktivieren, denen Sie diesen Schlüssel geben würden.** Wird für lokal zusammengesetzte Daten wie Usenet ignoriert. |
| `redirect_providers` | list | `[]` | Die gleiche Weiterleitung nur für die aufgelisteten Anbieter – jeder Eintrag ist ein Anbietertyp (`torbox`, `realdebrid`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`) oder der `name` eines Kontos – der Rest wird weiterhin proxied. Real-Debrid markiert ein Konto, dessen Links gleichzeitig von mehreren Adressen geöffnet werden; ein geteilter Mount kann daher Real-Debrid proxien und trotzdem TorBox-Links ausgeben. Ein TorBox-Link enthält den API-Schlüssel des Kontos, d. h. ein Client, der die Weiterleitung erhält, besitzt den Schlüssel; TorBox-Links nur an Clients geben, denen Sie den Schlüssel geben würden. Ein Typ umfasst jedes Konto dieses Typs, und ein Konto ohne `name` wird nach seinem Typ benannt, sodass `[realdebrid]` jedes Real-Debrid-Konto weiterleitet. `disable_stream_proxy: true` leitet unabhängig davon alle Anbieter weiter, und ein lokal bereitgestelltes Backend wird nie weitergeleitet. Wie `disable_stream_proxy` betrifft dies nur Mount-Lesevorgänge: Eine `.strm`-Datei wird immer mit dem eigenen Link des Anbieters beantwortet, sodass eine über `.strm`-Dateien bereitgestellte Bibliothek davon nichts hat (siehe [Was `disable_stream_proxy` erreicht und was nicht](#what-disable_stream_proxy-does-and-does-not-reach)). |
| `serve_strm_files` | bool | `false` | Wenn true, stellt zurg im WebDAV-Mount `.strm`-Dateien anstelle der eigentlichen Videodateien bereit. Jellyfin, Emby und Kodi lesen die `.strm`-Datei, um die Streaming-URL zu erhalten. Die Film- und Serienbibliotheken von Plex spielen `.strm`-Dateien überhaupt nicht ab. Lassen Sie diese Option für Plex daher ausgeschaltet und richten Sie die Bibliotheken stattdessen auf die gemounteten Videodateien aus, am besten `__magic__/__movies__` und `__magic__/__shows__`, die [`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) unter Namen ablegt, die Plex zuordnen kann. **Wichtig:** Ist die Option aktiviert, werden die eigentlichen Videodateien ausgeblendet und durch `.strm`-Einträge ersetzt. |
| `save_strm_files` | bool | `false` | Wenn true, schreibt zurg `.strm`-Dateien in ein Verzeichnis `strm/` neben der zurg-Binärdatei. Nützlich für Setups, in denen Sie dauerhafte STRM-Dateien auf der Festplatte haben möchten (z. B. für den manuellen Import in einen Medienserver). Für die URLs in den Dateien wird `base_url` verwendet. Nur Dateien, die ein Player öffnen kann – erkannte Video- und Audiodateien sowie alles, was `addl_playable_extensions` nennt –, erhalten eine `.strm`-Datei; Untertitel, Poster, NFOs und PAR2-Volumes bleiben daher außen vor, und alle, die eine ältere Version dort abgelegt hat, werden beim nächsten Durchlauf der Veröffentlichung entfernt. Eine `.strm`, deren URL nicht mehr passt, weil `base_url` geändert wurde oder eine ältere Version sie geschrieben hat, wird beim nächsten Start direkt überschrieben, oder sofort, wenn `base_url` im Dashboard geändert wird. Dateien, die bereits passen, bleiben unberührt, damit ein Medienserver den gesamten Ordner nicht bei jedem Scan erneut einliest. |
| `strm_placed_names` | bool | `false` | Zusammen mit `save_strm_files`, `magic.placement` und einem `dmm_api_key` eines Sponsors wird außerdem für jede Veröffentlichung eine `.strm`-Datei gespeichert, die [`__magic__`-Dateien nach Titel](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) abgelegt sind, unter den Namen, unter denen sie einsortiert wurden, mit der zugehörigen `.nfo` daneben: `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` und `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm` (`__anime__` ebenfalls, mit `magic.anime`). Richten Sie eine Jellyfin- oder Emby-Filmbibliothek auf `strm/__magic__/__movies__` und eine Serienbibliothek auf `strm/__magic__/__shows__` aus, statt auf das gesamte `strm/`, das außerdem jede Veröffentlichung unter ihrem eigenen Namen enthält. Jede `.strm` enthält die URL, die auch die nach Veröffentlichung benannte Datei enthält, und der Baum folgt den sortierten Ordnern: Ein neu einsortierter Titel wird verschoben, eine bessere Veröffentlichung übernimmt einen Namen, eine über den Mount gelöschte Datei oder eine Veröffentlichung, die die Bibliothek verlässt, verliert ihre `.strm`, und ein dadurch leer gewordener Ordner wird entfernt. Was nichts einsortiert hat, bleibt nur in den nach Veröffentlichung benannten Ordnern, und eine Datei, die ein Medienserver hier speichert (Artwork, eigene `.nfo`), bleibt unberührt. Ausgeschaltet oder ohne `magic.placement` bzw. mit fehlendem Schlüssel wird der Baum beim nächsten Start entfernt. Zwei Veröffentlichungen desselben Films oder derselben Episode ergeben eine einzige `.strm`, die der besseren Veröffentlichung, wie in `__magic__`. |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**Halten Sie Mount-Lesevorgänge proxied (der Standard) für gemeinsame Debrid-Wiedergabe.** Real-Debrid verfolgt die öffentliche IP jedes Downloaders; die Nutzung eines Kontos über mehrere IPs führt zu einer Warnung wegen Weitergabe, selbst wenn der Download gelingt. Halten Sie jede Nutzung dieses Kontos auf einer öffentlichen IP, einschließlich Server-Prüfungen und Konvertierungen, nicht nur Player-Downloads. TorBox-Download-URLs enthalten den vollständigen API-Schlüssel in `?token=`, daher gewährt eine Weiterleitung jedem Client und jedem geteilten Benutzerkonto Zugriff, einschließlich des Löschens; Player-Logs und der Browserverlauf können ihn speichern. Geben Sie TorBox-Links nicht an nicht vertrauenswürdige Clients.

Diese Risiken gelten sowohl für Mount-Weiterleitungen mit `disable_stream_proxy: true` als auch für `/strm/`-Weiterleitungen. Das Belassen von `disable_stream_proxy: false` macht die `.strm`-Wiedergabe **nicht** proxied oder sicher für die gemeinsame Nutzung über das Netz.

#### Was `disable_stream_proxy` erreicht und was nicht {#what-disable_stream_proxy-does-and-does-not-reach}

Es regelt den Mount. Auf keinem Backend erreicht es den `/strm/`-Endpunkt:

| Zugriff über | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| Mount, Proxy an (Standard) | über zurg weitergeleitet | weitergeleitet |
| Mount, Proxy aus | `302` zur URL des Kontos | weitergeleitet — es gibt keine URL, zu der umgeleitet werden könnte |
| Eine `.strm`-Datei, egal welche Einstellung | `307` zur URL des Kontos | weitergeleitet |

Eine `.strm`-Datei wird von einem Player geöffnet, mit dem zurg keine Sitzung hat. Der Endpunkt kann daher nur eine URL liefern, die der Player selbst abrufen kann. Schaltet man den Proxy ein, läuft dieser Verkehr nicht wieder über zurg. Das sollte man wissen: Zugriffe, die über `.strm`-Dateien kommen, werden nicht in der Bandbreitenstatistik erfasst, es gibt kein Failover auf ein anderes Konto während der Wiedergabe und keine Erkennung defekter Links. Bei einem Mount-Zugriff ist all das vorhanden. Eine Bibliothek, die hauptsächlich über `.strm`-Dateien läuft, wird daher durch `disable_stream_proxy` in keinem der beiden Fälle viel davon spüren.

`serve_strm_files` und `disable_stream_proxy` sind unabhängig voneinander, anders als in älteren Versionen dieser Seite behauptet. Eine `.strm`-Datei wird als Text ausgeliefert, bevor überhaupt über das Streaming entschieden wird. Beide Optionen können deshalb gemeinsam aktiviert sein. Ist allerdings `serve_strm_files` eingeschaltet, kommt jede Wiedergabe am `/strm/`-Endpunkt an, also genau in der Zeile der Tabelle, in der `disable_stream_proxy` nichts ändert.

Beim Lesen einer eingebundenen `.strm`-Datei prüft zurg zuerst den erzeugten Dateinamen. Zum Beispiel öffnet `Interview.strm` die Datei `Interview.mkv`, auch wenn im selben Ordner `Interview 2.mkv` liegt. Ältere Links, die den vollständigen Medien-Dateinamen oder ein kürzeres Präfix verwenden, funktionieren weiterhin, solange sie genau eine Datei eindeutig bestimmen. Erzeugen zwei Dateien denselben Linknamen, sollte man vor dem Öffnen des Links einer der beiden Dateien einen eigenen Namen geben.

### Dateifilterung & Erkennung {#file-filtering--detection}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | Dateiendungen, die zurg zusätzlich zu den eingebauten Video-/Audioformaten als abspielbare Medien behandeln soll. Punkte, Anführungszeichen und Groß-/Kleinschreibung werden vom Dashboard vereinheitlicht. Füge Endungen wie `m3u` oder `cbz` hinzu, wenn du diese Dateien sichtbar und auswählbar haben willst. |
| `force_select_playable_files` | bool | `false` | Wenn true, wählt zurg automatisch alle abspielbaren Dateien in einem Torrent aus, auch wenn sie ursprünglich nicht ausgewählt waren. Funktioniert sowohl mit den eingebauten Video-Endungen als auch mit `addl_playable_extensions`. Nützlich, wenn Torrents nicht ausgewählte Videodateien enthalten, auf die du zugreifen willst. |
| `delete_torrent_if_extensions_found` | list | `[]` | Wenn eine Datei im Torrent eine dieser Endungen hat, wird der gesamte Torrent von RD gelöscht. Nützlich, um Torrents automatisch zu entfernen, die unerwünschte Inhalte enthalten, wie `.rar`-Archive (nicht die von RD entpackten) oder `.zipx`-Dateien. |
| `stream_compressed_archives` | bool | `true` | Stellt eine Datei, die in einem komprimierten Archiv verpackt ist, bereit, indem sie beim Lesen dekodiert wird. Der Decoder hält ein begrenztes Fenster im Speicher. Setze `false`, um komprimierte Archive abzulehnen, so wie es ältere Builds getan haben. |

Eingebaute abspielbare Formate sind `.avi`, `.flv`, `.m2ts`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpg`, `.mpeg`, `.ts`, `.webm`, `.wmv`, `.mp3`, `.flac`, `.m4a` und `.m4b`.

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### Metadaten & Benennung {#metadata--naming}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `retain_folder_name_extension` | bool | `false` | **Veraltet, wird entfernt.** Wenn true, ist der Ordnername der `Name` des Accounts, unverändert mit Endung, statt `OriginalName` mit abgeschnittenem `.mp4` bzw. `.mkv` am Ende. Das gilt nur dort, wo `Name` `OriginalName` als Teilstring enthält. Überall sonst wird trotzdem abgeschnitten. `retain_rd_torrent_name` wird zuerst geprüft und überdeckt diese Option komplett. |
| `retain_rd_torrent_name` | bool | `false` | **Veraltet, wird entfernt.** Wenn true, ist der Ordnername der `Name` des Accounts (Real-Debrids `filename`). Wenn false, ist es `OriginalName` (`original_filename`), also der Name, den der Torrent selbst angibt. Das ist bei einem Pack mit nur einer ausgewählten Datei wichtig: Real-Debrid reduziert `filename` auf den Basisnamen dieser einen Datei, während `original_filename` beim Pack-Namen bleibt. Also **gibt `false` den Pack-Namen aus und `true` den Namen der einzelnen Datei**. |
| `ignore_renames` | bool | `false` | Wenn true, ignoriert zurg alle Rename-Metadaten in Torrents und verwendet die ursprünglichen Dateinamen. Aktiviere das, wenn umbenannte Dateien beim Abgleich durch deinen Medienserver Probleme machen. Nicht veraltet. |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

Beide veralteten Flags legen die Bibliothek anhand von `Name` ab, den der Account unter zurg nachträglich umschreibt. Die Standardwerte nutzen dagegen den Namen, den der Torrent selbst angibt, und der Account lässt diesen in Ruhe. Wenn du eine der Optionen setzt, schreibt zurg beim Start eine Warnung ins Log. Auf einer Instanz, die Sonarr oder Radarr vorgeschaltet ist (also mit einem `sabnzbd:`- oder `qbittorrent:`-Block), sind die Standardwerte die einzig richtigen. Ein Zugriffsschlüssel, der sich nach einem Import ändert, lässt das Release verloren gehen. Das Verhalten bleibt in dieser Version unverändert: Bei niemandem ändern sich Ordnernamen. `docs/naming.txt` enthält alle Namensregeln.

### Schreibvorgänge im Mount {#mount-writes}

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `dav_allow_rename` | bool | `true` | Bei false wird ein WebDAV-MOVE über den Mount mit 403 abgelehnt. Standardmäßig eingeschaltet: Das Umbenennen eines Torrents oder einer Datei ist genau der Zweck des beschreibbaren Mounts, und dabei geht nichts verloren. |

**Ein WebDAV-DELETE über den Mount wird immer ausgeführt – dafür gibt es keinen Schlüssel.** Er entfernt eine Datei aus der Bibliothek und, sobald nichts mehr übrig ist, das Release aus jedem Debrid-Konto, das es hält. Überlege dir genau, was das kostet, bevor du einen Schreibprogramm auf den Mount loslässt: rclone schreibt eine überschriebene Datei als DELETE gefolgt von PUT, also löscht alles, was eine Datei an Ort und Stelle neu schreibt (ein `.nfo`-Writer, ein Trickplay-Durchlauf, ein \*arr-Umbenennen oder ein versehentliches `touch`), Inhalt statt ihn zu ersetzen. Und der Mount nutzt die eigenen Zugangsdaten von rclone, weshalb die Authentifizierung die beiden Fälle nicht unterscheiden kann. Nur wenn die PUT-Hälfte abgelehnt wird, bleibt die Sequenz unbemerkt unvollständig. `mount_read_only: true` ist das, was verhindert, dass ein Delete überhaupt bei zurg ankommt.

Eine abgelehnte Schreiboperation antwortet mit **403** und protokolliert den Konfigurationsschlüssel, der sie erlauben würde. So erfährt ein Client, dessen Schreibvorgang nicht mehr funktioniert, in `logs/zurg.log`, warum.

Eine Nebenwirkung solltest du kennen: Wenn ein Programm über den FUSE-Mount schreibt, behält der VFS-Cache von rclone die geänderte Kopie und wiederholt den abgelehnten Upload mit Backoff. Bis dieser Cache-Eintrag verworfen wird, zeigt der Mount die lokal veränderte Datei – die Datei auf dem Server bleibt die ganze Zeit unverändert. `mount_read_only: true` vermeidet das komplett, weil der Schreibvorgang schon im Kernel fehlschlägt, bevor rclone etwas cacht.

```yaml
dav_allow_rename: true
```

Siehe auch `mount_read_only`, das den Kernel das Schreiben ablehnen lässt, bevor es zu zurg gelangt.

### Cache für Verzeichnislisten {#directory-listing-cache}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | Wenn true, wird jede Verzeichnisliste bei jeder Anfrage von Grund auf neu gerendert. Lass es aus: Mit diesem Wert rendert ein `PROPFIND Depth:1` von `__all__` jedes Mal die gesamte Bibliothek neu, gemessen 59 ms für 6,120 Releases, 121 ms für 2,636 Usenet-Releases, 148 ms für `__magic__/__all__`. Und ein Medienserver-Scan fragt immer wieder dieselbe Liste ab. |

```yaml
disable_listing_cache: false
```

Der Cache speichert das letzte Rendering jedes obersten Verzeichnisses, und zwar eines pro Mount-Variante (`/dav`, `/infuse`, `/http`). Er gibt es zurück, bis sich die Bibliothek ändert. Was als Änderung gilt, ist kein Rätselraten: Es ist genau die Menge an Ereignissen, die rclone ohnehin dazu bringt, seine eigene zwischengespeicherte Kopie derselben Liste zu vergessen. Dazu gehören ein hinzugefügtes, entferntes, umbenanntes oder neu einsortiertes Release sowie eine Datei, die kaputtgeht oder wieder heilt. rclone hält diese Listen **zwölf Stunden** lang. Eine hier ausgelieferte Liste ist also nie älter als die, die der Mount ohnehin ausliefert. Zur Sicherheit gibt es zusätzlich eine harte Obergrenze von 60 Sekunden.

`__magic__/__all__` ist der Spiegel und die einzige Liste im Namespace, die sich zum Cachen lohnt, weil die Wurzel darüber nur den Spiegel und ein paar Zeilen enthält. Diese Liste verfolgt außerdem das gespeicherte Layout. Ein \*arr-Import invalidiert daher nur diese eine Liste und lässt das Rendering aller anderen Verzeichnisse unverändert. `__downloads__` und `Depth: 0`-Anfragen werden gar nicht gecacht.

Antworten enthalten einen `X-Zurg-Listing: hit`- oder `miss`-Header, damit du eine laufende Installation messen kannst:

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`, ein Verzeichnis, das du organisieren kannst {#__magic__-a-directory-you-can-organise}

Jeder andere Ordner ist ein gespeicherter Filter — ein Release liegt in `movies`, weil es zum Filter „movies“ passt — daher gibt es in der Bibliothek keinen Ort, an dem man etwas *ablegen* könnte. `__magic__` ist die Ausnahme: `__magic__/__all__` ist eine exakte Kopie von `__all__`, und der Ordner direkt daneben gehört dir. Alles kann aus dem Spiegel an eine beliebige andere Stelle im Namensraum verschoben werden. Ein Verschieben schreibt eine Zeile in `data/magic.journal` um, die dann in `data/magic.json` zusammengeführt wird; es werden keine Bytes verschoben, kein Torrent umbenannt, und die Zeilen sind über den Inhalts-Hash des Releases verknüpft. Eine Reparatur, die das Release neu aufbaut, verliert also nicht, wohin du etwas gelegt hast. Dadurch können Radarr und Sonarr per Umbenennen statt per Kopieren importieren.

Die vollständige Beschreibung, einschließlich dessen, was eine Reparatur übersteht und was jede Ablehnung bedeutet, findest du in [docs/magic.md](../guides/magic.md).

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `magic.enabled` | bool | `false` | Ob `__magic__` überhaupt bereitgestellt wird. Standardmäßig aus: Es ist ein beschreibbarer Baum, und ein \*arr, der auf das falsche Root-Verzeichnis zeigt, kann eine Bibliothek umorganisieren. Ohne verschobene Einträge liest sich das eigene `__all__` genauso wie das der Bibliothek. |
| `magic.placement` | bool | `false` | Mit einem `dmm_api_key` eines Sponsors werden alle Releases, die Sonarr und Radarr nicht verarbeiten, nach dem, wie DMM sie eingeordnet hat, in `__movies__` und `__shows__` abgelegt, als eigene Platzierungen. Dadurch verschwinden sie aus `__all__` (siehe [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Standardmäßig aus, damit ein Tool, das `__all__` liest, seine Releases weiterhin findet. Wird es wieder ausgeschaltet, nimmt der nächste Start jedes von zurg abgelegte Release zurück und listet es wieder in `__all__`; was ein \*arr oder ein Client abgelegt hat, bleibt erhalten. Erfordert einen Neustart. |
| `magic.anime` | bool | `false` | Mit `magic.placement` werden Serien, die DMM als Anime eingeordnet hat (TMDB führt sie als Animation, auf Japanisch, aus Japan), nach `__anime__` statt `__shows__` abgelegt, damit ein Medienserver sie in einer eigenen Bibliothek führen kann (siehe [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Filme, auch Anime-Filme, bleiben in `__movies__`. Wird die Option ein- oder ausgeschaltet, wandern diese Serien zwischen `__shows__` und `__anime__` und damit zwischen den Bibliotheken deines Medienservers. Ohne `magic.enabled` und `magic.placement` bewirkt sie nichts, und zurg weist beim Start darauf hin. Erfordert einen Neustart. |
| `magic.allow_delete` | bool | `false` | Ist sie auf true gesetzt, löscht ein DELETE auf eine **Datei** unter `__magic__` auch den Inhalt, so wie ein DELETE auf dem eigentlichen Mount es immer tut. Standardmäßig versteckt ein Löschen nur: Der Eintrag verschwindet aus `__magic__`, bleibt aber in `__all__` und in jedem Filterordner. Ein Release-Ordner oder ein Verzeichnis löscht unabhängig von dieser Einstellung nie Inhalte — Sonarr entfernt nach jedem Import den Job-Ordner. Das Löschen eines Videos oder eines Eintrags in einem Archiv löscht auch das gesamte Release, sobald nichts mehr unter `__magic__` einen seiner Teile verwendet. |
| `magic.sidecar_max_mb` | int | `32` | Die größte einzelne Datei, die kein Video- oder Audiodatei ist und die ein Client nach `__magic__` per `PUT` schreiben darf. Darüber wird der Schreibvorgang mit **413** abgelehnt. Medien werden unabhängig von ihrer Größe angenommen: Ein \*arr, der per Kopieren importiert, würde beim Ablehnen die Datei verlieren (siehe unten). |
| `magic.sidecar_budget_mb` | int | `2048` | Die größte Größe, die der gesamte Sidecar-Baum erreichen darf. Darüber wird ein Schreibvorgang mit **507 Insufficient Storage** abgelehnt. Das sagt mehr als 413: Wenn du etwas löschst, gelingt dieselbe Anfrage. Die Summe wird beim Start durch Durchlaufen des Baums ermittelt, damit ein Neustart einem bereits vollen Baum keinen Platz zurückgibt, und vor jeder Ablehnung erneut — der Baum ist dasselbe Verzeichnis `data/local`, in das auch zurgs eigener Mount schreibt, daher darf eine dort hinter zurgs Rücken entfernte Datei nicht weiter angerechnet werden. Null oder ein negativer Wert nimmt den Standard; eine Obergrenze abzuschalten ist nicht möglich. |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` gilt hier nicht, ebenso wenig der ungesicherte Löschpfad des Mounts. Diese betreffen die Routen, die Inhalte des Debrid-Kontos umbenennen oder zerstören; ein Schreibvorgang unter `__magic__` erreicht kein Konto. `mount_read_only: true` setzt trotzdem alles außer Kraft, und zwar auf Kernel-Ebene.

Zwei Dinge sind erwähnenswert. Die Filterordner bleiben absichtlich unverändert: Ein Release, das du innerhalb von `__magic__` verschoben hast, liegt weiterhin unter seinem ursprünglichen Namen in `recent` und `movies`. Richte deinen Medienserver also auf `__magic__` **oder** auf die Filter, nicht auf beides. Und alles, was neu in den Mount geschrieben wird (eine `.nfo`, ein Untertitel, ein Poster), landet in zurgs eigenem `data/local` und wird in die Auflistung eingeblendet. Deshalb funktionieren Begleitdateien neben einem Release einfach so.

#### Begleitdateien und wofür die beiden Obergrenzen da sind {#sidecar-files-and-what-the-two-caps-are-for}

Der eingebettete Mount ist ein Union, dessen erster Upstream `data/local` ist. Wenn ein Programm eine neue Datei auf dem Mount anlegt, schreibt rclone sie dorthin, und zurg wird nie gefragt. Begrenzt wird dieser Baum nicht – es sei denn, [`union_writable: server`](#rclone-settings) dreht die Reihenfolge des Union um. Dann kommt das Anlegen als `PUT` bei zurg an und wird außerhalb von `__magic__` abgelehnt; innerhalb von `__magic__` ist es durch die beiden Grenzen begrenzt, außer bei Medien. Eine Video- oder Audiodatei, die größer als `sidecar_max_mb` ist, wird angenommen und nicht auf `sidecar_budget_mb` angerechnet. Eine kleinere muss nur in dieses Budget passen. rclone hat dem \*arr bereits gemeldet, dass die Kopie angekommen ist. Ein abgelehnter Upload blieb deshalb im Schreib-Cache, war nach einem Neustart verschwunden, und der \*arr hat die Episode wieder entfernt. Eine Kopie einer Datei, die die Bibliothek enthält, wird innerhalb von Minuten zu einer Platzierung umgewandelt, wenn sie größer als `sidecar_max_mb` ist, mit [einigen Ausnahmen](../guides/magic.md#copies-an-arr-made-instead-of-moving), genau wie bei der Standardreihenfolge. Die [Speicherplatzprüfungen](cli.md#zurg-doctor) von `zurg doctor` warnen vor dem Rest.

Bei der Standardreihenfolge gelten die beiden Grenzen für die andere Art von Client: einen, der `/dav` direkt einbindet, ohne ein Union davor. Diese senden zurg das `PUT`, und zurg schreibt den Body nach `data/local/__magic__/<path>` – genau das Verzeichnis, das der Union ausliefert. So zeigen beide Ansichten ein Verzeichnis statt zweier. Ohne Grenze wäre das ein allgemeiner Dateispeicher, der über WebDAV erreichbar ist. Genau das sollen `sidecar_max_mb` und `sidecar_budget_mb` für alles außer Medien verhindern.

Aus dem, was `__magic__` ist, folgen zwei Regeln. Beide Ablehnungen können ein Client sehen:

- **Der Spiegel gehört der Bibliothek.** `__magic__/__all__` und die Release-Ordner direkt darin werden berechnet. Ein `MOVE`, `MKCOL` oder `DELETE` darauf ergibt **403**, denn eine Zeile dort wäre eine zweite Adresse für ein Release, das bereits eine hat. Tiefer liegt der eigene Ordner eines Releases, und dort ist ein Schreibvorgang so gewöhnlich wie überall sonst. Dorthin legt ein \*arr die `.nfo` neben einer Datei, die er importiert hat.
- **Nichts, wofür die Bibliothek antwortet, darf überschrieben werden.** Ein Release-Ordner, ein Eintrag darin und ein Pfad, auf dem eine Verschiebung etwas platziert hat, werden alle aus der Bibliothek gerendert. Ein `PUT` oder `MOVE` einer echten Datei auf einen davon ergibt deshalb **403**. Dazu gehört ein Name in einem Release-Ordner, den das Release nicht hat: Die Auflistung des Ordners gehört dem Release, eine dort eingefügte Datei würde also von niemandem aufgelistet.
- **Eine Platzierung zerstört nie eine echte Datei.** Das Verschieben von etwas, das die Bibliothek enthält, auf einen Pfad, den eine Sidecar-Datei belegt, wird abgelehnt statt sie zu überschreiben, auch mit `Overwrite: T`. Dasselbe gilt für ein Verzeichnis mit echten Dateien, das umgekehrt verschoben wird: Es darf nicht auf einen Pfad umbenannt werden, für den die Bibliothek antwortet. Seine Dateien lägen sonst in einem Ordner, der nur das Release auflistet und sonst nichts.

Ein `DELETE` einer Sidecar-Datei löscht sie tatsächlich. Das ist der einzige Fall in `__magic__`, in dem ein Löschen kein Grabstein ist. Ein Grabstein verbirgt einen Eintrag, den die Bibliothek anderswo noch hält. Die Bytes einer Sidecar-Datei liegen dagegen nur in `data/local`.

#### Die Seite `__magic__` {#the-__magic__-page}

Die Dashboard-Seite hat eine eigene Seite für den Namespace unter `/magic/`. Sie ist über die Schnelllinks des Dashboards erreichbar, sobald `__magic__` konfiguriert oder bereitgestellt ist. Dort ist die Tabelle sichtbar, und nur dort sind zwei ihrer Zustände überhaupt erreichbar.

Die Seite zeigt, wie viele Zeilen gespeichert sind (Platzierungen, Grabsteine und Verzeichnisse, jeweils getrennt gezählt), wie viel Platz das Journal und der Snapshot auf der Festplatte belegen, wie viel von `sidecar_budget_mb` der Sidecar-Baum belegt, und die Größe des gesamten `data/local`. Auf diese letzte Zahl sollte man achten: Ein Client, der kopiert statt zu verschieben, legt die Bytes dort ab. Wenn `data/local` auf Gigabytes anwächst, importiert etwas auf die falsche Weise. Die Zeilen selbst sind nach Release gruppiert. Eine sehr große Tabelle wird auf der Seite gekürzt, und dort steht, um wie viel. Die Zählungen darüber beziehen sich immer auf die gesamte Tabelle.

Die Liste der gespeicherten Zeilen zeigt die ersten tausend Zeilen. Ein \*arr hinterlässt bei jedem Import einen Grabstein, deshalb liegen bei einer aufgeräumten Bibliothek die meisten Zeilen jenseits dieser Grenze. Ein Suchfeld auf den Seiten mit gespeicherten und verwaisten Zeilen findet ein einzelnes Release anhand des Namens, eines Pfads auf dem Mount oder seines Hashs. Es listet jede Zeile auf, die zu diesem Release gespeichert ist, mit ihren Schaltflächen. `data/magic.json` ist dafür kein Ausweg: zurg schreibt die Datei beim Beenden aus dem Speicher heraus neu. Eine Zeile, die man bei laufendem zurg von Hand daraus entfernt, kehrt deshalb zurück.

Es gibt drei Schaltflächen. Alle drei laufen über dieselbe Operation, nämlich dass eine Zeile aufhört zu existieren:

- **Reset** bei einer Platzierung: Die Datei oder der Ordner wird dorthin zurückgesetzt, wohin die Bibliothek sie legt.
- **Unhide** bei einem Grabstein: Der Eintrag wird wieder in `__magic__` aufgelistet. Zum Verbergen wurde nichts zerstört. Ein Release in `__all__`, das nicht in `__magic__/__all__` erscheint, hat einen Release-Grabstein. Zeilen sind am Hash des Releases festgemacht. Ein Release, das das Konto verlassen hat und zurückkehrt, behält seinen Grabstein. Wurde das Release zuvor in zurg gelöscht (auf der Verwaltungsseite, per `DELETE` oder über `magic.allow_delete`), ist der Grabstein entfernt. Ansonsten sucht man das Release und hebt die Verbergung dieser Zeile auf.
- **Delete** bei einer **verwaisten** Zeile, also einer, deren Release oder deren Datei darin die Bibliothek nicht mehr hält. Eine solche Zeile führt zu nichts. Deshalb kann man sie über den Mount weder auflisten, verschieben noch löschen. Sie wird behalten statt verworfen, denn eine Reparatur, die das Release wiederherstellt, stellt auch den Ort wieder her, an den man es gelegt hat. Bis zu dieser Seite gab es keine Möglichkeit, eine solche Zeile zu entfernen. **Clear all dangling rows** räumt sie alle auf einmal weg.

Auch Sidecars werden aufgelistet. Die, **die nichts mehr zuordnet**, stehen getrennt von den übrigen und werden gezählt. Sie sind das Gegenstück zu einer verwaisten Zeile: eine `.nfo` oder ein Poster, das neben einem Release abgelegt wurde, das die Bibliothek inzwischen verlassen hat, oder in einem Ordner, dessen Platzierung vergessen wurde. Sie werden weiterhin ausgeliefert. Eine echte Datei ist das Letzte, worauf ein `__magic__`-Pfad aufgelöst wird, und darüber beansprucht nichts mehr den Namen. Entfernt ist also nur der Grund, aus dem sie angelegt wurden. zurg räumt nie eine davon weg. Eine Datei neben einem gelöschten Release gehört weiterhin dir, und eine Reparatur, die das Release zurückbringt, ordnet den Ordner wieder zu. Ein Ordner, den du selbst für Sidecars angelegt hast, und zwar über den Mount statt über zurg, wird hier genauso behandelt, denn dafür entsteht ebenfalls keine Zeile.

Eine Sidecar-Datei über die Seite zu löschen, entfernt die Datei wirklich, genauso wie ein `DELETE` über den Mount. Jede Schaltfläche ändert, was der Mount für die betroffenen Pfade zwischengespeichert hat. Der Mount hält eine Verzeichnisliste zwölf Stunden lang, wenn Polling ausgeschaltet ist.

Ist der SABnzbd-Endpunkt eingeschaltet, listet die Seite außerdem die Jobs auf, die ihm übergeben wurden. Angezeigt werden die ID, unter der der Client den Job kennt, seine Kategorie, ob das Release bereits in der Bibliothek angekommen ist, und der Ordner, aus dem nach der Ankunft importiert wird. Sonarr und Radarr entfernen ihre eigenen Jobs. Einen Job im Status Failed oder Stuck, den keiner von ihnen je entfernen wird, kann man von dieser Seite aus löschen. Das ist der Fall, wenn zurg nicht mehr ihr Download-Client ist. Siehe [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side).

Die Blöcke `magic:` und `sabnzbd:` sind auf der [Konfigurationsseite](#sabnzbd-the-download-client-sonarr-and-radarr-see) vollständig bearbeitbar. Beide tragen die Angabe **Restart Required**, und das ist wörtlich gemeint: Die Routen, die `__magic__` und den SABnzbd-Endpunkt ausliefern, werden einmalig beim Start aus diesen Werten registriert. Schaltet man eine der beiden ein, wird das in `config.yml` geschrieben, aber am laufenden Lauf, der gerade antwortet, ändert sich nichts. Auch die `__magic__`-Seite sagt das, statt einen leeren Namespace anzuzeigen.

### `sabnzbd`, der Download-Client, den Sonarr und Radarr sehen {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg kann gegenüber Sonarr und Radarr so antworten, als wäre es ein SABnzbd. Sie übergeben ihm eine NZB, er schreibt die Datei in `nzbs/` für das Usenet-Backend, und sobald das Release in der Bibliothek liegt, meldet der Job **Completed** mit einem Jobordner unter `__magic__/__all__`, aus dem importiert werden kann. Zum Importieren wird nichts heruntergeladen: Der \*arr benennt die Datei innerhalb des Mounts um, und das ist eine Zeile in der Tabelle `__magic__`.

Damit das nützlich ist, braucht es beide Teile: einen `nzb`- oder `torbox_nzb`-Provider, der die NZB liest, und `magic.enabled`, damit es einen Ort zum Importieren gibt. Standardmäßig ist es aus und wird erst auf Wunsch eingeschaltet. Die vollständige Einrichtung, einschließlich dessen, was im \*arr einzutragen ist, steht in [docs/sabnzbd.md](../guides/sonarr-radarr.md).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | Registriert den Endpunkt unter `/api` und `/sabnzbd/api`. Solange die Option aus ist, existieren diese Routen nicht. |
| `sabnzbd.api_key` | string | generiert | Der einzige Schutz des Endpunkts; nur die Aufrufe `version` und `auth`, die nichts Privates verraten, antworten ohne ihn. Sonarr und Radarr senden keine Basic Auth, deshalb liegen diese Routen außerhalb davon, und der Schlüssel übernimmt diese Aufgabe. Bleibt er leer, während der Block aktiviert ist, erzeugt zurg einen und speichert ihn in `data/sabnzbd-apikey`, damit er einen Neustart überlebt. Der Schlüssel wird nie protokolliert; lies ihn aus dieser Datei. |
| `sabnzbd.cors_origins` | list | keine | Browsererweiterungen, die die Antworten des Endpunkts lesen dürfen, als exakte Origins: `chrome-extension://<id>` oder `moz-extension://<uuid>`. Gedacht für NZB Unity, das den Endpunkt aus seinem eigenen Erweiterungs-Origin aufruft. Websites, `*` und Platzhalter werden ignoriert, mit einer Warnung beim Start. Welche Aufrufe den API-Schlüssel brauchen, ändert sich dadurch nicht. Siehe [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity). |
| `sabnzbd.categories` | list | `[tv, movies]` | Die Kategorien, die den Clients gemeldet werden. Alle verweisen auf dasselbe Verzeichnis; diese Option existiert nur, damit ein Client nicht vor einer Kategorie warnt, die er nicht findet. Trage ein, was du im \*arr konfiguriert hast. `*` wird immer mitgemeldet. |
| `sabnzbd.history_limit` | int | `60` | Wie viele Verlaufseinträge Sonarr und Radarr lesen. zurg hält fertige Jobs darüber hinaus in der Warteschlange, bis ein Platz frei wird. Das passiert, wenn der Client einen Eintrag entfernt oder wenn einer zehn Minuten lang unentfernt geblieben ist, während Jobs warten. Stimme den Wert auf `DownloadClientHistoryLimit` des Clients ab, falls du diesen erhöht hast. `0` behält den Standardwert von 60 bei. |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | Das den Clients gemeldete Verzeichnis für abgeschlossene Downloads. Es muss der Pfad sein, den **der \*arr** sieht. Das ist nicht zurgs eigener Pfad, wenn der \*arr in einem Container läuft, der die Bibliothek an anderer Stelle einhängt. Außerdem muss es auf demselben Volume liegen wie die Root-Ordner, sonst wird jeder Import zu einer Kopie. Siehe [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `sabnzbd.import_dropped_nzbs` | bool | an für jeden \*arr unter `acquisition.sources` | Gibt eine NZB, die du selbst nach `nzbs/` kopierst, an Sonarr weiter, wenn es sich um eine Serie handelt, oder an Radarr, wenn es ein Film ist. So wird sie ohne Manual Import importiert. Ungesetzt ist die Option für Sonarr an, wenn eine Sonarr-Quelle konfiguriert ist (aktiviert oder ausgeschaltet, aber mit URL und API-Schlüssel), und ebenso für Radarr. `true` schaltet sie für beide ein, `false` für beide aus. NZBs, die schon in `nzbs/` liegen, wenn die Option zum ersten Mal eingeschaltet wird, bleiben unangetastet, und zurg löscht nie eine NZB, die du abgelegt hast. Siehe [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand). |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

Der API-Schlüssel ist die gesamte Authentifizierung. Behandle den Endpunkt deshalb wie den Rest des zurg-Ports: nur in einem vertrauenswürdigen Netzwerk oder hinter einer Schutzschicht betreiben. Basic Auth kann hier nicht verwendet werden. Die Clients senden sie nie, und ein 401 wird dem Nutzer als „unable to connect“ angezeigt und nicht als Authentifizierungsfehler.

### `qbittorrent`, der Torrent-Download-Client, den Sonarr und Radarr sehen {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg kann sich gegenüber Sonarr und Radarr wie ein qBittorrent ausgeben. Diese übergeben ihm einen Magnet-Link oder eine `.torrent`-Datei, und zurg fügt den Info-Hash bei einem Debrid-Konto hinzu. Sobald das Release in der Bibliothek liegt, meldet der Torrent **finished** mit einem Ordner unter `__magic__/__all__`, aus dem importiert werden kann. Zum Importieren muss nichts heruntergeladen werden. Der \*arr benennt die Datei innerhalb des Mounts um, und das ist eine Zeile in der Tabelle `__magic__`.

Damit das nützlich wird, braucht es zwei Teile. Ein Konto, das Torrents hinzufügen kann, liest den Magnet-Link, und `magic.enabled` stellt dem \*arr eine Quelle zum Importieren bereit. Ohne Anforderung ist das ausgeschaltet. Die vollständige Einrichtung, einschließlich dessen, was im \*arr eingetragen werden muss, steht in [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `qbittorrent.enabled` | bool | `false` | Registriert den Endpunkt unter `/api/v2` und `/qbittorrent/api/v2`. Solange das ausgeschaltet ist, existieren beide Routen nicht. |
| `qbittorrent.api_key` | string | generiert | Die Sperre des Endpunkts, neben `username` und `password` des Dashboards, wenn diese gesetzt sind. Die Clients senden ihn als Bearer-Token, wenn ihr Feld **API Key** gesetzt ist, und akzeptieren ihn als Passwort bei `auth/login`, wenn das nicht der Fall ist. Bleibt er leer, während der Block aktiviert ist, erzeugt zurg einen und speichert ihn in `data/qbittorrent-apikey`, damit er einen Neustart übersteht. Der Schlüssel wird nie protokolliert; lies ihn aus dieser Datei. |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | Die Kategorien, die den Clients gemeldet werden – die beiden, die die \*arrs mitliefern. Alle verweisen auf dasselbe Verzeichnis, daher dient dies nur dazu, dass ein Client keine Warnung zu einer Kategorie ausgibt, die er nicht findet. |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | Der Speicherpfad, der den Clients gemeldet wird, und das übergeordnete Verzeichnis jedes Ordners, aus dem sie importieren. Es muss der Pfad sein, **den der \*arr** sieht, der nicht der von zurg ist, wenn der \*arr in einem Container läuft, der die Bibliothek anderswo einbindet. Er muss im selben Volume liegen wie die Root-Ordner, sonst ist jeder Import eine Kopie; siehe [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). Setze `sabnzbd.complete_dir` auf denselben Wert, wenn du beide Endpunkte betreibst. |
| `qbittorrent.cached_only` | bool | `true` | Nimmt einen Grab nur auf einem Konto an, das den Inhalt bereits besitzt, und lehnt ihn andernfalls schon beim Hinzufügen ab, was die einzige Ablehnung ist, auf die Sonarr und Radarr reagieren. `false` erlaubt einen Grab, der noch heruntergeladen werden muss. Ist es nicht gesetzt, während `download_timeout_mins` geschrieben wird, gilt die alte Regel: `0` bedeutet nur gecacht, jeder andere Wert lädt herunter. Siehe [Timeouts und Nur-gecacht-Modus](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode). |
| `qbittorrent.download_timeout_mins` | int | `15` | Nur mit `cached_only: false`. Wie lange ein Grab ohne Bewegung laufen darf (keine Phasenänderung und kein Anstieg des Fortschritts), bevor dieses Konto aufgegeben wird und das nächste Konto, das Torrents annimmt, probiert wird. Eine negative Zahl gibt nie auf. |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

Fünfzehn Minuten sind ein gemessener Wert und keine willkürliche Wahl. AllDebrid stellt einen gesunden Auftrag mit allen Zählern auf null in seine eigene Warteschlange, bevor er auch nur ein Byte bewegt. Zwei Durchläufe von zwei sind dort 580 bzw. 622 Sekunden gestanden. Die Mitschnitte stehen in [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md).

Welches Konto einen Grab bekommt, entscheiden [`add_torrents`](#accounts) und die Reihenfolge der `providers:`-Liste. Ein Grab, der ein Timeout hatte oder den ein Konto aufgegeben hat, wird von diesem Konto gelöscht, bevor das nächste probiert wird. Als Kandidat kommt nur eine Instanz infrage, die zurg selbst für diesen Grab hinzugefügt hat und die nie fertig wurde. Kein anderer Aufruf dieses Endpunkts löscht etwas aus einem Debrid-Konto.

Der Endpunkt prüft jeden Aufruf selbst. Der API-Schlüssel öffnet ihn, ebenso `username` und `password` des Dashboards, wenn sie gesetzt sind, oder die Sitzung, die ein Login mit einem von beiden startet. Behandle den Endpunkt wie den Rest des Ports von zurg. Stelle ihn in ein vertrauenswürdiges Netzwerk oder hinter etwas, das dies ist. Die Basic-Auth-Abfrage von zurg selbst steht nicht davor, da die Clients eine 401 als harten Authentifizierungsfehler werten, den sie nie wiederholen.

### `arr`, die Radarr- und Sonarr-Instanzen, an die Seerr Anfragen sendet {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

zurg kann Seerr als minimalen Radarr und Sonarr beantworten, und zwar auf `/arr/radarr`, `/arr/radarr-4k`, `/arr/sonarr` und `/arr/sonarr-4k`. Eine Anfrage, die Seerr sendet, wird zur Beschaffung in die Warteschlange gestellt, mit dem Qualitätsprofil des Servers oder dem der Anfrage. Das funktioniert neben der Quelle `type: seerr` oder anstelle davon. Die Einrichtung steht in [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `arr.enabled` | bool | `false` | Registriert `/arr/*`. Solange die Option aus ist, existiert keine Route. |
| `arr.api_key` | string | generiert | Das einzige Schloss an den Endpunkten, wie bei `sabnzbd` und `qbittorrent`. Bleibt das Feld leer, erzeugt zurg einen Schlüssel und speichert ihn in `data/arr-apikey`. Der Schlüssel selbst wird nie protokolliert. |
| `arr.on_delete` | string | `unwatch` | Was das Entfernen von Medien in Seerr bewirkt. `unwatch` sorgt dafür, dass zurg den Titel nicht mehr beschafft, und lässt bereits platzierte Dateien liegen. Andere Werte werden derzeit nicht akzeptiert. |
| `arr.import_from_seerr` | object | keine | `url` und `api_key` eines Seerr, dessen offene, genehmigte Anfragen beim ersten Start einmalig in die Warteschlange gestellt werden. Ohne `dmm_api_key` werden außerdem in diesem Seerr die TMDB-IDs und Episoden von Serien nachgeschlagen, solange dieser Wert gesetzt ist. |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### Das `stremio`-Addon {#the-stremio-addon}

zurg kann als Stremio-Addon deine eigenen Newznab-Indexer durchsuchen und über das Usenet-Backend abspielen. Dafür brauchst du ein NZB-Konto, `nzb` oder [`torbox_nzb`](../providers/torbox-nzb.md), und mindestens einen Indexer. Mit `torbox_nzb` startet eine Version, die TorBox bereits vorliegen hat, innerhalb der Wartezeit des Addons, sofern kein anderer NZB-Post wartet. Eine nicht gecachte Version muss erst auf TorBox fertig werden, was meist länger dauert, als ein Player wartet. Mit `cached_only: true` wird sie stattdessen abgelehnt. Das Addon ist standardmäßig aus und bleibt es, bis du es einschaltest. Die Einrichtung und was beim Abspielen passiert, steht in [stremio.md](../guides/stremio.md).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `stremio.enabled` | bool | `false` | Registriert die Addon-Routen unter `/stremio/`. Solange das aus ist, antworten sie mit 404. |
| `stremio.token` | string | generiert | Das Pfadsegment, das alle Addon-Routen absichert. Es ist die gesamte Autorisierung. Bleibt es leer, erzeugt zurg einen Token und speichert ihn in `data/stremio-token`. |
| `stremio.indexers` | list | `[]` | Newznab-Endpunkte, die durchsucht werden. Jeder Eintrag hat `name`, `url`, `api_key` und optional `api_path`. Ein Eintrag mit `type: torznab` wird übersprungen, da das Addon nur Usenet abspielt. |
| `stremio.max_results` | int | `10` | Wie viele Releases jede Auflösung nach dem Ranking behält. Die Obergrenze gilt pro Auflösung. Jede Stufe behält eine Auswahl vom größten bis zum kleinsten Release. `0` nimmt den Standardwert. |
| `stremio.search_limit` | int | `100` | Wie viele Releases jeder Indexer pro Suche angefragt werden. Alle anderen Grenzen wählen aus dem, was hier angefragt wurde. Dieser Wert ist daher die Obergrenze für die gesamte Antwort. `0` nimmt den Standardwert. |
| `stremio.max_size_gb` | int | `0` | Verwirft Releases, die größer als dieser Wert sind, bevor gerankt wird, für Player, die ein Remux nicht verarbeiten können. `0`, der Standard, verwirft keine. Releases ohne angegebene Größe bleiben erhalten. |
| `stremio.cache_hours` | int | `24` | Wie lange eine vollständige Antwort mit fünf oder mehr Ergebnissen aus `data/stremio-cache` ausgeliefert wird, bevor die Indexer erneut gefragt werden. Dünnere Antworten werden kürzer gespeichert. Eine leere Antwort wird nie gespeichert. `0` nimmt den Standardwert. |

### `mcp`, der Endpunkt für KI-Agenten {#mcp-the-endpoint-for-ai-agents}

zurg kann über das Model Context Protocol auf eine KI-Agentin oder einen KI-Agenten antworten, unter `/mcp`: die Bibliothek lesen, herausfinden, warum eine Version nicht abspielt, und sie reparieren. Das ist aus, bis man es ausdrücklich einschaltet, und es ist durch `username` und `password` geschützt. Der Block wird beim Start gelesen. Wie man einen Client verbindet, welche Toolsets es gibt und was bestätigt werden muss, steht in [mcp.md](mcp.md).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `mcp.enabled` | bool | `false` | Stellt `/mcp` bereit. Solange das aus ist, antwortet es mit 404. |
| `mcp.toolsets` | list | `[library, releases, repair]` | Die [Werkzeuggruppen](mcp.md#toolsets), die angeboten werden. `all` nimmt jede Gruppe mit, und ein Name mit vorangestelltem `-` lässt eine davon weg, wie in `[all, -config, -system]`. Ein unbekannter Name wird mit einer Warnung beim Start ignoriert. |
| `mcp.read_only` | bool | `false` | Hält jedes Werkzeug zurück, das etwas ändert, egal was `toolsets` sagt. |
| `mcp.allow_unauthenticated` | bool | `false` | Stellt `/mcp` ohne gesetzten `username` bereit. Ohne diese Option verweigert zurg den Dienst, denn diese Werkzeuge löschen Releases, und jeder, der den Port erreichen kann, könnte sie aufrufen. |
| `mcp.allow_lifecycle` | bool | `false` | Bietet die Werkzeuge an, die zurg anhalten, seinen Dienst steuern oder das Mount neu starten. |
| `mcp.page_limit` | int | `50` | Wie viele Einträge eine Auflistung zurückgibt, wenn der Aufrufer kein Limit nennt. Die Obergrenze liegt bei 500. |
| `mcp.max_result_kb` | int | `256` | Die größte Länge, die ein einzelnes Ergebnis haben darf. Eine längere Seite wird gekürzt, und das wird angegeben. |
| `mcp.session_timeout_mins` | int | `30` | Schließt eine Sitzung, die so lange untätig war. Eine negative Zahl hält sie offen, bis zurg stoppt. |

```yaml
mcp:
  enabled: true
```

### Medienanalyse {#media-analysis}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `auto_analyze_new_torrents` | bool | `false` | Wenn true, führt zurg bei jedem neu hinzugefügten Torrent automatisch ffprobe aus, um Mediendaten (Auflösung, Codecs, Dauer, Audio- und Untertitelspuren) zu extrahieren. Diese Metadaten bilden die Grundlage für tagbasierte Verzeichnisfilter wie `zurg_4k`, `zurg_aud_eng` und Dauerstufen. Deaktiviere es, wenn du keine tagbasierten Filter nutzt oder die CPU-Last bei neuen Hinzufügungen reduzieren willst. Immer aktiv, solange `rex_url` gesetzt ist. |
| `ffprobe_binary` | string | `"ffprobe"` | Pfad zur ffprobe-Programmdatei. Nur nötig, wenn ffprobe nicht im PATH deines Systems liegt. Wird für die Medienanalyse verwendet. |
| `analysis_workers` | int | `1` | Wie viele Releases ein Durchlauf „alle analysieren“ gleichzeitig prüft: der Dashboard-Button Analyze & Tag Library und, bei gesetztem `rex_url`, die Durchläufe, die noch nicht geprüfte Inhalte prüfen. Jeder Worker hält die Probe eines Releases im Speicher und bei Usenet zusätzlich einen Lesevorgang vom News-Server. Mehr Worker bringen eine große Bibliothek schneller durch, belegen aber mehr Speicher und Verbindungen. Null oder weniger bedeutet den Standardwert. Ist `dmm_api_key` gesetzt, fragt ein Durchlauf außerdem bei DMM gespeicherte Probes ab, höchstens ein Release alle 3 Sekunden, unabhängig von diesem Wert. |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. Gesundheit & Reparaturen (Automatisierung) {#4-health--repairs-automation}

Der Abschnitt „Einrichten und vergessen". Steuert, wie zurg deine Bibliothek gesund hält, indem es kaputte Torrents automatisch erkennt und repariert.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | Aktiviert die automatische Torrent-Reparatur. Nicht gesetzt bedeutet aktiviert. Wenn ein Torrent nicht mehr verfügbar ist (z. B. aus dem RD-Cache entfernt), versucht zurg, einen Ersatz zu finden und hinzuzufügen. Bei AllDebrid startet es außerdem einen Magnet neu, der aus einem Grund fehlgeschlagen ist, den ein zweiter Versuch beheben kann, etwa keine Peers oder ein Tracker-Fehler, anstatt ihn im Fehlerzustand zu lassen. **Wichtig:** Nur eine zurg-Instanz sollte die Reparatur aktiviert haben, um Konflikte zu vermeiden. Wenn diese Option und `delete_error_torrents` beide deaktiviert sind, lässt zurg fehlgeschlagene Torrents unverändert auf dem Konto und protokolliert sie nur. |
| `repair_every_mins` | int | `60` | Wie oft (in Minuten) zurg nach kaputten Torrents sucht, die repariert werden müssen. Niedrigere Werte erkennen Probleme schneller, erhöhen aber die API-Nutzung. |
| `repair_timeout_mins` | int | `30` | Maximale Zeit (in Minuten), die auf den Abschluss eines Reparaturvorgangs gewartet wird. Dauert eine Reparatur länger, wird der Torrent als kaputt markiert und bis zum nächsten Reparaturzyklus übersprungen. |
| `stalled_download_mins` | int | `10` | Mindestanzahl an Minuten, nach denen ein herunterladender Torrent als hängend gilt. Der tatsächliche Schwellenwert ist `max(GB_downloaded, stalled_download_mins)`, große Downloads bekommen also automatisch mehr Zeit. Erhöhe diesen Wert bei langsamen Torrents oder Torrents mit wenigen Seedern (z. B. von öffentlichen Trackern), die mehr Zeit zum Abschließen brauchen. |
| `restrict_repair_to_cached` | bool | `false` | Ist dieser Wert true, verwendet zurg für Reparaturen nur Torrents, die bereits auf Real-Debrid im Cache liegen. Das bedeutet schnellere Reparaturen (kein Warten auf Downloads), kann aber fehlschlagen, wenn keine gecachte Alternative existiert. Ist er false, kann zurg auch nicht gecachte Torrents hinzufügen, die Zeit zum Herunterladen brauchen. |
| `only_full_torrent_repair` | bool | `false` | Ist dieser Wert true, fügt die Reparatur den gesamten Torrent mit seiner ursprünglichen Dateiauswahl erneut ein oder gibt auf. Schlägt dieser erste Schritt fehl, wird der Torrent sofort als kaputt markiert, und die Archiv- und Einzeldatei-Strategien, die sonst folgen würden, werden übersprungen. |
| `check_for_changes_every_secs` | int | `15` | Wie oft (in Sekunden) zurg Real-Debrid abfragt, um Änderungen an der Bibliothek zu erkennen (neue Torrents, entfernte Torrents, Statusänderungen). Niedrigere Werte bedeuten schnellere Aktualisierungen in deinem Medienserver, aber mehr API-Aufrufe. |
| `library_resync_every_mins` | int | `10` | Wie oft die Änderungsprüfung aus einer vollständigen Auflistung statt einer günstigen Abfrage neu aufgebaut wird. Dies ist ein Sicherheitsnetz, das Abweichungen erkennt, die eine Abfrage übersehen kann. Es bestimmt nicht, wie oft zurg abfragt. Real-Debrid geht einen eigenen Weg und ignoriert diesen Wert. |
| `library_detail` | string | `resident` | `resident` hält Dateidetails im Speicher. `lazy` gibt inaktive Details frei. `auto` gibt inaktive Details nur bei anhaltendem Speicherdruck frei. Alle Anbieter teilen sich diese instanzweite Richtlinie. Neustart erforderlich. Siehe [Bibliotheksdetails](#library-detail). |
| `library_detail_idle_secs` | int | `300` | Mindestzeit ohne Lesezugriff auf die Details, bevor `lazy` oder `auto` eine Tabelle freigeben dürfen. Die Prüfung läuft alle 30 Sekunden. Wird bei `resident` ignoriert; Null- oder ungültige Werte ergeben 300. Neustart erforderlich. |
| `downloads_every_mins` | int | `720` | Wie oft (in Minuten) zurg deine RD-Downloads (entsperrte Links, Links von Dateispeichern) erneut abruft und einbindet. Dabei handelt es sich um Nicht-Torrent-Downloads von RD. |
| `delete_error_torrents` | bool | `false` | Ist dieser Wert true, löscht zurg automatisch Torrents auf RD, die sich im Fehlerzustand befinden (z. B. tote Torrents, die nicht heruntergeladen werden können). Das hält deine RD-Bibliothek sauber, bedeutet aber, dass der Torrent dauerhaft entfernt wird. Bei AllDebrid wird ein fehlgeschlagener Magnet, den ein zweiter Versuch beheben kann, neu gestartet statt gelöscht, auch wenn die Reparatur deaktiviert ist, und nur dann gelöscht, wenn der Neustart nicht hilft. Ein Real-Debrid-Torrent im Fehlerzustand, der noch für jede ausgewählte Datei einen Link hat, bleibt erhalten und wird in die Bibliothek aufgenommen, sobald sein Link abgespielt wird, und nur dann gelöscht, wenn das nicht der Fall ist. |
| `on_library_update` | string | `""` | Ein Shell-Befehl, der jedes Mal ausgeführt wird, wenn zurg Änderungen an der Bibliothek erkennt. Jeder geänderte Verzeichnispfad wird als Argument übergeben. Wird häufig verwendet, um Plex-/Jellyfin-Bibliotheksscans für bestimmte Ordner auszulösen, damit Aktualisierungen schneller erfolgen. Er läuft in `/bin/sh` (Pfade sind `"$@"`) und unter Windows in PowerShell (Pfade sind `$args`, siehe [Windows](../setup/windows.md#running-a-script-when-the-library-changes)). |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### Reparatur über mehrere Konten hinweg {#repairing-across-accounts}

Jede andere Repair-Strategie fügt ein Release wieder in das Konto ein, aus dem es stammt. Das passt, solange dieses Konto den Inhalt noch liefern kann. Für einen Fall ist das aber falsch.

Die Dienste führen eigene Caches. Ein Release, das Real-Debrid entfernt hat, oder eines, das es allein wegen des Dateinamens ablehnt, kann auf AllDebrid genau jetzt gecacht liegen, unter demselben Info-Hash. Mit dem Release ist alles in Ordnung. Nur das Konto ist das Problem.

Wenn also ein Release von jedem Konto aufgegeben wurde, das es hat, bietet zurg es den konfigurierten Konten an, die es nicht haben. Die Reihenfolge richtet sich nach der Reihenfolge im `providers`-Block. Das erste Konto, das es bereits gecacht hat, übernimmt es. zurg listet dieses Konto, und das Release bekommt eine zweite Kopie, wie jedes Release mit mehreren Konten: mit eigenen Datei-IDs, eigenen Links und Read-Failover zwischen beiden. Die Bewertung des Eintrags wird automatisch zurückgesetzt, sobald eine reparierbare Kopie existiert.

Es gibt dafür keine Einstellung. Ein zweites Konto einzurichten ist die Entscheidung. zurg listet es bereits, liefert daraus und leitet Reads dorthin um. Dieses Konto nach einem Release zu fragen, das das erste Konto nicht liefern kann, ist derselbe Mechanismus. Es folgt `enable_repair` wie jede andere Reparatur.

Auch der Repair-Button eines Releases macht das, und zwar in dieser Reihenfolge: Zuerst wird das Konto erneut versucht, das das Release hat, genau wie bisher. Das Release wird nur dann herumgereicht, wenn dieser Versuch fehlschlägt. Das ist der einzige Weg, der funktioniert, wenn der Repair-Durchlauf komplett ausgeschaltet ist.

Eine Add-Schleife wird durch die Form des Angebots verhindert, nicht durch einen Schalter:

- **Ein Konto bekommt nur Inhalte, die es schon hat.** Das Angebot ist ein Add, das zurückgezogen und wieder gelöscht wird, sofern das Konto es nicht innerhalb von fünfzehn Sekunden fertigstellt. Ein Konto, das das Release erst aus dem Swarm holen müsste, bleibt genau so, wie es vorgefunden wurde, und verbraucht kein Transfer-Kontingent. Das ist eine Reparatur, kein erneuter Download. `restrict_repair_to_cached` steuert das nicht und wird hier nie gelesen. Dieser Schlüssel betrifft die Reparatur der eigenen Kopie eines Kontos. Dieser Weg ist unabhängig von seinem Wert immer nur für Gecachtes.
- **Nur ein Release, das niemand mehr liefern kann.** Ein funktionierendes Release wird nie kopiert, und auch keines, das die Reparatur noch nicht aufgegeben hat.
- **Ein Konto, das Nein sagt, wird immer seltener gefragt.** Die Wartezeit nach einer Absage beginnt bei einem Tag und verdoppelt sich mit jeder weiteren Absage, bis auf etwa zwei Wochen. Ein Release, das diese Woche nur nicht im Cache ist, wird innerhalb weniger Tage wieder gefunden. Eines, das endgültig weg ist, wird zu einer Anfrage alle zwei Wochen. Ohne diesen Rückgang würde Always-on für jedes tote Release auf jedem Konto täglich ein Add bedeuten, und zwar für immer.
- **Höchstens zehn Releases pro Durchlauf.** Der erste Durchlauf nach dem Hinzufügen eines zweiten Kontos arbeitet einen Rückstau deshalb über Stunden ab und nicht in einem einzigen Schwall.

Ein Konto, das bereits eine Kopie des Releases hat, bekommt nie eine zweite Instanz davon, egal wie kaputt die vorhandene Kopie ist. Für dieses Konto sind die eigenen Reparatur-Strategien von repair zuständig. Bei Real-Debrid lädt ein doppeltes Add außerdem nie etwas herunter. Releases, deren Schlüssel kein BitTorrent-Info-Hash ist, wie ihn das Usenet-Backend für seine eigenen verwendet, werden nie irgendwo angeboten.

Das ist die einzige Stelle, an der zurg einem Konto ohne Aufforderung etwas hinzufügt, dessen Inhalte ablaufen. Repair fügt ein Release auf einem Timer nicht erneut in ein solches Konto ein, denn das erneute Abrufen von Inhalten, die der Dienst bewusst entfernt hat, gilt bei diesen Diensten als Missbrauch. Ein Angebot aus dem Cache ist aber nicht dasselbe: Es wird nichts abgerufen, kein Kontingent verbraucht, und der beanspruchte Inhalt liegt bereits im Cache des Dienstes, weil ihn jemand anderes dorthin gelegt hat.

### Bibliotheksdetails {#library-detail}

**`library_detail: resident` bleibt der Standard.** Wähle einen Modus und die Leerlaufzeit
auf der Konfigurationsseite des Dashboards oder in `config.yml`. Beide Einstellungen
greifen erst nach einem Neustart von zurg; wenn du sie nur speicherst, wird eine
laufende Bibliothek nicht teilweise umgestellt. Die Richtlinie gilt für jeden Provider
in der Instanz.

| Modus | Verhalten | Abwägung |
|---|---|---|
| `resident` | Hält die Dateidetails jeder Release im Speicher. | Vorhersehbarer Zugriff ohne Neuladen der Details; der höchste Speicherverbrauch. |
| `lazy` | Gibt Details nach `library_detail_idle_secs` ohne Nutzung frei. | Senkt den Leerlauf-Speicherverbrauch, auch wenn genug RAM vorhanden ist; der Zugriff auf kalte Details kostet ein Neuladen. |
| `auto` | Behält Details, solange genug Speicher frei ist, und gibt bei anhaltendem Druck die ältesten inaktiven Tabellen frei. | Reagiert auf die Laufzeitbedingungen; bringt Drucküberwachung mit sich und eine weniger vorhersehbare Ladezeit beim Neuladen. |

Namen, Größen, Umbenennungen und Sichtbarkeit bleiben in jedem Modus für die
Auflistungen verfügbar. Beim Öffnen oder Reparieren einer Datei werden freigegebene
Details bei Bedarf neu aufgebaut. `auto` lädt die Bibliothek nicht proaktiv neu, wenn
der Druck endet: Details kommen zurück, sobald sie genutzt werden, und bleiben im
Speicher, bis Druck und Leerlauffenster die Freigabe wieder erlauben.

#### Automatische Erkennung von Druck {#automatic-pressure-detection}

`auto` prüft alle 30 Sekunden. Wenn zwei Messwerte, die mindestens 30 Sekunden auseinanderliegen, bei **90 %** oder mehr eines gemessenen Budgets liegen, startet die Bereinigung. Sie arbeitet in Stapeln von höchstens **128 inaktiven Tabellen** pro Durchlauf. Die Bereinigung läuft weiter, bis die Auslastung auf **80 %** oder darunter sinkt. Danach pausiert sie mindestens eine Minute, bevor sie eine neue Runde in Betracht zieht. Kurze Spitzen lösen keine Bereinigung aus. Das konfigurierte Zeitfenster für Inaktivität gilt immer.

Die engste verfügbare Messung bestimmt die Entscheidung:

- **Host-Speicher:** Gesamtspeicher minus verfügbarer Speicher, einschließlich der Schätzung des Betriebssystems für freigebbare Caches. Ein voller Dateisystem-Cache allein bedeutet noch keinen RAM-Mangel.
- **Linux-Container und Dienstlimits:** cgroup v2 `memory.max` und `memory.high` oder cgroup v1 `memory.limit_in_bytes`, jeweils mit der eigenen Auslastung jedes sichtbaren Vorfahren. Kalter Datei-Cache wird nicht mitgezählt. Container-Limits werden zur Laufzeit neu eingelesen. Private cgroup-Namespaces können Limits oberhalb der sichtbaren Wurzel verbergen.
- **Ein explizites Laufzeitbudget:** Ein positives `memory_limit_mb` in MiB wird mit dem von Go verwalteten Speicher verglichen. Wenn `GOMEMLIMIT` gesetzt ist, hat es Vorrang. `GOMEMLIMIT=off` schaltet genau dieses Signal ab. Der Druck durch Host und Container gilt weiterhin. Die automatische Go-Obergrenze, die sich aus den Usenet-Caches ableitet, wird ignoriert. Sie steigt mit dem laufenden Heap und misst nicht den verfügbaren RAM.

Für die Aktivierung von `auto` brauchst du kein zusätzliches Budget:

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

Ohne brauchbare Messung pausiert die automatische Bereinigung. Das ist eine schrittweise Speicheroptimierung, **keine harte Speichergrenze**. Aktive Dateien, ungespeicherte Änderungen, Wiederherstellungs-Snapshots und andere Caches können den Speicher dominieren. Plötzliche Speicherspitzen können schneller sein als der Sweeper. `memory_limit_mb` bleibt ein weiches Limit für den Garbage Collector. Wenn du es unter die Menge der aktiven Daten setzt, kann es zu übermäßig häufiger Garbage Collection kommen.

#### Datenintegrität und Kosten {#data-integrity-and-cost}

Auslagerung behält neben dem bestehenden Dump `data/*.zurgtorrent` auch einen komprimierten Wiederherstellungs-Snapshot. Ein Neuladen von der Festplatte muss mit diesem Snapshot übereinstimmen. Fehlt der Dump, ist er beschädigt oder wurde er ersetzt, stellt zurg den Snapshot wieder her und hält das Release im Speicher (resident). Danach versucht zurg erneut, die wiederhergestellten Daten zu speichern. Auch `auto` versucht erneut, untätige geänderte Tabellen (dirty) zu speichern, sobald der Druck nachgelassen hat, und zwar in einem eigenen, begrenzten Speicherdurchlauf. Dateischreibvorgänge und Zustandsänderungen holen die Zuständigkeit sofort zurück, auch Schreibvorgänge über einen Zeiger, den ein Stream über eine Auslagerung hinweg hält. Fehlgeschlagene Speichervorgänge lassen Änderungen im Speicher und als geändert (dirty) markiert. Überlappende Schreibvorgänge werden nicht von einem älteren Speichervorgang bestätigt. Damit Änderungen einen Prozessende überstehen, ist trotzdem ein erfolgreicher Speichervorgang nötig.

Gemessen auf einem Mac mit Apple Silicon und Go 1.26.4, mit 500 Releases pro Typ über die Konvertierungs- und Speicherpfade, einschließlich des Wiederherstellungs-Snapshots:

| Typ | Resident-Bytes/Eintrag | Lazy-Bytes/Eintrag | Reduktion | Durchschnittliche Neuaufbauzeit |
|---|---:|---:|---:|---:|
| Real-Debrid-Film, 3 Dateien | 3,662 | 2,845 | 22% | 88 µs |
| Real-Debrid-Staffelpaket, 24 Dateien | 15,670 | 7,366 | 53% | 371 µs |
| TorBox, 2 Dateien | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid, 1 Datei | 2,580 | 2,516 | 2% | 55 µs |
| RAR-Satz, 7 Teile | 5,343 | 3,303 | 38% | 109 µs |

Das sind die gehaltenen Heap-Werte pro Release, nicht der RSS des gesamten Prozesses. Beim Neuaufbau werden zuletzt geschriebene lokale Dateien gelesen. Kalter oder entfernter Speicher kann länger dauern. Wähle `lazy` für eine gleichmäßige Freigabe im Leerlauf oder `auto`, um nur unter Last Speicher freizugeben. Behalte `resident`, wenn vorhersehbare Zugriffszeiten wichtiger sind als RAM. Kleine Releases sparen wenig, und der Wiederherstellungs-Snapshot verbraucht bewusst Speicher, um Daten zu schützen. Diese Messwerte beschreiben ausgelagerte Einträge sowohl in `lazy` als auch in `auto`. Der automatische Modus behält zu jedem Zeitpunkt unter Umständen mehr Einträge im Speicher.

## 5. Netzwerk & Konnektivität (Technisch) {#5-network--connectivity-technical}

Infrastruktur-Einstellungen, mit denen du steuerst, wie zurg sich bindet, sich authentifiziert und sich mit dem Netzwerk verbindet.

### Server-Bindung {#server-binding}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `host` | string | `"[::]"` | Das Netzwerkinterface, an das gebunden wird. `[::]` lauscht auf allen Interfaces (IPv4 und IPv6). Nutze `0.0.0.0` für nur IPv4 oder eine bestimmte IP, wenn der Zugriff auf ein einzelnes Interface beschränkt werden soll. |
| `port` | string | `"9999"` | Der Port, auf dem zurg lauscht. Wenn die Umgebungsvariable `PORT` gesetzt ist, überschreibt sie diesen Wert. Das ist praktisch für Container-Deployments. |

```yaml
host: "[::]"
port: 9999
```

### Warme Verbindungen {#warm-connections}

Das Öffnen einer Verbindung zu einem Debrid-Dienst ist teuer, das Benutzen ist dagegen fast kostenlos. Gemessen von einem Live-Host am 2026-08-29 kostet eine frische Verbindung zu einem Real-Debrid-Download-Host einen TCP-Roundtrip und danach 68–85 ms TLS-Handshake, bevor auch nur ein Byte der Datei angefordert wurde. Zurgs HTTP-Transport öffnet dabei nichts, bis ein Lesevorgang es verlangt, und schließt eine ungenutzte Verbindung nach 90 Sekunden wieder. Bei einer nicht ausgelasteten Bibliothek zahlt deshalb der Lesevorgang nach einer ruhigen Phase diesen Preis auf dem Weg des Zuschauers.

Ein Warm-Floor holt das aus diesem Pfad heraus: Jedes Konto hält eine festgelegte Anzahl an Verbindungen vorab aufgebaut und per Handshake bereit, sodass der Transport bei eintreffendem Lesevorgang schon eine in der Hand hat.

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `warm_connections` | int | *(nicht gesetzt)* | Der Floor für jedes Konto, das keinen eigenen angibt. Ohne Angabe behält jedes Backend seinen Standard – 1 pro Host für ein Debrid-Konto, 4 pro Konto für ein News-Konto. `-1` schaltet das Warmhalten überall ab. Der eigene `warm_connections`-Wert eines Kontos hat immer Vorrang, auch gegenüber einem globalen `-1`. |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**Wie viel das bringt, hängt vom Host ab, und bei den Debrid-Diensten ist es weniger, als es klingt.** Eine Verbindung, die nichts sendet, wird von diesen Diensten als Erstes geschlossen, und das geschieht schnell. Gemessen von einem Live-Host am 2026-08-29, indem eine stille Verbindung offen gehalten und darauf gewartet wurde, dass sie getrennt wird:

| Host | Stille Verbindung | Nach einer Anfrage |
|---|---|---|
| ein Real-Debrid-Download-Host | nach 30 s geschlossen | sofort geschlossen |
| `api.alldebrid.com` | nach 15 s geschlossen | nach 4 Min. noch offen |
| `api.torbox.app` | nach 15 s geschlossen | nach 4 Min. noch offen |
| `api.real-debrid.com` | nach 4 s geschlossen | nach 5 s geschlossen |

Ein Floor lohnt sich also vor allem für einen Download-Host und kaum für sonst etwas, und die Real-Debrid-API lässt sich gar nicht warmhalten: Kein Floor kann einem Trennen nach vier Sekunden zuvorkommen, ohne künstlich Verkehr zu erzeugen, um die Verbindung am Leben zu halten, und das tut zurg nicht. Statt das anzunehmen, **misst der Floor selbst**: Er beendet seine eigenen Verbindungen nach 15 Sekunden und prüft dabei, ob jede davon noch lebte. Ein Host, der sie immer wieder schließt, bevor ein Lesevorgang sie nutzen könnte, wird aufgegeben, und seine Lesevorgänge bauen wie bisher neue Verbindungen auf. Dafür muss nichts konfiguriert werden, und ein Floor, der bei einer ruhigen Bibliothek ungenutzt bleibt, wird nicht mit so einem Host verwechselt.

Vor dem Erhöhen sind noch zwei Dinge wichtig:

- **Der Floor eines Debrid-Kontos gilt pro Host, der Floor eines News-Kontos pro Konto.** Ein Debrid-Konto wird über viele Hosts angesprochen, einen API-Hostnamen und pro Link einen Download-Host, und welche das sind, lässt sich erst sagen, wenn ein Link erzeugt wurde. Warm gehalten werden daher die Hosts, die das Konto tatsächlich benutzt hat. Gleichzeitig sind höchstens 16 gehalten, und ein Host, der 10 Minuten ungenutzt bleibt, wird wieder entfernt. Ein News-Konto hat einen einzigen Host, der in der Konfiguration genannt wird, und hält seine Sitzung so lange, wie der Tarif es erlaubt. Deshalb zahlt sich der Floor bei News-Konten zuverlässig aus. Siehe [Usenet](../guides/usenet.md).
- **Warme Verbindungen sind echte Verbindungen und zählen auf das Limit pro Host, das der Anbieter überwacht**: 32 bei Real-Debrid und AllDebrid, 20 bei TorBox. Deshalb ist der Debrid-Floor auf 4 begrenzt. Ein Floor dieser Größe lässt das Limit praktisch unberührt, ein großer Floor würde es dagegen für Sockets verbrauchen, die nichts transportieren.

Bei Debrid-Konten ist der Floor abgeschaltet, sobald `proxy` gesetzt ist. Ein HTTP- oder SOCKS-Proxy veranlasst zurg, den Proxy statt des Hosts anzusprechen, und auf der anderen Seite gibt es dann nichts, was sich offen zu halten lohnt.

### Authentifizierung & Proxy {#authentication--proxy}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `username` | string | `""` | Benutzername für die HTTP-Basisauthentifizierung. Ist er gesetzt, verlangen das Dashboard, WebDAV und die eigene API von zurg diesen Benutzernamen und `password`. Die Routen für SABnzbd, qBittorrent, `/arr`, Stremio, `/strm/` und NZB-Freigaben bleiben außerhalb davon und haben eigene Schlüssel oder Token, während `version.txt` und `/ready` für Health-Checks offen sind. Leer lassen, um die Authentifizierung abzuschalten. |
| `password` | string | `""` | Passwort für die HTTP-Basisauthentifizierung. Muss zusammen mit `username` gesetzt werden. |
| `frame_ancestors` | list | `[]` | Adressen, deren Seiten die Oberfläche von zurg in einem Frame anzeigen dürfen, zum Beispiel für ein Dashboard wie Homarr oder Organizr. zurg erlaubt seinem eigenen Host auf jedem Port und den anderen Hosts seiner Domain bereits, also brauchst du hier nichts einzutragen, wenn zurg unter `zurg.example.com` oder `192.168.1.20:9999` läuft und das Dashboard unter `home.example.com` oder `192.168.1.20:7575`. Für eine andere Adresse oder einen Namen ohne öffentliche Domain (`nas.lan` deckt `home.lan` nicht ab) trägst du sie hier ein, etwa als `https://home.example.org` oder `http://home.lan:7575`. Browser kennen für eine IPv6-Adresse keine Form dieser Regel: Liegt das Dashboard unter einer solchen Adresse, etwa `http://[fd00::1]:7575`, öffne dann sowohl das Dashboard als auch zurg über einen Hostnamen. Ein `*` erlaubt jede Seite, wodurch eine feindliche Seite zurg unter ihren eigenen Schaltflächen verstecken kann. Ist zurg hinter einem Reverse-Proxy, der weder `Host` noch `X-Forwarded-Host` weitergibt, kennt zurg seine eigene Adresse nicht, deshalb trage die des Dashboards auch dann hier ein, wenn beide auf derselben Domain liegen. Erfordert einen Neustart. |
| `proxy` | string | `""` | Leitet die Anfragen von zurg an deine Debrid-Dienste über einen Proxy. Verbindungen zum Newsserver, die Plex-Watchlist und die Update-Prüfung bleiben direkt. Unterstützt die Protokolle `http://`, `https://` und `socks5://`. Bei jedem anderen Wert startet zurg nicht. Nützlich, wenn dein Internetanbieter den Real-Debrid-Verkehr blockiert oder drosselt. Beispiel: `socks5://user:pass@host:port`. Ist dieser Schlüssel leer, wird stattdessen die Umgebungsvariable `PROXY` verwendet. |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Rclone-Einstellungen {#rclone-settings}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `rclone_enabled` | bool | `false` | Wenn true, verwaltet zurg einen rclone-Mount automatisch. Dadurch musst du rclone nicht mehr separat starten — zurg startet den rclone-Prozess, überwacht ihn und startet ihn bei Bedarf neu. Der Mount verwendet `mount_path` als Einhängepunkt. |
| `rclone_binary` | string | `"rclone"` | Pfad zur rclone-Programmdatei. Nur nötig, wenn rclone nicht im PATH deines Systems liegt. |
| `rclone_extra_args` | list | `[]` | Zusätzliche Kommandozeilen-Flags, die an den rclone-Mount-Befehl übergeben werden. Damit kannst du die auf Benchmarks optimierten VFS-Standardwerte von zurg überschreiben (siehe Tabelle unten). Jeder Eintrag ist ein einzelner Flag-String. Die RC-Einstellungen sowie die Backend-Flags `--union-*`/`--webdav-*` werden abgelehnt: zurg baut diese selbst, und ein Flag würde das überschreiben, was zurg aufbaut (`union_writable` würde dann nicht mehr beschreiben, wie der Mount tatsächlich aussieht). Ebenso abgelehnt werden `--metadata-mapper` und alle Flags, die auf `-command` enden, denn jedes davon lässt rclone ein Programm ausführen. Für eine verschlüsselte rclone-Konfiguration setzt du stattdessen `RCLONE_CONFIG_PASS` in der Umgebung von zurg, anstatt `--password-command` zu verwenden. |
| `mount_read_only` | bool | `false` | Wenn true, wird der Mount mit rclone's `--read-only` gestartet, sodass der Kernel einen Schreibvorgang ablehnt, bevor er überhaupt zu zurg gelangt. Ein Mount-DELETE wird sonst von nichts anderem blockiert, daher ist dies die einzige Möglichkeit, ihn abzulehnen. Das gilt allerdings nicht für Clients, die direkt mit dem WebDAV-Endpunkt sprechen. Außerdem verhindert es, dass ein versehentlicher Schreibvorgang im lokalen Upstream der Union des Mounts landet. Du kannst es für einzelne Flags mit `rclone_extra_args: ["--read-only=false"]` überschreiben. |
| `rclone_cache_reclaim` | bool | `true` | Legt fest, ob zurg die VFS-Cache-Verzeichnisse löscht, die von einer früheren Mount-Konfiguration übrig geblieben sind. rclone benennt seinen Cache nach dem Remote, und dieser Name ist ein Hash der Union-Upstreams, die den absoluten Pfad von `data/local` enthalten. Wenn du also das zurg-Verzeichnis verschiebst oder `union_writable` änderst, wird der Cache umbenannt und der alte Baum bleibt zurück, wo weder ein Limit greift noch ein Aufräumen ihn erreicht. Beim Mount-Start fragt zurg den laufenden rclone, welcher Baum aktiv ist, und entfernt die übrigen. Dabei wird protokolliert, wie viel Speicher freigegeben wurde. Es passiert nichts, solange der aktive Baum nicht dort liegt, wo rclone es angibt, und die Bereinigung wird komplett übersprungen, wenn `rclone_extra_args` `--cache-dir` setzt. Bei `rclone_enabled: false` löscht zurg beim Start `data/rclone-cache`, da kein Mount diesen Ordner mehr verwendet. Setze den Wert auf `false`, wenn du alle zurückgebliebenen Verzeichnisse behalten möchtest. Siehe [Vom Mount genutzter Speicherplatz](#disk-the-mount-uses). |
| `union_writable` | string | `"local"` | Legt fest, auf welche Seite der Union des eingebetteten Mounts eine neu erstellte Datei geschrieben wird. `local`, der Standard, schreibt sie direkt in den lokalen Upstream (`data/local`), ohne dass zurg davon etwas mitbekommt. `server` stellt den WebDAV-Upstream an erste Stelle, sodass das Erstellen bei zurg ankommt: außerhalb von `__magic__` wird es abgelehnt, innerhalb wird es nach `data/local/__magic__` geschrieben, und die Größe ist begrenzt, sofern es sich nicht um eine Video- oder Audiodatei handelt. Ein abgelehnter Schreibvorgang erreicht nie die Festplatte. rclones VFS-Cache nimmt ihn zwar an und wiederholt den Upload mit wachsenden Wartezeiten, dadurch ist er aber durch das Cache-Limit begrenzt und in `logs/rclone.log` sichtbar. Mit der lokalen Reihenfolge wären dagegen unbegrenzte Datenmengen in `data/local` gelandet. Der Wechsel zu `server` ändert nur, wohin *neue* Dateien geschrieben werden, sonst nichts. Was die lokale Reihenfolge bereits in `data/local` geschrieben hat, bleibt erhalten, bis du es löschst. Die Zeile, die zurg beim Start protokolliert, zeigt den aktiven Modus an (`new files go to zurg over WebDAV (union_writable: server)`). Diese Zeile solltest du prüfen, nicht das Vorhandensein des Pfads `data/local`, denn der ist unabhängig von der Reihenfolge immer Teil der Union. |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### Benchmark-optimierte Standardwerte {#benchmark-optimized-defaults}

Zurg verwendet rclone-VFS-Einstellungen, die per Benchmark getestet und für Streaming optimiert wurden:

| Einstellung | Standard | Warum |
|---------|---------|-----|
| `--buffer-size` | 256M | Großer Puffer für ruckelfreies Streaming |
| `--vfs-read-chunk-size` | 32M | Wie lange ein frischer Lesevorgang zum Hochlaufen braucht. Der erste Chunk wird in dieser Größe geholt und wächst danach jeweils auf das Doppelte. Bei 4M lag ein Lesevorgang ab einem kalten Offset die meiste Zeit unter der Leitungsgeschwindigkeit. Dies ist eine Anforderungsgröße, keine erzwungene Übertragung: rclone holt weiterhin nur so lange Daten, wie der Leser sie abruft. |
| `--vfs-read-chunk-size-limit` | 512M | Die Obergrenze, bis zu der sich die oben beschriebene Verdopplung steigert. Chunking ist standardmäßig aktiv, daher ist dies eine Obergrenze, die der Hochlauf erreicht, und kein Wert, den ein Override erst einschaltet. |
| `--vfs-read-ahead` | 128M | Ausgewogenes Verhältnis zwischen Pufferbedarf und Bandbreiteneffizienz |
| `--max-read-ahead` | 1M | Kleiner FUSE-Kernelpuffer reduziert kleine Lesevorgänge. Wird unter Windows nicht übergeben. |
| `--vfs-read-wait` | 5ms | Kritisch: höhere Werte verursachen starke Verlangsamungen |
| `--vfs-cache-mode` | full | Vollständiges Caching für beste Leistung. Nicht immer der richtige Kompromiss für einen Player, der das Mount über eine Freigabe liest. Siehe [Wann der Cache mehr kostet, als er bringt](#when-the-cache-costs-more-than-it-buys). |
| `--vfs-cache-max-size` | 20G | Harte Obergrenze für den VFS-Cache auf der Festplatte. Kein Konfigurationsschlüssel; überschreibe ihn mit `rclone_extra_args`. |
| `--vfs-cache-min-free-space` | 30G, ab rclone 1.64 | Stoppt das Caching, bevor die Cache-Festplatte voll läuft. Ältere rclone-Versionen kennen dieses Flag nicht und brechen beim Start bei einem unbekannten Flag ab. Deshalb lässt zurg es unterhalb von 1.64 weg und vermerkt das im Log. |
| `--vfs-cache-max-age` | 72h | Wie lange eine unberührte gecachte Datei aufbewahrt wird. Entscheidend ist „unberührt“, und ein Medienserver lässt kaum etwas unberührt. Siehe [Vom Mount belegter Speicherplatz](#disk-the-mount-uses). |
| `--vfs-cache-poll-interval` | 1m | Schnelle Aktualisierung des Caches |
| `--vfs-fast-fingerprint` | an, ab rclone 1.59 | Identifiziert Dateien, ohne sie zu hashen. Unterhalb von 1.59 bleibt es aus, mit einem Hinweis im Log, aus demselben Grund. |
| `--dir-cache-time` | 12h | Verzeichnislisten bleiben stundenlang gültig; zurg vergisst betroffene Einträge über die RC-API, wenn sich die Bibliothek ändert, sodass Scans des Medienservers warm bleiben |
| `--attr-timeout` | 60s | Bibliotheksdateien sind unveränderlich, und Statusänderungen verwerfen die betroffenen Einträge explizit. Der Wert ist begrenzt, damit eine veraltete Größe keinen Scan-Durchlauf überlebt. |
| `--poll-interval` | 0 | Das Abfragen von Änderungen ist Aufgabe von zurg, nicht von rclone |
| `--timeout` | 5m | IO-Leerlauf-Timeout |
| `--no-modtime` / `--no-checksum` | an | Beides ist für eine Debrid-Bibliothek nicht sinnvoll, und sie anzufordern kostet Anfragen |
| `--async-read` | rclone-Standard (an), nicht übergeben | Zurg setzt dieses Flag nicht auf der Kommandozeile, und rclone hat es standardmäßig auf true, sodass das Mount asynchron liest und alle Messwerte auf dieser Seite so ermittelt wurden. Ein Tuning-Feld hat dies einmal angeblich deaktiviert; tatsächlich hat es nur das nackte Flag angehängt, das den ohnehin geltenden Standard setzt. Zum tatsächlichen Abschalten: `rclone_extra_args: ["--async-read=false"]`. |
| `--low-level-retries` | 3 | Der VFS-Downloader von rclone startet einen fehlgeschlagenen Lesevorgang pro Öffnen bereits zehnmal neu, und jeder Neustart wird vom Backend-Pacer so oft erneut versucht. Bei rclones Standardwert von 10 wären das 100 Anfragen für ein einzelnes Öffnen einer Datei, die zurg absichtlich mit 503 beantwortet. |
| `--retries` | 1 | Budget für den gesamten Befehl; bei einem Mount, das nie beendet wird, vervielfacht es nur einen Startfehler |
| `--vfs-handle-caching` | 0, ab rclone 1.74 | rclone 1.74 hält die Downloader einer Datei nach dem letzten Schließen fünf Sekunden lang am Leben. Ein Zugriff auf eine Datei kostet dadurch fünf Sekunden dessen, was die Leitung übertragen kann, statt nur der tatsächlich gelesenen Daten: Gemessen an einem Server mit 50 MB/s zog ein einziger Lesevorgang von 1 MiB 245–250 MiB statt 3–6 MiB, und ein Durchlauf über zwanzig Dateien stieg von 80 MiB auf 4,2 GiB. Die Schonfrist existiert für `serve nfs`, das zurg nie startet. Ältere rclone-Versionen kennen dieses Flag nicht und brechen bei einem unbekannten Flag ab, deshalb fragt zurg zuerst die Version des Binärprogramms ab und übergibt unterhalb von 1.74 nichts. |
| `--log-file-max-size`, `--log-file-max-backups` | 10M und 20, ab rclone 1.71 | rclone hängt sonst dauerhaft an `logs/rclone.log` an, und die eigene Log-Rotation von zurg fasst diese Datei nie an: Bei einer Installation waren es einmal 8,6 GB. rclone rotiert sie in `rclone-<time>.log`-Dateien und behält 20 davon (die Größe wird auf ganze MiB aufgerundet). Ältere rclone-Versionen kennen dieses Flag nicht, deshalb fragt zurg die Version des Binärprogramms ab und übergibt unterhalb von 1.71 nichts. Unabhängig von der Version wird eine `rclone.log` über 10 MiB vor dem Start von rclone auf ihr letztes 1 MiB gekürzt. Das leert ein Log, das vor der Rotation oder unter einer zu alten rclone-Version gewachsen ist. |
| `--log-level` | NOTICE | Die eigene Ausführlichkeit von rclone, wird immer übergeben |
| `--cache-dir` | `data/rclone-cache` | Bezogen auf das Arbeitsverzeichnis |
| `--log-file` | `logs/rclone.log` | Bezogen auf das Arbeitsverzeichnis |

`--vfs-cache-max-size`, `--vfs-cache-min-free-space`, `--low-level-retries`, `--retries`, `--vfs-handle-caching`, `--log-file-max-size`, `--log-file-max-backups`, `--log-level`, `--cache-dir` und `--log-file` sind Konstanten in `internal/rclone/manager.go`. Jede andere Zeile stammt aus `tuneVFSOptions` in `internal/rclone/tuning.go`, einschließlich `--vfs-cache-max-age` und `--vfs-cache-poll-interval`, trotz ihrer Namen.

### Festplatte, die der Mount nutzt {#disk-the-mount-uses}

Die Option `--vfs-cache-mode full` bedeutet, dass eine Datei, die über den Mount gelesen wird, **vollständig** nach `data/rclone-cache` heruntergeladen und dort auch nach dem Ende der Wiedergabe behalten wird. Es ist kein Zwischenspeicher für die Wiedergabe, der sich leert, sobald das Video stoppt. Ohne Eingriff wächst der Cache bis `--vfs-cache-max-size` an, was standardmäßig **20G** ist, und bleibt dort.

Zwei Grenzen sollen den Cache begrenzen, in der Praxis wirkt nur eine davon:

- `--vfs-cache-max-size` (20G) ist die eigentliche Grenze. Setze sie auf höchstens die Hälfte des freien Speicherplatzes auf der Festplatte, auf der `data/` liegt. Bis zum 03.11.2026 waren es 256G, was auf einer typischen Systemplatte bedeutete, dass sie bis zum Anschlag voll lief.
- `--vfs-cache-max-age` (72h) entfernt eine Datei, die drei Tage lang nicht angefasst wurde. rclone misst das anhand seiner eigenen Aufzeichnung in `data/rclone-cache/vfsMeta/`, nicht anhand der Atime des Dateisystems, und **alles, was die Bibliothek liest, frischt diese Zeit auf**. Ein Plex-Server mit aktivierten geplanten Aufgaben liest während seines nächtlichen Wartungsfensters jede gecachte Datei. Am 09.09.2026 hatte deshalb eine Instanz mit 362 Dateien im Cache bei jeder davon eine ATime vom selben Morgen. Seit Monaten war nichts ausgemustert worden, und das würde auch nie passieren. Plane deshalb nicht mit der Altersbereinigung, sondern mit der Größenbegrenzung.

Ändere die Grenze mit `rclone_extra_args`:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space` (standardmäßig 30G) stoppt das Caching, wenn die Festplatte so weit voll ist. Halte den Wert deutlich über null, wenn die Festplatte auch von anderen Programmen genutzt wird.

zurg überwacht dieselbe Grenze selbst. Einmal pro Minute prüft es, wie viel Platz auf der Festplatte frei ist, die sein `data`-Verzeichnis enthält, und auf der Festplatte, auf die `--cache-dir` zeigt, falls du den Cache verschoben hast. Liegen weniger als 10 GiB frei, schreibt es einmal eine Warnung ins Log und zeigt im Dashboard ein Banner, bis wieder genug Platz da ist. `zurg doctor` meldet dasselbe. Dieser Wert liegt unter dem eigenen 30G-Minimum von rclone: Darunter gibt rclone bereits zurück, was es von seinem Cache abgeben kann, also füllt etwas anderes die Festplatte.
Bei `rclone_enabled: false` oder `serve_strm_files: true` landet auf dieser Festplatte kein Video, daher warnt zurg nur unter 2 GiB, dem Platz, den der eigene Bibliothekszustand und die Caches von zurg benötigen.
Das Banner listet außerdem alle Dateien in `data/local` auf, die größer als `magic.sidecar_max_mb` sind und die zurg nicht wieder einer Ablage zuordnen konnte (siehe [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving)). zurg löscht diese nie von selbst. Das Banner hat für jede Datei eine Schaltfläche Delete sowie eine für alle zusammen.

Um den Cache von Hand freizugeben, stoppe zuerst zurg und leere dann beide Verzeichnisbäume:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

Miss die Größe mit `du -sh data/rclone-cache`. Teilweise heruntergeladene Einträge sind Sparse-Dateien. Eine Größenangabe, die die scheinbare Dateigröße zählt, meldet deshalb weit mehr, als die Festplatte tatsächlich belegt.

#### Wann der Cache mehr kostet, als er bringt {#when-the-cache-costs-more-than-it-buys}

`full` ist der richtige Standard für einen Medienserver auf demselben Host: Er liest eine Datei
einmal, und alles danach ist lokal. Für einen Hardware-Player, der das Mount
über eine Dateifreigabe liest, ist es nicht automatisch die richtige Wahl.

Bei `full` muss ein Lesezugriff auf der Festplatte landen, bevor er beim Leser ankommt,
und geholt wird die ganze Datei statt nur der Teil, den du gerade schaust. Setzt du eine
Freigabe davor, schreibt rclone noch auf die Festplatte, während diese schon den Player
bedient. Ein Zidoo-Player, der eine Windows-Freigabe las, ruckelte bei jedem Titel, bis der
Cache ausgeschaltet wurde, und lief danach sauber (gemeldet am 2026-08-30). Der oben
beschriebene Mechanismus ist die plausible Erklärung für diesen Bericht und nicht etwas,
das hier gemessen wurde. Probier ihn daher zuerst aus, wenn ein
direkt lesender Client auf einem Mount ruckelt, den ein Medienserver auf demselben Host
ohne Probleme abspielt:

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

Was das kostet, ist real. Ohne lokale Kopie liest ein Seek erneut vom Anbieter, ein zweites
Abspielen lädt die Datei erneut herunter, und nach einem Neustart bleibt nichts erhalten.
Außerdem ändert es, was das Mount als Schreibvorgang akzeptiert. Lass den Standard also
in Ruhe auf einem Host, auf dem ein \*arr über das Mount importiert — siehe
[qbittorrent.md](../guides/sonarr-radarr-torrents.md).

#### Verwaiste Caches nach einem Umzug {#caches-stranded-by-a-move}

rclone benennt seinen Cache nach dem Remote, das er zwischenspeichert, und dieser Name enthält einen Hash der Konfiguration dieses Remotes. Das Remote von Zurg ist ein Union, dessen Upstreams den absoluten Pfad von `data/local` einbetten. Ändert sich die Konfiguration, ändert sich also auch der Name:

| Union-Upstreams | Cache-Verzeichnis |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg verschoben) | `vfs/zurg{Psid2}` |

rclone berücksichtigt immer nur das Verzeichnis, das er gerade benutzt. Ein Verzeichnis unter einem alten Namen wird bei keinem Limit mitgezählt, von keinem Aufräumvorgang besucht und von niemandem gelöscht. Verschiebst du also das zurg-Verzeichnis oder kommt ein externes Laufwerk unter einem neuen Mountpunkt zurück, bleibt ein ganzer Cache zurück. Schon nach einigen solchen Umzügen sammeln sich bei einer Installation mit 256G-Limit mehrere Terabyte an.

Zurg gibt diese Verzeichnisse beim Start des Mounts frei: Es fragt den laufenden rclone, welches Verzeichnis gerade aktiv ist, löscht alle übrigen und protokolliert, wie viel Speicher es dabei freigegeben hat. Das passiert nur, wenn das aktive Verzeichnis dort auf der Festplatte liegt, wo rclone es angibt. Ist in `rclone_extra_args` `--cache-dir` gesetzt, überspringt Zurg die Bereinigung komplett, weil ein von dir gewähltes Verzeichnis eventuell noch von einer anderen Zurg-Instanz genutzt wird. Bei `rclone_enabled: false` wird der gesamte Ordner `data/rclone-cache` nicht verwendet. Zurg löscht ihn dann beim Start, unter denselben beiden Bedingungen. Mit `rclone_cache_reclaim: false` schaltest du das ab und behältst alle Caches.

Vier weitere Optionen setzt Zurg plattformabhängig, alle unter Linux: `--allow-non-empty` immer, `--allow-other` nur, wenn Zurg als root läuft oder in `/etc/fuse.conf` `user_allow_other` steht (andernfalls warnt Zurg und mountet für den eigenen Benutzer), `--uid` und `--gid` nur, wenn sich die IDs des laufenden Benutzers auslesen lassen. `--max-read-ahead` wird überall übergeben außer unter Windows, und `--read-only` immer dann, wenn [`mount_read_only`](#rclone-settings) gesetzt ist.

Die Werte für Puffer und Lesewartezeit wurden durch Benchmarks an einer 600-Mbps-Verbindung ermittelt, mit rund 533 Mbps Durchsatz bei kaltem Cache und etwa 235 ms TTFB. Die Lesechunk-Größe haben wir später auf einem Host mit etwa 70 MB/s nachgemessen. Bei gepaarten, verschachtelten Messungen stieg der mediane Durchsatz bei Real-Debrid von 49,1 auf 56,5 MB/s, als wir sie von 4M auf 32M erhöhten, und bei TorBox verhielt es sich ähnlich.

**Standardwerte überschreiben** mit `rclone_extra_args`:
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

RC-Flags (`--rc`, `--rc-addr` und alles andere, das mit `rc-` beginnt) werden abgelehnt. Zurg betreibt die Remote-Steuerung von rclone selbst, um den VFS-Cache zu invalidieren, wenn sich die Bibliothek ändert.

### User-Agent & Netzwerk {#user-agent--network}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `user_agent` | string | Chrome UA | Gemeinsamer HTTP User-Agent für Provider, Indexer, ffprobe und ausgehende Integrationen. Leer lassen stellt den allgemeinen Browser-Standard wieder her; eigene Werte werden genau so gesendet, wie sie eingegeben wurden. Erfordert einen Neustart. Siehe [Identität ausgehender Anfragen](outbound-identity.md). |
| `omit_user_agent` | boolean | `false` | Unterdrückt den HTTP User-Agent und überschreibt damit `user_agent`. GitHub- und TorBox-API/CDN-Anfragen behalten den konfigurierten bzw. Standard-Agenten, weil diese Endpunkte Anfragen ohne ihn ablehnen können. Erfordert einen Neustart. |
| `outbound_client_name` | string | `"Media Client"` | Produkt- bzw. Clientname für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `outbound_client_id` | string | `"media-client"` | Plex-Client-Kennung, einschließlich Anmeldung für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `outbound_client_version` | string | `"1.0"` | Clientversion für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `outbound_device_name` | string | `"Media Client"` | Gerätename für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `outbound_device_id` | string | `"media-client"` | Jellyfin/Emby-Geräte-Kennung für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `outbound_platform` | string | `"Desktop"` | Plex-Plattform für Media-Server-Integrationen, sofern unterstützt. Leer lassen stellt den Standard wieder her. Erfordert einen Neustart. |
| `force_ipv6` | bool | `false` | Zwingt alle Netzwerktests und die Hostauswahl von zurg dazu, IPv6 zu verwenden. Aktiviere dies, wenn dein Netzwerk eine bessere IPv6-Anbindung zu den RD-Servern hat (z. B. drosseln manche ISPs IPv4, aber nicht IPv6). |
| `unrestrict_ip` | string | `""` | Die IP-Adresse, die beim Entsperren von Download-Links an RD übergeben wird. Nützlich in Multi-Netzwerk-Setups, wenn Downloads für eine bestimmte IP erzeugt werden sollen (z. B. eine VPN-Exit-IP) und nicht für die IP, auf der zurg läuft. |
| `dns_servers` | list | `[]` (System-DNS) | Eigene DNS-Server zur Auflösung der RD-Hostnamen. Nützlich, wenn dein System-DNS langsam, unzuverlässig oder vom ISP blockiert ist. Leer lassen, um den System-Resolver zu verwenden. Der Port muss angegeben werden (z. B. `1.1.1.1:53`). |
| `network_test_every_mins` | int | `1440` | Wie oft (in Minuten) zurg den Netzwerk-Latenztest erneut ausführt, um die schnellsten RD-Download-Server zu finden. Kann nicht deaktiviert werden – Werte `<= 0` werden als `1440` behandelt. Ergebnisse werden in `data/network_test_results.json` und `data/network_test_timestamp` zwischengespeichert; beim Neustart wird der Netzwerktest übersprungen, wenn der Cache aktuell genug ist. |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### Öffentliches NZB-Teilen {#public-nzb-sharing}

Eine NZB-Freigabe ist eine URL, die ein Empfänger abruft. Sie bringt also nur etwas, wenn er diesen Host erreichen kann, und das kann ein zurg hinter einem NAT zu Hause nicht garantieren. Diese zwei Schlüssel leiten die URL stattdessen über einen [zrok](https://zrok.io)-Dienst: zurg baut die Verbindung zum Dienst ausgehend auf und liefert die Freigabe darüber aus. **Es öffnet sich also kein lokaler Port**, und auf diesem Host antwortet nichts Neues. Der Tunnel transportiert nur die zwei token-geschützten Freigabe-Routen, nie das Dashboard und nie die Bibliothek.

Sind beide Schlüssel leer und gibt es keine aktivierte Umgebung unter `data/zrok`, bleibt die Freigabe in dem Netz, in dem dieser Host ohnehin hängt, und es wird nirgendwohin verbunden. Das ist der Standard. Beachte aber die zweite Hälfte: Sobald eine Umgebung *aktiviert* wurde, bedeutet ein leerer `zrok_account_token` nicht mehr „nur lokal“. Die Aktivierung schaltet die Freigabe ein, und das bleibt gespeichert. Um die öffentliche Freigabe wieder abzuschalten, entfernst du `data/zrok`.

Erstellen, Ausliefern und Widerrufen von Freigaben funktionieren in beiden Fällen gleich. Das Freigabe-Token im Pfad ist die Autorisierung, sowohl für die lokale URL als auch für die öffentliche.

Die öffentliche URL übersteht einen Neustart: Die Freigabe auf Dienstseite wird gesucht und wieder angebunden, statt neu erstellt zu werden. Eine erneute Aktivierung übersteht sie dagegen nicht. Eine neue Umgebung bekommt eine neue Freigabe, und URLs, die unter der alten ausgegeben wurden, werden nicht mehr aufgelöst. Das passiert, wenn du `data/zrok` entfernst, und auch, wenn die dort gespeicherte Identität fehlt oder nicht lesbar ist. Eine erneute Aktivierung ist dann der einzige Weg zurück.

Entfernst du `data/zrok` von Hand, bleibt die Umgebung samt Freigabe im zrok-Konto registriert. Die Identität, mit der sie sich hätten freigeben lassen, hast du ja gerade gelöscht. Wenn der Müll stört, räum im zrok-Console auf. Das Löschen ist auch kein Weg, die Freigabe im laufenden Betrieb abzuschalten: Ein laufender zurg hält die Verbindung, über die er gerade ausliefert, und die alte URL funktioniert weiter, bis der Prozess neu startet. zurg gibt eine Umgebung selbst frei, wenn er sie ersetzt. Er weigert sich aber, eine Umgebung zu ersetzen, die er beim Dienst nicht freigeben konnte. Das gilt auch für eine, deren Dateien er auf der Platte findet, aber nicht lesen kann. Eine Aktivierung darüber würde bei jedem Neustart eine lebende Umgebung zurücklassen.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `zrok_account_token` | string | `""` | Das zrok-Aktivierungstoken, mit dem die öffentliche Freigabe eingeschaltet wird. Kostenlos bei [myzrok.io](https://myzrok.io) für den gehosteten Dienst; bei einem eigenen Controller beim jeweiligen Betreiber. Wird **nur für die erste Aktivierung** gebraucht. Die Aktivierung löst es einmal ein und speichert es zusammen mit der Umgebungsidentität unter `data/zrok`. Jeder spätere Aufruf authentifiziert sich mit dieser gespeicherten Kopie. Der Schlüssel kann danach also aus `config.yml` entfernt werden, und die öffentliche Freigabe kommt trotzdem beim nächsten Neustart hoch. Beachte, was das für das Geheimnis heißt: Den Schlüssel aus der Config zu nehmen, entfernt das Token nicht vom Host. Es gibt zwei Gründe, ihn trotzdem drin zu lassen. Erstens ist eine Aktivierung, die *fehlgeschlagen* ist, etwa wegen eines abgelehnten Tokens oder eines nicht erreichbaren Dienstes, nicht abgeschlossen, und der neue Versuch braucht den Schlüssel. Zweitens braucht auch jede spätere *erneute* Aktivierung ihn. Eine Instanz, bei der er entfernt wurde und die danach die Identität unter `data/zrok` verliert, kann sich nicht selbst helfen. Ein erneuertes Token wird von hier übernommen und auf die gespeicherte Umgebung angewendet, Identität und öffentliche URL bleiben dabei erhalten. |
| `zrok_api_endpoint` | string | `""` | Der zrok-Dienst, mit dem gesprochen wird, für selbst gehostete Installationen. Leer lässt den Standard des SDK, `https://api-v2.zrok.io` (der gehostete Dienst). Wird **nur zum Zeitpunkt der Aktivierung** gelesen. Sobald `data/zrok` eine aktivierte Umgebung enthält, gewinnt der dort gespeicherte Endpunkt. Wer eine schon aktivierte zurg auf einen anderen Dienst zeigen lassen will, muss also `data/zrok` löschen und neu aktivieren. Das ist ohnehin der ehrliche Weg, denn die Identität gehört zu dem Dienst, der sie ausgestellt hat. Dieser Schlüssel ersetzt `zrok_account_token` nicht: Die erste Aktivierung braucht trotzdem ein Token von dem Dienst, den er benennt. Die Umgebungsvariable `ZROK2_API_ENDPOINT` des SDK hat im selben Moment Vorrang vor diesem Schlüssel. |

Bei einem selbst gehosteten Dienst spaltet sich die Erreichbarkeit in zwei Richtungen, und nur eine davon liegt bei dir: **diese zurg** erreicht die Controller-API, dafür reicht eine Tailnet-Adresse. **Deine Empfänger** erreichen dagegen das Frontend des Dienstes. Ein Dienst, der nur in deinem eigenen Tailnet erreichbar ist, liefert deshalb nur URLs aus, die nur dein eigenes Tailnet öffnen kann.

Zwei weitere Dinge muss ein selbst gehosteter Dienst passend einstellen. Die Freigabe-URL ist die, die der Dienst für sein Frontend ankündigt. Eine nackte Adresse ohne Schema wird als `https` angenommen. Ein Frontend, das nur HTTP spricht, braucht daher TLS davor oder eine angekündigte URL mit eigenem Schema und Port. Außerdem wird die Freigabe in dem Namespace erstellt, den das zrok-SDK auflöst. Das ist `public`, sofern das SDK über `ZROK2_DEFAULT_NAMESPACE` nichts anderes sagt. zurg setzt keines von beiden fest. Ein Dienst, dessen Namespace anders heißt, muss das deshalb über diese Variable mitteilen.

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. Performance & Tuning (Fortgeschritten) {#6-performance--tuning-advanced}

Diese Einstellungen musst du selten anfassen, es sei denn, du debuggst etwas oder optimierst für deine konkreten Netzwerkbedingungen.

### Persistente Lese-Caches {#persistent-read-caches}

Zwei Byte-Caches überstehen einen Neustart. Beide werden von der gesamten Instanz gemeinsam genutzt, und jeder hat ein eigenes Festplattenbudget in MiB. Eine Änderung wird erst nach einem Neustart wirksam.

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | Dekodierte Usenet-Artikel, die in `data/bytecache/articles/` gespeichert werden: die ersten und letzten 8 MiB jeder Datei, die ein Client liest, der erste und letzte Artikel jeder Datei sowie Archiv-Header und -Indizes. Diese Daten liest ein Scan oder eine Auflistung nach einem Neustart erneut. Was Wiedergabe, Suchvorgänge und Kopien dazwischen lesen, bleibt im Speicher und wird nie auf die Festplatte geschrieben. `0` schaltet ihn aus. |
| `archive_decoded_disk_cache_mb` | int | `512` | Dekomprimierte Archivblöcke, die in `data/bytecache/decoded/` gespeichert werden. Ein Rücksprung bei der Wiedergabe oder ein Neustart dekodiert einen Eintrag nicht mehr von Anfang an neu. Dasselbe Budget wird noch einmal für `data/bytecache/decoded-tails/` verwendet, das die letzten 8 MiB eines komprimierten Eintrags speichert, sobald ihn etwas angefordert hat. `0` schaltet beides aus. |

Wenn ein Budget voll ist, werden zuerst die ältesten, ungenutzten Einträge entfernt. [persistent-caches.md](../internals/persistent-caches.md) beschreibt alle Caches, die einen Neustart überstehen.

### Speicherlimit {#memory-ceiling}

| Option | Typ | Standard | Beschreibung |
|--------|-----|----------|--------------|
| `memory_limit_mb` | int | `0` | Eine weiche Obergrenze, in MiB, für den Speicher, den die Go-Laufzeit von zurg nutzt. Bei `0` oder nicht gesetzt bekommt ein `nzb`-Eintrag eine Grenze, die aus seinem `cache_size_mb` und dem Speicher berechnet wird, den er für wiederhergestellte PAR2-Daten hält (nicht `par2_patch_cache_mb`, das auf der Festplatte liegt), plus 256 MiB. Diese Grenze steigt und fällt mit der Bibliothek. Ohne `nzb`-Eintrag gibt es keine Grenze. Eine von dir gesetzte Zahl wird genau so verwendet, wie sie geschrieben ist, und nie angepasst. Halte sie deshalb über dem, was zurg tatsächlich belegt, sonst verbringt es seine Zeit mit dem Einsammeln von Garbage. `-1` schaltet die Obergrenze ab. Die Umgebungsvariable `GOMEMLIMIT` hat Vorrang vor all diesen Einstellungen. Erfordert einen Neustart. |

### CDN- & Host-Auswahl {#cdn--host-selection}

> **Siehe auch:** Der Netzwerk-Latenztest, der die schnellsten Hosts ermittelt, läuft regelmäßig und richtet sich nach [`network_test_every_mins`](#user-agent--network) (Standard: alle 1440 Minuten / 24 Stunden).

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `rd_cdn_host_preference` | string | `"auto"` | Legt fest, welche RD-Download-Server zurg bevorzugt. `auto` nutzt, was RD bereitstellt. `force_cloudflare` schreibt den Host auf seinen `.cloud`-Zwilling um, der dieselbe Maschine über Cloudflare erreicht. Das ist nützlich, wenn die direkten IPs blockiert sind. `force_numbered` verwendet direkt die nummerierten Hosts von RD. `force_location_<location>` (z. B. `force_location_syd`, `force_location_fra`) leitet den Traffic über die Server eines bestimmten Landes. |
| `cdn_host_preference` | string | — | Veralteter Alias für `rd_cdn_host_preference`, nur aus Kompatibilitätsgründen beibehalten und nur für Real-Debrid. Wenn beide gesetzt sind, gewinnt die explizite Option. |
| `tb_cdn_host_preference` | string | `"auto"` | TorBox-CDN-Region. `auto` lässt die Wahl von TorBox unverändert. `force_location_<region>` liefert Downloads aus dieser Region. Erzwingen lassen sich nur Regionen, die aktuell einen Auslieferungsknoten anbieten, und die Auswahl im Dashboard enthält genau diese. Es gibt keinen Fallback auf den alten Schlüssel, denn dessen Werte sind Real-Debrid-Standortcodes und haben hier keine Bedeutung. |
| `number_of_hosts` | int | `0` (alle) | Begrenzt zurg auf die N schnellsten Download-Hosts. Nach dem Geschwindigkeitstest der verfügbaren Hosts nutzt zurg nur die besten N. Mit `0` werden alle verfügbaren Hosts verwendet. Ein Wert wie `3` verteilt die Verbindungen weniger, stellt aber sicher, dass immer die schnellsten Server genutzt werden. |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` und `force_location_*` schließen sich gegenseitig aus.** RD veröffentlicht einen `.cloud`-Zwilling nur für seine nummerierten Hosts. Gemessen am 09.08.2026: Alle 25 nummerierten Subdomains haben einen, keine der 22 länderspezifischen hat einen. Ein Konto, bei dem Cloudflare in den RD-Kontoeinstellungen aktiviert ist, bekommt daher immer einen nummerierten Host zugewiesen, und keine Standortpräferenz kann dafür eingehalten werden. Zurg erkennt das beim Start anhand des entsperrten Links, überspringt die Geo-Probes, die nicht funktionieren können, und protokolliert den Grund, falls trotzdem ein Standort konfiguriert ist.

> **Hinweis zur Überprüfung von `force_location_*`:** Bei einer Geo-Standortpräferenz wie `force_location_nyk` normalisiert der API-Endpunkt `/rest/1.0/downloads` von RD die Download-URLs auf nummerierte Server (z. B. `128-4.download.real-debrid.com`), obwohl die eigentliche Unrestrict-Antwort einen Geo-Server zurückgegeben hat (z. B. `nyk7-4.download.real-debrid.com`). Der Download-Code selbst bettet den nummerierten Server ein (z. B. Code `...4128` entspricht Server `128-4`). Um zu prüfen, ob das Geo-Routing funktioniert, schauen Sie in die Logs von zurg oder in die rohe Unrestrict-Antwort. Verlassen Sie sich **nicht** auf die Download-API von RD.

### Rate-Limits {#rate-limits}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `api_rate_limit_per_minute` | int | `250` | Maximale Anzahl an API-Aufrufen pro Minute an jedes debrid-Konto; die Torrent-Auflistung von Real-Debrid hat ein eigenes Limit weiter unten. Die Dienste setzen eigene Limits durch, und dieser Wert verhindert, dass zurg für eine Weile gesperrt wird. Erhöhe ihn nur, wenn du weißt, dass dein Konto das erlaubt. AllDebrid wird nie mehr als 500 pro Minute angefragt. |
| `torrents_rate_limit_per_minute` | int | `75` | Maximale Anzahl an RD-API-Aufrufen pro Minute, speziell für den Endpunkt `/torrents`, über den deine Torrent-Liste abgerufen wird. Das ist getrennt, weil das Auflisten von Torrents der häufigste API-Aufruf ist und sein eigenes Ratenverhalten hat. |
| `fetch_torrents_page_size` | int | `5000` | Wie viele Torrents pro Seite beim Synchronisieren deiner RD-Bibliothek abgerufen werden. 5000 ist auch der höchste Wert, den Real-Debrid akzeptiert, ein größerer Wert wird darauf gekürzt. Ein kleinerer Wert bedeutet mehr Aufrufe mit kleineren Antworten. |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### Link-Überprüfung {#link-verification}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | Legt fest, wie zurg prüft, ob Download-Links noch gültig sind. Bei false nutzt zurg eine `HEAD`-Anfrage (leichtgewichtig, es werden keine Daten übertragen). Bei true nutzt es einen `Range`-Header (`GET bytes=0-0`), der nur 1 Byte herunterlädt. Aktiviere das, wenn dein Netzwerk oder die RD-Server nicht richtig auf HEAD-Anfragen reagieren und deshalb fälschlicherweise Links als ungültig gelten. |

```yaml
use_range_verification: false
```

### Timeouts & Wiederholungen {#timeouts--retries}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `api_timeout_secs` | int | `60` | Maximale Sekunden, die auf die Antwort eines debrid-API-Aufrufs gewartet wird, und zum Verbinden mit einem News-Server. Erhöhe den Wert, wenn du eine langsame Verbindung hast und Aufrufe in den Timeout laufen. |
| `download_timeout_secs` | int | `15` | Maximale Sekunden, die bei Linkprüfungen und Geschwindigkeitstests auf einen Download-Host gewartet wird, und wie lange ein News-Server beim Anmelden oder Senden eines Artikels still bleiben darf. Die Wiedergabe von einem debrid-Host ist davon nicht betroffen. |
| `retries_until_failed` | int | `2` | Wie oft ein fehlgeschlagener API-Aufruf wiederholt wird, bevor er aufgegeben und als fehlgeschlagen markiert wird. Höhere Werte machen gegenüber kurzen RD-Ausfällen robuster, verzögern aber die Erkennung von Fehlern. |
| `retry_503_errors` | bool | `false` | Wenn auf `true` gesetzt, werden Anfragen wiederholt, die von RD mit einer 503-Antwort (Service Unavailable) beantwortet werden. RD liefert 503 während Wartungsarbeiten oder bei Überlastung. Aktiviere das, wenn du häufig 503-Fehler hast, die sich schnell von selbst erledigen. |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### Downloads & Debugging

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `get_downloads_limit` | int | `1000` | Maximale Anzahl an Download-Einträgen (keine Torrents), die von jedem Real-Debrid-, AllDebrid- und TorBox-Konto behalten wird, neueste zuerst. `-1` bedeutet kein Limit (alle abrufen), `0` behält keine, und eine positive Zahl begrenzt die Anzahl (bei Real-Debrid in ganzen Seiten zu 250). Nützlich, wenn du die Direktlink-Funktion des Dienstes nutzt und diese Dateien in zurg sehen möchtest. zurg hält die Liste im Speicher, und sie wächst mit dem Alter des Kontos. Setze `-1` also nur, wenn du Hoster-Downloads brauchst, die älter sind als die neuesten tausend in `__downloads__`. Lässt du den Schlüssel weg, gilt `1000`. Ein ausdrückliches `0` wird als „keinen cachen“ übernommen und beim Start mit einer Warnung protokolliert, da es meist auf eine Konfiguration aus der Zeit vor der Bedeutungsänderung von `0` zurückgeht. |
| `load_dumped_torrents` | bool | `false` | Wenn `true`, lädt zurg beim Start die Torrent-Daten aus dem Ordner `dump/` und dessen Unterordnern. Das ist ein Wiederherstellungsmechanismus: Hat zurg den Torrent-Status zuvor gespeichert (z. B. bei einem Absturz), stellt das Aktivieren diesen Zustand wieder her, ohne alles erneut von RD abzurufen. |
| `log_requests` | bool | `false` | Wenn `true`, protokolliert zurg detaillierte Statistiken für jede Download-Anfrage (Dateipfad, Antwortzeit, übertragene Bytes). Nützlich, um Streaming-Probleme zu debuggen oder Zugriffsmuster zu verstehen. Erzeugt viel Logausgabe, deshalb im Produktivbetrieb deaktivieren. |
| `log_level` | string | `DEBUG` | Wie viele Details protokolliert werden: `DEBUG`, `INFO`, `WARN`, `ERROR` oder `FATAL`. Eine Änderung im Dashboard wirkt sofort, ohne Neustart, und setzt die Stufe aller Komponenten gleichzeitig. Dieser Wert überschreibt die Umgebungsvariable `LOG_LEVEL`, sodass die Steuerung im Dashboard auch bei einem Container funktioniert, der eine Stufe fest eingebaut hat. Lässt du den Schlüssel weg, überlässt du die Wahl wieder `LOG_LEVEL`. Ein Wert, der keine Stufe benennt, wird beim Start mit einer Warnung ignoriert und führt nicht zum Abbruch. |
| `disable_update_check` | bool | `false` | Beim Start fragt zurg bei GitHub die neueste öffentliche Version ab, höchstens einmal am Tag, und protokolliert eine Zeile, wenn sie nach dem Bau deines Builds erschienen ist. `true` beendet diese Abfrage. |
| `traffic_alert_gb` | int | `0` | Warnt, wenn ein Debrid-Konto an einem Tag mehr als diese Anzahl GiB über zurg überträgt (der Tag wird um 00:05 CET zurückgesetzt, passend zum Kontingent von Real-Debrid). Die Warnung nennt die Dateien, die in dieser Stunde am meisten übertragen haben, und wer sie gelesen hat. So fällt ein Bibliotheks-Scan oder ein Client, der ganze Dateien abruft, sofort auf, während es passiert. zurg protokolliert außerdem zu jeder vollen Stunde eine Zusammenfassung der größten Dateien dieser Stunde sowie eine Zeile für jeden einzelnen Lesevorgang von 1 GiB oder mehr, unabhängig davon, ob der Alarm gesetzt ist. `0` schaltet den Alarm aus. |
| `traffic_alert_webhook` | string | — | Ein Discord-Webhook, an den die Traffic-Warnung ebenfalls gesendet wird. Behalte ihn für dich: Wer die URL kennt, kann in diesen Kanal schreiben. |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### Logs an den Support senden {#sending-logs-to-support}

**Export Logs** auf dem Dashboard und `zurg support` schicken deine geschwärzten Logs und Konfigurationsdateien an den Support-Server von DMM unter `logs.debridmediamanager.com` und geben dir einen Code, den du in deinen Support-Thread einfügst. Dafür gibt es keine Einstellung. Wenn dieser Server nicht erreichbar ist oder den Upload ablehnt, landen die Dateien stattdessen auf öffentlichen Paste-Diensten, und zwar in dieser Reihenfolge: `paste.c-net.org`, `temp.sh`, `0x0.st`. Wenn deine Firewall zurg nur zu bestimmten Hosts durchlässt, erlaube `logs.debridmediamanager.com`.

Ein Host, der mit 403 antwortet, hat diesem Rechner den Zugriff verweigert. Deshalb überspringt zurg ihn für die nächsten 24 Stunden, auch `logs.debridmediamanager.com`. **Download Logs** auf dem Dashboard liefert dir dieselben geschwärzten Dateien, ohne dass sie irgendwohin gesendet werden.

### Umgebungsvariablen {#environment-variables}

`config.yml` enthält die Einstellungen. Außerdem werden diese Variablen gelesen:

| Variable | Was sie macht |
|----------|---------------|
| `TOKEN` oder `RD_TOKEN`, `MOUNT_PATH` | Tragen den Real-Debrid-Token und den Mount ein, wenn zurg `config.yml` erstellt. Werden ignoriert, sobald die Datei existiert. |
| `PORT` | Überschreibt `port`. |
| `PROXY` | Wird verwendet, wenn `proxy` leer ist. |
| `LOG_LEVEL` | Wird verwendet, wenn `log_level` leer ist. |
| `GOMEMLIMIT` | Überschreibt `memory_limit_mb`. |
| `GITHUB_TOKEN` oder `GH_TOKEN` | Meldet `zurg update` bei GitHub an, wenn die GitHub CLI nicht angemeldet ist. Siehe [cli.md](cli.md). |
| `OPENSUBTITLES_API_KEY` | Sucht beim Start für Releases, die noch keine IMDb-ID haben, anhand des Datei-Hashes auf OpenSubtitles nach der IMDb-ID. |

## 7. Verzeichnisse & Filter {#7-directories--filters}

Definiere virtuelle Verzeichnisse, die deine Torrents anhand flexibler Filterregeln sortieren. Jedes Verzeichnis erscheint als Ordner in deinem Mount und zeigt nur die Torrents an, die zu seinen Filtern passen.

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Eine Provider-Datei in Shows finden {#find-a-provider-file-in-shows}

Verwende für diese schreibgeschützte Anfrage die übliche Dashboard-Authentifizierung von zurg.

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

Gib den vollständigen 40-stelligen hexadezimalen Torrent-Hash, den konfigurierten Kontonamen (`provider`, Groß- und Kleinschreibung beachten) und die numerische `file_id` dieses Kontos an. TorBox kann Dateien ab null nummerieren. Zwei Konten können in einem zusammengeführten Release dieselbe Nummer für unterschiedliche Dateien verwenden.

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

Verwende `path` so, wie es zurückgegeben wird, bereits für WebDAV escaped. Er folgt aktuellen Umbenennungen von Releases und Dateien, Verzeichnisfiltern und `serve_strm_files`. Dies sucht nur im Verzeichnis `shows`. Es liest die lokale Bibliothek, ohne Dateien zu öffnen oder einen Anbieter zu kontaktieren. Die Wiedergabeverfügbarkeit wird nicht geprüft.

Eine fehlerhafte Anfrage liefert 400. Ein fehlendes Konto, Release oder sichtbare Datei liefert 404, ebenso ein virtuelles Archiv ohne direkte Dateizuordnung. Passen mehrere Einträge zur ID oder teilen sich denselben sichtbaren Namen, liefert die Anfrage 409.

### Verzeichnisoptionen {#directory-options}

| Option | Typ | Standard | Beschreibung |
|--------|------|---------|-------------|
| `group` | string | der eigene Name des Verzeichnisses | Verzeichnisse in derselben Gruppe konkurrieren um jeden Torrent: er landet im ersten, dessen Filter passen, und in keinem anderen aus dieser Gruppe. Verzeichnisse in verschiedenen Gruppen bekommen jeweils ihre eigene Kopie. **Assign** auf der Verwaltungsseite eines Releases fügt es zusätzlich diesem Verzeichnis hinzu, auch in derselben Gruppe; **Unassign** entfernt es wieder. |
| `group_order` | int | `0` (wird als `1` behandelt) | Priorität innerhalb der Gruppe – niedrigere Werte kommen zuerst. Bei Gleichstand entscheidet der Verzeichnisname. |
| `filters` | list | `[]` | Die Regeln, die festlegen, was hierher gehört. Ein Torrent passt zum Verzeichnis, wenn **irgendein** Eintrag der Liste passt. Eine leere oder fehlende Liste passt auf jeden Torrent. |
| `only_show_the_biggest_file` | bool | `false` | Zeigt nur die größte Datei jedes Torrents und blendet Samples, Extras und Begleitdateien aus. |
| `only_show_files_with_size_lte` | int | `0` (aus) | Blendet Dateien aus, die größer als diese Anzahl Bytes sind. |
| `only_show_files_with_size_gte` | int | `0` (aus) | Blendet Dateien aus, die kleiner als diese Anzahl Bytes sind. |
| `rex_shows` | string | `""` (keine) | Zusammen mit `rex_url`: der Titel einer TV-Bibliothek in rex, die die Episoden dieses Verzeichnisses zeigt. |
| `rex_movies` | string | `""` (keine) | Zusammen mit `rex_url`: der Titel einer Movies-Bibliothek in rex, die die Filme dieses Verzeichnisses zeigt, sowie jede Datei, die rex nicht als Episode erkennen kann. |
| `rex_music` | string | `""` (keine) | Zusammen mit `rex_url`: der Titel einer Musikbibliothek in rex, die die Audiodateien dieses Verzeichnisses (`.flac`, `.mp3`, `.m4a`, `.m4b`) zeigt, einschließlich Hörbücher. Ohne sie gelangt keine Audiodatei zu rex. |
| `rex_photos` | string | `""` (keine) | Zusammen mit `rex_url`: der Titel einer Fotobibliothek in rex, die die Comics (`.cbz`, `.cbr`) dieses Verzeichnisses zeigt. Jeder Comic ist ein Album seiner Seiten, das Plex im Web durchblättern und als Diashow abspielen lässt. Plex für Android zeigt keine Fotobibliothek. Die Comics bleiben Dateien auf dem Mount. |

Eine Datei, die in zurg ausdrücklich sichtbar erzwungen wird, ignoriert alle drei Sichtbarkeitsoptionen.

Bei Filmsammlungen lassen Sie `only_show_the_biggest_file: false`, damit jeder Film sichtbar wird. Wenn Sie es auf `true` setzen, werden kleinere Filme ebenso wie Extras bewusst ausgeblendet, und der rex-Feed folgt denselben Sichtbarkeitsregeln wie dieses Verzeichnis. Wenn eine Box-Set-Sammlung in `__all__` vollständig erscheint, in einem konfigurierten Verzeichnis aber unvollständig, prüfen Sie diese Sichtbarkeitsoptionen sowie die Filter und die Gruppenpriorität, bevor Sie die Episodenerkennung ändern. Tag-basierte Verzeichnisse können Vorrang vor `movies` haben, selbst wenn der Torrent korrekt als Filmsammlung erkannt wird.

Setzen Sie `rex_music` bei einem Verzeichnis, damit sein Audio in einer Musikbibliothek dieses Titels erscheint: Jede Datei ist ein Titel, benannt nach ihren eigenen Tags (Titel, Album, Album-Interpret, Datum sowie Track- und Disc-Nummern). Ein unbetitelter Titel heißt „Track N“ statt seines Dateinamens. Ein `.m4b`-Hörbuch behält seine Kapitel. Musik wird noch nicht identifiziert, daher zeigen Titel nur, was ihre Tags sagen. Aktivieren Sie in rex unter den erweiterten Einstellungen der Bibliothek „Store track progress“, damit ein Hörbuch-Player an der Stelle weiterspielt, an der er aufgehört hat.

Setzen Sie `rex_shows` und/oder `rex_movies` bei einem Verzeichnis, damit es eine eigene Bibliothek in rex bekommt; andere Verzeichnisse bleiben in Movies und TV Shows. Ein Verzeichnis, das nur eine der beiden Optionen setzt, behält seine übrigen Dateien in Movies bzw. TV Shows. Starten Sie zurg nach einer Änderung neu; rex verschiebt dann die Dateien, die es bereits anzeigt, in die neue Bibliothek, einschließlich des Wiedergabeverlaufs. Eine Bibliothek, die Sie in Plex löschen, bleibt gelöscht und ihre Dateien kehren zu Movies und TV Shows zurück, bis Sie sie mit Add Library wieder hinzufügen. zurg warnt beim Start vor einem leeren Titel oder einem Verzeichnisnamen mit einem `/` und lässt ihn aus; wenn rex keine Bibliothek anlegt, protokolliert zurg den Grund von rex einmal.

Für Comics setzen Sie `rex_photos` bei einem Verzeichnis, dessen Filter sie auswählen. zurg liest die Seitenliste jedes Comics einmal im Hintergrund aus und sendet rex die Seiten, sobald sie vorliegen; ein Comic, den Real-Debrid zusammen mit anderen in ein Archiv gepackt hat, wird aus diesem Archiv gelesen. Ein Album heißt wie der Release-Ordner und die Comic-Datei, einschließlich `.cbz`.

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### Filterbedingungen {#filter-conditions}

| Bedingung | Typ | Beschreibung |
|-----------|-----|--------------|
| `id` | string | Die ID des Torrents. Entscheidend: Nichts anderes im selben Eintrag wird geprüft. |
| `regex` | string | Der Torrent-Name passt zum Muster. |
| `not_regex` | string | Der Torrent-Name passt nicht zum Muster. |
| `contains` | string | Der Torrent-Name enthält den Text (Groß-/Kleinschreibung wird ignoriert). |
| `contains_strict` | string | Der Torrent-Name enthält den Text (Groß-/Kleinschreibung wird beachtet). |
| `not_contains` | string | Der Torrent-Name enthält den Text nicht (Groß-/Kleinschreibung wird ignoriert). |
| `not_contains_strict` | string | Der Torrent-Name enthält den Text nicht (Groß-/Kleinschreibung wird beachtet). |
| `size_gte` | int | Die Gesamtgröße des Torrents beträgt mindestens so viele Bytes. |
| `size_lte` | int | Die Gesamtgröße des Torrents beträgt höchstens so viele Bytes. |
| `any_file_inside_regex` | string | Irgendeine Datei im Torrent passt zum Muster. |
| `any_file_inside_not_regex` | string | Irgendeine Datei im Torrent passt nicht zum Muster. |
| `any_file_inside_contains` | string | Irgendeine Datei enthält den Text (Groß-/Kleinschreibung wird ignoriert). |
| `any_file_inside_contains_strict` | string | Irgendeine Datei enthält den Text (Groß-/Kleinschreibung wird beachtet). |
| `any_file_inside_not_contains` | string | Irgendeine Datei enthält den Text nicht (Groß-/Kleinschreibung wird ignoriert). |
| `any_file_inside_not_contains_strict` | string | Irgendeine Datei enthält den Text nicht (Groß-/Kleinschreibung wird beachtet). |
| `any_file_inside_size_gte` | int | Irgendeine Datei ist mindestens so viele Bytes groß. |
| `any_file_inside_size_lte` | int | Irgendeine Datei ist höchstens so viele Bytes groß. |
| `added_within_hours` | int | Der Torrent wurde innerhalb dieser vielen Stunden hinzugefügt. Er verlässt das Verzeichnis innerhalb einer Minute, nachdem er älter wird. |
| `added_within_days` | int | Der Torrent wurde innerhalb dieser vielen Tage hinzugefügt. Er verlässt das Verzeichnis auf dieselbe Weise. |
| `added_after` | string | Der Torrent wurde am oder nach diesem Datum hinzugefügt. Format `YYYY-MM-DD` oder `YYYY-MM-DD HH:MM`. |
| `added_before` | string | Der Torrent wurde vor diesem Datum hinzugefügt, gleiche Formate. Wird er mit `added_after` kombiniert, müssen beide zutreffen. |
| `has_episodes` | bool | Episodenerkennung: Staffel-/Episodenmarkierungen oder CRC-Hashes in den Torrent- oder Dateinamen, eine nackte Staffelnummer (`S03`), Episodennummer (`E06`) oder `1x02` im Torrent-Namen, oder eine Reihe nummerierter Dateien. Ein Torrent, dessen größte Datei mindestens das 5-Fache der zweitgrößten beträgt, wird als Film mit Zusatzmaterial gewertet und abgelehnt, ebenso ein Filmpaket: Wenn jedes Video ein anderes Jahr im Namen trägt (ein Jahr in Klammern hat Vorrang vor einem Jahr im Uploader-Tag), oder 2 bis 10 Videos mit je 8 GB oder mehr ohne Jahr in den Namen. |
| `is_music` | bool | Irgendeine Datei endet auf `.m3u`, `.mp3`, `.flac`, `.m4a` oder `.m4b`. |
| `has_tag` | string | Der Torrent trägt diesen Tag. Wirkt als Tor: Ohne ihn kann nichts anderes im Eintrag passen. |
| `not_has_tag` | string | Der Torrent trägt diesen Tag nicht und wirkt auf die gleiche Weise als Tor. |
| `tags_match_all` | list | Jeder aufgeführte Tag ist vorhanden (Groß-/Kleinschreibung wird ignoriert). |
| `tags_match_any` | list | Mindestens ein aufgeführter Tag ist vorhanden. |
| `tags_missing_all` | list | Keiner der aufgeführten Tags ist vorhanden. |
| `tags_missing_any` | list | Mindestens ein aufgeführter Tag fehlt. |
| `provider` | string | Die Veröffentlichung wird von diesem Konto gehalten, benannt über seinen `name` im providers-Block. Ein Tor, kein Treffer: Kombiniert mit einer anderen Bedingung heißt das, dass beide zutreffen müssen. Allein gesetzt nimmt es das gesamte Konto ins Verzeichnis auf. |
| `not_provider` | string | Kein Konto, das die Veröffentlichung hält, ist dieses. Wirkt auf die gleiche Weise als Tor. |
| `and` | list | Jede verschachtelte Bedingung muss zutreffen. |
| `or` | list | Mindestens eine verschachtelte Bedingung muss zutreffen. |

Tags stammen aus der Medienanalyse – die vollständige Liste finden Sie unter [tags.md](tags.md).

Muster werden als `/expression/flags` geschrieben, wobei die Flags beliebige Kombinationen aus `i` (Groß-/Kleinschreibung wird ignoriert), `m` (mehrzeilig), `s` (der Punkt passt auch auf Zeilenumbrüche) und `x` (erweitert) sind. Ein Wert ohne Schrägstriche wird als reiner Go-regulärer Ausdruck kompiliert.

Jede Bedingung in einem Filtereintrag muss zutreffen: `has_episodes: true` und `tags_match_any: [zurg_aud_cze]` im selben Eintrag liefern nur Serien mit tschechischer Tonspur. Schreiben Sie getrennte Einträge oder einen `or:`-Block, wenn schon eine einzelne davon genügen soll. Eine Ausnahme bildet `id`: Ein Eintrag mit `id` passt auf diesen Torrent, unabhängig von seinen anderen Bedingungen, mit Ausnahme von `provider` und `not_provider`. Geben Sie ihm daher einen eigenen Eintrag. Ein expliziter `and:`-Block bedeutet dasselbe wie ein Eintrag und ist bei längeren Bedingungen übersichtlicher:

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### Verzeichnisse pro Konto {#per-account-directories}

Neben `__all__` bekommt jeder konfigurierte Account ein eigenes Verzeichnis, benannt nach ihm: `__realdebrid__`, `__torbox__`, `__alldebrid__`, `__nzb__`. Sie werden nicht konfiguriert, sondern entstehen, weil der Account existiert, und verschwinden, wenn er entfernt wird.

Ist nur ein Account konfiguriert, enthält sein Verzeichnis genau das, was `__all__` enthält. Deshalb wird es in der obersten Ebene des Mounts weggelassen: Ein Scanner oder `find`, der den Mount durchläuft, würde sonst die gesamte Bibliothek doppelt lesen. Auf einem rclone-Mount erscheint es dann gar nicht mehr. Richte deine Medienbibliothek deshalb auf `__all__` aus. Direkte WebDAV- und HTTP-Anfragen für diesen Pfad funktionieren weiterhin.

Jedes dieser Verzeichnisse enthält alles, was der jeweilige Account besitzt, und entscheidet – anders als ein gefiltertes Verzeichnis – auch, wohin Lesezugriffe gehen. Ein Release, das zwei Accounts besitzen, ist ein einziger Eintrag in der Bibliothek. Ohne diese Funktion würde jede Kopie davon von dem Account gestreamt, der im `providers`-Block zuerst sortiert wird:

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

Der Pin schließt die anderen Accounts aus, statt den genannten nur zu bevorzugen. Es gibt kein stilles Failover: Wenn TorBox die Datei nicht liefern kann, schlägt der Lesezugriff unter `__torbox__` fehl, statt still mit den Bytes von Real-Debrid zu antworten. Lesezugriffe an anderen Stellen des Mounts bleiben unberührt und greifen weiterhin normal auf ein Failover zurück.

Daraus ergeben sich zwei Folgen, weil Accounts nicht identische Inhalte haben:

- Ein Verzeichnis listet nur die Dateien auf, die sein Account tatsächlich besitzt. Hat TorBox einen Teil eines Releases heruntergeladen, das Real-Debrid vollständig hat, zeigt `__torbox__` nur diesen Teil.
- Ob eine Datei defekt ist, wird pro Account beurteilt. Eine Datei, die auf Real-Debrid tot, auf TorBox aber intakt ist, liefert unter `__realdebrid__` einen 404-Fehler und lässt sich unter `__torbox__` abspielen, während der restliche Mount sie weiterhin ausliefert.

Das Verzeichnis trägt den `name` des Accounts; ist keiner gesetzt, wird der `type` verwendet. Zwei Accounts beim selben Dienst brauchen unterschiedliche Namen (`rd-main`, `rd-backup`) und bekommen dann je ein eigenes Verzeichnis. Das Usenet-Backend heißt standardmäßig `nzb`, erscheint also als `__nzb__`. Wenn du lieber `__usenet__` durchsuchen möchtest, setze `name: usenet` bei diesem Provider-Eintrag.

Du kannst einen Account später umbenennen. zurg sieht dann dieselben Releases unter dem neuen Namen und verschiebt sie dorthin. Das alte Verzeichnis verschwindet mit dem alten Namen. Zeigt ein Medienserver auf dieses Verzeichnis, richte ihn vorher auf den neuen Namen aus.

Da dasselbe Release unter jedem Account erscheint, der es besitzt, sowie in deinen gefilterten Verzeichnissen, solltest du einen Medienserver auf einen Teil des Mounts richten und nicht auf den ganzen Mount. Sonst scannt er dieselben Inhalte mehrmals.

Ein Account, der nach einem Verzeichnis benannt ist, das zurg bereits verwendet (`all`, `unplayable`, `dump`, `downloads`), bekommt kein eigenes Verzeichnis. zurg gibt beim Start stattdessen eine Warnung aus und übernimmt das bestehende Verzeichnis nicht.

### Lokale Debrid-Kataloge {#local-debrid-catalogs}

Jeder Debrid-Anbieter-Eintrag akzeptiert einen optionalen `library`-Block:

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` ist standardmäßig `provider`. Mit `local` bestimmen portable `.zurgtorrent`-Dateien die Mitgliedschaft, und die Wiedergabe verwendet die Zugangsdaten dieses Kontos. `path` ist standardmäßig `torrents/<resolved-account-name>` und muss unterhalb von `torrents/` bleiben. zurg legt den Ordner nicht selbst an: Erstelle ihn selbst, damit auf eine nicht eingehängte Freigabe gewartet wird, statt sie als leere Bibliothek zu lesen. Dasselbe Quellverzeichnis kann nicht zu zwei aktivierten Konten gehören. NZB-Anbieter behalten ihre bestehende `nzbs/`-Bibliothek.

In diesem Beispiel verwenden beide RD-Tokens den einen Katalog in `torrents/rd-local/`. Der zweite Token braucht keinen Anbietereintrag und kein Verzeichnis, und seine Torrent-Bibliothek wird nicht importiert. `download_tokens` behält sein Bandbreiten-Fallback-Verhalten; es erzwingt nicht, dass jeder Download über den zweiten Token läuft. Zwei getrennte lokale Anbietereinträge besitzen dagegen zwei eigenständige Katalogverzeichnisse, auch wenn beide Real-Debrid sind. Zugangsdaten bleiben in der Konfiguration und werden niemals in portable Dateien exportiert.

Siehe [portable Bibliotheken](../guides/local-libraries.md) für Offline-Export, Migration aus `dump/`, Freigabe-Semantik und Wiedergabegrenzen.

#### Einen Online-Account in eine lokale Bibliothek auslagern {#offloading-an-online-account-into-a-local-library}

Ein Real-Debrid- oder AllDebrid-Konto, das seinen Katalog selbst besitzt (kein `source` oder `source: provider`), kann seine fertigen Releases in eine lokale Bibliothek verschieben und vom Konto löschen. Dadurch werden deren Slots wieder frei:

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `library.offload_to` | keiner | Name eines aktivierten `source: local`-Eintrags desselben Typs. Nur `realdebrid`- und `alldebrid`-Konten akzeptieren ihn, da nur deren Links nach dem Löschen des Torrents weiter funktionieren. Er darf nicht auf das Konto selbst verweisen. |
| `library.offload_after_mins` | `30` | Wie lange ein Release auf dem Konto vollständig sein muss, bevor es automatisch verschoben wird. Gezählt wird ab dem Zeitpunkt, an dem zurg es zum ersten Mal als vollständig gesehen hat. Ein Neustart startet die Wartezeit daher neu. Benötigt `offload_to`. |

Ein Release wird nur verschoben, wenn jede Datei einen Link hat, den ein anderes Konto einlösen könnte, nichts es gerade repariert oder herunterlädt, kein Sonarr- oder Radarr-Job im qBittorrent-Endpoint es noch auflistet und das Verschieben seinen Ordnernamen und alle Verzeichnisse, in denen es liegt, beibehält. Sein Ordner bleibt an seinem bisherigen Ort, und es wird kein Medienserver-Scan gestartet. Auf der Release-Seite im Dashboard kannst du ein einzelnes Release von Hand verschieben, mit oder ohne `offload_to`. Die Reihenfolge der Schritte, was passiert, wenn einer fehlschlägt, und wie lokale Wiedergabe bei einem geteilten Token geschützt ist, findest du unter
[portable Bibliotheken](../guides/local-libraries.md#offload-an-online-account-into-a-local-library).
