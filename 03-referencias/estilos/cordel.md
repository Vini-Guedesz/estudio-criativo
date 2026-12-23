# Cordel e xilogravura

> Data: 2026-12-22 · Tipo: estilo · Status: vigente

**Resumo:** figura entalhada em preto, de traço grosso e silhueta forte, herdeira dos folhetos do Nordeste. Passa raiz, narrativa e orgulho brasileiro.

## Como reconhecer

- Figuras chapadas em preto, com detalhes abertos em branco pelo entalhe.
- Contornos irregulares, com a marca da ferramenta.
- Bichos, plantas, festas, gente e seres fantásticos.
- Perspectiva simples: tudo de lado ou de frente.
- Papel colorido ou cru, com uma ou duas cores de tinta.

## Paleta

| Papel | Hex |
|---|---|
| Papel | cru #F1E4C8, rosa #F2B8B5, amarelo #F6D365 ou verde #BFD8B8 |
| Tinta | #141414 |
| Segunda cor | vermelho #C1272D ou azul #1B4F72 |

Exemplos de partida. A paleta final sai da marca (`identidade/design-tokens/marca.json`).

## Tipografia

Rye ou Alfa Slab One nos títulos curtos, Bitter no texto. Título de cordel pede frase, não uma palavra solta.

## Forma, composição e textura

- Uma cena central com título em cima, como capa de folheto.
- Moldura simples ou nenhuma.
- Falha leve de tinta nas áreas grandes de preto.

## Na identidade visual

- **Logo:** uma figura única entalhada que conte a origem da marca, com versão simplificada para tamanho pequeno.
- **Ícones:** preenchidos, com cortes brancos em forma de cunha.
- **Ilustração:** é o centro do sistema. Contratar um xilogravador é o melhor caminho para a arte final.

## Movimento

- Animação em poucos quadros (8 a 12 por segundo), como carimbo ou recorte.
- Figuras que balançam de lado e entram pela borda.
- Troca de cena como quem abre outro folheto.

## Som

Viola, rabeca, pífano, zabumba. Batida de carimbo e folha virando.

## Combina com / evite

| Combina com | Evite quando |
|---|---|
| comida regional, café, cachaça, turismo, festivais, educação, livros | a marca não tem ligação com esse universo, ou o tom é corporativo e neutro |

## Como fazer no estúdio

- **Do desenho ao vetor:** desenho em preto → `uv run scripts/design/vetorizar.py <png> --pb` → acabamento no Inkscape.
- **Falha de tinta:** textura granulada como máscara, em intensidade baixa.
- **Post:** o gerador usa o modelo bloco. A ilustração entra por HTML com `render.py`.

## Para buscar referências

"xilogravura cordel", "capa de cordel", "woodcut illustration". J. Borges é a referência central; o Iphan tem catálogos on-line. Estude e credite.

Leituras usadas nesta ficha: [Iphan, Mulheres na xilogravura](https://www.gov.br/iphan/pt-br/unidades-especiais/centro-nacional-de-folclore-e-cultura-popular/CatlogoOnlineMulheresnaxilogravuraSAP209.pdf) · [ESDI/UERJ, J. Borges e o design](https://www.esdi.uerj.br/assets/6b3d117c095bbdaa706bf7617099db50/99412757aa9757bb0d5ffc45a857fc09.pdf) · [Bem Paraná, capas de cordel](https://www.bemparana.com.br/noticias/brasil/livro-de-700-paginas-reune-centenas-de-capas-de-cordel/amp/).

## Armadilhas

- Copiar figuras de um artista: a obra tem autor.
- Caricatura do Nordeste (cacto, chapéu e sol sem motivo).
- Traço limpo demais: perde o entalhe.

## Exemplos salvos
