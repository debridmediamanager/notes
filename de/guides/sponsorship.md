# Was dir eine Sponsoring gibt {#what-a-sponsorship-gives-you}

DMM und rex sind kostenlos. Sponsoring hält sie kostenlos und finanziert das Hosting und die Entwicklung, zurg eingeschlossen. Diese Seite listet alle Vorteile auf und zeigt, wo du sie einrichtest.

Werde Sponsor auf [gatekeeper](https://gatekeeper.debridmediamanager.com/). Melde dich dort an, um deinen DMM-API-Schlüssel zu sehen. **Open DMM with this key** verknüpft ihn in diesem Browser. Trage denselben Schlüssel in den anderen Diensten ein, die danach fragen. Behalte ihn für dich, denn er funktioniert wie ein Passwort.

Die Vorteile hängen am Sponsoring. Endet es, stoppt DMM sie bei der nächsten Anfrage. Bereits installierte Jellyfin- und Emby-Plugins funktionieren weiter, aber neue Downloads und Updates hören auf. Gatekeeper entzieht beim nächsten Check den zurg-Zugriff und die Discord-Rolle. **Reset key** macht den alten Schlüssel überall auf einmal ungültig.

## zurg

| Was du bekommst | Wo |
|---|---|
| Nightly-Builds mit allen Providern und Usenet sowie das Docker-Image | [zurg-Einrichtung](../zurg/setup/index.md) nach dem Annehmen der GitHub-Einladung |
| Das Ausführen der zurg+rex-Android-App, ein Plex-Server auf deinem Handy (zurg-2.0-Sponsorzugang; die App selbst ist ein kostenloser Download) | [Android-Anleitung](../zurg/guides/android.md) nach dem Annehmen der GitHub-Einladung |
| Der vollständige zurg-Quellcode | Das private Repository auf GitHub |
| Jede Veröffentlichung mit dem Namen für rex und Plex | `dmm_api_key` in der [zurg-Konfiguration](../zurg/reference/config.md) |
| DMM-Medieninformationen, ohne die Datei zuerst lesen zu müssen, und Sprachprüfungen, bevor eine Veröffentlichung hinzugefügt wird | Nichts darüber hinaus außer `dmm_api_key` |
| Die `__magic__`-Ordner, die bei Aktivierung automatisch sortiert werden | [\_\_magic\_\_](../zurg/guides/magic.md) |
| Deine DMM-Wunschliste, die von zurg abgerufen wird | [DMM-Wunschliste](../zurg/guides/dmm-wanted.md) |
| DMM-Usenet- und Torrent-Indexer, die durchsucht werden, wenn du keine eigenen hast | `dmm_api_key` plus ein Usenet-Provider oder ein Debrid-Konto, das Torrents hinzufügen kann |
| Veröffentlichungen, die nach der Originalsprache jedes Titels ausgewählt werden | `original` in [Audio- und Untertitelsprachen](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) |
| Ein Wunschfilm, den kein Indexer führt, wird vom offiziellen YouTube-Upload gestreamt | [Einen Film von YouTube streamen](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

Die `dmm_api_key`-Funktionen benötigen einen zurg-Nightly-Build. Der kostenlose öffentliche Build enthält sie nicht.

## DMM

| Was du bekommst | Wo |
|---|---|
| Eine Wunschliste, die zurg mit neuen Episoden und Upgrades abruft. Befüllen kannst du sie aus DMM oder Kodi oder Trakt-, MDBList-, TMDB- und Simkl-Listen oder aus einem Radarr- oder Sonarr-Backup | [DMM-Wunschliste](../zurg/guides/dmm-wanted.md) |
| Anfragen aus Seerr oder Overseerr oder Jellyseerr landen auf deiner Wunschliste | [Seerr über DMM](../dmm/seerr.md) |
| Jedes Easynews-Ergebnis mit einem Klick an deinen zurg schicken | Die Easynews-Ergebnisse auf einer Film- oder Serienseite in DMM |
| DMM als Newznab-Indexer für Usenet | DMMs [Newznab-Seite](https://debridmediamanager.com/newznab) |
| DMM als Torznab-Indexer mit nur gecachten Feeds für Real-Debrid und AllDebrid und Debrid-Link und TorBox und Premiumize und Offcloud | DMMs [Torznab-Seite](https://debridmediamanager.com/torznab). TorBox, Premiumize und Offcloud brauchen zusätzlich ihren verknüpften Dienst-Schlüssel |
| Sieben Jellyfin-Plugins für debrid- und Usenet-Bibliotheken und sechs Emby-Plugins für debrid-Bibliotheken ganz ohne eingebundenen Speicher | DMMs [Jellyfin-](https://debridmediamanager.com/jellyfin) und [Emby-Seite](https://debridmediamanager.com/emby) |
| Zehn weitere Streams pro Titel in Stremio Cast und Kodi statt fünf | DMM Settings für Real-Debrid, TorBox und AllDebrid; die Cast-Seite des jeweiligen Anbieters für die anderen |
| NZB-Uploads kommen zuerst, mit 2 TB Usenet pro Tag statt 300 GB | DMMs Usenet-Tab |
| Dieselbe Priorität und dasselbe Kontingent für Sonarr und Radarr | Dein DMM-API-Key nach deinem Real-Debrid-Token im Feld API Key, wie die [SABnzbd-Seite](https://debridmediamanager.com/sabnzbd) von DMM zeigt. Password leer lassen |
| Drei Torrent-Uploads gleichzeitig nach Real-Debrid statt einem | Die Upload-Buttons bei DMM-Suchergebnissen und in der Bibliothek |
| Add to DMM Wanted und ein Wanted-Ordner in Kodi | Kodi über DMMs [Kodi-Seite](https://debridmediamanager.com/kodi) koppeln |
| Die DMM-API für Release-Namen, Cache-Prüfungen, Mediendetails und Metadaten | [API-Doku](https://debridmediamanager.com/api-docs) |

## rex

rex ist kostenlos und braucht kein Sponsoring, auch auf Android: [rex für Android](../rex/android.md) betreibt rex und seine Addons auf einem Handy oder einer TV-Box. Sponsoren bekommen außerdem zurg+rex (in der Tabelle oben), das ihre Debrid- und Usenet-Bibliothek mit rex auf dem Gerät verbindet. Mit einem Schlüssel fügt [rex-stremio](../rex/stremio.md) Debrid-Streams von Torrents hinzu, für die DMM bereits eine Prüfung hat. So geht das in Sekunden statt jeden Torrent einzeln zu prüfen. Füge ihn in das Feld **DMM** von rex-stremio ein. Es teilt seine Prüfungen von Torrent-Dateien mit DMM, außer du schaltest das aus.

## Hilfe {#help}

| Was du bekommst | Wo |
|---|---|
| Kostenlose Hilfe per Fernzugriff bei zurg und rex direkt in deinem Terminal, während du zuschaust | [Hilfe bekommen](remote-help.md) |
| Die Sponsor-Rolle auf Discord | Discord auf gatekeeper verbinden |

## Verdiene es dir ohne Bezahlung {#earn-it-without-paying}

Erfülle Anfragen auf dem [Anfrage-Board](https://debridmediamanager.com/requests) von DMM. Für jede 10 Anfragen gibt es 7 Tage der DMM-Vorteile von oben. Pro Person zählt pro Tag nur eine Erfüllung. Verknüpfe den Key von einem kostenlosen gatekeeper-Account auf dem Board, um sie zu sammeln.

Die verdiente Zeit schaltet die DMM-Tabelle von oben frei. Sie schaltet nicht den zurg-Nightly, den Quellcode, die Discord-Rolle, die Fernhilfe oder die Android-App frei. Dafür brauchst du ein bezahltes Sponsoring. Die `dmm_api_key`-Funktionen brauchen außerdem einen Nightly.

Hängst du fest? Frag im **dmm-support**-Forum auf [Discord](https://discord.com/invite/7u4YjMThXP) nach.
