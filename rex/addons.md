---
label: Building rex addons
icon: plug
order: 70
---

# Building rex addons

See what other developers built in [Community addons](community-addons.md), from an Xtream Codes service to a local media scanner.

[rex](https://rex.debridmediamanager.com) shows what its sources tell it about. A source tells rex what it has
through the feed API and serves the files when rex asks. rex treats every source the same. An **addon** is a
source you write yourself for home videos recordings Stremio catalogs [music](#music) or [live channels](#live-tv).

This page covers what rex needs from an addon how to name its items and the rules that matter. It ends with
[rex-stremio](https://github.com/debridmediamanager/rex-stremio) as a one-file example.

An addon does three things:

- **Serves the bytes.** rex fetches every byte from your addon over HTTP when someone presses play: a file, or a stream rex is redirected to.
- **Tells rex what it has.** It sends rex a list over rex's feed API, and every change after that. rex never scans anything.
- **Names what it brings.** For things no agent knows, your addon sends the title, summary, date and artwork itself. Plex apps show them like any other library.

If what you bring are movies and shows Plex already knows (it has their IMDb or TMDB ids), you want [rex with your own app](any-source.md) instead: Plex then names and describes everything for you.

To bring your Stremio addons' catalogs into rex, there is nothing to write: rex-stremio is ready-made. You paste your addons' links on its settings page and tick the catalogs you want.

If you'd rather not write and run a server, you want a JavaScript addon for [rex-addons](https://github.com/debridmediamanager/rex-addons) instead: a `manifest.json` and a `main.js`, shared through a git repository, and it runs in the [zurg+rex Android app](../zurg/guides/android.md) too. It runs in a sandbox that reaches only the websites it lists and can't read your files, so it suits things on the internet, not a folder on your disk. [Writing an addon](https://github.com/debridmediamanager/rex-addons/blob/main/docs/writing-addons.md) shows how. The addons on this page can be in any language, serve your own files and do whatever you need.

**Rather start from working code?** Three tutorials each build a complete addon in one Python file, standard library only, and say what each part does:

| Tutorial | Brings into rex |
|---|---|
| [Home videos](addon-home-videos.md) | A folder of your own videos, as a library with titles, dates and posters cut from the videos |
| [Music](addon-music.md) | A folder of albums, named by Plex through MusicBrainz, with lyrics |
| [IPTV](addon-iptv.md) | An M3U playlist and its XMLTV guide, as Live TV channels with a guide |

This page explains every step those tutorials take. [More from your addon](addon-more.md) adds subtitles, trailers, chapters, collections, playlists and the rest.

## Before you start

| You need | Why |
|---|---|
| rex, set up as in [rex with your own app](any-source.md) (steps 1 to 3) | That is where your addon's library shows up |
| A rex nightly dated 2026.10.25 or newer, or 2026.11.02 or newer for [Music](#music) and [Live TV](#live-tv) | This page is written for it |
| FFmpeg where rex runs, if your addon serves streams | rex plays a stream by converting it (a copy, cheap). rex finds FFmpeg itself; see [Converting video](any-source.md#converting-video-optional) |
| Your addon on the same machine as rex, or on your home network | rex's feed answers only those: see [Keep the port private](any-source.md#keep-the-port-private) |

This page writes rex's address as `192.168.1.20:32400` and the addon's as `127.0.0.1:9981`. Put yours in their place. rex's full API reference is [docs/feed-api.md](https://github.com/debridmediamanager/rex/blob/main/docs/feed-api.md).

## Step 1. Serve the bytes

**What it does.** Gives every video a URL rex can read.

**Why it matters.** rex keeps no media. Each time someone presses play, rex reads the video from your addon.

Your addon is an HTTP server. A video lives at `<your address>/<path>`, and `path` is whatever you choose. There are two kinds:

| You serve | How | What rex does |
|---|---|---|
| **A file** (`.mkv`, `.mp4`, ...) | Answer `GET` with the file. Answer `Range` requests (`206`) so seeking is fast; without them rex reads from the start to every seek | Plex apps play it directly when they can, or rex converts it |
| **A stream** (HLS, `.m3u8`) | Answer `GET` with the playlist, or a redirect to it. Redirects are followed, and your login is never sent to another host | rex always converts it: a copy of the picture and sound into what the app plays. An app that reads the file directly is sent to that conversion |

Optional, but worth it:

- **A login.** Basic auth (`user`, `password`) or a bearer token. rex sends it only to your addon's own address.
- **Deletes.** When someone deletes a title in a Plex app, rex first sends your addon a WebDAV `DELETE` for the path. Answer `2xx` (deleted) or `404` (already gone) and rex removes the title. Anything else, and the Plex app says it could not be deleted.

## Step 2. Register with rex

**What it does.** Tells rex your addon's name, where its bytes are and which libraries it fills.

**Why it matters.** rex reads nothing from a source it does not know. Registering again changes nothing, so do it every time your addon starts.

+++ Linux and macOS
```bash
curl -X PUT http://192.168.1.20:32400/rex/sources/myaddon \
  -H 'Content-Type: application/json' \
  -d '{"url": "http://127.0.0.1:9981",
       "directories": [{"name": "kids", "shows": "Kids"}]}'
```
+++ Windows
```powershell
Invoke-RestMethod -Method Put http://192.168.1.20:32400/rex/sources/myaddon -ContentType application/json `
  -Body '{"url": "http://127.0.0.1:9981", "directories": [{"name": "kids", "shows": "Kids"}]}'
```
+++

| Field | Meaning |
|---|---|
| `url` | Where your bytes are. A video's bytes are `GET <url>/<path>` |
| `user` and `password`, or `bearer` | Your addon's login, if it has one. Never inside `url` |
| `directories` | The libraries your addon fills. Each entry is a first path segment (`name`) and the library's title: `shows` for a TV library, `movies` for a movie library, `music` for a music library, or several. rex makes each library the first time; renaming it in Plex sticks |
| `trash` | `false` deletes what your addon removes (a snapshot that leaves it out, or a `DELETE`) instead of keeping it in rex's trash |

A path's first segment picks its library: with the example above, every path that starts `kids/` lands in **Kids**. Use a different first segment for each library.

**What you should see.** rex answers with the source. rex's log says `SOURCES myaddon registered at http://127.0.0.1:9981` and, the first time, `SECTION create Kids (show) for myaddon's kids`. The library appears in Plex apps under More within a second.

## Step 3. Describe each video

**What it does.** Builds the record rex keeps for each video: where it is, what it is, how it looks.

**Why it matters.** This record is all rex knows. A missing probe or a changing id causes most addon bugs.

```json
{
  "id": "home-2026-07-22-beach",
  "path": "kids/summer-2026/beach.mp4",
  "kind": "episode", "season": 1, "episode": 3,
  "name": "Summer 2026",
  "media_info": { "...": "ffprobe's output, whole" },
  "display": {
    "title": "First day at the beach",
    "summary": "...",
    "date": "2026-07-22",
    "thumb": "http://127.0.0.1:9981/kids/summer-2026/beach.jpg",
    "show": {"title": "Summer 2026", "summary": "...", "poster": "https://...", "art": "https://..."},
    "season": {"poster": "https://..."}
  }
}
```

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Your key for this video, **for good**. rex keeps watch history on it |
| `path` | yes | Where its bytes are under your `url`. Its first segment picks the library |
| `media_info` | yes, in practice | ffprobe's `-show_format -show_streams` JSON for the video (for a stream, probe its URL). Without it a file is **held**: stored but not shown, because Plex apps will not play a video they know nothing about. A stream (`.m3u8`) without one is rejected as `not a video file`, so send a stream only once you have probed it |
| `kind` | for a show | `episode` or `movie`. Without it nothing places the video: in a TV library it is an episode of a show named after `name`, numbered in file order; in a movie library a film titled as its file |
| `season`, `episode` | for an episode | Where it goes. Number episodes so a new one never shifts the others |
| `name` | no | The show's name, and what groups its episodes. Default: its folder's name (the file's name for a path with no folder) |
| `release` | no | Groups videos that belong together. Default: the video's folder |
| `display` | for what no agent knows | Title, summary, date and artwork: Step 4 |

A stream's `path` ends in `.m3u8`, and its `media_info` says `"format_name": "hls"`. rex accepts it only with both. Any other file must have a video extension.

## Step 4. Name and dress it

**What it does.** Gives Plex apps a title, summary, date and pictures for what no Plex agent knows.

**Why it matters.** Without `display`, an episode is "Episode 3" with a blank tile and a show has no poster.

| Field | Where it shows |
|---|---|
| `title`, `summary` | The video's title and summary, exactly as sent |
| `date` | Its release date (`YYYY-MM-DD`), and the year from it. Or the year alone (`YYYY`) for something known only by its year, such as an old film: Plex apps then show the year and no release day |
| `thumb` | A film's poster, or an episode's still |
| `art` | A film's background |
| `show.title`, `show.summary`, `show.poster`, `show.art` | The episode's show |
| `season.summary`, `season.poster` | The episode's season (the show's poster when there is none) |

Every field is optional. Pictures are `http://` or `https://` URLs. rex fetches them itself: from the public internet, or from your addon's own address (the `url` you registered), with your addon's login. Any other address on your home network is refused. So an addon can serve its own pictures, such as a frame from each home video. A 2:3 picture makes the best poster, a 16:9 one the best still and background.

How rex treats them:

- **Only for what nothing names.** A video sent with `kind` and `ids` Plex knows is shown as Plex describes it, and `display` is ignored.
- **Later sends update.** Send a video again with a new `display` and its row, show and season change in place; apps redraw new pictures. A show keeps the title it was made with.
- **People win.** A field someone edited and locked in a Plex app keeps their value, and a poster they uploaded stays.
- **It is checked.** A picture that is no http(s) URL, or a date of another shape, refuses the video and says which field.

## Step 5. Send it

**What it does.** Sends rex your videos: everything now and then, changes as they happen.

**Why it matters.** rex shows exactly what you sent last.

| To | Send | rex answers |
|---|---|---|
| Add or change videos | `POST /rex/feed/myaddon/items` with `{"items": [...]}` | How many were `created`, `updated`, `held`, `unchanged`, and every `rejected` one with its reason |
| Remove videos | `DELETE /rex/feed/myaddon/items` with `{"ids": [...]}` | How many were `trashed`, `deleted`, `released` (held ones forgotten) and `unknown` |
| Send everything | `PUT /rex/feed/myaddon/snapshot` with `{"items": [...]}`. In parts: `"session"` (any text), `"part"` from 0, `"complete": true` on the last | The same counts, and what it `removed`: every video of yours the snapshot did not name |

Send a few hundred videos per request. A snapshot that names nothing removes nothing, and one that would remove more than half of your videos is refused unless its last part says `"force": true`: an addon that lost track of things cannot empty your library by accident.

**What you should see.**

+++ Linux and macOS
```bash
curl -s http://192.168.1.20:32400/rex/feed/myaddon/items | head -c 400   # what rex shows, with each ratingKey
curl -s http://192.168.1.20:32400/rex/feed/myaddon/held                  # what waits for a probe
```
+++ Windows
```powershell
curl.exe -s http://192.168.1.20:32400/rex/feed/myaddon/items   # what rex shows, with each ratingKey
curl.exe -s http://192.168.1.20:32400/rex/feed/myaddon/held    # what waits for a probe
```
+++

rex's log names every refused video and why: `FEED myaddon rejected <id>: <reason>`.

## Music

**What it does.** Brings albums into a music library, which Plexamp, Plex Web and Plex for Android play.

**Why it matters.** Plex names music by the album's MusicBrainz release. Send that id and Plex fills in every title, cover, artist photo and biography itself.

Send each audio file as a track:

```json
{
  "id": "albums/in-rainbows/01",
  "path": "music/Radiohead/In Rainbows/01 - 15 Step.flac",
  "kind": "track",
  "ids": {"mbid": "3b408cb5-7d51-4188-b07c-fabcf308cda3"},
  "disc": 1, "track": 1,
  "media_info": { "...": "ffprobe's output, whole" }
}
```

| Field | Meaning |
|---|---|
| `kind` | `track` |
| `path` | An audio file: `.flac`, `.mp3`, `.m4a`, `.aac`, `.ogg`, `.oga`, `.opus`, `.wav`, `.alac`, `.aif`, `.aiff`, `.wma`, `.ape`, `.wv`, `.dsf` or `.mka` |
| `ids.mbid` | The MusicBrainz **release** id of the track's album: the id in a `musicbrainz.org/release/<id>` link, not a release group's or a recording's. Or `ids.plex`, Plex's own album guid (`plex://album/<id>`) |
| `disc`, `track` | Where the track is on that release. Plex's track at those numbers is the one shown |
| `release` | Which copy of the album the track belongs to. Default: its folder. Each copy is an album of its own, as Plex lists two copies, so send one `release` for the files of one copy that sit in disc folders (`CD1/`, `CD2/`) |
| `display` | For music Plex does not know: the track's `title`, its `artist` (`title`, `summary`, `poster`, `art`) and its `album` (`title`, `summary`, `poster`, `date`) |
| `lyrics` | Lyrics files beside it on your addon: `[{"path": "music/.../01 - 15 Step.lrc", "size": 147}]`. An `.lrc` (lyrics with times) or a `.txt`, shown as the song's lyrics |
| `loudness` | Only if your addon measures loudness, in Plex's names: `gain`, `albumGain`, `peak`, `albumPeak`, `albumRange`, `loudness` and `lra`, the `startRamp` and `endRamp` fades, and `levels`, the loudness every 100 ms. rex measures nothing itself |

- **A music library first.** Declare one in Step 2 (`"directories": [{"name": "music", "music": "Music"}]`), or add a Music library in a Plex app. A track no music library takes is refused: `no music library holds <file>`.
- **Finding the release id.** Search MusicBrainz by the album's title and artist (`https://musicbrainz.org/ws/2/release?query=release:%22In%20Rainbows%22%20AND%20artist:Radiohead&fmt=json`) and pick an official release with your number of tracks; several often match (one per country), and any of them names the album. MusicBrainz answers one request a second per address and refuses more, and asks for a User-Agent naming your addon; ask once per album and keep the answer.
- **rex reads no tags.** Titles, covers, genres and similar artists are Plex's. A track whose release Plex does not know shows your `display`, grouped under the artist and album you name, or its file name under `[Unknown Artist]` without it.
- **It plays as it is.** No FFmpeg is needed, unless an app asks for a lower quality than the original: rex then converts it with FFmpeg, as Plex does.
- **Not there.** Plexamp's radio, mixes, stations and sonically similar tracks need an analysis rex does not do.

**What you should see.** The album in the music library with Plex's cover and track names, its artist with a photo. In Plexamp, pick rex's music library as its library.

## Live TV

**What it does.** Makes a live stream a channel of **Live TV** in Plex Web and Plex for Android, with a TV guide, What's On and a channel number.

**Why it matters.** A live stream alone is a row in a library. With a `channel`, people find it the way they find TV: in the guide, by what is on now.

Send the live stream as in Step 3 (an `.m3u8` with its probe), plus a `channel`:

```json
"channel": {
  "number": "100.1",
  "title": "Rex News",
  "guide": [
    {"start": "2026-11-01T18:00:00Z", "end": "2026-11-01T19:00:00Z",
     "title": "Evening News", "summary": "The day's headlines.", "categories": ["News"]},
    {"start": "2026-11-01T19:00:00Z", "end": "2026-11-01T19:45:00Z",
     "title": "The Pilot", "type": "episode", "show": "Rex Stories", "season": 1, "episode": 1,
     "categories": ["Drama"]}
  ]
}
```

| Field | Meaning |
|---|---|
| `number` | The channel's number in the guide (`100.1`, `704`): letters, digits, `.`, `-` and `_`. Pick numbers clear of other addons'; the first channel sent with a number keeps it |
| `title` | Its name in the guide. Default: the stream's `display` title |
| `call_sign` | Its short name. Default: `title` |
| `guide` | What is on: `start` and `end` (epoch seconds, or ISO 8601 with `Z` or an offset), `title`, and optionally `summary`, `categories`, `thumb` and `previously_shown` (`true` for a repeat). An episode adds `"type": "episode"` with `show`, `season` and `episode`, and the guide groups it under its show |

- **Send the guide from a few hours back to as far ahead as you know** (about a week, as TV guide files do), and send it again as it changes. rex lists a programme until three hours after it ends. Each send replaces the channel's guide; a send without `channel` keeps it; `"channel": null` ends the channel.
- **FFmpeg is needed**, as for every stream: rex converts the channel while someone watches.
- **Nothing records.** Plex Web and Plex for Android offer no Record button.
- **Channels that end.** Register with `"trash": false` (Step 2) so a channel you remove is deleted, not kept in rex's trash.
- **What a category does.** An episode in `Sports` or `News` shows on What's On's Sports and News shelves. A programme with no `type` is shown as a film, as Plex does with any TV guide.

**What you should see.** In Plex Web or Plex for Android, **Live TV** in the app's menu, the channel in the guide at its number, and the stream playing when you open it. rex's log names a refused channel and why, such as `channel.guide[3]: end must be after start`.

[rex-live-sports](https://github.com/debridmediamanager/rex-live-sports) does all of this for a live-sports server's channels: it numbers them by group from `100.1`, keeps each channel's number, and takes their guides from Pluto TV and epgshare01's free XMLTV files.

## The rules that trip people up

| Rule | What happens if you break it |
|---|---|
| **An id is forever.** Change it and the video is a new title | Watch history and edits stay on the old row, which the next snapshot removes |
| **One video, one path.** Two ids may not share a `path` | The second is rejected: `... is already <id>'s file` |
| **A file's bytes are fixed per id.** rex keeps the streams it was first probed with; a later probe changes only its chapters. Only a stream (`.m3u8`) takes a new probe whose streams differ | If a file's bytes change (another format, a fixed upload), give it a new id and path |
| **Probe everything.** No `media_info`, no video | A file waits in `held` until a send brings one; a stream is rejected |
| **Keep the source name.** Rows belong to (source, id) | Another name starts an empty source; the old one's rows stay until you delete it |
| **Snapshots are complete.** One that misses a channel removes it | Do not send a snapshot after a partial failure: skip that round |

To **replace** an addon (or a script) that already filled a library, keep its source name, ids and first path segment. Your first send then updates its rows in place, watch history and all, instead of making new ones.

## Example: rex-stremio

[rex-stremio](https://github.com/debridmediamanager/rex-stremio) turns the catalogs of your Stremio addons into rex libraries: films into a movie library, series into a TV library, live channels into a library called Live TV (not the Live TV guide). It does Steps 1 to 5 and is one Python file, standard library only. It does not take deletes: a catalog's titles are not its to delete.

**Registering.** Every catalog you tick names a library: Stremio Films, Stremio Shows or Live TV unless you rename it. rex-stremio registers as `stremio` with one directory per library, named after it (`stremio-films`), and declares that library as the directory's `shows` title for series catalogs, or its `movies` title for film and live TV catalogs.

**Serving.** Stream addons' links expire, so rex-stremio stores no links. It serves a URL per title, `/<directory>/<catalog>/<id>.<ext>`, and answers it with a redirect to a link it asks for at that moment:

```python
url = app.sync.resolve(vid)   # ask every stream addon, rank, take the first link that opens
self.send_response(302)
self.send_header("Location", url)
```

It asks each addon that serves the title (`/stream/<movie or series>/<id>.json`), keeps only plain `http(s)` links (a torrent's `infoHash` is not a file rex can read), drops what is above your resolution or size limits, and tries the rest highest resolution first. The link that opens is cached until an hour before it expires (for an hour when the link does not say). rex follows the redirect and reads the file, with seeking, straight from the link. A link that needs headers of its own rex-stremio relays itself, and an HLS master playlist it answers with its best variant alone.

**Probing.** Once per title, rex-stremio runs ffprobe on its own URL, so `media_info` describes exactly what rex will read, and caches the result. It checks `probe_workers` titles at once (4 unless set), and still asks each addon host at most once per `stream_interval_seconds`. The stream that probe came from is remembered and tried first at every play, so what plays is what rex was told about. The probe's container picks the path's extension: `.mkv`, `.mp4`, `.ts`, `.avi`, or `.m3u8` for HLS.

**Stored probes.** With a DMM API key (`dmm_api_key`, or **DMM** on the settings page), a torrent stream skips ffprobe when DMM already holds a probe of its file. The torrent's hash comes from the stream's `infoHash` or from its link (Torrentio's debrid links carry it in the path). rex-stremio reads the file's size from the link's answer to a one-byte `Range`, and asks DMM's `POST /api/sponsor/mediainfo` for up to 100 hashes at a time. It takes DMM's probe only when exactly one file of that release has that size, and that name when the stream names its file. Anything else is probed as above, and that probe goes back to DMM (`POST /api/sponsor/probes`: the torrent's hash, the file's size, its name when the stream names it, and ffprobe's output without the address it read), so the next sponsor to meet the file skips it. DMM keeps the first probe of a file and answers zurg's own snapshots first. `share_probes: false` keeps them to rex-stremio; DMM's are still used. A playlist's probe is never sent.

**Naming.** Each film and episode goes to rex with `kind` and its IMDb id in `ids`, so Plex names it as in [rex with your own app](any-source.md). The catalog's own title, summary, date and poster go in `display`, which shows only until Plex names it. A live channel, or a title only its addon knows, has no IMDb id, so `display` alone names it.

**Numbering.** A film is a film. A series' seasons and episodes come from Cinemeta, whose ids are IMDb's, and keep its numbers, so a new episode never shifts the others. rex places them on TMDB's numbers, so where Cinemeta's differ, an episode lands in the wrong place.

**Ids.** An id is the catalog plus the IMDb id (and season and episode), such as `st-<catalog>-tt0111161`. It never changes, so one film in two catalogs is two items. With **Catalogs as collections** on, a film or series several catalogs of one library list is one title there, in each catalog's collection.

**Sending.** Every six hours and after every save: register, then each title as soon as it is checked (`POST .../items`, up to 20 titles or whatever is ready every 5 seconds), then one snapshot of every catalog, in parts of 200. The first snapshot after a save carries `"force": true`, since unticking catalogs can remove more than half. If a catalog answers empty or only in part, the round sends no snapshot: it adds and updates, removes nothing, and a later complete round removes what really left.

## Troubleshooting

| You see | Why | Fix |
|---|---|---|
| `rejected`: `not a video file` | The file name has no video extension, or an `.m3u8` whose probe is not `hls` | Name streams `.m3u8` and send their probe. A song needs `"kind": "track"` |
| `rejected`: `no music library holds <file>` | No music library takes the track | Declare one with `music` in Step 2 |
| Albums show your file names under `[Unknown Artist]` | No `ids.mbid`, or a release id Plex does not know, and no `display` | Send the album's MusicBrainz release id, or `display` |
| An album shows the wrong tracks | `ids.mbid` names another edition of it, such as a deluxe one with more tracks | Pick a release with your number of tracks |
| A channel is not in the Live TV guide | No `channel`; it was refused, and rex's log says why (`channel.guide[...]`); or another channel already has its number, which is not logged | Fix the field the log names, or pick a free number |
| Live TV is missing in a Plex app | No item was sent with a `channel` yet, or the app was not tested | Send a `channel`, and use Plex Web or Plex for Android, the apps tested |
| A video never shows up | It is held (its `media_info` has no streams, or a file was sent without one), or a stream sent without `media_info` was rejected | Probe it and send it again |
| `rejected`: `... is already <id>'s file` | Another id has that `path` | Keep one id per path |
| A snapshot answers `409`: `the snapshot would remove more than half of this source's items` | Your snapshot leaves out more than half of what rex has from you: a missing disk, a failed listing, or a real clean-up | Fix what went missing. If you meant it, send the snapshot's last part with `"force": true` |
| Episodes titled "Episode 1" and blank tiles | No `display` | Send `display` with each video |
| A film sent with its IMDb id keeps your `display` title, not Plex's | rex asks Plex for titles only once it is claimed | Claim rex: [step 3 of rex with your own app](any-source.md#step-3-add-it-to-a-plex-account) |
| Pictures do not show | The URL is on your home network but not under your addon's registered `url`, or is not http(s) | Serve them from your addon's own address, or host them on the public internet. |
| Playing fails with 502 in rex's log | Your addon did not answer, or the stream's site refused it | Check your addon's own log first |
| A title deleted in a Plex app stays | Your addon answered the `DELETE` with something other than `2xx` or `404` | Delete it on your side, then answer `2xx` |
| A deleted title comes back | Your addon still sends the video | Stop sending what was deleted |

Still stuck? Ask in the **rex-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../guides/remote-help.md) says what to include.
