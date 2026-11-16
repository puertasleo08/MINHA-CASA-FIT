from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")
p_file = ROOT / "scripts/build_ranking_page.py"
code = p_file.read_text(encoding="utf-8")

old_title = "<title>Melhores Estações de Musculação 2026: Top 6 Residenciais | Minha Casa Fit</title>"
new_title = "<title>Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit</title>"
code = code.replace(old_title, new_title)

old_og_title = '<meta property="og:title" content="Melhores Estações de Musculação 2026: Top 6 Residenciais | Minha Casa Fit">'
new_og_title = '<meta property="og:title" content="Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit">'
code = code.replace(old_og_title, new_og_title)

old_desc = '<meta name="description" content="Ranking das 6 melhores estações de musculação residenciais de 2026: torre de peso em kg, polias, peck deck, biomecânica, espaço e preço monitorado no Mercado Livre.">'
new_desc = '<meta name="description" content="Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.">'
code = code.replace(old_desc, new_desc)

old_og_desc = '<meta property="og:description" content="Ranking das 6 melhores estações de musculação residenciais de 2026: torre de peso em kg, polias, peck deck, biomecânica, espaço e preço monitorado no Mercado Livre.">'
new_og_desc = '<meta property="og:description" content="Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.">'
code = code.replace(old_og_desc, new_og_desc)

# In JSON-LD:
old_json_title = '"name": "Melhores Estações de Musculação 2026: Top 6 Residenciais | Minha Casa Fit"'
new_json_title = '"name": "Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit"'
code = code.replace(old_json_title, new_json_title)

old_json_desc = '"description": "Ranking das 6 melhores estações de musculação residenciais de 2026: torre de peso em kg, polias, peck deck, biomecânica, espaço e preço monitorado no Mercado Livre."'
new_json_desc = '"description": "Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício."'
code = code.replace(old_json_desc, new_json_desc)

p_file.write_text(code, encoding="utf-8")
print("Title and description synced in build_ranking_page.py")
