"""Gera favicons, símbolo do header, capa WebP e imagem Open Graph a partir de assets/ui.

Fontes: logo.jpg (logo completo em fundo branco) e capa.jpg.
O favicon sai do símbolo recortado do logo.jpg: o favicon.jpg tem o xadrez de
"transparência" gravado nos pixels e apareceria quadriculado na aba.

Uso: python scripts/gerar-assets-ui.py
"""
from pathlib import Path

from PIL import Image, ImageOps

UI = Path(__file__).resolve().parent.parent / "assets" / "ui"
WHITE_THRESHOLD = 235


def mascara(img):
    return ImageOps.grayscale(img).point(lambda p: 255 if p < WHITE_THRESHOLD else 0)


def bbox_nao_branco(img, limite_y=None):
    mask = mascara(img)
    if limite_y:
        mask = mask.crop((0, 0, mask.width, limite_y))
    return mask.getbbox()


def fim_do_simbolo(img):
    """Primeira linha toda branca abaixo do topo do desenho: separa o símbolo do nome."""
    mask = mascara(img)
    topo = mask.getbbox()[1]
    for y in range(topo, img.height):
        if mask.crop((0, y, img.width, y + 1)).getbbox() is None:
            return y
    return img.height


def branco_para_alpha(img, piso=14):
    """Fundo branco vira transparência ("cor para alfa"): sobre fundo claro a aparência não muda."""
    px = []
    dados = img.convert("RGB").tobytes()
    for r, g, b in zip(dados[0::3], dados[1::3], dados[2::3]):
        a = max(255 - r, 255 - g, 255 - b)
        if a < piso:
            px.append((0, 0, 0, 0))
            continue
        f = 255 / a
        px.append((round(255 - (255 - r) * f), round(255 - (255 - g) * f), round(255 - (255 - b) * f), a))
    out = Image.new("RGBA", img.size)
    out.putdata(px)
    return out


def quadrado(img, pad_ratio=0.08, fundo=(255, 255, 255)):
    lado = int(max(img.size) * (1 + pad_ratio * 2))
    tela = Image.new("RGB", (lado, lado), fundo)
    tela.paste(img, ((lado - img.width) // 2, (lado - img.height) // 2))
    return tela


def main():
    logo = Image.open(UI / "logo.jpg").convert("RGB")

    simbolo_recorte = logo.crop(bbox_nao_branco(logo, limite_y=fim_do_simbolo(logo)))
    largura = round(simbolo_recorte.width * 112 / simbolo_recorte.height)
    branco_para_alpha(simbolo_recorte.resize((largura, 112), Image.LANCZOS)).save(
        UI / "logo-simbolo-horizontal.webp", quality=92
    )

    simbolo = quadrado(simbolo_recorte)
    simbolo.resize((256, 256), Image.LANCZOS).save(UI / "logo-simbolo.webp", quality=92)
    simbolo.resize((32, 32), Image.LANCZOS).save(UI / "favicon-32.png", optimize=True)
    simbolo.resize((180, 180), Image.LANCZOS).save(UI / "apple-touch-icon.png", optimize=True)
    simbolo.resize((512, 512), Image.LANCZOS).save(UI / "icon-512.png", optimize=True)

    logo_full = quadrado(logo.crop(bbox_nao_branco(logo)), pad_ratio=0.04)
    logo_full.resize((512, 512), Image.LANCZOS).save(UI / "logo-minha-casa-fit.webp", quality=90)
    logo_full.resize((512, 512), Image.LANCZOS).save(UI / "logo-minha-casa-fit.png", optimize=True)

    capa = Image.open(UI / "capa.jpg").convert("RGB")
    capa.save(UI / "capa-home.webp", quality=82, method=6)
    ImageOps.fit(capa, (1200, 630), Image.LANCZOS, centering=(0.5, 0.45)).save(
        UI / "og-minha-casa-fit.jpg", quality=85, optimize=True, progressive=True
    )

    for nome in sorted(p.name for p in UI.iterdir() if p.is_file()):
        print(nome, (UI / nome).stat().st_size, "bytes")


if __name__ == "__main__":
    main()
