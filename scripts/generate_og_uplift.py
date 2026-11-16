from PIL import Image, ImageDraw, ImageFont
import os

folder = 'assets/produtos/estacoes-musculacao/uplift-vektor-trio-v-squat-85kg'
out_path = os.path.join(folder, 'og-review.jpg')

# Canvas 1200x630
img = Image.new('RGB', (1200, 630), color='#0F172A')
draw = ImageDraw.Draw(img)

# Gradient / accent glow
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
    # Resize product image to fit right half
    target_h = 520
    ratio = target_h / pimg.height
    target_w = int(pimg.width * ratio)
    if target_w > 540:
        target_w = 540
        ratio = target_w / pimg.width
        target_h = int(pimg.height * ratio)
    pimg = pimg.resize((target_w, target_h), Image.Resampling.LANCZOS)
    # White rounded background card for product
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
draw.rectangle([(60, 60), (330, 100)], fill='#EA580C')
draw.text((75, 70), "REVIEW INDEPENDENTE", fill='#FFFFFF', font=font_badge)

# Title
draw.text((60, 140), "Estação Uplift Vektor", fill='#FFFFFF', font=font_title)
draw.text((60, 195), "Trio V-Squat 85kg", fill='#FF9900', font=font_title)

# Key Specs
specs = [
    "• Módulo exclusivo de agachamento V-Squat",
    "• Torre de 85 kg em placas guiadas",
    "• Estrutura pesada de 230 kg montada",
    "• Três postos integrados de treinamento"
]
y_offset = 280
for spec in specs:
    draw.text((60, y_offset), spec, fill='#CBD5E1', font=font_sub)
    y_offset += 45

# Brand Footer
draw.line([(60, 520), (580, 520)], fill='#334155', width=2)
draw.text((60, 545), "Minha Casa Fit", fill='#FFFFFF', font=font_brand)
draw.text((250, 548), "minhacasafit.com.br", fill='#94A3B8', font=font_sub)

img.save(out_path, format='JPEG', quality=90)
print(f"Generated {out_path} ({img.size[0]}x{img.size[1]})")
