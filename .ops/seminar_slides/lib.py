"""Helpers for the seminar decks: white 1280x720 slides, inline SVG charts, plain HTML."""
from html import escape

BLUE, ORANGE, GRAY, INK, MUTED = "#1f5fa8", "#c9651b", "#9aa4af", "#1a1d21", "#59626c"

CSS = """
*{box-sizing:border-box}html,body{margin:0;height:100%;background:#fff;color:#1a1d21;
font-family:"Source Sans 3","Segoe UI","Helvetica Neue",Arial,sans-serif}
body{overflow:hidden}#stage{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0}
.slide{display:none;position:absolute;inset:0;padding:46px 72px 0;background:#fff}.slide.active{display:block}
.slide>h2{font-size:33px;line-height:1.2;font-weight:600;margin:0;height:96px;display:flex;align-items:flex-end;
padding-bottom:13px;border-bottom:1.5px solid #1f5fa8}
.body{position:absolute;left:72px;right:72px;top:170px;bottom:50px;display:flex;flex-direction:column;justify-content:flex-start;gap:24px}
.foot{position:absolute;left:72px;right:72px;bottom:17px;display:flex;justify-content:space-between;font-size:14px;color:#59626c}
.foot a{color:inherit;text-decoration:none}.foot a:hover{text-decoration:underline}
p{font-size:25px;line-height:1.42;margin:0}ul{margin:0;padding-left:24px}li{font-size:25px;line-height:1.4;margin:0 0 16px}.two li{font-size:23px;margin-bottom:14px}.two p{font-size:23px}.two .cap{font-size:16.5px}li:last-child{margin:0}
.small,ul.small li,p.small{font-size:21px}.cap{font-size:16.5px;line-height:1.4;color:#59626c}
.two{display:grid;gap:48px;align-items:start}.two>div{min-width:0;display:flex;flex-direction:column;gap:16px}
h3{font-size:21px;font-weight:600;color:#1f5fa8;margin:0 0 5px}
.ex{border-left:3px solid #1f5fa8;padding:3px 0 3px 20px}.ex p,.two .ex p{font-size:22px;line-height:1.45}.ex .lab,.two .ex .lab{font-size:17px;color:#59626c;margin-bottom:5px}
.ex.alt{border-color:#c9651b}mark{background:#fbe9dc;color:inherit;padding:0 3px}.b{color:#1f5fa8;font-weight:600}
table{border-collapse:collapse;width:100%;font-size:21px;line-height:1.35;border-top:1.5px solid #1a1d21;border-bottom:1.5px solid #1a1d21}
th{font-weight:600;text-align:left;border-bottom:1px solid #1a1d21;padding:8px 12px 8px 0;vertical-align:bottom}
td{padding:8px 12px 8px 0;vertical-align:top;border-bottom:1px solid #e3e7eb}tr:last-child td{border-bottom:0}
.n{text-align:right;font-variant-numeric:tabular-nums}tr.hl td{font-weight:600;color:#1f5fa8}table.sm{font-size:18px}table.sm td,table.sm th{padding-top:6px;padding-bottom:6px}
.flow{display:flex;align-items:stretch}.flow .st{flex:1;border:1.2px solid #9aa4af;padding:14px 15px;background:#fff}
.flow .st.k{border:2px solid #1f5fa8}.flow b{display:block;font-size:20.5px;line-height:1.25;margin-bottom:6px}.flow span{font-size:18px;line-height:1.36;color:#3d454d;display:block}
.flow i{flex:0 0 30px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:21px;color:#59626c}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}.three p{font-size:22px}.three .q{margin-top:12px;padding-top:11px;border-top:1px solid #d5dadf;font-size:20px;color:#3d454d}
.eq{font-family:Cambria,Georgia,serif;font-size:25px;font-style:italic}figure{margin:0;display:flex;flex-direction:column;gap:9px}figure img{display:block;width:auto;max-width:100%;object-fit:contain;object-position:left}
svg{display:block;max-width:100%}svg text{font-family:inherit;fill:#1a1d21}
.title{padding:0 110px;flex-direction:column;justify-content:center}.slide.title.active{display:flex}.title .v{font-size:20px;color:#1f5fa8;margin-bottom:22px}
.title h1{font-size:45px;line-height:1.18;font-weight:600;margin:0 0 30px}.title .a{font-size:24px;margin-bottom:8px}.title .l{font-size:19px;color:#59626c}.title .l a{color:#59626c}
#nav{position:fixed;left:50%;transform:translateX(-50%);bottom:8px;display:flex;gap:4px;opacity:.45;transition:opacity .2s;z-index:5}body:hover #nav,#nav:focus-within{opacity:1}
#nav button,#nav a{border:1px solid #cdd3d9;background:#fff;color:#3d454d;font-size:15px;font-family:inherit;padding:3px 11px;cursor:pointer;text-decoration:none;line-height:1.4}#nav button:disabled{opacity:.4;cursor:default}#nav a:hover,#nav button:hover:not(:disabled){border-color:#1f5fa8;color:#1f5fa8}
@media(hover:none){#nav{opacity:1}}
@page{size:1280px 720px;margin:0}@media print{html,body{height:auto;overflow:visible}#nav{display:none}#stage{position:static;transform:none!important;height:auto}
.slide{display:block!important;position:relative;inset:auto;width:1280px;height:720px;break-after:page}.slide.title{display:flex!important}}
"""
JS = """
const S=[...document.querySelectorAll('.slide')],st=document.getElementById('stage');let n=0;
function fit(){const k=Math.min(innerWidth/1280,innerHeight/720);st.style.transform=`translate(${(innerWidth-1280*k)/2}px,${(innerHeight-720*k)/2}px) scale(${k})`}
function show(i){n=Math.max(0,Math.min(S.length-1,i));S.forEach((s,j)=>s.classList.toggle('active',j===n));history.replaceState(null,'','#'+(n+1));document.getElementById('p').disabled=document.getElementById('f').disabled=n===0;document.getElementById('x').disabled=n===S.length-1}
addEventListener('resize',fit);addEventListener('hashchange',()=>show((parseInt(location.hash.slice(1))||1)-1));
addEventListener('keydown',e=>{const k=e.key;if(['ArrowRight',' ','PageDown'].includes(k)){e.preventDefault();show(n+1)}else if(['ArrowLeft','PageUp'].includes(k)){e.preventDefault();show(n-1)}
else if(k==='Home')show(0);else if(k==='End')show(S.length-1);else if(k==='f')document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()});
document.getElementById('p').onclick=()=>show(n-1);document.getElementById('x').onclick=()=>show(n+1);document.getElementById('f').onclick=()=>show(0);
let x0=0;addEventListener('touchstart',e=>x0=e.changedTouches[0].clientX,{passive:true});addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)show(n+(d<0?1:-1))},{passive:true});
fit();show((parseInt(location.hash.slice(1))||1)-1);
"""

def ul(*items, cls=""): return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def p(t, cls=""): return f'<p class="{cls}">{t}</p>'
def cap(t): return p(t, "cap")
def ex(label, text, alt=False): return f'<div class="ex{" alt" if alt else ""}"><p class="lab">{label}</p><p>{text}</p></div>'
def two(a, b, r="1fr 1fr"): return f'<div class="two" style="grid-template-columns:{r}"><div>{a}</div><div>{b}</div></div>'
def three(*cols):
    return '<div class="three">' + "".join(f'<div><h3>{h}</h3><p>{t}</p>' + (f'<p class="q">{q}</p>' if q else "") + "</div>" for h, t, q in cols) + "</div>"
def flow(*steps):
    """steps: (head, text[, key])"""
    out = []
    for s in steps:
        out.append(f'<div class="st{" k" if len(s) > 2 and s[2] else ""}"><b>{s[0]}</b><span>{s[1]}</span></div>')
    return '<div class="flow">' + "<i>&rarr;</i>".join(out) + "</div>"
def tbl(head, rows, hl=(), num=(), sm=False, widths=None):
    c = lambda i: ' class="n"' if i in num else ""
    w = "" if not widths else "<colgroup>" + "".join(f'<col style="width:{x}">' for x in widths) + "</colgroup>"
    h = "".join(f"<th{c(i)}>{x}</th>" for i, x in enumerate(head))
    b = "".join(f'<tr{" class=hl" if r in hl else ""}>' + "".join(f"<td{c(i)}>{x}</td>" for i, x in enumerate(row)) + "</tr>" for r, row in enumerate(rows))
    return f'<table{" class=sm" if sm else ""}>{w}<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def fig(src, caption, h):
    """Figure embedded as a data URI, so each deck is a single self-contained file."""
    import base64, pathlib
    f = pathlib.Path(__file__).resolve().parents[2] / "slides" / "seminar-2026" / "figures" / src
    uri = "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()
    return f'<figure><img src="{uri}" alt="{escape(caption, quote=True)}" style="max-height:{h}px"><figcaption class="cap">{caption}</figcaption></figure>'

def T(x, y, s, size=17, anchor="start", fill=INK, w=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" style="fill:{fill};font-weight:{w}">{s}</text>'
def legend(series, x, y):
    out = ""
    for name, col in series:
        out += f'<rect x="{x}" y="{y-12}" width="13" height="13" fill="{col}"/>' + T(x + 20, y, name)
        x += 46 + 8.6 * len(name)
    return out
def rbar(x, y, w, h, col, tip):  # horizontal bar, rounded data end
    r = min(4, w / 2)
    return f'<path d="M{x:.1f},{y:.1f}h{w-r:.1f}q{r:.1f},0 {r:.1f},{r:.1f}v{h-2*r:.1f}q0,{r:.1f} {-r:.1f},{r:.1f}h{-(w-r):.1f}z" fill="{col}"><title>{escape(tip)}</title></path>'
def hbar(rows, vmax, w=1100, lab=None, bh=26, gap=13, fmt="{}", axis=""):
    """rows: (label, value, color)"""
    lab = lab or (330 if w > 800 else 248); W = w - lab - 80; y = 4; o = ""
    for l, v, c in rows:
        o += T(lab - 12, y + bh * .7, l, 18, "end") + rbar(lab, y, max(1.5, v / vmax * W), bh, c, f"{l}: {fmt.format(v)}") + T(lab + v / vmax * W + 8, y + bh * .7, fmt.format(v), 18, w=600)
        y += bh + gap
    o += f'<line x1="{lab}" x2="{lab}" y1="0" y2="{y-gap+4}" stroke="{MUTED}"/>'
    if axis: o += T(lab if w > 800 else 0, y + 14, axis, 16, fill=MUTED); y += 24
    return f'<svg viewBox="0 0 {w} {y}" width="{w}" role="img">{o}</svg>'
def gbar(groups, series, vmax, w=1100, h=330, fmt="{:.2f}", ylab="", ticks=4, bw=44):
    """groups: (label, [values]); series: [(name, color)]; vertical grouped bars with value labels."""
    L, TP, B = 58, 68, 36; H = h - TP - B; o = legend(series, L, 16) if len(series) > 1 else ""
    if ylab: o += T(L, 40 if len(series) > 1 else 24, ylab, 16, fill=MUTED)
    for i in range(ticks + 1):
        v = vmax * i / ticks; yy = TP + H - H * i / ticks
        o += f'<line x1="{L}" x2="{w}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{"#59626c" if i == 0 else "#e3e7eb"}"/>' + T(L - 8, yy + 5, f"{v:g}", 15, "end", MUTED)
    gw = (w - L) / len(groups); k = len(series)
    for g, (lb, vs) in enumerate(groups):
        x = L + gw * g + (gw - k * bw - (k - 1) * 3) / 2
        o += T(L + gw * (g + .5), h - 10, lb, 17, "middle")
        for (nm, c), v in zip(series, vs):
            if v is not None:
                bh = max(1.5, v / vmax * H); r = min(4, bh / 2); y = TP + H - bh
                o += f'<path d="M{x:.1f},{TP+H}v{-(bh-r):.1f}q0,{-r} {r},{-r}h{bw-2*r}q{r},0 {r},{r}v{bh-r:.1f}z" fill="{c}"><title>{escape(lb)}, {escape(nm)}: {fmt.format(v)}</title></path>'
                o += T(x + bw / 2, y - 6, fmt.format(v), 16, "middle", w=600)
            x += bw + 3
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img">{o}</svg>'
def lines(title, xs, series, ymax, w=540, h=370, xlab="", ylab="", xfmt="{}"):
    """series: (label or '', color, width, values, label dy)"""
    L, R, TP, B = 46, 118, 54, 54; W, H = w - L - R, h - TP - B; o = T(L, 18, title, 18, w=600) + T(L, 41, ylab, 15.5, fill=MUTED)
    X = lambda i: L + W * i / (len(xs) - 1); Y = lambda v: TP + H - H * v / ymax
    for i in range(5):
        v = ymax * i / 4; o += f'<line x1="{L}" x2="{L+W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{"#59626c" if i == 0 else "#e3e7eb"}"/>' + T(L - 8, Y(v) + 5, f"{v:g}", 15, "end", MUTED)
    for i, x in enumerate(xs): o += T(X(i), TP + H + 21, xfmt.format(x), 15.5, "middle", MUTED)
    o += T(L + W / 2, h - 8, xlab, 16, "middle", MUTED)
    for nm, c, sw, vs, dy in series:
        o += f'<polyline fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" points="' + " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vs)) + '"/>'
        for i, v in enumerate(vs): o += f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="{4.5 if sw > 2 else 3}" fill="{c}" stroke="#fff"><title>{v}</title></circle>'
        for j, part in enumerate(nm.split("|") if nm else []): o += T(L + W + 10, Y(vs[-1]) + 5 + dy + j * 18, part, 16, w=600 if sw > 2 else 400)
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img">{o}</svg>'

def deck(d):
    out = [f'<section class="slide title active"><p class="v">{d["venue"]}</p><h1>{d["title"]}</h1><p class="a">{d["authors"]}</p><p class="l"><a href="{d["ref"]}">{d["ref"].replace("https://","")}</a></p></section>']
    for i, (t, *body) in enumerate(d["slides"], 2):
        out.append(f'<section class="slide"><h2><span>{t}</span></h2><div class="body">{"".join(body)}</div><div class="foot"><a href="{d["ref"]}">{d["foot"]}</a><span>{i}</span></div></section>')
    plain = d["title"].replace("&amp;", "and")
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{plain}</title><style>{CSS}</style></head><body><main id="stage">{"".join(out)}</main><nav id="nav" aria-label="Slide navigation"><a href="index.html" title="All seminar decks">Index</a><button id="f" title="First slide (Home)">First</button><button id="p" aria-label="Previous slide" title="Previous slide (left arrow)">&larr;</button><button id="x" aria-label="Next slide" title="Next slide (right arrow)">&rarr;</button></nav><script>{JS}</script></body></html>'
