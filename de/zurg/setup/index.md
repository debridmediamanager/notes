# Einrichtung {#setup}

Der Binary-Installer ist der kürzeste Weg unter Linux, macOS und Windows. Docker bleibt auf einem Linux-Host verfügbar, wenn ein Container besser passt. Docker Desktop auf macOS und Windows führt Container in einer VM aus. Dadurch kann der Mount nicht in Finder oder Explorer erscheinen, und rex kann zurg nicht erreichen. Nimm dort deshalb das Binary.

## Ein-Zeilen-Installationsskripte {#one-line-convenience-installers}

Der Installer lädt einen Sponsor-Nightly herunter. Werde zuerst Sponsor auf [gatekeeper](https://gatekeeper.debridmediamanager.com/). Dadurch erhält dein GitHub-Konto Zugriff.

Für eine frische Sponsor-Installation wähle den Befehl für dein System:

+++ Linux und macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker unter Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
In PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

Das Bootstrap-Skript prüft die Voraussetzungen der Plattform, meldet dich bei GitHub an, um den Sponsor-Zugriff zu prüfen, lädt den passenden Build herunter und startet den Provider-Auswahldialog. Vorhandene Binärdateien und Konfigurationen bleiben erhalten. Jede Anleitung unten beschreibt zusätzlich den vollständigen manuellen Weg.

- [Linux](linux.md)
- [Docker](docker.md) (Linux-Hosts)
- [Unraid](unraid.md) (öffentliche Real-Debrid-Vorlage)
- [macOS](macos.md)
- [Windows](windows.md)

Sobald zurg installiert ist, zeigt dir [Anbieter](../providers/index.md), wie du es mit einem Konto verbindest. Für jeden Dienst gibt es eine eigene Seite mit den Zugangsdaten, dem `config.yml`-Eintrag und den Besonderheiten dieses Dienstes. Diese Seiten sind für Docker geschrieben. Bei einer Binärinstallation sind der `config.yml`-Eintrag des Providers und die Schritte im Dashboard dieselben. Statt `docker compose restart zurg` verwendest du `./zurg service restart` (unter Windows `.\zurg.exe service restart`). Die Zeile `docker compose run --rm zurg setup` wird zu `./zurg setup` (unter Windows `.\zurg.exe setup`) mit denselben Optionen, außer `--no-service --skip-downloads --mount-path /zurg_mnt/zurg`, die im Container verwendet werden. Eine `--…-file`-Option verweist dann auf eine Datei auf deinem Rechner statt auf eine Datei unter `/config`.
