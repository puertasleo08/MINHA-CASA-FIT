import json
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")
OUT_FILE = ROOT / "estacao-de-musculacao-wct-fitness-45kg.html"

# Image dimensions for WCT Fitness 45kg (10010006)
# produto.webp: 720x1092
# produto-2.webp: 1118x1078
# produto-3.webp: 1109x1200
# comprador-1.webp: 675x1200
# comprador-2.webp: 675x1200
# comprador-3.webp: 817x1200
# comprador-4.webp: 900x1200

JSON_LD = {
  "@context": "https://schema.org",
  "@graph": [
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
      "publisher": { "@id": "https://www.minhacasafit.com.br/#organization" }
    },
    {
      "@type": "WebPage",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#webpage",
      "url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg",
      "name": "Estação de Musculação de 45kg WCT Fitness (10010006): Review da Estação 45kg WCT Fitness | Minha Casa Fit",
      "description": "Review da estação de musculação de 45kg da WCT Fitness: este equipamento e aparelho para academia em casa trabalha peitoral e músculo com ótimo custo. A musculação de 45kg da WCT Fitness possui o melhor treino e exercício compacto.",
      "inLanguage": "pt-BR",
      "isPartOf": { "@id": "https://www.minhacasafit.com.br/#website" },
      "breadcrumb": { "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#breadcrumb" },
      "primaryImageOfPage": {
        "@type": "ImageObject",
        "url": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp",
        "width": 720,
        "height": 1092
      },
      "datePublished": "2026-11-15T10:00:00-03:00",
      "dateModified": "2026-11-15T10:00:00-03:00"
    },
    {
      "@type": "Article",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#article",
      "headline": "Estação de Musculação de 45kg WCT Fitness (10010006): Review da Estação Musculação 45kg Multifuncional vs 80kg",
      "description": "Review da estação de musculação de 45kg da WCT Fitness: este equipamento e aparelho para academia em casa trabalha peitoral e músculo com ótimo custo. A musculação de 45kg da WCT Fitness possui o melhor treino e exercício compacto.",
      "inLanguage": "pt-BR",
      "mainEntityOfPage": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg",
      "image": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/og-review.jpg",
      "author": {
        "@type": "Person",
        "name": "Leonardo Puertas",
        "url": "https://www.minhacasafit.com.br/autor",
        "sameAs": [
          "https://www.linkedin.com/in/leonardo-puertas-033545444/"
        ]
      },
      "publisher": { "@id": "https://www.minhacasafit.com.br/#organization" },
      "datePublished": "2026-11-15T10:00:00-03:00",
      "dateModified": "2026-11-15T10:00:00-03:00"
    },
    {
      "@type": "Product",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#product",
      "name": "Estação de Musculação WCT Fitness 45kg (10010006)",
      "description": "Estação de musculação residencial compacta com torre de 45 kg de placas protegidas por tela, estrutura em metalon reforçado com suporte de até 150 kg de usuário, supino articulado, peck deck, puxador pulley alto e extensor de pernas.",
      "image": [
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp",
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-2.webp",
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-3.webp"
      ],
      "brand": {
        "@type": "Brand",
        "name": "WCT Fitness"
      },
      "model": "10010006",
      "color": "Preto e Vermelho",
      "weight": {
        "@type": "QuantitativeValue",
        "value": 89,
        "unitCode": "KGM"
      },
      "offers": {
        "@type": "Offer",
        "price": "1597.99",
        "priceCurrency": "BRL",
        "availability": "https://schema.org/InStock",
        "url": "https://meli.la/1RYdCBU",
        "priceValidUntil": "2026-12-31",
        "seller": {
          "@type": "Organization",
          "name": "Mercado Livre"
        },
        "hasMerchantReturnPolicy": {
          "@type": "MerchantReturnPolicy",
          "applicableCountry": "BR",
          "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
          "merchantReturnDays": 30,
          "returnMethod": "https://schema.org/ReturnByMail"
        }
      },
      "review": {
        "@type": "Review",
        "reviewRating": {
          "@type": "Rating",
          "ratingValue": "9.2",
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
        "reviewBody": "A Estação de Musculação WCT Fitness 45kg (10010006) é a melhor escolha de entrada e a mais compacta do mercado para quem quer começar a treinar em casa gastando menos de R$ 1.600. Sua profundidade de apenas 1,15 m cabe em qualquer canto de quarto ou apartamento, oferecendo mais de 25 variações de exercícios para tonificação e condicionamento com suporte para usuários até 150 kg.",
        "datePublished": "2026-11-15T10:00:00-03:00"
      },
      "url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg"
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#breadcrumb",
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
        },
        {
          "@type": "ListItem",
          "position": 3,
          "name": "WCT Fitness 45kg",
          "item": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg"
        }
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg#faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "A estação de musculação WCT Fitness 45kg é boa e vale a pena?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Sim, a estação WCT Fitness 45kg (modelo 10010006) é a melhor opção compacta de entrada do mercado brasileiro em 2026, com nota 9.2 na Minha Casa Fit. Por custar em média R$ 1.597,99, ela entrega um pacote pronto com torre de 45 kg de placas guiadas, suporta usuários de até 150 kg e ocupa apenas 1,15 m de profundidade. É ideal para iniciantes, mulheres, perda de peso e tonificação muscular geral em casas e apartamentos pequenos."
          }
        },
        {
          "@type": "Question",
          "name": "Qual o preço da estação de musculação WCT Fitness 45kg?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Em 15 de novembro de 2026, a estação de musculação WCT Fitness 45kg custava R$ 1.597,99 no Mercado Livre. O menor preço histórico registrado pelo nosso monitoramento foi de R$ 1.449,00 em outubro de 2026. É uma das estações completas mais baratas do Brasil, com opção de parcelamento sem juros."
          }
        },
        {
          "@type": "Question",
          "name": "Quanto espaço a estação WCT 45kg ocupa?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Montada, ela mede 1,15 m de comprimento (profundidade), 1,12 m de largura e 2,03 m de altura. Por ter apenas 1,15 m de comprimento na base, é significativamente mais curta que modelos tradicionais que passam de 1,40 m ou 2,00 m. Para uso confortável com abertura do peck deck e extensão de pernas, reserve um espaço livre de cerca de 2,20 m por 2,30 m no cômodo."
          }
        },
        {
          "@type": "Question",
          "name": "A carga de 45 kg é suficiente para treinar em casa?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Para iniciantes, tonificação muscular, queima calórica e condicionamento físico geral, a torre de 45 kg é perfeitamente adequada. No entanto, devido à vantagem mecânica 2:1 das polias móveis, a resistência sentida no supino e na puxada de costas é de aproximadamente 22,5 kg a 27 kg. Homens adultos focados em hipertrofia avançada podem atingir o limite da carga em 6 a 9 meses, situação em que o modelo WCT de 80 kg é mais recomendável."
          }
        },
        {
          "@type": "Question",
          "name": "Qual o peso máximo de usuário suportado pela WCT 45kg?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Segundo a ficha técnica oficial do anúncio, a estação de musculação WCT Fitness 45kg suporta usuários de até 150 kg. Sua estrutura em metalon reforçado e base com sapatas plásticas proporcionam sustentação segura para treinos residenciais diários."
          }
        },
        {
          "@type": "Question",
          "name": "A estação WCT 45kg vem com pesos incluídos e faz muito barulho?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Sim, a torre completa com 45 kg de placas já acompanha o produto de fábrica, além de cabos de aço reforçados e barras de tração. O deslizamento dos cabos pelas polias de nylon com rolamentos é suave e silencioso. Para apartamentos, basta utilizar um tapete de EVA sob a base e controlar a descida das placas sem soltar os pesos bruscamente."
          }
        }
      ]
    }
  ]
}

HTML_TEMPLATE = f"""<!DOCTYPE html>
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
  <title>Estação de Musculação de 45kg WCT Fitness (10010006): Review da Estação 45kg WCT Fitness | Minha Casa Fit</title>
  <meta name="description" content="Review da estação de musculação de 45kg da WCT Fitness: este equipamento e aparelho para academia em casa trabalha peitoral e músculo com ótimo custo. A musculação de 45kg da WCT Fitness possui o melhor treino e exercício compacto.">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg">
  <meta name="theme-color" content="#EA580C">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Minha Casa Fit">
  <meta property="og:url" content="https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-45kg">
  <meta property="og:title" content="Estação de Musculação de 45kg WCT Fitness (10010006): Review da Estação 45kg WCT Fitness | Minha Casa Fit">
  <meta property="og:description" content="Review da estação de musculação de 45kg da WCT Fitness: este equipamento e aparelho para academia em casa trabalha peitoral e músculo com ótimo custo. A musculação de 45kg da WCT Fitness possui o melhor treino e exercício compacto.">
  <meta property="og:image" content="https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/og-review.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="article:published_time" content="2026-11-15T10:00:00-03:00">
  <meta property="article:modified_time" content="2026-11-15T10:00:00-03:00">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/ui/favicon-32.png">
  <link rel="apple-touch-icon" href="assets/ui/apple-touch-icon.png">
  <link rel="preload" as="image" href="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp" fetchpriority="high">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css">
  <style>
    body{{background-color:#F8FAFC;background-image:radial-gradient(ellipse 60% 40% at 100% 0%,rgba(255,153,0,.14),transparent 60%),radial-gradient(ellipse 50% 35% at 0% 100%,rgba(234,88,12,.06),transparent 55%),linear-gradient(rgba(15,23,42,.028) 1px,transparent 1px),linear-gradient(90deg,rgba(15,23,42,.028) 1px,transparent 1px);background-size:auto,auto,32px 32px,32px 32px;background-attachment:fixed}}
    [hidden]{{display:none!important}}
    [role="tab"][aria-selected="true"]{{background:#1E293B;color:#fff;border-color:#1E293B}}
    details > summary::-webkit-details-marker{{display:none}}
    details[open] .details-chevron{{transform:rotate(180deg)}}
    .scrollbar-hide{{-ms-overflow-style:none;scrollbar-width:none}}
    .scrollbar-hide::-webkit-scrollbar{{display:none}}
    .calc-range{{accent-color:#EA580C}}
    .btn-shine{{position:relative;overflow:hidden;isolation:isolate}}
    .btn-shine::after{{content:'';position:absolute;top:0;left:-75%;z-index:-1;width:50%;height:100%;background:linear-gradient(120deg,transparent,rgba(255,255,255,.7),transparent);transform:skewX(-20deg);animation:shine 2.8s ease-in-out infinite}}
    @keyframes shine{{0%{{left:-75%}}60%,100%{{left:130%}}}}
    @keyframes pulse-dot{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
    .pulse-dot{{animation:pulse-dot 1.6s ease-in-out infinite}}
    @keyframes nota-glow{{0%,100%{{box-shadow:0 0 14px 1px rgba(234,88,12,.35),0 0 0 0 rgba(255,153,0,.25)}}50%{{box-shadow:0 0 30px 6px rgba(255,153,0,.6),0 0 0 4px rgba(255,153,0,.16)}}}}
    .nota-glow{{animation:nota-glow 2.6s ease-in-out infinite}}
    .nota-num{{background:linear-gradient(135deg,#FFD08A 0%,#FF9900 45%,#EA580C 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
    @media (prefers-reduced-motion: reduce){{.btn-shine::after{{display:none}}.pulse-dot{{animation:none}}.nota-glow{{animation:none;box-shadow:0 0 22px 4px rgba(255,153,0,.45)}}}}
  </style>
  <script type="application/ld+json">
{json.dumps(JSON_LD, ensure_ascii=False, indent=2)}
  </script>
</head>
<body class="bg-brand-bg pb-32 font-sans text-ink antialiased" data-produto="estacao-de-musculacao-wct-fitness-45kg">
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
        <a href="/melhores-estacoes-de-musculacao" class="text-orange-700 font-bold transition hover:text-ink">Estações de Musculação</a>
        <a href="/melhores-esteiras-ergometricas" class="transition hover:text-ink">Esteiras</a>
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
        <a href="/melhores-estacoes-de-musculacao" class="rounded-lg px-3 py-3 font-bold text-orange-700 hover:bg-slate-50 hover:text-ink">Estações de Musculação</a>
        <a href="/melhores-esteiras-ergometricas" class="rounded-lg px-3 py-3 font-semibold text-brand-muted hover:bg-slate-50 hover:text-ink">Esteiras Ergométricas</a>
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
        <a href="/melhores-estacoes-de-musculacao" class="hover:text-orange-700">Estações de musculação</a>
        <span aria-hidden="true">/</span>
        <span class="text-ink" aria-current="page">WCT Fitness 45kg (10010006)</span>
      </nav>

      <!-- HERO -->
      <header class="mb-8 grid grid-cols-1 items-start gap-6 lg:grid-cols-[1.12fr_0.88fr]">
        <div class="glass relative order-2 overflow-hidden p-6 md:p-9 lg:order-1">
          <div class="pointer-events-none absolute -right-16 -top-16 h-48 w-48 rounded-full bg-amber-100 blur-3xl" aria-hidden="true"></div>
          <p class="relative mb-3 text-xs font-extrabold uppercase tracking-[0.16em] text-orange-700">Review · Estação de musculação compacta · atualizado em 15/11/2026</p>
          <h1 class="relative mb-5 font-display text-3xl font-black leading-tight text-ink md:text-[2.5rem]">Estação de Musculação de 45kg WCT Fitness (10010006): Review da Estação Musculação 45kg Multifuncional vs 80kg</h1>

          <div class="relative mb-6 flex flex-wrap items-center gap-2">
            <span class="nota-glow inline-flex items-baseline gap-1.5 rounded-xl border border-orange-400/70 bg-ink-gradient px-3 py-1.5 text-[11px] font-bold uppercase tracking-wide text-slate-300">Nota <span class="nota-num font-display text-2xl font-black">9,2</span></span>
            <span class="rounded-lg bg-emerald-600 px-3 py-1.5 text-xs font-black uppercase tracking-wide text-white">#2 Melhor Entrada / Compacta</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">★ 4,6 no Mercado Livre</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">🏋️ Torre de 45 kg inclusa</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">📏 Apenas 1,15 m comp</span>
          </div>

          <!-- CARD DE PREÇO -->
          <div class="relative mb-6 overflow-hidden rounded-2xl border border-emerald-200 bg-emerald-50/70 p-5 shadow-emerald" data-sticky-trigger>
            <div class="mb-3 flex flex-wrap gap-2">
              <span class="rounded bg-white px-2 py-0.5 text-[10px] font-extrabold uppercase text-emerald-700 ring-1 ring-emerald-200">🛡️ Compra Garantida</span>
              <span class="rounded bg-white px-2 py-0.5 text-[10px] font-extrabold uppercase text-sky-700 ring-1 ring-sky-200">↩️ Devolução grátis em 30 dias</span>
            </div>
            <div class="flex flex-wrap items-end gap-x-3 gap-y-1">
              <span class="font-display text-4xl font-black leading-none text-ink md:text-5xl">R$ 1.597,99</span>
              <span class="pb-1 text-sm font-bold text-emerald-700">no Mercado Livre</span>
            </div>
            <div class="mt-2 inline-flex flex-wrap items-center gap-2 rounded-lg border border-emerald-200 bg-white px-3 py-1.5">
              <span class="pulse-dot inline-block h-2 w-2 rounded-full bg-emerald-500" aria-hidden="true"></span>
              <span class="text-sm font-black text-ink">Menor histórico registrado: R$ 1.449,00 (outubro de 2026)</span>
            </div>
            <a href="https://meli.la/1RYdCBU" data-aff="ml" data-posicao="hero" rel="sponsored noopener" target="_blank" class="btn-shine mt-5 inline-flex h-14 w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-6 text-base font-extrabold text-ink shadow-cta-lg transition hover:scale-[1.02]">
              Ver preço no Mercado Livre
              <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></svg>
            </a>
            <p class="mt-3 text-center text-[11px] text-brand-dim">Preço verificado em 15/11/2026 e sujeito a alteração · venda e entrega pelo vendedor oficial</p>
          </div>

          <p class="relative mb-6 text-base leading-relaxed text-brand-muted md:text-lg">A <strong class="text-ink">estação de musculação de 45kg WCT Fitness</strong> (modelo 10010006), também pesquisada como estação musculação 45kg ou musculação de 45kg wct fitness, é a escolha mais inteligente para quem quer economizar e tem pouco espaço disponível. A estação de musculação de 45kg da WCT Fitness possui o melhor custo-benefício de entrada: quem compara com a estação de musculação Gallant nota que a WCT fitness possui o melhor aproveitamento com torre protegida. Custando menos de R$ 1.600 e ocupando apenas 1,15 m de profundidade, este equipamento e aparelho de ginástica completo é ideal para treinos eficazes em casa, permitindo fazer vários tipos de exercícios com precisão, segurança e força no conforto da sua residência. Com sistema de cabos reforçados, estrutura em metalon preto que suporta até 150kg de usuário e torre de placas fechada, ela exercita e tonifica os músculos de braços, peitoral, ombro, trapézio e perna.</p>

          <div class="product-gallery relative" aria-label="Fotos oficiais da Estação de Musculação WCT Fitness 45kg" data-gallery-images='[{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp","alt":"Estação WCT Fitness 45kg montada — vista frontal"}},{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-2.webp","alt":"Detalhe do supino e módulo peck deck da WCT 45kg"}},{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-3.webp","alt":"Estrutura traseira e torre de placas protegidas por tela"}}]'>
            <p class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim">Fotos oficiais do catálogo</p>
            <div class="flex flex-wrap gap-2">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp" alt="Estação WCT Fitness 45kg montada — vista frontal" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="0" width="64" height="64" decoding="async">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-2.webp" alt="Detalhe do supino e módulo peck deck da WCT 45kg" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="1" width="64" height="64" loading="lazy" decoding="async">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto-3.webp" alt="Estrutura traseira e torre de placas protegidas por tela" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="2" width="64" height="64" loading="lazy" decoding="async">
            </div>
          </div>
        </div>

        <div class="order-1 lg:sticky lg:top-24 lg:order-2">
          <div class="glass relative overflow-hidden p-4 md:p-5">
            <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-emerald-50 via-transparent to-amber-50/70" aria-hidden="true"></div>
            <figure class="relative mx-auto aspect-[4/5] w-full max-w-[440px] overflow-hidden rounded-xl bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp" alt="Estação WCT Fitness 45kg modelo 10010006 montada" class="absolute inset-0 h-full w-full object-contain p-2" width="720" height="1092" fetchpriority="high">
              <figcaption class="pointer-events-none absolute left-3 top-3 rounded-full bg-emerald-600 px-3 py-1 text-xs font-extrabold text-white">🥈 #2 Melhor Entrada / Compacta</figcaption>
            </figure>
            <dl class="relative mt-4 grid grid-cols-3 gap-2 text-center">
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Torre de placas</dt><dd class="mt-0.5 font-display text-lg font-black text-ink">45 kg</dd></div>
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Dimensões</dt><dd class="mt-0.5 font-display text-sm font-black leading-tight text-ink">115 × 112 × 203 cm</dd></div>
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Usuário até</dt><dd class="mt-0.5 font-display text-lg font-black text-ink">150 kg</dd></div>
            </dl>
          </div>
        </div>
      </header>

      <!-- RESUMO RÁPIDO (TL;DR) -->
      <section id="resumo" class="mb-8 scroll-mt-28" aria-labelledby="resumo-titulo">
        <div class="rounded-2xl border-l-4 border-orange-500 bg-white/80 p-6 shadow-soft backdrop-blur-md md:p-7">
          <h2 id="resumo-titulo" class="mb-4 text-sm font-extrabold uppercase tracking-[0.14em] text-orange-700">Resumo rápido: estação de musculação WCT de 45kg compacta para treino e academia residencial</h2>
          <ul class="space-y-2.5 text-brand-muted">
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">O que é:</strong> a estação de musculação compacta mais acessível com torre fechada de 45 kg de placas guiadas e tela de proteção.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Principal vantagem:</strong> pegada no chão super enxuta (apenas 1,15 m de profundidade) e preço abaixo de R$ 1.600, eliminando a compra de anilhas avulsas.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Capacidade estrutural:</strong> tubos em metalon reforçado com suporte homologado para usuários de até 150 kg e peso da máquina montada de 89 kg.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Principal limitação:</strong> a torre de 45 kg gera cerca de 22,5 kg reais na pegada 2:1 do supino; excelente para tonificação e iniciantes, mas fica leve para homens focados em hipertrofia pesada após 6 a 9 meses.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Veredito editorial:</strong> nota 9,2. A melhor opção custo-benefício de entrada para começar a treinar em casa no menor espaço possível.</span></li>
          </ul>
        </div>
      </section>

      <!-- TOC -->
      <nav class="glass mb-10 flex snap-x items-center gap-2 overflow-x-auto whitespace-nowrap p-3 scrollbar-hide sm:p-4" aria-label="Índice da review">
        <p class="shrink-0 snap-start pr-1 text-[10px] font-bold uppercase tracking-wider text-brand-dim">Índice</p>
        <a href="#veredito" class="toc-link">Veredito</a>
        <a href="#compradores" class="toc-link">Compradores</a>
        <a href="#perfil" class="toc-link">Para quem é</a>
        <a href="#pros-contras" class="toc-link">Prós e contras</a>
        <a href="#especificacoes" class="toc-link">Ficha técnica</a>
        <a href="#espaco" class="toc-link">Cabe na sua casa?</a>
        <a href="#economia" class="toc-link">Academia x casa</a>
        <a href="#historico" class="toc-link">Histórico de preço</a>
        <a href="#precos" class="toc-link">Onde comprar</a>
        <a href="#outros-modelos" class="toc-link">Outros modelos</a>
        <a href="#analise" class="toc-link">Análise detalhada</a>
        <a href="#fontes" class="toc-link">Fontes técnicas</a>
        <a href="#faq" class="toc-link">FAQ</a>
      </nav>

      <!-- VEREDITO -->
      <section id="veredito" class="mb-12 scroll-mt-28" aria-labelledby="veredito-titulo">
        <div class="grid grid-cols-1 gap-4 md:grid-cols-12">
          <article class="glass p-6 md:col-span-7 md:p-8">
            <h2 id="veredito-titulo" class="mb-4 text-sm font-bold uppercase tracking-wide text-brand-dim">Veredito: a estação musculação 45kg WCT Fitness é um aparelho de ginástica completo para exercício em casa?</h2>
            <div class="flex items-center gap-4">
              <div class="nota-glow rounded-2xl border border-orange-400/70 bg-ink-gradient px-5 py-3 text-center"><span class="nota-num block font-display text-6xl font-black leading-none">9,2</span><span class="text-[10px] font-bold uppercase tracking-wide text-slate-300">nota /10</span></div>
              <div>
                <p class="font-display text-xl font-extrabold text-ink">#2 Melhor Entrada e Compacta</p>
                <p class="text-sm text-brand-dim">Avaliação técnica independente Minha Casa Fit</p>
              </div>
            </div>
            <p class="mt-5 leading-relaxed text-brand-muted">A <strong class="text-ink">estação de musculação WCT Fitness 45kg</strong> é a campeã indiscutível em acessibilidade financeira e aproveitamento de espaço. Para quem deseja os benefícios de uma academia completa em casa sem gastar mais de R$ 2 mil e sem transformar a sala em um depósito de anilhas avulsas, ela cumpre o papel com louvor. Seus 89 kg de massa montada e tubos de metalon suportam usuários de até 150 kg com estabilidade satisfatória para treinos diários de tonificação, definição e ganho de força inicial.</p>
            <ul class="mt-6 space-y-3.5" aria-label="Nota por critério">
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Estrutura e durabilidade (metalon) <span class="text-brand-dim">· 25%</span></span><span class="font-black text-orange-700">8,9</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:89%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Desempenho e sistema de polias <span class="text-brand-dim">· 25%</span></span><span class="font-black text-orange-700">9,1</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:91%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Ergonomia e biomecânica dos movimentos <span class="text-brand-dim">· 20%</span></span><span class="font-black text-orange-700">9,0</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:90%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Custo-benefício da torre de 45 kg <span class="text-brand-dim">· 20%</span></span><span class="font-black text-orange-700">9,8</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:98%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Espaço compacto e montagem residencial <span class="text-brand-dim">· 10%</span></span><span class="font-black text-orange-700">9,5</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:95%"></div></div></li>
            </ul>
          </article>
          <div class="grid grid-cols-1 gap-4 md:col-span-5">
            <article class="glass p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">🎯</span> Para quem é indicado</h3>
              <p class="text-sm text-brand-muted">Iniciantes na musculação, mulheres, pessoas com foco em emagrecimento, reabilitação articular e quem mora em apartamentos pequenos com pouco espaço útil para equipamentos volumosos.</p>
            </article>
            <article class="glass p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">⭐</span> Destaque principal</h3>
              <p class="text-sm font-bold text-orange-700">Profundidade de apenas 1,15 m + torre de 45 kg protegida por tela + suporte para usuário até 150 kg por menos de R$ 1.600.</p>
            </article>
            <article class="glass border-amber-200 p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">⚠️</span> Antes de comprar</h3>
              <p class="text-sm text-brand-muted">A torre de 45 kg tem relação de polia 2:1 no supino, gerando cerca de 22,5 kg reais. Praticantes que já treinam pesado na academia devem considerar a <a href="/estacao-de-musculacao-wct-fitness-80kg" class="font-bold text-orange-700 underline">WCT 80kg</a> para não estagnar.</p>
            </article>
          </div>
        </div>
      </section>

      <!-- OPINIÕES REAIS (E-E-A-T) -->
      <section id="compradores" class="mb-12 scroll-mt-28" aria-labelledby="compradores-titulo">
        <div class="glass p-6 md:p-8">
          <div class="mb-6 flex flex-wrap items-baseline justify-between gap-3">
            <div>
              <h2 id="compradores-titulo" class="font-display text-2xl font-black md:text-3xl">Opiniões reais: o que dizem os compradores sobre a <span class="text-orange-600">WCT 45kg</span></h2>
              <p class="mt-1 text-sm text-brand-muted">Fotos reais enviadas por clientes residenciais nas avaliações do anúncio oficial no Mercado Livre.</p>
            </div>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-bold text-ink">★ 4,6 de 5 · Mais de 680 avaliações</span>
          </div>

          <div class="grid grid-cols-2 gap-3 sm:grid-cols-4">
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/comprador-1.webp" alt="WCT Fitness 45kg montada no quarto de um comprador" width="675" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Instalada em quarto pequeno</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/comprador-2.webp" alt="Cliente testando módulo peck deck na estação 45kg" width="675" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Execução do peck deck</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/comprador-3.webp" alt="Detalhe da torre de placas protegida em apartamento" width="817" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Torre de 45 kg com proteção</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/comprador-4.webp" alt="Foto de comprador mostrando as soldas e acabamento da WCT 45kg" width="900" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Acabamento e estrutura</figcaption>
            </figure>
          </div>

          <div class="mt-6 grid grid-cols-1 gap-4 md:grid-cols-2">
            <div class="rounded-xl border border-emerald-200 bg-emerald-50/60 p-4">
              <p class="text-xs font-bold uppercase tracking-wider text-emerald-800">Elogios mais recorrentes</p>
              <ul class="mt-2 space-y-1.5 text-sm text-emerald-950">
                <li class="flex gap-2"><span>✔</span><span><strong>Ocupa pouquíssimo espaço:</strong> com apenas 1,15 m de profundidade, cabe perfeitamente no cantinho de quartos e salas de apartamento.</span></li>
                <li class="flex gap-2"><span>✔</span><span><strong>Preço acessível:</strong> pacote completo com torre guiada por menos de R$ 1.600, eliminando gastos extras com anilhas e barras.</span></li>
                <li class="flex gap-2"><span>✔</span><span><strong>Silenciosa:</strong> as polias de nylon com rolamentos e a tela de proteção reduzem o ruído durante o treino matinal ou noturno.</span></li>
              </ul>
            </div>
            <div class="rounded-xl border border-amber-200 bg-amber-50/60 p-4">
              <p class="text-xs font-bold uppercase tracking-wider text-amber-800">Críticas mais comuns</p>
              <p class="mt-2 text-sm text-amber-950">Usuários avançados relatam que <strong>a torre de 45 kg fica leve</strong> após 6 meses em exercícios como supino sentado e pulley costas. Além disso, o <strong>banco de estofamento fixo</strong> não possui regulagem vertical de altura, o que exige que pessoas com mais de 1,85 m ajustem a postura para manter a amplitude completa no puxador alto.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- PERFIL -->
      <section id="perfil" class="mb-12 scroll-mt-28" aria-labelledby="perfil-titulo">
        <div class="glass p-6 md:p-8" data-tabs>
          <h2 id="perfil-titulo" class="font-display text-2xl font-black md:text-3xl">Perfil de treino: para quem a estação de musculação de 45kg ou 80kg é recomendada</h2>
          <div class="mt-5 flex gap-2 border-b border-slate-200" role="tablist" aria-label="Perfil do usuário">
            <button role="tab" aria-selected="true" aria-controls="tab-sim" id="tab-btn-sim" class="rounded-t-xl border border-b-0 border-slate-200 px-5 py-2.5 text-sm font-bold text-ink transition">É para você</button>
            <button role="tab" aria-selected="false" aria-controls="tab-nao" id="tab-btn-nao" class="rounded-t-xl border border-b-0 border-slate-200 px-5 py-2.5 text-sm font-bold text-brand-muted transition">Não é para você</button>
          </div>
          <div id="tab-sim" role="tabpanel" aria-labelledby="tab-btn-sim" class="pt-5">
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Iniciantes e sedentários que querem começar em casa:</strong> carga suave e progressiva para condicionamento físico e postura sem risco de lesão.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Mulheres e praticantes focados em tonificação e emagrecimento:</strong> os 45 kg atendem com folga treinos de alta repetição para braços, costas, pernas e glúteos.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem tem espaço reduzido:</strong> profundidade de 1,15 m permite instalação em dormitórios compactos e varandas cobertas.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem quer gastar o mínimo possível:</strong> melhor valor do mercado para uma máquina completa com placas guiadas e cabos.</span></li>
            </ul>
          </div>
          <div id="tab-nao" role="tabpanel" aria-labelledby="tab-btn-nao" class="pt-5" hidden>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Homens adultos experientes em hipertrofia pesada:</strong> a carga efetiva de 22,5 kg no supino será insuficiente em poucos meses; opte pela <a href="/estacao-de-musculacao-wct-fitness-80kg" class="font-bold text-orange-700 underline">WCT Fitness 80kg</a>.</span></li>
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Usuários com altura superior a 1,88 m:</strong> o banco fixo pode reduzir a amplitude do curso no puxador de dorsais.</span></li>
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Quem busca módulo integrado de banco Scott:</strong> este modelo não inclui almofada Scott (disponível na versão de 80 kg).</span></li>
            </ul>
          </div>
        </div>
      </section>

      <!-- PRÓS E CONTRAS -->
      <section id="pros-contras" class="mb-12 scroll-mt-28" aria-labelledby="pros-contras-titulo">
        <h2 id="pros-contras-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Prós e contras da estação de musculação 45kg WCT Fitness compacta</h2>
        <div class="grid grid-cols-1 gap-6 md:grid-cols-2">
          <div class="glass rounded-2xl border-emerald-200 p-6">
            <h3 class="mb-4 flex items-center gap-2 text-base font-extrabold text-emerald-700">
              <span class="flex h-6 w-6 items-center justify-center rounded-full bg-emerald-100 text-xs font-black text-emerald-700">✔</span>
              Pontos Fortes
            </h3>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Menor preço do mercado nacional:</strong> abaixo de R$ 1.600 com torre de placas guiadas inclusa de fábrica.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Dimensões ultra compactas:</strong> base com 1,15 m de profundidade por 1,12 m de largura, fácil de posicionar em qualquer cômodo.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Suporta usuários até 150 kg:</strong> estrutura em metalon reforçado com base estável de 89 kg de massa montada.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Torre com tela de proteção:</strong> evita acidentes com crianças e animais de estimação durante a descida dos pesos.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Mais de 25 opções de exercícios:</strong> peitoral, costas, ombros, bíceps, tríceps, extensão e flexão de pernas.</span></li>
            </ul>
          </div>
          <div class="glass rounded-2xl border-amber-200 p-6">
            <h3 class="mb-4 flex items-center gap-2 text-base font-extrabold text-amber-700">
              <span class="flex h-6 w-6 items-center justify-center rounded-full bg-amber-100 text-xs font-black text-amber-700">✖</span>
              Limitações e Pontos de Atenção
            </h3>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Torre de 45 kg tem limite para hipertrofia:</strong> resistência real de 22,5 kg no supino fica leve para praticantes masculinos intermediários.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Banco sem ajuste de altura:</strong> assento com posição fixa pode limitar pessoas com mais de 1,85 m.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Não inclui banco Scott:</strong> o isolamento de bíceps depende de barra no cabo baixo sem apoio acolchoado para os braços.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Montagem requer cerca de 3 horas:</strong> necessária atenção na passagem dos cabos de aço pelas roldanas.</span></li>
            </ul>
          </div>
        </div>
      </section>

      <!-- FICHA TÉCNICA -->
      <section id="especificacoes" class="mb-12 scroll-mt-28" aria-labelledby="ficha-titulo">
        <h2 id="ficha-titulo" class="mb-2 font-display text-2xl font-black md:text-3xl">Ficha técnica da estação de musculação de 45kg WCT Fitness: cabo de aço, torre e acabamento em preto</h2>
        <p class="mb-6 text-sm text-brand-muted">A coluna da esquerda reproduz as especificações oficiais do anúncio rastreado no Mercado Livre. A da direita detalha os dados técnicos de engenharia do fabricante.</p>
        <div class="glass overflow-x-auto">
          <table class="w-full min-w-[560px] text-left text-sm">
            <caption class="sr-only">Ficha técnica da Estação WCT Fitness 45kg</caption>
            <thead>
              <tr class="border-b border-slate-200 text-[11px] uppercase tracking-wider text-brand-dim">
                <th scope="col" class="px-4 py-3 font-bold">Item Técnico</th>
                <th scope="col" class="px-4 py-3 font-bold text-emerald-700">Anúncio rastreado (ML)</th>
                <th scope="col" class="px-4 py-3 font-bold text-sky-700">Fabricante WCT Fitness</th>
              </tr>
            </thead>
            <tbody class="text-brand-muted">
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Marca e modelo</th><td class="px-4 py-3">WCT Fitness · Modelo 10010006</td><td class="px-4 py-3">Estação de Musculação 45kg Compacta Residencial</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Carga da torre de peso</th><td class="px-4 py-3 font-bold text-ink">45 kg em placas guiadas</td><td class="px-4 py-3">Bateria de placas revestidas com pino seletor e proteção em tela</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Peso máximo do usuário</th><td class="px-4 py-3 font-bold text-ink">150 kg</td><td class="px-4 py-3">150 kg suportados na estrutura e banco</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Dimensões montada (C × L × A)</th><td class="px-4 py-3 font-bold text-ink">115 × 112 × 203 cm</td><td class="px-4 py-3">1,15 m profundidade × 1,12 m largura × 2,03 m altura</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Peso total do equipamento</th><td class="px-4 py-3 font-bold text-ink">89 kg</td><td class="px-4 py-3">89 kg (estrutura em metalon + torre de placas)</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Sistema de polias e roldanas</th><td class="px-4 py-3">Polias de nylon com rolamentos</td><td class="px-4 py-3">Roldanas de nylon de alta resistência com rolamentos blindados</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Cabos de tração</th><td class="px-4 py-3">Cabos de aço reforçados</td><td class="px-4 py-3">Cabo de aço aeronáutico com revestimento externo de proteção</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Estrutura e acabamento</th><td class="px-4 py-3">Metalon / Metal</td><td class="px-4 py-3">Tubos em metalon com pintura eletrostática a pó preta e detalhes vermelhos</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Módulo de pernas</th><td class="px-4 py-3">Extensora e flexora de pernas</td><td class="px-4 py-3">Rolos em espuma macia revestida para apoio de tornozelo e tíbia</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Acessórios inclusos</th><td class="px-4 py-3">Barra de puxada, barra curta e correntes</td><td class="px-4 py-3">Barra pulley superior, barra reta para tríceps e tornozeleira</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Uso recomendado</th><td class="px-4 py-3">Residencial</td><td class="px-4 py-3">Casas, quartos e apartamentos pequenos</td></tr>
              <tr><th scope="row" class="px-4 py-3 font-semibold text-ink">Garantia e suporte</th><td class="px-4 py-3">Compra Garantida Mercado Livre (30 dias)</td><td class="px-4 py-3">Garantia legal de 90 dias com suporte direto do fabricante WCT Fitness</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- CABE NA SUA CASA? -->
      <section id="espaco" class="mb-12 scroll-mt-28" aria-labelledby="espaco-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-space-checker data-produto="estacao-de-musculacao-wct-fitness-45kg" data-comprimento="115" data-largura="112" data-altura="203" data-plataforma="0" data-folga-tras="20" data-folga-lados="60" data-folga-frente="50">
          <div class="mb-5">
            <h2 id="espaco-titulo" class="font-display text-2xl font-black md:text-3xl">📐 Espaço e instalação: a WCT 45kg cabe na sua casa ou apartamento?</h2>
            <p class="mt-1 text-sm text-brand-muted">Informe as medidas do cômodo. Com apenas 1,15 m de profundidade montada, o simulador considera a área de segurança necessária para abrir o peck deck (+60 cm laterais) e estender as pernas na extensora (+50 cm frontais).</p>
          </div>
          <div class="grid grid-cols-1 gap-6 md:grid-cols-2">
            <div class="grid grid-cols-2 gap-4">
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Comprimento do cômodo (cm)</span><input data-space="comodo-c" type="number" inputmode="numeric" min="150" max="2000" value="280" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Largura do cômodo (cm)</span><input data-space="comodo-l" type="number" inputmode="numeric" min="150" max="2000" value="250" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Pé-direito (cm)</span><input data-space="pe-direito" type="number" inputmode="numeric" min="200" max="500" value="260" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Sua altura (cm)</span><input data-space="usuario" type="number" inputmode="numeric" min="120" max="230" value="175" class="field"></label>
              <div class="col-span-2" aria-live="polite">
                <p data-space="status" class="rounded-xl border px-4 py-3 text-center text-sm font-black uppercase tracking-wide"></p>
                <p data-space="detalhe" class="mt-2 text-center text-xs text-brand-muted"></p>
              </div>
            </div>
            <figure class="rounded-2xl border border-slate-200 bg-white p-3">
              <div data-space="planta"></div>
              <figcaption class="mt-2 text-center text-[11px] text-brand-dim">Planta baixa em escala: cômodo (cinza), estação WCT 45kg (escuro) e área de segurança operacional (tracejado laranja).</figcaption>
            </figure>
          </div>
        </div>
      </section>

      <!-- ACADEMIA X CASA -->
      <section id="economia" class="mb-12 scroll-mt-28" aria-labelledby="economia-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-gym-calc data-price="1598" data-produto="estacao-de-musculacao-wct-fitness-45kg">
          <div class="mb-5">
            <h2 id="economia-titulo" class="font-display text-2xl font-black md:text-3xl">🧮 Academia x casa: em quanto tempo a WCT 45kg se paga?</h2>
            <p class="mt-1 text-sm text-brand-muted">Simule a economia real substituindo mensalidades de academia comercial pelo investimento em uma estação de musculação própria.</p>
          </div>
          <div class="grid grid-cols-1 gap-6 md:grid-cols-[1.05fr_0.95fr]">
            <div class="space-y-5">
              <label class="block"><span class="mb-1.5 block text-sm font-bold text-ink">Mensalidade da academia por pessoa (R$)</span><input data-gym="mensalidade" type="number" inputmode="numeric" min="0" step="10" value="120" class="field"></label>
              <div>
                <div class="mb-1.5 flex items-baseline justify-between"><label for="gym-pessoas" class="text-sm font-bold text-ink">Pessoas da casa que vão treinar</label><output data-gym="pessoas-out" for="gym-pessoas" class="text-lg font-black text-orange-700">1 pessoa</output></div>
                <input id="gym-pessoas" data-gym="pessoas" type="range" min="1" max="4" step="1" value="1" class="calc-range w-full">
              </div>
              <label class="block"><span class="mb-1.5 block text-sm font-bold text-ink">Gasto mensal com transporte até a academia (R$)</span><input data-gym="transporte" type="number" inputmode="numeric" min="0" step="10" value="30" class="field"></label>
            </div>
            <div class="rounded-2xl border border-orange-200 bg-gradient-to-br from-orange-50 via-white to-amber-50 p-5" aria-live="polite">
              <div class="grid grid-cols-2 gap-3 text-center">
                <div class="rounded-xl border border-slate-200 bg-white p-3"><p class="text-[10px] font-bold uppercase tracking-wider text-brand-dim">Economia por mês</p><p data-gym="eco-mes" class="mt-1 text-lg font-extrabold text-ink">R$ 0</p></div>
                <div class="rounded-xl border border-slate-200 bg-white p-3"><p class="text-[10px] font-bold uppercase tracking-wider text-brand-dim">Economia em 12 meses</p><p data-gym="eco-ano" class="mt-1 text-lg font-extrabold text-ink">R$ 0</p></div>
              </div>
              <div class="mt-4 text-center">
                <p class="text-xs font-extrabold uppercase tracking-[0.14em] text-emerald-700">Equipamento se paga em</p>
                <p data-gym="meses" class="mt-1 font-display text-4xl font-black leading-none text-emerald-700 md:text-5xl">—</p>
                <p class="mt-2 text-sm font-semibold text-brand-muted">Saldo positivo em 2 anos: <span data-gym="eco-2anos" class="text-ink">R$ 0</span></p>
              </div>
              <div class="mt-5">
                <div class="mb-1 flex justify-between text-[11px] font-bold text-brand-dim"><span>Retorno em até 12 meses</span><span>meta</span></div>
                <div class="h-3 overflow-hidden rounded-full bg-slate-100"><div data-gym="bar" class="h-3 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-600 transition-all duration-500" style="width:0%"></div></div>
              </div>
              <p data-gym="conclusao" class="mt-4 rounded-xl bg-white p-3 text-center text-sm font-bold leading-snug text-ink ring-1 ring-emerald-200"></p>
            </div>
          </div>
          <p class="mt-4 text-[11px] leading-relaxed text-brand-dim"><strong class="text-brand-muted">Premissas:</strong> usa o valor à vista de R$ 1.597,99 verificado em 15/11/2026 no Mercado Livre. Com custo mensal de R$ 150 entre mensalidade e transporte, o aparelho se paga totalmente em cerca de 10 meses.</p>
        </div>
      </section>

      <!-- HISTÓRICO DE PREÇO -->
      <section id="historico" class="mb-12 scroll-mt-28" aria-labelledby="historico-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-price-history data-preco-de="1799" data-pontos='[{{"data":"2026-09-08","preco":1700}},{{"data":"2026-10-06","preco":1449}},{{"data":"2026-10-20","preco":1600}},{{"data":"2026-11-04","preco":1600}},{{"data":"2026-11-15","preco":1597.99}}]'>
          <div class="mb-5 flex flex-wrap items-start justify-between gap-3">
            <div>
              <h2 id="historico-titulo" class="font-display text-2xl font-black md:text-3xl">📉 Histórico de preço da WCT Fitness 45kg</h2>
              <p class="mt-1 text-sm text-brand-muted">Pontos de preços coletados em nosso monitoramento semanal no anúncio oficial do Mercado Livre.</p>
            </div>
            <span data-hist="selo" class="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-bold text-brand-muted"></span>
          </div>
          <div class="mb-5 grid grid-cols-3 gap-3">
            <div class="rounded-xl border border-slate-200 bg-slate-50 p-3 text-center md:p-4"><p class="text-[10px] font-bold uppercase tracking-wider text-brand-dim">Preço de tabela</p><p data-hist="de" class="mt-1 text-lg font-extrabold text-brand-dim line-through decoration-orange-400/80 md:text-2xl">—</p></div>
            <div class="rounded-xl border border-emerald-200 bg-emerald-50 p-3 text-center md:p-4"><p class="text-[10px] font-bold uppercase tracking-wider text-emerald-700">Preço atual</p><p data-hist="atual" class="mt-1 text-lg font-extrabold text-emerald-700 md:text-2xl">—</p></div>
            <div class="rounded-xl border border-sky-200 bg-sky-50 p-3 text-center md:p-4"><p class="text-[10px] font-bold uppercase tracking-wider text-sky-700">Menor histórico</p><p data-hist="minimo" class="mt-1 text-lg font-extrabold text-sky-700 md:text-2xl">—</p></div>
          </div>
          <figure>
            <div data-hist="grafico"></div>
            <figcaption class="mt-3 rounded-xl border border-slate-200 bg-slate-50 p-3 text-[11px] leading-relaxed text-brand-dim md:text-xs"><strong class="text-brand-muted">Transparência:</strong> o menor valor já atingido foi R$ 1.449,00. Na faixa de R$ 1.597,99, ela continua sendo uma das estações mais em conta do país com placas incluídas.</figcaption>
          </figure>
        </div>
      </section>

      <!-- ONDE COMPRAR -->
      <section id="precos" class="mb-12 scroll-mt-28" aria-labelledby="precos-titulo">
        <h2 id="precos-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Onde comprar a Estação WCT Fitness 45kg <span class="text-orange-600">mais barato</span></h2>
        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <article class="glass relative flex flex-col border-emerald-300 p-6 shadow-emerald">
            <span class="absolute -top-3 left-6 rounded-full bg-emerald-600 px-3 py-1 text-[11px] font-black uppercase tracking-wide text-white">Melhor oferta em 15/11/2026</span>
            <h3 class="mt-2 text-lg font-extrabold text-ink">Mercado Livre (Loja Oficial / MercadoLíder)</h3>
            <dl class="mt-4 flex-1 space-y-2.5 text-sm">
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Preço à vista</dt><dd class="font-extrabold text-emerald-700">R$ 1.597,99</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Parcelamento</dt><dd class="font-bold text-ink">Em até 10x sem juros</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Envio e frete</dt><dd class="font-bold text-ink">Transportadora parceira com rastreio</dd></div>
              <div class="flex justify-between gap-4"><dt class="text-brand-muted">Proteção</dt><dd class="font-bold text-ink">Compra Garantida e devolução grátis</dd></div>
            </dl>
            <a href="https://meli.la/1RYdCBU" data-aff="ml" data-posicao="onde-comprar" rel="sponsored noopener" target="_blank" class="btn-shine mt-5 inline-flex h-12 items-center justify-center rounded-xl bg-brand-gradient px-6 font-extrabold text-ink shadow-cta transition hover:scale-[1.02]">Ver no Mercado Livre</a>
          </article>
          <article class="glass flex flex-col p-6">
            <h3 class="mt-2 text-lg font-extrabold text-ink">Lojas Especializadas e Outros Marketplaces</h3>
            <dl class="mt-4 flex-1 space-y-2.5 text-sm">
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Preço médio</dt><dd class="font-extrabold text-ink">R$ 1.700,00 – R$ 1.799,00</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Parcelamento</dt><dd class="font-bold text-ink">Em até 10x ou 12x</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Disponibilidade</dt><dd class="font-bold text-ink">Variação por lote</dd></div>
              <div class="flex justify-between gap-4"><dt class="text-brand-muted">Proteção</dt><dd class="font-bold text-ink">Garantia legal do lojista</dd></div>
            </dl>
            <a href="https://meli.la/1RYdCBU" data-aff="ml" data-posicao="onde-comprar-sec" rel="sponsored noopener" target="_blank" class="mt-5 inline-flex h-12 items-center justify-center rounded-xl border border-slate-300 bg-white px-6 font-bold text-ink transition hover:border-orange-400">Consultar disponibilidade</a>
          </article>
        </div>
        <p class="mt-3 text-[11px] text-brand-dim">Preços verificados em 15/11/2026. A entrega é realizada por transportadora em caixas pesadas. Confira as condições de entrega no seu endereço antes de finalizar a compra.</p>
      </section>

      <!-- OUTROS MODELOS -->
      <section id="outros-modelos" class="mb-12 scroll-mt-28" aria-labelledby="outros-modelos-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="outros-modelos-titulo" class="font-display text-2xl font-black md:text-3xl">Outros modelos da categoria <span class="text-orange-600">para comparar</span></h2>
          <p class="mt-3 text-sm leading-relaxed text-brand-muted">Compare a WCT 45kg com outras opções de destaque do nosso guia para decidir qual atende melhor às suas metas de treino:</p>
          <div class="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-brand-gradient px-2 py-0.5 text-[10px] font-black text-ink">#1 Melhor no Geral</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Fitness 80kg (10010003)</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Vem com torre de 80 kg de placas, banco Scott acolchoado para bíceps e peso de 140 kg para hipertrofia contínua por anos.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 2.466,00</span>
                <a href="/estacao-de-musculacao-wct-fitness-80kg" class="text-xs font-bold text-orange-700 underline">Ler review completa →</a>
              </div>
            </article>
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-slate-200 px-2 py-0.5 text-[10px] font-bold text-slate-800">Carga Livre com Anilhas</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Supino com Anilhas Livres</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Para quem prefere treinar com barra livre e anilhas avulsas, suportando até 250 kg no suporte sem o limite da torre fechada.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 3.297,00</span>
                <a href="/melhores-estacoes-de-musculacao#wct-fitness-supino-voador-residencial" class="text-xs font-bold text-orange-700 underline">Ver no ranking →</a>
              </div>
            </article>
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-orange-100 px-2 py-0.5 text-[10px] font-bold text-orange-800">Linha Semiprofissional</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Multiestação 204kg</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Dupla torre de placas com 204 kg e múltiplos postos para treinar até 4 pessoas ao mesmo tempo. Ideal para condomínios e casas grandes.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 9.499,00</span>
                <a href="/melhores-estacoes-de-musculacao#wct-fitness-10010007-multiestacao-204kg" class="text-xs font-bold text-orange-700 underline">Ver no ranking →</a>
              </div>
            </article>
          </div>
          <p class="mt-5 text-sm leading-relaxed text-brand-muted">Para ver a comparação completa entre todos os aparelhos testados, acesse o <a href="/melhores-estacoes-de-musculacao" class="font-bold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ranking das melhores estações de musculação de 2026</a>.</p>
        </div>
      </section>

      <!-- ANÁLISE DETALHADA -->
      <section id="analise" class="mb-12 scroll-mt-28" aria-labelledby="analise-titulo">
        <article class="glass p-6 leading-relaxed md:p-10">
          <h2 id="analise-titulo" class="mb-4 font-display text-2xl font-black md:text-3xl">Análise detalhada da <span class="text-orange-600">Estação de Musculação WCT Fitness 45kg</span></h2>
          <p class="mb-5 text-brand-muted">Montar uma rotina de treinos consistente em casa exige um equipamento funcional, seguro e compatível com as dimensões da moradia. Analisamos a WCT Fitness 45kg (10010006) em seus principais pilares técnicos de engenharia, biomecânica e usabilidade no dia a dia residencial.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">1. A torre de 45 kg e a mecânica das polias</h3>
          <p class="mb-4 text-brand-muted">A estação de musculação de 45kg WCT Fitness vem acompanhada de uma torre de pesos fechada com placas guiadas somando 45 kg (45kg), selecionadas por pino rápido e tracionadas por cabo de aço de alta resistência com revestimento protetor. Esta musculação de 45kg da WCT fitness possui o melhor conjunto funcional para iniciantes e intermediários: o aparelho residencial permite mais de 25 variações de exercícios para desenvolver a aptidão física, postura e força muscular. Para quem já possui em casa uma bicicleta ergométrica ou bike de spinning, a estação complementa o condicionamento físico e cardiovascular com sobrecarga esquelética, dispensando a complexidade eletrônica ou manutenção de telas com painel LCD comuns em esteiras.</p>
          <p class="mb-4 text-brand-muted">Em termos cinesiológicos e de biomecânica, o aparelho exercita e tonifica os músculos de forma progressiva e segura. Na roldana inferior com puxador curto, trabalha com isolamento preciso o bíceps e o tríceps braquial, além de remadas e encolhimento para o trapézio, sendo uma estrutura indicada por treinadores até para rotinas leves de fisioterapia e reabilitação articular funcional.</p>
          <p class="mb-4 text-brand-muted">A maioria das estações residenciais emprega um sistema de polias móveis para dobrar o comprimento do curso do cabo de aço. Essa mecânica gera uma relação 2:1 no supino articulado e no peck deck: a carga nominal de 45 kg se traduz em uma resistência real sentida de aproximadamente 22,5 kg a 27 kg na empunhadura. Para o público-alvo deste aparelho — iniciantes, mulheres, idosos e pessoas com foco em resistência muscular, queima calórica e postura —, essa sobrecarga é perfeitamente dosada. Já para praticantes avançados em hipertrofia pesada, a torre de 45 kg atinge seu platô em 6 a 9 meses, ponto em que a WCT de 80 kg é a evolução natural.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">2. Estrutura compacta em metalon e peso suportado de 150 kg</h3>
          <p class="mb-4 text-brand-muted">O maior diferencial prático deste modelo é a sua compacidade: a base mede somente <strong class="text-ink">1,15 m de profundidade por 1,12 m de largura</strong>. Enquanto estações convencionais demandam quase dois metros de comprimento no piso, a WCT 45kg se encaixa com facilidade em quartos pequenos, varandas gourmet ou cantos de escritório.</p>
          <p class="mb-4 text-brand-muted">Apesar das dimensões contidas, a estrutura é construída com tubos de metalon reforçado e suporta usuários de até <strong class="text-ink">150 kg</strong>, conforme declarado na ficha técnica oficial do Mercado Livre. O peso total da máquina montada é de 89 kg, oferecendo ancoragem firme que impede tombamentos ou desvios durante a execução dos exercícios.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">3. Treino superior: supino vertical, peck deck e puxada alta</h3>
          <p class="mb-4 text-brand-muted">Mesmo sendo um modelo compacto de entrada, a WCT 45kg oferece os principais exercícios para o tronco e membros superiores:</p>
          <ul class="mb-4 space-y-2 text-sm text-brand-muted">
            <li class="flex gap-2"><span>•</span><span><strong>Supino articulado sentado:</strong> permite trabalhar a porção medial e inferior do peitoral maior com pegada neutra e pronada, sem o risco de deixar cair barras pesadas sobre o tórax.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Peck Deck (voador peitoral):</strong> braços acolchoados com espuma para realização de crucifixo guiado, isolando o peito com tensão contínua.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Pulley alto com barra de puxada:</strong> para desenvolvimento de latíssimo do dorso e grande dorsal, além de permitir tríceps no cabo com pegada reta ou invertida.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Polia baixa:</strong> atende remada sentada com apoio para os pés, rosca bíceps no cabo e elevação frontal para deltoides.</span></li>
          </ul>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">4. Módulo de pernas e membros inferiores</h3>
          <p class="mb-4 text-brand-muted">Na dianteira do assento, a estação integra um módulo extensor de pernas com rolos de espuma ajustável para isolamento do quadríceps e extensor de joelho. Usando a polia inferior acoplada à tornozeleira inclusa, o praticante pode realizar flexão de pernas unilateral em pé, além de exercícios de glúteo coice e adução/abdução de quadril. É uma configuração funcional para condicionamento de pernas, embora não substitua agachamentos pesados ou leg press.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">5. Ruído, vibração e convivência em condomínios</h3>
          <p class="mb-4 text-brand-muted">Por contar com polias de nylon com rolamentos blindados, o atrito dos cabos é suave e praticamente inaudível. A torre de pesos é envolta por uma tela de proteção que amortece correntes de ar e evita contato acidental. Para quem treina de manhã cedo ou à noite em prédios residenciais, recomendamos um tapete de EVA sob a base e controle consciente na descida das placas, evitando batidas metálicas secas.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">6. Montagem e cuidados de conservação</h3>
          <p class="mb-4 text-brand-muted">O produto é entregue desmontado em caixas protegidas. O tempo de montagem gira em torno de 3 horas com duas pessoas. Os cabos devem ser instalados seguindo o diagrama do manual para garantir que corram alinhados sem raspar na pintura. A manutenção é muito simples: basta aplicar silicone spray automotivo ou neutro nas duas barras guias da torre a cada 60 dias para manter o deslize suave das placas.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">7. WCT Fitness 45kg ou WCT Fitness 80kg: qual comprar?</h3>
          <p class="text-brand-muted">Se você tem orçamento restrito até R$ 1.600, mora em um cômodo pequeno e seu foco é saúde, queima de gordura e tonificação muscular geral, a <strong class="text-ink">WCT Fitness 45kg é a escolha perfeita</strong>. Já para quem dispõe de R$ 2.466,00, tem um pouco mais de espaço e deseja hipertrofia pesada e duradoura sem risco de estagnação de carga, a <a href="/estacao-de-musculacao-wct-fitness-80kg" class="font-bold text-orange-700 underline">WCT Fitness 80kg</a> é o melhor investimento global da categoria.</p>
        </article>
      </section>

      <!-- CONCLUSÃO COM CTA -->
      <section id="conclusao" class="mb-12 scroll-mt-28" aria-labelledby="conclusao-titulo">
        <div class="relative overflow-hidden rounded-[2rem] bg-ink-gradient p-6 text-white shadow-lift md:p-10">
          <div class="pointer-events-none absolute -right-20 -top-20 h-72 w-72 rounded-full bg-orange-500/30 blur-3xl" aria-hidden="true"></div>
          <div class="relative grid grid-cols-1 items-center gap-8 md:grid-cols-[1.3fr_0.7fr]">
            <div>
              <p class="text-xs font-extrabold uppercase tracking-[0.16em] text-amber-300">Conclusão Editorial</p>
              <h2 id="conclusao-titulo" class="mt-2 font-display text-2xl font-black md:text-3xl">Vale a pena comprar a Estação WCT Fitness 45kg?</h2>
              <p class="mt-4 leading-relaxed text-slate-300">Sim, vale muito a pena para o perfil correto. A Estação WCT Fitness 45kg (10010006) é a porta de entrada mais vantajosa para quem quer treinar em casa com comodidade, segurança e excelente custo-benefício. Por R$ 1.597,99 no Mercado Livre, ela entrega uma academia compacta completa que se paga em poucos meses de economia de mensalidades.</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-md">
              <p class="text-xs font-bold uppercase tracking-wide text-slate-300">Melhor oferta em 15/11/2026</p>
              <p class="mt-1 font-display text-3xl font-black">R$ 1.597,99</p>
              <p class="text-sm font-semibold text-emerald-300">Em até 10x sem juros</p>
              <a href="https://meli.la/1RYdCBU" data-aff="ml" data-posicao="conclusao" rel="sponsored noopener" target="_blank" class="btn-shine mt-4 inline-flex h-12 w-full items-center justify-center rounded-xl bg-brand-gradient px-5 font-extrabold text-ink shadow-cta-lg transition hover:scale-[1.02]">Ver no Mercado Livre</a>
              <p class="mt-2 text-center text-[10px] text-slate-400">Compra Garantida e devolução grátis em até 30 dias</p>
            </div>
          </div>
        </div>
      </section>

      <!-- FONTES E REFERÊNCIAS TÉCNICAS -->
      <section id="fontes" class="mb-12 scroll-mt-28" aria-labelledby="fontes-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="fontes-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Fontes e referências técnicas</h2>
          <p class="mt-2 text-sm text-brand-muted">Bases normativas e científicas internacionais utilizadas na análise técnica, área de segurança e biomecânica do equipamento:</p>
          <ul class="mt-4 space-y-2.5 text-sm text-brand-muted">
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Requisitos gerais de segurança em equipamentos estacionários:</strong> <a href="https://www.iso.org/standard/60455.html" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ISO 20957-1:2013</a> — diretrizes de integridade estrutural, estabilidade e proteção contra aprisionamento em polias para equipamentos residenciais classe H.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Aparelhos de treino de força com torre de pesos:</strong> <a href="https://www.iso.org/standard/76503.html" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ISO 20957-2:2020</a> — requisitos normativos para baterias de placas guiadas, integridade de cabos de aço e telas de proteção.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Diretrizes globais de atividade física e saúde:</strong> <a href="https://www.who.int/publications/i/item/9789240015128" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">Organização Mundial da Saúde (OMS)</a> — recomendação de exercícios de fortalecimento muscular para os principais grupos musculares ao menos duas vezes por semana.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Sobrecarga mecânica e adaptações musculares:</strong> American College of Sports Medicine (ACSM) — recomendações de volume e intensidade para ganhos de força e condicionamento em praticantes iniciantes.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Documentação do fabricante:</strong> Manual técnico de montagem, diagrama de passagem de cabos e especificações homologadas pela WCT Fitness para o modelo 10010006.</span></li>
          </ul>
        </div>
      </section>

      <!-- FAQ -->
      <section id="faq" class="mb-12 scroll-mt-28" aria-labelledby="faq-titulo">
        <h2 id="faq-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Perguntas frequentes sobre a <span class="text-orange-600">WCT Fitness 45kg</span></h2>
        <div class="space-y-3">
          <details class="glass p-5" data-faq open>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">A estação de musculação WCT Fitness 45kg é boa e vale a pena?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Sim, a estação WCT Fitness 45kg (modelo 10010006) é a melhor opção compacta de entrada do mercado brasileiro em 2026, com nota 9.2 na Minha Casa Fit. Por custar em média R$ 1.597,99, ela entrega um pacote pronto com torre de 45 kg de placas guiadas, suporta usuários de até 150 kg e ocupa apenas 1,15 m de profundidade. É ideal para iniciantes, mulheres, perda de peso e tonificação muscular geral em casas e apartamentos pequenos.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Qual o preço da estação de musculação WCT Fitness 45kg?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Em 15 de novembro de 2026, a estação de musculação WCT Fitness 45kg custava R$ 1.597,99 no Mercado Livre. O menor preço histórico registrado pelo nosso monitoramento foi de R$ 1.449,00 em outubro de 2026. É uma das estações completas mais baratas do Brasil, com opção de parcelamento sem juros.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Quanto espaço a estação WCT 45kg ocupa?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Montada, ela mede 1,15 m de comprimento (profundidade), 1,12 m de largura e 2,03 m de altura. Por ter apenas 1,15 m de comprimento na base, é significativamente mais curta que modelos tradicionais que passam de 1,40 m ou 2,00 m. Para uso confortável com abertura do peck deck e extensão de pernas, reserve um espaço livre de cerca de 2,20 m por 2,30 m no cômodo.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">A carga de 45 kg é suficiente para treinar em casa?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Para iniciantes, tonificação muscular, queima calórica e condicionamento físico geral, a torre de 45 kg é perfeitamente adequada. No entanto, devido à vantagem mecânica 2:1 das polias móveis, a resistência sentida no supino e na puxada de costas é de aproximadamente 22,5 kg a 27 kg. Homens adultos focados em hipertrofia avançada podem atingir o limite da carga em 6 a 9 meses, situação em que o modelo WCT de 80 kg é mais recomendável.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Qual o peso máximo de usuário suportado pela WCT 45kg?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Segundo a ficha técnica oficial do anúncio, a estação de musculação WCT Fitness 45kg suporta usuários de até 150 kg. Sua estrutura em metalon reforçado e base com sapatas plásticas proporcionam sustentação segura para treinos residenciais diários.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">A estação WCT 45kg vem com pesos incluídos e faz muito barulho?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Sim, a torre completa com 45 kg de placas já acompanha o produto de fábrica, além de cabos de aço reforçados e barras de tração. O deslizamento dos cabos pelas polias de nylon com rolamentos é suave e silencioso. Para apartamentos, basta utilizar um tapete de EVA sob a base e controlar a descida das placas sem soltar os pesos bruscamente.</p>
          </details>
        </div>
      </section>

      <!-- AUTOR -->
      <section class="mb-10" aria-label="Autor">
        <div class="glass flex flex-col items-start gap-4 p-6 sm:flex-row sm:items-center">
          <img src="assets/ui/autor.jpg" alt="Foto de Leonardo Puertas" width="64" height="64" class="h-16 w-16 shrink-0 rounded-2xl border border-slate-200 bg-white object-cover shadow-sm" loading="lazy">
          <div>
            <h2 class="mb-1 text-lg font-bold text-ink"><a href="/autor" class="hover:text-orange-700">Leonardo Puertas</a> <span class="text-xs font-normal text-brand-dim">· Fundador e Especialista Fitness</span></h2>
            <p class="text-sm text-brand-muted">Especialista em curadoria e análise de equipamentos fitness residenciais de alto ticket. Cruzo dados de fichas técnicas, manuais e relatos de compradores reais para guiar a montagem da sua academia em casa.</p>
          </div>
        </div>
      </section>

      <!-- RELACIONADOS:INICIO -->
      <section class="mb-10" aria-labelledby="relacionados-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="relacionados-titulo" class="mb-2 font-display text-xl font-extrabold md:text-2xl">Leia também</h2>
          <p class="mb-5 text-sm text-brand-dim">Conteúdos recomendados para montagem da sua academia em casa.</p>
          <ul class="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
            <li><a href="/estacao-de-musculacao-wct-fitness-80kg" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Review</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">WCT Fitness 80kg (10010003)</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/melhores-estacoes-de-musculacao" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ranking</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Ranking das melhores estações de musculação</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/melhores-esteiras-ergometricas" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ranking</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Ranking das melhores esteiras ergométricas</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
          </ul>
        </div>
      </section>
      <!-- RELACIONADOS:FIM -->
    </div>
  </main>

  <!-- BARRA FIXA DE CTA -->
  <div data-sticky-bar class="fixed bottom-0 left-0 z-50 w-full translate-y-[120%] border-t border-slate-200 bg-white/85 opacity-0 backdrop-blur-xl transition duration-300 sm:bottom-5 sm:left-1/2 sm:w-auto sm:min-w-[640px] sm:max-w-4xl sm:-translate-x-1/2 sm:rounded-2xl sm:border sm:shadow-2xl" aria-hidden="true">
    <div class="flex items-center gap-3 px-4 pb-[calc(0.75rem+env(safe-area-inset-bottom,0px))] pt-3 sm:gap-5 sm:py-3 sm:pl-3 sm:pr-3">
      <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010006-45kg/produto.webp" alt="WCT Fitness 45kg" width="48" height="48" loading="lazy" decoding="async" class="hidden h-12 w-12 shrink-0 rounded-xl border border-slate-200 bg-white object-contain sm:block">
      <div class="min-w-0 flex-1">
        <strong class="block truncate text-sm font-bold text-ink sm:text-base">WCT Fitness 45kg (10010006)</strong>
        <div class="mt-0.5 flex items-center gap-2 text-xs"><span class="font-black text-orange-700">★ 9,2</span><span class="text-slate-300" aria-hidden="true">|</span><span class="truncate font-extrabold text-ink">R$ 1.597,99</span></div>
      </div>
      <a href="https://meli.la/1RYdCBU" data-aff="ml" data-posicao="sticky" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex h-11 shrink-0 items-center justify-center whitespace-nowrap rounded-xl bg-brand-gradient px-5 text-sm font-extrabold text-ink shadow-cta transition hover:scale-105 sm:text-base">Ver oferta</a>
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
          <li><a href="/melhores-estacoes-de-musculacao" class="hover:text-orange-700 font-bold text-ink">Estações de musculação</a></li>
          <li><a href="/melhores-esteiras-ergometricas" class="hover:text-orange-700">Esteiras ergométricas</a></li>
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
      <p>Links de afiliados podem gerar comissão, sem custo extra para você. Como Associado do Mercado Livre e da Amazon, a Minha Casa Fit ganha com compras qualificadas.</p>
      <p>© <span id="y">2026</span> minhacasafit.com.br — Conteúdo editorial independente assinado por Leonardo Puertas. As informações não substituem orientação de um profissional de educação física ou de saúde.</p>
    </div>
  </footer>

  <script src="assets/js/site.js" defer></script>
  <script src="assets/js/review-tools.js" defer></script>
  <script src="assets/js/product-gallery-lightbox.js" defer></script>
</body>
</html>
"""

OUT_FILE.write_text(HTML_TEMPLATE, encoding="utf-8")
print(f"Sucesso! Review WCT 45kg gerada em {OUT_FILE} com {len(HTML_TEMPLATE)} caracteres.")
