# Instagram do Calourando — semana 2 (pronta, não agendada)

Artes em `posts-4x5/` (1080 × 1350, para o Buffer), geradas por `scripts/semana_02.py`; legendas em
`posts-4x5/<dia>/legenda.txt` (fonte: `scripts/legendas_semanas_1_2.py`); texto alternativo em `alt.json`; datas sugeridas
em `agenda.json`. Folha de contato: `folha-semana-4x5.png`. `scripts/buffer_semana.py conteudo/instagram/semana-02` gera o `buffer.json`.

## Por que não repete a semana 1

A semana 1 apresentou o produto e falou quase toda de erro e revisão. A semana 2 muda de pilar e de formato:

| Dia | Data sugerida | Formato (novo?) | Tema | Pilar | Comentário pedido |
|---|---|---|---|---|---|
| 1 | qua 09/12 | Quiz com questão oficial (novo) | ENEM 2023, Q92: ferro e anemia | Prova por dentro | A, B, C, D ou E antes do gabarito |
| 2 | qui 10/12 | Mito ou verdade (novo) | TRI, chute e redação | Prova por dentro | Número do item que achava verdade |
| 3 | sex 11/12 | Barra de tempo (novo) | Rotina de 30 minutos | Constância sem pressão | Horário em que sobram 30 min |
| 4 | sáb 12/12 | Post único, azul | Nota de corte do Sisu muda todo dia | Prova por dentro (época do Sisu) | Curso e universidade que quer |
| 5 | dom 13/12 | Carrossel numerado | Redação: as 5 competências | Prova por dentro | Competência de 1 a 5 |
| 6 | seg 14/12 | Lista de palavras (novo) | 5 palavras do enunciado | Estudar com os erros | A palavra que já fez errar |
| 7 | ter 15/12 | Carrossel de listas | Tudo o que vem dentro do app | Produto | Treino, redação ou organização |

## Regra das legendas (vale também para a semana 1, já atualizada no Buffer)

1. **Gancho** na primeira linha (é o que aparece antes do "mais").
2. Corpo curto com o conteúdo.
3. **Pergunta para comentar**, ligada ao post e fácil de responder (um número, uma letra, uma palavra).
   Nada de "comenta EU", "marca 3 amigos" ou sorteio: o Instagram rebaixa isca de engajamento.
4. **Link**: `calourando.com.br (o link também está na bio)`. No Instagram o link na legenda não é clicável;
   ele está ali para a pessoa ler e digitar, e a bio continua sendo o caminho de um toque.
5. 4 a 5 hashtags no fim.

## Afirmações e fontes

- Questão 92 do ENEM 2023, gabarito B: a mesma de `lib/landing.ts` (QUESTAO), fonte Inep.
- TRI: errar não desconta ponto; a nota depende de quais questões e da coerência do padrão de acertos (Inep, explicação da TRI).
- Redação: 5 competências de 0 a 200, total 1.000 (Cartilha do Participante, Inep).
- Sisu: nota de corte parcial é a menor nota entre os classificados e é atualizada a cada dia de inscrição (MEC).
- Produto (`components/landing/Landing.tsx`, "Tudo o que vem dentro"): caderno de erros, revisão pela causa, plano de
  estudos, flashcards, guia do dia da prova e Sisu em todos os planos; simulados com nota TRI (1 por semana no grátis);
  editor e correção de redação por IA no Revisão e Gabarito; redação por foto no Gabarito.
- Nenhum número de aprovação, nota ou depoimento.
