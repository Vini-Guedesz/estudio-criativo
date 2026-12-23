# Créditos e licenças de terceiros

> Data: 2026-10-26 · Tipo: dados · Status: vigente

**Resumo:** o material de terceiros que está dentro deste repositório, de onde veio e sob qual licença. As ferramentas que o instalador baixa (Remotion, HyperFrames, FFmpeg, bibliotecas Python e Node, fontes) não vêm no repositório: os créditos delas estão no [README](README.md#créditos) e cada uma segue a própria licença.

## Conteúdo adaptado

### Kit 510 (kursku/skills): copy e redes sociais

- **Origem:** pacote `kit-510-ptbr`, pastas `01-conteudo-copy` e `09-redes-sociais`, de https://github.com/kursku/skills
- **Autor:** Cafe Code AI
- **Licença:** MIT (declarada no cabeçalho de cada skill do pacote)
- **Onde está aqui:** partes adaptadas e reescritas em `.agents/skills/copy-redes/` e `.agents/skills/redes-sociais/`. O que foi aproveitado, o que mudou e o que ficou de fora está em [.agents/skills/copy-redes/references/origem-kit-510.md](.agents/skills/copy-redes/references/origem-kit-510.md).

Texto da licença MIT, como exige a própria licença para cópias e adaptações:

```
MIT License

Copyright (c) Cafe Code AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### brandkit (Open Design): prancha de identidade

- **Origem:** `skills/brandkit` de https://github.com/nexu-io/open-design (commit `7f5c0c0`), que a trouxe de https://github.com/Leonxlnx/taste-skill
- **Autor:** Leonxlnx
- **Licença:** MIT (arquivo `LICENSE` da própria skill)
- **Onde está aqui:** texto original em `.agents/skills/brand-kit/references/brandkit-original.md`; a `SKILL.md` ao lado é a adaptação ao método do estúdio. O `scripts/design/brandkit.py` foi escrito aqui.

```
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### frontend-design (Anthropic): design de site

- **Origem:** `skills/frontend-design` de https://github.com/anthropics/skills
- **Autor:** Anthropic
- **Licença:** Apache License 2.0 (https://www.apache.org/licenses/LICENSE-2.0)
- **Onde está aqui:** princípios adaptados, traduzidos e reescritos em `.agents/skills/design-de-site/SKILL.md`. O texto original não foi copiado para o repositório.

## Ao acrescentar material de terceiros

Todo texto, código, fonte, imagem ou som de terceiros que for colocado dentro do repositório ganha uma seção aqui: origem, autor, licença e onde está. Se a licença não permitir redistribuir, o material não entra no repositório: o instalador baixa na máquina de cada um.
