# Was ist der beste Weg, TorBox mit Jellyfin zu nutzen? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Wenn du nur in Jellyfin 12 schaust, nimm das [TB zurg Plugin](#way-2-the-tb-zurg-plugin). Es läuft innerhalb von Jellyfin und braucht weder rclone, einen eingehängten Ordner noch einen separaten zurg-Dienst. Wenn Plex, Infuse oder die arr-Apps dieselben Dateien brauchen, wähle [den eingehängten Ordner von zurg](#way-1-zurgs-folder).

Beide Wege brauchen eine [DMM-Sponsorship](../../guides/sponsorship.md) und einen kostenpflichtigen TorBox-Tarif. **TorBox Essential reicht.** Für den eingehängten Weg nutze zurgs Sponsor-Nightly. Der kostenlose öffentliche Build unterstützt nur Real-Debrid.

| | zurgs Ordner | TB zurg Plugin |
|---|---|---|
| Was läuft | zurg neben Jellyfin | Nur Jellyfin |
| Andere Apps können die Bibliothek lesen (Plex, Infuse, Sonarr und Radarr) | Ja | Nein |
| Neue TorBox-Downloads erreichen Jellyfin | Nachdem zurg eine Änderung erkennt und Jellyfin benachrichtigt | Beim nächsten Sync, alle sechs Stunden |
| Benötigt | Jellyfin auf demselben Rechner wie zurg | Jellyfin 12 |

## Kann das Plugin einen Film außerhalb meiner TorBox-Bibliothek finden? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

Das Plugin synchronisiert deine Bibliothek. Um einen Film hinzuzufügen, suche in [DMM](../../dmm/torbox.md), wähle bei einer gecachten Version **Instant TB** und prüfe, ob sie in TorBox erscheint. Starte dann **Sync TorBox library** in Jellyfin oder warte auf die nächste Synchronisierung. Mit einem eingebundenen Ordner kann zurg Jellyfin mitteilen, wenn sich der Ordner ändert.

## Kann ich TorBox auf einem Fire TV Stick ohne lokale Downloads nutzen? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Für eine Familie, die die Jellyfin-App auf einem Fire TV Stick nutzt, bleibt der Server auf eurem Computer oder NAS. Wenn du zum Beispiel Jellyfin 12 in Docker auf ZimaOS betreibst, installierst du TB zurg direkt in Jellyfin. Trage bei **Server URL** die Adresse ein, unter der der Fernseher Jellyfin erreicht. Der Fernseher braucht nur die Jellyfin-App.

Der komplette Film bleibt in TorBox. Das Plugin schickt das Video über deinen Server zum Fernseher, deshalb muss der Server eingeschaltet bleiben. Lass genug Speicherplatz frei für Jellyfins Datenbank, Bilder, Cache und alle temporären Dateien, die beim Transcodieren entstehen.

Probier einen Film mit deiner üblichen Tonspur und deinen Untertiteln aus. Schau dir während der Wiedergabe [den Wiedergabemodus im Dashboard von Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/) an. **Direct Play** bedeutet, dass Jellyfin die Datei unverändert senden kann. Wenn sie transcodiert wird, probier dieselbe Szene noch einmal ohne Untertitel. Ein älterer Stick unterstützt unter Umständen andere [Video-, Audio- oder Untertitelformate](https://jellyfin.org/docs/general/clients/codec-support/). Allein dadurch, dass eine Version im Cache liegt, ist 4K-HDR wiedergabe nicht garantiert.

## Weg 1: zurgs Ordner {#way-1-zurgs-folder}

### Was du brauchst {#what-you-need}

- **Eine Sponsoring-Mitgliedschaft.** Werde Sponsor auf [gatekeeper](https://gatekeeper.debridmediamanager.com/). Damit bekommt dein GitHub-Konto Zugriff auf zurgs nightly.
- **Ein bezahlter TorBox-Plan** und sein API-Key von [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin auf demselben Rechner wie zurg**, da Jellyfin die Dateien aus zurgs Ordner liest.

### 1. zurg installieren {#1-install-zurg}

Jede Setup-Seite beginnt mit einem einzeiligen Installer. Wenn er `Choose one or more providers in priority order:` fragt, tippst du `2` für TorBox ein und fügst deinen API-Key ein.

| Dein Computer | Installation mit | Deine Bibliothek erscheint unter |
|---|---|---|
| Linux | [zurg on Linux](../setup/linux.md) | `/mnt/zurg/movies` und `/mnt/zurg/shows` |
| Windows | [zurg on Windows](../setup/windows.md) | `Z:\movies` und `Z:\shows` |
| Mac | [zurg on macOS](../setup/macos.md) | `/Volumes/Zurg/movies` und `/Volumes/Zurg/shows` |
| Linux mit Docker | [zurg in Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` und `/zurg_mnt/zurg/shows` |

Öffne `http://localhost:9999/ready` in einem Browser. Dort steht `ready`, sobald zurg deine TorBox-Bibliothek eingelesen hat. Danach füllen sich die Ordner.

### 2. Die Ordner in Jellyfin hinzufügen {#2-add-the-folders-in-jellyfin}

In Jellyfin öffne **Dashboard**, dann **Libraries**, und drücke **Add Media Library**:

1. Setze **Content type** auf **Movies**.
2. Drücke neben **Folders** auf **+** und wähle den Ordner `movies` von zurg aus der Tabelle oben.
3. Drücke **OK**.

Mach dasselbe mit **Shows** und dem Ordner `shows`. Jellyfin scannt beide und ergänzt Poster und Titel.

### Welchen Pfad soll Jellyfin in Docker verwenden? {#which-path-should-jellyfin-use-in-docker}

Unter Linux, bei beiden Diensten in Docker, wird das [zurg-Docker-Setup](../setup/docker.md) unter `/zurg_mnt/zurg` eingebunden. Füge das **übergeordnete** Verzeichnis zu den bestehenden Compose-Volumes von Jellyfin hinzu, damit das Mount im Container sichtbar wird.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Prüfe bei einem Compose-Dienst namens `jellyfin`, was Jellyfin nach dem Anwenden der Änderung sieht.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Verwende für die Bibliotheken dieselben beiden Pfade. Sieht der Host Dateien, der Container aber nicht, prüfe vor dem Neuscannen die [Mount-Propagation](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) des übergeordneten Verzeichnisses. Der zurg-Container teilt das Mount über `rshared`, und Jellyfin empfängt es über `rslave`. Hast du zurg direkt auf dem Host installiert, verwende stattdessen die entsprechenden Host-Pfade aus der Tabelle.

### 3. zurg Jellyfin über neue Inhalte informieren lassen {#3-let-zurg-tell-jellyfin-about-new-things}

1. Öffne das Dashboard von zurg unter `http://localhost:9999/config/`. Neben **Jellyfin** drückst du auf **Connect to Jellyfin**.
2. Gib die Adresse von Jellyfin ein, zum Beispiel `http://192.168.1.10:8096`, und drück auf **Check Server**. zurg zeigt dir den Namen deines Servers und `QuickConnect is enabled`.
3. Drück auf **Start QuickConnect**. zurg zeigt dir einen sechsstelligen Code.
4. Drück in Jellyfin oben rechts auf dein Profilbild und dann auf **Quick Connect**. Gib den Code ein und drück auf **Authorize**. Jellyfin meldet `You have successfully authenticated your device!`
5. Zurück in zurg steht in der Zeile **Jellyfin** jetzt **Connected**.

Ab dann bittet zurg Jellyfin, jeden Ordner neu zu scannen, der sich ändert. Ein Film, den du zu TorBox hinzufügst, von [DMM](../../dmm/torbox.md) oder von woanders her, erscheint eine Minute oder zwei später in Jellyfin.

## Weg 2: das TB-zurg-Plugin {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Auf YouTube ansehen, auf [Englisch](https://youtu.be/TUP29DolBig) oder [brasilianischem Portugiesisch](https://youtu.be/Xzyi15sDje4).

### Was du brauchst {#what-you-need-1}

- **Eine Sponsorschaft** und dein DMM-API-Schlüssel. Werde Sponsor auf [gatekeeper](https://gatekeeper.debridmediamanager.com/) und füge den Schlüssel dann in DMMs **Settings** ein.
- **Ein bezahlter TorBox-Plan** und sein API-Schlüssel von [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. DMMs Plugin-Repository hinzufügen {#1-add-dmms-plugin-repository}

1. Öffne die [Jellyfin-Seite](https://debridmediamanager.com/jellyfin) von DMM und kopiere die **Repository URL**. Sie enthält deinen DMM-API-Schlüssel.
2. Öffne in Jellyfin das **Dashboard** und danach **Plugins**, und drücke auf **Manage Repositories**.
3. Drücke auf **New Repository**. Gib ihm den Namen `zurg for Jellyfin`, füge die URL ein und speichere.

### 2. TB zurg installieren {#2-install-tb-zurg}

Öffne auf der Seite **Plugins** die Schaltfläche **Available**, wähle **TB zurg** und installiere es. Starte Jellyfin danach neu.

### 3. Mit TorBox verbinden {#3-connect-it-to-torbox}

1. Öffne auf der Seite **Plugins** das Plugin **TB zurg**.
2. Füge deinen TorBox-Schlüssel in **API key** ein.
3. Setze **Server URL** auf die Adresse, unter der deine Apps Jellyfin erreichen, zum Beispiel `http://192.168.1.10:8096`. Nicht `localhost`: Jedes Element verweist dorthin, deshalb muss dein Fernseher und dein Handy sie ebenfalls erreichen können.
4. Drücke auf **Save**.

### 4. Die erste Synchronisierung starten {#4-run-the-first-sync}

Öffne das **Dashboard**, dann **Scheduled Tasks**, und starte **Sync TorBox library**. Die Aufgabe legt die Bibliotheken **TorBox Movies** und **TorBox Shows** an und füllt sie. Eine Bibliothek mit etwa 550 Torrents war in weniger als zwei Minuten fertig. Danach läuft der Sync alle sechs Stunden von selbst.

Das Plugin streamt jede Datei über deinen Jellyfin-Server, weil ein TorBox-Download-Link deinen API-Key enthält. Dein Key erreicht nie einen Player.

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| zurg-Log: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` und `Account torbox refused zurg (the account's plan does not include API access)` | Dieser Schlüssel gehört zum kostenlosen Tarif von TorBox, oder dein kostenpflichtiger Tarif ist abgelaufen. Verlängere ihn bei TorBox. zurg fragt danach von selbst erneut nach. |
| Jellyfin-Bibliotheken sind leer | zurg liest deine TorBox-Bibliothek noch ein. Warte, bis `http://localhost:9999/ready` `ready` anzeigt, und klicke dann unter **Dashboard**, **Libraries** auf **Scan All Libraries**. |
| zurg-Log: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin sieht den Ordner von zurg unter einem anderen Pfad als zurg selbst. Das passiert, wenn Jellyfin in Docker läuft. Gib dem Jellyfin-Container den Ordner unter demselben Pfad, wie in Schritt 2 beschrieben. |
| zurg-Log: `Jellyfin server is busy` | Jellyfin führt gerade einen Scan durch. Du musst nichts tun. zurg versucht es erneut, sobald der Scan fertig ist. |
| Jellyfin meldet `Unknown Quick Connect code` | Der Code wurde falsch eingetippt oder ist abgelaufen. Klicke in zurg erneut auf **Start QuickConnect** und verwende den neuen Code. |
| Ein neuer TorBox-Download erscheint nicht unter **TorBox Movies** | Das Plugin synchronisiert alle sechs Stunden. Führe unter **Scheduled Tasks** die Aufgabe **Sync TorBox library** aus, um jetzt zu synchronisieren. |

### Warum sehe ich während eines Jellyfin-Scans einen 429? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Prüfe den Host, der den Fehler zurückgegeben hat. Eine TorBox-API-Anfrage, ein Dateistream und eine Anfrage an deinen eigenen Server können an verschiedenen Stellen fehlschlagen. Halte API-Schlüssel und vollständige Download-Links aus Support-Beiträgen heraus.

Bei einem TorBox-Ratenlimit lass das Wiederholungsintervall verstreichen. Andere Clients, die denselben API-Schlüssel verwenden, teilen sich das Kontingent. Einen vollständigen Scan zu wiederholen, während das Limit aktiv ist, erzeugt zusätzliche Anfragen. Schau dir [TorBox-Limits](../providers/torbox-limits.md) und [Jellyfins Scan-Einstellungen](jellyfin.md) an. Die Extraktion von Kapiteln und Trickplay-Bildern kann das Video auch dann lesen, wenn niemand zuschaut.

Ist TorBox selbst down? Prüfe [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Hängst du immer noch fest? Frag im Forum **zurg-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe bekommen](../../guides/remote-help.md) beschreibt, was du angeben solltest.

## Fragen {#questions}

### Ist TorBox im kostenlosen zurg enthalten? {#is-torbox-in-the-free-zurg}

Nein. Das kostenlose öffentliche zurg unterstützt nur Real-Debrid. TorBox ist in den Nightly-Builds für Sponsoren verfügbar, und das gilt auch für das TB-zurg-Plugin. [Was man mit einer Sponsorschaft bekommt](../../guides/sponsorship.md) listet den Rest auf.

### Welchen TorBox-Tarif brauche ich? {#which-torbox-plan-do-i-need}

Jeder kostenpflichtige Tarif. zurg und das Plugin lesen nur deine Bibliothek, daher begrenzt die Anzahl gleichzeitiger Downloads des Tarifs sie nicht. [TorBox mit zurg](../providers/torbox.md) enthält die Details.

### Wird irgendetwas auf meine Festplatte heruntergeladen? {#does-anything-download-to-my-disk}

Keine der beiden Einrichtungen braucht eine vollständige lokale Kopie jedes Films. Jellyfin benötigt trotzdem Speicherplatz für die Metadaten und kann beim Abspielen temporäre Dateien schreiben.

### Kann ich TorBox und Real-Debrid gleichzeitig nutzen? {#can-i-use-torbox-and-real-debrid-together}

Ja. zurg legt jeden Account in denselben Ordnern `movies` und `shows` ab. Mit den Plugins installierst du für jeden Dienst eines. **RD zurg** ist das für Real-Debrid.

### Und Plex? {#what-about-plex}

Dieselben zurg-Ordner funktionieren im Plex Media Server: siehe [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md), und gib im Installer `2` für TorBox ein. Ohne Plex-Server zeigt rex die Bibliothek in jeder Plex-App an: siehe [Deine debrid-Bibliothek auf dem Fernseher in Plex ansehen](../../rex/debrid-plex-tv.md).
