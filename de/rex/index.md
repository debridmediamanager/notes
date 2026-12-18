# rex

[rex](https://rex.debridmediamanager.com/de/) ist ein Medienserver für die offiziellen Plex-Apps. Eine Quelle teilt rex mit, was in deiner Bibliothek liegt, und liefert die Dateien aus, wenn du auf Play drückst. rex ist für die private Nutzung kostenlos. Der [Quellcode](https://github.com/debridmediamanager/rex) ist unter der PolyForm-Noncommercial-Lizenz öffentlich.

Lies vor der Installation die [FAQ](faq.md), oder schau dir an, [wie eine Debrid-Bibliothek auf deinem Fernseher in der Plex-App aussieht](debrid-plex-tv.md).

## Eine Quelle wählen {#sources}

rex läuft unter Linux, macOS und Windows. Wähle die Anleitung für die Quelle, die deine Bibliothek liefert.

- [Community-Addons](community-addons.md) bringen IPTV-Kanäle, lokale Dateien und Web-Videos ein.
- [Deine eigene App](any-source.md) sendet Bibliotheksdetails über die Feed-API und stellt Dateien per HTTP bereit.
- [Stremio-Addons](stremio.md) liefern Kataloge und Streams über rex-stremio.
- [zurg](with-zurg.md) stellt eine Debrid- oder Usenet-Bibliothek bereit.

Du nutzt Docker unter Linux? Die Anleitungen [eigene App](any-source.md#run-rex-in-docker) und [zurg](with-zurg.md#run-rex-in-docker) enthalten Compose-Beispiele.

## rex auf Android ausführen {#run-rex-on-android}

- [rex für Android](android.md) betreibt rex und seine Addons auf einem Handy, Tablet oder TV-Box.
- [zurg+rex für Android und Google TV](../zurg/guides/android.md) verbindet Debrid- und Usenet-Bibliotheken für Sponsoren.

## Deine Bibliothek verschieben oder erweitern {#move-or-expand-your-library}

- [Von Plex zu rex wechseln](from-plex.md) und [deinen Wiedergabeverlauf übernehmen](import-watched.md)
- [Live-TV und eine Senderübersicht hinzufügen](live-tv.md)
- [Musik für Plexamp und die Plex-Apps hinzufügen](music.md)
- [Sammlungen und Poster-Badges mit Kometa erstellen](kometa.md)

## Teilen und abspielen {#share-and-play}

- [rex mit Familie und Freunden teilen](sharing.md)
- [Apps direkt von deinem Anbieter herunterladen lassen](direct-download.md)

## Ein Addon erstellen {#build-an-addon}

[Erfahre, wie rex-Addons funktionieren](addons.md), und baue dann eines in Python.

- [Anleitung zu Heimvideos](addon-home-videos.md)
- [Anleitung zu Musik](addon-music.md)
- [Anleitung zu IPTV](addon-iptv.md)

[Füge deinem Addon Untertitel, Extras, Kapitel, Sammlungen und Playlists hinzu](addon-more.md).
