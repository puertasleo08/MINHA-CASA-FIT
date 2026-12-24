"""Padrão para rankings de bikes. Renderiza HTML estático com abas e galeria do site.js.

Use os mesmos dados datados na tabela, no card e no Offer. Vendas são do
produto, nunca da loja. Mantenha fotos de compradores separadas da capa.
"""
from decimal import Decimal
from html import escape
from PIL import Image


def image(path, alt, classes, hero=False):
    with Image.open(path) as src:
        width, height = src.size
    loading = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return f'<img src="{escape(path)}" alt="{escape(alt)}" width="{width}" height="{height}" {loading} class="{classes}">'


def affiliate(product, position):
    return f'''<a href="{product['url']}" data-aff="ml" data-produto="{product['id']}" data-posicao="{position}" rel="sponsored noopener" target="_blank" class="btn-shine inline-flex min-h-12 items-center justify-center rounded-xl bg-brand-gradient px-5 py-3 font-extrabold text-ink shadow-cta">Ver no Mercado Livre ↗</a>'''


def tabs(product):
    key = product['id']
    controls, panels = [], []
    labels = ('Ficha técnica', 'Prós e alertas', 'Preço e compra')
    for i, (label, bullets) in enumerate(zip(labels, product['panels'], strict=True)):
        tab = f'{key}-tab-{i}'
        panel = f'{key}-painel-{i}'
        controls.append(f'''<button type="button" id="{tab}" role="tab" aria-label="{label}" aria-controls="{panel}" aria-selected="{str(i == 0).lower()}" tabindex="{-1 if i else 0}" class="min-h-12 rounded-xl border border-slate-300 px-1 py-2 text-xs font-extrabold text-brand-muted hover:border-orange-500 aria-selected:border-ink aria-selected:bg-ink aria-selected:text-white sm:text-sm">{escape(label)}</button>''')
        items = ''.join(f'<li>{escape(b)}</li>' for b in bullets)
        panels.append(f'''<div role="tabpanel" tabindex="0" id="{panel}" aria-labelledby="{tab}" class="rounded-xl border border-slate-200 border-l-4 border-l-orange-500 bg-white p-4 text-sm leading-relaxed text-brand-muted"{" hidden" if i else ""}>
        <ul class="list-disc space-y-1 pl-5 marker:text-orange-700">{items}</ul>
      </div>''')
    return f'''<div data-tabs="{key}" class="mt-5 space-y-2">
      <div role="tablist" aria-label="Ficha técnica, prós e alertas, preço e compra de {escape(product['name'])}" class="grid grid-cols-3 gap-1 sm:gap-2">
        {chr(10).join(controls)}
      </div>
      {chr(10).join(panels)}
    </div>'''


def comments(product):
    quotes = product.get('comments', [])
    if not quotes:
        return ''
    def quote(text):
        return f'<blockquote class="rounded-xl border-l-4 border-orange-500 bg-slate-50 p-4 text-sm leading-relaxed text-ink"><p class="whitespace-pre-line">“{escape(text)}”</p></blockquote>'
    more = ''
    if len(quotes) > 1:
        extra = chr(10).join(quote(text) for text in quotes[1:])
        more = f"""<details class="group">
        <summary class="cursor-pointer py-3 font-bold text-orange-700">
          <span class="group-open:hidden">Ler mais {len(quotes)-1} comentários</span>
          <span class="hidden group-open:inline">Recolher comentários</span>
        </summary>
        <div class="grid gap-3">{extra}</div>
      </details>"""
    return f"""<section id="opinioes-{product['id']}" class="mt-6 scroll-mt-24 border-t border-slate-200 pt-5" aria-label="Comentários sobre {escape(product['name'])}">
      <h3 class="mb-3 font-display font-bold">Comentários de clientes do Mercado Livre</h3>
      {quote(quotes[0])}
      {more}
    </section>"""


def gallery(product):
    if not product.get('media'):
        return ''
    key, name = product['id'], escape(product['name'])
    slides = []
    desktop_width = "lg:w-[28%]" if len(product["media"]) > 3 else "lg:w-2/5"
    for path, caption in product['media']:
        if path.endswith('.m3u8'):
            content = f'''<button type="button" data-hls="{escape(path)}" data-produto="{key}" aria-label="Reproduzir vídeo de comprador de {name}" class="h-full w-full bg-ink font-bold text-white hover:bg-slate-700"><span aria-hidden="true" class="mb-2 block text-3xl text-amber-400">▶</span>Vídeo de comprador</button>'''
        else:
            content = image(path, product['name'] + ' — ' + caption, 'h-full w-full object-contain')
        slides.append(f'<div class="h-64 w-4/5 shrink-0 snap-start overflow-hidden rounded-xl bg-slate-900 sm:w-2/5 {desktop_width}">{content}</div>')
    controls = ''.join(f'<button type="button" class="h-11 w-11 rounded-full border border-slate-300 text-xl hover:bg-orange-50" data-slider-{direction}="midia-{key}" aria-controls="midia-{key}" aria-label="{label} de {name}">{arrow}</button>' for direction, label, arrow in [('prev','Mídia anterior','←'),('next','Próxima mídia','→')])
    return f'''<div class="mb-3 mt-5 flex items-center justify-between gap-2">
      <h3 class="font-display font-bold">Registros de compradores</h3><div class="flex gap-1">{controls}</div>
    </div>
    <div id="midia-{key}" role="region" aria-label="Galeria de {name}" tabindex="0" class="flex snap-x snap-mandatory gap-3 overflow-x-auto pb-3">
      {chr(10).join(slides)}
    </div>'''


def display_price(product):
    if product.get('price') is None:
        return 'A confirmar'
    amount = format(Decimal(product['price']), ',.2f')
    return 'R$ ' + amount.translate(str.maketrans('.,', ',.'))


def card(product, rank, date):
    p = product
    has_sales = p['sales'].startswith('+')
    has_rating = p['rating'][0].isdigit()
    sales_icon = '🔥' if has_sales else 'ⓘ'
    rating_icon = '⭐' if has_rating else '☆'
    rating = escape(p['rating'].replace(' de 5', '/5'))
    warning = p['specs']['Roda de inércia'] == 'A confirmar'
    specs = []
    for label, value in p['specs'].items():
        alert = warning and label == 'Roda de inércia'
        style = ' class="bike-alert bike-pulse"' if alert else ''
        icon = '<span aria-hidden="true">⚠️ </span>' if alert else ''
        specs.append(f'<div{style}><dt>{escape(label)}</dt><dd>{icon}{escape(value)}</dd></div>')
    pulse = '' if warning else ' bike-pulse'
    source_date = p.get('social_date',date)
    price_date = f' · {date}' if source_date != date else ''
    return f'''
<article id="{p['id']}" class="glass mt-8 scroll-mt-24 p-4 sm:p-6 md:p-8">
  <div class="grid items-center gap-5 md:grid-cols-3">
    <!-- Catálogo: {p['source']} -->
    {image(p['cover'],p['name'],'h-52 w-full object-contain md:h-80')}
    <div class="space-y-4 md:col-span-2">
      <div>
        <p class="text-xs font-extrabold uppercase tracking-wider text-orange-700">#{rank} · {escape(p['badge'])}</p>
        <h2 class="mt-1 font-display text-2xl font-black md:text-3xl">{escape(p['name'])}</h2>
      </div>
      <div class="bike-offer">
        <div class="bike-price{pulse if not has_sales else ''}">
          <span><span aria-hidden="true">🏷️</span> {escape(p['condition'])}{price_date}</span>
          <strong>{display_price(p)}</strong>
        </div>
        <div class="bike-sales{pulse if has_sales else ''}{'' if has_sales else ' bike-pending'}">
          <span>Vendas do produto</span>
          <strong><span aria-hidden="true">{sales_icon}</span> {escape(p['sales'])}</strong>
        </div>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <span class="bike-rating{'' if has_rating else ' bike-unrated'}"><span aria-hidden="true">{rating_icon}</span> {rating}</span>
        <span class="rounded-lg bg-ink px-3 py-2 text-xs font-bold text-white">Mercado Livre · {source_date}</span>
      </div>
      <dl class="bike-specs grid grid-cols-2 gap-2 lg:grid-cols-4">{''.join(specs)}</dl>
      {affiliate(p, 'ranking-'+str(rank))}
    </div>
  </div>
  {tabs(p)}
  {p.get('gallery_html') or gallery(p)}
  {comments(p)}
</article>
'''


def comparison(products):
    rows = []
    for i,p in enumerate(products,1):
        rows.append(f'''<tr class="border-t border-slate-200">
      <th scope="row" class="p-3"><a href="#{p['id']}" class="font-bold text-orange-700 underline">{i}. {escape(p['name'])}</a></th>
      <td class="p-3 font-bold text-emerald-800">{display_price(p)}<small class="block">{escape(p['condition'])}</small></td>
      <td class="p-3"><span class="inline-block rounded-lg border border-orange-300 bg-ink px-2 py-1 text-xs font-bold text-white">{escape(p['sales'])}</span></td>
      <td class="p-3">{escape(p['specs']['Roda de inércia'])}</td>
      <td class="p-3">{escape(p['specs']['Resistência'])}</td>
      <td class="p-3">{escape(p['specs']['Peso máx.'])}</td>
    </tr>''')
    return f'''<div class="glass overflow-x-auto" tabindex="0" role="region" aria-label="Tabela de modelos">
  <table class="w-full min-w-[740px] text-left text-sm">
    <caption class="sr-only">Preços, vendas, roda de inércia e limite de peso</caption>
    <thead class="bg-ink text-white"><tr>
      <th scope="col" class="p-3">Modelo</th><th scope="col" class="p-3">Preço</th>
      <th scope="col" class="p-3">Vendas ML</th><th scope="col" class="p-3">Roda</th><th scope="col" class="p-3">Resistência</th><th scope="col" class="p-3">Peso máx.</th>
    </tr></thead>
    <tbody>{chr(10).join(rows)}</tbody>
  </table>
</div>'''
