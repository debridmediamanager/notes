# Real-Debrid com um Raspberry Pi e uma NVIDIA Shield {#real-debrid-with-a-raspberry-pi-and-an-nvidia-shield}

Se o seu Pi já roda o Plex Media Server, rode o zurg nesse Pi. O Plex escaneia a pasta montada. O Shield roda o player do Plex. Deixe o Pi ligado enquanto você assiste.

Se o Shield roda o Plex Media Server, pare aqui. Um caminho como `/mnt/zurg/movies` no seu Pi pertence ao Pi. Ele não aparece automaticamente no seletor de pastas do Shield. O [guia do Plex para o Shield](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) explica o papel de servidor. Os passos abaixo cobrem o Pi como host e o Shield como player.

## Verifique o Pi antes de inserir um token {#check-the-pi-before-entering-a-token}

Use uma pasta nova em uma máquina rodando o [Raspberry Pi OS de 64 bits](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). Estes comandos assumem que você tem `curl` e `unzip`. Verifique o sistema primeiro.

```bash
uname -m
getconf LONG_BIT
```

Continue com este download se você vir `aarch64` e `64`. Um sistema de 32 bits precisa de outra versão. [Todas as versões públicas](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

O SHA-256 deste arquivo exato é `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Pare se for diferente.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

A versão deve ser `v1.0.2`. Na primeira inicialização, o zurg cria o `config.yml`, baixa o rclone e para na mensagem `Update ./config.yml with your Real-Debrid token, then rerun zurg.` Isso é um aviso de configuração.

## Conclua a configuração do servidor {#finish-the-server-setup}

1. Abra [Monte o Real-Debrid como um drive](../zurg/guides/mount-real-debrid.md) e escolha Linux. Faça o passo 1 para o FUSE. Você já tem o build ARM64, então pule o download do passo 2 e continue no passo 3. Mantenha seu token do Real-Debrid no Pi.
2. Antes de adicionar uma biblioteca, verifique se o usuário que roda o Plex consegue abrir um filme em `/mnt/zurg/movies`. Se a pasta estiver vazia, verifique o mount primeiro.
3. [Adicione as pastas de filmes e séries ao Plex](real-debrid-plex.md#3-add-the-folders-in-plex). No Shield, selecione esse servidor no player do Plex. Teste um filme com as suas faixas de áudio e legendas habituais.

**Cobertura dos testes, 12 de dezembro de 2026.** Verificamos o checksum da versão e executamos o binário ARM64 sob emulação ARM do Linux até a primeira inicialização. Ele gerou o arquivo de configuração de exemplo e baixou um binário ARM64 do rclone. O teste da pasta do Plex foi feito em uma máquina Linux separada. Não testamos um Pi físico, um Shield nem a reprodução em 4K. Esta verificação cobre a instalação até o prompt do token.
