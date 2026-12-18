# rex

[rex](https://rex.debridmediamanager.com/pt/) é um servidor de mídia para os aplicativos oficiais do Plex. Uma fonte informa ao rex o que há na sua biblioteca e entrega os arquivos quando você aperta play. O rex é gratuito para uso pessoal. O [código-fonte](https://github.com/debridmediamanager/rex) é público sob a licença PolyForm Noncommercial.

Antes de instalar, [leia o FAQ](faq.md) ou veja [como fica uma biblioteca debrid no app do Plex na sua TV](debrid-plex-tv.md).

## Escolha uma fonte {#sources}

rex roda em Linux, macOS e Windows. Escolha o guia da fonte que fornece sua biblioteca.

- [Addons da comunidade](community-addons.md) trazem canais de IPTV, arquivos locais e vídeos da web.
- [Seu próprio app](any-source.md) envia os detalhes da biblioteca pela API de feed e serve os arquivos via HTTP.
- [Addons do Stremio](stremio.md) fornecem catálogos e streams pelo rex-stremio.
- [zurg](with-zurg.md) fornece uma biblioteca debrid ou Usenet.

Usando Docker no Linux? Os guias [seu próprio app](any-source.md#run-rex-in-docker) e [zurg](with-zurg.md#run-rex-in-docker) incluem exemplos de Compose.

## Execute o rex no Android {#run-rex-on-android}

- [rex para Android](android.md) executa o rex e seus addons em um celular, tablet ou TV box.
- [zurg+rex para Android e Google TV](../zurg/guides/android.md) conecta bibliotecas debrid e Usenet para apoiadores.

## Mova ou expanda sua biblioteca {#move-or-expand-your-library}

- [Migre do Plex para o rex](from-plex.md) e [traga seu histórico de exibição](import-watched.md)
- [Adicione TV ao vivo e um guia de canais](live-tv.md)
- [Adicione músicas para o Plexamp e os apps do Plex](music.md)
- [Crie coleções e selos de pôster com o Kometa](kometa.md)

## Compartilhe e reproduza {#share-and-play}

- [Compartilhe o rex com familiares e amigos](sharing.md)
- [Permita que os apps baixem diretamente do seu provedor](direct-download.md)

## Crie um addon {#build-an-addon}

[Aprenda como os addons do rex funcionam](addons.md), e depois crie um em Python.

- [Tutorial de vídeos caseiros](addon-home-videos.md)
- [Tutorial de música](addon-music.md)
- [Tutorial de IPTV](addon-iptv.md)

[Adicione legendas, extras, capítulos, coleções e playlists](addon-more.md) ao seu addon.
