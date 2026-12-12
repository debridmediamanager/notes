# Qual é a melhor forma de usar o TorBox com o Jellyfin? {#whats-the-best-way-to-use-torbox-with-jellyfin}

Se você assiste só no Jellyfin 12, use o [plugin TB zurg](#way-2-the-tb-zurg-plugin). Ele roda dentro do Jellyfin e não precisa de rclone, pasta montada nem um serviço zurg separado. Se o Plex, o Infuse ou os apps da família arr precisarem dos mesmos arquivos, escolha a [pasta montada do zurg](#way-1-zurgs-folder).

Os dois caminhos exigem um [patrocínio do DMM](../../guides/sponsorship.md) e um plano pago do TorBox. **O TorBox Essential já basta.** Para o caminho da pasta montada, use o build noturno do zurg para patrocinadores. O build público gratuito suporta apenas o Real-Debrid.

| | Pasta do zurg | Plugin TB zurg |
|---|---|---|
| O que roda | zurg ao lado do Jellyfin | Somente o Jellyfin |
| Outros apps podem ler a biblioteca (Plex, Infuse, Sonarr e Radarr) | Sim | Não |
| Novos downloads do TorBox chegam ao Jellyfin | Depois que o zurg detecta uma mudança e avisa o Jellyfin | Na próxima sincronização, a cada seis horas |
| Requisitos | Jellyfin na mesma máquina do zurg | Jellyfin 12 |

## O plugin consegue encontrar um filme fora da minha biblioteca do TorBox? {#can-the-plugin-find-a-movie-outside-my-torbox-library}

O plugin sincroniza sua biblioteca. Para adicionar um filme, pesquise no [DMM](../../dmm/torbox.md), escolha **Instant TB** em um lançamento em cache e confirme que ele aparece no TorBox. Depois, execute **Sync TorBox library** no Jellyfin ou aguarde a próxima sincronização. Com uma pasta montada, o zurg pode avisar o Jellyfin quando a pasta mudar.

## Posso usar o TorBox em um Fire TV Stick sem downloads locais? {#can-i-use-torbox-on-a-fire-tv-stick-with-no-local-downloads}

Para uma família que usa o app Jellyfin em um Fire TV Stick, mantenha o servidor no seu computador ou NAS. Por exemplo, se você roda o Jellyfin 12 no Docker no ZimaOS, instale o TB zurg dentro do Jellyfin. Defina **Server URL** como o endereço que a TV usa para acessar o Jellyfin. A TV precisa apenas do app Jellyfin.

O filme completo fica no TorBox. O plugin envia o vídeo pelo seu servidor até a TV, então o servidor precisa ficar ligado. Deixe espaço em disco para o banco de dados do Jellyfin, as artes, o cache e quaisquer arquivos temporários de transcodificação.

Teste um filme com o seu áudio e legendas habituais. Enquanto ele toca, observe [o modo de reprodução no painel do Jellyfin](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** significa que o Jellyfin consegue enviar esse arquivo sem alterações. Se ele estiver transcodificando, tente a mesma cena sem legendas. Um Stick mais antigo pode precisar de outros [formatos de vídeo, áudio ou legendas](https://jellyfin.org/docs/general/clients/codec-support/). Estar em cache, por si só, não garante que um release tenha reprodução 4K HDR.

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

No Jellyfin, abra o **Dashboard**, depois **Libraries**, e pressione **Add Media Library**:

1. Defina **Content type** como **Movies**.
2. Ao lado de **Folders**, pressione **+** e escolha a pasta `movies` do zurg na tabela acima.
3. Pressione **OK**.

Faça o mesmo com **Shows** e a pasta `shows`. O Jellyfin escaneia as duas e preenche os pôsteres e os títulos.

### Qual caminho o Jellyfin deve usar no Docker? {#which-path-should-jellyfin-use-in-docker}

No Linux com ambos os serviços no Docker, o [setup do zurg com Docker](../setup/docker.md) monta em `/zurg_mnt/zurg`. Adicione o diretório **pai** aos volumes atuais do Compose do Jellyfin para que o mount apareça dentro do contêiner.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

Com um serviço do Compose chamado `jellyfin`, verifique o que o Jellyfin enxerga depois de aplicar a mudança.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Use esses mesmos dois caminhos para as bibliotecas. Se o host enxerga os arquivos e o contêiner não, verifique a [propagação de mount](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) do pai antes de reescanear. O contêiner do zurg compartilha o mount por meio de `rshared`, e o Jellyfin o recebe por meio de `rslave`. Se você instalou o zurg diretamente no host, use os caminhos correspondentes do host na tabela.

### 3. Deixe o zurg avisar o Jellyfin sobre coisas novas {#3-let-zurg-tell-jellyfin-about-new-things}

1. Abra o dashboard do zurg em `http://localhost:9999/config/`. Ao lado de **Jellyfin**, pressione **Connect to Jellyfin**.
2. Digite o endereço do Jellyfin, como `http://192.168.1.10:8096`, e pressione **Check Server**. O zurg mostra o nome do seu servidor e `QuickConnect is enabled`.
3. Pressione **Start QuickConnect**. O zurg mostra um código de seis dígitos.
4. No Jellyfin, pressione sua foto de perfil no canto superior direito e depois **Quick Connect**. Digite o código e pressione **Authorize**. O Jellyfin diz `You have successfully authenticated your device!`
5. De volta ao zurg, a linha **Jellyfin** agora diz **Connected**.

A partir daí, o zurg pede ao Jellyfin para escanear cada pasta que muda. Um filme que você adicionar ao TorBox, pelo [DMM](../../dmm/torbox.md) ou por qualquer outro lugar, aparece no Jellyfin um ou dois minutos depois.

## Forma 2: o plugin TB zurg {#way-2-the-tb-zurg-plugin}

<iframe src="https://www.youtube-nocookie.com/embed/Xzyi15sDje4" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Assista no YouTube em [inglês](https://youtu.be/TUP29DolBig) ou [português brasileiro](https://youtu.be/Xzyi15sDje4).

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
| Log do zurg: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` e `Account torbox refused zurg (the account's plan does not include API access)` | Essa chave está no plano gratuito do TorBox, ou seu plano pago venceu. Renove a assinatura no TorBox. O zurg tenta de novo sozinho. |
| As bibliotecas do Jellyfin estão vazias | O zurg ainda está lendo sua biblioteca do TorBox. Espere até que `http://localhost:9999/ready` mostre `ready`, depois pressione **Scan All Libraries** em **Dashboard**, **Libraries**. |
| Log do zurg: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | O Jellyfin enxerga a pasta do zurg em outro caminho que o zurg. Isso acontece quando o Jellyfin roda no Docker. Dê ao container do Jellyfin a pasta no mesmo caminho, como no passo 2. |
| Log do zurg: `Jellyfin server is busy` | O Jellyfin está no meio de uma varredura. Não há nada a fazer. O zurg tenta de novo quando ela terminar. |
| O Jellyfin diz `Unknown Quick Connect code` | O código foi digitado errado ou expirou. Pressione **Start QuickConnect** no zurg de novo e use o novo código. |
| Um novo download do TorBox não aparece em **TorBox Movies** | O plugin sincroniza a cada seis horas. Execute **Sync TorBox library** em **Scheduled Tasks** para sincronizar agora. |

### Por que vejo um 429 durante uma varredura do Jellyfin? {#why-do-i-see-a-429-during-a-jellyfin-scan}

Verifique o host que retornou o erro. Uma requisição à API do TorBox, um stream de arquivo e uma requisição ao seu próprio servidor podem falhar em pontos diferentes. Mantenha as chaves de API e os links de download completos fora dos posts de suporte.

Para um rate limit do TorBox, deixe o intervalo de nova tentativa passar. Outros clientes que usam a mesma chave de API compartilham o limite. Repetir uma varredura completa enquanto o limite estiver ativo só adiciona requisições. Consulte [limites do TorBox](../providers/torbox-limits.md) e [as configurações de varredura do Jellyfin](jellyfin.md). A extração de capítulos e de imagens trickplay pode ler o vídeo mesmo quando ninguém está assistindo.

O próprio TorBox está fora do ar? Consulte [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me). Ainda com problema? Pergunte no fórum **zurg-support** no [Discord](https://discord.com/invite/7u4YjMThXP). [Como obter ajuda](../../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### O TorBox está no zurg gratuito? {#is-torbox-in-the-free-zurg}

Não. O zurg público gratuito funciona só com Real-Debrid. O TorBox está nas builds noturnas para patrocinadores, e o mesmo vale para o plugin do zurg para TB. [O que um patrocínio oferece](../../guides/sponsorship.md) lista o resto.

### Qual plano do TorBox eu preciso? {#which-torbox-plan-do-i-need}

Qualquer plano pago. O zurg e o plugin só leem sua biblioteca, então o número de downloads simultâneos do plano não os limita. [TorBox com zurg](../providers/torbox.md) tem os detalhes.

### Alguma coisa baixa para o meu disco? {#does-anything-download-to-my-disk}

Nenhuma das duas configurações precisa de uma cópia local completa de cada filme. O Jellyfin ainda usa espaço para os metadados e pode gravar arquivos temporários durante a reprodução.

### Posso usar TorBox e Real-Debrid juntos? {#can-i-use-torbox-and-real-debrid-together}

Sim. O zurg coloca todas as contas nas mesmas pastas `movies` e `shows`. Com os plugins, instale um por serviço. O **RD zurg** é o de Real-Debrid.

### E o Plex? {#what-about-plex}

O mesmo conjunto de pastas do zurg funciona no Plex Media Server: veja [Uma biblioteca do Real-Debrid no Plex](../../guides/real-debrid-plex.md), e digite `2` para TorBox no instalador. Sem um servidor Plex, o rex mostra a biblioteca em todos os apps do Plex: veja [Assista à sua biblioteca debrid no Plex na sua TV](../../rex/debrid-plex-tv.md).
