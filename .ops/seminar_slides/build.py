"""Build the unlisted 2026 seminar decks into slides/seminar-2026/.

Run: python .ops/seminar_slides/build.py   (from anywhere)
The DGLD deck is an older standalone page and is not built here.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import deck
from decks_a import DECKS_A
from decks_b import DECKS_B

OUT = pathlib.Path(__file__).resolve().parents[2] / "slides" / "seminar-2026"
ORDER = ["q4dx-diagnostic-questioning", "circa-clinical-intent", "selective-chest-xray", "seaalert", "irc-bench", "educational-absa", "coeval", "calexnet", "plate-recoverability"]
decks = {d["slug"]: d for d in DECKS_A + DECKS_B}

for s in ORDER:
    (OUT / f"{s}.html").write_text(deck(decks[s]), encoding="utf-8", newline="\n")

row = lambda href, title, line, venue: f'<li><a href="{href}">{title}</a><p>{line}</p><span>{venue}</span></li>'
items = "".join(row(f"{s}.html", decks[s]["title"], decks[s]["line"], f'{decks[s]["area"]} · {decks[s]["venue"]}') for s in ORDER)
items += row("dgld-energetic-materials.html", "DGLD: Domain-Gated Latent Diffusion", "Generative modeling for materials discovery (earlier slide format).", "Scientific discovery · arXiv preprint, 2026")
(OUT / "index.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Research seminar 2026, Alexander Apartsin</title><style>
body{{margin:0;background:#fff;color:#1a1d21;font-family:"Source Sans 3","Segoe UI","Helvetica Neue",Arial,sans-serif;line-height:1.45}}main{{max-width:860px;margin:0 auto;padding:64px 24px 80px}}
h1{{font-size:34px;font-weight:600;margin:0 0 6px}}.s{{color:#59626c;font-size:18px;margin:0 0 30px;padding-bottom:20px;border-bottom:1.5px solid #1f5fa8}}ul{{list-style:none;margin:0;padding:0}}li{{padding:17px 0;border-bottom:1px solid #e3e7eb}}
a{{color:#1f5fa8;font-size:20px;font-weight:600;text-decoration:none}}a:hover{{text-decoration:underline}}li p{{margin:4px 0;font-size:17px}}span{{color:#59626c;font-size:15.5px}}.k{{color:#59626c;font-size:15.5px;margin-top:26px}}
</style></head><body><main><h1>Research seminar 2026</h1><p class="s">Alexander Apartsin, Yehudit Aperstein, and co-authors</p><ul>{items}</ul><p class="k">Arrow keys or space to move, F for full screen. Print to PDF for handouts.</p></main></body></html>''', encoding="utf-8", newline="\n")
print("built", len(ORDER), "decks;", {s: len(decks[s]["slides"]) + 1 for s in ORDER})
