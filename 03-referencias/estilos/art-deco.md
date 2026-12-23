# Art déco

> Data: 2026-12-22 · Tipo: estilo · Status: vigente

**Resumo:** geometria simétrica, linhas verticais, leques e raios de sol, com metal sobre cor profunda. Passa glamour, precisão e ocasião especial.

## Como reconhecer

- Simetria quase total, com um eixo central claro.
- Raios de sol, leques, chevrons, zigue-zagues e degraus.
- Linhas finas paralelas, em grupos de duas ou três.
- Molduras com cantos recortados ou em degrau.
- Letras geométricas e verticais, às vezes com contraste forte entre traço grosso e fino.

## Paleta

| Papel | Hex |
|---|---|
| Fundo | verde-garrafa #0F3B36, azul-noite #14213D ou creme #F3EAD7 |
| Metal | latão #C8A04D ou cobre #B87348 |
| Texto | creme #F3EAD7 no escuro, #1B1B1B no claro |
| Apoio | coral #E07A5F ou rosa-antigo #D9A5A0 |

Exemplos de partida. A paleta final sai da marca (`identidade/design-tokens/marca.json`).

## Tipografia

Limelight ou Poiret One só em títulos curtos e grandes. Josefin Sans em caixa alta espaçada para o apoio. Poiret One é fina: no celular, use acima de 80 px.

## Forma, composição e textura

- Composição centrada, em faixas verticais ou dentro de moldura.
- Padrão de leques ou escamas como fundo, em contraste baixo.
- Ouro como cor chapada ou degradê curto, sem textura de purpurina.

## Na identidade visual

- **Logo:** monograma ou símbolo simétrico dentro de octógono, leque ou arco.
- **Ícones:** traço fino de 1,5, junção reta, linha dupla como assinatura.
- **Padrão:** o leque do símbolo repetido vira papel de embrulho, fundo de story e verso de cartão.

## Movimento

- Abertura em leque ou cortina, sempre a partir do eixo central.
- Linhas que se desenham dos dois lados ao mesmo tempo.
- Ritmo elegante, sem quique.

## Som

Jazz de salão, metais com surdina, piano. Efeitos de brilho metálico curto.

## Combina com / evite

| Combina com | Evite quando |
|---|---|
| bares, hotéis, joias, perfumes, confeitaria fina, eventos | marcas informais, tecnologia, comunicação do dia a dia com muito texto |

## Como fazer no estúdio

- **SVG por código:** o raio de sol é uma linha repetida com `rotate`; o leque são arcos concêntricos.
- **CSS:** canto em degrau com `clip-path: polygon(...)`; linha dupla com `border-style: double`.
- **Post:** o gerador usa o modelo escuro. Moldura e leque pedem HTML com `render.py`.

## Para buscar referências

"art deco branding", "art deco pattern", "art deco poster 1920s", "sunburst logo". Cassandre é um cartazista do período que vale estudar.

Leituras usadas nesta ficha: [Fabrik](https://fabrikbrands.com/branding-matters/branding/art-deco-logo-design-art-deco-branding/) · [Adobe Express](https://www.adobe.com/uk/express/learn/blog/all-about-art-deco) · [The Art Story](https://theartstory.org/amp/movement/art-deco/).

## Armadilhas

- Virar convite de festa do Gatsby: use um motivo só, não todos.
- Linhas finas demais, que somem no celular.
- Dourado sobre branco: não tem contraste para texto.

## Exemplos salvos
