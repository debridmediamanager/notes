# Real-Debrid auf Unraid einbinden {#mount-real-debrid-on-unraid}

Das zurg-Template verwendet den öffentlichen Real-Debrid-Build. Es stellt deine Bibliothek über WebDAV bereit. Ein rclone-Mount auf dem Host gibt Plex oder Jellyfin einen Ordner, den sie scannen können. Du brauchst aktiviertes Docker, rclone auf dem Unraid-Host und dein [Real-Debrid-API-Token](https://real-debrid.com/apitoken).

Falls das Host-Terminal `rclone version` nicht ausführen kann, installiere das [Rclone-Plugin von Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) über den Tab **Apps**.

## Das Template installieren {#install-the-template}

Für eine frische Installation öffnest du das Unraid-Terminal und speicherst die Vorlage auf dem Boot-Gerät. Die Dateiprüfung bewahrt alle Einstellungen aus einer früheren Installation.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Öffne **Docker → Add Container → Select a template**. Wähle unter **User templates** die Vorlage **zurg**. Trage den Token in **Real-Debrid API Token** ein, belass **Appdata** auf persistentem Speicher und klicke dann auf **Apply**. Diese Befehle verwenden die Standard-WebDAV-Einstellungen der Vorlage, die den Zugriff ohne Benutzernamen oder Passwort erlauben. Der Standard-Host-Port ist 9999. Halte ihn in deinem vertrauenswürdigen LAN. Wenn du einen anderen Port wählst, verwende ihn in den folgenden Befehlen.

Prüfe im Unraid-Terminal, dass zurg eine Datei ausliefern kann, bevor du irgendetwas einbindest.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Auf dem Host einbinden {#mount-on-the-host}

Führe das folgende als root im Unraid-Terminal aus. Der Mount-Punkt muss leer sein. Mit FUSEs `--allow-other` kann der Benutzer des Media-Containers den Mount lesen. Root kann dieses Flag direkt verwenden. Ein rclone-Dienst ohne root-Rechte braucht Eigentümerrechte am Mount-Punkt und eine Zeile `user_allow_other` in `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

Die erste Auflistung sollte ein Zeichengerät zeigen (ein führendes `c`). Wenn der letzte Befehl **private** anzeigt, mach nur den dedizierten übergeordneten Ordner zu einem Shared-Mount, bevor du den Pfad zum Media-Container hinzufügst.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Starte den Mount im Nur-Lese-Modus. Solange der VFS-Dateicache ausgeschaltet ist, streamt rclone Medien, ohne eine Kopie auf deinem Pool abzulegen.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Sobald `cat /mnt/addons/zurg-media/zurg/version.txt` denselben Text wie die HTTP-Prüfung zeigt, kann der Mount von zurg lesen. Bevor du eine Mediathek hinzufügst, liste `/mnt/addons/zurg-media/zurg/__all__` auf und warte auf einen Release, von dem du weißt, dass dein Konto ihn hat. Die Versionsdatei kann erscheinen, während zurg noch Titel lädt. Beim Neustart starte zuerst das Array und zurg. Wiederhole die Host-Schritte und prüfe die gemountete Datei, bevor du den Media-Container startest. Schalte den Autostart des Media-Containers aus, wenn du manuell mountest. Wurde er gestartet, bevor du den übergeordneten Ordner als Shared markiert hast, stoppe ihn und starte ihn nach der Prüfung der Datei neu.

## Plex oder Jellyfin den Ordner geben {#give-plex-or-jellyfin-the-folder}

Bearbeite den **Medienserver**-Container auf dem Docker-Tab. Füge einen **Path** hinzu mit Host-Pfad `/mnt/addons/zurg-media`, Container-Pfad `/media/zurg-library` und dem Zugriffsmodus **Read Only - Slave**. Wende die Änderung an. Durch das Einbinden des übergeordneten Verzeichnisses kann der Container einen rclone-Mount sehen, der nach dem Start des Containers wieder erscheint.

In Plex oder Jellyfin wählst du `/media/zurg-library/zurg/movies` für Filme und `/media/zurg-library/zurg/shows` für Serien. Um die Zuordnung aus dem Container heraus zu prüfen, ersetze `plex` durch den Docker-Namen des Containers.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Den Cache auf einem kleinen Pool dimensionieren {#size-the-cache-on-a-small-pool}

Behalte `--vfs-cache-mode off`, wenn Streaming und Spulen für deine Clients funktionieren. Wenn du einen festplattenbasierten Lese-Cache brauchst, beende die Wiedergabe, hänge mit `umount /mnt/addons/zurg-media/zurg` aus und führe den Mount-Befehl dann erneut aus, wobei du anstelle von `--vfs-cache-mode off` die folgenden Optionen verwendest:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Ersetze `cache` durch den tatsächlichen Namen deines Pools. Wähle ein Budget, das Platz für appdata und aktive Streams lässt. Das 2-GiB-Beispiel ist ein Bereinigungsziel. Offene Dateien können den Cache bis zum Ende der Wiedergabe darüber hinaus anwachsen lassen. [rclone VFS file caching](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
