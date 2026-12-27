# Documentação de configuração do zurg {#zurg-configuration-documentation}

Este documento detalha todas as opções de configuração disponíveis para o zurg. Configure essas opções no seu arquivo `config.yml`.

> **Dica:** A maioria das configurações pode ser feita pelo **Dashboard** em `http://localhost:9999/config/`. A interface web oferece um jeito mais fácil de ver e alterar as configurações, sem precisar editar o arquivo de configuração diretamente.

## Migrando de uma config anterior ao `providers` {#migrating-from-a-pre-providers-config}

Se a sua configuração foi escrita antes do suporte a várias contas chegar, ela continua funcionando: as chaves de nível superior `token:`, `download_tokens:` e `strm_link_token:` são lidas como a única coisa que elas poderiam descrever — uma única conta do Real-Debrid — e, na inicialização, aparece um aviso dizendo que elas estão obsoletas. Mover essas chaves para uma entrada em `providers` é a única mudança que o seu arquivo de configuração precisa, quando você tiver tempo para fazer isso: nenhuma outra chave foi renomeada, ter o tipo alterado ou removida.

Não é, porém, a única coisa que muda. Algumas diretivas mantêm o nome e o valor, mas passam a decidir algo um pouco diferente do que decidiam antes, porque o código que as lê foi movido. Elas estão reunidas em [O que mais muda ao atualizar](#what-else-changes-when-you-upgrade) abaixo — vale a pena ler se você filtra por arquivos compactados, por tags ou por quando um lançamento foi adicionado.

### A única mudança a fazer {#the-one-change-to-make}

Uma única conta do Real-Debrid antes ficava em três chaves de nível superior. Agora as três ficam dentro de uma única entrada `providers`.

Antes:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN
download_tokens:
  - ANOTHER_RD_API_TOKEN
strm_link_token: RD_TOKEN_FOR_STRM
```

Depois:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    download_tokens:
      - ANOTHER_RD_API_TOKEN
    strm_link_token: RD_TOKEN_FOR_STRM
```

Apague as chaves antigas depois de movê-las. Se elas ficarem ao lado de um bloco `providers` que já configura o Real-Debrid, são ignoradas e o startup emite um aviso sobre elas, assim os dois nunca podem discordar silenciosamente sobre qual token está ativo. Nada mais no seu arquivo precisa ser alterado: todas as outras chaves mantiveram o nome e o significado, e uma config cuja única credencial era `token:` precisa só dessa edição.

Você não é obrigado a fazer isso. Uma config não migrada ainda inicia: as três chaves são lidas como uma única conta do Real-Debrid chamada `realdebrid`, e o startup informa quais chaves leu e o que escrever no lugar. Elas estão descontinuadas, não suportadas: novos recursos de conta só ficam disponíveis por meio de uma entrada `providers`.

As variáveis de ambiente `TOKEN` / `RD_TOKEN` continuam funcionando e continuam criando uma config automaticamente na primeira execução.

### O que passou a ser possível e você pode querer {#what-became-possible-that-you-may-want}

Nada disso é obrigatório. É o que o bloco `providers` trouxe:

| Já disponível | Onde |
|---|---|
| Backends TorBox, AllDebrid e Usenet, junto com o Real-Debrid ou no lugar dele | [Contas](#accounts) |
| Várias contas do mesmo serviço, diferenciadas pelo `name` | [Contas](#accounts) |
| `disabled: true` para deixar uma conta de lado sem apagar as credenciais | [Contas](#accounts) |
| `watchlist: true` para escolher em qual conta os novos envios de torrent são tentados primeiro | [Contas](#accounts) |
| Filtros de diretório `provider:` / `not_provider:` e diretórios por conta | [Diretórios](#7-directories--filters) |
| `rd_cdn_host_preference` e `tb_cdn_host_preference` para escolher o CDN por serviço | [CDN e seleção de host](#cdn--host-selection) |

Duas mudanças menores que vale conhecer:

- `cdn_host_preference` continua funcionando e ainda se refere ao Real-Debrid. Agora ele é um alias para `rd_cdn_host_preference`, que tem prioridade se os dois estiverem definidos.
- As credenciais do Plex vindas do fluxo de autenticação do Dashboard agora são gravadas de volta no `config.yml` como `plex_server_url` e `plex_token`. Antes ficavam em `data/plex.json`.

### Migrando manualmente vs. pelo painel {#migrating-by-hand-vs-by-dashboard}

O Dashboard pode terminar isso por você. Uma config não migrada carrega normalmente, então o editor de providers fica acessível, e ele lista a conta Real-Debrid na qual suas chaves de nível superior foram lidas. Salvar qualquer conta move essas chaves para o bloco `providers` no disco. Editar o arquivo à mão e reiniciar faz a mesma coisa, e é a única opção se a config não carregar de jeito nenhum.

Uma coisa que o Dashboard não aceita mais: o `POST /config` costumava receber `token`, `download_tokens` e `strm_link_token` como chaves de nível superior, mas agora responde `400 Unknown config option`. As credenciais agora são editadas por conta. Quem tiver scripts que usem essas três chaves precisa atualizá-los.

### O que mais muda ao atualizar {#what-else-changes-when-you-upgrade}

Cada diretiva abaixo mantém seu nome, tipo e valor. O que mudou foi o código que as interpreta, então a mesma configuração pode produzir um resultado diferente. Nada aqui precisa de edição; isto é o que esperar, e o que mudar só se você discordar.

**Toda condição de uma entrada de filtro precisa ser verdadeira.** Antes, elas eram verificadas em uma ordem fixa e a primeira verdadeira casava a entrada, e `has_episodes` decidia a entrada sozinho; por isso `has_episodes` com `tags_match_any` numa mesma entrada enviava todas as séries para o diretório, independentemente das tags. Uma entrada que combina condições agora exige todas. Um diretório que dependia de uma entrada casar por uma de duas condições precisa delas como duas entradas, ou sob `or:`. Uma entrada com `id` continua sendo decidida por ele, depois de `provider` e `not_provider`.

**Os filtros agora enxergam dentro dos arquivos compactados.** `any_file_inside_regex`, `any_file_inside_contains`, `any_file_inside_size_gte`/`_lte`, as formas `not_` deles, `has_episodes` e `is_music` eram avaliados contra o próprio arquivo compactado: uma entrada chamada `Show.part01.rar`, com o tamanho do volume. Depois que o zurg listou um arquivo compactado, eles passam a ser avaliados contra o conteúdo — os nomes reais dos arquivos, seus tamanhos reais e, de propósito, *não* o tamanho do próprio arquivo compactado, que ofuscava tudo o que havia dentro. Um pacote de temporada que aparecia como um único arquivo enorme agora casa com `has_episodes`; `any_file_inside_regex: /\.mkv$/i` passa a casar onde antes falhava, e `any_file_inside_not_regex` deixa de casar onde antes passava. Além disso, um lançamento cujos arquivos são todos `.rar`/`.r00`/`.par2` agora chega aos filtros, quando antes ia direto para `__unplayable__`.

Isso chega lançamento por lançamento, não de uma vez: vale apenas para arquivos compactados que o zurg já listou, e listagens escritas por um parser antigo são descartadas, então um lançamento muda na primeira vez que alguém o abre. Se um diretório seu depende da leitura antiga, expresse-o contra o nome do arquivo compactado com `regex`/`not_regex`, que continuam casando com o nome do lançamento.

**Filtros de tag não capturam mais lançamentos que nunca foram sondados.** As tags `zurg_*` vêm do ffprobe. Quando nada pôde ser sondado, todas as tabelas de níveis caíam no fim e o lançamento ainda recebia `zurg_sdr`, `zurg_very_low_video_bitrate`, `zurg_very_low_audio_bitrate` e `zurg_0to20mins_duration` — descrevendo um arquivo que ninguém tinha medido. Essas tags não são mais emitidas. Um filtro que cite uma dessas quatro muda de sentido para lançamentos não sondáveis: `has_tag`/`tags_match_all`/`tags_match_any` deixam de capturá-los e — a direção que vale conferir — `not_has_tag`, `tags_missing_all` e `tags_missing_any` **passam** a capturá-los. Filtros que citam qualquer outro nível não são afetados.

**`added_within_hours` / `added_within_days` / `added_after` / `added_before` leem um timestamp mais antigo para duplicatas.** Quando um mesmo lançamento aparece mais de uma vez, a entrada agora informa o horário de adição mais antigo, e não o primeiro visto; assim, uma segunda cópia de um lançamento antigo não parece recém-adicionada. Um diretório do tipo `recent` pode deixar de manter um lançamento que antes mantinha.

**O mount faz cache das listagens de diretório por 12 horas.** `check_for_changes_every_secs` definia o `--dir-cache-time` do rclone, então as listagens expiravam a cada 15 segundos por padrão. Agora elas valem por 12h, e o zurg esquece explicitamente as entradas afetadas sempre que a biblioteca muda, o que mantém as varreduras do servidor de mídia rápidas. Para voltar ao comportamento anterior, sobrescreva diretamente — `rclone_extra_args` prevalece sobre qualquer flag embutida, exceto as de controle remoto, union e WebDAV, que ele recusa:

```yaml
rclone_extra_args: ["--dir-cache-time", "15s"]
```

**Cada conta ganha um diretório `__<account>__`.** Ele é criado a partir do bloco `providers`, e não de `directories`, contém tudo o que a conta possui, ignora seus filtros de diretório e fixa as leituras àquela conta. Não é algo que `directories` possa suprimir. Com mais de uma conta, ele aparece na raiz do mount. As versões anteriores à nightly 2026.10.24.0551 listavam também a pasta de uma única conta ali; a partir dessa nightly ela é omitida da listagem da raiz do mount, já que `__all__` é a mesma biblioteca. Caminhos HTTP e WebDAV diretos, como `/http/__realdebrid__/`, continuam respondendo. Pelo mount, ele também deixa de resolver; aponte qualquer biblioteca ou script que usava `__<name>__` para `__all__`.

**Dois lançamentos com o mesmo nome agora são duas entradas.** Antes eles se fundiam em uma só, misturando silenciosamente os arquivos de um com os do outro. O que não fica com o nome puro recebe como sufixo seis caracteres do seu info hash — `Movie.2024 {a1b2c3}`. Essa string com sufixo é o que `regex`, `not_regex`, `contains` e `not_contains` casam, então um padrão ancorado não vai encontrá-la. Além disso, entradas desambiguadas por um nome base duplicado são renomeadas uma vez na atualização, de um id de arquivo gerado pela conta para uma tag derivada do caminho.

**Os arquivos `.strm` mudam de formato.** Com `serve_strm_files`, todo `.strm` que o mount serve muda de conteúdo e de tamanho informado — a URL agora aponta para a entrada da biblioteca, e não para o link de uma conta, então faz failover e sobrevive a reparos. Um servidor de mídia verá todo `.strm` mudar. Com `save_strm_files`, os arquivos já gravados são reescritos no lugar, com os mesmos nomes, na primeira vez que o zurg inicia, e o servidor de mídia pega a nova URL na próxima varredura. A nova forma é assinada com um segredo em `data/strm_secret`; se ele não puder ser gravado, o zurg registra um aviso e inicia mesmo assim, e os links deixam de resolver após o próximo reinício — vale não ignorar isso.

**`load_dumped_torrents` não carrega um `dump/` anterior à atualização.** Os torrents em cache agora carregam a conta de origem, e os que não têm essa marca são ignorados. O cache principal é reimportado da conta na próxima atualização; `dump/` não tem conta por trás, então ele fica vazio, com um aviso no log. Exporte novamente de uma instância em execução se precisar dele.

**O reparo segue outro caminho quando `restrict_repair_to_cached` e `only_full_torrent_repair` estão desligados.** Ambas as chaves continuam iguais quando definidas como `true`. Desligadas — o padrão —, as estratégias por arquivo e em lote foram substituídas por uma única nova adição que nomeia os arquivos quebrados. A intenção é a mesma, mas as requisições feitas à conta são outras.

**Mudanças menores.** `ignore_renames` agora também decide o nome do `.zurgtorrent` em disco (migra sozinho ao carregar). `retries_until_failed` agora limita as novas tentativas de fair usage do Real-Debrid, que antes eram infinitas. `auto_analyze_new_torrents: false` e um `ffprobe_binary` ausente deixam de suprimir a limpeza do cache, que antes era pulada junto com a análise. Um filtro de tamanho que exclui o primeiro volume de um arquivo compactado agora oculta o arquivo inteiro, em vez de recorrer a um volume posterior. Os recursos estáticos sem autenticação foram ampliados de `/static/css/*` para `/static/*`; nenhuma rota antes protegida ficou pública.

## Configuração no Windows {#windows-configuration}

Ao executar o zurg no Windows, os caminhos precisam ser formatados de forma diferente:

```yaml
# Mount path - use drive letter with escaped backslash or forward slash
mount_path: "P:\\"       # Drive letter (escaped backslash)
# mount_path: "P:/"      # Drive letter (forward slash also works)

# Binary paths - use forward slashes for paths to executables
ffprobe_binary: "Q:/zurg/bin/ffprobe.exe"
rclone_binary: "Q:/zurg/bin/rclone.exe"

# Alternative: use double forward slashes (also valid)
# ffprobe_binary: "Q://zurg//bin//ffprobe.exe"
# rclone_binary: "Q://zurg//bin//rclone.exe"
```

**Pontos principais para Windows:**
- Use aspas em todos os caminhos
- Para `mount_path`: use uma letra de unidade como `P:\` (escrita como `P:\\` no YAML) ou `P:/`
- Para caminhos de binários: barras normais `/` funcionam e evitam problemas de escape
- Garanta que a extensão `.exe` esteja incluída nos executáveis

## 1. Essenciais (configure primeiro) {#1-essentials-setup-first}

Estas são as opções indispensáveis para colocar o servidor no ar.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `zurg` | string | *(obrigatório)* | Identificador da versão da configuração. Deve ser definido como `v1`; qualquer outro valor (incluindo a chave ausente) faz o carregamento falhar. |
| `providers` | list | *(obrigatório)* | Suas contas de debrid e Usenet, uma entrada para cada uma. Veja [Contas](#accounts) abaixo. As chaves de nível superior anteriores ao `providers`, `token`, `download_tokens` e `strm_link_token`, estão obsoletas: elas ainda são carregadas, como uma única conta do Real-Debrid, e a inicialização exibe um aviso. Um bloco `providers` que já configura o Real-Debrid tem prioridade e a chave solta é ignorada. |
| `mount_path` | string | depende do SO | O caminho do sistema de arquivos onde fica seu ponto de montagem do rclone. O zurg usa isso para informar aos servidores de mídia (Plex, Jellyfin, Emby) onde encontrar os arquivos. Também é usado como ponto de montagem quando `rclone_enabled` é true. O padrão é `/mnt/zurg` (Linux), `/Volumes/Zurg` (macOS) ou `Z:` (Windows). Usuários do Docker devem definir isso como `/zurg_mnt/zurg`, com o volume `/zurg_mnt:/zurg_mnt:rshared` (veja [docker.md](../setup/docker.md)). Quando o servidor de mídia enxerga a montagem em outro lugar, como o Plex no Docker com a montagem em `/zurg` enquanto o zurg monta em `/mnt/zurg`, veja [O servidor de mídia enxerga a montagem em outro caminho](#media-server-sees-the-mount-at-another-path). |
| `base_url` | string | `""` | A URL acessível externamente da sua instância do zurg. Ela é incorporada aos arquivos STRM para que os servidores de mídia possam transmitir o conteúdo. Se não for definida, os arquivos `.strm` servidos via WebDAV usam o endereço pelo qual o leitor acessou o zurg, e os gravados em disco (`save_strm_files`) apontam para `localhost`, o que não funciona em outros dispositivos. Use seu IP do Tailscale, IP da LAN ou um domínio com proxy reverso. Exemplo: `http://100.x.x.x:9999` |

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
mount_path: "/mnt/zurg"
base_url: "http://192.168.0.123:9999"
```

### Contas {#accounts}

Cada entrada em `providers` é uma conta. Pode haver quantas forem necessárias funcionando lado a lado: Real-Debrid, TorBox, AllDebrid, Premiumize, Debrid-Link e Offcloud juntos, ou várias contas no mesmo serviço.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `type` | string | *(obrigatório)* | Qual backend a conta usa: `realdebrid`, `torbox`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`, `nzb` ou `torbox_nzb` ([Usenet hospedado no TorBox](../providers/torbox-nzb.md)). |
| `name` | string | valor de `type` | Diferencia esta conta das outras do mesmo tipo. É o nome usado pelo filtro `provider`, pelo [diretório por conta](#per-account-directories), pelos caminhos de cache e pelo painel. Os nomes precisam ser únicos entre as entradas, e `e` é reservado para o roteamento de links STRM. |
| `token` | string | *(obrigatório)* | O token ou chave de API da conta. Obtenha um token do Real-Debrid em http://real-debrid.com/?id=20475782, um do TorBox em https://torbox.app/settings, e um do AllDebrid em https://alldebrid.com/apikeys?uid=1kk5i. Não é usado por `nzb`, que se autentica pelo `nntp`. Um token do Real-Debrid também pode ser informado pela variável de ambiente `TOKEN` ou `RD_TOKEN` para criar automaticamente uma configuração na primeira execução. |
| `download_tokens` | list | `[]` | **Real-Debrid e AllDebrid:** tokens de API de backup do mesmo serviço, usados quando a franquia de banda do token ativo se esgota. Eles usam o catálogo desta entrada, inclusive um [catálogo local](#local-debrid-catalogs), sem importar as bibliotecas de torrents das contas extras. **TorBox:** aceito, mas a rotação não remapeia os IDs de torrent/arquivo específicos de cada conta; use entradas de provedor separadas para contas diferentes. Não é usado por NZB. Premiumize, Debrid-Link e Offcloud exigem entradas de conta separadas, pois os IDs de arquivo armazenados pertencem à conta que fez a listagem. |
| `strm_link_token` | string | `""` | Um token de API separado que resolve as leituras que chegam ao endpoint `/strm/`, para que um player que abre um `.strm` não consuma o token usado pelo mount ao vivo. Usa `token` caso não esteja definido. **Real-Debrid e AllDebrid** — os dois backends que rotacionam credenciais, e por isso os dois em que vincular o tráfego de `.strm` a uma chave própria faz sentido. Aceito e não usado em entradas `torbox` e `nzb`. Premiumize, Debrid-Link e Offcloud aceitam aqui apenas o próprio `token` da conta. |
| `disabled` | bool | `false` | Mantém uma conta na configuração sem carregá-la. Se todas as entradas estiverem desabilitadas, o carregamento falha. |
| `watchlist` | bool | `false` | Marca a conta tentada primeiro para novas adições de torrent. Isso inclui os endpoints do cliente de download e os indexadores Torznab da aquisição. No máximo uma entrada pode definir isso, e nunca uma entrada `nzb` ou `torbox_nzb`. Sem nenhuma definida, usa-se a primeira conta que pode adicionar torrents. Os NZBs da aquisição vão para o backend de Usenet e nunca para esta conta. Veja [Watchlist](#watchlist). |
| `add_torrents` | bool | `true` | Se esta conta recebe novos torrents — os que os endpoints do cliente de download recebem, e os que a aquisição pega dos indexadores Torznab. Defina como `false` para uma conta de arquivo, ou para uma cuja cota já está comprometida: ela continua servindo e lendo sua biblioteca, mas nada novo é colocado nela. **A ordem da lista `providers:` é a ordem em que as contas que aceitam adições são tentadas**, então esta chave e essa ordem são lidas em conjunto; uma conta marcada com `watchlist: true` é tentada primeiro, qualquer que seja sua posição. `false` não pode ser combinado com `watchlist: true` na mesma entrada. Em uma entrada `nzb` ou `torbox_nzb` a chave é ignorada com um aviso na inicialização, pois essas nunca recebem um torrent. Veja [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). |
| `cached_only` | bool | `false` | **Somente `torbox_nzb`.** Envia cada NZB com `add_only_if_cached` do TorBox, para que o TorBox aceite apenas uma release que ele já possui. Uma falta não deixa nada na conta, aparece como falha com o motivo, e ainda conta como um dos 60 envios por hora. Desligado, o TorBox busca tudo o que recebe. Ignorado com um aviso na inicialização em qualquer outro tipo; grabs de torrent usam [`qbittorrent.cached_only`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see). Veja [Usenet hospedado no TorBox](../providers/torbox-nzb.md). |
| `warm_connections` | int | `1` | Quantas conexões esta conta mantém discadas e com handshake feito **para cada host que vem usando**, para que uma leitura não precise abrir uma. Limitado a 4. `-1` não mantém nenhuma. Ignorado em uma entrada `nzb`, cujo piso é por conta e fica em [`nntp.warm_connections`](../guides/usenet.md). Veja [conexões aquecidas](#warm-connections). |
| `library` | block | *(nenhum)* | Mantém o catálogo desta conta em arquivos `.zurgtorrent` locais em vez de na conta, ou move suas releases concluídas para um catálogo desse tipo. Veja [Catálogos de debrid locais](#local-debrid-catalogs). |
| `nntp` | block | *(obrigatório para `nzb`)* | Credenciais do servidor de notícias. Obrigatório para o tipo `nzb` e ignorado por todos os outros tipos. |

```yaml
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    strm_link_token: YOUR_RD_API_TOKEN_FOR_STRM
    download_tokens:
      - ANOTHER_RD_API_TOKEN
      - ANOTHER_RD_API_TOKEN_2
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    watchlist: true
  - type: realdebrid
    name: rd-backup
    token: YET_ANOTHER_RD_API_TOKEN
    disabled: true
```

#### Quando uma conta recusa sua chave {#when-an-account-refuses-its-key}

Se um serviço recusar a chave de uma conta, as outras contas continuam carregando e servindo sem ela. Isso inclui um token do Real-Debrid revogado ou digitado errado, uma chave do AllDebrid que foi excluída e uma conta do TorBox no plano gratuito, que não consegue listar seus torrents pela API (veja [limites do TorBox](../providers/torbox-limits.md#account-limits)). O zurg registra isso uma vez, no formato `Account <name> refused zurg (<reason>)`, e o card da conta no dashboard mostra `Refused:` com o motivo. O `/stats` traz o mesmo motivo em `user_infos[].refused`.

Os releases da conta continuam na biblioteca como estavam, mas não podem ser reproduzidos. Nada é apagado nem reparado, então o servidor de mídia não vê os arquivos desaparecerem. O zurg pergunta à conta de novo a cada 10 minutos. Quando ela responde, o zurg volta a listá-la e registra `Account <name> accepts zurg's key again`.

A configuração `download_tokens` do TorBox não oferece o fallback de reprodução entre contas que os links bloqueados do RD e do AD permitem. O resolvedor dela troca a chave da API, mas mantém os IDs de torrent e de arquivo da fonte existente. Entradas de provider separadas para o TorBox mantêm os IDs e o catálogo de cada conta independentes. Para uma biblioteca local, coloque os manifests portáteis no diretório de fonte de cada entrada.

#### Seeding no TorBox {#torbox-seeding}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `tb_seed_torrents` | string | `never` | Se os torrents que o zurg adiciona a uma conta do TorBox fazem seed. `never` desliga o seed em todas as adições. `auto` deixa a escolha com a configuração de seeding da sua conta no TorBox. `always` liga o seed em todas as adições. Vale para todas as contas do TorBox na configuração e para a próxima adição assim que for alterado. Qualquer outro valor impede o zurg de iniciar. |

```yaml
tb_seed_torrents: never
```

Deixe em `never`, a menos que você precise. Essa opção existe para trackers privados que contam sua razão de upload. Uma release capturada pelo endpoint [`qbittorrent`](#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see) como arquivo `.torrent` é adicionada com essa configuração, então, com `always` (ou `auto` em uma conta configurada para fazer seed), o TorBox envia o arquivo de volta para o swarm do tracker. Importar no Sonarr ou no Radarr não impede isso: um download concluído que o cliente remove continua na conta.

**Um torrent em seed ocupa um dos slots ativos do seu plano enquanto estiver fazendo seed.** O TorBox conta um torrent em seed da mesma forma que um torrent baixando. Os planos permitem 3, 5 ou 10 ao mesmo tempo (Essential, Standard, Pro) e fazem seed por até 24 horas, 14 dias ou 30 dias. Quando todos os slots estiverem ocupados por torrents em seed, novas capturas e reparos nessa conta ficam parados até que um slot seja liberado, seja quando o tempo de seed do torrent acabar, seja quando você o excluir no TorBox. O seed também conta como upload para os limites de uso justo do TorBox. Com `never`, nada disso acontece, por isso é o padrão.

`auto` não envia ao TorBox nenhuma preferência de seeding, então vale o que a configuração de seeding da sua conta disser. Em uma conta em que ninguém tenha mudado isso, vale o Auto do próprio TorBox. `always` e `never` substituem a configuração da conta apenas para os torrents que o zurg adiciona e não mexem no resto da conta.

#### Contas de Usenet {#usenet-accounts}

O tipo `nzb` é Usenet, e não um serviço debrid: arquivos `.nzb` colocados no diretório `nzbs/` viram torrents na biblioteca, e as leituras são atendidas buscando artigos do seu servidor de notícias e decodificando-os sob demanda. Só há suporte para uma entrada `nzb` habilitada, já que ambas varreriam o mesmo diretório. Servidores de notícias extras vão no `nntp.servers` dessa entrada, onde atendem a mesma biblioteca em vez de criar uma segunda cópia dela. Uma entrada `nzb` ao lado de uma [`torbox_nzb`](../providers/torbox-nzb.md) é recusada pelo mesmo motivo. Rode esse tipo em uma instância própria, com seu próprio diretório de trabalho.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `host` | string | *(obrigatório)* | O nome do host do servidor de notícias, por exemplo `news.example.com`. |
| `port` | int | `563` com TLS, `119` sem TLS | A porta do servidor de notícias. |
| `tls` | bool | `false` | Envolve a conexão em TLS. |
| `username` | string | `""` | O nome de usuário da conta. |
| `password` | string | `""` | A senha da conta. |
| `connections` | int | `8` | A quantidade de conexões simultâneas permitidas pela conta. O zurg lê usando esse número. Uma conexão carrega só uma fração da velocidade do plano, então o streaming precisa usar toda a quantidade permitida, e não buscar um artigo por vez. Passar do que o plano permite faz as conexões serem recusadas, então defina o número real. |
| `pipeline_depth` | int | `4` | Quantos artigos o zurg pede de uma vez em uma mesma conexão. O limite é 8. Defina como `1` para um servidor que não aguenta vários comandos em andamento. O zurg baixa para 1 sozinho, com um aviso, quando os lotes continuam falhando. |
| `warm_connections` | int | `4` | Quantas das conexões em `connections` ficam abertas, ociosas e autenticadas, para que uma leitura nunca espere por uma nova conexão. Nunca mais que `connections`. `-1` não mantém nenhuma, útil para um plano cobrado por tempo de conexão ou para um servidor que não gosta de clientes ociosos. Veja [conexões aquecidas](#warm-connections). |
| `socket_receive_buffer_kb` | int | não definido | Fixa o buffer de recepção do kernel de cada conexão em este número de KiB. Deixe sem definir. Um buffer fixo é um que o kernel deixa de ajustar. No Linux isso mantém a janela de recepção perto de 64 KiB e custa a maior parte da velocidade da conta em qualquer link com alguma latência. A opção existe para kernels que nunca ajustam ou cujo teto está configurado baixo demais. |
| `cache_size_mb` | int | `512` | Quanto dado de artigo decodificado fica guardado na memória, somando todos os arquivos sendo lidos, e não por arquivo. |
| `priority`, `backup`, `backbone` | | | Como esta conta é consultada em relação às que estão em `servers`. Têm o mesmo significado aqui que [lá](#more-than-one-news-server). |
| `servers` | list | `[]` | Contas de notícias extras para usar como reserva, artigo a artigo. Veja [mais de um servidor de notícias](#more-than-one-news-server). |

```yaml
providers:
  - type: nzb
    nntp:
      host: news.example.com
      port: 563
      tls: true
      username: YOUR_USENET_USERNAME
      password: YOUR_USENET_PASSWORD
      connections: 8
      cache_size_mb: 512
```

##### Mais de um servidor de notícias {#more-than-one-news-server}

Retenção é por provedor: um artigo que um servidor já apagou costuma ainda estar em outro. Sem uma segunda conta, a única forma de recuperar um artigo perdido é PAR2, e isso custa uma leitura de **toda a release** — então um segundo servidor é a diferença entre baixar um artigo e reler tudo.

As chaves acima descrevem a primeira conta. Qualquer coisa em `servers` é uma conta adicional, consultada pela `priority`: contas com o mesmo número dividem a carga, um número maior é consultado quando as contas de número menor não conseguiram entregar o artigo, e contas `backup` ficam por último. Uma configuração de servidor único já existente continua funcionando sem alterações.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `name` | string | valor de `host` | Identifica a conta nos logs. |
| `host`, `port`, `tls`, `username`, `password`, `connections`, `pipeline_depth`, `warm_connections`, `socket_receive_buffer_kb` | | | Como acima. Cada conta tem sua própria quantidade de conexões. Pipelining e o buffer de recebimento são definidos por conta, porque a tolerância a eles pertence ao servidor. |
| `priority` | int | `0` | Quem é consultado primeiro, do menor para o maior. Contas com a mesma prioridade formam um grupo: cada requisição vai para uma delas ao acaso, ponderada pelo número de conexões livres de cada uma, então o tráfego constante se divide na proporção de seus `connections`, e uma conta lenta, que segura suas conexões por mais tempo, recebe menos requisições. Um artigo que uma conta não tem é pedido às outras. Uma conta que aceita o login e depois deixa várias requisições seguidas estourarem o tempo limite fica de fora por um minuto, depois dois, até meia hora, enquanto as outras atendem, e então é testada com uma requisição por vez até responder. Enquanto está pausada, o fato de as outras dizerem que não têm um artigo não é considerado definitivo. Uma conta que recusa oito artigos de uma mesma release seguidos é consultada por último pelo restante dessa release. O cartão de tráfego do painel e uma linha de log por hora mostram a parcela de cada conta e qualquer pausa. Dividir o tráfego custa alguns logins a mais do que preencher uma conta primeiro: cada conta mantém suas próprias conexões aquecidas e as repõe, então uma rajada de N leituras simultâneas abre cerca de 2N conexões em duas contas, em vez de N em uma só. O zurg registra um aviso quando isso começa e uma linha quando a conta volta a responder. |
| `backup` | bool | `false` | Marca uma conta de bloco, consultada somente depois que todas as contas primárias responderam *artigo inexistente*, enviaram uma cópia que falha na verificação de checksum, estouraram o tempo limite ou não puderam ser alcançadas. Uma primária estar **ocupada** não basta: o zurg espera por ela em vez de gastar bytes medidos com algo que uma conta ilimitada atenderia. |
| `backbone` | string | `""` | O spool de artigos para o qual esta conta resolve. Duas contas no mesmo backbone têm os mesmos artigos, então, assim que uma disser que não tem um artigo, ou o enviar com checksum inválido, a outra é ignorada em vez de receber a mesma pergunta. |

```yaml
providers:
  - type: nzb
    nntp:
      host: unlimited.example.com          # the first account
      tls: true
      username: USERNAME
      password: PASSWORD
      connections: 30
      servers:
        - host: second-unlimited.example.com
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 20
          backbone: usenetexpress
        - host: block.example.com          # only for what the others lack
          tls: true
          username: USERNAME
          password: PASSWORD
          connections: 10
          backup: true
          backbone: omicron
```

O levantamento que decide se uma release precisa de reparo consulta todas as contas antes de considerar um artigo ausente, para que uma release com falhas em um provedor não dispare uma reconstrução PAR2 quando outro provedor ainda pode entregá-la.

Uma chave de nível superior define o que os reparos deixam para trás:

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `par2_patch_cache_mb` | int | `512` | Quanto de `data/par2/` os bytes reconstruídos pelo reparo PAR2 podem ocupar. Esses bytes são a única coisa que um leitor não consegue pedir de novo ao servidor de notícias, pois os artigos que os carregavam já não existem; mantê-los significa que um reinício não custa uma releitura completa da release para recuperar os mesmos poucos megabytes. Só os trechos dos artigos perdidos são armazenados, o que representa alguns megabytes por release danificada; releases inteiras são descartadas, da menos usada recentemente para a mais usada, quando o orçamento é excedido. Um valor negativo desativa a persistência e mantém os reparos na memória durante toda a vida do processo. |

E duas controlam quanto custa na memória uma NZB analisada:

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `nzb_segments` | string | `mmap` em Linux/macOS/BSD, `resident` em Windows | Como a lista de artigos de uma NZB analisada é mantida. **Requer reinício.** `mmap` grava as listas em `data/nzb-index/<id>.bin` e mapeia esse arquivo sob demanda, então os bytes ficam no cache de páginas em vez de no heap do zurg. `reparse` os devolve quando a release se estabiliza e relê a NZB do disco quando uma leitura ou um reparo precisa deles, sem custo de disco. `resident` mantém todos na memória durante toda a vida do processo — **o comportamento anterior**, e o que todas as versões anteriores faziam. Qualquer valor não reconhecido assume o padrão e é indicado em um aviso na inicialização; o modo realmente em uso é registrado na inicialização de qualquer forma. |
| `nzb_segments_idle_secs` | int | `120` | Por quanto tempo a lista de artigos de uma release é mantida após a última leitura, nos modos preguiçosos. **Requer reinício.** Uma varredura roda a cada 30 segundos, então 10 é a janela mais curta que ela consegue respeitar, e é o mínimo do Painel. Ignorado em `resident`, que nunca devolve nada. `0` assume o padrão. |

O compromisso vale a pena ser declarado com clareza, porque não é o usual memória por velocidade. Uma listagem — uma atualização da biblioteca, uma verificação de impressão digital, um *arr perguntando se um trabalho se estabilizou — nunca toca um artigo em nenhum modo: o nome de um arquivo, seu tamanho e sua quantidade de artigos são respondidos pela própria entrada. O que os modos preguiçosos custam é a *primeira* leitura de uma release que ninguém tocou por `nzb_segments_idle_secs`, e o que economizam é o heap que as listas de artigos ocupam no resto do tempo. Medido em uma release de 60 arquivos e 30.000 segmentos (Apple M3 Pro):

| | heap por release, estabilizada | primeira leitura de uma release ociosa | por artigo no caminho de leitura |
|---|---|---|---|
| `resident` | 1,74 MB (58 B/segmento) | — | 6 ns |
| `reparse` | 21,3 kB (0,71 B/segmento) | 39 ms | 52 ns |
| `mmap` | 16,6 kB (0,55 B/segmento) | 0,27 ms | 63 ns |

Dois terços do recarregamento via `mmap` correspondem à verificação de checksum sobre o índice que acabou de ser mapeado — o mapeamento em si leva 0,08 ms — e vale o custo: sem ela, um único byte ruim dentro de uma arena seria servido como um message id que ninguém publicou, o que o servidor de notícias responde como artigo morto, e todas as camadas acima leriam como dano à release.

E numa biblioteca real — 2.636 NZBs, 27,6 milhões de segmentos, o mesmo binário executado três vezes sobre o mesmo conjunto, ocioso após uma varredura:

| | conjunto residente | heap ativo | CPU ociosa | abertura a frio, p50 | índice em disco |
|---|---|---|---|---|---|
| `resident` | 2.921 MB | 2.677 MB | 23 % | 806 ms | — |
| `reparse` | 1.188 MB | 987 MB | 31 % | 1.018 ms | — |
| `mmap` | **1.135 MB** | **921 MB** | 23 % | **694 ms** | 1.456 MB |

Aberturas a quente, vazão de streaming e tempo de inicialização foram indistinguíveis. `mmap` é o padrão onde há um mapeamento real porque vence em todos os aspectos exceto disco — inclusive na abertura a frio, já que mapear uma arena gravada é uma chamada de sistema, enquanto analisar a NZB de novo são megabytes de XML. Custa cerca de 55 bytes de disco por artigo e uma gravação extra por release no momento da varredura; o índice é reescrito sempre que a NZB muda e removido quando a NZB é removida. Escolha `reparse` em um host onde `data/` não pode crescer. No Windows não há mapeamento — o índice seria lido para o heap, o que equivale à memória residente *mais* um recarregamento — então o padrão ali continua sendo `resident`, e `reparse` é o modo preguiçoso que vale a pena escolher.

## 2. Integração com o servidor de mídia {#2-media-server-integration}

Conecte o zurg ao seu servidor de mídia para que as atualizações da biblioteca, a correspondência de metadados e o monitoramento da watchlist funcionem automaticamente.

### Premiumize, Debrid-Link e Offcloud {#premiumize-debrid-link-and-offcloud}

```yaml
providers:
  - type: premiumize
    token: YOUR_PREMIUMIZE_API_KEY_OR_OAUTH_TOKEN
  - type: debridlink
    token: YOUR_DEBRID_LINK_API_TOKEN
  - type: offcloud
    token: YOUR_OFFCLOUD_API_KEY
```

Estes backends suportam navegação na biblioteca, leituras em streaming e redirecionadas, STRM, adição por magnet, envio de arquivos `.torrent` e exclusão. Cada conta também aparece no próprio diretório `__<name>__`. Adicione as contas pelo dashboard ou com `zurg setup`; a configuração sem interação aceita `--premiumize-token-file`, `--debridlink-token-file` e `--offcloud-token-file`, ou `PREMIUMIZE_TOKEN`, `DEBRIDLINK_TOKEN` e `OFFCLOUD_TOKEN`.

O Premiumize monta as transferências concluídas e os arquivos da nuvem que continuam salvos depois que a lista de transferências é limpa. As pastas aninhadas mantêm os seus caminhos. Os hashes enviados pelo zurg são salvos em `data/premiumize/<account>/sources.json`, para que a correspondência entre contas continue funcionando após uma reinicialização ou após limpar as transferências concluídas. Conteúdo importado da nuvem sem um hash registrado ainda faz streaming, mas não pode ser reparado por hash nem associado a outra conta por hash. Excluir uma transferência do Premiumize pelo zurg também exclui os arquivos pertencentes a essa transferência. As cotas de armazenamento na nuvem e de uso justo continuam sendo os limites da própria conta.

O Debrid-Link lista o seedbox com paginação e resolve cada arquivo pelo seu ID. O endpoint de cache, que foi descontinuado, não é usado; uma adição somente em cache só consegue confirmar um hit pela resposta da adição. Falhas de cota diária de adições e de tráfego são reportadas como limites da conta. O backend pausa depois de uma recusa por flood.

O Offcloud resolve os file handles pelo endpoint de explorar a nuvem. Os tamanhos dos arquivos são conferidos com o servidor de entrega, e os metadados de torrent em cache fornecem os caminhos das pastas sempre que for possível associá-los sem ambiguidade. Uma listagem de arquivos ambígua é reportada como erro. Magnets malformados são rejeitados antes do envio.

As URLs de entrega são atualizadas quando o cache expira ou quando uma leitura as invalida. Mantenha as URLs geradas e o acesso STRM privados; as cotas do provedor pertencem à conta que entrega os bytes. Esses três backends usam uma credencial por entrada de conta e não alternam entre os IDs de arquivo de outra conta.

### Servidor de mídia vê o mount em outro caminho {#media-server-sees-the-mount-at-another-path}

Uma varredura informa a pasta que mudou, do jeito que o servidor de mídia a enxerga. O zurg monta esse caminho a partir de `mount_path`, ou seja, `/mnt/zurg/movies/<release>`, e envia a varredura para a seção da biblioteca cuja pasta é o início desse caminho. Quando nenhuma pasta de seção bate com ele, porque o servidor roda em um container que enxerga o mount em outro lugar, o zurg pega o diretório de nível superior do release (`movies`) e procura a única pasta de seção que termina em `/movies`, como `/zurg/movies`. A varredura vai para essa seção com o caminho reescrito para a pasta dela: `/zurg/movies/<release>`. Isso vale para Plex, Jellyfin e Emby, e não precisa de nenhuma configuração.

Se duas pastas de seção terminarem no mesmo diretório, por exemplo `/zurg/movies` e `/zurg4k/movies`, o zurg não tenta adivinhar entre elas: ele registra um aviso citando as duas e não envia varredura para esse diretório. Dê nomes diferentes às pastas, ou monte a biblioteca no mesmo caminho dentro do container que o `mount_path`, que sempre é verificado primeiro.

### Integração com o Plex {#plex-integration}

| Opção | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `plex_server_url` | string | `""` | URL do seu servidor Plex. Obrigatória para a correspondência e as varreduras do Plex. A watchlist precisa apenas de `plex_token`. Exemplo: `http://localhost:32400`. O login no Plex do painel grava essa URL para o servidor que você escolher. Um rex escolhido ali também é gravado em `rex_url`; com o rex como servidor Plex, o zurg não executa correspondência com o Plex, correção de temporadas, backups do Plex nem limpeza da lixeira, já que o rex não mantém banco de dados do Plex e obtém do zurg o que é cada título (veja [plex.md](../guides/plex.md#when-the-plex-server-is-rex)). |
| `plex_token` | string | `""` | Seu token de autenticação do Plex. Obrigatório junto com `plex_server_url`. |
| `plex_scan_check_url` | string | valor de `plex_server_url` | O servidor Plex que o zurg consulta para saber se uma varredura da biblioteca está em andamento antes de reiniciar o mount. Ele espera enquanto houver uma. Se o mount desaparecer no meio de uma varredura, o Plex move para a lixeira tudo o que não conseguiu ver. Defina isto em uma instância que não tenha integração própria com o Plex. O normal é uma instância por provedor. Definir `plex_server_url` ali também iniciaria a correspondência com o Plex. |
| `plex_scan_check_token` | string | valor de `plex_token` | O token para `plex_scan_check_url`. |
| `plex_match_every_mins` | int | `1440` | Com que frequência (em minutos) o zurg varre sua biblioteca do Plex para associar torrents aos itens do Plex. Isso habilita recursos como mostrar quais torrents correspondem a cada mídia do Plex. Mínimo 1; `0` usa o padrão. Exige que `mount_path` esteja definido. |
| `plex_watchlist_enabled` | bool | `false` | Grafia antiga de `watchlist.enabled` (veja [Watchlist](#watchlist)); ainda é aceita. |
| `plex_watchlist_check_every_secs` | int | — | Grafia antiga de `watchlist.check_every_secs`; ainda é aceita quando o bloco não define um valor. |
| `watchlist_quality` | string | `"best"` | Grafia antiga de `watchlist.quality`; ainda é aceita quando o bloco não define um valor. |
| `plex_settings_policy` | string | `"guard"` | Até onde o zurg pode ir ao corrigir as preferências do Plex que importam para um mount de debrid. Um de `off` (não altera nada), `warn` (relata tudo, não altera nada), `guard` (corrige apenas as configurações cujo valor errado faz perder uma biblioteca, e relata as demais) ou `enforce` (corrige também as configurações que fazem o Plex decodificar arquivos inteiros por um resultado que ninguém vê). Qualquer item com um recurso visível por trás — Skip Intro, Skip Credits, prévias de rolagem, imagens de capítulos, nivelamento de volume, análise sônica — é apenas relatado. Veja [Configurações do Plex](../guides/plex.md#recommended-plex-settings). |
| `plex_settings_ignore` | list | — | IDs de preferências do Plex que o zurg deixa em paz, independentemente da política, com correspondência sem diferenciar maiúsculas de minúsculas. É por configuração, e não por nível, para que desativar uma não abra mão das outras ao lado. Um ID que não corresponde a nenhuma configuração conhecida pelo zurg é relatado na inicialização e não altera nada. A chave **Let Plex Empty Its Own Trash** do painel grava `autoEmptyTrash` nesta lista. Veja [Desativando uma única configuração](../guides/plex.md#opting-out-of-one-setting). |

> **Nota:** O Plex é melhor configurado pelo fluxo de autenticação do Painel (interface web), que grava `plex_server_url` e `plex_token` de volta no `config.yml`. As chaves acima continuam suportadas para configuração manual.

```yaml
plex_server_url: "http://localhost:32400"
plex_token: "your-plex-token"
plex_match_every_mins: 1440
```

### rex

zurg pode alimentar um [rex](../../rex/with-zurg.md), um servidor de mídia para os apps oficiais do Plex que lê todos os arquivos do zurg.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `rex_url` | string | `""` | URL do rex que monta sua biblioteca a partir deste zurg, por exemplo `http://192.168.1.20:32400`. Ao escolher um rex no login do Plex no dashboard, esse campo recebe o endereço em que o rex recebe fontes (o endereço da LAN ou do Tailscale, em HTTP simples), e o envio começa sem reiniciar; defina-o manualmente para alimentar um rex sem fazer login no Plex. O zurg então envia sua biblioteca para o rex: todo arquivo de vídeo em um diretório configurado, todo arquivo de áudio em um diretório com `rex_music` e as histórias em quadrinhos em um diretório com `rex_photos`, com seu caminho, tamanho, id do IMDb e os detalhes de mídia que o ffprobe leu, assim que a biblioteca terminar de carregar, a cada `rex_snapshot_every_hours`, e sempre que um release for adicionado, analisado, renomeado, movido ou excluído. O rex não consegue reproduzir um arquivo antes de o ffprobe analisá-lo, então definir `rex_url` ativa `auto_analyze_new_torrents` independentemente do que essa chave disser, e analisa o restante da biblioteca depois que ela carrega, e depois diariamente. Cada probe lê da conta que possui o release, então mantenha os diretórios restritos e não use filtros `tags_*` (com qualquer um deles, todo release da conta é analisado), se você não quiser uma biblioteca que nunca assiste gerando tráfego. Uma atualização também busca o id do IMDb de cada novo release por meio de `dmm_api_key` antes de organizá-lo (veja `dmm_api_key` para saber como os releases são posicionados). Legendas que um \*arr ou o Bazarr grava ao lado de um vídeo em `__magic__` são enviadas ao rex junto com ele (veja [magic.md](../guides/magic.md)). O zurg informa ao rex onde ler os arquivos: o WebDAV dele em `http://<address>:<port>/dav`, com `username` e `password` quando estiverem definidos. O endereço é `host` quando é um único endereço. Caso contrário, é o endereço por onde sai a conexão do zurg com o rex. Dentro de um container, esse é o próprio endereço do container, que o rex só alcança quando roda na mesma máquina Linux. Com Docker Desktop no Windows ou macOS, instale o zurg nativamente. No Linux, com o rex em outra máquina, dê ao container do zurg `network_mode: host`. O zurg registra `rex reads zurg's files from <url>` e emite um aviso quando o rex informa que não consegue alcançar esse endereço (rex nightly com a verificação). Um rex que está fora do ar é tentado de novo e depois recebe a biblioteca inteira; nada fica esperando por ele. Nenhum scan do Plex é enviado enquanto `plex_server_url` for este mesmo rex. Após cada snapshot e a cada dez minutos, o zurg lê as correções feitas com Fix Matches no rex para os seus releases e mantém cada uma como o id do release definido manualmente, a menos que você tenha definido outro na página de gerenciamento depois; o DMM então posiciona o release por ele. Para dar a um diretório suas próprias bibliotecas no rex, defina [`rex_shows`, `rex_movies`, `rex_music` ou `rex_photos`](#directory-options) nele. Deixe `rex_url` vazio se você não usa o rex. |
| `rex_feed_token` | string | `""` | Somente para um rex iniciado com `REX_FEED_TOKEN`: o mesmo token, que o zurg então envia em cada push. Deixe vazio para um rex iniciado sem token. |
| `rex_source` | string | `"zurg"` | O nome de fonte que o rex conhece este zurg. Dê a cada zurg que alimenta o mesmo rex o seu próprio nome. |
| `rex_snapshot_every_hours` | int | `6` | Com que frequência a biblioteca inteira é enviada de novo ao rex, o que corrige o que um push perdido deixou para trás. O padrão serve a qualquer configuração. |

```yaml
rex_url: "http://192.168.1.20:32400"
```

### Watchlist

Adicione algo à sua watchlist do Plex e o zurg o busca. Cada item novo da watchlist é pesquisado nos seus indexadores. Um indexador Newznab entrega um NZB. Ele entra no backend de Usenet exatamente como um grab do Sonarr ou uma reprodução do Stremio. Os três compartilham as mesmas regras de nomenclatura, para encontrar os grabs uns dos outros em vez de duplicá-los. Um indexador Torznab entrega um torrent. Ele só é adicionado a uma conta debrid quando essa conta já o tem em cache. `prefer` decide qual tipo é tentado primeiro entre releases da mesma resolução. Um filme vira uma única release. Uma série é adquirida temporada por temporada, e os pacotes de temporada vêm antes dos episódios avulsos. Uma temporada da qual ninguém publicou um pacote recorre aos episódios avulsos encontrados na pesquisa, a melhor release de cada um. O item só sai da watchlist depois que a release correspondente foi verificada, e somente se `remove_after_grab` permitir. Falhas permanecem na lista. Elas são tentadas novamente após 5, 10 e 15 minutos, depois após uma hora, e depois com intervalos cada vez maiores. Um título que falhou por duas semanas fica pausado até você retomá-lo na página de aquisição. Veja [persistência e recuperação](../guides/acquisition.md#persistence-and-recovery).

Ele precisa de um `plex_token` e de pelo menos um indexador. Sem lista própria, ele usa a do addon do Stremio. O monitor se comunica com o serviço em nuvem do Plex, então `plex_server_url` não é obrigatório. NZBs precisam de um provedor `nzb` ou `torbox_nzb` na mesma instância. Torrents precisam de uma conta debrid que os aceite. Basta um dos dois.

Todas as opções abaixo estão na página de configuração, em **Plex Watchlist**, incluindo a lista de indexadores. O painel grava este bloco em vez das chaves planas legadas, e desligar o monitor ali também limpa `plex_watchlist_enabled`, já que essa chave é combinada com o interruptor. `remove_after_grab` e `only_new_items` exigem reinicialização. Uma entrada `acquisition.sources` com `type: plex_watchlist` substitui o interruptor deste bloco, `check_every_secs`, `remove_after_grab` e `only_new_items`, mesmo enquanto a entrada estiver desativada. Portanto, defina esses valores na entrada quando ela existir; se omitidos ali, valem os padrões, não os valores daqui.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `enabled` | bool | `false` | Inicia o monitor. A chave legada `plex_watchlist_enabled` continua valendo. |
| `check_every_secs` | int | `60` | Frequência com que a watchlist é consultada no serviço em nuvem do Plex. |
| `indexers` | list | `[]` | Indexadores a pesquisar, cada um com `name`, `url`, `api_key` e, opcionalmente, `api_path` e `type`. `type: torznab` marca um indexador de torrents. Ausente significa `newznab`. Uma entrada sem `url` ou sem `api_key` não é pesquisada. Em `acquisition.indexers`, um indexador Torznab que não usa chave, como o Zilean, pode deixar `api_key` de fora, e o zurg lista na inicialização as entradas que não pesquisa. É o mesmo formato de `stremio.indexers`, que é usado inteiro quando esta lista está vazia. |
| `prefer` | string | `"usenet"` | Qual tipo é tentado primeiro quando um NZB e um torrent da mesma resolução podem servir. A resolução decide primeiro, então um torrent 2160p vai antes de um NZB 1080p. `usenet` tenta NZBs primeiro, `torrents` tenta torrents primeiro, e `best` deixa só o ranqueamento decidir. Veja [Newznab e Torznab](../guides/acquisition.md#newznab-and-torznab). |
| `max_size_gb` | int | `0` | Releases maiores que isso são descartadas para filmes e episódios avulsos, e pacotes de temporada que tenham, em média, mais que isso por episódio. `0` significa sem limite, então `best` escolhe um remux de disco completo. O zurg verifica o tamanho de novo no próprio NZB, então um post cujo tamanho o indexador não informou, ou informou errado, também é limitado. Um torrent cujo tamanho o indexador não informou é aceito. |
| `max_season_size_gb` | int | `0` | Limite para cada temporada que um pacote de temporada contém, por temporada que ele indica. `0` significa sem limite: um pacote só é limitado por `max_size_gb` por episódio, quando esse valor estiver definido, para que o remux de uma temporada longa ainda conte. |
| `quality` | string | `"best"` | Qual release vence: `best` (resolução primeiro, depois tamanho), `4k`, `1080p`, `720p` (preferem essa resolução e recorrem ao melhor) ou `smallest`. A chave legada `watchlist_quality` continua valendo. Aqui é um único valor; apenas `acquisition.quality` aceita uma lista (veja [Fontes de aquisição](#acquisition-sources)). |
| `remove_after_grab` | bool | `true` | Remove um título da sua watchlist do Plex depois que a release que o zurg buscou para ele foi verificada. Um título cuja release já estava na biblioteca permanece. O Plex não guarda registro de uma entrada removida, então defina `false` se quiser manter a lista. |
| `only_new_items` | bool | `true` | A primeira execução deixa de lado o que já está na watchlist e busca somente o que for adicionado depois. `false` percorre também a lista existente. Vale uma vez por fonte, na primeira execução dela. |

`exclude_words` não tem cópia neste bloco. Para manter palavras como `DV` ou `HDR10+` fora dos grabs da watchlist, adicione um bloco `acquisition:` contendo apenas `exclude_words`, ou defina **Exclude Words** na página de configuração do painel, que grava esse bloco (`POST /config` com a chave `acquisition_exclude_words`; `acquisition_prefer_words` para `prefer_words`). Todas as opções acima continuam valendo. Veja [excluindo releases pelo nome](../guides/acquisition.md#excluding-releases-by-name).

```yaml
plex_token: "your-plex-token"
watchlist:
  enabled: true
  check_every_secs: 60
  quality: best
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: your-api-key
```

### Fontes de aquisição {#acquisition-sources}

`acquisition.sources` lista os serviços para os quais o zurg adquire conteúdo, cada um na fila compartilhada descrita em [fontes de aquisição](../guides/acquisition.md). As configurações de busca (`indexers`, `quality`, `prefer`, `max_size_gb`, `max_season_size_gb`) ficam ao lado de `sources` no bloco `acquisition:` e usam como padrão o bloco `watchlist:` acima. Somente `acquisition.quality` também aceita uma lista de resoluções, como `[1080p, 4k]`: cada filme e episódio de série na lista de desejados do DMM é então mantido em uma cópia em cada uma delas, enquanto todas as outras fontes usam a maior resolução da lista como sua única `quality`. Veja [uma cópia em cada uma de várias resoluções](../guides/acquisition.md#a-copy-at-each-of-several-resolutions).

O bloco também aceita `concurrency` (padrão `8`, de `1` a `200`), que define quantos títulos são pesquisados, verificados e colocados ao mesmo tempo, e `indexer_concurrency` (padrão `3`, de `1` a `16`), que define quantas chamadas são feitas a um mesmo indexador ao mesmo tempo; mantenha este último baixo quando uma chave de indexador for compartilhada.

`pause_while_streaming` (bool, padrão `false`) não inicia novos trabalhos de aquisição enquanto o zurg estiver servindo um filme ou episódio, ou durante dez segundos após a última leitura. Trabalhos já em execução terminam normalmente. **Precisa de reinício.** Veja [pausar downloads enquanto você assiste](../guides/acquisition.md#pausing-downloads-while-you-watch).

`best_first` pertence somente ao bloco `acquisition:` e vem desativado por padrão. Ativado, faz com que a primeira captura de uma fonte `radarr` ou `sonarr` siga a ordem de preferência do perfil de qualidade. A melhor resolução permitida vem primeiro. Qualquer release igual ou acima do cutoff conta como o cutoff. Quando um release falha, o zurg desce no perfil. Quando está desligado, um filme pega o release permitido mais barato de verificar. Uma série pega o que `quality` classifica em primeiro lugar. A passagem de upgrade vai em direção ao cutoff depois. O melhor release costuma ser um conjunto grande de arquivos, então o primeiro arquivo tende a chegar mais tarde. Veja [pegar primeiro o melhor do perfil](../guides/acquisition.md#taking-the-profiles-best-first).

`upgrades` pertence somente ao bloco `acquisition:` e vem ativado por padrão; `upgrades: false` o desativa. Um filme na lista de desejados do DMM cujo release declara uma resolução abaixo da que `quality` busca permanece na lista, e o zurg busca um release melhor quando ele sai. A cópia antiga é removida se o zurg a tiver obtido, um torrent da conta à qual o zurg o adicionou ou um NZB do diretório de monitoramento, e mantida se já era sua. Veja [lista de desejados do DMM](../guides/acquisition.md#dmm-wanted-list).

`exclude_dv_only` (bool, padrão `false`) ignora [releases Dolby Vision sem o rótulo HDR](../guides/acquisition.md#keeping-dolby-vision-releases-with-hdr). Remova DV de `exclude_words` para permitir os híbridos.

`exclude_disc_images` (bool, padrão `false`) ignora [discos completos](../guides/acquisition.md#excluding-full-discs) pelo nome do release e verifica os arquivos selecionados após a captura.

`exclude_words` (lista, padrão vazia) também fica ali e não tem fallback no bloco `watchlist:`. Um release cujo nome contenha uma dessas palavras nunca é capturado, de nenhuma fonte. A correspondência é por palavra inteira e ignora maiúsculas e minúsculas, então `DV` não captura `DVDRip`. `DV`, `DoVi` e `Dolby Vision` contam como uma única palavra, assim como `HDR10+` e `HDR10Plus`. `HDR10` e `HDR10+` são palavras diferentes. Uma entrada sem nenhuma letra ou dígito é recusada na inicialização. As regras completas e a forma como se combinam com os perfis do Radarr e do Sonarr estão em [excluir releases pelo nome](../guides/acquisition.md#excluding-releases-by-name).

`require_words` (lista, padrão vazia) é o oposto: uma captura automática só pega um release cujo nome contenha pelo menos uma dessas palavras, com correspondência da mesma forma. Para somente remuxes, defina `require_words: [REMUX]`. Isso também desativa o fallback de stream para filmes. **Require Words** no Dashboard altera a configuração a partir da próxima busca, sem reinício. Veja [exigir palavras nos nomes dos releases](../guides/acquisition.md#requiring-words-in-release-names).

`prefer_words` (lista, padrão vazia) fica ao lado dele, com correspondência igual e também sem fallback no bloco `watchlist:`. Um release cujo nome contenha uma dessas palavras, como um grupo de release, vai primeiro entre os releases da sua resolução, primeiro as palavras da primeira entrada e depois as da segunda. Nunca passa à frente de uma resolução, e quando nenhum release contém as palavras o zurg pega o que pegaria de qualquer forma. Veja [preferir releases pelo nome](../guides/acquisition.md#preferring-releases-by-name).

`rank_groups` (bool, padrão `true`) ordena os releases de uma resolução pela qualidade habitual dos releases do seu grupo, segundo os níveis do [TRaSH Guides](https://trash-guides.info/): grupos do Tier 01 primeiro, grupos que o TRaSH lista como de baixa qualidade por último. Ele vem depois de `prefer_words` e, para Usenet, depois do download mais barato, e nunca coloca um release à frente de uma resolução melhor. `check_streams` (bool, padrão `true`) lê os streams de um release e o deixa de lado quando eles contradizem o nome, como um nome HDR sobre uma imagem de 8 bits ou um nome de áudio sem perdas sobre AC-3 apenas. Defina qualquer um como `false` para desativá-lo. `rank_groups` não se aplica com `quality: smallest`, nem às fontes `radarr` e `sonarr`, cujos perfis já classificam os releases; `check_streams` se aplica a todas as fontes. Veja [ordenar releases por grupo](../guides/acquisition.md#ranking-releases-by-group) e [releases que não são o que o nome diz](../guides/acquisition.md#releases-that-are-not-what-their-names-say).

`report_history` (bool, padrão `true`) informa à lista de desejados do DMM o que aconteceu com cada título: cada release que o zurg pegou, cada release que ele buscou ou tentou e recusou, com o motivo, e, para uma série, quais episódios já exibidos ele tem e quais faltam. Ele envia nomes de releases, tamanhos, datas de postagem, hashes de torrent e o SHA-256 de cada NZB, nunca o nome de um indexador, um link, o nome de uma conta ou um caminho. `upload_nzbs` (bool, padrão `true`) envia ao DMM um NZB que o zurg pegou de um dos seus indexadores quando o DMM o solicita, com tudo exceto os arquivos, seus artigos e a senha removidos antes. Veja [o que o zurg informa ao DMM](../guides/acquisition.md#what-zurg-tells-dmm-about-a-wanted-title).

`youtube` (desligado por padrão) transmite um filme da lista de desejados do DMM que nenhum indexador possui a partir do próprio upload do estúdio no YouTube: `cookies` (um arquivo de cookies de uma conta conectada, obrigatório), `ytdlp_binary` (padrão `yt-dlp`), `js_runtime` (padrão `node`), `channels` (IDs de canais; padrão os canais dos estúdios filipinos) e `searches_per_hour` (padrão 20). Lido na inicialização. Veja [transmitir um filme do YouTube](../guides/acquisition.md#streaming-a-film-from-youtube).

Defina `acquisition.max_nzb_age_days` como um número positivo de dias para ignorar posts de Usenet mais antigos que sua janela de retenção antes de buscá-los. O padrão (`0`) não define limite. Torrents e NZBs sem data de postagem conhecida continuam elegíveis.

`audio_languages` e `subtitle_languages` (listas, padrão vazia) também ficam ali e não têm fallback no bloco `watchlist:`. Um release só é capturado com uma faixa de áudio, ou de legenda, em um dos idiomas listados, lida dos seus streams e não do nome, e os idiomas que vêm antes na lista têm prioridade. Escreva códigos ISO 639 (`en`, `eng`, `de`, `ger`), com uma subtag para uma dublagem específica (`es-419` latino, `es-ES` castelhano, `pt-BR`, `fr-CA`, `yue` cantonês, `zh-Hant` tradicional), ou `original` para o idioma em que o TMDB diz que o título foi feito, o que exige `dmm_api_key`. `audio_or_subtitles: true` (padrão false) aceita um release com áudio ou legendas, em vez de exigir os dois. Por padrão, idiomas desconhecidos passam. Defina `strict_languages: true` para exigir uma correspondência confirmada em cada vídeo principal analisado após a captura. Sem uma análise de vídeo utilizável, a captura é então recusada. Veja [escolher por idioma de áudio e legenda](../guides/acquisition.md#choosing-by-audio-and-subtitle-language).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `name` | string | obrigatório | Letras, dígitos, `_` e `-`, únicos. Identifica a fila salva da fonte, então mantenha-o estável. |
| `type` | string | obrigatório | `plex_watchlist`, `dmm`, `seerr`, `radarr` ou `sonarr`. `dmm` é a sua [lista de desejados do DMM](../guides/acquisition.md#dmm-wanted-list), lida com `dmm_api_key` e adicionada como `dmm-wanted` sempre que essa chave estiver definida; escreva com `enabled: false` para desativá-la. No máximo uma. |
| `enabled` | bool | `false` | Uma fonte desativada permanece no arquivo e não é consultada. Uma fonte `radarr` ou `sonarr` desativada ainda é lida, somente para leitura, pela [visão de duplicados](../guides/acquisition.md#finding-duplicate-releases) da página de gerenciamento, e, com `url` e `api_key` definidos, o zurg pergunta a ela como ela importa a partir dos endpoints de cliente de download do zurg e nada mais; veja [verificar um \*arr que usa o zurg apenas como cliente de download](../guides/acquisition.md#checking-an-arr-that-only-uses-zurg-as-its-download-client). |
| `check_every_secs` | int | `60` | Com que frequência a fonte é consultada. |
| `url` | string | | `seerr`, `radarr` e `sonarr`: a URL base HTTP(S) do serviço, sem credenciais, query ou fragmento. Aceita uma URL base e um `/api/v1` (Seerr) ou `/api/v3` (Radarr, Sonarr) no final. |
| `api_key` | string | | `seerr`, `radarr` e `sonarr`: a chave de API do serviço. Enviada como cabeçalho, nunca em uma URL, e ocultada de logs e configurações compartilhados. |
| `library_path` | string | `mount_path` + `/__magic__` | Somente `radarr` e `sonarr`: onde o \*arr enxerga o diretório `__magic__` do zurg, como `/data/zurg/__magic__` para um contêiner que monta o zurg em `/data/zurg`. Uma pasta de filme ou série dentro dele é colocada no mesmo caminho relativo dentro de `__magic__`; uma pasta fora dele é ignorada. Deve ser absoluto; caminhos do Windows como `Z:\__magic__` são aceitos. O zurg também compara esse valor com onde o \*arr enxerga a pasta de download de um cliente de download do zurg, e informa um layout que faz as importações virarem cópias; veja [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `remove_after_grab` | bool | `true` | Somente `plex_watchlist`; sem efeito para `seerr`, `radarr` e `sonarr`. |
| `only_new_items` | bool | `true` | Somente `plex_watchlist`; sem efeito para `seerr`, `radarr` e `sonarr`, cujos itens pendentes são sempre trabalho a fazer. |

```yaml
acquisition:
  indexers:
    - name: my-indexer
      url: https://indexer.example
      api_key: YOUR_INDEXER_API_KEY
  sources:
    - name: movies
      type: radarr
      enabled: true
      url: http://radarr:7878
      api_key: YOUR_RADARR_API_KEY
      library_path: /data/zurg/__magic__
    - name: shows
      type: sonarr
      enabled: true
      url: http://sonarr:8989
      api_key: YOUR_SONARR_API_KEY
      library_path: /data/zurg/__magic__
```

### Manutenção da biblioteca do Plex (apenas no mesmo host) {#plex-library-maintenance-same-host-only}

Estes precisam do Plex instalado na mesma máquina do zurg, porque leem o arquivo de banco de dados dele diretamente. `plex_server_url` costuma apontar para outro host ou container, e nenhum endpoint HTTP consegue entregar esse arquivo. Por isso eles são controlados por um caminho explícito e ficam desligados até você definir um.

O zurg só **lê** esse banco de dados, por meio de um handle somente leitura. Ele nunca escreve nele nem para o Plex. O único arquivo que ele cria é um snapshot dentro de `data/plex-backups/` do próprio zurg, nunca no diretório do Plex.

| Opção | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `plex_database_path` | string | `""` | Caminho completo para `com.plexapp.plugins.library.db`. Vazio desliga todos os recursos desta seção. Com o rex como servidor Plex, o zurg não faz snapshots nem executa a varredura da lixeira, porque o rex não tem esse banco de dados. |
| `plex_sqlite_binary` | string | onde o Plex o instala: `/usr/lib/plexmediaserver/Plex SQLite` no Linux, `/Applications/Plex Media Server.app/Contents/MacOS/Plex SQLite` no macOS, `%ProgramFiles%\Plex\Plex Media Server\Plex SQLite.exe` no Windows | O Plex inclui sua própria build do SQLite. Um `sqlite3` comum pode falhar com este banco de dados ou danificá-lo. |
| `plex_backups_keep` | int | `5` | Quantidade de snapshots mantidos. Cada um tem o tamanho do banco de dados inteiro. Um `0` explícito apenas observa, sem nunca criar snapshots. |
| `plex_backups_every_mins` | int | `15` | Intervalo mínimo entre snapshots, para que um zurg reiniciando em loop não copie o banco de dados a cada reinício. |
| `plex_trash_sweep_every_mins` | int | não definido (veja a nota) | Com que frequência remover entradas do Plex cujos arquivos sumiram do mount. Se não definido, o zurg decide: a remoção roda a cada 60 minutos quando nada mais esvazia a lixeira do Plex, e para quando o Plex ainda esvazia. Um `0` explícito desliga a remoção do próprio zurg e deixa a lixeira por sua conta (o dashboard mostra não definido como um campo **Auto** vazio, e `0` como `0`); um valor negativo desliga a varredura inteira, incluindo o reparo. `0` **não** devolve o esvaziamento da lixeira ao Plex, que é controlado por `plex_settings_ignore` e pela chave **Let Plex Empty Its Own Trash** do dashboard. Veja [Quem esvazia a lixeira](../guides/plex.md#who-empties-the-trash). |
| `plex_trash_sweep_max_items` | int | `50` | Máximo de entradas que uma varredura pode remover. Se o limite for excedido, a varredura é abortada sem remover nada. |
| `plex_trash_sweep_max_percent` | int | `10` | O máximo que uma varredura pode remover de uma biblioteca do Plex, em porcentagem de seus filmes e episódios, incluindo os que estão na lixeira, arredondado para cima para que uma biblioteca de dois ou mais itens possa perder um. Uma biblioteca acima da sua cota, ou com todas as entradas removíveis (inclusive uma biblioteca com um único item), mantém todas as entradas naquela varredura, e as demais seguem normalmente. |
| `plex_trash_sweep_min_age_days` | int | `14` | Por quanto tempo uma entrada mantém o ícone vermelho de lixeira antes de a varredura poder removê-la. É o valor de reserva para entradas sobre as quais o zurg não tem veredito. Uma versão que o zurg sabe estar permanentemente morta é removida sem essa espera, e uma que ainda está em reparo permanece independentemente da idade. Um `0` explícito remove assim que as demais proteções permitirem. |

**Por que snapshots**, já que o Plex faz backup automático todas as noites: o perigo é o mount ser perturbado enquanto o Plex está no meio de uma varredura, o que pode esvaziar uma biblioteca em segundos. Um backup noturno pode estar 24 horas defasado nesse momento; um tirado logo antes de o zurg tocar no mount tem apenas segundos.

#### O que a limpeza da lixeira nunca vai remover {#what-the-trash-sweep-will-never-remove}

A lixeira do Plex não é uma lista de coisas que podem ser apagadas. É uma lista de candidatos, e uma grande parte deles está errada:

- **Um item que ainda tem arquivo.** O Plex marca um filme inteiro como apagado quando uma única de suas versões desaparece, então um item na lixeira costuma ter versões que ainda tocam. A varredura remove a versão fantasma, e isso tira o item da lixeira com suas coleções, artes, estado de exibição e `added_at` intactos. Se essa correção falhar por qualquer motivo, o item é **deixado em paz** — ele continua na sua biblioteca com o ícone de lixeira. Ele nunca é apagado.
- **Uma série ou temporada cujos episódios ainda estão lá.** Esses não têm arquivo nenhum, então nada sobre o mount pode justificar remover um deles.
- **Qualquer item cujo arquivo não foi confirmado individualmente como ausente**, logo antes de removê-lo.

A remoção é feita item por item, e não pelo `emptyTrash` do próprio Plex. O `emptyTrash` vale para a seção inteira e levaria exatamente os itens acima, que é justamente o que a varredura não pode fazer.

#### Bibliotecas que não estão no mount do zurg {#libraries-that-are-not-on-the-zurg-mount}

`autoEmptyTrash` é uma configuração única para todo o servidor Plex. Por isso, desligá-la no mount do zurg também faz com que todas as outras bibliotecas do servidor deixem de esvaziar a lixeira, inclusive uma biblioteca em disco local ou em NAS. A varredura por item não consegue assumir essas bibliotecas, porque o zurg não pode garantir que um arquivo em outro disco realmente foi removido.

Por isso, sempre que a varredura remove entradas (`plex_trash_sweep_every_mins` não definido enquanto o zurg mantém `autoEmptyTrash` desligado, ou definido acima de `0`), cada passagem também chama o **Empty Trash** do próprio Plex para cada seção de biblioteca que tenha algo na lixeira e **nenhum local dentro, acima ou abaixo de `mount_path`**. Assim, essas seções recuperam o que o `autoEmptyTrash` fazia por elas antes do zurg. Isso roda com as mesmas proteções do resto da varredura: não é executado enquanto o Plex estiver escaneando (a verificação é refeita logo antes), e só depois do snapshot do banco de dados. Uma seção fica de fora da passagem quando:

- uma de suas pastas não pode ser listada ou não lista nada, que é o que um disco desmontado parece;
- um item na lixeira ainda tem um arquivo que pode ser lido, ou um que o zurg não consegue ler;
- uma de suas pastas está no mount de outra instância do zurg (um `version.txt` no mesmo nível ou acima dela), que essa instância protege por conta própria.

O zurg nunca remove, item por item, entradas de outro disco com base nas próprias verificações de arquivo. Uma **seção mista**, com um local no mount do zurg e outro em outro lugar, continua com a varredura por item, então as entradas dela no outro disco permanecem na lixeira. Para resolver, crie uma biblioteca própria para esse disco ou esvazie a lixeira manualmente. `plex_trash_sweep_max_items`, `plex_trash_sweep_max_percent` e `plex_trash_sweep_min_age_days` valem apenas para a varredura por item. O Empty Trash do próprio Plex esvazia de uma vez toda a lixeira da seção e não tem filtro de idade. O zurg lê cada pasta pelo caminho que o Plex armazena, então, se o Plex estiver em um container que enxerga outros caminhos que o zurg, essas seções são deixadas de fora. Apenas seções de filmes e séries são esvaziadas.

#### O zurg já sabe se o arquivo vai voltar {#zurg-already-knows-whether-it-is-coming-back}

Para cada arquivo ausente, a varredura consulta primeiro o estado de reparo que o próprio zurg informa, antes de recorrer ao temporizador:

| Veredito do zurg | A varredura |
|---|---|
| o arquivo ainda aparece (os filtros o escondem do mount) | recorre à janela de idade |
| quebrado, e o reparo ainda não desistiu | **mantém a entrada**, por mais tempo que o reparo leve |
| quebrado com um motivo de reparo permanentemente impossível (infringing, invalid, not allowed, …) | **remove na hora** — esperar não vai trazê-lo de volta |
| sem veredito — o torrent saiu totalmente da conta, ou o caminho não resolve | recorre à janela de idade |

Um item com várias versões é avaliado como uma unidade: se uma versão ainda estiver em reparo, a entrada inteira é mantida, e uma entrada só é considerada morta quando todas as versões estiverem mortas. Uma consulta que falha nunca é motivo para apagar nada: tudo que o zurg não consegue confirmar é tratado pela janela de idade abaixo, exatamente como antes.

#### O ícone da lixeira é um status, então a remoção espera {#the-trash-icon-is-a-status-so-removal-waits}

Plex tem três estados, e só o do meio aparece como problema:

| Estado | O que você vê |
|---|---|
| Live | uma entrada normal que reproduz |
| **Trashed** | a entrada **continua na sua biblioteca e continua sendo contada**, esmaecida, com um **ícone vermelho de lixeira**, e não reproduz |
| Purged | nada — a entrada sumiu totalmente do Plex |

O ícone da lixeira é o único aviso de que um conteúdo sumiu, e purgar a entrada leva esse aviso junto: o item deixa de aparecer como quebrado e simplesmente deixa de existir. Por isso, uma entrada sobre a qual o zurg não tem veredito fica intocada até ter carregado o ícone por `plex_trash_sweep_min_age_days`. Essa janela é sua chance de ver o item e baixá-lo de novo. Qualquer coisa que continue quebrada depois disso era lixo que valia a pena limpar.

Ela também funciona como uma terceira camada de segurança, por baixo dos limites e da verificação do mount: um problema passageiro no mount se resolve muito antes de a janela acabar.

O período de carência vale **só para a remoção**. Um reparo coloca de volta na biblioteca um item reproduzível, então ele acontece na próxima varredura de qualquer forma: esperar deixaria um item que funciona com o ícone de lixeira à toa.

Nenhum desses estados mexe nos arquivos. O arquivo já tinha sumido do mount — foi isso que causou o tombstone — e nada é apagado da sua conta de debrid.

#### Quando ele se recusa a rodar {#when-it-refuses-to-run}

- zurg não está gerenciando o rclone (`rclone_enabled: false`) — ele não pode garantir um mount que não controla, então "o arquivo está faltando" não significa nada.
- O rclone não está rodando, ou o mount não consegue ler. A verificação abre e lê um arquivo em vez de chamar `stat`, porque um `stat` é respondido pelo cache de diretórios do rclone e continua funcionando por muito tempo depois que as leituras já pararam.
- O Plex está escaneando. Um scan em andamento ainda está decidindo o que está faltando.
- Um limite seria ultrapassado. Este é o mais importante: **um mount que voltou vazio mas legível passa em todas as outras verificações**, e faz a biblioteca inteira parecer apagada. Passar de `plex_trash_sweep_max_items` aborta a varredura inteira e não remove nada. Uma biblioteca com mais entradas removíveis do que sua parcela de `plex_trash_sweep_max_percent`, ou com todas as suas entradas removíveis, mantém todas elas nessa varredura enquanto as outras bibliotecas são varridas. Em qualquer dos casos, o log informa isso.

Um snapshot é feito antes de qualquer remoção, e uma falha no snapshot aborta a varredura.

> **Para desligar:** defina `plex_trash_sweep_every_mins: 0` (remover a chave não é a mesma coisa: nesse caso o zurg decide pelo fato de o Plex esvaziar ou não a própria lixeira). Alterar isso exige reiniciar o zurg. Isso desliga apenas a remoção feita pelo zurg. Para que o Plex volte a esvaziar a própria lixeira, use a chave **Let Plex Empty Its Own Trash** no painel, ou inclua `autoEmptyTrash` em `plex_settings_ignore`.

```yaml
plex_database_path: "/var/lib/plexmediaserver/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db"
plex_trash_sweep_every_mins: 360
plex_trash_sweep_min_age_days: 14
plex_trash_sweep_max_items: 50
plex_trash_sweep_max_percent: 10
```

É nesse caminho que o pacote Linux guarda o banco de dados. No macOS e no Windows, escreva o caminho completo, já que o zurg não expande `~` nem `%LOCALAPPDATA%`. `plex_sqlite_binary` já tem como padrão o local onde o Plex o instala em cada sistema.

| Plex em | `plex_database_path` |
|---|---|
| macOS | `/Users/you/Library/Application Support/Plex Media Server/Plug-in Support/Databases/com.plexapp.plugins.library.db` |
| Windows | `C:\Users\you\AppData\Local\Plex Media Server\Plug-in Support\Databases\com.plexapp.plugins.library.db` |

Coloque um caminho do Windows entre aspas simples no YAML para que as barras invertidas sejam mantidas como estão escritas.

> **Configuração relacionada do Plex, fora do zurg:** desative em *Settings → Library → Empty trash automatically after every scan* do Plex. Essa opção vem ativada por padrão no Plex e é insegura em um mount do zurg: um scan que encontra um mount temporariamente ilegível apaga a biblioteca permanentemente, em vez de colocá-la na lixeira, de onde ela voltaria com o mount. O zurg desativa isso sozinho com a política padrão `guard`, e informa isso no painel e no log. Se seus arquivos se movem entre pastas de biblioteca e você precisa dessa limpeza de volta, a chave **Let Plex Empty Its Own Trash** na página de configuração a devolve ao Plex, por sua conta e risco.

### Outras integrações {#other-integrations}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `jellyfin_server_url` | string | `""` | URL do seu servidor Jellyfin. Ativa as notificações de atualização da biblioteca quando o zurg detecta mudanças. Exemplo: `http://localhost:8096` |
| `jellyfin_token` | string | `""` | Token de API do Jellyfin para autenticação. |
| `emby_server_url` | string | `""` | URL do seu servidor Emby. Ativa as notificações de atualização da biblioteca quando o zurg detecta mudanças. Exemplo: `http://localhost:8096` |
| `emby_token` | string | `""` | Token de API do Emby para autenticação. |
| `dmm_api_key` | string | `""` | Sua chave de API do DMM, que o [gatekeeper](https://gatekeeper.debridmediamanager.com/) mostra assim que você se torna apoiador. O zurg a usa para preencher o id do IMDb dos lançamentos que não têm nenhum (ou que têm apenas a marca de "não encontrado" do OpenSubtitles), seguindo das evidências mais exatas para as menos exatas: o título pelo qual a [aquisição](../guides/acquisition.md) pegou o lançamento (que também mantém seus ids do TMDB e do TVDB), uma tag `imdb-tt…` no nome do lançamento (ambas lidas mesmo sem chave), o mapeamento do DMM para o hash exato do lançamento, 500 hashes por requisição, e então a identificação que o DMM faz do nome do lançamento, a mesma que sua página de biblioteca usa, 500 nomes por requisição. Lançamentos de Usenet são identificados somente pelo nome. Um lançamento que o DMM não consegue nomear mantém o id vazio, para que o matcher do Plex ainda possa preenchê-lo. Um id que o próprio zurg definiu (não à mão e não a partir de uma aquisição) é comparado com o mapeamento do DMM para o hash exato do lançamento uma vez por semana, no início e no passe de posicionamento a cada dez minutos, e assume a resposta do DMM quando ela nomeia outro título e o posicionamento do DMM mostra que a resposta é segura: o DMM nomeia o título da resposta e o posiciona como ele mesmo, e ou o id antigo posiciona o mesmo título (o id de um episódio como o de sua série), ou o nome do lançamento posiciona a resposta, do mesmo tipo do id antigo, enquanto o id antigo se posiciona como ele mesmo e os dois não são títulos de mesmo nome com um ano de diferença. Caso contrário, o id é mantido, de modo que um lançamento nunca é movido para um remake, reboot ou filme de mesmo nome, nem do id de uma série para o de um arco, nem de um filme para uma série. O mapeamento do DMM leva em conta os votos de manter e de descartar de seus usuários, então um id adivinhado errado no começo é corrigido assim que o DMM souber melhor. Um lançamento que a aquisição pegou também é consultado apenas pelo nome: quando o DMM o nomeia como um título diferente daquele pelo qual foi pego, e os dois não são ambos filmes nem títulos do mesmo nome, o zurg dá ao lançamento o id que o DMM nomeia e o posiciona como esse título. Com a chave de um apoiador, uma análise também pede ao DMM os detalhes de mídia que outros zurgs já compartilharam para o hash de um lançamento, e os usa para cada arquivo cujo caminho e tamanho coincidam, em vez de baixá-lo e analisá-lo com ffprobe. Somente com a chave de apoiador, o zurg também compartilha e reutiliza análises para arquivos de Usenet e membros de arquivos compactados. Ele envia o nome base original, o tamanho exato decodificado, os detalhes de streams e uma chave de conteúdo. Omite a URL de reprodução e o nome personalizado. A chave é o info hash do torrent para um arquivo de torrent, ou um hash do Message-ID do primeiro artigo para Usenet. Arquivos compactados de Usenet usam a chave do primeiro volume. O DMM mantém o primeiro resultado para cada chave e tamanho. O zurg agrupa até 100 análises por requisição e envia no máximo seis requisições por minuto. Com `rex_url` ou `magic.placement` definidos, o zurg também pede ao DMM que posicione cada lançamento, 100 lançamentos por requisição: se é um filme ou uma série, os ids do IMDb e do TMDB do filme ou da série (e o id do TVDB de uma série), e a temporada e o episódio do TMDB de cada vídeo, com o id do TMDB do episódio e, onde o DMM os conhece, seu id do TVDB (ou seu id do IMDb onde o TVDB não tem), pelos quais o rex encontra o episódio no Plex. O Gerenciador de Torrents mostra o posicionamento de cada lançamento, com um botão Place again, e lista o que nenhum posicionamento encontrou sob seu filtro Unplaced, cujo **Hold 5s: Place N Visible Again** pergunta sobre cada lançamento exibido novamente em uma única passagem em segundo plano; uma barra ali e no painel conta os lançamentos posicionados, não posicionados e em espera enquanto uma passagem roda. Com `rex_url` definido, o zurg envia o posicionamento ao rex junto com cada arquivo, para que o rex possa organizar um episódio onde o TMDB o tem, em vez de ler o número do nome, e uma atualização posiciona os lançamentos que adiciona antes de organizá-los, dentro do mesmo minuto em que aguarda seus ids; cada requisição de posicionamento é aguardada por 10 segundos, ou 25 milissegundos por arquivo para um lançamento grande, para que um entre centenas de episódios não seja interrompido. A inicialização posiciona o resto da biblioteca, e a cada dez minutos o zurg posiciona o que mudou, incluindo os novos lançamentos: um lançamento associado a outro id ou renomeado pela sua conta, ou um que contenha arquivos sobre os quais o DMM não foi consultado, entre eles um arquivo que você renomeou. Um lançamento que o DMM não conseguiu nomear, ou um vídeo que não conseguiu numerar, é consultado novamente um dia depois. Um lançamento cujos vídeos estão dentro de arquivos compactados é posicionado pelos membros dos arquivos: até que o parser em execução tenha listado um conjunto de arquivos, um lançamento que não mostra nenhum vídeo não é consultado e mantém o posicionamento que tem, e no Usenet o zurg lista esse conjunto em segundo plano, inclusive um que um parser mais antigo listou sem nomear um vídeo. Sem nenhum dos dois definido, nada é posicionado e a coluna de posicionamento do Gerenciador de Torrents informa isso. Sem esta chave, ou enquanto o DMM a recusa, o zurg posiciona cada lançamento por conta própria a partir do nome: o título pela pesquisa aberta de títulos do DMM, uma pesquisa por segundo para cada título, e a temporada e o episódio de uma série pelos nomes dos arquivos (`S01E02`, `1x02`). Ele encontra menos títulos que o DMM e numera os episódios como os arquivos os nomeiam, não como o TMDB o faz, o que difere em animes e séries longas. Um id do IMDb que você define como o External ID de um lançamento é usado como seu título, em vez de pesquisar. Um nome sem ano, episódio ou qualidade para encerrar seu título não é pesquisado, e um nome que não posicionou nada não é pesquisado de novo. Uma chave recusada é tentada novamente um dia depois; quando o DMM a aceita, o DMM posiciona esses lançamentos novamente. Snapshots comuns de torrents e os pares de hash e id do IMDb que o matcher do Plex encontra continuam sendo enviados ao DMM com ou sem esta chave. Eles incluem a chave quando configurada. A chave também lê sua [lista de desejados do DMM](../guides/acquisition.md#dmm-wanted-list) e busca o que está nela, e quando nenhum indexador está escrito em lugar algum, a aquisição pesquisa os próprios indexadores de Usenet e torrent do DMM. |

Para uma coleção de filmes cujos nomes de arquivos de vídeo trazem anos independentes e nenhum marcador explícito de episódio, o posicionamento do rex identifica cada filme pelo próprio nome de arquivo, em vez de dar a todos os arquivos o ID do primeiro filme da coleção. Os posicionamentos existentes por lançamento são revisados pela passagem normal de posicionamento; não é preciso apagar nem adicionar o torrent de novo. Sem uma chave de apoiador, cada filme usa a mesma pesquisa de título exato/ano de um filme comum, então um filme ausente desses resultados de pesquisa fica sem identificação, em vez de pegar emprestado o ID de outro filme.

Um rip de disco Blu-ray completo posicionado como um único filme (uma pasta `BDMV/STREAM` com streams `.m2ts`), é enviado ao rex como esse filme uma única vez: quando um stream contém pelo menos metade do vídeo do lançamento, como o `__movies__` o organiza, esse stream é o filme e os outros streams são seus extras (`kind: extra`, `extra_type: other`), de modo que o rex mostra um filme com eles como clipes, em vez de uma linha por stream. Um disco que divide o filme em muitos segmentos curtos, um pacote de filmes e um filme em duas ou três partes seguem como antes.

```yaml
jellyfin_server_url: "http://localhost:8096"
jellyfin_token: ""
emby_server_url: "http://localhost:8096"
emby_token: ""
dmm_api_key: ""
```

## 3. Reprodução e estrutura de arquivos {#3-playback--file-structure}

Controla quais arquivos o seu servidor de mídia enxerga e como o conteúdo é transmitido.

### Modo de streaming {#streaming-mode}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `disable_stream_proxy` | bool | `false` | Quando true, uma leitura do **mount** redireciona para a URL de download da própria conta, em vez de passar pelo zurg. O cliente precisa acessar o provedor diretamente. **As URLs do TorBox contêm a chave de API completa: ative apenas para clientes para quem você entregaria essa chave.** Ignorado para bytes montados localmente, como os do Usenet. |
| `redirect_providers` | list | `[]` | O mesmo redirecionamento, mas apenas para os provedores listados — cada entrada é um tipo de provedor (`torbox`, `realdebrid`, `alldebrid`, `premiumize`, `debridlink`, `offcloud`) ou o `name` de uma conta — e o restante continua passando pelo proxy. O Real-Debrid sinaliza uma conta cujos links são abertos de vários endereços ao mesmo tempo, então um mount compartilhado pode usar proxy para essa conta e ainda entregar links do TorBox. Um link do TorBox carrega a chave de API da conta, então um cliente que recebe o redirecionamento fica com a chave; entregue links do TorBox apenas a clientes para quem você entregaria a chave. Um tipo cobre todas as contas desse tipo, e uma conta sem `name` recebe o nome do seu tipo, então `[realdebrid]` redireciona todas as contas do Real-Debrid. `disable_stream_proxy: true` redireciona todos os provedores independentemente disso, e um backend servido localmente nunca é redirecionado. Assim como `disable_stream_proxy`, ele vale apenas para leituras do mount: um `.strm` sempre recebe o link do próprio provedor, então uma biblioteca servida por arquivos `.strm` não ganha nada com ele (veja [O que `disable_stream_proxy` afeta e o que não afeta](#what-disable_stream_proxy-does-and-does-not-reach)). |
| `serve_strm_files` | bool | `false` | Quando true, o zurg serve arquivos `.strm` no lugar dos arquivos de vídeo reais no mount WebDAV. Jellyfin, Emby e Kodi leem o arquivo `.strm` para obter a URL de streaming. As bibliotecas de filmes e séries do Plex não reproduzem arquivos `.strm`, então deixe isto desligado para o Plex e aponte as bibliotecas dele para os arquivos de vídeo montados, de preferência `__magic__/__movies__` e `__magic__/__shows__`, que [`magic.placement`](../guides/magic.md#__movies__-and-__shows__-sorted-by-title) organiza com nomes que o Plex reconhece. **Importante:** quando ativado, os arquivos de vídeo reais ficam ocultos e são substituídos por entradas `.strm`. |
| `save_strm_files` | bool | `false` | Quando true, o zurg grava arquivos `.strm` em um diretório `strm/` ao lado do binário do zurg. Útil para configurações em que você quer arquivos STRM persistentes em disco (por exemplo, para importação manual em um servidor de mídia). Usa `base_url` para as URLs dentro dos arquivos. Apenas os arquivos que um player consegue abrir recebem um — vídeo e áudio reconhecidos, mais o que `addl_playable_extensions` indicar — então legendas, pôsteres, NFOs e volumes PAR2 ficam de fora do diretório, e quaisquer que uma versão antiga tenha gravado ali são removidos na próxima vez que o release for percorrido. Um `.strm` cuja URL não corresponde mais, porque `base_url` mudou ou porque uma versão antiga o gravou, é reescrito no lugar na próxima inicialização, ou imediatamente quando `base_url` é alterado no painel. Arquivos que já correspondem não são tocados, então um servidor de mídia não relê a pasta inteira a cada varredura. |
| `strm_placed_names` | bool | `false` | Com `save_strm_files`, `magic.placement` e uma `dmm_api_key` de patrocinador, também salva um `.strm` para cada release nos [arquivos `__magic__` organizados por título](../guides/magic.md#__movies__-and-__shows__-sorted-by-title), com os nomes sob os quais ele os organiza, com o `.nfo` ao lado: `strm/__magic__/__movies__/Casper (1995) {tmdb-8839}/Casper (1995) {tmdb-8839}.strm` e `strm/__magic__/__shows__/Detective Conan (1996) {tmdb-30983}/Season 01/Detective Conan (1996) - S01E1194 [tmdbid-30983].strm` (`__anime__` também, com `magic.anime`). Aponte uma biblioteca de Filmes do Jellyfin ou Emby para `strm/__magic__/__movies__` e uma biblioteca de Séries para `strm/__magic__/__shows__`, em vez de para todo o `strm/`, que também contém todos os releases com seu próprio nome. Cada `.strm` guarda a mesma URL que o `.strm` com o nome do release, e a árvore acompanha as pastas organizadas: um título reorganizado é movido, um release melhor assume o nome, um arquivo apagado pelo mount ou cujo release sai da biblioteca perde o seu `.strm`, e uma pasta que fica vazia é removida. O que nenhum processo organizou permanece apenas nas pastas com o nome do release, e um arquivo que um servidor de mídia salve aqui (artwork, o próprio `.nfo`) é deixado intacto. Desligado, ou com `magic.placement` ou a chave removidos, a árvore é apagada na próxima inicialização. Dois releases do mesmo filme ou episódio são um único `.strm`, o do melhor release, como em `__magic__`. |

```yaml
disable_stream_proxy: false
redirect_providers: []
serve_strm_files: false
save_strm_files: false
strm_placed_names: false
```

**Mantenha as leituras do mount com proxy (o padrão) para reprodução compartilhada de debrid.** O Real-Debrid acompanha o IP público de cada baixador; o uso de uma mesma conta a partir de vários IPs públicos gera um aviso de compartilhamento mesmo quando o download funciona. Mantenha todo uso dessa conta em um único IP público, incluindo verificações do servidor e conversões, e não apenas downloads dos players. As URLs de download do TorBox contêm a chave de API completa em `?token=`, então um redirecionamento dá a todos os clientes e contas de usuário compartilhadas acesso, inclusive para apagar; logs de player e histórico do navegador podem guardá-la. Não entregue links do TorBox a clientes não confiáveis.

Esses riscos valem tanto para os redirecionamentos de mount com `disable_stream_proxy: true` quanto para os redirecionamentos de `/strm/`. Manter `disable_stream_proxy: false` **não** faz a reprodução de `.strm` passar pelo proxy nem a torna segura para compartilhamento remoto.

#### O que o `disable_stream_proxy` alcança e o que não alcança {#what-disable_stream_proxy-does-and-does-not-reach}

Ela controla o mount. Ela não alcança o endpoint `/strm/`, em nenhum backend:

| A leitura chega via | Real-Debrid / TorBox / AllDebrid | Usenet |
|---|---|---|
| Mount, proxy ligado (padrão) | feita por proxy pelo zurg | feita por proxy |
| Mount, proxy desligado | `302` para a URL da conta | feita por proxy — não existe URL para redirecionar |
| Um arquivo `.strm`, em qualquer configuração | `307` para a URL da conta | feita por proxy |

Um `.strm` é aberto por um player com o qual o zurg não tem sessão, então o endpoint só pode entregar uma URL que o próprio player consiga buscar. Ligar o proxy não faz esse tráfego passar de volta pelo zurg. A consequência que vale conhecer: leituras que chegam por arquivos `.strm` não têm contabilização de banda, não trocam de conta no meio do stream e não detectam links quebrados, coisas que uma leitura pelo mount recebe. Por isso, uma biblioteca servida principalmente por `.strm` quase não sente efeito do `disable_stream_proxy`, seja qual for a configuração.

`serve_strm_files` e `disable_stream_proxy` são independentes, ao contrário do que versões antigas desta página diziam. Um `.strm` é servido como texto antes de qualquer decisão sobre streaming, então as duas opções podem ser ativadas juntas. Porém, com `serve_strm_files` ligado, toda reprodução chega ao endpoint `/strm/`, justamente a linha da tabela em que `disable_stream_proxy` não muda nada.

Ao ler um `.strm` montado, o zurg verifica primeiro o nome de arquivo gerado.
Por exemplo, `Interview.strm` abre `Interview.mkv`, mesmo que
`Interview 2.mkv` esteja na mesma pasta. Links antigos que usam o nome completo
do arquivo de mídia ou um prefixo mais curto continuam funcionando, desde que
identifiquem um único arquivo.
Se dois arquivos gerarem o mesmo nome de link, dê a um deles um nome distinto
antes de abrir o link.

### Filtragem e detecção de arquivos {#file-filtering--detection}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `addl_playable_extensions` | list | `[]` | Extensões de arquivo que o zurg deve tratar como mídia reproduzível, além dos formatos de vídeo/áudio já embutidos. Pontos, aspas e maiúsculas/minúsculas são normalizados pelo dashboard. Adicione extensões como `m3u` ou `cbz` se quiser que esses arquivos fiquem visíveis e selecionáveis. |
| `force_select_playable_files` | bool | `false` | Quando true, o zurg seleciona automaticamente todos os arquivos reproduzíveis de um torrent, mesmo que não tenham sido selecionados originalmente. Funciona tanto com as extensões de vídeo embutidas quanto com `addl_playable_extensions`. Útil quando o torrent tem arquivos de vídeo não selecionados que você quer acessar. |
| `delete_torrent_if_extensions_found` | list | `[]` | Se algum arquivo de um torrent tiver uma dessas extensões, o torrent inteiro é apagado do RD. Útil para remover automaticamente torrents que contêm conteúdo indesejado, como arquivos `.rar` (não os extraídos pelo RD) ou arquivos `.zipx`. |
| `stream_compressed_archives` | bool | `true` | Entrega um arquivo empacotado dentro de um arquivo compactado, decodificando-o conforme ele é lido. O decodificador mantém uma janela limitada na memória. Defina `false` para recusar arquivos compactados como as versões mais antigas faziam. |

Os formatos reproduzíveis embutidos são `.avi`, `.flv`, `.m2ts`, `.m4v`, `.mkv`, `.mov`, `.mp4`, `.mpg`, `.mpeg`, `.ts`, `.webm`, `.wmv`, `.mp3`, `.flac`, `.m4a` e `.m4b`.

```yaml
addl_playable_extensions:
  - m3u
  - cbz
force_select_playable_files: false
delete_torrent_if_extensions_found:
  - zipx
  - rar
```

### Metadados e nomenclatura {#metadata--naming}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `retain_folder_name_extension` | bool | `false` | **Obsoleta — será removida.** Quando true, o nome da pasta é o `Name` da conta exatamente como está, com extensão e tudo, em vez de `OriginalName` com a terminação `.mp4` e depois `.mkv` removida. Vale apenas quando `Name` contém `OriginalName` como substring; nos demais casos a remoção acontece de qualquer jeito. `retain_rd_torrent_name` é verificada primeiro e anula esta opção por completo. |
| `retain_rd_torrent_name` | bool | `false` | **Obsoleta — será removida.** Quando true, o nome da pasta é o `Name` da conta (o `filename` do Real-Debrid); quando false, é o `OriginalName` (`original_filename`), que é o nome que o próprio torrent declarou. Isso importa para um pacote com um único arquivo selecionado: o Real-Debrid reduz o `filename` ao nome base desse arquivo, mas o `original_filename` continua sendo o nome do pacote, então **`false` dá o nome do pacote e `true` dá o nome do arquivo individual**. |
| `ignore_renames` | bool | `false` | Quando true, o zurg ignora qualquer metadado de renomeação nos torrents e usa os nomes de arquivo originais. Ative isso se arquivos renomeados estiverem causando problemas na correspondência do seu servidor de mídia. Não está obsoleta. |

```yaml
retain_folder_name_extension: false   # deprecated
retain_rd_torrent_name: false         # deprecated
ignore_renames: false
```

As duas opções obsoletas indexam a biblioteca pelo `Name`, que a conta reescreve por baixo do zurg; os padrões indexam pelo nome que o torrent declarou, que a conta deixa como está. Definir qualquer uma das duas gera um aviso na inicialização, e em uma instância que atende Sonarr ou Radarr (um bloco `sabnzbd:` ou `qbittorrent:`) os padrões são os únicos valores corretos — uma chave de acesso que muda depois de uma importação faz você perder o lançamento. O comportamento não muda nesta versão: ninguém vê os nomes de pasta mudarem. `docs/naming.txt` é o conjunto completo de regras de nomenclatura.

### Gravações no mount {#mount-writes}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `dav_allow_rename` | bool | `true` | Quando false, um MOVE do WebDAV pelo mount é recusado com 403. Ativado por padrão: renomear um torrent ou um arquivo é para que serve o mount gravável, e isso não destrói nada. |

**Um DELETE do WebDAV pelo mount é sempre aceito — não existe chave para ele.** Ele remove um arquivo da biblioteca e, quando nada mais sobra, remove o release de todas as contas de debrid que o tinham. Saiba o que isso custa antes de apontar um gravador para o mount: o rclone descarrega um arquivo sobrescrito como um DELETE seguido de um PUT, então qualquer coisa que reescreva um arquivo no lugar (um gravador de `.nfo`, uma passagem de trickplay, um rename do \*arr, um `touch` perdido) apaga o conteúdo em vez de substituí-lo, e o mount usa as credenciais do próprio rclone, então a autenticação não consegue diferenciar as duas coisas. Só a recusa da parte PUT impede que essa sequência termine em silêncio. `mount_read_only: true` é o que impede um delete de chegar ao zurg.

Uma escrita recusada responde **403** e registra no log a chave de configuração que a permitiria, então um cliente cuja escrita parou de funcionar mostra o motivo em `logs/zurg.log`.

Uma consequência que vale conhecer: quando um programa escreve pelo mount FUSE, o cache VFS do rclone mantém a cópia modificada e tenta de novo o upload recusado com um backoff, e o mount mostra o arquivo modificado localmente até que essa entrada de cache seja descartada — o arquivo no servidor fica intacto o tempo todo. `mount_read_only: true` evita isso por completo, falhando a escrita no kernel antes que o rclone faça qualquer cache.

```yaml
dav_allow_rename: true
```

Veja também `mount_read_only`, que faz o kernel recusar a escrita antes que ela chegue ao zurg.

### Cache da listagem de diretórios {#directory-listing-cache}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `disable_listing_cache` | bool | `false` | Quando true, cada listagem de diretório é renderizada do zero a cada requisição. Deixe desligado: com ele ligado, um `PROPFIND Depth:1` de `__all__` renderiza a biblioteca inteira de novo toda vez que é pedido — medido em 59 ms para 6,120 releases, 121 ms para 2,636 releases Usenet, 148 ms para `__magic__/__all__` — e um scan do servidor de mídia pede a mesma listagem várias vezes. |

```yaml
disable_listing_cache: false
```

O cache guarda a última renderização de cada diretório de nível superior, uma para cada variante de montagem (`/dav`, `/infuse`, `/http`), e a devolve até a biblioteca mudar. O que conta como mudança não é um palpite: é exatamente o conjunto de eventos que já fazem o rclone esquecer a sua própria cópia em cache da mesma listagem — um release adicionado, removido, renomeado, movido de lugar, um arquivo que quebra ou se recupera — e o rclone mantém essas listagens por **doze horas**. Então uma listagem servida daqui nunca está mais desatualizada do que a que a montagem já está servindo, e há um limite fixo de 60 segundos por cima disso, por segurança extra.

`__magic__/__all__` — o espelho, e a única listagem do namespace que vale a pena cachear, já que a raiz acima dele tem o espelho e meia dúzia de linhas — também acompanha o layout armazenado, então uma importação do \*arr invalida só essa listagem e deixa intacta a renderização de todos os outros diretórios. `__downloads__` e requisições `Depth: 0` não são cacheadas de jeito nenhum.

As respostas trazem o cabeçalho `X-Zurg-Listing: hit` ou `miss`, então dá para medir numa instalação em uso:

```bash
curl -s -o /dev/null -D - -X PROPFIND -H 'Depth: 1' http://localhost:9999/dav/__all__/ | grep -i x-zurg-listing
```

### `__magic__`, um diretório que você pode organizar {#__magic__-a-directory-you-can-organise}

Cada outro diretório é um filtro salvo — uma release fica em `movies` porque corresponde ao filtro de filmes — então não há lugar na biblioteca onde *colocar* algo. `__magic__` é a exceção: `__magic__/__all__` é uma cópia exata de `__all__`, e a raiz ao lado dele é sua, e qualquer coisa pode ser movida para fora do espelho para qualquer outro lugar do namespace. Um movimento reescreve uma linha em `data/magic.journal`, compactada em `data/magic.json`; nenhum byte se move, nenhum torrent é renomeado, e as linhas são indexadas pelo hash de conteúdo da release, então um reparo que reconstrói a release não perde onde você colocou as coisas. É isso que permite que Radarr e Sonarr importem por renomeação em vez de por cópia.

A documentação completa, incluindo o que sobrevive a um reparo e o que cada recusa significa, está em [docs/magic.md](../guides/magic.md).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `magic.enabled` | bool | `false` | Servir ou não `__magic__`. Desligado por padrão: é uma árvore gravável, e um \*arr apontado para a raiz errada pode reorganizar uma biblioteca. Com nada movido, o próprio `__all__` dele é lido exatamente como o da biblioteca. |
| `magic.placement` | bool | `false` | Com um `dmm_api_key` de patrocinador, organiza em `__movies__` e `__shows__`, conforme o que o DMM classificou, toda release que Sonarr e Radarr não tratam, como colocações próprias, o que a tira de `__all__` (veja [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Desligado por padrão, para que uma ferramenta que lê `__all__` continue encontrando suas releases. Desligado de novo, a próxima inicialização devolve toda release que o zurg organizou e a lista em `__all__` outra vez; o que um \*arr ou um cliente colocou permanece. Exige reinício. |
| `magic.anime` | bool | `false` | Com `magic.placement`, organiza em `__anime__` os seriados que o DMM classificou como anime (o TMDB os lista como animação, em japonês, do Japão), em vez de `__shows__`, para que um servidor de mídia possa mantê-los em uma biblioteca própria (veja [magic.md](../guides/magic.md#__movies__-and-__shows__-sorted-by-title)). Filmes, inclusive os de anime, permanecem em `__movies__`. Ligar ou desligar essa opção move esses seriados entre `__shows__` e `__anime__`, e portanto entre as bibliotecas do seu servidor de mídia. Definida sem `magic.enabled` e `magic.placement`, não faz nada, e o zurg avisa disso na inicialização. Exige reinício. |
| `magic.allow_delete` | bool | `false` | Quando verdadeiro, um DELETE de um **arquivo** em `__magic__` também apaga o conteúdo, como um DELETE na própria montagem sempre faz. Desligado por padrão, um delete apenas oculta: a entrada sai de `__magic__` e permanece em `__all__` e em todos os diretórios de filtro. Uma pasta de release ou um diretório nunca apaga conteúdo, qualquer que seja o valor desta opção — o Sonarr apaga a pasta do job após cada importação. Apagar um vídeo ou uma entrada dentro de um arquivo compactado também apaga toda a sua release, assim que nada em `__magic__` usar nenhuma parte dela. |
| `magic.sidecar_max_mb` | int | `32` | O maior arquivo individual, além de um arquivo de vídeo ou áudio, que um cliente pode enviar com `PUT` para `__magic__`. Acima disso a gravação é recusada com **413**. Mídia é aceita independentemente do tamanho: é um \*arr importando por cópia, e recusá-la perde o arquivo (veja abaixo). |
| `magic.sidecar_budget_mb` | int | `2048` | O maior tamanho que toda a árvore de sidecars pode ocupar. Acima disso uma gravação é recusada com **507 Insufficient Storage**, que diz o que o 413 não diz: apagar algo faz a mesma requisição ter sucesso. O total é medido percorrendo a árvore na inicialização, para que um reinício não devolva a cota a uma árvore que já está cheia, e de novo antes de qualquer recusa — a árvore é o mesmo diretório `data/local` em que a própria montagem do zurg escreve, então um arquivo removido ali por fora do zurg não deve continuar sendo contado. Zero ou um valor negativo assume o padrão; não há como pedir ausência de limite. |

```yaml
magic:
  enabled: true
  placement: true
  anime: true
  allow_delete: false
  sidecar_max_mb: 32
  sidecar_budget_mb: 2048
```

`dav_allow_rename` não se aplica aqui, e o caminho de delete sem controle da montagem também não. Esses cobrem as rotas que renomeiam e destroem o que a conta debrid contém; uma gravação em `__magic__` não alcança nenhuma conta. `mount_read_only: true` ainda prevalece sobre tudo, no kernel.

Duas coisas valem a pena saber. Os diretórios de filtro são intencionalmente intocados, então uma release que você moveu dentro de `__magic__` continua em `recent` e `movies` sob o próprio nome — aponte um servidor de mídia para `__magic__` **ou** para os filtros, não para ambos. E qualquer coisa realmente nova escrita na montagem (um `.nfo`, uma legenda, um pôster) vai para o `data/local` do próprio zurg e é mesclada à listagem, e é por isso que sidecars ao lado de uma release simplesmente funcionam.

#### Arquivos auxiliares, e para que servem os dois limites {#sidecar-files-and-what-the-two-caps-are-for}

A montagem incorporada é uma união cujo primeiro upstream é `data/local`; por isso, quando um programa cria um arquivo novo na montagem, o rclone o grava ali e o zurg nunca é consultado. Nada limita essa árvore, a menos que [`union_writable: server`](#rclone-settings) inverta a ordem da união. Nesse caso, a criação chega ao zurg como um `PUT` e é recusada fora de `__magic__`; dentro dele, só é aceita dentro dos dois limites, exceto para mídia. Um arquivo de vídeo ou áudio maior que `sidecar_max_mb` é aceito e não é descontado de `sidecar_budget_mb`; um menor só precisa caber nesse orçamento. O rclone já informou ao \*arr que a cópia foi concluída, então um upload recusado ficava no cache de escrita, desaparecia após um reinício, e o \*arr removia o episódio. Uma cópia de um arquivo que a biblioteca possui é convertida de volta em uma colocação em poucos minutos quando é maior que `sidecar_max_mb`, com [algumas exceções](../guides/magic.md#copies-an-arr-made-instead-of-moving), como acontece com a ordem padrão. Os [verificadores de disco](cli.md#zurg-doctor) do `zurg doctor` avisam sobre o restante.

Com a ordem padrão, os dois limites são para o outro tipo de cliente: aquele que monta `/dav` diretamente, sem nenhuma união à frente. Esses clientes enviam ao zurg o `PUT`, e o zurg grava o corpo em `data/local/__magic__/<path>`, exatamente o diretório que a união serve, de modo que as duas visões mostram um único diretório em vez de dois. Sem um limite, isso seria um armazenamento de arquivos genérico acessível por WebDAV, justamente o que `sidecar_max_mb` e `sidecar_budget_mb` existem para impedir para tudo que não é mídia.

Duas regras decorrem do que é `__magic__`, e ambas são recusas que um cliente pode ver:

- **O espelho pertence à biblioteca.** `__magic__/__all__` e as pastas de lançamento diretamente dentro dele são calculadas; por isso, um `MOVE`, `MKCOL` ou `DELETE` direcionado a qualquer um deles retorna **403**: uma linha ali seria um segundo endereço para um lançamento que já tem um. Mais fundo fica a pasta própria de um lançamento, onde uma escrita é tão comum quanto em qualquer outro lugar; é lá que um \*arr coloca o `.nfo` ao lado de um arquivo que importou.
- **Nada que a biblioteca responde pode ser sobrescrito.** Uma pasta de lançamento, uma entrada dela e um caminho onde uma movimentação colocou algo são todos renderizados a partir da biblioteca; por isso, um `PUT` ou `MOVE` de um arquivo real sobre qualquer um deles retorna **403**. Isso inclui um nome dentro de uma pasta de lançamento que o lançamento não possui: a listagem da pasta pertence ao lançamento, então um arquivo colocado entre suas entradas não seria listado por ninguém.
- **Uma colocação nunca destrói um arquivo real.** Mover algo que a biblioteca possui para um caminho ocupado por um sidecar é recusado, em vez de sobrescrevê-lo, mesmo com `Overwrite: T`. O mesmo vale para um diretório de arquivos reais movido no sentido inverso: ele não pode ser renomeado para um caminho que a biblioteca responde, pois seus arquivos ficariam em uma pasta que lista o lançamento e mais nada.

Um `DELETE` de um sidecar realmente o apaga, e é o único ponto em `__magic__` onde apagar não é um marcador de remoção: um marcador oculta uma entrada que a biblioteca ainda possui em outro lugar, enquanto os bytes de um sidecar vivem em `data/local` e em nenhum outro lugar.

#### A página `__magic__` {#the-__magic__-page}

O dashboard tem uma página própria para o namespace, em `/magic/`, linkada nos atalhos rápidos do dashboard sempre que `__magic__` estiver configurado ou servido. É ali que a tabela fica visível, e é o único lugar onde dois dos seus estados podem ser alcançados.

Ela mostra quantas linhas estão armazenadas — placements, tombstones e diretórios, contados separadamente —, quanto o journal e o snapshot ocupam em disco, quanto do `sidecar_budget_mb` a árvore de sidecars está usando e o tamanho de todo o `data/local`. Esse último número é o que você deve observar: um cliente que copia em vez de mover coloca os bytes ali, então um `data/local` crescendo para gigabytes significa que algo está importando do jeito errado. As linhas em si são agrupadas por release; uma tabela muito grande é truncada na página e a página diz quantas linhas foram omitidas. Os contadores acima dela são sempre do total da tabela.

A lista de linhas armazenadas mostra as primeiras mil linhas, e um \*arr deixa um tombstone a cada importação, então numa biblioteca organizada a maioria das linhas fica além desse ponto. Uma caixa de busca nas páginas de linhas armazenadas e linhas penduradas encontra um release pelo nome, por um caminho no mount ou pelo seu hash, e lista todas as linhas armazenadas sobre ele, com os seus botões. `data/magic.json` não é um atalho para isso: o zurg o regrava a partir da memória quando para, então uma linha apagada à mão enquanto o zurg está rodando volta.

Há três botões, e todos passam pela mesma operação: uma linha deixando de existir.

- **Reset** de um placement: o arquivo ou pasta volta para onde a biblioteca o colocaria.
- **Unhide** de um tombstone: a entrada volta a aparecer em `__magic__`. Nada foi destruído para escondê-la. Um release em `__all__` que nunca aparece em `__magic__/__all__` tem um tombstone de release. As linhas são indexadas pelo hash do release, então um que saiu da conta e voltou mantém o seu tombstone; apagá-lo no zurg antes (na página de gerenciamento, um `DELETE`, `magic.allow_delete`) limpa o tombstone. Busque por ele e faça unhide dessa linha.
- **Delete** de uma linha **pendurada** — aquela cujo release, ou cujo arquivo dentro dele, a biblioteca não possui mais. Essa linha não resolve para nada, então não pode ser listada, movida ou apagada pelo mount, e é mantida em vez de descartada, porque um reparo que restaure o release restaura também o lugar em que você a colocou. Até esta página não havia como limpar uma delas; **Clear all dangling rows** varre todas de uma vez.

Os sidecars também aparecem na lista, e aqueles que **nada mais referencia** são listados à parte e contados. São o equivalente, para sidecars, de uma linha pendurada: um `.nfo` ou um pôster escrito ao lado de um release que já saiu da biblioteca, ou dentro de uma pasta cujo placement foi esquecido. Continuam sendo servidos — um arquivo real é a última coisa que um caminho de `__magic__` resolve, e nada acima deles reivindica mais o nome —, então o único que foi removido é o motivo pelo qual eles foram colocados ali. O zurg nunca varre um deles: um arquivo deixado ao lado de um release apagado continua sendo seu, e um reparo que traga o release de volta volta a associar a pasta. Um diretório que você criou para sidecars manualmente, pelo mount e não pelo zurg, aparece aqui da mesma forma, porque isso também não deixa linha alguma.

Apagar um sidecar pela página remove de fato o arquivo, do mesmo jeito que um `DELETE` pelo mount. Todo botão altera o que o mount tem em cache para os caminhos envolvidos, porque o mount mantém a listagem de um diretório por doze horas, com polling desligado.

Se o endpoint do SABnzbd estiver ligado, a página também lista os jobs que ele recebeu — o id pelo qual o cliente conhece cada um, sua categoria, se o release já chegou à biblioteca e a pasta de onde importar quando chegar. O Sonarr e o Radarr removem os próprios jobs. Um job Failed ou Stuck que nenhum deles jamais removerá pode ser limpo pela página. Isso acontece quando o zurg deixou de ser o cliente de download deles. Veja [sabnzbd.md](../guides/sonarr-radarr.md#watching-from-zurgs-side).

Os blocos `magic:` e `sabnzbd:` podem ser editados por completo na [página de configuração](#sabnzbd-the-download-client-sonarr-and-radarr-see), e ambos dizem **Restart Required**, o que significa exatamente isso: as rotas que servem `__magic__` e o endpoint do SABnzbd são registradas uma única vez, na inicialização, a partir desses valores. Ligar qualquer um deles grava no `config.yml` e não altera nada na execução que está respondendo — a página de `__magic__` também diz isso, em vez de mostrar um namespace vazio.

### `sabnzbd`, o cliente de download que o Sonarr e o Radarr enxergam {#sabnzbd-the-download-client-sonarr-and-radarr-see}

zurg pode responder ao Sonarr e ao Radarr como se fosse um SABnzbd. Eles entregam um NZB ao zurg, que grava o arquivo em `nzbs/` para o backend de Usenet. Quando o lançamento já está na biblioteca, o job aparece como **Completed** com uma pasta de job em `__magic__/__all__` para importar. Não há download para importar: o \*arr renomeia o arquivo dentro do mount, o que corresponde a uma linha na tabela `__magic__`.

Para ser útil, precisa dos dois lados: um provider `nzb` ou `torbox_nzb` para ler o NZB, e `magic.enabled` para ter de onde importar. Ele fica desligado até ser pedido. A configuração completa, incluindo o que colocar no \*arr, está em [docs/sabnzbd.md](../guides/sonarr-radarr.md).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `sabnzbd.enabled` | bool | `false` | Registra o endpoint em `/api` e `/sabnzbd/api`. Enquanto estiver desligado, nenhuma dessas rotas existe. |
| `sabnzbd.api_key` | string | gerada | É a única proteção do endpoint; apenas as chamadas `version` e `auth`, que não revelam nada privado, respondem sem ela. Sonarr e Radarr não enviam basic auth, por isso essas rotas ficam fora dela e a chave faz esse papel. Se estiver vazia com o bloco habilitado, o zurg gera uma e a guarda em `data/sabnzbd-apikey`, para que sobreviva a um reinício. A chave nunca é registrada no log; leia-a desse arquivo. |
| `sabnzbd.cors_origins` | list | nenhuma | Extensões de navegador autorizadas a ler as respostas do endpoint, como origens exatas: `chrome-extension://<id>` ou `moz-extension://<uuid>`. Serve para o NZB Unity, que chama o endpoint a partir da origem da própria extensão. Sites, `*` e curingas são ignorados com um aviso na inicialização. Quais chamadas exigem a chave de API não muda. Veja [sabnzbd.md](../guides/sonarr-radarr.md#or-from-a-browser-extension-nzb-unity). |
| `sabnzbd.categories` | list | `[tv, movies]` | As categorias informadas aos clientes. Todas apontam para o mesmo diretório, então essa opção existe apenas para evitar que um cliente reclame de uma categoria que não encontra. Adicione qualquer uma que tenha configurado no \*arr. `*` também é sempre informada. |
| `sabnzbd.history_limit` | int | `60` | Quantas entradas de histórico o Sonarr e o Radarr leem. O zurg mantém jobs finalizados além desse limite na fila até que um espaço seja liberado, o que acontece quando o cliente limpa um item ou quando um item permanece sem limpeza por dez minutos enquanto há jobs esperando. Ajuste para bater com o `DownloadClientHistoryLimit` do cliente, se você o aumentou. `0` mantém o padrão deles, 60. |
| `sabnzbd.complete_dir` | string | `<mount_path>/__magic__/__all__` | O diretório de concluídos informado aos clientes. Precisa ser o caminho que **o \*arr** enxerga, que não é o do zurg quando o \*arr roda em um container que monta a biblioteca em outro lugar. Também precisa estar no mesmo volume das root folders, senão toda importação vira uma cópia. Veja [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). |
| `sabnzbd.import_dropped_nzbs` | bool | ligado para cada \*arr em `acquisition.sources` | Envia ao Sonarr, se for uma série, ou ao Radarr, se for um filme, um NZB que você copiar manualmente para `nzbs/`, para que ele seja importado sem o Manual Import. Se não for definido, fica ligado para o Sonarr quando uma source do Sonarr está configurada (habilitada, ou desligada mas com URL e chave de API preenchidas), e o mesmo vale para o Radarr. `true` liga para os dois, `false` desliga. NZBs que já estavam em `nzbs/` quando a opção foi ligada pela primeira vez são ignorados, e o zurg nunca apaga um NZB que você colocou ali. Veja [sabnzbd.md](../guides/sonarr-radarr.md#10-adding-a-release-by-hand). |

```yaml
sabnzbd:
  enabled: true
  api_key: ""
  categories: [tv, movies]
  complete_dir: ""
  import_dropped_nzbs: true   # unset follows acquisition.sources
```

A chave de API é toda a autenticação, então trate o endpoint como trata o resto da porta do zurg: em uma rede confiável, ou atrás de algo que seja. Basic auth não pode ser usado aqui, porque os clientes nunca a enviam, e um 401 é apresentado ao usuário como "unable to connect" e não como falha de autenticação.

### `qbittorrent`, o cliente de download de torrents que o Sonarr e o Radarr enxergam {#qbittorrent-the-torrent-download-client-sonarr-and-radarr-see}

zurg pode responder ao Sonarr e ao Radarr como se fosse um qBittorrent. Eles entregam a ele um magnet ou um `.torrent`, e o zurg adiciona o info hash a uma conta debrid. Quando o release entra na biblioteca, o torrent aparece como **finished**, com uma pasta em `__magic__/__all__` de onde importar. Não é preciso baixar nada para importar. O \*arr renomeia o arquivo dentro do mount, e isso vira uma linha na tabela `__magic__`.

São duas partes que tornam isso útil. Uma conta que consegue adicionar torrents lê o magnet, e `magic.enabled` dá ao \*arr um lugar de onde importar. Essa opção fica desligada até ser ativada. A configuração completa, incluindo o que colocar no \*arr, está em [docs/qbittorrent.md](../guides/sonarr-radarr-torrents.md).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `qbittorrent.enabled` | bool | `false` | Registra o endpoint em `/api/v2` e `/qbittorrent/api/v2`. Enquanto estiver desligado, nenhuma dessas rotas existe. |
| `qbittorrent.api_key` | string | gerada | A chave que protege o endpoint, ao lado de `username` e `password` do dashboard, quando esses estiverem definidos. Os clientes a enviam como bearer token quando o campo **API Key** está preenchido, e a aceitam como senha em `auth/login` quando ele não está. Se ficar vazia com o bloco ativado, o zurg gera uma e a guarda em `data/qbittorrent-apikey` para que ela sobreviva a um reinício. A chave nunca é registrada em log; leia-a desse arquivo. |
| `qbittorrent.categories` | list | `[tv-sonarr, radarr]` | As categorias informadas aos clientes, que são as duas que o Sonarr e o Radarr trazem por padrão. Todas elas apontam para o mesmo diretório, então essa opção existe apenas para evitar que um cliente avise sobre uma categoria que não consegue encontrar. |
| `qbittorrent.save_path` | string | `<mount_path>/__magic__/__all__` | O caminho de salvamento informado aos clientes, e o diretório pai de todas as pastas de onde eles importam. Ele precisa ser o caminho que **o \*arr** enxerga, que não é o do próprio zurg quando o \*arr roda em um container que monta a biblioteca em outro lugar. Ele precisa estar no mesmo volume das pastas raiz, senão cada importação vira uma cópia; veja [sabnzbd.md](../guides/sonarr-radarr.md#one-volume-for-the-download-folder-and-the-root-folders). Defina `sabnzbd.complete_dir` com o mesmo valor se você usar os dois endpoints. |
| `qbittorrent.cached_only` | bool | `true` | Aceita um grab somente em uma conta que já tenha o conteúdo, e recusa dentro da própria adição caso contrário, que é a única recusa em que o Sonarr e o Radarr agem. `false` permite que um grab não em cache seja baixado. Quando não definido e `download_timeout_mins` estiver escrito, segue a regra antiga: `0` é somente em cache e qualquer outro valor baixa. Veja [Timeouts e modo somente em cache](../guides/sonarr-radarr-torrents.md#timeouts-and-cached-only-mode). |
| `qbittorrent.download_timeout_mins` | int | `15` | Só com `cached_only: false`. Quanto tempo um grab pode ficar sem movimento (sem mudança de etapa e sem aumento de progresso) antes que aquela conta seja descartada e a próxima que aceite torrents seja tentada. Um número negativo nunca desiste. |

```yaml
qbittorrent:
  enabled: true
  api_key: ""
  categories: [tv-sonarr, radarr]
  save_path: ""
  cached_only: true
  download_timeout_mins: 15
```

Quinze minutos é um valor medido, não escolhido. O AllDebrid coloca um job saudável na própria fila com todos os contadores em zero antes de movimentar qualquer byte. Em duas execuções de duas, ele ficou ali por 580 e 622 segundos. As capturas estão em [docs/torrent-lifecycle.md](../internals/torrent-lifecycle.md).

Para qual conta um grab vai é decidido por [`add_torrents`](#accounts) e pela ordem da lista `providers:`. Um grab que deu timeout, ou que uma conta abandonou, é apagado dessa conta antes que a próxima seja tentada. Só uma instância que o próprio zurg adicionou para aquele grab e que nunca terminou é candidata a ser apagada. Nenhuma outra chamada deste endpoint apaga algo de uma conta debrid.

O endpoint verifica cada chamada por conta própria. A chave de API o abre, e também o abrem `username` e `password` do dashboard quando definidos, ou a sessão iniciada por um login com qualquer um dos dois. Trate o endpoint como você trata o restante da porta do zurg. Coloque-o em uma rede confiável ou atrás de algo que seja. O prompt de basic auth do próprio zurg não fica na frente dele, já que os clientes tratam um 401 como falha de autenticação definitiva e nunca tentam de novo.

### `arr`, o Radarr e o Sonarr para os quais o Seerr envia pedidos {#arr-the-radarr-and-sonarr-seerr-sends-requests-to}

O zurg pode responder ao Seerr como um Radarr e Sonarr mínimos, nos caminhos `/arr/radarr`, `/arr/radarr-4k`, `/arr/sonarr` e `/arr/sonarr-4k`. Um pedido que o Seerr envia entra na fila de aquisição, usando o perfil de qualidade do servidor ou o do próprio pedido. Ele funciona junto com a fonte `type: seerr` ou no lugar dela. A configuração está em [docs/acquisition.md](../guides/acquisition.md#seerr-as-a-radarr-and-sonarr).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `arr.enabled` | bool | `false` | Registra `/arr/*`. Enquanto estiver desligado, a rota não existe. |
| `arr.api_key` | string | gerada | A única barreira nos endpoints, como ocorre com `sabnzbd` e `qbittorrent`. Se ficar vazia, o zurg gera uma chave e a guarda em `data/arr-apikey`. A chave em si nunca é registrada no log. |
| `arr.on_delete` | string | `unwatch` | O que acontece quando a mídia é removida no Seerr. `unwatch` faz o zurg parar de adquirir o título e mantém o que ele já colocou no lugar. Nenhum outro valor é aceito por enquanto. |
| `arr.import_from_seerr` | object | nenhum | `url` e `api_key` de um Seerr cujos pedidos aprovados e ainda abertos são colocados na fila uma única vez, na primeira inicialização. Sem `dmm_api_key`, também são consultados nesse Seerr os ids TMDB e os episódios das séries enquanto a opção estiver definida. |

```yaml
arr:
  enabled: true
  api_key: ""
  on_delete: unwatch
```

### O addon `stremio` {#the-stremio-addon}

zurg pode ser um addon do Stremio que pesquisa seus próprios indexadores Newznab e reproduz pelo backend Usenet. Ele precisa de uma conta NZB, `nzb` ou [`torbox_nzb`](../providers/torbox-nzb.md), e de pelo menos um indexador. Com `torbox_nzb`, uma release que a TorBox já tem em cache começa a tocar dentro da espera do addon, desde que nenhuma outra postagem NZB esteja aguardando; uma release sem cache precisa terminar de baixar na TorBox primeiro, o que normalmente leva mais tempo do que o player espera. Com `cached_only: true`, essa release é recusada. Ele fica desligado até ser solicitado. A configuração e o que acontece em cada reprodução estão em [stremio.md](../guides/stremio.md).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `stremio.enabled` | bool | `false` | Registra as rotas do addon em `/stremio/`. Enquanto estiver desligado, elas respondem 404. |
| `stremio.token` | string | gerado | O segmento do caminho que protege todas as rotas do addon. Ele é toda a autorização. Se ficar vazio, o zurg gera um e o guarda em `data/stremio-token`. |
| `stremio.indexers` | list | `[]` | Endpoints Newznab onde buscar. Cada um recebe `name`, `url`, `api_key` e um `api_path` opcional. Uma entrada com `type: torznab` é ignorada, porque o addon reproduz apenas Usenet. |
| `stremio.max_results` | int | `10` | Quantas releases cada resolução mantém depois do ranqueamento. O limite é por resolução. Cada faixa mantém uma variedade, da maior release à menor. `0` usa o padrão. |
| `stremio.search_limit` | int | `100` | Quantas releases cada indexador é consultado por busca. Todos os outros limites escolhem entre o que foi pedido aqui, então ele é o teto da resposta inteira. `0` usa o padrão. |
| `stremio.max_size_gb` | int | `0` | Descarta releases maiores que este valor antes do ranqueamento, para players que não aguentam um remux. `0`, o padrão, não descarta nenhuma. Releases sem tamanho informado são mantidas. |
| `stremio.cache_hours` | int | `24` | Por quanto tempo uma resposta completa, com cinco ou mais resultados, é servida de `data/stremio-cache` antes de os indexadores serem consultados de novo. Respostas mais curtas ficam guardadas por menos tempo. Uma resposta vazia nunca é guardada. `0` usa o padrão. |

### `mcp`, o endpoint para agentes de IA {#mcp-the-endpoint-for-ai-agents}

O zurg pode responder a um agente de IA pelo Model Context Protocol em `/mcp`: ler a biblioteca, descobrir por que uma versão não toca e repará-la. Ele fica desativado até ser solicitado e fica atrás de `username` e `password`. O bloco é lido na inicialização. Para conectar um cliente, os conjuntos de ferramentas e o que precisa de confirmação estão em [mcp.md](mcp.md).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `mcp.enabled` | bool | `false` | Serve `/mcp`. Enquanto estiver desligado, responde 404. |
| `mcp.toolsets` | list | `[library, releases, repair]` | Os [grupos de ferramentas](mcp.md#toolsets) oferecidos. `all` inclui todos os grupos, e um nome prefixado com `-` deixa um deles de fora, como em `[all, -config, -system]`. Um nome desconhecido é ignorado com um aviso na inicialização. |
| `mcp.read_only` | bool | `false` | Oculta toda ferramenta que altere alguma coisa, independentemente do que `toolsets` disser. |
| `mcp.allow_unauthenticated` | bool | `false` | Serve `/mcp` sem nenhum `username` definido. Sem isso, o zurg recusa, porque essas ferramentas apagam releases e qualquer um que alcance a porta poderia chamá-las. |
| `mcp.allow_lifecycle` | bool | `false` | Oferece as ferramentas que param o zurg, controlam o serviço dele ou reiniciam o mount. |
| `mcp.page_limit` | int | `50` | Quantos itens uma listagem retorna quando quem chama não informa um limite. O teto é 500. |
| `mcp.max_result_kb` | int | `256` | O tamanho máximo de um único resultado. Uma página maior é cortada e isso é informado. |
| `mcp.session_timeout_mins` | int | `30` | Fecha uma sessão ociosa por este tempo. Um número negativo mantém a sessão até o zurg parar. |

```yaml
mcp:
  enabled: true
```

### Análise de mídia {#media-analysis}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `auto_analyze_new_torrents` | bool | `false` | Quando true, o zurg executa o ffprobe automaticamente em cada torrent recém-adicionado para extrair metadados de mídia (resolução, codecs, duração, faixas de áudio/legendas). Esses metadados alimentam os filtros de diretório baseados em tags, como `zurg_4k`, `zurg_aud_eng` e as faixas de duração. Desative se você não usa filtros baseados em tags ou se quer reduzir o uso de CPU nas novas adições. Sempre ativo enquanto `rex_url` estiver definido. |
| `ffprobe_binary` | string | `"ffprobe"` | Caminho para o executável do ffprobe. Só é necessário se o ffprobe não estiver no PATH do seu sistema. Usado para a análise de mídia. |
| `analysis_workers` | int | `1` | Quantos releases uma passagem de análise de todos analisa ao mesmo tempo: o Analyze & Tag Library do painel e, com `rex_url` definido, as passagens que analisam o que ainda não foi analisado. Cada worker mantém na memória o probe de um release e, no Usenet, uma leitura do servidor de notícias, então mais workers terminam uma biblioteca grande mais rápido, mas usam mais memória e conexões. Zero ou menos é o padrão. Com `dmm_api_key` definido, uma passagem também pede ao DMM os probes armazenados, no máximo um release a cada 3 segundos, independentemente deste valor. |

```yaml
auto_analyze_new_torrents: true
ffprobe_binary: "ffprobe"
```

## 4. Saúde e reparos (automação) {#4-health--repairs-automation}

A seção "configure e esqueça". Controla como o zurg mantém sua biblioteca saudável, detectando e corrigindo torrents quebrados automaticamente.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `enable_repair` | bool | `true` | Ativa o reparo automático de torrents. Se não estiver definido, fica ativado. Quando um torrent fica indisponível (por exemplo, removido do cache do RD), o zurg tenta encontrar e adicionar um substituto. No AllDebrid, ele também reinicia um magnet que falhou por um motivo que uma segunda tentativa pode resolver, como não ter peers ou um erro de tracker, em vez de deixá-lo com falha. **Importante:** apenas uma instância do zurg deve ter o reparo ativado para evitar conflitos. Com esta opção e `delete_error_torrents` desativadas, o zurg deixa os torrents com falha exatamente como estão na conta e apenas registra no log. |
| `repair_every_mins` | int | `60` | Com que frequência (em minutos) o zurg procura torrents quebrados que precisam de reparo. Valores menores detectam problemas mais rápido, mas aumentam o uso da API. |
| `repair_timeout_mins` | int | `30` | Tempo máximo (em minutos) para aguardar a conclusão de uma operação de reparo. Se o reparo demorar mais que isso, o torrent é marcado como quebrado e ignorado até o próximo ciclo de reparo. |
| `stalled_download_mins` | int | `10` | Mínimo de minutos antes que um torrent em download seja considerado travado. O limite real é `max(GB_downloaded, stalled_download_mins)`, então downloads grandes ganham mais tempo automaticamente. Aumente este valor para torrents lentos ou com poucos seeds (por exemplo, trackers públicos) que precisam de mais tempo para concluir. |
| `restrict_repair_to_cached` | bool | `false` | Quando true, o zurg usa apenas torrents já em cache no Real-Debrid para os reparos. Isso significa reparos mais rápidos (sem esperar downloads), mas pode falhar se não houver uma alternativa em cache. Quando false, o zurg pode adicionar torrents não cacheados que precisam de tempo para baixar. |
| `only_full_torrent_repair` | bool | `false` | Quando true, o reparo reinsere o torrent inteiro com a seleção de arquivos original ou desiste. Se essa primeira etapa falhar, o torrent é marcado como quebrado imediatamente, pulando as estratégias de arquivo compactado e de arquivo por arquivo que viriam em seguida. |
| `check_for_changes_every_secs` | int | `15` | Com que frequência (em segundos) o zurg consulta o Real-Debrid para detectar mudanças na biblioteca (novos torrents, torrents removidos, mudanças de status). Valores menores significam atualizações mais rápidas no seu servidor de mídia, mas mais chamadas à API. |
| `library_resync_every_mins` | int | `10` | Com que frequência a verificação de mudanças é reconstruída a partir de uma listagem completa, em vez de uma sondagem leve. É uma rede de segurança que captura divergências que uma sondagem pode deixar passar. Não é a frequência com que o zurg consulta. O Real-Debrid segue um caminho próprio e ignora esta opção. |
| `library_detail` | string | `resident` | `resident` mantém os detalhes dos arquivos na memória. `lazy` libera os detalhes ociosos. `auto` libera os detalhes ociosos apenas sob pressão de memória sustentada. Todos os provedores compartilham esta política em nível de instância. Requer reinício. Veja [Detalhe da biblioteca](#library-detail). |
| `library_detail_idle_secs` | int | `300` | Tempo mínimo sem leitura de detalhes antes que `lazy` ou `auto` possam liberar uma tabela. A varredura roda a cada 30 segundos. Ignorado por `resident`; valores zero ou inválidos usam 300. Requer reinício. |
| `downloads_every_mins` | int | `720` | Com que frequência (em minutos) o zurg busca novamente seus downloads do RD (links desbloqueados, links de file locker) e os monta. São downloads que não são torrents, vindos do RD. |
| `delete_error_torrents` | bool | `false` | Quando true, apaga automaticamente do RD os torrents que estão em estado de erro (por exemplo, torrents mortos que não podem ser baixados). Mantém sua biblioteca do RD limpa, mas significa que o torrent é removido permanentemente. No AllDebrid, um magnet com falha que uma segunda tentativa pode resolver é reiniciado em vez de apagado, mesmo com o reparo desativado, e só é apagado se esse reinício não ajudar. Um torrent do Real-Debrid em erro que ainda tenha um link para cada arquivo selecionado é mantido e adicionado à biblioteca quando o link for reproduzido, e apagado somente se isso não acontecer. |
| `on_library_update` | string | `""` | Um comando de shell executado sempre que o zurg detecta mudanças na biblioteca. Cada caminho de diretório alterado é passado como argumento. É comumente usado para disparar varreduras de biblioteca no Plex/Jellyfin em pastas específicas, para atualizações mais rápidas. Ele roda em `/bin/sh` (os caminhos são `"$@"`) e, no Windows, no PowerShell (os caminhos são `$args`, veja [Windows](../setup/windows.md#running-a-script-when-the-library-changes)). |

```yaml
enable_repair: true
repair_every_mins: 60
repair_timeout_mins: 30
stalled_download_mins: 10
restrict_repair_to_cached: false
only_full_torrent_repair: false
check_for_changes_every_secs: 15
library_detail: resident
library_detail_idle_secs: 300
downloads_every_mins: 720
delete_error_torrents: false
on_library_update: |
  for arg in "$@"
  do
      echo "detected update on: $arg"
  done
```

### Reparando entre contas {#repairing-across-accounts}

Toda outra estratégia de reparo adiciona o release de novo à conta de onde ele veio, que é o formato certo enquanto essa conta ainda consegue entregar o conteúdo. Para um caso, ele é o formato errado.

Os serviços mantêm caches independentes. Um release que o Real-Debrid purgou, ou que ele recusa só pelo nome do arquivo, pode estar em cache no AllDebrid agora mesmo, com o mesmo info hash. O release não tem nada de errado. Quem está errada é a conta.

Então, quando um release foi dado como perdido por todas as contas que o têm, o zurg o oferece às contas configuradas que não o têm, na ordem em que aparecem no seu bloco `providers`. A primeira que já o tiver em cache fica com ele, o zurg lista essa conta, e o release ganha uma segunda cópia do jeito que qualquer release com várias contas ganha: com os próprios file ids, os próprios links e failover de leitura entre as duas. O veredito da entrada se limpa sozinho assim que existir uma cópia que pode ser reparada.

Não existe configuração para isso. Adicionar uma segunda conta já é a decisão, e o zurg já a lista, serve conteúdo dela e faz failover de leitura para ela. Pedir a ela um release que a primeira conta não consegue produzir é o mesmo arranjo. Isso segue `enable_repair`, como qualquer outro reparo.

O botão de reparo de um release também faz isso, e na ordem certa: ele primeiro tenta de novo na conta que tem o release, exatamente como sempre fez, e só oferece o release para as outras se essa tentativa falhar. É o único caminho que funciona com a varredura de reparo totalmente desligada.

O que impede que isso vire um loop de adições é o formato da oferta, não um interruptor:

- **Uma conta só recebe conteúdo que ela já tem.** A oferta é uma adição que é retirada e apagada de novo, a menos que a conta a complete em quinze segundos. Uma conta que teria que buscar o release no swarm é deixada exatamente como estava, sem gastar nenhuma cota de transferência. Isso é um reparo, nunca um novo download. `restrict_repair_to_cached` não controla isso e nunca é lido aqui: essa chave diz respeito a uma conta reparar a própria cópia, e este caminho só aceita cache, qualquer que seja o valor dela.
- **Só um release que nada consegue servir.** Um release que funciona nunca é copiado para outro lugar, e nem um que o reparo ainda não desistiu.
- **Uma conta que diz não é perguntada cada vez menos.** A espera depois de uma negativa começa em um dia e dobra a cada nova negativa, até cerca de quinze dias. Um release que só está fora de cache nesta semana é encontrado de novo em poucos dias; um que sumiu de vez vira uma pergunta a cada quinze dias. Sem esse decaimento, o modo sempre ligado significaria uma adição diária para cada release morto em cada conta, para sempre.
- **No máximo dez releases por varredura**, então a primeira varredura depois de adicionar uma segunda conta trabalha numa fila acumulada ao longo de horas, não em uma rajada só.

Uma conta que já tem uma cópia do release nunca recebe uma segunda instância dele, por pior que esteja a cópia que ela tem: as estratégias de reparo cuidam dessa conta, e no Real-Debrid uma adição duplicada nunca baixa nada. Releases cuja chave não é um info hash de bittorrent, que é como o backend Usenet identifica os seus, nunca são oferecidos a ninguém.

Este é o único lugar em que o zurg adiciona conteúdo a uma conta cujo conteúdo expira sem que ninguém peça. O reparo não readiciona um release a uma conta dessas por timer, porque buscar de novo um conteúdo que o serviço removeu de propósito é o padrão que esses serviços chamam de abuso. Uma oferta em cache não é isso: nada é buscado, nenhuma cota é gasta, e o conteúdo reivindicado já está no cache do serviço porque outra pessoa o colocou lá.

### Detalhe da biblioteca {#library-detail}

**`library_detail: resident` continua sendo o padrão.** Escolha um modo e o tempo de inatividade
na página de configuração do dashboard ou no `config.yml`. As duas configurações passam a valer depois de reiniciar o zurg; salvá-las não troca parcialmente uma biblioteca em execução. A política se aplica a todos os provedores da instância.

| Modo | Comportamento | Compromisso |
|---|---|---|
| `resident` | Mantém na memória os detalhes de arquivo de todos os releases. | Acesso previsível, sem recarregar detalhes; maior uso de memória. |
| `lazy` | Libera os detalhes depois de `library_detail_idle_secs` sem uso. | Reduz o uso de memória em repouso, mesmo quando há bastante RAM; acessar detalhes "frios" custa um recarregamento. |
| `auto` | Mantém os detalhes enquanto há memória disponível e libera as tabelas mais antigas e ociosas quando a pressão é constante. | Reage às condições de execução; adiciona monitoramento de pressão e uma latência de recarregamento menos previsível. |

Nomes, tamanhos, renomeações e visibilidade continuam disponíveis para as listagens em todos os modos. Abrir ou reparar um arquivo reconstrói os detalhes liberados sob demanda. O `auto` não recarrega a biblioteca de forma antecipada quando a pressão termina: os detalhes voltam conforme são usados e permanecem residentes até que a pressão e a janela de inatividade permitam liberá-los de novo.

#### Detecção automática de pressão {#automatic-pressure-detection}

O `auto` faz uma amostragem a cada 30 segundos. Duas leituras com pelo menos 30 segundos de diferença, iguais ou acima de **90%** de um orçamento medido, iniciam a remoção, em lotes de no máximo **128 tabelas ociosas** por varredura. A remoção continua até o uso chegar a **80%** ou menos e, depois, pausa por pelo menos um minuto antes de considerar um novo episódio. Picos rápidos não iniciam a remoção. A janela de ociosidade configurada sempre vale.

A leitura mais restritiva disponível é que define a decisão:

- **Memória do host:** total menos memória disponível, incluindo a estimativa do sistema operacional para caches recuperáveis. Um cache de sistema de arquivos cheio, por si só, não é falta de RAM.
- **Contêineres Linux e limites de serviço:** cgroup v2 `memory.max` e `memory.high`, ou v1 `memory.limit_in_bytes`, somando o uso de cada ancestral visível. Cache de arquivos frio é descontado. Os limites do contêiner são relidos em tempo de execução; namespaces de cgroup privados podem esconder limites acima da raiz visível.
- **Um orçamento de runtime explícito:** um `memory_limit_mb` positivo, em MiB, é comparado com a memória gerenciada pelo Go. `GOMEMLIMIT`, quando definido, tem prioridade; `GOMEMLIMIT=off` desativa este sinal específico. A pressão do host e do contêiner continua valendo. O teto automático do Go derivado dos caches de Usenet é ignorado, porque ele sobe junto com o heap ativo e não mede a RAM disponível.

Não é preciso nenhum orçamento adicional para ativar o `auto`:

```yaml
library_detail: auto
library_detail_idle_secs: 300
# Optional explicit Go runtime budget, also used by the collector:
# memory_limit_mb: 1024
```

Sem uma medição utilizável, a remoção automática fica pausada. Isso é uma otimização de memória gradual, **não um limite rígido de memória**: arquivos ativos, alterações não salvas, snapshots de recuperação e outros caches podem dominar a memória, e picos repentinos de alocação podem ser mais rápidos que a varredura. O `memory_limit_mb` continua sendo um limite suave para o coletor; definir um valor abaixo dos dados ativos pode causar coleta de lixo excessiva.

#### Integridade dos dados e custo {#data-integrity-and-cost}

A remoção mantém um **snapshot de recuperação compactado** além do dump existente em `data/*.zurgtorrent`. Ao recarregar do disco, os dados precisam bater com esse snapshot. Se o dump estiver ausente, danificado ou substituído, o zurg restaura o snapshot e mantém o release residente, depois tenta salvar de novo os dados recuperados. `auto` também tenta de novo as tabelas sujas ociosas quando a pressão acaba, com uma passagem de salvamento separada e limitada. Gravações em arquivos e mudanças de estado restauram a posse imediatamente, inclusive gravações feitas por meio de um ponteiro mantido por um stream durante a remoção. Salvamentos que falham deixam as mudanças residentes e sujas. Gravações sobrepostas não são confirmadas por um salvamento mais antigo. Um salvamento bem-sucedido ainda é necessário para que as mudanças sobrevivam à saída do processo.

Medido em um Apple Silicon Mac com Go 1.26.4, usando 500 releases por formato nos caminhos de conversão e persistência, incluindo o snapshot de recuperação:

| Formato | Bytes resident/entrada | Bytes lazy/entrada | Redução | Reconstrução média |
|---|---:|---:|---:|---:|
| Filme no Real-Debrid, 3 arquivos | 3,662 | 2,845 | 22% | 88 µs |
| Pacote de temporada no Real-Debrid, 24 arquivos | 15,670 | 7,366 | 53% | 371 µs |
| TorBox, 2 arquivos | 3,019 | 2,680 | 11% | 56 µs |
| AllDebrid, 1 arquivo | 2,580 | 2,516 | 2% | 55 µs |
| Conjunto RAR, 7 volumes | 5,343 | 3,303 | 38% | 109 µs |

Estes são valores de heap retido por release, não o RSS do processo inteiro. As reconstruções leem arquivos locais gravados recentemente. Armazenamento frio ou remoto pode demorar mais. Escolha `lazy` para uma recuperação ociosa consistente, ou `auto` para recuperar memória só sob pressão. Mantenha `resident` quando o acesso previsível importar mais que a RAM. Releases pequenos economizam pouco, e o snapshot de recuperação gasta memória de propósito para proteger os dados. Essas medições descrevem entradas removidas tanto em `lazy` quanto em `auto`. O modo automático pode manter mais entradas em um dado momento.

## 5. Rede e Conectividade (Técnico) {#5-network--connectivity-technical}

Configurações de infraestrutura que controlam como o zurg faz o bind, autentica e se conecta à rede.

### Vinculação do Servidor {#server-binding}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `host` | string | `"[::]"` | A interface de rede à qual vincular. `[::]` escuta em todas as interfaces (IPv4 e IPv6). Use `0.0.0.0` para só IPv4, ou um IP específico para restringir o acesso a uma única interface. |
| `port` | string | `"9999"` | A porta em que o zurg escuta. A variável de ambiente `PORT`, quando definida, substitui esse valor, o que é útil em implantações em contêineres. |

```yaml
host: "[::]"
port: 9999
```

### Conexões quentes {#warm-connections}

Abrir uma conexão com um serviço debrid é caro, e usá-la sai quase de graça. Medido de um host ativo em 2026-08-29, uma conexão nova com um host de download do Real-Debrid custa uma ida e volta de TCP e depois 68–85 ms de handshake TLS antes que um único byte do arquivo tenha sido pedido. E o transporte HTTP do zurg não abre nada até que uma leitura precise dela, descartando uma conexão não usada depois de 90 segundos. Em qualquer biblioteca que não esteja movimentada, a leitura que vem depois de um período parado paga esse custo no caminho do próprio espectador.

Um piso aquecido tira isso desse caminho: cada conta mantém um número definido de conexões já discadas e com handshake feito antes da demanda, então o transporte tem uma conexão pronta quando uma leitura chega.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `warm_connections` | int | *(não definido)* | O piso para cada conta que não define um valor próprio. Sem definir, cada backend usa seu padrão: 1 por host para uma conta debrid, 4 por conta para uma conta de notícias. `-1` desativa o aquecimento em todos os lugares. O `warm_connections` de uma conta sempre prevalece, inclusive sobre um `-1` global. |

```yaml
warm_connections: 2        # every account keeps 2, unless it says otherwise

providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN
    warm_connections: 4    # this one keeps 4 to each host it uses
  - type: torbox
    token: YOUR_TORBOX_API_KEY
    warm_connections: -1   # and this one keeps none
```

**O quanto isso ajuda depende do host, e para os serviços debrid é menos do que parece.** Uma conexão que não enviou nada é a primeira que esses serviços encerram, e fazem isso rapidamente. Cronometrado em um host ativo em 2026-08-29, mantendo uma conexão silenciosa aberta e esperando ser desconectada:

| Host | Conexão silenciosa | Depois de atender uma requisição |
|---|---|---|
| um host de download do Real-Debrid | fechada após 30s | fechada imediatamente |
| `api.alldebrid.com` | fechada após 15s | ainda aberta aos 4 min |
| `api.torbox.app` | fechada após 15s | ainda aberta aos 4 min |
| `api.real-debrid.com` | fechada após 4s | fechada após 5s |

Ou seja, um piso só vale a pena para um host de download e pouco mais que isso, e a API do Real-Debrid não pode ser aquecida de forma alguma: nenhum piso consegue superar uma desconexão em quatro segundos sem gerar tráfego artificial para manter a conexão viva, algo que o zurg não faz. Em vez de presumir, **o piso mede**: ele encerra as próprias conexões aos 15 segundos e verifica se cada uma ainda estava viva nesse momento. Um host que continue fechando as conexões antes que uma leitura possa usá-las é descartado, e suas leituras voltam a discar como sempre. Nada precisa ser configurado para isso, e um piso sem uso em uma biblioteca parada não é confundido com esse caso.

Mais duas coisas que vale saber antes de aumentar o valor:

- **O piso de uma conta debrid é por host, o de uma conta de notícias é por conta.** Uma conta debrid é acessada por vários hosts: um nome de host de API e um host de entrega por link, e quais são só se sabe depois que um link é gerado. Por isso, os hosts mantidos aquecidos são os que a conta realmente tem usado. No máximo 16 são mantidos ao mesmo tempo, e um host sem uso por 10 minutos é descartado. Uma conta de notícias usa um único host, indicado na configuração, e mantém sua sessão enquanto o plano permitir, por isso o piso dela é o que costuma compensar de forma confiável. Veja [Usenet](../guides/usenet.md).
- **Conexões aquecidas são conexões reais e contam para o limite por host que o provedor controla:** 32 no Real-Debrid e no AllDebrid, 20 no TorBox. Por isso o piso debrid é limitado a 4: um piso desse tamanho preserva praticamente o limite, enquanto um piso grande gastaria esse limite com sockets que não transportam nada.

Para contas debrid, o piso fica desativado quando `proxy` está definido, pois um proxy HTTP ou SOCKS faz o zurg discar para o proxy e não para o host, e não há nada do outro lado que valha a pena manter aberto.

### Autenticação e Proxy {#authentication--proxy}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `username` | string | `""` | Nome de usuário para a autenticação HTTP basic. Com ele definido, o painel, o WebDAV e a API própria do zurg exigem ele e `password`. As rotas do SABnzbd, qBittorrent, `/arr`, Stremio, `/strm/` e de compartilhamento de NZB continuam fora dela, com uma chave ou token próprio, e `version.txt` e `/ready` ficam abertos para verificações de saúde. Deixe vazio para desativar a autenticação. |
| `password` | string | `""` | Senha para a autenticação HTTP basic. Deve ser definida junto com `username`. |
| `frame_ancestors` | list | `[]` | Endereços cujas páginas podem exibir o zurg em um frame, para um painel como Homarr ou Organizr. O zurg já permite o próprio host em qualquer porta e os outros hosts do seu domínio, então com o zurg em `zurg.example.com` ou `192.168.1.20:9999`, um painel em `home.example.com` ou `192.168.1.20:7575` não precisa de nada aqui. Adicione um para outro endereço, ou para outro nome sem domínio público (`nas.lan` não cobre `home.lan`), como `https://home.example.org` ou `http://home.lan:7575`. Os navegadores não conhecem nenhuma forma dessa regra para um endereço IPv6: quando o painel estiver em um, como `http://[fd00::1]:7575`, acesse o painel e o zurg por um nome de host. O valor `*` permite qualquer site, o que possibilita que uma página hostil esconda o zurg por trás dos próprios botões. Se o zurg estiver atrás de um reverse proxy que não repassa nem `Host` nem `X-Forwarded-Host`, o zurg não saberá o próprio endereço, então adicione o endereço do painel aqui mesmo que esteja no mesmo domínio. Requer reinicialização. |
| `proxy` | string | `""` | Direciona as requisições do zurg aos seus serviços debrid por meio de um proxy. As conexões com o servidor de notícias, a watchlist do Plex e a verificação de atualização continuam diretas. Suporta os protocolos `http://`, `https://` e `socks5://`. Com qualquer outro valor o zurg não inicia. É útil se o seu provedor de internet bloquear ou limitar o tráfego do Real-Debrid. Exemplo: `socks5://user:pass@host:port`. A variável de ambiente `PROXY` é usada quando esta chave está vazia. |

```yaml
username: ""
password: ""
proxy: "http://[username:password@]host:port"
```

### Configurações do Rclone {#rclone-settings}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `rclone_enabled` | bool | `false` | Quando true, o zurg gerencia um mount do rclone automaticamente. Isso elimina a necessidade de executar o rclone separadamente — o zurg inicia, monitora e reinicia o processo do rclone conforme necessário. O mount usa `mount_path` como ponto de montagem. |
| `rclone_binary` | string | `"rclone"` | Caminho do executável do rclone. Só é necessário se o rclone não estiver no PATH do sistema. |
| `rclone_extra_args` | list | `[]` | Flags adicionais de linha de comando passadas ao comando de mount do rclone. Use isso para substituir os padrões de VFS otimizados para benchmark do zurg (veja a tabela abaixo). Cada entrada é uma única string de flag. As configurações de RC e as flags de backend `--union-*`/`--webdav-*` são recusadas: o zurg as constrói sozinho, e uma flag sobrescreveria o que ele monta (`union_writable` deixaria de descrever o mount). Também são recusadas `--metadata-mapper` e toda flag que termina em `-command`, porque cada uma faz o rclone executar um programa; para uma config criptografada do rclone, defina `RCLONE_CONFIG_PASS` no ambiente do zurg em vez de usar `--password-command`. |
| `mount_read_only` | bool | `false` | Quando true, o mount é iniciado com `--read-only` do rclone, para que o kernel recuse uma escrita antes que ela chegue ao zurg. Nada mais bloqueia um DELETE no mount, então essa é a única forma de recusar um — embora não cubra clientes que falam diretamente com o endpoint WebDAV — e também impede que uma escrita indevida caia no upstream local da union do mount. Substitua por flag com `rclone_extra_args: ["--read-only=false"]`. |
| `rclone_cache_reclaim` | bool | `true` | Se o zurg apaga as árvores de cache do VFS deixadas por uma configuração de mount anterior. O rclone nomeia seu cache a partir do remote, e esse nome é um hash dos upstreams da union, que carregam o caminho absoluto de `data/local` — então mover o diretório do zurg ou alternar `union_writable` renomeia o cache e deixa a árvore antiga onde nenhum limite a contabiliza e nenhuma limpeza a visita. No início do mount, o zurg pergunta ao rclone em execução qual árvore está ativa e remove as demais, registrando o que liberou; ele só age se a árvore ativa estiver onde o rclone indica, e pula a varredura por completo quando `rclone_extra_args` define `--cache-dir`. Com `rclone_enabled: false`, ele apaga `data/rclone-cache` no início, já que nenhum mount o usa. Defina como `false` para manter todas as árvores abandonadas. Veja [Disco usado pelo mount](#disk-the-mount-uses). |
| `union_writable` | string | `"local"` | Qual lado da union do mount embutido recebe um arquivo criado. `local`, o padrão, grava diretamente no upstream local (`data/local`) sem que o zurg o veja. `server` coloca o upstream WebDAV primeiro, para que a criação chegue ao zurg: é recusada fora de `__magic__`, gravada em `data/local/__magic__` dentro dele, e limitada em tamanho, a menos que seja um arquivo de vídeo ou áudio. Uma escrita recusada nunca chega ao disco — o cache do VFS do rclone aceita e tenta o upload novamente com backoff, então ela fica limitada pelo teto do cache e visível em `logs/rclone.log`, onde a ordem local teria gravado bytes sem limite em `data/local`. Mudar para `server` altera apenas o destino das *novas* criações e nada mais: o que a ordem local já gravou em `data/local` permanece até você apagar. A linha que o zurg registra na inicialização informa o modo ativo (`new files go to zurg over WebDAV (union_writable: server)`), então é isso que você deve conferir, e não a presença do caminho `data/local`, que faz parte da union em qualquer ordem. |

```yaml
rclone_enabled: false
rclone_binary: "rclone"
rclone_extra_args: []
mount_read_only: false
rclone_cache_reclaim: true
union_writable: "local"
```

#### Padrões Otimizados por Benchmark {#benchmark-optimized-defaults}

Zurg usa configurações de VFS do rclone testadas em benchmark e otimizadas para desempenho de streaming:

| Configuração | Padrão | Por quê |
|--------------|--------|---------|
| `--buffer-size` | 256M | Buffer grande para streaming suave |
| `--vfs-read-chunk-size` | 32M | Quanto tempo uma leitura nova leva para ganhar velocidade. O primeiro chunk é baixado nesse tamanho e dobra a partir daí; com 4M, uma leitura a partir de um offset frio passava a maior parte do tempo abaixo da velocidade da linha. É um tamanho de requisição, não uma transferência forçada: o rclone continua parando de baixar quando o leitor para. |
| `--vfs-read-chunk-size-limit` | 512M | Onde a duplicação acima para. O chunking já vem ativado por padrão, então isso é um teto que a rampa alcança, não algo que uma substituição liga. |
| `--vfs-read-ahead` | 128M | Equilíbrio entre eficiência de buffer e de banda |
| `--max-read-ahead` | 1M | O buffer pequeno do kernel FUSE reduz leituras pequenas. Não é passado no Windows. |
| `--vfs-read-wait` | 5ms | Crítico: valores maiores causam lentidão severa |
| `--vfs-cache-mode` | full | Cache completo para o melhor desempenho. Nem sempre é a troca certa para um player lendo o mount por um compartilhamento; veja [Quando o cache custa mais do que rende](#when-the-cache-costs-more-than-it-buys). |
| `--vfs-cache-max-size` | 20G | Limite rígido do cache VFS em disco. Não é uma chave de configuração; substitua com `rclone_extra_args`. |
| `--vfs-cache-min-free-space` | 30G, no rclone 1.64+ | Para de criar cache antes que o disco do cache encha. O rclone mais antigo não tem essa flag e se recusa a iniciar com uma flag desconhecida, então o zurg a deixa de fora abaixo da 1.64 e informa isso no log. |
| `--vfs-cache-max-age` | 72h | Por quanto tempo um arquivo em cache que não foi tocado é mantido. "Não tocado" é o termo que importa, e um servidor de mídia raramente deixa algo sem tocar; veja [Disco usado pelo mount](#disk-the-mount-uses). |
| `--vfs-cache-poll-interval` | 1m | Atualizações de cache responsivas |
| `--vfs-fast-fingerprint` | ativado, no rclone 1.59+ | Identifica arquivos sem calcular hash. Fica desligado abaixo da 1.59, com uma linha no log, pelo mesmo motivo. |
| `--dir-cache-time` | 12h | Listagens são mantidas por horas; o zurg esquece as entradas afetadas pela API RC quando a biblioteca muda, para que as varreduras do servidor de mídia continuem rápidas |
| `--attr-timeout` | 60s | Arquivos da biblioteca são imutáveis, e as mudanças de estado esquecem explicitamente as entradas afetadas. Limitado para que um tamanho desatualizado não sobreviva a uma varredura. |
| `--poll-interval` | 0 | A verificação de mudanças é função do zurg, não do rclone |
| `--timeout` | 5m | Timeout de IO por inatividade |
| `--no-modtime` / `--no-checksum` | ativado | Nenhum dos dois faz sentido para uma biblioteca debrid, e pedi-los custa requisições |
| `--async-read` | padrão do rclone (ativado), não passado | O zurg não coloca esta flag na linha de comando, e o rclone a define como verdadeira por padrão, então o mount lê de forma assíncrona, e todos os números desta página foram medidos assim. Um campo de ajuste já afirmou que desativava isso; tudo o que ele fazia era acrescentar a flag pura, que define o padrão que ela já tinha. Para realmente desligar: `rclone_extra_args: ["--async-read=false"]`. |
| `--low-level-retries` | 3 | O downloader do VFS do rclone já reinicia uma leitura com falha dez vezes por abertura, e cada reinício é repetido pelo pacer do backend este número de vezes. No padrão do rclone, que é 10, isso dá 100 requisições para uma única abertura de um arquivo que o zurg responde com 503 de propósito. |
| `--retries` | 1 | Orçamento do comando inteiro; para um mount que nunca encerra, só multiplica uma falha de inicialização |
| `--vfs-handle-caching` | 0, no rclone 1.74+ | O rclone 1.74 passou a manter os downloaders de um arquivo vivos por cinco segundos após o último fechamento, então tocar num arquivo custa cinco segundos do que o link consegue transportar, e não do que foi lido: medido contra um servidor de 50 MB/s, uma leitura de 1 MiB puxou 245-250 MiB em vez de 3-6 MiB, e uma varredura de vinte arquivos foi de 80 MiB para 4,2 GiB. O período de carência existe para `serve nfs`, que o zurg nunca executa. O rclone mais antigo não tem essa flag e se recusa a iniciar com uma flag desconhecida, então o zurg pergunta a versão do binário antes e não passa nada abaixo da 1.74. |
| `--log-file-max-size`, `--log-file-max-backups` | 10M e 20, no rclone 1.71+ | Caso contrário, o rclone acrescenta a `logs/rclone.log` para sempre, e a rotação de logs do próprio zurg nunca toca nele: o de uma instalação chegou a 8,6 GB. O rclone o rotaciona em arquivos `rclone-<time>.log`, mantendo 20 (arredondando o tamanho para cima, para MiB inteiros). O rclone mais antigo não tem essa flag, então o zurg pergunta a versão do binário e não passa nada abaixo da 1.71. Seja qual for a versão, um `rclone.log` acima de 10 MiB é reduzido aos seus últimos 1 MiB antes de o rclone iniciar, o que esvazia um log que cresceu antes da rotação ou sob um rclone antigo demais para rotacionar. |
| `--log-level` | NOTICE | Verbosidade do próprio rclone, sempre passada |
| `--cache-dir` | `data/rclone-cache` | Resolvido em relação ao diretório de trabalho |
| `--log-file` | `logs/rclone.log` | Resolvido em relação ao diretório de trabalho |

`--vfs-cache-max-size`, `--vfs-cache-min-free-space`, `--low-level-retries`, `--retries`, `--vfs-handle-caching`, `--log-file-max-size`, `--log-file-max-backups`, `--log-level`, `--cache-dir` e `--log-file` são constantes em `internal/rclone/manager.go`; todas as outras linhas vêm de `tuneVFSOptions` em `internal/rclone/tuning.go`, incluindo `--vfs-cache-max-age` e `--vfs-cache-poll-interval`, apesar dos nomes.

### Disco que o mount usa {#disk-the-mount-uses}

`--vfs-cache-mode full` significa que um arquivo lido pelo mount é baixado **por completo** para `data/rclone-cache` e fica guardado ali depois que a reprodução termina. Não é um buffer temporário de reprodução que esvazia quando o vídeo para. Se não for controlado, o cache cresce até `--vfs-cache-max-size`, cujo padrão é **20G**, e fica nesse tamanho.

Dois limites deveriam controlar esse crescimento, mas na prática só um deles funciona:

- `--vfs-cache-max-size` (20G) é o limite que realmente vale. Aumente-o para no máximo metade do espaço livre do disco onde fica `data/`. Ele estava em 256G até 03/11/2026, o que, num disco de sistema comum, significava encher o disco até o limite.
- `--vfs-cache-max-age` (72h) remove um arquivo que ninguém tocou há três dias. O rclone mede isso pelo seu próprio registro em `data/rclone-cache/vfsMeta/`, não pelo atime do sistema de arquivos, e **qualquer coisa que leia a biblioteca renova esse registro**. Um servidor Plex com tarefas agendadas ativadas lê todos os arquivos em cache durante a janela de manutenção noturna. Em 09/09/2026, uma instância com 362 arquivos em cache tinha o ATime daquela mesma manhã em todos eles. Nada tinha sido removido por idade em meses, e nunca seria. Não conte com a remoção por idade; planeje em torno do limite de tamanho.

Para alterar o limite, use `rclone_extra_args`:

```yaml
rclone_extra_args:
  - "--vfs-cache-max-size"
  - "100G"
  - "--vfs-cache-min-free-space"
  - "50G"
```

`--vfs-cache-min-free-space` (30G por padrão) interrompe o cache quando o disco chega a essa margem de ficar cheio. Mantenha esse valor bem acima de zero em um disco compartilhado com outros programas.

O zurg também monitora essa mesma situação. A cada minuto ele verifica quanto espaço livre existe no disco que contém o diretório `data`, e também no disco para onde `--cache-dir` aponta, caso você tenha movido o cache. Com menos de 10 GiB livres, ele registra um aviso uma vez e mostra um banner no painel até que haja espaço novamente, e `zurg doctor` informa o mesmo. Esse valor fica abaixo do limite de 30G do próprio rclone: abaixo dele, o rclone já está liberando o que pode do cache, então o que ainda está enchendo o disco é outra coisa.
Com `rclone_enabled: false` ou `serve_strm_files: true`, nenhum vídeo é gravado nesse disco, então o zurg só avisa com menos de 2 GiB, o espaço necessário para o estado da biblioteca e os caches do próprio zurg.
O banner também lista qualquer arquivo em `data/local` maior que `magic.sidecar_max_mb` que o zurg não conseguiu transformar de volta em uma colocação (veja [magic.md](../guides/magic.md#copies-an-arr-made-instead-of-moving)). O zurg nunca apaga esses arquivos sozinho; o banner tem um botão Delete para cada um e um para todos.

Para liberar o cache manualmente, pare o zurg primeiro e depois esvazie as duas árvores:

```bash
rm -rf data/rclone-cache/vfs/* data/rclone-cache/vfsMeta/*
```

Meça com `du -sh data/rclone-cache`. Entradas parcialmente baixadas são arquivos esparsos, então um tamanho que conta bytes aparentes mostra muito mais do que o disco realmente ocupa.

#### Quando o cache custa mais do que entrega {#when-the-cache-costs-more-than-it-buys}

`full` é o padrão certo para um servidor de mídia no mesmo host: ele lê um arquivo uma vez, e tudo depois disso é local. Não é automaticamente o certo para um player de hardware que lê o mount por um compartilhamento de arquivos.

Com `full`, uma leitura precisa ser gravada no disco antes de chegar ao leitor, e o que é baixado é o arquivo inteiro, e não só a parte que está sendo assistida. Coloque um compartilhamento na frente disso e um único disco fica atendendo o player enquanto o rclone ainda está gravando nele. Um player Zidoo lendo um compartilhamento do Windows travava a cada título até o cache ser desligado, e depois tocava sem problemas (relatado em 2026-08-30). O mecanismo acima é a explicação mais plausível para esse relato, e não algo medido aqui, então trate-o como a primeira coisa a tentar quando um cliente de leitura direta travar em um mount que um servidor de mídia no mesmo host reproduz sem problemas:

```yaml
rclone_extra_args:
  - "--vfs-cache-mode"
  - "off"
```

O que isso abre mão é real. Sem uma cópia local, um seek lê de novo do provedor, uma segunda reprodução baixa o arquivo de novo, e nada sobrevive a um reinício. Também muda o que o mount aceita como escrita, então deixe o padrão de lado em um host onde um \*arr importa pelo mount — veja [qbittorrent.md](../guides/sonarr-radarr-torrents.md).

#### Caches deixados para trás por uma mudança {#caches-stranded-by-a-move}

rclone nomeia o cache pelo remote que ele está armazenando em cache, e esse nome carrega um hash da configuração do remote. O remote do zurg é um union cujos upstreams incluem o caminho absoluto de `data/local`, então o nome muda quando a configuração muda:

| Upstreams do union | Árvore de cache |
|---|---|
| `/home/you/zurg/data/local :webdav:` | `vfs/zurg{QaSkn}` |
| `:webdav: /home/you/zurg/data/local` (`union_writable: server`) | `vfs/zurg{HdSp7}` |
| `/other/root/data/local :webdav:` (zurg movido) | `vfs/zurg{Psid2}` |

O rclone só contabiliza a árvore que ele está usando. Uma árvore sob um nome antigo não é contada em nenhum limite, não é visitada por nenhuma limpeza e não é apagada por nada. Assim, mover o diretório do zurg, ou um drive externo que volta com outro ponto de montagem, deixa um cache inteiro para trás. Depois de algumas mudanças desse tipo, uma instalação com limite de 256G acaba com vários terabytes ocupados.

O zurg recupera essas árvores no início da montagem: ele pergunta ao rclone em execução qual árvore está ativa, apaga as demais e registra no log quanto espaço foi liberado. Ele só faz isso se a árvore ativa estiver no disco onde o rclone diz que está, e pula a varredura por completo quando `rclone_extra_args` define `--cache-dir`, já que um diretório escolhido por você pode ser compartilhado com outro zurg. Com `rclone_enabled: false`, todo o `data/rclone-cache` não é usado, então o zurg o apaga no início seguindo as mesmas duas regras. Defina `rclone_cache_reclaim: false` para desativar isso e manter todos os caches.

Outras quatro flags são adicionadas por plataforma, todas no Linux: `--allow-non-empty` sempre, `--allow-other` apenas quando o zurg roda como root ou quando `/etc/fuse.conf` tem `user_allow_other` (caso contrário, o zurg avisa e monta para o seu próprio usuário), `--uid` e `--gid` apenas quando os ids do usuário em execução podem ser lidos. `--max-read-ahead` é passado em todas as plataformas, exceto Windows, e `--read-only` sempre que [`mount_read_only`](#rclone-settings) estiver definido.

Os valores de buffer e de espera de leitura foram determinados por benchmark em uma conexão de 600 Mbps, obtendo cerca de 533 Mbps de throughput com cache frio e cerca de 235 ms de TTFB. O tamanho do chunk de leitura foi medido novamente depois em um host de ~70 MB/s: em testes pareados e intercalados, a mediana do throughput no Real-Debrid foi de 49,1 para 56,5 MB/s ao mudar de 4M para 32M, e o efeito foi o mesmo no TorBox.

**Sobrescrever os padrões** usando `rclone_extra_args`:
```yaml
rclone_extra_args:
  - "--buffer-size=128M"        # Use less memory
  - "--vfs-read-chunk-size=2M"  # Smaller chunks
```

As flags de RC (`--rc`, `--rc-addr` e qualquer outra que comece com `rc-`) são rejeitadas: o zurg executa o remote control do próprio rclone para invalidar o cache do VFS quando a biblioteca muda.

### User Agent e Rede {#user-agent--network}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `user_agent` | string | UA do Chrome | User-Agent HTTP compartilhado para provedores, indexadores, ffprobe e integrações de saída. Em branco restaura o padrão genérico de navegador; valores personalizados explícitos são enviados como digitados. Requer reinicialização. Veja [identidade das requisições de saída](outbound-identity.md). |
| `omit_user_agent` | boolean | `false` | Suprime o User-Agent HTTP, sobrepondo `user_agent`. As requisições para a API e o CDN do GitHub e do TorBox mantêm o agente configurado/padrão, pois esses endpoints podem recusar requisições sem ele. Requer reinicialização. |
| `outbound_client_name` | string | `"Media Client"` | Nome do produto/cliente para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `outbound_client_id` | string | `"media-client"` | Identificador de cliente do Plex, incluindo o login, para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `outbound_client_version` | string | `"1.0"` | Versão do cliente para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `outbound_device_name` | string | `"Media Client"` | Nome do dispositivo para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `outbound_device_id` | string | `"media-client"` | Identificador de dispositivo do Jellyfin/Emby para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `outbound_platform` | string | `"Desktop"` | Plataforma do Plex para integrações com servidores de mídia, onde suportado. Em branco restaura o padrão. Requer reinicialização. |
| `force_ipv6` | bool | `false` | Força todos os testes de rede do zurg e a seleção de hosts a usarem IPv6. Ative isso se sua rede tiver uma conectividade IPv6 melhor com os servidores do RD (por exemplo, alguns provedores limitam o IPv4 mas não o IPv6). |
| `unrestrict_ip` | string | `""` | O endereço IP a ser enviado ao RD ao desrestringir links de download. Útil em configurações com várias redes, quando você quer que os downloads sejam gerados para um IP específico (por exemplo, o IP de saída de uma VPN) em vez do IP em que o zurg está rodando. |
| `dns_servers` | list | `[]` (DNS do sistema) | Servidores DNS personalizados para resolver os nomes de host do RD. Útil se o DNS do seu sistema for lento, instável ou bloqueado pelo seu provedor. Deixe vazio para usar o resolvedor do sistema. Deve incluir a porta (por exemplo, `1.1.1.1:53`). |
| `network_test_every_mins` | int | `1440` | Com que frequência (em minutos) o zurg roda novamente o teste de latência de rede para encontrar os servidores de download do RD mais rápidos. Não pode ser desativado — valores `<= 0` são tratados como `1440`. Os resultados são armazenados em cache em `data/network_test_results.json` e `data/network_test_timestamp`; ao reiniciar, se o cache estiver recente o suficiente, o teste de rede é pulado. |

```yaml
user_agent: "Mozilla/5.0 ..."
force_ipv6: false
unrestrict_ip: ""
network_test_every_mins: 1440
dns_servers:
  - "1.1.1.1:53"   # Cloudflare
  - "8.8.8.8:53"   # Google
```

### Compartilhamento público de NZB {#public-nzb-sharing}

Um compartilhamento NZB é uma URL que o destinatário busca, então só ajuda se ele conseguir alcançar este host, o que um zurg atrás de NAT de casa não pode garantir. Essas duas chaves roteiam essa URL por um serviço do [zrok](https://zrok.io): o zurg se conecta ao serviço de saída e serve o compartilhamento por essa conexão, então **nenhuma porta local é aberta** e nada novo responde neste host. O que o túnel carrega são apenas as duas rotas de compartilhamento protegidas por token, nunca o painel nem a biblioteca.

Com as duas vazias e nenhum ambiente habilitado em `data/zrok`, o compartilhamento fica na rede em que este host já está, sem conectar a lugar nenhum. Esse é o padrão. Atenção à segunda parte: depois que um ambiente *foi* habilitado, um `zrok_account_token` vazio não significa mais somente local, porque a habilitação é o que liga o compartilhamento, e ela fica salva. Para desligar o compartilhamento público de novo, remova `data/zrok`.

Criar, servir e revogar compartilhamentos funciona igual nos dois casos. O token do compartilhamento no caminho é a autorização tanto na URL local quanto na pública.

A URL pública sobrevive a um reinício: o compartilhamento do lado do serviço é localizado e reconectado, não criado de novo. O que ela não sobrevive é uma nova habilitação. Um novo ambiente recebe um novo compartilhamento, e as URLs entregues sob o antigo deixam de resolver. Isso acontece quando você remove `data/zrok`, e também se a identidade salva ali sumir ou ficar ilegível, já que habilitar de novo é o único jeito de voltar.

Remover `data/zrok` na mão também deixa esse ambiente, e o compartilhamento dentro dele, registrados na conta zrok. A identidade que poderia liberá-los é justamente o que você apagou, então limpe pelo console do zrok se a bagunça incomodar. Também não é um jeito de desligar o compartilhamento na hora: um zurg em execução mantém a conexão que já está servindo, então a URL antiga continua funcionando até o processo reiniciar. O zurg libera sozinho um ambiente sempre que substitui um. Ele se recusa a substituir um que não conseguiu liberar por falta de conexão com o serviço, ou um cujos arquivos encontra no disco mas não consegue ler, já que habilitar por cima abandonaria um ambiente ativo a cada reinício.

| Opção | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `zrok_account_token` | string | `""` | O token de habilitação do zrok que liga o compartilhamento público. Grátis em [myzrok.io](https://myzrok.io) para o serviço hospedado; do seu próprio controlador, se você hospeda o seu. É necessário só na **primeira habilitação**: ao habilitar, ele é resgatado uma vez e salvo, junto com a identidade do ambiente, em `data/zrok`. Todas as chamadas seguintes se autenticam com essa cópia salva, então a chave pode sair do `config.yml` depois e o compartilhamento público ainda sobe no próximo reinício. Atenção ao que isso significa para o segredo: tirar a chave do config não tira o token do host. Há dois motivos para deixá-la lá mesmo assim. Uma habilitação que *falhou* (token recusado, serviço inalcançável) não está concluída, e a nova tentativa precisa da chave. E qualquer *nova* habilitação também precisa dela, então uma instância que teve a chave removida e depois perdeu a identidade em `data/zrok` não consegue se recuperar sozinha. Um token rotacionado é lido daqui e aplicado ao ambiente salvo, com identidade e URL pública intactas. |
| `zrok_api_endpoint` | string | `""` | O serviço zrok com o qual falar, para implantações self-hosted. Vazio mantém o padrão do SDK, `https://api-v2.zrok.io` (o serviço hospedado). Lido **somente no momento da habilitação**. Quando `data/zrok` já tem um ambiente habilitado, o endpoint salvo ali prevalece, então apontar um zurg já habilitado para outro serviço significa apagar `data/zrok` e habilitar de novo. A identidade pertence ao serviço que a emitiu, então essa é a forma honesta de fazer mesmo. Ele não substitui o `zrok_account_token`: a primeira habilitação ainda precisa de um token do serviço que este campo indica. A variável de ambiente `ZROK2_API_ENDPOINT` do próprio SDK tem prioridade sobre esta chave nesse mesmo momento. |

A acessibilidade se divide em duas partes em um serviço self-hosted, e só uma delas é sua: **este zurg** alcança a API do controlador (um endereço da tailnet basta para isso), enquanto **seus destinatários** alcançam o frontend do serviço. Um serviço acessível só na sua tailnet, portanto, entrega URLs de compartilhamento que só a sua tailnet consegue abrir.

Há mais duas coisas que um serviço self-hosted precisa alinhar. A URL de compartilhamento é a que o serviço anuncia para o seu frontend, e um host puro, sem esquema, é assumido como `https`. Então um frontend que serve HTTP simples precisa de TLS na frente, ou de uma URL anunciada que traga seu próprio esquema e porta. E o compartilhamento é criado no namespace que o SDK do zrok resolve, que é `public` a não ser que a variável `ZROK2_DEFAULT_NAMESPACE` do próprio SDK diga outra coisa. O zurg não fixa nenhum dos dois, então um serviço cujo namespace tenha outro nome precisa informar isso por essa variável.

```yaml
zrok_account_token: ""   # the enable token, needed for the first enable only
zrok_api_endpoint: ""    # self-hosted only; empty = the hosted service
```

## 6. Desempenho e Ajuste (Avançado) {#6-performance--tuning-advanced}

Estas configurações raramente precisam ser alteradas, a não ser para depurar ou otimizar para as condições específicas da sua rede.

### Caches de leitura persistentes {#persistent-read-caches}

Duas caches de bytes sobrevivem a uma reinicialização. Ambas são compartilhadas por toda a instância e cada uma tem seu próprio orçamento de disco em MiB. Uma mudança só passa a valer depois de reiniciar.

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `nzb_article_disk_cache_mb` | int | `512` | Artigos Usenet decodificados mantidos em `data/bytecache/articles/`: os primeiros e últimos 8 MiB de cada arquivo que um cliente lê, o primeiro e o último artigo de cada arquivo, e os cabeçalhos e índices de arquivos compactados. São esses dados que uma varredura ou uma listagem lê de novo depois de uma reinicialização. O que a reprodução, os seeks e as cópias leem no meio do caminho fica na memória e nunca é gravado em disco. `0` desativa essa cache. |
| `archive_decoded_disk_cache_mb` | int | `512` | Blocos de arquivo descompactados mantidos em `data/bytecache/decoded/`. Um seek para trás ou uma reinicialização não decodifica a entrada desde o início de novo. O mesmo orçamento é usado de novo para `data/bytecache/decoded-tails/`, que guarda os últimos 8 MiB de uma entrada compactada depois que algo a tenha solicitado. `0` desativa as duas. |

Quando um orçamento enche, os registros mais antigos que não foram usados são removidos primeiro. [persistent-caches.md](../internals/persistent-caches.md) cobre todas as caches que sobrevivem a uma reinicialização.

### Limite de memória {#memory-ceiling}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `memory_limit_mb` | int | `0` | Um teto flexível, em MiB, sobre a memória que o runtime Go do zurg usa. `0` ou sem definir, uma entrada `nzb` recebe um valor calculado a partir do seu `cache_size_mb` e da memória que ela mantém para os dados PAR2 reconstruídos (não `par2_patch_cache_mb`, que é disco) mais 256 MiB, que então sobe e desce conforme a biblioteca; sem uma entrada `nzb` não há teto. Um número que você define é usado exatamente como escrito e nunca é adaptado, então mantenha-o acima do que o zurg realmente guarda na memória, ou ele vai gastar o tempo coletando lixo. `-1` desliga o teto. A variável de ambiente `GOMEMLIMIT` tem prioridade sobre todas essas. Exige reinício. |

### Seleção de CDN e Host {#cdn--host-selection}

> **Relacionado:** O teste de latência de rede que determina os hosts mais rápidos roda periodicamente, de acordo com [`network_test_every_mins`](#user-agent--network) (padrão: a cada 1440 minutos / 24 horas).

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `rd_cdn_host_preference` | string | `"auto"` | Controla quais servidores de download do RD o zurg prefere. `auto` usa o que o RD fornecer. `force_cloudflare` reescreve o host para o seu equivalente `.cloud`, que chega à mesma máquina pela Cloudflare, útil onde os IPs diretos estão bloqueados. `force_numbered` usa diretamente os hosts numerados do RD. `force_location_<location>` (por exemplo, `force_location_syd`, `force_location_fra`) roteia por servidores de um país específico. |
| `cdn_host_preference` | string | — | Alias legado de `rd_cdn_host_preference`, mantido por compatibilidade e apenas para o Real-Debrid. Se ambos estiverem definidos, o explícito prevalece. |
| `tb_cdn_host_preference` | string | `"auto"` | Região do CDN da TorBox. `auto` deixa a escolha da própria TorBox intacta; `force_location_<region>` serve os downloads a partir daquela região. Só é possível forçar regiões que atualmente anunciam um nó de entrega, e a lista de seleção do painel mostra exatamente essas. Não há fallback para a chave legada, pois os valores dela são códigos de localização do Real-Debrid e não significam nada aqui. |
| `number_of_hosts` | int | `0` (todos) | Limita o zurg aos N hosts de download mais rápidos. Depois de testar a velocidade dos hosts disponíveis, o zurg usa apenas os N primeiros. Defina `0` para usar todos os hosts disponíveis. Um valor como `3` reduz a distribuição de conexões, mas garante que você sempre use os servidores mais rápidos. |

```yaml
rd_cdn_host_preference: "auto"
tb_cdn_host_preference: "auto"
number_of_hosts: 3
```

> **`force_cloudflare` e `force_location_*` são mutuamente exclusivos.** O RD publica um equivalente `.cloud` apenas para os seus hosts numerados — medido em 09/08/2026, todos os 25 subdomínios numerados têm um, e nenhum dos 22 subdomínios específicos de país tem. Assim, uma conta com a Cloudflare habilitada nas configurações da conta RD recebe sempre um host numerado, e nenhuma preferência de localização pode ser atendida para ela. O zurg detecta isso pelo link que desbloqueia na inicialização, pula a verificação de geolocalização que não pode dar certo e registra o motivo no log caso uma localização esteja configurada mesmo assim.

> **Nota sobre a verificação de `force_location_*`:** Ao usar uma preferência de geolocalização como `force_location_nyk`, o endpoint da API `/rest/1.0/downloads` do RD normaliza as URLs de download para servidores numerados (por exemplo, `128-4.download.real-debrid.com`), mesmo que a resposta de desbloqueio real tenha retornado um servidor de geolocalização (por exemplo, `nyk7-4.download.real-debrid.com`). O próprio código de download incorpora o servidor numerado (por exemplo, o código `...4128` mapeia para o servidor `128-4`). Para verificar se o roteamento por geolocalização está funcionando, consulte os logs do zurg ou a resposta bruta de desbloqueio — **não** confie na API de downloads do RD.

### Limites de Taxa {#rate-limits}

| Opção | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `api_rate_limit_per_minute` | int | `250` | Número máximo de chamadas de API por minuto para cada conta debrid; a listagem de torrents do Real-Debrid tem seu próprio limite, abaixo. Os serviços impõem limites próprios, e isso evita que o zurg seja bloqueado por um tempo. Aumente só se você souber que sua conta permite. A AllDebrid nunca recebe mais de 500 por minuto. |
| `torrents_rate_limit_per_minute` | int | `75` | Número máximo de chamadas à API do RD por minuto especificamente para o endpoint `/torrents`, usado para buscar sua lista de torrents. Ele é separado porque a listagem de torrents é a chamada de API mais frequente e tem dinâmica de limite própria. |
| `fetch_torrents_page_size` | int | `5000` | Quantos torrents buscar por página ao sincronizar sua biblioteca do RD. 5000 também é o máximo que o Real-Debrid aceita, então um valor maior é reduzido para esse número. Um valor menor significa mais chamadas com respostas menores. |

```yaml
api_rate_limit_per_minute: 250
torrents_rate_limit_per_minute: 75
fetch_torrents_page_size: 5000
```

### Verificação de Links {#link-verification}

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `use_range_verification` | bool | `false` | Controla como o zurg verifica se os links de download ainda são válidos. Quando false, o zurg usa uma requisição `HEAD` (leve, sem transferência de dados). Quando true, usa um header `Range` (`GET bytes=0-0`), que baixa apenas 1 byte. Ative isso se sua rede ou os servidores da RD não responderem corretamente a requisições HEAD, causando falsas falhas de link. |

```yaml
use_range_verification: false
```

### Timeouts e Retentativas {#timeouts--retries}

| Opção | Tipo | Padrão | Descrição |
|-------|------|--------|-----------|
| `api_timeout_secs` | int | `60` | Número máximo de segundos para esperar a resposta de uma chamada à API do debrid, e para conectar a um servidor de notícias. Aumente se você estiver com uma conexão lenta e as chamadas estiverem expirando. |
| `download_timeout_secs` | int | `15` | Número máximo de segundos para esperar um host de download nas verificações de links e nos testes de velocidade, e por quanto tempo um servidor de notícias pode ficar em silêncio enquanto faz login ou envia um artigo. A reprodução a partir de um host do debrid não é limitada por ele. |
| `retries_until_failed` | int | `2` | Quantas vezes tentar novamente uma chamada à API que falhou antes de desistir e marcá-la como falha. Valores maiores aumentam a resiliência contra quedas passageiras do RD, mas deixam a detecção de falhas mais lenta. |
| `retry_503_errors` | bool | `false` | Quando true, tenta novamente as requisições que recebem uma resposta 503 (Service Unavailable) do RD. O RD retorna 503 durante manutenções ou sobrecarga. Ative esta opção se você sofre com erros 503 frequentes que se resolvem sozinhos rapidamente. |

```yaml
api_timeout_secs: 60
download_timeout_secs: 15
retries_until_failed: 2
retry_503_errors: false
```

### Downloads e Depuração {#downloads--debugging}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-----------|
| `get_downloads_limit` | int | `1000` | Número máximo de entradas de download (não torrent) a manter de cada conta Real-Debrid, AllDebrid e TorBox, das mais recentes para as mais antigas. `-1` significa sem limite (buscar tudo), `0` não mantém nenhuma, e um número positivo define o limite (no Real-Debrid, em páginas inteiras de 250). Útil se você usa o recurso de link direto do serviço para desbloquear arquivos e quer vê-los no zurg. O zurg mantém a lista na memória, e ela cresce conforme a conta envelhece; então use `-1` apenas se precisar de downloads de hosters mais antigos que os mil mais recentes em `__downloads__`. Se a chave for omitida, o valor é `1000`; um `0` explícito é respeitado como "não armazenar nenhum" e gera um aviso na inicialização, porque normalmente é uma configuração escrita antes de `0` mudar de significado. |
| `load_dumped_torrents` | bool | `false` | Quando verdadeiro, carrega os dados de torrent da pasta `dump/` e de suas subpastas na inicialização. Trata-se de um mecanismo de recuperação: se o zurg já tiver salvo o estado dos torrents (por exemplo, durante uma falha), ativar esta opção restaura esse estado sem buscar tudo de novo no RD. |
| `log_requests` | bool | `false` | Quando verdadeiro, registra estatísticas detalhadas de cada requisição de download (caminho do arquivo, tempo de resposta, bytes enviados). Útil para depurar problemas de streaming ou entender padrões de acesso. Gera um volume grande de logs — desative em produção. |
| `log_level` | string | `DEBUG` | Nível de detalhe dos logs: `DEBUG`, `INFO`, `WARN`, `ERROR` ou `FATAL`. Alterá-lo pelo dashboard tem efeito imediato — sem reiniciar, e reajusta todos os componentes de uma vez. Ele sobrepõe a variável de ambiente `LOG_LEVEL`, então o controle do dashboard continua funcionando mesmo em um contêiner que já traz um valor definido; deixe a chave de fora para devolver a escolha ao `LOG_LEVEL`. Um valor que não corresponde a nenhum nível é ignorado com um aviso na inicialização, em vez de causar erro fatal. |
| `disable_update_check` | bool | `false` | Ao iniciar, o zurg consulta o GitHub em busca da versão pública mais recente, no máximo uma vez por dia, e registra uma linha se ela tiver sido lançada depois da data de compilação da sua versão. `true` interrompe essas consultas. |
| `traffic_alert_gb` | int | `0` | Avisa quando uma conta debrid transfere mais que esta quantidade de GiB pelo zurg em um dia (o dia é reiniciado às 00:05 CET, junto com a cota do Real-Debrid). O aviso indica os arquivos que mais consumiram na última hora e quem os leu, para que uma varredura da biblioteca ou um cliente baixando arquivos inteiros apareça enquanto está acontecendo. O zurg também registra um resumo dos maiores arquivos da hora no início de cada hora, e uma linha para qualquer leitura individual de 1 GiB ou mais, esteja o alerta configurado ou não. `0` desativa o alerta. |
| `traffic_alert_webhook` | string | — | Um webhook do Discord para onde o alerta de tráfego também é enviado. Mantenha-o em sigilo: qualquer pessoa com a URL pode postar nesse canal. |

```yaml
get_downloads_limit: 1000
load_dumped_torrents: false
log_requests: false
log_level: DEBUG
traffic_alert_gb: 500
```

#### Enviando logs para o suporte {#sending-logs-to-support}

**Export Logs** no painel e `zurg support` enviam seu log e sua config, já com os dados sensíveis removidos, para o servidor de suporte do DMM em `logs.debridmediamanager.com` e dão a você um código para colar na sua thread de suporte. Não há nenhuma configuração para isso. Se esse servidor não puder ser acessado ou recusar o envio, os arquivos vão para hosts de paste públicos, tentados nesta ordem: `paste.c-net.org`, `temp.sh`, `0x0.st`. Se seu firewall só deixar o zurg acessar alguns hosts, libere `logs.debridmediamanager.com`.

Um host que responde 403 bloqueou esta máquina, então o zurg o ignora pelas próximas 24 horas, inclusive `logs.debridmediamanager.com`. **Download Logs** no painel entrega os mesmos arquivos, já sem dados sensíveis, sem enviá-los para lugar nenhum.

### Variáveis de ambiente {#environment-variables}

`config.yml` guarda as configurações. Estas variáveis também são lidas:

| Variável | O que faz |
|----------|-----------|
| `TOKEN` ou `RD_TOKEN`, `MOUNT_PATH` | Preenchem o token do Real-Debrid e o mount quando o zurg cria o `config.yml`. Ignoradas depois que o arquivo existe. |
| `PORT` | Sobrescreve `port`. |
| `PROXY` | Usada quando `proxy` está vazio. |
| `LOG_LEVEL` | Usada quando `log_level` está vazio. |
| `GOMEMLIMIT` | Sobrescreve `memory_limit_mb`. |
| `GITHUB_TOKEN` ou `GH_TOKEN` | Faz o login do `zurg update` no GitHub quando a GitHub CLI não está logada. Veja [cli.md](cli.md). |
| `OPENSUBTITLES_API_KEY` | Na inicialização, busca o id do IMDb dos releases que ainda não têm um, pelo hash do arquivo no OpenSubtitles. |

## 7. Diretórios e Filtros {#7-directories--filters}

Defina diretórios virtuais que organizam seus torrents com base em regras de filtro flexíveis. Cada diretório aparece como uma pasta no seu mount e mostra apenas os torrents que correspondem aos seus filtros.

```yaml
directories:
  shows:
    group: media
    group_order: 20
    filters:
      - has_episodes: true

  # ... (see config.example.yml for full examples)
```

### Encontrar um arquivo de provedor em Shows {#find-a-provider-file-in-shows}

Use o método de autenticação padrão do painel do zurg para esta requisição somente leitura.

```http
GET /manage/08ada5a7a6183aae1e09d831df6748d566095a10/dav-path?provider=box&file_id=5
```

Informe o hash de torrent hexadecimal completo, de 40 dígitos, o nome da conta configurada (`provider`, diferencia maiúsculas de minúsculas) e o `file_id` numérico dessa conta. O TorBox pode numerar os arquivos a partir de zero. Duas contas podem usar o mesmo número para arquivos diferentes em um release mesclado.

```json
{"hash":"08ada5a7a6183aae1e09d831df6748d566095a10","provider":"box","file_id":5,"path":"/dav/shows/Show%20%2B%20100%25%20%282026%29/E01%20%26%20%232.de.srt"}
```

Use `path` como retornado, já escapado para WebDAV. Ele acompanha as renomeações atuais de releases e arquivos, os filtros de diretório e `serve_strm_files`. Isto procura apenas no diretório chamado `shows`. Ele lê a biblioteca local sem abrir arquivos nem contatar um provedor. Não verifica a disponibilidade para reprodução.

Uma requisição malformada retorna 400. Uma conta, release ou arquivo visível inexistente retorna 404, o mesmo acontece com um arquivo virtual de arquivo compactado sem mapeamento direto de arquivo. Se várias entradas corresponderem ao ID ou compartilharem o mesmo nome visível, a requisição retorna 409.

### Opções de diretório {#directory-options}

| Opção | Tipo | Padrão | Descrição |
|--------|------|---------|-------------|
| `group` | string | o próprio nome do diretório | Diretórios que compartilham um grupo disputam cada torrent: ele vai para o primeiro cujos filtros combinarem, e para nenhum outro desse grupo. Diretórios de grupos diferentes recebem cada um a sua cópia. **Assign** na página de gerenciamento de um lançamento o adiciona a esse diretório também, no mesmo grupo; **Unassign** o remove. |
| `group_order` | int | `0` (tratado como `1`) | Prioridade dentro do grupo — o menor vem primeiro. Empates são resolvidos pelo nome do diretório. |
| `filters` | list | `[]` | As regras que decidem o que pertence aqui. Um torrent combina com o diretório se **qualquer** entrada da lista combinar. Uma lista vazia ou ausente combina com todos os torrents. |
| `only_show_the_biggest_file` | bool | `false` | Mostra apenas o maior arquivo de cada torrent, ocultando amostras, extras e arquivos complementares. |
| `only_show_files_with_size_lte` | int | `0` (desligado) | Oculta arquivos maiores que esta quantidade de bytes. |
| `only_show_files_with_size_gte` | int | `0` (desligado) | Oculta arquivos menores que esta quantidade de bytes. |
| `rex_shows` | string | `""` (nenhum) | Com `rex_url`: o título de uma biblioteca de TV no rex que mostra os episódios deste diretório. |
| `rex_movies` | string | `""` (nenhum) | Com `rex_url`: o título de uma biblioteca de Filmes no rex que mostra os filmes deste diretório, e qualquer arquivo que o rex não consiga identificar como episódio. |
| `rex_music` | string | `""` (nenhum) | Com `rex_url`: o título de uma biblioteca de música no rex que mostra os arquivos de áudio deste diretório (`.flac`, `.mp3`, `.m4a`, `.m4b`), incluindo audiolivros. Sem ela, nenhum arquivo de áudio vai para o rex. |
| `rex_photos` | string | `""` (nenhum) | Com `rex_url`: o título de uma biblioteca de Fotos no rex que mostra as HQs deste diretório (`.cbz`, `.cbr`), cada uma como um álbum de suas páginas, que o Plex Web percorre e exibe como apresentação de slides. O Plex para Android não mostra bibliotecas de fotos. As HQs continuam sendo arquivos no mount. |

Um arquivo explicitamente forçado a ficar visível no zurg ignora as três opções de visibilidade.

Para coleções de filmes, deixe `only_show_the_biggest_file: false` para expor todos
os filmes. Defini-lo como `true` oculta intencionalmente os filmes menores, além dos extras,
e o feed do rex segue as mesmas regras de visibilidade desse diretório. Se um box
set aparecer completo em `__all__`, mas incompleto em um diretório configurado,
verifique essas opções de visibilidade e a prioridade de filtros/grupo antes de mudar
a detecção de episódios. Diretórios baseados em tags podem ter prioridade sobre `movies`
mesmo quando o torrent é corretamente reconhecido como uma coleção de filmes.

Defina `rex_music` em um diretório para mostrar seu áudio em uma biblioteca de música com esse título: cada arquivo é uma faixa nomeada pelas suas próprias tags (título, álbum, artista do álbum, data, números de faixa e de disco), e uma faixa sem título aparece como "Track N" em vez de usar o nome do arquivo. Um audiolivro `.m4b` mantém os seus capítulos. Como nada identifica músicas ainda, as faixas mostram apenas o que as suas tags dizem. No rex, ative "Store track progress" nas configurações avançadas da biblioteca para que um player de audiolivros retome de onde parou.

Defina `rex_shows` e/ou `rex_movies` em um diretório para dar a ele uma biblioteca própria no rex; os outros diretórios continuam em Filmes e Programas de TV. Um diretório que define apenas um deles mantém o restante dos arquivos em Filmes ou Programas de TV. Reinicie o zurg depois de alterá-los; o rex então move para a nova biblioteca os arquivos que já exibia, incluindo o histórico de exibição. Uma biblioteca que você excluir no Plex continua excluída e os arquivos dela voltam para Filmes e Programas de TV, até você adicioná-la novamente com Add Library. O zurg avisa na inicialização sobre um título em branco ou um nome de diretório com `/`, e deixa esse item de fora; quando o rex não cria a biblioteca, o zurg registra o motivo informado pelo rex uma vez.

Para HQs, defina `rex_photos` em um diretório cujos filtros as selecionem. O zurg lê a lista de páginas de cada HQ uma vez, em segundo plano, e envia ao rex as páginas quando terminar; uma HQ que o Real-Debrid empacotou junto com outras em um único arquivo é lida de dentro dele. Um álbum recebe o nome da pasta do lançamento e do arquivo da HQ, tal como estão, incluindo `.cbz`.

```yaml
directories:
  anime:
    filters:
      - any_file_inside_regex: /^\[/
    rex_shows: "Anime"
    rex_movies: "Anime Movies"
```

### Condições de filtro {#filter-conditions}

| Condição | Tipo | Descrição |
|-----------|------|-----------|
| `id` | string | O ID do torrent. Decisivo: nada mais na mesma entrada é considerado. |
| `regex` | string | O nome do torrent corresponde ao padrão. |
| `not_regex` | string | O nome do torrent não corresponde ao padrão. |
| `contains` | string | O nome do torrent contém o texto (sem diferenciar maiúsculas e minúsculas). |
| `contains_strict` | string | O nome do torrent contém o texto (diferenciando maiúsculas e minúsculas). |
| `not_contains` | string | O nome do torrent não contém o texto (sem diferenciar maiúsculas e minúsculas). |
| `not_contains_strict` | string | O nome do torrent não contém o texto (diferenciando maiúsculas e minúsculas). |
| `size_gte` | int | O tamanho total do torrent é de pelo menos esta quantidade de bytes. |
| `size_lte` | int | O tamanho total do torrent é de no máximo esta quantidade de bytes. |
| `any_file_inside_regex` | string | Algum arquivo dentro do torrent corresponde ao padrão. |
| `any_file_inside_not_regex` | string | Algum arquivo dentro do torrent não corresponde ao padrão. |
| `any_file_inside_contains` | string | Algum arquivo contém o texto (sem diferenciar maiúsculas e minúsculas). |
| `any_file_inside_contains_strict` | string | Algum arquivo contém o texto (diferenciando maiúsculas e minúsculas). |
| `any_file_inside_not_contains` | string | Algum arquivo não contém o texto (sem diferenciar maiúsculas e minúsculas). |
| `any_file_inside_not_contains_strict` | string | Algum arquivo não contém o texto (diferenciando maiúsculas e minúsculas). |
| `any_file_inside_size_gte` | int | Algum arquivo tem pelo menos esta quantidade de bytes. |
| `any_file_inside_size_lte` | int | Algum arquivo tem no máximo esta quantidade de bytes. |
| `added_within_hours` | int | O torrent foi adicionado dentro destas horas. Ele sai do diretório em até um minuto depois de ficar mais antigo. |
| `added_within_days` | int | O torrent foi adicionado dentro destes dias. Ele sai da mesma forma. |
| `added_after` | string | O torrent foi adicionado nesta data ou depois. Formato `YYYY-MM-DD` ou `YYYY-MM-DD HH:MM`. |
| `added_before` | string | O torrent foi adicionado antes desta data, nos mesmos formatos. Quando usado junto com `added_after`, ambas precisam valer. |
| `has_episodes` | bool | Detecção de episódios: marcadores de temporada/episódio ou hashes CRC nos nomes do torrent ou dos arquivos, um número isolado de temporada (`S03`), de episódio (`E06`) ou `1x02` no nome do torrent, ou uma sequência de arquivos numerados. Um torrent cujo maior arquivo tem pelo menos 5x o tamanho do segundo maior é lido como um filme com extras e rejeitado, e o mesmo vale para um pacote de filmes: cada vídeo com um ano diferente no nome (um ano entre colchetes prevalece sobre um ano em tag de quem enviou), ou de 2 a 10 vídeos de 8 GB ou mais sem ano nos nomes. |
| `is_music` | bool | Algum arquivo termina em `.m3u`, `.mp3`, `.flac`, `.m4a` ou `.m4b`. |
| `has_tag` | string | O torrent tem esta tag. Atua como um filtro: sem ela, nada mais na entrada pode corresponder. |
| `not_has_tag` | string | O torrent não tem esta tag, e funciona como filtro da mesma forma. |
| `tags_match_all` | list | Todas as tags listadas estão presentes (sem diferenciar maiúsculas e minúsculas). |
| `tags_match_any` | list | Pelo menos uma das tags listadas está presente. |
| `tags_missing_all` | list | Nenhuma das tags listadas está presente. |
| `tags_missing_any` | list | Pelo menos uma das tags listadas está ausente. |
| `provider` | string | A versão é mantida por esta conta, identificada pelo seu `name` no bloco de providers. É um filtro, não uma correspondência: combinada com outra condição, significa que ambas precisam valer. Sozinha, coloca a conta inteira no diretório. |
| `not_provider` | string | Nenhuma conta que mantém a versão é esta. Funciona como filtro da mesma forma. |
| `and` | list | Todas as condições aninhadas precisam corresponder. |
| `or` | list | Pelo menos uma das condições aninhadas precisa corresponder. |

Tags vêm da análise de mídia — veja [tags.md](tags.md) para a lista completa.

Os padrões são escritos `/expression/flags`, onde as flags são qualquer uma destas: `i` (sem diferenciar maiúsculas de minúsculas), `m` (multilinha), `s` (o ponto corresponde a quebra de linha) e `x` (estendido). Um valor sem barras é compilado como uma expressão regular Go simples.

Todas as condições em uma entrada de filtro devem ser verdadeiras: `has_episodes: true` e `tags_match_any: [zurg_aud_cze]` na mesma entrada só correspondem a séries com áudio em tcheco. Escreva entradas separadas, ou um bloco `or:`, quando qualquer uma delas bastar. A exceção é `id`: uma entrada com um `id` corresponde àquele torrent, independentemente das outras condições, `provider` e `not_provider` à parte, por isso dê a ele uma entrada própria. Um bloco `and:` explícito significa o mesmo que uma entrada única e fica mais claro quando a lista é longa:

```yaml
directories:
  anime:
    group: media
    group_order: 10
    filters:
      - and:
          - has_episodes: true
          - any_file_inside_regex: /^\[/
          - not_regex: /\[One Pace\]/
```

### Diretórios por conta {#per-account-directories}

Junto com `__all__`, cada conta configurada ganha um diretório próprio, com o nome dela: `__realdebrid__`, `__torbox__`, `__alldebrid__`, `__nzb__`. Elas não são configuradas; aparecem porque a conta existe, e somem quando ela é removida.

Com apenas uma conta configurada, o diretório dela contém exatamente o que `__all__` contém, então ele é omitido da listagem de primeiro nível do mount. Do contrário, um scanner ou um `find` percorrendo o mount leria a biblioteca inteira duas vezes. Em um mount do rclone ele deixa de aparecer, então aponte a biblioteca de mídia para `__all__`. Requisições WebDAV e HTTP diretas para esse caminho continuam funcionando.

Cada um deles contém tudo o que a conta possui e, diferente de um diretório filtrado, também decide para onde as leituras vão. Uma release presente em duas contas é uma única entrada na biblioteca; sem isso, toda cópia dela seria transmitida pela conta que vem primeiro na ordem do bloco `providers`:

```
__realdebrid__/Some.Release/movie.mkv   → streamed from Real-Debrid
__torbox__/Some.Release/movie.mkv       → streamed from TorBox
```

O pin exclui as outras contas, em vez de apenas dar preferência à conta indicada. Não há failover silencioso: se a TorBox não conseguir servir o arquivo, a leitura em `__torbox__` falha, em vez de responder discretamente com os bytes da Real-Debrid. Leituras em outras partes do mount não são afetadas e continuam fazendo failover normalmente.

Duas consequências seguem do fato de as contas não terem conteúdo idêntico:

- Um diretório lista apenas os arquivos que a conta realmente possui. Se a TorBox baixou parte de uma release que a Real-Debrid tem completa, `__torbox__` mostra só a parte.
- A quebra é avaliada por conta. Um arquivo morto na Real-Debrid mas saudável na TorBox retorna 404 em `__realdebrid__` e toca em `__torbox__`, enquanto o restante do mount continua servindo o arquivo.

O diretório recebe o nome do `name` da conta, que por padrão é o `type`. Duas contas do mesmo serviço precisam de nomes distintos (`rd-main`, `rd-backup`) e ganham um diretório cada. O backend de Usenet é `nzb` por padrão, então aparece como `__nzb__`; defina `name: usenet` nessa entrada do provedor se preferir navegar por `__usenet__`.

Você pode renomear uma conta depois. O zurg enxerga as mesmas releases listadas sob o novo nome e as move para lá. O diretório antigo desaparece junto com o nome antigo. Se um servidor de mídia lê esse diretório, aponte-o para o novo antes de renomear.

Como a mesma release aparece em todas as contas que a possuem, além de nos seus diretórios filtrados, aponte o servidor de mídia para uma parte do mount, e não para o todo; do contrário, ele escaneará o mesmo conteúdo várias vezes.

Uma conta com nome igual a um diretório que o zurg já usa (`all`, `unplayable`, `dump`, `downloads`) não recebe diretório próprio, e o zurg registra um aviso na inicialização em vez de assumir o diretório existente.

### Catálogos de debrid locais {#local-debrid-catalogs}

Cada entrada de provedor debrid aceita um bloco `library` opcional:

```yaml
providers:
  - name: rd-local
    type: realdebrid
    token: PRIMARY_RD_TOKEN
    download_tokens: # Optional bandwidth fallback.
      - SECOND_RD_TOKEN
    library:
      source: local
      path: torrents/rd-local
```

`source` tem como padrão `provider`. Com `local`, os arquivos `.zurgtorrent` portáteis definem quais itens fazem parte da biblioteca, e a reprodução usa as credenciais desta conta. `path` tem como padrão `torrents/<resolved-account-name>` e precisa ficar dentro de `torrents/`. O zurg não cria essa pasta: crie-a você mesmo, para que um compartilhamento que não esteja montado seja aguardado, em vez de ser lido como uma biblioteca vazia. O mesmo diretório de origem não pode pertencer a duas contas habilitadas. Provedores NZB mantêm a biblioteca `nzbs/` que já existe.

Neste exemplo, ambos os tokens do RD atendem ao mesmo catálogo em `torrents/rd-local/`. O segundo token não precisa de entrada de provedor nem de diretório, e a biblioteca de torrents dele não é importada. `download_tokens` mantém seu comportamento de fallback de largura de banda; ele não força todos os downloads a passarem pelo segundo token. Duas entradas de provedor local separadas são donas de dois diretórios de catálogo distintos, mesmo que ambas sejam Real-Debrid. As credenciais ficam na configuração e nunca são exportadas para arquivos portáteis.

Veja [bibliotecas portáteis](../guides/local-libraries.md) para exportação offline, migração a partir de `dump/`, semântica de compartilhamento e limites de reprodução.

#### Descarregando uma conta online para uma biblioteca local {#offloading-an-online-account-into-a-local-library}

Uma conta Real-Debrid ou AllDebrid que possui o próprio catálogo (sem `source`, ou com `source: provider`) pode mover os releases finalizados para uma biblioteca local e apagá-los da conta, o que libera as vagas deles:

```yaml
providers:
  - name: rd
    type: realdebrid
    token: YOUR_RD_TOKEN
    library:
      offload_to: rd-local      # a local entry of the same type
      offload_after_mins: 30    # optional, 30 is the default

  - name: rd-local
    type: realdebrid
    token: YOUR_RD_TOKEN        # the same account
    library:
      source: local
```

| Chave | Padrão | Significado |
|---|---|---|
| `library.offload_to` | nenhum | Nome de uma entrada `source: local` habilitada do mesmo tipo. Só contas `realdebrid` e `alldebrid` aceitam essa opção, já que só os links delas continuam funcionando depois que o torrent é apagado. Não pode apontar para a própria conta. |
| `library.offload_after_mins` | `30` | Por quanto tempo um release precisa estar completo na conta antes de ser movido automaticamente. A contagem começa quando o zurg o viu completo pela primeira vez, então um reinício recomeça a espera. Precisa de `offload_to`. |

Um release só é movido quando todos os arquivos têm um link que outra conta consegue resgatar, nada está reparando ou baixando ele, nenhum job do Sonarr ou do Radarr no endpoint do qBittorrent ainda o lista, e mover ele mantém o nome da pasta e todos os diretórios em que ele está. A pasta dele continua onde estava e nenhuma verificação no servidor de mídia é iniciada. A página do release no painel pode mover um release manualmente, com ou sem `offload_to`. Veja [bibliotecas portáteis](../guides/local-libraries.md#offload-an-online-account-into-a-local-library) para a ordem das etapas, o que acontece quando uma falha e como a reprodução local com um token compartilhado é protegida.
