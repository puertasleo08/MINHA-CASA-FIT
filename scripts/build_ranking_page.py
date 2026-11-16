import json
import re
from pathlib import Path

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
        "dim_c": 142,
        "dim_l": 112,
        "dim_a": 200,
        "peso_equipamento": "140 kg",
        "peso_max_usuario": "120 kg",
        "polias": "Nylon injetado com rolamentos blindados",
        "banco": "Estofamento de alta densidade com apoio Scott",
        "reputacao": "4,7 de 5 (mais de 450 avaliações) · MercadoLíder Platinum",
        "criterios": [
            ("Estrutura e durabilidade · 25%", "9.7"),
            ("Desempenho e polias · 25%", "9.6"),
            ("Ergonomia e biomecânica · 20%", "9.5"),
            ("Custo-benefício · 20%", "9.8"),
            ("Espaço e montagem · 10%", "9.2")
        ],
        "resumo": "A melhor estação de musculação residencial para quem deseja treinar em casa com progressão real de carga. Acompanha torre de 80 kg de placas guiadas, estrutura em aço carbono com 140 kg de peso total (zero balanço), altura de 2,00 m ideal para apartamentos com teto padrão e banco Scott acolchoado.",
        "analise": """A WCT Fitness 10010003 (80 kg) conquistou com folga o 1º lugar em nossa avaliação técnica e custo-benefício. O maior problema enfrentado por quem compra estações de musculação residenciais é a estagnação rápida: os modelos comuns de entrada vêm com apenas 45 kg de placas que, devido à desmultiplicação 2:1 das polias móveis, geram uma resistência real de cerca de 23 kg a 30 kg na pegada do supino e da puxada. Para um adulto saudável treinando hipertrofia, essa carga zera em menos de 8 meses.

Com a torre pesada de 80 kg da WCT 10010003, essa limitação desaparece. O praticante tem margem para progredir por anos em exercícios como supino reto sentado, puxada alta (lat pulldown), peck deck peitoral e dorsal, remada baixa, tríceps no cabo, bíceps com almofada de braço (banco Scott) e extensor de pernas.

A máquina pesa 140 kg quando montada com os blocos de peso, o que proporciona uma estabilidade inquestionável: ela não tomba, não chacoalha e não desliza pelo piso durante séries intensas. Os cabos de aço possuem revestimento de nylon de alta qualidade que reduz o atrito com as roldanas, proporcionando um curso linear e silencioso. Com 2,00 m de altura, 1,42 m de comprimento e 1,12 m de largura, ela passa com tranquilidade em cômodos residenciais com pé-direito padrão (2,40 m a 2,60 m). Recomendamos apenas um tapete emborrachado sob a base para amortecer o contato das placas em apartamentos.""",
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
        "dim_c": 115,
        "dim_l": 112,
        "dim_a": 203,
        "peso_equipamento": "89 kg",
        "peso_max_usuario": "150 kg",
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
        "resumo": "A estação de musculação compacta mais vendida do mercado para quem quer começar a treinar em casa gastando o mínimo. Já vem com torre de 45 kg de placas protegidas por tela, ocupando apenas 1,15 m de profundidade, sendo ideal para quartos pequenos e apartamentos.",
        "analise": """A WCT Fitness 10010006 (45 kg) é a escolha certeira para quem deseja os benefícios de uma academia completa em casa sem comprometer as economias nem o espaço do cômodo. Custando em média R$ 1.597,99, ela entrega um pacote fechado com torre de placas guiada, eliminando a complicação de comprar anilhas avulsas.

Sua pegada no chão é uma das mais compactas do mercado: apenas 1,15 m de comprimento por 1,12 m de largura. Com altura de 2,03 m, ela cabe confortavelmente em qualquer dormitório ou canto de sala de apartamento. O peso total de 89 kg fornece boa sustentação para treinos de condicionamento físico, fortalecimento articular, perda de peso e reabilitação.

Em termos de biomecânica, os cabos de aço e as polias suportam exercícios para todos os grandes grupos musculares: peitoral no voador e supino articulado, dorsais no pulley alto, remada baixa, flexão e extensão de pernas, além de tríceps na barra e bíceps no cabo. O ponto de atenção é que, para homens adultos com foco em hipertrofia avançada, a torre de 45 kg pode ficar leve em cerca de 6 a 9 meses, momento em que o usuário precisará aumentar o volume de repetições ou migrar para uma máquina de maior capacidade de carga.""",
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
        "dim_c": 250,
        "dim_l": 222,
        "dim_a": 222,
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
        "resumo": "Uma estação semiprofissional monstruosa com 204 kg de carga total divididos em duas baterias de placas independentes. Permite treinos simultâneos de 3 a 4 pessoas, integrando supino, peck deck, polias para crossover, módulo de paralelas/calistenia, leg press e suporte para saco de boxe.",
        "analise": """Para quem dispõe de uma garagem ampla, edícula, sala dedicada ou administra a academia de um condomínio residencial, a WCT Fitness 10010007 (204 kg) é o ápice em estações de musculação residenciais e semiprofissionais. Ela elimina qualquer comparação com estações comuns de apenas um posto.

Seu principal trunfo técnico é a presença de duas torres de placas independentes somando 204 kg. Isso viabiliza que duas ou três pessoas treinem intensamente ao mesmo tempo: enquanto uma faz supino pesado com 80 kg na torre principal, outra realiza puxadas de dorsais na torre secundária e uma terceira pessoa executa abdominais ou elevação de pernas no módulo de paralelas de calistenia.

A estrutura em aço tubular de alta espessura ultrapassa 310 kg no total montada, oferecendo solidez de academia comercial. Os estofamentos contam com espuma de alta densidade e costura dupla reforçada. Por medir 2,50 m de comprimento por 2,22 m de largura e 2,22 m de altura, exige um cômodo amplo de pelo menos 3,50 m por 3,20 m para que os usuários possam circular e executar os movimentos sem aperto.""",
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
        "dim_c": 200,
        "dim_l": 270,
        "dim_a": 235,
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
        "resumo": "A estação mais inovadora do mercado para quem não abre mão do treino pesado de pernas. Possui o consagrado módulo V-Squat (agachamento guiado em arco anatômico), torre de 85 kg de placas usinadas, polias reguláveis e barra de tração para calistenia.",
        "analise": """A maioria das estações residenciais negligencia os membros inferiores, fornecendo apenas uma cadeira extensora básica. A Uplift resolveu esse dilema com maestria na Vektor Trio ao incorporar um posto de **V-Squat** de padrão comercial. O agachamento guiado em arco segue a trajetória fisiológica natural dos joelhos e quadris, aliviando a compressão sobre os discos lombares e concentrando a tensão mecânica nas fibras do quadríceps e glúteos.

Além do módulo de pernas revolucionário, o aparelho entrega uma torre de 85 kg de placas silenciosas, módulo de supino e peck deck ajustável, e barra de tração superior para calistenia com diversas empunhaduras (aberta, pronada e neutra).

Construída em aço de alta resistência com peso montado de 230 kg, sua estabilidade é absoluta. No entanto, é fundamental medir a área disponível antes de comprar: sua altura montada é de 2,35 m e sua largura de 2,70 m. Em apartamentos com sancas de gesso ou forro rebaixado, ela pode ficar justa demais, exigindo pé-direito mínimo de 2,45 m para a execução segura da barra fixa.""",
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
        "dim_c": 240,
        "dim_l": 114,
        "dim_a": 197,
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
        "resumo": "Projetada para quem ama levantamento de peso clássico com barras e anilhas livres. O suporte de supino suporta até 250 kg de carga, o banco permite ajuste em supino reto, inclinado e declinado, e a torre traseira por cabos aceita anilhas para puxada alta e peck deck.",
        "analise": """A Estação WCT Fitness com Supino e Voador Residencial é a resposta ideal para quem não quer ficar preso a uma bateria de placas fechada. Ao operar com postes de anilhas livres, o praticante pode carregar exatamente a carga que desejar e continuar evoluindo indefinidamente.

O banco multiangular suporta treinos de supino reto, inclinado e declinado com barra longa a partir de 1,80 m, suportando incríveis 250 kg no rack principal com travas de segurança. Acoplado ao conjunto, há uma torre vertical com polia alta para puxada frontal (suporta até 120 kg de anilhas) e remada sentada, além de módulo peck deck e suporte scott acolchoado para rosca bíceps.

A durabilidade do equipamento é excepcional por utilizar mecânica puramente estrutural sem partes plásticas frágeis. A principal consideração é que, diferentemente das estações com torre guiada onde basta trocar o pino, aqui é necessário comprar as anilhas e barras à parte caso você ainda não as possua, além do tempo exigido para carregar os pesos manualmente.""",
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
        "dim_c": 108,
        "dim_l": 153,
        "dim_a": 107,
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
        "resumo": "A porta de entrada mais acessível para quem quer treinar movimentos compostos fundamentais em casa (agachamento livre, desenvolvimento de ombros, levantamento terra e supino caso já tenha um banco avulso) investindo menos de R$ 1.000.",
        "analise": """O Suporte Multifuncional Arcielo Home figura em nosso ranking para atender uma demanda crucial de quem está montando academia em casa: o treinamento de força com barra com orçamento controlado. Diferente de uma estação tradicional com cabos de aço e polias, ele funciona como um rack em chapas de aço carbono reforçado com capacidade de carga de até 200 kg.

Sua estrutura pesa 30 kg e tem 1,08 m de comprimento por 1,53 m de largura, permitindo acomodar a barra em diferentes alturas para apoiar agachamentos, desenvolvimento militar de ombros, encolhimento de trapézio e stiff. Ao ser posicionado junto a um banco de supino livre, atua como um suporte seguro para supino plano e inclinado.

A vantagem principal é o custo acessível de R$ 900,00 já incluindo uma barra no conjunto. O contraponto é a ausência de exercícios guiados, sistema de polias ou cabos, de modo que exercícios como puxada alta ou peck deck precisam ser substituídos por variações de peso livre ou barras fixas avulsas.""",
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

FAQS = [
    (
        "Qual é a melhor estação de musculação residencial em 2026?",
        "No ranking independente da Minha Casa Fit, a melhor estação de musculação residencial no geral é a WCT Fitness 80kg (modelo 10010003, nota 9,6): traz torre pesada de 80 kg em placas guiadas, estrutura estável de 140 kg, altura de 2,00 m perfeita para apartamentos e preço abaixo de R$ 2.500. Para quem busca gastar o mínimo com torre guiada, a melhor compacta de entrada é a WCT Fitness 45kg (modelo 10010006, nota 9,2). Para espaços amplos e treinos em família ou condomínio, a mais potente é a Multiestação WCT 204kg (nota 9,4)."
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

def generate_json_ld():
    graph = [
        {
            "@type": "Organization",
            "@id": "https://www.minhacasafit.com.br/#organization",
            "name": "Minha Casa Fit",
            "url": "https://www.minhacasafit.com.br/",
            "logo": {
                "@type": "ImageObject",
                "url": "https://www.minhacasafit.com.br/assets/ui/logo-minha-casa-fit.png",
                "width": 512,
                "height": 512
            }
        },
        {
            "@type": "WebSite",
            "@id": "https://www.minhacasafit.com.br/#website",
            "name": "Minha Casa Fit",
            "url": "https://www.minhacasafit.com.br/",
            "inLanguage": "pt-BR",
            "publisher": {
                "@id": "https://www.minhacasafit.com.br/#organization"
            }
        },
        {
            "@type": "WebPage",
            "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#webpage",
            "url": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao",
            "name": "Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit",
            "description": "Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.",
            "inLanguage": "pt-BR",
            "isPartOf": {
                "@id": "https://www.minhacasafit.com.br/#website"
            },
            "breadcrumb": {
                "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#breadcrumb"
            },
            "mainEntity": {
                "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#ranking"
            },
            "primaryImageOfPage": {
                "@type": "ImageObject",
                "url": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/og-ranking.jpg"
            },
            "datePublished": "2026-11-13T09:00:00-03:00",
            "dateModified": "2026-11-13T10:00:00-03:00",
            "about": {
                "@type": "Thing",
                "name": "Estação de musculação",
                "sameAs": [
                    "https://pt.wikipedia.org/wiki/Muscula%C3%A7%C3%A3o"
                ]
            }
        },
        {
            "@type": "Article",
            "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#article",
            "headline": "Melhores estações de musculação de 2026: as 6 melhores opções residenciais",
            "description": "Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.",
            "author": {
                "@type": "Person",
                "name": "Leonardo Puertas",
                "url": "https://www.minhacasafit.com.br/autor",
                "sameAs": [
                    "https://www.linkedin.com/in/leonardo-puertas-033545444/"
                ]
            },
            "publisher": {
                "@id": "https://www.minhacasafit.com.br/#organization"
            },
            "datePublished": "2026-11-13T09:00:00-03:00",
            "dateModified": "2026-11-13T10:00:00-03:00",
            "image": [
                "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/og-ranking.jpg"
            ],
            "mainEntityOfPage": {
                "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#webpage"
            },
            "inLanguage": "pt-BR",
            "about": {
                "@type": "Thing",
                "name": "Estação de musculação",
                "sameAs": [
                    "https://pt.wikipedia.org/wiki/Muscula%C3%A7%C3%A3o"
                ]
            }
        },
        {
            "@type": "ItemList",
            "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#ranking",
            "name": "Melhores estações de musculação de 2026",
            "numberOfItems": 6,
            "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": p["pos"],
                    "name": p["nome"],
                    "url": f"https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#{p['slug']}",
                    "item": {
                        "@id": f"https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#produto-{p['slug']}"
                    }
                }
                for p in PRODUCTS
            ]
        }
    ]

    for p in PRODUCTS:
        graph.append({
            "@type": "Product",
            "@id": f"https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#produto-{p['slug']}",
            "name": p["nome"],
            "description": p["resumo"],
            "image": [
                f"https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/{p['slug']}/produto.webp"
            ],
            "brand": {
                "@type": "Brand",
                "name": "WCT Fitness" if "WCT" in p["nome"] else ("Uplift" if "Uplift" in p["nome"] else "Arcielo Home")
            },
            "sku": p["slug"],
            "category": "Estação de musculação",
            "additionalProperty": [
                {"@type": "PropertyValue", "name": "Torre de peso", "value": p["torre_peso"]},
                {"@type": "PropertyValue", "name": "Dimensões", "value": p["dimensoes"]},
                {"@type": "PropertyValue", "name": "Peso do equipamento", "value": p["peso_equipamento"]},
                {"@type": "PropertyValue", "name": "Peso máx. usuário", "value": p["peso_max_usuario"]},
                {"@type": "PropertyValue", "name": "Tipo de carga", "value": p["tipo_carga"]}
            ],
            "review": {
                "@type": "Review",
                "reviewRating": {
                    "@type": "Rating",
                    "ratingValue": p["nota"],
                    "bestRating": "10",
                    "worstRating": "0"
                },
                "author": {
                    "@type": "Person",
                    "name": "Leonardo Puertas",
                    "url": "https://www.minhacasafit.com.br/autor",
                    "sameAs": [
                        "https://www.linkedin.com/in/leonardo-puertas-033545444/"
                    ]
                },
                "datePublished": "2026-11-13T09:00:00-03:00",
                "positiveNotes": {
                    "@type": "ItemList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": pro}
                        for i, pro in enumerate(p["pros"])
                    ]
                },
                "negativeNotes": {
                    "@type": "ItemList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": i + 1, "name": contra}
                        for i, contra in enumerate(p["contras"])
                    ]
                },
                "name": f"{p['nome']}: avaliação técnica no ranking de estações 2026",
                "reviewBody": p["resumo"]
            },
            "offers": {
                "@type": "Offer",
                "url": p["link_afiliado"],
                "priceCurrency": "BRL",
                "price": f"{p['preco_atual']:.2f}",
                "availability": "https://schema.org/InStock",
                "itemCondition": "https://schema.org/NewCondition",
                "seller": {
                    "@type": "Organization",
                    "name": "Mercado Livre"
                },
                "hasMerchantReturnPolicy": {
                    "@type": "MerchantReturnPolicy",
                    "applicableCountry": "BR",
                    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
                    "merchantReturnDays": 30,
                    "returnFees": "https://schema.org/FreeReturn",
                    "returnMethod": "https://schema.org/ReturnByMail"
                }
            }
        })

    graph.append({
        "@type": "BreadcrumbList",
        "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#breadcrumb",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": 1,
                "name": "Início",
                "item": "https://www.minhacasafit.com.br/"
            },
            {
                "@type": "ListItem",
                "position": 2,
                "name": "Estações de musculação",
                "item": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao"
            }
        ]
    })

    graph.append({
        "@type": "FAQPage",
        "@id": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao#faq",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a
                }
            }
            for q, a in FAQS
        ]
    })

    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)

def generate_html():
    json_ld_str = generate_json_ld()
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
  new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  }})(window,document,'script','dataLayer','GTM-MZXKQ2P5');</script>
  <!-- End Google Tag Manager -->
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit</title>
  <meta name="description" content="Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao">
  <meta name="theme-color" content="#EA580C">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Minha Casa Fit">
  <meta property="og:url" content="https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao">
  <meta property="og:title" content="Melhores Estações de Musculação 2026: Top Comparativos para Treinar em Casa | Minha Casa Fit">
  <meta property="og:description" content="Ranking das melhores estações de musculação residenciais de 2026: descubra a melhor estação de musculação fitness de alta qualidade com melhor custo-benefício.">
  <meta property="og:image" content="https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/og-ranking.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="article:published_time" content="2026-11-13T09:00:00-03:00">
  <meta property="article:modified_time" content="2026-11-13T10:00:00-03:00">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/ui/favicon-32.png">
  <link rel="apple-touch-icon" href="assets/ui/apple-touch-icon.png">
  <link rel="preload" as="image" href="assets/produtos/estacoes-musculacao/capa-ranking.webp" fetchpriority="high">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
  <style>
    body{{background-color:#F8FAFC;background-image:radial-gradient(ellipse 60% 40% at 100% 0%,rgba(255,153,0,.14),transparent 60%),radial-gradient(ellipse 50% 35% at 0% 100%,rgba(234,88,12,.06),transparent 55%),linear-gradient(rgba(15,23,42,.028) 1px,transparent 1px),linear-gradient(90deg,rgba(15,23,42,.028) 1px,transparent 1px);background-size:auto,auto,32px 32px,32px 32px;background-attachment:fixed}}
    [hidden]{{display:none!important}}
    details > summary::-webkit-details-marker{{display:none}}
    details[open] .details-chevron{{transform:rotate(180deg)}}
    .scrollbar-hide{{-ms-overflow-style:none;scrollbar-width:none}}
    .scrollbar-hide::-webkit-scrollbar{{display:none}}
    .btn-shine{{position:relative;overflow:hidden;isolation:isolate}}
    .btn-shine::after{{content:'';position:absolute;top:0;left:-75%;z-index:-1;width:50%;height:100%;background:linear-gradient(120deg,transparent,rgba(255,255,255,.7),transparent);transform:skewX(-20deg);animation:shine 2.8s ease-in-out infinite}}
    @keyframes shine{{0%{{left:-75%}}60%,100%{{left:130%}}}}
    @media (prefers-reduced-motion: reduce){{.btn-shine::after{{display:none}}}}
    @keyframes nota-glow{{0%,100%{{box-shadow:0 0 14px 1px rgba(234,88,12,.35),0 0 0 0 rgba(255,153,0,.25)}}50%{{box-shadow:0 0 30px 6px rgba(255,153,0,.6),0 0 0 4px rgba(255,153,0,.16)}}}}
    .nota-glow{{animation:nota-glow 2.6s ease-in-out infinite}}
    .nota-num{{background:linear-gradient(135deg,#FFD08A 0%,#FF9900 45%,#EA580C 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
    @media (prefers-reduced-motion: reduce){{.nota-glow{{animation:none;box-shadow:0 0 22px 4px rgba(255,153,0,.45)}}}}
  </style>
  <script type="application/ld+json">
{json_ld_str}
  </script>
</head>
<body class="bg-brand-bg pb-32 font-sans text-ink antialiased" data-produto="melhores-estacoes-de-musculacao">
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MZXKQ2P5" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->

  <a href="#conteudo" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-white focus:px-4 focus:py-2 focus:font-bold">Pular para o conteúdo</a>

  <!-- HEADER -->
  <header id="site-header" class="sticky top-0 z-50 border-b border-slate-200/80 bg-white/80 backdrop-blur-md">
    <div class="mx-auto flex h-[76px] max-w-7xl items-center gap-4 px-4 lg:gap-8">
      <a href="/" class="flex shrink-0 items-center gap-3 transition hover:opacity-90" aria-label="Minha Casa Fit — início">
        <img src="assets/ui/logo-simbolo-horizontal.webp" alt="" width="75" height="40" class="h-10 w-auto lg:h-11">
        <span class="flex flex-col leading-none">
          <span class="font-display text-[15px] font-black uppercase tracking-wide text-ink lg:text-base">Minha Casa</span>
          <span class="font-display text-[26px] font-black uppercase leading-[0.95] tracking-[0.08em] text-orange-600 lg:text-[28px]">Fit</span>
        </span>
      </a>
      <nav class="hidden flex-1 items-center justify-center gap-7 text-sm font-semibold text-brand-muted md:flex" aria-label="Principal">
        <a href="/#categorias" class="transition hover:text-ink">Categorias</a>
        <a href="/#rankings" class="transition hover:text-ink">Rankings</a>
        <a href="/#guias" class="transition hover:text-ink">Guias de compra</a>
        <a href="/#metodologia" class="transition hover:text-ink">Metodologia</a>
      </nav>
      <a href="/#planejador" class="ml-auto hidden h-11 items-center gap-2 rounded-full bg-ink px-5 text-sm font-bold text-white shadow-lift transition hover:bg-slate-700 md:inline-flex">
        <svg class="h-4 w-4 text-amber-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/></svg>
        Monte sua academia
      </a>
      <button id="nav-toggle" type="button" class="ml-auto inline-flex h-11 w-11 items-center justify-center rounded-xl border border-slate-200 bg-white md:hidden" aria-label="Abrir menu" aria-expanded="false" aria-controls="mobile-nav">
        <span class="flex flex-col gap-1.5" aria-hidden="true">
          <span class="block h-0.5 w-6 bg-ink"></span>
          <span class="block h-0.5 w-6 bg-ink"></span>
          <span class="block h-0.5 w-4 bg-ink"></span>
        </span>
      </button>
    </div>
    <div id="mobile-nav" class="hidden border-t border-slate-200 bg-white px-4 py-4 md:hidden">
      <nav class="flex flex-col gap-1 text-sm" aria-label="Principal (mobile)">
        <a href="/#categorias" class="rounded-lg px-3 py-3 font-semibold text-brand-muted hover:bg-slate-50 hover:text-ink">Categorias</a>
        <a href="/#rankings" class="rounded-lg px-3 py-3 font-semibold text-brand-muted hover:bg-slate-50 hover:text-ink">Rankings</a>
        <a href="/#guias" class="rounded-lg px-3 py-3 font-semibold text-brand-muted hover:bg-slate-50 hover:text-ink">Guias de compra</a>
        <a href="/#metodologia" class="rounded-lg px-3 py-3 font-semibold text-brand-muted hover:bg-slate-50 hover:text-ink">Metodologia</a>
      </nav>
      <a href="/#planejador" class="mt-3 inline-flex h-12 w-full items-center justify-center rounded-xl bg-ink font-bold text-white">Monte sua academia</a>
    </div>
  </header>

  <main id="conteudo" class="px-4 pt-6 md:pt-8">
    <div class="mx-auto max-w-6xl">
      <nav class="mb-6 flex flex-wrap items-center gap-2 text-sm text-brand-dim" aria-label="Breadcrumb">
        <a href="/" class="hover:text-orange-700">Início</a>
        <span aria-hidden="true">/</span>
        <span class="text-ink" aria-current="page">Estações de musculação</span>
      </nav>

      <!-- HERO -->
      <header class="mb-8 grid grid-cols-1 items-center gap-8 lg:grid-cols-[1fr_1.1fr]">
        <div>
          <p class="inline-flex items-center gap-2 rounded-full border border-orange-200 bg-orange-50 px-3 py-1.5 text-xs font-bold text-orange-800"><span class="h-2 w-2 rounded-full bg-orange-500" aria-hidden="true"></span>Ranking independente · atualizado em 13/11/2026</p>
          <h1 class="mt-4 font-display text-3xl font-black leading-tight tracking-tight text-ink md:text-5xl">Melhores estações de musculação de 2026: as 6 melhores opções residenciais</h1>
          <p class="mt-5 text-base leading-relaxed text-brand-muted md:text-lg">Descubra a melhor estação de musculação para o seu perfil e comece a treinar em casa com uma academia completa em casa. Em nossos top comparativos do top 10 do mercado brasileiro, avaliamos as melhores <strong class="text-ink">estações de musculação residenciais</strong> com foco no melhor custo-benefício. Cruzamos a carga da torre de peso (de 45 kg a 204 kg), o sistema de polias e cabos, o peso máximo suportado, as dimensões montadas, o pé-direito necessário e a estabilidade da estrutura em aço carbono com o histórico real de preço no Mercado Livre.</p>
          <ul class="mt-6 flex flex-wrap gap-2 text-xs font-semibold text-brand-muted">
            <li class="rounded-full border border-slate-200 bg-white px-3 py-1.5">🏋️ 6 modelos comparados</li>
            <li class="rounded-full border border-slate-200 bg-white px-3 py-1.5">📐 Simulador de espaço 2D</li>
            <li class="rounded-full border border-slate-200 bg-white px-3 py-1.5">⚡ Calculadora de carga</li>
            <li class="rounded-full border border-slate-200 bg-white px-3 py-1.5">📉 Preço monitorado</li>
          </ul>
          <div class="mt-6 flex items-center gap-3 border-t border-slate-200/80 pt-5 text-xs text-brand-dim">
            <img src="assets/ui/autor.jpg" alt="Foto de Leonardo Puertas" width="40" height="40" class="h-10 w-10 rounded-full border border-slate-200 object-cover">
            <div>
              <p class="font-bold text-ink">Por <a href="/autor" class="hover:text-orange-700">Leonardo Puertas</a></p>
              <p>Fundador e Especialista Fitness · Minha Casa Fit</p>
            </div>
          </div>
        </div>
        <div class="relative overflow-hidden rounded-3xl border border-slate-200/80 bg-white/80 p-2 shadow-soft lg:p-3">
          <figure class="relative aspect-[16/9] w-full overflow-hidden rounded-2xl bg-slate-900">
            <img src="assets/produtos/estacoes-musculacao/capa-ranking.webp" alt="Guia comparativo das melhores estações de musculação residenciais de 2026" width="1200" height="670" fetchpriority="high" class="h-full w-full object-cover">
          </figure>
          <div class="p-4 sm:p-5">
            <p class="text-xs font-bold uppercase tracking-wider text-orange-700">🏆 Vencedora Geral do Ranking</p>
            <p class="mt-1 text-lg font-black text-ink sm:text-xl">WCT Fitness 10010003 (80 kg) — Nota 9,6</p>
            <p class="mt-1 text-xs text-brand-muted">Equilíbrio impecável: torre pesada de 80 kg, 140 kg de estrutura em aço e altura de 2,00 m perfeita para tetos de apartamentos.</p>
          </div>
        </div>
      </header>

      <!-- RESUMO RÁPIDO (TL;DR) -->
      <section id="resumo" class="mb-14 scroll-mt-28" aria-labelledby="resumo-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="resumo-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Resumo rápido: descubra a melhor estação de musculação para escolher a melhor estação</h2>
          <p class="mt-2 text-sm text-brand-muted">Se você está com pressa, confira a seleção direta dos modelos recomendados para cada perfil de usuário e orçamento:</p>
          <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <div class="rounded-2xl border border-orange-200 bg-orange-50/50 p-4">
              <span class="rounded-md bg-orange-600 px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#1 Melhor Geral</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Fitness 80kg (10010003)</h3>
              <p class="mt-1 text-xs text-brand-muted">Torre de 80 kg de placas, estrutura pesada de 140 kg e 2,00 m de altura. A escolha definitiva para evoluir na hipertrofia sem estagnar.</p>
              <p class="mt-3 text-sm font-extrabold text-orange-700">R$ 2.466,00</p>
              <a href="#wct-fitness-10010003-80kg" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-orange-700">Ver análise completa ↓</a>
            </div>
            <div class="rounded-2xl border border-emerald-200 bg-emerald-50/50 p-4">
              <span class="rounded-md bg-emerald-600 px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#2 Melhor Entrada</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Fitness 45kg (10010006)</h3>
              <p class="mt-1 text-xs text-brand-muted">Compacta (1,15 m de profundidade) com torre de 45 kg inclusa. Melhor custo-benefício para iniciantes e espaços pequenos.</p>
              <p class="mt-3 text-sm font-extrabold text-emerald-700">R$ 1.597,99</p>
              <a href="#wct-fitness-10010006-45kg" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-emerald-700">Ver análise completa ↓</a>
            </div>
            <div class="rounded-2xl border border-slate-300 bg-slate-100/60 p-4">
              <span class="rounded-md bg-ink px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#3 Mais Potente</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Multiestação 204kg (10010007)</h3>
              <p class="mt-1 text-xs text-brand-muted">Dupla torre com 204 kg de carga, permitindo até 4 pessoas treinando simultaneamente com paralelas de calistenia e saco de boxe.</p>
              <p class="mt-3 text-sm font-extrabold text-ink">R$ 9.499,00</p>
              <a href="#wct-fitness-10010007-multiestacao-204kg" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-orange-700">Ver análise completa ↓</a>
            </div>
            <div class="rounded-2xl border border-slate-200 bg-white p-4">
              <span class="rounded-md bg-orange-700 px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#4 Pernas & Calistenia</span>
              <h3 class="mt-2 text-base font-bold text-ink">Uplift Vektor Trio V-Squat 85kg</h3>
              <p class="mt-1 text-xs text-brand-muted">Módulo exclusivo de V-Squat para agachamento guiado em arco ergonômico, torre de 85 kg e barra de calistenia superior.</p>
              <p class="mt-3 text-sm font-extrabold text-ink">R$ 7.338,91</p>
              <a href="#uplift-vektor-trio-v-squat-85kg" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-orange-700">Ver análise completa ↓</a>
            </div>
            <div class="rounded-2xl border border-slate-200 bg-white p-4">
              <span class="rounded-md bg-slate-700 px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#5 Anilhas Livres</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Supino e Voador Residencial</h3>
              <p class="mt-1 text-xs text-brand-muted">Suporta até 250 kg no supino com barra livre, banco inclinável e torre traseira de puxada para progressão sem teto de peso.</p>
              <p class="mt-3 text-sm font-extrabold text-ink">R$ 3.297,00</p>
              <a href="#wct-fitness-supino-voador-residencial" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-orange-700">Ver análise completa ↓</a>
            </div>
            <div class="rounded-2xl border border-slate-200 bg-white p-4">
              <span class="rounded-md bg-slate-500 px-2 py-0.5 text-[10px] font-extrabold uppercase text-white">#6 Econômica Livre</span>
              <h3 class="mt-2 text-base font-bold text-ink">Arcielo Home Suporte Multifuncional</h3>
              <p class="mt-1 text-xs text-brand-muted">Rack em aço carbono resistente a até 200 kg para agachamento e desenvolvimento livre. Menor preço absoluto.</p>
              <p class="mt-3 text-sm font-extrabold text-ink">R$ 900,00</p>
              <a href="#arcielo-home-estacao-suporte-multifuncional" class="mt-2 inline-block text-xs font-bold text-ink underline hover:text-orange-700">Ver análise completa ↓</a>
            </div>
          </div>
        </div>
      </section>

      <!-- NOVO BLOCO INTERATIVO 1: SIMULADOR DE ESPAÇO E PÉ-DIREITO -->
      <section id="simulador-espaco" class="mb-14 scroll-mt-28" aria-labelledby="simulador-titulo">
        <div class="glass p-6 md:p-8">
          <div class="mb-6 flex flex-wrap items-center justify-between gap-4">
            <div>
              <p class="text-xs font-bold uppercase tracking-wider text-orange-700">Ferramenta Interativa Exclusiva</p>
              <h2 id="simulador-titulo" class="mt-1 font-display text-2xl font-black text-ink md:text-3xl">Simulador de Espaço e Pé-Direito (3D/2D)</h2>
              <p class="mt-1 text-sm text-brand-muted">Estações de musculação são altas e exigem recuo lateral para a abertura dos braços (Peck Deck) e recuo frontal para extensão de pernas. Simule se a máquina cabe no seu cômodo:</p>
            </div>
            <span class="rounded-full border border-orange-200 bg-orange-50 px-3 py-1 text-xs font-extrabold text-orange-800">Cálculo em tempo real</span>
          </div>

          <div class="grid grid-cols-1 gap-8 lg:grid-cols-12">
            <!-- Controles do Simulador -->
            <div class="space-y-4 lg:col-span-5">
              <div>
                <label for="sim-modelo" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Modelo da Estação</label>
                <select id="sim-modelo" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm transition focus:border-orange-500 focus:outline-none">
                  <option value="wct-fitness-10010003-80kg" data-c="142" data-l="112" data-a="200" data-fl="60" data-ff="50" data-ft="20">1. WCT Fitness 80kg (142 × 112 × 200 cm)</option>
                  <option value="wct-fitness-10010006-45kg" data-c="115" data-l="112" data-a="203" data-fl="60" data-ff="50" data-ft="20">2. WCT Fitness 45kg (115 × 112 × 203 cm)</option>
                  <option value="wct-fitness-10010007-multiestacao-204kg" data-c="250" data-l="222" data-a="222" data-fl="70" data-ff="70" data-ft="25">3. WCT Multiestação 204kg (250 × 222 × 222 cm)</option>
                  <option value="uplift-vektor-trio-v-squat-85kg" data-c="200" data-l="270" data-a="235" data-fl="60" data-ff="60" data-ft="25">4. Uplift Vektor Trio 85kg (200 × 270 × 235 cm)</option>
                  <option value="wct-fitness-supino-voador-residencial" data-c="240" data-l="114" data-a="197" data-fl="60" data-ff="50" data-ft="20">5. WCT Supino e Voador (240 × 114 × 197 cm)</option>
                  <option value="arcielo-home-estacao-suporte-multifuncional" data-c="108" data-l="153" data-a="107" data-fl="60" data-ff="80" data-ft="50">6. Arcielo Home Suporte (108 × 153 × 107 cm)</option>
                </select>
              </div>

              <div class="grid grid-cols-2 gap-3">
                <div>
                  <label for="sim-comodo-c" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Comprimento (cm)</label>
                  <input type="number" id="sim-comodo-c" value="300" min="150" max="1000" step="10" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2 text-sm font-bold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                  <span class="text-[10px] text-brand-dim">Ex: 300 cm (3 m)</span>
                </div>
                <div>
                  <label for="sim-comodo-l" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Largura (cm)</label>
                  <input type="number" id="sim-comodo-l" value="250" min="150" max="1000" step="10" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2 text-sm font-bold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                  <span class="text-[10px] text-brand-dim">Ex: 250 cm (2,5 m)</span>
                </div>
              </div>

              <div>
                <label for="sim-pe-direito" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Pé-Direito do Cômodo (cm)</label>
                <input type="number" id="sim-pe-direito" value="260" min="180" max="400" step="5" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2 text-sm font-bold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                <span class="text-[10px] text-brand-dim">Altura do piso ao teto (padrão Brasil: 240 a 260 cm)</span>
              </div>

              <!-- Status Card -->
              <div id="sim-resultado" class="rounded-2xl border border-emerald-200 bg-emerald-50/80 p-4 transition">
                <p id="sim-status-badge" class="inline-flex items-center gap-1.5 rounded-md bg-emerald-600 px-2.5 py-1 text-xs font-extrabold text-white">✅ Cabe com Folga Excelente</p>
                <p id="sim-status-detalhes" class="mt-2 text-xs leading-relaxed text-brand-muted">O cômodo de 3,00 × 2,50 m comporta a máquina e oferece mais de 60 cm de folga lateral para a abertura do Peck Deck e movimentação segura.</p>
                <div class="mt-3 grid grid-cols-2 gap-2 border-t border-emerald-200/60 pt-2 text-[11px]">
                  <div><span class="text-brand-dim">Área necessária:</span> <strong id="sim-area-nec" class="text-ink">3,6 m²</strong></div>
                  <div><span class="text-brand-dim">Pé-direito mín.:</span> <strong id="sim-teto-nec" class="text-ink">220 cm</strong></div>
                </div>
              </div>
            </div>

            <!-- Planta 2D Dinâmica SVG -->
            <div class="flex flex-col justify-between rounded-2xl border border-slate-200 bg-slate-50/70 p-4 lg:col-span-7">
              <div class="mb-2 flex items-center justify-between text-xs">
                <span class="font-bold text-ink">Planta Baixa Interativa (Proporcional)</span>
                <span class="flex items-center gap-3 text-[11px] text-brand-dim">
                  <span class="inline-flex items-center gap-1"><span class="h-2.5 w-2.5 rounded bg-ink"></span> Máquina</span>
                  <span class="inline-flex items-center gap-1"><span class="h-2.5 w-2.5 rounded border border-orange-500 bg-orange-100"></span> Zona de Movimento</span>
                </span>
              </div>
              <div id="sim-svg-container" class="flex min-h-[260px] w-full items-center justify-center overflow-hidden rounded-xl bg-white p-2 shadow-inner">
                <!-- SVG gerado dinamicamente via JS -->
              </div>
              <p class="mt-2 text-center text-[11px] text-brand-dim">A zona pontilhada laranja representa a margem biomecânica mínima para amplitude total sem esbarrar nas paredes.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- NOVO BLOCO INTERATIVO 2: CALCULADORA DE CARGA MÁXIMA DA TORRE -->
      <section id="calculadora-carga" class="mb-14 scroll-mt-28" aria-labelledby="calc-carga-titulo">
        <div class="glass p-6 md:p-8">
          <div class="mb-6 flex flex-wrap items-center justify-between gap-4">
            <div>
              <p class="text-xs font-bold uppercase tracking-wider text-orange-700">Biomecânica e Progressão</p>
              <h2 id="calc-carga-titulo" class="mt-1 font-display text-2xl font-black text-ink md:text-3xl">Calculadora de Carga da Torre de Peso</h2>
              <p class="mt-1 text-sm text-brand-muted">Descubra em quanto tempo a torre de peso da estação selecionada atingirá o platô de esforço para o seu perfil e objetivo de treino:</p>
            </div>
            <span class="rounded-full border border-orange-200 bg-orange-50 px-3 py-1 text-xs font-extrabold text-orange-800">Análise Biomecânica 2:1</span>
          </div>

          <div class="grid grid-cols-1 gap-6 md:grid-cols-3">
            <div>
              <label for="calc-nivel" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Seu Nível de Treino</label>
              <select id="calc-nivel" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                <option value="iniciante">Iniciante (menos de 6 meses de treino)</option>
                <option value="intermediario" selected>Intermediário (6 meses a 2 anos)</option>
                <option value="avancado">Avançado (mais de 2 anos de musculação)</option>
              </select>
            </div>
            <div>
              <label for="calc-objetivo" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Objetivo Principal</label>
              <select id="calc-objetivo" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                <option value="tonificar">Tonificação / Perda de Gordura (15-20 reps)</option>
                <option value="hipertrofia" selected>Hipertrofia / Ganho de Massa (8-12 reps)</option>
                <option value="forca">Força Máxima / Cargas Pesadas (4-6 reps)</option>
              </select>
            </div>
            <div>
              <label for="calc-estacao" class="block text-xs font-bold uppercase tracking-wider text-brand-dim">Modelo / Capacidade da Torre</label>
              <select id="calc-estacao" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none">
                <option value="80" selected>WCT Fitness 80kg (Torre de 80 kg)</option>
                <option value="45">WCT Fitness 45kg (Torre de 45 kg)</option>
                <option value="204">WCT Multiestação 204kg (Dupla Torre)</option>
                <option value="85">Uplift Vektor Trio 85kg (Torre 85 kg)</option>
                <option value="livre">WCT Supino / Anilhas Livres (Até 250 kg)</option>
                <option value="rack">Arcielo Suporte (Peso Livre até 200 kg)</option>
              </select>
            </div>
          </div>

          <!-- Diagnóstico Dinâmico -->
          <div class="mt-6 rounded-2xl border border-slate-200 bg-slate-50/80 p-5 md:p-6">
            <div class="grid grid-cols-1 items-center gap-6 lg:grid-cols-12">
              <div class="space-y-2 lg:col-span-8">
                <div class="flex items-center gap-2">
                  <span id="calc-badge-tempo" class="rounded-full bg-emerald-600 px-3 py-1 text-xs font-black uppercase tracking-wide text-white">Progressão Excelente</span>
                  <span id="calc-resumo-meses" class="text-sm font-extrabold text-ink">Mais de 24 a 36 meses de progressão garantida</span>
                </div>
                <p id="calc-texto-explicativo" class="text-sm leading-relaxed text-brand-muted">Para um praticante intermediário com foco em hipertrofia, a torre de 80 kg é o investimento ideal. Devido à vantagem mecânica das polias 2:1, ela entrega até 45-50 kg reais de resistência efetiva no peito e costas, garantindo anos de evolução contínua sem necessidade de upgrade.</p>
                <div class="flex flex-wrap gap-4 pt-2 text-xs text-brand-dim">
                  <span>⚙️ Relação Mecânica Estimada: <strong id="calc-relacao-txt" class="text-ink">2:1 (Polia Móvel)</strong></span>
                  <span>💪 Resistência Efetiva na Ponta: <strong id="calc-esforco-txt" class="text-ink">~45 kg reais</strong></span>
                </div>
              </div>
              <div class="rounded-xl border border-slate-200 bg-white p-4 text-center lg:col-span-4">
                <p class="text-xs font-bold uppercase tracking-wider text-brand-dim">Tempo Até o Platô</p>
                <p id="calc-tempo-num" class="mt-1 font-display text-3xl font-black text-orange-700 md:text-4xl">2 a 3 anos</p>
                <div class="mt-2 h-2 w-full overflow-hidden rounded-full bg-slate-100">
                  <div id="calc-barra-progresso" class="h-2 rounded-full bg-brand-gradient" style="width: 85%;"></div>
                </div>
                <p id="calc-dica-final" class="mt-2 text-[11px] text-brand-muted">Excelente margem para periodização e sobrecarga progressiva.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- RANKING TOP 6 PRODUTOS -->
      <section id="ranking" class="mb-14 scroll-mt-28" aria-labelledby="ranking-titulo">
        <div class="mb-8 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p class="text-xs font-extrabold uppercase tracking-widest text-orange-700">Avaliação Imparcial</p>
            <h2 id="ranking-titulo" class="mt-1 font-display text-2xl font-black text-ink md:text-4xl">Conheça os melhores estações de musculação: ranking e top comparativos</h2>
            <p class="mt-2 max-w-2xl text-sm text-brand-muted">Classificação editorial definida por testes estruturais, capacidade da torre de peso, versatilidade de exercícios e relação custo-benefício:</p>
          </div>
          <span class="rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-xs font-bold text-brand-dim shadow-sm">Preços verificados no Mercado Livre</span>
        </div>
"""

    # Generate each product card
    for p in PRODUCTS:
        slug = p["slug"]
        criterios_html = "".join([
            f"""<li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">{crit[0]}</span><span class="font-black text-orange-700">{crit[1]}</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient" data-score="{crit[1]}"></div></div></li>"""
            for crit in p["criterios"]
        ])
        
        pros_html = "".join([
            f"""<li class="flex items-start gap-3"><svg class="mt-0.5 h-5 w-5 shrink-0 text-emerald-600" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>{pro}</li>"""
            for pro in p["pros"]
        ])
        
        contras_html = "".join([
            f"""<li class="flex items-start gap-3"><svg class="mt-0.5 h-5 w-5 shrink-0 text-orange-700" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>{contra}</li>"""
            for contra in p["contras"]
        ])
        
        # Thumbs for product images
        prod_thumbs = "".join([
            f"""<figure class="aspect-[3/4] w-28 shrink-0 overflow-hidden rounded-xl border border-slate-200 bg-white sm:w-32"><img src="assets/produtos/estacoes-musculacao/{slug}/{img[0]}" alt="{img[1]}" width="{img[2]}" height="{img[3]}" loading="lazy" decoding="async" class="h-full w-full object-contain p-1"></figure>"""
            for img in p["imagens_produto"]
        ])
        
        # Thumbs for buyer images
        buyer_thumbs = "".join([
            f"""<figure class="aspect-[3/4] w-40 shrink-0 snap-start overflow-hidden rounded-xl border border-slate-200 bg-slate-100 sm:w-48"><img src="assets/produtos/estacoes-musculacao/{slug}/{img[0]}" alt="{img[1]}" width="{img[2]}" height="{img[3]}" loading="lazy" decoding="async" class="product-gallery-thumb h-full w-full cursor-zoom-in object-cover" data-index="{i}"></figure>"""
            for i, img in enumerate(p["imagens_compradores"])
        ])
        
        gallery_json = json.dumps([
            {"url": f"assets/produtos/estacoes-musculacao/{slug}/{img[0]}", "alt": img[1]}
            for img in p["imagens_compradores"]
        ], ensure_ascii=False)
        
        hist_pontos_json = json.dumps(p["historico_pontos"], ensure_ascii=False)
        
        preco_formatado = f"R$ {p['preco_atual']:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        preco_de_formatado = f"R$ {p['preco_de']:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        parcela = p['preco_atual'] / 10
        parcela_formatada = f"R$ {parcela:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        analise_paragraphs = "".join([f"<p class='mt-3 leading-relaxed text-brand-muted'>{par.strip()}</p>" for par in p["analise"].split("\n\n") if par.strip()])

        card_html = f"""
      <!-- PRODUTO #{p['pos']} -->
      <article id="{slug}" class="mb-14 scroll-mt-28 space-y-5 border-b border-slate-200/80 pb-12" aria-labelledby="{slug}-titulo">
        <div class="glass p-5 md:p-8">
          <div class="grid grid-cols-1 items-start gap-6 lg:grid-cols-12">
            <!-- Galeria e Capa -->
            <div class="space-y-3 lg:col-span-5">
              <div class="relative aspect-[4/5] w-full overflow-hidden rounded-2xl border border-slate-200 bg-white p-2 shadow-sm">
                <img src="assets/produtos/estacoes-musculacao/{slug}/produto.webp" alt="{p['imagens_produto'][0][1]}" width="{p['imagens_produto'][0][2]}" height="{p['imagens_produto'][0][3]}" loading="lazy" decoding="async" class="h-full w-full object-contain">
                <span class="absolute left-4 top-4 rounded-full {p['badge_color']} px-3 py-1 text-xs font-black shadow-md">#{p['pos']} {p['badge']}</span>
              </div>
              <div class="flex gap-2 overflow-x-auto pb-1 scrollbar-hide">
                {prod_thumbs}
              </div>
            </div>

            <!-- Dados Principais e Preço -->
            <div class="space-y-4 lg:col-span-7">
              <div class="flex flex-wrap items-start justify-between gap-3">
                <div class="max-w-md">
                  <span class="text-xs font-bold uppercase tracking-wider text-orange-700">{p['destaque']}</span>
                  <h3 id="{slug}-titulo" class="mt-1 font-display text-xl font-extrabold text-ink md:text-2xl">{p['titulo_card']}</h3>
                  <p class="mt-1 text-xs text-brand-dim">{p['reputacao']}</p>
                </div>
                <div class="nota-glow shrink-0 rounded-2xl border border-orange-400/70 bg-ink-gradient px-4 py-3 text-center text-white">
                  <span class="nota-num block font-display text-4xl font-black leading-none">{p['nota']}</span>
                  <span class="text-[10px] font-bold uppercase tracking-wide text-slate-300">nota /10</span>
                </div>
              </div>

              <p class="text-sm leading-relaxed text-brand-muted">{p['resumo']}</p>

              <!-- Especificações Rápidas -->
              <dl class="grid grid-cols-2 gap-2 sm:grid-cols-3">
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Torre de Peso</dt>
                  <dd class="mt-0.5 text-sm font-extrabold text-ink">{p['torre_peso']}</dd>
                </div>
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Dimensões</dt>
                  <dd class="mt-0.5 text-sm font-extrabold text-ink">{p['dimensoes']}</dd>
                </div>
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Peso Equipamento</dt>
                  <dd class="mt-0.5 text-sm font-extrabold text-ink">{p['peso_equipamento']}</dd>
                </div>
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Peso Máx. Usuário</dt>
                  <dd class="mt-0.5 text-sm font-extrabold text-ink">{p['peso_max_usuario']}</dd>
                </div>
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Tipo de Carga</dt>
                  <dd class="mt-0.5 text-sm font-extrabold text-ink">{p['tipo_carga']}</dd>
                </div>
                <div class="rounded-xl border border-slate-200 bg-white p-2.5">
                  <dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Polias e Cabos</dt>
                  <dd class="mt-0.5 text-xs font-bold text-ink">{p['polias']}</dd>
                </div>
              </dl>

              <!-- Card de Compra -->
              <div class="rounded-2xl border border-emerald-200 bg-emerald-50/70 p-4">
                <p class="text-xs text-brand-dim">De <span class="line-through decoration-orange-400/80">{preco_de_formatado}</span> no anúncio</p>
                <p class="flex flex-wrap items-end gap-x-2">
                  <span class="font-display text-3xl font-black leading-none text-ink">{preco_formatado}</span>
                  <span class="pb-0.5 text-sm font-bold text-emerald-700">no Mercado Livre</span>
                </p>
                <p class="mt-1 text-sm font-bold text-emerald-700">10x de {parcela_formatada} sem juros</p>
                <div class="mt-3">
                  <a href="{p['link_afiliado']}" data-aff="ml" data-produto="{slug}" data-posicao="ranking-{p['pos']}" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex h-12 w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-6 text-base font-extrabold text-ink shadow-cta transition hover:scale-[1.02]">
                    Ver preço no Mercado Livre
                    <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></svg>
                  </a>
                </div>
                <!-- Regra Anti-404: Container Não Clicável com Badge Em Breve até a Etapa 2 -->
                <div class="mt-2 flex h-10 w-full items-center justify-center gap-2 rounded-xl border border-slate-200 bg-slate-100/80 px-4 text-xs font-semibold text-brand-dim">
                  <span>Review detalhada individual</span>
                  <span class="rounded-full bg-slate-200 px-2 py-0.5 text-[10px] font-bold uppercase text-brand-muted">Em breve</span>
                </div>
                <p class="mt-2 text-center text-[11px] text-brand-dim">Preço verificado em 13/11/2026 e sujeito a alteração</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Análise e Critérios -->
        <div class="grid grid-cols-1 gap-5 lg:grid-cols-[1.25fr_0.75fr]">
          <div class="glass p-5 md:p-7">
            <h4 class="font-display text-lg font-extrabold text-ink">Análise Técnica do Especialista</h4>
            {analise_paragraphs}
            <div class="mt-5 grid grid-cols-1 gap-3 sm:grid-cols-2">
              <div class="rounded-xl border border-emerald-200 bg-emerald-50/60 p-4">
                <p class="text-xs font-extrabold uppercase tracking-wide text-emerald-700">✅ Para quem é indicada</p>
                <p class="mt-1 text-sm text-brand-muted">{p['indicado']}</p>
              </div>
              <div class="rounded-xl border border-rose-200 bg-rose-50/60 p-4">
                <p class="text-xs font-extrabold uppercase tracking-wide text-rose-700">❌ Para quem não é indicada</p>
                <p class="mt-1 text-sm text-brand-muted">{p['nao_indicado']}</p>
              </div>
            </div>
          </div>
          <div class="glass p-5 md:p-6">
            <h4 class="mb-4 font-display text-lg font-extrabold text-ink">Notas por Critério Ponderado</h4>
            <ul class="space-y-3.5" aria-label="Notas por critério de {p['nome']}">
              {criterios_html}
            </ul>
          </div>
        </div>

        <!-- Prós e Contras -->
        <div class="grid grid-cols-1 gap-5 md:grid-cols-2">
          <div class="glass border-emerald-200 p-5 md:p-6">
            <h4 class="mb-3 font-bold text-emerald-700">Prós e Pontos Fortes</h4>
            <ul class="space-y-2.5 text-sm text-brand-muted">
              {pros_html}
            </ul>
          </div>
          <div class="glass border-orange-200 p-5 md:p-6">
            <h4 class="mb-3 font-bold text-orange-700">Limitações e Pontos de Atenção</h4>
            <ul class="space-y-2.5 text-sm text-brand-muted">
              {contras_html}
            </ul>
          </div>
        </div>

        <!-- Fotos e Relatos de Compradores Reais -->
        <div class="glass p-5 md:p-6">
          <div class="mb-4 flex items-end justify-between gap-3">
            <div>
              <h4 class="font-display text-lg font-extrabold text-ink">📸 Relatos e Fotos de Compradores Reais</h4>
              <p class="mt-0.5 text-xs text-brand-dim">Imagens publicadas por usuários reais nas opiniões do anúncio no Mercado Livre.</p>
            </div>
            <div class="hidden gap-2 sm:flex">
              <button type="button" data-slider-prev="trilho-{slug}" class="flex h-10 w-10 items-center justify-center rounded-full border border-slate-200 bg-white text-xl text-ink transition hover:border-orange-300 hover:text-orange-700" aria-label="Mídias anteriores">&#8249;</button>
              <button type="button" data-slider-next="trilho-{slug}" class="flex h-10 w-10 items-center justify-center rounded-full border border-slate-200 bg-white text-xl text-ink transition hover:border-orange-300 hover:text-orange-700" aria-label="Próximas mídias">&#8250;</button>
            </div>
          </div>
          <div class="product-gallery" aria-label="Fotos de compradores de {p['nome']}" data-gallery-images='{gallery_json}'>
            <div id="trilho-{slug}" class="-mx-1 flex snap-x snap-mandatory gap-3 overflow-x-auto scroll-smooth px-1 pb-1 scrollbar-hide">
              {buyer_thumbs}
            </div>
          </div>
          <p class="mt-3 text-[11px] text-brand-dim sm:hidden">Arraste para o lado · toque para ampliar →</p>
        </div>

        <!-- Histórico de Preço Monitorado -->
        <div class="glass p-5 md:p-6" data-price-history data-preco-de="{p['preco_de']}" data-pontos='{hist_pontos_json}'>
          <div class="mb-4 flex flex-wrap items-start justify-between gap-3">
            <div>
              <h4 class="font-display text-lg font-extrabold text-ink">📉 Histórico de Preço no Mercado Livre</h4>
              <p class="mt-0.5 text-xs text-brand-dim">Monitoramento com alerta inteligente de oportunidade</p>
            </div>
            <span data-hist="selo" class="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-bold text-brand-muted"></span>
          </div>
          <div class="mb-4 grid grid-cols-2 gap-3">
            <div class="rounded-xl border border-emerald-200 bg-emerald-50 p-3 text-center">
              <p class="text-[10px] font-bold uppercase tracking-wider text-emerald-700">Atual · <span data-hist="atual-data">—</span></p>
              <p data-hist="atual" class="mt-1 text-lg font-extrabold text-emerald-700 md:text-xl">—</p>
            </div>
            <div class="rounded-xl border border-sky-200 bg-sky-50 p-3 text-center">
              <p class="text-[10px] font-bold uppercase tracking-wider text-sky-700">Menor registrado</p>
              <p data-hist="minimo" class="mt-1 text-lg font-extrabold text-sky-700 md:text-xl">—</p>
            </div>
          </div>
          <figure>
            <div data-hist="grafico"></div>
            <figcaption class="mt-3 text-[11px] leading-relaxed text-brand-dim">Variação de preços monitorada em anúncios verificados do Mercado Livre com frete para todo o Brasil.</figcaption>
          </figure>
        </div>
      </article>
"""
        html += card_html

    # COMPARATIVO (TABELA LADO A LADO)
    tabela_rows = "".join([
        f"""<tr class="border-b border-slate-200 {'bg-slate-50/70' if p['pos'] % 2 == 0 else ''}">
  <th scope="row" class="px-4 py-3 text-left font-semibold text-ink"><a href="#{p['slug']}" class="hover:text-orange-700">{p['pos']}. {p['nome']}</a></th>
  <td class="px-4 py-3 font-black text-orange-700">{p['nota']}</td>
  <td class="px-4 py-3 font-bold text-emerald-700">R$ {p['preco_atual']:,.2f}</td>
  <td class="px-4 py-3 font-bold text-ink">{p['torre_peso']}</td>
  <td class="px-4 py-3">{p['dimensoes']}</td>
  <td class="px-4 py-3">{p['peso_equipamento']}</td>
  <td class="px-4 py-3">{p['peso_max_usuario']}</td>
  <td class="px-4 py-3 text-xs">{p['polias']}</td>
  <td class="px-4 py-3 text-xs">{p['badge']}</td>
</tr>"""
        for p in PRODUCTS
    ])

    html += f"""
      <!-- TABELA COMPARATIVA -->
      <section id="comparativo" class="mb-14 scroll-mt-28" aria-labelledby="comparativo-titulo">
        <h2 id="comparativo-titulo" class="mb-2 font-display text-2xl font-black md:text-3xl">Comparativo das 6 melhores estações de musculação: <span class="text-orange-600">ficha técnica lado a lado</span></h2>
        <p class="mb-6 text-sm text-brand-muted">Dados técnicos conferidos nas fichas oficiais dos fabricantes e anúncios monitorados no Mercado Livre (atualizados em 13/11/2026). As medidas consideram o equipamento montado para uso.</p>
        <div class="glass overflow-x-auto">
          <table class="w-full min-w-[980px] text-left text-sm">
            <caption class="sr-only">Comparativo das 6 melhores estações de musculação residenciais de 2026</caption>
            <thead>
              <tr class="border-b border-slate-200 text-[11px] uppercase tracking-wider text-brand-dim">
                <th scope="col" class="px-4 py-3 font-bold">Estação</th>
                <th scope="col" class="px-4 py-3 font-bold">Nota</th>
                <th scope="col" class="px-4 py-3 font-bold">Preço Atual</th>
                <th scope="col" class="px-4 py-3 font-bold">Torre de Peso</th>
                <th scope="col" class="px-4 py-3 font-bold">Dimensões (C×L×A)</th>
                <th scope="col" class="px-4 py-3 font-bold">Peso Máquina</th>
                <th scope="col" class="px-4 py-3 font-bold">Peso Máx.</th>
                <th scope="col" class="px-4 py-3 font-bold">Polias / Cabos</th>
                <th scope="col" class="px-4 py-3 font-bold">Melhor Para</th>
              </tr>
            </thead>
            <tbody class="text-brand-muted">
              {tabela_rows}
            </tbody>
          </table>
        </div>
      </section>

      <!-- GUIA DE COMPRA / COMO ESCOLHER -->
      <section id="como-escolher" class="mb-14 scroll-mt-28" aria-labelledby="como-escolher-titulo">
        <article class="glass p-6 leading-relaxed md:p-10">
          <h2 id="como-escolher-titulo" class="font-display text-2xl font-black md:text-3xl">Guia de compra: como escolher a melhor estação de musculação e antes de comprar para treinar em casa em 2026</h2>
          <p class="mt-4 text-brand-muted">Montar uma academia completa em casa requer uma análise cuidadosa antes de comprar uma <strong class="text-ink">estação de musculação</strong>. Diferente de esteiras e halteres avulsos, uma estação multifuncional é um equipamento volumoso, pesado e de valor agregado que ocupará um espaço permanente no seu imóvel. Para tomar a decisão mais acertada e garantir anos de treino produtivo com hipertrofia e segurança, avalie os seguintes pilares fundamentais:</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">1. Carga da torre de peso e relação de transmissão das polias (1:1 vs 2:1)</h3>
          <p class="text-brand-muted">O primeiro ponto técnico ao escolher a sua estação é a capacidade da torre de peso. Grande parte dos modelos residenciais de entrada possui pilha de placas de 45 kg, enquanto opções mais robustas trazem 80 kg a 85 kg. No entanto, o que muitos compradores não sabem é o papel da <strong class="text-ink">relação de transmissão das polias</strong>: quando o cabo de aço passa por uma polia móvel (sistema com vantagem mecânica 2:1), o esforço sentido na pegada é reduzido pela metade. Assim, 45 kg de placas geram resistência real de apenas 22,5 kg a 30 kg no supino e na puxada dorsal. Se você é iniciante e busca apenas tonificar o corpo ou sair do sedentarismo, 45 kg são suficientes; contudo, para quem treina com foco em hipertrofia contínua, uma torre de 80 kg é essencial para evitar o platô de carga nos primeiros meses.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">2. Modelos com pilha de placas guiadas vs estações de anilhas livres</h3>
          <p class="text-brand-muted">As estações com pilha de placas fechadas oferecem velocidade e conveniência: basta alterar o pino seletor na torre para mudar a carga de 10 kg para 40 kg em 2 segundos, além de contarem com tela de proteção que previne acidentes domésticos. Já os modelos de anilhas livres (como a WCT Supino e Voador) funcionam com carregamento manual em suportes: embora exijam a compra de anilhas e levem mais tempo para ajustar entre as séries, suportam cargas brutas superiores a 250 kg no supino reto e inclinado, sendo ideais para atletas avançados que já possuem pesos livres em casa.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">3. Dimensões montadas, recuo biomecânico e pé-direito mínimo</h3>
          <p class="text-brand-muted">Antes de fechar a compra, <strong class="text-ink">meça a área disponível</strong> com precisão. Uma estação não requer apenas a área de sua base metálica; você precisa somar a margem biomecânica necessária para a execução dos exercícios: pelo menos 60 cm de cada lado para a abertura completa dos cotovelos no peck deck voador, e 50 cm à frente para a extensão de pernas. Em relação à altura, confira o pé-direito do seu cômodo: a maioria dos modelos tem entre 1,97 m e 2,03 m (como a WCT 10010003 com 2,00 m), encaixando perfeitamente em apartamentos com teto padrão de 2,40 m a 2,60 m. Já modelos como a Uplift Vektor Trio (2,35 m) exigem tetos altos ou garagens amplas.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">4. Estrutura em aço carbono, peso do equipamento e estabilidade</h3>
          <p class="text-brand-muted">A estabilidade de uma estação é diretamente proporcional ao peso de sua estrutura de aço carbono. Equipamentos de entrada pesam em torno de 80 a 90 kg com as anilhas, o que é satisfatório para treinos moderados, mas pode apresentar leve vibração caso o piso não seja perfeitamente nivelado. Já modelos de 140 kg a mais de 300 kg (como as opções profissionais de 80 kg e 204 kg) cravam no solo sem qualquer balanço, permitindo executar puxadas intensas com total segurança.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">5. Treinar em apartamento: ruído, impacto e proteção do piso</h3>
          <p class="text-brand-muted">Quem <strong class="text-ink">mora em apartamento e treina</strong> em casa deve prestar atenção ao ruído do impacto entre as placas de ferro da torre. Para não incomodar os vizinhos do andar de baixo, posicione a base da estação sobre um piso emborrachado ou tatame de EVA de pelo menos 15 mm a 20 mm de espessura. Ensine-se a controlar a fase excêntrica do movimento sem deixar as placas baterem bruscamente no final da descida.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">6. Acessórios essenciais e manutenção preventiva com silicone spray</h3>
          <p class="text-brand-muted">Verifique os acessórios inclusos no conjunto: barra longa de puxada dorsal, barra curta para bíceps e tríceps, tornozeleira para glúteos e banco Scott são diferenciais de alto valor. Para garantir a longevidade da máquina e o deslizamento suave dos cabos, aplique <strong class="text-ink">silicone spray lubrificante</strong> nas duas barras-guia cromadas a cada 30 a 60 dias. Nunca utilize graxa, vaselina ou óleos minerais, pois essas substâncias acumulam poeira e travam os rolamentos com o tempo.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">7. Onde comprar com segurança e compra garantida</h3>
          <p class="text-brand-muted">Dê preferência a lojas oficiais e revendedores certificados no Mercado Livre que ofereçam Compra Garantida, envio rápido com rastreamento e frete segurado. Verifique se a transportadora entrega no seu andar caso more em prédio, pois as caixas chegam a pesar mais de 100 kg divididas em volumes separados.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">8. Comparativo de mercado: WCT Fitness, PodiumFit ME200 e outras ótimas opções</h3>
          <p class="text-brand-muted">Ao pesquisar no mercado nacional, você encontrará concorrentes conhecidas como a <strong>PodiumFit ME200</strong>, além de modelos da Kikos, Dream Fitness e Athletic. Em nossos top comparativos de equipamentos fitness, analisamos as 4 melhores estações de musculação mais vendidas para entender qual é realmente uma boa estação para a sua casa em 2026. A PodiumFit ME200 é uma estação compacta popular de musculação 45kg, muito procurada por iniciantes para treinos em casa. No entanto, em nossa análise comparativa detalhada, a estação musculação 80kg da WCT Fitness superou a concorrência na capacidade de carga e na durabilidade da estrutura metálica, sendo a melhor escolha da melhor estação para quem deseja progressão de carga duradoura sem estagnação.</p>

          <h3 class="mb-3 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">9. Versatilidade de exercícios: banco ajustável, banco declinado e acessórios</h3>
          <p class="text-brand-muted">Para garantir um treino completo para todos os grupos musculares na sua academia residencial, a variedade de exercícios é fundamental. Uma estacao de musculacao eficiente deve permitir alternar facilmente entre exercícios como supino plano, inclinado e banco declinado. Fique atento também aos acessorios inclusos no kit: a presença de uma barra longa de puxada, barra triceps reta ou em V, tornozeleira de velcro e banco ajustável ou almofada de braço para rosca Scott expande as possibilidades do treino. Combinar a estação com um par de halter ou anilhas adicionais permite trabalhar movimentos de estabilização articular, completando sua academia com o peso máximo suportado seguro para sua evolução contínua.</p>
        </article>
      </section>

      <!-- FONTES E REFERÊNCIAS TÉCNICAS -->
      <section id="fontes" class="mb-14 scroll-mt-28" aria-labelledby="fontes-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="fontes-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Fontes e referências técnicas</h2>
          <p class="mt-2 text-sm text-brand-muted">Normas de segurança mecânica, literatura científica de biomecânica e fontes de monitoramento de mercado consultadas para a elaboração deste ranking:</p>
          <ul class="mt-4 space-y-2.5 text-sm text-brand-muted">
            <li class="flex gap-2.5">
              <span class="font-bold text-orange-700" aria-hidden="true">•</span>
              <span><strong class="text-ink">Normas de segurança para equipamentos de treino de força:</strong> <a href="https://www.iso.org/standard/80969.html" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ISO 20957-1:2013 e ISO 20957-2:2005</a> (Stationary training equipment — Strength training equipment, additional specific safety requirements and test methods).</span>
            </li>
            <li class="flex gap-2.5">
              <span class="font-bold text-orange-700" aria-hidden="true">•</span>
              <span><strong class="text-ink">Recomendações de treinamento resistido e hipertrofia:</strong> <a href="https://www.acsm.org/" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">American College of Sports Medicine (ACSM)</a> — Diretrizes para prescrição de exercícios de força, sobrecarga progressiva e segurança articular em equipamentos guiados.</span>
            </li>
            <li class="flex gap-2.5">
              <span class="font-bold text-orange-700" aria-hidden="true">•</span>
              <span><strong class="text-ink">Diretrizes de atividade física e saúde:</strong> <a href="https://www.who.int/publications/i/item/9789240015128" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">WHO Guidelines on Physical Activity and Sedentary Behaviour (OMS)</a> — recomendação de exercícios de fortalecimento muscular para todos os grandes grupos pelo menos duas vezes por semana.</span>
            </li>
            <li class="flex gap-2.5">
              <span class="font-bold text-orange-700" aria-hidden="true">•</span>
              <span><strong class="text-ink">Especificações técnicas e histórico de preços:</strong> Fichas técnicas oficiais e manuais de montagem dos fabricantes WCT Fitness, Uplift e Arcielo Home, cruzados com dados de vendas e avaliações monitoradas no Mercado Livre em 13/11/2026.</span>
            </li>
          </ul>
        </div>
      </section>

      <!-- FAQ -->
      <section id="faq" class="mb-14 scroll-mt-28" aria-labelledby="faq-titulo">
        <h2 id="faq-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Perguntas frequentes sobre <span class="text-orange-600">estações de musculação</span></h2>
        <div class="space-y-3">
          <details class="glass p-5" data-faq open>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Qual é a melhor estação de musculação residencial em 2026?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">No ranking independente da Minha Casa Fit, a melhor estação de musculação residencial no geral é a WCT Fitness 80kg (modelo 10010003, nota 9,6): traz torre pesada de 80 kg em placas guiadas, estrutura estável de 140 kg, altura de 2,00 m perfeita para apartamentos e preço abaixo de R$ 2.500. Para quem busca gastar o mínimo com torre guiada, a melhor compacta de entrada é a WCT Fitness 45kg (modelo 10010006, nota 9,2). Para espaços amplos e treinos em família ou condomínio, a mais potente é a Multiestação WCT 204kg (nota 9,4).</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Quantos quilos de carga deve ter a torre da estação para valer a pena?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Para iniciantes, idosos e treinos de tonificação e perda de peso, uma torre de 45 kg atende bem no primeiro ano. No entanto, para praticantes com foco em hipertrofia ou ganho de força, a torre de 45 kg atinge o platô de carga rapidamente (em 6 a 9 meses), pois a relação de polias 2:1 reduz o esforço real para cerca de 23 kg a 30 kg no supino e puxador. Nesses casos, recomendamos fortemente escolher um modelo com torre de 80 kg a 85 kg ou optar por estações com anilhas livres para garantir progressão contínua.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Estação de musculação cabe em apartamento sem estragar o chão ou incomodar vizinhos?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Sim, desde que você verifique duas coisas: o pé-direito do cômodo e o isolamento acústico no piso. A maioria dos apartamentos tem teto entre 2,40 m e 2,60 m, o que acomoda com folga modelos de até 2,10 m de altura como a WCT Fitness 80kg (2,00 m). Para proteger o piso e evitar que o impacto das placas de peso ecoe para o vizinho de baixo, é essencial instalar um tapete de borracha vulcanizada ou placas de EVA de 15 mm a 20 mm sob a base da torre e lubrificar as guias de metal com silicone spray neutro.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Qual é a diferença entre relação de transmissão das polias 1:1 e 2:1?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">A relação de transmissão define o peso real sentido pelo praticante. Na relação 1:1, cada 10 kg na torre correspondem a 10 kg de resistência no cabo. Na relação 2:1 (a mais comum em estações residenciais com polia móvel dupla), há uma vantagem mecânica de 50%: mover 40 kg de placas gera uma sensação de esforço de aproximadamente 20 kg a 25 kg reais. Por isso, uma torre de 80 kg é muito mais vantajosa para exercícios de peito e costas do que uma torre de 45 kg.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">É melhor comprar estação com torre de placas fechada ou estação de anilhas livres?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">A torre de placas oferece a maior conveniência e segurança: você altera a carga em segundos apenas mudando o pino seletor, sem risco de derrubar pesos no chão. Já a estação de anilhas livres (como a WCT Supino e Voador) permite cargas muito mais altas (suporta 250 kg no supino) e custa menos para quem já tem anilhas em casa, mas exige carregar e descarregar as barras manualmente entre as séries.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Quais cuidados de manutenção uma estação de musculação exige para durar anos?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">A manutenção é simples e rápida: a cada 30 a 60 dias, aplique silicone spray lubrificante nas duas barras-guia cromadas onde as placas deslizam (nunca use graxa grossa ou óleos derivados de petróleo, pois acumulam poeira). Verifique periodicamente o aperto dos parafusos com chave adequada e inspecione o revestimento dos cabos de aço para garantir que não haja desgaste prematuro por atrito nas roldanas.</p>
          </details>
        </div>
      </section>

      <!-- CONCLUSÃO -->
      <section id="conclusao" class="mb-12 scroll-mt-28" aria-labelledby="conclusao-titulo">
        <div class="relative overflow-hidden rounded-[2rem] bg-ink-gradient p-6 text-white shadow-lift md:p-10">
          <div class="pointer-events-none absolute -right-20 -top-20 h-72 w-72 rounded-full bg-orange-500/30 blur-3xl" aria-hidden="true"></div>
          <div class="relative">
            <p class="text-xs font-extrabold uppercase tracking-[0.16em] text-amber-300">Conclusão Editorial</p>
            <h2 id="conclusao-titulo" class="mt-2 font-display text-2xl font-black md:text-3xl">Qual é a melhor estação de musculação para comprar em 2026?</h2>
            <p class="mt-4 max-w-3xl leading-relaxed text-slate-300">Para a grande maioria das residências e apartamentos, a <strong class="text-white">WCT Fitness 80kg (10010003)</strong> é a campeã indiscutível: sua torre pesada de 80 kg em placas, estrutura maciça de 140 kg e altura de 2,00 m entregam exatamente o que você precisa para anos de hipertrofia sem estagnar. Se o seu orçamento for restrito e o espaço enxuto, a <strong class="text-white">WCT Fitness 45kg (10010006)</strong> é a melhor compacta de entrada. E para quem dispõe de espaço amplo ou quer montar um estúdio/condomínio com várias pessoas treinando juntas, a <strong class="text-white">Multiestação WCT 204kg</strong> entrega desempenho de academia comercial.</p>
            <div class="mt-6 grid grid-cols-1 gap-3 sm:grid-cols-3">
              <a href="https://meli.la/1JuCDnY" data-aff="ml" data-produto="wct-fitness-10010003-80kg" data-posicao="conclusao" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex h-12 items-center justify-center rounded-xl bg-brand-gradient px-5 text-sm font-extrabold text-ink shadow-cta-lg transition hover:scale-[1.02]">Melhor geral · R$ 2.466,00</a>
              <a href="https://meli.la/1RYdCBU" data-aff="ml" data-produto="wct-fitness-10010006-45kg" data-posicao="conclusao" rel="sponsored noopener" target="_blank" class="inline-flex h-12 items-center justify-center rounded-xl border border-white/25 px-5 text-sm font-bold text-white transition hover:bg-white/10">Mais compacta · R$ 1.597,99</a>
              <a href="https://meli.la/12oLoTh" data-aff="ml" data-produto="wct-fitness-10010007-multiestacao-204kg" data-posicao="conclusao" rel="sponsored noopener" target="_blank" class="inline-flex h-12 items-center justify-center rounded-xl border border-white/25 px-5 text-sm font-bold text-white transition hover:bg-white/10">Multiestação 204kg · Ver preço</a>
            </div>
          </div>
        </div>
      </section>

      <!-- AUTOR -->
      <section class="mb-10" aria-label="Autor">
        <div class="glass flex flex-col items-start gap-4 p-6 sm:flex-row sm:items-center">
          <img src="assets/ui/autor.jpg" alt="Foto de Leonardo Puertas" width="64" height="64" class="h-16 w-16 shrink-0 rounded-2xl border border-slate-200 bg-white object-cover shadow-sm" loading="lazy">
          <div>
            <h2 class="mb-1 text-lg font-bold text-ink"><a href="/autor" class="hover:text-orange-700">Leonardo Puertas</a> <span class="text-xs font-normal text-brand-dim">· Fundador e Especialista Fitness</span></h2>
            <p class="text-sm text-brand-muted">Especialista em curadoria técnica e análise de equipamentos fitness residenciais de alto ticket. Cruzo dados de fichas técnicas oficiais, manuais de montagem, ensaios biomecânicos e relatos de compradores reais para guiar a montagem da sua academia em casa.</p>
          </div>
        </div>
      </section>

      <!-- RELACIONADOS:INICIO -->
      <section class="mb-10" aria-labelledby="relacionados-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="relacionados-titulo" class="mb-2 font-display text-xl font-extrabold md:text-2xl">Leia também</h2>
          <p class="mb-5 text-sm text-brand-dim">Guias e rankings complementares para montar a sua academia em casa.</p>
          <ul class="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
            <li><a href="/melhores-esteiras-ergometricas" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ranking</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Ranking das melhores esteiras ergométricas</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/#como-montar" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Guia</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Como montar uma academia em casa</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/#planejador" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ferramenta</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Qual equipamento combina com você?</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/#metodologia" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Metodologia</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Como chegamos à nota de 0 a 10</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/autor" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Especialista</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Sobre o autor Leonardo Puertas</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/sobre" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Institucional</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Conheça o projeto Minha Casa Fit</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
          </ul>
        </div>
      </section>
      <!-- RELACIONADOS:FIM -->
    </div>
  </main>

  <!-- BARRA FIXA DE CTA -->
  <div data-sticky-bar class="fixed bottom-0 left-0 z-50 w-full translate-y-[120%] border-t border-slate-200 bg-white/85 opacity-0 backdrop-blur-xl transition duration-300 sm:bottom-5 sm:left-1/2 sm:w-auto sm:min-w-[640px] sm:max-w-4xl sm:-translate-x-1/2 sm:rounded-2xl sm:border sm:shadow-2xl" aria-hidden="true">
    <div class="flex items-center gap-3 px-4 pb-[calc(0.75rem+env(safe-area-inset-bottom,0px))] pt-3 sm:gap-5 sm:py-3 sm:pl-3 sm:pr-3">
      <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp" alt="" width="48" height="48" loading="lazy" decoding="async" class="hidden h-12 w-12 shrink-0 rounded-xl border border-slate-200 bg-white object-contain sm:block">
      <div class="min-w-0 flex-1">
        <span class="block text-[10px] font-extrabold uppercase tracking-wider text-orange-700">#1 Melhor Estação Residencial</span>
        <strong class="block truncate text-sm font-bold text-ink sm:text-base">WCT Fitness 80kg (10010003)</strong>
        <div class="mt-0.5 flex items-center gap-2 text-xs">
          <span class="font-black text-orange-700">★ 9,6</span>
          <span class="text-slate-300" aria-hidden="true">|</span>
          <span class="truncate font-extrabold text-ink">R$ 2.466,00</span>
        </div>
      </div>
      <a href="https://meli.la/1JuCDnY" data-aff="ml" data-produto="wct-fitness-10010003-80kg" data-posicao="sticky" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex h-11 shrink-0 items-center justify-center whitespace-nowrap rounded-xl bg-brand-gradient px-5 text-sm font-extrabold text-ink shadow-cta transition hover:scale-105 sm:text-base">Ver oferta</a>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="border-t border-slate-200 bg-white px-4 pb-8 pt-12">
    <div class="mx-auto grid max-w-7xl grid-cols-1 gap-10 md:grid-cols-12">
      <div class="md:col-span-4">
        <a href="/" class="flex items-center gap-3">
          <img src="assets/ui/logo-simbolo-horizontal.webp" alt="" width="75" height="40" class="h-10 w-auto" loading="lazy">
          <span class="font-display text-base font-black uppercase tracking-wide">Minha Casa <span class="text-orange-700">Fit</span></span>
        </a>
        <p class="mt-4 max-w-sm text-sm text-brand-dim">Reviews e rankings independentes de equipamentos para academia em casa. Conteúdo editorial, sem venda direta.</p>
      </div>
      <nav class="md:col-span-3" aria-label="Categorias">
        <h2 class="mb-3 text-sm font-bold text-ink">Categorias</h2>
        <ul class="space-y-2 text-sm text-brand-dim">
          <li><a href="/melhores-esteiras-ergometricas" class="hover:text-orange-700">Esteiras ergométricas</a></li>
          <li><a href="/melhores-estacoes-de-musculacao" class="font-bold text-orange-700">Estações de musculação</a></li>
          <li class="flex items-center gap-2"><span>Bikes de spinning</span><span class="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-brand-dim">Em breve</span></li>
          <li class="flex items-center gap-2"><span>Elípticos</span><span class="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-brand-dim">Em breve</span></li>
          <li class="flex items-center gap-2"><span>Halteres e anilhas</span><span class="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-brand-dim">Em breve</span></li>
        </ul>
      </nav>
      <nav class="md:col-span-2" aria-label="Conteúdo">
        <h2 class="mb-3 text-sm font-bold text-ink">Conteúdo</h2>
        <ul class="space-y-2 text-sm text-brand-dim">
          <li><a href="/#rankings" class="hover:text-orange-700">Rankings</a></li>
          <li><a href="/#guias" class="hover:text-orange-700">Guias de compra</a></li>
          <li><a href="/#metodologia" class="hover:text-orange-700">Metodologia</a></li>
          <li><a href="/#planejador" class="hover:text-orange-700">Planejador</a></li>
        </ul>
      </nav>
      <nav class="md:col-span-3" aria-label="Institucional">
        <h2 class="mb-3 text-sm font-bold text-ink">Institucional</h2>
        <ul class="space-y-2 text-sm text-brand-dim">
          <li><a href="/sobre" class="hover:text-orange-700">Sobre</a></li>
          <li><a href="/privacidade" class="hover:text-orange-700">Privacidade</a></li>
          <li><a href="/contato" class="hover:text-orange-700">Contato</a></li>
        </ul>
      </nav>
    </div>
    <div class="mx-auto mt-10 max-w-7xl space-y-2 border-t border-slate-200 pt-6 text-xs text-brand-dim">
      <p>Links de afiliados podem gerar comissão, sem custo extra para você. Como Associado da Amazon e Afiliado do Mercado Livre, a Minha Casa Fit ganha com compras qualificadas.</p>
      <p>© <span id="y">2026</span> minhacasafit.com.br — Conteúdo editorial independente. As informações não substituem orientação de um profissional de educação física ou de saúde.</p>
    </div>
  </footer>

  <script src="assets/js/site.js" defer></script>
  <script src="assets/js/review-tools.js" defer></script>
  <script src="assets/js/product-gallery-lightbox.js" defer></script>
  <script src="assets/js/buyer-videos.js" defer></script>

  <!-- SCRIPT NATIVO DOS NOVOS BLOCOS INTERATIVOS DE ESTAÇÕES -->
  <script>
    document.addEventListener('DOMContentLoaded', function () {{
      // 1. SIMULADOR DE ESPAÇO E PÉ-DIREITO 2D
      const simModelo = document.getElementById('sim-modelo');
      const simComodoC = document.getElementById('sim-comodo-c');
      const simComodoL = document.getElementById('sim-comodo-l');
      const simPeDireito = document.getElementById('sim-pe-direito');
      const simBadge = document.getElementById('sim-status-badge');
      const simDetalhes = document.getElementById('sim-status-detalhes');
      const simAreaNec = document.getElementById('sim-area-nec');
      const simTetoNec = document.getElementById('sim-teto-nec');
      const simResultadoBox = document.getElementById('sim-resultado');
      const simSvgContainer = document.getElementById('sim-svg-container');

      function atualizarSimulador() {{
        if (!simModelo) return;
        const opt = simModelo.options[simModelo.selectedIndex];
        const mc = parseFloat(opt.dataset.c) || 140;
        const ml = parseFloat(opt.dataset.l) || 110;
        const ma = parseFloat(opt.dataset.a) || 200;
        const fl = parseFloat(opt.dataset.fl) || 60;
        const ff = parseFloat(opt.dataset.ff) || 50;
        const ft = parseFloat(opt.dataset.ft) || 20;

        const cc = parseFloat(simComodoC.value) || 300;
        const cl = parseFloat(simComodoL.value) || 250;
        const teto = parseFloat(simPeDireito.value) || 260;

        const reqC = mc + ff; // máquina + recuo frontal
        const reqL = ml + (fl * 2); // máquina + recuos laterais
        const reqTeto = ma + ft;

        const cabePlano = (cc >= reqC && cl >= reqL) || (cl >= reqC && cc >= reqL);
        const cabeTeto = teto >= reqTeto;

        const areaReqM2 = ((reqC * reqL) / 10000).toFixed(1).replace('.', ',');
        simAreaNec.textContent = areaReqM2 + ' m²';
        simTetoNec.textContent = reqTeto + ' cm';

        if (cabePlano && cabeTeto) {{
          simResultadoBox.className = 'rounded-2xl border border-emerald-200 bg-emerald-50/80 p-4 transition';
          simBadge.className = 'inline-flex items-center gap-1.5 rounded-md bg-emerald-600 px-2.5 py-1 text-xs font-extrabold text-white';
          simBadge.textContent = '✅ Cabe com Folga Excelente';
          simDetalhes.textContent = 'O cômodo comporta a máquina com sobra suficiente para executar o Peck Deck e a puxada alta sem restrição de movimento.';
        }} else if (cabePlano && !cabeTeto) {{
          simResultadoBox.className = 'rounded-2xl border border-rose-200 bg-rose-50/80 p-4 transition';
          simBadge.className = 'inline-flex items-center gap-1.5 rounded-md bg-rose-600 px-2.5 py-1 text-xs font-extrabold text-white';
          simBadge.textContent = '❌ Pé-Direito Insuficiente';
          simDetalhes.textContent = 'O aparelho cabe no chão, mas o teto de ' + teto + ' cm fica abaixo do mínimo recomendado (' + reqTeto + ' cm). Risco da barra alta bater no teto!';
        }} else if (!cabePlano && cabeTeto) {{
          simResultadoBox.className = 'rounded-2xl border border-amber-200 bg-amber-50/80 p-4 transition';
          simBadge.className = 'inline-flex items-center gap-1.5 rounded-md bg-amber-600 px-2.5 py-1 text-xs font-extrabold text-white';
          simBadge.textContent = '⚠️ Espaço de Piso Apertado';
          simDetalhes.textContent = 'A máquina até pode ser montada, mas ficará muito encostada nas paredes, limitando a abertura do Peck Deck ou o extensor de pernas.';
        }} else {{
          simResultadoBox.className = 'rounded-2xl border border-rose-200 bg-rose-50/80 p-4 transition';
          simBadge.className = 'inline-flex items-center gap-1.5 rounded-md bg-rose-600 px-2.5 py-1 text-xs font-extrabold text-white';
          simBadge.textContent = '❌ Não Cabe no Cômodo';
          simDetalhes.textContent = 'O cômodo é insuficiente em área e altura para este modelo. Recomendamos escolher uma opção mais compacta.';
        }}

        // Desenho do SVG proporcional
        const W = 360, H = 220;
        const scale = Math.min((W - 32) / Math.max(cc, reqC, 250), (H - 32) / Math.max(cl, reqL, 200));
        const roomW = cc * scale;
        const roomH = cl * scale;
        const rx = (W - roomW) / 2;
        const ry = (H - roomH) / 2;

        const zonaW = reqC * scale;
        const zonaH = reqL * scale;
        const zx = (W - zonaW) / 2;
        const zy = (H - zonaH) / 2;

        const machW = mc * scale;
        const machH = ml * scale;
        const mx = (W - machW) / 2;
        const my = (H - machH) / 2;

        simSvgContainer.innerHTML = `
          <svg viewBox="0 0 ${{W}} ${{H}}" class="h-auto w-full max-h-[220px]" role="img" aria-label="Planta baixa proporcional do cômodo">
            <!-- Cômodo -->
            <rect x="${{rx}}" y="${{ry}}" width="${{roomW}}" height="${{roomH}}" rx="8" fill="#F8FAFC" stroke="#94A3B8" stroke-width="2.5"/>
            <text x="${{rx + 10}}" y="${{ry + 18}}" fill="#64748B" font-size="11" font-weight="700" font-family="Inter, sans-serif">Cômodo (${{cc}} × ${{cl}} cm)</text>
            <!-- Zona de Segurança -->
            <rect x="${{zx}}" y="${{zy}}" width="${{zonaW}}" height="${{zonaH}}" rx="6" fill="rgba(255,153,0,0.12)" stroke="#EA580C" stroke-width="1.5" stroke-dasharray="4 3"/>
            <!-- Máquina -->
            <rect x="${{mx}}" y="${{my}}" width="${{machW}}" height="${{machH}}" rx="4" fill="#1E293B"/>
            <text x="${{W / 2}}" y="${{H / 2 + 4}}" fill="#FFFFFF" font-size="10" font-weight="800" font-family="Inter, sans-serif" text-anchor="middle">ESTAÇÃO</text>
          </svg>
        `;
      }}

      if (simModelo) {{
        [simModelo, simComodoC, simComodoL, simPeDireito].forEach(el => {{
          el.addEventListener('input', atualizarSimulador);
        }});
        atualizarSimulador();
      }}

      // 2. CALCULADORA DE CARGA DA TORRE E PLATÔ BIOMECÂNICO
      const calcNivel = document.getElementById('calc-nivel');
      const calcObjetivo = document.getElementById('calc-objetivo');
      const calcEstacao = document.getElementById('calc-estacao');
      const calcBadgeTempo = document.getElementById('calc-badge-tempo');
      const calcResumoMeses = document.getElementById('calc-resumo-meses');
      const calcTexto = document.getElementById('calc-texto-explicativo');
      const calcRelacaoTxt = document.getElementById('calc-relacao-txt');
      const calcEsforcoTxt = document.getElementById('calc-esforco-txt');
      const calcTempoNum = document.getElementById('calc-tempo-num');
      const calcBarra = document.getElementById('calc-barra-progresso');
      const calcDica = document.getElementById('calc-dica-final');

      function atualizarCalculadora() {{
        if (!calcNivel) return;
        const nivel = calcNivel.value;
        const obj = calcObjetivo.value;
        const est = calcEstacao.value;

        let mesesTxt = "2 a 3 anos";
        let badgeTxt = "Progressão Excelente";
        let badgeCls = "bg-emerald-600";
        let barWidth = "85%";
        let texto = "";
        let relacao = "2:1 (Polia Móvel Dupla)";
        let esforco = "~45 kg reais";
        let dica = "Excelente margem para periodização e sobrecarga progressiva.";

        if (est === "45") {{
          relacao = "2:1 (Polia Dupla)";
          esforco = "~23 kg a 28 kg reais";
          if (nivel === "iniciante" && obj === "tonificar") {{
            mesesTxt = "12 a 18 meses";
            badgeTxt = "Boa para Começar";
            badgeCls = "bg-emerald-600";
            barWidth = "60%";
            texto = "Para iniciantes focados em tonificação e resistência (séries de 15 a 20 repetições), a torre de 45 kg atende muito bem por mais de um ano antes de exigir aumento de carga.";
            dica = "Priorize cadência lenta e contração isométrica para prolongar a vida útil da carga.";
          }} else if (nivel === "iniciante" && obj === "hipertrofia") {{
            mesesTxt = "6 a 9 meses";
            badgeTxt = "Platô em Curto Prazo";
            badgeCls = "bg-amber-600";
            barWidth = "40%";
            texto = "Atenção: com foco em ganho de massa magra, seu supino e puxada atingirão a carga máxima da torre de 45 kg em menos de 9 meses devido à relação 2:1 das polias.";
            dica = "Se o seu orçamento permitir, considere investir diretamente no modelo de 80 kg.";
          }} else {{
            mesesTxt = "1 a 3 meses (ou imediato)";
            badgeTxt = "Carga Insuficiente";
            badgeCls = "bg-rose-600";
            barWidth = "15%";
            texto = "Para praticantes intermediários ou avançados, 45 kg de placas resultam em carga muito leve logo no primeiro mês para exercícios compostos de peito e costas.";
            dica = "Recomendamos optar pela torre de 80 kg ou modelo com anilhas livres.";
          }}
        }} else if (est === "80") {{
          relacao = "2:1 (Polia Móvel)";
          esforco = "~45 kg a 52 kg reais";
          mesesTxt = "2 a 4 anos";
          badgeTxt = "Progressão Ideal";
          badgeCls = "bg-emerald-600";
          barWidth = "85%";
          texto = "A torre de 80 kg é a faixa ideal para treinos residenciais sérios. Ela fornece resistência real suficiente para desafiar até praticantes avançados em séries de hipertrofia.";
          dica = "Margem ampla para manipular repetições, intervalos e cargas.";
        }} else if (est === "85") {{
          relacao = "2:1 com V-Squat";
          esforco = "~50 kg reais + peso corporal no V-Squat";
          mesesTxt = "3 a 5 anos";
          badgeTxt = "Alta Performance";
          badgeCls = "bg-emerald-600";
          barWidth = "90%";
          texto = "Excelente combinação: a torre de 85 kg atende os membros superiores com folga, enquanto o módulo V-Squat permite agachar com sobrecarga maciça sem sobrecarregar a coluna lombar.";
          dica = "Perfeita para evolução simétrica entre pernas, peito e costas.";
        }} else if (est === "204") {{
          relacao = "Dupla Torre 2:1";
          esforco = "Mais de 100 kg reais por posto";
          mesesTxt = "Ilimitado / Vitalício";
          badgeTxt = "Capacidade Ilimitada";
          badgeCls = "bg-ink";
          barWidth = "100%";
          texto = "Com 204 kg divididos em duas baterias independentes, nenhum membro da família ou usuário atingirá o teto de peso da máquina. Nível de academia profissional.";
          dica = "Atende atletas de força e treinos em duplas ou grupos.";
        }} else if (est === "livre" || est === "rack") {{
          relacao = "1:1 Peso Livre Real";
          esforco = "Até 200-250 kg reais";
          mesesTxt = "Progressão Infinita";
          badgeTxt = "Sem Limite de Carga";
          badgeCls = "bg-slate-700";
          barWidth = "100%";
          texto = "Sistemas baseados em anilhas livres não possuem teto de carga pré-definido por placas: basta adquirir mais anilhas conforme sua força aumentar ao longo dos anos.";
          dica = "Invista em anilhas de ferro fundido com furação compatível.";
        }}

        calcBadgeTempo.className = 'rounded-full px-3 py-1 text-xs font-black uppercase tracking-wide text-white ' + badgeCls;
        calcBadgeTempo.textContent = badgeTxt;
        calcResumoMeses.textContent = mesesTxt + ' de sobrecarga progressiva';
        calcTexto.textContent = texto;
        calcRelacaoTxt.textContent = relacao;
        calcEsforcoTxt.textContent = esforco;
        calcTempoNum.textContent = mesesTxt;
        calcBarra.style.width = barWidth;
        calcDica.textContent = dica;
      }}

      if (calcNivel) {{
        [calcNivel, calcObjetivo, calcEstacao].forEach(el => {{
          el.addEventListener('change', atualizarCalculadora);
        }});
        atualizarCalculadora();
      }}
    }});
  </script>
</body>
</html>
"""
    return html

def main():
    html_content = generate_html()
    OUT_FILE.write_text(html_content, encoding="utf-8")
    print(f"Sucesso! Arquivo gerado em {OUT_FILE} com {len(html_content)} caracteres.")

if __name__ == "__main__":
    main()
