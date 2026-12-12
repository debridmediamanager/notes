# zurg

zurg legt deine Debrid-Accounts und deine Usenet-Bibliothek in einem virtuellen Ordner zusammen. Dein Player liest das Video während der Wiedergabe, sodass ein 60 GB großer Film nicht 60 GB lokalen Speicherplatz braucht.

## Einrichtung {#setup}

[Wähle dein Setup](../guides/choose-your-setup.md), wenn du noch entscheidest, wo du zurg betreiben möchtest. Der [Installationsleitfaden](setup/index.md) erklärt die Installer und was du für jede Plattform brauchst.

- **Auf einem Computer** — [Linux](setup/linux.md), [macOS](setup/macos.md) oder [Windows](setup/windows.md)
- **In einem Container** — [Docker unter Linux](setup/docker.md) oder [Unraid](setup/unraid.md)
- **Auf dem Handy oder Fernseher** — [zurg+rex für Android und Google TV](guides/android.md)

## Anbieter {#providers}

[Füge ein Konto hinzu](providers/index.md) während der Einrichtung, im Dashboard oder in `config.yml`. Wähle deinen Dienst für die Zugangsdaten und Einstellungen.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) oder [Offcloud](providers/offcloud.md)
- **Usenet** — [Dein eigener News-Server](providers/usenet.md) oder [TorBox gehostetes Usenet](providers/torbox-nzb.md)

Zu Kontolimits und mitgelieferten News-Servern findest du mehr unter [TorBox-Limits](providers/torbox-limits.md), [TorBox-News-Server](providers/torbox-news-server.md) und [ElfHosted-News-Server](providers/elfhosted-news-server.md).

## Anleitungen {#guides}

[Alle zurg-Anleitungen durchsuchen](guides/index.md) oder wähle eine Aufgabe.

- **Ansehen** mit [Plex Media Server](guides/plex.md), [rex- und Plex-Apps](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) oder [Stremio](guides/stremio.md).
- **Anfragen automatisieren** mit [Sonarr und Radarr](guides/index.md#automation), [der DMM-Wunschliste](guides/dmm-wanted.md) oder [Seerr](guides/acquisition.md).
- **Dateien organisieren** in [`__magic__`](guides/magic.md) oder [einen Release umbenennen](guides/renaming.md).

## Migration {#migrating}

[Medienserver vergleichen](compare.md) oder [eine Migration zu zurg planen](migrate/index.md). Prüfe vor dem Wechsel, was mit Dateipfaden, Wiedergabeverlauf und eigenen Postern passiert.

## Referenz {#reference}

Die [zurg-Referenz](reference/index.md) behandelt die [Konfiguration](reference/config.md), die [Befehle](reference/cli.md), die [Tags](reference/tags.md), den [MCP-Server](reference/mcp.md), die [ausgehende Identität](reference/outbound-identity.md) und das [Changelog](reference/changelog.md).

| Bibliotheksadresse | Wofür du sie verwendest |
|---|---|
| `/dav/` | WebDAV-Clients und rclone-Mounts |
| `/http/` | Die Bibliothek im Webbrowser durchsuchen |
| `/infuse/` | WebDAV für Infuse |
| `/strm/` | Signierte URLs in `.strm`-Dateien |

## Interna {#internals}

[Die zurg-Interna erkunden](internals/index.md) für Architektur, Leistungsmessungen, Client-Protokolle und Tests.

[zurg herunterladen](https://zurg.debridmediamanager.com/de/download.html) · [Sponsern](https://gatekeeper.debridmediamanager.com/) · [Hilfe erhalten](../guides/remote-help.md)
