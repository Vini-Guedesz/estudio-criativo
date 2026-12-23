"""Ícones da marca: adapta, confere e mostra um conjunto de ícones SVG para todos parecerem da mesma família.

Uso (da raiz do estúdio):
  uv run scripts/design/icones.py adaptar <svg ou pasta> [...] [--marca m] [--destino pasta]
        [--traco 2] [--ponta round|butt|square] [--juncao round|miter|bevel] [--cor currentColor] [--sobrescrever]
  uv run scripts/design/icones.py conferir [pasta] [--marca m]
  uv run scripts/design/icones.py folha [pasta] --saida <folha.png ou .html> [--marca m]

A especificação (grade, traço, ponta, junção) vem de "icone" no marca.json da marca. Sem pasta, vale
04-marcas/<marca>/identidade/icones/. A folha em .html não precisa de nada instalado; em .png usa o Playwright.
Ícone preenchido (sem traço) é aceito: o conferir só avisa se o conjunto misturar os dois jeitos.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _estudio import marca  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
PADRAO = {"grade": "24", "traco": "2", "ponta": "round", "juncao": "round"}
DESENHO = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon"}
PROIBIDOS = {"image": "imagem embutida", "text": "texto (converta em curvas)", "style": "bloco <style> (use atributos)",
             "filter": "filtro", "script": "script", "foreignObject": "HTML embutido"}
HERDADOS = ("fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin")


def tokens(pasta_marca: Path) -> dict:
    return json.loads((pasta_marca / "identidade" / "design-tokens" / "marca.json").read_text(encoding="utf-8"))


def especificacao(tk: dict) -> dict:
    return {k: str(tk.get("icone", {}).get(k, {}).get("value", v)) for k, v in PADRAO.items()}


def nome_tag(el: ET.Element) -> str:
    return el.tag.rsplit("}", 1)[-1] if isinstance(el.tag, str) else ""


def lista_svgs(entradas: list[str | Path]) -> list[Path]:
    arqs: list[Path] = []
    for e in map(Path, entradas):
        if e.is_dir():
            arqs += sorted(e.glob("*.svg"))
        elif e.is_file():
            arqs.append(e)
        else:
            sys.exit(f"erro: não achei {e}")
    if not arqs:
        sys.exit("erro: nenhum SVG em " + ", ".join(str(e) for e in entradas))
    return arqs


def ler(arq: Path) -> ET.Element:
    try:
        raiz = ET.parse(arq).getroot()
    except ET.ParseError as e:
        sys.exit(f"erro: {arq.name} não é um SVG válido ({e})")
    if nome_tag(raiz) != "svg":
        sys.exit(f"erro: {arq.name} não é um SVG")
    return raiz


def num(v: str | None) -> float | None:
    try:
        return float(re.sub(r"px$", "", (v or "").strip()))
    except ValueError:
        return None


def caixa(raiz: ET.Element) -> tuple[float, ...] | None:
    try:
        v = tuple(float(x) for x in re.split(r"[\s,]+", raiz.get("viewBox", "").strip()))
    except ValueError:
        return None
    return v if len(v) == 4 else None


def formas(el: ET.Element, herdado: dict | None = None):
    """Cada forma desenhada com o estilo que vale para ela (os atributos do SVG passam de pai para filho)."""
    estilo = dict(herdado or {"fill": "black", "stroke": "none", "stroke-width": "1",
                              "stroke-linecap": "butt", "stroke-linejoin": "miter"})
    estilo.update({k: el.get(k) for k in HERDADOS if el.get(k)})
    if nome_tag(el) in ("defs", "clipPath", "mask"):
        return
    if nome_tag(el) in DESENHO:
        yield nome_tag(el), estilo
    for f in el:
        yield from formas(f, estilo)


def analisar(arq: Path, esp: dict) -> tuple[list[str], set[str], set[str]]:
    """(problemas, cores usadas, jeitos: 'contorno' e/ou 'preenchido')."""
    raiz, erros, cores, jeitos = ler(arq), [], set(), set()
    grade = float(esp["grade"])
    if caixa(raiz) != (0.0, 0.0, grade, grade):
        erros.append(f'viewBox "{raiz.get("viewBox", "ausente")}", esperado "0 0 {grade:g} {grade:g}"')
    tags = {nome_tag(e) for e in raiz.iter()}
    erros += [f"tem {motivo}" for t, motivo in PROIBIDOS.items() if t in tags]
    if any(e.get("style") for e in raiz.iter()):
        erros.append('tem style="" (use atributos: stroke, fill...)')
    achadas = list(formas(raiz))
    if not achadas:
        erros.append("não tem nenhuma forma desenhada")
    diferencas = set()
    for _, e in achadas:
        if e["stroke"] != "none":
            jeitos.add("contorno")
            cores.add(e["stroke"].lower())
            if num(e["stroke-width"]) != num(esp["traco"]):
                diferencas.add(f"traço {e['stroke-width']}, esperado {esp['traco']}")
            if e["stroke-linecap"] != esp["ponta"]:
                diferencas.add(f"ponta {e['stroke-linecap']}, esperada {esp['ponta']}")
            if e["stroke-linejoin"] != esp["juncao"]:
                diferencas.add(f"junção {e['stroke-linejoin']}, esperada {esp['juncao']}")
        elif e["fill"] != "none":
            jeitos.add("preenchido")
        if e["fill"] != "none":
            cores.add(e["fill"].lower())
    erros += sorted(diferencas)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", arq.stem):
        erros.append("nome fora do padrão (minúsculas, sem acento, com hífen)")
    return erros, cores, jeitos


def cmd_adaptar(a):
    pasta_marca = marca(a.marca)
    esp = especificacao(tokens(pasta_marca))
    traco, ponta, juncao = a.traco or esp["traco"], a.ponta or esp["ponta"], a.juncao or esp["juncao"]
    destino = Path(a.destino) if a.destino else pasta_marca / "identidade" / "icones"
    destino.mkdir(parents=True, exist_ok=True)
    feitos = pulados = 0
    for arq in lista_svgs(a.entradas):
        saida = destino / arq.name
        if saida.exists() and not a.sobrescrever:
            print(f"  pulado   {arq.name} (já existe; use --sobrescrever)")
            pulados += 1
            continue
        raiz = ler(arq)
        cx = caixa(raiz)
        # o traço é medido na grade da marca: num SVG de outra grade, ele acompanha a proporção
        escala = (cx[2] / float(esp["grade"])) if cx else 1
        if cx and cx != (0.0, 0.0, float(esp["grade"]), float(esp["grade"])):
            print(f"  atenção  {arq.name}: grade {cx[2]:g}x{cx[3]:g}; redesenhe na grade {esp['grade']} para entrar no conjunto")
        tem_traco = any(e["stroke"] != "none" for _, e in formas(raiz))
        for el in raiz.iter():
            for k in ("stroke", "fill"):
                if el.get(k) and el.get(k) != "none" and not el.get(k).startswith("url("):
                    el.set(k, a.cor)
            for k in ("stroke-width", "stroke-linecap", "stroke-linejoin"):
                el.attrib.pop(k, None)
        for k in ("width", "height", "class"):
            raiz.attrib.pop(k, None)
        if tem_traco:
            raiz.set("stroke-width", f"{float(traco) * escala:g}")
            raiz.set("stroke-linecap", ponta)
            raiz.set("stroke-linejoin", juncao)
        elif not raiz.get("fill"):
            raiz.set("fill", a.cor)
        saida.write_text(ET.tostring(raiz, encoding="unicode") + "\n", encoding="utf-8")
        feitos += 1
    print(f"{feitos} ícone(s) adaptado(s) em {destino}" + (f", {pulados} pulado(s)" if pulados else ""))


def cmd_conferir(a):
    pasta_marca = marca(a.marca)
    esp = especificacao(tokens(pasta_marca))
    arqs = lista_svgs([a.pasta or pasta_marca / "identidade" / "icones"])
    cores, jeitos, com_erro = set(), set(), 0
    print(f"Especificação: grade {esp['grade']}, traço {esp['traco']}, ponta {esp['ponta']}, junção {esp['juncao']}")
    for arq in arqs:
        erros, c, j = analisar(arq, esp)
        cores |= c
        jeitos |= j
        com_erro += bool(erros)
        print(f"  {'FALHOU' if erros else 'ok    '}  {arq.name}" + (": " + "; ".join(erros) if erros else ""))
    fixas = sorted(cores - {"currentcolor"})
    if fixas:
        print("  aviso   cores fixas no conjunto: " + ", ".join(fixas) + " (currentColor deixa o ícone mudar de cor)")
    if len(jeitos) > 1:
        print("  aviso   o conjunto mistura ícones de contorno e preenchidos: escolha um jeito, ou separe em duas pastas")
    print(f"\n{len(arqs) - com_erro} de {len(arqs)} dentro da especificação.")
    if com_erro:
        sys.exit(1)


def cmd_folha(a):
    pasta_marca = marca(a.marca)
    tk = tokens(pasta_marca)
    arqs = lista_svgs([a.pasta or pasta_marca / "identidade" / "icones"])
    cor = lambda nome, padrao: tk.get("cor", {}).get(nome, {}).get("value", padrao)  # noqa: E731
    fundos = [("branco", "#FFFFFF", "#111111"), ("preto", "#111111", "#FFFFFF"),
              ("primária", cor("primaria", "#111111"), None)]
    # sobre a primária: branco ou preto, o que contrastar mais
    def luz(h: str) -> float:
        h = h.lstrip("#")
        h = "".join(c * 2 for c in h) if len(h) == 3 else h[:6]
        try:
            r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        except ValueError:
            return 0.0
        lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    blocos = []
    for i, arq in enumerate(arqs):
        raiz = ler(arq)
        raiz.set("width", "100%")
        raiz.set("height", "100%")
        for el in raiz.iter():  # ids iguais em SVGs diferentes brigam dentro da mesma página
            if el.get("id"):
                el.set("id", f"i{i}-{el.get('id')}")
            for k, v in list(el.attrib.items()):
                if "url(#" in v:
                    el.set(k, v.replace("url(#", f"url(#i{i}-"))
                elif k.rsplit("}", 1)[-1] == "href" and v.startswith("#"):
                    el.set(k, f"#i{i}-{v[1:]}")
        svg = ET.tostring(raiz, encoding="unicode")
        tam = lambda t: f'<span style="width:{t}px;height:{t}px">{svg}</span>'  # noqa: E731
        amostras = "".join(
            f'<div class="f" style="background:{bg};color:{fg or ("#111111" if luz(bg) > 0.179 else "#FFFFFF")}">{tam(48)}{tam(24)}{tam(16)}</div>'
            for _, bg, fg in fundos)
        blocos.append(f'<div class="c"><div class="g">{tam(96)}</div>{amostras}<p>{html.escape(arq.stem)}</p></div>')
    colunas = min(6, max(3, len(arqs)))
    largura = 80 + colunas * 220
    linhas = -(-len(arqs) // colunas)
    altura = 170 + linhas * 400
    pagina = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Ícones de {html.escape(pasta_marca.name)}</title><style>
*{{box-sizing:border-box;margin:0}} body{{width:{largura}px;padding:40px;background:#ECEDEF;color:#111;font-family:system-ui,sans-serif}}
h1{{font-size:28px;margin-bottom:28px}} .grade{{display:grid;grid-template-columns:repeat({colunas},200px);gap:20px}}
.c{{background:#fff;border-radius:12px;overflow:hidden;height:380px}} .g{{height:150px;display:flex;align-items:center;justify-content:center}}
.f{{height:60px;display:flex;align-items:center;justify-content:center;gap:20px}} span{{display:block;flex:none}} svg{{display:block}}
p{{font-size:14px;text-align:center;padding:14px 8px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}</style></head>
<body><h1>Ícones: 96, 48, 24 e 16 px</h1><div class="grade">{''.join(blocos)}</div></body></html>"""
    saida = Path(a.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.suffix.lower() == ".html":
        saida.write_text(pagina, encoding="utf-8")
    else:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            sys.exit("erro: o PNG precisa do Playwright (setup/2-instalar.md). Sem ele, use --saida com final .html")
        with sync_playwright() as p:
            nav = p.chromium.launch()
            pag = nav.new_page(viewport={"width": largura, "height": altura})
            pag.set_content(pagina)
            pag.screenshot(path=str(saida))
            nav.close()
    print(f"folha com {len(arqs)} ícone(s) salva em {saida}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("adaptar", help="põe SVGs no traço, ponta, junção e cor da marca")
    s.add_argument("entradas", nargs="+")
    s.add_argument("--destino"); s.add_argument("--marca"); s.add_argument("--traco")
    s.add_argument("--ponta", choices=["round", "butt", "square"]); s.add_argument("--juncao", choices=["round", "miter", "bevel"])
    s.add_argument("--cor", default="currentColor"); s.add_argument("--sobrescrever", action="store_true")
    s.set_defaults(f=cmd_adaptar)
    s = sub.add_parser("conferir", help="aponta os ícones fora da especificação")
    s.add_argument("pasta", nargs="?"); s.add_argument("--marca")
    s.set_defaults(f=cmd_conferir)
    s = sub.add_parser("folha", help="folha com todos os ícones em vários tamanhos e fundos")
    s.add_argument("pasta", nargs="?"); s.add_argument("--saida", required=True); s.add_argument("--marca")
    s.set_defaults(f=cmd_folha)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
