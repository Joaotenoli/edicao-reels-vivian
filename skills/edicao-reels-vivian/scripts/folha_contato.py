"""Monta uma folha de contato (grade com nome do arquivo) das imagens .jpg/.png de uma pasta.
Uso: python3 folha_contato.py <pasta> <saida.jpg>   (precisa de Pillow: pip install pillow)"""
import sys, glob, os
from PIL import Image, ImageDraw

pasta, saida = sys.argv[1], sys.argv[2]
arquivos = sorted(glob.glob(os.path.join(pasta, '*.jpg')) + glob.glob(os.path.join(pasta, '*.png')))
W, H, COLS = 220, 280, 6
linhas = (len(arquivos) + COLS - 1) // COLS
folha = Image.new('RGB', (W * COLS, H * max(linhas, 1)), 'black')
d = ImageDraw.Draw(folha)
for k, f in enumerate(arquivos):
    try:
        im = Image.open(f).convert('RGB')
    except Exception:
        continue  # download que veio quebrado
    im.thumbnail((W - 8, H - 24))
    x, y = (k % COLS) * W, (k // COLS) * H
    folha.paste(im, (x + (W - im.width) // 2, y + 20))
    d.text((x + 4, y + 3), f"{os.path.basename(f)} {im.width}x{im.height}", fill='yellow')
folha.save(saida)
print(saida)
