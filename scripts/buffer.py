"""Monta o buffer.json de uma semana: o que o Claude usa para criar os rascunhos no Buffer.

Uso: python scripts/buffer.py semanas/2026-12-09_semana-02
Inclui só os posts com status "pronto" e rede com canal no Buffer. As imagens vão com o link público do GitHub,
então o commit precisa estar no GitHub (git push) antes de criar os rascunhos.
"""
import json
import sys
from pathlib import Path

from comum import CANAIS, RAIZ, alt, ler, texto, url

pasta = Path(sys.argv[1]).resolve()
s = ler(pasta)
saida = []
for p in sorted(s["posts"], key=lambda p: p["data"]):
    if p["status"] != "pronto" or not CANAIS.get(p["rede"]):
        continue
    saida.append({
        "id": p["id"],
        "rede": p["rede"],
        "canal": CANAIS[p["rede"]],
        "dueAt": p["data"],
        "text": texto(p),
        "images": [{"url": url(i), "altText": alt(i)} for i in p["imagens"]],
    })

(pasta / "buffer.json").write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(saida)} posts em {(pasta / 'buffer.json').relative_to(RAIZ)}")
