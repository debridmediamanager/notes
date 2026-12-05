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
| zurg log: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | Der Token ist falsch oder abgeschnitten. Kopier ihn erneut von [real-debrid.com/apitoken](https://real-debrid.com/apitoken) in `config.yml`. |
| zurg log: `Config failed to load` | `config.yml` hat einen Tippfehler. Ein häufiger ist eine eingefügte Zeile, die am Ende der Zeile davor klebt. Jede Einstellung braucht ihre eigene Zeile. |
| zurg läuft, aber der Ordner oder das Laufwerk bleibt leer | `rclone_enabled: true` fehlt. Ohne sie stellt zurg nur WebDAV bereit und bindet nichts ein. Füg sie hinzu und starte zurg neu. |
| Unter Linux sieht Plex einen leeren Ordner | Plex läuft als anderer Benutzer. Füg `user_allow_other` wie in Schritt 1 zu `/etc/fuse.conf` hinzu und starte zurg dann neu. |
| In Docker verliert der Plex-Container den Ordner, nachdem zurg neu gestartet wurde | Gib diesem Container den Ordner mit `rslave`, wie oben beschrieben. |

Immer noch festgefahren? Frag im Forum **zurg-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe holen](../../guides/remote-help.md) sagt dir, was du angeben solltest.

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
