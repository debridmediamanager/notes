# Anleitungen {#guides}

Jede Anleitung auf dieser Seite, nach Projekt sortiert.

## Allgemein {#general}

- [Umzug von plex_debrid](plex-debrid-migration.md) und eine zweite Bibliothek prüfen, bevor du umstellst
- [Raspberry Pi und NVIDIA Shield](raspberry-pi-shield.md) für einen Pi als Host und eine Shield als Player
- [NZBDav-Alternativen für Plex](nzbdav-alternatives.md) mit gemessenen ersten Lesevorgängen und Suchzugriffen
- [Sonarr wartet auf den Import](sonarr-stuck-importing.md) mit Docker-Pfaden und der Sample-Warnung
- [Wähle dein Setup](choose-your-setup.md): Routenübersichten und wann du DMM, zurg, rex, Kodi, Stremio, Nuvio oder die Jellyfin/Emby-Plugins nutzt
- [Was jedes Teil macht](glossary.md): eine Zeile für jedes DMM-, zurg- und rex-Teil und die Begriffe aus den Anleitungen
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): was dieser grüne Bildschirm in Stremio bedeutet und was du dagegen tun kannst
- [Dein Real-Debrid-API-Token](real-debrid-api-token.md): wo du ihn bekommst, wo DMM und zurg ihn eintragen und was `bad_token` und die anderen Fehler bedeuten
- [Usenet für Einsteiger](usenet-for-beginners.md): Provider, Indexer und NZB, was du kaufen musst und wie zurg und DMM zusammenpassen
- [Eine Real-Debrid-Bibliothek in Plex](real-debrid-plex.md): die Ordner `movies` und `shows` von zurg im Plex Media Server, pro System, und die üblichen Probleme
- [Real-Debrid als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md): kostenlos mit dem öffentlichen Build von zurg, unter Linux, Windows und Docker
- [TorBox mit Jellyfin](../zurg/guides/torbox-jellyfin.md): der Ordner von zurg oder das TB-zurg-Plugin
- [Usenet in Plex streamen](../zurg/guides/usenet-plex.md): zurg liest jede Veröffentlichung bei deinem Provider, während Plex sie abspielt
- [Usenet in Jellyfin streamen](../zurg/guides/usenet-jellyfin.md) mit dem NZB-Plugin oder einem geteilten Mount
- [Debrid-Bibliothek in Plex auf dem Fernseher](../rex/debrid-plex-tv.md): rex, ohne dass ein Plex-Server die Dateien speichert
- [Indexer für Sonarr und Radarr](../dmm/sonarr-radarr-indexer.md): die Torznab- und Newznab-Feeds von DMM mit zurg als Download-Client
- [Hilfe bekommen](remote-help.md) bei zurg und rex: wo du fragst, was du mitschickst, und Fernhilfe für Sponsoren
- [Was dir eine Sponsorschaft bringt](sponsorship.md): alle Vorteile und wo du sie einrichtest, oder wie du die DMM-Vorteile über das Anfragebrett verdienst

## DMM

- [Zwischengespeicherte Ergebnisse in Prowlarr](../dmm/prowlarr.md) mit Sonarr und Radarr
- [Torznab-Feeds vergleichen](../dmm/torznab-comparison.md) anhand von vier freien Filmen
- [Was DMM ist und wie du es benutzt](../dmm/index.md): anmelden, suchen, die Buttons bei einem Release und deine Bibliothek
- [DMM Mobile für Android](../dmm/android.md) für Handys, Tablets, Android TV und Fire TV
- [DMM in Stremio](../dmm/stremio.md): in Stremio mit dem DMM Cast Addon schauen und was zu tun ist, wenn etwas schiefgeht
- [DMM Cast zusammen mit Debridio testen](debridio-to-dmm-cast.md), um in Stremio ein bestimmtes Release auszuwählen und dein Discovery-Addon zu behalten.
- [Hash-Listen](../dmm/hashlists.md): geteilte Listen finden, zu deiner debrid-Bibliothek hinzufügen, eigene teilen
- [TorBox in DMM](../dmm/torbox.md): anmelden, welcher Tarif was kann, Instant TB, Cast und das Senden von Usenet-Releases an TorBox Pro
- [DMM-Buttons in Safari](../dmm/safari.md): die Browser-Erweiterung als Userscript auf Mac, iPhone und iPad
- [Seerr über DMM](../dmm/seerr.md)
- [Indexer für Sonarr und Radarr](../dmm/sonarr-radarr-indexer.md): die Torznab- und Newznab-Feeds von DMM
- [DMM-Wunschliste](../zurg/guides/dmm-wanted.md): zurg holt, was du bei **Want** drückst

## zurg

- [Real-Debrid auf Unraid mounten](../zurg/setup/unraid.md) mit dem öffentlichen zurg-Template und einem schreibgeschützten Medien-Container-Mount
- [Real-Debrid als Laufwerk mounten](../zurg/guides/mount-real-debrid.md)
- [TorBox mit Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [Usenet in Plex streamen](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr & Radarr für Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr & Radarr für Torrents](../zurg/guides/sonarr-radarr-torrents.md)
- [Listen in Sonarr & Radarr](../zurg/guides/import-lists.md)
- [zurg-Suchen für Sonarr & Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Untertitel mit Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_Magie\_\_](../zurg/guides/magic.md)
- [Umbenennen](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Eine Docker-Compose-Datei](../zurg/guides/docker-compose.md): zurg, Plex Media Server und rex auf einem Linux-Rechner
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Bericht zum Bibliotheks-Scan für Jellyfin und Emby](../zurg/guides/library-scan-report.md)
- [Das Stremio-Addon](../zurg/guides/stremio.md)
- [Watchlist und Seerr](../zurg/guides/acquisition.md)
- [Plex-Watchlist](../zurg/guides/plex-watchlist.md)
- [DMM-Wunschliste](../zurg/guides/dmm-wanted.md)
- [Lokale Bibliotheken](../zurg/guides/local-libraries.md)
- [Android und Google TV](../zurg/guides/android.md)
- [Migration von einem anderen Tool](../zurg/migrate/index.md)

## rex

- [rex-Fragen](../rex/faq.md): bevor du installierst
- [rex mit deiner eigenen App](../rex/any-source.md)
- [rex mit deinen Stremio-Addons](../rex/stremio.md)
- [rex mit zurg](../rex/with-zurg.md)
- [Debrid-Bibliothek in Plex auf deinem Fernseher](../rex/debrid-plex-tv.md): rex ohne Plex-Server, auf dem die Dateien liegen
- [rex für Android](../rex/android.md): kostenlos. Für Sponsoren verbindet [zurg+rex](../zurg/guides/android.md), ein Plex-Server auf deinem Handy, deine Debrid- und Usenet-Bibliothek ebenfalls mit rex
- [Live-TV mit rex](../rex/live-tv.md)
- [Musik mit rex](../rex/music.md)
- [Von Plex zu rex wechseln](../rex/from-plex.md)
- [rex mit Familie und Freunden teilen](../rex/sharing.md)
- [rex-Addons bauen](../rex/addons.md)
  - [Anleitung: Addon für Heimvideos](../rex/addon-home-videos.md)
  - [Anleitung: Musik-Addon](../rex/addon-music.md)
  - [Anleitung: IPTV-Addon](../rex/addon-iptv.md)
  - [Mehr aus deinem Addon](../rex/addon-more.md)
- [Deinen Wiedergabeverlauf mitbringen](../rex/import-watched.md)
- [Kometa mit rex](../rex/kometa.md)
- [Apps laden von deinem Anbieter herunter](../rex/direct-download.md)
