from PIL import Image, ImageDraw, ImageFont
import os

folder = 'assets/produtos/estacoes-musculacao/wct-fitness-supino-voador-residencial'
out_path = os.path.join(folder, 'og-review.jpg')

# Canvas 1200x630
img = Image.new('RGB', (1200, 630), color='#0F172A')
draw = ImageDraw.Draw(img)

# Gradient background
for y in range(630):
    ratio = y / 630
    r = int(15 + ratio * (30 - 15))
    g = int(23 + ratio * (41 - 23))
    b = int(42 + ratio * (59 - 42))
    draw.line([(0, y), (1200, y)], fill=(r, g, b))

# Left accent bar
draw.rectangle([(0, 0), (16, 630)], fill='#EA580C')

# Paste product image on the right
prod_path = os.path.join(folder, 'produto.webp')
if os.path.exists(prod_path):
    pimg = Image.open(prod_path).convert('RGBA')
    target_h = 520
    ratio = target_h / pimg.height
    target_w = int(pimg.width * ratio)
    if target_w > 540:
        target_w = 540
        ratio = target_w / pimg.width
        target_h = int(pimg.height * ratio)
    pimg = pimg.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    card_x = 1200 - target_w - 60
    card_y = (630 - target_h) // 2
    card = Image.new('RGBA', (target_w + 40, target_h + 40), (255, 255, 255, 240))
    img.paste(card, (card_x - 20, card_y - 20), card)
    img.paste(pimg, (card_x, card_y), pimg)

# Typography on the left
try:
    font_badge = ImageFont.truetype('arialbd.ttf', 20)
    font_title = ImageFont.truetype('arialbd.ttf', 44)
    font_sub = ImageFont.truetype('arial.ttf', 24)
    font_brand = ImageFont.truetype('arialbd.ttf', 26)
except:
    font_badge = ImageFont.load_default()
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_brand = ImageFont.load_default()

# Badge
draw.rectangle([(56, 60), (380, 102)], fill='#EA580C')
draw.text((72, 68), 'REVIEW DE ESPECIALISTA', font=font_badge, fill='#FFFFFF')

# Title lines
draw.text((56, 130), 'Estação WCT Fitness', font=font_title, fill='#FFFFFF')
draw.text((56, 185), 'Supino e Voador', font=font_title, fill='#FF9900')
draw.text((56, 240), 'com Anilhas Livres', font=font_title, fill='#FFFFFF')

# Subtitle / highlights
draw.text((56, 330), '• Suporta até 250 kg no supino', font=font_sub, fill='#CBD5E1')
draw.text((56, 375), '• Banco Reto, Inclinado e Declinado', font=font_sub, fill='#CBD5E1')
draw.text((56, 420), '• Torre com cabos e módulo de pernas', font=font_sub, fill='#CBD5E1')
draw.text((56, 465), '• Carga progressiva com anilhas livres', font=font_sub, fill='#CBD5E1')

# Brand footer
draw.text((56, 545), 'Minha Casa Fit', font=font_brand, fill='#FF9900')
draw.text((250, 548), '|  minhacasafit.com.br', font=font_sub, fill='#64748B')

img.save(out_path, 'JPEG', quality=90)
print(f'Generated {out_path} (1200x630)')
