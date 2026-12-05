# Welchen Indexer sollte ich in Sonarr und Radarr für Debrid nutzen? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Verwende den **Torznab-Feed von DMM** zusammen mit **zurg** als Download-Client. Der Feed listet die Releases auf, die dein debrid-Dienst bereits im Cache hat. Sonarr oder Radarr greift sich eines davon, und zurg legt es in deinem debrid-Konto ab. Die Episode oder der Film wird wenige Sekunden später importiert. Es wird nichts heruntergeladen, und ein Grab wartet nie auf einen Torrent ohne Seeder. Für Usenet erledigt der **Newznab-Feed** von DMM dieselbe Aufgabe. Beide Feeds sind für [DMM-Sponsoren](../guides/sponsorship.md) gedacht und benötigen deinen DMM-API-Schlüssel.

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

1. In Sonarr oder Radarr öffnest du **Settings**, dann **Indexers**, und klickst auf **+**.
2. Wähl **Torznab**.
3. Trag ein:
   - **Name**: `DMM`
   - **URL**: den Feed für deinen Dienst aus der Tabelle oben
   - **API Path**: `/api`
   - **API Key**: dein DMM-API-Key
4. Klick auf **Test**. Ein grünes Häkchen heißt, dass DMM geantwortet hat. Dann klick auf **Save**.

Für Usenet wählst du in Schritt 2 **Newznab** und nutzt `https://debridmediamanager.com/api/newznab` als URL. Der Rest ist gleich.

**Lieber Prowlarr?** Öffne **Indexers**, klick auf **Add Indexer** und wähl **Generic Torznab**. Trag **Url**, **API Path** und **API Key** genauso ein, klick auf **Test** und speichere. Prowlarr gibt den Feed dann selbst an Sonarr und Radarr weiter.

## zurg als Download-Client hinzufügen {#add-zurg-as-the-download-client}

Der Indexer findet Releases. zurg sorgt dafür, dass sie in deinem Debrid-Konto landen, und lässt Sonarr und Radarr sie importieren, ohne etwas zu kopieren.

- Torrents: [Sonarr und Radarr mit Torrents](../zurg/guides/sonarr-radarr-torrents.md). zurg antwortet als qBittorrent.
- Usenet: [Sonarr und Radarr für Usenet](../zurg/guides/sonarr-radarr.md). zurg antwortet als SABnzbd.

Wenn beides eingerichtet ist, war ein Grab aus dem Real-Debrid-Feed 10 Sekunden nachdem er gesendet wurde in Radarrs Bibliothek.

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| **Test** zeigt `Invalid API Key` | Der DMM-API-Schlüssel ist falsch oder abgeschnitten. Kopiere ihn erneut von DMMs [Torznab-Seite](https://debridmediamanager.com/torznab) oder [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM akzeptiert auch keinen Schlüssel, dessen Sponsoring abgelaufen ist. Verlängere es auf gatekeeper. |
| `Invalid API Key` beim TorBox-, Premiumize- oder Offcloud-Feed, obwohl der Schlüssel bei den anderen funktioniert | Dein Schlüssel für diesen Dienst ist nicht verknüpft. DMM antwortet mit `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Verknüpfe ihn unter **Link a provider key** auf der [Torznab-Seite](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | Die URL endet auf `/api`. Sonarr und Radarr fügen den **API Path** selbst hinzu. Entferne `/api` aus der URL. |
| Eine Suche findet nichts | DMM hat noch keine gecachte Veröffentlichung dieses Titels bei deinem Dienst. Probiere die URL ohne `/cached` oder suche den Titel auf [DMM](https://debridmediamanager.com). |
| Grabs schlagen fehl oder werden nie importiert | Das liegt am Download-Client. Siehe die Fehlerbehebung unter [Sonarr und Radarr mit Torrents](../zurg/guides/sonarr-radarr-torrents.md). |

Immer noch nicht weiter? Frag im Forum **dmm-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe bekommen](../guides/remote-help.md) erklärt, was du angeben solltest.

## Fragen {#questions}

### Brauche ich Prowlarr? {#do-i-need-prowlarr}

Nein. Füg den Feed direkt zu Sonarr und Radarr hinzu. Prowlarr erspart dir nur, ihn zweimal eintippen zu müssen.

### Brauche ich andere Indexer? {#do-i-need-other-indexers}

Für den Anfang nicht. Sie können später auch eigene Torrent-Indexer neben DMM hinzufügen. Ein Release von diesen läuft genauso über zurg.

### Funktioniert Seerr damit? {#does-seerr-work-with-this}

Ja. Seerr, Overseerr und Jellyseerr können DMM ebenfalls anstelle von Sonarr und Radarr verwenden. Siehe [Seerr über DMM](seerr.md).

### Gibt es einen kostenlosen Indexer von DMM? {#is-there-a-free-indexer-from-dmm}

Die Feeds sind ein Vorteil für Sponsoren. Ohne Sponsoring suchst du direkt auf [DMM](https://debridmediamanager.com) und fügst die Releases von dort zu deinem debrid-Konto hinzu. Mit Real-Debrid kann zurgs kostenlose öffentliche Version dann [die Dateien als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md) für Plex.
