# মুখস্থের তালিকা ও ফ্ল্যাশকার্ড (/chart/) — ২৪ ডিসে ২০২৬। ডেটা: content/charts/lists.json
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))
PDF = "/assets/gk-chart-free.pdf"

def lists():
    L = json.load(open(os.path.join(HERE, "content", "charts", "lists.json"), encoding="utf-8"))
    for l in L: l["test"] = f"/practice/gk-{l['slug']}/"
    L.append({"slug": "squares-cubes", "name": "বর্গ, ঘন ও বর্গমূল", "h": ["সংখ্যা", "বর্গ / ঘন"], "test": "/practice/square-cube-root/",
              "p": [[bn(i), f"বর্গ {bn(i*i)}" + (f" · ঘন {bn(i**3)}" if i <= 20 else "")] for i in range(1, 36)]})
    L.append({"slug": "fraction-percent", "name": "ভগ্নাংশ থেকে শতকরা", "h": ["ভগ্নাংশ", "শতকরা"], "test": "/practice/percentage/",
              "p": [["১/২", "৫০%"], ["১/৩", "৩৩⅓%"], ["১/৪", "২৫%"], ["১/৫", "২০%"], ["১/৬", "১৬⅔%"], ["১/৭", "১৪²⁄₇%"], ["১/৮", "১২.৫%"], ["১/৯", "১১⅑%"], ["১/১০", "১০%"], ["১/১১", "৯¹⁄₁₁%"], ["১/১২", "৮⅓%"], ["১/১৫", "৬⅔%"], ["১/১৬", "৬.২৫%"], ["১/২০", "৫%"], ["১/২৫", "৪%"], ["২/৩", "৬৬⅔%"], ["৩/৪", "৭৫%"], ["৩/৮", "৩৭.৫%"], ["৫/৮", "৬২.৫%"], ["৭/৮", "৮৭.৫%"]]})
    return L


def pages(head, header, FOOT, breadcrumb, tg_band, BASE):
    out = {}; L = lists()
    cards = "".join(f'<a class="ncard rv d{i%3+1}" href="/chart/{l["slug"]}/"><span class="ntag">তালিকা · ফ্রি</span><h3>{l["name"]}</h3><p>{bn(len(l["p"]))}টা তথ্য, সঙ্গে ফ্ল্যাশকার্ড</p><span class="nmeta">পড়ুন →</span></a>' for i, l in enumerate(L))
    h = head("মুখস্থ রাখার তালিকা ও ফ্ল্যাশকার্ড — বাংলায় জিকে ও অঙ্ক | চাকরির পাঠশালা",
             "রাজ্য-রাজধানী, গুরুত্বপূর্ণ দিবস, SI একক, আবিষ্কার, বই-লেখক, নৃত্য আর বর্গ-ঘনের তালিকা বাংলায়। ফ্ল্যাশকার্ডে ঝালিয়ে নিন, ফ্রি PDF নামান।",
             "/chart/", [breadcrumb([("হোম", "/"), ("তালিকা", "/chart/")])])
    out["chart/index.html"] = h + header("/gk/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › তালিকা</div><h1>📋 মুখস্থ রাখার তালিকা ও ফ্ল্যাশকার্ড</h1>
<p>পরীক্ষায় বারবার লাগে এমন তথ্য এক জায়গায়। পড়ুন, ফ্ল্যাশকার্ডে নিজেকে যাচাই করুন, তারপর টেস্ট দিন।</p>
<div class="btns" style="margin-top:14px"><a class="btn pri" href="{PDF}" download>⬇ সব তালিকা এক PDF-এ (ফ্রি)</a><a class="btn ghost" href="/practice/">অধ্যায়ভিত্তিক টেস্ট</a></div></div></section>
<section><div class="wrap"><div class="ngrid">{cards}</div></div></section>
<section><div class="wrap"><article class="prose"><h2>কীভাবে মনে রাখবেন</h2><ul><li>একবারে একটাই তালিকা নিন।</li><li>উত্তর ঢেকে ফ্ল্যাশকার্ডে নিজে বলার চেষ্টা করুন।</li><li>যেগুলো ভুল হল, সেগুলো খাতায় লিখে পরের দিন আবার দেখুন।</li><li>শেষে টেস্ট দিয়ে যাচাই করুন।</li></ul></article></div></section>{tg_band()}""" + FOOT
    for l in L:
        s, name, n = l["slug"], l["name"], bn(len(l["p"]))
        rows = "".join(f"<tr><td>{k}</td><td><b>{v}</b></td></tr>" for k, v in l["p"])
        fl = "".join(f'<details style="border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;margin:0 0 8px"><summary>{k}</summary><p style="margin:6px 0 0"><b>{v}</b></p></details>' for k, v in l["p"])
        others = " · ".join(f'<a href="/chart/{x["slug"]}/">{x["name"]}</a>' for x in L if x is not l)
        path = f"/chart/{s}/"
        hh = head(f"{name} — পুরো তালিকা ও ফ্ল্যাশকার্ড | চাকরির পাঠশালা",
                  f"{name}: {n}টা তথ্যের পরিষ্কার তালিকা বাংলায়, সঙ্গে ফ্ল্যাশকার্ড আর ফ্রি অনলাইন টেস্ট। WBPSC, WBP, রেল ও SSC পরীক্ষার আগে ঝালিয়ে নিন।",
                  path, [breadcrumb([("হোম", "/"), ("তালিকা", "/chart/"), (name, path)])])
        out[f"chart/{s}/index.html"] = hh + header("/gk/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › <a href="/chart/">তালিকা</a> › {name}</div><h1>{name}</h1>
<p>{n}টা তথ্য। আগে তালিকা পড়ুন, পরে নিচের ফ্ল্যাশকার্ডে উত্তর না দেখে বলার চেষ্টা করুন।</p>
<div class="btns" style="margin-top:14px"><a class="btn pri" href="{l['test']}">▶ টেস্ট দিন</a><a class="btn ghost" href="{PDF}" download>⬇ ফ্রি PDF</a></div></div></section>
<section><div class="wrap"><article class="prose"><h2>{name}: পুরো তালিকা</h2><table><tr><th>{l['h'][0]}</th><th>{l['h'][1]}</th></tr>{rows}</table>
<h2>ফ্ল্যাশকার্ড: টিপলে উত্তর</h2>{fl}
<h2>আরও তালিকা</h2><p>{others}</p><h2>কীভাবে পড়বেন</h2><p>প্রথমে দুটো কলাম মিলিয়ে তালিকাটা একবার পড়ুন। তারপর ডান দিকের কলাম কাগজে ঢেকে নিজে বলার চেষ্টা করুন। যেখানে আটকাবেন, সেগুলো আলাদা করে লিখে রাখুন এবং পরীক্ষার আগের দিন শুধু সেগুলো ঝালিয়ে নিন।</p><p><a href="/practice/">অধ্যায়ভিত্তিক ফ্রি টেস্ট</a> · <a href="/mock/">ফ্রি মক টেস্ট</a> · <a href="/notes/">ফ্রি নোট</a></p></article></div></section>""" + FOOT
    return out
