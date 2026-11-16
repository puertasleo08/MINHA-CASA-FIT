import json
from pathlib import Path

# Paths
ROOT = Path(r"c:\TOP-FITNESS")
OUT_FILE = ROOT / "melhores-estacoes-de-musculacao.html"

# Technical and commercial data for the 6 gym stations
PRODUCTS = [
    {
        "pos": 1,
        "slug": "wct-fitness-10010003-80kg",
        "nome": "Estação de Musculação WCT Fitness 80kg (10010003)",
        "titulo_card": "WCT Fitness 10010003 80kg: a melhor estação de musculação residencial no geral",
        "badge": "Melhor no Geral",
        "badge_color": "bg-brand-gradient text-ink",
        "destaque": "Torre completa de 80 kg e altura de 2,00 m perfeita para apartamentos",
        "nota": "9.6",
        "preco_atual": 2466.00,
        "preco_de": 2899.00,
        "menor_historico": 2319.00,
        "link_afiliado": "https://meli.la/1JuCDnY",
        "torre_peso": "80 kg",
        "tipo_carga": "Torre de placas guiadas",
        "dimensoes": "142 × 112 × 200 cm",
        "peso_equipamento": "140 kg",
        "peso_max_usuario": "120 kg",
        "polias": "Nylon reforçado com rolamentos blindados",
        "banco": "Estofamento de alta densidade com apoio Scott",
        "reputacao": "4,7 de 5 (mais de 450 avaliações) · MercadoLíder Platinum",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "9.7"),
            ("Desempenho e polias · 25%", "9.6"),
            ("Ergonomia e biomecânica · 20%", "9.5"),
            ("Custo-benefício · 20%", "9.8"),
            ("Espaço e montagem · 10%", "9.2")
        ],
        "resumo": "A estação mais equilibrada e recomendada para quem quer montar uma academia completa em casa sem sofrer com falta de peso nos primeiros anos. Com uma torre de 80 kg em placas guiadas, atende perfeitamente da fase iniciante aos treinos intensos de hipertrofia. Sua altura de 2,00 m foi projetada para caber em qualquer apartamento sem raspar no teto.",
        "analise": """A WCT Fitness 10010003 (80 kg) conquistou o primeiro lugar em nossa avaliação pela combinação precisa de carga útil, robustez mecânica e excelente custo-benefício. Enquanto grande parte das estações residenciais de entrada é limitada a torres de 45 kg — que rapidamente atingem o platô de carga no supino e na puxada alta para um adulto que treina com consistência —, este modelo entrega 80 kg reais de placas selecionáveis por pino rápido.

Sua estrutura maciça pesa 140 kg quando montada com os pesos, conferindo uma ancoragem firme no chão que elimina qualquer oscilação ou balanço indesejado durante a execução de remadas pesadas ou peck deck. Os cabos de aço possuem revestimento protetor em nylon para deslizamento suave e menor atrito, rodando sobre roldanas de nylon injetado com rolamentos internos blindados.

Com 1,42 m de comprimento por 1,12 m de largura e exatos 2,00 m de altura, ela ocupa uma área de piso enxuta e passa com folga em cômodos com pé-direito padrão (2,40 m a 2,60 m). Acompanha banco scott para bíceps isolado, barra longa de puxada frontal e tornozeleira para exercícios de glúteo e flexão de pernas. Para uso em apartamentos, recomendamos apenas o uso de um tapete de EVA ou borracha de 15 mm sob a torre para amortecer o toque das placas.""",
        "indicado": "Quem busca uma estação de musculação definitiva para casa, quer evoluir na hipertrofia sem estagnar em poucos meses e precisa de uma máquina que caiba em apartamento com teto de altura padrão.",
        "nao_indicado": "Quem tem orçamento extremamente restrito abaixo de R$ 1.500 ou mora em local sem espaço para acomodar 140 kg de estrutura fixa.",
        "pros": [
            "Torre pesada de 80 kg de placas inclusa (progressão garantida por anos)",
            "Altura de 2,00 m: passa com folga em qualquer apartamento",
            "Estrutura sólida de 140 kg: zero instabilidade durante treinos pesados",
            "Excelente custo-benefício abaixo de R$ 2.500 para uma estação com 80 kg",
            "Acompanha banco Scott acolchoado, barra de puxada longa e barra curta"
        ],
        "contras": [
            "Montagem exige atenção minuciosa na passagem correta dos cabos de aço",
            "Módulo de pernas é focado em extensão e flexão (sem leg press horizontal)",
            "Peso total de 140 kg dificulta remanejamento constante após montada"
        ],
        "imagens_produto": [
            ("produto.webp", "Estação de Musculação WCT Fitness 80kg montada — vista principal", 616, 1056),
            ("produto-2.webp", "Detalhe da torre de peso de 80kg e banco da WCT Fitness", 1200, 1150),
            ("produto-3.webp", "Estrutura do supino e módulo de pernas WCT Fitness 80kg", 1200, 1095)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "WCT Fitness 80kg montada na sala de um comprador", 900, 1200),
            ("comprador-2.webp", "Detalhe das polias e torre na casa de cliente", 554, 1200),
            ("comprador-3.webp", "Estação WCT 80kg instalada em quarto residencial", 540, 1200),
            ("comprador-4.webp", "Usuário mostrando execução do exercício na WCT 80kg", 540, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-09-10", "preco": 2899.00},
            {"data": "2026-10-12", "preco": 2319.00},
            {"data": "2026-10-18", "preco": 2750.00},
            {"data": "2026-10-25", "preco": 2466.00},
            {"data": "2026-11-13", "preco": 2466.00}
        ]
    },
    {
        "pos": 2,
        "slug": "wct-fitness-10010006-45kg",
        "nome": "Estação de Musculação WCT Fitness 45kg (10010006)",
        "titulo_card": "WCT Fitness 10010006 45kg: a melhor estação de musculação compacta de entrada",
        "badge": "Melhor Entrada / Compacta",
        "badge_color": "bg-emerald-600 text-white",
        "destaque": "Preço abaixo de R$ 1.600 com torre de 45 kg completa para iniciantes",
        "nota": "9.2",
        "preco_atual": 1597.99,
        "preco_de": 1799.00,
        "menor_historico": 1449.00,
        "link_afiliado": "https://meli.la/1RYdCBU",
        "torre_peso": "45 kg",
        "tipo_carga": "Torre de placas guiadas",
        "dimensoes": "115 × 112 × 203 cm",
        "peso_equipamento": "89 kg",
        "peso_max_usuario": "120 kg",
        "polias": "Polias de nylon com rolamentos",
        "banco": "Estofamento anatômico revestido",
        "reputacao": "4,6 de 5 (mais de 680 avaliações) · Envio Rápido",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "8.9"),
            ("Desempenho e polias · 25%", "9.1"),
            ("Ergonomia e biomecânica · 20%", "9.0"),
            ("Custo-benefício · 20%", "9.8"),
            ("Espaço e montagem · 10%", "9.5")
        ],
        "resumo": "O melhor custo-benefício do Brasil para quem quer começar a treinar em casa investindo pouco. Já vem equipada com torre de 45 kg em placas, permitindo executar supino sentado, peck deck, puxador costas, remada baixa, bíceps e extensor de pernas sem necessidade de comprar anilhas avulsas.",
        "analise": """A WCT Fitness 10010006 (45 kg) é a campeã de vendas na categoria de entrada por um motivo indiscutível: entrega uma estação funcional com torre de placas completa na faixa dos R$ 1.500. É a solução perfeita para quem quer sair do sedentarismo, fazer treinos de condicionamento físico, tonificação muscular, reabilitação ou manter a forma sem pagar mensalidade de academia.

Seu design é um dos mais compactos da categoria: tem apenas 1,15 m de profundidade e 1,12 m de largura, o que facilita o posicionamento no canto de um dormitório, escritório ou varanda integrada. O peso total de 89 kg oferece firmeza suficiente para cargas moderadas e ainda permite movimentação caso seja necessário ajustar a posição no cômodo.

A biomecânica dos cabos atende com conforto usuários de até 1,82 m. A limitação natural desta máquina reside na capacidade de carga: devido à vantagem mecânica das polias compostas (razão de transmissão de aproximadamente 2:1 no supino e puxada), os 45 kg de placas geram uma sensação de esforço real equivalente a cerca de 23 a 30 kg na pegada. Para iniciantes e treinos com foco em resistência, é mais que suficiente; contudo, praticantes intermediários que buscam hipertrofia máxima atingirão o topo da torre em menos de um ano.""",
        "indicado": "Iniciantes, mulheres e homens que priorizam tonificação muscular, emagrecimento, reabilitação e pessoas com espaço reduzido que querem gastar o mínimo possível.",
        "nao_indicado": "Praticantes avançados de musculação pesada que precisam de cargas superiores a 40 kg reais em movimentos compostos.",
        "pros": [
            "Menor preço para uma estação completa com torre de placas incluída",
            "Super compacta: apenas 1,15 m de comprimento, cabe em qualquer canto",
            "Torre com proteção e seleção rápida por pino",
            "Mais de 25 variações de exercícios para todo o corpo",
            "Polias suaves e baixo nível de ruído em apartamentos"
        ],
        "contras": [
            "Torre de 45 kg fica leve para adultos após 6 a 9 meses de treino pesado",
            "Usuários acima de 1,85 m podem sentir amplitude limitada na puxada alta",
            "Banco não possui regulagem de altura vertical"
        ],
        "imagens_produto": [
            ("produto.webp", "Estação WCT Fitness 45kg — visão geral", 720, 1092),
            ("produto-2.webp", "Detalhe do supino e módulo peck deck 45kg", 1118, 1078),
            ("produto-3.webp", "Estrutura traseira e torre de placas 45kg", 1109, 1200)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "WCT Fitness 45kg montada no quarto de um comprador", 675, 1200),
            ("comprador-2.webp", "Cliente testando peck deck na estação 45kg", 675, 1200),
            ("comprador-3.webp", "Detalhe da torre instalada em apartamento", 817, 1200),
            ("comprador-4.webp", "Foto de comprador mostrando acabamento e soldas", 900, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-09-08", "preco": 1700.00},
            {"data": "2026-10-06", "preco": 1449.00},
            {"data": "2026-10-20", "preco": 1600.00},
            {"data": "2026-11-04", "preco": 1600.00},
            {"data": "2026-11-13", "preco": 1597.99}
        ]
    },
    {
        "pos": 3,
        "slug": "wct-fitness-10010007-multiestacao-204kg",
        "nome": "Multiestação Profissional WCT Fitness 204kg (10010007)",
        "titulo_card": "WCT Fitness 10010007 204kg: a estação mais completa e potente para espaços amplos",
        "badge": "Mais Completa e Potente",
        "badge_color": "bg-ink text-white border border-slate-700",
        "destaque": "Dupla torre com 204 kg de placas e 3 a 4 postos de treino simultâneo",
        "nota": "9.4",
        "preco_atual": 9499.00,
        "preco_de": 9990.00,
        "menor_historico": 9499.00,
        "link_afiliado": "https://meli.la/12oLoTh",
        "torre_peso": "204 kg",
        "tipo_carga": "Dupla torre de placas guiadas independentes",
        "dimensoes": "250 × 222 × 222 cm",
        "peso_equipamento": "Mais de 310 kg",
        "peso_max_usuario": "140 kg",
        "polias": "Aço e nylon de alta durabilidade com rolamentos duplos",
        "banco": "Múltiplos bancos de densidade profissional com regulagem",
        "reputacao": "5,0 de 5 estrelas em lojas especializadas e condomínios",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "9.9"),
            ("Desempenho e polias · 25%", "9.8"),
            ("Ergonomia e biomecânica · 20%", "9.6"),
            ("Custo-benefício · 20%", "8.5"),
            ("Espaço e montagem · 10%", "8.0")
        ],
        "resumo": "Uma verdadeira academia comercial dentro de casa. Com 204 kg de peso distribuídos em duas torres independentes, ela suporta treinos simultâneos de 3 a 4 pessoas, agregando módulo de supino/peck deck, crossover de polias, paralelas de calistenia, módulo de pernas com leg press e suporte para saco de boxe.",
        "analise": """A WCT Fitness 10010007 (204 kg) é um equipamento de calibre pesado destinado a quem não aceita concessões: proprietários de residências com espaço dedicado (garagem fitness, edícula ou sala de treino), estúdios de personal trainer e condomínios residenciais. 

O grande diferencial é a presença de duas baterias de peso independentes somando 204 kg. Isso permite que dois usuários executem exercícios pesados ao mesmo tempo (por exemplo, um no supino com 80 kg e outro na puxada alta com 70 kg) sem interferência de cabos. Além disso, a máquina integra uma estação de barra paralela com apoio acolchoado para abdômen (elevação de pernas), suporte superior para saco de pancada e banco regulável.

A espessura das paredes de aço carbono e a pintura texturizada garantem durabilidade para décadas de treino contínuo. As polias são reforçadas com rolamentos blindados de baixo ruído, proporcionando um curso linear e sem trancos. Por exigir uma área mínima de 3,5 m por 3,0 m para circulação confortável e pesar mais de 300 kg somando estrutura e anilhas, sua montagem deve ser planejada no cômodo definitivo.""",
        "indicado": "Famílias onde mais de uma pessoa treina ao mesmo tempo, praticantes avançados que precisam de muita carga, condomínios e casas com espaço fitness dedicado.",
        "nao_indicado": "Apartamentos pequenos, cômodos apertados ou pessoas que procuram uma solução básica individual.",
        "pros": [
            "204 kg de carga total: capacidade profissional inesgotável para qualquer usuário",
            "Permite treino simultâneo de até 3 a 4 pessoas em módulos independentes",
            "Estrutura maciça em aço tubular de alta espessura com estabilidade absoluta",
            "Integra paralelas de calistenia, barra fixa e suporte de saco de boxe",
            "Cabos de aço aeronáutico com revestimento protetor antiatrito"
        ],
        "contras": [
            "Investimento financeiro elevado (faixa de R$ 9.500)",
            "Ocupa 2,5 m × 2,2 m de área montada e requer teto alto",
            "Montagem complexa que necessita de pelo menos duas pessoas"
        ],
        "imagens_produto": [
            ("produto.webp", "Multiestação WCT Fitness 204kg — vista completa com todos os módulos", 1188, 1056),
            ("produto-2.webp", "Módulo de paralelas, abdominal e saco de pancada", 1200, 1156),
            ("produto-3.webp", "Dupla torre de placas e sistema de cabos reforçados", 1200, 1146),
            ("produto-4.webp", "Vista lateral da multiestação 204kg montada", 1191, 616)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "Multiestação 204kg montada em garagem fitness de cliente", 900, 1200),
            ("comprador-2.webp", "Detalhe da estrutura pesada de aço instalada", 900, 1200),
            ("comprador-3.webp", "Comprador mostrando os cabos e polias da torre dupla", 900, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-11-13", "preco": 9499.00}
        ]
    },
    {
        "pos": 4,
        "slug": "uplift-vektor-trio-v-squat-85kg",
        "nome": "Estação Uplift Vektor Trio V-Squat 85kg",
        "titulo_card": "Uplift Vektor Trio V-Squat 85kg: inovação biomecânica com agachamento guiado",
        "badge": "Melhor Biomecânica / Pernas",
        "badge_color": "bg-orange-700 text-white",
        "destaque": "Módulo exclusivo V-Squat em arco ergonômico + torre de 85 kg",
        "nota": "9.1",
        "preco_atual": 7338.91,
        "preco_de": 7800.00,
        "menor_historico": 7338.91,
        "link_afiliado": "https://meli.la/17ogXgG",
        "torre_peso": "85 kg",
        "tipo_carga": "Torre de placas guiadas + calistenia",
        "dimensoes": "200 × 270 × 235 cm",
        "peso_equipamento": "230 kg",
        "peso_max_usuario": "120 kg",
        "polias": "Polias de precisão com rolamentos industriais",
        "banco": "Plataforma inclinada antiderrapante e banco ergonômico",
        "reputacao": "Excelente avaliação técnica entre preparadores físicos",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "9.6"),
            ("Desempenho e polias · 25%", "9.4"),
            ("Ergonomia e biomecânica · 20%", "9.7"),
            ("Custo-benefício · 20%", "8.2"),
            ("Espaço e montagem · 10%", "8.4")
        ],
        "resumo": "A estação mais inovadora do mercado para quem leva o treino de pernas a sério. Incorpora o sistema patenteado V-Squat (agachamento guiado em arco anatômico com suporte de ombros acolchoado), eliminando a compressão lombar do agachamento livre. Traz ainda torre de 85 kg, polias reguláveis e barra de tração para calistenia.",
        "analise": """O grande calcanhar de aquiles da maioria das estações de musculação residenciais sempre foi o treino de pernas, que se limita quase sempre a uma simples cadeira extensora. A Uplift revolucionou este conceito na Vektor Trio ao integrar uma plataforma com módulo **V-Squat** de nível comercial. 

O movimento no V-Squat guia o quadril em uma curva biomecânica que protege a coluna vertebral, direcionando 100% da sobrecarga para os quadríceps, isquiotibiais e glúteos, com total segurança mesmo na falha concêntrica. Para o tronco e membros superiores, a máquina dispõe de torre de 85 kg com curso suave, módulos de puxada alta, peck deck e barra multifuncional para barra fixa (chin-ups e pull-ups).

O equipamento pesa 230 kg em aço de alta resistência com soldas robóticas e acabamento preto fosco eletrostático. Atenção apenas às dimensões: sua altura de 2,35 m e largura de 2,70 m demandam um ambiente com pé-direito confortável (mínimo de 2,45 m para permitir a execução da barra fixa sem encostar a cabeça no teto).""",
        "indicado": "Praticantes que querem dar ênfase total em membros inferiores sem abrir mão de treinar peito, costas e braços, além de adeptos de calistenia.",
        "nao_indicado": "Apartamentos com teto rebaixado (pé-direito menor que 2,40 m) ou quem dispõe de espaço estreito.",
        "pros": [
            "Módulo exclusivo V-Squat: o melhor treino de pernas em estação residencial",
            "Torre de 85 kg com placas de corte preciso e regulagem rápida",
            "Barra superior de calistenia com múltiplas pegadas (pronada, supinada e neutra)",
            "Acabamento industrial de primeira linha e pintura eletrostática a pó",
            "Biomecânica superior que protege a região lombar e articulações"
        ],
        "contras": [
            "Altura elevada de 2,35 m exige pé-direito alto (mínimo de 2,45 m)",
            "Largura ampla de 2,70 m demanda espaço generoso no cômodo",
            "Preço acima de R$ 7.000 voltado ao segmento premium"
        ],
        "imagens_produto": [
            ("produto.webp", "Estação Uplift Vektor Trio — vista frontal completa", 959, 1200),
            ("produto-2.webp", "Módulo V-Squat com plataforma inclinada e apoio de ombro", 1200, 1200),
            ("produto-3.webp", "Torre de placas de 85kg e roldanas industriais", 1200, 1200),
            ("produto-4.webp", "Barra de tração e calistenia superior", 1200, 1200),
            ("produto-5.webp", "Detalhe da estrutura de aço tubular reforçada", 1200, 1200)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "Uplift Vektor Trio instalada no estúdio de um comprador", 675, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-11-13", "preco": 7338.91}
        ]
    },
    {
        "pos": 5,
        "slug": "wct-fitness-supino-voador-residencial",
        "nome": "Estação de Musculação WCT Fitness com Supino e Voador Residencial",
        "titulo_card": "WCT Fitness Supino e Voador Residencial: a melhor para progressão com anilhas livres",
        "badge": "Melhor para Anilhas Livres",
        "badge_color": "bg-slate-700 text-white",
        "destaque": "Suporta até 250 kg no supino e permite carregar anilhas progressivas",
        "nota": "8.8",
        "preco_atual": 3297.00,
        "preco_de": 6824.00,
        "menor_historico": 3297.00,
        "link_afiliado": "https://meli.la/32HbchR",
        "torre_peso": "Carregamento por anilhas livres",
        "tipo_carga": "Anilhas convencionais ou olímpicas (suporta até 250 kg)",
        "dimensoes": "240 × 114 × 197 cm",
        "peso_equipamento": "Cerca de 65 kg (estrutura)",
        "peso_max_usuario": "150 kg",
        "polias": "Polias de nylon com cabo de aço",
        "banco": "Banco regulável em 3 níveis (reto, inclinado e declinado)",
        "reputacao": "4,7 de 5 estrelas · Altíssima durabilidade comprovada",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "9.0"),
            ("Desempenho e polias · 25%", "8.7"),
            ("Ergonomia e biomecânica · 20%", "8.9"),
            ("Custo-benefício · 20%", "8.8"),
            ("Espaço e montagem · 10%", "8.5")
        ],
        "resumo": "A escolha dos praticantes da 'velha escola' que adoram o supino livre com barra pesada. Em vez de uma torre fechada com limite de placas, este aparelho opera com postes de anilhas livres: suporta até 250 kg no suporte de supino, 120 kg na torre de puxada e 100 kg no módulo de pernas, além de trazer banco inclinável e banco scott.",
        "analise": """A Estação WCT Fitness com Supino e Voador Residencial tem uma proposta diferente das máquinas com pilha de placas: ela foi projetada para quem já possui ou planeja montar uma coleção de anilhas e barras. A grande vantagem é que você nunca terá um 'teto' de peso imposto pela máquina; basta adicionar mais anilhas conforme sua força aumenta.

A estrutura permite executar supino reto, inclinado e declinado com barra convencional (a partir de 1,80 m), suportando impressionantes 250 kg no suporte com travas de segurança. Acoplada à parte traseira, ela traz uma torre com suporte para anilhas conectada a cabos de aço para puxada alta (lat pulldown), peck deck articulado e remada baixa.

O banco anatômico possui múltiplas regulagens angulares e traz acoplado um extensor/flexor de pernas capaz de suportar até 100 kg em anilhas. A principal ressalva para quem está começando do zero é que ela normalmente não acompanha as anilhas nem a barra de supino, que precisam ser adquiridas separadamente.""",
        "indicado": "Quem já possui anilhas em casa, atletas de força que priorizam o supino livre pesado e quem busca versatilidade infinita de carga.",
        "nao_indicado": "Quem busca a comodidade do pino seletor de carga instantâneo ou quem não tem anilhas e teria que investir extra para começar.",
        "pros": [
            "Sem teto de peso rígido: suporta até 250 kg no supino com barra",
            "Banco reclinável em 3 posições: reto, inclinado e declinado",
            "Acompanha módulo scott acolchoado para rosca bíceps",
            "Excelente durabilidade com estrutura mecânica simples e robusta",
            "Combina peso livre clássico com a segurança de cabos para dorsais"
        ],
        "contras": [
            "Não acompanha as anilhas e a barra longa de supino de fábrica",
            "Trocar as anilhas manualmente entre os exercícios exige mais tempo",
            "Comprimento montado de 2,40 m exige cômodo longo"
        ],
        "imagens_produto": [
            ("produto.webp", "Estação WCT Supino e Voador com banco inclinável — visão frontal", 1136, 1064),
            ("produto-2.webp", "Detalhe do suporte de barra e módulo de pernas", 1200, 1141),
            ("produto-3.webp", "Banco scott e torre de puxada para anilhas", 1200, 1145)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "WCT Supino montada com barra e anilhas de comprador", 900, 1200),
            ("comprador-2.webp", "Detalhe da torre de puxada e cabos montados", 675, 1200),
            ("comprador-3.webp", "Comprador demonstrando a firmeza do banco", 675, 1200),
            ("comprador-4.webp", "Foto do conjunto completo instalado na sala de treino", 900, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-11-13", "preco": 3297.00}
        ]
    },
    {
        "pos": 6,
        "slug": "arcielo-home-estacao-suporte-multifuncional",
        "nome": "Suporte e Estação Multifuncional Arcielo Home (Aço Carbono)",
        "titulo_card": "Arcielo Home Suporte Multifuncional: o mais barato para agachamento e supino livre",
        "badge": "Mais Econômica (Peso Livre)",
        "badge_color": "bg-slate-500 text-white",
        "destaque": "Chapas em aço carbono com suporte de 200 kg por R$ 900,00",
        "nota": "8.3",
        "preco_atual": 900.00,
        "preco_de": 1060.00,
        "menor_historico": 900.00,
        "link_afiliado": "https://meli.la/2fCaumy",
        "torre_peso": "Sem torre (peso livre)",
        "tipo_carga": "Suporte de peso livre (acompanha barra)",
        "dimensoes": "108 × 153 × 107 cm",
        "peso_equipamento": "30 kg",
        "peso_max_usuario": "200 kg de capacidade de carga",
        "polias": "Não possui sistema de polias",
        "banco": "Não acompanha banco",
        "reputacao": "Excelente para treino funcional e agachamentos em casa",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "8.8"),
            ("Desempenho e polias · 25%", "7.5"),
            ("Ergonomia e biomecânica · 20%", "8.4"),
            ("Custo-benefício · 20%", "9.6"),
            ("Espaço e montagem · 10%", "8.5")
        ],
        "resumo": "A opção de entrada absoluta para quem deseja treinar movimentos compostos básicos com barra (agachamento, desenvolvimento, levantamento terra e supino caso já tenha um banco) gastando menos de R$ 1.000. Feita em chapas resistentes de aço carbono, aguenta até 200 kg de carga.",
        "analise": """O Suporte Multifuncional Arcielo Home não é uma estação de cabos com polias, mas sim um rack/suporte de agachamento e desenvolvimento em aço carbono com capacidade de carga de 200 kg. Ele entrou em nosso ranking para atender o público que busca a maior economia possível para treinar movimentos fundamentais de força em casa.

Com estrutura pesando 30 kg, ele é fácil de mover e montar, ocupando 1,08 m de profundidade e 1,53 m de largura. Permite posicionar a barra em várias alturas para agachamento livre, stiff, afundo búlgaro, encolhimento de trapézio e desenvolvimento militar. Se você adicionar um banco reto avulso, ele se transforma em um supino estável.

O ponto a ter em mente é sua simplicidade: não possui torre de polias, cabos, peck deck ou módulo extensor. Portanto, exercícios de isolamento para tríceps na corda ou puxadas de costas dependem de adaptações ou peso livre. Porém, pelo valor de R$ 900,00 e já vindo com barra incluída, é uma base de treino fantástica para quem tem orçamento restrito.""",
        "indicado": "Quem busca gastar o mínimo possível, foca em agachamento e levantamentos básicos com barra ou quer montar uma academia de peso livre progressiva.",
        "nao_indicado": "Quem deseja uma estação completa com cabos, polias, peck deck e banco de supino integrado de fábrica.",
        "pros": [
            "Menor preço absoluto do ranking (R$ 900,00)",
            "Chapas de aço carbono espessas com suporte garantido de até 200 kg",
            "Acompanha barra no pacote",
            "Ideal para agachamento livre, stiff, desenvolvimento e trapézio",
            "Fácil de transportar e rápida de montar"
        ],
        "contras": [
            "Não possui sistema de polias nem cabos de aço",
            "Não inclui banco de exercícios nem anilhas",
            "Não oferece exercícios guiados para iniciantes que precisam de suporte"
        ],
        "imagens_produto": [
            ("produto.webp", "Suporte multifuncional Arcielo Home — vista principal", 1095, 1200),
            ("produto-2.webp", "Detalhe dos encaixes e chapas de aço carbono", 1024, 1024),
            ("produto-3.webp", "Estrutura e regulagem de altura da barra", 1024, 1024)
        ],
        "imagens_compradores": [
            ("comprador-1.webp", "Suporte Arcielo montado na residência de comprador", 675, 1200),
            ("comprador-2.webp", "Detalhe da barra apoiada no suporte", 675, 1200),
            ("comprador-3.webp", "Cliente executando agachamento no suporte", 675, 1200)
        ],
        "historico_pontos": [
            {"data": "2026-10-01", "preco": 1060.00},
            {"data": "2026-10-18", "preco": 900.00},
            {"data": "2026-10-29", "preco": 980.00},
            {"data": "2026-11-13", "preco": 900.00}
        ]
    }
]

# FAQ data
FAQS = [
    (
        "Qual é a melhor estação de musculação residencial em 2026?",
        "No ranking independente da Minha Casa Fit, a melhor estação de musculação no geral é a WCT Fitness 80kg (modelo 10010003, nota 9,6): traz torre pesada de 80 kg em placas guiadas, estrutura estável de 140 kg, altura de 2,00 m perfeita para apartamentos e preço abaixo de R$ 2.500. Para quem busca gastar o mínimo com torre guiada, a melhor compacta de entrada é a WCT Fitness 45kg (modelo 10010006, nota 9,2). Para espaços amplos e treinos em família ou condomínio, a mais potente é a Multiestação WCT 204kg (nota 9,4)."
    ),
    (
        "Quantos quilos de carga deve ter a torre da estação para valer a pena?",
        "Para iniciantes, idosos e treinos de tonificação e perda de peso, uma torre de 45 kg atende bem no primeiro ano. No entanto, para praticantes com foco em hipertrofia ou ganho de força, a torre de 45 kg atinge o platô de carga rapidamente (em 6 a 9 meses), pois a relação de polias 2:1 reduz o esforço real para cerca de 23 kg a 30 kg no supino e puxador. Nesses casos, recomendamos fortemente escolher um modelo com torre de 80 kg a 85 kg ou optar por estações com anilhas livres para garantir progressão contínua."
    ),
    (
        "Estação de musculação cabe em apartamento sem estragar o chão ou incomodar vizinhos?",
        "Sim, desde que você verifique duas coisas: o pé-direito do cômodo e o isolamento acústico no piso. A maioria dos apartamentos tem teto entre 2,40 m e 2,60 m, o que acomoda com folga modelos de até 2,10 m de altura como a WCT Fitness 80kg (2,00 m). Para proteger o piso e evitar que o impacto das placas de peso ecoe para o vizinho de baixo, é essencial instalar um tapete de borracha vulcanizada ou placas de EVA de 15 mm a 20 mm sob a base da torre e lubrificar as guias de metal com silicone spray neutro."
    ),
    (
        "Qual é a diferença entre relação de transmissão das polias 1:1 e 2:1?",
        "A relação de transmissão define o peso real sentido pelo praticante. Na relação 1:1, cada 10 kg na torre correspondem a 10 kg de resistência no cabo. Na relação 2:1 (a mais comum em estações residenciais com polia móvel dupla), há uma vantagem mecânica de 50%: mover 40 kg de placas gera uma sensação de esforço de aproximadamente 20 kg a 25 kg reais. Por isso, uma torre de 80 kg é muito mais vantajosa para exercícios de peito e costas do que uma torre de 45 kg."
    ),
    (
        "É melhor comprar estação com torre de placas fechada ou estação de anilhas livres?",
        "A torre de placas oferece a maior conveniência e segurança: você altera a carga em segundos apenas mudando o pino seletor, sem risco de derrubar pesos no chão. Já a estação de anilhas livres (como a WCT Supino e Voador) permite cargas muito mais altas (suporta 250 kg no supino) e custa menos para quem já tem anilhas em casa, mas exige carregar e descarregar as barras manualmente entre as séries."
    ),
    (
        "Quais cuidados de manutenção uma estação de musculação exige para durar anos?",
        "A manutenção é simples e rápida: a cada 30 a 60 dias, aplique silicone spray lubrificante nas duas barras-guia cromadas onde as placas deslizam (nunca use graxa grossa ou óleos derivados de petróleo, pois acumulam poeira). Verifique periodicamente o aperto dos parafusos com chave adequada e inspecione o revestimento dos cabos de aço para garantir que não haja desgaste prematuro por atrito nas roldanas."
    )
]

print("Script base preparado. Total de produtos:", len(PRODUCTS), "Total de FAQs:", len(FAQS))
