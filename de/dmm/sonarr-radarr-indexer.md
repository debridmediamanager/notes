# Welchen Indexer sollte ich in Sonarr und Radarr für Debrid nutzen? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

**DMM als Indexer** und **zurg als Download-Client** verwenden. DMM sucht nach Releases. zurg nimmt einen Grab entgegen, fügt ihn bei deinem Anbieter hinzu und stellt die Dateien zum Import bereit. Beide Funktionen setzen eine [Sponsorschaft](../guides/sponsorship.md) voraus.

Zum Beispiel gibt eine Radarr-Suche mit `/rd/cached` nur Releases zurück, die DMM als auf Real-Debrid zwischengespeichert erfasst hat. Mit `/rd` siehst du zusätzlich auch nicht zwischengespeicherte Releases. Ein Cache-Treffer beschreibt, was DMM zum Zeitpunkt der Suche bekannt ist. Der Anbieter muss den Grab trotzdem annehmen.

## Welcher Feed {#which-feed}

Jeder Feed ist eine URL. Trage die für deinen Dienst in Sonarr, Radarr oder Prowlarr ein:

| Dein Dienst | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Die Feeds für Real-Debrid, AllDebrid und Debrid-Link kommen aus DMMs eigenen Aufzeichnungen. Bei TorBox, Premiumize und Offcloud musst du zuerst deinen Schlüssel für diesen Dienst verknüpfen: Auf DMMs [Torznab-Seite](https://debridmediamanager.com/torznab) klickst du auf **Link a provider key**.

Jede gecachte Veröffentlichung zeigt **100 seeders**. Lass `/cached` aus der URL weg, dann bekommst du jede Veröffentlichung, die DMM kennt, und die gecachten kommen zuerst. Eine Veröffentlichung, die nicht gecacht ist, muss dann erst auf deinem debrid-Dienst heruntergeladen werden, bevor sie abspielt. Auf DMMs [Torznab-Seite](https://debridmediamanager.com/torznab) findest du weitere Kombinationen.

## Was du brauchst {#what-you-need}

- **Eine Sponsorschaft.** Werde Sponsor auf [gatekeeper](https://gatekeeper.debridmediamanager.com/). Damit bekommst du deinen DMM-API-Schlüssel. Derselbe 64-stellige Schlüssel funktioniert für Torznab und Newznab.
- **zurg als Download-Client.** zurg antwortet Sonarr und Radarr als qBittorrent für Torrents und als SABnzbd für Usenet. Beide gibt es in zurgs Nightly-Builds, die mit derselben Sponsorschaft kommen.

## Feed zu Sonarr oder Radarr hinzufügen {#add-the-feed-to-sonarr-or-radarr}

1. In Sonarr oder Radarr öffne **Settings**, dann **Indexers**, und drück auf **+**.
2. Wähle **Torznab**.
3. Trag Folgendes ein:
   - **Name**: `DMM`
   - **URL**: der Feed für deinen Dienst aus der Tabelle oben
   - **API Path**: `/api`
   - **API Key**: dein DMM-API-Key
4. Drück auf **Test**. Ein grüner Haken heißt, DMM hat geantwortet. Drück dann auf **Save**.

Für Usenet wähl in Schritt 2 **Newznab** und nimm `https://debridmediamanager.com/api/newznab` als URL. Der Rest bleibt gleich.

**Prowlarr im Einsatz?** [Füg den Feed hinzu und verbinde jede App](prowlarr.md). Sobald er synchronisiert ist, test den Eintrag in Sonarr und Radarr. [Vergleich den vollständigen und den gecachten Feed](torznab-comparison.md), falls manche Ergebnisse zu fehlen scheinen.

## zurg als Download-Client hinzufügen {#add-zurg-as-the-download-client}

Der Indexer findet Releases. zurg sorgt dafür, dass sie in deinem Debrid-Konto landen, und lässt Sonarr und Radarr sie importieren, ohne etwas zu kopieren.

- Torrents: [Sonarr und Radarr mit Torrents](../zurg/guides/sonarr-radarr-torrents.md). zurg antwortet als qBittorrent.
- Usenet: [Sonarr und Radarr für Usenet](../zurg/guides/sonarr-radarr.md). zurg antwortet als SABnzbd.

Wenn beides eingerichtet ist, war ein Grab aus dem Real-Debrid-Feed 10 Sekunden nachdem er gesendet wurde in Radarrs Bibliothek.

## Wo ist die Anfrage stehen geblieben? {#where-did-the-request-stop}

1. **Suche.** Prüfe den Indexer-Verlauf in der App, die die Anfrage gesendet hat. Ein `429` von DMM Torznab bedeutet, dass das Anfragelimit erreicht wurde. Die [Torznab-Limits](https://debridmediamanager.com/torznab) erlauben normalerweise 20 Suchen pro Minute und Sponsoring. Ein Schlüssel, den Sonarr und Radarr gemeinsam nutzen, hat ein gemeinsames Kontingent. Pausiere wiederholte Suchen und lass das Zeitfenster ablaufen, bevor du einen Titel erneut versuchst.
2. **Cache.** Wenn die Suche erfolgreich war, aber leer zurückkam, vergleiche denselben Titel mit und ohne `/cached`. Ein Ergebnis nur im breiteren Feed bedeutet, dass der Cache-Filter es ausgeschlossen hat. Wenn beide leer sind, prüfe Titel, Provider und die anderen Filter.
3. **Grab.** Wenn die Veröffentlichung erschien, der Client sie aber abgelehnt hat, vergleiche den Verlauf des Download-Clients und das zurg-Log zum Zeitpunkt der Anfrage. Prüfe, welcher Dienst den Fehler gemeldet hat, bevor du die Indexer-Einstellungen änderst.
4. **Import.** Wenn der Client fertig ist, schau dir den Pfad an, den die Warteschlange in Sonarr oder Radarr meldet. Der importierende Prozess muss diesen Pfad sehen und lesen können. Bei Docker prüfe den Pfad im importierenden Container. Wenn Sonarr [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md) meldet, vergleiche beide Pfade. Siehe [die Anleitung zum Torrent-Import](../zurg/guides/sonarr-radarr-torrents.md).

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| **Test** zeigt `Invalid API Key` | Der DMM-API-Schlüssel ist falsch oder abgeschnitten. Kopiere ihn erneut von DMMs [Torznab-Seite](https://debridmediamanager.com/torznab) oder [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM lehnt außerdem einen Schlüssel ab, dessen Sponsoring abgelaufen ist. Verlängere es auf gatekeeper. |
| `Invalid API Key` beim TorBox-, Premiumize- oder Offcloud-Feed, obwohl der Schlüssel bei den anderen funktioniert | Dein Schlüssel für diesen Dienst ist nicht verknüpft. DMM antwortet mit `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Verknüpfe ihn unter **Link a provider key** auf der [Torznab-Seite](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | Die URL endet auf `/api`. Sonarr und Radarr fügen den **API Path** selbst hinzu. Entferne `/api` aus der URL. |

Immer noch nicht weitergekommen? Frag im **dmm-support**-Forum auf [Discord](https://discord.com/invite/7u4YjMThXP) nach. [Hilfe bekommen](../guides/remote-help.md) erklärt, was du angeben solltest.

## Fragen {#questions}

### Brauche ich Prowlarr? {#do-i-need-prowlarr}

Nein. Füg den Feed direkt zu Sonarr und Radarr hinzu. Prowlarr erspart dir nur, ihn zweimal eintippen zu müssen.

### Brauche ich andere Indexer? {#do-i-need-other-indexers}

Für den Anfang nicht. Sie können später auch eigene Torrent-Indexer neben DMM hinzufügen. Ein Release von diesen läuft genauso über zurg.

### Funktioniert Seerr damit? {#does-seerr-work-with-this}

Ja. Seerr, Overseerr und Jellyseerr können DMM ebenfalls anstelle von Sonarr und Radarr verwenden. Siehe [Seerr über DMM](seerr.md).

### Gibt es einen kostenlosen Indexer von DMM? {#is-there-a-free-indexer-from-dmm}

Die Feeds sind ein Vorteil für Sponsoren. Ohne Sponsoring suchst du direkt auf [DMM](https://debridmediamanager.com) und fügst die Releases von dort zu deinem debrid-Konto hinzu. Mit Real-Debrid kann zurgs kostenlose öffentliche Version dann [die Dateien als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md) für Plex.
