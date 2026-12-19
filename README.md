# Santa Cruz 41527 · ETS2 Coaches

**[Baixar V9.2 para Scania Touring](https://github.com/heber704/santa-cruz-ets2/raw/refs/heads/main/Santa_Cruz_41527_V92.scs)** · [Instalação](#instalação-no-windows) · [Histórico](CHANGELOG.md)

![Scania Touring 41527 na oficina, visto pela lateral direita e pela frente](scania-touring-v91.webp)

*Captura do ETS2 com a V9.1. A [V9.2](previa.png) mantém a composição e usa cinza mais escuro nas saias e no para-choque traseiro.*

A coleção adapta a pintura da Viação Santa Cruz aos ônibus oficiais da DLC Coaches. Cada carroceria recebe ajustes próprios para que portas, rodas e grades preservem a leitura do letreiro e do prefixo 41527.

## Modelos e downloads

| Ônibus | Carroceria | Disponibilidade |
| --- | --- | --- |
| Scania Touring | 12,9 m · 2 eixos | **[Baixar V9.2 (.scs)](https://github.com/heber704/santa-cruz-ets2/raw/refs/heads/main/Santa_Cruz_41527_V92.scs)** |
| Scania Touring | Demais configurações oficiais | Planejado |
| MAN Lion’s Coach | Todas as configurações oficiais | Planejado |
| Volvo 9700 DD | Todas as configurações oficiais | Planejado |

Cada arquivo atende à carroceria indicada. A lista de modelos segue a [apresentação da DLC pela SCS Software](https://blog.scssoft.com/2026/11/coaches-release-date-video-trailer.html).

## Instalação no Windows

1. Baixe o arquivo `.scs` e mantenha-o sem extrair.
2. Copie o arquivo para `Documentos\Euro Truck Simulator 2\mod`.
3. No Gerenciador de Mods, ative **Santa Cruz 41527 V9.2** e confirme a alteração.
4. Na oficina, selecione a pintura no Scania Touring de 12,9 m.

Se a pintura não aparecer, confira o modelo, a configuração de dois eixos e a versão do jogo. A V9.2 tem identificador próprio e pode ser instalada ao lado da V9.1.

## Dados técnicos da V9.2

| Item | Especificação |
| --- | --- |
| Jogo | Euro Truck Simulator 2 com a DLC Coaches |
| Versões declaradas no pacote | 1.61.x e 1.62.x |
| Textura | 4096 × 2048 pixels, DDS BC7 |
| Verificação | Integridade do pacote e 13 níveis de resolução conferidos |

A V9.1 foi conferida no jogo. A V9.2 passou pelas verificações de arquivo e ainda aguarda confirmação visual no ETS2. Para conferir o download, compare o SHA-256 com [SHA256SUMS](SHA256SUMS).

## Como verificar o pacote

Baixe o repositório completo e execute o comando abaixo na pasta extraída com Python 3.9 ou superior. O teste é opcional e usa apenas a biblioteca padrão.

```sh
python validar.py
```

O [script](validar.py) compara o SHA-256, verifica o CRC dos arquivos internos e segue a referência da pintura até a textura DDS. Ele também confere o formato BC7 e o tamanho dos 13 níveis de resolução.

## Do teste em pista à V9.2

![Vista traseira do Scania com a pintura V9.1 sob luz do sol no ETS2](santa-cruz-estrada-v91.webp)

Na V9.1, o sol deixava o cinza lateral quase tão claro quanto as letras brancas. Na V9.2, o degradê passa de `#A6A9AD` a `#85898E`. Os logotipos continuam em branco puro.

## Desenvolvimento

[Arte editável do Scania](Santa_Cruz_41527_V92.svg) · [Guia de adaptação](adaptacao.md) · [Histórico de versões](CHANGELOG.md)

## Créditos

**Heber1Chinchete** é o autor indicado no pacote. A base da pintura foi preparada no Holymod Studio. Este é um projeto independente de fã, sem vínculo oficial com a Viação Santa Cruz, a Scania ou a SCS Software.
