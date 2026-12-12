# Was ist der beste Weg, TorBox mit Jellyfin zu nutzen? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Verwende **zurg**. Es zeigt deine TorBox-Bibliothek als Ordner mit `movies` und `shows` darin an. Füge diese beiden Ordner als Bibliotheken in Jellyfin hinzu. Alles in deinem TorBox-Konto lässt sich dann in jeder Jellyfin-App abspielen. Es wird von TorBox gestreamt, sobald du auf Play drückst, und nichts wird vorher heruntergeladen. zurg meldet Jellyfin außerdem, wenn etwas Neues ankommt, sodass du nie manuell scannen musst.

Nutzt du nur Jellyfin? Das **TB zurg**-Plugin bringt deine TorBox-Bibliothek stattdessen direkt in Jellyfin, ohne Ordner und ohne zurg, das nebenbei laufen muss.

Beide kommen mit einem [DMM-Sponsoring](../../guides/sponsorship.md). TorBox ist in zurgs Nightly-Builds enthalten, nicht im kostenlosen öffentlichen Build. Das Plugin wird über DMM installiert. Beides erfordert einen kostenpflichtigen TorBox-Tarif, weil der kostenlose TorBox-Tarif keinen API-Zugriff bietet.

**Suchst du nach einem Titel, den du noch nicht hinzugefügt hast?** Das Plugin zeigt deine TorBox-Bibliothek an. Um eine neue Veröffentlichung zu finden, suche in [DMM](../../dmm/torbox.md), wähle bei einer gecachten Veröffentlichung **Instant TB** und prüfe, ob sie in TorBox erscheint. Führe dann in Jellyfin **Sync TorBox library** aus oder warte auf die nächste Synchronisierung. Mit einem eingebundenen Ordner kann zurg Jellyfin mitteilen, wenn sich der Ordner ändert.

| | zurgs Ordner | TB zurg-Plugin |
|---|---|---|
| Was läuft | zurg neben Jellyfin | Nur Jellyfin |
| Andere Apps können die Bibliothek lesen (Plex, Infuse, Sonarr und Radarr) | Ja | Nein |
| Neue TorBox-Downloads erreichen Jellyfin | zurg meldet es sofort | Bei der nächsten Synchronisierung, alle sechs Stunden |
| Benötigt | Jellyfin auf demselben Rechner wie zurg | Jellyfin 12 |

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

In Jellyfin öffnest du **Dashboard**, dann **Libraries** und drückst **Add Media Library**:

1. Stelle **Content type** auf **Movies**.
2. Drücke neben **Folders** auf **+** und wähle zurgs Ordner `movies` aus der Tabelle oben aus.
3. Drücke **OK**.

Mache dasselbe mit **Shows** und dem Ordner `shows`. Jellyfin scannt beide und füllt Poster und Titel ein.

**Jellyfin in Docker?** Gib dem Container von Jellyfin zurgs Ordner unter demselben Pfad, den zurg verwendet, mit `rslave`. Zum Beispiel `/mnt/zurg:/mnt/zurg:ro,rslave`. zurg findet dann die passende Jellyfin-Bibliothek, wenn es um einen Scan bittet.

### 3. zurg Jellyfin über neue Inhalte informieren lassen {#3-let-zurg-tell-jellyfin-about-new-things}

1. Öffne das Dashboard von zurg unter `http://localhost:9999/config/`. Neben **Jellyfin** drückst du auf **Connect to Jellyfin**.
2. Gib die Adresse von Jellyfin ein, zum Beispiel `http://192.168.1.10:8096`, und drück auf **Check Server**. zurg zeigt dir den Namen deines Servers und `QuickConnect is enabled`.
3. Drück auf **Start QuickConnect**. zurg zeigt dir einen sechsstelligen Code.
4. Drück in Jellyfin oben rechts auf dein Profilbild und dann auf **Quick Connect**. Gib den Code ein und drück auf **Authorize**. Jellyfin meldet `You have successfully authenticated your device!`
5. Zurück in zurg steht in der Zeile **Jellyfin** jetzt **Connected**.

Ab dann bittet zurg Jellyfin, jeden Ordner neu zu scannen, der sich ändert. Ein Film, den du zu TorBox hinzufügst, von [DMM](../../dmm/torbox.md) oder von woanders her, erscheint eine Minute oder zwei später in Jellyfin.

## Weg 2: das TB-zurg-Plugin {#way-2-the-tb-zurg-plugin}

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
| zurg-Log: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` und `Account torbox refused zurg (the account's plan does not include API access)` | Dieser Key liegt auf TorBoxs kostenlosem Tarif, oder dein bezahlter Tarif ist abgelaufen. Verlängere ihn bei TorBox. zurg fragt dann von selbst erneut nach. |
| Jellyfin-Bibliotheken sind leer | zurg liest noch deine TorBox-Bibliothek. Warte, bis `http://localhost:9999/ready` `ready` anzeigt, und drücke dann unter **Dashboard**, **Libraries** auf **Scan All Libraries**. |
| zurg-Log: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin sieht zurgs Ordner unter einem anderen Pfad als zurg selbst. Das passiert, wenn Jellyfin in Docker läuft. Gib dem Jellyfin-Container den Ordner unter demselben Pfad, wie in Schritt 2 beschrieben. |
| zurg-Log: `Jellyfin server is busy` | Jellyfin ist gerade mitten in einem Scan. Du musst nichts tun. zurg versucht es erneut, sobald er fertig ist. |
| Jellyfin meldet `Unknown Quick Connect code` | Der Code wurde falsch eingegeben oder ist abgelaufen. Drücke in zurg erneut **Start QuickConnect** und verwende den neuen Code. |
| Ein neuer TorBox-Download erscheint nicht unter **TorBox Movies** | Das Plugin synchronisiert alle sechs Stunden. Führe unter **Scheduled Tasks** **Sync TorBox library** aus, um jetzt zu synchronisieren. |

Wenn ein Scan mit einem `429` zusammenfällt, prüfe, welcher Dienst ihn zurückgegeben hat. Bei TorBox schaust du dir [die Anbieterlimits](../providers/torbox-limits.md) und [die Hintergrund-Scan-Einstellungen von Jellyfin](jellyfin.md) an, bevor du einen weiteren Scan startest.

Ist TorBox selbst gerade down? Prüfe [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Hängst du immer noch fest? Frag im Forum **zurg-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe bekommen](../../guides/remote-help.md) beschreibt, was du angeben solltest.

## Fragen {#questions}

### Ist TorBox im kostenlosen zurg enthalten? {#is-torbox-in-the-free-zurg}

Nein. Das kostenlose öffentliche zurg unterstützt nur Real-Debrid. TorBox ist in den Nightly-Builds für Sponsoren verfügbar, und das gilt auch für das TB-zurg-Plugin. [Was man mit einer Sponsorschaft bekommt](../../guides/sponsorship.md) listet den Rest auf.

### Welchen TorBox-Tarif brauche ich? {#which-torbox-plan-do-i-need}

Jeder kostenpflichtige Tarif. zurg und das Plugin lesen nur deine Bibliothek, daher begrenzt die Anzahl gleichzeitiger Downloads des Tarifs sie nicht. [TorBox mit zurg](../providers/torbox.md) enthält die Details.

### Wird irgendetwas auf meine Festplatte heruntergeladen? {#does-anything-download-to-my-disk}

Nein. Jellyfin liest jede Datei von TorBox über zurg oder das Plugin, während sie abgespielt wird.

### Kann ich TorBox und Real-Debrid gleichzeitig nutzen? {#can-i-use-torbox-and-real-debrid-together}

Ja. zurg legt jeden Account in denselben Ordnern `movies` und `shows` ab. Mit den Plugins installierst du für jeden Dienst eines. **RD zurg** ist das für Real-Debrid.

### Und Plex? {#what-about-plex}

Dieselben zurg-Ordner funktionieren im Plex Media Server: siehe [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md), und gib im Installer `2` für TorBox ein. Ohne Plex-Server zeigt rex die Bibliothek in jeder Plex-App an: siehe [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md).
