"""Brand kit: a prancha 3x3 que apresenta a identidade da marca, montada com o logo, as cores, as fontes e os ícones reais.

Uso (da raiz do estúdio):
  uv run scripts/design/brandkit.py [--marca m] [--frase "a frase da marca"] [--imagem foto.jpg] [--aplicacao mockup.png]
        [--url suamarca.com.br] [--claro] [--saida <arquivo.png ou .html>]

Sai em 04-marcas/<marca>/identidade/brand-kit/brand-kit-v<N>.png (2400x1600). Com --saida .html não precisa do Playwright.
Lê: identidade/design-tokens/marca.json, identidade/logo/*.svg e identidade/icones/*.svg. Só mostra o que existe:
sem logo ele para; sem ícones, foto ou frase, o painel vira um painel de cor ou de símbolo, nunca um exemplo inventado.
"""
from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _estudio import fonte_da_marca, marca  # noqa: E402
from logo import nome_da_marca, renderiza, tokens  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def dado(arq: Path) -> str:
    tipo = "image/svg+xml" if arq.suffix.lower() == ".svg" else (mimetypes.guess_type(arq.name)[0] or "image/png")
    return f"data:{tipo};base64,{base64.b64encode(arq.read_bytes()).decode()}"


def luz(cor: str) -> float:
    h = cor.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h[:6]
    try:
        canais = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    except ValueError:
        return 0.0
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a: str, b: str) -> float:
    x, y = sorted((luz(a), luz(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def legivel(fundo: str, *preferidas: str) -> str:
    """A primeira cor da marca que dá para ler sobre o fundo; senão, branco ou preto."""
    for c in preferidas:
        if contraste(c, fundo) >= 4.5:
            return c
    return max(("#FFFFFF", "#111111"), key=lambda c: contraste(c, fundo))


def achar(svgs: list[Path], *padroes: str) -> Path | None:
    for p in padroes:
        for s in svgs:
            if re.search(p, s.stem):
                return s
    return None


def silhueta(arq: Path, cor: str, largura: str, altura: str) -> str:
    """O SVG numa cor só (máscara): serve para ícone com currentColor e para o logo em negativo."""
    u = dado(arq)
    return (f'<i class="m" style="width:{largura};height:{altura};background:{cor};'
            f"-webkit-mask-image:url({u});mask-image:url({u})\"></i>")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for op in ("--marca", "--frase", "--imagem", "--aplicacao", "--url", "--saida"):
        ap.add_argument(op)
    ap.add_argument("--claro", action="store_true", help="moldura clara em volta dos painéis (padrão: escura)")
    a = ap.parse_args()

    pasta = marca(a.marca)
    ident, tk, nome = pasta / "identidade", tokens(pasta), nome_da_marca(pasta)
    if "_modelo" in tk:
        sys.exit("erro: o marca.json ainda tem os valores do modelo. Defina a identidade antes (setup/4-marca.md, passo 4)")
    logos = sorted((ident / "logo").glob("*.svg"))
    positivos = [s for s in logos if not re.search(r"negativo|branco", s.stem)]
    horizontal = achar(positivos, r"horizontal") or achar(positivos, r"simbolo") or (positivos[0] if positivos else None)
    simbolo = achar(positivos, r"simbolo") or horizontal
    if not horizontal or not simbolo:
        sys.exit("erro: a marca ainda não tem logo em SVG em identidade/logo/. O brand kit apresenta a identidade pronta (setup/4-marca.md, passo 5)")
    for op in (a.imagem, a.aplicacao):
        if op and not Path(op).is_file():
            sys.exit(f"erro: não achei {op}")

    cores = {k: v["value"] for k, v in tk.get("cor", {}).items() if isinstance(v, dict) and str(v.get("value", "")).startswith("#")}
    prim, sec = cores.get("primaria", "#111111"), cores.get("secundaria", "#888888")
    fundo, texto = cores.get("fundo", "#FFFFFF"), cores.get("texto", "#111111")
    fam_t = tk.get("fonte", {}).get("titulo", {}).get("value", "Inter")
    fam_x = tk.get("fonte", {}).get("texto", {}).get("value", fam_t)
    faces = ""
    for papel, apelido, peso in (("titulo", "Titulo", 800), ("texto", "Texto", 400)):
        try:
            f64 = base64.b64encode(fonte_da_marca(pasta, papel, peso).read_bytes()).decode()
            faces += f"@font-face{{font-family:{apelido};src:url(data:font/woff;base64,{f64}) format('woff')}}"
        except SystemExit as e:
            print(f"aviso: {str(e).removeprefix('erro: ')} A prancha usa a fonte do sistema no lugar.")

    e = html.escape
    sobre_prim, sobre_sec = legivel(prim, fundo, texto), legivel(sec, texto, fundo)
    t_fundo = legivel(fundo, texto)
    icones = sorted((ident / "icones").glob("*.svg"))[:8]

    def painel(rotulo: str, miolo: str, bg: str, fg: str, extra: str = "") -> str:
        return f'<section style="background:{bg};color:{fg};{extra}">{miolo}<small>{e(rotulo)}</small></section>'

    amostras = "".join(f'<div style="background:{c};color:{legivel(c)};flex:{2 if k == "primaria" else 1}"><b>{e(k)}</b><span>{e(c.upper())}</span></div>'
                       for k, c in list(cores.items())[:6])
    grade_construcao = (f'background-image:linear-gradient({t_fundo}22 1px,transparent 1px),linear-gradient(90deg,{t_fundo}22 1px,transparent 1px);'
                        "background-size:42px 42px;background-position:center")
    navegador = (f'<div class="nav" style="background:{fundo};color:{t_fundo}"><header><i></i><i></i><i></i><em>{e(a.url or nome)}</em></header>'
                 f'<div class="tela"><img src="{dado(horizontal)}" style="height:64px;max-width:70%"><h2>{e(a.frase or nome)}</h2>'
                 f'<span style="background:{prim};width:190px;height:52px;border-radius:{e(tk.get("raio", {}).get("padrao", {}).get("value", "12px"))}"></span></div></div>')
    cartoes = (f'<div class="cartao" style="background:{prim};transform:rotate(-7deg) translate(-130px,-85px)">{silhueta(simbolo, sobre_prim, "110px", "110px")}</div>'
               f'<div class="cartao" style="background:{fundo};transform:rotate(-7deg) translate(120px,85px)"><img src="{dado(horizontal)}" style="max-width:240px;max-height:90px"></div>')
    padrao = (f'<div class="padrao">{silhueta(simbolo, sobre_prim, "120px", "120px") * 15}</div>'
              f'<div style="position:absolute;left:0;bottom:0;width:130px;height:64px;background:{prim}"></div>')

    paineis = [
        painel("Logo", f'<img src="{dado(horizontal)}" style="max-width:66%;max-height:190px">', fundo, t_fundo),
        painel("Símbolo", f'<img src="{dado(simbolo)}" style="width:252px;height:252px;object-fit:contain">', fundo, t_fundo, grade_construcao),
        painel("Digital", navegador, sec, sobre_sec),
        painel("Essência", f'<h1>{e(a.frase)}</h1>' if a.frase else silhueta(simbolo, sobre_prim, "46%", "46%"), prim, sobre_prim),
        painel("Cores", f'<div class="cores">{amostras}</div>', fundo, legivel(next(iter(cores.values()), "#FFFFFF"))),
        painel("Tipografia", f'<div class="tipo"><b>Aa</b><p>{e(fam_t)}</p><p style="font-family:Texto,sans-serif">{e(fam_x)}: ABCDEFGHIJKLM abcdefghijklm 0123456789 ãçéíõ</p></div>', fundo, t_fundo),
        painel("Aplicação", f'<img class="cheia" style="object-position:top" src="{dado(Path(a.aplicacao))}">' if a.aplicacao else cartoes, "#D9D7D2", "#111111"),
        painel("Imagem", f'<img class="cheia" src="{dado(Path(a.imagem))}">', prim, "#FFFFFF") if a.imagem else painel("Padrão", padrao, prim, sobre_prim),
        painel("Ícones", '<div class="icones">' + "".join(silhueta(i, t_fundo, "84px", "84px") for i in icones) + "</div>", fundo, t_fundo) if icones
        else painel("Uma cor", silhueta(simbolo, fundo if contraste(fundo, texto) >= 4.5 else legivel(texto), "200px", "200px"), texto, legivel(texto)),
    ]
    pagina = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Brand kit: {e(nome)}</title><style>{faces}
*{{box-sizing:border-box;margin:0}} body{{width:2400px;height:1600px;padding:44px;background:{'#ECEAE5' if a.claro else '#1B1B1D'};font-family:Texto,system-ui,sans-serif}}
main{{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:28px;height:100%}}
section{{position:relative;overflow:hidden;border-radius:10px;display:flex;align-items:center;justify-content:center;min-width:0;min-height:0}}
small{{position:absolute;left:28px;bottom:22px;font-size:19px;opacity:.8}} .m{{display:block;flex:none;-webkit-mask:no-repeat center/contain;mask:no-repeat center/contain}}
h1,h2,.tipo b,.tipo p{{font-family:Titulo,system-ui,sans-serif;font-weight:800;text-wrap:balance}} h1{{font-size:74px;line-height:1.08;padding:0 60px 20px}} h2{{font-size:38px;line-height:1.12;max-width:480px}}
.nav{{position:absolute;left:140px;top:70px;width:760px;height:460px;border-radius:14px;overflow:hidden}} .nav header{{display:flex;gap:10px;align-items:center;padding:16px 20px;border-bottom:1px solid #8885}}
.nav header i{{width:13px;height:13px;border-radius:50%;background:#8888}} .nav em{{font-style:normal;font-size:18px;margin-left:16px}} .tela{{padding:44px 48px;display:flex;flex-direction:column;align-items:flex-start;gap:26px}}
.cores{{position:absolute;inset:0;display:flex}} .cores b{{font-family:Titulo,system-ui,sans-serif;font-weight:400;font-size:14px}} .cores div{{padding:28px 14px;min-width:0;display:flex;flex-direction:column;gap:6px;font-size:16px;overflow-wrap:anywhere}}
.tipo{{padding:0 56px 30px;width:100%}} .tipo b{{font-size:190px;line-height:1;display:block}} .tipo p{{font-size:26px;line-height:1.35;margin-top:12px;font-weight:400}}
.cartao{{position:absolute;width:400px;height:240px;border-radius:12px;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px #0003}}
.cheia{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}} .padrao{{display:grid;grid-template-columns:repeat(5,120px);gap:44px;transform:rotate(-12deg) scale(1.12);opacity:.92}}
.icones{{display:grid;grid-template-columns:repeat(4,84px);gap:56px}}</style></head><body><main>{''.join(paineis)}</main></body></html>"""

    destino = ident / "brand-kit"
    if a.saida:
        saida = Path(a.saida)
    else:
        versoes = [int(m.group(1)) for f in destino.glob("brand-kit-v*") if (m := re.match(r"brand-kit-v(\d+)", f.name))]
        saida = destino / f"brand-kit-v{max(versoes, default=0) + 1}.png"
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.suffix.lower() == ".html":
        saida.write_text(pagina, encoding="utf-8")
        print(f"brand kit salvo em {saida}")
    else:
        renderiza(pagina, 2400, 1600, saida)


if __name__ == "__main__":
    main()
