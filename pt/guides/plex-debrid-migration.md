# Migrando do plex_debrid sem perder sua biblioteca do Plex {#moving-from-plex_debrid-without-losing-your-plex-library}

Se você quiser manter o **Plex Media Server**, crie uma segunda biblioteca apontando para a pasta montada pelo zurg. Mantenha sua biblioteca antiga intacta até conseguir reproduzir e avançar na nova. Você pode testar isso com a [build gratuita do Real-Debrid](../zurg/guides/mount-real-debrid.md).

O [repositório original do plex_debrid](https://github.com/itsToggle/plex_debrid) foi arquivado em maio de 2024. Antes de trocar, verifique quais tarefas ele faz por você.

| O que você usa hoje | O que assume no lugar |
|---|---|
| Uma unidade que o Plex escaneia | O zurg expõe sua biblioteca do provedor, e o rclone a monta para o Plex. |
| Pedidos da Plex Watchlist | [Aquisição pela Watchlist](../zurg/guides/plex-watchlist.md) é uma configuração separada. Uma montagem sozinha não busca um filme solicitado. |
| Pedidos do Sonarr ou Radarr | [O DMM encontra os lançamentos e o zurg cuida da captura](../dmm/sonarr-radarr-indexer.md). Esse caminho exige patrocínio. |
| Apps do Plex, sem necessidade de manter uma unidade montada | [Teste o rex ao lado do Plex](../rex/from-plex.md). Ele usa uma biblioteca de uma fonte compatível. Seu servidor antigo continua podendo lidar com arquivos locais. |

## Testar uma segunda biblioteca {#test-a-second-library}

1. **Registre o caminho antigo.** Salve sua configuração atual e anote um filme que toca agora, o caminho do arquivo e um ponto na metade do filme. Deixe o drive antigo conectado. Mantenha a [remoção automática da lixeira](https://support.plex.tv/articles/200289326-emptying-library-trash/) desativada durante a mudança.
2. **Escolha um ponto de montagem diferente.** Siga [Monte o Real-Debrid como um drive](../zurg/guides/mount-real-debrid.md). Se outro serviço já usar o caminho de exemplo ou a porta, resolva esse conflito primeiro. Confira se o filme escolhido está na nova pasta `movies`. No Docker, verifique a partir de dentro do contêiner do Plex.
3. **Crie uma biblioteca de Filmes temporária** chamada `zurg test`, usando [Add Library](real-debrid-plex.md#3-add-the-folders-in-plex). Aponte-a somente para a nova pasta de filmes. Não altere os caminhos da sua biblioteca de produção.
4. **Abra o filme a partir da nova biblioteca.** Use a barra lateral da biblioteca para que um resultado de busca combinado não leve você de volta à cópia antiga. Inicie o filme, pule para o meio e confira uma cena perto do final. Depois, reproduza a cópia antiga novamente.
5. **Compare antes de trocar.** Confira pelo menos uma série com vários episódios, se você mantém programas de TV. Procure títulos ausentes, correspondências incorretas e faixas que não tocam. Continue usando a biblioteca antiga se alguma verificação falhar.

Se você também automatiza pedidos, escolha uma ferramenta para cuidar de cada watchlist. Pause a automação antiga antes de testar um novo pedido. Mantenha a montagem antiga rodando de forma independente até verificar o novo caminho.

## Se precisar voltar {#if-you-need-to-go-back}

Selecione a biblioteca original. Se você mudou o handler de requisições, pause o novo antes de retomar o antigo. Deixe a mídia e a conta do provedor como estão. Uma segunda biblioteca do Plex tem entradas próprias, então confira as correspondências e o estado de exibição antes de desativar qualquer coisa.

## O que verificamos {#what-we-verified}

Em 12 de dezembro de 2026, o Plex Media Server 1.43.6.11212 indexou o mesmo filme gerado em duas bibliotecas, com pastas separadas somente leitura. Os dois caminhos retornaram os 65.536 bytes esperados no início, no meio e no fim. Isso confirma o método das bibliotecas lado a lado. Não testa o seu provedor, a automação da watchlist nem o histórico de exibição.
