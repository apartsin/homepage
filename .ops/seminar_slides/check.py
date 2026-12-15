"""Check one deck: build it, render every slide, report overflow and numbers not found in the paper.

Run:  python .ops/seminar_slides/check.py SLUG PAPER_TEXT_FILE [PAPER_TEXT_FILE ...]
Writes slide images and a contact sheet to .ops/seminar_slides/_check/SLUG/ (git-ignored).
Numbers flagged as missing must be traced to a table or figure in the paper, or removed.
"""
import pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
slug, texts = sys.argv[1], sys.argv[2:]
subprocess.run([sys.executable, str(HERE / "build.py"), "--only", slug], check=True)
from build import load
d = load()[slug]

# 1. numbers
T = " ".join(pathlib.Path(t).read_text(encoding="utf-8", errors="ignore") for t in texts).replace(",", "").replace("−", "-")
fl = {float(n) for n in re.findall(r"\d+\.\d+|\d+", T)}
def ok(n):
    v = float(n.rstrip("."))
    if v < 10 and v == int(v): return True
    nd = len(n.split(".")[1]) if "." in n else 0
    return any(abs(round(f, nd) - v) < 1e-9 or abs(round(f * 100, nd) - v) < 1e-9 or abs(round(f / 100, nd) - v) < 1e-9 for f in fl)
bad = 0
for i, s in enumerate([d["title"]] + [" ".join(x) for x in d["slides"]], 1):
    h = re.sub(r"(<svg.*?</svg>)", lambda m: " ".join(re.findall(r"<title>(.*?)</title>", m[1])), s, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h).replace(",", "")
    miss = sorted({n for n in re.findall(r"(?<![\w.])\d+\.?\d*", h) if not ok(n)})
    if miss: print(f"NUMBERS slide {i}: {miss}"); bad += 1
for w in ("—", "–", " -- ", "honestly", "frankly", "candidly"):
    for i, s in enumerate(d["slides"], 2):
        if w in " ".join(s): print(f"STYLE slide {i}: contains {w!r}")

# 2. render
from playwright.sync_api import sync_playwright
from PIL import Image
out = HERE / "_check" / slug; out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome"); pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.goto((HERE.parents[1] / "slides" / "seminar-2026" / f"{slug}.html").as_uri()); k = pg.evaluate("S.length"); ims = []
    for i in range(k):
        pg.evaluate(f"show({i})"); pg.wait_for_timeout(80)
        r = pg.evaluate("""()=>{const s=S[n],b=s.querySelector('.body'),h=s.querySelector('h2');let out=[];
          if(h&&h.scrollHeight>h.clientHeight+2)out.push('title too long');
          if(b){const R=b.getBoundingClientRect();let m=0,x=0;for(const c of b.querySelectorAll('*')){const q=c.getBoundingClientRect();if(!q.width)continue;m=Math.max(m,q.bottom);x=Math.max(x,q.right)}
          if(m>R.bottom+1)out.push('overflows bottom by '+Math.round(m-R.bottom)+'px');if(x>R.right+2)out.push('overflows right');}
          const br=[...s.querySelectorAll('img')].filter(i=>!i.naturalWidth).length;if(br)out.push(br+' broken image');return out.join('; ')}""")
        if r: print(f"LAYOUT slide {i+1}: {r}"); bad += 1
        f = out / f"{i+1:02d}.png"; pg.screenshot(path=str(f)); ims.append(Image.open(f).convert("RGB"))
    b.close()
W, H = 760, 428; s = Image.new("RGB", (3 * W, ((len(ims) + 2) // 3) * H), "#888")
for i, m in enumerate(ims): s.paste(m.resize((W - 6, H - 6), Image.LANCZOS), ((i % 3) * W + 3, (i // 3) * H + 3))
s.save(out / "_sheet.png")
print(f"{slug}: {len(ims)} slides, {bad} slides with issues. Contact sheet: {out / '_sheet.png'}")
