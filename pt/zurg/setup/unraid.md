# Montar o Real-Debrid no Unraid {#mount-real-debrid-on-unraid}

O template zurg executa o build público do Real-Debrid. Ele serve sua biblioteca via WebDAV. Um mount rclone no host dá ao Plex ou ao Jellyfin uma pasta que eles conseguem escanear. Você precisa ter o Docker habilitado, o rclone instalado no host Unraid e seu [token de API do Real-Debrid](https://real-debrid.com/apitoken).

Se o terminal do host não conseguir executar `rclone version`, instale o [plugin Rclone de Waseh](https://ca.unraid.net/apps/rclone-0i1cn2q11vr9d2) pela aba **Apps**.

## Instalar o template {#install-the-template}

Para uma instalação nova, abra o terminal do Unraid e salve o template no dispositivo de boot. A verificação de arquivos preserva quaisquer configurações de uma instalação anterior.

```bash
templates=/boot/config/plugins/dockerMan/templates-user
mkdir -p "$templates"
if [ ! -e "$templates/my-zurg.xml" ]; then
  curl -fsSL https://raw.githubusercontent.com/debridmediamanager/unraid-templates/main/templates/zurg.xml \
    -o "$templates/my-zurg.xml.new" && mv "$templates/my-zurg.xml.new" "$templates/my-zurg.xml"
fi
```

Abra **Docker → Add Container → Select a template**. Em **User templates**, escolha **zurg**. Digite o token em **Real-Debrid API Token**, mantenha **Appdata** em armazenamento persistente e clique em **Apply**. Esses comandos usam as configurações padrão de WebDAV do template, que permitem acesso sem nome de usuário ou senha. A porta padrão no host é 9999. Mantenha isso restrito à sua LAN de confiança. Se você escolher outra porta, use-a nos comandos abaixo.

No terminal do Unraid, verifique se o zurg consegue servir um arquivo antes de montar qualquer coisa.

```bash
curl -fsS http://127.0.0.1:9999/dav/version.txt
```

## Montar no host {#mount-on-the-host}

Execute como root no terminal do Unraid. O ponto de montagem precisa estar vazio. A flag `--allow-other` do FUSE permite que o usuário do container de mídia leia a montagem. O root pode usar essa flag diretamente. Um serviço rclone sem root precisa ser dono do ponto de montagem e ter a linha `user_allow_other` em `/etc/fuse.conf`.

```bash
mkdir -p /mnt/addons/zurg-media/zurg
ls -l /dev/fuse
findmnt -no PROPAGATION -T /mnt/addons/zurg-media
```

A primeira listagem deve mostrar um dispositivo de caractere (com `c` no início). Se o último comando mostrar **private**, torne apenas o diretório pai dedicado um mount compartilhado antes de adicionar o caminho ao container de mídia.

```bash
mount --bind /mnt/addons/zurg-media /mnt/addons/zurg-media
mount --make-rshared /mnt/addons/zurg-media
```

Inicie a montagem somente leitura. Com o cache de arquivos do VFS desligado, o rclone transmite a mídia sem colocar uma cópia no seu pool.

```bash
rclone mount :webdav: /mnt/addons/zurg-media/zurg \
  --config /dev/null --webdav-url http://127.0.0.1:9999/dav/ --webdav-vendor other \
  --read-only --allow-other --vfs-cache-mode off --daemon
```

Quando `cat /mnt/addons/zurg-media/zurg/version.txt` mostrar o mesmo texto da verificação HTTP, a montagem já consegue ler o zurg. Antes de adicionar uma biblioteca de mídia, liste `/mnt/addons/zurg-media/zurg/__all__` e espere por um lançamento que você sabe que está na sua conta. O arquivo de versão pode aparecer enquanto o zurg ainda está carregando títulos. Ao reiniciar, inicie primeiro o array e depois o zurg. Repita os passos no host e verifique o arquivo montado antes de iniciar o container de mídia. Desative o início automático do container de mídia se você montar manualmente. Se ele tiver sido iniciado antes de você tornar o pai compartilhado, pare-o e inicie-o novamente depois de verificar o arquivo.

## Dar a pasta para o Plex ou o Jellyfin {#give-plex-or-jellyfin-the-folder}

Edite o container do **servidor de mídia** na aba Docker. Adicione um **Path** com host path `/mnt/addons/zurg-media`, container path `/media/zurg-library` e access mode **Read Only - Slave**. Aplique a edição. Ao montar o diretório pai, o container consegue enxergar um mount do rclone que volta depois que o container inicia.

No Plex ou no Jellyfin, escolha `/media/zurg-library/zurg/movies` para filmes e `/media/zurg-library/zurg/shows` para séries. Para verificar o mapeamento de dentro do container, substitua `plex` pelo nome dele no Docker.

```bash
docker exec plex cat /media/zurg-library/zurg/version.txt
```

## Dimensionar o cache em um pool pequeno {#size-the-cache-on-a-small-pool}

Mantenha `--vfs-cache-mode off` se o streaming e o avanço (seek) funcionarem para os seus clientes. Se você precisar de um cache de leitura em disco, pare a reprodução, desmonte com `umount /mnt/addons/zurg-media/zurg` e repita o comando de montagem com as seguintes opções no lugar de `--vfs-cache-mode off`:

```text
--vfs-cache-mode full --cache-dir /mnt/cache/appdata/zurg-rclone --vfs-cache-max-size 2G
```

Use o nome real do seu pool no lugar de `cache`. Escolha um limite que deixe espaço para o appdata e para os streams ativos. O exemplo de 2 GiB é uma meta de limpeza. Arquivos abertos podem levar o cache acima desse tamanho até a reprodução terminar. [Cache de arquivos do VFS do rclone](https://rclone.org/commands/rclone_mount/#vfs-file-caching)
