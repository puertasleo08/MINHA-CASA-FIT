import json
import re
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")

with open(ROOT / "scripts/build_ranking_page.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's inspect where H1 and H2 and text are defined.
# In build_ranking_page.py:
# H1: <h1>Melhores estações de musculação de 2026: as 6 melhores opções residenciais</h1>
# Let's update H1 to include:
old_h1 = '<h1>Melhores estações de musculação de 2026: as 6 melhores opções residenciais</h1>'
new_h1 = '<h1>Melhores Estações de Musculação de 2026: Guia Comparativo para Treinar em Casa com o Melhor Custo-Benefício</h1>'
code = code.replace(old_h1, new_h1)

# In H2s:
old_h2_resumo = '<h2 id="resumo-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Resumo rápido: qual estação de musculação escolher?</h2>'
new_h2_resumo = '<h2 id="resumo-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Resumo rápido: descubra a melhor estação de musculação para escolher a melhor estação</h2>'
code = code.replace(old_h2_resumo, new_h2_resumo)

old_h2_guia = '<h2 id="como-escolher-titulo" class="font-display text-2xl font-black md:text-3xl">Guia de compra: como escolher a melhor estação de musculação para sua casa</h2>'
new_h2_guia = '<h2 id="como-escolher-titulo" class="font-display text-2xl font-black md:text-3xl">Guia de compra: como escolher a melhor estação de musculação e antes de comprar para treinar em casa em 2026</h2>'
code = code.replace(old_h2_guia, new_h2_guia)

old_h2_ranking = '<h2 id="ranking-titulo" class="mt-1 font-display text-2xl font-black text-ink md:text-4xl">Ranking das 6 Melhores Estações de Musculação de 2026</h2>'
new_h2_ranking = '<h2 id="ranking-titulo" class="mt-1 font-display text-2xl font-black text-ink md:text-4xl">Conheça os melhores estações de musculação: ranking e top comparativos</h2>'
code = code.replace(old_h2_ranking, new_h2_ranking)

(ROOT / "scripts/build_ranking_page.py").write_text(code, encoding="utf-8")
print("Headings updated successfully.")
