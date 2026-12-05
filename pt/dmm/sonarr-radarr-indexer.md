# Qual indexador devo usar no Sonarr e no Radarr para debrid? {#what-indexer-should-i-use-in-sonarr-and-radarr-for-debrid}

Use o **feed Torznab do DMM** com o **zurg** como cliente de download. O feed lista os lançamentos que o seu serviço debrid já tem em cache. O Sonarr ou o Radarr pega um deles e o zurg o coloca na sua conta debrid. O episódio ou filme é importado alguns segundos depois. Nada é baixado e um lançamento pego nunca fica esperando por um torrent sem seeders. Para Usenet, o feed **Newznab** do DMM faz o mesmo trabalho. Os dois feeds são para [patrocinadores do DMM](../guides/sponsorship.md) e pedem a sua chave de API do DMM.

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

1. No Sonarr ou Radarr, abra **Settings**, depois **Indexers**, e pressione **+**.
2. Escolha **Torznab**.
3. Preencha:
   - **Name**: `DMM`
   - **URL**: o feed do seu serviço da tabela acima
   - **API Path**: `/api`
   - **API Key**: sua chave de API do DMM
4. Pressione **Test**. Uma marca de verificação verde significa que o DMM respondeu. Pressione **Save**.

Para Usenet, escolha **Newznab** no passo 2 e use `https://debridmediamanager.com/api/newznab` como URL. O resto é igual.

**Prefere usar o Prowlarr?** Abra **Indexers**, pressione **Add Indexer** e escolha **Generic Torznab**. Preencha **Url**, **API Path** e **API Key** do mesmo jeito, pressione **Test** e salve. Depois o Prowlarr passa o feed para o Sonarr e o Radarr por conta própria.

## Adicione o zurg como cliente de download {#add-zurg-as-the-download-client}

O indexador encontra os lançamentos. O zurg é quem os coloca na sua conta debrid e permite que o Sonarr e o Radarr os importem sem copiar nada.

- Torrents: [Sonarr e Radarr com torrents](../zurg/guides/sonarr-radarr-torrents.md). O zurg responde como um qBittorrent.
- Usenet: [Sonarr e Radarr para Usenet](../zurg/guides/sonarr-radarr.md). O zurg responde como um SABnzbd.

Com os dois configurados, um envio do feed do Real-Debrid já estava na biblioteca do Radarr 10 segundos depois de enviado.

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| **Test** diz `Invalid API Key` | A chave de API do DMM está errada ou cortada. Copie de novo na página [Torznab](https://debridmediamanager.com/torznab) do DMM ou no [gatekeeper](https://gatekeeper.debridmediamanager.com/). O DMM também recusa uma chave cuja assinatura de apoio expirou. Renove no gatekeeper. |
| `Invalid API Key` no feed do TorBox, Premiumize ou Offcloud, embora a chave funcione nos outros | A sua chave desse serviço não está vinculada. O DMM responde `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Vincule em **Link a provider key** na [página Torznab](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | A URL termina em `/api`. O Sonarr e o Radarr adicionam o **API Path** sozinhos. Remova `/api` da URL. |
| A busca não encontra nada | O DMM ainda não tem nenhum lançamento em cache desse título no seu serviço. Tente a URL sem `/cached` ou pesquise o título no [DMM](https://debridmediamanager.com). |
| Os downloads falham ou nunca são importados | Isso é do cliente de download. Veja a solução de problemas em [Sonarr e Radarr com torrents](../zurg/guides/sonarr-radarr-torrents.md). |

Ainda com problemas? Pergunte no fórum **dmm-support** do [Discord](https://discord.com/invite/7u4YjMThXP). [Pedindo ajuda](../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### Preciso do Prowlarr? {#do-i-need-prowlarr}

Não. Adicione o feed direto no Sonarr e no Radarr. O Prowlarr só economiza o trabalho de digitar duas vezes.

### Preciso de outros indexadores? {#do-i-need-other-indexers}

Não para começar. Você pode adicionar seus próprios indexadores de torrent ao lado do DMM depois. Um lançamento vindo deles passa pelo zurg do mesmo jeito.

### O Seerr funciona com isso? {#does-seerr-work-with-this}

Sim. Seerr, Overseerr e Jellyseerr também podem usar o DMM no lugar do Sonarr e do Radarr. Veja [Seerr pelo DMM](seerr.md).

### Existe um indexador gratuito do DMM? {#is-there-a-free-indexer-from-dmm}

Os feeds são um benefício para apoiadores. Sem um, pesquise no próprio [DMM](https://debridmediamanager.com) e adicione os lançamentos à sua conta debrid a partir de lá. Com o Real-Debrid, o build público gratuito do zurg então [monta-os como um drive](../zurg/guides/mount-real-debrid.md) para o Plex.
