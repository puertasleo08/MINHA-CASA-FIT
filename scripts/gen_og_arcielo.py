from PIL import Image, ImageOps
import os

folder = r'assets/produtos/estacoes-musculacao/arcielo-home-estacao-suporte-multifuncional'
prod_img_path = os.path.join(folder, 'produto.webp')
og_out_path = os.path.join(folder, 'og-review.jpg')

prod_img = Image.open(prod_img_path).convert('RGBA')

# Target 1200x630 with clean background
bg = Image.new('RGB', (1200, 630), (248, 250, 252))

# Resize prod_img maintaining aspect ratio to fit height 560
prod_img.thumbnail((600, 560), Image.Resampling.LANCZOS)
x_pos = 1200 - prod_img.size[0] - 80
y_pos = (630 - prod_img.size[1]) // 2

bg.paste(prod_img, (x_pos, y_pos), prod_img)

bg.save(og_out_path, 'JPEG', quality=90)
print('Generated og-review.jpg successfully:', og_out_path, os.path.getsize(og_out_path), 'bytes')
