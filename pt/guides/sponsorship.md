# O que um patrocínio te dá {#what-a-sponsorship-gives-you}

DMM e rex são gratuitos. Os patrocínios mantêm eles gratuitos e pagam a hospedagem e o desenvolvimento, incluindo o zurg. Esta página lista todos os benefícios e onde configurá-los.

Patrocine pelo [gatekeeper](https://gatekeeper.debridmediamanager.com/). Entre lá para ver sua chave de API do DMM. **Open DMM with this key** vincula a chave nesse navegador. Adicione a mesma chave nos outros serviços que a pedirem. Mantenha-a em sigilo, porque funciona como uma senha.

Os benefícios seguem o patrocínio. Quando ele termina, o DMM deixa de oferecê-los na próxima requisição. Os plugins do Jellyfin e do Emby que você já instalou continuam funcionando, mas novos downloads e atualizações param. O gatekeeper revoga o acesso ao zurg e o cargo no Discord na próxima verificação. **Reset key** invalida a chave antiga em todos os lugares de uma vez.

## zurg

| O que você recebe | Onde |
|---|---|
| Builds noturnos com todos os provedores e Usenet, além da imagem Docker | [configuração do zurg](../zurg/setup/index.md) depois de aceitar o convite do GitHub |
| Execução do app Android zurg+rex, um servidor Plex no seu celular (acesso de patrocinador do zurg 2.0; o app em si é um download gratuito) | [guia do Android](../zurg/guides/android.md) depois de aceitar o convite do GitHub |
| O código-fonte completo do zurg | O repositório privado no GitHub |
| Todo lançamento nomeado para rex e Plex | `dmm_api_key` na [configuração do zurg](../zurg/reference/config.md) |
| Detalhes de mídia do DMM sem precisar ler o arquivo antes e verificações de idioma antes de um lançamento ser adicionado | Nada além de `dmm_api_key` |
| As pastas `__magic__` organizadas automaticamente quando ativadas | [\_\_magic\_\_](../zurg/guides/magic.md) |
| Sua lista de desejados do DMM buscada pelo zurg | [lista de desejados do DMM](../zurg/guides/dmm-wanted.md) |
| Os indexadores Usenet e torrent do DMM pesquisados quando você não tem os seus | `dmm_api_key` mais um provedor Usenet ou uma conta debrid que possa adicionar torrents |
| Lançamentos escolhidos pelo idioma original de cada título | `original` em [idiomas de áudio e legendas](../zurg/guides/acquisition.md#choosing-by-audio-and-subtitle-language) |
| Um filme desejado que nenhum indexador tem, transmitido do upload oficial no YouTube | [Transmitindo um filme do YouTube](../zurg/guides/acquisition.md#streaming-a-film-from-youtube) |

Os recursos de `dmm_api_key` precisam de um build noturno do zurg. O build público gratuito não os inclui.

## DMM

| O que você ganha | Onde |
|---|---|
| Uma lista de desejados que o zurg busca com novos episódios e atualizações. Preencha pelo DMM ou Kodi ou listas do Trakt, MDBList, TMDB e Simkl ou um backup do Radarr ou Sonarr | [lista de desejados do DMM](../zurg/guides/dmm-wanted.md) |
| Pedidos do Seerr ou Overseerr ou Jellyseerr caem na sua lista de desejados | [Seerr pelo DMM](../dmm/seerr.md) |
| Qualquer resultado do Easynews enviado ao seu zurg com um clique | Os resultados do Easynews em uma página de filme ou série no DMM |
| DMM como indexador Newznab para Usenet | [página Newznab](https://debridmediamanager.com/newznab) do DMM |
| DMM como indexador Torznab com feeds só de itens em cache para Real-Debrid, AllDebrid, Debrid-Link, TorBox, Premiumize e Offcloud | [página Torznab](https://debridmediamanager.com/torznab) do DMM. TorBox, Premiumize e Offcloud também precisam da chave do serviço vinculado |
| Sete plugins do Jellyfin para bibliotecas debrid e Usenet e seis plugins do Emby para bibliotecas debrid sem nada montado | Páginas do [Jellyfin](https://debridmediamanager.com/jellyfin) e do [Emby](https://debridmediamanager.com/emby) no DMM |
| Dez outros streams por título no Stremio Cast e no Kodi em vez de cinco | Configurações do DMM para Real-Debrid, TorBox e AllDebrid; a página Cast de cada provedor para os demais |
| Envios de NZB saem primeiro, com 2 TB de Usenet por dia em vez de 300 GB | Aba Usenet do DMM |
| A mesma prioridade e cota para Sonarr e Radarr | Sua chave de API do DMM depois do seu token do Real-Debrid em API Key, como mostra a [página SABnzbd](https://debridmediamanager.com/sabnzbd) do DMM. Deixe Password vazio |
| Três envios de torrent para o Real-Debrid ao mesmo tempo em vez de um | Os botões de envio nos resultados de busca e na biblioteca do DMM |
| Adicionar ao DMM Wanted e uma pasta Wanted dentro do Kodi | Pareie o Kodi na [página Kodi](https://debridmediamanager.com/kodi) do DMM |
| A API do DMM para nomes de releases, verificações de cache, detalhes de mídia e metadados | [documentação da API](https://debridmediamanager.com/api-docs) |

## rex

rex é gratuito e não precisa de patrocínio, inclusive no Android: [rex para Android](../rex/android.md) roda o rex e seus addons em um celular ou TV box. Patrocinadores também recebem o zurg+rex (na tabela acima), que conecta a sua biblioteca de debrid e Usenet ao rex no dispositivo. Com uma chave, o [rex-stremio](../rex/stremio.md) adiciona streams de debrid de torrents que o DMM já tem um probe, em segundos, em vez de fazer probe de cada um. Cole a chave no campo **DMM** do rex-stremio. Ele compartilha os probes de arquivos torrent com o DMM, a menos que você desative isso.

## Ajuda {#help}

| O que você ganha | Onde |
|---|---|
| Ajuda remota gratuita com zurg e rex no seu próprio terminal enquanto você assiste | [Obtendo ajuda](remote-help.md) |
| O cargo Sponsor no Discord | Conecte o Discord no gatekeeper |

## Ganhe sem pagar {#earn-it-without-paying}

Atenda pedidos no [quadro de pedidos](https://debridmediamanager.com/requests) do DMM. A cada 10 pedidos atendidos, você ganha 7 dias dos benefícios do DMM listados acima. Só uma atendida por pessoa por dia conta. Vincule a chave de uma conta gatekeeper gratuita no quadro para resgatá-los.

O tempo ganho libera a tabela do DMM acima. Ele não libera o zurg nightly, o código-fonte, o cargo no Discord, a ajuda remota nem o app para Android. Esses precisam de um patrocínio pago. Os recursos `dmm_api_key` também precisam de um nightly.

Com dúvidas? Pergunte no fórum **dmm-support** no [Discord](https://discord.com/invite/7u4YjMThXP).
