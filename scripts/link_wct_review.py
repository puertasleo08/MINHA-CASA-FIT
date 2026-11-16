import json
import re
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")

# 1. Update melhores-estacoes-de-musculacao.html
rank_file = ROOT / "melhores-estacoes-de-musculacao.html"
html = rank_file.read_text(encoding="utf-8")

# Replace anti-404 badge in Card 1 with actual review link
card_1_target = """                <!-- Regra Anti-404: Container Não Clicável com Badge Em Breve até a Etapa 2 -->
                <div class="mt-2 flex h-10 w-full items-center justify-center gap-2 rounded-xl border border-slate-200 bg-slate-100/80 px-4 text-xs font-semibold text-brand-dim">
                  <span>Review detalhada individual</span>
                  <span class="rounded-full bg-slate-200 px-2 py-0.5 text-[10px] font-bold uppercase text-brand-muted">Em breve</span>
                </div>"""

card_1_replacement = """                <a href="/estacao-de-musculacao-wct-fitness-80kg" class="mt-2 inline-flex h-11 w-full items-center justify-center rounded-xl border border-orange-500 bg-white px-4 text-sm font-bold text-orange-700 transition hover:bg-orange-50">Ler review completa da WCT Fitness 80kg</a>"""

if card_1_target in html:
    html = html.replace(card_1_target, card_1_replacement, 1)
    print("Card 1 button updated to review link.")
else:
    print("Warning: card_1_target not found in html!")

# Add review link in "Leia também" section
leia_target = '<li><a href="/melhores-esteiras-ergometricas"'
leia_add = """<li><a href="/estacao-de-musculacao-wct-fitness-80kg" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Review</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">WCT Fitness 80kg (10010003)</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>\n            """

if leia_add.strip() not in html and leia_target in html:
    html = html.replace(leia_target, leia_add + leia_target, 1)
    print("Review link added to 'Leia também' section.")

# Update JSON-LD Product url for wct-fitness-10010003-80kg
old_prod_url = '"url": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#wct-fitness-10010003-80kg"'
new_prod_url = '"url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg"'
if old_prod_url in html:
    html = html.replace(old_prod_url, new_prod_url, 1)
    print("JSON-LD product URL updated.")

rank_file.write_text(html, encoding="utf-8")

# 2. Update sitemap.xml
sitemap_file = ROOT / "sitemap.xml"
sm = sitemap_file.read_text(encoding="utf-8")
new_url_entry = """  <url>
    <loc>https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg</loc>
    <lastmod>2026-11-14</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>"""

if "estacao-de-musculacao-wct-fitness-80kg" not in sm:
    sm = sm.replace("</urlset>", new_url_entry + "\n</urlset>")
    sitemap_file.write_text(sm, encoding="utf-8")
    print("sitemap.xml updated.")
else:
    print("sitemap.xml already has entry.")

# 3. Update llms.txt
llms_file = ROOT / "llms.txt"
llms = llms_file.read_text(encoding="utf-8")
llms_entry = "- [Estação de Musculação WCT Fitness 80kg](https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg): Review completa do modelo 10010003 com torre de 80 kg, banco Scott e teste de estabilidade em apartamento."

if "estacao-de-musculacao-wct-fitness-80kg" not in llms:
    llms = llms.replace("## Reviews publicadas\n", f"## Reviews publicadas\n{llms_entry}\n")
    llms_file.write_text(llms, encoding="utf-8")
    print("llms.txt updated.")
else:
    print("llms.txt already has entry.")

print("All links, sitemap, and llms.txt successfully updated.")
