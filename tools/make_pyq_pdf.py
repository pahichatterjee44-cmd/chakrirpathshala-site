#!/usr/bin/env python3
"""আগের বছরের অঙ্ক, রিজনিং ও জিকে-বিশ্লেষণ → src/assets/pyq-*.pdf"""
import os, sys, json, asyncio, tempfile
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
from playwright.async_api import async_playwright
bn = lambda n: str(n).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))
EXAM = {"F1": "Food SI ২০২৪ · শিফট ১", "F2": "Food SI ২০২৪ · শিফট ২", "F3": "Food SI ২০২৪ · শিফট ৩",
        "L18": "WBP লেডি কনস্টেবল ২০১৮", "L23": "WBP লেডি কনস্টেবল ২০২৩"}
SRC = "প্রশ্ন সংগ্রহের সূত্র: booklace.com (Food SI ২০২৪) ও wbpscupsc.com (লেডি কনস্টেবল)। এগুলো সংকলিত প্রশ্ন, সরকারি প্রশ্নপত্র নয়। প্রশ্ন আমরা নিজের ভাষায় লিখেছি, সমাধান আমাদের।"
COL = ["#ff7a18", "#2563eb", "#059669", "#7c3aed", "#d97706", "#dc2626", "#0d9488", "#4f46e5"]
def load(n):
    g = {}; exec(open(f"{ROOT}/content/pyq-solved/{n}.py", encoding="utf-8").read(), g); return g["T"]
def bars(c, title):
    mx = max(c.values())
    rows = "".join(f"<div class=br><span>{k}</span><i><b style='width:{v*100/mx:.0f}%;background:{COL[i%8]}'></b></i><em>{bn(v)}</em></div>" for i, (k, v) in enumerate(c.most_common()))
    return f"<div class=box><h3>{title}</h3>{rows}</div>"
CSS = f"""body{{font:10pt/1.5 'Noto Sans Bengali','Noto Sans',sans-serif;color:#14203c;margin:0}}h1{{font-size:18pt;background:#0b1533;color:#fff;padding:14px 16px;border-radius:12px;margin:0 0 10px}}
h2{{font-size:13pt;border-bottom:3px solid #ff7a18;margin:14px 0 8px;break-after:avoid}}h3{{margin:0 0 6px;font-size:11pt}}.cols{{columns:2;column-gap:20px}}
.q{{break-inside:avoid;margin:0 0 9px}}.q p{{margin:0}}.o{{display:grid;grid-template-columns:1fr 1fr;color:#334}}.tag{{font-size:7.5pt;color:#777}}
.box{{background:#f4f6fc;border-radius:12px;padding:10px 14px;margin:0 0 10px;break-inside:avoid}}.br{{display:grid;grid-template-columns:44% 1fr 34px;gap:8px;align-items:center;margin:3px 0}}
.br i{{display:block;background:#e4e8f2;height:9px;border-radius:9px;overflow:hidden}}.br b{{display:block;height:9px}}.br em{{font-style:normal;font-weight:700;text-align:right}}
.sol{{break-inside:avoid;margin:0 0 4px;font-size:9.3pt}}.page{{break-before:page}}table{{width:100%;border-collapse:collapse;margin-bottom:8px}}td{{border:1px solid #d5dbe8;padding:3px 7px;vertical-align:top}}tr{{break-inside:avoid}}
.hero{{display:flex;gap:8px;margin:0 0 10px}}.hero img{{flex:1;min-width:0;max-width:33%;border-radius:10px}}.wm{{position:fixed;top:45%;left:0;right:0;text-align:center;font-size:50pt;opacity:.055;transform:rotate(-30deg)}}
.cta{{background:#fff3e8;border:1px solid #ffc999;border-radius:10px;padding:8px 12px;margin:8px 0;font-size:9.5pt}}"""
CTA = "<div class=cta>ফ্রি মক টেস্ট ও রোজের ১০টা প্রশ্ন: <b>chakrirpathshala.in</b> · Telegram @ChakrirPathshalaWB · WhatsApp 6295603204</div>"
def pics(*n): return "<div class=hero>" + "".join(f"<img src='file://{ROOT}/src/assets/pics/{x}_s.webp'>" for x in n) + "</div>"
def solved(name, title, img):
    T = load(name); total = sum(map(len, T.values()))
    qs, sols, i = "", "", 0
    for sec, rows in T.items():
        qs += f"<h2>{sec}</h2>"; sols += f"<h3>{sec}</h3>"
        for r in rows:
            i += 1
            opts = "".join(f"<span>({'কখগঘ'[k]}) {o}</span>" for k, o in enumerate(r[2]))
            qs += f"<div class=q><p><b>{bn(i)}.</b> {r[1]} <span class=tag>[{EXAM[r[0]]}]</span></p><div class=o>{opts}</div></div>"
            sols += f"<div class=sol><b>{bn(i)}. ({'কখগঘ'[r[3]]}) {r[2][r[3]]}</b> — {r[4]}</div>"
    chart = bars(Counter({k: len(v) for k, v in T.items()}), "এই সংকলনে কোন অধ্যায়ের কটা প্রশ্ন")
    return (f"<h1>{title} — {bn(total)}টা প্রশ্ন, সমাধান সহ</h1>{pics(*img)}<p>{SRC}</p>{chart}{CTA}<div class=cols>{qs}</div>"
            f"<div class=page></div><h1>উত্তর ও সমাধান</h1><div class=cols>{sols}</div>{CTA}")
MERGE = {**{k: "বিজ্ঞান ও প্রযুক্তি" for k in ("পদার্থবিদ্যা", "রসায়ন", "জীববিদ্যা", "বিজ্ঞান")}, "রাজনীতি ও আইন": "রাজনীতি ও সংবিধান", "অর্থনীতি": "অর্থনীতি ও ব্যাংকিং"}
def gk():
    names = {"rrb-group-d": "RRB গ্রুপ ডি (২৭ নভেম্বর ২০২৫, শিফট ১)", "wbp-constable": "WBP কনস্টেবল (২০২১ ও ২০২৫)", "wbpsc-clerkship": "WBPSC Clerkship (২০১৯, আংশিক)"}
    allc, per, n = Counter(), "", 0
    for slug, nm in names.items():
        d = json.load(open(f"{ROOT}/content/pyq-analysis/{slug}.json", encoding="utf-8"))
        its = [x for x in d["items"] if "→" in x["q"] and x["s"] not in ("গণিত", "রিজনিং") and not x["s"].startswith("ভাষা")]
        n += len(its); c = Counter(x["t"] for x in its); allc += c
        per += f"<div class=page></div><h1>{nm}</h1>" + bars(c, "কোন বিষয় থেকে কটা")
        for t, _ in c.most_common():
            per += f"<h2>{t}</h2><table>" + "".join(f"<tr><td style='width:66%'>{x['q'].rsplit('→',1)[0].strip()}</td><td><b>{x['q'].rsplit('→',1)[1].strip()}</b></td></tr>" for x in its if x["t"] == t) + "</table>"
    top = "".join(f"<li><b>{k}</b>: {bn(v)}টা ({bn(round(v*100/n))}%)</li>" for k, v in allc.most_common(5))
    return n, (f"<h1>জিকে বিশ্লেষণ — আগের পরীক্ষায় আসলে কী এসেছে ({bn(n)}টা প্রশ্ন)</h1>{pics('history','geography','polity','current')}"
        "<p>তিনটে পরীক্ষার সংকলিত প্রশ্ন বিষয় ধরে ভাগ করা। প্রশ্ন নিজের ভাষায় ছোট করে লেখা; সরকারি উত্তরপত্র নয়। Clerkship-এর পুরো প্রশ্নপত্র পাওয়া যায়নি, আর কনস্টেবল ২০২৫-এর হিসাবে ১–২টার হেরফের হতে পারে।</p>"
        + bars(allc, "তিন পরীক্ষা মিলিয়ে বিষয়ের ওজন") + f"<div class=box><h3>আগে কোনটা পড়বেন</h3><ol>{top}</ol>এই হিসাব অল্প কয়েকটা প্রশ্নপত্রের, তাই আন্দাজ হিসেবে ধরবেন।</div>{CTA}{per}{CTA}")
async def main():
    n, g = gk()
    docs = {"pyq-math": solved("math", "আগের বছরের অঙ্ক", ["math"]),
            "pyq-reasoning": solved("reasoning", "আগের বছরের রিজনিং", ["reasoning"]), "pyq-gk-analysis": g}
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for name, body in docs.items():
            f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
            f.write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=wm>চাকরির পাঠশালা</div>{body}"); f.close()
            await pg.goto("file://" + f.name, wait_until="load")
            await pg.pdf(path=f"{ROOT}/src/assets/{name}.pdf", format="A4", print_background=True, margin={"top": "11mm", "bottom": "13mm", "left": "10mm", "right": "10mm"},
                display_header_footer=True, header_template="<span></span>", footer_template="<div style='width:100%;text-align:center;font-size:8px;color:#666'>© chakrirpathshala.in — <span class='pageNumber'></span></div>")
        await b.close()
    print(n)
asyncio.run(main())
