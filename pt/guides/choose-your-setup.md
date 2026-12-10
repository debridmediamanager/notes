# Qual configuração devo usar? {#which-setup-should-i-use}

**[Encontre sua configuração com o questionário interativo](https://debridmediamanager.com/choose-your-setup).** Responda a algumas perguntas sobre suas contas de player e sua hospedagem. Ele devolve as rotas, os requisitos e os links de configuração. Não precisa de login.

Não sabe o que um nome significa? [O que cada peça faz](glossary.md) tem uma linha para cada uma.

**Comece pelo app em que você quer assistir.** Você não precisa de todas as peças. O DMM ajuda você a escolher os releases. Um provedor fornece os arquivos. O zurg pode transformá-los em uma biblioteca compartilhada. O rex apresenta uma biblioteca para os apps do Plex. Algumas rotas pulam uma peça.

Este mapa cobre rotas suportadas verificadas em **10 de novembro de 2026**. Ele inclui alternativas externas que eliminam uma etapa. Addons e dispositivos de terceiros ainda podem ser diferentes. Siga o guia vinculado e os limites testados nele.

## Escolha pelo que você já usa {#pick-by-what-you-already-use}

Em um celular, deslize uma tabela para o lado para ver todas as colunas.

| Eu tenho / quero… | Escolha esta rota | Por que escolher? | O que você assume |
|---|---|---|---|
| Stremio ou Nuvio e uma conta debrid ou Easynews; sem servidor para manter | **[DMM Cast](../dmm/stremio.md) → Stremio ou Nuvio**, ou seu addon de streams existente | Assista pela sua conta sem rodar zurg, rex ou um servidor de mídia | O addon e o provedor precisam fornecer um stream reproduzível; o dispositivo cuida da reprodução |
| Kodi e uma conta debrid, Easynews ou TorBox Pro | **Addon de Kodi do DMM → sua conta** | Navegue, pesquise e reproduza dentro do Kodi; pareie pelo celular. A biblioteca TorBox do addon inclui downloads hospedados de NZB | O Kodi faz a reprodução. A lista de desejados de um patrocinador ainda precisa do zurg para atender os pedidos |
| Um filme para assistir no seu player habitual | **DMM Watch → player externo** | Não é necessário servidor de biblioteca | Instale um player compatível e escolha um arquivo que ele consiga reproduzir |
| Infuse, Kodi ou outro player WebDAV | **WebDAV do provedor sem host**; **zurg → player WebDAV** quando um host puder ficar ligado | Navegue por uma biblioteca na nuvem sem Plex, Jellyfin, Emby ou rex | Real-Debrid, AllDebrid, Premiumize, TorBox e Debrid-Link servem seu próprio WebDAV, com a própria estrutura de pastas. O Offcloud não tem, então precisa do zurg. O zurg precisa de um host que fique ligado enquanto você assiste |
| Kodi ou outro player que importa arquivos `.strm` | **[zurg → exportação STRM](../zurg/reference/config.md#streaming-mode) → player compatível** | Importe uma biblioteca da nuvem por meio de URLs de stream, sem montar um sistema de arquivos | Mantenha o zurg rodando no `base_url` acessível e compartilhe o diretório `strm/` exportado com o player. A reprodução de debrid é redirecionada ao provedor. Confira as regras de IP e token nas configurações linkadas |
| Servidor Plex Media Server já funcionando | **zurg → pasta montada → Plex Media Server → app Plex** | Mantenha seu servidor, suas bibliotecas e seus fluxos de trabalho existentes | Rode o zurg e uma montagem de sistema de arquivos junto ao servidor; as varreduras leem arquivos remotos |
| Apps Plex, mas sem vontade de manter uma biblioteca montada | **zurg → rex → app Plex** | O zurg fornece a biblioteca ao rex sem montagem nem Plex Media Server | Os dois serviços ficam rodando; verifique a compatibilidade de apps do rex e as orientações sobre contas |
| Addons do Stremio, mas prefiro apps Plex | **Addons → rex-stremio → rex → app Plex** | Transforme catálogos de addons em bibliotecas Plex; o zurg é opcional | Rode o rex e o rex-stremio; os addons de stream precisam retornar URLs reproduzíveis, não torrents brutos |
| Jellyfin é como meus players acessam a biblioteca | **Plugin do provedor dentro do Jellyfin → cliente compatível** | Sem serviço zurg separado nem montagem | Jellyfin 12 e o(s) plugin(s) correspondente(s); os plugins têm seus próprios limites para arquivos compactados |
| Emby é como meus players acessam a biblioteca | **Plugin do provedor dentro do Emby → cliente compatível** | Mantenha tudo dentro do servidor Emby existente | Use a versão compatível do Emby; esses seis plugins cobrem debrid, não Usenet direto |
| Jellyfin/Emby mais consumidores que precisam de acesso próprio a sistema de arquivos/WebDAV | **zurg → montagem → Jellyfin/Emby** | Uma biblioteca pode atender mais de um consumidor | Mantenha a montagem e os caminhos do servidor; outros consumidores podem usar o zurg diretamente |
| Arquivos NZB, minha própria conta Usenet e Jellyfin | **Plugin NZB dentro do Jellyfin → cliente compatível** | Transmita NZBs sem um serviço zurg separado | Acesso NNTP e a versão compatível do Jellyfin; o plugin exclui membros de arquivos compactados/criptografados e não repara com PAR2 |
| Um player de hardware que lê compartilhamentos SMB | **zurg → montagem → compartilhamento SMB do host → player** | Mantenha o navegador de arquivos nativo do player e a reprodução | O host fornece o SMB; o próprio zurg fornece WebDAV, não um servidor SMB |
| Minha própria conta Usenet e Stremio | **Indexador Newznab → addon Stremio do zurg → Stremio** | Pesquise no momento da reprodução e transmita pela sua conta de notícias | Um zurg em execução, acesso ao indexador e credenciais NNTP; outro dispositivo precisa de um endereço HTTPS acessível do addon |
| Um dispositivo Android/Google TV, sem outro computador | **zurg+rex Android → player nesse dispositivo, ou os apps Plex nele e no resto da sua casa** | Rode o zurg e o rex em um dispositivo Android, seu próprio servidor Plex no celular ou na TV box, para essa tela e os apps Plex pela casa | Acesso de patrocinador, instalação por sideload e operação em segundo plano; Usenet exige Android de 64 bits; NZBs hospedados do TorBox não estão disponíveis no Android |
| Um dispositivo Android/Google TV e addons do Stremio, YouTube, Spotify ou arquivos em um NAS | **rex para Android → os apps Plex nele e no resto da sua casa** | rex e seus addons no dispositivo, gratuito e sem computador | Instalação por sideload e operação em segundo plano; os addons de stream precisam retornar URLs reproduzíveis, não torrents brutos; arquivos em um NAS exigem um addon que você escreva. Para sua biblioteca debrid e Usenet, os patrocinadores usam zurg+rex (a linha acima) |
| Arquivos já em um disco/NAS | **Servidor de mídia existente ou player de rede**; **fonte HTTP → rex** se você quiser o rex | Continue usando os arquivos que você possui; não é necessária conta debrid ou Usenet | O rex precisa que os metadados sejam enviados pela sua API de feed e de acesso HTTP aos arquivos; o produtor do feed e o servidor de arquivos podem ser separados. O rex não varre discos |
| Mídia HTTP transmissível ou meu próprio servidor HTTP | **Fonte HTTP + feed do rex → rex → apps Plex**, ou um player compatível diretamente | Use uma fonte existente sem debrid nem zurg | O rex precisa de um produtor de feed para enviar a identidade e os detalhes da mídia; uma URL simples não fornece esses metadados |

Comece aqui: [DMM Cast](https://debridmediamanager.com/stremio/) · [Kodi](https://debridmediamanager.com/kodi) · [Configurações do DMM](https://debridmediamanager.com/settings) · [configuração do zurg](../zurg/setup/index.md) · [rex com zurg](../rex/with-zurg.md) · [rex com addons do Stremio](../rex/stremio.md) · [plugins do Jellyfin](https://debridmediamanager.com/jellyfin) · [plugins do Emby](https://debridmediamanager.com/emby) · [addon Stremio do zurg](../zurg/guides/stremio.md) · [zurg+rex no Android](../zurg/guides/android.md) · [rex para Android](../rex/android.md) · [rex com qualquer fonte](../rex/any-source.md).

O link do Cast começa com o Real-Debrid. Use a página de configuração para [TorBox](https://debridmediamanager.com/stremio-torbox/), [AllDebrid](https://debridmediamanager.com/stremio-alldebrid/), [Premiumize](https://debridmediamanager.com/stremio-premiumize/), [Offcloud](https://debridmediamanager.com/stremio-offcloud/), [Debrid-Link](https://debridmediamanager.com/stremio-debridlink/) ou [Easynews](https://debridmediamanager.com/stremio-easynews/) quando usar essa conta. Cast aqui significa o **addon DMM**. Não significa Chromecast nem espelhamento de tela. O Nuvio usa o mesmo addon: cole o link do addon da página Cast no Nuvio.

## O mapa de reprodução {#the-playback-map}

As setas significam "fornece uma biblioteca ou um stream reproduzível para". Elas não são um diagrama de roteamento de pacotes: dependendo da rota, o player pode buscar no provedor ou o servidor pode transportar os bytes.

[Abra o mapa de reprodução em tamanho real](../assets/setup-routes/playback.svg) para ampliar ou salvar.

```mermaid
flowchart TD
    A[Debrid account] --> B[DMM Cast]
    E[Easynews account] --> B
    B --> C[Stremio]
    A --> K[DMM Kodi addon]
    E --> K
    K --> KD[Kodi]
    A --> D[Provider WebDAV, when offered]
    D --> W[WebDAV or SMB player]
    D --> KD
    A --> V[DMM Watch]
    E --> V
    V --> F[External player]
    A --> Z[zurg]
    N[Own Usenet account] --> Z
    T2[TorBox hosted NZBs] --> Z
    T2 --> TC[TorBox Cast]
    TC --> C
    T2 --> K
    Z --> W[WebDAV or SMB player]
    Z --> F
    Z --> KD
    Z --> ZA[Stremio NZB search addon]
    ZA --> C
    Z --> M[Filesystem mount]
    M --> SMB[Host SMB share]
    SMB --> W
    M --> S[Plex Media Server, Jellyfin or Emby]
    S --> P[Compatible server clients]
    Z --> R[rex]
    T[Stremio catalogs and URL stream addons] --> X[rex-stremio]
    X --> R
    H[Other HTTP source with rex feed] --> R
    R --> Q[Plex apps]
```

O ramo de busca de NZB do Stremio precisa de uma conta NZB (`nzb`, ou `torbox_nzb` para releases que o TorBox já tem) e de um indexador Newznab. Os NZBs hospedados no TorBox também podem ser reproduzidos pelo TorBox Cast ou pelo addon do Kodi, sem o zurg. O ramo mount-to-SMB precisa de um compartilhamento separado configurado no host.

Duas rotas menores vale manter separadas:

[Abra o mapa de plugins em tamanho real](../assets/setup-routes/plugins.svg).

```mermaid
flowchart LR
    D[Debrid account] --> J[Plugin inside Jellyfin or Emby]
    J --> A[Compatible server clients]
    U[NZBs and own news account] --> N[NZB plugin inside Jellyfin]
    N --> F[Compatible Jellyfin clients]
```

Os plugins são integrações separadas. "zurg" no nome de um plugin **não** significa que você precisa rodar o aplicativo zurg. Também não garante os mesmos recursos. A biblioteca de torrents do plugin do TorBox é separada do backend de NZB hospedado do zurg.

## Escolha de onde vêm os arquivos {#choose-where-the-files-come-from}

Um **indexador** encontra os lançamentos. Um **torrent ou NZB** descreve como baixar um deles. Um **provedor** fornece os bytes. Um **player** decodifica o conteúdo. Ter acesso a um deles não inclui os outros.

| Entrada | O que obtém/serve o vídeo? | O que você precisa | Quando é útil |
|---|---|---|---|
| Torrent em cache, magnet ou arquivo torrent | Seu provedor debrid | Uma conta suportada pela integração escolhida | Muitas vezes é a espera mais curta quando o lançamento exato já está disponível |
| Torrent sem cache | O provedor debrid baixa primeiro | Uma conta que aceite o torrent, fontes disponíveis e espaço dentro dos limites | Um lançamento que você quer não está em cache; espere uma demora e possível falha |
| NZB, usando suas próprias contas de notícias | O backend **direct Usenet** do zurg, ou o plugin NZB do Jellyfin, lê os artigos conforme necessário | NZBs, acesso NNTP e a integração escolhida; acesso ao indexador se você quiser pesquisar | Escolha seus provedores/backbones, use contas de reserva, evite guardar vídeos inteiros localmente |
| NZB, usando o serviço hospedado da TorBox | **A TorBox baixa e repara o arquivo**, depois serve os arquivos concluídos | TorBox Pro; envie pelo DMM ou pelo backend **TorBox hosted NZB** do zurg | Você quer NZBs sem gerenciar credenciais de servidor de notícias nem decodificação local |
| Resultado Usenet do DMM enviado ao Real-Debrid | O serviço de transferência hospedado do DMM baixa e o envia para **sua biblioteca do Real-Debrid** | Real-Debrid e uma cota disponível de transferência do DMM | Você já assiste pelo RD e quer esse lançamento lá; não é necessária conta NNTP pessoal |
| Resultado de pesquisa na Easynews | A Easynews serve um download/stream HTTP direto | Sua própria conta Easynews | Assistir ou transmitir pelo DMM, ou usar a rota Easynews Cast/Kodi, sem montar uma biblioteca de NZB |
| Link direto de download HTTP(S) | Um player/fonte HTTP compatível, ou um provedor que suporte esse download | Acesso à URL real da mídia; uma conta de provedor adequada se for importar/desbloquear lá | Você já tem a URL de um arquivo em vez de um torrent/NZB |
| Arquivos no seu disco ou NAS | Seu servidor de arquivos/mídia | Armazenamento local e um player que consiga acessá-lo | Propriedade offline, vídeos caseiros ou para manter uma coleção existente |

O zurg suporta **Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud e Debrid-Link**. Você pode combinar contas em uma mesma biblioteca. Cotas de cache e disponibilidade de arquivos ainda variam. Um selo de "cached" é uma evidência, não uma garantia de reprodução. Veja [provedores](../zurg/providers/index.md).

### “Usenet sem conta de Usenet”: qual caminho? {#usenet-without-a-usenet-account-which-route}

[Abra o mapa do Usenet em tamanho real](../assets/setup-routes/usenet.svg).

```mermaid
flowchart TD
    N[NZB or Usenet search result] --> O{Who fetches it?}
    O --> A[Your news accounts]
    A --> J[Jellyfin NZB plugin]
    J --> F[Compatible Jellyfin clients]
    A --> Z[zurg direct Usenet]
    Z --> V[Your chosen zurg playback route]
    O --> T[TorBox Pro hosted Usenet]
    T --> B[TorBox completed files]
    B --> C[DMM TorBox Cast, the Kodi addon or zurg hosted NZB library]
    O --> D[DMM hosted transfer]
    D --> R[Your Real-Debrid library]
    R --> P[Your chosen RD playback route]
```

**Escolha NZBs hospedados no TorBox** quando quiser que o TorBox baixe e repare. O DMM envia o NZB para lá. Os nightlies atuais do zurg usam o tipo de provedor `torbox_nzb` e aceitam NZBs do diretório de observação e da interface SABnzbd. [Usenet hospedado no TorBox](../zurg/providers/torbox-nzb.md) tem a configuração do zurg. Quando o conteúdo não está em cache, o download precisa terminar antes de tocar. Os downloads dividem os slots com os torrents. Arquivos retidos podem expirar, e o zurg não garante buscar de novo um release expirado. Guarde o NZB para buscar outra vez.

**Escolha Usenet direto** quando o zurg deve ler pelas suas próprias contas de notícias, incluindo contas de fallback ou de bloqueio. Ele usa `nzb` com as credenciais NNTP. Um login de servidor de notícias do TorBox também entra aqui. É separado dos NZBs hospedados no TorBox. Veja [NNTP do TorBox](../zurg/providers/torbox-news-server.md) e [os planos dele](https://torbox.app/pricing).

**Uma instância do zurg usa `nzb` ou `torbox_nzb`, nunca os dois.** Ambos controlam o diretório de observação de NZBs. Rode os dois com instâncias e diretórios de trabalho separados. Com `dmm_api_key` nas duas, [desligue a fonte `dmm-wanted` em uma delas](../zurg/guides/dmm-wanted.md#two-zurgs-on-one-key), senão cada título da lista de desejados será buscado duas vezes. Qualquer um dos dois pode ficar junto com provedores de torrent. O addon Stremio do zurg envia a escolha dele para qualquer conta NZB que a instância tenha. Com `torbox_nzb`, só um release que o TorBox já tem começa dentro da espera do addon, e só quando não há outro envio de NZB na fila.

**Escolha DMM → Real-Debrid** quando quiser o release na sua biblioteca do RD. É uma transferência hospedada, com filas e cotas. Um job sem cache leva tempo. Isso não adiciona suporte NNTP nativo ao Real-Debrid nem a outros provedores debrid. O resultado no DMM e a [página Transfers](https://debridmediamanager.com/transfers) mostram o progresso.

No Easynews, **Watch** e **Cast** tocam os arquivos HTTP dele, e **Download NZB** salva o NZB do release. **Send to zurg** coloca esse NZB na sua lista de desejados de patrocinador. Isso exige um backend NZB configurado. Um login do Easynews no DMM não configura a conta NZB do zurg.

### E os links HTTP? {#what-about-http-links}

O diálogo **Add** do TorBox no DMM aceita links HTTP(S) diretos como downloads web. O zurg os expõe em `__downloads__`. Um item ali não vira automaticamente um item identificado na biblioteca do rex. Downloads sem restrição do Real-Debrid também podem aparecer ali. O DMM TorBox Cast inclui downloads web e Usenet concluídos, além de torrents. Uma página web pode ainda precisar de outra integração por causa de logins, URLs que expiram, DRM ou player próprio.

**O rex suporta mídia HTTP(S) em streaming pela sua API de feed.** Uma [fonte ou addon](../rex/any-source.md) envia o endereço da mídia e os metadados. Depois, o rex disponibiliza isso nos apps do Plex. O servidor de arquivos e o produtor do feed podem ser separados. Não é preciso ter conta no zurg nem em serviço debrid. O [rex-stremio](../rex/stremio.md) faz isso para addons compatíveis do Stremio. Magnets puros e streams só de torrent não funcionam. HLS precisa da configuração do FFmpeg no rex. O rex usa a identidade que a fonte fornece.

## Decida como os títulos são adicionados {#decide-how-titles-get-added}

A aquisição e a reprodução são escolhas separadas. Você pode mudar a forma como um título é solicitado sem trocar o app em que assiste.

| Como você escolhe os títulos | Rota | Por que usar? |
|---|---|---|
| Escolher a versão exata | Busca/biblioteca do DMM → provedor; ou um NZB → seu backend NZB selecionado | Controle você mesmo a edição, o tamanho e a versão |
| Pressionar Want, ou seguir uma lista do Trakt/MDBList | [DMM Wanted](../zurg/guides/dmm-wanted.md) → aquisição do zurg | Filmes e novos episódios automáticos sem rodar Sonarr/Radarr; exige patrocínio |
| Pedidos da família no Seerr/Overseerr/Jellyseerr | [Seerr pelo DMM](../dmm/seerr.md) → Wanted → zurg, ou [adaptador Seerr do zurg](../zurg/guides/acquisition.md) → aquisição do zurg | Interface de pedidos conhecida sem um servidor arr; exige patrocínio. O Seerr precisa ser configurado com um servidor Plex, Jellyfin ou Emby |
| Já tem uma watchlist no Plex | [Watchlist do Plex](../zurg/guides/plex-watchlist.md) → aquisição do zurg | Continue adicionando títulos no Plex e deixe o zurg buscar nos seus indexadores configurados |
| Quer monitoramento detalhado e perfis de qualidade no Sonarr/Radarr | DMM ou seus indexadores → arr → interface de download-client do zurg → biblioteca | Mantém as decisões e o fluxo de importação do arr; mais serviços e configuração de caminhos |
| Quer escolher apenas na hora de apertar Play | DMM Cast/Kodi, outro addon de streaming, ou a busca do zurg no Stremio | Não é preciso montar antecipadamente uma biblioteca gerenciada com todos os títulos |

Para a rota arr recomendada com DMM + zurg, **o DMM é o indexador e o zurg é o download client**. O DMM oferece [Torznab](https://debridmediamanager.com/torznab) e [Newznab](https://debridmediamanager.com/newznab). Ambos exigem patrocínio ativo. O Prowlarr é opcional. O zurg fornece interfaces [qBittorrent](../zurg/guides/sonarr-radarr-torrents.md) e [SABnzbd](../zurg/guides/sonarr-radarr.md). Você não precisa desses apps de download ao lado do zurg. [O zurg também pode buscar para o arr](../zurg/guides/sonarr-radarr-fetch.md).

Se você quer **cópias locais completas**, baixe os arquivos do seu provedor ou do zurg. Você também pode usar o recurso de download offline de um player ou um downloader comum e uma biblioteca em disco. Verifique as cotas e reproduza os arquivos salvos sem depender da rede. Os arquivos virtuais do zurg, os links `.strm` e os [catálogos locais de debrid](../zurg/guides/local-libraries.md) não são cópias offline. Os catálogos locais guardam apenas registros. A reprodução continua dependendo do provedor.

## Os prós e contras que importam antes de instalar {#the-tradeoffs-that-matter-before-installing}

| Pergunta | O que muda sua escolha |
|---|---|
| Outra máquina precisa ficar ligada? | Rotas hospedadas de Cast/Kodi, WebDAV do provedor e DMM Watch não precisam de um servidor seu. zurg, rex, rex-stremio e plugins de media-server precisam que o host esteja ligado enquanto você assiste. Em um dispositivo Android, zurg+rex executa zurg e rex, e rex for Android executa rex com seus addons, incluindo addons do Stremio; rex-stremio e plugins de media-server ainda precisam de um host comum. Um host alugado/gerenciado muda quem o administra, não a rota em si. |
| Sua TV vai reproduzir o arquivo? | Rotas WebDAV e de addons dependem dos codecs, do áudio e das legendas do player. zurg entrega os bytes; ele não é um transcodificador de vídeo. Plex Media Server, Jellyfin, Emby ou rex com FFmpeg podem converter quando necessário, com o hardware e as capacidades adequadas do servidor/app. |
| Quanto espaço em disco? | O streaming evita armazenar a coleção inteira. Reserve espaço para bancos de dados, artes, caches e qualquer trabalho de reparo, transcodificação ou download offline. “Sem download completo antes” não significa zero uso de disco. |
| Quem paga a banda? | As cotas de tráfego do provedor continuam valendo. Um proxy no servidor carrega o tráfego de reprodução e usa a banda de saída dele; na reprodução direta, a conexão passa para quem assiste. A análise da biblioteca também pode ler arquivos remotos. |
| Vai funcionar fora de casa? | Addons hospedados evitam expor o seu servidor. Serviços self-hosted precisam de um endereço acessível com segurança; um endereço de LAN sozinho não funciona remotamente. Veja [acesso remoto do rex](../rex/any-source.md#use-it-outside-your-home-optional) e o [guia de HTTPS do Stremio](../zurg/guides/stremio.md#installing-it-on-another-device). |
| A família pode usar ao mesmo tempo? | Confira as regras de IP/concorrência do seu provedor e o modelo de compartilhamento do servidor. O uso do Real-Debrid precisa ficar em um único IP público; links diretos para casas diferentes podem violar essa regra, mesmo quando uma biblioteca central os forneceu. Não ative redirecionamentos sem entender de onde os downloads se originam. |
| Pelo que eu pago? | Mantenha separados: assinaturas dos provedores, acesso a indexadores, apoio ao DMM, hospedagem e compras de player/servidor. O site básico do DMM e o rex para uso pessoal são gratuitos; também é gratuito o [rex para Android](../rex/android.md). zurg+rex, que também conecta sua biblioteca debrid e Usenet ao rex no Android, é para apoiadores. Os nightlies atuais do zurg e a distribuição de plugins do DMM são benefícios de apoio; Wanted e as APIs de indexadores do DMM também exigem apoio. O rex-stremio não exige. [O que um apoio oferece](sponsorship.md) lista todos os benefícios e onde configurá-los. |
| Uma entrada do catálogo garante reprodução? | Não. Catálogos de addons descrevem títulos; arquivos na nuvem podem expirar; torrents podem não ter fontes; artigos Usenet podem estar faltando. Escolha a rota cujo comportamento de falha e de espera você aceita. |

Um cliente compatível também pode ser um app de terceiros. [O Infuse se conecta a Plex, Emby e Jellyfin](https://support.firecore.com/hc/en-us/articles/360006462093-Streaming-from-Plex-Emby-and-Jellyfin). Você pode não precisar de um mount separado do zurg. Verifique o plugin e o cliente juntos.

O Infuse oferece suporte a [WebDAV e outros compartilhamentos de rede](https://support.firecore.com/hc/en-us/articles/215090977-Streaming-From-a-Mac-PC-or-NAS). Um arquivo `.strm` dá a um player compatível, como o Kodi, uma URL. Ele não é um substituto universal para um mount. Confira o cliente e esteja preparado para comportamentos diferentes de proxy e failover. Não use `.strm` como configuração normal do Plex Media Server.

Também existe uma [versão gratuita antiga do zurg](https://github.com/debridmediamanager/zurg-public/releases). Ela é somente Real-Debrid e usa um formato de configuração diferente. As rotas multiprovedor, de Usenet e de Android aqui usam os nightlies de apoiadores.

**O rex tem limites de compatibilidade próprios.** Ele é um servidor de app Plex independente. Não é o Plex Media Server nem um plugin do Plex. Use o [FAQ](../rex/faq.md) para dispositivos testados, transcodificação, uso remoto e a recomendação de conta nova. Um servidor Plex tradicional pode rodar ao lado do rex.

## Necessidades que podem mudar o caminho {#needs-that-can-change-the-route}

| Também preciso… | O que escolher ou verificar |
|---|---|
| Arquivos locais e títulos da nuvem juntos | Mantenha seu servidor Plex/Jellyfin/Emby atual e adicione o mount ou o plugin correspondente. O rex pode combinar várias fontes de feed, incluindo uma fonte HTTP para arquivos locais; ainda assim, ele precisa dos metadados delas. |
| Legendas automáticas | Legendas fornecidas pelo player ou embutidas podem bastar. Para um fluxo com arr, [Bazarr com zurg](../zurg/guides/subtitles.md) grava arquivos de legenda locais ao lado dos vídeos virtuais; esses arquivos não chegam ao DMM Cast, ao addon do Kodi, ao DMM Watch nem ao addon Stremio do zurg; eles chegam ao Kodi como uma fonte WebDAV do zurg. O rex também tem Search Subtitles sem o Bazarr. |
| Meu histórico de itens assistidos ao trocar de servidor | Leia [migrando do Plex](../rex/from-plex.md) e [importando o estado de assistido](../rex/import-watched.md) antes de trocar; mudar a fonte não migra automaticamente o histórico de todos os apps. |
| Compartilhar uma seleção com alguém que tem conta própria | As hashlists do DMM compartilham escolhas de releases para que outras pessoas as adicionem às contas delas. Elas não transferem suas credenciais nem hospedam a reprodução. Compartilhar um servidor é outro caminho, sujeito às regras de compartilhamento e do provedor. |
| Uma VPS ou host remoto com banda limitada | Verifique se a rota faz proxy ou redirecionamento da reprodução. As [configurações de direct-download do rex](../rex/direct-download.md) explicam as opções; redirecionamentos mudam o IP público do downloader e podem expor URLs do provedor. |

## Outras mídias e configurações existentes {#other-media-and-existing-setups}

- **Música:** [fontes de música do rex](../rex/music.md) alimentam o Plexamp e os apps do Plex compatíveis. Uma fonte pode ser um addon ou um zurg configurado para música. Não presuma que um addon de filmes/séries também forneça música. [DMM Music](https://debridmediamanager.com/music) é uma prova de conceito apenas para Real-Debrid, não um app de música completo.
- **TV ao vivo:** [a rota de TV ao vivo do rex](../rex/live-tv.md) oferece canais e um guia nos apps documentados. Canais ao vivo do rex-stremio, por outro lado, formam uma biblioteca de canais; essa não é a mesma interface de guia. Verifique a disponibilidade da fonte. O rex não oferece gravação DVR.
- **Vídeos caseiros, gravações e fotos:** use um servidor de mídia que você já tenha, ou uma [fonte do rex que você controle](../rex/addons.md). O [tutorial de vídeos caseiros](../rex/addon-home-videos.md) mostra a última opção. O zurg também pode fornecer quadrinhos como fotos para o rex; o suporte nos apps varia.
- **Addons de Kodi/Stremio que você já usa:** se o seu já oferece a experiência que você quer, mantenha. O DMM pode ser o lugar onde você seleciona e gerencia os lançamentos sem substituir o seu player. O suporte a provedores, Usenet e HTTP varia entre addons; a rota do DMM não é uma garantia de compatibilidade com todos os addons.
- **Outro montador/downloader de debrid já instalado:** veja [as opções de migração](../zurg/migrate/index.md) antes de trocar. Uma configuração que funciona não precisa de mais uma camada só porque ela existe.
- **Apps nativos em desenvolvimento:** o Usenet TV não é uma configuração lançada na loja de apps que eu recomendaria aqui. O Yomu TV é um projeto separado de leitura/audiolivros, não uma rota para esta pilha de filmes/séries. Nenhum dos dois é necessário para as rotas acima.

## Cinco pontos de partida comuns {#five-common-starting-points}

1. **“Eu tenho Stremio ou Nuvio e RD.”** Comece com o DMM Cast. Adicione o zurg só quando você quiser uma biblioteca compartilhada, automação ou outro consumidor que precise dele.
2. **“Eu tenho TorBox Pro e quero os NZBs daquele post.”** Envie o NZB para o TorBox pelo DMM. Use o TorBox Cast para assistir no Stremio ou no Nuvio, o addon do Kodi para assistir no Kodi, ou o backend hospedado de NZB do zurg para alimentar a rota de biblioteca/player que você escolheu.
3. **“Eu já tenho Jellyfin.”** Comece com o plugin do seu provedor. Escolha o zurg separado quando precisar do sistema de arquivos compartilhado, de automação ou de recursos de backend mais amplos.
4. **“Quero os apps do Plex, sem montagens, e meus addons atuais.”** Use o rex-stremio com o rex. Use o zurg como fonte no lugar disso quando o que você quer expor for sua biblioteca gerenciada de debrid/Usenet. As duas fontes podem alimentar o mesmo rex.
5. **“Tenho contas de Usenet e quero Sonarr/Radarr.”** Use o DMM Newznab ou seus indexadores atuais, a rota NZB/SABnzbd do zurg e uma rota de reprodução da primeira tabela. Para arquivos locais permanentes, escolha um downloader comum ou salve cópias completas explicitamente; importações virtuais sozinhas não são arquivos offline.

Ainda em dúvida? Conte para nós **seu dispositivo ou player, suas contas atuais, se um host pode ficar ligado e se você quer reprodução sob demanda ou uma biblioteca automática**. Essas respostas normalmente definem a rota. [Obtendo ajuda](remote-help.md) indica onde pedir ajuda.
