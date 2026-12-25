# Wie kann ich Usenet in Plex streamen, ohne etwas herunterzuladen? {#how-can-i-stream-usenet-in-plex-without-downloading}

Verwende **zurg**. Lege eine NZB-Datei in zurgs Ordner `nzbs`. Innerhalb von ein oder zwei Sekunden taucht das Release im Ordner `movies` oder `shows` von zurg auf. Plex liest es von dort wie eine Datei auf der Festplatte. Wenn du auf Wiedergabe drückst, lädt zurg nur die Teile für diesen Abschnitt des Films von deinem Usenet-Anbieter. Nichts wartet auf einen Download. Du brauchst keinen Downloader wie SABnzbd oder NZBGet, und ein 60-GB-Release braucht keine 60 GB Speicherplatz auf der Festplatte. Usenet ist in den Nightly-Builds von zurg für [DMM-Sponsoren](../../guides/sponsorship.md) enthalten.

Außer zurg brauchst du zwei Dinge. Ein **Usenet-Anbieter**-Konto, bei dem die Dateien liegen. Und **NZBs**, die angeben, wo sich jedes Release befindet. Der Tab **Usenet** in DMM findet NZBs für jeden Film und jede Serie, daher ist ein Indexer optional. Neu bei dem Thema? [Usenet für Einsteiger](../../guides/usenet-for-beginners.md) erklärt die einzelnen Teile.

Kein Usenet-Konto? Über den Tab **Usenet** in DMM kannst du ein Release auch mit **Send** an dein Real-Debrid-Konto senden. Es wird dann wie der Rest deiner Real-Debrid-Bibliothek abgespielt, entweder mit [zurgs kostenloser Version](mount-real-debrid.md) oder [in Plex](../../guides/real-debrid-plex.md).

[Vergleiche NZBDav und andere Usenet-Reader](../../guides/nzbdav-alternatives.md) hinsichtlich erster Lesezugriffe, Sprünge im Video (Seeks) und anhaltender Geschwindigkeiten.

## Die Einrichtung ansehen {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Auf YouTube ansehen, auf [Englisch](https://youtu.be/VMk6CyNWWF0) oder [brasilianischem Portugiesisch](https://youtu.be/Xk5gSjRNwxk).

## Was du brauchst {#what-you-need}

- **Eine Sponsoring-Mitgliedschaft.** Werde auf [gatekeeper](https://gatekeeper.debridmediamanager.com/) Sponsor. Dann hat dein GitHub-Konto Zugriff auf zurgs Nightly-Version.
- **Ein Usenet-Anbieterkonto**: dessen Serveradresse, Benutzername, Passwort und wie viele Verbindungen dein Tarif erlaubt.
- **Plex Media Server auf demselben Rechner wie zurg**, da Plex die Dateien aus zurgs Ordnern liest.

## 1. zurg mit deinem Usenet-Konto installieren {#1-install-zurg-with-your-usenet-account}

Jede Setup-Seite beginnt mit einem einzeiligen Installer: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) oder [Docker](../setup/docker.md). Wenn er `Choose one or more providers in priority order:` fragt, tippst du `4` für **Usenet (NZB)**. Danach fragt er nach:

| Er fragt | Du tippst |
|---|---|
| `Usenet server host:` | Den Server deines Anbieters, zum Beispiel `news.example.com` |
| `Usenet username:` | Deinen Usenet-Benutzernamen |
| `Usenet password` | Dein Passwort. Es bleibt beim Tippen verborgen. |
| `Usenet port [563]:` | Drück Enter. `563` ist der verschlüsselte Port. |
| `Usenet connections [8]:` | Die Anzahl der Verbindungen, die dein Tarif erlaubt. zurg liest mit dieser Anzahl, also wird die Wiedergabe bei einem niedrigen Wert langsam. |

Hast du schon ein debrid-Konto in zurg? Dann tippst du beides ein, zum Beispiel `1,4` für Real-Debrid und Usenet. Beide landen in denselben Ordnern `movies` und `shows`.

Wenn zurg startet, prüft es dein Usenet-Konto. Kann es sich nicht anmelden, steht im Log `Cannot reach the news server for nzb:` und der Grund dahinter.

## 2. Eine NZB hinzufügen {#2-add-an-nzb}

1. Auf [DMM](https://debridmediamanager.com) öffnest du einen Film oder eine Serie und drückst auf den Tab **Usenet**.
2. Drücke auf das Dateisymbol am Ende einer Zeile. Damit wird die NZB gespeichert, benannt nach dem Release.
3. Kopiere die Datei in den Ordner `nzbs` im zurg-Ordner. Bei Docker liegt `nzbs` neben der Compose-Datei.

Das Log von zurg zeigt `Loaded NZB <name>: <n> files`, und das Release taucht unter `movies` oder `shows` auf.

Lege NZBs direkt in `nzbs` ab. zurg überspringt Unterordner und `.nzb.gz`-Dateien. Mehr zur Benennung und zu ungewöhnlichen Releases steht unter [NZB-Dateien hinzufügen](usenet.md#3-add-nzb-files).

## 3. Ordner in Plex hinzufügen {#3-add-the-folders-in-plex}

Füge den Ordner `movies` von zurg in Plex als Bibliothek **Movies** hinzu und den Ordner `shows` als Bibliothek **TV Shows**, und lass zurg Plex über neue Veröffentlichungen informieren. [Eine Real-Debrid-Bibliothek in Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) enthält beide Schritte. Für Usenet sind sie genau gleich.

## 4. Sonarr und Radarr es holen lassen (optional) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **zurg agiert als SABnzbd.** Sonarr und Radarr schicken ihm die NZB, und die Version wird ohne jeglichen Download importiert. Siehe [Sonarr & Radarr für Usenet](sonarr-radarr.md).
- **DMM ist der Indexer.** Der Newznab-Feed von DMM durchsucht Usenet für Sonarr, Radarr und Prowlarr mit deinem DMM-API-Key. Siehe [Welchen Indexer soll ich in Sonarr und Radarr verwenden](../../dmm/sonarr-radarr-indexer.md).
- **Oder zurg sucht selbstständig.** Wenn du deinen DMM-API-Key in der Konfiguration von zurg hinterlegst, holt zurg alles, worauf du in DMM **Want** drückst. Siehe [DMM-Wunschliste](dmm-wanted.md).

## Wenn etwas nicht stimmt {#when-something-is-wrong}

| Was du siehst | Was du tun solltest |
|---|---|
| zurg-Log: `Cannot reach the news server for nzb: ...` | zurg kann sich nicht bei deinem Anbieter anmelden. Prüfe die Serveradresse, den Benutzernamen und das Passwort. Port `563` gehört zu TLS, Port `119` ohne. |
| zurg-Log: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | Die NZB wurde gelesen, aber zurg kann deinen Anbieter nicht erreichen, um sie abzuspielen. Korrigiere den Account so wie in der Zeile darüber. |
| Dein Anbieter lehnt Verbindungen ab, zum Beispiel `502 Too many connections` | zurg nutzt mehr Verbindungen, als dein Tarif erlaubt, oder eine andere App verwendet denselben Login. Senke `connections` in `config.yml` auf die Zahl deines Tarifs. |
| Nach dem Kopieren einer Datei erscheint keine `Loaded NZB`-Zeile | Die Datei liegt in einem Unterordner, endet auf `.nzb.gz` oder liegt nicht im zurg-Ordner `nzbs`. Verschiebe sie direkt in `nzbs`. |
| Ein Release erscheint mit einem zufälligen Namen, etwa einer Reihe aus Buchstaben und Ziffern | zurg benennt ein Release nach seiner NZB-Datei. Benenne die `.nzb` in den Release-Namen um. Der Usenet-Tab von DMM speichert sie direkt unter dem richtigen Namen. |
| Die Wiedergabe ruckelt oder eine Lücke spielt stumm ab | Teile des Releases fehlen bei deinem Anbieter. zurg baut sie neu, wenn der Post Reparaturdateien hat. Ein zweiter Anbieter behebt die meisten dieser Probleme: siehe [einen zweiten News-Server](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex findet nichts | Prüfe, ob das Release im Ordner `movies` oder `shows` von zurg liegt, und drücke dann in Plex auf **Scan Library Files**. |

Die vollständige Tabelle findest du unter [Usenet mit zurg](usenet.md#troubleshooting). Immer noch festgefahren? Frag im Forum **zurg-support** auf [Discord](https://discord.com/invite/7u4YjMThXP) nach. [Hilfe bekommen](../../guides/remote-help.md) erklärt, was du mitschicken solltest.

## Fragen {#questions}

### Brauche ich SABnzbd oder NZBGet? {#do-i-need-sabnzbd-or-nzbget}

Nein. zurg spielt die Veröffentlichung direkt von deinem Anbieter ab. Für Sonarr und Radarr meldet sich zurg als SABnzbd.

### Wie viel Speicherplatz brauche ich? {#how-much-disk-does-it-need}

Sehr wenig. zurg hält einen kleinen Cache mit kürzlich gelesenen Teilen vor, standardmäßig 512 MB. Es speichert nie ganze Releases.

### Brauche ich einen Indexer? {#do-i-need-an-indexer}

Für den Anfang nicht. Im Tab **Usenet** von DMM findest du NZBs für jeden Film und jede Serie. Auch jeder eigene Newznab-Indexer funktioniert.

### Funktioniert es mit Jellyfin, Emby oder Infuse? {#does-it-work-in-jellyfin-emby-or-infuse}

Ja. Beide lesen dieselben `movies`- und `shows`-Ordner. Für Jellyfin allein [richte das NZB-zurg-Plugin ein](usenet-jellyfin.md) ohne Mount.

### Kann ich es ohne Plex-Server ansehen? {#can-i-watch-it-without-a-plex-server}

Ja, mit rex. Jede Plex-App sieht es als Plex-Server, und zurg schickt ihm deine Usenet-Bibliothek. Siehe [Deine debrid-Bibliothek auf dem Fernseher in Plex ansehen](../../rex/debrid-plex-tv.md).
