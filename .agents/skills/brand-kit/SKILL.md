---
name: brand-kit
description: Montar o brand kit de uma marca do estúdio - uma prancha 3x3 que apresenta logo, construção do símbolo, cores, tipografia, ícones, aplicações e imagem como um sistema só. Usar quando o pedido falar em brand kit, kit da marca, prancha de identidade, apresentação da identidade visual, manual resumido ou board da marca. Para criar o logo ou a direção visual do zero, começar por setup/4-marca.md e referencias-e-estilos.
---

# Brand kit: a identidade inteira numa imagem

> Data: 2026-12-22 · Tipo: guia · Status: vigente

**Resumo:** a prancha que mostra que a identidade funciona como sistema. É a última etapa da identidade visual, não a primeira: usa o logo, as cores, as fontes e os ícones já aprovados. Adaptada da skill `brandkit` do Open Design; o texto original, em inglês, está em [references/brandkit-original.md](references/brandkit-original.md).

## Onde ela entra

| Etapa | Quem cuida |
|---|---|
| Briefing, nome, direção visual | `setup/4-marca.md` e [referencias-e-estilos](../referencias-e-estilos/SKILL.md) |
| Logo | `setup/4-marca.md`, passo 5, e `scripts/design/logo.py` |
| Ícones | [icones-de-marca](../icones-de-marca/SKILL.md) |
| **Apresentar tudo junto** | **esta skill** → `identidade/brand-kit/` |
| Levar a identidade para o site | [design-de-site](../design-de-site/SKILL.md) → `identidade/site/` e `sites/` |

Falta alguma etapa? Diga qual e ofereça fazê-la antes. O gerador para se não houver logo ou se o `marca.json` ainda for o do modelo.

## Passo a passo

1. **Estratégia em cinco respostas**, tiradas do briefing: o que a marca representa, qual a metáfora central, como o logo a expressa, como o sistema vai do ícone ao cartaz e por que só ela poderia ter essa cara. Resposta fraca aqui aparece na prancha; resolva antes.
2. **Junte o material:** a frase da marca (aprovada, da `plataforma.md`), uma foto que siga a direção de imagem e, se houver, um mockup feito no PhotoCraft.
3. **Gere:** `uv run scripts/design/brandkit.py --marca <marca> --frase "..." --imagem <foto> --aplicacao <mockup>`. Sai em `identidade/brand-kit/brand-kit-v1.png`, depois v2, v3...
4. **Abra a imagem e confira** com a lista abaixo. Corrija a causa (logo, cor, ícone), não a prancha.
5. **Mostre ao dono.** Aprovado: registre na seção 8 do briefing e no `06-metodo/escolhas.md`, com a versão escolhida.

## Depois do brand kit: o site

O kit de design do site (`scripts/design/sitekit.py`) lê os mesmos arquivos da prancha: `marca.json`, logo e ícones. Mudou a identidade, gere os dois de novo. Quando houver uma tela de site aprovada, ela entra aqui como aplicação (`--aplicacao <tela.png>`).

## Os nove painéis

Logo · símbolo sobre a grade · tela digital · frase · cores · tipografia · aplicação física · imagem (sem foto, o padrão feito com o símbolo) · ícones (sem ícones, o símbolo em uma cor).

O ritmo importa: painéis calmos ao lado de painéis fortes. Para outro formato (2x3 de apresentação, 1x3 de faixa), salve com `--saida <arquivo.html>`, ajuste o HTML e renderize com `scripts/design/render.py`.

## Conferir antes de mostrar

- O símbolo é o mesmo em todos os painéis e se reconhece no menor deles.
- Uma cor domina; o destaque se repete em pelo menos três painéis.
- Pouco texto, e todo ele legível com a prancha reduzida a um terço.
- A foto tem a paleta e o clima da marca.
- Tampando o nome, ainda dá para saber de que tipo de marca se trata.

Logo com fundo próprio (um quadrado colorido) vira um bloco chapado nos painéis de uma cor: use um símbolo sem fundo.

## IA de imagem: só para explorar

O original gera a prancha inteira com IA de imagem. Aqui isso serve apenas para **explorar clima** antes da direção escolhida, com o modelo de prompt do texto original, e o resultado vai para `identidade/direcoes/`. A IA redesenha o logo, muda as cores e erra letras: imagem gerada nunca é o brand kit final.

## O que do original não vale aqui

- Fundo escuro e clima cinematográfico por padrão: a ficha de estilo da marca decide.
- Logo criado junto com a prancha: ele vem aprovado.
- Frase, endereço ou aplicação inventados: só entra o que existe ou o que o dono aprovou.
