"""Monta fila/<CÓDIGO>/ a partir de um post aprovado do calendário Eleve.

Uso: python scripts/preparar.py <CÓDIGO> <pasta_imagens_baixadas>...
A pasta tem as imagens (ou o vídeo) do post, na ordem do carrossel, baixadas do calendário
(campo `imagens` do post; vídeo no campo `video`). Imagens viram JPEG RGB com no máximo 1440px de largura
(a API do Instagram só aceita JPEG). Cria post.json com aprovado = false; o sincronizar.py preenche o resto.
"""
import json, os, shutil, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
code, src = sys.argv[1], sys.argv[2]
dest = os.path.join(ROOT, "fila", code)
os.makedirs(dest, exist_ok=True)
files = sorted(f for f in os.listdir(src) if not f.startswith("."))
n = 0
for f in files:
    p = os.path.join(src, f)
    if f.lower().endswith((".mp4", ".mov")):
        shutil.copy(p, os.path.join(dest, "video" + os.path.splitext(f)[1].lower()))
        continue
    n += 1
    im = Image.open(p).convert("RGB")
    if im.width > 1440:
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    im.save(os.path.join(dest, f"{n:02d}.jpg"), "JPEG", quality=92)
pj = os.path.join(dest, "post.json")
if not os.path.isfile(pj):
    json.dump({"titulo": code, "legenda": "", "alt": [], "publicar_em": None, "aprovado": False},
              open(pj, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({"codigo": code, "imagens": n, "video": any(f.lower().endswith((".mp4", ".mov")) for f in files)}))
