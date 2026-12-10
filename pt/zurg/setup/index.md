# Configuração {#setup}

O instalador binário é o caminho mais curto no Linux, macOS e Windows. O Docker continua disponível em um host Linux quando um contêiner faz mais sentido. O Docker Desktop no macOS e no Windows roda os contêineres em uma VM, então o mount não aparece no Finder ou no Explorer e o rex não consegue acessar o zurg: use o binário nesses casos.

## Instaladores de uma linha só {#one-line-convenience-installers}

Os instaladores baixam a versão nightly para patrocinadores. Torne-se patrocinador no [gatekeeper](https://gatekeeper.debridmediamanager.com/) primeiro. Isso libera o acesso para a sua conta do GitHub.

Para uma instalação nova para patrocinadores, escolha o comando do seu sistema:

+++ Linux e macOS
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.sh | bash
```
+++ Docker no Linux
```bash
curl -fsSL https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install-docker.sh | bash
```
+++ Windows
No PowerShell:
```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```
+++

O bootstrap verifica os pré-requisitos da plataforma, faz login no GitHub para liberar o acesso de patrocinador, baixa a build correspondente e executa o seletor de provedores. Binários e configurações existentes são preservados. Cada guia abaixo também mantém o caminho manual completo.

- [Linux](linux.md)
- [Docker](docker.md) (hosts Linux)
- [Unraid](unraid.md) (template público do Real-Debrid)
- [macOS](macos.md)
- [Windows](windows.md)

Depois que o zurg estiver instalado, [Provedores](../providers/index.md) explica como apontá-lo para uma conta.
Há uma página por serviço, com a credencial, a entrada no `config.yml` e o que aquele serviço faz de diferente. Essas páginas foram escritas para Docker. Em uma instalação por binário, a entrada do `config.yml` do provedor e os passos do Dashboard são os mesmos. O comando `./zurg service restart` (`.\zurg.exe service restart` no Windows) substitui `docker compose restart zurg`, e a linha `docker compose run --rm zurg setup` vira `./zurg setup` (`.\zurg.exe setup` no Windows), com as mesmas flags, exceto `--no-service --skip-downloads --mount-path /zurg_mnt/zurg` que são próprias do contêiner. Uma flag `--…-file` passa a apontar para um arquivo na sua máquina, em vez de um arquivo em `/config`.
