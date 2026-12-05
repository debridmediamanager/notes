# Was jedes Teil macht {#what-each-piece-does}

Die Namen sagen nicht direkt, was sie tun, daher hier je eine Zeile zu jedem. Alles, was nicht mit **For sponsors** markiert ist, ist kostenlos. Welche du brauchst, findest du unter [Wähle dein Setup](choose-your-setup.md).

## Die drei Projekte {#the-three-projects}

| Name | Was es macht |
|---|---|
| [DMM](https://debridmediamanager.com) (Debrid Media Manager) | Eine Website, um Releases zu finden und sie zu deinem Debrid-Konto hinzuzufügen. Sie durchsucht auch Usenet und Easynews |
| [zurg](../zurg/index.md) | Jedes Debrid-Konto und Usenet als eine einzige Bibliothek. Plex, Jellyfin und Emby lesen sie als Ordner, Infuse und Kodi über WebDAV, und rex greift direkt darauf zu. Aktuelle Builds sind für Sponsoren gedacht |
| [rex](../rex/index.md) | Ein Medienserver für die Plex-Apps ohne eigene Dateien. zurg oder ein Addon sagt ihm, was verfügbar ist. Kostenlos für den persönlichen Gebrauch |

## Direkt in DMM streamen {#watching-straight-from-dmm}

Dafür brauchst du keinen Server.

| Name | Was es macht |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | Ein Stremio-Addon, das Releases aus deinem Debrid- oder Easynews-Konto abspielt. Es funktioniert auch in Nuvio |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | Durchsuche, suche und spiele Inhalte aus deinem Debrid- oder Easynews-Konto direkt in Kodi ab |
| [DMM Mobile](https://debridmediamanager.com/mobile) | Die App von DMM: Die Filme und Serien aus deinem Debrid-Konto, abgespielt auf einem Android-Handy, Tablet oder Fernseher, oder auf einem iPhone oder iPad über AltStore oder SideStore |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | Ein Button in DMM, der eine Datei in deinem eigenen Player öffnet, wie VLC oder Infuse |

## rex mit Inhalten füttern {#feeding-rex}

| Name | Was es macht |
|---|---|
| [rex-stremio](../rex/stremio.md) | Macht deine Stremio-Addons zu rex-Bibliotheken, damit sie in den Plex-Apps abgespielt werden können |
| [rex addons](../rex/addons.md) | Kleine Programme, die rex etwas zum Abspielen geben: Heimvideos, Musik, IPTV oder was du selbst schreibst |
| [rex-live-sports](../rex/live-tv.md) | Ein rex-Addon, das Live-Sport-Kanäle und eine Programmübersicht in das Live TV der Plex-Apps bringt |
| [rex-direct](../rex/any-source.md#rex-direct) | Gibt deinem rex eine eigene, sichere Adresse, damit die Plex-Apps auch unterwegs darauf zugreifen können |
| [rex für Android](../rex/android.md) | rex und seine Addons auf einem Android-Handy oder einer TV-Box, ohne Computer |
| [zurg+rex for Android](../zurg/guides/android.md) | Ein Plex-Server auf deinem Handy: zurg und rex zusammen auf einem Android-Gerät, mit deiner Debrid- und Usenet-Bibliothek. Für Sponsoren |

## In Jellyfin und Emby {#inside-jellyfin-and-emby}

| Name | Was es macht |
|---|---|
| [Debrid-Plugins](https://debridmediamanager.com/jellyfin) (RD zurg, AD zurg, TB zurg, PM zurg, OC zurg, DL zurg) | Ein Plugin pro Debrid-Anbieter: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud und Debrid-Link. Deine Debrid-Bibliothek erscheint in Jellyfin oder [Emby](https://debridmediamanager.com/emby), ganz ohne zurg-App oder Mount. Für Sponsoren |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | Ein Jellyfin-Plugin, das NZBs über dein eigenes Usenet-Konto streamt. Für Sponsoren |

## Titel für dich hinzufügen {#adding-titles-for-you}

| Name | Was es macht |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | Zurgs Fetcher: Er übernimmt Titel aus deiner Plex-Watchlist, der Wunschliste oder Seerr, sucht sie über Torznab und Newznab von DMM und behält sie im Blick, bis jeder Titel ankommt. Für Sponsoren |
| [Wanted](../zurg/guides/dmm-wanted.md) | Drück bei DMM auf **Want**, dann holt dein zurg den Titel, inklusive neuer Folgen. Für Sponsoren |
| [Seerr über DMM](../dmm/seerr.md) | Anfragen der Familie in Seerr landen auf deiner Wunschliste. Für Sponsoren |
| [Torznab](https://debridmediamanager.com/torznab) und [Newznab](https://debridmediamanager.com/newznab) | DMM als Indexer für Sonarr, Radarr und Prowlarr. Für Sponsoren |
| zurg als Download-Client | zurg antwortet Sonarr und Radarr als qBittorrent für [Torrents](../zurg/guides/sonarr-radarr-torrents.md) und als SABnzbd für [Usenet](../zurg/guides/sonarr-radarr.md), damit du keines von beiden selbst betreiben musst. Für Sponsoren |
| [zurgs Stremio-Addon](../zurg/guides/stremio.md) | Sucht auf Usenet, wenn du in Stremio auf Play drückst, und streamt das Ergebnis über zurg. Für Sponsoren |
| [`__magic__`](../zurg/guides/magic.md) | Ein zurg-Ordner, den du selbst einrichtest oder von Sonarr und Radarr einrichten lässt. Für Sponsoren |

## Der Rest von DMM {#the-rest-of-dmm}

| Name | Was es macht |
|---|---|
| [Usenet-Tab](usenet-for-beginners.md#where-dmm-fits) | Schickt eine Usenet-Veröffentlichung in deine Real-Debrid-Bibliothek, ohne Usenet-Konto. Sponsoren kommen zuerst dran und bekommen ein größeres tägliches Kontingent |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | Ein Button bei Veröffentlichungen, die dein TorBox hat und dein Real-Debrid nicht: Er schickt die Veröffentlichung von TorBox zu Real-Debrid. Melde dich bei beiden an, damit du ihn siehst |
| [Anfrage-Board](https://debridmediamanager.com/requests) | Fordere eine Veröffentlichung an, die Real-Debrid nicht hat. Ein anderer DMM-Nutzer verschiebt sie in deine Bibliothek. Erfülle 10 Anfragen und bekomme 7 Tage lang die DMM-Sponsorenvorteile |
| [Hash-Listen](https://debridmediamanager.com/hashlists) | Teile eine Liste mit Veröffentlichungen, damit andere sie in ihre eigenen Konten hinzufügen können |
| Browser-Erweiterung | Fügt DMM-Buttons auf Film- und Serienseiten sowie neben Magnet-Links hinzu. Für [Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/) und [Safari](../dmm/safari.md) |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | Die Sponsoren-Seite. Werde dort Sponsor, verknüpfe dein Patreon- oder GitHub-Sponsors-Abo und hol dir deinen DMM-API-Key. [Was dir eine Sponsorschaft bringt](sponsorship.md) |

## Begriffe, die dir in den Anleitungen begegnen {#words-youll-see-in-the-guides}

| Begriff | Bedeutung |
|---|---|
| Release | Eine Kopie eines Films, einer Folge oder einer Staffel, so wie sie jemand veröffentlicht hat. Ein Titel hat meist viele davon, in verschiedenen Qualitäten |
| Debrid provider | Ein kostenpflichtiger Dienst, der Torrents für dich herunterlädt und dir das Streamen ermöglicht: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud, Debrid-Link |
| Cached | Der Anbieter hat die Release schon, sie startet also sofort |
| Usenet | Ein weiterer Weg, an Releases zu kommen. Nutze dein eigenes Usenet-Konto, lass TorBox Pro oder Easynews das erledigen oder lass DMM ein Ergebnis an Real-Debrid schicken |
| Easynews | Ein kostenpflichtiger Usenet-Dienst mit eigener Suche, der Dateien direkt über das Web abspielt |
| NZB | Eine kleine Datei, die angibt, wo eine Usenet-Release liegt, so wie eine Torrent-Datei das bei Torrents macht |
| News server | Hier werden Usenet-Beiträge gespeichert. Ein Usenet-Anbieter verkauft dir einen Login dafür, und zurg liest Releases daraus |
| Indexer | Eine Suchseite für Releases. Sonarr und Radarr nutzen sie, um Dinge zu finden |
| Sonarr, Radarr and Prowlarr | Apps, die Titel für dich holen: Sonarr für Serien, Radarr für Filme. Prowlarr verwaltet ihre Indexer an einem Ort |
| Seerr | Eine Anfrage-Seite für Familie und Freunde. Overseerr und Jellyseerr funktionieren genauso |
| Stremio, Nuvio and Kodi | Medienplayer-Apps. Addons liefern ihnen Inhalte zum Abspielen. Nuvio unterstützt Stremio-Addons |
| DMM API key | Ein Sponsor-Schlüssel, den du von gatekeeper bekommst. Füge ihn dort ein, wo eine Anleitung danach fragt, und behalte ihn privat wie ein Passwort |
| Nightly | Der neueste Build von zurg oder rex, jede Nacht erstellt. Die Nightlies von zurg sind für Sponsoren |
| WebDAV | Eine Möglichkeit, Dateien über das Web zu teilen. Infuse, Kodi und viele TV-Player können es öffnen |
| Mount | Lässt den Ordner von zurg wie ein lokales Laufwerk aussehen, damit Plex, Jellyfin oder Emby ihn scannen können |
| rclone | Das Tool, das zurg für den Mount nutzt. Das zurg-Setup holt es für dich |
| `.strm` | Eine kleine Datei, die einen Link statt des Videos enthält, für Player wie Kodi |
| Source | Alles, was rex mitteilt, was es hat, und die Dateien ausliefert: zurg, rex-stremio oder ein Addon |
| Claim | rex mit einem Plex-Konto verbinden, damit es Titel und Poster anzeigen kann und Plex-Apps es finden |
| Plex Media Server vs Plex apps | Der Server hält deine Bibliothek. Die Apps auf deinem TV und Handy spielen sie ab. rex ersetzt den Server, nicht die Apps |

## Wie die Teile zusammenhängen {#how-the-pieces-connect}

1. **Finden:** DMM durchsucht Torrents und Usenet. Du fügst ein Release selbst hinzu, oder Wanted, Seerr, Sonarr und Radarr fügen es für dich hinzu.
2. **Speichern:** Das Release liegt in deinem Debrid-Konto oder bei deinem Usenet-Anbieter. Auf deinem Rechner wird nichts heruntergeladen.
3. **Ohne Server abspielen:** DMM Cast, das Kodi-Addon, DMM Mobile und DMM Watch spielen es direkt von dort ab.
4. **Oder eine Bibliothek aufbauen:** zurg macht aus allem in deinen Konten eine einzige Bibliothek. Plex, Jellyfin und Emby lesen sie als Ordner, und rex zeigt sie in jeder Plex-App an.
