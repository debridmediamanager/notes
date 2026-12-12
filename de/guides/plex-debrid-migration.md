# Umstieg von plex_debrid, ohne deine Plex-Bibliothek zu verlieren {#moving-from-plex_debrid-without-losing-your-plex-library}

Wenn du **Plex Media Server** behalten willst, richte eine zweite Bibliothek ein, die auf den eingebundenen Ordner von zurg zeigt. Behalte deine alte Bibliothek, bis du in der neuen abspielen und spulen kannst. Du kannst das mit dem [kostenlosen Real-Debrid-Build](../zurg/guides/mount-real-debrid.md) ausprobieren.

Das ursprüngliche [plex_debrid-Repository](https://github.com/itsToggle/plex_debrid) wurde im Mai 2024 archiviert. Bevor du umstellst, prüfe, welche Aufgaben es für dich erledigt.

| Was du heute nutzt | Was übernimmt |
|---|---|
| Ein Laufwerk, das Plex scannt | zurg stellt deine Provider-Bibliothek bereit, und rclone bindet sie für Plex ein. |
| Anfragen über die Plex-Watchlist | [Watchlist-Beschaffung](../zurg/guides/plex-watchlist.md) ist ein eigenes Setup. Ein Mount allein holt keinen angefragten Film. |
| Anfragen von Sonarr oder Radarr | [DMM findet Releases, und zurg übernimmt den Download](../dmm/sonarr-radarr-indexer.md). Dieser Weg setzt eine Sponsorschaft voraus. |
| Plex-Apps, ohne dass du ein eingebundenes Laufwerk behalten musst | [Probiere rex neben Plex aus](../rex/from-plex.md). Es übernimmt eine Bibliothek aus einer kompatiblen Quelle. Dein alter Server kann weiterhin lokale Dateien verwalten. |

## Eine zweite Bibliothek testen {#test-a-second-library}

1. **Den alten Pfad festhalten.** Speichere deine bestehende Konfiguration und notiere dir einen Film, der jetzt abspielbar ist, seinen Dateipfad und einen Zeitpunkt etwa in der Mitte. Lass das alte Laufwerk verbunden. Schalte das [automatische Leeren des Papierkorbs](https://support.plex.tv/articles/200289326-emptying-library-trash/) während des Umzugs aus.
2. **Einen anderen Mount-Punkt wählen.** Folge [Real-Debrid als Laufwerk einbinden](../zurg/guides/mount-real-debrid.md). Falls ein anderer Dienst bereits den Beispielpfad oder Port belegt, löse diesen Konflikt zuerst. Prüfe, ob der ausgewählte Film im neuen `movies`-Ordner liegt. Bei Docker schaust du aus dem Plex-Container heraus nach.
3. **Eine temporäre Filmbibliothek anlegen** mit dem Namen `zurg test` über [Add Library](real-debrid-plex.md#3-add-the-folders-in-plex). Verweise sie nur auf den neuen Filmordner. Lass die Pfade deiner produktiven Bibliothek unverändert.
4. **Den Film aus der neuen Bibliothek öffnen.** Nutze die Bibliotheksleiste im Seitenmenü, damit dich ein kombiniertes Suchergebnis nicht zurück zur alten Kopie führt. Starte den Film, springe in die Mitte und prüfe eine Szene gegen Ende. Spiele danach die alte Kopie erneut ab.
5. **Vor dem Umschalten vergleichen.** Prüfe mindestens eine Serie mit mehreren Folgen, falls du Serien behältst. Achte auf fehlende Titel, falsche Zuordnungen und Spuren, die nicht abspielen. Nutze weiterhin die alte Bibliothek, wenn eine Prüfung fehlschlägt.

Wenn du Anfragen ebenfalls automatisierst, wähle für jede Watchlist genau ein Tool. Pausiere die alte Automatisierung, bevor du eine neue Anfrage testest. Lass den alten Mount unabhängig weiterlaufen, bis du den neuen Pfad verifiziert hast.

## Falls du zurück möchtest {#if-you-need-to-go-back}

Wähle die ursprüngliche Bibliothek aus. Wenn du den Request-Handler geändert hast, pausiere den neuen, bevor du den alten wieder aufnimmst. Lass die Medien und das Anbieterkonto unberührt. Eine zweite Plex-Bibliothek hat eigene Einträge, also prüfe Zuordnungen und Wiedergabestatus, bevor du etwas abschaltest.

## Was wir geprüft haben {#what-we-verified}

Am 12. Dezember 2026 hat Plex Media Server 1.43.6.11212 denselben generierten Film in zwei Bibliotheken mit getrennten schreibgeschützten Ordnern indexiert. Beide Pfade lieferten am Anfang, in der Mitte und am Ende die erwarteten 65.536 Bytes. Das bestätigt die Methode mit den nebeneinander liegenden Bibliotheken. Deinen Anbieter, die Automatisierung der Watchlist oder den Wiedergabeverlauf testet es nicht.
