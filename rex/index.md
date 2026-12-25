---
label: rex
title: "rex docs: set up a media server that owns no files"
icon: server
order: 70
---

# rex

[rex](https://rex.debridmediamanager.com) is a media server for the official Plex apps. A source tells rex what’s in your library and serves the files when you press play. rex is free for personal use. Its [source code](https://github.com/debridmediamanager/rex) is public under the PolyForm Noncommercial license.

[Read the FAQ](faq.md) before installing or see [how a debrid library looks in the Plex app on your TV](debrid-plex-tv.md).

## Choose a source {#sources}

rex runs on Linux, macOS and Windows. Pick the guide for the source that supplies your library.

- [Community addons](community-addons.md) bring in IPTV channels, local files and web videos.
- [Your own app](any-source.md) sends library details through the feed API and serves files over HTTP.
- [Stremio addons](stremio.md) supply catalogs and streams through rex-stremio.
- [zurg](with-zurg.md) supplies a debrid or Usenet library.

Running Docker on Linux? The [own app](any-source.md#run-rex-in-docker) and [zurg](with-zurg.md#run-rex-in-docker) guides include Compose examples.

## Run rex on Android

- [rex for Android](android.md) runs rex and its addons on a phone, tablet or TV box.
- [zurg+rex for Android and Google TV](../zurg/guides/android.md) connects debrid and Usenet libraries for sponsors.

## Move or expand your library

- [Move from Plex to rex](from-plex.md) and [bring your watch history](import-watched.md)
- [Add live TV and a channel guide](live-tv.md)
- [Add music for Plexamp and Plex apps](music.md)
- [Build collections and poster badges with Kometa](kometa.md)

## Share and play

- [Share rex with family and friends](sharing.md)
- [Let apps download directly from your provider](direct-download.md)

## Build an addon

[Learn how rex addons work](addons.md), then build one in Python.

- [Home videos tutorial](addon-home-videos.md)
- [Music tutorial](addon-music.md)
- [IPTV tutorial](addon-iptv.md)

[Add subtitles, extras, chapters, collections and playlists](addon-more.md) to your addon.
