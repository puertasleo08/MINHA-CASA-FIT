# -*- coding: utf-8 -*-
import re
from pathlib import Path

# 1. Update melhores-estacoes-de-musculacao.html
hub_path = Path("melhores-estacoes-de-musculacao.html")
hub_text = hub_path.read_text(encoding="utf-8")

# Target specifically card #5
card_id = 'id="wct-fitness-supino-voador-residencial"'
if card_id not in hub_text:
    raise Exception(f"Card {card_id} not found in Hub!")

card_start = hub_text.find(card_id)
# Find the next card or end of section
next_card = hub_text.find('id="arcielo-home-multifuncional-200kg"', card_start)
card_content = hub_text[card_start:next_card]

# Replace "Em breve" in card 5 only
old_btn = '''<span class="mt-2 inline-flex h-11 w-full items-center justify-center rounded-xl border border-dashed border-slate-300 bg-slate-50 px-4 text-xs font-semibold text-slate-500">
                Review individual: Em breve
              </span>'''

new_btn = '''<a href="/estacao-de-musculacao-wct-fitness-supino-voador" class="mt-2 inline-flex h-11 w-full items-center justify-center rounded-xl border border-orange-500 bg-white px-4 text-sm font-bold text-orange-700 transition hover:bg-orange-50">
                Ler review completa da WCT Fitness Supino e Voador
              </a>'''

if old_btn in card_content:
    new_card_content = card_content.replace(old_btn, new_btn)
    hub_text = hub_text[:card_start] + new_card_content + hub_text[next_card:]
    print("Replaced button in Hub Card #5!")
else:
    print("Warning: old_btn not found exactly in Card #5, checking pattern...")
    # fallback regex
    pattern = r'(<div class="mt-auto pt-4 flex flex-col gap-2">.*?)(<span class="mt-2 inline-flex.*?Review individual: Em breve.*?</span>)'
    sub_card = re.sub(pattern, r'\1' + new_btn, card_content, flags=re.DOTALL)
    hub_text = hub_text[:card_start] + sub_card + hub_text[next_card:]
    print("Replaced button via regex in Hub Card #5!")

# Update JSON-LD URLs for Product 5 in Hub
hub_text = hub_text.replace(
    '"url": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#wct-fitness-supino-voador-residencial"',
    '"url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-supino-voador"'
)

hub_path.write_text(hub_text, encoding="utf-8")
print("Hub updated.")

# 2. Update sitemap.xml
sitemap_path = Path("sitemap.xml")
sm_text = sitemap_path.read_text(encoding="utf-8")
new_entry = """  <url>
    <loc>https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-supino-voador</loc>
    <lastmod>2026-11-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>"""

if "estacao-de-musculacao-wct-fitness-supino-voador" not in sm_text:
    sm_text = sm_text.replace("</urlset>", new_entry + "\n</urlset>")
    sitemap_path.write_text(sm_text, encoding="utf-8")
    print("Sitemap updated.")
else:
    print("Sitemap already had entry.")

# 3. Update llms.txt
llms_path = Path("llms.txt")
llms_text = llms_path.read_text(encoding="utf-8")
llms_entry = "- [Review Estação de Musculação WCT Fitness Supino com Voador](https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-supino-voador): Análise técnica da estação com banco reclinável multiangular e suporte para até 250kg de anilhas livres."

if "estacao-de-musculacao-wct-fitness-supino-voador" not in llms_text:
    # insert under the estacoes section
    target = "- [Review Estação de Musculação Uplift Vektor Trio V-Squat 85kg](https://www.minhacasafit.com.br/estacao-de-musculacao-uplift-vektor-trio):"
    if target in llms_text:
        idx = llms_text.find(target)
        line_end = llms_text.find("\n", idx)
        llms_text = llms_text[:line_end+1] + llms_entry + "\n" + llms_text[line_end+1:]
    else:
        llms_text += "\n" + llms_entry + "\n"
    llms_path.write_text(llms_text, encoding="utf-8")
    print("llms.txt updated.")
else:
    print("llms.txt already had entry.")
