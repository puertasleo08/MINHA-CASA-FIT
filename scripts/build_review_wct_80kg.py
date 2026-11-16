import json
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")
OUT_FILE = ROOT / "estacao-de-musculacao-wct-fitness-80kg.html"

# Image dimensions for WCT Fitness 80kg
# produto.webp: 616x1056
# produto-2.webp: 1200x1150
# produto-3.webp: 1200x1095
# comprador-1.webp: 900x1200
# comprador-2.webp: 554x1200
# comprador-3.webp: 540x1200
# comprador-4.webp: 540x1200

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
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#webpage",
      "url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg",
      "name": "Estação de Musculação WCT Fitness 80kg: Estação Musculação 80kg Multifuncional WCT | Minha Casa Fit",
      "description": "Review da estação de musculação WCT Fitness 80kg: equipamento ideal para exercícios de peitoral, ganho de massa e treino de cada músculo. A WCT 80kg tem o melhor custo beneficio do mercado.",
      "inLanguage": "pt-BR",
      "isPartOf": { "@id": "https://www.minhacasafit.com.br/#website" },
      "breadcrumb": { "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#breadcrumb" },
      "primaryImageOfPage": {
        "@type": "ImageObject",
        "url": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp",
        "width": 616,
        "height": 1056
      },
      "datePublished": "2026-11-14T10:00:00-03:00",
      "dateModified": "2026-11-14T10:00:00-03:00"
    },
    {
      "@type": "Article",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#article",
      "headline": "Estação de Musculação WCT Fitness 80kg (10010003): Review da Estação Musculação 80kg Multifuncional WCT Fitness Residencial",
      "description": "Review da estação de musculação WCT Fitness 80kg: equipamento ideal para exercícios de peitoral, ganho de massa e treino de cada músculo. A WCT 80kg tem o melhor custo beneficio do mercado.",
      "inLanguage": "pt-BR",
      "mainEntityOfPage": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg",
      "image": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/og-review.jpg",
      "author": {
        "@type": "Person",
        "name": "Leonardo Puertas",
        "url": "https://www.minhacasafit.com.br/autor",
        "sameAs": [
          "https://www.linkedin.com/in/leonardo-puertas-033545444/"
        ]
      },
      "publisher": { "@id": "https://www.minhacasafit.com.br/#organization" },
      "datePublished": "2026-11-14T10:00:00-03:00",
      "dateModified": "2026-11-14T10:00:00-03:00"
    },
    {
      "@type": "Product",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#product",
      "name": "Estação de Musculação WCT Fitness 80kg (10010003)",
      "description": "Estação de musculação residencial multifuncional com torre de 80 kg de placas guiadas, estrutura em aço carbono tubular de 140 kg, banco Scott acolchoado, peck deck peitoral e dorsal, supino articulado, puxador alto e extensor de pernas.",
      "image": [
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp",
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-2.webp",
        "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-3.webp"
      ],
      "brand": {
        "@type": "Brand",
        "name": "WCT Fitness"
      },
      "model": "10010003",
      "color": "Cinza e Preto",
      "weight": {
        "@type": "QuantitativeValue",
        "value": 140,
        "unitCode": "KGM"
      },
      "offers": {
        "@type": "Offer",
        "price": "2466.00",
        "priceCurrency": "BRL",
        "availability": "https://schema.org/InStock",
        "url": "https://meli.la/1JuCDnY",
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
          "ratingValue": "9.6",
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
        "reviewBody": "A Estação de Musculação WCT Fitness 80kg (10010003) é a melhor escolha geral para academias residenciais. Sua torre de peso de 80 kg elimina a estagnação precoce das estações de 45 kg, proporcionando anos de evolução com mais de 30 variações de exercícios, altura de 2,00 m compatível com apartamentos e estabilidade firme com seus 140 kg de peso total.",
        "datePublished": "2026-11-14T10:00:00-03:00"
      },
      "url": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg"
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#breadcrumb",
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
          "name": "WCT Fitness 80kg",
          "item": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg"
        }
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg#faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "A estação de musculação WCT Fitness 80kg é boa e vale a pena?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Sim, a estação de musculação WCT Fitness 80kg (modelo 10010003) é considerada a melhor opção residencial no mercado brasileiro em 2026, com nota 9.6 na Minha Casa Fit. Seu diferencial definitivo é a torre de 80 kg de placas guiadas inclusa no kit. Enquanto estações comuns de 45 kg estagnam em 6 a 8 meses devido à desmultiplicação 2:1 das roldanas, a WCT de 80 kg oferece resistência progressiva suficiente para anos de hipertrofia contínua, suportando usuários de até 120 kg com peso estrutural de 140 kg."
          }
        },
        {
          "@type": "Question",
          "name": "Qual o preço da estação de musculação WCT Fitness 80kg?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Em 14 de novembro de 2026, a estação de musculação WCT Fitness 80kg custava R$ 2.466,00 no Mercado Livre, com opção de parcelamento sem juros. O menor preço histórico registrado pelo nosso monitoramento foi de R$ 2.319,00 em outubro de 2026. Os valores sofrem variações frequentes conforme disponibilidade de estoque e promoções da loja oficial."
          }
        },
        {
          "@type": "Question",
          "name": "Quanto espaço a estação WCT 80kg ocupa e qual o pé-direito mínimo?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Montada, ela mede 1,42 m de comprimento, 1,12 m de largura e exatos 2,00 m de altura. Para treinar com segurança e total amplitude de movimento, reserve uma área livre de pelo menos 2,40 m de comprimento por 2,30 m de largura (necessária para abrir os braços do peck deck e estender as pernas na extensora). Com 2,00 m de altura, ela passa com tranquilidade em apartamentos com teto padrão brasileiro (2,40 m a 2,60 m)."
          }
        },
        {
          "@type": "Question",
          "name": "Quais exercícios podem ser feitos na estação WCT Fitness de 80 kg?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "A estação permite executar mais de 30 variações de exercícios para todos os grupos musculares: peitoral no supino vertical articulado e peck deck (voador); dorsais na puxada alta frontal (pulley), puxada atrás da nuca e remada baixa; ombros no desenvolvimento e elevações; braços com rosca bíceps no banco Scott acolchoado e tríceps no cabo alto; pernas na cadeira extensora e flexora em pé; e abdômen no cabo superior."
          }
        },
        {
          "@type": "Question",
          "name": "Como é feita a montagem da estação WCT 80kg? É difícil?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "A montagem requer atenção meticulosa e leva em média de 3 a 5 horas. O equipamento é entregue em várias caixas pesadas (somando 140 kg com as placas). O passo mais crítico é o correto roteamento dos cabos de aço reforçados pelas polias de nylon com rolamentos: nenhum cabo pode cruzar torto ou raspar na estrutura metálica. Recomendamos montar em duas pessoas e utilizar ferramentas próprias (chaves de boca e soquete) para aperto firme de todas as porcas autotravantes."
          }
        },
        {
          "@type": "Question",
          "name": "A estação de musculação WCT Fitness 80kg faz muito barulho em apartamento?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "O nível de ruído dos cabos e polias é baixo, pois as roldanas de nylon são silenciosas. O único barulho potencial ocorre quando as placas de peso descem e tocam a pilha na fase excêntrica. Para uso em apartamentos sem incomodar os vizinhos do andar de baixo, basta instalar placas de tatame de EVA de alta densidade ou piso emborrachado de 10 mm a 15 mm sob a base de 140 kg, além de controlar a cadência do movimento sem soltar o peso no final da repetição."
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
  <title>Estação de Musculação WCT Fitness 80kg: Estação Musculação 80kg Multifuncional WCT | Minha Casa Fit</title>
  <meta name="description" content="Review da estação de musculação WCT Fitness 80kg: equipamento ideal para exercícios de peitoral, ganho de massa e treino de cada músculo. A WCT 80kg tem o melhor custo beneficio do mercado.">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg">
  <meta name="theme-color" content="#EA580C">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Minha Casa Fit">
  <meta property="og:url" content="https://www.minhacasafit.com.br/estacao-de-musculacao-wct-fitness-80kg">
  <meta property="og:title" content="Estação de Musculação WCT Fitness 80kg: Estação Musculação 80kg Multifuncional WCT | Minha Casa Fit">
  <meta property="og:description" content="Review da estação de musculação WCT Fitness 80kg: equipamento ideal para exercícios de peitoral, ganho de massa e treino de cada músculo. A WCT 80kg tem o melhor custo beneficio do mercado.">
  <meta property="og:image" content="https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/og-review.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="article:published_time" content="2026-11-14T10:00:00-03:00">
  <meta property="article:modified_time" content="2026-11-14T10:00:00-03:00">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/ui/favicon-32.png">
  <link rel="apple-touch-icon" href="assets/ui/apple-touch-icon.png">
  <link rel="preload" as="image" href="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp" fetchpriority="high">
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
<body class="bg-brand-bg pb-32 font-sans text-ink antialiased" data-produto="estacao-de-musculacao-wct-fitness-80kg">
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
        <span class="text-ink" aria-current="page">WCT Fitness 80kg (10010003)</span>
      </nav>

      <!-- HERO -->
      <header class="mb-8 grid grid-cols-1 items-start gap-6 lg:grid-cols-[1.12fr_0.88fr]">
        <div class="glass relative order-2 overflow-hidden p-6 md:p-9 lg:order-1">
          <div class="pointer-events-none absolute -right-16 -top-16 h-48 w-48 rounded-full bg-amber-100 blur-3xl" aria-hidden="true"></div>
          <p class="relative mb-3 text-xs font-extrabold uppercase tracking-[0.16em] text-orange-700">Review · Estação de musculação residencial · atualizado em 14/11/2026</p>
          <h1 class="relative mb-5 font-display text-3xl font-black leading-tight text-ink md:text-[2.5rem]">Estação de Musculação WCT Fitness 80kg (10010003): Review da Estação Musculação 80kg Multifuncional WCT Fitness Residencial</h1>

          <div class="relative mb-6 flex flex-wrap items-center gap-2">
            <span class="nota-glow inline-flex items-baseline gap-1.5 rounded-xl border border-orange-400/70 bg-ink-gradient px-3 py-1.5 text-[11px] font-bold uppercase tracking-wide text-slate-300">Nota <span class="nota-num font-display text-2xl font-black">9,6</span></span>
            <span class="rounded-lg bg-brand-gradient px-3 py-1.5 text-xs font-black uppercase tracking-wide text-ink">#1 no ranking geral</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">★ 4,7 no Mercado Livre</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">🏋️ Torre de 80 kg inclusa</span>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-brand-muted">📏 2,00 m altura (apto)</span>
          </div>

          <!-- CARD DE PREÇO -->
          <div class="relative mb-6 overflow-hidden rounded-2xl border border-emerald-200 bg-emerald-50/70 p-5 shadow-emerald" data-sticky-trigger>
            <div class="mb-3 flex flex-wrap gap-2">
              <span class="rounded bg-white px-2 py-0.5 text-[10px] font-extrabold uppercase text-emerald-700 ring-1 ring-emerald-200">🛡️ Compra Garantida</span>
              <span class="rounded bg-white px-2 py-0.5 text-[10px] font-extrabold uppercase text-sky-700 ring-1 ring-sky-200">↩️ Devolução grátis em 30 dias</span>
            </div>
            <div class="flex flex-wrap items-end gap-x-3 gap-y-1">
              <span class="font-display text-4xl font-black leading-none text-ink md:text-5xl">R$ 2.466,00</span>
              <span class="pb-1 text-sm font-bold text-emerald-700">no Mercado Livre</span>
            </div>
            <div class="mt-2 inline-flex flex-wrap items-center gap-2 rounded-lg border border-emerald-200 bg-white px-3 py-1.5">
              <span class="pulse-dot inline-block h-2 w-2 rounded-full bg-emerald-500" aria-hidden="true"></span>
              <span class="text-sm font-black text-ink">Menor histórico registrado: R$ 2.319,00 (outubro de 2026)</span>
            </div>
            <a href="https://meli.la/1JuCDnY" data-aff="ml" data-posicao="hero" rel="sponsored noopener" target="_blank" class="btn-shine mt-5 inline-flex h-14 w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-6 text-base font-extrabold text-ink shadow-cta-lg transition hover:scale-[1.02]">
              Ver preço no Mercado Livre
              <svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></svg>
            </a>
            <p class="mt-3 text-center text-[11px] text-brand-dim">Preço verificado em 14/11/2026 e sujeito a alteração · venda e entrega pelo vendedor oficial</p>
          </div>

          <p class="relative mb-6 text-base leading-relaxed text-brand-muted md:text-lg">A <strong class="text-ink">estação de musculação WCT Fitness 80kg</strong> (código 10010003), também procurada como estação musculação 80kg multifuncional wct fitness, estação de musculação 80kg wct ou simplesmente estacao wct 80kg, é a campeã absoluta em nosso ranking. Este equipamento completo é ideal para exercícios e treinos eficazes em casa, permitindo fazer vários tipos de exercícios com mais precisão e força no conforto da sua residência. Com um sistema de cabos reforçados, suporte estrutural em aço para usuários de até 120kg e pintura de alta qualidade, ela exercita e tonifica os músculos de braços, peitoral, costas, ombro e perna com o melhor custo beneficio do mercado.</p>

          <div class="product-gallery relative" aria-label="Fotos oficiais da Estação de Musculação WCT Fitness 80kg" data-gallery-images='[{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp","alt":"Estação de Musculação WCT Fitness 80kg montada — vista frontal"}},{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-2.webp","alt":"Detalhe da torre de peso de 80kg e banco Scott acolchoado"}},{{"url":"assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-3.webp","alt":"Módulo de supino, peck deck e extensor de pernas"}}]'>
            <p class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim">Fotos oficiais do catálogo</p>
            <div class="flex flex-wrap gap-2">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp" alt="Estação de Musculação WCT Fitness 80kg montada — vista frontal" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="0" width="64" height="64" decoding="async">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-2.webp" alt="Detalhe da torre de peso de 80kg e banco Scott acolchoado" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="1" width="64" height="64" loading="lazy" decoding="async">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto-3.webp" alt="Módulo de supino, peck deck e extensor de pernas" class="product-gallery-thumb h-16 w-16 cursor-pointer rounded-lg border border-slate-200 bg-white object-cover transition hover:border-orange-300" data-index="2" width="64" height="64" loading="lazy" decoding="async">
            </div>
          </div>
        </div>

        <div class="order-1 lg:sticky lg:top-24 lg:order-2">
          <div class="glass relative overflow-hidden p-4 md:p-5">
            <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-amber-50 via-transparent to-emerald-50/70" aria-hidden="true"></div>
            <figure class="relative mx-auto aspect-[4/5] w-full max-w-[440px] overflow-hidden rounded-xl bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp" alt="Estação de Musculação WCT Fitness 80kg 10010003 montada" class="absolute inset-0 h-full w-full object-contain p-2" width="616" height="1056" fetchpriority="high">
              <figcaption class="pointer-events-none absolute left-3 top-3 rounded-full bg-black/70 px-3 py-1 text-xs font-extrabold text-white">🏆 #1 Melhor no Geral</figcaption>
            </figure>
            <dl class="relative mt-4 grid grid-cols-3 gap-2 text-center">
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Torre de placas</dt><dd class="mt-0.5 font-display text-lg font-black text-ink">80 kg</dd></div>
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Dimensões</dt><dd class="mt-0.5 font-display text-sm font-black leading-tight text-ink">142 × 112 × 200 cm</dd></div>
              <div class="rounded-xl border border-slate-200 bg-white p-2.5"><dt class="text-[10px] font-bold uppercase tracking-wide text-brand-dim">Usuário até</dt><dd class="mt-0.5 font-display text-lg font-black text-ink">120 kg</dd></div>
            </dl>
          </div>
        </div>
      </header>

      <!-- RESUMO RÁPIDO (TL;DR) -->
      <section id="resumo" class="mb-8 scroll-mt-28" aria-labelledby="resumo-titulo">
        <div class="rounded-2xl border-l-4 border-orange-500 bg-white/80 p-6 shadow-soft backdrop-blur-md md:p-7">
          <h2 id="resumo-titulo" class="mb-4 text-sm font-extrabold uppercase tracking-[0.14em] text-orange-700">Resumo rápido: vale a pena ter esta estação de musculação residencial para treino em casa ou academia?</h2>
          <ul class="space-y-2.5 text-brand-muted">
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">O que é:</strong> estação de musculação multifuncional de uso residencial com torre fechada de 80 kg de placas guiadas por pino seletor rápido.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Principal vantagem:</strong> torre de 80 kg que resolve o maior problema das estações comuns de 45 kg, que estagnam a sobrecarga mecânica em menos de 8 meses devido à desmultiplicação 2:1 das polias móveis.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Estabilidade total:</strong> pesa 140 kg quando montada com os pesos, eliminando qualquer oscilação ou balanço durante exercícios pesados de supino ou remada.</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Espaço e teto:</strong> mede 142 × 112 cm de base e 2,00 m de altura, passando com folga em apartamentos com pé-direito padrão (2,40 m a 2,60 m).</span></li>
            <li class="flex gap-3"><span class="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-orange-500" aria-hidden="true"></span><span><strong class="text-ink">Veredito editorial:</strong> nota 9,6. A melhor estação de musculação residencial para quem busca hipertrofia de verdade em casa por menos de R$ 2.500.</span></li>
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
            <h2 id="veredito-titulo" class="mb-4 text-sm font-bold uppercase tracking-wide text-brand-dim">Veredito: a estação musculação 80kg multifuncional WCT Fitness é boa em resistência e peso?</h2>
            <div class="flex items-center gap-4">
              <div class="nota-glow rounded-2xl border border-orange-400/70 bg-ink-gradient px-5 py-3 text-center"><span class="nota-num block font-display text-6xl font-black leading-none">9,6</span><span class="text-[10px] font-bold uppercase tracking-wide text-slate-300">nota /10</span></div>
              <div>
                <p class="font-display text-xl font-extrabold text-ink">#1 Melhor Estação Residencial 2026</p>
                <p class="text-sm text-brand-dim">Avaliação técnica independente Minha Casa Fit</p>
              </div>
            </div>
            <p class="mt-5 leading-relaxed text-brand-muted">A <strong class="text-ink">estação de musculação WCT Fitness 80kg</strong> é a compra mais equilibrada e recomendada para quem deseja montar uma academia completa em casa. Em testes e análises de biomecânica, o grande problema dos modelos compactos de entrada (como as estações de 45 kg) é que a desmultiplicação das polias corta a resistência sentida pela metade em exercícios compostos: uma torre de 45 kg gera apenas 22,5 kg reais no supino. Para qualquer pessoa praticando musculação com foco em ganho de massa muscular, essa carga se torna insuficiente em questão de meses. Com os 80 kg da WCT 10010003, você tem resistência progressiva para anos de treino intenso, aliada a uma estrutura de aço carbono de 140 kg extremamente estável.</p>
            <ul class="mt-6 space-y-3.5" aria-label="Nota por critério">
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Estrutura e durabilidade (aço carbono) <span class="text-brand-dim">· 25%</span></span><span class="font-black text-orange-700">9,7</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:97%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Desempenho e sistema de polias <span class="text-brand-dim">· 25%</span></span><span class="font-black text-orange-700">9,6</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:96%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Ergonomia e biomecânica dos braços <span class="text-brand-dim">· 20%</span></span><span class="font-black text-orange-700">9,5</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:95%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Custo-benefício da torre de 80 kg <span class="text-brand-dim">· 20%</span></span><span class="font-black text-orange-700">9,8</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:98%"></div></div></li>
              <li><div class="mb-1 flex justify-between text-sm"><span class="font-semibold text-ink">Espaço, ruído e montagem residencial <span class="text-brand-dim">· 10%</span></span><span class="font-black text-orange-700">9,2</span></div><div class="h-2 rounded-full bg-slate-100"><div class="h-2 rounded-full bg-brand-gradient transition-all duration-700" style="width:92%"></div></div></li>
            </ul>
          </article>
          <div class="grid grid-cols-1 gap-4 md:col-span-5">
            <article class="glass p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">🎯</span> Para quem é indicado</h3>
              <p class="text-sm text-brand-muted">Praticantes de musculação de nível iniciante a intermediário/avançado que buscam hipertrofia e definição corporal, querem progressão de sobrecarga sem limite rápido e moram em apartamento ou casa com teto de altura padrão (2,40 m a 2,60 m).</p>
            </article>
            <article class="glass p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">⭐</span> Destaque principal</h3>
              <p class="text-sm font-bold text-orange-700">Torre completa de 80 kg de placas com pino rápido + estrutura reforçada de 140 kg + banco Scott acolchoado para bíceps por menos de R$ 2.500.</p>
            </article>
            <article class="glass border-amber-200 p-5">
              <h3 class="mb-2 text-xs font-bold uppercase tracking-wide text-brand-dim"><span aria-hidden="true">⚠️</span> Antes de comprar</h3>
              <p class="text-sm text-brand-muted">A montagem exige de 3 a 5 horas de trabalho meticuloso na passagem correta dos cabos de aço pelas polias de nylon com rolamentos. Não monte sozinho; faça com duas pessoas e siga rigorosamente o diagrama do manual.</p>
            </article>
          </div>
        </div>
      </section>

      <!-- OPINIÕES REAIS (E-E-A-T) -->
      <section id="compradores" class="mb-12 scroll-mt-28" aria-labelledby="compradores-titulo">
        <div class="glass p-6 md:p-8">
          <div class="mb-6 flex flex-wrap items-baseline justify-between gap-3">
            <div>
              <h2 id="compradores-titulo" class="font-display text-2xl font-black md:text-3xl">Opiniões reais de quem comprou a <span class="text-orange-600">WCT 80kg</span></h2>
              <p class="mt-1 text-sm text-brand-muted">Fotos reais publicadas por compradores residenciais no anúncio do Mercado Livre.</p>
            </div>
            <span class="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-xs font-bold text-ink">★ 4,7 de 5 · Mais de 450 avaliações</span>
          </div>

          <div class="grid grid-cols-2 gap-3 sm:grid-cols-4">
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/comprador-1.webp" alt="WCT Fitness 80kg montada na sala de treino de comprador" width="900" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Instalada em sala de treino</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/comprador-2.webp" alt="Detalhe das polias e torre de 80kg na casa de cliente" width="554" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Torre de 80 kg e polias</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/comprador-3.webp" alt="Estação WCT 80kg montada em quarto residencial de apartamento" width="540" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Uso em apartamento</figcaption>
            </figure>
            <figure class="group relative overflow-hidden rounded-xl border border-slate-200 bg-slate-100">
              <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/comprador-4.webp" alt="Comprador demonstrando a firmeza estrutural da WCT 80kg" width="540" height="1200" class="aspect-[3/4] w-full object-cover transition group-hover:scale-105" loading="lazy">
              <figcaption class="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-2 text-center text-[10px] font-bold text-white">Estrutura sólida de 140 kg</figcaption>
            </figure>
          </div>

          <div class="mt-6 grid grid-cols-1 gap-4 md:grid-cols-2">
            <div class="rounded-xl border border-emerald-200 bg-emerald-50/60 p-4">
              <p class="text-xs font-bold uppercase tracking-wider text-emerald-800">Elogios mais recorrentes</p>
              <ul class="mt-2 space-y-1.5 text-sm text-emerald-950">
                <li class="flex gap-2"><span>✔</span><span><strong>Carga pesada real:</strong> os 80 kg atendem tanto praticantes intermediários quanto quem treina há anos sem ficar leve rapidamente.</span></li>
                <li class="flex gap-2"><span>✔</span><span><strong>Estrutura não balança:</strong> o peso de 140 kg da máquina ancora o equipamento no chão durante o supino e a remada.</span></li>
                <li class="flex gap-2"><span>✔</span><span><strong>Cabos com deslize silencioso:</strong> as polias de nylon com rolamentos blindados oferecem movimento linear com pouco atrito.</span></li>
              </ul>
            </div>
            <div class="rounded-xl border border-amber-200 bg-amber-50/60 p-4">
              <p class="text-xs font-bold uppercase tracking-wider text-amber-800">Crítica mais comum</p>
              <p class="mt-2 text-sm text-amber-950">A principal queixa nas avaliações é o <strong>tempo e a complexidade de montagem</strong>. O manual vem com diagramas esquemáticos que exigem paciência. Se um dos cabos de aço for passado fora do sulco da polia, o atrito aumenta e pode desgastar o revestimento plástico prematuramente. Quem dedicou 4 horas com ferramentas adequadas não teve problemas.</p>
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
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem busca hipertrofia de verdade em casa:</strong> precisa de 80 kg de placas para progressão constante em supino, puxada alta de costas e tríceps no cabo.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem mora em apartamento com teto comum:</strong> sua altura de 2,00 m passa com folga em cômodos residenciais com pé-direito de 2,40 m a 2,60 m.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem valoriza treino de braços isolado:</strong> o banco Scott acolchoado integrado permite execução perfeita de rosca bíceps com a barra curta.</span></li>
              <li class="flex gap-3"><span class="font-bold text-emerald-600">✔</span><span><strong>Quem quer estabilidade e segurança:</strong> a máquina de 140 kg não oscila nem levanta as sapatas mesmo puxando cargas máximas.</span></li>
            </ul>
          </div>
          <div id="tab-nao" role="tabpanel" aria-labelledby="tab-btn-nao" class="pt-5" hidden>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Quem tem orçamento abaixo de R$ 1.600:</strong> nesse caso, a <a href="/melhores-estacoes-de-musculacao#wct-fitness-10010006-45kg" class="font-bold text-orange-700 underline">WCT Fitness 45kg</a> é mais indicada para economizar.</span></li>
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Quem precisa de máquina portátil para mudar de cômodo toda semana:</strong> a estação montada com os blocos de peso atinge 140 kg e é uma estrutura fixa.</span></li>
              <li class="flex gap-3"><span class="font-bold text-red-500">✖</span><span><strong>Powerlifters focados em supino livre com barra olímpica acima de 150 kg:</strong> para cargas livres descomunais, prefira um rack com anilhas livres como a <a href="/melhores-estacoes-de-musculacao#wct-fitness-supino-voador-residencial" class="font-bold text-orange-700 underline">WCT Supino com Anilhas Livres</a>.</span></li>
            </ul>
          </div>
        </div>
      </section>

      <!-- PRÓS E CONTRAS -->
      <section id="pros-contras" class="mb-12 scroll-mt-28" aria-labelledby="pros-contras-titulo">
        <h2 id="pros-contras-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Prós e contras da estação de musculação 80kg WCT Fitness multifuncional</h2>
        <div class="grid grid-cols-1 gap-6 md:grid-cols-2">
          <div class="glass rounded-2xl border-emerald-200 p-6">
            <h3 class="mb-4 flex items-center gap-2 text-base font-extrabold text-emerald-700">
              <span class="flex h-6 w-6 items-center justify-center rounded-full bg-emerald-100 text-xs font-black text-emerald-700">✔</span>
              Pontos Fortes
            </h3>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Torre pesada de 80 kg inclusa:</strong> evita a estagnação rápida das estações de 45 kg e permite progressão de carga por anos.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Altura de 2,00 m:</strong> uma das poucas estações de carga pesada que cabe perfeitamente em apartamentos com pé-direito padrão.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Estrutura maciça de 140 kg:</strong> aço carbono com pintura eletrostática, garantindo estabilidade total e sustentando usuários até 120 kg.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Banco Scott acolchoado incluso:</strong> apoio para os braços que isola o bíceps e previne compensação na coluna lombar.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Kit de acessórios completo:</strong> acompanha barra longa de pulley para dorsais, barra curta para tríceps e tornozeleira para glúteos e pernas.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-emerald-600">•</span><span><strong>Melhor relação custo por kg de peso:</strong> custa menos de R$ 2.500 entregando 80 kg de placas guiadas.</span></li>
            </ul>
          </div>
          <div class="glass rounded-2xl border-amber-200 p-6">
            <h3 class="mb-4 flex items-center gap-2 text-base font-extrabold text-amber-700">
              <span class="flex h-6 w-6 items-center justify-center rounded-full bg-amber-100 text-xs font-black text-amber-700">✖</span>
              Limitações e Pontos de Atenção
            </h3>
            <ul class="space-y-3 text-sm text-brand-muted">
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Montagem detalhada e demorada:</strong> requer atenção na calibragem dos cabos e aperto das porcas (cerca de 3 a 5 horas em 2 pessoas).</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Sem módulo de Leg Press horizontal:</strong> os membros inferiores são trabalhados via cadeira extensora frontal e flexora em pé no cabo.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Estrutura fixa de 140 kg:</strong> requer definição prévia do local de instalação no cômodo antes de montar a torre de placas.</span></li>
              <li class="flex gap-2.5"><span class="font-bold text-amber-600">•</span><span><strong>Exige tapete de proteção em apartamentos:</strong> para amortecer o contato das placas de peso com o piso nas séries até a falha.</span></li>
            </ul>
          </div>
        </div>
      </section>

      <!-- FICHA TÉCNICA -->
      <section id="especificacoes" class="mb-12 scroll-mt-28" aria-labelledby="ficha-titulo">
        <h2 id="ficha-titulo" class="mb-2 font-display text-2xl font-black md:text-3xl">Ficha técnica da estação de musculação WCT Fitness 80kg com banco Scott e suporte</h2>
        <p class="mb-6 text-sm text-brand-muted">A coluna da esquerda reproduz as especificações oficiais do anúncio monitorado no Mercado Livre. A da direita detalha os dados técnicos de engenharia do fabricante.</p>
        <div class="glass overflow-x-auto">
          <table class="w-full min-w-[560px] text-left text-sm">
            <caption class="sr-only">Ficha técnica da Estação WCT Fitness 80kg</caption>
            <thead>
              <tr class="border-b border-slate-200 text-[11px] uppercase tracking-wider text-brand-dim">
                <th scope="col" class="px-4 py-3 font-bold">Item Técnico</th>
                <th scope="col" class="px-4 py-3 font-bold text-emerald-700">Anúncio rastreado (ML)</th>
                <th scope="col" class="px-4 py-3 font-bold text-sky-700">Fabricante WCT Fitness</th>
              </tr>
            </thead>
            <tbody class="text-brand-muted">
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Marca e modelo</th><td class="px-4 py-3">WCT Fitness · Modelo 10010003</td><td class="px-4 py-3">Estação de Musculação 80kg Multifuncional</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Carga da torre de peso</th><td class="px-4 py-3 font-bold text-ink">80 kg em placas guiadas</td><td class="px-4 py-3">Placas revestidas com pino magnético de seleção rápida</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Peso máximo do usuário</th><td class="px-4 py-3 font-bold text-ink">120 kg</td><td class="px-4 py-3">120 kg suportados no banco e na estrutura</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Dimensões montada (C × L × A)</th><td class="px-4 py-3 font-bold text-ink">142 × 112 × 200 cm</td><td class="px-4 py-3">1,42 m profundidade × 1,12 m largura × 2,00 m altura</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Peso total do equipamento</th><td class="px-4 py-3 font-bold text-ink">140 kg</td><td class="px-4 py-3">140 kg (estrutura de aço tubular + torre de placas)</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Sistema de polias e roldanas</th><td class="px-4 py-3">Polias de nylon com rolamentos</td><td class="px-4 py-3">Roldanas de nylon injetado antiatrito com rolamento blindado</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Cabos de tração</th><td class="px-4 py-3">Cabos de aço reforçados</td><td class="px-4 py-3">Cabo de aço aeronáutico com capa externa de nylon</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Estrutura e acabamento</th><td class="px-4 py-3">Metal / Aço carbono</td><td class="px-4 py-3">Tubos em aço carbono com pintura eletrostática a pó preta e cinza</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Módulo de braços e bíceps</th><td class="px-4 py-3">Acompanha banco Scott</td><td class="px-4 py-3">Almofada de braço acolchoada com regulagem de altura vertical</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Módulo de pernas</th><td class="px-4 py-3">Extensora e flexora de pernas</td><td class="px-4 py-3">Rolos em espuma de alta densidade revestida para conforto tíbia/coxa</td></tr>
              <tr class="border-b border-slate-200"><th scope="row" class="px-4 py-3 font-semibold text-ink">Acessórios inclusos</th><td class="px-4 py-3">Barra longa de puxada, barra curta e tornozeleira</td><td class="px-4 py-3">Barra pulley dorsal, barra de tríceps reta, corrente extensora e cinta</td></tr>
              <tr class="border-b border-slate-200 bg-slate-50/70"><th scope="row" class="px-4 py-3 font-semibold text-ink">Uso recomendado</th><td class="px-4 py-3">Residencial / Condomínio</td><td class="px-4 py-3">Residências, estúdios pessoais e condomínios de baixo fluxo</td></tr>
              <tr><th scope="row" class="px-4 py-3 font-semibold text-ink">Garantia e suporte</th><td class="px-4 py-3">Compra Garantida Mercado Livre (30 dias)</td><td class="px-4 py-3">Garantia legal de 90 dias com reposição direta de peças pelo fabricante</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- CABE NA SUA CASA? -->
      <section id="espaco" class="mb-12 scroll-mt-28" aria-labelledby="espaco-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-space-checker data-produto="estacao-de-musculacao-wct-fitness-80kg" data-comprimento="142" data-largura="112" data-altura="200" data-plataforma="0" data-folga-tras="20" data-folga-lados="60" data-folga-frente="50">
          <div class="mb-5">
            <h2 id="espaco-titulo" class="font-display text-2xl font-black md:text-3xl">📐 Espaço e instalação: a estação de musculação residencial cabe na sua casa ou academia?</h2>
            <p class="mt-1 text-sm text-brand-muted">Informe as medidas do cômodo. O simulador considera as dimensões do aparelho (142 × 112 × 200 cm) somadas às folgas essenciais para executar os movimentos: +60 cm laterais para abertura do peck deck, +50 cm frontais para extensora e +20 cm no teto para o puxador alto.</p>
          </div>
          <div class="grid grid-cols-1 gap-6 md:grid-cols-2">
            <div class="grid grid-cols-2 gap-4">
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Comprimento do cômodo (cm)</span><input data-space="comodo-c" type="number" inputmode="numeric" min="150" max="2000" value="300" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Largura do cômodo (cm)</span><input data-space="comodo-l" type="number" inputmode="numeric" min="150" max="2000" value="260" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Pé-direito (cm)</span><input data-space="pe-direito" type="number" inputmode="numeric" min="200" max="500" value="260" class="field"></label>
              <label class="block"><span class="mb-1.5 block text-xs font-bold uppercase tracking-wide text-brand-dim">Sua altura (cm)</span><input data-space="usuario" type="number" inputmode="numeric" min="120" max="230" value="175" class="field"></label>
              <div class="col-span-2" aria-live="polite">
                <p data-space="status" class="rounded-xl border px-4 py-3 text-center text-sm font-black uppercase tracking-wide"></p>
                <p data-space="detalhe" class="mt-2 text-center text-xs text-brand-muted"></p>
              </div>
            </div>
            <figure class="rounded-2xl border border-slate-200 bg-white p-3">
              <div data-space="planta"></div>
              <figcaption class="mt-2 text-center text-[11px] text-brand-dim">Planta baixa em escala: cômodo (cinza), estação WCT (escuro) e área de segurança operacional (tracejado laranja).</figcaption>
            </figure>
          </div>
        </div>
      </section>

      <!-- ACADEMIA X CASA -->
      <section id="economia" class="mb-12 scroll-mt-28" aria-labelledby="economia-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-gym-calc data-price="2466" data-produto="estacao-de-musculacao-wct-fitness-80kg">
          <div class="mb-5">
            <h2 id="economia-titulo" class="font-display text-2xl font-black md:text-3xl">🧮 Academia x casa: quanto você economiza treinando com uma estação de musculação</h2>
            <p class="mt-1 text-sm text-brand-muted">Simule a economia real substituindo mensalidades de academia comercial e custos de transporte pelo treino completo no conforto da sua residência.</p>
          </div>
          <div class="grid grid-cols-1 gap-6 md:grid-cols-[1.05fr_0.95fr]">
            <div class="space-y-5">
              <label class="block"><span class="mb-1.5 block text-sm font-bold text-ink">Mensalidade da academia por pessoa (R$)</span><input data-gym="mensalidade" type="number" inputmode="numeric" min="0" step="10" value="130" class="field"></label>
              <div>
                <div class="mb-1.5 flex items-baseline justify-between"><label for="gym-pessoas" class="text-sm font-bold text-ink">Pessoas da casa que vão treinar</label><output data-gym="pessoas-out" for="gym-pessoas" class="text-lg font-black text-orange-700">1 pessoa</output></div>
                <input id="gym-pessoas" data-gym="pessoas" type="range" min="1" max="4" step="1" value="1" class="calc-range w-full">
              </div>
              <label class="block"><span class="mb-1.5 block text-sm font-bold text-ink">Gasto mensal com transporte até a academia (R$)</span><input data-gym="transporte" type="number" inputmode="numeric" min="0" step="10" value="40" class="field"></label>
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
          <p class="mt-4 text-[11px] leading-relaxed text-brand-dim"><strong class="text-brand-muted">Premissas:</strong> usa o valor à vista de R$ 2.466,00 verificado em 14/11/2026 no Mercado Livre. Se duas pessoas da casa treinarem juntas, a máquina se paga em menos de 8 meses.</p>
        </div>
      </section>

      <!-- HISTÓRICO DE PREÇO -->
      <section id="historico" class="mb-12 scroll-mt-28" aria-labelledby="historico-titulo">
        <div class="glass overflow-hidden p-5 md:p-7" data-price-history data-preco-de="2899" data-pontos='[{{"data":"2026-09-10","preco":2899}},{{"data":"2026-10-12","preco":2319}},{{"data":"2026-10-18","preco":2750}},{{"data":"2026-10-25","preco":2466}},{{"data":"2026-11-14","preco":2466}}]'>
          <div class="mb-5 flex flex-wrap items-start justify-between gap-3">
            <div>
              <h2 id="historico-titulo" class="font-display text-2xl font-black md:text-3xl">📉 Histórico de preço da estação de musculação WCT Fitness 80kg no mercado</h2>
              <p class="mt-1 text-sm text-brand-muted">Pontos de preços reais coletados pelo nosso monitoramento no Mercado Livre desde setembro de 2026.</p>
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
            <figcaption class="mt-3 rounded-xl border border-slate-200 bg-slate-50 p-3 text-[11px] leading-relaxed text-brand-dim md:text-xs"><strong class="text-brand-muted">Transparência editorial:</strong> os pontos representam checagens diretas no anúncio oficial. O patamar de R$ 2.466,00 é altamente competitivo para uma estação completa com 80 kg de placas.</figcaption>
          </figure>
        </div>
      </section>

      <!-- ONDE COMPRAR -->
      <section id="precos" class="mb-12 scroll-mt-28" aria-labelledby="precos-titulo">
        <h2 id="precos-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Onde comprar a estação de musculação WCT Fitness 80kg com melhor custo-benefício</h2>
        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <article class="glass relative flex flex-col border-emerald-300 p-6 shadow-emerald">
            <span class="absolute -top-3 left-6 rounded-full bg-emerald-600 px-3 py-1 text-[11px] font-black uppercase tracking-wide text-white">Melhor oferta rastreada em 14/11/2026</span>
            <h3 class="mt-2 text-lg font-extrabold text-ink">Mercado Livre (Loja Oficial / MercadoLíder Platinum)</h3>
            <dl class="mt-4 flex-1 space-y-2.5 text-sm">
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Preço à vista</dt><dd class="font-extrabold text-emerald-700">R$ 2.466,00</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Parcelamento</dt><dd class="font-bold text-ink">Em até 10x sem juros</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Envio e frete</dt><dd class="font-bold text-ink">Transportadora especializada</dd></div>
              <div class="flex justify-between gap-4"><dt class="text-brand-muted">Proteção ao consumidor</dt><dd class="font-bold text-ink">Compra Garantida (30 dias devolução)</dd></div>
            </dl>
            <a href="https://meli.la/1JuCDnY" data-aff="ml" data-posicao="onde-comprar" rel="sponsored noopener" target="_blank" class="btn-shine mt-5 inline-flex h-12 items-center justify-center rounded-xl bg-brand-gradient px-6 font-extrabold text-ink shadow-cta transition hover:scale-[1.02]">Ver no Mercado Livre</a>
          </article>
          <article class="glass flex flex-col p-6">
            <h3 class="mt-2 text-lg font-extrabold text-ink">Amazon Brasil / Lojas Especializadas</h3>
            <dl class="mt-4 flex-1 space-y-2.5 text-sm">
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Preço médio</dt><dd class="font-extrabold text-ink">R$ 2.750,00 – R$ 2.899,00</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Parcelamento</dt><dd class="font-bold text-ink">Em até 10x ou 12x</dd></div>
              <div class="flex justify-between gap-4 border-b border-slate-200 pb-2.5"><dt class="text-brand-muted">Disponibilidade</dt><dd class="font-bold text-ink">Estoque sazonal por lotes</dd></div>
              <div class="flex justify-between gap-4"><dt class="text-brand-muted">Proteção</dt><dd class="font-bold text-ink">Garantia de A a Z</dd></div>
            </dl>
            <a href="https://meli.la/1JuCDnY" data-aff="ml" data-posicao="onde-comprar-sec" rel="sponsored noopener" target="_blank" class="mt-5 inline-flex h-12 items-center justify-center rounded-xl border border-slate-300 bg-white px-6 font-bold text-ink transition hover:border-orange-400">Consultar estoque alternativo</a>
          </article>
        </div>
        <p class="mt-3 text-[11px] text-brand-dim">Preços verificados em 14/11/2026. A entrega de equipamentos com mais de 100 kg é feita por transporte rodoviário em múltiplos volumes. Verifique se o frete cobre subida por escadas caso resida em prédio sem elevador de carga.</p>
      </section>

      <!-- OUTROS MODELOS -->
      <section id="outros-modelos" class="mb-12 scroll-mt-28" aria-labelledby="outros-modelos-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="outros-modelos-titulo" class="font-display text-2xl font-black md:text-3xl">Comparativo de aparelhos: WCT 80kg vs estação de musculação de 45kg vs anilha e supino</h2>
          <p class="mt-3 text-sm leading-relaxed text-brand-muted">Se você ainda está na dúvida sobre qual é a melhor configuração para o seu espaço ou orçamento, compare a WCT Fitness 80kg com as outras estações de destaque do nosso guia:</p>
          <div class="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-emerald-100 px-2 py-0.5 text-[10px] font-bold text-emerald-800">Mais Compacta e Barata</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Fitness 45kg (10010006)</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Custando R$ 1.597,99, ocupa apenas 1,15 m de profundidade. Indicada para quem está começando, faz treinos leves de tonificação ou tem cômodo pequeno.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 1.597,99</span>
                <a href="/melhores-estacoes-de-musculacao#wct-fitness-10010006-45kg" class="text-xs font-bold text-orange-700 underline">Ver no ranking →</a>
              </div>
            </article>
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-slate-200 px-2 py-0.5 text-[10px] font-bold text-slate-800">Carga Infinita</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Supino com Anilhas Livres</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Para quem prefere o clássico supino livre com barra e anilhas, suportando até 250 kg no suporte sem limite de placas fechadas.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 3.297,00</span>
                <a href="/melhores-estacoes-de-musculacao#wct-fitness-supino-voador-residencial" class="text-xs font-bold text-orange-700 underline">Ver no ranking →</a>
              </div>
            </article>
            <article class="glass flex flex-col p-5">
              <span class="rounded bg-orange-100 px-2 py-0.5 text-[10px] font-bold text-orange-800">Linha Semiprofissional</span>
              <h3 class="mt-2 text-base font-bold text-ink">WCT Multiestação 204kg</h3>
              <p class="mt-1 flex-1 text-xs text-brand-muted">Com duas torres de placas somando 204 kg e 3 a 4 postos para treinar ao mesmo tempo. Ideal para condomínios e grandes espaços.</p>
              <div class="mt-4 flex items-center justify-between border-t border-slate-200 pt-3">
                <span class="text-xs font-bold text-ink">R$ 9.499,00</span>
                <a href="/melhores-estacoes-de-musculacao#wct-fitness-10010007-multiestacao-204kg" class="text-xs font-bold text-orange-700 underline">Ver no ranking →</a>
              </div>
            </article>
          </div>
          <p class="mt-5 text-sm leading-relaxed text-brand-muted">Para conferir a análise comparativa de todos os 6 modelos testados, consulte o nosso <a href="/melhores-estacoes-de-musculacao" class="font-bold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ranking das melhores estações de musculação de 2026</a>.</p>
        </div>
      </section>

      <!-- ANÁLISE DETALHADA -->
      <section id="analise" class="mb-12 scroll-mt-28" aria-labelledby="analise-titulo">
        <article class="glass p-6 leading-relaxed md:p-10">
          <h2 id="analise-titulo" class="mb-4 font-display text-2xl font-black md:text-3xl">Análise detalhada: supino, voador, ombro, pulley e variações de exercícios na WCT 80kg</h2>
          <p class="mb-5 text-brand-muted">A aquisição de uma estação de musculação é um dos investimentos mais inteligentes para quem busca saúde, hipertrofia e comodidade sem depender dos deslocamentos diários até uma academia de rede. No entanto, por se tratar de um equipamento volumoso e de alto ticket, entender as variáveis de biomecânica, materiais e manutenção é decisivo antes de passar o cartão.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">1. A torre de 80 kg e a regra da desmultiplicação 2:1 das polias</h3>
          <p class="mb-4 text-brand-muted">O fator técnico mais ignorado por quem compra estações de musculação é a mecânica dos cabos e polias. Em quase todas as estações com torre guiada, os exercícios compostos (como o supino sentado e a puxada alta de costas) utilizam um sistema de polias móveis para dobrar o curso do cabo. De acordo com os princípios elementares da física e da cinesiologia, isso gera uma vantagem mecânica de 2:1: o usuário desloca o cabo com o dobro da amplitude, mas a resistência efetiva percebida é de aproximadamente metade da carga selecionada.</p>
          <p class="mb-4 text-brand-muted">É exatamente por isso que as tradicionais estações de musculação de 45kg deixam os praticantes frustrados em poucos meses. Numa torre de 45 kg, a resistência no supino é de meros 22,5 kg a 27 kg. Para um homem adulto ou mulher que treina com consistência, essa carga zera em menos de 8 meses, transformando o aparelho em um cabideiro de luxo.</p>
          <p class="mb-4 text-brand-muted">Na <strong class="text-ink">WCT Fitness 80kg (10010003)</strong>, a bateria com 80 kg de placas garante entre 40 kg e 50 kg reais de resistência na ponta do cabo nos movimentos 2:1 e 80 kg plenos nos movimentos de tração direta 1:1 (como o extensor de pernas e a remada sentada). Isso significa uma janela de evolução muscular de anos sem atingir o teto de sobrecarga mecânica, fundamental para a hipertrofia segundo as diretrizes do American College of Sports Medicine (ACSM).</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">2. Estrutura tubular em aço carbono e estabilidade de 140 kg</h3>
          <p class="mb-4 text-brand-muted">Equipamentos fitness residenciais baratos costumam pecar na espessura da chapa de aço, o que gera torção estrutural perigosa quando o praticante se aproxima da falha concêntrica. A WCT Fitness 80kg foi construída com tubos de aço carbono reforçados, totalizando impressionantes <strong class="text-ink">140 kg de peso total montada</strong>.</p>
          <p class="mb-4 text-brand-muted">Essa massa pesada confere ao aparelho uma rigidez exemplar: ao executar o voador peck deck ou puxadas laterais com o peso máximo da pilha, a máquina não levanta os pés do chão, não estala e não balança lateralmente. As sapatas contam com proteção para evitar riscos no piso cerâmico ou vinílico, embora o uso de um tapete de borracha seja fortemente recomendado para proteger o contrapiso.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">3. Biomecânica dos membros superiores: supino articulado, peck deck e banco Scott</h3>
          <p class="mb-4 text-brand-muted">Para o desenvolvimento do peitoral, dorsais e ombros, a estação se destaca pela versatilidade dos seus braços articulados:</p>
          <ul class="mb-4 space-y-2 text-sm text-brand-muted">
            <li class="flex gap-2"><span>•</span><span><strong>Supino reto e inclinado sentado:</strong> os braços duplos permitem empurrar a carga com trajetória convergente, aliviando o estresse na cápsula articular anterior dos ombros.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Peck Deck (Voador peitoral e fly invertido):</strong> ao mudar a posição das travas dos braços, é possível alternar instantaneamente entre o crucifixo fechado para miolo de peito e o crucifixo invertido para deltoide posterior e trapézio.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Banco Scott acolchoado:</strong> um dos grandes trunfos da WCT 80kg é a inclusão da almofada Scott com altura regulável. Ao apoiar os cotovelos e os tríceps na almofada inclinada, você anula o impulso das costas e isola com perfeição a cabeça longa e curta do bíceps braquial.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Puxador Pulley superior e Remada Baixa:</strong> a barra longa permite pegada pronada aberta, neutra ou supinada para latíssimo do dorso, enquanto a polia inferior atende a remada baixa, elevação lateral e rosca direta no cabo.</span></li>
          </ul>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">4. Módulo de pernas e extensores</h3>
          <p class="mb-4 text-brand-muted">Para os membros inferiores, a WCT 80kg traz um módulo integrado de cadeira extensora de pernas na parte frontal, acolchoado com rolos de espuma anatômica revestida para evitar dores na canela. O movimento é suave e isola com precisão o quadríceps. Além da extensão sentada, a polia baixa permite realizar flexão de pernas unilateral em pé (com a caneleira inclusa) e abdução/adução de glúteos e quadril. A única ausência sentida é a de um módulo de Leg Press horizontal, recurso que costuma ser restrito a aparelhos de mais de R$ 7 mil como a Uplift V-Squat.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">5. Ruído, vibração e convivência em apartamentos</h3>
          <p class="mb-4 text-brand-muted">Muitos compradores hesitam em adquirir uma estação de musculação por medo de incomodar a família ou os vizinhos de prédio. Em relação ao atrito dos cabos e giro das roldanas, a WCT 80kg é surpreendentemente silenciosa: as polias usam rolamentos blindados que não produzem chiados metálicos.</p>
          <p class="mb-4 text-brand-muted">A única fonte de ruído decorre da queda das placas de peso quando o praticante atinge a falha muscular e solta a pegada de forma brusca. Para garantir convivência pacífica em condomínios:</p>
          <ul class="mb-4 space-y-2 text-sm text-brand-muted">
            <li class="flex gap-2"><span>1.</span><span>Instale um tablado ou tapete de borracha de alta densidade (10 a 15 mm) debaixo da base de 140 kg para dispersar as ondas sonoras de impacto.</span></li>
            <li class="flex gap-2"><span>2.</span><span>Adote a fase excêntrica controlada (2 a 3 segundos para descer o peso), o que além de silenciar a torre, maximiza a sinalização hipertrófica segundo as diretrizes de biomecânica.</span></li>
          </ul>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">6. Montagem, lubrificação e manutenção preventiva</h3>
          <p class="mb-4 text-brand-muted">A montagem é o ponto de maior exigência. A estação chega acondicionada em caixas reforçadas acompanhadas de parafusos, porcas autotravantes de pressão e arruelas. Nossa recomendação enfática:</p>
          <ul class="mb-4 space-y-2 text-sm text-brand-muted">
            <li class="flex gap-2"><span>•</span><span><strong>Montagem em dupla:</strong> um adulto segura as vigas de aço enquanto o outro posiciona as arruelas e aperta os parafusos.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Passagem dos cabos:</strong> siga o roteiro do manual sem inverter nenhuma polia. O cabo deve correr perfeitamente centralizado no canal da roldana de nylon.</span></li>
            <li class="flex gap-2"><span>•</span><span><strong>Lubrificação das barras guias:</strong> aplique periodicamente <em>silicone spray neutro</em> nas duas hastes metálicas verticais por onde as placas deslizam. NUNCA use graxa automotiva ou óleo WD-40 comum, pois eles acumulam poeira e transformam o guia em uma pasta abrasiva.</span></li>
          </ul>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">7. WCT Fitness 80kg ou WCT Fitness 45kg: qual escolher?</h3>
          <p class="text-brand-muted">A diferença de investimento entre o modelo de 45 kg (R$ 1.597,99) e o de 80 kg (R$ 2.466,00) é de cerca de R$ 870,00. No entanto, se o seu objetivo envolve ganho de volume muscular ou se mais de uma pessoa da família treinará no aparelho, <strong class="text-ink">a versão de 80 kg é muito superior no custo-benefício de médio prazo</strong>. A estação de 45 kg atende bem apenas a iniciantes em adaptação ou idosos em reabilitação motora; qualquer usuário que queira treinar pesado rapidamente esgotará os pesos da máquina menor.</p>
        
          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">8. Variedade anatômica: como a estação permite fazer vários tipos de exercícios</h3>
          <p class="mb-4 text-brand-muted">Projetada para atender desde o condicionamento físico básico até treinos pesados de ganho de massa muscular, a estação musculação 80kg multifuncional wct fitness permite trabalhar praticamente todos os grupamentos do corpo com postura alinhada e suporte biomecânico. No módulo superior com pulley alto e cabo revestido de aço, o atleta exercita dorsais e tríceps no cabo com estabilidade. Já na polia inferior conectada à barra curta ou tornozeleira, você pode trabalhar glúteo, bíceps, remada baixa, ombro e antebraço. A presença do módulo peck deck (deck / fly) com almofadas densas protege a articulação glenoumeral e isola o peitoral maior em toda a curva de tensão.</p>

          <h3 class="mb-4 mt-8 border-l-4 border-orange-500 py-1 pl-4 text-lg font-bold text-orange-700">9. Treinos eficazes em casa: força e resistência com sobrecarga progressiva</h3>
          <p class="mb-4 text-brand-muted">Para atingir resultados expressivos de força e resistência, o estímulo mecânico sobre o músculo precisa ser contínuo. Ao contrário de uma simples estação de musculação de 45kg que rapidamente limita a progressão, a torre de 80kg da WCT garante degraus consistentes de carga de 5 em 5 kg. Além disso, para quem já possui anilha ou halter em casa ou academia, o aparelho serve de base ergonômica perfeita: o banco scott suporta rosca scott com halteres avulsos, ampliando ainda mais a variedade do seu treinamento residencial. A pintura eletrostática a pó e o suporte soldado em tubos de aço com capacidade para usuários de até 120kg asseguram uma vida útil de muitos anos sem folgas mecânicas.</p>
</article>
      </section>

      <!-- CONCLUSÃO COM CTA -->
      <section id="conclusao" class="mb-12 scroll-mt-28" aria-labelledby="conclusao-titulo">
        <div class="relative overflow-hidden rounded-[2rem] bg-ink-gradient p-6 text-white shadow-lift md:p-10">
          <div class="pointer-events-none absolute -right-20 -top-20 h-72 w-72 rounded-full bg-orange-500/30 blur-3xl" aria-hidden="true"></div>
          <div class="relative grid grid-cols-1 items-center gap-8 md:grid-cols-[1.3fr_0.7fr]">
            <div>
              <p class="text-xs font-extrabold uppercase tracking-[0.16em] text-amber-300">Conclusão Editorial</p>
              <h2 id="conclusao-titulo" class="mt-2 font-display text-2xl font-black md:text-3xl">Vale a pena comprar a Estação WCT Fitness 80kg?</h2>
              <p class="mt-4 leading-relaxed text-slate-300">Sem dúvida alguma. A Estação WCT Fitness 80kg (10010003) entrega exatamente o que quem treina em casa precisa: carga pesada suficiente para progressão real de hipertrofia, robustez que suporta até 120 kg de usuário sem balançar, mais de 30 variações de exercícios e uma altura de 2,00 m perfeitamente adaptada a apartamentos. Pelo valor de R$ 2.466,00 no Mercado Livre com Compra Garantida, é a melhor relação custo-benefício do mercado fitness residencial em 2026.</p>
            </div>
            <div class="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-md">
              <p class="text-xs font-bold uppercase tracking-wide text-slate-300">Melhor oferta em 14/11/2026</p>
              <p class="mt-1 font-display text-3xl font-black">R$ 2.466,00</p>
              <p class="text-sm font-semibold text-emerald-300">Em até 10x sem juros</p>
              <a href="https://meli.la/1JuCDnY" data-aff="ml" data-posicao="conclusao" rel="sponsored noopener" target="_blank" class="btn-shine mt-4 inline-flex h-12 w-full items-center justify-center rounded-xl bg-brand-gradient px-5 font-extrabold text-ink shadow-cta-lg transition hover:scale-[1.02]">Ver no Mercado Livre</a>
              <p class="mt-2 text-center text-[10px] text-slate-400">Garantia oficial e devolução grátis em até 30 dias</p>
            </div>
          </div>
        </div>
      </section>

      <!-- FONTES E REFERÊNCIAS TÉCNICAS -->
      <section id="fontes" class="mb-12 scroll-mt-28" aria-labelledby="fontes-titulo">
        <div class="glass p-6 md:p-8">
          <h2 id="fontes-titulo" class="font-display text-xl font-extrabold text-ink md:text-2xl">Fontes e referências técnicas</h2>
          <p class="mt-2 text-sm text-brand-muted">Bases normativas e científicas internacionais utilizadas na análise de engenharia mecânica, área de segurança e biomecânica do equipamento:</p>
          <ul class="mt-4 space-y-2.5 text-sm text-brand-muted">
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Requisitos gerais de segurança em equipamentos estacionários de treino:</strong> <a href="https://www.iso.org/standard/60455.html" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ISO 20957-1:2013</a> — estabelece as diretrizes de estabilidade estrutural, raio de ação dos cabos e prevenção de esmagamento em polias para equipamentos residenciais classe H.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Requisitos específicos para aparelhos de treinamento de força:</strong> <a href="https://www.iso.org/standard/76503.html" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">ISO 20957-2:2020</a> — parâmetros normativos para torres de peso guiadas, resistência à fadiga de cabos de aço revestidos e proteção de pinos seletores de placas.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Diretrizes de fortalecimento muscular e atividade física da OMS:</strong> <a href="https://www.who.int/publications/i/item/9789240015128" target="_blank" rel="noopener" class="font-semibold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">WHO Guidelines on Physical Activity and Sedentary Behaviour</a> — recomendação de exercícios de resistência muscular para os principais grupos musculares ao menos duas vezes por semana.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Progressão de sobrecarga mecânica para hipertrofia:</strong> American College of Sports Medicine (ACSM) — posição sobre modelos de progressão de carga resistida em máquinas guiadas residenciais e comerciais.</span></li>
            <li class="flex gap-2.5"><span class="font-bold text-orange-700" aria-hidden="true">•</span><span><strong class="text-ink">Documentação técnica do produto:</strong> Manual de instruções, diagrama de montagem de cabos de aço e especificações oficiais declaradas pelo importador WCT Fitness (modelo 10010003).</span></li>
          </ul>
        </div>
      </section>

      <!-- FAQ -->
      <section id="faq" class="mb-12 scroll-mt-28" aria-labelledby="faq-titulo">
        <h2 id="faq-titulo" class="mb-6 font-display text-2xl font-black md:text-3xl">Perguntas frequentes sobre a <span class="text-orange-600">WCT Fitness 80kg</span></h2>
        <div class="space-y-3">
          <details class="glass p-5" data-faq open>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">A estação de musculação WCT Fitness 80kg é boa e vale a pena?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Sim, a estação de musculação WCT Fitness 80kg (modelo 10010003) é considerada a melhor opção residencial no mercado brasileiro em 2026, com nota 9.6 na Minha Casa Fit. Seu diferencial definitivo é a torre de 80 kg de placas guiadas inclusa no kit. Enquanto estações comuns de 45 kg estagnam em 6 a 8 meses devido à desmultiplicação 2:1 das roldanas, a WCT de 80 kg oferece resistência progressiva suficiente para anos de hipertrofia contínua, suportando usuários de até 120 kg com peso estrutural de 140 kg.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Qual o preço da estação de musculação WCT Fitness 80kg?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Em 14 de novembro de 2026, a estação de musculação WCT Fitness 80kg custava R$ 2.466,00 no Mercado Livre, com opção de parcelamento sem juros. O menor preço histórico registrado pelo nosso monitoramento foi de R$ 2.319,00 em outubro de 2026. Os valores sofrem variações frequentes conforme disponibilidade de estoque e promoções da loja oficial.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Quanto espaço a estação WCT 80kg ocupa e qual o pé-direito mínimo?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">Montada, ela mede 1,42 m de comprimento, 1,12 m de largura e exatos 2,00 m de altura. Para treinar com segurança e total amplitude de movimento, reserve uma área livre de pelo menos 2,40 m de comprimento por 2,30 m de largura (necessária para abrir os braços do peck deck e estender as pernas na extensora). Com 2,00 m de altura, ela passa com tranquilidade em apartamentos com teto padrão brasileiro (2,40 m a 2,60 m).</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Quais exercícios podem ser feitos na estação WCT Fitness de 80 kg?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">A estação permite executar mais de 30 variações de exercícios para todos os grupos musculares: peitoral no supino vertical articulado e peck deck (voador); dorsais na puxada alta frontal (pulley), puxada atrás da nuca e remada baixa; ombros no desenvolvimento e elevações; braços com rosca bíceps no banco Scott acolchoado e tríceps no cabo alto; pernas na cadeira extensora e flexora em pé; e abdômen no cabo superior.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">Como é feita a montagem da estação WCT 80kg? É difícil?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">A montagem requer atenção meticulosa e leva em média de 3 a 5 horas. O equipamento é entregue em várias caixas pesadas (somando 140 kg com as placas). O passo mais crítico é o correto roteamento dos cabos de aço reforçados pelas polias de nylon com rolamentos: nenhum cabo pode cruzar torto ou raspar na estrutura metálica. Recomendamos montar em duas pessoas e utilizar ferramentas próprias (chaves de boca e soquete) para aperto firme de todas as porcas autotravantes.</p>
          </details>
          <details class="glass p-5" data-faq>
            <summary class="flex cursor-pointer list-none items-center justify-between gap-4 font-bold text-ink">A estação de musculação WCT Fitness 80kg faz muito barulho em apartamento?<svg class="details-chevron h-5 w-5 shrink-0 text-orange-700 transition-transform" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg></summary>
            <p class="mt-3 text-sm leading-relaxed text-brand-muted">O nível de ruído dos cabos e polias é baixo, pois as roldanas de nylon são silenciosas. O único barulho potencial ocorre quando as placas de peso descem e tocam a pilha na fase excêntrica. Para uso em apartamentos sem incomodar os vizinhos do andar de baixo, basta instalar placas de tatame de EVA de alta densidade ou piso emborrachado de 10 mm a 15 mm sob a base de 140 kg, além de controlar a cadência do movimento sem soltar o peso no final da repetição.</p>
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
            <li><a href="/melhores-estacoes-de-musculacao" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ranking</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Ranking das melhores estações de musculação</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/melhores-esteiras-ergometricas" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ranking</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Ranking das melhores esteiras ergométricas</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
            <li><a href="/#planejador" class="group flex h-full items-center justify-between gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 transition hover:border-orange-300"><span><span class="block text-[10px] font-bold uppercase tracking-wider text-brand-dim">Ferramenta</span><span class="text-sm font-semibold text-ink group-hover:text-orange-700">Planejador: monte sua academia em casa</span></span><span class="text-orange-700" aria-hidden="true">→</span></a></li>
          </ul>
        </div>
      </section>
      <!-- RELACIONADOS:FIM -->
    </div>
  </main>

  <!-- BARRA FIXA DE CTA -->
  <div data-sticky-bar class="fixed bottom-0 left-0 z-50 w-full translate-y-[120%] border-t border-slate-200 bg-white/85 opacity-0 backdrop-blur-xl transition duration-300 sm:bottom-5 sm:left-1/2 sm:w-auto sm:min-w-[640px] sm:max-w-4xl sm:-translate-x-1/2 sm:rounded-2xl sm:border sm:shadow-2xl" aria-hidden="true">
    <div class="flex items-center gap-3 px-4 pb-[calc(0.75rem+env(safe-area-inset-bottom,0px))] pt-3 sm:gap-5 sm:py-3 sm:pl-3 sm:pr-3">
      <img src="assets/produtos/estacoes-musculacao/wct-fitness-10010003-80kg/produto.webp" alt="WCT Fitness 80kg" width="48" height="48" loading="lazy" decoding="async" class="hidden h-12 w-12 shrink-0 rounded-xl border border-slate-200 bg-white object-contain sm:block">
      <div class="min-w-0 flex-1">
        <strong class="block truncate text-sm font-bold text-ink sm:text-base">WCT Fitness 80kg (10010003)</strong>
        <div class="mt-0.5 flex items-center gap-2 text-xs"><span class="font-black text-orange-700">★ 9,6</span><span class="text-slate-300" aria-hidden="true">|</span><span class="truncate font-extrabold text-ink">R$ 2.466,00</span></div>
      </div>
      <a href="https://meli.la/1JuCDnY" data-aff="ml" data-posicao="sticky" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex h-11 shrink-0 items-center justify-center whitespace-nowrap rounded-xl bg-brand-gradient px-5 text-sm font-extrabold text-ink shadow-cta transition hover:scale-105 sm:text-base">Ver oferta</a>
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
print(f"Sucesso! Review gerada em {OUT_FILE} com {len(HTML_TEMPLATE)} caracteres.")
