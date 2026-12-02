# 5. Revisão antes de publicar e aprovação

Skills: `copy-editing` (coreyhaines31), `social-quality-auditor` (aaron-he-zhu) em modo `asset-gate`, e a lista de produção de carrossel da `social`.
Unidade revisada: carrossel v1 (7 slides em `slides/`, legenda em `legenda.txt`). Data: 01/12/2026.

## Revisão do texto (copy-editing)

- Nenhuma marca de texto de IA da lista da skill: sem "não é X, é Y", sem "sem X, sem Y, sem Z", sem travessão, sem pergunta respondida pelo próprio texto, sem emoji como marcador. Conferido por busca no texto.
- Uma ideia por slide; frases em voz ativa; "você" em vez de "eu".
- Nenhuma alteração foi necessária no texto da etapa 4.

## Checagem de liberação (social-quality-auditor, asset-gate)

```
status: DONE_WITH_CONCERNS
verdict: NEEDS_INPUT (aprovação humana)
score_state: NOT_SCORED
ECHO-E1: unknown
```

A nota numérica não foi calculada. O sistema de notas da skill (scorer, validador e catálogos) só existe no repositório completo do aaron, e a skill foi instalada sozinha. Nesse caso, ela manda entregar as observações sem nota e sem veredito automático.

| Item | Resultado | Observação |
|---|---|---|
| ECHO-E1, canal | **desconhecido** | O perfil do Calourando no Instagram ainda não existe. Criar antes de publicar. |
| ECHO-C1, afirmações | ok | Todas vêm do app ou do site: as 4 causas e os treinos (`components/dados.ts`), 6.786 questões de 2009 a 2025 (`lib/landing.ts`), plano grátis com 15 novas por dia e revisão sem limite (landing). Nenhuma promessa de nota ou aprovação. |
| ECHO-C2, avisos | ok | Post da própria marca, sem imagem de IA que pareça real: nenhum aviso obrigatório. |
| ECHO-H1, isca de engajamento | ok | A chamada é "salve para o próximo simulado", útil para quem lê. Sem "comenta", "marca amigos" ou sorteio. |
| ECHO-H2, conteúdo de terceiros | ok | Só peças do kit (logo, ilhas e fonte Rethink Sans, OFL). Nenhuma foto ou post de outra pessoa. |
| ECHO-O1, números de desempenho | ok | O post não cita resultado, alcance nem taxa. |

## Lista de produção do carrossel (social)

- [x] O slide 1 funciona sozinho no feed (gancho com número e contraste).
- [x] Uma ideia por slide.
- [x] Um só modelo visual nos slides das causas; só a cor muda.
- [x] A promessa da capa ("4 jeitos") é entregue exatamente, sem slide de enchimento.
- [x] Afirmações e números reais e do próprio Calourando.
- [x] Texto legível no celular: corpo de 52 a 54 px numa arte de 1080 px; títulos de 84 a 112 px.
- [x] Contraste AA ou melhor em tudo: de 7,3:1 a 12,1:1.
- [x] O último slide tem uma chamada só.
- [x] A legenda tem gancho próprio e não repete o slide 1: 650 caracteres e 5 hashtags.
- [x] Nada importante nos 120 px de baixo, que a interface do Instagram cobre.

## Para aprovar (você)

1. Abrir `folha-de-contato.png` e os 7 PNG em `slides/` no celular.
2. Ler a legenda em `legenda.txt`.
3. Criar o perfil do Calourando no Instagram (único item pendente da checagem).
4. Aprovado: publicar pelo app do Instagram, subindo os slides na ordem 01 a 07 e colando a legenda.
   Nenhuma skill publica sozinha; só depois de você dar o ok.
5. Quer mudar algo? Diga o slide e a mudança. Eu ajusto o texto no `4-post.md`, gero de novo com
   `python scripts/carrossel_instagram.py` e reviso outra vez.

## Reel (vídeo)

Feito depois, a partir do mesmo conteúdo: `reel/renders/reel-quatro-causas.mp4` (21,8 s, 9:16, sem som), com capa em `reel/renders/capa.png`.
Detalhes e revisão em `reel/REVIEW.md`. Para publicar: no Instagram, Reel → escolher o vídeo → **adicionar música pelo app** → capa `capa.png` → colar a legenda de `legenda.txt`.
