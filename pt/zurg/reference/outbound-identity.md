# Identidade da requisição de saída {#outbound-request-identity}

`user_agent` controla o User-Agent HTTP compartilhado usado nas APIs de debrid e nas leituras de CDN,
buscas Newznab, downloads de NZB, OpenSubtitles, sondagens com ffprobe, integrações com servidores de mídia,
downloads de dependências, atualizações e exportações opcionais de compartilhamento/log. O padrão é um agente
genérico de navegador. Deixar em branco restaura esse padrão; um valor personalizado explícito é enviado exatamente
como foi digitado, mesmo que identifique a aplicação.
`omit_user_agent: true` suprime o cabeçalho User-Agent dos clientes HTTP do Go e faz o ffprobe usar um agente
vazio, sobrepondo a string configurada. Alguns serviços podem rejeitar requisições sem agente. O GitHub recusa
todas com um 403, então as requisições ao GitHub (`zurg update` e os downloads do rclone e do ffprobe) ainda
levam o agente configurado, ou o agente genérico de navegador quando nenhum estiver definido.

Plex, Jellyfin e Emby também exigem metadados de cliente/dispositivo. Configure-os com
`outbound_client_name`, `outbound_client_id`, `outbound_client_version`,
`outbound_device_name`, `outbound_device_id` e `outbound_platform`. Os padrões são
`Media Client`, `media-client`, `1.0`, `Media Client`, `media-client` e
`Desktop`, respectivamente. O Plex usa o ID do cliente para autenticação, escaneamento e
requisições de metadados; Jellyfin/Emby usam o ID do dispositivo nos metadados de autenticação. Os campos são
usados apenas onde o protocolo oferece suporte. Mudar os IDs pode fazer o servidor de mídia mostrar um cliente/dispositivo diferente.

Todas essas configurações estão disponíveis em Network & Connectivity no painel. O painel mostra os valores
salvos com os padrões resolvidos. O Restart aplica as configurações juntas; salvar não muda a identidade
em execução. Os valores devem ser ASCII imprimível, com no máximo 2048 caracteres; os campos de cliente/dispositivo não podem conter
aspas nem barras invertidas. Tokens de autenticação e nomes de cabeçalhos do protocolo permanecem
inalterados, incluindo a credencial obrigatória `X-Zurg-Token` do DMM.

Os clientes de provedores/indexadores removem os cabeçalhos `Referer`, `Origin` e `X-Zurg*` antes de
enviar as requisições, inclusive em redirecionamentos. Os redirecionamentos não podem revelar caminhos privados de URLs anteriores
nem parâmetros de chave de API na query através de um Referer. Autenticação, requisições de range, cookies de provedor e
limites de redirecionamento continuam valendo. Nenhum identificador de cliente/dispositivo da aplicação é adicionado a essas requisições.

O NNTP envia `AUTHINFO USER`, `AUTHINFO PASS`, `BODY`, `STAT`, `DATE` e `QUIT` conforme necessário,
sem nenhum comando de identificação de software. Não há ID de software NNTP para configurar. Usuários e senhas
continuam na configuração NNTP de cada provedor. Testes de transcrição TLS e em texto puro cobrem autenticação, acesso a artigos,
keep-alive e encerramento.

Isso minimiza os identificadores explícitos da aplicação; não oferece anonimato. Serviços remotos ainda veem credenciais, IPs de origem,
conteúdo solicitado e horários. Comportamento de TLS/HTTP, identidades personalizadas, chaves de API registradas pela aplicação e
padrões de acesso (incluindo links de teste de rede do Real-Debrid) podem permitir correlação. URLs fornecidas externamente, metadados de torrent, IDs de artigos, payloads de compartilhamento e
conteúdos de log/configuração exportados não são reescritos. URLs de download de software identificam o software solicitado. Players externos e ferramentas
iniciadas separadamente usam as próprias configurações.

Testes de regressão em nível de socket cobrem os padrões, agentes personalizados e omitidos, redirecionamentos,
autenticação preservada e metadados de servidor de mídia. Testes de configuração/painel cobrem validação, ida e volta em YAML e
aplicação das configurações no restart.
