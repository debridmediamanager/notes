# Comparando zurg, Decypharr, NzbDav, AltMount e Warpbox {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## O que acontece quando um arquivo para de tocar? {#what-happens-when-a-file-stops-playing}

Um torrent ainda pode aparecer em uma conta Real-Debrid depois que os links dos arquivos dele param de funcionar. zurg verifica um link de amostra antes de marcar os arquivos como reproduzíveis. Seu worker de reparo pode adicionar novamente um release. Quando o reparo está ativado e nenhuma das contas que possuem um torrent consegue recuperá-lo, o zurg oferece o hash dele às outras contas configuradas e mantém uma cópia se alguma já o tiver em cache. Uma falha permanente também dá ao varrimento de lixeira do Plex do zurg um motivo para remover a entrada ausente da biblioteca sem esperar o período de carência habitual. [Guia do Real-Debrid](providers/realdebrid.md) · [Reparo e recuperação entre contas](internals/architecture.md#repair) · [Varrimento de lixeira do Plex](internals/plex-trash-sweep.md)

Uma adição no Real-Debrid pode retornar `451 infringing_file` por dois motivos diferentes. O zurg verifica o nome do release contra as regras de nomes de arquivo conhecidas do provedor. Seu endpoint compatível com qBittorrent pode recusar imediatamente uma captura correspondente para que o Sonarr ou o Radarr possam tentar outro release. Uma rajada de adições na conta pode produzir a mesma resposta para um nome limpo. Nesse caso, o zurg espera antes de tentar novamente. [Limites do Real-Debrid](providers/realdebrid.md#limits-worth-knowing)

| Servidor | Para que serve |
|---|---|
| zurg nightly | Monta arquivos de contas debrid e Usenet juntos. Use o endpoint compatível com qBittorrent para capturas de torrent e o endpoint compatível com SABnzbd para NZBs. [Guias dos provedores](index.md#providers) |
| Decypharr | Gerencia debrid e Usenet em um único gateway, com as APIs qBittorrent e SABnzbd para os arrs. Seu mount tem diretórios separados para tarefas de torrent e de NZB. [Decypharr](https://github.com/sirrobot01/decypharr) · [Layout do mount](migrate/decypharr.md) |
| NzbDav | Navega por NZBs via WebDAV e os envia por uma API compatível com SABnzbd. Suas verificações de saúde podem acionar a substituição de conteúdo removido de um provedor de Usenet. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Layout do mount](migrate/nzbdav.md) |
| AltMount | Monta uma biblioteca Usenet como um sistema de arquivos virtual. Se você já o usa para season packs ou RARs armazenados, compare o desempenho dele nesses tipos de arquivo compactado na tabela abaixo. [AltMount](https://github.com/kipsilabs/altmount) · [Layout do mount](migrate/altmount.md) |
| Warpbox | Expõe uma biblioteca TorBox via WebDAV. Ele armazena em cache os links de download e enfileira as requisições de API quando uma varredura abre muitos arquivos. [Warpbox](https://github.com/mainlink0435/warpbox) |

Para uma conta TorBox, o zurg também controla o orçamento de requisições de API e enfileira as conexões excedentes para cada host de CDN. Esses limites cobrem operações diferentes. Um `429` na resolução de links pode exigir esperar o cooldown da conta. [Limites do TorBox](providers/torbox.md#limits-worth-knowing)

## Desempenho de leitura do Usenet {#usenet-read-performance}

DMM — rodada 11 de medições de builds de 7 a 8 de setembro de 2026, em quatro núcleos dedicados e dez conexões NNTP por alvo. O "cold open" mede o tempo para ler o primeiro megabyte. Estas são as medianas publicadas para as cinco entradas servidas pela maioria dos alvos. O Decypharr serviu quatro. A tabela mostra os quatro servidores desta comparação que participaram da rodada. O relatório também inclui o InfiniDysk e um leitor NNTP direto. O Warpbox ficou de fora deste teste. [Métodos, builds e resultados da rodada 11](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| Build de setembro | Leitura sequencial (MB/s) | Cold open (s) | Leitura de RAR armazenado (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (testado como NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

O zurg registrou a maior taxa sequencial mediana e o menor cold open mediano. O AltMount foi o mais rápido na leitura de RAR armazenado. Para a entrada de arquivo danificado, o harness releu um arquivo saudável que já estava no cache a cada montagem. Essa leitura "quente" contribui para as medianas publicadas. Use as linhas de cada release individual para comparar cargas de trabalho semelhantes à sua biblioteca. [Correções e resultados brutos](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## zurg público ou nightly para patrocinadores? {#public-zurg-or-sponsor-nightly}

A versão pública v1.0.1 mantém o suporte do zurg ao mount e ao reparo da Real-Debrid. Escolha o nightly do patrocinador se precisar de outros provedores debrid, de Usenet direto ou das interfaces qBittorrent e SABnzbd descritas acima. Para NZBs protegidos por senha, o nightly consegue transmitir arquivos não comprimidos em arquivos RAR5 criptografados, inclusive os que têm cabeçalhos criptografados, desde que o NZB inclua a senha. Também oferece suporte a conjuntos 7z não comprimidos com cabeçalhos criptografados. Ele recusa a criptografia RAR4 e os conjuntos 7z que têm apenas o conteúdo criptografado. [Notas de lançamento da versão pública v1.0.1](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Guia de Usenet](guides/usenet.md)
