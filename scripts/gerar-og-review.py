"""Gera a imagem Open Graph (1200x630) de uma review: foto do produto, título, destaques e nota.

Uso: python scripts/gerar-og-review.py <categoria> <slug> "Linha 1|Linha 2" "destaques" "9,3" <foto.webp>
Saída: assets/produtos/<categoria>/<slug>/og-review.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
categoria, slug, titulo, subtitulo, nota, foto = sys.argv[1:7]
pasta = ROOT / "assets" / "produtos" / categoria / slug
F = "C:/Windows/Fonts/"

W, H = 1200, 630
og = Image.new("RGB", (W, H), "#0F172A")
grad = Image.new("RGB", (W, H), "#1E293B")
mask = Image.linear_gradient("L").rotate(90).resize((W, H))
og = Image.composite(og, grad, mask)
brilho = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(brilho).ellipse((700, -250, 1350, 400), fill=(234, 88, 12, 120))
og.paste(brilho.filter(ImageFilter.GaussianBlur(120)), (0, 0), brilho.filter(ImageFilter.GaussianBlur(120)))

img = Image.open(pasta / foto).convert("RGB")
alvo_h = 560
img = img.resize((round(img.width * alvo_h / img.height), alvo_h), Image.LANCZOS)
if img.width > 470:
    x = (img.width - 470) // 2
    img = img.crop((x, 0, x + 470, alvo_h))
masc = Image.new("L", img.size, 0)
ImageDraw.Draw(masc).rounded_rectangle((0, 0, *img.size), 28, fill=255)
og.paste(img, (W - img.width - 40, 35), masc)

d = ImageDraw.Draw(og)
logo = Image.open(ROOT / "assets" / "ui" / "logo-simbolo-horizontal.webp").convert("RGBA")
logo = logo.resize((round(logo.width * 56 / logo.height), 56), Image.LANCZOS)
og.paste(logo, (60, 52), logo)
d.text((60 + logo.width + 14, 52), "MINHA CASA", font=ImageFont.truetype(F + "segoeuib.ttf", 24), fill="#FFFFFF")
d.text((60 + logo.width + 14, 76), "FIT", font=ImageFont.truetype(F + "seguibl.ttf", 30), fill="#FF7A1A")

d.text((60, 165), "REVIEW 2026", font=ImageFont.truetype(F + "segoeuib.ttf", 26), fill="#FDBA74")
fonte = ImageFont.truetype(F + "seguibl.ttf", 58)
y = 205
for linha in titulo.split("|"):
    d.text((60, y), linha, font=fonte, fill="#FFFFFF")
    y += 70
d.text((60, y + 14), subtitulo, font=ImageFont.truetype(F + "segoeui.ttf", 28), fill="#CBD5E1")

d.rounded_rectangle((60, 470, 300, 570), 22, fill="#EA580C")
d.text((84, 478), nota, font=ImageFont.truetype(F + "seguibl.ttf", 64), fill="#FFFFFF")
d.text((200, 500), "NOTA\n/10", font=ImageFont.truetype(F + "segoeuib.ttf", 22), fill="#FFEDD5", spacing=2)

og.save(pasta / "og-review.jpg", quality=86, optimize=True, progressive=True)
print("ok", pasta / "og-review.jpg")
