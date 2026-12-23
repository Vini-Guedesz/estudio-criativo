"""Kit de design do site: transforma a identidade aprovada da marca em estilos e componentes para desenhar as páginas.

Uso (da raiz do estúdio):
  uv run scripts/design/sitekit.py [--marca m] [--saida-imagem <arquivo.png ou .html>]

Lê: identidade/design-tokens/marca.json, identidade/logo/ e identidade/icones/ (as mesmas fontes do brand kit).
Grava em 04-marcas/<marca>/identidade/site/:
  kit.css     cores por função, escala de texto, espaços, botões, campos, cartões. As páginas só usam estas variáveis
  fontes/     as fontes da marca, para o kit.css funcionar sem internet
  kit.png     a folha que mostra tudo, para aprovar antes de desenhar as páginas
O kit.css é gerado: mudou a marca, rode de novo. Ajuste de uma página vai no CSS dela, nunca aqui.
"""
from __future__ import annotations

import argparse
import html
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _estudio import fonte_da_marca, marca  # noqa: E402
from brandkit import achar, contraste, dado, legivel, silhueta  # noqa: E402
from logo import nome_da_marca, tokens  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def mistura(a: str, b: str, parte_b: float) -> str:
    """Cor entre a e b (0 = a, 1 = b)."""
    def rgb(h: str) -> list[int]:
        h = h.lstrip("#")
        h = "".join(c * 2 for c in h) if len(h) == 3 else h[:6]
        return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * parte_b):02X}" for x, y in zip(rgb(a), rgb(b)))


def primeira(fundo: str, minimo: float, *opcoes: str) -> str:
    return next((c for c in opcoes if contraste(c, fundo) >= minimo), legivel(fundo))


def funcoes(tk: dict) -> dict[str, str]:
    """As cores da marca com a função que cada uma tem numa página, todas com contraste conferido."""
    c = {k: v["value"] for k, v in tk.get("cor", {}).items() if str(v.get("value", "")).startswith("#")}
    fundo, texto, prim = c.get("fundo", "#FFFFFF"), c.get("texto", "#111111"), c.get("primaria", "#111111")
    texto = primeira(fundo, 7, texto)
    apoio = next((m for p in (0.35, 0.25, 0.15) if contraste(m := mistura(texto, fundo, p), fundo) >= 4.5), texto)
    superficie = c.get("superficie") or mistura(fundo, texto, 0.05)
    return {
        "fundo": fundo, "superficie": superficie, "texto": texto, "texto-apoio": primeira(superficie, 4.5, apoio, texto),
        "linha": mistura(fundo, texto, 0.16), "borda-campo": primeira(fundo, 3, mistura(fundo, texto, 0.5), texto),
        "primaria": prim, "sobre-primaria": legivel(prim, fundo, texto),
        "primaria-forte": mistura(prim, "#000000" if contraste(prim, "#FFFFFF") >= 4.5 else "#FFFFFF", 0.18),
        "destaque": c.get("secundaria", prim), "sobre-destaque": legivel(c.get("secundaria", prim), texto, fundo),
        "link": primeira(fundo, 4.5, prim, c.get("secundaria-texto", texto), texto),
        "foco": primeira(fundo, 3, c.get("secundaria", prim), prim, texto),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--marca")
    ap.add_argument("--saida-imagem", help="onde salvar a folha (padrão: identidade/site/kit.png)")
    a = ap.parse_args()
    pasta = marca(a.marca)
    ident, tk, nome = pasta / "identidade", tokens(pasta), nome_da_marca(pasta)
    if "_modelo" in tk:
        sys.exit("erro: o marca.json ainda tem os valores do modelo. O kit do site nasce da identidade aprovada (setup/4-marca.md)")
    destino = ident / "site"
    (destino / "fontes").mkdir(parents=True, exist_ok=True)

    fam_t = tk.get("fonte", {}).get("titulo", {}).get("value", "Inter")
    fam_x = tk.get("fonte", {}).get("texto", {}).get("value", fam_t)
    faces = []
    for papel, familia, peso in (("titulo", "Marca Titulo", 800), ("texto", "Marca Texto", 400), ("texto", "Marca Texto", 600)):
        try:
            arq = fonte_da_marca(pasta, papel, peso)
        except SystemExit as e:
            print(f"aviso: {str(e).removeprefix('erro: ')}")
            continue
        shutil.copy2(arq, destino / "fontes" / arq.name)
        faces.append(f'@font-face {{ font-family: "{familia}"; src: url("fontes/{arq.name}") format("woff"); font-weight: {peso}; font-display: swap; }}')

    cores = funcoes(tk)
    raio = tk.get("raio", {}).get("padrao", {}).get("value", "12px")
    css = f"""/* Kit de design do site: {nome.replace("*/", "")}. Gerado por scripts/design/sitekit.py; não edite à mão. */
{chr(10).join(faces)}

:root {{
{chr(10).join(f"  --cor-{k}: {v};" for k, v in cores.items())}
  --fonte-titulo: "Marca Titulo", "{fam_t}", system-ui, sans-serif;
  --fonte-texto: "Marca Texto", "{fam_x}", system-ui, sans-serif;
  /* texto: o primeiro valor é o do celular (390 px), o último o do computador (1440 px) */
  --texto-1: clamp(2.5rem, 1.54rem + 3.9vw, 5.125rem);
  --texto-2: clamp(1.875rem, 1.42rem + 1.86vw, 3.125rem);
  --texto-3: clamp(1.25rem, 1.11rem + 0.56vw, 1.625rem);
  --texto-guia: clamp(1.125rem, 1.08rem + 0.19vw, 1.25rem);
  --texto-corpo: 1.0625rem;
  --texto-menor: 0.9375rem;
  --espaco-1: 0.5rem; --espaco-2: 1rem; --espaco-3: 1.5rem; --espaco-4: 2.5rem; --espaco-5: 4rem;
  --espaco-secao: clamp(4rem, 2.4rem + 6.5vw, 8.5rem);
  --margem: clamp(1.25rem, 0.2rem + 4.3vw, 5rem);
  --largura: 80rem;
  --raio: {raio};
  --raio-controle: min(var(--raio), 0.75rem);
}}
*, *::before, *::after {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--cor-fundo); color: var(--cor-texto); font: 400 var(--texto-corpo)/1.6 var(--fonte-texto); }}
h1, h2, h3, p {{ margin: 0; }}
h1, h2, h3 {{ font-family: var(--fonte-titulo); font-weight: 800; text-wrap: balance; overflow-wrap: break-word; }}
h1 {{ font-size: var(--texto-1); line-height: 1.04; letter-spacing: -0.02em; }}
h2 {{ font-size: var(--texto-2); line-height: 1.12; letter-spacing: -0.015em; }}
h3 {{ font-size: var(--texto-3); line-height: 1.25; }}
p {{ max-width: 65ch; text-wrap: pretty; }}
img {{ display: block; max-width: 100%; }}
a {{ color: var(--cor-link); text-underline-offset: 0.2em; }}
:focus-visible {{ outline: 3px solid var(--cor-foco); outline-offset: 3px; }}
.guia {{ font-size: var(--texto-guia); }}
.apoio {{ color: var(--cor-texto-apoio); }}
.conteiner {{ width: 100%; max-width: calc(var(--largura) + 2 * var(--margem)); margin-inline: auto; padding-inline: var(--margem); }}
.secao {{ padding-block: var(--espaco-secao); }}
.botao {{ display: inline-flex; align-items: center; justify-content: center; min-height: 3rem; padding: 0.7rem 1.5rem; border: 2px solid var(--cor-primaria);
  border-radius: var(--raio-controle); background: var(--cor-primaria); color: var(--cor-sobre-primaria); font: 600 1rem/1.2 var(--fonte-texto); text-decoration: none; cursor: pointer; }}
.botao:hover, .botao.passando {{ background: var(--cor-primaria-forte); border-color: var(--cor-primaria-forte); }}
.botao.contorno {{ background: transparent; color: var(--cor-texto); border-color: var(--cor-borda-campo); }}
.botao.contorno:hover {{ background: var(--cor-superficie); }}
.campo {{ display: grid; gap: var(--espaco-1); font-weight: 600; }}
.campo input, .campo select, .campo textarea {{ width: 100%; min-height: 3rem; padding: 0.7rem 0.9rem; border: 1px solid var(--cor-borda-campo); border-radius: var(--raio-controle);
  background: var(--cor-fundo); color: var(--cor-texto); font: 400 1rem/1.4 var(--fonte-texto); }}
.cartao {{ padding: var(--espaco-3); border-radius: var(--raio); background: var(--cor-superficie); }}
.faixa {{ background: var(--cor-primaria); color: var(--cor-sobre-primaria); }}
.faixa a:not(.botao) {{ color: inherit; }}
.faixa .botao {{ background: var(--cor-sobre-primaria); border-color: var(--cor-sobre-primaria); color: var(--cor-primaria); }}
@media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation: none !important; transition: none !important; scroll-behavior: auto !important; }} }}
"""
    (destino / "kit.css").write_text(css, encoding="utf-8")
    print(f"estilos salvos em {destino / 'kit.css'}")

    e = html.escape
    logos = sorted(f for f in (ident / "logo").glob("*.svg") if "negativo" not in f.stem and "branco" not in f.stem)
    logo_arq = achar(logos, "horizontal", "simbolo") or (logos[0] if logos else None)
    icones = sorted((ident / "icones").glob("*.svg"))[:8]
    logo_html = f'<img src="{dado(logo_arq)}" alt="{e(nome)}" style="height:56px">' if logo_arq else f"<h3>{e(nome)}</h3>"
    pares = [("fundo", "texto"), ("superficie", "texto-apoio"), ("primaria", "sobre-primaria"), ("destaque", "sobre-destaque"), ("fundo", "link")]
    cores_html = "".join(f'<div style="background:{cores[f]};color:{cores[t]}"><b>{t}</b><span>sobre {f}</span><span>{cores[f]}</span>'
                         f'<span>contraste {contraste(cores[f], cores[t]):.1f}</span></div>' for f, t in pares)
    folha = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Kit do site: {e(nome)}</title>
<base href="{destino.resolve().as_uri()}/"><link rel="stylesheet" href="kit.css"><style>
body{{width:1600px;padding:72px 80px}} .g{{display:grid;grid-template-columns:1.15fr 1fr;gap:64px 88px;margin-top:56px}} .b{{display:grid;gap:22px;align-content:start}}
.c{{display:grid;grid-template-columns:repeat(5,1fr);border-radius:var(--raio);overflow:hidden;border:1px solid var(--cor-linha)}} .c div{{padding:22px 20px 28px;display:grid;gap:4px;font-size:16px}}
.l{{display:flex;gap:16px;flex-wrap:wrap;align-items:center}} .f{{padding:36px;border-radius:var(--raio);display:grid;gap:20px;justify-items:start}} .m{{display:block;-webkit-mask:no-repeat center/contain;mask:no-repeat center/contain}}
</style></head><body><header class="l" style="justify-content:space-between">{logo_html}<p class="apoio">Kit de design do site</p></header>
<div class="c" style="margin-top:48px">{cores_html}</div>
<div class="g"><div class="b"><h1>Título da página</h1><h2>Título de seção</h2><h3>Título de cartão</h3><p class="guia">Texto de abertura, um pouco maior, para a frase que apresenta a página.</p>
<p>Texto corrido em {e(fam_x)}. A linha para em 65 caracteres para o olho não se perder na volta, com <a href="#">link no meio do texto</a>.</p><p class="apoio">Texto de apoio, para o que é secundário.</p></div>
<div class="b"><div class="l"><a class="botao" href="#">Botão principal</a><a class="botao contorno" href="#">Secundário</a><a class="botao passando" href="#">Com o mouse</a></div>
<label class="campo">Nome do campo<input placeholder="Exemplo de preenchimento"></label><div class="cartao b" style="gap:8px"><h3>Cartão</h3><p>Só quando o conteúdo é mesmo um item separado.</p></div>
{'<div class="l" style="gap:28px">' + "".join(silhueta(i, cores["texto"], "40px", "40px") for i in icones) + "</div>" if icones else ""}
<div class="faixa f"><h3>Faixa de destaque</h3><a class="botao" href="#">Ação na faixa</a></div></div></div></body></html>"""
    imagem = Path(a.saida_imagem) if a.saida_imagem else destino / "kit.png"
    imagem.parent.mkdir(parents=True, exist_ok=True)
    if imagem.suffix.lower() == ".html":
        imagem.write_text(folha, encoding="utf-8")
        print(f"folha salva em {imagem}")
        return
    from render import renderizar
    provisorio = destino / ".kit-folha.html"
    provisorio.write_text(folha, encoding="utf-8")
    try:
        renderizar(provisorio, imagem, 1600, 1000, inteira=True)
    finally:
        provisorio.unlink()


if __name__ == "__main__":
    main()
