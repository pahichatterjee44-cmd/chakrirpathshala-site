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


# ───── SEO (৯ ডিসে ২০২৬): ফ্রি টেস্টের পাতায় আসল লেখা (অধ্যায়ের ভাগ + নমুনা প্রশ্ন); পেইড টেস্টের পাতা noindex —
# ওগুলোতে কোড ছাড়া কিছু দেখা যায় না, তাই Google-এর চোখে ৩৬০টা প্রায়-ফাঁকা একই রকম পাতা, পুরো নতুন সাইটের মান নামায়।
PYQ_SLUG = {"clerkship": "wbpsc-clerkship", "wbp-constable": "wbp-constable", "rrb-group-d": "rrb-group-d", "rrb-ntpc": "rrb-ntpc",
            "ssc-gd": "ssc-gd", "wbpsc-misc": "wbpsc-miscellaneous", "wbssc-group-d": "wbssc-group-d"}
ROBOTS_ON = '<meta name="robots" content="index,follow,max-image-preview:large">'
ROBOTS_OFF = '<meta name="robots" content="noindex,follow">'


def vis(t):
    import unicodedata
    return sum(1 for c in t if unicodedata.category(c) != "Mn")


def load_test(pack, n):
    f = os.path.join(MD, pack, f"{n}.json")
    return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else None


def topic_counts(test):
    """প্রতিটা বিভাগে কোন অধ্যায় থেকে কটা প্রশ্ন — আসল ডেটা গুনে।"""
    out = []
    for sec in test["sec"]:
        c = {}
        for q in sec["qs"]:
            t = (q.get("t") or "").split(" · ")[-1].strip()
            if t: c[t] = c.get(t, 0) + 1
        out.append((sec["n"], len(sec["qs"]), sorted(c.items(), key=lambda x: -x[1])))
    return out


def samples(test, seen, k=8):
    """নমুনা প্রশ্ন: বিভাগ ঘুরিয়ে, যেগুলোর ব্যাখ্যা বিস্তারিত; এক প্রশ্ন দুই পাতায় নয়।"""
    import re
    pools = []
    for sec in test["sec"]:
        pool = []
        for q in sec["qs"]:
            txt = q["q"] + " ".join(q["o"])
            ex = re.sub(r"<[^>]+>", "", q["ex"])
            if "<" in txt or q["q"] in seen or vis(ex) < 45 or "কারেন্ট" in (q.get("t") or "") or "— কোন" in q["q"]: continue
            pool.append((sec["n"], q, vis(ex)))
        pool.sort(key=lambda x: -min(x[2], 160))
        pools.append(pool)
    out, topics = [], set()
    while len(out) < k and any(pools):
        for pool in pools:
            while pool and len(out) < k:
                n, q, _ = pool.pop(0)
                if q.get("t") in topics and len(pool) > 3: continue
                topics.add(q.get("t")); seen.add(q["q"]); out.append((n, q)); break
    return out


def pack_links(s, P):
    L = []
    if s in PYQ_SLUG: L.append(f'<a href="/pyq/{PYQ_SLUG[s]}/">পরীক্ষা বিশ্লেষণ — কোন বিষয়ে কত নম্বর</a>')
    if s == "ido": L.append('<a href="/notes/factories-act-1948-osh-code-industrial-safety/">কারখানা আইন ও শিল্প নিরাপত্তার নোট</a>')
    L += ['<a href="/quiz/">বিষয় ধরে ফ্রি কুইজ</a>', '<a href="/notes/">ফ্রি নোট ও MCQ</a>', '<a href="/store/#brahma">ব্রহ্মাস্ত্র — বিষয়ভিত্তিক সেট</a>']
    L += [f'<a href="/mock/{d["slug"]}/">{d["name"]}</a>' for d in P if d["slug"] != s][:3]
    return " · ".join(L)


def pages(head0, header, FOOT, breadcrumb, BASE="https://chakrirpathshala.in"):
    head = lambda *a, **k: head0(*a, **k).replace("</head>", MOCK_CSS + "</head>", 1)
    out = {}
    P = packs()
    seen = set()
    if not P: return out
    # ---------- /mock/ হাব ----------
    cards = ""
    for d in P:
        ready = len(d["tests"])
        cards += f"""<a class="mk-pack rv" href="/mock/{d['slug']}/"><span class="mk-pic" style="background-image:url(/assets/pics/{d.get('pic','analysis')}_s.webp)"></span>
<div class="mk-pin"><span class="ntag">{d['exam']}</span><h3>{d['name']}</h3><p>{d['blurb']}</p>
<div class="mk-chips"><span>📝 {bn(ready)}টা টেস্ট</span><span>🎁 প্রথম {bn(d['free'])}টা ফ্রি</span><span>⏱ {bn(d['dur'])} মিনিট</span></div>
<b class="mk-go">টেস্ট দিন →</b></div></a>"""
    h = head("ফ্রি মক টেস্ট বাংলায় — WBPSC, WBP, রেল, SSC GD | চাকরির পাঠশালা",
             "WBPSC Clerkship, IDO, WBP কনস্টেবল, রেল ও SSC GD-র অনলাইন মক টেস্ট: ঘড়ি, নেগেটিভ মার্কিং, সঙ্গে সঙ্গে নম্বর আর বাংলায় ব্যাখ্যা। প্রতিটার প্রথম ৫টা ফ্রি।",
             "/mock/", [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/")]),
                        {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                            {"@type": "ListItem", "position": i, "name": d["name"], "url": f"{BASE}/mock/{d['slug']}/"} for i, d in enumerate(P, 1)]}])
    out["mock/index.html"] = h + header("/mock/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › মক টেস্ট</div>
<h1>🎯 অনলাইন মক টেস্ট — আসল পরীক্ষার মতো</h1>
<p>ঘড়ি ধরে পরীক্ষা, প্রশ্ন-প্যালেট, রিভিউ-চিহ্ন, নেগেটিভ মার্কিং — একদম পরীক্ষার হলের মতো। জমা দিলেই নম্বর, বিভাগ ধরে বিশ্লেষণ আর প্রতিটা প্রশ্নের বাংলায় বিস্তারিত ব্যাখ্যা। আগের বছরের আসল প্রশ্ন দেখে, নতুন সিলেবাস মেনে বানানো। প্রতিটা সিরিজের প্রথম ৫টা টেস্ট একদম ফ্রি।</p></div></section>
<section><div class="wrap"><a class="brbanner rv" href="/practice/" style="margin-bottom:18px"><span class="fire">📝</span><div><b>অধ্যায়ভিত্তিক ফ্রি টেস্ট</b><span>অঙ্ক, রিজনিং, ইংরেজি, জিকে — অধ্যায় ধরে, সব ফ্রি</span></div><i>দিন →</i></a>{__import__("freemock").hub_links()}<div class="sec-head"><h2>টেস্ট সিরিজ বেছে নিন</h2></div><div class="mk-packs">{cards}</div></div></section>
<section><div class="wrap"><article class="prose rv"><h2>কীভাবে দেবেন</h2><ol><li>সিরিজ খুলে একটা ফ্রি টেস্ট বাছুন, নিয়ম পড়ে "টেস্ট শুরু করুন" টিপুন।</li><li>প্রশ্নের নম্বরে টিপে যেকোনো প্রশ্নে যান; সন্দেহের প্রশ্ন রিভিউ-র জন্য চিহ্ন দিয়ে রাখুন।</li><li>জমা দিলেই নম্বর, সঠিক-ভুল, বিভাগ ধরে নির্ভুলতা আর প্রতিটা প্রশ্নের ব্যাখ্যা দেখবেন।</li><li>পেইড টেস্ট খুলতে Topmate থেকে প্যাক কিনুন — সঙ্গে সঙ্গে একটা অ্যাক্সেস কোড পাবেন, সেটা একবার বসালেই পুরো প্যাক খুলে যাবে।</li></ol></article></div></section>
""" + FOOT
    # ---------- প্রতিটা প্যাক ----------
    for d in P:
        s = d["slug"]
        items = ""
        for t in d["tests"]:
            n = t["n"]; free = n <= d["free"]
            items += f"""<a class="mk-titem{' free' if free else ''}" href="/mock/{s}/{n}/"><b>{bn(n)}</b><div><h4>{t['title']}</h4><span>{bn(t.get('q', d['q']))} প্রশ্ন · {bn(d['dur'])} মিনিট{(' · ' + t['tag']) if t.get('tag') else ''}</span></div><em>{'🎁 ফ্রি' if free else '🔒 প্যাকে'}</em><i class="mk-done" data-tid="{s}-{n}"></i></a>"""
        desc = d["seo_desc"]
        if not 115 <= vis(desc) <= 158:
            desc = f"{d['name'].replace(' সিরিজ', '')} বাংলায়: {bn(d['q'])} প্রশ্ন, {bn(d['dur'])} মিনিট — {', '.join(a.split(' (')[0].split(' ও ')[0] for a, _ in d['pattern'][:3])}। জমা দিলেই নম্বর, বিভাগ ধরে বিশ্লেষণ আর ব্যাখ্যা। প্রথম {bn(d['free'])}টা ফ্রি।"
        # প্রথম ফ্রি টেস্টগুলোর প্রশ্ন গুনে অধ্যায়ের ভাগ
        agg, nt = {}, 0
        for k in range(1, d["free"] + 1):
            tt = load_test(s, k)
            if not tt: continue
            nt += 1
            for nm, _, tc in topic_counts(tt):
                for a, b in tc: agg.setdefault(nm, {}); agg[nm][a] = agg[nm].get(a, 0) + b
        trows = "".join(f"<tr><td><b>{nm}</b></td><td>" + ", ".join(f"{a} ({bn(b)})" for a, b in sorted(c.items(), key=lambda x: -x[1])[:7]) + "</td></tr>" for nm, c in agg.items())
        extra = f"""
<section><div class="wrap"><article class="prose rv">
<h2>{d['name']}: কোন অধ্যায় থেকে কত প্রশ্ন</h2><p>ফ্রি {bn(nt)}টা টেস্টের সব প্রশ্ন গুনে প্রতিটা বিভাগে যে অধ্যায়গুলো থেকে সবচেয়ে বেশি প্রশ্ন আছে (বন্ধনীতে প্রশ্নের সংখ্যা) — দুর্বল অধ্যায়টা আগে ঝালিয়ে নিয়ে টেস্টে বসুন।</p>
<table><tr><th>বিভাগ</th><th>বেশি প্রশ্নের অধ্যায়</th></tr>{trows}</table>
<h2>সাধারণ প্রশ্ন</h2>
<h3>{d['exam']} মক টেস্টে কটা প্রশ্ন, কত সময়?</h3><p>প্রতিটা ফুল মকে {bn(d['q'])}টা প্রশ্ন, সময় {bn(d['dur'])} মিনিট। {d['marking']}</p>
<h3>ফ্রি টেস্ট দিতে কি টাকা বা লগইন লাগে?</h3><p>না। প্রথম {bn(d['free'])}টা টেস্ট লগইন ছাড়াই ফ্রি; জমা দিলেই নম্বর ও প্রতিটা প্রশ্নের ব্যাখ্যা দেখা যায়। বাকিগুলো {bn(d['price'])} টাকার প্যাকে।</p>
<h3>মোবাইলে দেওয়া যাবে?</h3><p>হ্যাঁ, মোবাইল বা কম্পিউটারের ব্রাউজারেই — কোনো অ্যাপ নামাতে হয় না।</p>
<h2>সঙ্গে পড়ুন</h2><p>{pack_links(s, P)}</p></article></div></section>""" if trows else ""
        _ld = [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/"), (d["name"], f"/mock/{s}/")])]
        if trows:  # দৃশ্যমান "সাধারণ প্রশ্ন"-এর হুবহু একই লেখা FAQPage schema-য় (লুকানো কিছু নয়)
            _qa = [(f"{d['exam']} মক টেস্টে কটা প্রশ্ন, কত সময়?", f"প্রতিটা ফুল মকে {bn(d['q'])}টা প্রশ্ন, সময় {bn(d['dur'])} মিনিট। {d['marking']}"),
                   ("ফ্রি টেস্ট দিতে কি টাকা বা লগইন লাগে?", f"না। প্রথম {bn(d['free'])}টা টেস্ট লগইন ছাড়াই ফ্রি; জমা দিলেই নম্বর ও প্রতিটা প্রশ্নের ব্যাখ্যা দেখা যায়। বাকিগুলো {bn(d['price'])} টাকার প্যাকে।"),
                   ("মোবাইলে দেওয়া যাবে?", "হ্যাঁ, মোবাইল বা কম্পিউটারের ব্রাউজারেই — কোনো অ্যাপ নামাতে হয় না।")]
            _ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _qa]})
        h = head(d["seo_title"], desc, f"/mock/{s}/", _ld)
        syl = "".join(f"<tr><td>{a}</td><td>{bn(b)}</td></tr>" for a, b in d["pattern"])
        out[f"mock/{s}/index.html"] = h + header("/mock/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › <a href="/mock/">মক টেস্ট</a> › {d['name']}</div>
<h1>{d['h1']}</h1><p>{d['lead']}</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="/mock/{s}/1/">▶ ফ্রি টেস্ট ১ দিন</a><a class="btn ghost" href="{d['buy']}" target="_blank" rel="noopener">🔓 পুরো প্যাক ₹{bn(d['price'])}</a></div></div></section>
<section><div class="wrap"><div class="mk-cols"><div><div class="sec-head"><h2>সব টেস্ট</h2></div><div class="mk-tlist">{items}</div></div>
<aside><div class="prose mk-side"><h3>পরীক্ষার ধরন</h3><table><tr><th>বিভাগ</th><th>প্রশ্ন</th></tr>{syl}</table><p>{d['marking']}</p>
<div class="mk-buybox"><b>পুরো প্যাক — মাত্র ₹{bn(d['price'])}</b><span>{bn(len(d['tests']))}টা টেস্ট · প্রতিটা প্রশ্নের ব্যাখ্যা · আগের বছরের প্রশ্নের ধাঁচে</span><a class="btn pri" href="{d['buy']}" target="_blank" rel="noopener">🛒 এখনই কিনুন</a><small>কেনার পর Topmate থেকে অ্যাক্সেস কোড পাবেন — যেকোনো পেইড টেস্ট খুলে কোডটা বসান।</small></div></div></aside></div></div></section>
{extra}
<script>try{{var H=JSON.parse(localStorage.getItem('cphist')||'{{}}');document.querySelectorAll('.mk-done').forEach(function(e){{var r=H[e.getAttribute('data-tid')];if(r)e.textContent='✔ '+r.score+'/'+r.max;}});}}catch(e){{}}</script>
""" + FOOT
        tests = d["tests"]
        for i, t in enumerate(tests):
            n = t["n"]; free = n <= d["free"]
            src = f"/mock/data/{s}/{n}.json" if free else f"/mock/data/{s}/{n}.enc.json"
            nxt = f"/mock/{s}/{tests[i+1]['n']}/" if i + 1 < len(tests) else ""
            tc = load_test(s, n) if free else None
            title = f"{t['title']} — {'ফ্রি অনলাইন মক টেস্ট, বাংলায় ব্যাখ্যাসহ' if free else 'মক টেস্ট'} | চাকরির পাঠশালা"
            if tc:
                top = [x[0] for _, _, c in topic_counts(tc) for x in c[:1]][:3]
                desc = f"{t['title']}: {bn(t.get('q', d['q']))} প্রশ্ন, {bn(d['dur'])} মিনিট, লগইন ছাড়াই ফ্রি। {', '.join(top)} সহ সব বিভাগ, সঙ্গে সঙ্গে নম্বর আর প্রতিটা প্রশ্নের বাংলায় ব্যাখ্যা।"
                if vis(desc) > 158: desc = f"{t['title']}: {bn(t.get('q', d['q']))} প্রশ্ন, {bn(d['dur'])} মিনিট, লগইন ছাড়াই ফ্রি। আসল পরীক্ষার মতো ঘড়ি, সঙ্গে সঙ্গে নম্বর আর প্রতিটা প্রশ্নের বাংলায় ব্যাখ্যা।"
            else:
                desc = f"{t['title']} — {bn(t.get('q', d['q']))} প্রশ্ন, {bn(d['dur'])} মিনিটের অনলাইন টেস্ট, প্রতিটা প্রশ্নের বাংলায় ব্যাখ্যা।"
            hh = head(title, desc, f"/mock/{s}/{n}/", [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/"), (d["name"], f"/mock/{s}/"), (t["title"], f"/mock/{s}/{n}/")])])
            below = ""
            sib = ""
            if tc:
                others = [x for x in tests if x["n"] <= d["free"] and x["n"] != n]
                if others:
                    sib = "<p><b>এই প্যাকের অন্য ফ্রি টেস্ট:</b> " + " · ".join(f'<a href="/mock/{s}/{x["n"]}/">{x["title"]}</a>' for x in others) + "</p>"
            if tc:
                rows = "".join(f"<tr><td><b>{nm}</b></td><td>{bn(cn)}</td><td>" + ", ".join(f"{a} ({bn(b)})" for a, b in c[:6]) + "</td></tr>" for nm, cn, c in topic_counts(tc))
                qs = ""
                for i2, (nm, q) in enumerate(samples(tc, seen), 1):
                    opts = "".join(f"<li>{'কখগঘঙ'[j]}) {o}</li>" for j, o in enumerate(q["o"]))
                    qs += f"""<div class="ex"><p class="exq"><b>{bn(i2)}.</b> {q['q']} <small>({nm})</small></p><ul style="list-style:none;padding-left:8px">{opts}</ul><details><summary>উত্তর ও ব্যাখ্যা দেখুন</summary><p class="exa">{'' if 'সঠিক উত্তর' in q['ex'] else f"সঠিক উত্তর: <b>{q['o'][q['a']]}</b>। "}{q['ex']}</p></details></div>"""
                below = f"""
<section><div class="wrap"><article class="prose"><h2>এই টেস্টে কোন অধ্যায় থেকে কত প্রশ্ন</h2>
<table><tr><th>বিভাগ</th><th>প্রশ্ন</th><th>বেশি প্রশ্নের অধ্যায়</th></tr>{rows}</table><p>{d['marking']}</p>
<h2>{t['title']} — নমুনা প্রশ্ন ও ব্যাখ্যা</h2><p>আগে ওপরের টেস্টটা দিয়ে নিন, তারপর এখানে মিলিয়ে দেখুন।</p>{qs}
<h2>সঙ্গে পড়ুন</h2>{sib}<p>{pack_links(s, P)}</p></article></div></section>"""
            page = hh + header("/mock/") + f"""
<section class="mk-sec"><div class="wrap"><div class="crumb mk-crumb"><a href="/">হোম</a> › <a href="/mock/">মক টেস্ট</a> › <a href="/mock/{s}/">{d['name']}</a> › {t['title']}</div>
<h1 style="font-size:clamp(20px,3vw,28px);margin:0 0 14px">{t['title']} — {'ফ্রি অনলাইন টেস্ট' if free else 'অনলাইন টেস্ট'}</h1>
<div id="mockapp" data-src="{src}" data-enc="{0 if free else 1}" data-pack="{s}" data-salt="{d['salt']}" data-buy="{d['buy']}" data-id="{s}-{n}" data-next="{nxt}" data-list="/mock/{s}/"><noscript>মক টেস্ট দিতে JavaScript চালু রাখুন।</noscript></div>
</div></section>{below}
<script src="/assets/mock.js?v=2" defer></script>
""" + FOOT
            if not tc:
                assert ROBOTS_ON in page
                page = page.replace(ROBOTS_ON, ROBOTS_OFF, 1)
            out[f"mock/{s}/{n}/index.html"] = page
    return out
