# -*- coding: utf-8 -*-
"""
Robust enricher for scripts/build_review_wct_supino_voador.py
"""
import re
from pathlib import Path

path = Path("scripts/build_review_wct_supino_voador.py")
content = path.read_text(encoding="utf-8")

# 1. Update Title and Meta
content = re.sub(
    r"<title>.*?</title>",
    "<title>Estação de Musculação WCT Fitness Supino com Voador, Puxada e Flexor: Vale a Pena? Análise</title>",
    content
)
content = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="Review da estação de musculação WCT Fitness supino com voador, puxada e flexora 250kg. Análise de anilhas livres, exercícios residenciais e preço no Mercado Livre.">',
    content
)

# 2. Update H1 and H2 headers
content = re.sub(
    r'<h1[^>]*>.*?</h1>',
    '<h1 class="text-2xl font-black tracking-tight text-ink sm:text-3xl lg:text-4xl">Estação de Musculação WCT Fitness Supino com Voador, Puxada e Flexora 250kg: Vale a Pena para Musculação Residencial?</h1>',
    content,
    count=1
)

# 3. Add rich terms into the Analysis sections
# Section 1
sub1_target = r'(<div class="glass p-6 sm:p-8">.*?<h3[^>]*>1 Sistema por Anilhas Livres:.*?</h3>)(.*?)(</div>\s*<!-- 2)'
def replace_sec1(m):
    h = m.group(1)
    new_body = """
            <p class="text-sm leading-relaxed text-brand-muted">
              O grande atrativo da <strong>estação de musculação WCT Fitness supino com voador</strong> é o seu sistema de sobrecarga aberta. Em estações de musculação tradicionais com placas guiadas, o atleta se depara com barreiras de teto máximo de carga (geralmente entre 45kg e 80kg) e saltos fixos de 5kg em 5kg.
            </p>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">
              Com o carregamento por anilhas livres convencionais (furo 30mm), o usuário tem autonomia para realizar sobrecarga progressiva com microcargas de 1 kg ou 2 kg por lado. Além disso, para quem treina supino pesado, a capacidade de carregar mais de <strong>100kg em anilhas</strong> ou <strong>120kg</strong> na barra livre permite ganhos de hipertrofia miofibrilar e força pura que nenhuma estação compacta proporciona. Em um <strong>unico equipamento a estacao wct fitness foi desenvolvida</strong> para reunir <strong>bracos e pernas em um unico equipamento</strong> robusto em <strong>aço tubular super</strong> resistente, funcionando como uma <strong>academia completa</strong> no <strong>conforto da sua residência</strong>.
            </p>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">
              Na prática, com esta <strong>estação supino com voador aparelho</strong> de ginástica voltado para <strong>fitness musculação</strong>, você <strong>pode fazer os exercícios de supino deitado inclinado normal e negativo</strong> com barra livre, aproveitando o <strong>voador com peso livre</strong> e a <strong>estação silenciosa</strong> para realizar o <strong>treinamento com o peso máximo</strong> de peso que <strong>suportar tranquilamente com mais precisão</strong> e força no conforto do seu lar. <strong>Atencao nao acompanha anilhas</strong> de fábrica, permitindo que você aproveite as anilhas e barras que já possui ou compre o <strong>supino com voador em promoção</strong> com o peso exato do seu planejamento.
            </p>
          """
    return h + new_body + m.group(3)

content = re.sub(sub1_target, replace_sec1, content, flags=re.DOTALL)

# Section 4 (Polias e Puxadas)
sub4_target = r'(<div class="glass p-6 sm:p-8">.*?<h3[^>]*>4 Torre Traseira com Polias.*?</h3>)(.*?)(</div>\s*<!-- 5)'
def replace_sec4(m):
    h = m.group(1)
    new_body = """
            <p class="text-sm leading-relaxed text-brand-muted">
              Atrás do cavalete de supino, a WCT incorporou uma torre vertical de tração por cabos com roldanas de polipropileno de alto impacto e rolamentos selados. O suporte deslizante é compatível com anilhas convencionais e se desloca sobre tubos-guia duplos com fluidez mecânica.
            </p>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">
              Essa torre possibilita executar <strong>puxada frontal</strong>, <strong>puxada frente</strong> e <strong>puxada costas</strong> para desenvolvimento do <strong>trapézio</strong> e das grandes dorsais, além de <strong>tríceps</strong> corda, <strong>remada alta</strong> e <strong>remada baixa</strong> sentado. Na ponta frontal, você treina <strong>bíceps rosca scott</strong> no apoio almofadado ou <strong>biceps concentrado</strong> com halteres. Na <strong>estação supino wct fitness voador puxada e flexora 250kg</strong>, o praticante <strong>pode fazer vários tipos</strong> de exercícios ajustando a <strong>carga de peso</strong> conforme a intensidade desejada.
            </p>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">
              Para quem combina os treinos com <strong>bicicleta ergométrica</strong> em casa, esta <strong>estacao de musculacao supino</strong> e voador garante estímulos completos para <strong>peitoral</strong>, <strong>glúteo</strong>, costas e membros inferiores. No módulo <strong>peck deck</strong> com <strong>voador inverso</strong>, a ativação do deltoide posterior é excelente. E com o suporte frontal reforçado, você pode colocar <strong>anilhas na flexora</strong> e extensora para fechar a sessão de pernas com intensidade total.
            </p>
          """
    return h + new_body + m.group(3)

content = re.sub(sub4_target, replace_sec4, content, flags=re.DOTALL)

# Update H2s across the file
content = content.replace("<h2>Vale a pena comprar a WCT Fitness Supino e Voador?</h2>", "<h2>Vale a pena comprar a estação supino com voador da WCT Fitness?</h2>")
content = content.replace("<h2>Veredito do Especialista: Nota 8.8 / 10</h2>", "<h2>Veredito do Especialista: Desempenho da Musculação WCT Fitness no Supino com Voador</h2>")
content = content.replace("<h2>Especificações Técnicas da WCT Supino e Voador</h2>", "<h2>Ficha Técnica e Especificações da Estação de Musculação Supino com Voador</h2>")
content = content.replace("<h2>Avaliação Técnica Completa da WCT Supino e Voador</h2>", "<h2>Análise Aprofundada da Estação de Musculação WCT Fitness Supino com Voador</h2>")

path.write_text(content, encoding="utf-8")
print("build_review_wct_supino_voador.py enriched!")
