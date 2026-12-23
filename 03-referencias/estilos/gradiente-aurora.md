# Gradiente aurora

> Data: 2026-12-22 · Tipo: estilo · Status: vigente

**Resumo:** manchas de cor desfocadas que se misturam como aurora boreal, com grão fino. Passa futuro, energia e fluidez.

## Como reconhecer

- Duas a quatro manchas de cor grandes e desfocadas.
- Transições sem borda, com grão por cima.
- Conteúdo em áreas calmas, claras ou escuras.
- Tipografia limpa.
- Movimento lento e contínuo do fundo.

## Paleta

| Papel | Hex |
|---|---|
| Fundo | quase branco #F8F7FC ou noite #0C0A1D |
| Manchas (2 a 4) | violeta #6C4DF6 · rosa #FF6FA3 · pêssego #FFB37A · turquesa #35D0C8 |
| Texto | #15122B no claro, #FFFFFF no escuro |

Exemplos de partida. A paleta final sai da marca (`identidade/design-tokens/marca.json`).

## Tipografia

Plus Jakarta Sans ou Manrope, nos títulos e no texto. Pesos 600 a 800 para segurar o fundo colorido.

## Forma, composição e textura

- Gradiente em um lugar por peça: fundo, faixa ou dentro do símbolo.
- Cores vizinhas no círculo cromático se misturam bem; opostas viram cinza no meio.
- Grão de 3 a 6% para evitar faixas.

## Na identidade visual

- **Logo:** precisa funcionar em uma cor só. O gradiente é uma versão, não a base.
- **Ícones:** traço 2 em cor sólida, ou forma cheia com o gradiente da marca.
- **Assinatura:** fixe a mesma combinação e o mesmo sentido do gradiente em tudo.

## Movimento

- Manchas à deriva em ciclo de 8 a 20 segundos.
- Texto entra por opacidade e deslocamento curto.
- O fundo muda de tom junto com o assunto.

## Som

Sintetizadores suaves, texturas longas, batida leve.

## Combina com / evite

| Combina com | Evite quando |
|---|---|
| inteligência artificial, aplicativos, fintech, bem-estar digital, música | artesanal, tradicional, impressão com poucas cores |

## Como fazer no estúdio

- **CSS:** três `radial-gradient` ou círculos com `filter: blur(120px)`, mais uma camada de ruído em SVG (`feTurbulence`).
- **Vídeo:** anime só a posição das manchas e exporte com taxa de dados alta; a compressão cria faixas.
- **Post:** o gerador usa o modelo limpo. O gradiente entra por HTML com `render.py`.

## Para buscar referências

"mesh gradient branding", "aurora ui", "grainy gradient poster". A Stripe é o exemplo mais citado.

Leituras usadas nesta ficha: [UX Collective](https://uxdesign.cc/aurora-ui-new-visual-trend-for-2021-c763a7daa7e2) · [Learn UI](https://learnui.design/blog/mesh-gradients.html) · [Kittl](https://www.kittl.com/article/gradient-graphic-design-trend).

## Armadilhas

- Roxo com azul: virou o uniforme das empresas de IA.
- Texto sobre a mistura de cores: o contraste muda de um ponto a outro.
- Gradiente em tudo.

## Exemplos salvos
