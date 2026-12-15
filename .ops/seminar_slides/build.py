"""Build the unlisted 2026 seminar decks into slides/seminar-2026/.

Run:  python .ops/seminar_slides/build.py            build every deck and the index
      python .ops/seminar_slides/build.py --only S    build only the deck with slug S (no index)

Every module named decks_*.py in this folder exports DECKS, a list of deck dicts (see STYLE.md).
The DGLD deck is an older standalone page and is not built here.
"""
import importlib, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
from lib import deck

OUT = HERE.parents[1] / "slides" / "seminar-2026"
# kind and date for the first nine decks; newer decks carry these fields themselves
META = {"q4dx-diagnostic-questioning": ("Published", "2026-01-24"), "seaalert": ("Published", "2026-07-01"), "irc-bench": ("Published", "2026-07-01"),
        "plate-recoverability": ("Published", "2026-06-25"), "calexnet": ("Published", "2026-05-16"), "selective-chest-xray": ("Published", "2026-08-24"),
        "educational-absa": ("Published", "2026-09-23"), "circa-clinical-intent": ("Preprint", "2026-08-24"), "coeval": ("Preprint", "2026-06-02")}

def load():
    decks = {}
    skip = set(filter(None, __import__("os").environ.get("SKIP_DECK_MODULES", "").split(",")))
    for f in sorted(HERE.glob("decks_*.py")):
        if f.stem in skip: continue
        for d in importlib.import_module(f.stem).DECKS:
            assert d["slug"] not in decks, "duplicate slug " + d["slug"]
            k, dt = META.get(d["slug"], (d.get("kind"), d.get("date")))
            d.setdefault("kind", k); d.setdefault("date", dt)
            assert d["kind"] in ("Published", "Preprint") and d["date"], "set kind and date for " + d["slug"]
            decks[d["slug"]] = d
    return decks

def card(slides, paper, title, line, area, venue):
    return (f'<article class="card"><p class="area">{area}</p><h3><a href="{slides}">{title}</a></h3><p class="line">{line}</p>'
            f'<p class="venue">{venue}</p><p class="links"><a class="btn" href="{slides}">Slides</a><a class="btn alt" href="{paper}">Paper</a></p></article>')

def index(decks):
    sec = ""
    for kind, head in (("Published", "Published papers"), ("Preprint", "Preprints")):
        ds = sorted((d for d in decks.values() if d["kind"] == kind), key=lambda d: d["date"], reverse=True)
        cards = [card(f'{d["slug"]}.html', d["ref"], d["title"], d["line"], d["area"], d["venue"]) for d in ds]
        if kind == "Preprint":
            cards.append(card("dgld-energetic-materials.html", "https://arxiv.org/abs/2605.26540", "DGLD: molecular generation with mixed-quality labels",
                              "Training a molecule generator so that only reliable labels steer it, then auditing the output.", "Scientific discovery", "arXiv preprint, 2026"))
        sec += f'<h2>{head} <span>{len(cards)}</span></h2><div class="grid">{"".join(cards)}</div>'
    (OUT / "index.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Research seminar 2026, Alexander Apartsin</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#1a1d21;font-family:"Source Sans 3","Segoe UI","Helvetica Neue",Arial,sans-serif;line-height:1.45}}main{{max-width:1180px;margin:0 auto;padding:56px 28px 80px}}
h1{{font-size:34px;font-weight:600;margin:0 0 6px}}.s{{color:#59626c;font-size:18px;margin:0;padding-bottom:20px;border-bottom:1.5px solid #1f5fa8}}
h2{{font-size:22px;font-weight:600;margin:40px 0 16px}}h2 span{{color:#59626c;font-weight:400;font-size:18px;margin-left:6px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:18px}}
.card{{border:1px solid #d5dadf;border-radius:6px;padding:18px 20px 16px;display:flex;flex-direction:column;background:#fff}}.card:hover{{border-color:#1f5fa8}}
.area{{margin:0 0 6px;font-size:14px;color:#1f5fa8;font-weight:600}}h3{{margin:0 0 8px;font-size:19px;line-height:1.3;font-weight:600}}h3 a{{color:#1a1d21;text-decoration:none}}h3 a:hover{{color:#1f5fa8}}
.line{{margin:0 0 10px;font-size:16px;color:#3d454d}}.venue{{margin:auto 0 12px;font-size:14.5px;color:#59626c}}.links{{margin:0;display:flex;gap:8px}}
.btn{{font-size:15px;font-weight:600;text-decoration:none;padding:5px 14px;border-radius:4px;background:#1f5fa8;color:#fff;border:1px solid #1f5fa8}}.btn.alt{{background:#fff;color:#1f5fa8}}.btn:hover{{opacity:.85}}
.k{{color:#59626c;font-size:15.5px;margin-top:30px}}
</style></head><body><main><h1>Research seminar 2026</h1><p class="s">Alexander Apartsin, Yehudit Aperstein, and co-authors</p>{sec}<p class="k">In the slides: arrow keys or space to move, F for full screen. Print to PDF for handouts.</p></main></body></html>''', encoding="utf-8", newline="\n")

if __name__ == "__main__":
    decks = load()
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    if "--index" in sys.argv:
        index(decks); print("built index"); sys.exit()
    for s, d in decks.items():
        if only in (None, s):
            (OUT / f"{s}.html").write_text(deck(d), encoding="utf-8", newline="\n")
    if only is None:
        index(decks)
    print("built", only or f"{len(decks)} decks and index")
