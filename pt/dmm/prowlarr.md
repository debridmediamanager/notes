# Como obtenho resultados de debrid em cache no Prowlarr? {#how-do-i-get-cached-debrid-results-in-prowlarr}

Adicione **Generic Torznab** no Prowlarr. Para o Real-Debrid, cole `https://debridmediamanager.com/api/torznab/rd/cached` em **Url** e sua chave de API do DMM em **API Key**. O final `/cached` limita este feed a lançamentos que o DMM registrou como em cache.

O Prowlarr gerencia o indexador no Sonarr e no Radarr. Se você usa apenas um desses apps, pode [adicionar o DMM diretamente](sonarr-radarr-indexer.md). De qualquer forma, use um cliente de download separado, como o [zurg](../zurg/guides/sonarr-radarr-torrents.md), para as capturas.

## Assista à configuração {#watch-the-setup}

<iframe src="https://www.youtube-nocookie.com/embed/chyWrwBz2yg" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Assista no YouTube em [inglês](https://youtu.be/Kol1vlQkDk4) ou [português brasileiro](https://youtu.be/chyWrwBz2yg).

## 1. Adicione o feed {#1-add-the-feed}

1. Pegue sua chave de API do DMM na [página Torznab](https://debridmediamanager.com/torznab). Você precisa de um [patrocínio](../guides/sponsorship.md) ativo.
2. No Prowlarr, abra **Indexers**, pressione **Add Indexer** e pesquise por **Generic Torznab**. Selecione o resultado de torrent.

![Janela Add Indexer do Prowlarr filtrada para uma linha Generic Torznab](../assets/prowlarr/pick.webp)

3. Dê ao feed um nome reconhecível, como `DMM RD cached`. Deixe **Enable** ativado. Use o perfil de sincronização **Standard** e deixe **Tags** em branco para o primeiro teste.
4. Escolha uma URL. Se **API Path** estiver visível, deixe em `/api`. O Prowlarr adiciona esse caminho à URL.

| Provedor | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

Para o TorBox, primeiro use **Link a provider key** na página Torznab do DMM. O campo no Prowlarr continua pedindo sua chave do DMM. [Outros provedores e opções de feed](sonarr-radarr-indexer.md#which-feed)

![Configurações do Generic Torznab com nome de exemplo, feed do Real-Debrid e chave de exemplo](../assets/prowlarr/feed.webp)

5. Insira a chave, pressione **Test** e salve quando o teste for bem-sucedido. A captura de tela usa uma chave de exemplo. Não mostre sua chave real em capturas de tela.
6. Em **Search**, pesquise um título e verifique qual indexador forneceu cada resultado. Outros indexadores habilitados ainda podem retornar lançamentos não cacheados. [Compare os dois feeds do DMM](torznab-comparison.md) se você esperava uma quantidade diferente.

## 2. Conecte o Sonarr e o Radarr {#2-connect-sonarr-and-radarr}

Abra **Settings** → **Apps**. Se algum app já estiver conectado, verifique as configurações dele em vez de adicioná-lo de novo. Caso contrário, pressione **+** em **Applications** e selecione o app.

| Campo | O que vai ali |
|---|---|
| Prowlarr Server | O endereço que o outro app usa para acessar o Prowlarr |
| Sonarr Server or Radarr Server | O endereço que o Prowlarr usa para acessar esse app |
| API Key | A chave do próprio app receptor, em **Settings** → **General** |

Em uma rede Docker compartilhada com serviços chamados `prowlarr`, `sonarr` e `radarr`, usamos `http://prowlarr:9696`, `http://sonarr:8989` e `http://radarr:7878`. Use os nomes e as portas internas da sua rede. Em contêineres separados, `localhost` aponta de volta para o próprio contêiner que faz a chamada.

Usamos **Full Sync** em apps novos. Ele permite que o Prowlarr sobrescreva as alterações que você fizer nos indexers dentro do Sonarr ou do Radarr. Revise as [opções de sincronização do Prowlarr](https://wiki.servarr.com/prowlarr/quick-start-guide) antes de mudar uma instalação existente. Teste e salve cada app.

![Prowlarr mostrando Sonarr e Radarr em Applications, cada um usando Full Sync](../assets/prowlarr/apps.webp)

## 3. Verifique as duas pontas {#3-check-both-ends}

Pressione **Sync App Indexers** no Prowlarr. Abra **Settings** → **Indexers** no Sonarr e no Radarr. Procure por `DMM RD cached (Prowlarr)` e teste esse indexador. Um teste bem-sucedido no Prowlarr sozinho só verifica a primeira conexão.

Se a entrada não aparecer, verifique a conexão com o app e as tags do app e do indexador. Se a entrada passar no teste, mas um download concluído continuar parado na fila, [verifique o caminho de importação](../guides/sonarr-stuck-importing.md).

**Testado em 12 de dezembro de 2026.** O Prowlarr 2.5.2.5491 retornou cinco resultados para *Sintel*, cada um marcado com 100 seeders. O Radarr encontrou os mesmos cinco pelo Prowlarr. O feed sincronizado passou nos testes no Sonarr 4.0.20.3014 e no Radarr 6.3.0.10514. O teste usou o feed ao vivo do Real-Debrid por meio de um relay local que forneceu a chave de teste. Ambas as URLs retornaram suas capacidades Torznab. Não fizemos uma busca no TorBox nem enviamos um download.
