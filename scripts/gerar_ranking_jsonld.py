import json
import re
from pathlib import Path

ROOT = Path(r"c:\TOP-FITNESS")
OUT_FILE = ROOT / "melhores-estacoes-de-musculacao.html"

from scripts.gerar_ranking_estacoes import PRODUCTS, FAQS

def build_json_ld():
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
            "name": "Melhores Estações de Musculação 2026: Top 6 Residenciais | Minha Casa Fit",
            "description": "Ranking das 6 melhores estações de musculação residenciais de 2026: torre de peso em kg, polias, peck deck, biomecânica, espaço e preço monitorado no Mercado Livre.",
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
            "description": "Ranking das 6 melhores estações de musculação residenciais de 2026: torre de peso em kg, polias, peck deck, biomecânica, espaço e preço monitorado no Mercado Livre.",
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

print("Função JSON-LD montada com sucesso.")
