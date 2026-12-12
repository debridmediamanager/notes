# Guias {#guides}

Todos os guias deste site, organizados por projeto.

## Geral {#general}

- [Escolha sua configuração](choose-your-setup.md): mapas de rotas e quando usar DMM, zurg, rex, Kodi, Stremio, Nuvio ou os plugins Jellyfin/Emby
- [O que cada parte faz](glossary.md): uma linha para cada parte do DMM, zurg e rex e as palavras usadas nos guias
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md): o que aquela tela verde no Stremio significa e o que fazer
- [Seu token de API do Real-Debrid](real-debrid-api-token.md): onde obtê-lo, onde o DMM e o zurg o usam, e o que `bad_token` e os outros erros significam
- [Usenet para iniciantes](usenet-for-beginners.md): provedor, indexador e NZB, o que você precisa comprar, e como o zurg e o DMM se encaixam
- [Uma biblioteca do Real-Debrid no Plex](real-debrid-plex.md): as pastas `movies` e `shows` do zurg no Plex Media Server, por sistema, e os problemas mais comuns
- [Montar o Real-Debrid como um drive](../zurg/guides/mount-real-debrid.md): gratuito com a versão pública do zurg, no Linux, Windows e Docker
- [TorBox com Jellyfin](../zurg/guides/torbox-jellyfin.md): a pasta do zurg ou o plugin TB zurg
- [Transmitir Usenet no Plex](../zurg/guides/usenet-plex.md): o zurg lê cada release do seu provedor enquanto o Plex reproduz
- [Transmitir Usenet no Jellyfin](../zurg/guides/usenet-jellyfin.md) com o plugin NZB ou um mount compartilhado
- [Biblioteca debrid no Plex na sua TV](../rex/debrid-plex-tv.md): rex, sem nenhum servidor Plex guardando os arquivos
- [Indexador para Sonarr e Radarr](../dmm/sonarr-radarr-indexer.md): feeds Torznab e Newznab do DMM com o zurg como cliente de download
- [Obtendo ajuda](remote-help.md) com zurg e rex: onde perguntar, o que incluir, e ajuda remota para apoiadores
- [O que um apoio oferece](sponsorship.md): todos os benefícios e onde configurá-los, ou como ganhar os do DMM no quadro de pedidos

## DMM

- [O que é o DMM e como usar](../dmm/index.md): entrar, pesquisar, os botões de um lançamento e sua biblioteca
- [DMM Mobile para Android](../dmm/android.md) para celulares, tablets, Android TV e Fire TV
- [DMM no Stremio](../dmm/stremio.md): assistir no Stremio com o addon DMM Cast e o que fazer quando algo dá errado
- [Use o DMM Cast junto com o Debridio](debridio-to-dmm-cast.md) para escolher um lançamento específico no Stremio mantendo seu addon de descoberta.
- [Listas de hashes](../dmm/hashlists.md): encontrar listas compartilhadas, adicioná-las à sua biblioteca debrid e compartilhar as suas
- [TorBox no DMM](../dmm/torbox.md): entrar, o que cada plano faz, Instant TB, Cast e envio de lançamentos Usenet para o TorBox Pro
- [Botões do DMM no Safari](../dmm/safari.md): a extensão do navegador como userscript no Mac, iPhone e iPad
- [Seerr pelo DMM](../dmm/seerr.md)
- [Indexador para Sonarr e Radarr](../dmm/sonarr-radarr-indexer.md): os feeds Torznab e Newznab do DMM
- [Lista de desejados do DMM](../zurg/guides/dmm-wanted.md): o zurg busca o que você marca em **Want**

## zurg

- [Montar o Real-Debrid no Unraid](../zurg/setup/unraid.md) com o template público do zurg e um container de mídia com montagem somente leitura
- [Montar o Real-Debrid como um drive](../zurg/guides/mount-real-debrid.md)
- [TorBox com Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [Fazer streaming de Usenet no Plex](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr e Radarr para Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr e Radarr para torrents](../zurg/guides/sonarr-radarr-torrents.md)
- [Listas no Sonarr e Radarr](../zurg/guides/import-lists.md)
- [Buscas do zurg para Sonarr e Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Legendas com o Bazarr](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_magic\_\_](../zurg/guides/magic.md)
- [Renomeação](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [Um arquivo Docker Compose](../zurg/guides/docker-compose.md): zurg, Plex Media Server e rex em uma única máquina Linux
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Relatório de varredura do Jellyfin e Emby](../zurg/guides/library-scan-report.md)
- [O addon do Stremio](../zurg/guides/stremio.md)
- [Watchlist e Seerr](../zurg/guides/acquisition.md)
- [Watchlist do Plex](../zurg/guides/plex-watchlist.md)
- [Lista de desejados do DMM](../zurg/guides/dmm-wanted.md)
- [Bibliotecas locais](../zurg/guides/local-libraries.md)
- [Android e Google TV](../zurg/guides/android.md)
- [Migrando de outra ferramenta](../zurg/migrate/index.md)

## rex

- [Perguntas sobre o rex](../rex/faq.md): antes de instalar
- [rex com seu próprio app](../rex/any-source.md)
- [rex com seus addons do Stremio](../rex/stremio.md)
- [rex com zurg](../rex/with-zurg.md)
- [Biblioteca debrid no Plex da sua TV](../rex/debrid-plex-tv.md): rex sem um servidor Plex com os arquivos
- [rex para Android](../rex/android.md): grátis. Para patrocinadores, [zurg+rex](../zurg/guides/android.md), um servidor Plex no seu celular, também conecta sua biblioteca debrid e Usenet ao rex
- [TV ao vivo com rex](../rex/live-tv.md)
- [Música com rex](../rex/music.md)
- [Migrar do Plex para o rex](../rex/from-plex.md)
- [Compartilhe o rex com família e amigos](../rex/sharing.md)
- [Criando addons para o rex](../rex/addons.md)
  - [Tutorial: addon de vídeos caseiros](../rex/addon-home-videos.md)
  - [Tutorial: addon de música](../rex/addon-music.md)
  - [Tutorial: addon de IPTV](../rex/addon-iptv.md)
  - [Mais do seu addon](../rex/addon-more.md)
- [Traga seu histórico de exibição](../rex/import-watched.md)
- [Kometa com rex](../rex/kometa.md)
- [Apps baixam do seu provedor](../rex/direct-download.md)
