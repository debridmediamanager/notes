# Anleitungen nach Aufgabe {#guides}

[Player](#players) · [Automatisierung](#automation) · [Migration](#migration) · [Hilfe](#help)

## Hier anfangen {#general}

- [Wähle dein Setup](choose-your-setup.md) passend zu deinem Player und deinen Konten
- [Was jede Komponente macht](glossary.md) einfach erklärt
- [Usenet für Einsteiger](usenet-for-beginners.md) erklärt Provider, Indexer und NZBs
- [Finde deinen Real-Debrid-API-Token](real-debrid-api-token.md) und behebe Anmeldefehler
- [Prüfe, was das Sponsoring enthält](sponsorship.md)

## Releases mit DMM finden und teilen {#dmm}

- [Anmelden, suchen und eine Version hinzufügen](../dmm/index.md)
- [TorBox in DMM verwenden](../dmm/torbox.md)
- [Hash-Listen teilen oder importieren](../dmm/hashlists.md)
- [DMM Mobile auf Android und Fire TV verwenden](../dmm/android.md)
- [DMM-Schaltflächen zu Safari hinzufügen](../dmm/safari.md)

## Eine Bibliothek mit zurg einrichten {#zurg}

- [zurg installieren](../zurg/setup/index.md) auf [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) oder [Windows](../zurg/setup/windows.md)
- [Einen Anbieter hinzufügen](../zurg/providers/index.md) oder [Usenet einrichten](../zurg/guides/usenet.md)
- [Real-Debrid als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md)
- [zurg, Plex Media Server und rex mit Docker Compose starten](../zurg/guides/docker-compose.md)
- [Einen Raspberry Pi als Host und eine NVIDIA Shield als Player verwenden](raspberry-pi-shield.md)

## In deinem Player ansehen {#players}

### Plex

- **Mit Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) oder [Plex-Einstellungen und Scans](../zurg/guides/plex.md)
- **Mit rex** — [Deine debrid-Bibliothek in der Plex-App auf deinem Fernseher ansehen](../rex/debrid-plex-tv.md)

### Jellyfin und Emby {#jellyfin-and-emby}

- [TorBox in Jellyfin](../zurg/guides/torbox-jellyfin.md) oder [Usenet in Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Jellyfin-Einstellungen](../zurg/guides/jellyfin.md) und [Jellyfin- und Emby-Scanberichte](../zurg/guides/library-scan-report.md)

### Stremio

- [Eine Version über DMM casten](../dmm/stremio.md) oder [DMM Cast zusammen mit Debridio verwenden](debridio-to-dmm-cast.md)
- [Usenet mit dem Stremio-Addon von zurg durchsuchen](../zurg/guides/stremio.md)

## rex für Plex-Apps betreiben {#rex}

- [Lies die rex-FAQ](../rex/faq.md), bevor du installierst
- [Entdecke Community-Addons für IPTV, lokale Medien und Web-Videos](../rex/community-addons.md)
- Verbinde [deine eigene App](../rex/any-source.md), [Stremio-Addons](../rex/stremio.md) oder [zurg](../rex/with-zurg.md)
- Starte [rex für Android](../rex/android.md) oder [zurg+rex für Android und Google TV](../zurg/guides/android.md)
- Füge [Live-TV](../rex/live-tv.md) oder [Musik](../rex/music.md) hinzu
- [Teile rex](../rex/sharing.md) oder [lass Apps direkt von deinem Anbieter herunterladen](../rex/direct-download.md)

## Suchen und Anfragen automatisieren {#automation}

### Indexer und Download-Clients {#indexers-and-download-clients}

- [DMM als Indexer hinzufügen](../dmm/sonarr-radarr-indexer.md), [gecachte Ergebnisse in Prowlarr filtern](../dmm/prowlarr.md) oder [Torznab-Feeds vergleichen](../dmm/torznab-comparison.md)
- zurg als Download-Client für [Torrents](../zurg/guides/sonarr-radarr-torrents.md) oder [Usenet](../zurg/guides/sonarr-radarr.md) verwenden
- [zurg für Sonarr und Radarr suchen lassen](../zurg/guides/sonarr-radarr-fetch.md)
- [Listen in Sonarr und Radarr verfolgen](../zurg/guides/import-lists.md)
- [Whisparr einrichten](../zurg/guides/whisparr.md)

### Watchlists und Anfragen {#watchlists-and-requests}

- [Die DMM-Wunschliste verwenden](../zurg/guides/dmm-wanted.md) oder [Seerr-Anfragen an DMM senden](../dmm/seerr.md)
- [Deine Plex-Watchlist verbinden](../zurg/guides/plex-watchlist.md) oder [eigene Indexer mit Seerr und zurg verwenden](../zurg/guides/acquisition.md)

## Deine Bibliothek organisieren {#organize-your-library}

- [Dateien in `__magic__` ordnen](../zurg/guides/magic.md) oder [Dateien und Releases umbenennen](../zurg/guides/renaming.md)
- [Lokale Debrid-Bibliotheken exportieren und importieren](../zurg/guides/local-libraries.md)
- [Untertitel mit Bazarr hinzufügen](../zurg/guides/subtitles.md) oder [Sammlungen mit Kometa und rex erstellen](../rex/kometa.md)

## Tools vergleichen und eine Bibliothek umziehen {#migration}

- [Vergleiche zurg mit anderen Servern](../zurg/compare.md) oder [vergleiche NZBDav-Alternativen für Plex](nzbdav-alternatives.md)
- [Wechsle von plex_debrid](plex-debrid-migration.md)
- [Plane deine Migration zu zurg](../zurg/migrate/index.md), bevor du von [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) oder [streamnzb](../zurg/migrate/streamnzb.md) umsteigst
- [Wechsle von Plex zu rex](../rex/from-plex.md) und [übernimm deinen Wiedergabeverlauf](../rex/import-watched.md)

## Ein rex-Addon bauen {#build-a-rex-addon}

- [Erfahre, wie Addons funktionieren](../rex/addons.md)
- Folge einer Anleitung für [Heimvideos](../rex/addon-home-videos.md), [Musik](../rex/addon-music.md) oder [IPTV](../rex/addon-iptv.md)
- [Füge Untertitel, Kapitel und Playlists hinzu](../rex/addon-more.md)

## Fehlerbehebung und Hilfe {#help}

- [Stremio zeigt „Torrent is being downloaded to debrid“](torrent-being-downloaded-to-debrid.md)
- [Sonarr zeigt „Downloaded - Waiting to Import“](sonarr-stuck-importing.md)
- [Hilfe zu DMM, zurg oder rex bekommen](remote-help.md)
