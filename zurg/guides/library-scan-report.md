---
label: Jellyfin and Emby scan report
icon: checklist
order: 49
---

# Jellyfin and Emby scan report

When provider traffic rises while nobody is watching, check which libraries can generate thumbnails or detect intros. The report lists each library's paths and settings, followed by the server-wide task schedules. It makes two read-only API requests.

Save the [scan report script](../../assets/tools/library-scan-report.py). Run it from a computer with Python 3.7 or later and enter your media server’s API key at the prompt. This example connects to a server on the same machine.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Use your server's own port and base path if they differ. For a remote server, use its HTTPS address. On Windows with the Python launcher, use `py -3` in place of `python3`.

1. Find the library whose path is on the zurg mount. `Trickplay images`, `Chapter images / preview thumbnails` and `Intro marker detection` can read video in the background. A setting marked `during scans` controls when the corresponding enabled feature runs. A missing line means the server did not report that switch for this library.
2. Check `Server-wide tasks` for the corresponding image, intro or media segment task. The report lists every task the server returns, including plugin tasks. Daily and weekly times use the server clock. Whether it processes your files depends on the library settings and installed providers. A task with `no automatic triggers` can still run manually.
3. In the server dashboard, turn off the library features you do not use or move their scheduled tasks to a quiet time. Run the report again to check the change. See the [Jellyfin scan settings](jellyfin.md#scan-settings-for-a-zurg-mount) for the controls for a zurg mount.

Tested with Jellyfin 12.0.0 and Emby 4.10.0.40.
