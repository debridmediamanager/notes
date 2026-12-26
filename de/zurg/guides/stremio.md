# Das Stremio-Addon {#the-stremio-addon}

zurg kann Stremio als Addon antworten. Stremio fragt nach einer IMDb-ID. zurg durchsucht deine Newznab-Indexer und holt die NZB der gewählten Veröffentlichung ins Usenet-Backend. Danach wird sie wie jede andere zurg-Veröffentlichung abgespielt und repariert. Alles, was so abgespielt wird, landet auch in der Bibliothek und erscheint in Plex.

## Konfiguration {#configuration}

Das Addon braucht einen NZB-Account, `nzb` oder
[`torbox_nzb`](../providers/torbox-nzb.md), der die Daten ausliefert, dazu mindestens einen Indexer. Mit `torbox_nzb` startet eine Veröffentlichung, die TorBox bereits hat, innerhalb der Wartezeit des Addons, sofern kein anderer NZB-Post wartet. Eine noch nicht gecachte Veröffentlichung muss zuerst auf TorBox fertig werden, und das dauert länger, als ein Player wartet.

```yaml
stremio:
  enabled: true
  # token: ""            # generated and kept in data/stremio-token when empty
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_KEY
    - name: second-indexer
      url: https://second-indexer.example
      api_key: YOUR_KEY
      api_path: /api/v1/api   # for an indexer that 404s the default /api
```

Alles davon findest du auf der Konfigurationsseite unter **Stremio Addon**: den Schalter, die Indexer-Liste und das Ergebnislimit. Die Addon-URL wird dort mit einer Kopierschaltfläche angezeigt, gebaut aus der Adresse, unter der du das Dashboard geöffnet hast. Diese Adresse solltest du verwenden: siehe [Installation auf einem anderen Gerät](#installing-it-on-another-device).

Die Karte **Stremio Addon** auf der Konfigurationsseite zeigt die Addon-URL. Der Token wird nie protokolliert. Wenn `stremio.token` leer ist, erzeugt zurg einen und speichert ihn in `data/stremio-token`:

```
<zurg>/stremio/<token>/manifest.json
```

Füge sie in Stremio ein (Addons → das Suchfeld akzeptiert eine URL). Der Token im Pfad ist die gesamte Autorisierung. Stremio-Clients senden keine eigene Authentifizierung, deshalb liegen die Routen außerhalb der Basisauthentifizierung, genau wie die Routen des SABnzbd-Endpunkts. Behandle die URL wie ein Passwort: Die erzeugten Wiedergabelinks enthalten deine Indexer-API-Keys, und wer die URL besitzt, kann deine Indexer-Zugriffe und deine Verbindungen zum News-Server nutzen.

## Installation auf einem anderen Gerät {#installing-it-on-another-device}

Stremio akzeptiert ein Addon nur über einfaches `http` auf dem Computer, auf dem Stremio selbst läuft.
Das heißt `http://127.0.0.1` oder `http://localhost` auf dem zurg-Rechner.
Überall sonst braucht es `https`. Ein Fernseher, ein Handy oder ein zweiter Computer zeigt
**failed to load manifest** bei einer `http://`-Adresse an, auch wenn er zurg problemlos erreichen kann.
Das gilt auch für eine LAN-Adresse und eine Tailscale-Adresse. Die Konfigurationsseite
sagt das direkt neben der Addon-URL, wenn du sie über einfaches `http` auf so einer
Adresse geöffnet hast.

zurg liefert selbst kein `https` aus. Stell davor etwas, das das übernimmt.
Öffne dann die Konfigurationsseite über die `https`-Adresse und kopiere die Addon-URL von dort.
zurg baut die Addon-URL und jeden Play-Link aus der Adresse, über die jede Anfrage ankam.
Es gibt keine Einstellung für eine öffentliche URL, und `base_url` wird hier nicht benutzt.
Ein zurg kann gleichzeitig einen Player im LAN und einen von unterwegs bedienen.

Was davor sitzt, muss zurg zwei Dinge sagen. Der Name kommt aus dem
`Host`-Header oder aus `X-Forwarded-Host`. Das Schema kommt aus
`X-Forwarded-Proto: https`. Ohne diesen Header lädt das Addon zwar, aber die Play-
Links kommen als `http://` zurück und die Wiedergabe schlägt fehl. Jede der folgenden Optionen schickt
beides.

Stremio nutzt zwei Pfade. `/stremio/` ist das Addon. `/strm/e/` ist der Ort, an den beim Drücken von
Play der Player für das Video geschickt wird. Beide funktionieren ohne zurgs Passwort, weil
Stremio keines senden kann. Das Token in der Addon-URL schützt sie. Wenn
zurg ins Internet geht, veröffentliche nur diese beiden Pfade. Alles andere ist dein
Dashboard und deine Bibliothek.

### Tailscale Serve

Die einfachste Option, wenn jedes Gerät, auf dem Stremio läuft, Tailscale ausführen kann. zurg
bleibt dabei vom Internet getrennt.

1. Schalte in der Tailscale-Admin-Konsole MagicDNS und HTTPS-Zertifikate ein.
2. Führe das hier auf dem zurg-Rechner aus. Nutze deinen eigenen Port, falls zurg nicht auf 9999 läuft.

   ```bash
   tailscale serve --bg 9999
   ```

   Unter Windows führst du denselben Befehl in PowerShell aus. Wenn er access denied meldet, nimmst du eine als Administrator geöffnete PowerShell. Unter Linux setzt du `sudo` davor, es sei denn, du hast dich selbst zum Tailscale-Operator gemacht (`sudo tailscale set --operator=$USER`). Unter macOS liegt die eigene Kopie der Tailscale-App unter `/Applications/Tailscale.app/Contents/MacOS/Tailscale`, falls `tailscale` mit „not found“ abbricht.

3. Öffne `https://<machine>.<tailnet>.ts.net/config/` und kopiere die Addon-URL aus der **Stremio Addon**-Karte.

Tailscale besorgt das Zertifikat und schickt beide Header. `tailscale serve reset` schaltet es wieder aus.

Ein Gerät, das Tailscale nicht ausführen kann, kann stattdessen Tailscale Funnel nutzen. Funnel legt dieselbe Adresse ins Internet. Veröffentliche nur das, was Stremio braucht.

```bash
tailscale funnel --bg --set-path /stremio http://127.0.0.1:9999/stremio
tailscale funnel --bg --set-path /strm/e http://127.0.0.1:9999/strm/e
```

Die Config-Seite liegt nicht unter dieser Adresse. Kopiere die Addon-URL von der Seite, so wie du sie normalerweise öffnest, und ersetze den Anfang durch `https://<machine>.<tailnet>.ts.net`. Tailscale begrenzt die Bandbreite eines Funnels. Ein 4K-Remux kann dann ruckeln.

### Dein eigener Reverse Proxy {#your-own-reverse-proxy}

Schon einen Reverse Proxy mit einer Domain und einem Zertifikat am Laufen? Dann füg zurg einfach dort hinzu.
Caddy behält den `Host`-Header bei und schickt `X-Forwarded-Proto` selbst mit.
Damit werden nur die zwei Stremio-Pfade veröffentlicht, sonst nichts.

```
zurg.example.com {
    handle /stremio/* {
        reverse_proxy 127.0.0.1:9999
    }
    handle /strm/e/* {
        reverse_proxy 127.0.0.1:9999
    }
    handle {
        respond 404
    }
}
```

nginx schickt keinen der beiden Header, außer du forderst beide ausdrücklich an.

```nginx
location ~ ^/(stremio|strm/e)/ {
    proxy_pass http://127.0.0.1:9999;
    proxy_set_header Host $http_host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_buffering off;
}
```

Setz das in den `server`-Block, der bereits auf 443 mit deinem Zertifikat lauscht. `proxy_buffering off` sorgt dafür, dass der Videostream direkt durchgeleitet wird und nicht über die Puffer von nginx läuft.

### Cloudflare Tunnel

Ein benannter Tunnel gibt zurg eine `https`-Adresse auf einer Domain, die du bei Cloudflare hast, ohne dass du einen Port öffnen musst. Cloudflare behält den `Host`-Header bei und setzt `X-Forwarded-Proto` selbst. Leite in der `config.yml` des Tunnels nur die Stremio-Pfade weiter.

```yaml
ingress:
  - hostname: zurg.example.com
    path: ^/(stremio|strm/e)/
    service: http://127.0.0.1:9999
  - service: http_status:404
```

Zwei Dinge solltest du vorher wissen. Cloudflare bricht eine Anfrage nach 100 Sekunden ab. Der erste Start eines Releases kann länger dauern. Drück einfach nochmal auf Play, dann läuft es. Und die Nutzungsbedingungen von Cloudflare erlauben, dass Konten eingeschränkt werden, die ohne bezahlten Tarif viel Video über ihr Netz schicken. Jeder Play-Vorgang läuft durch den Tunnel.

## Was beim Abspielen passiert {#what-a-play-does}

Einen Stream auszuwählen ist ein Grab: zurg lädt die NZB vom Indexer herunter und legt sie in
`nzbs/` ab (mit denselben Namensregeln wie der SABnzbd-Endpoint, sodass ein Release, das zweimal gegrabbt wird, oder schon von einem *arr gegrabbt wurde,
gefunden und nicht doppelt angelegt wird). Dann wartet zurg, bis die Bibliothek es auflistet, und leitet den Player
auf den signierten Endpoint `/strm/e/` um, über den jede `.strm`-Datei bereits abspielt:
Range-Reads, Account-Failover, RAR/7z-Innereien.

Der erste Abspielvorgang eines Releases dauert deshalb länger als ein Debrid-Stream. Die NZB muss geholt und geparst werden, und das Lesen aus einem Archiv muss erst erfolgen. Das dauert typischerweise ein paar Sekunden, bei einem verschleierten Post, dessen Namenspass laufen muss, bis zu ein oder zwei Minuten. Ein Abspielen, das länger dauert als die Wartezeit, antwortet mit 503 und einem Retry-After. Wenn du erneut auf Play drückst, landet es auf dem schnellen Pfad. Jeder weitere Abspielvorgang ist sofort da.

Ein Release, das aufgelistet wird und sich dann als nicht abspielbar erweist, meist weil es vom Spool gefallen ist und der News-Server-Check jede Datei als kaputt markiert hat, ist nicht das Ende des Klicks. Die Play-URL trägt die Anfrage, für die sie erzeugt wurde. zurg rankt die Releases des Titels also neu und probiert die Zeilen nach der gewählten aus, jeweils über denselben Grab-und-Listen-Pfad. Das erste Release, das abspielt, ist das, wohin der Player umgeleitet wird. zurg geht durch die gesamte Antwort und nicht nur durch die Zeilen, die die Liste gerendert hat. `max_results` gibt an, wie viel jemand scrollen möchte. Wenn das auch die Wiederherstellung begrenzt, könnte ein Titel, der zehn Zeilen tief angezeigt wird, nur neun versuchen, egal wie viel die Suche schon gefunden hat. Die Zeilen *nach* der Auswahl sind absichtlich so gewählt: Sie haben dieselbe Auflösung und sind kleiner, oder sie haben die Auflösung darunter. Es wird nie ein größeres Release probiert, das der Nutzer übergangen hat. Ein Fallback, der selbst noch ingestiert wird, antwortet mit demselben 503. Wenn du erneut auf Play drückst, ist es aufgelöst: Das abgelehnte Release wird sofort abgelehnt, und der Fallback wird auf dem schnellen Pfad gefunden. Nur diese letzte Ablehnung fällt durch, ein 503 nie. Jeder Versuch kostet einen Indexer-Grab und bleibt wie jeder andere Grab als Release in der Bibliothek. Deshalb ist die Kette durch ein Zeitbudget von fünfundzwanzig Sekunden und eine Notbremse von sechs Versuchen begrenzt. Das Budget ist der eigentliche Regler, weil die Versuche nicht gleich viel kosten. Ein Release, das vom Spool gefallen ist, wird in unter einer Sekunde abgelehnt. Eines, das ingestiert wird und erst ein Archiv öffnet, bevor es sich als leer erweist, kann dagegen allein den Großteil des Budgets verbrauchen. Wenn jede versuchte Zeile abgelehnt wird, lautet die Antwort wie immer 404. Jeder Fallback wird auf Info-Level geloggt, mit dem abgelehnten Release und dem Release, das als Nächstes versucht wird.

Gemessen an drei anderen Usenet-basierten Stremio-Addons am 7. September 2026: stremio-addon-findings-2026-09-07.md.
Die Kurzfassung: Das Limit pro Auflösung hat das behoben, was die vorherige Runde gefunden hatte, aber die Abdeckung hat sich trotzdem halbiert. Ein Bucket mit fünf Einträgen hat keinen Ausweg, wenn sein erster abspielbarer Eintrag ein Release ist, das vom Spool gefallen ist. Der Fallback oben ist der erste Fix aus dieser Runde. Der Bucket ist seitdem von fünf auf zehn gewachsen.

## Suchverhalten {#search-behaviour}

- Filme suchen mit `t=movie`, Episoden mit `t=tvsearch` und `season`/`ep`, beides über `imdbid` — als reine Ziffern, weil mehrere Indexer bei der `tt`-Form null Ergebnisse liefern.
- Jeder Indexer wird nach `search_limit` Releases gefragt (Standard 100). Alle folgenden Grenzen wählen aus dem, was so angefragt wurde, diese Zahl ist also die Obergrenze der Antwort.
- Die Indexer werden parallel abgefragt; verweigert einer (ein Burst-Limit, ein toter Key), kostet das nur dessen Ergebnisse, nicht die ganze Liste. Verweigerungen werden pro Indexer protokolliert.
- Ergebnisse werden nach Releasenamen dedupliziert, zuerst nach Auflösung und dann nach Größe sortiert und *pro Auflösung* auf `max_results` (Standard 10) begrenzt. Die Begrenzung zählt pro Auflösung, weil die Sortierung mit 2160p beginnt: Ein beliebter Titel hat unter der Größenobergrenze mehr UHD-Releases, als jede Begrenzung zulässt. Würde über die ganze Liste gezählt, bekäme jeder beliebte Titel nur Remuxe, egal was die Suche sonst noch gefunden hat.
- Was jede Auflösung behält, ist eine Verteilung über ihre Größen und nicht ihre größten paar Releases: gleichmäßig verteilte Auswahl vom größten Release bis zum kleinsten, wobei beide immer dabei sind. Behielte man nur die obersten, wären fünf 1080p-Releases fünf Remuxe zwischen 19 und 30 GB, und genau das 4-GB-Encode, das ein Handy oder Laptop direkt abspielt, würde durch die Begrenzung entfernt. Gemessen am 7. September 2026: Drei von zurgs fünfzehn Einträgen für The Shawshank Redemption lagen unter 6 GB, bei vierzig solchen Releases auf denselben Indexern. Die Liste bleibt innerhalb einer Auflösung nach Größe absteigend sortiert. Ein Release, dessen Größe der Indexer nicht angegeben hat, hat auf dieser Achse keinen Platz; es füllt nur den Raum, den die Releases mit Größenangabe übrig lassen.
- Die Beschreibung jedes Streams enthält den Releasenamen, seine Größe, den Indexer, der es gefunden hat, und wie lange es her ist, dass es gepostet wurde — `3d`, `126d`, `2y` —, sofern der Indexer das angegeben hat. Dass Artikel wegen ihres Alters vom News-Server verschwunden waren, war der häufigste Grund für fehlgeschlagene Wiedergaben in der Runde vom 7. September, und das Veröffentlichungsdatum ist das einzige Signal, mit dem Zuschauer solchen Releases ausweichen können.
- Releases, die größer als `max_size_gb` sind, werden vor dem Ranking verworfen, für einen Player, der keine Remuxe verarbeiten kann. Standardmäßig gibt es keine Grenze: Die oben beschriebene Verteilung zeigt ohnehin das kleinste Release jeder Auflösung neben ihren Remuxen. Größen, die der Indexer nicht angegeben hat, bleiben erhalten. Die Grenze wird beim Rendern der Liste angewendet, sodass eine Änderung der Obergrenze auch bei gecachten Titeln sofort wirkt.
- Ergebnisse werden auf der Festplatte zwischengespeichert (`data/stremio-cache/`, eine Datei pro Titel), sodass das erneute Öffnen eines Titels keine Indexer-Anfragen kostet. Diese haben oft ein Tageskontingent, und manche verweigern nach etwa sechs schnellen Anfragen. Wie lange eine Antwort gültig bleibt, richtet sich danach, wie viel die Suche gefunden hat: Eine dünne Liste ist ein Hinweis darauf, dass die Uploads noch eintrudeln oder ein Indexer ausgefallen war. Ein Ergebnis bleibt eine Stunde gültig, zwei bleiben zwei Stunden, bis zu vier; fünf oder mehr gelten als abgeschlossene Antwort und bleiben `cache_hours` gültig (Standard 24 — die einzige konfigurierbare Stufe). Eine leere Antwort wird nie zwischengespeichert. Eine gecachte Stream-Liste enthält unten einen **refresh**-Eintrag, der angibt, wie alt sie ist. Wird dieser Eintrag geöffnet (er öffnet sich im Browser, nicht im Player), wird der Cache für diesen Titel geleert, und beim erneuten Öffnen des Titels wird frisch gesucht. Der Cache übersteht Neustarts, und abgelaufene Einträge räumen sich selbst auf.
- Staffel 0 (Specials) wird abgelehnt, statt falsch gesucht zu werden. Die Abdeckung der ID-Suche hängt vom Indexer ab: Ein Release, das ein Indexer nur über die Textsuche findet, erscheint nicht.
