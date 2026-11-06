"""Confere as páginas HTML antes do deploy.

- JSON-LD válido e tipos presentes no @graph
- FAQ visível (details[data-faq]) idêntico ao FAQPage do JSON-LD
- imagens de assets/ui referenciadas existem
- links internos (href="/...") apontam para uma página existente
- nenhum {{TOKEN}} sobrando (exceto em lp-*) e nenhum domínio antigo

Uso: python scripts/validar-paginas.py
"""
import json
import re
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
ASSET = re.compile(r"assets/ui/[a-z0-9.-]+")
HREF = re.compile(r'href="(/[^"#?]*)')
FAQ = re.compile(r"<details[^>]*data-faq[^>]*>\s*<summary[^>]*>(.*?)<svg.*?</summary>\s*<p[^>]*>(.*?)</p>", re.S)


def texto(s):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", s))).strip()


def pagina_existe(caminho):
    alvo = caminho.strip("/")
    return not alvo or (ROOT / f"{alvo}.html").exists() or (ROOT / alvo).exists()


erros = 0
links_pendentes = {}
for pagina in sorted(ROOT.glob("*.html")):
    html = pagina.read_text(encoding="utf-8")
    problemas = []
    tipos, faq_ld = [], []
    for bloco in LD.findall(html):
        try:
            dados = json.loads(bloco)
        except json.JSONDecodeError as e:
            problemas.append(f"JSON-LD inválido: {e}")
            continue
        for item in dados.get("@graph", [dados]):
            tipos.append(item.get("@type"))
            if item.get("@type") == "FAQPage":
                faq_ld = [(q["name"], q["acceptedAnswer"]["text"]) for q in item["mainEntity"]]

    faq_html = [(texto(q), texto(r)) for q, r in FAQ.findall(html)]
    if faq_ld or faq_html:
        if faq_ld != faq_html:
            problemas.append(f"FAQ visível ({len(faq_html)}) difere do FAQPage ({len(faq_ld)})")
            for (q1, r1), (q2, r2) in zip(faq_html, faq_ld):
                if q1 != q2 or r1 != r2:
                    problemas.append(f"  primeira diferença: {q1[:60]!r} x {q2[:60]!r}")
                    break

    problemas += [f"asset faltando: {a}" for a in sorted({a for a in ASSET.findall(html) if not (ROOT / a).exists()})]
    if not pagina.name.startswith("lp-"):
        problemas += [f"token sem preencher: {t}" for t in sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", html)))]
    if re.search(r"guiatopfitness|guia top fitness", html, re.I):
        problemas.append("menção ao domínio ou nome antigo")

    for link in sorted({h for h in HREF.findall(html) if "{{" not in h and not pagina_existe(h)}):
        links_pendentes.setdefault(link, []).append(pagina.name)

    erros += len([p for p in problemas if not p.startswith("  ")])
    print(f"{pagina.name}: @graph {tipos} · {'OK' if not problemas else ''}")
    for p in problemas:
        print(f"   ✗ {p}")

if links_pendentes:
    print("\nLinks internos para páginas que ainda não existem (404 até serem publicadas):")
    for link, paginas in sorted(links_pendentes.items()):
        print(f"   {link}  ← {', '.join(paginas)}")

raise SystemExit(1 if erros else 0)
