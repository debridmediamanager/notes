# Real-Debrid mit einem Raspberry Pi und einer NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Wenn auf deinem Pi bereits Plex Media Server läuft, starte zurg auf diesem Pi. Plex scannt dann den eingehängten Ordner. Auf der Shield läuft der Plex-Player. Lass den Pi während des Schauens eingeschaltet.

Wenn **auf der Shield Plex Media Server läuft**, halte hier kurz inne. Ein Pfad wie `/mnt/zurg/movies` auf deinem Pi gehört zum Pi. Er taucht nicht automatisch im Ordnerauswahl-Dialog der Shield auf. [Plex-Anleitung für die Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) erklärt die Server-Rolle. Die Schritte unten behandeln den Pi als Host und die Shield als Player.

## Den Pi prüfen, bevor du ein Token eingibst {#check-the-pi-before-entering-a-token}

Verwende ein frisches Verzeichnis auf einem Rechner mit [64-Bit Raspberry Pi OS](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Diese Befehle setzen voraus, dass `curl` und `unzip` installiert sind. Prüfe zuerst das System.

```bash
uname -m
getconf LONG_BIT
```

Fahre mit diesem Download fort, wenn du `aarch64` und `64` siehst. Ein 32-Bit-System braucht einen anderen Build. [Alle öffentlichen Builds](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

Die SHA-256-Prüfsumme für genau dieses Archiv lautet `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Stoppe, wenn sie abweicht.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

Die Version sollte `v1.0.2` sein. Beim ersten Start erstellt zurg die Datei `config.yml`, lädt rclone herunter und bleibt bei `Update ./config.yml with your Real-Debrid token, then rerun zurg.` stehen. Das ist eine Einrichtungsaufforderung.

## Die Server-Einrichtung abschließen {#finish-the-server-setup}

1. Öffne [Real-Debrid als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md) und wähle Linux. Mach Schritt 1 für FUSE. Du hast den ARM64-Build schon, also überspringe den Download in Schritt 2 und fahre mit Schritt 3 fort. Bewahre dein Real-Debrid-Token auf dem Pi auf.
2. Bevor du eine Bibliothek hinzufügst, prüfe, ob der Benutzer, unter dem Plex läuft, einen Film unter `/mnt/zurg/movies` öffnen kann. Ist der Ordner leer, prüfe zuerst den Mount.
3. [Füge die Ordner für Filme und Serien in Plex hinzu](real-debrid-plex.md#3-add-the-folders-in-plex). Wähle auf der Shield in der Plex-Wiedergabe diesen Server aus. Teste einen Film mit deinen üblichen Audio- und Untertitelspuren.

**Testabdeckung, 12. Dezember 2026.** Wir haben die Prüfsumme des Releases verifiziert und das ARM64-Binary unter Linux-ARM-Emulation bis zum ersten Start ausgeführt. Dabei wurde die Beispielkonfiguration geschrieben und ein ARM64-rclone-Binary heruntergeladen. Der Test mit den Plex-Ordnern lief auf einer separaten Linux-Maschine. Einen echten Pi, eine Shield oder 4K-Wiedergabe haben wir nicht getestet. Diese Prüfung deckt die Installation bis zur Abfrage des Tokens ab.
