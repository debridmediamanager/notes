# Como assisto minha biblioteca debrid no Plex na minha TV sem um servidor Plex guardando os arquivos? {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

Use **rex**. É um servidor de mídia que não possui nenhum arquivo. O app do Plex na sua TV, no celular ou no computador vê o rex como mais um servidor Plex, com pôsteres, temporadas e Continue Watching. Uma **source** informa ao rex o que tem na sua biblioteca e entrega cada arquivo. O rex transmite esse arquivo da source quando você aperta play. Nada é armazenado na máquina do rex e não há nenhum drive para montar. O rex é gratuito para uso pessoal.

Para uma biblioteca debrid, a source geralmente é o **zurg**. Ele lê sua biblioteca do Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud ou Usenet e envia para o rex. O nightly do zurg que faz isso vem com um [patrocínio do DMM](../guides/sponsorship.md). O zurg é uma source entre outras: o rex aceita [qualquer app que fale a sua feed API](any-source.md), e o [rex-stremio](stremio.md) alimenta o rex a partir de addons do Stremio de graça.

![O zurg se registra no rex e envia a biblioteca para ele. Os apps do Plex reproduzem pelo rex, que lê cada arquivo do zurg](../assets/rex/how-it-fits.svg)

## O que você precisa {#what-you-need}

| Você precisa de | Por quê |
|---|---|
| Uma máquina que fique ligada: Linux, macOS ou Windows 64 bits | rex e zurg rodam ali. Sua TV só roda o app do Plex |
| 1 GB de RAM | O rex não guarda mídia. Sua biblioteca fica em um único arquivo de banco de dados, `rex.db` |
| Uma conta debrid ou um provedor de Usenet | É onde seus filmes e séries ficam |
| Um [patrocínio](https://gatekeeper.debridmediamanager.com/) | Para o nightly do zurg. O rex em si é gratuito |
| Uma conta gratuita nova do Plex, criada só para o rex | O rex pega títulos e pôsteres do Plex assim que estiver em uma conta. Você compartilha a partir dela com a sua conta |
| O app do Plex na sua TV | O rex já foi testado com o Plex na Apple TV. Os apps do Plex para Android TV, Google TV, Roku e smart TVs ainda não foram testados. Veja [Quais apps do Plex funcionam?](faq.md#which-plex-apps-work) |

Sem computador? O [rex para Android](android.md) roda o rex em um Android TV, Google TV ou Fire TV de graça. Para patrocinadores, o zurg+rex, um servidor Plex no seu celular, também conecta sua biblioteca debrid e Usenet ao rex: veja [zurg+rex para Android](../zurg/guides/android.md).

## Como configurar {#how-to-set-it-up}

[rex com zurg](with-zurg.md) leva você por cada passo, com o que você deve ver depois de cada um. Resumindo:

1. **Instale o zurg** e informe a sua conta debrid. [Passo 1](with-zurg.md#step-1-install-zurg).
2. **Instale o rex** na mesma máquina ou em outra da sua rede. [Passo 2](with-zurg.md#step-2-install-rex).
3. **Adicione o rex a uma conta nova do Plex** e compartilhe com a sua. [Passo 3](with-zurg.md#step-3-add-it-to-a-plex-account).
4. **Aponte o zurg para o rex** com uma linha na configuração do zurg, `rex_url`. O zurg envia ao rex a sua biblioteca e todas as mudanças depois disso. [Passo 4](with-zurg.md#step-4-connect-zurg-to-rex).
5. **Abra o app do Plex na sua TV.** O rex aparece ao lado dos seus outros servidores, com **Movies** e **TV Shows**. [Passo 5](with-zurg.md#step-5-watch-something).

Prefere contêineres no Linux? [Rode o rex no Docker](with-zurg.md#run-rex-in-docker) faz a mesma coisa.

## O que você deve ver {#what-you-should-see}

Depois do passo 4, o log do rex mostra o zurg chegando e cada título sendo nomeado:

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` significa que o zurg ainda não leu os detalhes desse arquivo. Ele os envia um momento depois. Uma biblioteca grande leva várias horas para preencher, e cada título aparece assim que chega. Qualquer coisa que você adicionar à sua conta debrid depois, pelo [DMM](../dmm/index.md) ou por outro lugar, aparece sozinha.

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| Títulos mostram nomes de arquivo e sem pôsteres | O rex ainda não está em uma conta do Plex. Faça o [passo 3](with-zurg.md#step-3-add-it-to-a-plex-account). Títulos já enviados recebem o nome assim que a claim for concluída. |
| O log do rex diz `held ... no media_info yet` e a biblioteca continua vazia | O zurg ainda está lendo sua biblioteca. Espere terminar. |
| O log do rex diz `waiting for a claim` | Faça o [passo 3](with-zurg.md#step-3-add-it-to-a-plex-account). |
| O rex nunca registra `SOURCES zurg registered` | O zurg não tem `rex_url`, tem um erro de digitação ou está desatualizado. Veja o [passo 4](with-zurg.md#step-4-connect-zurg-to-rex). |
| O rex não aparece no app do Plex na sua TV | A TV precisa estar na mesma rede doméstica do rex e logada na conta com a qual o rex está compartilhado. Veja o [passo 5](with-zurg.md#step-5-watch-something). |

[Quando algo dá errado](with-zurg.md#when-something-is-wrong) na página do rex com zurg tem a lista completa. Travou? Pergunte no fórum **rex-support** no [Discord](https://discord.com/invite/7u4YjMThXP). [Como obter ajuda](../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### Ainda preciso do Plex Media Server? {#do-i-still-need-plex-media-server}

Não. O rex ocupa esse lugar para esta biblioteca. Você pode manter o Plex Media Server para arquivos locais e usar os dois: veja [Migrar do Plex para o rex](from-plex.md).

### Preciso do rclone ou de um drive montado? {#do-i-need-rclone-or-a-mounted-drive}

Não. O rex lê todos os arquivos do zurg pela sua rede. Só o Plex Media Server precisa ter a pasta do zurg montada.

### Preciso do Plex Pass? {#do-i-need-plex-pass}

Não. Assistir fora de casa e converter vídeo funciona com contas gratuitas. Veja [Preciso do Plex Pass?](faq.md#do-i-need-plex-pass)

### Ele reproduz 4K, HDR e Dolby Vision? {#does-it-play-4k-hdr-and-dolby-vision}

Sim. O rex entrega o arquivo ao app do jeito que ele está. Quando a TV não consegue reproduzi-lo, o rex faz a conversão, desde que o FFmpeg esteja configurado. Veja [o FAQ](faq.md#does-it-play-4k-hdr-and-dolby-vision).

### Funciona com Usenet? {#does-it-work-with-usenet}

Sim, pelo zurg. Configure o zurg para Usenet com [Fazer streaming de Usenet no Plex](../zurg/guides/usenet-plex.md) e aponte para o rex da mesma forma.

### É seguro para minha conta do Plex? {#is-it-safe-for-my-plex-account}

rex não é feito pela Plex. Registre-o em uma conta Plex gratuita nova e compartilhe com a sua, como diz o passo 3. Veja [Minha conta Plex corre risco?](faq.md#is-my-plex-account-at-risk)
