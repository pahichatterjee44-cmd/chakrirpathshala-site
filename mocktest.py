# চাকরির পাঠশালা — মক টেস্ট সিরিজ পাতা। build.py থেকে ডাকা হয়।
# টেস্টের ডেটা থাকে src/mock/<pack>/<n>.json (ফ্রি) বা <n>.enc.json (পেইড, AES-GCM, কোড ছাড়া খোলে না)।
# প্রতিটা প্যাকের তালিকা/বিবরণ: src/mock/<pack>/index.json — এতে প্রশ্ন নেই, শুধু শিরোনাম।
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "mockdata")
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))

MOCK_CSS = '<link rel="stylesheet" href="/assets/mock.css?v=1">'


def packs():
    out = []
    if not os.path.isdir(MD): return out
    for p in sorted(os.listdir(MD)):
        f = os.path.join(MD, p, "index.json")
        if os.path.exists(f):
            d = json.load(open(f, encoding="utf-8")); d["slug"] = p; out.append(d)
    out.sort(key=lambda d: d.get("order", 9))
    return out


def pages(head0, header, FOOT, breadcrumb):
    head = lambda *a, **k: head0(*a, **k).replace("</head>", MOCK_CSS + "</head>", 1)
    out = {}
    P = packs()
    if not P: return out
    # ---------- /mock/ হাব ----------
    cards = ""
    for d in P:
        ready = len(d["tests"])
        cards += f"""<a class="mk-pack rv" href="/mock/{d['slug']}/"><span class="mk-pic" style="background-image:url(/assets/pics/{d.get('pic','analysis')}_s.webp)"></span>
<div class="mk-pin"><span class="ntag">{d['exam']}</span><h3>{d['name']}</h3><p>{d['blurb']}</p>
<div class="mk-chips"><span>📝 {bn(ready)}টা টেস্ট</span><span>🎁 প্রথম {bn(d['free'])}টা ফ্রি</span><span>⏱ {bn(d['dur'])} মিনিট</span></div>
<b class="mk-go">টেস্ট দিন →</b></div></a>"""
    h = head("ফ্রি মক টেস্ট বাংলায় — WBPSC Clerkship, IDO | আসল পরীক্ষার মতো, সঙ্গে ব্যাখ্যা | চাকরির পাঠশালা",
             "WBPSC Clerkship ও IDO-র অনলাইন মক টেস্ট — আসল পরীক্ষার মতো ঘড়ি, প্রশ্ন-প্যালেট, নেগেটিভ মার্কিং, সঙ্গে সঙ্গে নম্বর, বিভাগ ধরে বিশ্লেষণ আর প্রতিটা প্রশ্নের বাংলায় ব্যাখ্যা। প্রথম ৫টা টেস্ট ফ্রি।",
             "/mock/", [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/")])])
    out["mock/index.html"] = h + header("/mock/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › মক টেস্ট</div>
<h1>🎯 অনলাইন মক টেস্ট — আসল পরীক্ষার মতো</h1>
<p>ঘড়ি ধরে পরীক্ষা, প্রশ্ন-প্যালেট, রিভিউ-চিহ্ন, নেগেটিভ মার্কিং — একদম পরীক্ষার হলের মতো। জমা দিলেই নম্বর, বিভাগ ধরে বিশ্লেষণ আর প্রতিটা প্রশ্নের বাংলায় বিস্তারিত ব্যাখ্যা। আগের বছরের আসল প্রশ্ন দেখে, নতুন সিলেবাস মেনে বানানো। প্রতিটা সিরিজের প্রথম ৫টা টেস্ট একদম ফ্রি।</p></div></section>
<section><div class="wrap"><div class="sec-head"><h2>টেস্ট সিরিজ বেছে নিন</h2></div><div class="mk-packs">{cards}</div></div></section>
<section><div class="wrap"><article class="prose rv"><h2>কীভাবে দেবেন</h2><ol><li>সিরিজ খুলে একটা ফ্রি টেস্ট বাছুন, নিয়ম পড়ে "টেস্ট শুরু করুন" টিপুন।</li><li>প্রশ্নের নম্বরে টিপে যেকোনো প্রশ্নে যান; সন্দেহের প্রশ্ন রিভিউ-র জন্য চিহ্ন দিয়ে রাখুন।</li><li>জমা দিলেই নম্বর, সঠিক-ভুল, বিভাগ ধরে নির্ভুলতা আর প্রতিটা প্রশ্নের ব্যাখ্যা দেখবেন।</li><li>পেইড টেস্ট খুলতে Topmate থেকে প্যাক কিনুন — সঙ্গে সঙ্গে একটা অ্যাক্সেস কোড পাবেন, সেটা একবার বসালেই পুরো প্যাক খুলে যাবে।</li></ol></article></div></section>
""" + FOOT
    # ---------- প্রতিটা প্যাক ----------
    for d in P:
        s = d["slug"]
        items = ""
        for t in d["tests"]:
            n = t["n"]; free = n <= d["free"]
            items += f"""<a class="mk-titem{' free' if free else ''}" href="/mock/{s}/{n}/"><b>{bn(n)}</b><div><h4>{t['title']}</h4><span>{bn(t.get('q', d['q']))} প্রশ্ন · {bn(d['dur'])} মিনিট{(' · ' + t['tag']) if t.get('tag') else ''}</span></div><em>{'🎁 ফ্রি' if free else '🔒 প্যাকে'}</em><i class="mk-done" data-tid="{s}-{n}"></i></a>"""
        h = head(d["seo_title"], d["seo_desc"], f"/mock/{s}/",
                 [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/"), (d["name"], f"/mock/{s}/")])])
        syl = "".join(f"<tr><td>{a}</td><td>{bn(b)}</td></tr>" for a, b in d["pattern"])
        out[f"mock/{s}/index.html"] = h + header("/mock/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › <a href="/mock/">মক টেস্ট</a> › {d['name']}</div>
<h1>{d['h1']}</h1><p>{d['lead']}</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="/mock/{s}/1/">▶ ফ্রি টেস্ট ১ দিন</a><a class="btn ghost" href="{d['buy']}" target="_blank" rel="noopener">🔓 পুরো প্যাক ₹{bn(d['price'])}</a></div></div></section>
<section><div class="wrap"><div class="mk-cols"><div><div class="sec-head"><h2>সব টেস্ট</h2></div><div class="mk-tlist">{items}</div></div>
<aside><div class="prose mk-side"><h3>পরীক্ষার ধরন</h3><table><tr><th>বিভাগ</th><th>প্রশ্ন</th></tr>{syl}</table><p>{d['marking']}</p>
<div class="mk-buybox"><b>পুরো প্যাক — মাত্র ₹{bn(d['price'])}</b><span>{bn(len(d['tests']))}টা টেস্ট · প্রতিটা প্রশ্নের ব্যাখ্যা · আগের বছরের প্রশ্নের ধাঁচে</span><a class="btn pri" href="{d['buy']}" target="_blank" rel="noopener">🛒 এখনই কিনুন</a><small>কেনার পর Topmate থেকে অ্যাক্সেস কোড পাবেন — যেকোনো পেইড টেস্ট খুলে কোডটা বসান।</small></div></div></aside></div></div></section>
<script>try{{var H=JSON.parse(localStorage.getItem('cphist')||'{{}}');document.querySelectorAll('.mk-done').forEach(function(e){{var r=H[e.getAttribute('data-tid')];if(r)e.textContent='✔ '+r.score+'/'+r.max;}});}}catch(e){{}}</script>
""" + FOOT
        tests = d["tests"]
        for i, t in enumerate(tests):
            n = t["n"]; free = n <= d["free"]
            src = f"/mock/data/{s}/{n}.json" if free else f"/mock/data/{s}/{n}.enc.json"
            nxt = f"/mock/{s}/{tests[i+1]['n']}/" if i + 1 < len(tests) else ""
            hh = head(f"{d['name']} — {t['title']} | অনলাইন মক টেস্ট, ব্যাখ্যাসহ | চাকরির পাঠশালা",
                      f"{d['exam']} {t['title']} — {bn(t.get('q', d['q']))}টা প্রশ্ন, {bn(d['dur'])} মিনিট, নেগেটিভ মার্কিংসহ আসল পরীক্ষার মতো অনলাইন টেস্ট। জমা দিলেই নম্বর আর প্রতিটা প্রশ্নের বাংলায় ব্যাখ্যা।" + (" একদম ফ্রি।" if free else ""),
                      f"/mock/{s}/{n}/", [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/"), (d["name"], f"/mock/{s}/"), (t["title"], f"/mock/{s}/{n}/")])])
            out[f"mock/{s}/{n}/index.html"] = hh + header("/mock/") + f"""
<section class="mk-sec"><div class="wrap"><div class="crumb mk-crumb"><a href="/">হোম</a> › <a href="/mock/">মক টেস্ট</a> › <a href="/mock/{s}/">{d['name']}</a> › {t['title']}</div>
<div id="mockapp" data-src="{src}" data-enc="{0 if free else 1}" data-pack="{s}" data-salt="{d['salt']}" data-buy="{d['buy']}" data-id="{s}-{n}" data-next="{nxt}" data-list="/mock/{s}/"><noscript>মক টেস্ট দিতে JavaScript চালু রাখুন।</noscript></div>
</div></section>
<script src="/assets/mock.js?v=1" defer></script>
""" + FOOT
    return out
