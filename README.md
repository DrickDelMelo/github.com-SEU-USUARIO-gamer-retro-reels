# Gamer Retrô – Fábrica de Reels

Automação que transforma notícias de games em Reels para o @canaldogamerretro, com a identidade visual dos 7 temas do canal e músicas sincronizadas no tempo da batida.

## Como funciona
1. Uma tarefa agendada do Claude lê as regras deste repositório (`REGRAS.md` e `CLAUDE.md`).
2. Busca as notícias, escolhe a melhor, escreve o roteiro e gera o vídeo.
3. Um segundo agente revisa tudo.
4. O Reel é agendado no Instagram pelo Metricool e você recebe o aviso no celular.

## Coisas que você pode mudar
- **Músicas:** coloque o MP3 em `trilhas/` e peça ao Claude para analisar o BPM e registrar em `trilhas/trilhas.json`.
- **Cores e fontes de um tema:** `motor/temas.json`.
- **Critérios, hashtags, horários:** `REGRAS.md`.

## Testar na mão
```bash
python3 motor/render.py exemplos/roteiro-exemplo.json saida/ --previa   # imagem com uma cena de cada
python3 motor/render.py exemplos/roteiro-exemplo.json saida/            # vídeo completo
```
