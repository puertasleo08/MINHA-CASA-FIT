with open("melhores-estacoes-de-musculacao.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
articles = re.findall(r'<article id="([^"]+)"', text)
print("Articles found in Hub:", articles)
