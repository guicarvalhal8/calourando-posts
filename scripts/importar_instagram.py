"""Traz uma semana do Instagram gerada no kit (calourando-identidade) para este repositório.

Uso: python scripts/importar_instagram.py ../calourando-identidade/conteudo/instagram/semana-03 3
As artes continuam sendo desenhadas no kit (lá estão o logo, as fontes e os scripts de diagramação).
Daqui saem só as versões finais 4:5 (PNG), a legenda e o texto alternativo, e os posts entram no semana.json
como "pronto". Facebook e LinkedIn da semana entram à mão no semana.json (veja o README).
"""
import json
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

from comum import SEMANAS, gravar, ler

origem = Path(sys.argv[1]).resolve()
numero = int(sys.argv[2])
agenda = json.loads((origem / "agenda.json").read_text(encoding="utf-8"))
alts = json.loads((origem / "alt.json").read_text(encoding="utf-8"))
titulos = json.loads((origem / "titulos.json").read_text(encoding="utf-8")) if (origem / "titulos.json").exists() else {}

inicio = date.fromisoformat(min(agenda.values())[:10])
destino = SEMANAS / f"{inicio.isoformat()}_semana-{numero:02d}"
(destino / "instagram").mkdir(parents=True, exist_ok=True)
dados = ler(destino) if (destino / "semana.json").exists() else {
    "semana": numero, "inicio": inicio.isoformat(), "fim": (inicio + timedelta(days=6)).isoformat(), "posts": []}
ja = {p["id"] for p in dados["posts"]}

for n, (dia, quando) in enumerate(sorted(agenda.items(), key=lambda x: x[1]), start=1):
    de, para = origem / "posts-4x5" / dia, destino / "instagram" / dia
    para.mkdir(exist_ok=True)
    imgs = sorted(de.glob("[0-9][0-9].png"))
    for img in imgs:
        shutil.copy2(img, para / img.name)
    shutil.copy2(de / "legenda.txt", para / "legenda.txt")
    (para / "alt.txt").write_text("\n".join(alts.get(dia, [])) + "\n", encoding="utf-8")
    rel = para.relative_to(SEMANAS.parent).as_posix()
    pid = f"IG{n}"
    if pid not in ja:
        dados["posts"].append({
            "id": pid, "rede": "instagram", "data": quando,
            "titulo": titulos.get(dia, dia.split("-", 2)[-1].replace("-", " ").capitalize()),
            "texto": f"{rel}/legenda.txt", "imagens": [f"{rel}/{i.name}" for i in imgs],
            "status": "pronto", "buffer_id": None})

for extra in ("PLANO.md", "folha-semana-4x5.png", "previa-grade-fixados-4x5.png"):
    if (origem / extra).exists():
        shutil.copy2(origem / extra, destino / ("PLANO-INSTAGRAM.md" if extra == "PLANO.md" else extra))

gravar(destino, dados)
print("Importado para", destino)
