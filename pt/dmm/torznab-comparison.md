# Qual indexador Torznab devo usar com o Real-Debrid? {#which-torznab-indexer-should-i-use-for-real-debrid}

Para o Sonarr ou o Radarr, comece com o **feed somente em cache do DMM** se você quiser apenas lançamentos que o DMM atualmente registra como disponíveis no Real-Debrid. Para um título raro sem resultados, verifique o feed completo antes de alterar o resto da sua configuração. Ambos os feeds exigem [patrocínio](../guides/sponsorship.md).

| Seu objetivo | URL a usar | Compensação |
|---|---|---|
| Evitar esperar um torrent terminar | `https://debridmediamanager.com/api/torznab/rd/cached` | Menos resultados. Um registro de cache pode ficar desatualizado. |
| Ver o que mais está disponível | `https://debridmediamanager.com/api/torznab/rd` | Inclui lançamentos não armazenados em cache. Uma captura pode levar tempo para terminar ou falhar se ninguém estiver semeando. |

O DMM é o indexador nos dois casos. Adicione-o [diretamente ao Sonarr ou ao Radarr](sonarr-radarr-indexer.md) ou [gerencie-o com o Prowlarr](prowlarr.md). Se você já usa o Prowlarr, mantenha uma única cópia do feed lá para poder alterá-lo em um só lugar.

## O que muda quando você adiciona /cached? {#what-changes-when-you-add-cached}

Para *Sintel*, a primeira página do feed completo do Real-Debrid continha 100 releases. Cinco tinham a marcação de cache do DMM. O feed filtrado retornou cinco. Para *Tears of Steel*, o feed completo do AllDebrid retornou 69 releases, e o feed filtrado não retornou nenhum. Nos dois casos, o indexador estava funcionando.

Cada célula mostra **resultados só em cache / resultados do feed completo** na primeira página. Consultamos o DMM em 12 de dezembro de 2026.

| Filme | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Confira os seus próprios resultados {#check-your-own-results}

1. Escolha um filme. Use um provedor para as duas buscas e mantenha os mesmos filtros de categoria e qualidade.
2. Faça uma busca interativa usando apenas o feed em cache. Anote a quantidade e confira qual indexador forneceu os resultados.
3. Compare com a mesma busca usando o feed completo. Se você tiver buscas automáticas ativadas, use um perfil de teste separado para que um feed mais amplo não dispare um download indesejado.
4. Procure por **100 seeders** nos resultados do DMM. O DMM usa esse valor como marcador de cache. Ele não conta quantas pessoas estão compartilhando o arquivo. Outros indexadores podem usar esse campo de outra forma.

Zero nos dois feeds diz pouca coisa. Verifique o ID do filme, as categorias e o [teste do indexador](sonarr-radarr-indexer.md#when-something-is-wrong) antes de concluir que o provedor não tem nada.

## Como nós contamos {#how-we-counted}

Fizemos 24 requisições Torznab ao vivo. Usamos `t=movie`, um limite de 100 na primeira página e os IDs do IMDb `1727587`, `1254207`, `2285752` e `0807840`, na ordem da tabela. Para cada filme e provedor, contamos os itens RSS no feed completo e depois no feed apenas com itens em cache. Em todos os 12 pares, a contagem filtrada coincidiu com o número de itens marcados com 100 seeders na primeira página completa.

Estes são os registros do DMM para quatro filmes. Uma página de 100 pode ter mais resultados além dela. Não solicitamos arquivos dos provedores, não verificamos a reprodução nem medimos o catálogo geral deles. A amostra é pequena demais para ranquear assinaturas.
