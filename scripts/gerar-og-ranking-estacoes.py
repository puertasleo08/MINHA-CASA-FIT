from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"c:\TOP-FITNESS")
pasta = ROOT / "assets" / "produtos" / "estacoes-musculacao"
F = "C:/Windows/Fonts/"

W, H = 1200, 630
og = Image.new("RGB", (W, H), "#0F172A")
grad = Image.new("RGB", (W, H), "#1E293B")
mask = Image.linear_gradient("L").rotate(90).resize((W, H))
og = Image.composite(og, grad, mask)
brilho = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(brilho).ellipse((700, -250, 1350, 400), fill=(234, 88, 12, 120))
og.paste(brilho.filter(ImageFilter.GaussianBlur(120)), (0, 0), brilho.filter(ImageFilter.GaussianBlur(120)))

# Product image
foto_path = pasta / "wct-fitness-10010003-80kg" / "produto.webp"
img = Image.open(foto_path).convert("RGB")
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

d.text((60, 165), "RANKING 2026", font=ImageFont.truetype(F + "segoeuib.ttf", 26), fill="#FDBA74")
fonte = ImageFont.truetype(F + "seguibl.ttf", 52)
d.text((60, 205), "Melhores Estações", font=fonte, fill="#FFFFFF")
d.text((60, 265), "de Musculação", font=fonte, fill="#FFFFFF")
d.text((60, 345), "Top 6 Modelos Residenciais Testados & Avaliados", font=ImageFont.truetype(F + "segoeui.ttf", 26), fill="#CBD5E1")

d.rounded_rectangle((60, 420, 480, 530), 22, fill="#EA580C")
d.text((85, 438), "GUIA DE COMPRA COMPLETO", font=ImageFont.truetype(F + "segoeuib.ttf", 20), fill="#FFFFFF")
d.text((85, 472), "Torres de 45kg a 204kg • Custo-Benefício", font=ImageFont.truetype(F + "segoeui.ttf", 18), fill="#FED7AA")

og.save(pasta / "og-ranking.jpg", "JPEG", quality=90)
print("Saved og-ranking.jpg (1200x630)")

# Now capa-ranking.webp (1200x670)
W_c, H_c = 1200, 670
capa = Image.new("RGB", (W_c, H_c), "#0F172A")
grad_c = Image.new("RGB", (W_c, H_c), "#1E293B")
mask_c = Image.linear_gradient("L").rotate(90).resize((W_c, H_c))
capa = Image.composite(capa, grad_c, mask_c)
brilho_c = Image.new("RGBA", (W_c, H_c), (0, 0, 0, 0))
ImageDraw.Draw(brilho_c).ellipse((650, -200, 1300, 450), fill=(234, 88, 12, 130))
capa.paste(brilho_c.filter(ImageFilter.GaussianBlur(130)), (0, 0), brilho_c.filter(ImageFilter.GaussianBlur(130)))

alvo_h_c = 600
img_c = Image.open(foto_path).convert("RGB")
img_c = img_c.resize((round(img_c.width * alvo_h_c / img_c.height), alvo_h_c), Image.LANCZOS)
if img_c.width > 500:
    x = (img_c.width - 500) // 2
    img_c = img_c.crop((x, 0, x + 500, alvo_h_c))
masc_c = Image.new("L", img_c.size, 0)
ImageDraw.Draw(masc_c).rounded_rectangle((0, 0, *img_c.size), 32, fill=255)
capa.paste(img_c, (W_c - img_c.width - 50, 35), masc_c)

d_c = ImageDraw.Draw(capa)
d_c.text((70, 150), "GUIA ESPECIALIZADO", font=ImageFont.truetype(F + "segoeuib.ttf", 24), fill="#FB923C")
d_c.text((70, 195), "Melhores Estações", font=ImageFont.truetype(F + "seguibl.ttf", 54), fill="#FFFFFF")
d_c.text((70, 260), "de Musculação 2026", font=ImageFont.truetype(F + "seguibl.ttf", 54), fill="#FF9900")
d_c.text((70, 350), "Análise técnica de 6 aparelhos residenciais:", font=ImageFont.truetype(F + "segoeui.ttf", 24), fill="#E2E8F0")
d_c.text((70, 390), "Carga de torre, estabilidade, espaço e biomecânica.", font=ImageFont.truetype(F + "segoeui.ttf", 22), fill="#94A3B8")

capa.save(pasta / "capa-ranking.webp", "WEBP", quality=92)
print("Saved capa-ranking.webp (1200x670)")
