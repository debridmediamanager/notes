# Wie schaue ich meine debrid-Bibliothek auf meinem Fernseher in Plex, ohne dass ein Plex-Server die Dateien speichert? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

**rex** verwenden. Es ist ein Medienserver, der keine Dateien besitzt. Die Plex-App auf deinem Fernseher, Handy oder Computer sieht rex als einen weiteren Plex-Server mit Postern, Staffeln und Weiterschauen. Eine **Quelle** sagt rex, was in deiner Bibliothek liegt, und liefert jede Datei aus. rex streamt diese Datei von der Quelle, wenn du auf Play drückst. Auf rex selbst wird nichts gespeichert, und es gibt kein Laufwerk zum Einbinden. rex ist für die persönliche Nutzung kostenlos.

Für eine debrid-Bibliothek ist die Quelle meistens **zurg**. zurg liest deine Real-Debrid-, TorBox-, AllDebrid-, Premiumize-, Debrid-Link-, Offcloud- oder Usenet-Bibliothek und schickt sie an rex. Das nächtliche Build von zurg, das dies erledigt, kommt mit einem [DMM-Sponsoring](../guides/sponsorship.md). zurg ist nur eine Quelle unter mehreren: rex nimmt [jede App, die seine Feed-API spricht](any-source.md), und [rex-stremio](stremio.md) füllt rex kostenlos aus Stremio-Addons.

![zurg registriert sich bei rex und schickt ihm die Bibliothek. Plex-Apps spielen über rex ab, das jede Datei von zurg liest](../assets/rex/how-it-fits.svg)

## Was du brauchst {#what-you-need}

| Du brauchst | Warum |
|---|---|
| Ein Rechner, der dauerhaft läuft: Linux, macOS oder 64-Bit-Windows | rex und zurg laufen dort. Dein Fernseher führt nur die Plex-App aus |
| 1 GB RAM | rex speichert keine Medien. Seine Bibliothek liegt in einer einzigen Datenbankdatei, `rex.db` |
| Ein debrid-Konto oder ein Usenet-Anbieter | Dort liegen deine Filme und Serien |
| Eine [Sponsorschaft](https://gatekeeper.debridmediamanager.com/) | Für zurgs Nightly. rex selbst kostet nichts |
| Ein neues, kostenloses Plex-Konto, nur für rex angelegt | rex holt Titel und Poster von Plex, sobald es in einem Konto ist. Von dort teilst du es mit deinem eigenen Konto |
| Die Plex-App auf deinem Fernseher | rex wurde mit Plex für Apple TV abgespielt. Die Plex-Apps für Android TV, Google TV, Roku und Smart-TVs sind noch nicht getestet. Siehe [Welche Plex-Apps funktionieren?](faq.md#which-plex-apps-work) |

Kein Computer? [rex für Android](android.md) betreibt rex kostenlos auf einer Android-TV-, Google-TV- oder Fire-TV-Box. Für Sponsoren verbindet zurg+rex, ein Plex-Server auf deinem Handy, außerdem deine debrid- und Usenet-Bibliothek mit rex: siehe [zurg+rex für Android](../zurg/guides/android.md).

## So richtest du es ein {#how-to-set-it-up}

[rex mit zurg](with-zurg.md) führt dich Schritt für Schritt durch die Einrichtung und zeigt dir nach jedem Schritt, was du sehen solltest. Kurz gesagt:

1. **Installiere zurg** und gib ihm dein debrid-Konto. [Schritt 1](with-zurg.md#step-1-install-zurg).
2. **Installiere rex** auf demselben Rechner oder einem anderen in deinem Netzwerk. [Schritt 2](with-zurg.md#step-2-install-rex).
3. **Füge rex einem neuen Plex-Konto hinzu** und teile es mit deinem eigenen. [Schritt 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Richte zurg auf rex aus** mit einer Zeile in zurgs Konfiguration, `rex_url`. zurg schickt rex seine Bibliothek und danach jede Änderung. [Schritt 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Öffne die Plex-App auf deinem Fernseher.** rex steht neben deinen anderen Servern, mit **Movies** und **TV Shows**. [Schritt 5](with-zurg.md#step-5-watch-something).

Lieber Container unter Linux? [rex in Docker betreiben](with-zurg.md#run-rex-in-docker) macht dasselbe.

## Was du sehen solltest {#what-you-should-see}

Nach Schritt 4 zeigt das rex-Log, dass zurg eintrifft und jeder Titel benannt wird:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` bedeutet, dass zurg die Details dieser Datei noch nicht gelesen hat. Sie werden einen Moment später geschickt. Eine große Bibliothek füllt sich über mehrere Stunden, und jeder Titel erscheint, sobald er ankommt. Alles, was du später in deinem debrid-Konto hinzufügst, egal ob über [DMM](../dmm/index.md) oder anderswo, erscheint von selbst.

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was zu tun ist |
|---|---|
| Titel zeigen Dateinamen und keine Poster | rex ist noch nicht mit einem Plex-Konto verbunden. Mach [Schritt 3](with-zurg.md#step-3-add-it-to-a-plex-account). Bereits gesendete Titel bekommen ihren Namen, sobald der Claim durch ist. |
| Das rex-Log zeigt `held ... no media_info yet` und die Bibliothek bleibt leer | zurg liest noch deine Bibliothek. Warte, bis es fertig ist. |
| Das rex-Log zeigt `waiting for a claim` | Mach [Schritt 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| rex protokolliert nie `SOURCES zurg registered` | zurg hat keine `rex_url`, die URL hat einen Tippfehler, oder zurg ist veraltet. Siehe [Schritt 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| rex ist auf deinem Fernseher in der Plex-App nicht zu sehen | Der Fernseher muss im selben Heimnetzwerk wie rex sein und mit dem Konto angemeldet sein, mit dem rex geteilt wird. Siehe [Schritt 5](with-zurg.md#step-5-watch-something). |

Die Seite [Wenn etwas nicht stimmt](with-zurg.md#when-something-is-wrong) zu rex mit zurg enthält die vollständige Liste. Du kommst nicht weiter? Frag im Forum **rex-support** auf [Discord](https://discord.com/invite/7u4YjMThXP). [Hilfe holen](../guides/remote-help.md) erklärt, was du angeben solltest.

## Fragen {#questions}

### Brauche ich noch Plex Media Server? {#do-i-still-need-plex-media-server}

Nein. rex übernimmt für diese Bibliothek seinen Platz. Du kannst Plex Media Server für lokale Dateien behalten und beide parallel laufen lassen: siehe [Von Plex zu rex wechseln](from-plex.md).

### Brauche ich rclone oder ein gemountetes Laufwerk? {#do-i-need-rclone-or-a-mounted-drive}

Nein. rex liest jede Datei über dein Netzwerk von zurg. Nur der Plex Media Server muss den Ordner von zurg eingebunden haben.

### Brauche ich Plex Pass? {#do-i-need-plex-pass}

Nein. Unterwegs abspielen und Videos konvertieren funktioniert auch mit kostenlosen Konten. Siehe [Brauche ich Plex Pass?](faq.md#do-i-need-plex-pass)

### Spielt es 4K, HDR und Dolby Vision ab? {#does-it-play-4k-hdr-and-dolby-vision}

Ja. rex gibt die Datei der App so weiter, wie sie ist. Kann der Fernseher sie nicht abspielen, wandelt rex sie um, sofern FFmpeg eingerichtet ist. Siehe [die FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Funktioniert es mit Usenet? {#does-it-work-with-usenet}

Ja, über zurg. Richte zurg für Usenet mit [Usenet in Plex streamen](../zurg/guides/usenet-plex.md) ein und verbinde es genauso mit rex.

### Ist das sicher für mein Plex-Konto? {#is-it-safe-for-my-plex-account}

Rex ist nicht von Plex. Registriere es auf einem neuen, kostenlosen Plex-Konto und teile es mit deinem eigenen, wie in Schritt 3 beschrieben. Siehe [Ist mein Plex-Konto gefährdet?](faq.md#is-my-plex-account-at-risk)
