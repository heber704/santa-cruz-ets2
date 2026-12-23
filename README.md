# Santa Cruz | Euro Truck Simulator 2

Pinturas da Viação Santa Cruz para o **Scania Touring HD**, o **MAN Lion’s Coach** e o **Volvo 9700 DD**. A coleção requer a DLC **Coaches**. Cada arquivo inclui uma pintura para a carroceria indicada.

[Downloads](#downloads) · [Instalação](#instalação) · [Galeria](#galeria) · [Suporte](#suporte)

## Downloads

Confira o comprimento e o número de eixos na oficina antes de baixar. Cada carroceria usa uma cabine diferente.

| Prefixo | Ônibus | Versão 1.0 |
| --- | --- | --- |
| [41527](scania/41527/README.md) | Scania Touring HD · 12,9 m · 4×2 (2 eixos) | [Baixar](https://github.com/heber704/santa-cruz-ets2/releases/download/41527-v1.0/Santa_Cruz_41527_Touring_129_4x2_1.0.scs) |
| [41528](scania/41528/README.md) | Scania Touring HD · 13,7 m · 6×2/4 (3 eixos) | [Baixar](https://github.com/heber704/santa-cruz-ets2/releases/download/41528-v1.0/Santa_Cruz_41528_Touring_137_6x2_1.0.scs) |
| [41529](man/41529/README.md) | MAN Lion’s Coach · 12,1 m · 4×2 (2 eixos) | [Baixar](https://github.com/heber704/santa-cruz-ets2/releases/download/41529-v1.0/Santa_Cruz_41529_MAN_Lions_Coach_121_4x2_1.0.scs) |
| [41530](man/41530/README.md) | MAN Lion’s Coach · 13,9 m · 6×2/4 (3 eixos) | [Baixar](https://github.com/heber704/santa-cruz-ets2/releases/download/41530-v1.0/Santa_Cruz_41530_MAN_Lions_Coach_139_6x2_1.0.scs) |
| [41531](volvo/41531/README.md) | Volvo 9700 DD · 14,4 m · 6×2/4 (dois andares, 3 eixos) | [Baixar](https://github.com/heber704/santa-cruz-ets2/releases/download/41531-v1.0/Santa_Cruz_41531_Volvo_9700_DD_144_6x2_1.0.scs) |

**Compatibilidade declarada nos cinco pacotes** · ETS2 1.61.x e 1.62.x. Use o arquivo `.scs` da tabela. O ZIP do código-fonte contém a coleção inteira.

## Instalação

1. Feche o jogo e retire da pasta de mods as cópias anteriores do mesmo prefixo.
2. No Windows, copie o arquivo `.scs` sem extrair para `Documentos\Euro Truck Simulator 2\mod`.
3. Abra o **Gerenciador de Mods**, ative a pintura e confirme.
4. Na oficina, escolha a carroceria da tabela, aplique a pintura e confira os acessórios.

### Scania Touring HD

O [41527](scania/41527/README.md#interior) tem 53 poltronas e o [41528](scania/41528/README.md#interior) tem 57. Os dois trazem poltronas de couro preto com capas brancas, cortina preta e traseira fechada, vermelha por fora e preta por dentro. Os acessórios entram selecionados com a pintura, e as capas continuam no lugar se você trocar as poltronas ou as cortinas.

### MAN Lion’s Coach

O [41529](man/41529/README.md#interior) tem 48 poltronas e o [41530](man/41530/README.md#interior) tem 56. Os dois trazem poltronas pretas com capas brancas, cortina preta e traseira fechada, vermelha por fora e preta por dentro. Os acessórios entram selecionados com a pintura, e as capas continuam no lugar se você trocar as poltronas ou as cortinas.

### Volvo 9700 DD

O [41531](volvo/41531/README.md#interior) tem 79 poltronas em dois andares, de couro preto com capas brancas, cortina preta e traseira fechada. Os acessórios entram selecionados com a pintura, e as capas continuam no lugar se você trocar as poltronas ou as cortinas. É um projeto de ficção, porque a Santa Cruz não opera ônibus de dois andares.

### Portas

Cada arquivo traz um modelo próprio de portas, com as maçanetas pintadas. Ele substitui o modelo de portas daquele ônibus enquanto o mod estiver ativo, também em outras pinturas.

> [!NOTE]
> Os pacotes 1.0 do 41527, do 41528, do 41529 e do 41530 foram refeitos em 23/12/2026. Quem baixou qualquer um deles antes dessa data deve baixar de novo.

## Galeria

Abra uma das imagens para ver as quatro fotos, a ficha técnica e a matriz SVG do ônibus.

[![Scania Touring HD · 12,9 m · 4×2 · Santa Cruz 41527](https://raw.githubusercontent.com/heber704/santa-cruz-ets2/main/scania/41527/imagens/santa-cruz-41527.jpg)](scania/41527/README.md)

[![Scania Touring HD · 13,7 m · 6×2/4 · Santa Cruz 41528](https://raw.githubusercontent.com/heber704/santa-cruz-ets2/main/scania/41528/imagens/santa-cruz-41528.jpg)](scania/41528/README.md)

[![MAN Lion’s Coach · 12,1 m · 4×2 · Santa Cruz 41529](https://raw.githubusercontent.com/heber704/santa-cruz-ets2/main/man/41529/imagens/santa-cruz-41529.jpg)](man/41529/README.md)

[![MAN Lion’s Coach · 13,9 m · 6×2/4 · Santa Cruz 41530](https://raw.githubusercontent.com/heber704/santa-cruz-ets2/main/man/41530/imagens/santa-cruz-41530.jpg)](man/41530/README.md)

[![Volvo 9700 DD · 14,4 m · 6×2/4 · Santa Cruz 41531](https://raw.githubusercontent.com/heber704/santa-cruz-ets2/main/volvo/41531/imagens/santa-cruz-41531.jpg)](volvo/41531/README.md)

## Integridade

Para conferir a coleção completa, execute na raiz do repositório com Python 3.9 ou superior.

```sh
python validar.py
```

Para conferir apenas um download no PowerShell, abra a pasta do arquivo e use o nome correspondente.

```powershell
Get-FileHash .\Santa_Cruz_41528_Touring_137_6x2_1.0.scs -Algorithm SHA256
```

Compare o resultado com [SHA256SUMS](SHA256SUMS). O [validador](validar.py) também verifica CRC, manifesto, cabine, máscara e textura BC7. Essas verificações confirmam a integridade dos arquivos. A compatibilidade em jogo depende da versão e da configuração instalada.

## Suporte

Se a pintura não aparecer, confira a DLC, o comprimento e os eixos. Se o problema continuar, [abra um chamado](https://github.com/heber704/santa-cruz-ets2/issues/new) com o prefixo, a versão do ETS2, os mods ativos e uma captura da oficina.

[Arte e adaptação](adaptacao.md) · [Lançamentos](CHANGELOG.md) · [Releases no GitHub](https://github.com/heber704/santa-cruz-ets2/releases)

**Heber1Chinchete** · [@heber704](https://github.com/Heber704) · Base preparada no Holymod Studio.

Projeto independente de fã, sem vínculo oficial com Viação Santa Cruz, Scania, MAN, Volvo ou SCS Software.
