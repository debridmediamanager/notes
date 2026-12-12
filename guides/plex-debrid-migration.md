---
label: Move from plex_debrid
icon: arrow-switch
order: 54
description: "Move from plex_debrid without losing your existing Plex library. Test zurg in a second library and decide separately how to handle watchlist requests."
---

# Moving from plex_debrid without losing your Plex library

If you want to keep **Plex Media Server**, give it a second library pointing at zurg's mounted folder. Keep your old library intact until you can play and seek in the new one. You can try this with the [free Real-Debrid build](../zurg/guides/mount-real-debrid.md).

The original [plex_debrid repository](https://github.com/itsToggle/plex_debrid) was archived in May 2024. Before you switch, check which jobs it does for you.

| What you use today | What takes over |
|---|---|
| A drive that Plex scans | zurg exposes your provider library, and rclone mounts it for Plex. |
| Requests from Plex Watchlist | [Watchlist acquisition](../zurg/guides/plex-watchlist.md) is a separate setup. A mount by itself won't fetch a requested film. |
| Requests from Sonarr or Radarr | [DMM finds releases and zurg handles the grab](../dmm/sonarr-radarr-indexer.md). This route requires sponsorship. |
| Plex apps, with no need to keep a mounted drive | [Try rex beside Plex](../rex/from-plex.md). It takes a library from a compatible source. Your old server can still handle local files. |

## Test a second library

1. **Record the old path.** Save your existing configuration and write down one movie that plays now, its file path and a point halfway through. Leave the old drive connected. Keep [automatic trash emptying](https://support.plex.tv/articles/200289326-emptying-library-trash/) off during the move.
2. **Choose a different mount point.** Follow [Mount Real-Debrid as a drive](../zurg/guides/mount-real-debrid.md). If another service already owns the example path or port, resolve that conflict first. Check that the selected movie is in the new `movies` folder. In Docker, look from inside the Plex container.
3. **Create a temporary Movies library** called `zurg test` using [Add Library](real-debrid-plex.md#3-add-the-folders-in-plex). Point it only at the new movies folder. Leave your production library's paths alone.
4. **Open the movie from the new library.** Use the library sidebar so a combined search result can't take you back to the old copy. Start the movie, jump to the middle and check a scene near the end. Then play the old copy again.
5. **Compare before switching.** Check at least one series with multiple episodes if you keep TV shows. Look for missing titles, incorrect matches and tracks that don't play. Keep using the old library if any check fails.

If you also automate requests, choose one tool to handle each watchlist. Pause the old automation before testing a new request. Keep the old mount running independently until you have verified the new path.

## If you need to go back

Select the original library. If you changed the request handler, pause the new one before resuming the old one. Leave the media and provider account alone. A second Plex library has its own entries, so check matches and watch state before retiring anything.

## What we verified

On December 12, 2026, Plex Media Server 1.43.6.11212 indexed the same generated movie in two libraries with separate read-only folders. Both paths returned the expected 65,536 bytes at the beginning, midpoint and end. That checks the side-by-side library method. It doesn't test your provider, watchlist automation or watch history.
