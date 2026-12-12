# Qual alternativa ao NZBDav devo usar com o Plex? {#which-nzbdav-alternative-should-i-use-for-plex}

**Mantenha o NZBDav se streams longos e de alto bitrate já funcionam para você.** No nosso teste de novembro, ele teve a maior taxa de leitura sustentada medida e passou em todas as oito verificações de manipulação de arquivos. Se pular para frente é sua maior frustração, experimente o AltMount junto com ele. Se você quer uma única pasta para bibliotecas Usenet e debrid, veja [zurg com Plex](../zurg/guides/usenet-plex.md). A versão patrocinada dele abriu arquivos novos rapidamente, mas teve quedas mais profundas durante leituras longas.

## O que medimos {#what-we-measured}

Estas são quatro das seis aplicações da [rodada 14 do nosso benchmark público](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md). Nós desenvolvemos o zurg. Rodamos cada aplicação separadamente no mesmo host de quatro núcleos, com dez conexões de news, nos dias 1 e 2 de novembro de 2026.

| Aplicação | Primeiro MiB após a importação | Primeiro byte após um seek | Leitura sustentada | Segundos lentos |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197,1 ms | 219 ms | 60,58 MB/s | 43,76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24,3 ms | 175 ms | 57,37 MB/s | 39,72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155,3 ms | 574 ms | 57,73 MB/s | 44,10 MB/s |
| [zurg](../zurg/index.md) | 2,5 ms | 517 ms | 47,78 MB/s | 6,33 MB/s |

Leia as duas primeiras colunas como tempo de espera. Quanto menor, melhor. As duas últimas mostram a rapidez com que a aplicação entregou os bytes. Quanto maior, melhor.

- **Primeira leitura** começa após a importação. Um servidor pode ter buscado o início durante a importação. O Plex ainda pode gastar tempo analisando o arquivo ou iniciando uma transcodificação.
- **Seek** mede saltos para dados ainda não lidos. Com apenas 6 a 11 saltos por alvo, trate 175 e 219 ms como valores próximos.
- **Leitura sustentada** é a mediana de cinco entradas reproduzíveis. As três primeiras velocidades estão dentro da variação de 9,1% observada entre execuções repetidas.
- **Segundos lentos** é o percentil 5 das taxas de leitura de um segundo, resumido entre essas entradas. Para comparação, um stream de 80 Mb/s precisa de cerca de 10 MB/s. Um buffer consegue cobrir uma queda curta.

A revisão do zurg testada retornou zeros para um volume de arquivo ausente. Uma revisão posterior recusou o conjunto incompleto em uma verificação separada. A tabela mantém as medições originais. Veja os [resultados brutos](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14) para as versões testadas e as execuções individuais.

## Compare um título antes de trocar {#compare-one-title-before-switching}

Use um arquivo que você tenha permissão para reproduzir. Mantenha sua biblioteca existente no lugar. Use a mesma conta de Usenet, o mesmo limite de conexões, o mesmo arquivo, o mesmo player, a mesma qualidade e as mesmas configurações de legenda nos dois testes. Rode um servidor por vez para que eles não disputem as conexões.

1. Meça o tempo de importação separadamente. Depois meça o tempo entre apertar Play e ver o primeiro frame.
2. Vá até uma seção que você ainda não assistiu. Meça quanto tempo leva para o vídeo voltar a aparecer.
3. Reproduza uma seção exigente por alguns minutos. Anote qualquer buffering e se o Plex está fazendo transcodificação.
4. Repita com um segundo arquivo. Mantenha nas suas anotações qualquer importação com falha ou segmento ausente, mesmo quando o próximo arquivo funcionar.

Se o problema ocorrer apenas com uma faixa de legenda específica ou apenas durante a transcodificação, teste as configurações do player e do servidor antes de alterar o leitor de Usenet. A tabela mede somente o leitor.
