---
label: Watchlist and Seerr
icon: inbox
order: 71
---

# Acquisition sources

Plex watchlist your [DMM wanted list](#dmm-wanted-list) [Seerr](https://github.com/seerr-team/seerr)
[Radarr](https://radarr.video) and [Sonarr](https://sonarr.tv) use one acquisition engine. It tracks progress
retries and acknowledgement. Newznab results become NZBs for zurg's Usenet backend. Torznab results become
info hashes for a debrid account. See [Newznab and Torznab](#newznab-and-torznab).

The engine acknowledges a grab only after checking it. An NZB must reach the news server. On a `torbox_nzb`
account TorBox must fetch it instead. A torrent must appear in the library with files. See
[Verifying a grab](#verifying-a-grab).

A release zurg grabs keeps the ids of the title it was grabbed for, every one
Plex matches titles by: IMDb, TMDB and, for a show, TVDB. It is never
identified again from its name. Those ids replace any id DMM or the release
name gave it, though never one you set by hand. A release that was already in
your library when zurg picked it may have been added for something else, so it
only takes them when it has no id or already has the same one. With
[`rex_url`](../reference/config.md#rex) set, a grabbed movie goes to rex as that movie, by
those ids, even when DMM could not place it; a show's episodes are still
numbered by DMM's placement and carry the show's ids. At start, zurg does
the same for every release its saved jobs grabbed earlier, which repairs
releases that lost their ids before this change.

## Configuration

```yaml
acquisition:
  quality: best
  prefer: usenet          # usenet (default), torrents, or best
  best_first: false       # true makes Radarr and Sonarr take the profile's best quality first
  max_nzb_age_days: 0     # skip Usenet posts older than this many days; 0, the default, takes any age
  max_size_gb: 0          # a cap on a film or episode, and each episode of a season pack; 0, the default, is none
  max_season_size_gb: 0   # a cap on each season a pack holds; 0, the default, is none
  exclude_words: [DV, HDR10+]  # never take a release whose name says these
  require_words: [REMUX]       # take only releases whose name says one of these
  prefer_words: [FraMeSToR]    # take a release whose name says these first, within its resolution
  rank_groups: true       # default; then the better release groups first, by TRaSH Guides' tiers
  check_streams: true     # default; set aside a release whose streams contradict its name
  upgrades: true          # default; swap a DMM wanted film for a better release when one comes out
  report_history: true    # default; tell DMM's wanted list what was taken and turned down
  upload_nzbs: true       # default; send DMM an NZB it asks for, anonymized
  audio_languages: [original]  # take only releases with this audio (any one), read from the streams
  subtitle_languages: [en]     # and with these subtitles
  audio_or_subtitles: false    # true: either list is enough
  strict_languages: false      # true: refuse a release whose languages cannot be confirmed
  concurrency: 8          # titles worked on at once (default 8, at most 200)
  indexer_concurrency: 3  # calls to one indexer at once (default 3, at most 16)
  pause_while_streaming: false  # true holds new downloads while zurg is streaming
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
      # type: newznab      # default, a Usenet indexer
    - name: my-trackers
      url: https://prowlarr.example
      api_key: YOUR_PROWLARR_API_KEY
      type: torznab        # a torrent indexer, handed to a debrid account
    - name: zilean
      url: http://zilean:8181/torznab
      type: torznab        # no api_key: Zilean takes none, and is asked without one
  sources:
    - name: plex-watchlist
      type: plex_watchlist
      enabled: true
      check_every_secs: 60
      remove_after_grab: true   # default; false keeps the watchlist intact
      only_new_items: true      # default; false works through the existing list
    - name: requests
      type: seerr
      enabled: true
      url: http://seerr:5055
      api_key: YOUR_SEERR_API_KEY
      check_every_secs: 60
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Radarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /mnt/zurg/__magic__   # where Sonarr sees __magic__; leave out if it sees zurg's own mount
      check_every_secs: 60
```

Run this on a zurg instance with an `nzb` provider or a `torbox_nzb` account
(TorBox Pro), a debrid account that takes torrents, or both. NZBs from Newznab
indexers land in its `nzbs/` directory. A `torbox_nzb` account has no news
servers to check against; a grab there is checked by whether TorBox fetched it.
Torrents from Torznab indexers go to a debrid account. They are added only when
that account already has them cached. With neither kind of account the sources
do not start. The acquisition page says why. Plex needs the existing
`plex_token`. Seerr needs its base URL and API key, independently of any Plex
settings in zurg. URL subpaths and
URLs ending in `/api/v1` are supported. Radarr needs its base URL (a URL base
such as `/radarr` and a trailing `/api/v3` are fine), its API key from
**Settings > General**, and `library_path` when it sees zurg's mount at a
different path: see [Radarr behavior](#radarr-behavior). Sonarr takes the same
three settings: see [Sonarr behavior](#sonarr-behavior).

Both are read when zurg starts, like the rest of the block. `indexer_concurrency`
covers searches and NZB downloads together, because an indexer meters the key
and not the endpoint. Indexer keys are often
shared, and three calls per key is what measured safe on keys that also serve
another application.

Keep names and Seerr URLs stable: they identify saved queues. Rotating a Seerr
key retains its queue. Restart after adding sources or changing their URL or
credentials. Existing `watchlist:` and `plex_watchlist_enabled` settings keep
working through an automatic `plex-watchlist` adapter. An explicit
`plex_watchlist` source, even disabled, supersedes the legacy enable switch.
Only one Plex source can use the configured Plex account. Shared search
settings fall back to `watchlist:` and its existing defaults; omitted indexers
fall back to watchlist/Stremio indexers.

## Excluding releases by name

```yaml
acquisition:
  exclude_words: [DV, HDR10+]
```

`exclude_words` lists words that no acquired release may have in its name.
Use it to keep Dolby Vision or HDR10+ off a player that cannot show them
while still taking 4K. It applies to every source alike: the Plex watchlist,
Seerr, Radarr and Sonarr. It applies to Usenet and torrent results alike. A
release it excludes is never fetched, saved, added to a debrid account or put
to Radarr or Sonarr. Leave it out to exclude nothing. zurg reads it at
startup like the rest of `config.yml`.

## Keeping Dolby Vision releases with HDR

If your player needs an HDR fallback, set these options in config.yml as
needed and restart zurg. Both default to false.

```yaml
acquisition:
  exclude_dv_only: true
  exclude_disc_images: false
```

With `exclude_dv_only`, a release labelled DV, DoVi or Dolby Vision needs
an HDR, HDR10, HDR10+ or HDR10Plus label anywhere in the same name.
`DV.HDR10` and `HDR.DV` pass. `DV.HYBRID` alone does not. This checks
the indexer title and the torrent name on the account. A label cannot
guarantee that the actual video plays on your device.

Remove DV from `exclude_words` if you want hybrids. Explicit exclusions
still apply, so `exclude_words: [DV]` rejects both kinds.

## Excluding full discs

Set `acquisition.exclude_disc_images: true` in config.yml to skip full discs
during automatic acquisition. The default is false. Restart zurg after editing.

The search checks release names for BDMV, ISO, BD25, BD50, BD66, BD100 and
COMPLETE BLURAY or COMPLETE UHD BLURAY. Names marked x264, x265, REMUX,
BDRip or BluRayRip stay eligible. After a grab, zurg checks the selected
files for ISO images and BDMV or VIDEO_TS folders, even if the indexer
shortened the title. A disc found at that point has already cost a grab.
A standalone transport stream or a BluRay label alone does not count.

## Requiring words in release names

```yaml
acquisition:
  require_words: [REMUX]
```

With `require_words` set, zurg takes only releases whose name has at least one
of these words or phrases. Use a single entry such as `REMUX` for remuxes only.
Words match the way they do for `exclude_words`: whole words, any case. Leave
it out to require nothing.

It checks the names in automatic torrent and Usenet searches from every source,
and every other filter still applies. If no release matches, the title stays
wanted and zurg looks again later. It also turns off the movie stream fallback.
A release you pick by hand in DMM is taken even without the words.

Set it as **Require Words** on the dashboard's config page and it counts from
the next search. After changing `config.yml` by hand, restart zurg.

## Pausing downloads while you watch

```yaml
acquisition:
  pause_while_streaming: true
```

Turn this on if new downloads get in the way of playback. zurg then starts no
new acquisition jobs while it is serving a film or episode, or for ten seconds
after the last read. The [acquisition page](#watching-it-work) shows
**waiting for streaming to stop** beside the queued titles. Waiting does not
count as a failed attempt.

It is off by default and covers Usenet and torrents alike. Restart zurg after
changing it. Jobs already running finish, and NZBs and torrents you add to zurg
yourself still go through. A release you pick with **Send to zurg** in DMM waits
like any other job. A library scan that reads files can hold the queue too. zurg
can't see playback that goes straight to your debrid provider after a redirect,
so that does not pause anything.

## Preferring releases by name

```yaml
acquisition:
  prefer_words: [FraMeSToR, CiNEPHiLES]
```

`prefer_words` lists words, such as release groups, that put a release first
among the releases of its resolution. It is matched the way `exclude_words` is:
whole words, any case. The list is an order: a release with the first word
comes before one with the second, and so on. It is a preference and not a
filter. When no release
has one of the words, zurg takes what it would have taken without them.

A preferred release never goes ahead of a resolution. With `quality: best` a
2160p release from any group still comes before a preferred 1080p one, and with
`quality: 1080p` a preferred 2160p one does not come before the 1080p releases.
An upgrade to a higher resolution still happens when the preferred group has no
release at that resolution.

It applies to every source and to Usenet and torrent results alike. With a
`radarr` or `sonarr` source the profile still has to accept the preferred
release. When Radarr or Sonarr use zurg as a download client they pick the
release themselves, and `prefer_words` does not apply there. Leave it out to
prefer nothing.

A film's release is also never taken when its name gives a year more than one
off the film's, whatever the source. Indexers file some posts under another
film's IMDb id: one files The Aswang Chronicles (2012) under its 2014
sequel. A name without a year is not refused for it. For the DMM wanted list,
which sends every title a film is known by (original, alternatives and
translations), a release whose name does not give one of them whole is refused
too: one indexer files Przesluchanie (1982) under An Affair (1982), and
`Rocky.2015` is not *Rocky Horror Show Live*. A name may stop where a title's
subtitle starts, after a colon or a spaced dash, so `Diana.2021` is *Diana: The
Musical*. Accents and umlauts match either way, so `Les.Miserables` and
`Verwuenscht.nochmal` count.

How a name is matched:

- **Whole words only.** A name is read as words made of letters and digits.
  Dots, spaces, dashes, underscores, brackets and parentheses all separate
  words. Case does not matter. `DV` excludes
  `Avengers.Infinity.War.2018.DV.2160p.WEB.H265-RVKD` and
  `Mortal_Kombat_II_2026_COMPLETE_BLURAY_2160p_DV_HDR_TrueHD`. It does not
  exclude `DVDRip`, `DVD9`, `Come and See DvD 1` or a title such as
  *Adventures*, because none of them has the word DV.
- **Phrases match in order.** `Dolby Vision` or `DV HDR` matches those words
  next to each other in that order, whatever separates them.
- **A trailing `+` is part of the word.** `HDR10+` is its own word. Excluding
  `HDR10` leaves HDR10+ releases alone and excluding `HDR10+` leaves plain
  HDR10 alone. List both to exclude both. A `+` between two words separates
  them, as in `DD+7.1` or `DV+HDR10`.
- **Two families of spellings count as one word.** Any one spelling in the
  list excludes every spelling of its family.

  | Write any of | Excludes names with any of |
  |---|---|
  | `DV`, `DoVi`, `Dolby Vision`, `DolbyVision` | `DV`, `DoVi`, `Dolby.Vision`, `Dolby-Vision`, `Dolby Vision`, `DolbyVision` |
  | `HDR10+`, `HDR10Plus` | `HDR10+`, `HDR10Plus` |

  Nothing else is aliased. `HDR` excludes names with the word HDR and not
  `HDR10`, `HDR10+` or `HDRip`. `WEB-DL` matches `WEB-DL`, `WEB.DL` and
  `WEB DL` and not `WEBDL`.
- **Only the release name is read.** That is the title the indexer answers
  with, before anything is downloaded. The files inside are not read. A Dolby
  Vision release whose name does not say so is not excluded.

Excluding a word never touches resolution. With `DV` excluded a 2160p release
with plain HDR or HDR10 is still taken, and `quality: 4k` still puts 2160p
first. An excluded release counts as not found. A movie or episode search keeps
paging each indexer until it has ten releases it may take, the indexer runs
out, or ten pages have been read. A season search reads one page,
and searches separately for any episode that page leaves without one. A title whose every release is excluded fails
with "no eligible releases", just like one whose every release is over
`max_size_gb`, and is tried again later. A Seerr 4K request takes only 2160p
releases, so it waits when every 2160p release is excluded.

### Exclusions and Radarr or Sonarr profiles

With a `radarr` or `sonarr` source the exclusion comes first. An excluded
release is never put to Radarr's or Sonarr's parser. No custom format score
brings it back, and it does not count as a refusal by the profile. Every other
release is judged by the profile as described under
[Radarr behavior](#radarr-behavior) and [Sonarr behavior](#sonarr-behavior). A
release has to pass both. A custom format that scores Dolby Vision below the
profile's minimum does the same job inside the *arr, and keeping it does no
harm.

Upgrades follow the same rule. If the only releases that would lift a file to
its profile's cutoff are excluded, the file stays below the cutoff and zurg's
upgrade pass keeps looking without taking anything. That happens when a
custom format gives Dolby Vision a high score and the cutoff score needs it.
Lower the cutoff score or take that score off the custom format.

When Radarr or Sonarr use zurg as a download client through the `sabnzbd:` or
`qbittorrent:` block, they search their own indexers and pick the release
themselves. `exclude_words` does not apply there. Exclude the same words in
the *arr with a custom format scored below the profile's minimum or a release
profile's **Must Not Contain**.

## Ranking releases by group

```yaml
acquisition:
  rank_groups: true   # the default
```

Among the releases of one resolution, zurg takes the better release groups
first. It uses [TRaSH Guides](https://trash-guides.info/)' tiers, the same
lists many Radarr and Sonarr setups use:

| Order | Groups |
|---|---|
| 1st | Tier 01 (Remux, UHD Bluray, HD Bluray or WEB) |
| 2nd | Tier 02 |
| 3rd | Tier 03 |
| 4th | Groups TRaSH doesn't rank |
| Last | Groups TRaSH lists as low quality (LQ), bad dual-audio groups, and groups that add Dolby Vision or HDR10+ the original didn't have |

What wins first stays the same:

- **Resolution first.** A Tier 01 1080p release never goes ahead of a 2160p
  one with `quality: best`.
- **`prefer_words` first.** A group you name goes ahead of a Tier 01 group.
- **Cheaper Usenet downloads first.** A single-file post still comes before a
  Tier 01 archive set, and the tier decides between posts that cost the same.
  A low-quality group's post comes last in its resolution all the same.
- **Nothing is dropped.** A title with only low-quality releases still gets
  one.

It is off for `quality: smallest`, which is about size, and for `radarr` and
`sonarr` sources, whose profiles rank releases themselves. Set
`rank_groups: false` to turn it off.

TRaSH's lists are matched against the group a release name ends with, read
the way Radarr and Sonarr read it. On 19,816 release names from real
libraries, zurg agreed with Radarr on 99.6% and with Sonarr on 99.8%. Most of
the rest are names Radarr and Sonarr can't read a group from, such as one
ending `.REMUX.FraMeSToR` with no hyphen, where zurg still finds FraMeSToR.

## Releases that are not what their names say

```yaml
acquisition:
  check_streams: true   # the default
```

zurg reads a release's streams with ffprobe and sets it aside when they
contradict its name. It refuses only what makes a release worse than its
name says:

| The name says | Set aside when the release has |
|---|---|
| 2160p | a picture under 3000x1600 |
| 1080p | a picture under 1600x900 |
| HDR, HDR10, HDR10+, DV or Dolby Vision | an 8-bit picture, or an SDR one |
| TrueHD, DTS-HD MA or DTS:X | only lossy audio, such as AC-3 or plain DTS |
| Atmos | neither TrueHD nor E-AC-3 audio |

What it does not refuse:

- **Something as good under another name.** A remux named DTS-HD MA that
  holds TrueHD is taken.
- **What can't be read.** Many probes leave out the colour transfer, and
  ffprobe before 4.4 lists no Dolby Vision. A release is never refused for
  something missing from its probe, only for something there that
  contradicts the name.
- **Commentary tracks.** They don't count as the film's audio.
- **Discs.** BDMV folders, ISOs and `.m2ts` files are probed a clip at a
  time, often an extra, so they are not judged.
- **One bad episode.** A season pack is refused only when every episode
  contradicts its name.

The check runs at the same two points as the [language
check](#how-a-release-is-judged): before a torrent is added, with the probes
DMM already holds (needs `dmm_api_key`), and after any grab, with its own
probes. A release set aside is treated like a dead post. It is removed, the
next candidate is tried, and the dashboard says why, for example "its name
says HDR or Dolby Vision, but the picture is 8-bit". Of 6,905 releases in
real libraries with probes on DMM, the check set aside 2. Set
`check_streams: false` to turn it off.

## Choosing by audio and subtitle language

```yaml
acquisition:
  audio_languages: [original]   # or [de], [de, en], ...
  subtitle_languages: [en]
```

`audio_languages` takes only releases with an audio track in one of the
listed languages, and `subtitle_languages` only releases with a subtitle track
in one of them. Leave either out to ask nothing. Both apply to every source.

Each list is also an order: a torrent with an earlier language goes ahead of
one with only a later one. `[de, original]` takes a German dub when there is
one and the original language when there is not.

zurg reads the language from the release's streams, not from its name. Most
releases do not name their languages: almost none of Parasite's say KOREAN.
Write ISO 639 codes, two or three letters: `en`, `eng`, `de`, `deu` and `ger`
all work. A name such as `german` is refused at startup.

Some languages have dubs or subtitles that differ, and a code can name one:

| Write | For |
|---|---|
| `es-419`, `es-ES` | Latin American (Latino) or Castilian Spanish |
| `pt-BR`, `pt-PT` | Brazilian or European Portuguese |
| `fr-CA`, `fr-FR` | Québécois (VFQ) or French from France (VFF, VFI) |
| `nl-BE` | Flemish |
| `yue`, `cmn` | Cantonese or Mandarin |
| `zh-Hant`, `zh-Hans` | Traditional or Simplified Chinese subtitles (`zh-TW` and `zh-HK` read as Traditional, `zh-CN` as Simplified; for Cantonese audio write `yue`) |
| `nb`, `nn` | Norwegian Bokmål or Nynorsk |

The plain code takes every one of them: `es` takes Latino and Castilian, `zh`
Cantonese and Mandarin, `no` Bokmål and Nynorsk. A part after the language
that zurg cannot read, such as `es-latam`, is refused at startup. zurg reads which one a track
is from its title, because the streams never carry it in a form zurg can read:
"Latino", "Spanish (Latin American)", "Castellano", "French (Canada)", "VFQ",
"Portuguese (Brazilian)", "Chinese (Cantonese)", "繁体中字". A track whose
title says neither is never refused for it. The release name breaks the tie
when it says one, such as `Dual-Lat`, `[Castellano]`, `MULTi.VFQ`, `VF2`,
`PT-BR` or `[ES-LA]`. A name never refuses anything, and a track's title
outranks it. For `[es-419, es]` zurg takes, in order, a track titled Latino,
an untitled one in a release named Latino, an untitled one, an untitled one
in a release named Castellano, and a track titled Castellano. For a Latin
American household:

```yaml
acquisition:
  audio_languages: [es-419, es]  # Latino first, then Castilian
  subtitle_languages: [es]
  audio_or_subtitles: true       # or any audio with Spanish subtitles
```

`audio_or_subtitles: true` takes a release that has the audio or the
subtitles, rather than both. A release with the audio goes ahead of one with
only the subtitles.

`original` means the language the title was made in, as TMDB records it:
Korean for Parasite, French for Anatomy of a Fall. zurg asks DMM for it, so it
needs `dmm_api_key`. Without the key `original` asks nothing.

### How a release is judged

- **Before a torrent is added.** DMM keeps the ffprobe data of every release a
  zurg has analysed. With `dmm_api_key` set, zurg reads it for every torrent
  result in one call. A torrent whose streams lack the language is never
  added. One that has it goes ahead of the torrents nothing is known about.
  In a measurement of five films on 2026-10-25, DMM held this data for about a
  third of the torrents Real-Debrid had cached.
- **After the grab.** Every grab, torrent or Usenet, is probed once it is in
  the library: with DMM's data where it has it, else with ffprobe. A grab
  whose streams lack the language is set aside like a dead post. It is taken
  off the debrid account or out of the watch directory, and the next
  candidate is tried at once. The dashboard says why, for example "it has no
  English audio, only French".
- **An upgrade keeps its languages.** When the DMM wanted list upgrades a
  film to a better resolution, the new release must hold languages at least as
  early in your lists as the copy it replaces. A Latino 1080p copy is not
  traded for a Castilian 2160p one.
- **Unknown is taken**, unless `strict_languages` is on. A release is not refused for what cannot be read.
  That covers untagged tracks, a track tagged `und` or `mul`, a release only
  reached through its archives, or no probe within a minute. zurg logs that it
  took it as it is.
- Set `acquisition.strict_languages: true` to require a match after the grab.
  An unprobed media file can block a pack because its duration is unknown.
  Each main video must confirm every requested list, or either list
  with `audio_or_subtitles: true`. An untagged track alongside a matching
  track is fine. If there is no usable video probe or a required language
  cannot be confirmed, zurg removes the grab and tries the next candidate.
  This can reject playable releases when probing fails. The setting has
  no effect without a language list. To skip disc images independently,
  set `acquisition.exclude_disc_images: true`.

Commentary and audio description tracks do not count as the film's audio,
and commentary subtitles do not count as its subtitles.
That includes a commentary named only in its title, such as Parasite's
"Commentary by Bong Joon Ho". Subtitle tracks titled forced (forzados, forcés), signs or songs do
not count as subtitles. The forced flag alone does not exclude a track: remuxes
of foreign films flag their full English subtitles forced so players show them.

Only a release's main video files are judged, those at least a fifth as long as
the longest. Extras often have fewer dubs than the film. In a season pack every
episode must have the language.

A release set aside for its language stays set aside for 30 days, as a dead
post does, even if you change the languages.

## DMM wanted list

A DMM sponsor adds films and shows to a wanted list with the **Want** button on their
pages at debridmediamanager.com, and lists them at `/wanted`. zurg reads that list
whenever `dmm_api_key` is set: there is nothing else to write. Nothing is mounted and
no Sonarr or Radarr is involved. The source is named `dmm-wanted` and is polled every
60 seconds.

- **What is fetched.** A film once, then any upgrade of it (below), or a copy at each
  of several resolutions when `quality` is a list (below). A show's aired episodes in
  the seasons wanted, or in every season when the whole show is wanted, and its new
  episodes as they air.
  DMM sends each title's IMDb, TMDB and TVDB ids, its year, and for a show the episodes
  aired so far, numbered as TMDB numbers them. Specials are never listed. A season
  still airing is fetched as loose episodes, since no pack covers it yet.
- **When it is searched.** A film is searched for as it comes out at home: DMM sends the
  day of its earliest digital, physical or TV release where TMDB knows one, and zurg
  waits no longer than that day, then searches every two minutes for six hours and
  every ten until two days after, as it does for a [new episode](#sonarr-behavior). Never a
  cinema date: a WEB-DL is posted with the digital release. A show's newest episode is
  dated the same way, from the hour it aired where DMM knows it. A title with no date keeps the ordinary retries, at most a week
  apart, and nothing on the list is ever [parked](#persistence-and-recovery). A film
  waiting for its next try is searched at the next poll when DMM sees a new Usenet
  post naming it.
- **Where it goes.** The same as any source: an NZB from a Newznab indexer to this
  instance's Usenet backend, or a torrent from a Torznab indexer onto a debrid account
  that already has it cached, whichever `prefer` reaches for first. `quality`,
  `max_size_gb` (per episode for a season pack), `exclude_words` and the
  [languages](#choosing-by-audio-and-subtitle-language) apply, and
  `max_season_size_gb` when you write one.
- **Indexers.** With no indexer written under `acquisition:`, `watchlist:` or
  `stremio:`, the key also searches DMM's own: its Usenet indexer and the torrents it
  knows Real-Debrid or AllDebrid hold (`/api/torznab/cached`). Writing any indexer
  replaces both.
- **Acknowledging.** Once a film's grab is checked zurg tells DMM, and the film leaves
  the list zurg reads, unless it waits for an upgrade or for another of its copies
  (below); `/wanted` shows when. A show stays on the list and keeps being
  followed until you remove it there. Removing a title stops work on it.
- **Upgrades.** A film whose release name states a resolution below the one `quality`
  heads for (2160p for `best` and `4k`, 1080p for `1080p`, 720p for `720p`) stays on the
  list. zurg fetches a release stating a higher resolution than the copy it holds when
  one comes out, until it holds that one. Once the better copy passes its check, the old
  one is removed if zurg fetched it, from the 2026-10-30 nightly on: a torrent from the
  account zurg added it to, an NZB from the watch directory. A copy that was already
  yours is kept, and so is one with anything of it placed under `__magic__`, such as
  by a Radarr import. A release whose name states no resolution is never upgraded, and
  `quality: smallest` upgrades nothing. Until a better release turns up the film is
  searched for about once a week, and it is never [parked](#persistence-and-recovery).
  On by default; `upgrades: false` in the `acquisition:` block turns it off.
- **A copy at each of several resolutions.** With `quality` written as a list, such as
  `[1080p, 4k]`, each film and each episode is kept a copy at each resolution in it. See
  [a copy at each of several resolutions](#a-copy-at-each-of-several-resolutions).
- **Without a grabbing account.** An instance with no `nzb` provider, no `torbox_nzb`
  account (TorBox Pro) and no debrid account that takes torrents does not read the list.

**Two zurgs on one key both fetch every title.** Each reads the same list, so run the
wanted list on one of them and turn it off on the others by writing it disabled:

```yaml
acquisition:
  sources:
    - name: dmm-wanted
      type: dmm
      enabled: false
```

A lapsed sponsorship or a reset key stops the list. zurg logs a warning that DMM refused `dmm_api_key` and asks again an hour later, or at once when you set a new key. What it already fetched stays in your library.

### What zurg tells DMM about a wanted title

zurg keeps a history for every title it acquires, for any source: each release it took
and confirmed, each one it fetched or tried and turned down and why, each pass that
found nothing, and each release later replaced or deleted. The newest five are under
the title's stage on the [acquisition page](#watching-it-work), and the newest ten are
in `/acquisition/status.json` as `history`. A title keeps its newest 100 events. The
same release turned down for the same reason is one event however often it is met, and
a title that fails the same way every half hour holds one event for it.

For the wanted list, zurg sends that history to DMM, where `/wanted` shows it.

```yaml
acquisition:
  report_history: true   # the default
  upload_nzbs: true      # the default
```

What is sent for each event: when it happened, the release's name, size, post date and
resolution, the season and episode, a torrent's info hash or the SHA-256 of the NZB,
the reason as a code, and for some reasons a sentence of detail. For a show, also which
aired episodes zurg holds and which it lacks. An episode counts as held once zurg took a
release for it and that passed its check, or found the release its search answered already
in the library. An episode you added yourself as a release zurg's search does not answer is
not counted: zurg still looks for it, and DMM shows it as missing until zurg takes one. zurg never sends an indexer's name, an NZB
link, an account's name, a library id or a path. `report_history: false` sends nothing;
the history stays on the acquisition page.

DMM hands the releases that sponsors' zurgs took and confirmed to other sponsors' zurgs
as hints, without saying whose they were:

- A release others **took** is one more candidate for the title. zurg tries it first
  among releases of the same resolution, and holds it to `quality`, `max_size_gb`,
  `exclude_words`, the language rule and the check after the grab, as it holds a search
  result. It is never taken unseen, unlike a release you send from DMM yourself.
- A release two or more sponsors' zurgs **turned down** for what it is (not the film,
  no video, a sample, articles gone) is passed over. zurg does not report such a
  release as turned down itself, since it did not check it.

When zurg takes an NZB from one of your own indexers, DMM may ask for it, so that it
can serve the release to other sponsors. zurg then uploads an anonymized copy: the
files' subjects and the articles' sizes, numbers and message ids, and the password if
the NZB has one. Everything an indexer writes into a download is removed first: every
other meta tag, comments, the poster, the date and the newsgroups, which some indexers
set differently for each account. The SHA-256 zurg reports is of that copy. An NZB DMM
served itself is never sent back, nor is one larger than 8 MB after anonymizing.
`upload_nzbs: false` uploads nothing and still reports the history.

An older DMM, or one you host yourself, does not have these endpoints. zurg then asks
again six hours later and acquires as before. DMM leaves out an event it cannot read
and stores the rest; zurg logs what was left out and does not send it again.

### A copy at each of several resolutions

Write `quality` as a list to keep a copy of each film and each show episode on the
wanted list at each resolution in it, for example so a 1080p TV plays one without the
4K file being transcoded:

```yaml
acquisition:
  quality: [1080p, 4k]
```

Each copy takes the best release at or below its own resolution and never one above
it. The 1080p copy takes no 2160p release, and none whose name states no resolution,
since that could be anything. The 4K copy takes such a release only when no release
stating a resolution can be taken, and then keeps it for good, since a release stating
no resolution is never upgraded. Each copy upgrades on its own, up to its own
resolution. When the two would take the same release they share one copy, and that
copy is removed only once neither holds it any more:

| Releases out | 1080p copy | 4K copy | In your library |
|---|---|---|---|
| 720p | the 720p | the same 720p | the 720p |
| + 1080p | upgrades to the 1080p | upgrades to the 1080p | the 1080p |
| + 2160p | stays | upgrades to the 2160p | the 1080p and the 2160p |

A film that comes out only in 2160p gets its 4K copy at once, and its 1080p copy when
a release at 1080p or lower appears. Until then it is searched for about once a week
and never parked. The film leaves the list zurg reads only once every copy holds a
release it wants no better than.

- **What the list takes.** Two or more of `4k` (or `2160p`), `1080p` and `720p`, each
  once, in any order and any case. zurg refuses to start on anything else and says
  `acquisition.quality lists resolutions, each once: 4k, 1080p or 720p`. A list of one
  is read as that one value, so `[1080p]` is `quality: 1080p` and keeps one copy;
  write `4k` there, since `[2160p]` is refused.
- **Only in the `acquisition:` block.** `quality` under `watchlist:` is one value; a
  list there stops zurg from starting. The quality setting on the config page edits
  `watchlist.quality` only, and changes nothing while `acquisition.quality` is
  written.
- **Shows** are followed at each resolution on their own: each copy takes its own
  season packs and episodes, at or below its resolution, and a new episode is looked
  for at each. A copy takes a season pack only when no loose episode of that season
  is out at a higher resolution, up to its own: a 4K copy takes the 2160p episodes
  rather than a 1080p pack. Episodes are not upgraded, so one that was only out at 720p when it was
  fetched stays the 720p in both copies. An episode you send from DMM is taken once,
  not once per resolution. From the 2026-11-08 nightly on; before it a show kept one
  copy at the highest resolution listed.
- **Only the DMM wanted list.** Every other source still gets one copy, chosen as if
  `quality` named only the highest resolution listed: `[1080p, 4k]` works as
  `quality: 4k` for it, and `[720p, 1080p]` as `quality: 1080p`, which still takes a
  2160p release when no 1080p one is out.
- **With `upgrades: false`** each copy keeps the first release it takes. While only a
  720p is out, both copies are that 720p for good.
- **Films and shows fetched before you write the list** (or, for a show, before the
  2026-11-08 nightly) are fetched again, a copy at each resolution. A copy whose best
  release is already in your library uses it as it is. zurg never removes the copy fetched before: delete it yourself if the new copies
  replace it.
- **Going back to one value** leaves the copies where they are.
- **`/wanted` shows the film as fetched** once its first copy is in, with the first
  release zurg took. It does not show which resolution is still waiting. A film
  fetched before you wrote the list can keep showing "waiting for" the resolution it
  waited for then.

### Streaming a film from YouTube

Many wanted films no indexer carries are on YouTube, uploaded whole by the studio that
made them. With `acquisition.youtube` set, zurg streams such a film from that upload
instead of leaving it unfetched. Nothing is downloaded.

```yaml
acquisition:
  youtube:
    cookies: /home/you/zurg/youtube-cookies.txt   # required: a signed-in account's cookies (Netscape format)
    # ytdlp_binary: yt-dlp                        # default; the standalone build
    # js_runtime: node                            # default; yt-dlp needs one to read YouTube's player
    # channels: [UC1D36wr10qyCfisHulZ5G8Q]       # the channel ids uploads are taken from
    # searches_per_hour: 20                       # default; films looked for on YouTube in an hour
```

- **When.** Only for a film on the DMM wanted list, and only when nothing the indexers
  return can be taken: no release passes `quality`, `max_size_gb`, `exclude_words` and
  the title and year checks, or every one was found gone, with every indexer answering.
  Never for a show or an upgrade, nor with `audio_languages` or `subtitle_languages`
  set, since an upload's languages cannot be read. Only the wanted list takes a stream:
  a film the Plex watchlist also wants is not settled for it by one, since Plex cannot
  play it, and the watchlist keeps looking for a release.
- **How often.** At most `searches_per_hour` films are looked for in an hour (20 by
  default: 1,820 films take four days), one at a time. A film YouTube has nothing for is
  asked about again a day later, restarts included.
- **Which upload.** zurg searches YouTube for the title and year, and for the original
  title when DMM sends one, and takes an upload only when all of these hold: it is on
  one of `channels`; it runs at least 90% of the film's runtime, or an hour when DMM does
  not know the runtime; its title begins with the film's title (`'Separada' FULL MOVIE |
  ...`), states no other year, and is no trailer, teaser, clip or `Part N`. Of those it
  takes the longest, then the most watched, and checks that YouTube streams it with
  picture and sound together.
- **Channels.** The default list is the Philippine studios' own channels: ABS-CBN Star
  Cinema, Regal Entertainment, VIVA Films, SOLAR WATCH NOW, OctoArts Films, CineMo and
  Cinema One. Of 100 random unfetched films on one wanted list (2026-10-31), 65 had a
  full-length upload and 33 were on these channels; the rest were re-uploads (every
  Disney one) and, for new releases, scams titled "full movie". Writing `channels`
  replaces the list. A channel's id is the `UC...` part of its address, or what
  `yt-dlp --print channel_id <a video's page>` prints.
- **What you get.** The film is named `Title.Year.1080p.YouTube.WEB-DL` and DMM is told
  it was fetched (`youtube:<video id>`). rex gets it as an HLS item in your movies
  library, read through zurg. Jellyfin and Kodi get
  `__magic__/__movies__/Title (Year) {tmdb-N}/Title (Year) {tmdb-N}.strm`, with `__magic__`
  on. The address in the `.strm` is zurg's own, from [`base_url`](../reference/config.md), and needs
  no login. Either address is the stream's playlist served by zurg, every segment in it
  an address on zurg too, which zurg fetches from YouTube itself. zurg resolves the
  stream with yt-dlp and keeps it until an hour before it expires. A segment's address
  is good for a day; a player that comes back later reads the playlist again.
- **Upgrades.** A streamed film stays on the wanted list while `upgrades` is on, and any
  release of it that comes out replaces the stream, whatever its resolution: the stream,
  its `.strm` and its rex item go once the release has passed its check.

Limits:

- **Plex cannot play it.** It is no file on the mount. Use rex, Jellyfin or Kodi.
- **Cookies are required.** Without a signed-in account's cookies YouTube offers an
  address that fetches much only video and audio apart, or nothing, so zurg starts with
  the fallback off and says why. Export them from a browser signed in to YouTube, ideally
  on the same network. Signing out in that browser ends them.
- **Every byte passes through zurg.** Nothing is redirected to YouTube: rex sends its
  source's login with every request its transcoder makes, redirected ones included, and
  YouTube ties a stream to the address that resolved it. So any player that reaches
  zurg plays it, and zurg carries the film's traffic.

## Seerr as a Radarr and Sonarr

zurg can answer as a minimal Radarr and Sonarr, so Seerr sends it requests the
way it sends them to any *arr. It works beside the polling `type: seerr` source
below, or instead of it.

```yaml
arr:
  enabled: true
  api_key: ""          # empty: generated and kept in data/arr-apikey
  on_delete: unwatch   # the only value for now: a delete stops zurg acquiring
  import_from_seerr:   # optional; see below
    url: http://seerr:5055
    api_key: "…"
```

Everything else stays in `acquisition:`: indexers, `prefer`, `max_size_gb`,
`max_season_size_gb`, exclusions. Something has to be searchable:
`acquisition.indexers`, or when that is empty the `watchlist:` indexers, then the
Stremio addon's, then DMM's own when `dmm_api_key` is set.
`acquisition.sources` may be empty.

### Setting up Seerr

In Seerr, **Settings → Services**, add a Radarr server and a Sonarr server
with zurg's host and port, the API key (`arr.api_key`, or the one in
`data/arr-apikey`), and one of these as the **URL Base**. The key file is
readable only by the user zurg runs as; in the Docker image, read it with
`docker exec zurg cat /config/data/arr-apikey`. Every server takes the same
key, so a new one has to be pasted into all of them.

| URL Base | Takes |
| --- | --- |
| `/arr/radarr` | movies, below 2160p |
| `/arr/radarr-4k` | movies, 2160p only (tick **4K Server**) |
| `/arr/sonarr` | series, below 2160p |
| `/arr/sonarr-4k` | series, 2160p only (tick **4K Server**) |

Seerr's add call does not say whether a server is its 4K one, so the path
decides: a path without `-4k` takes no 2160p release, and a `-4k` path takes
only 2160p. A 4K request waits while only 1080p is out. A 1080p and a 4K
request for the same title are two separate grabs. Add the 4K servers too if
users should see **Request in 4K**.

The quality profiles are the `quality` values (`best`, `4k`, `1080p`, `720p`,
`smallest`). The profile set on the server, or chosen on a request, replaces
`acquisition.quality` for that request, and only ranks releases within what
the path takes. The root folder is a placeholder,
`/zurg`; where a release goes is zurg's business.

Like the SABnzbd and qBittorrent endpoints, `/arr/*` sits outside basic auth
and is gated by the API key alone, which is all Seerr sends.

### What Seerr sees

- **A failed add.** A request zurg cannot take (no TMDB or TVDB id, an
  unknown profile, no monitored season, specials) gets an error, so Seerr
  marks it failed and its **Retry** works.
- **Progress.** Seerr reads `/queue` every minute. Each unfinished job shows
  its stage (`queued`, `searching`, `checking`, `retrying`, `parked`, …) as the
  status, and why it is waiting as the message: a 4K request with no 2160p
  release says so. zurg downloads nothing, so there is no percentage: size and
  size left are 0. A series has one item per requested season.
- **A series has seasons 1 to 100.** zurg does not know a show's seasons
  when Seerr looks it up, and Seerr fails a request when the lookup lists
  none of its seasons (`Sonarr does not have seasons …`). So every series,
  in the lookup and once added, lists seasons 1 to 100, and only the seasons
  Seerr asked for are monitored. This is the same with or without
  `dmm_api_key` or a reachable Seerr, and nothing is searched for the
  others. A season above 100, or season 0 (specials), cannot be requested.
- **Availability** still comes from Seerr's own media-server scan.
- **Deletes.** Removing media in Seerr stops zurg acquiring it. What zurg
  already placed stays in the library.

What Seerr added is kept in `data/arr.json`.

### Beside the polling source

The `arr:` endpoints and a `type: seerr` source can run together. When both
see the same request, it is grabbed once: the path picks the same edition the
polling source does (4K or not), and the two share one receipt.

`arr:` and `type: seerr` are each a complete choice on their own: either
one alone, or both. Both read the same requests, so pick one; zurg warns at
startup while both are on, and `import_from_seerr` moves open requests to
arr.

Seerr sends Sonarr only a series' TVDB id and title, while zurg names a
series by its TMDB id and builds each season from its aired episodes. arr
looks both up once and keeps the TMDB id in `data/arr.json`:

1. With `dmm_api_key` set, through DMM's metadata: the title is searched and
   the answer whose ids carry the TVDB id taken, so a show TMDB names
   differently is not found there.
2. Otherwise, or when DMM has no answer, in each Seerr zurg knows (a `type:
   seerr` source, or `import_from_seerr`).

With neither, a series keeps its TVDB key and a whole-season target, and can
be grabbed again by another source that wants the same season, such as the
Plex watchlist.

### Moving from the polling source

To stop polling and take requests only through `/arr`:

1. Add the `arr:` block with `import_from_seerr` pointing at the same Seerr,
   and add the servers in Seerr as above.
2. Start zurg. It queues the open approved requests once, and logs how many.
   Seerr cannot re-send them itself: its retry only takes failed requests, and
   a request approved while no *arr was configured was never marked failed.
3. Remove the `type: seerr` source. Without `dmm_api_key`, keep
   `import_from_seerr`: it is where series' TMDB ids and episodes are looked
   up then. The import itself runs only once.

A request that could not be imported is logged, and the import is tried again
on the next start until every request went through.

## Seerr behavior

The adapter follows seerr-team/seerr's
[request routes](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/routes/request.ts),
[status definitions](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/server/constants/media.ts)
and [API contract](https://github.com/seerr-team/seerr/blob/c604bccc003d4d2f74a66d8cb74d9e14d5ffda89/seerr-api.yml).

- Polls all pages of approved requests using `X-Api-Key`. Failed pages preserve
  the previous queue and pause that source's work.
- Rechecks approval before acquisition. Pending, declined, failed, completed,
  removed and already available requests do not initiate grabs.
- Resolves IDs through Seerr. TV acquisition is restricted to approved requested
  seasons and their known aired episodes. A partial season stays pending.
- Treats 4K and non-4K separately. A 1080p release cannot satisfy a 4K request.
- Rechecks open requests every 30 minutes after successful acquisition to find
  newly aired episodes in requested seasons. Unannounced episodes become work
  only once they appear in Seerr's metadata.
- Prefers packs after all known episodes have aired. Airing seasons use loose
  episodes. Specials (season 0) are unsupported. A request with season 0 approved is not acquired at all, and fails until it is parked.
- Makes no request-status or availability writes. Seerr's media-server scan
  reports actual availability and notifies requesters. Saving an NZB does not
  prove it is indexed or playable, which is why the engine checks it before
  counting a season acquired.

Configure Seerr's library scan to include the library served by this instance.
If Sonarr/Radarr already acquire the same requests, disable that overlapping
workflow before enabling this adapter. The adapter does not emulate an *arr
server or change Seerr's service setup. Polling provides restart recovery;
no webhook is required.

## Radarr behavior

Radarr keeps the list and owns the library. zurg does the searching and the
downloading. Radarr never searches and never grabs: zurg reads what Radarr
wants, picks a release from its own indexers, checks it with the news servers
(TorBox's fetch on a `torbox_nzb` account) or the debrid account that holds it,
puts the video in the movie's folder
inside `__magic__` and asks Radarr to rescan that one movie. Nothing is copied: the video is a file in
zurg's library that Radarr now sees in its folder.

### Setting up Radarr

1. **Root folder inside `__magic__`, one level down.** For example
   `/mnt/zurg/__magic__/movies` (`/Volumes/Zurg/__magic__/movies` on macOS,
   `Z:\__magic__\movies` on Windows). Not `__magic__` itself, and not
   `__magic__/__all__`, which lists every release in the library. A movie
   whose folder is anywhere else is skipped, with one warning in zurg's log.
   On Windows Radarr sees `Z:` only when it runs in the same logon session
   as zurg, so not as a Windows service: see
   [the session rules](../setup/windows.md#keeping-it-running-the-session-rules).
2. **Import lists with search on add off.** Add movies however you like (by
   hand, lists, Seerr pointed at Radarr). Leave **Search for Movie** off
   when adding, since zurg does the searching.
3. **No indexers and no download client are needed.** If Radarr has them,
   it can grab alongside zurg, so turn off automatic search on its indexers
   (or remove them) for the movies zurg looks after.
4. **`library_path` is where Radarr sees `__magic__`.** When Radarr runs on
   the same machine as zurg and sees the mount where zurg mounts it, leave
   it out: it defaults to zurg's `mount_path` plus `/__magic__`. When Radarr
   runs in a container that mounts zurg somewhere else, set it to that path,
   for example `/data/zurg/__magic__`. A movie at
   `/data/zurg/__magic__/movies/Heat (1995)` is then placed in
   `movies/Heat (1995)` inside zurg's `__magic__`. Windows paths such as
   `Z:\__magic__` work too. A Radarr container is covered on a Linux host
   only: Docker Desktop on macOS and Windows runs containers in a VM, and
   passing zurg's mount into it is untested, so run Radarr natively there.

   If Radarr also takes grabs from zurg's [SABnzbd](sonarr-radarr.md) or
   [qBittorrent](sonarr-radarr-torrents.md) endpoint, it has to see their download
   folder at `library_path/__all__`, through the same volume as its root
   folders, or every import out of it is a copy of the whole file. zurg
   asks Radarr where it sees both and says so on the acquisition page, in
   its log and in `zurg doctor` when they cannot share a mount; see
   [One volume for the download folder and the root folders](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

### What zurg asks Radarr for

Every poll reads Radarr's movie list and acts on each movie that is
monitored, **available** by the movie's minimum availability, and either has
no file or has one below its quality profile's cutoff while the profile
allows upgrades. Below the cutoff means below the cutoff quality or below the
cutoff custom-format score, as Radarr counts it. An unreleased film such as a
movie dated months ahead waits until Radarr says it is available.

Each candidate release zurg is about to inspect is put to Radarr's own parser
(`/api/v3/parse`) and judged by the movie's quality profile, so what zurg
accepts is what Radarr would have accepted:

- **It must be this movie.** Radarr has to match the title to the same movie.
  An indexer's ID search returns other films (a search for *Psycho* returned
  *Ed Gein: The Real Psycho*), and a title Radarr matches to nothing is
  refused. A year in the title more than one away from the movie's is refused
  too.
- **The profile's allow-list and minimum score apply first.** The parsed
  quality must be allowed by the profile, the custom-format score must reach
  the profile's minimum, and the size must fit the quality's limits in
  **Settings > Quality** for the movie's runtime.
- **The release must be in the profile's language.** With **Original**, the
  default, Radarr has to read the title as the film's own language, so a
  French-only release of an English film is refused. A title that names no
  language counts as the original. A named language wants that language, and
  **Any** takes every language. This holds for a first file and for an
  upgrade alike.
- **Upgrades head toward the cutoff later.** A movie without a file takes any
  release that passes the checks above. Once it has a file below the cutoff,
  only a better release is taken: a higher quality in the profile's order
  while the file is below the cutoff quality, or a higher custom-format score
  (by at least the profile's upgrade step) while it is below the cutoff
  score. A lower quality is never taken. PROPER and REPACK releases of the
  same quality are not treated as upgrades.

The profile is applied to the release zurg is about to take as an allow-list:
the right movie, an allowed quality, the minimum score, the language and the
size limits.
By default its order of preference is not used to pick among the releases it
allows. zurg takes the first allowed release that is cheapest to check, trying
web releases (WEB-DL, WEBRip) before Blu-ray ones and those before the rest,
because web releases are the ones most often posted as a single video file.
If the profile prefers something better than what arrives and allows
upgrades, Radarr sees the movie's file below the cutoff, and zurg's upgrade
pass looks for the better release once the movie has one. The first file
arrives quickly, and the profile's order is served by the upgrade. Set
`best_first: true` to have the first grab follow the profile's order instead.
See [Taking the profile's best first](#taking-the-profiles-best-first).

When a search by the movie's IMDb or TMDB id answers nothing at all, zurg
searches again by title and year, as Radarr does. Many posts, small
documentaries especially, are indexed with no id at all. Radarr's parser
decides whether each result is the movie, so a film of the same name is
refused like any other wrong match.

Radarr is asked about a release only when zurg is about to inspect it, one
release at a time, so a movie with a single-file release costs one to three
questions. Nothing more is asked once a direct post is saved. A title naming a
resolution the profile has no allowed quality for, such as a 2160p release for
an HD-1080p profile, is refused without asking Radarr at all. A title naming
no resolution, or more than one, always goes to Radarr, and so does every
title when the profile allows a quality whose name states none (SDTV, DVD,
Unknown, Raw-HD, BR-DISK). zurg makes at most eight calls to one Radarr at
once.

If Radarr cannot be reached, nothing is decided: the movie waits for the next
poll, and no release is set aside because Radarr did not answer.

### Placing the file

Once a release has been checked, zurg puts its video in the
movie's folder the way Radarr would have imported it, by moving it inside
`__magic__`. Nothing is copied or downloaded.

- **The largest video is the one placed.** That is the largest `.mkv`, `.mp4`,
  `.m4v`, `.avi`, `.mov` or `.ts` file in the release, counting what is inside
  its archives. A release served out of one archive is its archive's
  contents. A RAR set with loose files beside it, such as a scene post with
  its sample and `.nfo`, is browsed as a folder of the release, and the video
  inside it is placed from there. Samples, featurettes, subtitles and `.nfo`
  files stay in `__magic__/__all__`. The file keeps the name it has in the release, unless that name says
  nothing about the film (no year and no word of its title); then it takes the
  release's name, so Radarr can read its quality.
- **A sample is never placed.** A video named as a sample (`sample-…`,
  `….sample.mkv`, a `Sample/` folder) is left out, however large, unless the
  release's own name says sample too. A film that only has the word in its
  title (`Sample.Size.2019`, `Death.Proof.2007`) carries it in the release name
  as well; there the video is left out only when it is under a fifth of its
  release. A release whose only video is its sample, including a post that is
  nothing but its sample, is set aside, and the next candidate is tried, so an
  upgrade never replaces your file with a one minute clip.
- **It is refused before it is moved if it cannot be read.** This is the check
  a Sonarr or Radarr import through the mount gets. A release whose articles
  the news servers no longer hold, or whose archive will never open, is set
  aside like a dead post, and the next candidate is tried. A release that
  cannot be read right now, such as one on an account that is cooling down,
  is tried again later.
- **Radarr keeps one file per movie, so an upgrade replaces the old file.**
  When the new video is in the folder, every other video zurg's library put
  there is hidden from the folder. Hidden means tombstoned, as a delete
  through the mount is: the old release stays in `__all__` and on its
  account. A real file you put in the folder yourself is left alone. The old
  file goes after the new one is placed, so a placement that fails leaves the
  movie with the file it had.
- **Radarr rescans afterwards.** zurg tells the mount which folders changed,
  so the rescan does not read a folder the mount still remembers as empty,
  and then asks Radarr to rescan that one movie.

A Radarr source needs `__magic__` (`magic.enabled`). Without it the source does
not start and says so in the log and on the acquisition page.

### What Radarr shows

**Activity** stays empty: no queue entries and no grab or import events,
because Radarr grabbed nothing. The movie simply has a file after the rescan
zurg asks for, and its quality and custom formats are Radarr's reading of that
file. zurg's log records each movie it completes.

`only_new_items` and `remove_after_grab` do nothing for a Radarr source.
Radarr's wanted movies are work, like Seerr's approved requests, and Radarr
decides when a movie stops being wanted. Keep the source's `name` stable: it
identifies the saved queue, while the URL and key can change freely.

## Sonarr behavior

Sonarr works the way Radarr does. Sonarr keeps the list and owns the library.
zurg does the searching and the downloading. Sonarr never searches and never
grabs. zurg reads the episodes Sonarr is missing and picks a release from its
own indexers. It checks the release with the news servers (TorBox's fetch on a
`torbox_nzb` account) or the debrid account that holds it, and puts each episode's video in the series' season folder inside `__magic__`. Then it asks
Sonarr to rescan that one series. Nothing is copied.

### Setting up Sonarr

1. **Root folder inside `__magic__`, one level down.** For example
   `/mnt/zurg/__magic__/tv` (`/Volumes/Zurg/__magic__/tv` on macOS,
   `Z:\__magic__\tv` on Windows). A series whose folder is anywhere else is
   skipped with one warning in zurg's log.
   On Windows Sonarr has to run in zurg's logon session, as Radarr does.
2. **Search on add off.** Add series however you like. Leave **Start search
   for missing episodes** off, since zurg does the searching.
3. **No indexers and no download client are needed.** If Sonarr has them it
   can grab alongside zurg, so turn off automatic search on its indexers for
   the series zurg looks after.
4. **`library_path` is where Sonarr sees `__magic__`.** It works exactly as
   it does for Radarr, including the check that Sonarr reaches zurg's
   download folder and its root folders through one volume. Leave it out
   when Sonarr sees the mount where zurg mounts it.

### What zurg asks Sonarr for

Every poll reads Sonarr's missing episodes. Those are monitored episodes of a
monitored series that have aired and have no file. zurg groups them by season
and works on each season as one piece of work.

- **A whole season that has finished airing may come as a pack.** When every
  episode of a season is missing and none is still to air, a season pack is
  tried first. Otherwise the season's missing episodes are taken one by one
  from the season's search results. A season with some of its files already
  never takes a pack. That would put a second copy of those episodes in the
  folder.
- **A new episode is new work.** When next week's episode airs, the season is
  listed again with that episode. zurg does not search again for the
  episodes it already has.
- **A new episode is searched for again within minutes.** Its release is
  usually posted within the hour after it airs, so a search right at air time
  often finds nothing. For six hours after an episode airs, zurg tries again
  every two minutes, and after that every ten until two days after it aired. After that it backs
  off as for anything else (see [persistence and recovery](#persistence-and-recovery)).
  On a debrid account the release also has to be cached there already,
  because zurg adds only what the account holds.
- **A deleted episode is wanted again.** When Sonarr lists an episode zurg
  already acquired, zurg looks in the season folder. If no video for that
  episode is there any more, it is searched for again. If one is, Sonarr has
  not rescanned yet and nothing is searched.
- **Upgrades are per file.** An episode file below its quality profile's
  cutoff is an upgrade, while the profile allows upgrades. Below the cutoff
  means below the cutoff quality or below the cutoff custom format score.
  Sonarr's own Cutoff Unmet list only counts the quality. On Sonarr 4.0.20 a
  file at the cutoff quality that scores 0 of a cutoff score of 40 is not on
  it. zurg counts both, as Sonarr's own upgrade rule does. A file holding two
  episodes is one upgrade for both.
- **A daily show's episodes are found by the day they aired.** Its releases
  are named by the day (`The.Daily.Show.2026.11.03.Min.Jin.Lee...`), and the
  indexers do not find them by episode number, so each missing episode is
  also asked for as a text search of the series title and the day,
  `The Daily Show 2026.11.03`. Sonarr's parser turns the day back into the
  episode (S31E124), as it does for a title numbered by season.
- **An anime's episodes are found by the number the show counts them at.**
  Fansub releases are numbered from the show's first episode
  (`[SubsPlease] Jujutsu Kaisen - 30` is the second season's sixth), so each
  missing episode is also asked for as a text search of the series title and
  that number, `JUJUTSU KAISEN 30`, and a batch spanning the season's numbers
  (`(25-47)`) is the season's pack. Sonarr's parser maps the number to the
  episode, with its scene names for the season (`Jujutsu Kaisen 2nd Season`,
  `Jujutsu Kaisen S2`), so a title numbered either way is judged as the
  episode it is. A release Sonarr matches to no series, such as one named
  by a scene name it does not know, is refused like any other.
- **Specials are season 0.** Sonarr's monitored specials are listed like any
  season, asked for as season `00` (an indexer asked for season `0` answers
  another season), and only a release naming `S00Exx` can match: a special
  named by its title alone parses to nothing, in Sonarr too. They are placed
  in the folder Sonarr's **Specials Folder Format** names.

Each candidate release is put to Sonarr's own parser (`/api/v3/parse`) and
judged by the series' quality profile. What zurg accepts is what Sonarr would
have accepted.

- **It must be this series and this season.** Sonarr has to match the title
  to the same series. A title Sonarr matches to nothing is refused, unless the series is not on scene numbering and Sonarr's own series lookup finds this series first by the name in the title (a foreign-language title, for example).
- **A pack must be the whole season.** A partial pack is refused. A pack
  spelled as a range, such as `Season 1 E01-E07`, counts when the range is the
  whole season. A pack of several seasons counts for each season it names
  (see [Packs of several seasons](#packs-of-several-seasons)). Sonarr reads
  `S01-S05` as season 1 alone and never says where it ends, so zurg reads the
  range from the title. Sonarr must still match it to the series and call it
  a full, multi-season pack. Its size is judged against the runtime of every
  season it names.
- **An episode must be that one episode alone.** A release holding two
  episodes is refused for a single episode.
- **The profile applies as it does for Radarr.** The quality must be allowed.
  The custom format score must reach the profile's minimum. The size must fit
  the quality's limits in **Settings > Quality** for the runtime of the
  episodes the release holds. An upgrade must beat the current file by
  Sonarr's rules. Sonarr's profiles have no language setting, so a language
  counts only through a custom format's score, as it does in Sonarr.

Which allowed release comes first is decided differently from Radarr. A
season pack is tried before the loose episodes because it is one grab where
they are several. Among the releases Sonarr allows zurg takes the one its
`quality` setting ranks first. With `best` that is the highest resolution and
then the largest, a pack by what it holds per episode. So a finished season with a 1080p pack is filled from that
pack even when the same search holds every episode in 2160p. The upgrade pass
then replaces it episode by episode. A pack holding more than `max_size_gb` an
episode, or more than a `max_season_size_gb` you wrote a season, is never a
candidate. `best_first: true` changes both. See
[Taking the profile's best first](#taking-the-profiles-best-first).

A title naming a resolution the profile has no allowed quality for is refused
without asking Sonarr. zurg makes at most eight calls to one Sonarr at once.
If Sonarr cannot be reached nothing is decided. The season waits for the next
poll and no release is set aside.

### Placing the files

Once a release has been checked, each episode's video goes in
the season folder. That is the folder the season's existing files are in. For
a season with no files yet it is the folder Sonarr's **Season Folder Format**
names, such as `Season 1`. A series set not to use season folders gets its
files in the series folder.

- **Each episode gets its own video.** The video is found by the episode
  number in its name, inside the release's archives too. A pack places every
  episode it was taken for. Samples and `.nfo` files stay in
  `__magic__/__all__`, and a sample is never placed as the episode.
- **A pack missing an episode is refused before anything moves.** It is set
  aside like a dead post, and the next pack or the loose episodes are tried.
- **A loose episode whose file names nothing gets the release's largest
  video.** Obfuscated posts often look like this.
- **An anime's or a daily show's video is placed under the series and the
  episode.** A rescan reads a file by its name alone and knows nothing of
  scene numbering: `[Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv` in the
  series folder was imported as S01E08, where Sonarr's parser reads the same
  title as S02E08. So the video is placed as
  `JUJUTSU KAISEN - S02E08 - [Erai-raws] Jujutsu Kaisen 2nd Season - 08.mkv`,
  which imports right, with its own name kept after the episode so Sonarr
  still reads its quality and group. A standard series' and a special's
  videos keep their names, which already say the episode.
- **An upgrade replaces only its own episode.** The old video of that episode
  is hidden from the season folder once the new one is in. The other
  episodes in the folder are left alone. Hidden means tombstoned, as it does
  for Radarr.
- **Sonarr rescans afterwards.** zurg tells the mount which folders changed
  and asks Sonarr to rescan the series.
- **One missing episode does not hold the rest back.** When an episode has no
  release zurg can take yet, the episodes it did find are still checked and
  placed. Sonarr is asked to rescan for them straight away. The missing one is
  looked for again on the usual retry schedule.

A Sonarr source needs `__magic__` (`magic.enabled`). Without it the source does
not start and says so in the log and on the acquisition page.

**Activity** in Sonarr stays empty, as it does in Radarr. The episodes simply
have files after the rescan zurg asks for. `only_new_items` and
`remove_after_grab` do nothing for a Sonarr source.

## Packs of several seasons

A season can be taken from a pack that holds several, such as
`Game.of.Thrones.S01-08.BDRip.1080p` or `Breaking Bad Season 1-5`. Indexers
file such a pack under every season it covers. On DMM's feed, 72 of the 691
results for Breaking Bad season 3 were packs of several seasons. For some
seasons one of them is the only copy an account holds.

- **The title says which seasons.** `S01-S05`, `S01-05`, `[S01-08]`, `S1-9`,
  `Seasons 1-8`, `Season 1 to 5`, `Season 1 · 2 · 3`, `Stagioni 01-05` and
  `Temporadas 1-4` are all read. A title with no season numbers, such as
  `Complete Series`, is not taken. Neither is one that names a single season
  only as a word, such as `Season 3 Complete`. Those were never read as packs.
- **Only that season is placed.** A pack taken for season 4 puts season 4's
  episodes in the season folder. The other seasons' files stay where the
  library lists them. A pack whose files do not hold every episode of the
  season is refused before anything moves, whatever its title claims.
- **Size is judged per episode.** A pack's size is divided by the seasons it
  names and then by the season's episodes, and held to `max_size_gb`, as the
  same encode posted episode by episode would be. A 346 GB pack of eight
  ten-episode seasons is 4.3 GB an episode. I Love Lucy's 31-episode season 2
  remux is 106 GiB, 3.4 GiB an episode, and fits under a written 40. Where
  the source did not list the season's episodes, packs are held to no
  per-episode ceiling. A `max_season_size_gb` you write caps each season the
  pack names on top; by default there is none.
- **Quality still comes first.** Packs rank like any other release:
  resolution, then what they hold per episode, as DMM's season page ranks
  them. A 2160p pack of one season is taken before a 1080p pack of eight.
  Within one resolution, a season's own remux comes before a pack of eight
  seasons that is bigger in total but smaller per episode.
- **The show's other seasons take the same pack.** Once one season has taken
  a pack of several seasons, the show's other seasons try that pack first,
  ahead of every pack of the same resolution their own search found. It is
  already on the account, so it costs nothing. While a show's seasons are
  choosing among packs of several seasons, they choose one at a time, so
  seasons asked for together (a Sonarr series, all its seasons on one poll)
  do not each settle on a different copy of the show. Once one of them has
  chosen without such a pack, because none was on the account or the profile
  allowed none, the rest choose at once. A season asked for an hour later
  searches afresh.

## Watching it work

The dashboard's **Acquisition** link opens `/acquisition/` on zurg's own port.
Each source gets a line with how many of its titles are done, running,
waiting, set aside and queued, beside the number of titles zurg works on at
once, the calls it makes to one indexer at once and the news connections its
`nzb` accounts are allowed. Below that each source has a table with a row per
title. A row shows the state, what a running title is doing right now (the
search, how many results have been judged and allowed so far, the candidate
being inspected, the check against the news servers, the placement), its attempts, the release chosen with the quality and score
the source gave it, where it was placed, and when a waiting title is tried
next. A title none of whose releases is left to try says why, with the
source's refusals counted by rule: `14 refused by the source's own rules
(title mismatch 7, quality 5, size 2)`. Releases refused for their resolution
without asking the source count under quality. The page refreshes itself every
five seconds. The same snapshot is at `/acquisition/status.json`, where that
reason is the title's `detail`. When no source is enabled, or acquisition is
configured but paused, the page says so and why.

Each movie a release is chosen for gets one line in the log, for measuring
where the time goes:

```
Acquisition: chose <release> for <title>: results=143 local_refusals=97 radarr_refusals=1 inspected=2 radarr_calls=3 in 4.2s
```

`results` is what the search returned, `local_refusals` the results refused
without asking the source, `radarr_refusals` those the source's own rules
refused, `inspected` the NZBs read, `radarr_calls` the questions put to the
source (the NZBs read plus the refusals on the way to them, when the source is
Radarr), and the time runs from the start of the search. Releases refused
without asking are logged one by one at debug level only.

## Checking an \*arr that only uses zurg as its download client

A Sonarr or Radarr pointed at zurg's [SABnzbd](sonarr-radarr.md) or
[qBittorrent](sonarr-radarr-torrents.md) endpoint does its own searching, and does not
need a source here. zurg still wants its API key, because three of its settings
decide whether every import is a free rename or a whole release downloaded
from the debrid account and written to zurg's disk: Remove Completed on a
qBittorrent client, the download folder and the root folders on one volume,
and root folders inside `__magic__`. With the key, zurg turns Remove Completed
on by itself (see [qbittorrent.md](sonarr-radarr-torrents.md#what-to-put-in-each-field))
and warns about the other two. See
[One volume for the download folder and the root folders](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

The easiest way to give zurg the key is the banner on the main dashboard,
described below. Or add it as a source that is switched off:

```yaml
acquisition:
  sources:
    - name: sonarr
      type: sonarr
      enabled: false
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
```

A Radarr or Sonarr source with `enabled: false` acquires nothing. zurg never
reads its wanted list and never searches for it. With its `url` and `api_key`
set, and one of the two endpoints on, zurg only reads the \*arr's root folders,
remote path mappings and download clients, at start, every ten minutes and as
soon as the \*arr first calls one of the endpoints. It turns Remove Completed
on for the \*arr's zurg qBittorrent client when it is off, the one change zurg
makes, and reports a layout that makes imports copies. Every source with a URL
and an API key, enabled or not, is checked and corrected the same way. It is
listed on the acquisition page under **Checked, never searched for**, with
what zurg changed, the findings go to the log, and `zurg doctor` shows them as
`imports (<name>)`. `library_path` is not judged for such a source, since
nothing is placed for it. A source added to config.yml by hand is read at
start, so restart zurg after adding one that way.

zurg also notices a Sonarr or Radarr it cannot check. Both send their name in
every request to the endpoints (`Sonarr/4.0.20.3014 (alpine 3.24.1)`), so zurg
records which ones call it and from which address. When one calls and no
source of its kind has a URL and an API key, zurg logs one warning, `zurg
doctor` reports it on its `*arr settings` line, and the main dashboard shows a
banner with a form for its URL and API key. The URL is filled in with a guess:
the address the \*arr calls from, on its default port (8989 for Sonarr, 7878
for Radarr). That address is often a container's own, which zurg may or may
not reach, so change it to whatever URL reaches the \*arr from where zurg
runs. The API key is in the \*arr under Settings, General, Security. zurg
first asks the \*arr for its status with that key, and saves nothing unless it
answers as the app it was named as. It then adds the source above to
config.yml with `enabled: false`, keeping everything else in the file as it
was, and checks it straight away, with no restart. The form shows what zurg
found and changed. The key is written to config.yml and sent to the \*arr, and
nowhere else.

The banner matches by kind, not by address: an \*arr calls zurg from inside
its container, on an address that has nothing to do with the URL zurg reaches
it on, so one Sonarr source with a key silences the banner for every Sonarr.

## Finding duplicate releases

An upgrade leaves the release it replaced in your library. With
`magic.allow_delete` off, Radarr's or Sonarr's delete of the old file only hides
it in `__magic__`, so the old release stays in `__all__` and on its account.
Grabs from more than one indexer, or a season pack beside loose episodes, leave
several releases of the same thing too. **Manage > Duplicates**
(`/manage/duplicates/`) lists them, says which one Radarr or Sonarr is using,
and lets you delete the others. It never deletes anything by itself.

**Which release is in use is read from paths, not names.** Every file Radarr and
Sonarr hold is named by a path under `__magic__`, and zurg knows which release
each path comes from, because the move that put the file there wrote it down.
The view reads every file each \*arr has imported, monitored or not, at its
cutoff or not, and traces each one to its release. A Sonarr file is traced
episode by episode, so a season pack Sonarr takes three episodes from shows
as in use for those three.

**Which releases might be copies is a guess, and says so.** Releases are
grouped with a movie, or with a season, when:

- an \*arr file is in them,
- the \*arr's history says it imported from them, or deleted a file that came
  from them (an upgrade, by hand, or missing from disk),
- zurg identified them as the movie's or the series' IMDb id, or
- their name reads as the title and year (a year off by one, or Radarr's second
  year for the movie, still counts) or as the series and season.

Each release lists which of these put it in the group. A season is only a
group where releases hold the same episode: sixty single-episode releases of
one season are sixty different episodes. A season group lists the episodes more
than one release holds, which release holds each, which one Sonarr's file is
in, and how many episodes each release holds that nothing else in the group
does. No release is picked as the winner. Releases no Radarr or Sonarr item
matches are under **Name matches only**, grouped by their names and IMDb ids.

**Each release is In use, No reference found or Unknown.**

| State | Meaning |
|---|---|
| In use | A file Radarr or Sonarr holds right now is in this release. It cannot be selected. |
| No reference found | Every configured Radarr and Sonarr was read in full, and none of their files is in this release. Plex, Jellyfin and other clients reading the mount are not visible here, so this is not proof nothing plays it. |
| Unknown | zurg cannot tell. Every release is Unknown while an \*arr cannot be read, while the library is still loading, or with `__magic__` off. A release is also Unknown when an \*arr file for the same movie or episode cannot be traced to any release, or when the \*arr's history shows a file from this release went missing from disk and the movie or episode has had no file since. |

**Quality is shown in the profile's terms.** For a release the \*arr uses, it is
the \*arr's own grade of the file. For one it imported before, it is the grade
it gave then. Otherwise it is read from the release name and says so. Each is
placed in the item's quality profile, for example "rank 15 of 17 in 4K or best
available (cutoff at 17)".

**Deleting re-reads first.** Select releases and choose **Check again and
delete**. zurg reads every \*arr's current files again, and only then offers
the delete. A release that has come into use since the page loaded is left out,
and an Unknown release is only deleted if you tick it again in that dialog. The
delete itself is the manage page's bulk delete, which removes every copy of the
release from every account that holds it.

**When it reads.** Opening the page the first time reads every Radarr and Sonarr
under `acquisition.sources`, including the import and deletion history. Reading
a large library's history can take a minute. After that the page shows what was
last read and when, until you choose **Read Radarr and Sonarr again**. A source
with `enabled: false` is still read: switching acquisition off does not change
what that \*arr holds. The page shows each source's counts: files read, traced to
a release, on a path outside its `library_path`, and inside `__magic__` but
leading to nothing. If not one of a source's files traces to a release, check
its `library_path`.

The same report is at `/manage/duplicates/report.json`, and
`POST /manage/duplicates/check` with `{"hashes": [...]}` re-reads the \*arrs and
answers each release's state.

## Newznab and Torznab

An indexer entry says which it is with `type`. Absent means `newznab`, which is
what every entry written before this existed meant. The query is identical for
both; the answer is not. A Newznab result is an NZB, fetched and written to
`nzbs/` for the Usenet backend. A Torznab result is an info hash, handed to a
debrid account. A Torznab result carrying no magnet or `infohash` attribute is
skipped: zurg never downloads a `.torrent`, so a result it can only reach that
way is not one it can act on.

**A torrent is only ever added to an account that already holds it.** Every
account that takes adds is offered the hash, except that a Real-Debrid account
is skipped for a release name it refuses outright, because the caches are independent
and one account having purged a release says nothing about the next. The first
that already has it takes it. A miss everywhere is an ordinary failed
candidate, so the walk moves down the ranking to the next release, which may be
another torrent or an NZB.

On TorBox and Debrid-Link a miss adds nothing, and on AllDebrid and Offcloud it
is deleted at once. Real-Debrid and Premiumize get the torrent added and watched
for up to 20 seconds.
Cached content is ready within a second or two. Anything still downloading
after that is removed again. So no download is ever left running on the account. A miss is not quite
free though. It can still count against the account's limit on adds. On TorBox
it uses one of the 60 uncached adds allowed per hour.

The account marked `watchlist: true` is offered the torrent first. The rest
follow in the order of your `providers:` list. An account marked
`add_torrents: false` is never offered one.

`prefer` decides which kind is reached for first when both could satisfy a
target at the same resolution. The resolution comes first: a 2160p torrent an
account already holds is taken before a 1080p NZB, whatever `prefer` says.
`usenet` is the default, because a Usenet grab costs a download while a
torrent spends one of the account's add slots. `torrents` reverses it, and
`best` drops the distinction and takes whatever the ranking puts first, the
larger release within a resolution.

A movie tries up to three torrents per attempt. Each one costs an add. Up to
24 of its NZBs are inspected on their own, as
[choosing a movie's release](#choosing-a-movies-release) describes. With
`usenet` a resolution's NZBs are tried before its torrents. With `torrents`
its torrents come first. With `best` each torrent waits its turn in the
ranking. A resolution's NZBs are tried together at the place of its best one.
With a Radarr source the NZBs of every resolution are tried together at the
place of the best one, cheapest first, as that section describes. A season pack tries three releases per
attempt of either kind. So does each loose episode.

The verification a grab waits on differs with the source. A Usenet release is
put to the news servers, which is the only way to know whether the post is
still there. A `torbox_nzb` account has no news servers to check against; a
grab there is checked by whether TorBox fetched it. A torrent was added only because the account said it already held
the content, so what is left to establish is that the release reached the
library with files in it; that is what the check asks, and a release the
account lists empty is set aside like a dead post.

An install with no NZB account (`nzb` or `torbox_nzb`) can still run
acquisition from Torznab indexers alone. Its Newznab indexers are not searched
there, because nothing on that install can play an NZB. The log says so once for each of them. An
install with no account that takes torrents does not search its Torznab
indexers, the same way. Either way, a release of a kind the install has
nowhere to put is never a candidate, so it uses up none of the releases an
attempt tries, and a source such as Radarr is never asked about it.

### Indexer limits and refused keys

**zurg keeps to DMM's limit instead of running into it.** DMM allows a
sponsor's key 20 searches a minute across all of its torrent feeds, so zurg
sends DMM at most one search every three seconds. A search past that waits its
turn, and waiting is not a failed search. A search whose turn would come after
its title's attempt has to end, or more than two minutes away, is not made: the
title goes on with what the other indexers found.

**An indexer that answers 429 or 503 is left alone for the time it asks.**
Every search, NZB download and capabilities check waits out its `Retry-After`,
up to two minutes, including requests already waiting their turn. An indexer
that asks for longer is not asked until then.

**Several zurgs on one DMM key share its 20 searches.** Each one keeps to the
whole budget, so two or three on one key still run into DMM's limit, and each
refusal pauses that zurg's DMM searches for a minute. A title can then wait
longer for its search and its grab.

**A refused key is left alone for an hour.** An indexer that answers error 100
(wrong key) or 101 (account suspended, which is what DMM answers a lapsed
sponsorship) is not asked again for an hour, for searches or NZB downloads. The
log says so once, for example `DMM torrents refused the API key: check
dmm_api_key`, and the acquisition page lists it under **Indexers not asked
now**. A key you change in `config.yml` is asked at once. Any other error
answers that one search only.

## Choosing a movie's release

A movie's Usenet candidates are tried in order of what they cost to confirm,
not only of how good they are. A post holding one named video costs zurg two
article reads and is usually complete; a forty-volume archive set costs a
sizing pass and a read at both ends of every volume, and about two thirds of
the multi-volume remux sets on the indexers are gone. The indexer's own
`files` count predicts the shape, so candidates are ordered by it: ten files or
fewer, then up to thirty, then more, then unknown, and by the count within
each band. Among posts of equal cost, when a source such as Radarr judges
releases by a profile of its own, a title naming WEB-DL or WEBRip comes first,
then Blu-ray, then the rest, and the larger post first within each. The
source's own ranking is not used here, because it is only known by asking the
source, and zurg asks about a release only when it is about to inspect it.
Without a source, the quality ranking and then size decide. Where no source
judges the candidates, the resolution the `quality` setting asks for comes
ahead of cost, so a watchlist set to `best` still gets the best resolution on
offer, cheapest post first within it. Results titled after one part of a split
post (`[1/9] "Movie.part1.rar"`) are never candidates, and of two posts under
one name only the one with fewer files is kept, because the library can hold
only one of them.

Up to 24 candidates are then inspected: each NZB is fetched and read with
zurg's own parser. A post with at most two content files, one of them a named
`.mkv`, `.mp4`, `.m4v`, `.avi`, `.mov` or `.ts` video of at least 500 MB, is a
direct post; PAR2 volumes and sidecars such as `.nfo`, `.sfv`, `.srr`, `.nzb`,
images, `.txt`, `.url` and `.exe` do not count as content. The first direct
post is saved at once. Archive posts are held back until the direct ones in
view run out, then tried with the fewest volumes first, through a gate that
lets no more than six archive releases wait on the news servers at once. A post
holding nothing but repair data and sidecars is never saved. The NZBs inspected
are remembered in memory, so when a saved release is found dead and the title
is tried again, the next candidate is reached without fetching the earlier
ones a second time. Searches and NZB downloads share one limit of requests in
flight per indexer, and an indexer answering `429` or `503` is asked again
after a pause, its `Retry-After` honoured. The dashboard shows each step: the
search, which candidate is being inspected, and what was saved. Series use the
earlier walk: the three best-ranked releases that are not set aside. When the
source judges releases, as Sonarr does, each one is put to it first, and a
release it refuses costs none of the three. `best_first` changes the order of
both walks as the next section describes.

## Taking the profile's best first

```yaml
acquisition:
  best_first: true
```

Off by default. Turned on it makes a Radarr or Sonarr source's first grab
follow the quality profile's order of preference instead of what a release
costs to check. The Plex watchlist and Seerr have no profile and are not
affected. The acquisition page says when it is on.

- **The profile's best resolution goes first.** Each release is placed by the
  resolution its title names. Its place is the best quality the profile allows
  in that resolution. zurg reads this from the profile it already holds and
  asks Radarr and Sonarr nothing more. WEB-DL and Blu-ray and remux of one
  resolution share a place. Within a place a movie still takes the release
  that is cheapest to check. A series takes the one `quality` ranks first. A
  title that names no resolution goes last.
- **The cutoff counts as the top.** While the profile allows upgrades every
  quality at or above the cutoff counts the same as the cutoff. The upgrade
  pass would never replace any of them. A profile that upgrades until WEB 1080p
  gains nothing from best first even if it also allows 2160p. A profile that
  does not allow upgrades keeps its whole order. Its first file is the one it
  keeps.
- **It falls back down the profile.** A release whose NZB cannot be fetched or
  read is passed over. One the news servers turn down is set aside as before.
  The next release in the profile's order is tried. One attempt still reads no
  more than 24 NZBs in all whatever their place.
- **It comes before the Usenet or torrent preference.** A torrent that an
  account already holds is taken before an NZB the profile places lower.
  `prefer` still decides between an NZB and a torrent of the same place.
- **A season pack has to be as good as the loose episodes.** A pack ranked
  below a loose episode from the same search is passed over. The episodes are
  then taken one by one. Sonarr makes the same choice. Only that one search is
  compared. An episode is not searched for again on its own in case a better
  release of it exists.

It has a cost. The top of a 2160p profile is mostly remux and Blu-ray sets of
forty volumes or more rather than single video files. Such a set takes longer
to check. It is more often gone from the news servers. It also waits for a
place at the archive gate. So the first file usually arrives later. A title
whose best releases are all gone has each of them grabbed and checked and set
aside before zurg moves down the profile. A season taken as loose episodes is
several grabs where a pack would have been one. What it saves is the second
grab. A first file at the cutoff is never upgraded.

## What acquiring does to the source's own list

A Plex watchlist is a list somebody curated, and it is the only record that
they wanted a title — Plex keeps no history of a removed entry. Two settings
decide what zurg is allowed to do with it. Both apply to `plex_watchlist`
sources; Seerr and Radarr sources own no list zurg writes to, so both are
inert there.

`remove_after_grab` (default `true`) takes an acquired title off the watchlist
once the release behind it has been checked. That is what the feature has
always done: the watchlist is read as a queue of things to get, and a title
zurg has got is done with. Set it to `false` and the watchlist stays a
watchlist — a durable list to browse, which zurg satisfies in the background
without editing. Leaving a title in place costs nothing to re-check: the
receipt already covers it, so no indexer is asked about it again.

A title zurg got nothing for stays on the watchlist whatever this says. When
every release that settles it was already in the library, your own copy or
one another request brought in, nothing was fetched or added, and removing it
would only edit your list. Those releases are still checked, and the title
still counts as done, so it is not searched for again while it stays listed.
Removed and added again, it stays again. A show zurg fetched any season or
episode of is one it got, and leaves as before.

`only_new_items` (default `true`) adopts whatever the list already holds the
first time a source runs, and acts only on what is added afterwards. Enabling
the feature should start watching a list, not spend an evening working through
everything on it. Set it to `false` to treat the existing list as a backlog.

It applies **once, at a source's first run**. A source that already has a queue
has been running, and that queue — not this switch — records what it has and
has not done, so turning it on later never drops a backlog already in flight.
An adopted title stays adopted for as long as it stays listed; removing it and
adding it again is an ordinary new request.

## Verifying a grab

A saved NZB is not a release. The indexer answering, the answer parsing as an
NZB and the file reaching `nzbs/` are facts about the indexer, not about the
post. So each acquired NZB is put to the configured news accounts before the
engine acknowledges the request. The first sixteen articles and the last of
every content file are asked about with `STAT`, and the first article of each
file, plus a few more of a release of few files, is fetched whole (at most
sixty-four), because a news server can answer `STAT` for an article whose
content it has taken down. An article `STAT` refuses is fetched whole too
before it counts as gone, because a news server can also refuse `STAT` for an
article it still serves (NewsDemon did on 2026-10-21); at most sixteen such
articles a release. It is the same walk `/api?mode=addfile` makes for
Sonarr and Radarr. Three answers, and keeping them apart is the whole point:

- **Articles gone.** The grab does not count. The receipt is reopened, so the
  target is wanted again, and the release is recorded as dead for 30 days so
  the next attempt ranks the next candidate rather than settling on the one
  already in the library. A release on that list is not a candidate: it is not
  fetched, and it does not spend one of the candidates an attempt tries,
  so a run of dead posts at the top of a ranking is walked through instead of
  putting everything under it out of reach. A dead season pack puts its whole
  season back to being wanted; the loose episodes are taken instead. An NZB
  acquisition saved itself is then deleted from the watch directory, so a
  restart does not load and check it again before the library opens. One that
  was already in the watch directory or the library, and one Sonarr or Radarr
  imported from, stays where it is.
- **The accounts could not be asked.** A pool that is down, an account
  throttling, or the ordinary case of a library that has not listed the new NZB
  yet. Nothing was established, so nothing is decided: the request is looked at
  again in twenty seconds, then after 40 and 80 seconds, then every two
  minutes, and the wait costs it no retry attempt. A check that simply ran out
  of time is not this case: it is started again at once with its full time, up
  to three times, before it waits. That time is five minutes, or longer for a
  release with many files on an account with few connections: zurg works it
  out from the two, from the slowest a check has been measured going, and from
  the six checks it runs at once, then doubles it. A 90-volume release on four
  connections gets about 53 minutes, where five minutes used to run out on
  every attempt until the release was set aside unchecked. Twenty checks
  across two hours that establish nothing set the release aside the way a dead
  one is, and the next attempt tries another release. The request is never
  acknowledged on a release nobody could check.
- **The release is there.** The receipt drops what it was holding and the
  acknowledgement goes ahead.

The check waits until zurg has finished learning the release's exact file
sizes, or has given up on them, which is the same point the SABnzbd endpoint
checks at. Learning the sizes reads the first article of every file, and so
does the check, so running both at once only made both slower: on a list of 99
movies, checking each release the moment it was listed put the last file in
Radarr's folder after almost nine minutes. A check still waiting for sizes
when its time runs out is started again at once, like a check that ran out of
time. A release still being sized after 30 minutes is checked anyway. No more
than six releases are checked at the same time, and the rest wait their turn.

The check only reads. It moves no article bodies into the cache and records
no dead articles, so it cannot silence a file that plays. When the sizing pass
has just fetched a file's first article, the check reads that copy instead of
fetching it a second time.

An install with no NZB account (`nzb` or `torbox_nzb`) has nothing to check an
NZB grab with. Acquisition still runs there when a debrid account takes torrents. Each torrent is checked by
whether it reaches the library with files in it, as
[Newznab and Torznab](#newznab-and-torznab) describes. It also has to hold
something to play: a video, audio, or an archive zurg streams from (RAR, 7z,
zip or numbered parts). A torrent holding only a program, a disc image or text
is a fake, which new episodes attract in the first hours after they air. It is
set aside like a dead post and the next release is tried at once. If zurg added
it to the account for this request, it is deleted from the account again. A
torrent the account already held is left where it is. An NZB grab is never
acknowledged without an NZB account, because nothing could check it or play it.
One left waiting from before the last NZB account was removed is set aside like a
dead post, and the next release is tried.

## Persistence and recovery

`data/acquisition.json` stores source/request IDs, attempts, retry deadlines,
in-flight work and receipts for individual acquisitions, including episodes. It
also records, per source, that a first snapshot was adopted, so `only_new_items`
is decided once rather than at every restart.
Matching media targets and editions reuse receipts across sources. Release
filenames also deduplicate against the library and saved NZBs. A receipt also
carries the grabs it is still waiting on a news-server answer about, and the
ledger carries the releases already found dead, so a restart mid-wait neither
acknowledges an unchecked grab nor hands a dead release back to the ranking.
A receipt is not trusted for good: before a title counts as held, zurg checks
that what settled it is still there, the placed video in a Radarr or Sonarr
folder, or for a DMM wanted, Plex watchlist or Seerr title the release itself in
the library. One deleted since is searched for again, also when the title is
still listed and the job finished, and a release deleted from the manage page
is not taken again.

Each saved release is written to disk at once. Attempt counts and retry times are written within a minute, so a crash can lose up to a minute of them but never a grab.
Writes flush a temporary file, replace the ledger and flush the parent directory
where supported. NZBs written before a crash are reused even if the last ledger
write did not finish. Once acquisition is recorded, Plex removal retries do not
acquire the title again.

Failures retry after 5, 10 and 15 minutes, then one hour, then six hours. From
there a title waits half as long as it has been failing, so the waits grow:
about half a day after a day of failures, two days after four, about a week at
most, give or take a quarter, so titles that failed together do not retry
together. An attempt that runs out of its five minutes having found nothing counts
as a failure too. One that found nothing while one of your indexers could not be
asked, because it asked to be left alone until a time no more than a day away (a
`Retry-After`), does not count: the title is tried again after that time, at most
as long again after it, so a queue of titles does not ask the indexer all at once.
An indexer resting ten minutes means a try within twenty. That happens at most
three times in a row, and then the try counts as usual. An indexer that names no
time, such as one answering 410 Gone or refusing its key, is not waited for. A
title that has failed for two weeks, over eight attempts at least, is **parked**: zurg stops asking the indexers about it. It stays on the
acquisition page as parked, with how long it failed and why, and the log says
so once. **Resume** on that page, for one title or for every parked title of a
source, starts it again from the first short retry. A source that stops
listing a title and lists it again has asked for it afresh, so that resumes
it too. A grab the news servers confirm starts a title's two weeks again, so a
season that is still finding episodes is never parked. Neither is an upgrade,
from any source: its better release can come out months later and the title
stays listed, so it keeps its retries at most a week apart instead. Nor is
anything on your DMM wanted list, for the same reason: a film that has not
come out yet, or an old one nobody has posted, stays wanted until it is
fetched or you remove it. Counts and
deadlines survive reboots, including long shutdowns.

A queue that fails forever is expensive in a way the title list does not show.
On one install, thousands of Radarr and Sonarr titles nothing could be found
for, retried every six hours for good, took an indexer from a few hundred
queries a day to tens of thousands, and the indexer suspended the account.
Most were films with no Usenet release and upgrades that every release the
profile allowed had already been refused for. Open Seerr requests remain monitored. Plex items leave
the watchlist only after all planned seasons are acquired *and* checked (an NZB
against the news servers or, on a `torbox_nzb` account, by whether TorBox
fetched it; a torrent by reaching the library with something to play), only
when `remove_after_grab` allows it, and only when zurg
fetched something for them. Its loose-episode fallback remains limited to episodes found
in indexer results.

An unavailable source pauses its own work. A failed state write pauses further
acquisition until saving succeeds. An unreadable or unsupported ledger pauses
acquisition and preserves the file; repair or restore it and restart zurg.
Other zurg services continue running.

The previous `data/plex-watchlist.json` is imported once with history, retries
and attempts waiting only for Plex removal intact. The original file is kept.
Both ledgers are included in normal backups without `--include-caches`. Retain
`data/` and `nzbs/` across container replacements.

## Adding another adapter

Implement `acquisition.Source` in its own package:

1. `ID()` identifies the instance across restarts.
2. `List(ctx)` returns a complete snapshot of `Item` references. Fail the
   snapshot on pagination errors. Persist metadata only, never credentials or
   complete API user objects.
3. `Resolve(ctx, item)` revalidates the item and returns normalized movie,
   season or episode targets. `Gone` cancels unwanted work. `Follow` keeps an
   open request monitored after current targets are acquired.
4. `Complete(ctx, item)` acknowledges a one-shot acquisition. It must tolerate
   repeated calls after a crash. A read-only list can use a no-op. The engine
   calls it only once every grab behind the item has answered, so an adapter
   never has to check a release itself — and must not treat being called as
   evidence of anything beyond that.

A source with a quality profile of its own can also implement
`acquisition.Assessor`, judging each candidate release by its own rules; the
Radarr and Sonarr adapters do, through their own parsers.

Register its configuration type and factory in the acquisition service. The
queue, persistence, retries and executor need no source-specific branch. Trakt,
MDBList and Simkl can fit this contract, but are not implemented yet.
