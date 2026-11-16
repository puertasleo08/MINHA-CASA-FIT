# -*- coding: utf-8 -*-
import re
from pathlib import Path

# 1. Update melhores-estacoes-de-musculacao.html
hub_path = Path("melhores-estacoes-de-musculacao.html")
hub_text = hub_path.read_text(encoding="utf-8")

card_id = 'id="arcielo-home-estacao-suporte-multifuncional"'
if card_id not in hub_text:
    raise Exception(f"Card {card_id} not found in Hub!")

card_start = hub_text.find(card_id)
card_end = hub_text.find('</article>', card_start) + len('</article>')
card_content = hub_text[card_start:card_end]

old_btn = '''<span class="mt-2 inline-flex h-11 w-full items-center justify-center rounded-xl border border-dashed border-slate-300 bg-slate-50 px-4 text-xs font-semibold text-slate-500">
                Review individual: Em breve
              </span>'''

new_btn = '''<a href="/estacao-de-musculacao-arcielo-home-200kg" class="mt-2 inline-flex h-11 w-full items-center justify-center rounded-xl border border-orange-500 bg-white px-4 text-sm font-bold text-orange-700 transition hover:bg-orange-50">
                Ler review completa da Arcielo Home 200kg
              </a>'''

if old_btn in card_content:
    new_card_content = card_content.replace(old_btn, new_btn)
    hub_text = hub_text[:card_start] + new_card_content + hub_text[card_end:]
    print("Replaced button in Hub Card #6!")
else:
    print("Warning: old_btn not found exactly in Card #6, checking regex...")
    pattern = r'(<div class="mt-auto pt-4 flex flex-col gap-2">.*?)(<span class="mt-2 inline-flex.*?Review individual: Em breve.*?</span>)'
    sub_card = re.sub(pattern, r'\1' + new_btn, card_content, flags=re.DOTALL)
    hub_text = hub_text[:card_start] + sub_card + hub_text[card_end:]
    print("Replaced button via regex in Hub Card #6!")

# Update JSON-LD URLs for Product 6 in Hub
hub_text = hub_text.replace(
    '"url": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#arcielo-home-estacao-suporte-multifuncional"',
    '"url": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg"'
)

hub_path.write_text(hub_text, encoding="utf-8")
print("Hub updated for Arcielo Home.")

# 2. Update sitemap.xml
sitemap_path = Path("sitemap.xml")
sm_text = sitemap_path.read_text(encoding="utf-8")
new_entry = """  <url>
    <loc>https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg</loc>
    <lastmod>2026-11-15</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>"""

if "estacao-de-musculacao-arcielo-home-200kg" not in sm_text:
    sm_text = sm_text.replace("</urlset>", new_entry + "\n</urlset>")
    sitemap_path.write_text(sm_text, encoding="utf-8")
    print("Sitemap updated with Arcielo Home.")
else:
    print("Sitemap already had Arcielo Home.")

# 3. Update llms.txt
llms_path = Path("llms.txt")
llms_text = llms_path.read_text(encoding="utf-8")
llms_entry = "- [Review Estação de Musculação e Suporte Multifuncional Arcielo Home](https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg): Análise técnica do suporte em chapas de aço carbono com capacidade de até 200kg para agachamento e supino livre."

if "estacao-de-musculacao-arcielo-home-200kg" not in llms_text:
    target = "- [Review Estação de Musculação WCT Fitness Supino com Voador](https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-supino-voador):"
    if target in llms_text:
        idx = llms_text.find(target)
        line_end = llms_text.find("\n", idx)
        llms_text = llms_text[:line_end+1] + llms_entry + "\n" + llms_text[line_end+1:]
    else:
        llms_text += "\n" + llms_entry + "\n"
    llms_path.write_text(llms_text, encoding="utf-8")
    print("llms.txt updated with Arcielo Home.")
else:
    print("llms.txt already had Arcielo Home.")
