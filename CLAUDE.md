# Fábrica de Reels — Canal do Gamer Retrô

Este repositório produz Reels para o Instagram @canaldogamerretro. Leia `REGRAS.md` antes de qualquer coisa: lá estão critérios de notícia, regras de título, legenda e horários.

## Estrutura
- `motor/reel.html` + `motor/render.py`: transformam um roteiro JSON em `reel.mp4` (1080x1920, 30 fps, música sincronizada).
- `motor/temas.json`: cores, fontes, padrão de fundo e trilhas preferidas de cada tema.
- `trilhas/`: músicas livres de direitos + `trilhas.json` (BPM e ponto de entrada).
- `fontes/`: Orbitron, Press Start 2P, VT323.
- `exemplos/roteiro-exemplo.json`: formato do roteiro.
- `historico/publicados.json`: notícias já usadas (não repetir).
- `saidas/`: um diretório por Reel produzido (ignorado pelo git, exceto `roteiro.json` e `legenda.md`).

## Preparação do ambiente
```bash
pip install --break-system-packages -q playwright pillow
python3 -m playwright install chromium   # só se /usr/bin/google-chrome não existir
which ffmpeg
```

## Fluxo de uma execução agendada
1. **Curadoria.** Busque notícias das últimas 48 h nas fontes de `REGRAS.md`. Aplique os critérios e escolha as N melhores (padrão: 1 por execução). Descarte o que já está em `historico/publicados.json`.
2. **Produção** (por notícia):
   - Leia a matéria completa e confirme os fatos.
   - Crie `saidas/AAAA-MM-DD-slug/roteiro.json` no formato do exemplo.
   - Gere a prévia: `python3 motor/render.py saidas/.../roteiro.json saidas/.../ --previa` e **olhe a imagem**. Corrija texto cortado, sobreposição ou destaque fora da regra.
   - Renderize: `python3 motor/render.py saidas/.../roteiro.json saidas/.../`.
   - Escreva `saidas/.../legenda.md` com legenda, hashtags e comentário fixado.
3. **Revisão independente.** Peça a um agente separado (que não viu a produção) para conferir, comparando com a matéria original: fatos e datas, regra de destaque, gancho que esconde o desfecho, ausência de personagem ou logo desenhado, fonte citada, hashtags. Corrija o que ele apontar.
4. **Publicação.** Se o conector do Metricool estiver disponível, agende o Reel no próximo horário bom (ver `REGRAS.md`) com a legenda; o comentário fixado vai como primeiro comentário se o conector permitir, senão no fim da legenda. Se não estiver, apenas entregue os arquivos.
5. **Registro.** Acrescente a notícia em `historico/publicados.json` (`data`, `titulo`, `url`, `tema`) e faça commit + push.
6. **Aviso.** Termine com um resumo curto: notícia escolhida, tema, trilha, horário agendado (ou "não agendado") e o vídeo anexado.

Nunca invente fatos. Se nenhuma notícia passar nos critérios, não produza nada e diga isso no resumo.
