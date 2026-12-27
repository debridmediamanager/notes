---
label: \_\_magic\_\_
icon: file-directory
order: 70
---

# `__magic__`, a directory you can organise

Every other zurg directory is computed. `movies` applies the movies filter. `__all__` holds everything.
A release folder holds what the account reports. The layout is rebuilt on each refresh.

`__magic__` is the one directory with **stored** paths. A move rewrites one table row. No bytes move and the
debrid account stays unchanged. Arrange it by hand or let Sonarr and Radarr use it.

It holds three kinds of thing. `__magic__/__all__` holds every release nothing has placed yet, and it is the folder the download clients import from; it is computed, so nothing can be created at its top level, and no file's bytes can be written over a name a release folder already holds (a release folder takes sidecars at names it does not use). With a DMM sponsor key, zurg files everything DMM has identified into `__movies__` and `__shows__`, by title ([below](#__movies__-and-__shows__-sorted-by-title)). Everything else at the root of `__magic__` is yours:

```
/mnt/zurg/__magic__
├── __all__     <- what nothing has placed yet, where a grab lands
├── __movies__  <- films zurg filed by title
├── __shows__   <- shows zurg filed by title
├── __anime__   <- anime shows, with magic.anime: true
├── anime
├── movies
└── tv          <- your *arr root folders
```

Paths on this page use the Linux mount, `/mnt/zurg`. On macOS it is `/Volumes/Zurg` and on Windows `Z:\`, so `/mnt/zurg/__magic__/tv` is `/Volumes/Zurg/__magic__/tv` or `Z:\__magic__\tv`.

That separation is the point. The folder a client imports *from* and the folders it imports *into* are siblings, so neither contains the other: a manual import pointed at the download folder does not walk your library tree, and neither Sonarr nor Radarr warns about the arrangement.

It is off by default. Turn it on with:

```yaml
magic:
  enabled: true
```

and restart. The routes are decided at startup, so toggling it from the dashboard needs a restart before the namespace answers.

## What it is for

An \*arr imports by **moving** the file out of the download folder into the library. zurg had nowhere to receive that move, so the \*arr fell back to copying — and a copy from a debrid mount means pulling the entire release down over the network, which is the one thing the mount exists to avoid.

With `__magic__` the import is a rename inside one namespace: a row is written, the file appears where the \*arr put it, and nothing is downloaded. That is what makes [the SABnzbd endpoint](sonarr-radarr.md) worth having — it is a thin layer on top of this, and without it every import would be a full download.

It only works if the \*arr's **root folder is also inside `__magic__`** — `/mnt/zurg/__magic__/tv`, not a directory elsewhere on the machine. A move whose destination is outside the namespace is a move between two filesystems, which is a copy again; zurg refuses it outright with a `403` rather than letting it happen quietly. The one place inside the namespace that is also refused is the top of `__magic__/__all__`, which is the library's own layout rather than anywhere to put things. [sabnzbd.md](sonarr-radarr.md) has the exact settings.

A file placed out of `__all__` stays listed there, and a delete in `__all__` deletes from the account, so zurg refuses to delete a file through `__all__` or any other library folder while a placement here streams from it. Delete it under `__magic__` instead. That is what keeps an \*arr that imports out of `__all__` and then cleans up its download folder there, as one fed by DMM's SABnzbd proxy does, from deleting the release it has just imported.

And the \*arr has to reach the download folder and the root folder **through one mount**. A container given `__magic__/__all__` and `__magic__/tv` as two separate volumes sees two filesystems even though both are zurg's, so the kernel refuses the rename inside the container before zurg hears of it, and the \*arr copies the whole file instead. zurg turns a copy like that back into a placement once it lands and logs `A client copied …`, but the download has already happened. Bind one directory holding zurg's whole mount into the container; see [One volume for the download folder and the root folders](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

zurg's own acquisition places files here too. A Radarr source puts each release it confirms into the movie's folder with the same move an import makes, then asks Radarr to rescan: see [acquisition.md](acquisition.md#placing-the-file).

zurg also places files here on its own, into `__movies__` and `__shows__`: see [below](#__movies__-and-__shows__-sorted-by-title).

Organising the library by hand is the other half, and it works with no \*arr involved.

## With nothing stored, it is `__all__`'s releases as real folders

Open `__magic__/__all__` on a fresh install and you get every release `__all__` holds, as a folder each. The table starts empty and only ever stores **deviations** from that default, so an untouched library stores nothing at all, the root of `__magic__` holds nothing but the mirror, and new releases appear in it the moment they appear anywhere else. Once something places a release, an \*arr's import or zurg's own filing into `__movies__` and `__shows__`, it leaves `__magic__/__all__`: the mirror is what nothing has placed yet.

There is no directory config behind it: no `only_show_the_biggest_file`, no size filters. What the release has is what you see.

The one difference from `__all__` is **what a release folder looks like inside**. Everywhere else zurg flattens a release into a single directory, keyed by filename, with a suffix where two files would collide:

```
__all__/Show.S01/Show.S01E01.mkv
__all__/Show.S01/Gag Reel (Extras).mkv
```

`__magic__/__all__` shows the tree the release actually has:

```
__magic__/__all__/Show.S01/Show.S01E01.mkv
__magic__/__all__/Show.S01/Extras/Gag Reel.mkv
```

That is not cosmetic. Sonarr and Radarr scan a download folder as a folder: a file under an `extras`, `samples`, `featurettes`, `trailers` or `deleted scenes` **subfolder** is skipped, and one at the top level is considered — so the flattened `Gag Reel (Extras).mkv` gets offered for import where the real tree has it passed over. And their import only falls back to the download's own title for parsing when the folder holds a single video, so a movie flattened beside its featurette loses that fallback. Since [the SABnzbd endpoint](sonarr-radarr.md) hands an \*arr a folder under `__magic__/__all__`, this is the surface those rules run against.

Two details of the shape:

- **A single wrapping folder is dropped.** Nearly every release is one folder holding everything, and that folder is what the release is already *called* — the debrid backends derive the name from it. So `/Show.S01/Season 01/ep1.mkv` shows as `Show.S01/Season 01/ep1.mkv`, not `Show.S01/Show.S01/Season 01/ep1.mkv`. Only one level, and only when nothing sits beside it: a release with a file at the top and a folder beside it keeps both.
- **No duplicate-name suffixes.** They exist to keep a flattened listing unambiguous, and a tree has directories to do that.

Everything else about a release folder is unchanged, including an archive: a RAR set is still browsable as a directory, now sitting wherever its volumes sit in the tree, and a release served out of one flattened archive still lists that archive's contents.

`__all__` and the `directories:` filters stay flat. They are what a media server should be pointed at, and nothing about them moves.

## Organising it

Through the mount, with ordinary commands:

+++ Linux
```bash
mkdir -p /mnt/zurg/__magic__/tv/The\ Show/Season\ 01
mv /mnt/zurg/__magic__/__all__/Some.Release.S01E01.1080p/ep1.mkv \
   /mnt/zurg/__magic__/tv/The\ Show/Season\ 01/S01E01.mkv
```
+++ macOS
```bash
mkdir -p /Volumes/Zurg/__magic__/tv/The\ Show/Season\ 01
mv /Volumes/Zurg/__magic__/__all__/Some.Release.S01E01.1080p/ep1.mkv \
   /Volumes/Zurg/__magic__/tv/The\ Show/Season\ 01/S01E01.mkv
```
+++ Windows
```powershell
New-Item -ItemType Directory -Force "Z:\__magic__\tv\The Show\Season 01"
Move-Item -LiteralPath "Z:\__magic__\__all__\Some.Release.S01E01.1080p\ep1.mkv" `
  -Destination "Z:\__magic__\tv\The Show\Season 01\S01E01.mkv"
```
`-LiteralPath` keeps the square brackets many release names carry from being read as a wildcard.
+++

The file now lives at the new path and is gone from the old one. It streams from the same account it always did.

Whole release folders move too, as a single row:

+++ Linux
```bash
mv /mnt/zurg/__magic__/__all__/Some.Movie.2024.2160p /mnt/zurg/__magic__/movies/Some\ Movie\ \(2024\)
```
+++ macOS
```bash
mv /Volumes/Zurg/__magic__/__all__/Some.Movie.2024.2160p /Volumes/Zurg/__magic__/movies/Some\ Movie\ \(2024\)
```
+++ Windows
```powershell
Move-Item -LiteralPath "Z:\__magic__\__all__\Some.Movie.2024.2160p" -Destination "Z:\__magic__\movies\Some Movie (2024)"
```
+++

Directories move with everything under them, as one batch. Moves go both ways: a file can be moved *into* a release folder as well as out of one, and the folder lists it beside the release's own entries — which is what a program that puts something back into the folder it is importing from needs to see. Where a name arrives from two places at once the deliberate one wins: what you moved beats what the release calls that name, which beats a real file in `data/local`, and the loser is left out rather than listed twice.

One shape fails through the built-in mount, and only under the default `union_writable: local`: renaming a directory *you created through the mount*, so `mkdir` and then, later, `mv` of that directory. Under the default order `mkdir` creates the directory on rclone's own local upstream while the rows beneath it make the same directory exist server-side, so rclone renames its local copy, moves the rows one file at a time — zurg answers every one of those correctly — and then fails removing a source it has already renamed away:

```
ERROR : __magic__/tv/Saul: Dir.Rename error: RenameDir rmdir: object not found
```

The rows end up exactly where you asked: zurg serves the new path and 404s the old one. But `mv` exits 1, and the mount is left showing the emptied source directory and not the destination until its listing is re-read. No request for that removal ever reaches zurg, so nothing zurg does can prevent it. Moving files, and moving a whole release folder, work under either order. If you reorganise directories through the mount, set [`union_writable: server`](../reference/config.md#rclone-settings), where the directory exists only in the namespace and the rename is one server-side operation. Measured on rclone 1.71.2.

`rm` hides things — see [Deleting hides, it does not destroy](#deleting-hides-it-does-not-destroy).

## `__movies__` and `__shows__`, sorted by title

Kodi and Plex work out what a file is from its folder and file names, and a release name such as `Succession.S01.MULTi.1080p.BluRay.REMUX.AVC-DEMS` is often more than they can read. Pointed at release names, Kodi recognised 8 of 56 shows in our test. With a DMM sponsor key, zurg files every release DMM has identified into two folders, under names players match straight away:

```
__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.mkv
__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.nfo
__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/tvshow.nfo
__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].mkv
```

The same library filed this way had Kodi and Plex match all 70 films, all 44 shows and all 554 episodes.

### Turning it on

You need a zurg nightly from 2026-10-26 or later, `__magic__` on, and your DMM API key, the one [gatekeeper](https://gatekeeper.debridmediamanager.com/) shows you once you sponsor:

```yaml
magic:
  enabled: true
dmm_api_key: YOUR_DMM_API_KEY
```

Restart zurg. The two folders fill once the library has loaded and DMM has identified it, which on a large library takes a few minutes the first time; after that a new release is filed within a minute of DMM identifying it. Then add a **Movies** library pointed at `/mnt/zurg/__magic__/__movies__` and a **TV** library pointed at `/mnt/zurg/__magic__/__shows__` (`/Volumes/Zurg/__magic__/...` on macOS, `Z:\__magic__\__movies__` and `Z:\__magic__\__shows__` on Windows), and scan. In Kodi, set the TV source's scraper to **The Movie Database**, as it is by default, and keep it updated: the `tvshow.nfo` files need version 1.7 or later of Kodi's TMDb TV scraper.

Point each library at its folder, never at `__magic__` itself: that would scan `__all__` and your other folders too, and find everything twice.

### What it does

- **Film or show is what DMM says it is**, never a folder rule. A film that came inside a show's pack is filed as that film.
- **Every release of a show lands in one folder**, with seasons and episodes numbered the way TMDB numbers them, the order Plex uses by default. Anime numbered by its run is placed in its season: `Detective Conan - 1194` is S01E1194.
- **The TMDB id is in the folder, in every file name and in the `.nfo`**, so each player finds it where it looks: Plex in the folder, Kodi in the `.nfo`, and players that read only file names in the file name.
- **One copy per title.** When two releases are the same episode or film, the better one is filed, by resolution and then size; the other stays in `__all__`.
- **Extras and samples are left in `__all__`**, and so is anything DMM has not identified. A release is filed once DMM identifies it.

### Anime in a folder of its own

Anime shows can go to a third folder, `__anime__`, so Kodi and Plex get an Anime library of their own, the way a second Sonarr for anime gave you one. It needs a zurg nightly from 2026-11-10 or later and one more line:

```yaml
magic:
  enabled: true
  placement: true
  anime: true
dmm_api_key: YOUR_DMM_API_KEY
```

Restart zurg, then add a **TV** library pointed at `/mnt/zurg/__magic__/__anime__` and scan it. What counts as anime is DMM's call, from TMDB: a show TMDB lists as animation, in Japanese and from Japan, all three, or one TMDB tags with its *anime* keyword. Detective Conan, Ace of the Diamond and Cyberpunk: Edgerunners go to `__anime__`; Hazbin Hotel (animation from the US), Alice in Borderland (Japanese, live action) and LINK CLICK (Chinese animation) stay in `__shows__`. Films stay in `__movies__`, anime films included: a Movies library is one type, and so is this folder.

Turning it on moves every anime show out of `__shows__` within a few minutes, which your players see as shows leaving one library and appearing in another:

- **Plex** drops them from the TV library (as missing, or removed outright if it empties trash after scans) and picks them up in the Anime library on its next scan. Watched state comes along: Plex ties it to the show, not to the library, so an episode watched in the TV library shows as watched in the Anime library (measured 2026-11-09).
- **Kodi** ties watched state to the file's path, so export your video library (Settings → Media → Library → Export) before turning this on and import it after the Anime source is scanned.

Turning it off moves them back the same way.

### With the DMM wanted list

Press **Want** on DMM and zurg fetches the title ([DMM wanted list](dmm-wanted.md)). What it fetches is filed here like everything else, so the film or show shows up in Kodi and Plex under its own name, with no Sonarr or Radarr involved. A torrent it grabbed can take up to an hour to be filed; an NZB is filed as soon as DMM identifies it.

### With Sonarr and Radarr

They keep their own libraries. A release Sonarr or Radarr grabbed through zurg is left in `__all__` for them to import, from the moment they grab it, and zurg never files anything they placed. If one of them imports a title zurg already filed, by moving it into its own root folder, it is theirs from then on and zurg leaves it there.

To have Kodi and Plex match their libraries the same way:

- Turn on **Settings → Metadata → Kodi (XBMC) / Emby** in each. They then write an `.nfo` with the title's ids beside every film and show, which zurg keeps for them.
- Put the id in their folder names, under **Settings → Media Management**:

  | | Folder format |
  |---|---|
  | Radarr | `{Movie CleanTitle} ({Release Year}) {tmdb-{TmdbId}}` |
  | Sonarr | `{Series TitleYear} {tvdb-{TvdbId}}` |

### Good to know

- **Deleting in a player hides the file**, as any delete in `__magic__` does. It stays on your debrid account, and zurg does not file it again.
- **Nothing can be moved into `__movies__`, `__shows__` or `__anime__`**: they are zurg's to fill. Moving something out of them, as an \*arr import does, works.
- **When DMM's identification of a release changes**, zurg moves its files to the new name.
- **A file that breaks keeps its place** while zurg repairs it, so your media server does not lose it.
- **Without a DMM sponsor key nothing is filed.** Removing the key, or turning `__magic__` off, leaves what was filed where it is.

## A move survives repair, rename and re-listing

This is the part that matters most, because getting it wrong would quietly empty an organised library.

zurg repairs a broken release by re-adding it to the account. The torrent id changes, the access key changes, the file ids change — so a table keyed on any of those would lose every placement the first time a link rotted. Rows are instead keyed on the release's **content hash** plus the file's **path inside the release**, neither of which repair changes.

The consequences, all deliberate:

- **A repair keeps your layout.** The release comes back under a new id and the files are still where you put them.
- **Renaming a release does not move anything.** A rename, and the suffix zurg adds when two different releases would share a folder name, both change what a release's default folder is called. Placements are unaffected.
- **A file that goes missing is not forgotten.** If a repair changes the file set — Real-Debrid re-packing a rar'ed release is the usual cause — a row whose file no longer exists is *kept but not listed*. If the file comes back, so does its position. Rows in that state show up on the dashboard as **dangling**, where you can drop them.
- **A release you deleted in zurg starts over when you grab it again.** Delete a release from the manage page, with a `DELETE` or through `magic.allow_delete`, and grab it again later: its folder is back in `__magic__/__all__` with every file in it, for your \*arr to import from as a new download, even after the 30 days the trash keeps it. Its old placements went with the delete, so the import is not left pointing at a folder with nothing in it. The manage page and the MCP tools name what is placed from a release or file before they delete it, and ask again if that has changed by the time you confirm. A release that only left the account and came back keeps what you hid, such as the job folder an \*arr removes after an import. To have one of those in `__magic__/__all__` again, search for it on the dashboard's `__magic__` page and press **Unhide** on its release tombstone.

One backend needs more than an exact path match. A Usenet post's filenames are *resolved* rather than given, re-derived on every load and never stored, so a post first read while the news server was unreachable keeps its obfuscated names until a later load recovers the real ones. For those, a row falls back to the file's index inside the NZB, and then to basename-plus-size where exactly one file matches.

## Deleting hides, it does not destroy

`rm` under `__magic__` writes a **tombstone**: the entry disappears from `__magic__`, and stays exactly where it was in `__all__`, in every filter directory, and on the debrid account. Nothing is deleted.

That is not timidity — it is what makes an \*arr safe to point at. On a quality upgrade an \*arr deletes the old file, and on import it deletes the whole job folder. If those deletes removed content, an upgrade would destroy the release; and if a delete merely removed the *row*, the file would reappear at its default location — right back in the folder the \*arr imports from.

If you want a delete to really delete:

```yaml
magic:
  allow_delete: true
```

Then a **file** delete removes the content from the account as well. A release folder and a directory never do, whatever this is set to: the first is what Sonarr deletes after every import.

An entry inside an archive is the episode or movie of most Usenet releases. It has no file of its own. The archive holds everything else in the release too. So deleting one removes the whole release only once nothing under `__magic__` uses any of it. No file of it may still be placed anywhere. Its own folder must be deleted or have nothing left to import. That is the state an upgrade leaves a replaced Usenet episode in. Until this was handled the replaced release stayed in the library and its NZB in `nzbs/` for good.

A plain video is deleted on its own. Its release goes too once nothing under `__magic__` uses any of it. The same two rules decide that. Releases post more than their video. An `.nfo` or subtitles or a poster sits beside it and nobody imports those. Until this was handled they kept the release in the library after its only video was deleted. Its NZB stayed in `nzbs/` and a debrid release stayed on the account. Another episode of the same pack keeps the release while it is placed or still in the release folder. So does a release folder that was moved somewhere. So does an episode that has stopped reading but may still be repaired. Deleting a sidecar where it was posted never removes the release. Deleting the last subtitle Sonarr or Radarr imported beside the video does.

`dav_allow_rename`, and the mount's own ungated delete path, have nothing to do with any of this. Those cover the routes that rename and destroy what the debrid account holds; a write under `__magic__` reaches no account. `mount_read_only: true` still overrides everything, at the kernel.

Undoing a tombstone is a click on the dashboard.

So an upgrade leaves the release it replaced in your library. **Manage > Duplicates** lists those leftovers beside the release the \*arr uses now, and deletes the ones you choose: see [finding duplicate releases](acquisition.md#finding-duplicate-releases).

## Filters and `__all__` are untouched

A release you have moved is still in `movies`, still in `recent`, still in `__all__`, under its original name. `__magic__` is a second view of the same library, not a relocation.

This surprises people, so it is worth saying plainly: **moving something in `__magic__` changes only `__magic__`.** The filter directories are computed from the release, and the release has not changed.

For a media server, point it at **one** of the two. A Plex library that scans both `shows/` and `__magic__/tv` will find every episode twice. The same goes for `__movies__`, `__shows__` and `__anime__`: point a library at one of them, never at `__magic__` itself.

## Sidecars: `.nfo`, posters, subtitles

An \*arr writes metadata next to the video, and Bazarr writes subtitles. Those are real files and zurg has nowhere to put them in a debrid library, so they go to local disk under `data/local/__magic__/`.

Setting Bazarr up, and how its subtitles reach rex, is in [Subtitles with Bazarr](subtitles.md).

If you use zurg's built-in mount, this already happens and needs nothing from you: the mount is a union of `data/local` and zurg's WebDAV, and rclone sends every newly created file to the local half. zurg never even sees the write. This is also why Sonarr's "is this folder writable?" test passes.

If you mount `/dav` yourself — your own rclone, Infuse, a Windows WebDAV drive — zurg accepts the `PUT` and writes into that same tree, so both views agree. Two caps apply:

```yaml
magic:
  sidecar_max_mb: 32       # per file
  sidecar_budget_mb: 2048  # the whole tree
```

Over the first is `413`, over the second `507`. They bound what *zurg* writes. With the default `union_writable: local`, rclone's own local upstream cannot be refused from here, though the tree is re-measured before any refusal, so files it put there count against the budget the next time zurg is asked to write one, apart from any larger than `sidecar_max_mb`, which are left out. `union_writable: server` flips that: the create itself arrives at zurg, so the caps decide writes through the mount too. A video or audio file is the exception to the first cap: one larger than `sidecar_max_mb` is taken and not counted, and a smaller one only has to fit the budget. As for the rest, and anything outside `__magic__` is refused outright.

A sidecar can also go inside a release folder, which is where an \*arr writes the `.nfo` for a file it imported there. zurg writes and renames one at any name the release does not already hold, and refuses one that would take the name of the release's own file. A `DELETE` of a sidecar really deletes it, which is the one place in `__magic__` where a delete is not a tombstone: a tombstone hides an entry the library still holds elsewhere, and a sidecar's bytes live in `data/local` and nowhere else.

## Copies an \*arr made instead of moving

An import that should have been a rename sometimes arrives as a copy. The client reads the whole file through the mount, which downloads it from the debrid account, and writes it under the name it imports to. Under the default `union_writable: local` the mount puts those bytes in `data/local`, so every such import leaves a real file the size of the release on zurg's disk. Three things cause it, and all three are settings in the client:

- **Remove Completed off on a qBittorrent download client.** The client thinks every torrent is still seeding, so it copies each import and keeps the original. Nothing is ever deleted.
- **A manual import set to Hardlink/Copy Files.** The same: a copy, and the original kept.
- **The download folder and the root folder on two volumes** of the client's container. The rename fails inside the container, and the client copies the file and then deletes the original. See [One volume for the download folder and the root folders](sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders).

zurg takes the space back in every case. Once a minute it looks through the whole of `data/local` for files larger than `magic.sidecar_max_mb`. Smaller ones are left as they are. A file that has stopped changing since the last look, and whose length and bytes match a file in the library, is that file copied. zurg compares three 64 KiB samples (the start, the middle and the end) rather than reading the whole file again. Inside `__magic__` the copy becomes the placement the rename would have written: the path streams from the release again, the copy is deleted, and the original leaves `__magic__/__all__` exactly as a move would have taken it. A copy usually goes within two minutes of the client finishing it. A `DELETE` of the original is still watched for as well, which catches the copy a few seconds after it lands.

Each reclaimed copy is one error line in the log, `A client copied …`, naming the file, how much was downloaded to write it, the most likely cause and the fix. zurg reads the cause from what it saw: an original that was deleted points at the volumes, an original still in place whose release a qBittorrent job holds points at Remove Completed, and anything else at a manual import. The main dashboard shows a banner about it for a week after the last copy, and `/magic/` lists every copy since zurg started.

Some files are left where they are, and zurg says so in the log:

- **A copy outside `__magic__`.** Nothing can take its place there, because the library only puts files inside `__magic__`. The library already streams the same file, so the copy can go unless you want it on this disk.
- **A copy of a file you already placed somewhere.** A file has one placement, and adopting the copy would move yours.
- **A file that matches nothing in the library.** zurg never deletes a file it cannot prove is a copy.

The main dashboard lists what was left, largest first, with a button to delete each file or all of them, and `zurg doctor` counts it on its `data/local` line.

Only plain files are compared this way. An entry inside a RAR or 7z archive has no length zurg knows without opening the archive, so a copy of one is caught only by the watch that follows the original's `DELETE`.

## The dashboard

Once the library has loaded, zurg logs one line saying how many rows the table holds and how many of them are dangling, so a library that has lost content does not keep a growing set of rows nothing mentions. `/magic/` on zurg's normal port shows what the table holds: every stored row grouped by release, what each one is and where it came from, the dangling ones in their own section, and the sidecar tree with its size against the budget. It also reports the journal and snapshot sizes, and the size of the whole of `data/local` — the number that says whether something is importing by copying, because under the default `union_writable: local` a client that copies rather than moves puts the bytes there and nothing else would ever show it.

Under `union_writable: server` a copying client's `PUT` arrives at zurg, which takes a video or audio file whatever its size and writes it to the same tree. The same check then turns a copy larger than `sidecar_max_mb` back into a placement. [The qBittorrent guide](sonarr-radarr-torrents.md) has the cause, which is a client-side setting in every case: an \*arr only moves an import when it is free to remove the download afterwards.

From there you can reset a placement (the file goes back to its default location), clear a tombstone (the entry comes back), drop a dangling row, prune all of them at once, and delete a sidecar. Each is confirmed before it runs.

The stored rows list shows the first thousand rows, and on a library an \*arr organises that is a small part of the table, because every import leaves a tombstone behind. To reach one release, search for it: a release name, a path on the mount or a hash lists every row stored about that release with its buttons, however large the table is. The dangling list takes the same search. A release the library no longer holds has no name in the table, only its hash and the paths its rows put things at.

Sidecars **nothing accounts for any more** are listed apart from the rest and counted: an `.nfo` beside a release that has left the library, or inside a placement that has been forgotten. They are still served — a real file is the last thing a path resolves to, and nothing above them is claiming the name — so what has gone is the reason they were put there. zurg never sweeps one. A directory you made for sidecars yourself, through the mount rather than through zurg, reads the same way, because that leaves no row either.

If the SABnzbd endpoint is on, the page also lists its jobs — id, name, category, state, and the folder handed to the \*arr — which is the fastest way to answer "why is Sonarr still showing this as downloading".

## Durability

Every change is appended to `data/magic.journal` and flushed to disk **before** the request is answered, so a move an \*arr believes it made is a move that survives a crash. The journal is folded into a `data/magic.json` snapshot at startup, when it grows past a threshold, and on shutdown. If either file cannot be read at startup, zurg starts without it, says so in the log, and keeps it beside the new one as `magic.json.unread-1` or `magic.journal.unread-1`.

Neither file is a place to change the table. zurg keeps it in memory and writes `magic.json` out from there, so a row deleted from the file by hand while zurg is running is back after the next restart. Use the buttons on the dashboard.

A torn last line from a power cut is dropped and everything before it is kept. A snapshot written by a different schema version is discarded rather than guessed at, and a journal line from one stops the replay there. A snapshot or journal that cannot be read is a warning and an empty table, not a failed start — and a table whose files cannot be *opened* leaves `__magic__` serving read-only, as the mirror of `__all__` it starts as, with every write refused. Writes arriving during shutdown are refused with `503` instead of being acknowledged and lost.

## Status codes

Useful if you drive the namespace over WebDAV directly; the mount handles all of this for you.

| Code | Meaning |
|---|---|
| `201` | MOVE, MKCOL or PUT created something |
| `204` | DELETE, or a PUT that replaced a sidecar |
| `400` | a path this namespace cannot store, or a `Destination` header that is missing or unreadable |
| `403` | a destination outside `__magic__` or inside `__movies__`, `__shows__` or `__anime__`, a path the library answers for, a path running through a file, `__magic__` itself, or a table that is read-only |
| `404` | nothing there (a DELETE of nothing still answers `204`), or a MOVE out of an archive that no longer holds the entry |
| `405` | MKCOL where something already exists, or PUT onto a directory |
| `409` | missing parent, non-empty directory, an occupied destination with `Overwrite: T`, or a MOVE out of an archive that will not open |
| `412` | occupied destination with `Overwrite: F` |
| `413` / `507` | over `sidecar_max_mb` / `sidecar_budget_mb` |
| `503` | shutting down, or a MOVE whose source cannot be served right now — with a `Retry-After` |

`MOVE` refuses any destination outside `__magic__`: the filter directories stay read-only.

A `MOVE` **out of an archive** is also checked against the archive itself before anything is written. An import is a `MOVE`, a `MOVE` that succeeds is a promise nothing re-checks afterwards, and the listing the client walked is no evidence for it: parsed archive contents are memoised, so a release whose bytes have gone keeps listing its episodes. So the volume's health, the release's article damage, and — where those say nothing — the archive itself are all consulted first, exactly as a `HEAD` of the same path consults them, and a healthy release answers out of the same memo its listing already built. A source that will never be readable is a `409`, one that cannot be read at the moment is a `503` with a `Retry-After`, and a name the archive does not hold stays a `404`. Nothing is recorded on a refusal.

## Limits worth knowing

- **`magic.enabled` needs a restart.** The routes are registered at startup.
- **One placement per file.** Moving a file again re-places it; the same file cannot appear at two paths.
- **A file inside a rar set can be placed** like any other — the row remembers the volume and the path inside it, so it survives a re-pack the way a plain file does. Nothing can be created *underneath* a placed file, though: a path that runs through one is refused.
- **`serve_strm_files` is ignored in `__magic__`'s listings.** What the namespace exists for is an \*arr moving the real file out of it, and a `.strm` is not a file anything can import. A client that asks for one by name is still answered.
- **Paths are compared exactly as they arrive.** There is no Unicode normalisation and no case folding, so a client that spells a name one way and asks for it another will not find it.

## See also

- [sabnzbd.md](sonarr-radarr.md) — pointing Sonarr and Radarr at zurg, which is what `__magic__` was built to make possible
- [DMM wanted list](dmm-wanted.md) — press Want on DMM and zurg fetches it into `__movies__`, `__shows__` or `__anime__`
- [usenet.md](usenet.md) — the NZB backend those grabs land in
- [config.md](../reference/config.md#__magic__-a-directory-you-can-organise) — every key in the `magic:` block
