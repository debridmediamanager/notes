# zurg, Decypharr, NzbDav, AltMount und Warpbox im Vergleich {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## Was passiert, wenn eine Datei nicht mehr abspielt? {#what-happens-when-a-file-stops-playing}

Ein Torrent kann weiterhin in einem Real-Debrid-Konto erscheinen, nachdem seine Datei-Links nicht mehr funktionieren. zurg prüft einen Beispiel-Link, bevor es die Dateien als abspielbar markiert. Der Reparatur-Worker kann eine Veröffentlichung erneut hinzufügen. Wenn die Reparatur aktiviert ist und keines der Konten, die einen Torrent halten, ihn wiederherstellen kann, bietet zurg dessen Hash anderen konfigurierten Konten an und behält eine Kopie, falls eines davon ihn bereits im Cache hat. Ein dauerhafter Fehler gibt außerdem zurgs Plex-Trash-Sweep einen Grund, den fehlenden Bibliothekseintrag zu entfernen, ohne die übliche Karenzzeit abzuwarten. [Real-Debrid-Anleitung](providers/realdebrid.md) · [Reparatur und kontenübergreifende Wiederherstellung](internals/architecture.md#repair) · [Plex-Trash-Sweep](internals/plex-trash-sweep.md)

Ein Real-Debrid-Add kann `451 infringing_file` aus zwei verschiedenen Gründen zurückgeben. zurg prüft den Release-Namen gegen die bekannten Dateinamenregeln des Anbieters. Sein qBittorrent-Endpunkt kann einen passenden Grab sofort ablehnen, damit Sonarr oder Radarr eine andere Veröffentlichung probieren können. Ein Schwall von Adds auf dem Konto kann dieselbe Antwort auch für einen sauberen Namen erzeugen. In diesem Fall wartet zurg, bevor es erneut versucht. [Real-Debrid-Limits](providers/realdebrid.md#limits-worth-knowing)

| Server | Wofür er passt |
|---|---|
| zurg nightly | Dateien aus Debrid-Konten und Usenet zusammen mounten. Den qBittorrent-kompatiblen Endpunkt für Torrent-Grabs und den SABnzbd-kompatiblen Endpunkt für NZBs nutzen. [Anbieter-Anleitungen](index.md#providers) |
| Decypharr | Debrid und Usenet in einem Gateway mit qBittorrent- und SABnzbd-APIs für die Arrs verwalten. Sein Mount hat getrennte Verzeichnisse für Torrent- und NZB-Jobs. [Decypharr](https://github.com/sirrobot01/decypharr) · [Mount-Layout](migrate/decypharr.md) |
| NzbDav | NZBs über WebDAV durchsuchen und sie über eine SABnzbd-kompatible API einreichen. Seine Health-Checks können den Ersatz von Inhalten auslösen, die von einem News-Provider entfernt wurden. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Mount-Layout](migrate/nzbdav.md) |
| AltMount | Eine Usenet-Bibliothek als virtuelles Dateisystem mounten. Wenn du es bereits für Season-Packs oder gespeicherte RARs nutzt, vergleiche seine Leistung bei diesen Archivtypen in der Tabelle unten. [AltMount](https://github.com/kipsilabs/altmount) · [Mount-Layout](migrate/altmount.md) |
| Warpbox | Eine TorBox-Bibliothek über WebDAV bereitstellen. Es cacht Download-Links und stellt API-Anfragen in eine Warteschlange, wenn ein Scan viele Dateien öffnet. [Warpbox](https://github.com/mainlink0435/warpbox) |

Bei einem TorBox-Konto budgetiert zurg außerdem die API-Anfragen und stellt überschüssige Verbindungen zu jedem CDN-Host in eine Warteschlange. Diese Limits betreffen unterschiedliche Vorgänge. Ein `429` bei der Link-Auflösung kann bedeuten, dass auf die Abkühlphase des Kontos gewartet werden muss. [TorBox-Limits](providers/torbox.md#limits-worth-knowing)

## Leseleistung bei Usenet {#usenet-read-performance}

DMM-Runde 11 hat Builds vom 7. bis 8. September 2026 auf vier dedizierten Kernen mit zehn NNTP-Verbindungen pro Ziel gemessen. Der Kaltstart hat die Zeit gemessen, bis das erste Megabyte gelesen ist. Dies sind die veröffentlichten Mediane für die fünf Einträge, die von den meisten Zielen bedient wurden. Decypharr hat vier bedient. Die Tabelle zeigt die vier Server aus diesem Vergleich, die in der Runde gelaufen sind. Der Bericht enthält außerdem InfiniDysk und einen direkten NNTP-Reader. Warpbox war bei diesem Test nicht dabei. [Methoden, Builds und Ergebnisse von Runde 11](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| September-Build | Sequenzielles Lesen (MB/s) | Kaltstart (s) | Gespeichertes RAR lesen (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (getestet als NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg erreichte die höchste mediane sequenzielle Rate und den kürzesten medianen Kaltstart. AltMount war beim gespeicherten RAR am schnellsten. Beim Eintrag für die beschädigte Datei hat das Harness bei jedem Mount eine gesunde Datei erneut gelesen, die bereits im Cache lag. Dieses Warm-Lesen fließt in die veröffentlichten Mediane ein. Vergleiche Workloads, die deiner Bibliothek ähnlich sind, anhand der einzelnen Release-Zeilen. [Korrekturen und Rohergebnisse](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## Öffentliches zurg oder Sponsor-Nightly? {#public-zurg-or-sponsor-nightly}

Die öffentliche Version v1.0.1 von zurg unterstützt weiterhin das Mounten und die Reparatur für Real-Debrid. Wenn du andere debrid-Anbieter, direktes Usenet oder die weiter oben beschriebenen qBittorrent- und SABnzbd-Schnittstellen brauchst, wähle den Sponsor-Nightly. Bei passwortgeschützten NZBs kann der Nightly unkomprimierte Dateien in verschlüsselten RAR5-Archiven streamen, auch solche mit verschlüsselten Headern, sofern die NZB das Passwort enthält. Außerdem unterstützt er unkomprimierte 7z-Sets mit verschlüsselten Headern. RAR4-Verschlüsselung und 7z-Sets, bei denen nur die Inhalte verschlüsselt sind, lehnt er ab. [Versionshinweise zur öffentlichen Version v1.0.1](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Usenet-Anleitung](guides/usenet.md)
