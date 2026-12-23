---
name: design-de-site
description: Web design no estúdio - desenhar a cara de um site ou landing page de uma marca (estrutura das páginas, direções da página inicial, telas de computador e celular, kit de design do site), usando o brand kit, os ícones e o texto já aprovados. Usar quando o pedido falar em design de site, web design, layout de site, landing page, página de vendas, página inicial, wireframe, mockup de site, redesenhar um site ou kit de design para site. Entrega o visual para aprovar ou passar a quem programa; não publica nem programa o site.
---

# Design de site: da marca às telas

> Data: 2026-12-23 · Tipo: guia · Status: vigente

**Resumo:** como o estúdio desenha um site. A identidade aprovada vira um kit de design do site, o kit vira duas ou três direções da página inicial, e a escolhida vira as telas de computador e celular. O HTML daqui é o meio de desenhar com precisão; a entrega são as telas, não o site no ar.

## A corrente de skills

Cada etapa usa o que a anterior aprovou. Nada é refeito aqui.

| Entra | Vem de | Usado para |
|---|---|---|
| Público, posicionamento, voz | `identidade/briefing.md` e `plataforma.md` (`setup/4-marca.md`) | decidir páginas, seções e tom |
| Estilo e referências | [referencias-e-estilos](../referencias-e-estilos/SKILL.md) | direção visual |
| Logo, cores, fontes, padrão, aplicações | [brand-kit](../brand-kit/SKILL.md) | kit de design do site |
| Ícones | [icones-de-marca](../icones-de-marca/SKILL.md) | serviços, navegação, listas |
| Texto da página | [copy-redes](../copy-redes/SKILL.md) para a voz e as chamadas | conteúdo real nas telas |
| Regras finas de interface | [ui-para-video](../ui-para-video/SKILL.md), seção 3 | hierarquia, estados, formulários |

E devolve: as telas aprovadas servem de aplicação digital no brand kit (`brandkit.py --aplicacao <tela.png>`) e de cena em vídeo (`ui-para-video` e `animacao-saas`).

Marca sem identidade aprovada: comece pelo `setup/4-marca.md`. Site de marca que já existe: capture o atual com `uv run scripts/referencias.py capturar <url>` e pergunte o que fica.

## Passo a passo

### 1. Combinar o pronto

Pergunte uma vez, só o que o briefing não responder: quantas páginas, qual é **a** ação que o visitante deve fazer e quem vai programar depois. Crie a peça: `uv run scripts/peca.py nova site "tema" --marca <marca>`. Ela fica em `04-marcas/<marca>/sites/`, com `paginas/` para o HTML.

### 2. Estrutura antes de aparência

No `README.md` da peça, liste as páginas e, em cada uma, as seções na ordem. Cada seção responde a uma pergunta do visitante:

| Pergunta | Seção que costuma responder |
|---|---|
| Onde estou e isto é para mim? | abertura |
| O que ganho? | benefício ou demonstração |
| Dá para confiar? | prova real: casos, números, clientes |
| Como funciona e quanto custa? | etapas, planos |
| E se...? | dúvidas |
| O que faço agora? | chamada final e contato |

Só entram as que o negócio precisa. Sem prova real, não há seção de prova: anote o que o dono precisa conseguir. O texto vai para o `copy.md`, e o dono aprova a estrutura aqui.

### 3. Kit de design do site

`uv run scripts/design/sitekit.py --marca <marca>` lê os mesmos arquivos do brand kit e grava em `identidade/site/`:

- `kit.css`: cores por função (com contraste conferido), escala de texto que se ajusta do celular ao computador, espaços, botões, campos, cartões e faixa.
- `kit.png`: a folha para o dono ver.

Abra a folha e confira. Cor ou fonte errada se corrige no `marca.json`, e o brand kit e o kit do site são gerados de novo juntos.

### 4. Duas ou três direções da página inicial

Mostre só a abertura e a seção seguinte, com o mesmo texto em todas. As direções precisam diferir na **ideia**, não na cor: quem conduz (foto, letra, produto, ilustração), como a página se organiza e qual é o elemento que fica na memória.

Antes de desenhar, escreva cada direção em três linhas: a ideia, a organização e o elemento marcante. Se ela serviria para qualquer empresa do ramo, troque.

Renderize com `scripts/design/render.py` (`--tamanho desktop` e `--tamanho celular`), abra as imagens e só então mostre. Registre a escolha no `06-metodo/escolhas.md`.

### 5. Páginas completas

Cada página é um HTML em `paginas/`, com `<link rel="stylesheet" href="../../../identidade/site/kit.css">` e o CSS próprio depois. Cores, letras e espaços sempre pelas variáveis do kit. Botão ou campo novo que se repete vira pedido de ajuste no `sitekit.py`.

Para cada página, computador e celular:

```
uv run scripts/peca.py rascunho <peça> png --extra inicial-desktop
uv run scripts/design/render.py <peça>/paginas/inicial.html --tamanho desktop --pagina-inteira --saida <caminho que o comando acima deu>
```

Repita com `celular`. O render avisa quando a página vaza de lado.

### 6. Conferir

- **Celular primeiro:** a abertura diz o que é e mostra a ação sem rolar. Alvos de toque com 44 px ou mais.
- **Cinco segundos:** quem vê a abertura sabe o que a marca faz e para quem.
- **Sem o logo:** ainda parece desta marca? Se não, falta usar o que o brand kit tem de próprio.
- **Uma ação principal por tela.** O botão diz o que acontece: "Agendar visita", não "Saiba mais".
- **Conteúdo real:** nenhum depoimento, número, cliente ou selo inventado. O que falta aparece marcado como "a definir" e listado para o dono.
- **Estados:** com o mouse em cima, foco do teclado, erro de formulário e menu aberto no celular.
- **Lado a lado com o brand kit:** mesma mão?

### 7. Entregar

O dono aprova e `uv run scripts/peca.py aprovar <arquivos>` copia para `final/`. Quem for programar recebe as telas, o `kit.css`, as fontes, os ícones em SVG e o HTML de `paginas/` como referência de medida.

## O que faz parecer pronto de fábrica

Evite por padrão; use só quando a marca pedir:

- Abertura com texto à esquerda e imagem à direita, sem motivo.
- Três cartões iguais com ícone, título e frase. Se são comparáveis, tabela; se são sequência, etapas; se um importa mais, dê tamanho a ele.
- Rótulo miúdo em maiúsculas em cima de cada título.
- Uma palavra do título em outra cor ou em itálico.
- Numeração 01, 02, 03 em coisas que não têm ordem.
- Tudo dentro de caixas arredondadas com a mesma sombra.
- Cada seção surgindo ao rolar. Um momento de movimento bem feito vale mais.
- Foto genérica de equipe sorrindo.

Gaste a ousadia em um lugar só e deixe o resto quieto.

## Base

Princípios adaptados da skill `frontend-design`, da Anthropic (Apache 2.0, crédito no [TERCEIROS.md](../../../TERCEIROS.md)), reescritos para o método do estúdio.
