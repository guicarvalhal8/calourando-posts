# Posts do Calourando

Tudo o que vai para as redes do Calourando (Instagram, Facebook e LinkedIn), organizado por semana.
As artes são desenhadas no kit de marca (`calourando-identidade`); aqui fica a versão final de cada post, o texto, a data
e o status. As imagens deste repositório têm link público, e é desse link que o Buffer puxa na hora de publicar.

**Comece pelo [CALENDARIO.md](CALENDARIO.md)**: todos os posts, de todas as redes, com data, hora e status.

## Como está organizado

```
CALENDARIO.md                   calendário geral (gerado, não editar à mão)
semanas/
  2026-12-09_semana-02/         uma pasta por semana, com a data de início no nome
    README.md                   a semana inteira para revisar: miniaturas + texto de cada post (gerado)
    semana.json                 a fonte de tudo: data, rede, título, texto, imagens, status, id no Buffer
    PLANO-INSTAGRAM.md          por que cada tema e de onde sai cada afirmação
    instagram/dia-N-tema/       01.png, 02.png... (4:5, 1080 × 1350), legenda.txt, alt.txt (1 linha por imagem)
    facebook/FN-tema.txt        texto do post do Facebook (usa as artes do Instagram)
    linkedin/LN-tema.txt        texto do post do LinkedIn
    buffer.json                 o que entra no Buffer (gerado por scripts/buffer.py)
perfis/                         textos e passo a passo das páginas (Facebook, LinkedIn) e o ritmo de cada rede
arquivo/                        posts antigos ou pilotos que não seguem o formato de semana
scripts/                        calendario.py, buffer.py, importar_instagram.py
```

**Status de um post** (campo `status` no `semana.json`):

| Status | Quer dizer |
|---|---|
| `pronto` | Arte e texto prontos, ainda fora do Buffer |
| `rascunho` | Está no Buffer como rascunho, esperando aprovação |
| `agendado` | Aprovado e agendado no Buffer |
| `publicado` | Já saiu |
| `bloqueado` | Pronto, mas sem como sair (ex.: página do LinkedIn ainda não existe) |

## Ritmo

| Rede | Frequência | Horário | Para quem |
|---|---|---|---|
| Instagram | 1 por dia | 12h | Estudantes de 15 a 19 anos |
| Facebook | 3 por semana | 19h | Pais e responsáveis |
| LinkedIn | 2 por semana (ter e qui) | 8h30 | Professores e gente de educação |

Detalhes e o porquê em [perfis/PLANO-FACEBOOK-LINKEDIN.md](perfis/PLANO-FACEBOOK-LINKEDIN.md).
Regra da casa: **sempre uma semana extra pronta** além da que está agendada.

## Regras de todo texto

1. Gancho na 1ª linha (é o que aparece antes do "mais").
2. Corpo curto.
3. Uma pergunta fácil de responder (letra, número, uma palavra).
4. Link: no Instagram `calourando.com.br (o link também está na bio)`, que não é clicável; no Facebook e no LinkedIn o link clicável.
5. Instagram: 4 a 5 hashtags no fim.

Proibido: "comenta EU", "marca 3 amigos", sorteio, número de aprovação, nota ou depoimento que não existe, "garantido",
travessão. Toda afirmação sobre o app sai do código ou do site, com a fonte no plano da semana.

## Semana nova, passo a passo

1. No kit, gerar as artes e as legendas da semana (`scripts/semana_NN.py` e a folha de contato) e conferir a folha.
2. Trazer para cá: `python scripts/importar_instagram.py ../calourando-identidade/conteudo/instagram/semana-NN NN`
3. Acrescentar Facebook e LinkedIn no `semana.json` da semana (texto em `facebook/` e `linkedin/`, imagens apontando
   para as artes do Instagram).
4. `python scripts/calendario.py` (atualiza o calendário e o README da semana) e revisar o README da semana.
5. Commit e `git push`: as imagens só têm link público depois do push.
6. `python scripts/buffer.py semanas/<pasta>` e o Claude cria os rascunhos no Buffer, marcando `rascunho` e o `buffer_id`.
7. Aprovou no Buffer: agendar, marcar `agendado`, rodar o calendário de novo e fazer commit.

**Limite do Buffer grátis:** 10 posts agendados ao mesmo tempo. A semana seguinte entra conforme os posts vão saindo.

**Não apague nem renomeie imagens de posts agendados.** O Buffer guarda só o link e baixa a imagem na hora de publicar.
A semana 1 usa os links do site (`calourando.com.br/marca/instagram/semana-01/...`); da semana 2 em diante, os deste repositório.
