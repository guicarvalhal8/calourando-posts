# 2. Ideias — pauta do primeiro post

Skill: `shortform-idea-grill` (ericosiu), com a régua de notas da própria skill. Data: 01/12/2026.

## Entrada (intake)

- **Status:** `ready`, com a ressalva de que não há resultados medidos. A prova é sempre o próprio app, porque nenhum número de desempenho existe ainda.
- **Objetivo principal:** quem estuda para o ENEM 2027 conhecer o Calourando e criar a conta grátis.
- **Quem vê:** aluno de ensino médio, 17 a 18 anos, no celular, logo depois de errar questões num simulado ou numa lista.
- **Prova própria:**

  | Afirmação | De onde vem | Situação |
  |---|---|---|
  | As 4 causas de erro: não sabia, interpretei mal, errei a conta, faltou tempo | Tela "Por que você errou?" (`components/dados.ts`) | verificada |
  | A revisão muda conforme a causa | Textos do app (`CAUSAS[].depois`) | verificada |
  | 6.786 questões de 37 provas oficiais, de 2009 a 2025 | `lib/landing.ts` (`TOTAL_QUESTOES`, `PROVAS`) | verificada |
  | Plano grátis com 15 questões novas por dia e revisão sem limite | Landing (preços) | verificada |
  | Revisão espaçada: hoje, amanhã, em alguns dias, até 60 dias | Landing (exemplo) | verificada |

- **Limites do que se pode dizer:** nada de taxa de aprovação, aumento de nota, depoimento ou "o melhor" (PRODUCT.md, Evidence on Hand).
- **Chamada (CTA):** salvar o post. Destino: o link na bio (calourando.com.br).
- **Formato:** carrossel 4:5, já que ainda não há gravação de vídeo. As ideias também servem para Reels.

## Ideias, por ordem de prioridade

| Rank | Topic | Five-second overlay / hook | Virality /10 | 3-sec hook /10 | Three yap bullets | Complete payoff / proof | CTA |
|---:|---|---|---:|---:|---|---|---|
| 1 | As 4 causas de um erro | 4 jeitos de errar uma questão do ENEM. Só um é não saber o conteúdo. | 7.8 | 8.2 | 1. Quem só confere o gabarito estuda tudo do mesmo jeito.<br>2. Cada causa pede um treino: conteúdo, enunciado, conta ou ritmo.<br>3. Antes do gabarito, marque o porquê do erro. | As 4 causas e o treino de cada uma, como estão no app (`components/dados.ts`). Nenhum número de desempenho. | SALVAR → calourando.com.br (bio) |
| 2 | Revisar na hora certa | A questão que você errou hoje volta amanhã, e depois em alguns dias. | 6.9 | 7.1 | 1. Revisar tudo de uma vez cansa e some da memória.<br>2. O espaço entre as revisões cresce quando você acerta.<br>3. A questão dominada some por até 60 dias. | Sequência hoje, amanhã, em alguns dias e até 60 dias, como na landing. | SALVAR → bio |
| 3 | Corrigir simulado direito | Terminou o simulado? A parte que mais ensina começa depois. | 6.8 | 6.6 | 1. Contar acertos não mostra o que treinar.<br>2. Separe os erros por causa.<br>3. Monte a semana a partir das causas que mais aparecem. | Passo a passo com as 4 causas. | SALVAR → bio |
| 4 | Folga sem culpa | Pular um dia não apaga a sua semana de estudo. | 6.4 | 6.9 | 1. Uma sequência diária quebra com um dia ruim.<br>2. Constância semanal aguenta imprevistos.<br>3. Volte no dia seguinte, sem compensar dobrado. | Princípio do produto (PRODUCT.md); sem estatística. | SEGUIR → perfil |
| 5 | O acervo | 6.786 questões do ENEM, de 2009 a 2025, num app grátis para começar. | 6.0 | 6.8 | 1. Provas regulares, PPL e Libras.<br>2. Cada questão com comentário.<br>3. O grátis tem 15 novas por dia e revisão sem limite. | Números do site (`lib/landing.ts`). | LINK → bio |

**Ordem recomendada:** comece pela ideia 1. Ela apresenta a função central do app, só usa fatos verificados e rende uma série (um post por causa).

Notas pela régua da skill: virality e gancho de 1 a 10, com prioridade = virality × 0,4 + gancho × 0,4 + confiança no conteúdo × 0,2.
As notas indicam o que produzir primeiro; não são previsão de alcance.
