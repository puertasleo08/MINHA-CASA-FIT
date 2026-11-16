# Regras do Projeto: minhacasafit.com.br

## 1. Nicho, público e monetização
- Portal independente de reviews, rankings e comparativos de equipamentos fitness residenciais high ticket: esteiras ergométricas, estações de musculação, bikes de spinning, elípticos, halteres e anilhas.
- Público: quem está montando academia em casa e pesquisa no Google antes de comprar. Intenção comercial / fundo de funil.
- Monetização: afiliados Mercado Livre e Amazon. Todo link de afiliado usa `rel="sponsored noopener"`, `target="_blank"`, `data-aff="ml|amazon"` e `data-posicao` (rastreio via `assets/js/site.js` com `dataLayer.push({event})` para o GTM `GTM-MZXKQ2P5`; não usar `onclick` inline nem `gtag()`).

## 2. Build estático de Tailwind CSS e identidade visual
- **Zero CDN em produção:** NUNCA usar `<script src="https://cdn.tailwindcss.com"></script>` em nenhuma página. Carregar exclusivamente `<link rel="stylesheet" href="assets/css/style.css">` compilado e minificado.
- Sempre que novas classes do Tailwind forem adicionadas em páginas novas ou editadas, atualizar o build rodando `npm run build:css` (`tailwindcss -i ./src/input.css -o ./assets/css/style.css --minify`, configurado em `tailwind.config.js` e `src/input.css`).
- Light mode: fundo `#F8FAFC` (`bg-brand-bg`) com grade sutil e brilhos laranja.
- Cards: `.glass` = `bg-white/80 backdrop-blur-md border border-slate-200/80 rounded-2xl shadow-soft`.
- CTA principal: `bg-brand-gradient` (`#FF9900` → `#EA580C`) com `text-ink` em negrito e `shadow-cta`. CTA secundário: fundo branco com borda `slate-300`.
- Contraste AA no laranja: `text-orange-600` apenas em títulos ≥24px; textos menores, links e kickers em `text-orange-700`.
- Tipografia e cores: títulos `text-ink` (`#1E293B`), corpo `text-brand-muted` (`#475569`), apoio `text-brand-dim` (`#64748B`), preço/estoque em verde esmeralda (`bg-emerald-50`, `border-emerald-200`, `text-emerald-700`). `font-display` (Montserrat) em títulos/números; `font-sans` (Inter) no corpo. `text-white` só sobre fundo escuro sólido (`bg-ink`, `bg-ink-gradient`, selos e overlays).

## 3. E-E-A-T, autoria real e Schema JSON-LD
- **Autoria única e padronizada:** **Leonardo Puertas** (Fundador e Especialista Fitness), com a foto `assets/ui/autor.jpg` na Author Box (`<!-- AUTOR -->`, sem duplicar o comentário) e link para `/autor`. **Nunca** usar `"Equipe Minha Casa Fit"` como autor.
- No JSON-LD em `@graph` (`Organization`, `WebSite`, `WebPage`, `Article`, `Product`, `BreadcrumbList`, `FAQPage`), tanto `Article.author` quanto **TODOS** os nós `Product.review.author` (inclusive múltiplos produtos dentro de rankings) devem apontar estritamente para:
  ```json
  "author": {
    "@type": "Person",
    "name": "Leonardo Puertas",
    "url": "https://www.minhacasafit.com.br/autor",
    "sameAs": ["https://www.linkedin.com/in/leonardo-puertas-033545444/"]
  }
  ```
- Não usar `aggregateRating` com notas do Mercado Livre ou Amazon.
- Especificações não confirmadas pelo anúncio devem aparecer identificadas ("declarado pelo fabricante", "segundo outras lojas"). Todo preço exibe a data da última verificação.

## 4. Fontes e Referências Técnicas (Outbound Links de Autoridade)
- Toda página de review e ranking deve conter um bloco discreto **"Fontes e Referências Técnicas"** (`#fontes`, logo após a análise/conclusão e antes do `#faq`) com links externos limpos (`target="_blank" rel="noopener"`, **sem** `rel="sponsored"`) para fontes oficiais reais:
  - Normas de segurança e área livre de esteiras: **ISO 20957-6:2021** (`https://www.iso.org/standard/80969.html`) e **ASTM F2115** (`https://store.astm.org/f2115-19.html`).
  - Diretrizes de atividade física da **OMS**: **WHO Guidelines on Physical Activity and Sedentary Behaviour** (`https://www.who.int/publications/i/item/9789240015128`).
  - Fichas técnicas oficiais dos anúncios monitorados, manuais e especificações dos fabricantes/importadores.

## 5. Desambiguação de cabeçalhos, semântica (NeuronWriter 85+) e estrutura obrigatória
- Consultar sempre o MCP do NeuronWriter antes de redigir conteúdo, mirando **Content Score 85+** (validar com `python scripts/_nw_extract.py` + `evaluate-content`).
- Evitar canibalização semântica nos H2 e H3: iniciar cabeçalhos estratégicos diretamente com a palavra-chave de intenção comercial (ex.: `Ficha técnica da [Produto]`, `Onde comprar a [Produto]`, `Prós e contras da [Produto]`).
- Toda review (base: `lp-modelo-review.html`) deve conter obrigatoriamente todas estas seções:
  1. Header + Breadcrumbs (`Início > Categoria > Produto`) + Hero com H1 exato, card de preço (ML + Amazon) e mídia principal.
  2. `#resumo` — Resumo rápido (TL;DR com 3 a 5 bullets).
  3. `#veredito` — Nota 0–10 + critérios ponderados (estrutura 25%, desempenho 25%, ergonomia 20%, custo-benefício 20%, espaço/ruído/montagem 10%), "Para quem é indicado", "Destaque principal" e "Antes de comprar".
  4. `#compradores` — Opiniões reais (E-E-A-T): fotos/vídeos de compradores reais e crítica mais comum. Nunca inventar depoimento.
  5. `#perfil` — Abas "É para você / Não é para você".
  6. `#pros-contras` — Pontos fortes e limitações.
  7. `#especificacoes` — Ficha técnica comparada em duas colunas (anúncio rastreado ML × fabricante/Amazon).
  8. `#espaco` — Simulador funcional (`data-space-checker`) com medidas reais do produto.
  9. `#economia` — Calculadora funcional academia × casa (`data-gym-calc`).
  10. `#historico` — Gráfico funcional de histórico de preço (`data-price-history`).
  11. `#precos` — Onde comprar (ML × Amazon) e alternativas da categoria.
  12. `#outros-modelos` — Outros modelos da faixa de preço para comparar.
  13. `#analise` — Análise profunda em H2/H3 cobrindo desempenho, estrutura, ergonomia, ruído/apartamento, **consumo elétrico estimado** e **manutenção/lubrificação**.
  14. `#conclusao` — Card escuro de conclusão com CTA final (o artigo nunca termina solto).
  15. `#fontes` — Bloco de Fontes e Referências Técnicas.
  16. `#faq` — FAQ (`details[data-faq]`) com texto idêntico ao `FAQPage` do JSON-LD.
  17. Author Box (`<!-- AUTOR -->`), bloco "Leia também" (`RELACIONADOS:INICIO`/`FIM`), barra fixa de CTA e footer.

## 6. Otimização de LCP, meta tags e mídias
- Mídia de destaque no Hero: priorizar o player de vídeo real/demonstração ou imagem oficial com `fetchpriority="high"` e `<link rel="preload" as="image" ... fetchpriority="high">` correspondente no `<head>`.
- Miniaturas da galeria do topo devem usar **imagens oficiais do catálogo** (extraídas via Firecrawl ou fornecidas manualmente), **sem duplicar** as fotos da seção `#compradores`.
- **CLS zero:** informar `width` e `height` explícitos em **todas** as tags `<img>`.
- Snippet do Google Tag Manager no início do `<head>` e `<noscript>` logo após `<body>`; scripts locais com `defer`.

## 7. Silos temáticos, interligação interna e prevenção de 404
- **URLs e links:** arquivo e canonical com a palavra-chave principal, sem prefixo `review-` (ex.: `esteira-marca-modelo.html` → `https://www.minhacasafit.com.br/esteira-marca-modelo`). Links internos sem `.html` e com barra inicial (`/melhores-esteiras-ergometricas`). Arquivos `lp-*` recebem `noindex` pela Vercel.
- **Arquitetura Hub & Spoke:** toda review (Spoke) linka para o Ranking da sua categoria (Hub) em pelo menos 6 pontos (breadcrumb, comparativo, callout, CTA, relacionados e footer) e recebe link de volta do Hub, mantendo **preços, datas de verificação e ficha técnica 100% sincronizados** entre Ranking e Review.
- **Silo puro e âncoras descritivas:** o bloco "Leia também" e links in-content devem apontar apenas para páginas do mesmo silo temático, usando palavras-chave descritivas no texto âncora (ex.: `ranking das melhores esteiras ergométricas`, `Ler review da [Modelo]`), nunca âncoras vagas ("clique aqui", "Ver análise completa", "ranking" isolado).
- **Regra Anti-404:** **NUNCA** inserir `<a href="/...">` apontando para categorias, reviews ou guias cujo arquivo `.html` ainda não exista fisicamente no repositório. Usar container não-clicável com badge discreta `"Em breve"` até a publicação da página.
- Ao publicar página nova: atualizar `sitemap.xml`, `llms.txt` (se for ranking) e o bloco "Leia também" das páginas do mesmo silo.

## 8. Assets e validação
- `assets/ui/`: logos, favicons, capa e OG (regerar com `python scripts/gerar-assets-ui.py`). Header e footer usam `logo-simbolo-horizontal.webp`.
- `assets/produtos/<categoria>/<slug>/`: imagens em WebP (capa 1200px, compradores 600px). Vídeos de compradores ficam no CDN do Mercado Livre (`.m3u8`, carregados no clique via `buyer-videos.js`).
- Antes de publicar: rodar `python scripts/validar-paginas.py` (JSON-LD válido, FAQ idêntico ao JSON-LD, zero links 404 pendentes e assets existentes) e `npm run build:css` se houver novas classes Tailwind.

## 9. Economia de contexto
- Ler apenas os arquivos estritamente necessários para a tarefa; priorizar os citados com `@` e usar buscas pontuais antes de abrir arquivos longos.
