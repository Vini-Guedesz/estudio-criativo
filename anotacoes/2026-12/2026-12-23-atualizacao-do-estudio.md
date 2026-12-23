# Atualização do estúdio: ícones, estilos, brand kit, design de site e bibliotecas

> Data: 2026-12-23 · Projeto: estúdio (o modelo inteiro)

- **Pedido:** atualizar o estúdio antes de começar: skill de ícones de marca, mais estilos para a identidade visual, bibliotecas em dia e o Brand Kit do Open Design encaixado sem bagunça. Depois: instalar o resto dos programas, menos o Codex, e uma skill de web design que se complete com o brand kit.
- **Feito:**
  - Skill `icones-de-marca` + `scripts/design/icones.py` (adaptar, conferir, folha); campo `icone` no `marca.json` do modelo; pasta `identidade/icones/`.
  - 11 fichas em `03-referencias/estilos/` (total 27), já ligadas ao gerador de post, com a seção "Na identidade visual".
  - Skill `brand-kit` + `scripts/design/brandkit.py` (prancha 3x3); original em `references/brandkit-original.md`; crédito no `TERCEIROS.md`; pasta `identidade/brand-kit/`.
  - Skill `design-de-site` + `scripts/design/sitekit.py` (kit do site a partir do `marca.json`, do logo e dos ícones); tipo de peça `sites` no `peca.py`; `render.py` com `desktop`, `celular` e `--pagina-inteira`. Entrega o design, não o site programado.
  - Regras novas no `AGENTS.md`: skills em corrente e documentação junto com a mudança.
  - Instalador do Windows: opção `-SemCodex`; põe o Claude Code no PATH (o instalador oficial não pôs); lista de agentes com um item só não quebra mais o `npx skills add`.
  - Instalados: FFmpeg, Claude Code, EffectCraft 0.27.0, Inkscape 1.4.4, PhotoCraft 0.24.6, IA de áudio com CUDA (torch 2.11), 56 efeitos sonoros e as skills externas (HyperFrames, Remotion, transições, watch, humanizer, design da Anthropic).
  - Node 26 e uv 0.14 instalados; `package-lock.json` e `uv.lock` atualizados; `.venv` com o extra `design` e o Chromium do Playwright.
  - `vetorizar.py` ajustado ao vtracer 1.0. Fonte de título com um peso só agora é usada no post e no logo, em vez de cair na Inter ou dar erro.
  - Atalho `.claude/skills` criado (não existia).
- **Decisões:**
  - O brand kit é montado por código com o logo e as cores aprovados; IA de imagem só para explorar clima, porque ela redesenha o logo.
  - A skill irmã `brand-extract` ficou de fora: depende do aplicativo Open Design.
  - `@dicebear/core` fica na linha 9: a coleção de avatares exige a 9.
- **Verificação:** `scripts/testar.py` completo (51 de 51); corrente marca → ícones → kit do site → página → brand kit provada com uma marca de demonstração, já apagada; e imagens da folha de ícones, do brand kit e de 6 estilos de post abertas e conferidas numa marca temporária, já apagada. Sem conferir: scripts de som e legenda com arquivo real (só o carregamento das bibliotecas).
- **Próximo:** os roteiros 1 (perfil e memória), 3 (referências) e 4 (marca). O `npm audit` aponta falhas no `domutils`, usado pelo SVGO; só afeta SVG malicioso de fora, e a correção oferecida é voltar o SVGO à versão 3.
