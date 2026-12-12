# O que é o DMM e como eu uso? {#what-is-dmm-and-how-do-i-use-it}

[Debrid Media Manager](https://debridmediamanager.com) (DMM) é um site gratuito para encontrar filmes e séries e adicioná-los à sua conta debrid: Real-Debrid, AllDebrid, TorBox, Premiumize, Offcloud ou Debrid-Link. Você entra com essa conta, pesquisa um título e pressiona **Instant RD** (ou o botão do seu serviço) em uma versão. Ela entra na sua biblioteca na hora, pronta para assistir pelo DMM, no Stremio ou no Kodi, ou no Plex através do [zurg](../zurg/index.md).

O DMM é open source e não faz parte do Real-Debrid nem de qualquer outro serviço. Os arquivos ficam no seu serviço debrid.

[Experimente o DMM Mobile no Android](android.md) para navegar e assistir à sua biblioteca em celular, tablet ou TV. Já está com a conta conectada? [Pule para os guias de players, listas e automação](#where-to-go-next).

## Assista ao tutorial de um minuto {#watch-the-one-minute-walkthrough}

Siga *Sintel* desde a busca até a sua biblioteca, depois veja como reproduzi-lo no Stremio. Este exemplo usa o Premiumize, então o botão aparece como **Instant PM**.

<iframe src="https://www.youtube-nocookie.com/embed/p4YGfweur5s" title="Debrid Media Manager · 60 s" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Assista no YouTube em [inglês](https://youtu.be/B_F9QplC8LI) ou [português brasileiro](https://youtu.be/p4YGfweur5s).

## Entrar {#sign-in}

1. Abra [debridmediamanager.com](https://debridmediamanager.com) e clique no seu serviço: **Login with Real Debrid**, **Login with AllDebrid**, **Login with Torbox**, **Login with Premiumize**, **Login with Offcloud** ou **Login with Debrid-Link**.
2. No Real-Debrid, clique em **Sign in with Real-Debrid**. O DMM mostra um código: clique em **Open real-debrid.com/device**, digite o código lá e aprove. A página do DMM termina sozinha. Você também pode colar o seu [API token](../guides/real-debrid-api-token.md) em **or paste an API key** e clicar em **Save API Key**.
3. Outros serviços: siga a página de login deles. Quando pedir uma chave de API, copie-a da sua conta nesse serviço, cole e clique em **Save API Key**.

![Página de login do DMM](../assets/dmm-index/01-sign-in.webp)

Tem outro serviço também? Abra **Debrid services** na página inicial do DMM e clique no botão **Login** dele, por exemplo **AllDebrid Login**.

Só tem Easynews? Clique em **Login with Easynews**. Você pode pesquisar no Easynews e enviar para o Stremio, mas a biblioteca precisa de uma conta debrid. Apoiadores também podem entrar com **Login with DMM key**.

## Pesquise um filme ou série {#search-a-movie-or-show}

1. Digite um título em **Search movies & shows...** na página inicial. Escolha um dos resultados sugeridos, ou pressione **Search** para ver a lista completa.
2. Pressione o pôster. A página do título lista os lançamentos que o DMM encontrou.
3. Pressione o chip do seu serviço acima dos resultados (**RD**, **PM** e assim por diante) para mostrar apenas os lançamentos que ele já tem.

![Página inicial do DMM depois de fazer login](../assets/dmm-index/02-home.webp)

## O que significam os botões de um lançamento {#what-the-buttons-on-a-release-mean}

![Releases de Sintel no DMM, logado com Premiumize](../assets/dmm-index/03-results.webp)

| Botão | O que faz |
|---|---|
| **Instant RD** (**Instant TB**, **Instant AD**, **Instant PM**, **Instant OC**, **Instant DL**) | Seu serviço já tem este release. Clique nele e ele vai pra sua biblioteca na hora. |
| **DL with RD** (**DL with TB** e assim por diante; **Add to DL** no Debrid-Link) | Seu serviço ainda não tem. Clicar nele adiciona mesmo assim, e o serviço baixa primeiro. Escolha um **Instant** se quiser assistir agora. [Por que isso acontece](../guides/torrent-being-downloaded-to-debrid.md). |
| **RD (100%)** (**PM (100%)** e assim por diante) | Está na sua biblioteca. O número mostra até onde o download chegou. Clique nele para remover da sua biblioteca. |
| **Check RD** (**Check AD**, **Check DL**) | Pergunta a esse serviço se ele tem este release em cache agora. |
| **Cast (RD)** (**Cast (PM)** e assim por diante) | Envia o release para o Stremio. Veja [DMM no Stremio](stremio.md). |
| **Watch** | Abre uma aba **Ready to play**. Clique em **Play** e seu player abre. Escolha o player em **Settings** → **Video player**. |
| **Copy** | Copia o magnet link do release e mostra **Magnet link copied.** Com **Download .magnet files instead of copy** marcado em **Settings**, o botão mostra **Download** e salva um arquivo .magnet. |
| **Report** | Sinaliza um release ruim: **XXX / Porn Content**, **Incorrect IMDB ID**, **Malware / Executable File** e, em séries, **Tagged for Wrong Season**. |

A aba **Usenet**, ao lado de **Torrents**, lista releases Usenet do mesmo título. **NZB** baixa um deles. Para enviá-los para sua biblioteca, é preciso ter Real-Debrid ou TorBox. Tem Easynews? Adicione em **Settings** e ele também será pesquisado aqui.

## Sua biblioteca {#your-library}

Pressione **Library** na página inicial. Ela lista tudo o que existe nas contas com as quais você entrou: nome, tamanho, status e quando foi adicionado.

![The library's search box and buttons](../assets/dmm-index/04-library.webp)

- Pesquise com **search by filename/hash/id, supports regex**, ou filtre por **Movies**, **TV shows** e **Others**.
- Pressione uma linha para ver os detalhes dela e os botões **Hashlist**, **Delete**, **Cast** e **Copy**. Os ícones no fim de cada linha fazem o mesmo.
- **Backup** salva sua lista em um arquivo `.dmm.json`. **RD Restore** (**PM Restore** e assim por diante) adiciona de volta uma lista salva.
- **Share List** transforma o que está sendo mostrado, ou o que você selecionou, em uma [lista de hashes](hashlists.md) que outras pessoas podem adicionar às próprias contas.
- **Delete List** apaga tudo o que está sendo mostrado, depois de uma confirmação com **Yes, delete!**. Pesquise ou selecione antes.

## Para onde ir depois {#where-to-go-next}

### Gerencie sua biblioteca {#manage-your-library}

- [TorBox no DMM](torbox.md) cobre planos, Instant TB e Usenet no TorBox Pro.
- [Compartilhe ou importe listas de hashes](hashlists.md) para adicionar uma coleção de lançamentos de uma vez.
- [Adicione os botões do DMM ao Safari](safari.md) no IMDb, Trakt e outros sites.

### Assistir no Stremio {#watch-in-stremio}

- [Instale o DMM Cast](stremio.md) para reproduzir uma versão que você escolheu no DMM.
- [Experimente o DMM Cast junto com o Debridio](../guides/debridio-to-dmm-cast.md) para manter seu addon de descoberta.
- [“Torrent is being downloaded to debrid”](../guides/torrent-being-downloaded-to-debrid.md) explica a tela verde e como encontrar uma versão em cache.

### Automatize buscas e pedidos {#automate-searches-and-requests}

- [Adicione o DMM como indexador no Sonarr ou Radarr](sonarr-radarr-indexer.md) com o zurg como cliente de download.
- [Encontre resultados em cache no Prowlarr](prowlarr.md) ou [compare os feeds Torznab](torznab-comparison.md).
- [Use a lista de desejados do DMM](../zurg/guides/dmm-wanted.md) para que o zurg busque os títulos que você marcar com **Want** ou seguir no Trakt, MDBList, TMDB ou Simkl.
- [Conecte o Seerr, Overseerr ou Jellyseerr](seerr.md) para enviar pedidos para a sua lista de desejados.

Os indexadores, a lista de desejados e a integração com o Seerr exigem um patrocínio ativo. Use a sua chave de API do DMM nos feeds [Torznab](https://debridmediamanager.com/torznab) e [Newznab](https://debridmediamanager.com/newznab). [O que um patrocínio oferece](../guides/sponsorship.md) lista os recursos e onde configurá-los.

### Como o DMM funciona com zurg e rex {#how-dmm-works-with-zurg-and-rex}

- **zurg** pergunta ao DMM qual filme ou episódio é cada arquivo. Um patrocinador obtém a chave de API do DMM em [gatekeeper](https://gatekeeper.debridmediamanager.com/). Sem ela, o zurg depende dos nomes dos arquivos e menos títulos são encontrados. [rex com zurg](../rex/with-zurg.md#why-dmm-places-the-files) explica a diferença.
- **rex-direct** dá a um rex reivindicado seu próprio endereço e certificado. Veja [rex-direct](../rex/any-source.md#rex-direct).

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| **Real-Debrid rejected that API key.** | O token que você colou não funciona. Copie-o de novo em [real-debrid.com/apitoken](https://real-debrid.com/apitoken), ou clique em **Sign in with Real-Debrid**. Mais detalhes em [Your Real-Debrid API token](../guides/real-debrid-api-token.md). |
| **That code expired before it was approved. Try again.** | O código do Real-Debrid expirou. Clique em **Sign in with Real-Debrid** de novo e aprove o novo código mais rápido. |
| **Your TorBox account is on the free plan, which has no API access. DMM needs a paid TorBox plan.** | O plano gratuito do TorBox não pode ser usado com o DMM. Faça upgrade para um plano pago, ou entre com outro serviço. |
| Only **DL with RD** buttons, no **Instant RD** | Seu serviço não tem nenhum desses lançamentos em cache. Clique em um deles e espere baixar, ou tente outro lançamento. |

Ficou com dúvida? Pergunte no fórum **dmm-support** no [Discord](https://discord.com/invite/7u4YjMThXP). [Obtendo ajuda](../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### O que é o DMM, afinal? {#what-actually-is-dmm}

Um site de busca para a sua conta de debrid. Ele encontra lançamentos de um filme ou série, mostra quais deles o seu serviço já tem e adiciona à sua conta o que você escolher. O próprio DMM não armazena nenhum arquivo.

### Como eu uso? {#how-do-i-use-it}

Faça login com seu serviço de debrid, pesquise um título, abra-o e clique em **Instant RD** (ou no botão **Instant** do seu serviço) em um lançamento. Depois clique em **Watch**, envie para o Stremio ou deixe o zurg colocar no Plex.

### O DMM é feito pela Real-Debrid? {#is-dmm-made-by-real-debrid}

Não. DMM é um projeto de código aberto que funciona com Real-Debrid e outros cinco serviços. As pessoas costumam pesquisar por ele como "Real-Debrid Media Manager".

### É de graça? {#is-it-free}

Sim. Você precisa de uma conta própria de debrid, que é um serviço pago. Um patrocínio do DMM adiciona extras como a lista de desejados e os indexadores: veja [O que um patrocínio oferece](../guides/sponsorship.md).

### Quais serviços funcionam? {#which-services-work}

Real-Debrid, AllDebrid, TorBox (planos pagos), Premiumize, Offcloud e Debrid-Link. O Easynews funciona para busca e transmissão, mas não para a biblioteca.
