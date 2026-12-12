# Teste o DMM Cast junto com o Debridio {#try-dmm-cast-alongside-debridio}

Se você usa o Debridio para encontrar streams quando abre um título, mantenha-o instalado enquanto testa o DMM Cast. O Cast permite escolher uma versão específica no DMM e encontrar essa escolha de novo no Stremio. Se o Debridio parar de retornar streams, você ainda vai precisar de um addon de descoberta funcionando para as buscas automáticas.

O exemplo abaixo usa Premiumize e Stremio Web. Se você usa o Nuvio, verifique se a sua versão aceita addons do Stremio antes de mudar sua configuração.

| O que você quer fazer | O que cuida disso |
| --- | --- |
| Navegar pelos títulos e apertar Play | Continue usando seu player atual. |
| Encontrar versões automaticamente quando abrir um título | Mantenha um addon scraper funcionando para a descoberta. O Cast pode oferecer alguns streams extras, mas não faz buscas no DMM de dentro do player. |
| Escolher uma versão específica | Pesquise no DMM, escolha a versão e aperte **Cast**. |
| Transmitir o arquivo | Seu provedor fornece o arquivo. Mantenha essa conta ativa. |

## Teste primeiro um provedor {#try-one-provider-first}

1. Abra a [lista de provedores e os passos de instalação](../dmm/stremio.md#set-it-up). Escolha **Premiumize** se esse for o seu provedor. Cada serviço tem seu próprio addon. Mantenha o endereço privado do addon fora de capturas de tela e mensagens.
2. Selecione **Install (web)** na página do provedor e depois **Install** no Stremio Web.
3. No DMM, abra um filme que você tem permissão para reproduzir. Escolha uma versão que já esteja disponível no Premiumize e pressione **Cast (PM)**.
4. Abra o mesmo filme no Stremio. Procure **DMM Cast PM (Yours)** entre os streams. Teste a reprodução e o avanço na barra de tempo antes de mudar sua configuração. Para uma série, confira também o número da temporada e do episódio.

![A página Cast do Premiumize com o endereço privado oculto](../assets/dmm-stremio/01-dmm-cast-page.webp)

![Escolhendo uma versão no DMM com Cast (PM)](../assets/dmm-stremio/03-dmm-cast-button.webp)

![O cast aparece entre os streams no Stremio](../assets/dmm-stremio/04-stremio-streams.webp)

## Verifique o resultado {#check-the-result}

- **Só aparece o atalho Cast.** Abra o título no DMM e envie um release para o Cast. Se o DMM não tiver nenhum release adequado, tente seu addon de descoberta.
- **A linha da biblioteca não aparece.** No Board do Stremio, procure por **DMM PM Movies** e **DMM PM TV Shows** para os envios e por **DMM PM Library** para os arquivos da sua conta. Se você escolheu **Without catalogs**, os streams continuam funcionando. Use a opção de instalação regular para obter as linhas.
- **A reprodução falha.** Tente o mesmo arquivo diretamente no seu provedor. Se também falhar, verifique a conta e o arquivo antes de mudar de addon. Se o arquivo reproduzir lá, confira se o addon é para esse provedor e veja [Solução de problemas do Cast](../dmm/stremio.md).

Para desfazer o teste, remova apenas o addon DMM Cast desse provedor nos addons instalados do seu player. Deixe seus arquivos na biblioteca do provedor. Você pode manter o Cast e um scraper separado juntos.

## Resumo em português

Mantenha o Debridio ou outro addon de busca enquanto testa o DMM Cast no Stremio. Se você usa Premiumize, escolha esse provedor no DMM e instale o DMM Cast. Mantenha o endereço do addon em segredo. No DMM, escolha uma versão disponível e clique em **Cast (PM)**. Abra o título no player e teste a opção **(Yours)** com um filme e um episódio. Para desfazer o teste, remova apenas o addon do player. Os arquivos continuam na conta do provedor.
