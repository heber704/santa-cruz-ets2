# Santa Cruz | Euro Truck Simulator 2

Pinturas da Viação Santa Cruz adaptadas aos ônibus da DLC **Coaches**. Escolha o arquivo pelo modelo, comprimento e número de eixos do ônibus.

## Downloads

| Prefixo | Carroceria | Eixos | Download |
| --- | --- | --- | --- |
| [41527](scania/41527/) | Scania Touring HD · 12,9 m · 4×2 | Dois | [2.0 · ZIP](https://github.com/heber704/santa-cruz-ets2/raw/refs/heads/main/scania/41527/mod/Santa_Cruz_41527_Touring_129_4x2_2.0.zip) |
| [41528](scania/41528/) | Scania Touring HD · 13,7 m · 6×2/4 | Três | [1.0 · .scs](https://github.com/heber704/santa-cruz-ets2/releases/download/41528-v1.0/Santa_Cruz_41528_Touring_137_6x2_1.0.scs) |
| [41529](man/41529/) | MAN Lion’s Coach · 12,1 m · 4×2 | Dois | [1.0 · .scs](https://github.com/heber704/santa-cruz-ets2/releases/download/41529-v1.0/Santa_Cruz_41529_MAN_Lions_Coach_121_4x2_1.0.scs) |

## Instalação

1. **41527** — [Gere o arquivo .scs no seu PC](scania/41527/#instalação) com o ZIP e a DLC Coaches. Para o **41528** e o **41529**, baixe o `.scs` diretamente. Coloque apenas um `.scs` por prefixo em `Documentos\Euro Truck Simulator 2\mod`.
2. Ative a pintura no **Gerenciador de Mods** e confirme.
3. Na oficina, selecione o ônibus na configuração indicada e aplique a pintura.

No MAN 41529, escolha **Painel traseiro → Padrão, pintado** para exibir a arte traseira. [Ver configuração dos acessórios](man/41529/#acessórios).

Os três pacotes declaram compatibilidade com ETS2 1.61.x e 1.62.x. É preciso instalar a DLC Coaches.

## Galeria

Clique na imagem para abrir as quatro capturas, a ficha técnica e a arte editável de cada ônibus.

[![Scania Touring HD · 12,9 m · 4×2 · Santa Cruz 41527](scania/41527/imagens/santa-cruz-41527.webp)](scania/41527/)

[![Scania Touring HD · 13,7 m · 6×2/4 · Santa Cruz 41528](scania/41528/imagens/santa-cruz-41528.webp)](scania/41528/)

[![MAN Lion’s Coach · 12,1 m · 4×2 · Santa Cruz 41529](man/41529/imagens/santa-cruz-41529.webp)](man/41529/)

## Integridade

Com o repositório completo e Python 3.9 ou superior, execute na pasta principal.

```sh
python validar.py
```

O [validador](validar.py) confere o [SHA-256](SHA256SUMS), o CRC, a máscara da pintura e os 13 níveis da textura BC7. Para o 41527, a verificação inclui a base dentro do ZIP. A integridade do pacote não garante compatibilidade com a cabine instalada.

[Arte e adaptação](adaptacao.md) · [Lançamentos](CHANGELOG.md) · [Relatar um problema](https://github.com/heber704/santa-cruz-ets2/issues)

**Heber1Chinchete** · [@heber704](https://github.com/Heber704) · Base preparada no Holymod Studio.

Projeto independente de fã, sem vínculo oficial com Viação Santa Cruz, Scania, MAN ou SCS Software.
