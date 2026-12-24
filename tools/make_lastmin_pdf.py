#!/usr/bin/env python3
"""Clerkship শেষ মুহূর্তের ফ্রি PDF: রিভিশন শিট + ১০০ প্রশ্নের প্র্যাকটিস পেপার + উত্তর-ব্যাখ্যা।"""
import json, os, random, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
from lastmin import MATH, ENG, GK
from playwright.async_api import async_playwright
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))
R = random.Random(2712)
def load(s): return json.load(open(f"{ROOT}/mockdata/practice/{s}.json", encoding="utf-8"))["sec"][0]["qs"]
eng = sum((R.sample(load(s), 6) for s in ["english-preposition", "english-synonym", "english-antonym", "english-one-word", "english-voice"]), [])
mt = ["percentage", "profit-loss", "discount", "simple-interest", "compound-interest", "ratio", "average", "time-work", "speed-distance", "train", "boat-stream", "pipes-cisterns", "lcm-hcf", "number-system", "simplification"]
math = sum((R.sample(load(s + "-2"), 2) for s in mt), [])
gk = sum((R.sample(load("gk-" + s), 5) for s in ["ancient-india", "medieval-modern-india", "polity", "india-geography", "west-bengal-gk", "general-science", "computer-basics", "sports-books-awards"]), [])
tbl = lambda rows: "<table>" + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in rows) + "</table>"
qh, ah, n = "", "", 0
for name, qs in [("English", eng), ("অঙ্ক", math), ("সাধারণ জ্ঞান", gk)]:
    qh += f"<h3>{name} ({bn(len(qs))})</h3><div class=cols>"
    for q in qs:
        n += 1
        qh += f"<div class=q><b>{bn(n)}.</b> {q['q']}<br>" + " &nbsp; ".join(f"({'কখগঘ'[i]}) {o}" for i, o in enumerate(q["o"])) + "</div>"
        ah += f"<div class=q><b>{bn(n)}. ({'কখগঘ'[q['a']]}) {q['o'][q['a']]}</b> — {q['ex']}</div>"
    qh += "</div>"
assert n == 100, n
html = f"""<!doctype html><meta charset=utf-8><style>
body{{font:10.5pt/1.5 'Noto Sans Bengali','Noto Sans',sans-serif;color:#14203c;margin:0}}
h1{{font-size:21pt;background:#0b1533;color:#fff;padding:14px 16px;border-radius:10px;margin:0 0 10px}}
h2{{font-size:14pt;border-bottom:3px solid #ff7a18;margin:14px 0 8px}}h3{{font-size:12pt;margin:10px 0 4px;color:#4338ca}}
table{{width:100%;border-collapse:collapse}}td{{border:1px solid #cbd5e1;padding:3px 7px;vertical-align:top}}
ul{{columns:2;margin:4px 0;padding-left:18px}}li{{break-inside:avoid}}.cols{{columns:2;column-gap:20px}}.q{{break-inside:avoid;margin:0 0 7px}}
.pb{{break-before:page}}.wm{{position:fixed;top:45%;left:0;right:0;text-align:center;font-size:52pt;color:#0b1533;opacity:.06;transform:rotate(-30deg)}}
a{{color:#4338ca}}</style><div class=wm>চাকরির পাঠশালা</div>
<h1>WBPSC Clerkship Part-I — শেষ মুহূর্তের ফ্রি প্যাক</h1>
<p>রিভিশন শিট + ১০০ প্রশ্নের প্র্যাকটিস পেপার (ইংরেজি ৩০, অঙ্ক ৩০, জিকে ৪০; সময় ৯০ মিনিট) + উত্তর ও ব্যাখ্যা। আরও ফ্রি টেস্ট: <a href="https://chakrirpathshala.in/practice/">chakrirpathshala.in</a></p>
<h2>অঙ্কের সূত্র</h2>{tbl(MATH)}<h2>ইংরেজির নিয়ম</h2>{tbl(ENG)}
<h2 class=pb>জিকে ওয়ান-লাইনার</h2>{"".join(f"<h3>{a}</h3><ul>" + "".join(f"<li>{x}</li>" for x in L) + "</ul>" for a, L in GK)}
<h2 class=pb>প্র্যাকটিস পেপার — ১০০ প্রশ্ন, ৯০ মিনিট</h2>{qh}
<h2 class=pb>উত্তর ও ব্যাখ্যা</h2><div class=cols>{ah}</div>
<p style="text-align:center;margin-top:14px"><b>শুভেচ্ছা! শান্ত মাথায় পরীক্ষা দিন।</b><br>আগের বছরের আসল প্রশ্ন ও পুরো সেট: chakrirpathshala.in/store · WhatsApp 6295603204 · Telegram @ChakrirPathshalaWB</p>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); await pg.set_content(html)
        await pg.pdf(path=f"{ROOT}/src/assets/clerkship-last-minute-free.pdf", format="A4", print_background=True,
            margin={"top": "12mm", "bottom": "14mm", "left": "11mm", "right": "11mm"}, display_header_footer=True, header_template="<span></span>",
            footer_template="<div style='width:100%;text-align:center;font-size:8px;color:#666'>© chakrirpathshala.in — <span class='pageNumber'></span></div>")
        await b.close()
asyncio.run(main())
