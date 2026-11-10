# Regras do Projeto: minhacasafit.com.br

## 1. Nicho e público
- Portal independente de reviews, rankings e comparativos de equipamentos fitness residenciais high ticket: esteiras ergométricas, estações de musculação, bikes de spinning, elípticos, halteres e anilhas.
- Público: quem está montando academia em casa e pesquisa no Google antes de comprar. Intenção de fundo de funil (pesquisa comercial e comparativos).
- Monetização: afiliados Mercado Livre e Amazon. Todo link de afiliado usa `rel="sponsored noopener"`, `target="_blank"` e `data-aff="ml|amazon"` + `data-posicao` (o rastreio é feito por `assets/js/site.js` com `dataLayer.push({event})` para o GTM `GTM-MZXKQ2P5`; não usar `onclick` inline nem `gtag()`).

## 2. Identidade visual (Tailwind CDN + `assets/js/tailwind.config.js`)
- Light mode. Fundo `#F8FAFC` (`bg-brand-bg`) com grade sutil e brilhos laranja.
- Cards: `.glass` = `bg-white/80 backdrop-blur-md border border-slate-200/80 rounded-2xl shadow-soft`.
- CTA de afiliado principal: `bg-brand-gradient` (`#FF9900` → `#EA580C`) com texto `text-ink` em negrito e `shadow-cta`. CTA secundário (Amazon ou alternativo): fundo branco com borda `slate-300`.
- Laranja (`#EA580C`): `text-orange-600` só em títulos de 24px ou mais; textos menores, links e kickers em `text-orange-700` (contraste AA).
- Textos: títulos `text-ink` (`#1E293B`), corpo `text-brand-muted` (`#475569`), apoio `text-brand-dim` (`#64748B`).
- Preço, estoque e sucesso: verde esmeralda (`bg-emerald-50`, `border-emerald-200`, `text-emerald-700`).
- Fontes: `font-display` (Montserrat) em títulos e números de destaque; `font-sans` (Inter) no corpo.
- `text-white` só sobre fundo escuro sólido (`bg-ink`, `bg-ink-gradient`, selos e overlays de foto).

## 3. Estrutura de página de review (base: `lp-modelo-review.html`)
1. Header com logo Minha Casa Fit e navegação.
2. Breadcrumbs (Início > Categoria > Produto).
3. H1 com o nome exato do modelo.
4. Card de preço com Mercado Livre (CTA principal) e Amazon (CTA secundário), com data da verificação.
5. **Resumo rápido (TL;DR):** 3 a 5 bullets logo após o hero.
6. Veredito: nota geral 0–10 + nota por critério (estrutura 25%, desempenho 25%, ergonomia 20%, custo-benefício 20%, espaço/ruído/montagem 10%), "Para quem é indicado", "Destaque principal" e "Antes de comprar".
7. **Opiniões reais (E-E-A-T):** fotos e depoimentos de compradores reais, incluindo a crítica mais comum. Nunca inventar depoimento.
8. Bloco "É para você / Não é para você".
9. Prós e contras.
10. Ficha técnica em duas colunas: anúncio rastreado (ML) x fabricante/Amazon.
11. Verificador de espaço (`data-space-checker`) com as medidas reais do produto.
12. Calculadora academia x casa (`data-gym-calc`).
13. Onde comprar (ML x Amazon), alternativas e análise detalhada em H2/H3.
14. **Conclusão com CTA:** o artigo nunca termina solto.
15. FAQ (`details[data-faq]`) idêntico ao `FAQPage` do JSON-LD.
16. Autor, bloco "Leia também" (marcadores `RELACIONADOS:INICIO`/`FIM`), barra fixa de CTA e footer.

## 4. SEO, dados estruturados e conteúdo
- Toda geração de conteúdo DEVE consultar os termos recomendados no NEURONwriter via MCP. Content Score alvo: 85+.
- JSON-LD em `@graph`: `Organization`, `WebSite`, `WebPage`, `Article` (author `Equipe Minha Casa Fit`), `Product` (`brand`, `sku`, `offers` em `AggregateOffer`, `review` com `positiveNotes`/`negativeNotes`), `BreadcrumbList` e `FAQPage`.
- Não usar `aggregateRating` com notas do Mercado Livre ou da Amazon: o Google não aceita avaliações agregadas de outros sites.
- Toda especificação que o anúncio não confirma deve aparecer identificada ("declarado pelo fabricante", "segundo outras lojas"). Todo preço leva a data da verificação.
- Snippet do Google Tag Manager no início do `<head>` e o `<noscript>` logo após `<body>`; scripts locais com `defer`.
- **URLs:** o nome do arquivo e o canonical são a palavra-chave principal, sem prefixo `review-` (ex.: `esteira-marca-modelo.html` → `https://www.minhacasafit.com.br/esteira-marca-modelo`). Arquivos `lp-*` recebem `noindex` pela Vercel; usar só para templates e páginas de campanha.
- **Links internos:** sem `.html` e com barra inicial (ex.: `href="/melhores-esteiras-ergometricas"`).
- **Arquitetura de links e textos âncora (obrigatório em novas páginas):**
  1. *Relevância Contextual (Cluster Puro):* O bloco "Leia também" deve conter estritamente o Hub da categoria e as reviews do mesmo cluster/categoria temática (nunca links de outras categorias ou genéricos).
  2. *Textos Âncora Descritivos:* Todo link interno deve conter a palavra-chave de destino (ex: `ranking das melhores esteiras ergométricas`, `Ler review da [Modelo]`), nunca termos vagos como "clique aqui", "ranking" solto ou "Ler review completa" sem o nome.
  3. *Hub e Spoke:* As reviews (Spokes) devem linkar ativamente de volta para o Ranking (Hub) em pelo menos 6 pontos (breadcrumb, comparativo, callout, CTA, relacionados e footer).
- Ao publicar página nova: adicionar ao `sitemap.xml`, ao `llms.txt` (se for ranking) e ao bloco "Leia também" das páginas da mesma categoria.

## 5. Assets
- `assets/ui/`: logos, favicons, capa e imagem OG (regerar com `python scripts/gerar-assets-ui.py`). Header e rodapé usam `logo-simbolo-horizontal.webp` (transparente); favicons saem do símbolo do `logo.jpg`.
- Antes de publicar: `python scripts/validar-paginas.py` (JSON-LD válido e nenhum asset de `assets/ui/` faltando).
- `assets/produtos/<categoria>/<slug>/`: imagens do produto em WebP (capa 1200px, compradores 600px).
- `assets/js/`: `site.js` (comum), `review-tools.js`, `product-gallery-lightbox.js`, `lazy-hero-video.js`, `home-planner.js`, `buyer-videos.js` (vídeos HLS de compradores, `<button data-hls="...m3u8">`, carregam só no clique).
- Mídias de compradores: fotos baixadas para `assets/produtos/<categoria>/<slug>/comprador-N.webp` (600px); vídeos ficam no CDN do Mercado Livre (`.m3u8`).

## 6. Economia de contexto
- Ler só os arquivos estritamente necessários para a tarefa; priorizar os citados com `@`. Não varrer pastas inteiras sem necessidade.
- Em arquivos grandes, buscar o trecho com Grep e ler só a faixa relevante.
