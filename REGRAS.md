# Regras do Canal do Gamer Retrô (@canaldogamerretro)

## Público e tom
- Gamers brasileiros nostálgicos, nascidos entre ~1980 e 1995.
- Voz "de gamer pra gamer", em português do Brasil. Ponto de vista de veterano cético, não de jornalismo neutro. Nada de narração formal ou de documentário.

## Fontes de notícia
- Leitura que funciona: PC Gamer (`https://www.pcgamer.com/rss/`), Kotaku (`https://kotaku.com/rss`) e pesquisa na web das últimas 48 h.
- IGN, Polygon e Rock Paper Shotgun bloqueiam o acesso automatizado; use pesquisa na web para confirmar o que elas publicaram.
- Sempre confira o fato principal em uma segunda fonte quando possível e cite a fonte no vídeo e na legenda.

## Como escolher a notícia
- Prefira: conflito ou polêmica, Marvel, Warhammer, franquias AAA de ação, estúdios clássicos, qualquer coisa com ângulo retrô (anos 80, 90 e 2000).
- Evite: Nintendo e board games (alcance médio muito baixo no canal), guias e tutoriais, ofertas, reviews de hardware, notícias sem ligação com games, conteúdo sexual.
- O gancho tem de prometer o que o canal entrega: não use franquia famosa só para atrair alcance se o conteúdo não tiver ângulo para o nosso público.
- Não repita notícias de `historico/publicados.json`.

## Temas (identidade visual em `motor/temas.json`)
| Dia | Tema | Uso |
|---|---|---|
| Segunda | RECAP SEMANAL | resumo das notícias da semana |
| Terça | NOSTALGIA FILES | jogos clássicos, história de franquias |
| Quarta | INDIE SPOTLIGHT | jogos independentes |
| Quinta | THROWBACK THURSDAY | aniversários e marcos históricos |
| Sexta | WEEKEND GAMING | dicas e recomendações para o fim de semana |
| Sábado | HOT TAKES | polêmica, opinião forte, debate |
| Domingo | RETRO RANK | rankings e listas |
| Qualquer | NOTÍCIAS GAMES | notícia que não encaixa no tema do dia |

O tema vem do conteúdo; o dia da semana é só sugestão.

## Roteiro do Reel
- 5 a 7 cenas, cada uma com 2 compassos da música (o motor sincroniza).
- Cena 1 = gancho de conflito em até 6 palavras. **Esconda o desfecho, mostre só o conflito.** Ex.: "O BLADE ESTÁ POR UM FIO".
- Uma frase por cena, curta (3 a 7 palavras), quebras de linha com `<br>`.
- **Destaque (`<b>`)**: frase com 4 ou mais palavras = só **1** palavra destacada. Frases de até 3 palavras podem ter 2.
- `<i>` é a cor secundária, para a segunda frase da cena.
- Penúltima cena: o ângulo retrô (como isso conversa com quem jogava nos anos 90 e 2000).
- Última cena: pergunta para os comentários + "ME SEGUE".
- Arte por cena: `svg` desenhado (formas simples, original), `texto` (número ou símbolo grande), `emoji` ou `imagem`.
- **Nunca** desenhe personagem conhecido nem reproduza logotipo ou capa. Imagem de fundo só se for arte oficial de divulgação do jogo; nunca foto de agência (Getty etc.) nem montagem do site.

## Legenda
1. Gancho de uma linha com emoji.
2. Parágrafo com a notícia (fatos, quem, contexto), escrito com suas palavras.
3. Parágrafo com o ângulo retrô e opinião.
4. Chamada ancorada no canal ("Me segue pra..."). Evite "marca aquele amigo".
5. `Fonte: <veículo>`
6. Hashtags: fixas `#gamerretro #jogosretro #gamerbrasil #canaldogamerretro` + 3 a 4 do assunto, em português sempre que possível (ex.: `#geracaops1`).

Comentário fixado: pergunta divisora citando clássicos do gênero.

## Publicação
- Reels: até 2 por semana no plano gratuito do Metricool (limite de 20 publicações por mês somando tudo).
- **Fuso de referência: São Paulo (`America/Sao_Paulo`).** Todos os horários deste repositório e do agendamento usam esse fuso.
- Horário: entre 12h e 14h (São Paulo), variando alguns minutos para não parecer automático. Evite 17h (São Paulo), que rendia pouco.
- Antes de agendar, o Reel passa pelo revisor (ver CLAUDE.md).
