# DMM Cast zusammen mit Debridio ausprobieren {#try-dmm-cast-alongside-debridio}

Wenn du Debridio nutzt, um Streams zu finden, sobald du einen Titel öffnest, lass es installiert, während du DMM Cast ausprobierst. Mit Cast wählst du auf DMM eine bestimmte Version aus und findest diese Auswahl dann in Stremio wieder. Wenn Debridio keine Streams mehr liefert, brauchst du trotzdem ein funktionierendes Addon zum Finden von Streams für automatische Suchen.

Das Beispiel unten verwendet Premiumize und Stremio Web. Wenn du Nuvio nutzt, prüfe zuerst, ob deine Version Stremio-Addons akzeptiert, bevor du deine Einrichtung änderst.

| Was du tun möchtest | Was das übernimmt |
| --- | --- |
| Titel durchstöbern und auf Play drücken | Behalte deinen aktuellen Player. |
| Releases beim Öffnen eines Titels automatisch finden | Behalte ein funktionierendes Scraper-Addon für die Suche. Cast kann einige zusätzliche Streams anbieten, durchsucht DMM aber nicht aus dem Player heraus. |
| Eine bestimmte Version auswählen | Suche auf DMM, wähle die Version aus und drücke **Cast**. |
| Die Datei streamen | Dein Anbieter stellt die Datei bereit. Halte dieses Konto aktiv. |

## Zuerst einen Anbieter ausprobieren {#try-one-provider-first}

1. Öffne die [Anbieterliste und Installationsschritte](../dmm/stremio.md#set-it-up). Wähle **Premiumize**, falls das dein Anbieter ist. Jeder Dienst hat sein eigenes Addon. Halte die private Addon-Adresse aus Screenshots und Nachrichten heraus.
2. Wähle auf der Anbieterseite **Install (web)** und dann in Stremio Web **Install**.
3. Öffne in DMM einen Film, den du abspielen darfst. Wähle eine Version, die bereits bei Premiumize verfügbar ist, und drücke **Cast (PM)**.
4. Öffne denselben Film in Stremio. Suche unter den Streams nach **DMM Cast PM (Yours)**. Probiere Wiedergabe und Spulen aus, bevor du an deinem Setup etwas änderst. Bei einer Serie prüfe auch die Staffel- und Episodennummer.

![Die Premiumize-Cast-Seite mit ausgeblendeter privater Adresse](../assets/dmm-stremio/01-dmm-cast-page.webp)

![Eine Version auf DMM mit Cast (PM) auswählen](../assets/dmm-stremio/03-dmm-cast-button.webp)

![Der Cast erscheint in Stremio unter den Streams](../assets/dmm-stremio/04-stremio-streams.webp)

## Das Ergebnis prüfen {#check-the-result}

- **Nur die Cast-Verknüpfung erscheint.** Öffne den Titel in DMM und wähle eine Veröffentlichung zum Casten aus. Wenn DMM keine passende Veröffentlichung hat, probiere dein Discovery-Addon aus.
- **Die Bibliothekszeile fehlt.** Suche auf Stremios Board nach **DMM PM Movies** und **DMM PM TV Shows** für Casts sowie **DMM PM Library** für Dateien in deinem Konto. Wenn du **Without catalogs** gewählt hast, funktionieren die Streams trotzdem. Verwende die reguläre Installationsoption, um die Zeilen zu erhalten.
- **Die Wiedergabe schlägt fehl.** Versuche dieselbe Datei direkt über deinen Anbieter. Schlägt das ebenfalls fehl, prüfe das Konto und die Datei, bevor du die Addons änderst. Wird die Datei dort abgespielt, kontrolliere, ob das Addon zu diesem Anbieter gehört, und lies [Cast troubleshooting](../dmm/stremio.md).

Um die Testphase rückgängig zu machen, entferne in deinem Player unter den installierten Addons nur das DMM-Cast-Addon für diesen Anbieter. Lass deine Dateien in der Anbieter-Bibliothek. Du kannst Cast und einen separaten Scraper gemeinsam nutzen.

## Resumo em português

Behalte Debridio oder ein anderes Such-Addon, während du DMM Cast in Stremio testest. Wenn du Premiumize benutzt, wähle diesen Anbieter in DMM aus und installiere DMM Cast. Halte die Adresse des Addons geheim. Wähle in DMM eine verfügbare Version aus und klicke auf **Cast (PM)**. Öffne den Titel im Player und teste die Option **(Yours)** mit einem Film und einer Episode. Um den Test rückgängig zu machen, entferne nur das Addon aus dem Player. Die Dateien bleiben im Konto des Anbieters.
