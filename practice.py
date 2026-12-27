# অধ্যায়ভিত্তিক ফ্রি প্র্যাকটিস টেস্ট (/practice/) — ২৪ ডিসে ২০২৬। ডেটা: tools/make_practice.py → mockdata/practice/*.json
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))
CSS = '<link rel="stylesheet" href="/assets/mock.css?v=1">'
ORDER = ["অঙ্ক", "রিজনিং", "ইংরেজি", "সাধারণ জ্ঞান"]

# অধ্যায়ের সূত্র ও কৌশল — প্রতিটা পাতার নিজের লেখা
TIPS = {
 "percentage": ["x-এর p% = x×p/১০০", "দাম r% বাড়লে খরচ একই রাখতে ব্যবহার কমাতে হবে r/(১০০+r)×১০০%", "পরপর +a% ও −b% = a − b − ab/১০০"],
 "profit-loss": ["লাভ% = লাভ/ক্রয়মূল্য×১০০ (সবসময় ক্রয়মূল্যের ওপর)", "বিক্রয়মূল্য = ক্রয়মূল্য×(১০০±হার)/১০০", "m% বেশি লিখে d% ছাড়: m − d − md/১০০"],
 "discount": ["ছাড় হিসাব হয় ধার্যমূল্যের ওপর", "বিক্রয়মূল্য = ধার্যমূল্য×(১০০−ছাড়)/১০০", "পরপর a% ও b% ছাড় = a + b − ab/১০০"],
 "simple-interest": ["সুদ = আসল×হার×সময়/১০০", "সুদে-আসলে = আসল + সুদ", "দ্বিগুণ হওয়ার সময় = ১০০/হার"],
 "compound-interest": ["সুদে-আসলে = আসল×(১+হার/১০০)<sup>বছর</sup>", "২ বছরে চক্রবৃদ্ধি ও সরল সুদের পার্থক্য = আসল×(হার/১০০)²", "অর্ধবার্ষিক হলে হার অর্ধেক, সময় দ্বিগুণ"],
 "ratio": ["অনুপাতের অংশগুলো যোগ করে ১ ভাগের মান বের করুন", "দুটো অনুপাত জুড়তে মাঝের রাশিটা সমান করুন", "অন্তর দেওয়া থাকলে অংশের অন্তর দিয়ে ভাগ করুন"],
 "average": ["গড় = যোগফল/সংখ্যা", "নতুন একজনের মান = পুরনো গড় + বৃদ্ধি×নতুন সংখ্যা", "১ থেকে n-এর গড় = (n+১)/২"],
 "time-work": ["একদিনের কাজ = ১/মোট দিন", "দুজনে মিলে = ab/(a+b)", "লোক×দিন = ধ্রুবক (ম₁দ₁ = ম₂দ₂)"],
 "speed-distance": ["দূরত্ব = বেগ×সময়", "কিমি/ঘণ্টা → মি/সে: ×৫/১৮", "সমান দূরত্বে গড় বেগ = ২ab/(a+b)"],
 "train": ["খুঁটি পার: পথ = ট্রেনের দৈর্ঘ্য", "প্ল্যাটফর্ম/সেতু পার: ট্রেন + প্ল্যাটফর্ম", "আগে বেগকে মি/সে-তে বদলান"],
 "boat-stream": ["অনুকূল = নৌকা + স্রোত", "প্রতিকূল = নৌকা − স্রোত", "স্রোত = (অনুকূল − প্রতিকূল)/২"],
 "pipes-cisterns": ["ভর্তি নল যোগ, খালি নল বিয়োগ", "দুটি ভর্তি নল = ab/(a+b)", "একটি ভর্তি (a), একটি খালি (b): ab/(b−a)"],
 "lcm-hcf": ["ল.সা.গু × গ.সা.গু = দুই সংখ্যার গুণফল", "গ.সা.গু: সবচেয়ে বড় সাধারণ গুণনীয়ক", "ল.সা.গু: সবচেয়ে ছোট সাধারণ গুণিতক"],
 "number-system": ["একক অঙ্ক: ঘাতকে ৪ দিয়ে ভাগ করে চক্র দেখুন", "১ থেকে n-এর যোগ = n(n+১)/২", "৯ দিয়ে বিভাজ্য: অঙ্কের যোগফল ৯-এর গুণিতক"],
 "mensuration": ["বৃত্ত: ক্ষেত্রফল πr², পরিধি ২πr", "আয়তক্ষেত্র: দৈর্ঘ্য×প্রস্থ, পরিসীমা ২(দৈর্ঘ্য+প্রস্থ)", "ঘনক: আয়তন a³, সমগ্র তল ৬a²"],
 "age": ["বর্তমান বয়সকে চলক ধরুন", "n বছর পরে প্রত্যেকের বয়স n বাড়ে", "দুজনের বয়সের অন্তর কখনো বদলায় না"],
 "simplification": ["BODMAS: বন্ধনী → এর → ভাগ → গুণ → যোগ → বিয়োগ", "১ থেকে ৩৫ পর্যন্ত বর্গ মুখস্থ রাখুন", "ভাগ-গুণ আগে, যোগ-বিয়োগ পরে"],
 "number-series": ["আগে পরপর পদের অন্তর দেখুন", "অন্তর না মিললে অনুপাত (গুণ) দেখুন", "বর্গ, ঘন, ×২+১ ধরনের নিয়ম মিলিয়ে দেখুন"],
 "coding-decoding": ["অক্ষরের ক্রম: E=৫, J=১০, O=১৫, T=২০, Y=২৫", "কত ঘর এগোল বা পিছোল আগে ধরুন", "Z-এর পরে আবার A আসে"],
 "direction": ["ওপরে উত্তর, ডানে পূর্ব ধরে ছবি আঁকুন", "ডানদিকে ঘোরা = ঘড়ির কাঁটার দিকে", "সোজা দূরত্বে পিথাগোরাস: ৩-৪-৫, ৫-১২-১৩, ৮-১৫-১৭"],
 "ranking": ["মোট = বাঁ থেকে স্থান + ডান থেকে স্থান − ১", "ডান থেকে স্থান = মোট − বাঁ থেকে স্থান + ১"],
 "calendar": ["দিন সংখ্যাকে ৭ দিয়ে ভাগ করে ভাগশেষ ধরুন", "সাধারণ বছরে ১টা, অধিবর্ষে ২টো বাড়তি দিন"],
 "clock": ["ঘণ্টার কাঁটা: মিনিটে ০.৫°, মিনিটের কাঁটা: মিনিটে ৬°", "কোণ = |৩০×ঘণ্টা − ৫.৫×মিনিট|"],
}
GKTIP = ["প্রশ্ন পড়ে অপশন দেখার আগে উত্তরটা মনে মনে ভাবুন", "ভুল প্রশ্নগুলোর ব্যাখ্যা খাতায় এক লাইনে লিখে রাখুন", "দু'দিন পরে একই সেট আবার দিন"]


def meta():
    f = os.path.join(HERE, "content", "practice", "index.json")
    return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []


def pages(head0, header, FOOT, breadcrumb, tg_band, BASE):
    head = lambda *a, **k: head0(*a, **k).replace("</head>", CSS + "</head>", 1)
    M = meta(); out = {}
    if not M: return out
    total = sum(m["n"] for m in M)
    blocks = ""
    for sec in ORDER:
        items = [m for m in M if m["sec"] == sec]
        if not items: continue
        cards = "".join(f'<a class="ncard rv d{i%3+1}" href="/practice/{m["slug"]}/"><span class="ntag">{sec} · ফ্রি</span><h3>{m["name"]}</h3><p>{bn(m["n"])}টা প্রশ্ন, প্রতিটার ব্যাখ্যা</p><span class="nmeta">টেস্ট দিন →</span></a>' for i, m in enumerate(items))
        two = " · ".join(f'<a href="/practice/{m["slug"]}/2/">{m["name"]} সেট ২</a>' for m in items if len(m["sets"]) > 1)
        two = f'<p style="margin-top:14px;text-align:center">দ্বিতীয় সেট: {two}</p>' if two else ""
        blocks += f'<section><div class="wrap"><div class="sec-head"><h2>{sec}</h2></div><div class="ngrid">{cards}</div>{two}</div></section>'
    h = head("অধ্যায়ভিত্তিক ফ্রি মক টেস্ট বাংলায় — অঙ্ক, রিজনিং, ইংরেজি, জিকে | চাকরির পাঠশালা",
             f"{bn(len(M))}টা অধ্যায়ে {bn(total)}টা প্রশ্ন, সবই ফ্রি: অঙ্ক, রিজনিং, ইংরেজি ও জিকের ছোট অনলাইন টেস্ট — ঘড়ি, নম্বর আর বাংলায় ব্যাখ্যা। লগইন লাগে না।",
             "/practice/", [breadcrumb([("হোম", "/"), ("অধ্যায়ভিত্তিক টেস্ট", "/practice/")])])
    out["practice/index.html"] = h + header("/mock/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › অধ্যায়ভিত্তিক টেস্ট</div>
<h1>📝 অধ্যায়ভিত্তিক ফ্রি টেস্ট</h1><p>যে অধ্যায়ে দুর্বল, সেটাই আগে দিন। {bn(len(M))}টা অধ্যায়, {bn(total)}টা প্রশ্ন — সব ফ্রি, লগইন ছাড়া।</p>
<div class="btns" style="margin-top:14px"><a class="btn pri" href="/mock/">পুরো পেপারের মক টেস্ট →</a><a class="btn ghost" href="/chart/">📋 তালিকা ও ফ্ল্যাশকার্ড</a></div></div></section>{blocks}{tg_band()}""" + FOOT
    for m in M:
        slug, name, sec = m["slug"], m["name"], m["sec"]
        tips = m.get("note") or "".join(f"<li>{x}</li>" for x in TIPS.get(slug, GKTIP))
        def _sib(x):
            a = f'<a href="/practice/{x["slug"]}/">{x["name"]}</a>'
            if len(x["sets"]) > 1: a += f' (<a href="/practice/{x["slug"]}/2/">সেট ২</a>)'
            return a
        sibs = " · ".join(_sib(x) for x in M if x["sec"] == sec and x["slug"] != slug)
        for i, sid in enumerate(m["sets"]):
            d = json.load(open(os.path.join(HERE, "mockdata", "practice", sid + ".json"), encoding="utf-8"))
            qs = d["sec"][0]["qs"]
            path = f"/practice/{slug}/" if i == 0 else f"/practice/{slug}/{i+1}/"
            part = f" — সেট {bn(i+1)}" if len(m["sets"]) > 1 else ""
            nxt = f"/practice/{slug}/{i+2}/" if i + 1 < len(m["sets"]) else ""
            samp = "".join(f'<div class="ex"><p class="exq"><b>{bn(j)}.</b> {q["q"]}</p><p>{" &nbsp; ".join("কখগঘ"[k]+") "+o for k, o in enumerate(q["o"]))}</p><details><summary>উত্তর ও ব্যাখ্যা দেখুন</summary><p class="exa">{q["ex"]}</p></details></div>' for j, q in enumerate(qs[:5], 1))
            title = f"{name} মক টেস্ট{part} — ফ্রি, বাংলায় ব্যাখ্যাসহ | চাকরির পাঠশালা"
            desc = f"{name}{part}: {bn(len(qs))}টা প্রশ্নের ফ্রি অনলাইন টেস্ট, ঘড়ি ও নেগেটিভ মার্কিং, জমা দিলেই নম্বর আর বাংলায় ব্যাখ্যা। WBPSC, WBP, রেল ও SSC-র প্রস্তুতির জন্য।"
            hh = head(title, desc, path, [breadcrumb([("হোম", "/"), ("অধ্যায়ভিত্তিক টেস্ট", "/practice/"), (name + part, path)])])
            other = f'<p><a class="btn" href="/practice/{slug}/{"" if i else "2/"}">{name} — সেট {bn(1 if i else 2)} →</a></p>' if len(m["sets"]) > 1 else ""
            out[path.strip("/") + "/index.html"] = hh + header("/mock/") + f"""
<section class="mk-sec"><div class="wrap"><div class="crumb mk-crumb"><a href="/">হোম</a> › <a href="/practice/">অধ্যায়ভিত্তিক টেস্ট</a> › {name}{part}</div>
<h1 style="font-size:clamp(20px,3vw,28px);margin:0 0 14px">{name}{part} — ফ্রি টেস্ট</h1>
<div id="mockapp" data-src="/mock/data/practice/{sid}.json" data-enc="0" data-pack="practice" data-salt="cp" data-buy="/store/" data-id="practice-{sid}" data-next="{nxt}" data-list="/practice/"><noscript>টেস্ট দিতে JavaScript চালু রাখুন।</noscript></div>
</div></section>
<section><div class="wrap"><article class="prose"><h2>{name}: {"মনে রাখার সূত্র ও কৌশল"}</h2><ul>{tips}</ul>
<h2>নমুনা প্রশ্ন ও সমাধান</h2>{samp}{other}
<h2>আরও {sec} টেস্ট</h2><p>{sibs or '<a href="/practice/">সব অধ্যায়</a>'}</p>
<p><a href="/mock/">পুরো পেপারের ফ্রি মক টেস্ট</a> · <a href="/clerkship-last-minute/">Clerkship শেষ মুহূর্তের রিভিশন</a> · <a href="/store/">নোট ও PDF সেট</a></p>
<h2>পরীক্ষা ধরে ফ্রি মডেল টেস্ট</h2><p>অধ্যায় ঝালানো হলে পুরো পরীক্ষার গড়নে বসুন: <a href="/wbssc-clerk-free-mock-test/">WBSSC ক্লার্ক মক ১</a> · <a href="/wbssc-clerk-free-mock-test/2/">মক ২</a> · <a href="/wb-police-warder-free-mock-test/">WB পুলিশ ওয়ার্ডার মক ১</a> · <a href="/wb-police-warder-free-mock-test/2/">মক ২</a> · SSC GD (<a href="/ssc-gd/test-1/">১</a>, <a href="/ssc-gd/test-2/">২</a>) · রেল গ্রুপ ডি (<a href="/rrb-group-d/test-1/">১</a>, <a href="/rrb-group-d/test-2/">২</a>) · RRB NTPC UG (<a href="/rrb-ntpc-ug/test-1/">১</a>, <a href="/rrb-ntpc-ug/test-2/">২</a>)।</p>
<p>ভুল হওয়া প্রশ্ন আবার দেখতে <a href="/mistakes/">ভুল খাতা</a>; আগের বছরের প্রশ্নের ধাঁচ দেখতে <a href="/pyq/wbp-constable/">WBP কনস্টেবল</a>, <a href="/pyq/wb-excise-constable/">আবগারি কনস্টেবল</a> ও <a href="/pyq/wbpsc-clerkship/">Clerkship</a> বিশ্লেষণ।</p></article></div></section>
<script src="/assets/mock.js?v=2" defer></script>""" + FOOT
    return out
