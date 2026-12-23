"""Teste automático dos scripts do estúdio: cria uma marca temporária, exercita tudo e apaga no fim.

Uso (da raiz do estúdio):
    uv run scripts/testar.py

Confere: regras de nome (Python e Node iguais), criação de marca e peças, rascunhos e versões, aprovação para
final/, ícones, estilos, gerador de post (se as bibliotecas de design estiverem instaladas), tokens, mural e renomear.
Não toca nas marcas de verdade: tudo acontece em 04-marcas/teste-automatico-zz/, que é apagada mesmo se algo falhar.
Rode depois de mexer em qualquer script de scripts/ ou scripts/design/. Sai com erro se algum item falhar.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _estudio import MARCAS, RAIZ, nome_final, rascunho, slug  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NOME, NOME_2 = "Teste Automático Zz", "Teste Automático Yy"
PASTA, PASTA_2 = MARCAS / slug(NOME), MARCAS / slug(NOME_2)
DESIGN = RAIZ / "scripts" / "design"
NODE = shutil.which("node")
resultados: list[tuple[str, bool, str]] = []


def confere(nome: str, ok: bool, detalhe: str = ""):
    resultados.append((nome, bool(ok), detalhe))
    print(f"  {'ok ' if ok else 'FALHOU'}  {nome}" + (f"  ({detalhe})" if detalhe and not ok else ""))


def py(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")


def node(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([NODE, str(DESIGN / script), *args], cwd=DESIGN, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env={**__import__("os").environ, "INIT_CWD": str(RAIZ)})


def tamanho_png(arq: Path) -> tuple[int, int]:
    b = arq.read_bytes()[16:24]
    return int.from_bytes(b[:4], "big"), int.from_bytes(b[4:], "big")


def testes():
    print("\nRegras de nome")
    p = MARCAS / "m" / "reels" / "2026-01-01-lancamento"
    casos = {"lancamento-reels-v3.mp4": "lancamento-reels.mp4", "lancamento-reels-v3-som.mp4": "lancamento-reels.mp4",
             "lancamento-reels-legenda-v2.txt": "lancamento-reels-legenda.txt", "lancamento-reels-capa-v1.png": "lancamento-reels-capa.png"}
    for entrada, esperado in casos.items():
        confere(f"final de {entrada}", nome_final(p / "rascunhos" / entrada).name == esperado)
    c = MARCAS / "m" / "carrosseis" / "2026-01-01-5-erros"
    confere("final de tela de carrossel", nome_final(c / "rascunhos" / "5-erros-carrossel-v2-01.png").name == "5-erros-carrossel-01.png")
    amostras = ["Lançamento da Coleção!", "Café do Zé", "  São Luís – Sem Fila  "]
    confere("slug em Python", slug(amostras[0]) == "lancamento-da-colecao")
    if NODE:
        js = subprocess.run([NODE, "-e", "import('./estudio.mjs').then(m=>console.log(JSON.stringify(process.argv.slice(1).map(m.slug))))", *amostras],
                            cwd=DESIGN, capture_output=True, text=True, encoding="utf-8")
        confere("slug igual em Python e Node", js.stdout.strip() == str([slug(a) for a in amostras]).replace("'", '"').replace(", ", ","), js.stdout.strip() or js.stderr[-200:])

    print("\nMarca e peças")
    r = py("scripts/peca.py", "marca", NOME)
    confere("cria a marca", r.returncode == 0 and PASTA.exists(), r.stderr[-200:])
    confere("ficha com o nome", (PASTA / "README.md").read_text(encoding="utf-8").startswith(f"# {NOME}"))
    datas = [f.name for f in PASTA.rglob("*.md") if f.name != "briefing.md" and "AAAA-MM-DD" in f.read_text(encoding="utf-8")]
    confere("datas preenchidas (mural, calendário, resultados)", not datas, ", ".join(datas))
    for t in ("reels", "posts", "carrosseis"):
        r = py("scripts/peca.py", "nova", t, "Peça de teste", "--marca", PASTA.name, "--data", "2026-01-01")
        confere(f"cria peça em {t}", r.returncode == 0, r.stderr[-200:])
    reels = PASTA / "reels" / "2026-01-01-peca-de-teste"
    post = PASTA / "posts" / "2026-01-01-peca-de-teste"
    carr = PASTA / "carrosseis" / "2026-01-01-peca-de-teste"
    confere("vídeo tem audio/, motor/, revisao/ e roteiro.md", all((reels / x).exists() for x in ("audio", "motor", "revisao", "roteiro.md")))
    r = py("scripts/peca.py", "nova", "site", "Institucional", "--marca", PASTA.name, "--data", "2026-01-01")
    site = PASTA / "sites" / "2026-01-01-institucional"
    confere("site tem paginas/ e nome de rascunho por tela", (site / "paginas").is_dir() and
            rascunho(site, "png", extra="inicial-celular").name == "institucional-site-inicial-celular-v1.png", r.stderr[-200:])
    confere("post não tem audio/ nem motor/", not (post / "audio").exists() and not (post / "motor").exists())
    confere("toda peça tem copy.md, rascunhos/ e final/", all((x / f).exists() for x in (reels, post, carr) for f in ("copy.md", "rascunhos", "final")))

    print("\nRascunhos e aprovação")
    confere("primeiro rascunho é v1", rascunho(reels, "mp4").name == "peca-de-teste-reels-v1.mp4")
    (reels / "rascunhos" / "peca-de-teste-reels-v1.mp4").write_bytes(b"x")
    confere("depois do v1 vem o v2", rascunho(reels, "mp4").name == "peca-de-teste-reels-v2.mp4")
    confere("extra tem versão própria", rascunho(reels, "txt", extra="legenda").name == "peca-de-teste-reels-legenda-v1.txt")
    confere("tela de carrossel", rascunho(carr, "png", parte=3).name == "peca-de-teste-carrossel-v1-03.png")
    r = py("scripts/peca.py", "aprovar", str(reels / "rascunhos" / "peca-de-teste-reels-v1.mp4"))
    confere("aprovar copia para final/ com nome limpo", (reels / "final" / "peca-de-teste-reels.mp4").exists(), r.stderr[-200:])
    confere("aprovar anota em Entregas", "final/peca-de-teste-reels.mp4" in (reels / "README.md").read_text(encoding="utf-8"))

    print("\nÍcones e estilos")
    icones, bruto = PASTA / "identidade" / "icones", PASTA / "referencias" / "icones-de-teste"
    confere("marca nasce com identidade/icones/", icones.is_dir())
    bruto.mkdir(parents=True)
    (bruto / "casa.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
                                    'stroke="#FF0000" stroke-width="1"><path d="M4 11l8-7 8 7v9H4z"/></svg>', encoding="utf-8")
    r = py("scripts/design/icones.py", "conferir", str(bruto), "--marca", PASTA.name)
    confere("conferir reprova traço fora da especificação", r.returncode == 1 and "traço 1, esperado 2" in r.stdout, r.stdout[-200:] + r.stderr[-200:])
    r = py("scripts/design/icones.py", "adaptar", str(bruto), "--marca", PASTA.name)
    confere("adaptar grava na pasta da marca", (icones / "casa.svg").exists(), r.stderr[-200:])
    r = py("scripts/design/icones.py", "conferir", "--marca", PASTA.name)
    confere("ícone adaptado passa e usa currentColor", r.returncode == 0 and "cores fixas" not in r.stdout, r.stdout[-200:] + r.stderr[-200:])
    r = py("scripts/design/icones.py", "folha", "--marca", PASTA.name, "--saida", str(icones / "folha.html"))
    confere("folha de ícones em HTML", "casa" in (icones / "folha.html").read_text(encoding="utf-8") if (icones / "folha.html").exists() else False, r.stderr[-200:])
    r = py("scripts/design/brandkit.py", "--marca", PASTA.name, "--saida", str(PASTA / "kit.html"))
    confere("brand kit recusa marca sem identidade", r.returncode != 0 and "valores do modelo" in r.stderr, r.stderr[-200:])
    arq_tokens = PASTA / "identidade" / "design-tokens" / "marca.json"
    original = arq_tokens.read_text(encoding="utf-8")
    arq_tokens.write_text(json.dumps({k: v for k, v in json.loads(original).items() if k != "_modelo"}), encoding="utf-8")
    simbolo = PASTA / "identidade" / "logo" / "simbolo.svg"
    simbolo.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#3A3A3A"/></svg>', encoding="utf-8")
    r = py("scripts/design/brandkit.py", "--marca", PASTA.name, "--frase", "Frase <de> teste", "--saida", str(PASTA / "kit.html"))
    kit = (PASTA / "kit.html").read_text(encoding="utf-8") if (PASTA / "kit.html").exists() else ""
    confere("brand kit monta os 9 painéis", kit.count("<section") == 9 and "Frase &lt;de&gt; teste" in kit, r.stderr[-200:])
    r = py("scripts/design/sitekit.py", "--marca", PASTA.name, "--saida-imagem", str(PASTA / "sitekit.html"))
    kit_css = PASTA / "identidade" / "site" / "kit.css"
    confere("kit do site gera kit.css e folha", kit_css.exists() and "--cor-primaria: #3A3A3A" in kit_css.read_text(encoding="utf-8")
            and (PASTA / "sitekit.html").exists(), r.stderr[-200:])
    from design.brandkit import contraste
    from design.sitekit import funcoes
    ruins = []
    for f, t, p in (("#FFFFFF", "#999999", "#FFE600"), ("#0B0B0B", "#F2EDE4", "#C9A227"), ("#F7F1E3", "#1C2B24", "#1E5B45")):
        k = funcoes({"cor": {"fundo": {"value": f}, "texto": {"value": t}, "primaria": {"value": p}}})
        ruins += [f"{p}: {y} sobre {x}" for x, y, m in (("fundo", "texto", 4.5), ("superficie", "texto-apoio", 4.5), ("primaria", "sobre-primaria", 4.5),
                                                       ("destaque", "sobre-destaque", 4.5), ("fundo", "link", 4.5), ("fundo", "borda-campo", 3)) if contraste(k[x], k[y]) < m]
    confere("cores do kit do site são legíveis em paletas difíceis", not ruins, ", ".join(ruins))
    arq_tokens.write_text(original, encoding="utf-8")
    simbolo.unlink()
    try:
        import vtracer  # noqa: F401
        from PIL import Image, ImageDraw
    except ImportError:
        print("  --   pulado: vetorizar (uv sync --extra design)")
    else:
        desenho = PASTA / "desenho.png"
        im = Image.new("RGB", (120, 120), "white")
        ImageDraw.Draw(im).ellipse((20, 20, 100, 100), fill="black")
        im.save(desenho)
        for modo in ([], ["--pb"]):
            desenho.with_suffix(".svg").unlink(missing_ok=True)
            r = py("scripts/design/vetorizar.py", str(desenho), *modo)
            svg = desenho.with_suffix(".svg").read_text(encoding="utf-8") if desenho.with_suffix(".svg").exists() else ""
            confere("vetorizar gera SVG" + (" em preto e branco" if modo else ""), "<path" in svg, r.stderr[-200:])
    pasta_estilos = RAIZ / "03-referencias" / "estilos"
    fichas = {f.stem for f in pasta_estilos.glob("*.md") if not f.name.startswith("_")}
    indice, post_mjs = (pasta_estilos / "_LEIA.md").read_text(encoding="utf-8"), (DESIGN / "post.mjs").read_text(encoding="utf-8")
    mapa = post_mjs.split("const MODELO_DO_ESTILO = {", 1)[1].split("};", 1)[0]
    fora = sorted(f for f in fichas if f"({f}.md)" not in indice or f"{f}:" not in mapa.replace("'", ""))
    confere("toda ficha de estilo está no índice e no gerador de post", not fora, ", ".join(fora))

    print("\nDesign (Node)")
    if not NODE or not (DESIGN / "node_modules" / "satori").exists():
        print("  --   pulado: bibliotecas de design não instaladas (npm install em scripts/design)")
    else:
        r = node("tokens.mjs", "--marca", PASTA.name)
        confere("tokens geram o CSS", (PASTA / "identidade" / "design-tokens" / "saida" / "marca.css").exists(), r.stderr[-200:])
        r1 = node("post.mjs", "--peca", str(carr), "--parte", "1", "Título de teste", "Apoio de teste")
        r2 = node("post.mjs", "--peca", str(carr), "--parte", "2", "--mesma-versao", "--layout", "conteudo", "--numero", "2", "Outro título")
        r3 = node("post.mjs", "--peca", str(carr), "--parte", "3", "--mesma-versao", "--layout", "cta", "Chamada")
        nomes = sorted(f.name for f in (carr / "rascunhos").glob("*.png"))
        esperado = [f"peca-de-teste-carrossel-v1-0{i}.png" for i in (1, 2, 3)]
        confere("post gera as 3 telas com o nome do padrão", nomes == esperado, (r1.stderr or r2.stderr or r3.stderr)[-200:] or str(nomes))
        if nomes:
            confere("post tem 1080x1350", tamanho_png(carr / "rascunhos" / nomes[0]) == (1080, 1350))
        for e in ("neobrutalismo", "minimalismo-suico", "luxo-escuro", "art-deco", "bauhaus", "cordel", "japandi"):
            r = node("post.mjs", "--peca", str(post), "--estilo", e, "Título")
            confere(f"post no estilo {e}", r.returncode == 0, r.stderr[-200:])
        r = node("post.mjs", "--peca", str(post), "--estilo", "inexistente", "Título")
        confere("estilo inexistente dá erro claro", r.returncode != 0 and "não tem modelo" in r.stderr)

    print("\nMural")
    mural = PASTA / "referencias" / "mural.md"
    texto = mural.read_text(encoding="utf-8")
    texto = texto.replace("## Reels e vídeos curtos\n\n| Link | O que chamou atenção | Estilo | Status |\n|---|---|---|---|\n",
                          "## Reels e vídeos curtos\n\n| Link | O que chamou atenção | Estilo | Status |\n|---|---|---|---|\n"
                          "| https://exemplo.invalid/a | teste | | novo |\n| https://exemplo.invalid/b | teste | | analisado · analises/x.md |\n")
    texto = texto.replace("## Perfis para acompanhar\n\n| Link | O que chamou atenção | Estilo | Status |\n|---|---|---|---|\n",
                          "## Perfis para acompanhar\n\n| Link | O que chamou atenção | Estilo | Status |\n|---|---|---|---|\n| https://exemplo.invalid/c | perfil | | |\n")
    mural.write_text(texto, encoding="utf-8")
    r = py("scripts/referencias.py", "mural", "--marca", PASTA.name)
    confere("mural conta os status", "1 analisado, 2 novo" in r.stdout, r.stdout[:200] + r.stderr[-200:])
    confere("dica do mural traz a marca", f"--marca {PASTA.name} --baixar" in r.stdout)

    print("\nRenomear")
    r = py("scripts/peca.py", "renomear", NOME_2, "--marca", PASTA.name)
    confere("renomeia a pasta", PASTA_2.exists() and not PASTA.exists(), r.stderr[-200:])
    confere("troca o título da ficha", (PASTA_2 / "README.md").read_text(encoding="utf-8").startswith(f"# {NOME_2}"))
    r = py("scripts/peca.py", "renomear", NOME, "--marca", PASTA_2.name)
    confere("volta ao nome original", PASTA.exists() and not PASTA_2.exists(), r.stderr[-200:])


def main():
    if PASTA.exists() or PASTA_2.exists():
        sys.exit(f"erro: já existe {PASTA.name} ou {PASTA_2.name} em 04-marcas/ (sobra de um teste anterior?). Apague e rode de novo.")
    print("Teste automático do estúdio (marca temporária em 04-marcas/" + PASTA.name + ")")
    try:
        testes()
    except Exception:  # noqa: BLE001
        confere("o teste rodou até o fim", False, traceback.format_exc(limit=3)[-400:])
    finally:
        for pasta in (PASTA, PASTA_2):
            shutil.rmtree(pasta, ignore_errors=True)
    falhas = [n for n, ok, _ in resultados if not ok]
    print(f"\n{len(resultados) - len(falhas)} de {len(resultados)} ok. Marca temporária apagada.")
    if falhas:
        print("Falharam: " + "; ".join(falhas))
        sys.exit(1)


if __name__ == "__main__":
    main()
