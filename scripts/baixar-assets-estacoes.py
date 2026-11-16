import os
import urllib.request
from pathlib import Path

BASE_DIR = Path(r"c:\TOP-FITNESS\assets\produtos\estacoes-musculacao")
BASE_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

PRODUCTS = {
    "wct-fitness-10010003-80kg": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_862122-MLA109741238527_032026-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_858302-MLA111545007559_052026-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_646681-MLA110596660342_052026-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_694774-MLA73288325964_122023-F.webp"),
            ("comprador-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_744491-MLA73553674262_122023-F.webp"),
            ("comprador-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_992040-MLA74421284642_022024-F.webp"),
            ("comprador-4.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_620131-MLA74421284640_022024-F.webp"),
        ]
    },
    "wct-fitness-10010006-45kg": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_921183-MLA99990715977_112025-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_753578-MLA113628768463_062026-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_960428-MLA110596885456_052026-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_981711-MLA71032140203_082023-F.webp"),
            ("comprador-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_954498-MLA71032011775_082023-F.webp"),
            ("comprador-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_716032-MLA71482483831_092023-F.webp"),
            ("comprador-4.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_708734-MLA75772794563_042024-F.webp"),
        ]
    },
    "wct-fitness-10010007-multiestacao-204kg": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_827652-MLA99498065400_112025-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_874039-MLA106966062400_022026-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_905152-MLA107650810745_022026-F.webp"),
            ("produto-4.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_642202-MLU75358482619_032024-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_767411-MLA84001654363_042025-F.webp"),
            ("comprador-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_939259-MLA84001750665_042025-F.webp"),
            ("comprador-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_821476-MLA89285686934_082025-F.webp"),
        ]
    },
    "uplift-vektor-trio-v-squat-85kg": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_927132-MLA99471179300_112025-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_663130-MLA96742433537_102025-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_893010-MLA96294347890_102025-F.webp"),
            ("produto-4.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_695655-MLA96294517020_102025-F.webp"),
            ("produto-5.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_663822-MLA96293761936_102025-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_963048-MLA120301030119_102026-F.webp"),
        ]
    },
    "wct-fitness-supino-voador-residencial": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_825156-MLA99939097581_112025-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_719030-MLA107749072129_022026-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_644513-MLA107750160213_022026-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_960531-MLA77363946102_072024-F.webp"),
            ("comprador-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_925628-MLA115489816319_082026-F.webp"),
            ("comprador-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_994333-MLA115489672449_082026-F.webp"),
            ("comprador-4.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_652033-MLA106746856721_022026-F.webp"),
        ]
    },
    "arcielo-home-estacao-suporte-multifuncional": {
        "produto": [
            ("produto.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_741386-MLA118472251587_092026-F.webp"),
            ("produto-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_605788-MLA117662073539_092026-F.webp"),
            ("produto-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_616728-MLA116175452704_092026-F.webp"),
        ],
        "compradores": [
            ("comprador-1.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_918510-MLA119100000885_102026-F.webp"),
            ("comprador-2.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_619807-MLA117498420886_102026-F.webp"),
            ("comprador-3.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_898530-MLA118390346111_092026-F.webp"),
        ]
    }
}

def download_file(url, target_path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req) as resp, open(target_path, "wb") as f:
        f.write(resp.read())

for slug, items in PRODUCTS.items():
    p_dir = BASE_DIR / slug
    p_dir.mkdir(parents=True, exist_ok=True)
    for fname, url in items["produto"] + items["compradores"]:
        dest = p_dir / fname
        if not dest.exists():
            print(f"Downloading {slug}/{fname}...")
            try:
                download_file(url, dest)
            except Exception as e:
                print(f"Failed {url}: {e}")

# Copy best image for capa-ranking and og-ranking
import shutil
capa_src = BASE_DIR / "wct-fitness-10010003-80kg" / "produto.webp"
capa_dest = BASE_DIR / "capa-ranking.webp"
og_dest = BASE_DIR / "og-ranking.jpg"
if capa_src.exists():
    shutil.copy(capa_src, capa_dest)
    print("Created capa-ranking.webp")
    # For og-ranking.jpg, convert or copy
    try:
        from PIL import Image
        im = Image.open(capa_src).convert("RGB")
        im.save(og_dest, "JPEG", quality=90)
        print("Created og-ranking.jpg")
    except Exception as e:
        print("Pillow conversion failed, saving copy:", e)
        shutil.copy(capa_src, og_dest)

print("Done downloading assets!")
