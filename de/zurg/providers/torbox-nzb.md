# TorBox gehostetes Usenet {#torbox-hosted-usenet}

`type: torbox_nzb`

Mit einem TorBox-Pro-Tarif übernimmt TorBox den Usenet-Teil für dich. zurg schickt die `.nzb`-Dateien aus seinem Watch-Verzeichnis an dein TorBox-Konto. TorBox holt jedes Release, repariert es und liefert es wie jeden anderen TorBox-Download aus. zurg zeigt das, was TorBox geholt hat, im Mount neben allem anderen. Du brauchst kein News-Server-Konto, und auf deinem Rechner werden keine Usenet-Artikel dekodiert.

Das hier ist nicht [der News-Server von TorBox](torbox-news-server.md). Das ist ein Login für das `nzb`-Backend, das die Artikel selbst liest und auf [Usenet](usenet.md) beschrieben wird. Es ist auch kein `torbox`-Eintrag. Der listet deine Torrents auf, und die Seite [TorBox](torbox.md) erklärt ihn.

## Was du brauchst {#what-you-need}

- **Ein TorBox Pro-Abo.** Ein niedrigerer Tarif nimmt keine NZBs an.
- **Dein TorBox-API-Key** von [torbox.app/settings](https://torbox.app/settings).
  Es ist derselbe Key, den ein `torbox`-Eintrag verwendet.
- **Eine aktuelle zurg-Nightly.** Nightlies setzen eine aktive Sponsoring-Mitgliedschaft voraus.
- **Ein normaler Host.** zurg+rex Android, ein Plex-Server auf deinem Handy, hat kein `torbox_nzb`-Backend. Auf einem Android-Gerät spielst du TorBox-gehostete NZBs stattdessen über DMMs TorBox Cast oder das Kodi-Addon ab.

## Konfigurieren {#configure-it}

Der Eintrag nimmt ein `token`; es gibt keinen `nntp`-Block. `watchlist` kann darin nicht gesetzt werden, weil ein NZB-Konto keine Torrents hinzufügen kann.

```yaml
providers:
  - type: torbox_nzb
    token: YOUR_TORBOX_API_KEY
    cached_only: false   # true: TorBox takes only NZBs it already holds
```

Bei einer frischen Container-Installation speicherst du zuerst deinen Schlüssel in `~/zurg/secrets/torbox`, danach liest das Setup ihn ein.

```bash
cd ~/zurg
docker compose run --rm zurg setup \
  --no-service --skip-downloads --mount-path /zurg_mnt/zurg \
  --provider torbox_nzb \
  --torbox-token-file /config/secrets/torbox
```

Bei einer Installation, die bereits eine `config.yml` hat, kannst du auch **Add provider** im Dashboard unter `http://localhost:9999/config/` verwenden und `torbox_nzb` auswählen. Starte zurg in beiden Fällen neu.

```bash
docker compose restart zurg
```

## So kommen NZBs rein {#how-nzbs-get-in}

Alles, was in einem `nzb`-Eintrag ankommt, läuft bei diesem hier auf die gleiche Weise ab. DMMs TorBox-Aktion ist der einzige Weg, der zurg umgeht.

- **Der Watch-Ordner.** Lege eine Datei in `nzbs/` neben der Konfiguration ab (`~/zurg/nzbs/` auf dem Host, `/config/nzbs/` im Container). zurg schickt sie an TorBox.
- **Sonarr und Radarr** über den SABnzbd-kompatiblen Endpunkt von zurg. Siehe [Sonarr and Radarr for Usenet](../guides/sonarr-radarr.md).
- **Acquisition.** Newznab-Indexer, DMM Wanted und Watchlists laden darüber herunter. Siehe [Acquisition](../guides/acquisition.md).
- **DMMs TorBox-Aktion** bei einem Usenet-Ergebnis schickt die NZB direkt an TorBox. Die Release-Liste erscheint auch in zurg, aber zurg hat dafür keine NZB gespeichert. Deshalb kann der Reparatur-Button sie nicht erneut holen, sobald TorBox sie verwirft.

Ein Post, den TorBox nicht abrufen kann, wird an Sonarr oder Radarr als fehlgeschlagener Download gemeldet. Der Client setzt das Release auf die Blockliste und sucht erneut.

## Was sich von `nzb` unterscheidet {#what-differs-from-nzb}

- **Kein Newskonto.** Hier gibt es kein Verbindungskontingent, das man berechnen müsste, und keine Aufbewahrungsdauer der Provider, die man abwägen müsste. Was sich von einem Posting abrufen lässt, entscheidet der eigene Spool von TorBox.
- **Hier werden keine Artikel dekodiert.** TorBox lädt das ganze Release. Artikelabruf, PAR2-Reparatur, der Artikel-Cache und Artikelprüfungen entfallen. Der Festplatten-Cache für dekodierte Archive bleibt bestehen. Ob ein Grab gelungen ist, wird daran geprüft, ob TorBox es abgerufen hat.
- **Ein 30-Tage-Cache.** Ein Release, das jemand anderes bereits auf TorBox abgerufen hat, ist sofort bereit. TorBox entfernt ein Release 30 Tage nachdem es TorBox gecacht hat. Der Reparatur-Button im Dashboard lädt es erneut herunter, indem er seine NZB noch einmal postet. Bewahre die Dateien deshalb in `nzbs/` auf. zurg postet nie von allein erneut, weil TorBox unbeaufsichtigte erneute Downloads als Missbrauch wertet.
- **Deine eigenen Downloads bleiben erhalten.** Seit dem nächtlichen Build vom 28. Dezember 2026 löscht das Entfernen eines Releases oder seiner NZB aus `nzbs/` auch den Download, den das Posting von zurg bei TorBox angelegt hat. Ein Download derselben NZB, der schon vorher auf dem Konto war, bleibt erhalten und wird ab dann als das aufgeführt, was er ist. zurg listet vor jedem Posting das Konto und dessen Warteschlange auf, um beide auseinanderzuhalten. Wenn zurg sie nicht unterscheiden kann, löscht es den Download erst, nachdem er fehlgeschlagen oder abgelaufen ist. Einer, der funktioniert, bleibt erhalten und belegt seinen Platz bzw. seinen Slot auf dem Konto, bis du ihn bei TorBox selbst löschst. Das gilt für NZBs, die eine ältere zurg-Version gepostet hat, und für einen Download, der vor dem Start in der Warteschlange von TorBox wartete. Das Log nennt jeden einzelnen Download, der erhalten bleibt.
- **Ein Slot pro laufender NZB.** Ein Posting, das TorBox noch abruft, belegt einen der aktiven Slots deines Tarifs. Ein `torbox`-Eintrag mit demselben Schlüssel nutzt dieselben Slots für seine Torrents.
- **60 Postings pro Stunde.** TorBox nimmt pro Schlüssel so viele neue NZBs pro Stunde an. Ein großer Rückstau, etwa ein volles `nzbs/` beim ersten Start, wird über mehrere Stunden abgearbeitet.

## Nur das übernehmen, was TorBox bereits hat {#taking-only-what-torbox-already-holds}

`cached_only` ist standardmäßig ausgeschaltet, und TorBox holt jede NZB, die es bekommt. Mit `cached_only: true` wird jede NZB mit TorBox' `add_only_if_cached` gepostet, sodass TorBox nur ein Release annimmt, das es bereits vorliegen hat. Dieses ist sofort bereit, sobald TorBox seine Dateien auflistet. Bei einem Fehlschlag legt TorBox nichts an: kein Download, kein Warteschlangeneintrag, kein Platz. Das Release erscheint als fehlgeschlagen mit "not cached: TorBox does not have this NZB cached and cached_only is on". Sonarr und Radarr sehen in der SABnzbd-Historie einen fehlgeschlagenen Download, setzen ihn auf die Blockliste und suchen erneut. Die Beschaffung geht mit ihrem nächsten Release weiter und hält den Fehlschlag aus dem, was sie DMM über das Release mitteilt, heraus. Eine NZB, die du selbst in `nzbs/` abgelegt hast, bleibt als fehlgeschlagen gelistet. Ein Fehlschlag wird nicht erneut gepostet, bis sich die Datei ändert oder zurg neu startet, denn er kostet trotzdem einen der 60 Posts pro Stunde. Der Reparieren-Button im Dashboard postet immer ohne das Flag, weil er dafür da ist, dass TorBox ein Release erneut holt.

## Ein NZB-Konto pro Instanz {#one-nzb-account-per-instance}

Eine Instanz nimmt entweder einen `nzb`-Eintrag oder einen `torbox_nzb`-Eintrag, niemals beide. Beide würden jede Datei in `nzbs/` auflisten. Um beide zu betreiben, gib der anderen Art eine eigene Instanz mit eigenem Arbeitsverzeichnis. Mit `dmm_api_key` bei beiden [schaltest du die `dmm-wanted`-Quelle bei einer davon aus](../guides/dmm-wanted.md#two-zurgs-on-one-key), sonst wird jeder Wanted-Titel doppelt abgerufen. Beide können neben deinen Debrid-Konten laufen.

Das Stremio-Addon von zurg schickt seine Auswahl an das NZB-Konto, das die Instanz hat. Bei `torbox_nzb` startet eine Version, die TorBox bereits vorliegen hat, innerhalb der Wartezeit des Addons, solange kein anderer NZB-Post wartet. Eine nicht gecachte Version muss zuerst bei TorBox fertig werden, und das dauert länger, als ein Player wartet.

## Prüfen, ob es funktioniert hat {#check-it-worked}

```bash
curl -sS -X POST http://localhost:9999/api/providers/torbox_nzb/test
ls /zurg_mnt/zurg/__all__/
curl -s http://localhost:9999/http/__torbox_nzb__/ | head
```

Bei nur einem Konto wird der eigene Ordner aus der Root-Auflistung des Mounts ausgelassen. Deshalb zeigt der Mount dieselben Dateien unter `__all__`. Der Verzeichnisname richtet sich nach dem Namen des Eintrags, und der ist standardmäßig sein Typ.
