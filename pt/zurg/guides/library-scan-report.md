# Relatório de varredura do Jellyfin e Emby {#jellyfin-and-emby-scan-report}

Quando o tráfego do provedor aumenta sem ninguém assistindo, verifique quais bibliotecas podem gerar miniaturas ou detectar aberturas. O relatório lista os caminhos e as configurações de cada biblioteca, seguidos dos agendamentos de tarefas de todo o servidor. Ele faz duas requisições de API somente leitura.

Salve o [script de relatório de varredura](../../assets/tools/library-scan-report.py). Execute-o em um computador com Python 3.7 ou mais recente e digite a chave de API do seu servidor de mídia quando solicitado. Este exemplo se conecta a um servidor na mesma máquina.

```bash
python3 library-scan-report.py http://127.0.0.1:8096
```

Use a porta e o caminho base do seu próprio servidor, caso sejam diferentes. Para um servidor remoto, use o endereço HTTPS dele. No Windows com o iniciador do Python, use `py -3` no lugar de `python3`.

1. Encontre a biblioteca cujo caminho está no mount do zurg. `Trickplay images`, `Chapter images / preview thumbnails` e `Intro marker detection` podem ler o vídeo em segundo plano. Uma configuração marcada como `during scans` controla quando o recurso correspondente, quando ativado, é executado. Uma linha ausente significa que o servidor não informou essa opção para esta biblioteca.
2. Verifique em `Server-wide tasks` a tarefa correspondente de imagem, abertura ou segmento de mídia. O relatório lista todas as tarefas que o servidor retorna, incluindo as de plugins. Os horários diários e semanais usam o relógio do servidor. Se ela processa seus arquivos depende das configurações da biblioteca e dos provedores instalados. Uma tarefa com `no automatic triggers` ainda pode ser executada manualmente.
3. No painel do servidor, desative os recursos de biblioteca que você não usa ou mova suas tarefas agendadas para um horário tranquilo. Execute o relatório novamente para conferir a mudança. Veja as [configurações de varredura do Jellyfin](jellyfin.md#scan-settings-for-a-zurg-mount) para os controles de um mount do zurg.

Testado com Jellyfin 12.0.0 e Emby 4.10.0.40.
