# Qual é a melhor forma de usar o TorBox com o Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Use **zurg**. Ele mostra sua biblioteca do TorBox como uma pasta com `movies` e `shows` dentro. Adicione essas duas pastas ao Jellyfin como bibliotecas. Tudo na sua conta do TorBox fica disponível em todos os apps do Jellyfin. Ele transmite do TorBox quando você aperta play e nada é baixado antes. O zurg também avisa o Jellyfin quando algo novo chega, então você nunca precisa escanear manualmente.

Só usa Jellyfin? O plugin **TB zurg** coloca sua biblioteca do TorBox direto no Jellyfin, sem pasta e sem o zurg rodando ao lado.

Ambos vêm com um [patrocínio do DMM](../../guides/sponsorship.md). O TorBox está nas builds noturnas do zurg e não na build pública gratuita. O plugin é instalado pelo DMM. Os dois precisam de um plano pago do TorBox, porque o plano gratuito do TorBox não tem acesso à API.

**Procurando um título que você ainda não adicionou?** O plugin mostra sua biblioteca do TorBox. Para encontrar um lançamento novo, pesquise no [DMM](../../dmm/torbox.md), escolha **Instant TB** em um lançamento em cache e confira se ele aparece no TorBox. Depois, execute **Sync TorBox library** no Jellyfin ou espere a próxima sincronização. Com uma pasta montada, o zurg pode avisar o Jellyfin quando a pasta mudar.

| | Pasta do zurg | Plugin TB zurg |
|---|---|---|
| O que roda | zurg ao lado do Jellyfin | Só o Jellyfin |
| Outros apps conseguem ler a biblioteca (Plex, Infuse, Sonarr e Radarr) | Sim | Não |
| Novos downloads do TorBox chegam ao Jellyfin | O zurg avisa o Jellyfin na hora | Na próxima sincronização, a cada seis horas |
| Requisitos | Jellyfin na mesma máquina do zurg | Jellyfin 12 |

## Forma 1: a pasta do zurg {#way-1-zurgs-folder}

### O que você precisa {#what-you-need}

- **Um patrocínio.** Seja patrocinador em [gatekeeper](https://gatekeeper.debridmediamanager.com/). Isso dá à sua conta do GitHub acesso ao nightly do zurg.
- **Um plano pago do TorBox** e a sua chave de API em [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin na mesma máquina do zurg**, já que o Jellyfin lê os arquivos da pasta do zurg.

### 1. Instale o zurg {#1-install-zurg}

Cada página de configuração começa com um instalador de uma linha. Quando ele pedir `Choose one or more providers in priority order:`, digite `2` para TorBox e cole sua API key.

| Seu computador | Instale com | Sua biblioteca aparece em |
|---|---|---|
| Linux | [zurg no Linux](../setup/linux.md) | `/mnt/zurg/movies` e `/mnt/zurg/shows` |
| Windows | [zurg no Windows](../setup/windows.md) | `Z:\movies` e `Z:\shows` |
| Mac | [zurg no macOS](../setup/macos.md) | `/Volumes/Zurg/movies` e `/Volumes/Zurg/shows` |
| Linux com Docker | [zurg no Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` e `/zurg_mnt/zurg/shows` |

Abra `http://localhost:9999/ready` em um navegador. Ele mostra `ready` assim que o zurg terminar de ler sua biblioteca do TorBox. Aí as pastas começam a se encher.

### 2. Adicione as pastas no Jellyfin {#2-add-the-folders-in-jellyfin}

No Jellyfin, abra o **Dashboard** e depois **Libraries**, e clique em **Add Media Library**:

1. Defina **Content type** como **Movies**.
2. Ao lado de **Folders**, clique em **+** e escolha a pasta `movies` do zurg na tabela acima.
3. Clique em **OK**.

Faça o mesmo com **Shows** e a pasta `shows`. O Jellyfin escaneia as duas e preenche os pôsteres e os títulos.

**Jellyfin no Docker?** Dê ao container do Jellyfin a pasta do zurg no mesmo caminho que o zurg usa, com `rslave`. Por exemplo `/mnt/zurg:/mnt/zurg:ro,rslave`. Assim o zurg encontra a biblioteca certa do Jellyfin quando pede uma varredura.

### 3. Deixe o zurg avisar o Jellyfin sobre coisas novas {#3-let-zurg-tell-jellyfin-about-new-things}

1. Abra o dashboard do zurg em `http://localhost:9999/config/`. Ao lado de **Jellyfin**, pressione **Connect to Jellyfin**.
2. Digite o endereço do Jellyfin, como `http://192.168.1.10:8096`, e pressione **Check Server**. O zurg mostra o nome do seu servidor e `QuickConnect is enabled`.
3. Pressione **Start QuickConnect**. O zurg mostra um código de seis dígitos.
4. No Jellyfin, pressione sua foto de perfil no canto superior direito e depois **Quick Connect**. Digite o código e pressione **Authorize**. O Jellyfin diz `You have successfully authenticated your device!`
5. De volta ao zurg, a linha **Jellyfin** agora diz **Connected**.

A partir daí, o zurg pede ao Jellyfin para escanear cada pasta que muda. Um filme que você adicionar ao TorBox, pelo [DMM](../../dmm/torbox.md) ou por qualquer outro lugar, aparece no Jellyfin um ou dois minutos depois.

## Forma 2: o plugin TB zurg {#way-2-the-tb-zurg-plugin}

### O que você precisa {#what-you-need-1}

- **Um patrocínio** e sua chave de API do DMM. Patrocine no [gatekeeper](https://gatekeeper.debridmediamanager.com/) e depois cole a chave nas **Settings** do DMM.
- **Um plano pago do TorBox** e a chave de API dele, disponível em [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Adicione o repositório de plugins do DMM {#1-add-dmms-plugin-repository}

1. Abra a [página do Jellyfin](https://debridmediamanager.com/jellyfin) do DMM e copie a **Repository URL**. Ela contém a sua chave de API do DMM.
2. No Jellyfin, abra **Dashboard**, depois **Plugins**, e clique em **Manage Repositories**.
3. Clique em **New Repository**. Dê o nome `zurg for Jellyfin`, cole a URL e salve.

### 2. Instale o TB zurg {#2-install-tb-zurg}

No painel **Plugins**, clique em **Available**, abra **TB zurg** e instale. Reinicie o Jellyfin.

### 3. Conecte ao TorBox {#3-connect-it-to-torbox}

1. Na página **Plugins**, abra **TB zurg**.
2. Cole sua chave do TorBox em **API key**.
3. Defina **Server URL** como o endereço em que seus apps acessam o Jellyfin, por exemplo `http://192.168.1.10:8096`. Não use `localhost`: todos os itens apontam para lá, então sua TV e seu celular também precisam conseguir acessá-lo.
4. Clique em **Save**.

### 4. Execute a primeira sincronização {#4-run-the-first-sync}

Abra o **Dashboard**, depois **Scheduled Tasks**, e execute **Sync TorBox library**. Ela cria as bibliotecas **TorBox Movies** e **TorBox Shows** e as preenche. Uma biblioteca com cerca de 550 torrents levou menos de dois minutos. Depois disso, a sincronização roda sozinha a cada seis horas.

O plugin transmite cada arquivo pelo seu servidor Jellyfin, porque um link de download do TorBox carrega a sua chave de API. Sua chave nunca chega a um player.

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| Log do zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` e `Account torbox refused zurg (the account's plan does not include API access)` | Essa chave está no plano gratuito da TorBox, ou seu plano pago expirou. Renove a assinatura na TorBox. O zurg tenta de novo sozinho. |
| As bibliotecas do Jellyfin estão vazias | O zurg ainda está lendo sua biblioteca da TorBox. Espere até que `http://localhost:9999/ready` diga `ready`, depois clique em **Scan All Libraries** em **Dashboard**, **Libraries**. |
| Log do zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | O Jellyfin vê a pasta do zurg em outro caminho do que o zurg. Isso acontece quando o Jellyfin roda no Docker. Dê ao contêiner dele a pasta no mesmo caminho, como no passo 2. |
| Log do zurg: `Jellyfin server is busy` | O Jellyfin está no meio de uma varredura. Não há nada a fazer. O zurg tenta de novo quando ela terminar. |
| O Jellyfin diz `Unknown Quick Connect code` | O código foi digitado errado ou expirou. Clique em **Start QuickConnect** no zurg de novo e use o novo código. |
| Um novo download da TorBox não aparece em **TorBox Movies** | O plugin sincroniza a cada seis horas. Execute **Sync TorBox library** em **Scheduled Tasks** para sincronizar agora. |

Se uma varredura coincidir com um `429`, verifique qual serviço o retornou. Para a TorBox, revise [os limites do provedor](../providers/torbox-limits.md) e as [configurações de varredura em segundo plano do Jellyfin](jellyfin.md) antes de iniciar outra varredura.

A própria TorBox está fora do ar? Confira [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Ainda travado? Pergunte no fórum **zurg-support** do [Discord](https://discord.com/invite/7u4YjMThXP). [Obtendo ajuda](../../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### O TorBox está no zurg gratuito? {#is-torbox-in-the-free-zurg}

Não. O zurg público gratuito funciona só com Real-Debrid. O TorBox está nas builds noturnas para patrocinadores, e o mesmo vale para o plugin do zurg para TB. [O que um patrocínio oferece](../../guides/sponsorship.md) lista o resto.

### Qual plano do TorBox eu preciso? {#which-torbox-plan-do-i-need}

Qualquer plano pago. O zurg e o plugin só leem sua biblioteca, então o número de downloads simultâneos do plano não os limita. [TorBox com zurg](../providers/torbox.md) tem os detalhes.

### Alguma coisa baixa para o meu disco? {#does-anything-download-to-my-disk}

Não. O Jellyfin lê cada arquivo do TorBox pelo zurg ou pelo plugin enquanto ele é reproduzido.

### Posso usar TorBox e Real-Debrid juntos? {#can-i-use-torbox-and-real-debrid-together}

Sim. O zurg coloca todas as contas nas mesmas pastas `movies` e `shows`. Com os plugins, instale um por serviço. O **RD zurg** é o de Real-Debrid.

### E o Plex? {#what-about-plex}

O mesmo conjunto de pastas do zurg funciona no Plex Media Server: veja [Uma biblioteca do Real-Debrid no Plex](../../guides/real-debrid-plex.md), e digite `2` para TorBox no instalador. Sem um servidor Plex, o rex mostra a biblioteca em todos os apps do Plex: veja [Assista à sua biblioteca debrid no Plex na sua TV](../../rex/debrid-plex-tv.md).
