"""Aplica os campos de Merchant Listings (validFrom, hasMerchantReturnPolicy, shippingDetails)
no nó 'offers' do Schema Product em todas as páginas indexáveis e templates.
"""
import glob
import json
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def get_pub_date(content):
    m = re.search(r'"datePublished":\s*"([^"]+)"', content)
    if m:
        return m.group(1)[:10]
    return "2026-11-06"

def enrich_offer(offer, pub_date):
    if 'validFrom' not in offer:
        offer['validFrom'] = pub_date

    offer['hasMerchantReturnPolicy'] = {
        "@type": "MerchantReturnPolicy",
        "applicableCountry": "BR",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
        "merchantReturnDays": 30,
        "returnMethod": "https://schema.org/ReturnByMail",
        "returnFees": "https://schema.org/FreeReturn"
    }

    offer['shippingDetails'] = {
        "@type": "OfferShippingDetails",
        "shippingRate": {
            "@type": "MonetaryAmount",
            "value": "0.00",
            "currency": "BRL"
        },
        "shippingDestination": {
            "@type": "DefinedRegion",
            "addressCountry": "BR"
        }
    }
    return offer

def process_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', content, re.S)
    if not m:
        return 0

    try:
        data = json.loads(m.group(2))
    except Exception as e:
        print(f"Erro ao ler JSON em {file_path.name}: {e}")
        return 0

    graph = data.get("@graph", [data])
    product_nodes = [node for node in graph if node.get("@type") == "Product"]
    if not product_nodes:
        return 0

    pub_date = get_pub_date(content)
    if file_path.name == "lp-modelo-review.html":
        pub_date = "{{DATA_PUB}}"

    count = 0
    for p in product_nodes:
        offers = p.get("offers")
        if not offers:
            continue
        if isinstance(offers, dict):
            if offers.get("@type") == "AggregateOffer" and "offers" in offers:
                for sub_off in offers["offers"]:
                    enrich_offer(sub_off, pub_date)
                    count += 1
            else:
                enrich_offer(offers, pub_date)
                count += 1
        elif isinstance(offers, list):
            for off in offers:
                enrich_offer(off, pub_date)
                count += 1

    new_json_str = json.dumps(data, indent=2, ensure_ascii=False)
    # Replace in content
    new_content = content[:m.start(2)] + "\n" + new_json_str + "\n" + content[m.end(2):]

    # Write with retry in case of file locks
    for attempt in range(5):
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            break
        except PermissionError:
            time.sleep(0.5)

    return count

if __name__ == "__main__":
    total_files = 0
    total_offers = 0
    for page in sorted(ROOT.glob("*.html")):
        if page.name in ["404.html"]:
            continue
        c = process_file(page)
        if c > 0:
            total_files += 1
            total_offers += c
            print(f"Atualizado {page.name}: {c} oferta(s)")
    print(f"\nConcluído: {total_files} arquivos atualizados com {total_offers} nós Offer enriquecidos.")
