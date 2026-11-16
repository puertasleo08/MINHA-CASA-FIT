import json
import re
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")

# Let's read build_review_wct_80kg.py
script_file = ROOT / "scripts/build_review_wct_80kg.py"
code = script_file.read_text(encoding="utf-8")

# 1. Update Title and Meta Description in JSON-LD and HTML:
new_title = "Estação de Musculação WCT Fitness 80kg: Estação Musculação 80kg Multifuncional WCT | Minha Casa Fit"
new_desc = "Review da estação de musculação WCT Fitness 80kg: equipamento ideal para exercícios de peitoral, ganho de massa e treino de cada músculo. A WCT 80kg tem o melhor custo beneficio do mercado."
new_h1 = "Estação de Musculação WCT Fitness 80kg (10010003): Review da Estação Musculação 80kg Multifuncional WCT Fitness Residencial"

# In JSON-LD
code = re.sub(r'"name": "Estação de Musculação WCT Fitness 80kg: Review, Ficha Técnica e Preço \| Minha Casa Fit"', f'"name": "{new_title}"', code)
code = re.sub(r'"description": "Review da estação de musculação WCT Fitness 80kg \(10010003\): torre de 80 kg de placas, polias, banco Scott, supino e peck deck\. Preço, ficha técnica e veredito\."', f'"description": "{new_desc}"', code)
code = re.sub(r'"headline": "Estação de Musculação WCT Fitness 80kg \(10010003\): Review Completa da Estação Multifuncional Residencial"', f'"headline": "{new_h1}"', code)

# In HTML tags
code = re.sub(r'<title>.*?</title>', f'<title>{new_title}</title>', code)
code = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{new_desc}">', code)
code = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{new_title}">', code)
code = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{new_desc}">', code)
code = re.sub(r'<h1 class="relative mb-5 font-display text-3xl font-black leading-tight text-ink md:text-\[2\.5rem\]">.*?</h1>', f'<h1 class="relative mb-5 font-display text-3xl font-black leading-tight text-ink md:text-[2.5rem]">{new_h1}</h1>', code)

# 2. Update H2s:
old_h2_resumo = '<h2 id="resumo-titulo" class="mb-4 text-sm font-extrabold uppercase tracking-[0.14em] text-orange-700">Resumo rápido da Estação WCT Fitness 80kg</h2>'
new_h2_resumo = '<h2 id="resumo-titulo" class="mb-4 text-sm font-extrabold uppercase tracking-[0.14em] text-orange-700">Resumo rápido: vale a pena ter esta estação de musculação residencial para treino em casa ou academia?</h2>'
code = code.replace(old_h2_resumo, new_h2_resumo)

old_h2_veredito = '<h2 id="veredito-titulo" class="mb-4 text-sm font-bold uppercase tracking-wide text-brand-dim">Veredito: a estação de musculação WCT Fitness 80kg é boa e vale a pena?</h2>'
new_h2_veredito = '<h2 id="veredito-titulo" class="mb-4 text-sm font-bold uppercase tracking-wide text-brand-dim">Veredito: a estação musculação 80kg multifuncional WCT Fitness é boa em resistência e peso?</h2>'
code = code.replace(old_h2_veredito, new_h2_veredito)

old_h2_perfil = '<h2 id="perfil-titulo" class="font-display text-2xl font-black md:text-3xl">Para quem a estação WCT 80kg é ou não recomendada</h2>'
new_h2_perfil = '<h2 id="perfil-titulo" class="font-display text-2xl font-black md:text-3xl">Perfil de treino: para quem a estação de musculação de 45kg ou 80kg é recomendada</h2>'
code = code.replace(old_h2_perfil, new_h2_perfil)

old_h2_pros = '<h2 id="pros-contras-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Prós e contras da <span class="text-orange-600">Estação WCT Fitness 80kg</span></h2>'
new_h2_pros = '<h2 id="pros-contras-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Prós e contras da estação de musculação 80kg WCT Fitness multifuncional</h2>'
code = code.replace(old_h2_pros, new_h2_pros)

old_h2_ficha = '<h2 id="ficha-titulo" class="mb-2 font-display text-2xl font-black md:text-3xl">Ficha técnica da <span class="text-orange-600">WCT Fitness 80kg (10010003)</span></h2>'
new_h2_ficha = '<h2 id="ficha-titulo" class="mb-2 font-display text-2xl font-black md:text-3xl">Ficha técnica da estação de musculação WCT Fitness 80kg com banco Scott e suporte</h2>'
code = code.replace(old_h2_ficha, new_h2_ficha)

old_h2_espaco = '<h2 id="espaco-titulo" class="font-display text-2xl font-black md:text-3xl">📐 A WCT Fitness 80kg cabe na sua casa?</h2>'
new_h2_espaco = '<h2 id="espaco-titulo" class="font-display text-2xl font-black md:text-3xl">📐 Espaço e instalação: a estação de musculação residencial cabe na sua casa ou academia?</h2>'
code = code.replace(old_h2_espaco, new_h2_espaco)

old_h2_economia = '<h2 id="economia-titulo" class="font-display text-2xl font-black md:text-3xl">🧮 Academia x casa: em quanto tempo a WCT 80kg se paga?</h2>'
new_h2_economia = '<h2 id="economia-titulo" class="font-display text-2xl font-black md:text-3xl">🧮 Academia x casa: quanto você economiza treinando com uma estação de musculação</h2>'
code = code.replace(old_h2_economia, new_h2_economia)

old_h2_hist = '<h2 id="historico-titulo" class="font-display text-2xl font-black md:text-3xl">📉 Histórico de preço da WCT Fitness 80kg</h2>'
new_h2_hist = '<h2 id="historico-titulo" class="font-display text-2xl font-black md:text-3xl">📉 Histórico de preço da estação de musculação WCT Fitness 80kg no mercado</h2>'
code = code.replace(old_h2_hist, new_h2_hist)

old_h2_precos = '<h2 id="precos-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Onde comprar a Estação WCT Fitness 80kg <span class="text-orange-600">mais barato</span></h2>'
new_h2_precos = '<h2 id="precos-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Onde comprar a estação de musculação WCT Fitness 80kg com melhor custo-benefício</h2>'
code = code.replace(old_h2_precos, new_h2_precos)

old_h2_outros = '<h2 id="outros-modelos-titulo" class="font-display text-2xl font-black md:text-3xl">Outros modelos da categoria <span class="text-orange-600">para comparar</span></h2>'
new_h2_outros = '<h2 id="outros-modelos-titulo" class="font-display text-2xl font-black md:text-3xl">Comparativo de aparelhos: WCT 80kg vs estação de musculação de 45kg vs anilha e supino</h2>'
code = code.replace(old_h2_outros, new_h2_outros)

old_h2_analise = '<h2 id="analise-titulo" class="mb-4 font-display text-2xl font-black md:text-3xl">Análise detalhada da <span class="text-orange-600">Estação de Musculação WCT Fitness 80kg</span></h2>'
new_h2_analise = '<h2 id="analise-titulo" class="mb-4 font-display text-2xl font-black md:text-3xl">Análise detalhada: supino, voador, ombro, pulley e variações de exercícios na WCT 80kg</h2>'
code = code.replace(old_h2_analise, new_h2_analise)

# 3. Add rich semantic terms to intro and analysis paragraphs:
# Let's enrich the hero intro paragraph:
old_hero_p = """<p class="relative mb-6 text-base leading-relaxed text-brand-muted md:text-lg">A <strong class="text-ink">estação de musculação WCT Fitness 80kg</strong> (código de modelo 10010003), frequentemente pesquisada como estação musculação 80kg multifuncional wct ou wct 80kg, é a campeã incontestável do nosso ranking de academias residenciais em 2026. Com torre pesada de 80 kg de placas guiadas, estrutura em aço carbono de 140 kg e mais de 30 variações de exercícios com precisão e força no conforto da sua residência, ela entrega o melhor custo beneficio do mercado nacional para hipertrofia sem estagnação.</p>"""

new_hero_p = """<p class="relative mb-6 text-base leading-relaxed text-brand-muted md:text-lg">A <strong class="text-ink">estação de musculação WCT Fitness 80kg</strong> (código 10010003), também procurada como estação musculação 80kg multifuncional wct fitness, estação de musculação 80kg wct ou simplesmente estacao wct 80kg, é a campeã absoluta em nosso ranking. Este equipamento completo é ideal para treinos eficazes em casa, permitindo fazer vários tipos de exercícios com mais precisão e força no conforto da sua residência. Com um sistema de cabos reforçados, suporte estrutural em aço para usuários de até 120kg e pintura de alta qualidade, ela exercita e tonifica os músculos de braços, peitoral, costas, ombro e perna com o melhor custo beneficio do mercado.</p>"""

code = code.replace(old_hero_p, new_hero_p)

# Let's add extra detailed technical subsections to section #analise:
extra_analise = """
          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">8. Variedade anatômica: como a estação permite fazer vários tipos de exercícios</h3>
          <p class="mb-4 text-brand-muted">Projetada para atender desde o condicionamento físico básico até treinos pesados de ganho de massa muscular, a estação musculação 80kg multifuncional wct fitness permite trabalhar praticamente todos os grupamentos do corpo com postura alinhada e suporte biomecânico. No módulo superior com pulley alto e cabo revestido de aço, o atleta exercita dorsais e tríceps no cabo com estabilidade. Já na polia inferior conectada à barra curta ou tornozeleira, você pode trabalhar glúteo, bíceps, remada baixa, ombro e antebraço. A presença do módulo peck deck (deck / fly) com almofadas densas protege a articulação glenoumeral e isola o peitoral maior em toda a curva de tensão.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">9. Treinos eficazes em casa: força e resistência com sobrecarga progressiva</h3>
          <p class="mb-4 text-brand-muted">Para atingir resultados expressivos de força e resistência, o estímulo mecânico sobre o músculo precisa ser contínuo. Ao contrário de uma simples estação de musculação de 45kg que rapidamente limita a progressão, a torre de 80kg da WCT garante degraus consistentes de carga de 5 em 5 kg. Além disso, para quem já possui anilha ou halter em casa ou academia, o aparelho serve de base ergonômica perfeita: o banco scott suporta rosca scott com halteres avulsos, ampliando ainda mais a variedade do seu treinamento residencial. A pintura eletrostática a pó e o suporte soldado em tubos de aço com capacidade para usuários de até 120kg asseguram uma vida útil de muitos anos sem folgas mecânicas.</p>
"""

code = code.replace('</article>\n      </section>\n\n      <!-- CONCLUSÃO COM CTA -->', extra_analise + '</article>\n      </section>\n\n      <!-- CONCLUSÃO COM CTA -->')

script_file.write_text(code, encoding="utf-8")
print("build_review_wct_80kg.py updated with rich semantic terms.")
