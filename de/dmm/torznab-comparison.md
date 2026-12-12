# Welchen Torznab-Indexer sollte ich für Real-Debrid verwenden? {#which-torznab-indexer-should-i-use-for-real-debrid}

Für Sonarr oder Radarr solltest du zuerst **DMMs Feed nur für gecachte Releases** verwenden, wenn du nur Releases haben willst, die DMM aktuell als bei Real-Debrid verfügbar verzeichnet. Wenn bei einem seltenen Titel gar nichts gefunden wird, prüfe den vollständigen Feed, bevor du am Rest deines Setups etwas änderst. Für beide Feeds ist eine [Sponsorschaft](../guides/sponsorship.md) erforderlich.

| Dein Ziel | Zu verwendende URL | Kompromiss |
|---|---|---|
| Nicht warten, bis ein Torrent fertig geladen ist | `https://debridmediamanager.com/api/torznab/rd/cached` | Weniger Ergebnisse. Ein Cache-Eintrag kann veraltet sein. |
| Sehen, was sonst noch verfügbar ist | `https://debridmediamanager.com/api/torznab/rd` | Enthält auch nicht gecachte Releases. Ein Download kann Zeit brauchen oder fehlschlagen, wenn niemand den Torrent seedet. |

In beiden Fällen ist DMM der Indexer. Füge ihn [direkt in Sonarr oder Radarr](sonarr-radarr-indexer.md) hinzu oder [verwalte ihn mit Prowlarr](prowlarr.md). Wenn du Prowlarr bereits nutzt, behalte dort nur eine Kopie des Feeds, damit du ihn an einer einzigen Stelle ändern kannst.

## Was ändert sich, wenn du /cached anhängst? {#what-changes-when-you-add-cached}

Für *Sintel* enthielt die erste Seite des vollständigen Real-Debrid-Feeds 100 Releases. Fünf davon trugen DMMs Cache-Markierung. Der gefilterte Feed lieferte fünf zurück. Für *Tears of Steel* lieferte der vollständige AllDebrid-Feed 69 Releases, der gefilterte Feed keines. In beiden Fällen funktionierte der Indexer.

Jede Zelle zeigt **nur gecachte Ergebnisse / alle Feed-Ergebnisse** auf der ersten Seite. Wir haben DMM am 12. Dezember 2026 abgefragt.

| Film | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Prüfe deine eigenen Ergebnisse {#check-your-own-results}

1. Wähle einen Film aus. Verwende für beide Suchen denselben Anbieter und behalte die Kategorie- und Qualitätsfilter bei.
2. Führe eine interaktive Suche nur über den Cache-Feed durch. Notiere die Anzahl der Treffer und prüfe, welcher Indexer die Ergebnisse geliefert hat.
3. Vergleiche das Ergebnis mit derselben Suche über den vollständigen Feed. Wenn du automatische Suchen aktiviert hast, verwende ein separates Testprofil, damit ein breiterer Feed keinen ungewollten Download auslösen kann.
4. Achte bei DMM-Ergebnissen auf **100 seeders**. DMM verwendet diesen Wert als Cache-Markierung. Er zählt nicht die Leute, die die Datei teilen. Andere Indexer nutzen dieses Feld möglicherweise anders.

Eine Null bei beiden Feeds sagt dir weniger. Prüfe die Film-ID, die Kategorien und den [Indexer-Test](sonarr-radarr-indexer.md#when-something-is-wrong), bevor du daraus schließt, dass der Anbieter nichts hat.

## So haben wir gezählt {#how-we-counted}

Wir haben 24 Live-Torznab-Anfragen gestellt. Dabei haben wir `t=movie`, ein Limit von 100 für die erste Seite und die IMDb-IDs `1727587`, `1254207`, `2285752` und `0807840` verwendet, in der Reihenfolge der Tabelle. Für jeden Film und jeden Anbieter haben wir die RSS-Einträge im vollständigen Feed und dann im Feed mit nur gecachten Ergebnissen gezählt. In allen 12 Paaren stimmte die gefilterte Anzahl mit der Anzahl der Einträge überein, die auf der ersten vollständigen Seite mit 100 Seeders markiert waren.

Dies sind die DMM-Einträge für vier Filme. Hinter einer Seite mit 100 Ergebnissen können noch weitere Ergebnisse folgen. Wir haben keine Dateien bei den Anbietern angefragt, die Wiedergabe nicht überprüft und auch nicht deren gesamten Katalog gemessen. Die Stichprobe ist zu klein, um Abonnements in eine Rangfolge zu bringen.
