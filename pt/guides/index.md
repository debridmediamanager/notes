# Guias por tarefa {#guides}

[Players](#players) · [Automação](#automation) · [Migração](#migration) · [Ajuda](#help)

## Comece aqui {#general}

- [Escolha sua configuração](choose-your-setup.md) de acordo com seu player e suas contas
- [O que cada peça faz](glossary.md), explicado em linguagem simples
- [Usenet para iniciantes](usenet-for-beginners.md) explica provedores, indexadores e NZBs
- [Encontre seu token de API do Real-Debrid](real-debrid-api-token.md) e resolva erros de login
- [Veja o que o patrocínio inclui](sponsorship.md)

## Encontrar e compartilhar releases com DMM {#dmm}

- [Entrar, pesquisar e adicionar um release](../dmm/index.md)
- [Usar o TorBox no DMM](../dmm/torbox.md)
- [Compartilhar ou importar listas de hashes](../dmm/hashlists.md)
- [Usar o DMM Mobile no Android e no Fire TV](../dmm/android.md)
- [Adicionar os botões do DMM no Safari](../dmm/safari.md)

## Configurar uma biblioteca com zurg {#zurg}

- [Instale o zurg](../zurg/setup/index.md) no [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) ou [Windows](../zurg/setup/windows.md)
- [Adicione um provedor](../zurg/providers/index.md) ou [configure o Usenet](../zurg/guides/usenet.md)
- [Monte o Real-Debrid como um drive](../zurg/guides/mount-real-debrid.md)
- [Execute o zurg, o Plex Media Server e o rex com Docker Compose](../zurg/guides/docker-compose.md)
- [Use um Raspberry Pi como host e uma NVIDIA Shield como player](raspberry-pi-shield.md)

## Assistir no seu player {#players}

### Plex

- **Com o Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) ou [configurações e varreduras do Plex](../zurg/guides/plex.md)
- **Com o rex** — [Assista sua biblioteca debrid no app do Plex na sua TV](../rex/debrid-plex-tv.md)

### Jellyfin e Emby {#jellyfin-and-emby}

- [TorBox no Jellyfin](../zurg/guides/torbox-jellyfin.md) ou [Usenet no Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Configurações do Jellyfin](../zurg/guides/jellyfin.md) e [Relatórios de varredura do Jellyfin e Emby](../zurg/guides/library-scan-report.md)

### Stremio

- [Transmitir um lançamento pelo DMM](../dmm/stremio.md) ou [usar o DMM Cast junto com o Debridio](debridio-to-dmm-cast.md)
- [Pesquisar no Usenet com o addon do Stremio do zurg](../zurg/guides/stremio.md)

## Rodar o rex para apps do Plex {#rex}

- [Leia o FAQ do rex](../rex/faq.md) antes de instalar
- [Explore addons da comunidade para IPTV, mídia local e vídeo na web](../rex/community-addons.md)
- Conecte [seu próprio app](../rex/any-source.md), [addons do Stremio](../rex/stremio.md) ou [zurg](../rex/with-zurg.md)
- Execute o [rex para Android](../rex/android.md) ou o [zurg+rex para Android e Google TV](../zurg/guides/android.md)
- Adicione [TV ao vivo](../rex/live-tv.md) ou [música](../rex/music.md)
- [Compartilhe o rex](../rex/sharing.md) ou [deixe os apps baixarem diretamente do seu provedor](../rex/direct-download.md)

## Automatizar buscas e pedidos {#automation}

### Indexadores e clientes de download {#indexers-and-download-clients}

- [Adicione o DMM como indexador](../dmm/sonarr-radarr-indexer.md), [filtre resultados em cache no Prowlarr](../dmm/prowlarr.md) ou [compare feeds Torznab](../dmm/torznab-comparison.md)
- Use o zurg como cliente de download para [torrents](../zurg/guides/sonarr-radarr-torrents.md) ou [Usenet](../zurg/guides/sonarr-radarr.md)
- [Deixe o zurg buscar para o Sonarr e o Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Siga listas no Sonarr e no Radarr](../zurg/guides/import-lists.md)
- [Configure o Whisparr](../zurg/guides/whisparr.md)

### Watchlists e pedidos {#watchlists-and-requests}

- [Use a lista de desejados do DMM](../zurg/guides/dmm-wanted.md) ou [envie pedidos do Seerr para o DMM](../dmm/seerr.md)
- [Conecte sua watchlist do Plex](../zurg/guides/plex-watchlist.md) ou [use seus próprios indexadores com o Seerr e o zurg](../zurg/guides/acquisition.md)

## Organizar sua biblioteca {#organize-your-library}

- [Organize os arquivos em `__magic__`](../zurg/guides/magic.md) ou [renomeie arquivos e releases](../zurg/guides/renaming.md)
- [Exporte e importe bibliotecas debrid locais](../zurg/guides/local-libraries.md)
- [Adicione legendas com Bazarr](../zurg/guides/subtitles.md) ou [crie coleções com Kometa e rex](../rex/kometa.md)

## Comparar ferramentas e migrar uma biblioteca {#migration}

- [Compare o zurg com outros servidores](../zurg/compare.md) ou [compare alternativas ao NZBDav para o Plex](nzbdav-alternatives.md)
- [Migre do plex_debrid](plex-debrid-migration.md)
- [Planeje sua migração para o zurg](../zurg/migrate/index.md) antes de trocar de [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) ou [streamnzb](../zurg/migrate/streamnzb.md)
- [Migre do Plex para o rex](../rex/from-plex.md) e [traga seu histórico de exibição](../rex/import-watched.md)

## Criar um addon do rex {#build-a-rex-addon}

- [Aprenda como os addons funcionam](../rex/addons.md)
- Siga um tutorial para [vídeos caseiros](../rex/addon-home-videos.md), [música](../rex/addon-music.md) ou [IPTV](../rex/addon-iptv.md)
- [Adicione legendas, capítulos e playlists](../rex/addon-more.md)

## Solução de problemas e ajuda {#help}

- [Stremio diz “Torrent is being downloaded to debrid”](torrent-being-downloaded-to-debrid.md)
- [Sonarr diz “Downloaded - Waiting to Import”](sonarr-stuck-importing.md)
- [Peça ajuda com DMM, zurg ou rex](remote-help.md)
