# Como faço para transmitir Usenet no Jellyfin sem baixar a release inteira? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

Se você assiste só pelo Jellyfin, o plugin **NZB zurg** lê uma pasta de arquivos NZB e adiciona filmes e episódios ao Jellyfin. Quando alguém aperta play, o servidor busca as partes do vídeo de que o player precisa. O plugin guarda os artigos decodificados em cache na memória. Assim você não precisa de drive montado nem de um downloader separado.

Se você também quer que o Plex, o Infuse ou os apps do arr usem essa biblioteca, [rode o zurg junto com o Jellyfin](#share-the-library-with-other-apps). Os dois setups precisam de [acesso de sponsor](../../guides/sponsorship.md), um provedor de news e arquivos NZB. Um NZB diz ao servidor onde encontrar os artigos. Ele não contém nenhum vídeo.

## Teste um NZB com o plugin do Jellyfin {#try-one-nzb-with-the-jellyfin-plugin}

Comece com um vídeo que você tem permissão para transmitir. Escolha um vídeo simples ou um arquivo não compactado e sem criptografia. Este plugin pula membros de arquivos compactados ou criptografados e não consegue reparar artigos ausentes com PAR2.

1. Coloque o NZB em uma pasta que o Jellyfin consiga ler. Com Docker, use o caminho **dentro do contêiner do Jellyfin**. Por exemplo, se você mapear a pasta do host para `/nzbs`, informe `/nzbs` no plugin.
2. Na [página do Jellyfin do DMM](https://debridmediamanager.com/jellyfin), copie a **Repository URL**. Ela contém sua chave de API do DMM. Mantenha-a fora de capturas de tela e de posts de suporte.
3. No Jellyfin 12, abra **Dashboard → Plugins → Manage Repositories → New Repository**. Dê o nome `zurg for Jellyfin`, cole a URL e salve. Em **Available**, instale **NZB zurg** e reinicie o Jellyfin.
4. Abra **Dashboard → Plugins → NZB zurg**. Informe o host de news, a porta, a configuração de TLS, o usuário e a senha do seu provedor. Deixe conexões suficientes para qualquer outro cliente que use a conta.
5. Defina **NZB directory** como a pasta do passo 1. Defina **Server URL** como o endereço que seu player usa para acessar o Jellyfin. Em uma TV, `localhost` aponta para a própria TV. Salve as configurações.
6. Em **Dashboard → Scheduled Tasks**, execute **Sync Usenet library**. Procure seu título em **Usenet Movies** ou **Usenet Shows**, os nomes padrão das bibliotecas. Abra-o, pressione play e avance no vídeo.

Mantenha o NZB na pasta. Por padrão, o plugin remove um item da biblioteca quando o NZB dele desaparece. Para captar outro NZB imediatamente, execute a tarefa novamente. A sincronização automática roda a cada seis horas.

## Compartilhe a biblioteca com outros apps {#share-the-library-with-other-apps}

Use [a configuração de Usenet do zurg](usenet.md) se vários apps precisarem dos mesmos arquivos ou se você precisar de reparo de arquivos compactados. Informe as configurações do seu servidor de notícias ao zurg e coloque o NZB diretamente na pasta `nzbs` dele. Quando o lançamento aparecer na pasta montada `movies` ou `shows`, adicione essa pasta à biblioteca correspondente no Jellyfin. No Docker, confirme que o Jellyfin consegue enxergar a montagem. Confira as [configurações de varredura do Jellyfin](jellyfin.md) antes de adicionar uma coleção grande.

Escolha uma rota para cada coleção, para que duas bibliotecas não mostrem o mesmo filme. Com qualquer uma das rotas, o Jellyfin e o serviço que fornece o vídeo precisam estar disponíveis durante a reprodução. O Jellyfin ainda pode usar espaço em disco para imagens de capa ou transcodificação.

## Quando devo enviar um NZB para o Real-Debrid? {#when-should-i-send-an-nzb-to-real-debrid}

Se você já assiste de uma biblioteca do Real-Debrid e quer o lançamento lá, use a página [Transfers do DMM](https://debridmediamanager.com/transfers) para enviar seu NZB. Espere a transferência terminar antes de procurar o resultado nessa biblioteca. Se você precisa de uma cópia completa que toque offline, use um downloader convencional e aponte o Jellyfin para os arquivos concluídos.

[Usenet para iniciantes](../../guides/usenet-for-beginners.md) explica a diferença entre um provedor de notícias e um indexador.
