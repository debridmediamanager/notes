# Sonarr diz Downloaded - Waiting to Import {#sonarr-says-downloaded---waiting-to-import}

Abra **Activity** → **Queue** e passe o mouse sobre o ícone amarelo de download. Leia a mensagem abaixo do título. No nosso teste, a barra de progresso estava cheia, mas o Sonarr não conseguiu abrir o diretório que o cliente de download informou. Trocar o indexador não teria mudado esse caminho.

![Fila do Sonarr com a barra de progresso cheia e um aviso de que nenhum arquivo era elegível no diretório informado](../assets/prowlarr/warning.webp)

## 1. Encontre o caminho que o Sonarr enxerga {#1-find-the-path-that-sonarr-sees}

Vimos `No files found are eligible for import in /client/complete/…`. Pode haver várias causas. Verifique o diretório de dentro do Sonarr antes de mudar qualquer coisa.

| Local no nosso teste | Caminho |
|---|---|
| Diretório informado pelo cliente de download | `/client/complete/` |
| Os mesmos arquivos dentro do contêiner do Sonarr | `/downloads/` |
| Biblioteca final dentro do Sonarr | `/tv/` |

No Docker, use o nome do contêiner e o usuário de serviço da sua instalação. Nossa imagem da LinuxServer roda o Sonarr como `abc`. Estes comandos só leem os diretórios montados.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Veja também dentro do diretório da release. Esse usuário consegue abrir o vídeo e gravar na biblioteca de destino? Se nenhum dos dois caminhos de entrada contém o arquivo, verifique primeiro o volume montado e o cliente de download. Um mapeamento de caminhos só traduz um nome. Ele não consegue fazer arquivos ausentes aparecerem.

## 2. Corrija uma divergência {#2-fix-one-mismatch}

Quando os dois containers rodam no mesmo host, prefira montar o mesmo diretório no mesmo caminho em cada um. Se as duas aplicações precisarem usar caminhos diferentes, abra **Settings** → **Download Clients** → **Remote Path Mappings** e pressione **+**.

| Campo | Nosso exemplo | Seu valor |
|---|---|---|
| Host | `192.168.0.1` | Selecione o host usado pelo download client no Sonarr. |
| Remote Path | `/client/complete/` | O prefixo que o client informa para os arquivos concluídos. |
| Local Path | `/downloads/` | O prefixo onde o Sonarr enxerga esses mesmos arquivos. |

![Um mapeamento de caminho no Sonarr traduzindo o prefixo do download client para o diretório de downloads do container](../assets/prowlarr/mapped.webp)

Salve o mapeamento. Deixe o download na fila enquanto o Sonarr verifica o client novamente. O local path é o diretório de entrada. Apontá-lo para a biblioteca final `/tv/` faria o Sonarr procurar no lugar errado.

## 3. Verifique o que mudou {#3-check-what-changed}

- **O aviso ainda mostra o caminho antigo.** Compare o host e o prefixo remoto com a configuração do cliente. Verifique se há um segundo cliente de download informando outro caminho.
- **O aviso agora diz Sample.** O Sonarr encontrou um arquivo e o rejeitou. Verifique a duração dele e se você tem o episódio completo. Nosso clipe de teste de 65 segundos causou esse aviso para um episódio de 50 minutos.
- **A fila é esvaziada.** Verifique o episódio na biblioteca da série e confirme que o arquivo reproduz. Uma fila vazia, por si só, não prova que a importação deu certo.

Se você usa zurg, [verifique a configuração de torrents](../zurg/guides/sonarr-radarr-torrents.md) antes de copiar qualquer caminho de exemplo. Mantenha o caminho de download separado da raiz da sua biblioteca.

## O que verificamos {#what-we-verified}

Em 12 de dezembro de 2026, executamos o Sonarr 4.0.20.3014 no Docker com um cliente qBittorrent simulado e um vídeo gerado. Reproduzimos o diretório ausente, capturamos o aviso e aplicamos o mapeamento. Depois que o Sonarr identificou o clipe curto como uma amostra, um vídeo de teste de 50 minutos foi importado para a Temporada 1. Verificamos a entrada da biblioteca e comparamos cada byte com o arquivo de entrada. Para um segundo episódio completo, reproduzimos o diretório ausente novamente. Alterar apenas o mapeamento limpou a fila e importou um arquivo idêntico byte a byte. Nenhum download de provedor esteve envolvido.
