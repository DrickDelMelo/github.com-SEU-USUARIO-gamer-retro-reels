#!/usr/bin/env python3
"""Gera um Reel (1080x1920, 30fps, H.264/AAC) a partir de um roteiro JSON.

Uso:
  python3 motor/render.py roteiro.json saida/            -> saida/reel.mp4
  python3 motor/render.py roteiro.json saida/ --previa   -> saida/previa.jpg (um quadro de cada cena)

O roteiro segue o formato de exemplos/roteiro-exemplo.json.
"""
import asyncio, json, os, random, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FPS = 30


def chrome():
    for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(c):
            return c
    return None  # usa o Chromium do Playwright


async def main(roteiro_path, saida, previa):
    from playwright.async_api import async_playwright
    roteiro = json.loads(Path(roteiro_path).read_text(encoding="utf-8"))
    temas = json.loads((RAIZ / "motor/temas.json").read_text(encoding="utf-8"))
    trilhas = json.loads((RAIZ / "trilhas/trilhas.json").read_text(encoding="utf-8"))
    tema = temas[roteiro["tema"]]
    tid = roteiro.get("trilha") or random.choice(tema["trilhas"])
    trilha = trilhas[tid]
    # imagens de fundo: caminhos relativos ao roteiro viram absolutos
    for c in roteiro["cenas"]:
        a = c.get("arte") or {}
        if a.get("tipo") == "imagem" and not a["arquivo"].startswith(("http", "file:")):
            a["arquivo"] = (Path(roteiro_path).resolve().parent / a["arquivo"]).as_uri()
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        kw = {"executable_path": chrome()} if chrome() else {}
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto((RAIZ / "motor/reel.html").as_uri())
        await pg.evaluate("document.fonts.ready")
        cenas = await pg.evaluate("([t,r,b])=>setup(t,r,b)", [tema, roteiro, trilha["bpm"]])
        await pg.wait_for_timeout(300)
        if previa:
            from PIL import Image
            ims = []
            for s, e in cenas:
                t = s + min(e - s - 0.3, (e - s) * 0.85)
                await pg.evaluate(f"draw({t})")
                f = saida / f"_p{len(ims)}.jpg"
                await pg.screenshot(path=str(f), type="jpeg", quality=80)
                ims.append(Image.open(f).resize((360, 640)))
            cols = 3; rows = (len(ims) + cols - 1) // cols
            folha = Image.new("RGB", (360 * cols, 640 * rows))
            for i, im in enumerate(ims):
                folha.paste(im, ((i % cols) * 360, (i // cols) * 640))
            folha.save(saida / "previa.jpg"); [f.unlink() for f in saida.glob("_p*.jpg")]
            print(saida / "previa.jpg"); await b.close(); return
        lim = [round(s * FPS) for s, _ in cenas] + [round(cenas[-1][1] * FPS)]
        arquivos = []
        for i in range(len(cenas)):
            tmp, fin = saida / f"_cena{i}.tmp.mp4", saida / f"_cena{i}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                                   "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
            for f in range(lim[i], lim[i + 1]):
                await pg.evaluate(f"draw({f / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit(f"ffmpeg falhou na cena {i}")
            tmp.rename(fin); arquivos.append(fin)
        await b.close()
    lista = saida / "_lista.txt"
    lista.write_text("".join(f"file '{a.name}'\n" for a in arquivos))
    video = saida / "_video.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(video)], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]))
    final = saida / "reel.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-ss", str(trilha["inicio"]),
                    "-i", str(RAIZ / "trilhas" / trilha["arquivo"]), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"afade=t=in:d=0.05,afade=t=out:st={dur - 1.6:.2f}:d=1.6", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", str(final)], check=True)
    for f in list(saida.glob("_cena*.mp4")) + [lista, video]:
        f.unlink()
    print(json.dumps({"video": str(final), "duracao": round(dur, 2), "trilha": trilha["titulo"]}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    asyncio.run(main(sys.argv[1], sys.argv[2], "--previa" in sys.argv))
