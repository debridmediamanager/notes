# Qual indexador devo usar no Sonarr e no Radarr para debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Use o **DMM como indexador** e o **zurg como cliente de download**. O DMM pesquisa os lançamentos. O zurg recebe um pedido de download, adiciona-o ao seu provedor e disponibiliza os arquivos para importação. Os dois recursos exigem um [patrocínio](../guides/sponsorship.md).

Por exemplo, uma pesquisa no Radarr com `/rd/cached` retorna os lançamentos que o DMM registrou como em cache no Real-Debrid. Com `/rd`, você também vê os lançamentos que não estão em cache. Um acerto de cache descreve o que o DMM sabe no momento da pesquisa. O provedor ainda precisa aceitar o pedido de download.

## Qual feed {#which-feed}

Cada feed é uma URL. Coloque a da sua serviço no Sonarr, Radarr ou Prowlarr:

| Seu serviço | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

Os feeds do Real-Debrid, AllDebrid e Debrid-Link vêm dos registros próprios do DMM. Para TorBox, Premiumize e Offcloud, primeiro é preciso vincular a chave desse serviço: na [página Torznab do DMM](https://debridmediamanager.com/torznab), use **Link a provider key**.

Todo release em cache aparece com **100 seeders**. Tire `/cached` da URL para receber todos os releases que o DMM conhece, com os que estão em cache primeiro. Um release que não está em cache precisa então ser baixado no seu serviço debrid antes de tocar. A [página Torznab do DMM](https://debridmediamanager.com/torznab) lista mais combinações.

## O que você precisa {#what-you-need}

- **Um patrocínio.** Patrocine pelo [gatekeeper](https://gatekeeper.debridmediamanager.com/). Ele te dá a sua chave de API do DMM. A mesma chave de 64 caracteres funciona para Torznab e Newznab.
- **zurg como cliente de download.** O zurg responde ao Sonarr e ao Radarr como um qBittorrent para torrents e como um SABnzbd para Usenet. Ambos estão nas builds noturnas do zurg, que vêm com o mesmo patrocínio.

## Adicione o feed ao Sonarr ou ao Radarr {#add-the-feed-to-sonarr-or-radarr}

1. No Sonarr ou no Radarr, abra **Settings**, depois **Indexers**, e clique em **+**.
2. Escolha **Torznab**.
3. Preencha:
   - **Name**: `DMM`
   - **URL**: o feed do seu serviço na tabela acima
   - **API Path**: `/api`
   - **API Key**: sua chave de API do DMM
4. Clique em **Test**. Um check verde significa que o DMM respondeu. Clique em **Save**.

Para Usenet, escolha **Newznab** no passo 2 e use `https://debridmediamanager.com/api/newznab` como URL. O resto é igual.

**Usando o Prowlarr?** [Adicione o feed e conecte cada app](prowlarr.md). Depois que sincronizar, teste a entrada no Sonarr e no Radarr. [Compare os feeds completo e em cache](torznab-comparison.md) se alguns resultados parecerem faltar.

## Adicione o zurg como cliente de download {#add-zurg-as-the-download-client}

O indexador encontra os lançamentos. O zurg é quem os coloca na sua conta debrid e permite que o Sonarr e o Radarr os importem sem copiar nada.

- Torrents: [Sonarr e Radarr com torrents](../zurg/guides/sonarr-radarr-torrents.md). O zurg responde como um qBittorrent.
- Usenet: [Sonarr e Radarr para Usenet](../zurg/guides/sonarr-radarr.md). O zurg responde como um SABnzbd.

Com os dois configurados, um envio do feed do Real-Debrid já estava na biblioteca do Radarr 10 segundos depois de enviado.

## Onde o pedido parou? {#where-did-the-request-stop}

1. **Busca.** Verifique o histórico de indexadores no app que enviou o pedido. Um `429` do Torznab do DMM significa que o limite de requisições foi atingido. Os [limites do Torznab](https://debridmediamanager.com/torznab) normalmente permitem 20 buscas por minuto por patrocínio. Uma chave compartilhada entre Sonarr e Radarr tem um único orçamento. Pause as buscas repetidas e deixe a janela passar antes de tentar novamente um título.
2. **Cache.** Se a busca teve sucesso mas voltou vazia, compare o mesmo título com e sem `/cached`. Um resultado que aparece apenas no feed mais amplo significa que o filtro de cache excluiu esse resultado. Se ambos estiverem vazios, verifique o título, o provedor e os outros filtros.
3. **Captura.** Se o lançamento apareceu mas o cliente o recusou, compare o histórico do cliente de download com o log do zurg no momento do pedido. Verifique qual serviço reportou o erro antes de alterar as configurações do indexador.
4. **Importação.** Se o cliente terminou o download, veja o caminho informado na fila do Sonarr ou do Radarr. O processo de importação precisa conseguir ver e ler esse caminho. No Docker, verifique o caminho dentro do contêiner que faz a importação. Se o Sonarr mostrar [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md), compare os dois caminhos. Veja [o passo a passo da importação de torrents](../zurg/guides/sonarr-radarr-torrents.md).

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| **Test** mostra `Invalid API Key` | A chave de API do DMM está errada ou cortada. Copie-a de novo na página [Torznab](https://debridmediamanager.com/torznab) do DMM ou no [gatekeeper](https://gatekeeper.debridmediamanager.com/). O DMM também recusa uma chave cujo patrocínio venceu. Renove-o no gatekeeper. |
| `Invalid API Key` no feed do TorBox, Premiumize ou Offcloud, embora a chave funcione nos outros | Sua chave desse serviço não está vinculada. O DMM responde `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Vincule-a em **Link a provider key** na [página Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | A URL termina em `/api`. O Sonarr e o Radarr adicionam o **API Path** sozinhos. Remova `/api` da URL. |

Ainda com problemas? Pergunte no fórum **dmm-support** no [Discord](https://discord.com/invite/7u4YjMThXP). [Pedindo ajuda](../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### Preciso do Prowlarr? {#do-i-need-prowlarr}

Não. Adicione o feed direto no Sonarr e no Radarr. O Prowlarr só economiza o trabalho de digitar duas vezes.

### Preciso de outros indexadores? {#do-i-need-other-indexers}

Não para começar. Você pode adicionar seus próprios indexadores de torrent ao lado do DMM depois. Um lançamento vindo deles passa pelo zurg do mesmo jeito.

### O Seerr funciona com isso? {#does-seerr-work-with-this}

Sim. Seerr, Overseerr e Jellyseerr também podem usar o DMM no lugar do Sonarr e do Radarr. Veja [Seerr pelo DMM](seerr.md).

### Existe um indexador gratuito do DMM? {#is-there-a-free-indexer-from-dmm}

Os feeds são um benefício para apoiadores. Sem um, pesquise no próprio [DMM](https://debridmediamanager.com) e adicione os lançamentos à sua conta debrid a partir de lá. Com o Real-Debrid, o build público gratuito do zurg então [monta-os como um drive](../zurg/guides/mount-real-debrid.md) para o Plex.
