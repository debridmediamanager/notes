# zurg

O zurg junta suas contas de debrid e sua biblioteca de Usenet em uma pasta virtual. O seu player lê o vídeo enquanto ele toca, então um filme de 60 GB não precisa de 60 GB de espaço em disco local.

## Configuração {#setup}

[Escolha sua configuração](../guides/choose-your-setup.md) se você está decidindo onde rodar o zurg. O [guia de instalação](setup/index.md) cobre os instaladores e o que você precisa para cada plataforma.

- **Em um computador** — [Linux](setup/linux.md), [macOS](setup/macos.md) ou [Windows](setup/windows.md)
- **Em um contêiner** — [Docker no Linux](setup/docker.md) ou [Unraid](setup/unraid.md)
- **Em um celular ou TV** — [zurg+rex para Android e Google TV](guides/android.md)

## Provedores {#providers}

[Adicione uma conta](providers/index.md) durante a configuração, no painel ou em `config.yml`. Escolha seu serviço para as credenciais e configurações.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) ou [Offcloud](providers/offcloud.md)
- **Usenet** — [Seu próprio servidor de notícias](providers/usenet.md) ou [Usenet hospedado pela TorBox](providers/torbox-nzb.md)

Para os limites da conta e os servidores de notícias incluídos, veja [limites da TorBox](providers/torbox-limits.md), [servidor de notícias da TorBox](providers/torbox-news-server.md) e [servidor de notícias da ElfHosted](providers/elfhosted-news-server.md).

## Guias {#guides}

[Navegue por todos os guias do zurg](guides/index.md) ou escolha uma tarefa.

- **Assistir** com o [Plex Media Server](guides/plex.md), o [rex e os apps do Plex](../rex/with-zurg.md), o [Jellyfin](guides/jellyfin.md) ou o [Stremio](guides/stremio.md).
- **Automatizar pedidos** com o [Sonarr e o Radarr](guides/index.md#automation), a [lista de desejados do DMM](guides/dmm-wanted.md) ou o [Seerr](guides/acquisition.md).
- **Organizar arquivos** em [`__magic__`](guides/magic.md) ou [renomear um release](guides/renaming.md).

## Migrando {#migrating}

[Compare servidores de mídia](compare.md) ou [planeje uma migração para o zurg](migrate/index.md). Verifique o que acontece com os caminhos dos arquivos, o histórico de exibição e os pôsteres personalizados antes de trocar.

## Referência {#reference}

O [referência do zurg](reference/index.md) cobre a [configuração](reference/config.md), os [comandos](reference/cli.md), as [tags](reference/tags.md), o [servidor MCP](reference/mcp.md), a [identidade de saída](reference/outbound-identity.md) e o [changelog](reference/changelog.md).

| Endereço da biblioteca | Para que usar |
|---|---|
| `/dav/` | Clientes WebDAV e montagens rclone |
| `/http/` | Navegar pela biblioteca em um navegador web |
| `/infuse/` | WebDAV para o Infuse |
| `/strm/` | URLs assinadas dentro de arquivos `.strm` |

## Internos {#internals}

[Explore os componentes internos do zurg](internals/index.md) para arquitetura, medições de desempenho, protocolos de cliente e testes.

[Baixar zurg](https://zurg.debridmediamanager.com/pt/download.html) · [Patrocinar](https://gatekeeper.debridmediamanager.com/) · [Obter ajuda](../guides/remote-help.md)
