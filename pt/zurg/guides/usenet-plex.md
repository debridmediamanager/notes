# Como eu faço para assistir Usenet no Plex sem baixar? {#how-can-i-stream-usenet-in-plex-without-downloading}

Use **zurg**. Coloque um arquivo NZB na pasta `nzbs` do zurg. Em um ou dois segundos o lançamento aparece na pasta `movies` ou `shows` do zurg. O Plex lê de lá como se fosse um arquivo no disco. Ao apertar play, o zurg busca somente as partes daquele trecho do filme no seu provedor de Usenet. Nada fica esperando por um download. Você não precisa de nenhum downloader como SABnzbd ou NZBGet, e um lançamento de 60 GB não exige 60 GB de espaço em disco. O Usenet está nas builds noturnas do zurg para os [patrocinadores do DMM](../../guides/sponsorship.md).

Você precisa de duas coisas além do zurg. Uma conta em um **provedor de Usenet**, que guarda os arquivos. E **NZBs**, que indicam onde está cada lançamento. A aba **Usenet** do DMM encontra NZBs para qualquer filme ou série, então um indexador é opcional. Novo nisso tudo? [Usenet para iniciantes](../../guides/usenet-for-beginners.md) explica as peças.

Não tem conta de Usenet? A aba **Usenet** do DMM também pode **Send** um lançamento para a sua conta do Real-Debrid. Ele então toca como o resto da sua biblioteca do Real-Debrid, com [a build gratuita do zurg](mount-real-debrid.md) ou [no Plex](../../guides/real-debrid-plex.md).

[Compare o NZBDav e outros leitores de Usenet](../../guides/nzbdav-alternatives.md) quanto a primeiras leituras, saltos na reprodução e velocidades sustentadas.

## Assista à configuração {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/Xk5gSjRNwxk" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Assista no YouTube em [inglês](https://youtu.be/VMk6CyNWWF0) ou [português brasileiro](https://youtu.be/Xk5gSjRNwxk).

## O que você precisa {#what-you-need}

- **Um patrocínio.** Seja patrocinador no [gatekeeper](https://gatekeeper.debridmediamanager.com/). Isso dá à sua conta do GitHub acesso ao nightly do zurg.
- **Uma conta em um provedor de Usenet**: o endereço do servidor, o usuário, a senha e quantas conexões o seu plano permite.
- **Plex Media Server na mesma máquina do zurg**, já que o Plex lê os arquivos das pastas do zurg.

## 1. Instale o zurg com sua conta Usenet {#1-install-zurg-with-your-usenet-account}

Cada página de configuração começa com um instalador de uma linha: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) ou [Docker](../setup/docker.md). Quando ele perguntar `Choose one or more providers in priority order:`, digite `4` para **Usenet (NZB)**. Depois ele pede:

| Ele pergunta | Você digita |
|---|---|
| `Usenet server host:` | O servidor do seu provedor, como `news.example.com` |
| `Usenet username:` | Seu usuário da Usenet |
| `Usenet password` | Sua senha. Ela fica oculta enquanto você digita. |
| `Usenet port [563]:` | Pressione Enter. `563` é a porta criptografada. |
| `Usenet connections [8]:` | O número de conexões que o seu plano permite. O zurg lê nesse número, então um valor baixo deixa a reprodução lenta. |

Já tem uma conta debrid no zurg? Digite os dois, como `1,4` para Real-Debrid e Usenet. Os dois acabam nas mesmas pastas `movies` e `shows`.

Quando o zurg inicia, ele verifica sua conta Usenet. Se não conseguir fazer login, o log mostra `Cannot reach the news server for nzb:` e o motivo.

## 2. Adicione um NZB {#2-add-an-nzb}

1. No [DMM](https://debridmediamanager.com), abra um filme ou série e pressione a aba **Usenet**.
2. Pressione o ícone de arquivo no fim de uma linha. Ele salva o NZB com o nome do release.
3. Copie o arquivo para a pasta `nzbs` dentro da pasta do zurg. No Docker, é a `nzbs` ao lado do arquivo compose.

O log do zurg mostra `Loaded NZB <name>: <n> files` e o release aparece em `movies` ou `shows`.

Mantenha os NZBs diretamente na `nzbs`. O zurg ignora subpastas e arquivos `.nzb.gz`. Mais sobre nomes e releases estranhos: [Adicionar arquivos NZB](usenet.md#3-add-nzb-files).

## 3. Adicione as pastas no Plex {#3-add-the-folders-in-plex}

Adicione a pasta `movies` do zurg ao Plex como uma biblioteca **Movies** e a pasta `shows` como uma biblioteca **TV Shows**, e deixe o zurg avisar o Plex sobre novos lançamentos. [Uma biblioteca do Real-Debrid no Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) tem as duas etapas. Elas são as mesmas para Usenet.

## 4. Deixe o Sonarr e o Radarr buscarem (opcional) {#4-let-sonarr-and-radarr-fetch-it-optional}

- **O zurg atua como o SABnzbd.** O Sonarr e o Radarr enviam o NZB para ele e importam o lançamento sem baixar nada. Veja [Sonarr e Radarr para Usenet](sonarr-radarr.md).
- **O DMM é o indexador.** O feed Newznab do DMM pesquisa no Usenet para o Sonarr, o Radarr e o Prowlarr usando a sua API key do DMM. Veja [Qual indexador usar no Sonarr e no Radarr](../../dmm/sonarr-radarr-indexer.md).
- **Ou o zurg pesquisa sozinho.** Com a sua API key do DMM na configuração do zurg, ele busca o que você marca com **Want** no DMM. Veja [Lista de desejados do DMM](dmm-wanted.md).

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| Log do zurg: `Cannot reach the news server for nzb: ...` | O zurg não consegue entrar no seu provedor. Confira o endereço do servidor, o usuário e a senha. A porta `563` vai com TLS, a porta `119` sem TLS. |
| Log do zurg: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | O NZB foi lido, mas o zurg não consegue acessar seu provedor para reproduzi-lo. Corrija a conta como na linha acima. |
| Seu provedor recusa conexões, por exemplo `502 Too many connections` | As conexões do zurg estão configuradas acima do que seu plano permite, ou outro app usa o mesmo login. Diminua `connections` no `config.yml` para o número do seu plano. |
| Nenhuma linha `Loaded NZB` depois que você copia um arquivo | O arquivo está em uma subpasta, termina em `.nzb.gz` ou não está na pasta `nzbs` do zurg. Mova-o direto para `nzbs`. |
| Um release aparece com um nome aleatório, como uma sequência de letras e números | O zurg nomeia o release com base no arquivo NZB. Renomeie o `.nzb` para o nome do release. A aba Usenet do DMM salva o arquivo com o nome correto. |
| A reprodução trava ou um trecho toca em silêncio | Partes do release sumiram do seu provedor. O zurg reconstrói essas partes quando a postagem tem arquivos de reparo. Um segundo provedor resolve a maioria desses casos: veja [um segundo servidor de notícias](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| O Plex não encontra nada | Confira se o release está na pasta `movies` ou `shows` do zurg e depois clique em **Scan Library Files** no Plex. |

A tabela completa está em [Usenet com zurg](usenet.md#troubleshooting). Ainda com dificuldades? Pergunte no fórum **zurg-support** no [Discord](https://discord.com/invite/7u4YjMThXP). [Pedindo ajuda](../../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### Preciso do SABnzbd ou do NZBGet? {#do-i-need-sabnzbd-or-nzbget}

Não. O zurg reproduz o lançamento direto do seu provedor. Para o Sonarr e o Radarr, o zurg responde como se fosse o próprio SABnzbd.

### Quanto de disco ele precisa? {#how-much-disk-does-it-need}

Muito pouco. O zurg mantém um cache pequeno de partes lidas recentemente, 512 MB por padrão. Ele nunca armazena lançamentos inteiros.

### Preciso de um indexador? {#do-i-need-an-indexer}

Para começar, não. A aba **Usenet** do DMM encontra NZBs para qualquer filme ou série. Qualquer indexador Newznab que você tenha também funciona.

### Funciona no Jellyfin, Emby ou Infuse? {#does-it-work-in-jellyfin-emby-or-infuse}

Sim. Eles leem as mesmas pastas `movies` e `shows`. Só para o Jellyfin, [configure o plugin do zurg para NZB](usenet-jellyfin.md) sem um mount.

### Dá para assistir sem um servidor Plex? {#can-i-watch-it-without-a-plex-server}

Sim, com o rex. Todos os apps do Plex enxergam como um servidor Plex, e o zurg envia a sua biblioteca Usenet para ele. Veja [Assista à sua biblioteca debrid na Plex na sua TV](../../rex/debrid-plex-tv.md).
