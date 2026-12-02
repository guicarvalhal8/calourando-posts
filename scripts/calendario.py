"""Gera o CALENDARIO.md a partir dos semana.json de todas as semanas.

Uso: python scripts/calendario.py
Rode sempre que mudar uma data, um status ou criar uma semana nova.
"""
from datetime import datetime

from comum import RAIZ, DIAS, STATUS, ler, semanas, texto

ICONE = {"instagram": "Instagram", "facebook": "Facebook", "linkedin": "LinkedIn"}

linhas = [
    "# Calendário de posts do Calourando",
    "",
    "Gerado por `scripts/calendario.py` a partir dos `semana.json`. Não edite à mão: mude o `semana.json` e rode o script.",
    "",
    "Status: " + " · ".join(f"**{k}** = {v}" for k, v in STATUS.items()),
    "",
]

contagem = {}
for pasta in semanas():
    s = ler(pasta)
    rel = pasta.relative_to(RAIZ).as_posix()
    linhas += [f"## Semana {s['semana']:02d} · {s['inicio'][8:10]}/{s['inicio'][5:7]} a {s['fim'][8:10]}/{s['fim'][5:7]}",
               "", f"Pasta: [`{rel}`]({rel}/README.md)", "",
               "| Data | Hora | Rede | Post | Status | Texto |", "|---|---|---|---|---|---|"]
    for p in sorted(s["posts"], key=lambda p: (p["data"], p["rede"])):
        d = datetime.fromisoformat(p["data"])
        contagem[p["status"]] = contagem.get(p["status"], 0) + 1
        linhas.append(f"| {DIAS[d.weekday()]} {d:%d/%m} | {d:%H:%M} | {ICONE[p['rede']]} | {p['id']} · {p['titulo']} "
                      f"| {p['status']} | [abrir]({p['texto']}) |")
    linhas.append("")

    # README da semana: cada post com as imagens em miniatura e o texto completo (é o que se lê no GitHub)
    sw = [f"# Semana {s['semana']:02d} · {s['inicio'][8:10]}/{s['inicio'][5:7]} a {s['fim'][8:10]}/{s['fim'][5:7]}", "",
          "Gerado por `scripts/calendario.py`. Para mudar data ou status, edite o `semana.json` desta pasta e rode o script.",
          ""]
    if (pasta / "PLANO-INSTAGRAM.md").exists():
        sw += ["Plano do Instagram (por que cada tema, fontes das afirmações): [PLANO-INSTAGRAM.md](PLANO-INSTAGRAM.md)", ""]
    for p in sorted(s["posts"], key=lambda p: (p["data"], p["rede"])):
        d = datetime.fromisoformat(p["data"])
        sw += [f"## {DIAS[d.weekday()]} {d:%d/%m} {d:%H:%M} · {ICONE[p['rede']]} · {p['id']} {p['titulo']}", "",
               f"**Status:** {p['status']}" + (f" (Buffer `{p['buffer_id']}`)" if p.get("buffer_id") else "")]
        if p.get("obs"):
            sw.append(f"  \n**Obs.:** {p['obs']}")
        sw += ["", " ".join(f'<img src="{"../" * 2}{i}" width="120">' for i in p["imagens"]), "",
               "```", texto(p), "```", ""]
    (pasta / "README.md").write_text("\n".join(sw), encoding="utf-8")

linhas.insert(6, "Resumo: " + ", ".join(f"{n} {k}" for k, n in sorted(contagem.items())) + ".")
linhas.insert(7, "")
(RAIZ / "CALENDARIO.md").write_text("\n".join(linhas), encoding="utf-8")
print("CALENDARIO.md atualizado:", contagem)
