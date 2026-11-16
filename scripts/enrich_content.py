from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")
p_file = ROOT / "scripts/build_ranking_page.py"
code = p_file.read_text(encoding="utf-8")

# Let's add an expert subsection in "Guia de Compra":
# Let's see: after section 7 (Onde comprar com segurança), let's add section 8 and 9:
old_section_7 = """<h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">7. Onde comprar com segurança e compra garantida</h3>
          <p class="text-brand-muted">Dê preferência a lojas oficiais e revendedores certificados no Mercado Livre que ofereçam Compra Garantida, envio rápido com rastreamento e frete segurado. Verifique se a transportadora entrega no seu andar caso more em prédio, pois as caixas chegam a pesar mais de 100 kg divididas em volumes separados.</p>"""

new_sections = """<h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">7. Onde comprar com segurança e compra garantida</h3>
          <p class="text-brand-muted">Dê preferência a lojas oficiais e revendedores certificados no Mercado Livre que ofereçam Compra Garantida, envio rápido com rastreamento e frete segurado. Verifique se a transportadora entrega no seu andar caso more em prédio, pois as caixas chegam a pesar mais de 100 kg divididas em volumes separados.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">8. Comparativo de mercado: WCT Fitness, PodiumFit ME200 e outras ótimas opções</h3>
          <p class="text-brand-muted">Ao pesquisar no mercado nacional, você encontrará concorrentes conhecidas como a <strong>PodiumFit ME200</strong>, além de modelos da Kikos, Dream Fitness e Athletic. Em nossos top comparativos de equipamentos fitness, analisamos as 4 melhores estações de musculação mais vendidas para entender qual é realmente uma boa estação para a sua casa em 2026. A PodiumFit ME200 é uma estação compacta popular de musculação 45kg, muito procurada por iniciantes para treinos em casa. No entanto, em nossa análise comparativa detalhada, a estação musculação 80kg da WCT Fitness superou a concorrência na capacidade de carga e na durabilidade da estrutura metálica, sendo a melhor escolha da melhor estação para quem deseja progressão de carga duradoura sem estagnação.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">9. Versatilidade de exercícios: banco ajustável, banco declinado e acessórios</h3>
          <p class="text-brand-muted">Para garantir um treino completo para todos os grupos musculares na sua academia residencial, a variedade de exercícios é fundamental. Uma estacao de musculacao eficiente deve permitir alternar facilmente entre exercícios como supino plano, inclinado e banco declinado. Fique atento também aos acessorios inclusos no kit: a presença de uma barra longa de puxada, barra triceps reta ou em V, tornozeleira de velcro e banco ajustável ou almofada de braço para rosca Scott expande as possibilidades do treino. Combinar a estação com um par de halter ou anilhas adicionais permite trabalhar movimentos de estabilização articular, completando sua academia com o peso máximo suportado seguro para sua evolução contínua.</p>"""

code = code.replace(old_section_7, new_sections)

# Also let's ensure intro paragraph in Hero includes target terms:
old_hero_intro = """<p class="mt-5 text-base leading-relaxed text-brand-muted md:text-lg">Analisamos e comparamos tecnicamente as 6 melhores <strong class="text-ink">estações de musculação residenciais</strong> para quem busca <strong class="text-ink">treinar em casa</strong> com segurança e resultados de academia. Cruzamos a <strong class="text-ink">carga da torre de peso</strong> (de 45 kg a 204 kg), o sistema de <strong class="text-ink">polias e cabos</strong>, as dimensões montadas, o pé-direito necessário, a estabilidade da estrutura em aço carbono e o histórico real de preço no Mercado Livre.</p>"""

new_hero_intro = """<p class="mt-5 text-base leading-relaxed text-brand-muted md:text-lg">Descubra a melhor estação de musculação para o seu perfil e comece a treinar em casa com uma academia completa em casa. Em nossos top comparativos do top 10 do mercado brasileiro, avaliamos as melhores <strong class="text-ink">estações de musculação residenciais</strong> com foco no melhor custo-benefício. Cruzamos a carga da torre de peso (de 45 kg a 204 kg), o sistema de polias e cabos, o peso máximo suportado, as dimensões montadas, o pé-direito necessário e a estabilidade da estrutura em aço carbono com o histórico real de preço no Mercado Livre.</p>"""

code = code.replace(old_hero_intro, new_hero_intro)

p_file.write_text(code, encoding="utf-8")
print("Content enriched.")
