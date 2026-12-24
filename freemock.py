# পরীক্ষা ধরে "free mock test" পাতা — Search Console-এ লোকে এভাবেই খোঁজে (২৪ ডিসে ২০২৬)। ডেটা: tools/make_examsets.py
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))
CSS = '<link rel="stylesheet" href="/assets/mock.css?v=1">'

EXAMS = [
 {"slug": "wbssc-clerk", "path": "wbssc-clerk-free-mock-test", "exam": "WBSSC Group-C Clerk",
  "pattern": [("সাধারণ জ্ঞান (General Awareness)", 20), ("ইংরেজি", 10), ("রিজনিং", 10), ("পাটিগণিত", 20)],
  "marking": "প্রতিটা প্রশ্নে ১ নম্বর, ভুলে নম্বর কাটা হয় না। মোট ৬০ নম্বর, সময় ১ ঘণ্টা।",
  "about": "West Bengal School Service Commission-এর Group-C (Clerk) পদের লিখিত পরীক্ষার সিলেবাস অনুযায়ী ৬০ নম্বরের ভাগ: সাধারণ জ্ঞান ২০, ইংরেজি ১০, রিজনিং ১০, পাটিগণিত ২০।",
  "plan": ["পাটিগণিত ২০ নম্বর: শতকরা, অনুপাত, গড়, লাভ-ক্ষতি আগে শেষ করুন।", "সাধারণ জ্ঞান ২০ নম্বর: কারেন্ট অ্যাফেয়ার্স আলাদা করে পড়ুন, এই মকে তা নেই।", "নেগেটিভ মার্কিং না থাকলে কোনো প্রশ্ন ফাঁকা রাখবেন না (নিজের বিজ্ঞপ্তিতে মিলিয়ে নিন)।"]},
 {"slug": "wbp-warder", "path": "wb-police-warder-free-mock-test", "exam": "WB Police Warder",
  "pattern": [("সাধারণ জ্ঞান", 25), ("ইংরেজি", 25), ("পাটিগণিত", 20), ("রিজনিং", 10), ("কম্পিউটার", 10)],
  "marking": "প্রতিটা প্রশ্নে ১ নম্বর, ভুলে ¼ নম্বর কাটা। মোট ৯০ নম্বর, সময় ১ ঘণ্টা।",
  "about": "২০২৩ সালের WB Police Warder বিজ্ঞপ্তির লিখিত পরীক্ষার ভাগ ধরে বানানো: সাধারণ জ্ঞান ২৫, ইংরেজি ২৫, পাটিগণিত ২০, রিজনিং ১০, কম্পিউটার ১০। নতুন বিজ্ঞপ্তিতে ভাগ বদলাতে পারে।",
  "plan": ["৯০টা প্রশ্ন, ৬০ মিনিট: প্রশ্নপ্রতি গড়ে ৪০ সেকেন্ড।", "আগে সাধারণ জ্ঞান ও কম্পিউটার সেরে অঙ্কের জন্য সময় রাখুন।", "আন্দাজে সব দাগাবেন না, ভুলে ¼ নম্বর কাটা যায়।"]},
]


def hub_links():
    return "".join(f'<a class="brbanner rv" href="/{e["path"]}/" style="margin-bottom:12px"><span class="fire">🎯</span><div><b>{e["exam"]} Free Mock Test</b><span>{bn(sum(n for _, n in e["pattern"]))}টা প্রশ্ন, ২টো ফ্রি সেট</span></div><i>দিন →</i></a>' for e in EXAMS)


def pages(head0, header, FOOT, breadcrumb, tg_band, BASE):
    head = lambda *a, **k: head0(*a, **k).replace("</head>", CSS + "</head>", 1)
    out = {}
    for e in EXAMS:
        total = sum(n for _, n in e["pattern"]); name = e["exam"]
        for s in (1, 2):
            sid = f"{e['slug']}-{s}"
            d = json.load(open(os.path.join(HERE, "mockdata", "examfree", sid + ".json"), encoding="utf-8"))
            path = f"/{e['path']}/" if s == 1 else f"/{e['path']}/2/"
            title = (f"{name} Free Mock Test বাংলায় — {bn(total)} প্রশ্ন | চাকরির পাঠশালা" if s == 1
                     else f"{name} Mock Test সেট ২ — ফ্রি অনুশীলন | চাকরির পাঠশালা")
            desc = (f"{name} ফ্রি মক টেস্ট সেট {bn(s)}: {bn(total)}টা প্রশ্ন, ১ ঘণ্টা, পরীক্ষার ভাগ ধরে সাজানো। লগইন ছাড়া দিন, সঙ্গে সঙ্গে নম্বর আর বাংলায় ব্যাখ্যা দেখুন।")
            h = head(title, desc, path, [breadcrumb([("হোম", "/"), ("মক টেস্ট", "/mock/"), (f"{name} সেট {bn(s)}", path)])])
            rows = "".join(f"<tr><td>{a}</td><td>{bn(n)}</td></tr>" for a, n in e["pattern"])
            samp = ""
            j = 0
            for sec in d["sec"]:
                for q in sec["qs"][:2]:
                    j += 1
                    opts = " &nbsp; ".join("কখগঘ"[k] + ") " + o for k, o in enumerate(q["o"]))
                    samp += f'<div class="ex"><p class="exq"><b>{bn(j)}.</b> {q["q"]} <small>({sec["n"]})</small></p><p>{opts}</p><details><summary>উত্তর ও ব্যাখ্যা দেখুন</summary><p class="exa">{q["ex"]}</p></details></div>'
            other = f'/{e["path"]}/2/' if s == 1 else f'/{e["path"]}/'
            olinks = " · ".join(f'<a href="/{x["path"]}/">{x["exam"]} Mock Test</a>' for x in EXAMS if x is not e)
            plan = "".join(f"<li>{x}</li>" for x in e["plan"])
            out[path.strip("/") + "/index.html"] = h + header("/mock/") + f"""
<section class="mk-sec"><div class="wrap"><div class="crumb mk-crumb"><a href="/">হোম</a> › <a href="/mock/">মক টেস্ট</a> › {name} সেট {bn(s)}</div>
<h1 style="font-size:clamp(20px,3vw,28px);margin:0 0 8px">{name} Free Mock Test — সেট {bn(s)}</h1>
<p style="margin:0 0 14px">এটা চাকরির পাঠশালার বানানো অনুশীলনী টেস্ট, কমিশনের প্রশ্নপত্র বা আগের বছরের প্রশ্ন নয়। <a href="{other}">অন্য সেটটা দিন →</a></p>
<div id="mockapp" data-src="/mock/data/examfree/{sid}.json" data-enc="0" data-pack="examfree" data-salt="cp" data-buy="/store/" data-id="examfree-{sid}" data-next="{other if s == 1 else ''}" data-list="/mock/"><noscript>টেস্ট দিতে JavaScript চালু রাখুন।</noscript></div>
</div></section>
<section><div class="wrap"><article class="prose"><h2>{name}: লিখিত পরীক্ষার ভাগ</h2><p>{e["about"]}</p>
<table><tr><th>বিভাগ</th><th>প্রশ্ন</th></tr>{rows}</table><p>{e["marking"]} আবেদনের আগে সরকারি বিজ্ঞপ্তি মিলিয়ে নিন।</p>
<h2>প্রস্তুতি নেবেন কীভাবে</h2><ul>{plan}</ul>
<h2>এই সেটের নমুনা প্রশ্ন</h2>{samp}
<h2>সঙ্গে পড়ুন</h2><p>{olinks} · <a href="/practice/">অধ্যায়ভিত্তিক ফ্রি টেস্ট</a> · <a href="/current-affairs/">কারেন্ট অ্যাফেয়ার্স</a> · <a href="/notes/">ফ্রি নোট</a></p></article></div></section>
<script src="/assets/mock.js?v=1" defer></script>""" + FOOT
    return out
