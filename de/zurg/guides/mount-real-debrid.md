# Wie binde ich Real-Debrid als Laufwerk ein? {#how-do-i-mount-real-debrid-as-a-drive}

Verwende **zurg**. Es zeigt alles in deinem Real-Debrid-Konto als Ordner. Unter Windows ist es das Laufwerk `Z:`. Darin liegen `movies` und `shows`, bereits sortiert. Plex, Jellyfin, ein Dateimanager oder jeder Player öffnet die Dateien wie jede andere Festplatte. Nichts wird vorher heruntergeladen. Jede Datei wird von Real-Debrid gestreamt, während sie gelesen wird. zurgs öffentliche Version ist **kostenlos für Real-Debrid**. Sie lädt rclone selbstständig herunter, sodass du nichts weiter einrichten musst.

Sponsoren bekommen stattdessen zurgs Nightly-Builds. Diese fügen TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud und Usenet demselben Ordner hinzu. Außerdem gibt es ein Installationsprogramm, das jeden der folgenden Schritte erledigt. Siehe [Einrichtung](../setup/index.md) und [Was dir eine Sponsorschaft bringt](../../guides/sponsorship.md).

## Was du brauchst {#what-you-need}

- Ein Real-Debrid-Premium-Konto und sein API-Token. [Dein Real-Debrid API-Token](../../guides/real-debrid-api-token.md) zeigt, wo du es findest.
- Ein Computer, der eingeschaltet bleibt. Linux oder Windows 10 und 11 funktionieren. Linux mit Docker geht auch.
- FUSE, damit ein Programm als Laufwerk erscheint. Unter Linux ist es das Paket `fuse3`. Unter Windows ist es [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. FUSE 3 installieren.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Läuft Plex oder Jellyfin als anderer Benutzer? Dann erlaube anderen Benutzern einmal das Lesen des Laufwerks:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. zurg herunterladen und einmal starten.** Auf einem ARM-Rechner nimm `linux-arm64` statt `linux-amd64`.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

Der erste Start schreibt `config.yml`, lädt rclone nach `bin/` herunter und hält mit `Update ./config.yml with your Real-Debrid token, then rerun zurg.` an.

**3. Token eintragen und den Mount einschalten.** Öffne `config.yml` mit `nano config.yml`. Ersetze `YOUR_RD_API_TOKEN_HERE` durch deinen Token. Füge dann diese zwei Zeilen am Ende hinzu, jede in einer eigenen Zeile:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Erstelle den Ordner und gib ihn dir selbst:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. zurg starten.**

```bash
./zurg
```

Im zweiten Terminal listet `ls /mnt/zurg` `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` und `version.txt` auf. `ls /mnt/zurg/movies` zeigt deine Filme. Beende zurg mit `Ctrl+C`.

**5. Dauerhaft laufen lassen.** Mach zurg zu einem Dienst, der mit dem Rechner startet. Erstelle `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

Die letzte Zeile sorgt dafür, dass zurg auch läuft, wenn du abgemeldet bist.

+++ Windows

**1. WinFsp installieren** von [winfsp.dev](https://winfsp.dev/rel/). Starte neu, falls der Installer das verlangt.

**2. zurg herunterladen und einmal starten.** Lade `zurg-v1.0.1-windows-amd64.zip` aus [zurgs Releases](https://github.com/debridmediamanager/zurg-public/releases) herunter und entpacke es in einen Ordner, der dir gehört, zum Beispiel `C:\zurg`. Öffne PowerShell in diesem Ordner:

```powershell
.\zurg.exe
```

Der erste Start schreibt `config.yml`, lädt `rclone.exe` nach `bin\` herunter und hält mit `Update ./config.yml with your Real-Debrid token, then rerun zurg.` an.

**3. `config.yml` ersetzen** durch diese Version, mit deinem Token statt `YOUR_RD_API_TOKEN`:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Behalte die Anführungszeichen um `"Z:"` und behalte `--links`. Die [Windows-Hinweise von zurg](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) erklären beides.

**4. zurg starten**, am eigenen Desktop, nicht als Dienst oder in einer Remote-Sitzung:

```powershell
.\zurg.exe
```

Das Laufwerk `Z:` erscheint im Explorer mit `movies` und `shows`. Um zurg beim Anmelden zu starten, folge [Im Hintergrund laufen lassen](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

Unter Linux mit Docker enthält zurgs Repository eine Compose-Datei, die zurg und rclone nebeneinander startet.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Ersetze `yourtoken` durch dein Real-Debrid-Token und speichere. Dann:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

Der letzte Befehl listet deine Filme auf. Ein anderer Ordner als `/mnt/zurg`? Ändere zuerst die Zeile `/mnt/zurg:/data:rshared` in `docker-compose.yml`. Ein Container, der das Laufwerk liest, etwa Plex, braucht es mit `rslave`, zum Beispiel `/mnt/zurg:/mnt/zurg:rslave`.

+++

Auf dem Mac installierst du zuerst macFUSE, wie [zurg unter macOS](../setup/macos.md#step-1-install-macfuse) zeigt. Das Laufwerk ist dann `/Volumes/Zurg`.

## Das Laufwerk verwenden {#use-the-drive}

- **Plex oder Jellyfin**: Füge `movies` als Filmbibliothek und `shows` als Serienbibliothek hinzu. [Eine Real-Debrid-Bibliothek in Plex](../../guides/real-debrid-plex.md) führt dich durch Plex.
- **Infuse, Kodi und andere WebDAV-Player** können das Laufwerk überspringen und `http://<zurg's IP>:9999/dav/` direkt lesen.
- **zurg's Dashboard** erreichst du unter `http://localhost:9999/config/`.

Was du über [DMM](../../dmm/index.md) oder anderswo zu Real-Debrid hinzufügst, taucht von selbst in den Ordnern auf.

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| zurg-Log: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | Der Token ist falsch oder abgeschnitten. Kopiere ihn erneut von [real-debrid.com/apitoken](https://real-debrid.com/apitoken) in `config.yml`. |
| zurg-Log: `Config failed to load` | In `config.yml` steckt ein Tippfehler. Ein häufiger Fall ist eine eingefügte Zeile, die am Ende der davorliegenden Zeile klebt. Jede Einstellung braucht ihre eigene Zeile. |
| zurg läuft, aber der Ordner oder das Laufwerk bleibt leer | `rclone_enabled: true` fehlt. Ohne diese Zeile stellt zurg nur WebDAV bereit und hängt nichts ein. Füge sie hinzu und starte zurg neu. |
| Unter Linux sieht Plex einen leeren Ordner | Plex läuft unter einem anderen Benutzer. Füge `user_allow_other` wie in Schritt 1 zu `/etc/fuse.conf` hinzu und starte dann zurg neu. |
| In Docker verliert der Plex-Container den Ordner, nachdem zurg neu gestartet wurde | Gib diesem Container den Ordner mit `rslave`, wie oben beschrieben. |

### Das Dashboard öffnet sich nie, und der Netzwerktest versucht es immer wieder {#the-dashboard-never-opens-and-the-network-test-keeps-retrying}

Wenn das Log `No reachable hosts found. Trying again in 5 minutes.` wiederholt, wartet der öffentliche Linux-Build auf seinen Netzwerktest beim Start. Lies `logs/zurg.log` bei einer nativen Installation oder `docker compose logs zurg` bei Docker. Mit den Netzwerkvorgaben aus dieser Anleitung kannst du den Test separat ausführen und zurg das Ergebnis nutzen lassen. Der Befehl verwendet die DNS-Einstellungen des Systems und die Umgebungsvariable `PROXY`. Wenn du in `config.yml` einen Proxy oder DNS-Server einstellst, kann der Befehl eine andere Route testen.

Für beide Setups wartest du, bis `Network test completed!` erscheint. Prüfe in der Zeile `Server list tested` die nummerierten Hosts für die IP-Version, die du nutzt. Der eigenständige Befehl läuft ohne dein Account-Token, deshalb ist null erreichbare Geo-Hosts erwartbar. Falls er auf eine Latenzprüfung zurückfällt, achte stattdessen auf die `Found`-Anzahl der Hosts.

**Native Linux (v1.0.0 oder v1.0.1)**

1. Stoppe zurg. Für den Linux-Dienst aus Schritt 5 führst du `systemctl --user stop zurg` aus. Hast du zurg in einem Terminal gestartet, drückst du `Ctrl+C`.
2. Wechsle in das übliche Arbeitsverzeichnis von zurg (für diese Anleitung `cd ~/zurg`) und führe als derselbe Benutzer `./zurg network-test` aus. Die Ergebnisse landen in `data/`.
3. Starte zurg wie gewohnt (`systemctl --user start zurg` für den Dienst oder `./zurg` im Terminal). Prüfe in `logs/zurg.log`, ob `Using cached network test results` erscheint, und öffne das Dashboard. Wenn weiter neu versucht wird, füge beim Hilfesuchen die Host-Anzahlen oder die Fallback-Meldung aus `logs/network-test.log` bei.

**Docker Compose (öffentliche v1.0.1)**

Führe diese Befehle in dem Verzeichnis aus, in dem sich die Compose-Datei befindet, mit der du zurg gestartet hast.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

Der einmalige Container gibt die nummerierten Host-Anzahlen in deinem Terminal aus und schreibt die Ergebnisse in das Volume `zurgdata` des Dienstes unter `/app/data`. Suche im Dienst-Log beim neuesten Start nach `Using cached network test results`. Mit `Ctrl+C` verlässt du die Log-Ansicht und öffnest das Dashboard. Wenn der Start weiter neu versucht, füge beim Hilfesuchen die Host-Anzahlen oder die Fallback-Meldung aus der Terminalausgabe des einmaligen Befehls bei.

Lass das Standard-Testintervall von 24 Stunden unverändert, damit der laufende Dienst regionale Hosts mit deinem Account prüfen kann. Bleibt ein späterer Neustart wieder hängen, wiederhole die Schritte.

Immer noch fest? Frag im Forum **zurg-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe bekommen](../../guides/remote-help.md) beschreibt, was du angeben solltest.

## Fragen {#questions}

### Ist zurg kostenlos? {#is-zurg-free}

Für Real-Debrid ja. Die öffentliche zurg-Version v1.0.1 ist kostenlos und unterstützt nur Real-Debrid. TorBox, die anderen Debrid-Dienste und Usenet gibt es in den Nightly-Builds für [Sponsoren](https://gatekeeper.debridmediamanager.com/).

### Werden die Dateien auf meinen Computer heruntergeladen? {#do-the-files-download-to-my-computer}

Nein. Die Dateien bleiben auf Real-Debrid. Ein Player liest nur den Teil, den er gerade abspielt, so wie er es von einer lokalen Festplatte tun würde.

### Muss ich rclone installieren? {#do-i-need-to-install-rclone}

Nein. zurg lädt rclone beim ersten Start herunter und startet es selbst.

### Funktioniert es mit TorBox? {#does-it-work-with-torbox}

Ja, in den Nightly-Builds für Sponsoren. Siehe [TorBox mit Jellyfin](torbox-jellyfin.md) oder [TorBox mit zurg](../providers/torbox.md).

### Kann ich es in Plex anschauen, ohne Plex Media Server laufen zu lassen? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Ja, mit rex. Es ist ein Medienserver, der selbst keine Dateien besitzt, und jede Plex-App sieht ihn als Plex-Server. Siehe [Deine debrid-Bibliothek in Plex auf dem Fernseher ansehen](../../rex/debrid-plex-tv.md).
