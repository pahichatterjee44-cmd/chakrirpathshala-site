#!/usr/bin/env python3
"""সব তালিকা এক ফ্রি PDF → src/assets/gk-chart-free.pdf"""
import os, sys, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
from charts import lists, bn
from playwright.async_api import async_playwright
body = "".join(f"<h2>{l['name']}</h2><table>" + "".join(f"<tr><td>{k}</td><td><b>{v}</b></td></tr>" for k, v in l["p"]) + "</table>" for l in lists())
html = f"""<!doctype html><meta charset=utf-8><style>
body{{font:10pt/1.45 'Noto Sans Bengali','Noto Sans',sans-serif;color:#14203c;margin:0}}h1{{font-size:19pt;background:#0b1533;color:#fff;padding:12px 16px;border-radius:10px;margin:0 0 10px}}
.cols{{columns:2;column-gap:18px}}h2{{font-size:12pt;border-bottom:3px solid #ff7a18;margin:10px 0 5px;break-after:avoid}}table{{width:100%;border-collapse:collapse}}tr{{break-inside:avoid}}td{{border:1px solid #cbd5e1;padding:2px 6px;vertical-align:top}}
.wm{{position:fixed;top:45%;left:0;right:0;text-align:center;font-size:52pt;opacity:.06;transform:rotate(-30deg)}}</style><div class=wm>চাকরির পাঠশালা</div>
<h1>চাকরির পাঠশালা — মুখস্থ রাখার তালিকা (ফ্রি)</h1><p>ফ্রি টেস্ট দিন: chakrirpathshala.in/practice · Telegram @ChakrirPathshalaWB · WhatsApp 6295603204</p><div class=cols>{body}</div>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); await pg.set_content(html)
        await pg.pdf(path=f"{ROOT}/src/assets/gk-chart-free.pdf", format="A4", print_background=True,
            margin={"top": "11mm", "bottom": "13mm", "left": "10mm", "right": "10mm"}, display_header_footer=True, header_template="<span></span>",
            footer_template="<div style='width:100%;text-align:center;font-size:8px;color:#666'>© chakrirpathshala.in — <span class='pageNumber'></span></div>")
        await b.close()
asyncio.run(main())
