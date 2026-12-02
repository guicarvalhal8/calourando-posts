"""Funções usadas pelos outros scripts: ler as semanas, achar texto alternativo, montar o link público das imagens."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SEMANAS = RAIZ / "semanas"

# Link público das imagens (o repositório é público; o Buffer baixa a imagem deste endereço na hora de publicar).
URL_BASE = "https://raw.githubusercontent.com/guicarvalhal8/calourando-posts/main/"

CANAIS = {
    "instagram": "6b0f798c8541f09ecb1471fb",  # @calourando.enem
    "facebook": "6b1049a38541f09ecb1f185d",   # Página Calourando
    "linkedin": None,                         # página ainda não criada
}

STATUS = {
    "pronto": "Pronto, fora do Buffer",
    "rascunho": "Rascunho no Buffer",
    "agendado": "Agendado no Buffer",
    "publicado": "Publicado",
    "bloqueado": "Bloqueado",
}

DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def semanas():
    """Todas as pastas de semana, em ordem de data."""
    return sorted(p for p in SEMANAS.iterdir() if (p / "semana.json").exists())


def ler(pasta):
    return json.loads((Path(pasta) / "semana.json").read_text(encoding="utf-8"))


def gravar(pasta, dados):
    (Path(pasta) / "semana.json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def texto(post):
    return (RAIZ / post["texto"]).read_text(encoding="utf-8").strip()


def alt(imagem):
    """Texto alternativo de uma imagem: linha N do alt.txt da pasta do post do Instagram (01.png = linha 1)."""
    img = RAIZ / imagem
    arq = img.parent / "alt.txt"
    if not arq.exists():
        return ""
    linhas = arq.read_text(encoding="utf-8").splitlines()
    n = int(img.stem) - 1
    return linhas[n] if 0 <= n < len(linhas) else ""


def url(imagem):
    return URL_BASE + imagem.replace("\\", "/")
