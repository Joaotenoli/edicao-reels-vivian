"""Copia os efeitos sonoros usados num projeto do CapCut (Mac) para uma pasta.
Uso: python3 extrair_sons_capcut.py [--projeto <pasta do projeto>] [--saida <pasta>]
Sem --projeto, usa o projeto mais recente em ~/Movies/CapCut/User Data/Projects/com.lveditor.draft/"""
import argparse, json, os, re, shutil, glob

base = os.path.expanduser('~/Movies/CapCut/User Data/Projects/com.lveditor.draft')
ap = argparse.ArgumentParser()
ap.add_argument('--projeto')
ap.add_argument('--saida', default='sons-capcut')
a = ap.parse_args()

proj = a.projeto or max((p for p in glob.glob(base + '/*') if os.path.isfile(p + '/draft_info.json')),
                        key=lambda p: os.path.getmtime(p + '/draft_info.json'))
info = json.load(open(os.path.join(proj, 'draft_info.json'), encoding='utf-8'))
os.makedirs(a.saida, exist_ok=True)
for au in info.get('materials', {}).get('audios', []):
    src = au.get('path')
    if not src or not os.path.isfile(src):
        print('não achei o arquivo de', au.get('name'), '- abra o projeto no CapCut para ele baixar')
        continue
    nome = re.sub(r'[^\w\- ]+', '', au.get('name') or 'som').strip()[:60] or 'som'
    dst = os.path.join(a.saida, nome + os.path.splitext(src)[1])
    shutil.copy(src, dst)
    print(f"{dst}  ({au.get('duration', 0) / 1e6:.2f} s)")
