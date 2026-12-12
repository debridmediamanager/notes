# Wie bekomme ich gecachte debrid-Ergebnisse in Prowlarr? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Füge in Prowlarr **Generic Torznab** hinzu. Für Real-Debrid fügst du `https://debridmediamanager.com/api/torznab/rd/cached` in **Url** ein und deinen DMM-API-Schlüssel in **API Key**. Die Endung `/cached` beschränkt diesen Feed auf Releases, die DMM als gecacht erfasst hat.

Prowlarr verwaltet den Indexer für Sonarr und Radarr. Wenn du nur eine der beiden Apps betreibst, kannst du [DMM direkt hinzufügen](sonarr-radarr-indexer.md). In beiden Fällen brauchst du für Downloads einen separaten Download-Client wie [zurg](../zurg/guides/sonarr-radarr-torrents.md).

## Die Einrichtung ansehen {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Auf YouTube ansehen, auf [Englisch](https://youtu.be/Kol1vlQkDk4) oder [brasilianischem Portugiesisch](https://youtu.be/chyWrwBz2yg).

## 1. Den Feed hinzufügen {#1-add-the-feed}

1. Hol dir deinen DMM-API-Schlüssel von der [Torznab-Seite](https://debridmediamanager.com/torznab). Du brauchst eine aktive [Sponsorschaft](../guides/sponsorship.md).
2. Öffne in Prowlarr **Indexers**, drück auf **Add Indexer** und suche nach **Generic Torznab**. Wähle das Ergebnis für Torrents aus.

![Prowlarrs Fenster Add Indexer, gefiltert auf eine Zeile Generic Torznab](../assets/prowlarr/pick.webp)

3. Gib dem Feed einen eindeutigen Namen wie `DMM RD cached`. Lass **Enable** eingeschaltet. Verwende für den ersten Test das Sync-Profil **Standard** und lass **Tags** leer.
4. Wähle eine URL. Falls **API Path** sichtbar ist, lass ihn auf `/api`. Prowlarr hängt diesen Pfad an die URL an.

| Provider | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

Bei TorBox benutzt du zuerst **Link a provider key** auf DMMs Torznab-Seite. Das Feld in Prowlarr verlangt weiterhin deinen DMM-Schlüssel. [Andere Provider und Feed-Optionen](sonarr-radarr-indexer.md#which-feed)

![Einstellungen von Generic Torznab mit Beispielname, Real-Debrid-Feed und Platzhalter-Schlüssel](../assets/prowlarr/feed.webp)

5. Gib den Schlüssel ein, drück auf **Test** und speichere, sobald der Test erfolgreich ist. Der Screenshot zeigt einen Platzhalter. Halte deinen echten Schlüssel aus Screenshots heraus.
6. Suche unter **Search** nach einem Titel und prüfe, welcher Indexer jedes Ergebnis geliefert hat. Andere aktivierte Indexer können weiterhin nicht gecachte Releases liefern. [Vergleiche die beiden DMM-Feeds](torznab-comparison.md), wenn du eine andere Anzahl erwartet hast.

## 2. Sonarr und Radarr verbinden {#2-connect-sonarr-and-radarr}

Öffne **Settings** → **Apps**. Wenn eine App schon verbunden ist, prüfe lieber deren Einstellungen, statt sie ein zweites Mal hinzuzufügen. Andernfalls drücke unter **Applications** auf **+** und wähle die App aus.

| Feld | Was dort hineingehört |
|---|---|
| Prowlarr Server | Die Adresse, über die die andere App Prowlarr erreicht |
| Sonarr Server oder Radarr Server | Die Adresse, über die Prowlarr diese App erreicht |
| API Key | Der eigene Schlüssel der empfangenden App aus **Settings** → **General** |

In einem gemeinsamen Docker-Netzwerk mit den Diensten `prowlarr`, `sonarr` und `radarr` haben wir `http://prowlarr:9696`, `http://sonarr:8989` und `http://radarr:7878` verwendet. Nimm die Namen und internen Ports aus deinem eigenen Netzwerk. In getrennten Containern zeigt `localhost` auf den aufrufenden Container selbst.

In frischen Apps haben wir **Full Sync** verwendet. Damit kann Prowlarr Änderungen überschreiben, die du an seinen Indexern direkt in Sonarr oder Radarr vornimmst. Lies dir die [Sync-Optionen von Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) durch, bevor du eine bestehende Installation änderst. Teste und speichere jede App.

![Prowlarr mit Sonarr und Radarr unter Applications, jeweils mit Full Sync](../assets/prowlarr/apps.webp)

## 3. Beide Seiten prüfen {#3-check-both-ends}

Drücke in Prowlarr auf **Sync App Indexers**. Öffne in Sonarr und Radarr **Settings** → **Indexers**. Suche nach `DMM RD cached (Prowlarr)` und teste diesen Indexer. Ein erfolgreicher Test in Prowlarr allein prüft nur die erste Verbindung.

Fehlt der Eintrag, prüfe die App-Verbindung und die Tags an der App und am Indexer. Besteht der Eintrag seinen Test, aber ein fertiger Download bleibt in der Queue, [prüfe den Importpfad](../guides/sonarr-stuck-importing.md).

**Getestet am 12. Dezember 2026.** Prowlarr 2.5.2.5491 lieferte fünf Ergebnisse für *Sintel*, jedes mit 100 Seeders. Radarr fand dieselben fünf über Prowlarr. Der synchronisierte Feed bestand die Tests in Sonarr 4.0.20.3014 und Radarr 6.3.0.10514. Der Test nutzte den Live-Feed von Real-Debrid über ein lokales Relais, das den Testschlüssel lieferte. Beide URLs gaben ihre Torznab-Capabilities zurück. Wir haben keine TorBox-Suche durchgeführt und keinen Download gestartet.
