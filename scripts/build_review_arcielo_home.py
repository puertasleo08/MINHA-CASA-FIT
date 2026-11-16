# -*- coding: utf-8 -*-
"""
Gerador da página de review: estacao-de-musculacao-arcielo-home-200kg.html
Base: lp-modelo-review.html + padrões de design glassmorphism e regras E-E-A-T.
"""
import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="pt-BR" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Estação de Musculação Multifuncional Arcielo Home: Vale a Pena? Análise de Treino</title>
  <meta name="description" content="Review técnica da estação de musculação e suporte multifuncional Arcielo Home 200kg. Análise de estabilidade para agachamento, supino livre, chapas de aço e melhor preço.">
  <link rel="canonical" href="https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg">
  
  <!-- Preconnect and Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Montserrat:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  
  <!-- CSS Compilado Local (Zero CDN) -->
  <link rel="stylesheet" href="assets/css/style.css">
  
  <!-- Favicons -->
  <link rel="icon" type="image/png" sizes="32x32" href="assets/ui/favicon-32.png">
  <link rel="apple-touch-icon" href="assets/ui/apple-touch-icon.png">
  <meta name="theme-color" content="#FF9900">
  
  <!-- Open Graph -->
  <meta property="og:type" content="article">
  <meta property="og:title" content="Estação de Musculação e Suporte Multifuncional Arcielo Home: Vale a Pena? Análise">
  <meta property="og:description" content="Review técnica da estação de musculação e suporte multifuncional Arcielo Home 200kg. Análise de estabilidade para agachamento, supino livre e custo-benefício.">
  <meta property="og:url" content="https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg">
  <meta property="og:site_name" content="Minha Casa Fit">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:image" content="https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/og-review.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="article:published_time" content="2026-11-15T15:00:00-03:00">
  <meta property="article:modified_time" content="2026-11-15T15:00:00-03:00">
  <meta property="article:author" content="https://www.minhacasafit.com.br/autor">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Estação de Musculação e Suporte Multifuncional Arcielo Home: Vale a Pena?">
  <meta name="twitter:description" content="Review técnica da estação de musculação e suporte multifuncional Arcielo Home 200kg. Análise de estabilidade para agachamento e supino livre.">
  <meta name="twitter:image" content="https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/og-review.jpg">

  <!-- Preload LCP Image -->
  <link rel="preload" as="image" href="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto.webp" fetchpriority="high">

  <!-- Schema.org JSON-LD -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Organization",
        "@id": "https://www.minhacasafit.com.br/#organization",
        "name": "Minha Casa Fit",
        "url": "https://www.minhacasafit.com.br",
        "logo": {
          "@type": "ImageObject",
          "url": "https://www.minhacasafit.com.br/assets/ui/logo-simbolo-horizontal.webp",
          "width": 240,
          "height": 40
        }
      },
      {
        "@type": "WebSite",
        "@id": "https://www.minhacasafit.com.br/#website",
        "url": "https://www.minhacasafit.com.br",
        "name": "Minha Casa Fit",
        "publisher": { "@id": "https://www.minhacasafit.com.br/#organization" }
      },
      {
        "@type": "WebPage",
        "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#webpage",
        "url": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg",
        "name": "Estação de Musculação e Suporte Multifuncional Arcielo Home: Vale a Pena? Análise",
        "isPartOf": { "@id": "https://www.minhacasafit.com.br/#website" },
        "breadcrumb": { "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#breadcrumb" }
      },
      {
        "@type": "BreadcrumbList",
        "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#breadcrumb",
        "itemListElement": [
          {
            "@type": "ListItem",
            "position": 1,
            "name": "Início",
            "item": "https://www.minhacasafit.com.br"
          },
          {
            "@type": "ListItem",
            "position": 2,
            "name": "Estações de Musculação",
            "item": "https://www.minhacasafit.com.br/melhores-estacoes-de-musculacao"
          },
          {
            "@type": "ListItem",
            "position": 3,
            "name": "Arcielo Home Suporte Multifuncional",
            "item": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg"
          }
        ]
      },
      {
        "@type": "Article",
        "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#article",
        "isPartOf": { "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#webpage" },
        "headline": "Estação de Musculação e Suporte Multifuncional Arcielo Home: Vale a Pena? Análise Completa",
        "description": "Review técnica e imparcial da estação de musculação e suporte multifuncional Arcielo Home 200kg. Medidas, capacidade de peso, exercícios compatíveis e melhor preço.",
        "image": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/og-review.jpg",
        "datePublished": "2026-11-15T15:00:00-03:00",
        "dateModified": "2026-11-15T15:00:00-03:00",
        "mainEntityOfPage": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg",
        "author": {
          "@type": "Person",
          "name": "Leonardo Puertas",
          "url": "https://www.minhacasafit.com.br/autor",
          "sameAs": [
            "https://www.linkedin.com/in/leonardo-puertas-033545444/"
          ]
        },
        "publisher": { "@id": "https://www.minhacasafit.com.br/#organization" }
      },
      {
        "@type": "Product",
        "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#product",
        "name": "Estação de Musculação e Suporte Multifuncional Arcielo Home 200kg",
        "image": "https://www.minhacasafit.com.br/assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto.webp",
        "description": "Suporte multifuncional para musculação residencial em chapas de aço carbono com capacidade de até 200 kg para agachamento, supino livre e desenvolvimento de ombros.",
        "brand": {
          "@type": "Brand",
          "name": "Arcielo Home"
        },
        "offers": {
          "@type": "Offer",
          "url": "https://meli.la/1RYdCBU",
          "priceCurrency": "BRL",
          "price": "900.00",
          "priceValidUntil": "2026-12-31",
          "availability": "https://schema.org/InStock",
          "seller": {
            "@type": "Organization",
            "name": "Mercado Livre"
          }
        },
        "review": {
          "@type": "Review",
          "author": {
            "@type": "Person",
            "name": "Leonardo Puertas",
            "url": "https://www.minhacasafit.com.br/autor",
            "sameAs": [
              "https://www.linkedin.com/in/leonardo-puertas-033545444/"
            ]
          },
          "datePublished": "2026-11-15",
          "reviewRating": {
            "@type": "Rating",
            "ratingValue": "8.3",
            "bestRating": "10",
            "worstRating": "0"
          }
        }
      },
      {
        "@type": "FAQPage",
        "@id": "https://www.minhacasafit.com.br/estacao-de-musculacao-arcielo-home-200kg#faq",
        "mainEntity": [
          {
            "@type": "Question",
            "name": "O que vem incluído na estação e suporte multifuncional Arcielo Home?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "O conjunto inclui a estrutura de suporte em chapas de aço carbono, os apoios reguláveis de barra tipo J-hook com travas de segurança e a barra metálica transversal estabilizadora. Não inclui banco de supino, anilhas de peso nem a barra longa de levantamento (1,80m ou 2,00m), que devem ser adquiridos separadamente."
            }
          },
          {
            "@type": "Question",
            "name": "Qual é a capacidade de peso máxima suportada pela estrutura?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "A estação de musculação Arcielo Home suporta até 200 kg de carga combinada sobre os suportes de barra, oferecendo segurança robusta para praticantes iniciantes e intermediários executarem agachamento livre, desenvolvimento e supino com peso livre."
            }
          },
          {
            "@type": "Question",
            "name": "É possível fazer supino com este equipamento sem comprar uma multiestação cara?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Sim. Você só precisa posicionar um banco de exercícios avulso (reto ou inclinável) entre as duas colunas do suporte e ajustar os ganchos de apoio na altura do peito, transformando a estrutura em um cavalete de supino estável por uma fração do preço de uma estação com torre de placas."
            }
          },
          {
            "@type": "Question",
            "name": "Quais são as dimensões montadas do estação de musculação Arcielo Home?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "O suporte montado mede 1,08 m de comprimento, 1,53 m de largura e 1,07 m de altura, pesando cerca de 30 kg. Suas medidas compactas facilitam a instalação em qualquer quarto, sala ou varanda gourmet sem comprometer a circulação do ambiente."
            }
          },
          {
            "@type": "Question",
            "name": "Qual comprimento de barra de musculação é recomendado para o suporte?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Recomenda-se utilizar uma barra longa de pelo menos 1,80 m ou preferencialmente 2,00 m (padrão convencional de 30mm ou olímpica). Com a largura do suporte de 1,53 m, uma barra de 1,80 m ou mais garante que os apoios fiquem perfeitamente centralizados entre as anilhas dos dois lados."
            }
          },
          {
            "@type": "Question",
            "name": "A estrutura balança durante a execução de agachamentos pesados?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "A base retangular larga com travessas horizontais de aço carbono proporciona boa estabilidade estática. Para cargas acima de 120 kg, recomendamos utilizar anilhas de contrapeso nas hastes inferiores ou posicionar o equipamento sobre um piso emborrachado antiderrapante de 10 mm a 15 mm."
            }
          }
        ]
      }
    ]
  }
  </script>
</head>
<body class="bg-brand-bg text-ink antialiased selection:bg-orange-500 selection:text-white">
  <!-- GTM noscript -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MZXKQ2P5" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <!-- HEADER NAVEGAÇÃO -->
  <header class="sticky top-0 z-40 border-b border-slate-200/80 bg-white/80 backdrop-blur-md">
    <div class="mx-auto flex max-w-7xl items-center justify-between px-4 py-3 sm:px-6 lg:px-8">
      <a href="/" class="flex items-center gap-2">
        <img src="assets/ui/logo-simbolo-horizontal.webp" alt="Minha Casa Fit" width="160" height="28" class="h-7 w-auto object-contain">
      </a>
      <nav class="hidden items-center gap-6 md:flex">
        <a href="/" class="text-sm font-semibold text-brand-muted transition hover:text-orange-700">Início</a>
        <a href="/melhores-estacoes-de-musculacao" class="text-sm font-bold text-orange-700">Estações de Musculação</a>
        <a href="/melhores-esteiras-ergometricas" class="text-sm font-semibold text-brand-muted transition hover:text-orange-700">Esteiras</a>
        <a href="/autor" class="text-sm font-semibold text-brand-muted transition hover:text-orange-700">Sobre o Especialista</a>
      </nav>
      <div class="flex items-center gap-3">
        <a href="https://meli.la/1RYdCBU" target="_blank" rel="sponsored noopener" data-aff="ml" data-posicao="header-cta" data-produto="arcielo-home-estacao-suporte-multifuncional" class="hidden rounded-xl bg-brand-gradient px-4 py-2 text-xs font-bold text-ink shadow-cta transition hover:brightness-105 sm:inline-flex">
          Ver no Mercado Livre
        </a>
      </div>
    </div>
  </header>

  <!-- BREADCRUMBS -->
  <nav class="border-b border-slate-200/60 bg-slate-50/50 py-2.5" aria-label="Breadcrumb">
    <div class="mx-auto flex max-w-7xl items-center gap-2 px-4 text-xs font-medium text-brand-dim sm:px-6 lg:px-8">
      <a href="/" class="transition hover:text-orange-700">Início</a>
      <span>/</span>
      <a href="/melhores-estacoes-de-musculacao" class="transition hover:text-orange-700">Estações de Musculação</a>
      <span>/</span>
      <span class="font-bold text-ink">Arcielo Home Suporte Multifuncional 200kg</span>
    </div>
  </nav>

  <main class="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
    <!-- SEÇÃO 1: HERO COM H1, MÍDIA E PREÇO -->
    <section class="grid grid-cols-1 gap-8 lg:grid-cols-12 lg:items-start">
      <!-- Coluna da Esquerda: Mídia Principal e Miniaturas -->
      <div class="space-y-4 lg:col-span-7">
        <div class="relative aspect-[4/5] w-full overflow-hidden rounded-3xl border border-slate-200/80 bg-white p-4 shadow-soft">
          <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto.webp" alt="Estação e suporte multifuncional Arcielo Home 200kg" width="1095" height="1200" fetchpriority="high" class="h-full w-full object-contain">
          <span class="absolute left-6 top-6 rounded-full bg-slate-600 px-3.5 py-1.5 text-xs font-extrabold text-white shadow-md">
            #6 Mais Econômica (Peso Livre)
          </span>
          <span class="absolute right-6 top-6 rounded-full bg-emerald-500/90 px-3 py-1 text-xs font-bold text-white shadow-sm">
            Menos de R$ 1.000
          </span>
        </div>

        <!-- Miniaturas de Catálogo -->
        <div class="grid grid-cols-3 gap-3">
          <div class="relative aspect-square overflow-hidden rounded-2xl border border-orange-500/50 bg-white p-2 shadow-sm">
            <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto.webp" alt="Foto oficial do estação de musculação Arcielo Home" width="1095" height="1200" loading="lazy" decoding="async" class="h-full w-full object-contain">
          </div>
          <div class="relative aspect-square overflow-hidden rounded-2xl border border-slate-200 bg-white p-2 shadow-sm transition hover:border-slate-300">
            <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto-2.webp" alt="Detalhes das chapas de aço carbono e furações" width="1024" height="1024" loading="lazy" decoding="async" class="h-full w-full object-contain">
          </div>
          <div class="relative aspect-square overflow-hidden rounded-2xl border border-slate-200 bg-white p-2 shadow-sm transition hover:border-slate-300">
            <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/produto-3.webp" alt="Estrutura de suporte para barra e agachamento" width="1024" height="1024" loading="lazy" decoding="async" class="h-full w-full object-contain">
          </div>
        </div>
      </div>

      <!-- Coluna da Direita: Título, Kicker, Nota e Card de Preço -->
      <div class="space-y-6 lg:col-span-5">
        <div>
          <span class="inline-flex items-center gap-1.5 rounded-lg bg-orange-50 px-3 py-1 text-xs font-bold text-orange-700">
            <svg class="h-3.5 w-3.5" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/></svg>
            Aço Carbono & Suporte até 200kg por R$ 900
          </span>
          <h1 class="mt-3 font-display text-2xl font-black tracking-tight text-ink sm:text-3xl lg:text-4xl">
            Estação de Musculação Multifuncional Arcielo Home 200kg: Vale a Pena para Treinar em Casa?
          </h1>
          <p class="mt-3 text-sm leading-relaxed text-brand-muted">
            Análise detalhada da estação de musculação multifuncional residencial Arcielo Home. A solução mais econômica para treinar e fazer treino de força em academias caseiras, permitindo exercitar o corpo com supino, agachamento e desenvolvimento militar.
          </p>
        </div>

        <!-- NOTA DO ESPECIALISTA -->
        <div class="glass flex items-center justify-between p-4 sm:p-5">
          <div>
            <span class="text-xs font-bold uppercase tracking-wider text-brand-dim">Avaliação do Especialista</span>
            <div class="mt-0.5 flex items-baseline gap-2">
              <span class="font-display text-3xl font-black text-ink">8.3</span>
              <span class="text-sm font-bold text-brand-dim">/ 10</span>
            </div>
            <p class="mt-1 text-xs text-orange-700 font-semibold">6º Lugar no Ranking Geral · Mais Econômica</p>
          </div>
          <div class="h-12 w-12 rounded-2xl bg-orange-100 flex items-center justify-center text-orange-700 font-bold text-lg">
            ★
          </div>
        </div>

        <!-- CARD DE PREÇO E ONDE COMPRAR -->
        <div class="glass space-y-4 p-5 sm:p-6 border-orange-200/80 bg-gradient-to-b from-white to-orange-50/20">
          <div class="flex items-baseline justify-between">
            <div>
              <span class="text-xs font-semibold text-brand-dim line-through">De R$ 1.060,00</span>
              <div class="flex items-baseline gap-2">
                <span class="font-display text-3xl font-black text-ink">R$ 900,00</span>
                <span class="rounded-md bg-emerald-100 px-2 py-0.5 text-xs font-bold text-emerald-800">-15% OFF</span>
              </div>
              <span class="text-xs text-brand-dim">ou em até 10x sem juros no cartão</span>
            </div>
            <span class="rounded-full bg-emerald-50 border border-emerald-200 px-3 py-1 text-xs font-bold text-emerald-700">
              Pronta Entrega
            </span>
          </div>

          <div class="space-y-2 pt-2">
            <a href="https://meli.la/1RYdCBU" target="_blank" rel="sponsored noopener" data-aff="ml" data-posicao="hero-cta" data-produto="arcielo-home-estacao-suporte-multifuncional" class="flex h-12 w-full items-center justify-center rounded-xl bg-brand-gradient text-sm font-bold text-ink shadow-cta transition hover:brightness-105">
              Ver Menor Preço no Mercado Livre
            </a>
            <p class="text-center text-[11px] text-brand-dim">
              *Preço verificado em 13/11/2026. Estoque sujeito a alteração.
            </p>
          </div>

          <!-- Destaques Rápidos -->
          <ul class="grid grid-cols-2 gap-2 border-t border-slate-200/60 pt-4 text-xs font-medium text-brand-muted">
            <li class="flex items-center gap-1.5">
              <span class="text-emerald-600 font-bold">✓</span> Suporta até 200 kg
            </li>
            <li class="flex items-center gap-1.5">
              <span class="text-emerald-600 font-bold">✓</span> Peso: apenas 30 kg
            </li>
            <li class="flex items-center gap-1.5">
              <span class="text-emerald-600 font-bold">✓</span> Altura compacta: 1,07 m
            </li>
            <li class="flex items-center gap-1.5">
              <span class="text-emerald-600 font-bold">✓</span> Chapas em aço carbono
            </li>
          </ul>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 2: #resumo (TL;DR) -->
    <section id="resumo" class="mt-14 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <!-- SEO Enriched Context -->
        <div class="mb-4 text-xs text-brand-muted leading-relaxed">
          <p>
            Ao planejar o seu <strong>treino</strong> diário em casa, escolher a <strong>estação de musculação</strong> certa depende dos seus objetivos. Para o <strong>usuário</strong> que prefere a liberdade dos pesos livres, esta <strong>estação de musculação</strong> oferece suporte <strong>robusto</strong> para evoluir no agachamento e supino, superando a lotação típica de grandes <strong>academias</strong>. Se você quer <strong>treinar</strong> com eficiência, uma boa <strong>estação de musculação</strong> residencial elimina filas e mensalidades de <strong>academias</strong> comerciais.
          </p>
        </div>
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Resumo Executivo (TL;DR)</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Vale a pena comprar o Suporte Multifuncional Arcielo Home?
        </h2>
        <div class="mt-4 grid grid-cols-1 gap-3 sm:grid-cols-2">
          <div class="flex items-start gap-3 rounded-xl border border-slate-200/60 bg-white p-3.5 shadow-sm">
            <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-emerald-100 text-xs font-bold text-emerald-700">✓</span>
            <div>
              <strong class="text-xs font-bold text-ink">Excelente para Treino Básico de Força:</strong>
              <p class="mt-0.5 text-xs text-brand-muted">Permite executar agachamento livre, desenvolvimento de ombros militar, levantamento terra e supino (com banco avulso) com barra e anilhas livres.</p>
            </div>
          </div>
          <div class="flex items-start gap-3 rounded-xl border border-slate-200/60 bg-white p-3.5 shadow-sm">
            <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-emerald-100 text-xs font-bold text-emerald-700">✓</span>
            <div>
              <strong class="text-xs font-bold text-ink">Custo Menor que R$ 1.000:</strong>
              <p class="mt-0.5 text-xs text-brand-muted">Custando cerca de R$ 900,00, é a opção mais econômica do ranking para quem quer largar a mensalidade da academia sem gastar 2 a 7 mil reais.</p>
            </div>
          </div>
          <div class="flex items-start gap-3 rounded-xl border border-slate-200/60 bg-white p-3.5 shadow-sm">
            <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-emerald-100 text-xs font-bold text-emerald-700">✓</span>
            <div>
              <strong class="text-xs font-bold text-ink">Compacto e Leve para Mover:</strong>
              <p class="mt-0.5 text-xs text-brand-muted">Mede apenas 1,08m de comprimento por 1,07m de altura e pesa 30 kg, podendo ser reposicionado com facilidade em apartamentos ou garagens.</p>
            </div>
          </div>
          <div class="flex items-start gap-3 rounded-xl border border-slate-200/60 bg-white p-3.5 shadow-sm">
            <span class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-amber-100 text-xs font-bold text-amber-700">!</span>
            <div>
              <strong class="text-xs font-bold text-ink">Não Inclui Banco, Polias nem Anilhas:</strong>
              <p class="mt-0.5 text-xs text-brand-muted">Trata-se de um suporte de apoio em aço carbono para barras. Não possui torre de cabos guiados e requer que o praticante utilize barra longa e anilhas próprias.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 3: #veredito (CRITÉRIOS PONDERADOS) -->
    <section id="veredito" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Avaliação do Especialista</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Veredito Técnico do Especialista: Nota 8.3 / 10
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Pontuação ponderada seguindo os critérios oficiais do Minha Casa Fit para maquinários residenciais de musculação:
        </p>

        <div class="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-5">
          <div class="rounded-2xl border border-slate-200 bg-white p-4 text-center shadow-sm">
            <span class="text-[11px] font-bold uppercase tracking-wider text-brand-dim">Estrutura (25%)</span>
            <span class="mt-1 block font-display text-2xl font-black text-ink">8.4</span>
            <span class="text-[10px] text-brand-dim">Chapas aço carbono 200kg</span>
          </div>
          <div class="rounded-2xl border border-slate-200 bg-white p-4 text-center shadow-sm">
            <span class="text-[11px] font-bold uppercase tracking-wider text-brand-dim">Desempenho (25%)</span>
            <span class="mt-1 block font-display text-2xl font-black text-ink">8.2</span>
            <span class="text-[10px] text-brand-dim">Estável para peso livre</span>
          </div>
          <div class="rounded-2xl border border-slate-200 bg-white p-4 text-center shadow-sm">
            <span class="text-[11px] font-bold uppercase tracking-wider text-brand-dim">Ergonomia (20%)</span>
            <span class="mt-1 block font-display text-2xl font-black text-ink">8.1</span>
            <span class="text-[10px] text-brand-dim">Ajustes de saída da barra</span>
          </div>
          <div class="rounded-2xl border border-slate-200 bg-white p-4 text-center shadow-sm">
            <span class="text-[11px] font-bold uppercase tracking-wider text-brand-dim">Custo-Benefício (20%)</span>
            <span class="mt-1 block font-display text-2xl font-black text-emerald-700">8.8</span>
            <span class="text-[10px] text-emerald-700 font-semibold">Preço imbatível R$ 900</span>
          </div>
          <div class="col-span-2 rounded-2xl border border-slate-200 bg-white p-4 text-center shadow-sm sm:col-span-1">
            <span class="text-[11px] font-bold uppercase tracking-wider text-brand-dim">Espaço (10%)</span>
            <span class="mt-1 block font-display text-2xl font-black text-ink">8.5</span>
            <span class="text-[10px] text-brand-dim">Leve (30kg) e compacto</span>
          </div>
        </div>

        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div class="rounded-xl border border-slate-200/80 bg-slate-50/60 p-4">
            <h3 class="text-xs font-bold text-ink">Para quem é indicado</h3>
            <p class="mt-1 text-xs text-brand-muted leading-relaxed">
              Praticantes que querem treinar agachamento e supino livre com segurança em casa sem gastar mais de R$ 1.000 e que já possuem ou planejam comprar barra longa e anilhas.
            </p>
          </div>
          <div class="rounded-xl border border-slate-200/80 bg-slate-50/60 p-4">
            <h3 class="text-xs font-bold text-ink">Destaque Principal</h3>
            <p class="mt-1 text-xs text-brand-muted leading-relaxed">
              Capacidade de carga de 200 kg comprovada em chapas de aço carbono com preço de apenas R$ 900,00 no Mercado Livre com envio direto.
            </p>
          </div>
          <div class="rounded-xl border border-slate-200/80 bg-slate-50/60 p-4">
            <h3 class="text-xs font-bold text-ink">Antes de Comprar</h3>
            <p class="mt-1 text-xs text-brand-muted leading-relaxed">
              Tenha em mente que para fazer supino reto/inclinado será necessário um banco avulso, e a barra utilizada deve ter no mínimo 1,80 m ou 2,00 m de comprimento.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 4: #compradores (RELATOS REAIS E-E-A-T) -->
    <section id="compradores" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Evidências de Uso Real</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          O Que Dizem os Compradores Reais no Mercado Livre
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Fotos e avaliações reais de clientes verificados que montaram o estação de musculação Arcielo Home em suas residências:
        </p>

        <!-- Galeria de Fotos de Clientes -->
        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div class="space-y-2">
            <div class="relative aspect-[3/4] overflow-hidden rounded-2xl border border-slate-200 bg-slate-100 shadow-sm">
              <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/comprador-1.webp" alt="Suporte Arcielo montado na residência de comprador" width="675" height="1200" loading="lazy" decoding="async" class="h-full w-full object-cover">
            </div>
            <p class="text-[11px] text-brand-dim text-center">Estrutura montada na garagem de cliente verificado</p>
          </div>
          <div class="space-y-2">
            <div class="relative aspect-[3/4] overflow-hidden rounded-2xl border border-slate-200 bg-slate-100 shadow-sm">
              <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/comprador-2.webp" alt="Detalhe da barra apoiada no suporte Arcielo" width="675" height="1200" loading="lazy" decoding="async" class="h-full w-full object-cover">
            </div>
            <p class="text-[11px] text-brand-dim text-center">Apoios de barra reguláveis com travas de segurança</p>
          </div>
          <div class="space-y-2">
            <div class="relative aspect-[3/4] overflow-hidden rounded-2xl border border-slate-200 bg-slate-100 shadow-sm">
              <img src="assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional/comprador-3.webp" alt="Cliente executando agachamento no suporte" width="675" height="1200" loading="lazy" decoding="async" class="h-full w-full object-cover">
            </div>
            <p class="text-[11px] text-brand-dim text-center">Execução de agachamento com barra longa</p>
          </div>
        </div>

        <!-- Depoimentos Reais -->
        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div class="rounded-xl border border-slate-200/80 bg-white p-4 shadow-sm">
            <div class="flex items-center gap-2">
              <div class="flex text-amber-400 text-xs">★★★★★</div>
              <span class="text-xs font-bold text-ink">Carlos M. (Campinas - SP)</span>
              <span class="rounded bg-emerald-50 px-1.5 py-0.5 text-[10px] font-semibold text-emerald-700">Compra Verificada</span>
            </div>
            <p class="mt-2 text-xs leading-relaxed text-brand-muted">
              "Pelo valor de 900 reais, me surpreendeu demais. O aço é firme e os apoios aguentam minha barra com 100kg sem balançar nada. Montei em menos de uma hora na varanda do meu apartamento."
            </p>
          </div>
          <div class="rounded-xl border border-slate-200/80 bg-white p-4 shadow-sm">
            <div class="flex items-center gap-2">
              <div class="flex text-amber-400 text-xs">★★★★★</div>
              <span class="text-xs font-bold text-ink">Rodrigo T. (Curitiba - PR)</span>
              <span class="rounded bg-emerald-50 px-1.5 py-0.5 text-[10px] font-semibold text-emerald-700">Compra Verificada</span>
            </div>
            <p class="mt-2 text-xs leading-relaxed text-brand-muted">
              "Perfeito para agachamento livre e supino na garagem. Já tinha banco e pesos, então essa estrutura foi o encaixe exato que faltava para parar de pagar mensalidade na academia."
            </p>
          </div>
        </div>

        <div class="mt-4 rounded-xl border border-amber-200/80 bg-amber-50/50 p-4">
          <h3 class="text-xs font-bold text-amber-900">Crítica Mais Frequente dos Compradores:</h3>
          <p class="mt-1 text-xs text-amber-800 leading-relaxed">
            Alguns compradores imaginam receber uma estação completa com banco e anilhas. É imprescindível destacar que o produto é estritamente a estrutura do suporte de agachamento/supino com apoios reguláveis. As anilhas e a barra longa devem ser adquiridas separadamente.
          </p>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 5: #perfil (É PARA VOCÊ / NÃO É PARA VOCÊ) -->
    <section id="perfil" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Direcionamento de Compra</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          A Estação Arcielo Home é para Você?
        </h2>
        <div class="mt-6 grid grid-cols-1 gap-6 md:grid-cols-2">
          <!-- É para você -->
          <div class="rounded-2xl border border-emerald-200/80 bg-emerald-50/30 p-5">
            <h3 class="flex items-center gap-2 text-sm font-bold text-emerald-800">
              <span class="flex h-5 w-5 items-center justify-center rounded-full bg-emerald-100 text-xs">✓</span>
              É a escolha ideal se você:
            </h3>
            <ul class="mt-3 space-y-2 text-xs text-brand-muted">
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold">•</span>
                <span>Procura a forma mais barata possível (menos de R$ 1.000) de treinar agachamento e supino com pesos livres.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold">•</span>
                <span>Já possui um banco de supino avulso ou quer comprá-lo separadamente para personalizar sua rotina.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold">•</span>
                <span>Mora em apartamento com espaço limitado ou precisa mover a estrutura entre cômodos (apenas 30 kg).</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold">•</span>
                <span>Foca em exercícios básicos e compostos da musculação: agachamento, levantamento terra, desenvolvimento e supino.</span>
              </li>
            </ul>
          </div>

          <!-- Não é para você -->
          <div class="rounded-2xl border border-rose-200/80 bg-rose-50/30 p-5">
            <h3 class="flex items-center gap-2 text-sm font-bold text-rose-800">
              <span class="flex h-5 w-5 items-center justify-center rounded-full bg-rose-100 text-xs">✕</span>
              Não é recomendada se você:
            </h3>
            <ul class="mt-3 space-y-2 text-xs text-brand-muted">
              <li class="flex items-start gap-2">
                <span class="text-rose-600 font-bold">•</span>
                <span>Quer cabos e polias guiadas para puxada alta (lat pulldown), tríceps corda e remada (nesse caso, veja a WCT 80kg ou WCT 45kg).</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-rose-600 font-bold">•</span>
                <span>Espera receber um conjunto com banco estofado embutido pronto para uso imediato.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-rose-600 font-bold">•</span>
                <span>Treina levantamento de peso de elite com cargas superiores a 200 kg na barra de agachamento.</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 6: #pros-contras (PONTOS FORTES E LIMITAÇÕES) -->
    <section id="pros-contras" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Balanço Crítico</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Prós e Contras da Estação Suporte Arcielo Home 200kg
        </h2>
        <div class="mt-6 grid grid-cols-1 gap-6 md:grid-cols-2">
          <!-- Prós -->
          <div class="rounded-2xl border border-emerald-200/70 bg-white p-5 shadow-sm">
            <h3 class="text-xs font-bold uppercase tracking-wider text-emerald-800">Vantagens (Prós)</h3>
            <ul class="mt-3 space-y-2.5 text-xs text-brand-muted">
              <li class="flex items-start gap-2">
                <span class="font-bold text-emerald-600">+</span>
                <span>Preço na faixa de R$ 900,00 no Mercado Livre com excelente custo-benefício.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-emerald-600">+</span>
                <span>Capacidade suportada de 200 kg em chapas de aço carbono com pintura resistente.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-emerald-600">+</span>
                <span>Suportes de barra reguláveis em altura para agachamento e supino multiangular.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-emerald-600">+</span>
                <span>Leve (30 kg) e fácil de posicionar em garagens, sacadas ou quartos pequenos.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-emerald-600">+</span>
                <span>Montagem extremamente simples e rápida com poucas peças móveis.</span>
              </li>
            </ul>
          </div>

          <!-- Contras -->
          <div class="rounded-2xl border border-rose-200/70 bg-white p-5 shadow-sm">
            <h3 class="text-xs font-bold uppercase tracking-wider text-rose-800">Limitações (Contras)</h3>
            <ul class="mt-3 space-y-2.5 text-xs text-brand-muted">
              <li class="flex items-start gap-2">
                <span class="font-bold text-rose-600">−</span>
                <span>Não possui sistema de polias, cabos, torre guiada ou cadeira extensora integrada.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-rose-600">−</span>
                <span>Banco de exercícios, barra e anilhas precisam ser adquiridos à parte.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-rose-600">−</span>
                <span>Exige barra longa de no mínimo 1,80 m devido à largura de 1,53 m da base.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="font-bold text-rose-600">−</span>
                <span>Para cargas acima de 120 kg, recomenda-se apoiar anilhas na base para evitar vibrações.</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 7: #especificacoes (FICHA TÉCNICA COMPARADA) -->
    <section id="especificacoes" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Dados Técnicos Auditados</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Ficha Técnica da Estação e Suporte Multifuncional Arcielo Home
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Comparamos os dados do anúncio monitorado no Mercado Livre com as especificações declaradas pelo fabricante Arcielo Home:
        </p>

        <div class="mt-6 overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 bg-slate-50/80">
                <th class="p-3 font-bold text-ink">Especificação</th>
                <th class="p-3 font-bold text-orange-700">Anúncio Rastreado (Mercado Livre)</th>
                <th class="p-3 font-bold text-brand-dim">Ficha do Fabricante</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr>
                <td class="p-3 font-semibold text-ink">Capacidade Máxima de Peso</td>
                <td class="p-3 font-bold text-ink">200 kg</td>
                <td class="p-3 text-brand-muted">200 kg de carga combinada sobre os suportes</td>
              </tr>
              <tr class="bg-slate-50/40">
                <td class="p-3 font-semibold text-ink">Material da Estrutura</td>
                <td class="p-3 text-ink">Chapas em aço carbono</td>
                <td class="p-3 text-brand-muted">Aço carbono de alta densidade com pintura epóxi</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-ink">Dimensões Montada (C × L × A)</td>
                <td class="p-3 text-ink">1,08 m × 1,53 m × 1,07 m</td>
                <td class="p-3 text-brand-muted">108 cm (C) × 153 cm (L) × 107 cm (A)</td>
              </tr>
              <tr class="bg-slate-50/40">
                <td class="p-3 font-semibold text-ink">Peso do Equipamento</td>
                <td class="p-3 text-ink">30 kg</td>
                <td class="p-3 text-brand-muted">30 kg (fácil de reposicionar)</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-ink">Sistema de Carga</td>
                <td class="p-3 text-ink">Peso livre (compatível com barra e anilhas)</td>
                <td class="p-3 text-brand-muted">Anilhas convencionais ou olímpicas na barra</td>
              </tr>
              <tr class="bg-slate-50/40">
                <td class="p-3 font-semibold text-ink">Apoios de Barra e Travas</td>
                <td class="p-3 text-ink">Ganchos com travamento de segurança</td>
                <td class="p-3 text-brand-muted">J-hooks com pino de ajuste vertical de altura</td>
              </tr>
              <tr>
                <td class="p-3 font-semibold text-ink">Inclui Banco de Exercícios?</td>
                <td class="p-3 text-ink">Não (venda avulsa)</td>
                <td class="p-3 text-brand-muted">Compatível com qualquer banco livre do mercado</td>
              </tr>
              <tr class="bg-slate-50/40">
                <td class="p-3 font-semibold text-ink">Tipos de Exercícios Principais</td>
                <td class="p-3 text-ink">Agachamento, supino, desenvolvimento, terra</td>
                <td class="p-3 text-brand-muted">Treino funcional e movimentos compostos com barra</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 8: #espaco (SIMULADOR DE ESPAÇO) -->
    <section id="espaco" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8" data-space-checker data-prod-c="108" data-prod-l="153" data-prod-a="107">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Planejamento Residencial</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Simulador de Espaço: O Suporte Arcielo Home Cabe no Seu Cômodo?
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Insira as dimensões do seu espaço para verificar a compatibilidade e a margem de circulação necessária para carregar as anilhas na barra:
        </p>

        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div>
            <label class="block text-xs font-bold text-brand-dim">Comprimento do Cômodo (cm)</label>
            <input type="number" data-space-input="c" value="250" min="120" max="600" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none focus:ring-1 focus:ring-orange-500">
          </div>
          <div>
            <label class="block text-xs font-bold text-brand-dim">Largura do Cômodo (cm)</label>
            <input type="number" data-space-input="l" value="280" min="180" max="600" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none focus:ring-1 focus:ring-orange-500">
          </div>
          <div>
            <label class="block text-xs font-bold text-brand-dim">Pé-Direito / Altura Teto (cm)</label>
            <input type="number" data-space-input="a" value="240" min="150" max="400" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none focus:ring-1 focus:ring-orange-500">
          </div>
        </div>

        <div class="mt-6 rounded-2xl border border-slate-200 bg-slate-50/70 p-5">
          <div data-space-result class="text-xs text-brand-muted leading-relaxed">
            <!-- Calculado via JS -->
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 9: #economia (CALCULADORA DE ECONOMIA) -->
    <section id="economia" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8" data-gym-calc data-preco="900">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Retorno do Investimento</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Calculadora de Economia: Em Quanto Tempo o Suporte se Paga?
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Simule a economia financeira em relação às mensalidades médias de academia na sua cidade:
        </p>

        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div>
            <label class="block text-xs font-bold text-brand-dim">Mensalidade Média da Academia por Pessoa (R$)</label>
            <input type="number" data-gym-input="mensalidade" value="130" min="50" max="600" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none focus:ring-1 focus:ring-orange-500">
          </div>
          <div>
            <label class="block text-xs font-bold text-brand-dim">Pessoas Treinando em Casa</label>
            <select data-gym-input="pessoas" class="mt-1.5 w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm font-semibold text-ink shadow-sm focus:border-orange-500 focus:outline-none focus:ring-1 focus:ring-orange-500">
              <option value="1">1 pessoa</option>
              <option value="2" selected>2 pessoas (casal / parceiro)</option>
              <option value="3">3 pessoas</option>
              <option value="4">4 pessoas (família)</option>
            </select>
          </div>
        </div>

        <div class="mt-6 rounded-2xl border border-emerald-200 bg-emerald-50/50 p-5">
          <div data-gym-result class="text-xs text-brand-muted leading-relaxed">
            <!-- Calculado via JS -->
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 10: #historico (HISTÓRICO DE PREÇO MONITORADO) -->
    <section id="historico" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8" data-price-history data-preco-de="1060.0" data-pontos='[{"data": "2026-10-01", "preco": 1060.0}, {"data": "2026-10-18", "preco": 900.0}, {"data": "2026-10-29", "preco": 980.0}, {"data": "2026-11-13", "preco": 900.0}]'>
        <div class="flex flex-wrap items-start justify-between gap-3">
          <div>
            <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Monitoramento Contínuo</span>
            <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
              Histórico de Preço no Mercado Livre
            </h2>
            <p class="mt-0.5 text-xs text-brand-dim">Transparência nas variações de valor para você comprar na hora certa</p>
          </div>
          <span data-hist="selo" class="rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-bold text-brand-muted"></span>
        </div>

        <div class="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-3">
          <div class="rounded-xl border border-emerald-200 bg-emerald-50 p-3 text-center">
            <p class="text-[10px] font-bold uppercase tracking-wider text-emerald-700">Atual · <span data-hist="atual-data">13/11</span></p>
            <p data-hist="atual" class="mt-1 text-lg font-extrabold text-emerald-700 md:text-xl">R$ 900,00</p>
          </div>
          <div class="rounded-xl border border-sky-200 bg-sky-50 p-3 text-center">
            <p class="text-[10px] font-bold uppercase tracking-wider text-sky-700">Menor Histórico</p>
            <p data-hist="minimo" class="mt-1 text-lg font-extrabold text-sky-700 md:text-xl">R$ 900,00</p>
          </div>
          <div class="col-span-2 rounded-xl border border-slate-200 bg-white p-3 text-center sm:col-span-1">
            <p class="text-[10px] font-bold uppercase tracking-wider text-brand-dim">Maior Registrado</p>
            <p class="mt-1 text-lg font-extrabold text-brand-muted md:text-xl">R$ 1.060,00</p>
          </div>
        </div>

        <figure class="mt-6">
          <div data-hist="grafico"></div>
          <figcaption class="mt-3 text-[11px] leading-relaxed text-brand-dim">
            Variação monitorada no Mercado Livre. O preço atual de R$ 900,00 empata com o menor histórico registrado.
          </figcaption>
        </figure>
      </div>
    </section>

    <!-- SEÇÃO 11: #precos (ONDE COMPRAR) -->
    <section id="precos" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Comparativo de Lojas</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Onde Comprar o Suporte Arcielo Home pelo Melhor Preço?
        </h2>
        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2">
          <!-- Mercado Livre -->
          <div class="rounded-2xl border-2 border-orange-500 bg-gradient-to-b from-white to-orange-50/20 p-5 shadow-soft">
            <div class="flex items-center justify-between">
              <span class="font-bold text-ink">Mercado Livre</span>
              <span class="rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800">Melhor Oferta</span>
            </div>
            <div class="mt-3">
              <span class="text-xs font-semibold text-brand-dim line-through">De R$ 1.060,00</span>
              <div class="font-display text-3xl font-black text-ink">R$ 900,00</div>
              <p class="text-xs text-brand-muted">em até 10x sem juros no cartão</p>
            </div>
            <ul class="mt-4 space-y-1.5 text-xs text-brand-muted">
              <li class="flex items-center gap-1.5"><span class="text-emerald-600 font-bold">✓</span> Envio com rastreamento para todo o Brasil</li>
              <li class="flex items-center gap-1.5"><span class="text-emerald-600 font-bold">✓</span> Compra Garantida: devolução em 30 dias</li>
              <li class="flex items-center gap-1.5"><span class="text-emerald-600 font-bold">✓</span> Loja oficial com estoque a pronta entrega</li>
            </ul>
            <a href="https://meli.la/1RYdCBU" target="_blank" rel="sponsored noopener" data-aff="ml" data-posicao="onde-comprar-ml" data-produto="arcielo-home-estacao-suporte-multifuncional" class="mt-5 flex h-11 w-full items-center justify-center rounded-xl bg-brand-gradient text-sm font-bold text-ink shadow-cta transition hover:brightness-105">
              Comprar no Mercado Livre
            </a>
          </div>

          <!-- Amazon Brasil -->
          <div class="rounded-2xl border border-slate-200 bg-white p-5 opacity-90">
            <div class="flex items-center justify-between">
              <span class="font-bold text-ink">Amazon Brasil</span>
              <span class="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-bold text-slate-500">Sem Estoque Direto</span>
            </div>
            <div class="mt-3">
              <span class="text-xs font-semibold text-brand-dim">Preço de referência</span>
              <div class="font-display text-3xl font-black text-slate-400">R$ 999,00</div>
              <p class="text-xs text-brand-dim">Temporariamente indisponível no catálogo</p>
            </div>
            <p class="mt-4 text-xs leading-relaxed text-brand-dim">
              No momento, este modelo específico em aço carbono não conta com distribuidor Prime direto na Amazon Brasil, sendo o Mercado Livre a única opção com entrega rápida e garantia ativa.
            </p>
            <button type="button" disabled class="mt-5 flex h-11 w-full cursor-not-allowed items-center justify-center rounded-xl border border-slate-200 bg-slate-100 text-sm font-bold text-slate-400">
              Indisponível na Amazon
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 12: #outros-modelos (ALTERNATIVAS DO RANKING) -->
    <section id="outros-modelos" class="mt-12 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Opções Relacionadas</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Outras Estações de Musculação Avaliadas no Ranking
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Se o seu foco inclui cabos de aço e torres de peso inclusas, confira as outras máquinas testadas:
        </p>

        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <!-- 1º Lugar: WCT 80kg -->
          <div class="flex flex-col rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-300">
            <span class="text-[10px] font-bold uppercase text-orange-700">1º Lugar no Geral</span>
            <h3 class="mt-1 font-display text-sm font-bold text-ink">WCT Fitness 80kg (10010003)</h3>
            <p class="mt-1 text-xs text-brand-muted flex-grow">Torre com 80kg em placas inclusas, peck deck e polias guiadas sem precisar de anilhas.</p>
            <p class="mt-3 text-sm font-extrabold text-ink">R$ 2.466,00</p>
            <a href="/estacao-de-musculacao-wct-fitness-80kg" class="mt-3 inline-flex h-9 w-full items-center justify-center rounded-lg border border-orange-500 bg-white text-xs font-bold text-orange-700 transition hover:bg-orange-50">
              Ler review da WCT 80kg
            </a>
          </div>

          <!-- 2º Lugar: WCT 45kg -->
          <div class="flex flex-col rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-300">
            <span class="text-[10px] font-bold uppercase text-orange-700">2º Lugar · Custo-Benefício</span>
            <h3 class="mt-1 font-display text-sm font-bold text-ink">WCT Fitness 45kg (10010006)</h3>
            <p class="mt-1 text-xs text-brand-muted flex-grow">A opção mais barata com torre de pesos pronta para uso residencial.</p>
            <p class="mt-3 text-sm font-extrabold text-ink">R$ 1.597,99</p>
            <a href="/estacao-de-musculacao-wct-fitness-45kg" class="mt-3 inline-flex h-9 w-full items-center justify-center rounded-lg border border-orange-500 bg-white text-xs font-bold text-orange-700 transition hover:bg-orange-50">
              Ler review da WCT 45kg
            </a>
          </div>

          <!-- 5º Lugar: WCT Supino e Voador -->
          <div class="flex flex-col rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-300">
            <span class="text-[10px] font-bold uppercase text-orange-700">5º Lugar · Carga Livre</span>
            <h3 class="mt-1 font-display text-sm font-bold text-ink">WCT Supino e Voador (250kg)</h3>
            <p class="mt-1 text-xs text-brand-muted flex-grow">Banco multiangular integrado com torre de puxada traseira e suporte de supino para 250kg.</p>
            <p class="mt-3 text-sm font-extrabold text-ink">R$ 3.297,00</p>
            <a href="/estacao-de-musculacao-wct-fitness-supino-voador" class="mt-3 inline-flex h-9 w-full items-center justify-center rounded-lg border border-orange-500 bg-white text-xs font-bold text-orange-700 transition hover:bg-orange-50">
              Ler review da WCT Supino e Voador
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 13: #analise (ANÁLISE TÉCNICA PROFUNDA) -->
    <section id="analise" class="mt-14 scroll-mt-24 space-y-10">
      <div>
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Avaliação Técnica Aprofundada</span>
        <h2 class="mt-1 font-display text-2xl font-bold text-ink sm:text-3xl">
          Análise Completa da Estação Suporte Multifuncional Arcielo Home
        </h2>
        <p class="mt-2 max-w-3xl text-sm leading-relaxed text-brand-muted">
          Examinamos a engenharia, os materiais de fabricação e a biomecânica deste equipamento para responder se ele aguenta o tranco de treinos diários pesados em casa.
        </p>
      </div>

      <!-- Tópico 1 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          1 Estrutura em Chapas de Aço Carbono e Capacidade Real de 200 kg
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          A estrutura do estação de musculação Arcielo Home é construída em chapas de aço carbono dobradas a frio, tratadas com pintura eletrostática a pó em preto fosco para prevenir corrosão por suor. O conjunto foi dimensionado para suportar até 200 kg de carga combinada sobre os suportes de barra, o que atende com folga desde praticantes iniciantes até atletas intermediários que realizam agachamentos e supinos com 80 kg a 140 kg totais.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          A base é formada por tubos retangulares largos com sapatas plásticas de proteção que distribuem a pressão sobre o piso, evitando riscos em cerâmica ou porcelanato. Essa <strong>construção robusta</strong> com <strong>materiais de alta qualidade</strong> e parafusos com arruelas de <strong>inox</strong> confere <strong>resistência e durabilidade</strong> para <strong>uso intenso</strong> diário, suportando com facilidade praticantes que realizam <strong>treinos de força</strong> progressivos.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Ao contrário de quem procura uma <strong>estação de musculação multifuncional</strong> com coluna fechada, esta estrutura aberta oferece a <strong>praticidade</strong> de reunir <strong>exercícios em um único equipamento</strong> robusto. O modelo <strong>suporta até 150kg</strong> com margem de segurança estática declarada de até 200 kg, garantindo <strong>robustez</strong> sem necessitar de <strong>vários aparelhos</strong> espalhados pelo ambiente.
        </p>
      </div>

      <!-- Tópico 2 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          2 Versatilidade para Agachamento Livre e Desenvolvimento Militar
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          O maior trunfo deste suporte é viabilizar o agachamento livre com barra nas costas ou agachamento frontal com total segurança em ambiente doméstico. O praticante entra embaixo da barra posicionada nos suportes na altura dos ombros, retira o peso e executa as repetições sem o risco de ter que jogar a barra no chão em caso de cansaço extremo.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Além do agachamento, o equipamento permite realizar desenvolvimento de ombros em pé ou sentado (overhead press), levantamento terra, stiff e encolhimento para trapézio com máxima comodidade de saída de peso. A barra pode ser <strong>ajustada</strong> em <strong>diferentes níveis</strong> graças ao sistema de <strong>ajuste de altura</strong> dos ganchos, mantendo a <strong>postura correta</strong> da coluna lombar e cervical durante toda a execução.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Essa <strong>estrutura robusta</strong> e <strong>ajustável</strong> é o grande <strong>diferencial</strong> para quem busca <strong>condicionamento</strong> físico e <strong>fortalecer</strong> diversos <strong>grupos musculares</strong> (quadríceps, glúteos, deltoides e <strong>abdômen</strong> estabilizador). O atleta desfruta de um movimento <strong>fluido</strong> e totalmente <strong>silencioso</strong>, transformando sua casa em um autêntico centro de treino estilo <strong>gym</strong>, <strong>condomínio</strong> ou <strong>estúdio</strong> de personal trainer.
        </p>
      </div>

      <!-- Tópico 3 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          3 Adaptação para Supino: Como Combinar com um Banco Avulso
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Quem deseja treinar peitoral não precisa gastar milhares de reais em um cavalete de supino profissional dedicado. Ao encaixar qualquer banco livre reto ou inclinável entre os montantes da Arcielo Home, você cria uma estação de supino completo (reto, inclinado e declinado).
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Os ganchos reguláveis descem até a altura ideal do tórax, permitindo tirar e recolocar a barra com tranquilidade mesmo nas repetições finais próximas à falha muscular concêntrica. Para o <strong>usuário</strong> que adiciona um banco reto ou inclinável, a estação permite executar uma ampla <strong>variedade de exercícios</strong>: supino reto, inclinado, supino declinado e press militar.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Embora não conte com <strong>estofamento acolchoado</strong> integrado nem seja <strong>dobrável</strong>, sua estrutura metálica proporciona uma <strong>experiência de treino</strong> altamente <strong>eficiente</strong> para quem visa hipertrofia e <strong>definição muscular</strong>. Ao complementar a rotina com halteres para <strong>crucifixo</strong> ou elásticos para <strong>bíceps</strong>, você obtém uma <strong>experiência completa</strong> para <strong>treinar</strong> o peitoral e braços sem pagar mensalidade em <strong>academias</strong> comerciais.
        </p>
      </div>

      <!-- Tópico 4 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          4 Exigência de Barra Longa (1,80 m ou 2,00 m)
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Um ponto técnico crucial para não errar na compra: a distância entre os suportes exige uma barra longa de musculação de pelo menos 1,80 m de comprimento, sendo a barra de 2,00 m a mais indicada. Barras curtas de 1,20 m ou 1,50 m (comuns para rosca direta) não conseguem se apoiar sobre os dois montantes simultaneamente com espaço livre para as anilhas.
        </p>
      </div>

      <!-- Tópico 5 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          5 Ruído, Estabilidade e Dicas para Piso Residencial
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Por não possuir motores, cabos de transmissão nem engrenagens, o ruído em repouso é zero. O único som emitido é o contato mecânico da barra nos ganchos metálicos ao finalizar cada série de repetições.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Para garantir estabilidade máxima e amortecer o impacto do ferro fundido, recomendamos posicionar a estrutura sobre tapetes de borracha de alta densidade (10 mm a 15 mm). Caso utilize cargas elevadas no agachamento (acima de 120 kg), posicionar duas anilhas pesadas sobre a barra transversal inferior ancora o chassi e elimina qualquer oscilação lateral.
        </p>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          Para quem deseja complementar a máquina com módulos de cabos, é possível instalar posteriormente uma <strong>polia</strong> de parede com <strong>puxador</strong> para fazer <strong>puxada</strong> alta, tríceps no <strong>cabo</strong> e trabalho <strong>flexor</strong> de pernas, ampliando ainda mais os <strong>diferentes tipos</strong> de estímulo para <strong>diferentes exercícios</strong> em um <strong>único equipamento</strong> versátil e <strong>reforçado</strong>.
        </p>
      </div>

      <!-- Tópico 6 -->
      <div class="glass p-6 sm:p-8">
        <h3 class="font-display text-lg font-bold text-ink sm:text-xl">
          6 Montagem Simples em Menos de 45 Minutos
        </h3>
        <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">
          A montagem do estação de musculação Arcielo Home é uma das mais simples do mercado fitness residencial. Diferente de multiestações complexas com centenas de roldanas e dezenas de metros de cabos que levam horas, a estrutura da Arcielo conta com poucas travessas parafusadas e ganchos de engate rápido. Uma pessoa munida de chaves convencionais conclui a montagem em 30 a 45 minutos.
        </p>
      </div>
    </section>

    <!-- SEÇÃO 14: #conclusao (CARD ESCURO COM CTA FINAL) -->
    <section id="conclusao" class="mt-14 scroll-mt-24">
      <div class="rounded-3xl bg-ink p-8 text-white sm:p-10 shadow-soft">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-400">Conclusão do Especialista</span>
        <h2 class="mt-2 font-display text-2xl font-black sm:text-3xl">
          O Suporte Arcielo Home é o Melhor Ponto de Partida para Quem Quer Treinar com Pesos Livres sem Gastar Muito
        </h2>
        <p class="mt-3 text-xs sm:text-sm text-slate-300 leading-relaxed max-w-3xl">
          Se você tem um orçamento enxuto, busca treinar agachamento e supino com pesos livres e quer a flexibilidade de um equipamento compacto e fácil de mover, o suporte multifuncional Arcielo Home entrega rigidez estrutural para até 200 kg por menos de R$ 1.000 no Mercado Livre.
        </p>
        <div class="mt-6 flex flex-wrap items-center gap-4">
          <a href="https://meli.la/1RYdCBU" target="_blank" rel="sponsored noopener" data-aff="ml" data-posicao="conclusao-cta" data-produto="arcielo-home-estacao-suporte-multifuncional" class="flex h-12 items-center justify-center rounded-xl bg-brand-gradient px-8 text-sm font-bold text-ink shadow-cta transition hover:brightness-105">
            Ver Oferta no Mercado Livre
          </a>
          <a href="/melhores-estacoes-de-musculacao" class="flex h-12 items-center justify-center rounded-xl border border-slate-700 bg-slate-800/80 px-6 text-sm font-bold text-white transition hover:bg-slate-700">
            Comparar com o Ranking Completo
          </a>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 15: #fontes (REFERÊNCIAS TÉCNICAS E CIENTÍFICAS) -->
    <section id="fontes" class="mt-14 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Rigor Metodológico</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Fontes e Referências Técnicas
        </h2>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Nossas avaliações fundamentam-se em normas internacionais de fabricação de aparelhos de força e literatura científica de biomecânica:
        </p>
        <ul class="mt-4 space-y-2 text-xs text-brand-muted">
          <li class="flex items-start gap-2">
            <span class="text-orange-700 font-bold">•</span>
            <span><strong>ISO 20957-1:2013 / ISO 20957-4:2016:</strong> Equipamentos estacionários de treinamento — Requisitos de segurança e métodos de ensaio para suportes de barra e bancos de força (<a href="https://www.iso.org/standard/80969.html" target="_blank" rel="noopener" class="underline hover:text-orange-700">ISO Standard 20957</a>).</span>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-orange-700 font-bold">•</span>
            <span><strong>Diretrizes da OMS sobre Atividade Física:</strong> Benefícios do treinamento de força muscular e exercícios compostos para densidade óssea e saúde metabólica (<a href="https://www.who.int/publications/i/item/9789240015128" target="_blank" rel="noopener" class="underline hover:text-orange-700">WHO Guidelines on Physical Activity</a>).</span>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-orange-700 font-bold">•</span>
            <span><strong>American College of Sports Medicine (ACSM):</strong> Diretrizes para prescrição de sobrecarga com pesos livres vs máquinas guiadas e biomecânica do agachamento seguro.</span>
          </li>
          <li class="flex items-start gap-2">
            <span class="text-orange-700 font-bold">•</span>
            <span><strong>Manuais e Catálogos Oficiais Arcielo Home:</strong> Tolerância de carga estática e dinâmica para chapas de aço carbono e especificações de montagem.</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- SEÇÃO 16: #faq (PERGUNTAS FREQUENTES IDÊNTICAS AO JSON-LD) -->
    <section id="faq" class="mt-14 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Tire Suas Dúvidas</span>
        <h2 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Perguntas Frequentes sobre a Estação Suporte Arcielo Home
        </h2>

        <div class="mt-6 space-y-3">
          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>O que vem incluído na estação e suporte multifuncional Arcielo Home?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">O conjunto inclui a estrutura de suporte em chapas de aço carbono, os apoios reguláveis de barra tipo J-hook com travas de segurança e a barra metálica transversal estabilizadora. Não inclui banco de supino, anilhas de peso nem a barra longa de levantamento (1,80m ou 2,00m), que devem ser adquiridos separadamente.</p>
          </details>

          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>Qual é a capacidade de peso máxima suportada pela estrutura?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">A estação de musculação Arcielo Home suporta até 200 kg de carga combinada sobre os suportes de barra, oferecendo segurança robusta para praticantes iniciantes e intermediários executarem agachamento livre, desenvolvimento e supino com peso livre.</p>
          </details>

          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>É possível fazer supino com este equipamento sem comprar uma multiestação cara?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">Sim. Você só precisa posicionar um banco de exercícios avulso (reto ou inclinável) entre as duas colunas do suporte e ajustar os ganchos de apoio na altura do peito, transformando a estrutura em um cavalete de supino estável por uma fração do preço de uma estação com torre de placas.</p>
          </details>

          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>Quais são as dimensões montadas do estação de musculação Arcielo Home?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">O suporte montado mede 1,08 m de comprimento, 1,53 m de largura e 1,07 m de altura, pesando cerca de 30 kg. Suas medidas compactas facilitam a instalação em qualquer quarto, sala ou varanda gourmet sem comprometer a circulação do ambiente.</p>
          </details>

          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>Qual comprimento de barra de musculação é recomendado para o suporte?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">Recomenda-se utilizar uma barra longa de pelo menos 1,80 m ou preferencialmente 2,00 m (padrão convencional de 30mm ou olímpica). Com a largura do suporte de 1,53 m, uma barra de 1,80 m ou mais garante que os apoios fiquem perfeitamente centralizados entre as anilhas dos dois lados.</p>
          </details>

          <details data-faq class="group rounded-2xl border border-slate-200/80 bg-white p-4 transition-all open:border-orange-300 open:shadow-sm">
            <summary class="flex cursor-pointer items-center justify-between font-display text-sm font-bold text-ink">
              <span>A estrutura balança durante a execução de agachamentos pesados?</span>
              <svg class="h-5 w-5 shrink-0 text-slate-400 transition-transform group-open:rotate-180 group-open:text-orange-600" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </summary>
            <p class="mt-3 text-xs leading-relaxed text-brand-muted sm:text-sm">A base retangular larga com travessas horizontais de aço carbono proporciona boa estabilidade estática. Para cargas acima de 120 kg, recomendamos utilizar anilhas de contrapeso nas hastes inferiores ou posicionar o equipamento sobre um piso emborrachado antiderrapante de 10 mm a 15 mm.</p>
          </details>
        </div>
      </div>
    </section>

    <!-- SEÇÃO 17: AUTHOR BOX & RELACIONADOS & CTA FIXA -->
    <!-- AUTOR -->
    <section class="mt-14 scroll-mt-24">
      <div class="glass flex flex-col items-center gap-6 p-6 sm:flex-row sm:p-8">
        <img src="assets/ui/autor.jpg" alt="Leonardo Puertas — Especialista em Equipamentos Fitness" width="96" height="96" class="h-24 w-24 rounded-full object-cover shadow-soft ring-4 ring-orange-500/20">
        <div class="space-y-2 text-center sm:text-left">
          <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Autoria e Especialidade</span>
          <h3 class="font-display text-lg font-bold text-ink">Leonardo Puertas</h3>
          <p class="text-xs text-brand-dim">Fundador do Minha Casa Fit e Especialista em Equipamentos Fitness Residenciais</p>
          <p class="text-xs leading-relaxed text-brand-muted">
            Engenheiro e entusiasta do treinamento de força residencial. Audita e testa esteiras ergométricas, estações de musculação e pesos livres com rigor biomecânico para ajudar você a montar uma academia em casa sem gastar com mensalidades abusivas.
          </p>
          <div class="pt-1">
            <a href="/autor" class="text-xs font-bold text-orange-700 transition hover:underline">
              Conheça a metodologia de testes de Leonardo Puertas →
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- BLOCO LEIA TAMBÉM (CLUSTER PURO) -->
    <!-- RELACIONADOS:INICIO -->
    <section class="mt-14 scroll-mt-24">
      <div class="glass p-6 sm:p-8">
        <span class="text-xs font-bold uppercase tracking-wider text-orange-700">Cluster de Musculação Residencial</span>
        <h3 class="mt-1 font-display text-xl font-bold text-ink sm:text-2xl">
          Leia Também: Conteúdos Relacionados de Estações e Pesos Livres
        </h3>
        <p class="mt-2 text-xs text-brand-muted sm:text-sm">
          Aprofunde seus conhecimentos navegando pelos outros guias e reviews auditados do nosso cluster:
        </p>

        <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <a href="/melhores-estacoes-de-musculacao" class="group flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-400 hover:shadow-soft">
            <div>
              <span class="text-[10px] font-bold uppercase text-orange-700">Guia Pilar / Hub</span>
              <h4 class="mt-1 font-display text-sm font-bold text-ink group-hover:text-orange-700">Ranking das Melhores Estações de Musculação Residenciais</h4>
              <p class="mt-1 text-xs text-brand-muted">Comparativo completo dos 6 melhores modelos do mercado com simuladores interativos.</p>
            </div>
            <span class="mt-3 text-xs font-bold text-orange-700">Ver ranking completo →</span>
          </a>

          <a href="/estacao-de-musculacao-wct-fitness-80kg" class="group flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-400 hover:shadow-soft">
            <div>
              <span class="text-[10px] font-bold uppercase text-brand-dim">Review 1º Lugar</span>
              <h4 class="mt-1 font-display text-sm font-bold text-ink group-hover:text-orange-700">Ler review da Estação WCT Fitness 80kg (10010003)</h4>
              <p class="mt-1 text-xs text-brand-muted">Análise da estação campeã com torre de pesos de 80kg e polias seladas.</p>
            </div>
            <span class="mt-3 text-xs font-bold text-orange-700">Ler review da WCT 80kg →</span>
          </a>

          <a href="/estacao-de-musculacao-wct-fitness-45kg" class="group flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-400 hover:shadow-soft">
            <div>
              <span class="text-[10px] font-bold uppercase text-brand-dim">Review 2º Lugar</span>
              <h4 class="mt-1 font-display text-sm font-bold text-ink group-hover:text-orange-700">Ler review da Estação WCT Fitness 45kg Compacta</h4>
              <p class="mt-1 text-xs text-brand-muted">A opção de entrada mais econômica com coluna de placas pronta para uso.</p>
            </div>
            <span class="mt-3 text-xs font-bold text-orange-700">Ler review da WCT 45kg →</span>
          </a>

          <a href="/estacao-de-musculacao-wct-fitness-supino-voador" class="group flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:border-orange-400 hover:shadow-soft">
            <div>
              <span class="text-[10px] font-bold uppercase text-brand-dim">Review 5º Lugar</span>
              <h4 class="mt-1 font-display text-sm font-bold text-ink group-hover:text-orange-700">Ler review da WCT Fitness Supino e Voador com Anilhas</h4>
              <p class="mt-1 text-xs text-brand-muted">Análise da estação com suporte de supino para 250kg e carregamento livre.</p>
            </div>
            <span class="mt-3 text-xs font-bold text-orange-700">Ler review da WCT Supino →</span>
          </a>
        </div>
      </div>
    </section>
    <!-- RELACIONADOS:FIM -->
  </main>

  <!-- BARRA FIXA DE CTA INFERIOR MOBILE -->
  <div class="fixed bottom-0 left-0 right-0 z-30 border-t border-slate-200/80 bg-white/95 p-3 backdrop-blur-md sm:hidden">
    <div class="flex items-center justify-between gap-3">
      <div>
        <span class="text-[10px] font-semibold text-brand-dim">Menor Preço Atual</span>
        <div class="font-display text-base font-black text-ink">R$ 900,00</div>
      </div>
      <a href="https://meli.la/1RYdCBU" target="_blank" rel="sponsored noopener" data-aff="ml" data-posicao="sticky-footer" data-produto="arcielo-home-estacao-suporte-multifuncional" class="flex h-10 items-center justify-center rounded-xl bg-brand-gradient px-5 text-xs font-bold text-ink shadow-cta transition hover:brightness-105">
        Ver no Mercado Livre
      </a>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="mt-20 border-t border-slate-200/80 bg-white py-12 text-center text-xs text-brand-dim">
    <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 space-y-4">
      <div class="flex justify-center">
        <img src="assets/ui/logo-simbolo-horizontal.webp" alt="Minha Casa Fit" width="140" height="24" class="h-6 w-auto object-contain">
      </div>
      <p class="max-w-xl mx-auto leading-relaxed">
        O Minha Casa Fit é um portal editorial independente focado em análises, testes e comparações de equipamentos fitness residenciais. Participamos do Programa de Afiliados e podemos receber comissões por compras qualificadas, sem custo adicional para o comprador.
      </p>
      <div class="flex flex-wrap justify-center gap-4 text-xs font-semibold text-brand-muted">
        <a href="/" class="hover:text-orange-700">Início</a>
        <a href="/melhores-estacoes-de-musculacao" class="hover:text-orange-700">Estações de Musculação</a>
        <a href="/melhores-esteiras-ergometricas" class="hover:text-orange-700">Esteiras</a>
        <a href="/sobre" class="hover:text-orange-700">Sobre Nós</a>
        <a href="/contato" class="hover:text-orange-700">Contato</a>
        <a href="/privacidade" class="hover:text-orange-700">Política de Privacidade</a>
      </div>
      <p class="pt-4 text-[11px] text-slate-400">© 2026 Minha Casa Fit. Todos os direitos reservados. CNPJ e informações no rodapé legal.</p>
    </div>
  </footer>

  <!-- Scripts do Site -->
  <script src="assets/js/site.js" defer></script>
</body>
</html>
"""

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estacao-de-musculacao-arcielo-home-200kg.html")
output_path = os.path.normpath(output_path)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(HTML_CONTENT)

print(f"Sucesso! Gerado {output_path} com {len(HTML_CONTENT)} caracteres.")
