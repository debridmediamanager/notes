# guias do zurg {#guides}

Novo no zurg? [Instale-o no seu host](../setup/index.md) e [adicione um provedor](../providers/index.md) primeiro.

## Configurar a biblioteca {#set-up-the-library}

- [Monte o Real-Debrid como um drive](mount-real-debrid.md)
- [Conecte sua conta Usenet e adicione NZBs](usenet.md)
- [Rode zurg, Plex e rex com Docker Compose](docker-compose.md)
- [Rode zurg+rex no Android e no Google TV](android.md)

## Conectar um player {#connect-a-player}

- **Plex** — [Real-Debrid no Plex](../../guides/real-debrid-plex.md), [Usenet no Plex](usenet-plex.md), [Configurações e varreduras do Plex](plex.md) ou [rex com zurg](../../rex/with-zurg.md)
- **Jellyfin e Emby** — [TorBox no Jellyfin](torbox-jellyfin.md), [Usenet no Jellyfin](usenet-jellyfin.md), [Configurações do Jellyfin](jellyfin.md) ou [Relatórios de varredura da biblioteca no Jellyfin e Emby](library-scan-report.md)
- **Stremio** — [Pesquisar Usenet com o addon zurg](stremio.md)

## Automatizar buscas e importações {#automation}

- **Busca no Sonarr e Radarr.** Configure o zurg como cliente de download para [torrents](sonarr-radarr-torrents.md) ou [Usenet](sonarr-radarr.md). [Adicione o DMM como indexador](../../dmm/sonarr-radarr-indexer.md) ou [siga uma lista](import-lists.md).
- **Buscas do zurg.** [Deixe o zurg encontrar os lançamentos](sonarr-radarr-fetch.md) para os títulos que você acompanha no Sonarr e no Radarr.
- [Configure o Whisparr](whisparr.md)
- [Resolva uma importação travada no Sonarr](../../guides/sonarr-stuck-importing.md)

## Acompanhar listas de observação e pedidos {#follow-watchlists-and-requests}

- [Buscar sua lista de desejados do DMM](dmm-wanted.md)
- [Conectar sua watchlist do Plex](plex-watchlist.md)
- [Usar seus próprios indexadores para watchlists e Seerr](acquisition.md) ou [enviar pedidos do Seerr para o DMM](../../dmm/seerr.md)

## Organizar arquivos e legendas {#organize-files-and-subtitles}

- [Organize os arquivos em `__magic__`](magic.md)
- [Renomear um lançamento ou arquivo](renaming.md)
- [Exportar e importar bibliotecas locais](local-libraries.md)
- [Adicionar legendas com o Bazarr](subtitles.md)
