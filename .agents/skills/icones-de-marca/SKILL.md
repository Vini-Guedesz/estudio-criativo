---
name: icones-de-marca
description: Criar ícones para uma marca do estúdio - símbolo ou app icon, favicon, conjunto de ícones próprios (serviços, categorias, destaques do Instagram, site, app, vídeo) e adaptação de bibliotecas abertas ao traço da marca. Usar quando o pedido falar em ícone, icon, iconografia, pictograma, favicon, ícone de app, capa de destaque, ou quando a identidade visual precisar de ícones coerentes com o logo e o estilo escolhido.
---

# Ícones de marca: uma família, não uma coleção

> Data: 2026-12-22 · Tipo: guia · Status: vigente

**Resumo:** como criar ícones que parecem da mesma marca. Primeiro a especificação (grade, traço, cantos), depois três ícones de prova, depois o resto do conjunto, sempre conferido por script e visto em tamanho pequeno. O que cada estilo pede está em [references/icones-por-estilo.md](references/icones-por-estilo.md).

## Qual é o pedido

| Pedido | O que entregar | Onde fica |
|---|---|---|
| Símbolo da marca (o ícone do logo) | 3 a 5 conceitos em SVG | `identidade/logo/conceitos/`, pelo `setup/4-marca.md`, passo 5 |
| Ícone de app e favicon | o símbolo simplificado, sem texto | `identidade/logo/` |
| Conjunto de ícones (serviços, site, vídeo) | SVGs de mesma especificação | `identidade/icones/` |
| Capas de destaque do Instagram | ícone do conjunto no centro de 1080x1920 | peça do tipo `stories` |
| Logo de outra empresa ("aceitamos Pix", redes) | o arquivo oficial, sem redesenhar | `assets/` da peça |

## Conjunto de ícones, passo a passo

### 1. Partir da marca

Leia `identidade/briefing.md`, o `marca.json` (campo `estilo`), a ficha do estilo e o logo. Os ícones herdam do logo o que ele tem de mais marcante: espessura, canto, corte ou ângulo. Marca sem direção visual: antes, a skill `referencias-e-estilos`.

### 2. Fechar a lista

Liste os ícones com o significado de cada um e onde vão aparecer. Junte os repetidos. Prefira o objeto que o público já reconhece e deixe a metáfora original para um ou dois ícones de destaque.

### 3. Definir a especificação

Grave em `icone` no `identidade/design-tokens/marca.json`:

| Campo | Partida | O que muda na sensação |
|---|---|---|
| `grade` | 24 | tamanho do quadro: `viewBox="0 0 24 24"` |
| `traco` | 2 | 1,5 delicado · 2 neutro · 2,5 ou mais, forte |
| `ponta` | round | round é amigável, butt é técnico, square é firme |
| `juncao` | round | round é macia, miter é afiada |

- **Área viva de 20 px** dentro dos 24, com 2 px de respiro de cada lado.
- **Formas-guia** para o peso visual ficar igual: círculo de 20, quadrado de 18, retângulo deitado de 20x16 e em pé de 16x20.
- Contorno **ou** preenchido no mesmo conjunto. Os dois só quando o preenchido significa "ativo".

### 4. Provar com três

Desenhe três ícones de formas bem diferentes (um redondo, um reto, um complexo). Gere a folha, abra a imagem, compare com o logo e mostre ao dono. **Só faça o resto depois do ok.**

### 5. Desenhar o conjunto

SVG à mão por código, com o acabamento no Inkscape. Regras do arquivo:

- `stroke="currentColor"` e `fill="none"` no `<svg>`: o ícone assume a cor de onde for usado.
- Coordenadas em números inteiros ou meios, para a linha sair nítida.
- Atributos, nunca `style=""`. Sem texto, filtro ou imagem embutida.
- Espaço entre dois traços de pelo menos 2 px. Mais apertado que isso, fecha em 16 px.
- O alinhamento final é a olho: triângulo de "play" vai um pouco para a direita do centro matemático.
- Nome em minúsculas pelo significado, não pelo desenho: `entrega.svg`, não `caminhao.svg`.

### 6. Usar biblioteca aberta, quando fizer sentido

Setas, menu, busca e fechar não precisam ser reinventados. Instale só a escolhida, por exemplo `npm install lucide-static --prefix scripts/design`.

| Biblioteca | Pacote | Licença | Serve para |
|---|---|---|---|
| [Lucide](https://lucide.dev) | `lucide-static` | ISC (parte MIT, do Feather) | contorno neutro, grade 24 e traço 2 |
| [Tabler](https://tabler.io/icons) | `@tabler/icons` | MIT | contorno, a variedade maior; grade 24 e traço 2 |
| [Phosphor](https://phosphoricons.com) | `@phosphor-icons/core` | MIT | vários pesos prontos, de fino a preenchido; a grade é outra (256) |
| [Simple Icons](https://simpleicons.org) | `simple-icons` | CC0 no pacote | logos de outras empresas; cada marca tem regras próprias |

- Uma biblioteca por marca. Misturar duas aparece na hora.
- `icones.py adaptar` põe traço, ponta, junção e cor da marca. Ele não redesenha: para ter personalidade, mude também a forma (um corte, um ponto, um canto igual ao do logo).
- **Ícone de biblioteca nunca vira o logo:** qualquer concorrente pode usar o mesmo.
- Logo de terceiro não se adapta nem se redesenha. Confira as regras da empresa dona.

### 7. Conferir e entregar

1. `uv run scripts/design/icones.py conferir --marca <marca>`: tudo ok.
2. `uv run scripts/design/icones.py folha --marca <marca> --saida 04-marcas/<marca>/identidade/icones/folha.png`: abra e veja em 16 px e nos três fundos.
3. **Teste do borrão:** semicerre os olhos. Um ícone mais escuro ou maior que os vizinhos precisa de ajuste.
4. **Teste do nome:** mostre sem legenda. Se a pessoa não disser o que é, troque a metáfora.
5. Escreva `identidade/icones/ICONES.md`: nome, significado, onde usar, origem (próprio ou biblioteca) e licença.
6. Registre a escolha no `06-metodo/escolhas.md`.

## Ícone de app e favicon

- Só o símbolo. Nome da marca não se lê em 32 px.
- App: 1024x1024, fundo cheio e sem transparência, desenho dentro dos 80% centrais. O sistema arredonda os cantos; não arredonde no arquivo.
- Favicon: redesenhe para 16 px com menos detalhe, em vez de só reduzir.
- `uv run scripts/design/logo.py folha` mostra o símbolo em 64, 32 e 20 px.

## Ícone em site

Os mesmos SVGs de `identidade/icones/` entram no kit do site e nas páginas (skill [design-de-site](../design-de-site/SKILL.md)). Em botão e lista, 20 a 24 px ao lado do texto; sozinho e clicável, área de toque de 44 px.

## Ícone em vídeo

- Exporte por partes (um `<path>` por elemento) para cada peça poder se mover.
- Entrada que combina com contorno: a linha se desenha. Com preenchido: escala com a mola do [regras.md](../../../06-metodo/regras.md).
- Em 1080 px de largura, ícone de apoio com pelo menos 96 px.

## Onde erra

- Traços de espessuras diferentes, por escalar o SVG em vez de redesenhar.
- Detalhe demais: se some em 24 px, saia com ele.
- Metáfora batida como símbolo da marca (lâmpada para ideia, globo para "digital").
- Texto dentro do ícone.
- Ícone sem rótulo numa função que o público não conhece.
