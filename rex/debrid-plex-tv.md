---
label: Debrid library in Plex on your TV
icon: device-desktop
order: 94
description: "How to watch your debrid library in the Plex app on your TV without a Plex server holding the files: rex is a media server that owns no files. A source such as zurg tells it what is in your Real-Debrid, TorBox or Usenet library and rex streams each file when you press play. rex is free."
---

# How do I watch my debrid library in Plex on my TV without a Plex server holding the files?

Use **rex**. It is a media server that owns no files. The Plex app on your TV, phone or computer sees rex as one more Plex server with posters, seasons and Continue Watching. A **source** tells rex what is in your library and serves each file. rex streams that file from the source when you press play. Nothing is stored on rex's machine and there is no drive to mount. rex is free for personal use.

For a debrid library the source is usually **zurg**. It reads your Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud or Usenet library and sends it to rex. zurg's nightly that does this comes with a [DMM sponsorship](../guides/sponsorship.md). zurg is one source among others: rex takes [any app that speaks its feed API](any-source.md), and [rex-stremio](stremio.md) fills it from Stremio addons for free.

![zurg registers with rex and sends it the library. Plex apps play through rex, which reads each file from zurg](../assets/rex/how-it-fits.svg)

## What you need

| You need | Why |
|---|---|
| A machine that stays on: Linux, macOS or 64-bit Windows | rex and zurg run there. Your TV only runs the Plex app |
| 1 GB of RAM | rex keeps no media. Its library sits in one database file, `rex.db` |
| A debrid account or a Usenet provider | That is where your movies and shows live |
| A [sponsorship](https://gatekeeper.debridmediamanager.com/) | For zurg's nightly. rex itself costs nothing |
| A fresh free Plex account, made just for rex | rex gets titles and posters from Plex once it is on an account. You share it from there with your own account |
| The Plex app on your TV | rex has been played on Plex for Apple TV. Plex for Android TV, Google TV, Roku and smart TV apps are not tested yet. See [Which Plex apps work?](faq.md#which-plex-apps-work) |

No computer? [rex for Android](android.md) runs rex on an Android TV, Google TV or Fire TV box for free. For sponsors, zurg+rex, a Plex server on your phone, also connects your debrid and Usenet library to rex: see [zurg+rex for Android](../zurg/guides/android.md).

## How to set it up

[rex with zurg](with-zurg.md) takes you through it one step at a time, with what you should see after each step. In short:

1. **Install zurg** and give it your debrid account. [Step 1](with-zurg.md#step-1-install-zurg).
2. **Install rex** on the same machine or another one on your network. [Step 2](with-zurg.md#step-2-install-rex).
3. **Add rex to a fresh Plex account** and share it with your own. [Step 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Point zurg at rex** with one line in zurg's config, `rex_url`. zurg sends rex its library and every change after that. [Step 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Open the Plex app on your TV.** rex is listed beside your other servers with **Movies** and **TV Shows**. [Step 5](with-zurg.md#step-5-watch-something).

Prefer containers on Linux? [Run rex in Docker](with-zurg.md#run-rex-in-docker) does the same.

## What you should see

After step 4, rex's log shows zurg arriving and each title being named:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` means zurg has not read that file's details yet. It sends them a moment later. A large library fills over several hours, and each title shows up as it arrives. Anything you add to your debrid account later, from [DMM](../dmm/index.md) or anywhere else, appears by itself.

## When something is wrong

| What you see | What to do |
|---|---|
| Titles show file names and no posters | rex is not on a Plex account yet. Do [step 3](with-zurg.md#step-3-add-it-to-a-plex-account). Titles already sent are named once the claim lands. |
| rex's log says `held ... no media_info yet` and the library stays empty | zurg is still reading your library. Wait for it to finish. |
| rex's log says `waiting for a claim` | Do [step 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex never logs `SOURCES zurg registered` | zurg has no `rex_url`, it has a typo, or zurg is out of date. See [step 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex is not in the Plex app on your TV | The TV must be on the same home network as rex, and signed in to the account rex is shared with. See [step 5](with-zurg.md#step-5-watch-something). |

[When something is wrong](with-zurg.md#when-something-is-wrong) on the rex with zurg page has the full list. Stuck? Ask in the **rex-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../guides/remote-help.md) says what to include.

## Questions

### Do I still need Plex Media Server?

No. rex takes its place for this library. You can keep Plex Media Server for local files and run both: see [Move from Plex to rex](from-plex.md).

### Do I need rclone or a mounted drive?

No. rex reads every file from zurg over your network. Only Plex Media Server needs zurg's folder mounted.

### Do I need Plex Pass?

No. Playing away from home and converting video work with free accounts. See [Do I need Plex Pass?](faq.md#do-i-need-plex-pass)

### Does it play 4K, HDR and Dolby Vision?

Yes. rex hands the app the file as it is. When the TV can't play it, rex converts it if FFmpeg is set up. See [the FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Does it work with Usenet?

Yes, through zurg. Set up zurg for Usenet with [Stream Usenet in Plex](../zurg/guides/usenet-plex.md) and point it at rex the same way.

### Is it safe for my Plex account?

rex is not made by Plex. Register it on a fresh free Plex account and share it with your own, as step 3 says. See [Is my Plex account at risk?](faq.md#is-my-plex-account-at-risk)
