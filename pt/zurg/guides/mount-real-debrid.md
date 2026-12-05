# Como monto o Real-Debrid como um drive? {#how-do-i-mount-real-debrid-as-a-drive}

Use **zurg**. Ele mostra tudo da sua conta Real-Debrid como uma pasta. No Windows, ela aparece como o drive `Z:`. Dentro dela ficam `movies` e `shows`, já organizados. Plex, Jellyfin, um gerenciador de arquivos ou qualquer player abre os arquivos como se fossem de um disco comum. Nada é baixado antes. Cada arquivo é transmitido do Real-Debrid enquanto é lido. A versão pública do zurg é **gratuita para o Real-Debrid**. Ela baixa o rclone sozinha, então não há mais nada para configurar.

Os apoiadores recebem, em vez disso, as builds noturnas do zurg. Elas adicionam TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud e Usenet na mesma pasta. Também vem um instalador que faz todos os passos abaixo. Veja [Configuração](../setup/index.md) e [O que um patrocínio oferece](../../guides/sponsorship.md).

## O que você precisa {#what-you-need}

- Uma conta premium do Real-Debrid e o seu token de API. [Seu token de API do Real-Debrid](../../guides/real-debrid-api-token.md) mostra onde encontrá-lo.
- Um computador que fique ligado. Linux ou Windows 10 e 11 funcionam. Linux com Docker também.
- FUSE, que permite que um programa apareça como um drive. No Linux é o pacote `fuse3`. No Windows é o [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Instale o FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

O Plex ou o Jellyfin roda com outro usuário? Deixe os outros usuários lerem o drive uma vez:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Baixe o zurg e execute uma vez.** Use `linux-arm64` em vez de `linux-amd64` em uma máquina ARM.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

Na primeira execução, ele cria o `config.yml`, baixa o rclone para `bin/` e para com `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Adicione seu token e ative a montagem.** Abra o `config.yml` com `nano config.yml`. Troque `YOUR_RD_API_TOKEN_HERE` pelo seu token. Depois adicione estas duas linhas no final, cada uma em sua própria linha:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Crie a pasta e dê a posse dela para você:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Inicie o zurg.**

```bash
./zurg
```

Em um segundo terminal, `ls /mnt/zurg` lista `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` e `version.txt`. `ls /mnt/zurg/movies` lista seus filmes. Pare o zurg com `Ctrl+C`.

**5. Mantenha ele rodando.** Transforme o zurg em um serviço que inicia junto com o computador. Crie `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

A última linha mantém o zurg rodando quando você está desconectado.

+++ Windows

**1. Instale o WinFsp** em [winfsp.dev](https://winfsp.dev/rel/). Reinicie se o instalador pedir.

**2. Baixe o zurg e execute uma vez.** Baixe `zurg-v1.0.1-windows-amd64.zip` nas [releases do zurg](https://github.com/debridmediamanager/zurg-public/releases) e extraia em uma pasta sua, como `C:\zurg`. Abra o PowerShell nessa pasta:

```powershell
.\zurg.exe
```

Na primeira execução, ele cria o `config.yml`, baixa o `rclone.exe` para `bin\` e para com `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Substitua o `config.yml`** por este, com o seu token no lugar de `YOUR_RD_API_TOKEN`:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Mantenha as aspas em volta de `"Z:"` e mantenha `--links`. As [notas do zurg para Windows](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) explicam os dois.

**4. Inicie o zurg** pela sua própria área de trabalho, não por um serviço ou por uma sessão remota:

```powershell
.\zurg.exe
```

O drive `Z:` aparece no Explorer com `movies` e `shows`. Para iniciar o zurg quando você fizer login, siga [Rodando em segundo plano](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

No Linux com Docker, o repositório do zurg tem um arquivo compose que roda o zurg e o rclone lado a lado.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Troque `yourtoken` pelo seu token do Real-Debrid e salve. Depois:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

O último comando lista seus filmes. Quer outra pasta que não `/mnt/zurg`? Antes, mude-a na linha `/mnt/zurg:/data:rshared` do `docker-compose.yml`. Um contêiner que lê o drive, como o Plex, precisa dele com `rslave`, por exemplo `/mnt/zurg:/mnt/zurg:rslave`.

+++

No Mac, instale o macFUSE primeiro, como mostra [zurg no macOS](../setup/macos.md#step-1-install-macfuse). O drive fica então em `/Volumes/Zurg`.

## Usar o drive {#use-the-drive}

- **Plex ou Jellyfin**: adicione `movies` como uma biblioteca de filmes e `shows` como uma biblioteca de séries. [Uma biblioteca do Real-Debrid no Plex](../../guides/real-debrid-plex.md) explica o passo a passo no Plex.
- **Infuse, Kodi e outros players WebDAV** podem pular o drive e ler `http://<zurg's IP>:9999/dav/` diretamente.
- **O dashboard do zurg** fica em `http://localhost:9999/config/`.

O que você adicionar ao Real-Debrid pelo [DMM](../../dmm/index.md) ou por qualquer outro lugar aparece nas pastas sozinho.

## Quando algo está errado {#when-something-is-wrong}

| O que você vê | O que fazer |
|---|---|
| Log do zurg: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | O token está errado ou incompleto. Copie-o de novo em [real-debrid.com/apitoken](https://real-debrid.com/apitoken) e cole no `config.yml`. |
| Log do zurg: `Config failed to load` | O `config.yml` tem um erro de digitação. Um comum é uma linha colada grudada no fim da linha anterior. Cada configuração precisa ficar na sua própria linha. |
| O zurg roda, mas a pasta ou o drive fica vazio | Falta `rclone_enabled: true`. Sem ele, o zurg serve WebDAV e não monta nada. Adicione a linha e inicie o zurg de novo. |
| No Linux, o Plex vê uma pasta vazia | O Plex roda com outro usuário. Adicione `user_allow_other` em `/etc/fuse.conf`, como no passo 1, e reinicie o zurg. |
| No Docker, o container do Plex perde a pasta depois que o zurg reinicia | Dê a esse container a pasta com `rslave`, como explicado acima. |

Ainda travado? Pergunte no fórum **zurg-support** do [Discord](https://discord.com/invite/7u4YjMThXP). [Como obter ajuda](../../guides/remote-help.md) explica o que incluir.

## Perguntas {#questions}

### O zurg é gratuito? {#is-zurg-free}

Sim, para o Real-Debrid. A versão pública do zurg, a v1.0.1, é gratuita e cobre só o Real-Debrid. TorBox, os outros serviços debrid e Usenet estão nas builds noturnas para [patrocinadores](https://gatekeeper.debridmediamanager.com/).

### Os arquivos são baixados para o meu computador? {#do-the-files-download-to-my-computer}

Não. Os arquivos continuam no Real-Debrid. O player lê só a parte que está reproduzindo, como faria com um disco local.

### Preciso instalar o rclone? {#do-i-need-to-install-rclone}

Não. O zurg baixa o rclone na primeira execução e o inicia sozinho.

### Funciona com o TorBox? {#does-it-work-with-torbox}

Sim, nas builds noturnas para patrocinadores. Veja [TorBox com Jellyfin](torbox-jellyfin.md) ou [TorBox com zurg](../providers/torbox.md).

### Consigo assistir no Plex sem rodar o Plex Media Server? {#can-i-watch-it-in-plex-without-running-plex-media-server}

Sim, com o rex. É um servidor de mídia que não guarda nenhum arquivo, e todos os apps do Plex o veem como um servidor Plex. Veja [Assista sua biblioteca debrid no Plex na sua TV](../../rex/debrid-plex-tv.md).
