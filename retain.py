# বারবার ফেরার জিনিস: আজকের ১০, ভুল খাতা, RRB NTPC UG পাতা ও মডেল টেস্ট (২৪ ডিসে ২০২৬)
import json, os, random, glob

HERE = os.path.dirname(os.path.abspath(__file__))
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))

CSS = """<style>.dq-bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px}.dq-bar>*{background:#fff;color:#14203c;border:1px solid #e3e6f0;border-radius:30px;padding:6px 14px;font-size:14px}
.dq-card{background:#fff;color:#14203c;border:1px solid #e3e6f0;border-radius:18px;padding:18px;max-width:640px}.dq-n{font-size:13px;color:#4338ca;font-weight:700}.dq-q{font-size:19px;font-weight:600;margin:8px 0 14px}
.dq-o{display:block;width:100%;text-align:left;background:#f5f6fb;color:#14203c;border:2px solid transparent;border-radius:12px;padding:12px 14px;margin:0 0 9px;font:inherit;cursor:pointer}.dq-o.ok{border-color:#16a34a;background:#e9f9ee}.dq-o.no{border-color:#dc2626;background:#fdecec}
.dq-ex{background:#fff7e8;border-radius:12px;padding:10px 14px;margin:6px 0 12px}.dq-end{text-align:center}.dq-score{font-size:46px;font-weight:700;color:#4338ca}.dq-m{font-size:20px;letter-spacing:2px}
.dq-sub{background:#fff;color:#14203c;border-radius:18px;border:1px solid #e3e6f0;padding:14px 18px;margin-top:14px;max-width:640px}.dq-sub>div{display:flex;align-items:center;gap:10px;margin:8px 0}.dq-sub span{width:150px;font-size:14px}.dq-sub i{flex:1;height:9px;background:#eceef6;border-radius:9px;overflow:hidden}.dq-sub i b{display:block;height:100%;background:#ff7a18}.dq-sub em{font-style:normal;font-size:13px;width:44px;text-align:right}</style>"""

def pool():
    meta = json.load(open(os.path.join(HERE, "content", "practice", "index.json"), encoding="utf-8"))
    out = {}
    for m in meta:
        for s in m["sets"]:
            qs = json.load(open(os.path.join(HERE, "mockdata", "practice", s + ".json"), encoding="utf-8"))["sec"][0]["qs"]
            out.setdefault(m["sec"], []).extend({"q": q["q"], "o": q["o"], "a": q["a"], "ex": q.get("ex", "")} for q in qs)
    return out

def ntpc_sets():
    P = pool(); R = random.Random(20270102)
    own = []
    for q, a, b, c, d, ex in json.load(open(os.path.join(HERE, "content", "ntpc.json"), encoding="utf-8")):
        o = [a, b, c, d]; R.shuffle(o); own.append({"q": q, "o": o, "a": o.index(a), "ex": ex})
    R.shuffle(own)
    ga, mt, rs = P["সাধারণ জ্ঞান"][:], P["অঙ্ক"][:], P["রিজনিং"][:]
    for x in (ga, mt, rs): R.shuffle(x)
    out = {}
    for n in (1, 2):
        part = own[(n - 1) * 15: n * 15]
        g = part + ga[(n - 1) * 25: n * 25]; R.shuffle(g)
        sec = [{"n": "General Awareness", "qs": g}, {"n": "Mathematics", "qs": mt[(n - 1) * 30: n * 30]}, {"n": "Reasoning", "qs": rs[(n - 1) * 30: n * 30]}]
        assert [len(s["qs"]) for s in sec] == [40, 30, 30]
        out[f"data/ntpc-{n}.json"] = {"title": f"RRB NTPC UG মডেল টেস্ট {bn(n)}", "exam": "RRB NTPC UG · CBT-1", "dur": 90, "pos": 1, "neg": 0.33, "sec": sec}
    return out

def more_sets():
    P = pool(); R = random.Random(2027)
    def load(s): return [{"q": q["q"], "o": q["o"], "a": q["a"], "ex": q.get("ex", "")} for q in json.load(open(os.path.join(HERE, "mockdata", "practice", s + ".json"), encoding="utf-8"))["sec"][0]["qs"]]
    sci = load("gk-general-science") + load("gk-si-units") + load("gk-inventions")
    seen = {q["q"] for q in sci}
    ga = [q for q in P["সাধারণ জ্ঞান"] if q["q"] not in seen]
    mt, rs, en = P["অঙ্ক"][:], P["রিজনিং"][:], P["ইংরেজি"][:]
    for x in (sci, ga, mt, rs, en): R.shuffle(x)
    def take(x, n, k):
        assert len(x) >= k * n, (len(x), k, n)
        return x[(n - 1) * k: n * k]
    out = {}
    for n in (1, 2):
        out[f"data/ssc-gd-{n}.json"] = {"title": f"SSC GD মডেল টেস্ট {bn(n)}", "exam": "SSC GD কনস্টেবল", "dur": 60, "pos": 2, "neg": 0.25, "sec": [
            {"n": "Reasoning", "qs": take(rs, n, 20)}, {"n": "সাধারণ জ্ঞান", "qs": take(ga, n, 20)}, {"n": "অঙ্ক", "qs": take(mt, n, 20)}, {"n": "English", "qs": take(en, n, 20)}]}
        out[f"data/group-d-{n}.json"] = {"title": f"রেল গ্রুপ ডি মডেল টেস্ট {bn(n)}", "exam": "RRB Group D · CBT", "dur": 90, "pos": 1, "neg": 0.33, "sec": [
            {"n": "সাধারণ বিজ্ঞান", "qs": take(sci, n, 25)}, {"n": "গণিত", "qs": take(mt, n + 2, 25)}, {"n": "রিজনিং", "qs": take(rs, n + 2, 30)}, {"n": "সাধারণ সচেতনতা", "qs": take(ga, n + 2, 20)}]}
    return out

def data_files():
    d = ntpc_sets(); d.update(more_sets()); d["data/qpool.json"] = pool(); return d

def pages(head, header, FOOT, breadcrumb, tg_band, BASE):
    out = {}
    def page(path, title, desc, h1, lead, body, crumb, active="/daily/", css=CSS):
        h = head(title, desc, path, [breadcrumb([("হোম", "/"), (crumb, path)])])
        out[path.strip("/") + "/index.html"] = h.replace("</head>", css + "</head>") + header(active) + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › {crumb}</div><h1>{h1}</h1><p>{lead}</p></div></section>
<section><div class="wrap">{body}</div></section>""" + tg_band() + FOOT
    JS = '<script src="/assets/daily.js?v=2" defer></script>'
    page("/daily/", "আজকের ১০ প্রশ্ন — রোজের ফ্রি কুইজ বাংলায় | চাকরির পাঠশালা",
         "রোজ নতুন দশটা প্রশ্ন: অঙ্ক, রিজনিং, ইংরেজি আর জিকে। সঙ্গে সঙ্গে ব্যাখ্যা, টানা দিনের হিসেব আর ভুল খাতা। লগইন লাগে না, পুরোটাই ফ্রি।",
         "📅 আজকের ১০", "পাঁচ মিনিটের অভ্যাস। রোজ রাত বারোটার পরে নতুন সেট।",
         f"""<div id="dailyapp" data-mode="daily"><p>কুইজ চালাতে জাভাস্ক্রিপ্ট চালু রাখুন।</p></div>{JS}
<article class="prose" style="margin-top:22px"><h2>কীভাবে কাজে লাগাবেন</h2><p>প্রশ্ন দেখে আগে নিজে উত্তর ঠিক করুন, তারপর টিপুন। ভুল হলে ব্যাখ্যাটা পড়ুন। ওই প্রশ্ন <a href="/mistakes/">ভুল খাতায়</a> জমা হয় আর পরে আবার সামনে আসে। একদিন বাদ পড়ে গেলেও সপ্তাহে একবার আপনার টানা দিনের হিসেব ভাঙবে না।</p>
<p><a href="/corrections/">কোনো প্রশ্নে ভুল পেলে জানান</a>। আপনার স্কোর শুধু এই ফোনেই থাকে; আমরা কোথাও পাঠাই না। ব্রাউজারের ডেটা মুছলে হিসেবও মুছে যাবে।</p></article>""", "আজকের ১০")
    page("/mistakes/", "ভুল খাতা — যেটা ভুল হল সেটা আবার ঝালান | চাকরির পাঠশালা",
         "কুইজ আর মক টেস্টে যে প্রশ্নগুলো ভুল হয়েছে, সেগুলো কয়েক দিন পরে পরে আবার ফিরে আসে। তিনবার ঠিক হলে খাতা থেকে উঠে যায়। ফ্রি, লগইন ছাড়া।",
         "📕 আমার ভুল খাতা", "নতুন প্রশ্ন পড়ার চেয়ে নিজের ভুল শোধরানোয় নম্বর তাড়াতাড়ি বাড়ে।",
         f"""<div id="dailyapp" data-mode="book"></div>{JS}
<article class="prose" style="margin-top:22px"><h2>খাতাটা কীভাবে চলে</h2><p>ভুল হওয়া প্রশ্ন পরের দিন ফেরে। ঠিক হলে তিন দিন পরে, আবার ঠিক হলে সাত দিন পরে। তিনবার ঠিক করতে পারলে ধরে নেওয়া হয় মনে থেকে গেছে। খাতা এই ফোনের ব্রাউজারেই থাকে।</p><p>মক টেস্ট বা অধ্যায় টেস্ট জমা দিলে যে প্রশ্নগুলোর ভুল উত্তর দিয়েছিলেন সেগুলোও এখানে আসে। উত্তর না দিয়ে ছেড়ে দেওয়া প্রশ্ন খাতায় ওঠে না।</p><h2>হিসেব হারাতে না চাইলে</h2><p>ফোন বদলানোর বা ব্রাউজার পরিষ্কার করার আগে ব্যাকআপ ফাইল নামিয়ে রাখুন। পরে সেই ফাইল বেছে দিলে ভুল খাতা আর টানা দিনের হিসেব ফিরে আসবে।</p><p><button class="btn" id="dq-save">⬇ ব্যাকআপ নামান</button> <label class="btn" style="cursor:pointer">⬆ ব্যাকআপ ফেরান<input type="file" id="dq-load" accept=".json,application/json" hidden></label> <span id="dq-msg" role="status"></span></p></article>""", "ভুল খাতা")
    dl = "".join(f'<div class="ncard"><span class="ntag">PDF · ফ্রি</span><h3>{t}</h3><p>{d}</p><a class="btn pri" href="/assets/{f}.pdf" download>⬇ নামান</a></div>' for t, d, f in (
        ("➗ আগের বছরের অঙ্ক", "১৩৩টা প্রশ্ন আর সমাধান। Food SI ২০২৪ (তিন শিফট), WBP লেডি কনস্টেবল ২০১৮ ও ২০২৩।", "pyq-math"),
        ("🧠 আগের বছরের রিজনিং", "২৭টা প্রশ্ন আর ব্যাখ্যা। WBP লেডি কনস্টেবল ২০১৮ ও ২০২৩।", "pyq-reasoning"),
        ("📊 জিকে বিশ্লেষণ", "১২৯টা প্রশ্ন বিষয় ধরে, ছবি আর চার্ট সহ। রেল গ্রুপ ডি, WBP কনস্টেবল, Clerkship।", "pyq-gk-analysis")))
    page("/pyq-free/", "আগের বছরের প্রশ্ন ফ্রি PDF — অঙ্ক, রিজনিং ও জিকে | চাকরির পাঠশালা",
         "Food SI, WBP কনস্টেবল ও রেল গ্রুপ ডি-র আগের প্রশ্ন বাংলায়: অঙ্ক ও রিজনিং সমাধান সহ, জিকে বিষয় ধরে বিশ্লেষণ। তিনটে PDF পুরোপুরি ফ্রি।",
         "📥 আগের বছরের প্রশ্ন — ফ্রি PDF", "লগইন বা ইমেল লাগে না। নামিয়ে আগে নিজে কষুন, তারপর সমাধান মেলান।",
         f"""<div class="ngrid">{dl}</div><article class="prose" style="margin-top:22px"><h2>প্রশ্নগুলো কোথা থেকে</h2><p>Food SI ২০২৪-এর অঙ্ক booklace.com-এর সংকলন থেকে, লেডি কনস্টেবলের প্রশ্ন wbpscupsc.com থেকে। এগুলো সংকলিত প্রশ্ন, সরকারি প্রশ্নপত্র নয়। প্রশ্ন নিজের ভাষায় লেখা, সমাধান আমাদের। যেগুলোর লেখা অসম্পূর্ণ বা গোলমেলে ছিল, সেগুলো বাদ দিয়েছি।</p>
<h2>কীভাবে কাজে লাগাবেন</h2><p>অঙ্কের PDF থেকে রোজ একটা অধ্যায় ধরুন। ঘড়ি দেখে কষুন, প্রতি প্রশ্নে এক মিনিটের বেশি লাগলে দাগ দিয়ে রাখুন। জিকে বিশ্লেষণে দেখুন কোন বিষয় থেকে বেশি প্রশ্ন এসেছে, তবে হিসাবটা অল্প কয়েকটা প্রশ্নপত্রের বলে আন্দাজ হিসেবেই ধরবেন।</p><p><a href="/corrections/">কোনো ভুল চোখে পড়লে জানান</a>। সময় ধরে পরীক্ষা দিতে চাইলে <a href="/practice/">ফ্রি অধ্যায় টেস্ট</a> আছে।</p></article>""", "আগের প্রশ্ন")
    mcss = '<link rel="stylesheet" href="/assets/mock.css?v=1">'
    plan = [("২৪–২৫ ডিসেম্বর", "শতকরা, লাভ-ক্ষতি, অনুপাত", "percentage"), ("২৬–২৭ ডিসেম্বর", "সময়-কাজ, সময়-দূরত্ব, সুদ", "time-work"),
            ("২৮ ডিসেম্বর", "সিরিজ, কোডিং, চিহ্ন বদল", "symbol-operation"), ("২৯ ডিসেম্বর", "সংবিধান ও সংশোধনী", "gk-polity"),
            ("৩০ ডিসেম্বর", "প্রাচীন ও আধুনিক ইতিহাস", "gk-ancient-india"), ("৩১ ডিসেম্বর", "ভূগোল ও বিজ্ঞান", "gk-general-science"), ("১ জানুয়ারি", "নতুন কিছু নয়: ভুল খাতা আর একটা মডেল টেস্ট", "")]
    rows = "".join(f'<tr><td><b>{d}</b></td><td>{f"<a href=/practice/{s}/>{t}</a>" if s else t}</td></tr>' for d, t, s in plan)
    links = '<div class="btns"><a class="btn pri" href="/rrb-ntpc-ug/test-1/">▶ মডেল টেস্ট ১</a><a class="btn pri" href="/rrb-ntpc-ug/test-2/">▶ মডেল টেস্ট ২</a><a class="btn" href="/daily/">📅 আজকের ১০</a></div>'
    body = f"""<article class="prose">{links}
<h2>পরীক্ষার দিন</h2><p>CBT-1 হওয়ার কথা <b>২, ৪, ৫, ৬, ৭, ৮, ৯ ও ১১ জানুয়ারি ২০২৭</b>। পরীক্ষার শহর জানা যায় প্রায় ১০ দিন আগে, অ্যাডমিট কার্ড প্রায় ৪ দিন আগে। তারিখ রেলের ৮ ডিসেম্বরের নোটিস থেকে (<a href="https://testbook.com/news/rrb-ntpc-ug-2026-27-exam-date-out/" rel="nofollow noopener" target="_blank">খবরের সূত্র</a>)। নিজের দিনটা <a href="https://www.rrbcdg.gov.in/" rel="nofollow noopener" target="_blank">RRB-র সাইটে</a> মিলিয়ে নিন।</p>
<h2>প্রশ্নপত্রের গড়ন</h2><table><tr><th>বিভাগ</th><th>প্রশ্ন</th></tr><tr><td>সাধারণ সচেতনতা</td><td>৪০</td></tr><tr><td>গণিত</td><td>৩০</td></tr><tr><td>রিজনিং</td><td>৩০</td></tr></table><p>মোট ১০০ নম্বর, ৯০ মিনিট। ভুল উত্তরে ⅓ নম্বর কাটা যায়।</p>
<h2>২০২৫-এর পরীক্ষায় কী এসেছিল</h2><p>নিচেরগুলো পরীক্ষার্থীরা হল থেকে বেরিয়ে যা মনে করতে পেরেছিলেন (<a href="https://www.adda247.com/exams/railway/rrb-ntpc-exam-analysis-2025" rel="nofollow noopener" target="_blank">Adda247-এর শিফট বিশ্লেষণ</a>)। রেল এই তালিকা দেয়নি, আর এতে স্নাতক ও ১২ ক্লাস স্তর আলাদা করা নেই।</p>
<ul><li><b>জিকে:</b> কয়েকটা শিফটে কারেন্ট অ্যাফেয়ার্স একাই ১২–১৩টা। সংবিধানের ধারা (৩৭, ৯৭) আর সংশোধনী (৬৫, ৬৯), লোক আদালত, মাস্কি শিলালিপি, সঙ্গম সাহিত্য, বলভী, ২০১১ জনগণনার লিঙ্গানুপাত, ADB, NITI আয়োগ।</li>
<li><b>গণিত:</b> শতকরা ও লাভ-ক্ষতি-ছাড় বেশি; সুদ, সময়-কাজ, পরিমিতি, কিছু জ্যামিতি ও ত্রিকোণমিতি।</li>
<li><b>রিজনিং:</b> অক্ষরের ধারা, বসার বিন্যাস, চিহ্ন বদল, পরপর সাজানো, কোডিং।</li></ul>
<h2>শেষ ক'দিনের ছক</h2><table><tr><th>দিন</th><th>কী পড়বেন</th></tr>{rows}</table>
<p>আপনার পরীক্ষা পরে হলে বাকি দিনগুলোয় দুর্বল অধ্যায় আর গত ছ'মাসের <a href="/current-affairs/">কারেন্ট অ্যাফেয়ার্স</a> দেখুন।</p>
<h2>মডেল টেস্ট নিয়ে খোলাখুলি</h2><p>টেস্ট দুটো আসল প্রশ্নপত্র নয়। গড়ন পরীক্ষার মতো, আর জিকে-র একটা অংশ উপরের বিষয়গুলো ধরে তৈরি। এতে কারেন্ট অ্যাফেয়ার্স ধরা নেই, ওটা আলাদা পড়তে হবে। কোনো ভুল চোখে পড়লে WhatsApp-এ 6295603204 নম্বরে জানান।</p>{links}</article>"""
    page("/rrb-ntpc-ug/", "RRB NTPC UG ২০২৭: পরীক্ষার তারিখ, ছক ও ফ্রি টেস্ট | চাকরির পাঠশালা",
         "RRB NTPC UG CBT-1 ২–১১ জানুয়ারি ২০২৭। ১০০ প্রশ্নের গড়ন, ২০২৫-এর পরীক্ষার্থীদের মনে থাকা বিষয়, শেষ ক'দিনের পড়ার ছক আর দুটো ফ্রি মডেল টেস্ট।",
         "RRB NTPC UG: শেষ ক'দিন", "১২ ক্লাস স্তরের CBT-1 শুরু ২ জানুয়ারি। নতুন বই ধরার সময় নয়, ঝালানোর সময়।", body, "RRB NTPC UG", "/pyq/", "")
    for n in (1, 2):
        page(f"/rrb-ntpc-ug/test-{n}/", f"RRB NTPC UG ফ্রি মডেল টেস্ট {bn(n)} — ১০০ প্রশ্ন বাংলায়",
             f"RRB NTPC UG CBT-1-এর গড়নে ফ্রি মডেল টেস্ট {bn(n)}: ১০০ প্রশ্ন, ৯০ মিনিট, ভুলে নম্বর কাটা, জমা দিলেই বিভাগ ধরে ফল আর প্রতিটা প্রশ্নের ব্যাখ্যা।",
             f"RRB NTPC UG মডেল টেস্ট {bn(n)}", "১০০ প্রশ্ন, ৯০ মিনিট। এক বসায় শেষ করুন।",
             f'<div id="mockapp" data-src="/data/ntpc-{n}.json" data-id="ntpc-ug-{n}" data-list="/rrb-ntpc-ug/"></div><script src="/assets/mock.js?v=2" defer></script><p style="margin-top:18px"><a href="/rrb-ntpc-ug/">← পরীক্ষার তারিখ ও পড়ার ছক</a></p><article class="prose"><h2>টেস্টের আগে</h2><p>ফোন সাইলেন্ট করে, খাতা-কলম নিয়ে বসুন। প্রথমে যেগুলো নিশ্চিত জানেন সেগুলো করুন; যে অঙ্কে আটকাবেন সেটা চিহ্ন দিয়ে পরে ফিরুন। আন্দাজে সব ভরবেন না, কারণ ভুলে নম্বর কাটে। এটা অনুশীলনের মডেল প্রশ্ন, আসল প্রশ্নপত্র নয়। জমা দেওয়ার পর ভুল প্রশ্নগুলো ভুল খাতায় উঠে যায়।</p></article>',
             f"মডেল টেস্ট {bn(n)}", "/mock/", mcss)
    def exam(slug, key, name, title, desc, h1, lead, facts, plan, note):
        links = f'<div class="btns"><a class="btn pri" href="/{slug}/test-1/">▶ মডেল টেস্ট ১</a><a class="btn pri" href="/{slug}/test-2/">▶ মডেল টেস্ট ২</a><a class="btn" href="/daily/">📅 আজকের ১০</a></div>'
        body = f'<article class="prose">{links}{facts}<h2>কোন দিক থেকে শুরু করবেন</h2><ul>{plan}</ul><h2>মডেল টেস্ট নিয়ে</h2><p>{note} কোনো ভুল পেলে <a href="/corrections/">এখানে জানান</a>।</p><p><b>তথ্য শেষ যাচাই:</b> ২৪ ডিসেম্বর ২০২৬।</p>{links}</article>'
        page(f"/{slug}/", title, desc, h1, lead, body, name, "/pyq/", "")
        for n in (1, 2):
            page(f"/{slug}/test-{n}/", f"{name} ফ্রি মডেল টেস্ট {bn(n)} — বাংলায়, ফলসহ",
                 f"{name} পরীক্ষার গড়নে ফ্রি মডেল টেস্ট {bn(n)}। সময় ধরে দিন, জমা দিলেই বিভাগ ধরে নম্বর, ভুল প্রশ্ন আর প্রতিটার ব্যাখ্যা বাংলায় দেখুন।",
                 f"{name} মডেল টেস্ট {bn(n)}", "আসল পরীক্ষার মতো সময় ধরে, এক বসায়।",
                 f'<div id="mockapp" data-src="/data/{key}-{n}.json" data-id="{key}-{n}" data-list="/{slug}/"></div><script src="/assets/mock.js?v=2" defer></script><p style="margin-top:18px"><a href="/{slug}/">← {name}: পরীক্ষার খবর ও পড়ার পরামর্শ</a></p><article class="prose"><h2>টেস্টের আগে</h2><p>খাতা-কলম নিয়ে বসুন আর ফোন সাইলেন্ট রাখুন। নিশ্চিত প্রশ্নগুলো আগে সারুন, আটকে গেলে চিহ্ন দিয়ে পরে ফিরুন। ভুল উত্তরে নম্বর কাটে, তাই চোখ বুজে আন্দাজ করবেন না। এগুলো অনুশীলনের মডেল প্রশ্ন, আসল প্রশ্নপত্র নয়। জমা দেওয়ার পর ভুল প্রশ্নগুলো আপনার ভুল খাতায় উঠে যায়। কয়েক দিন পরে সেগুলো আবার সমাধান করে দেখুন।</p></article>',
                 f"মডেল টেস্ট {bn(n)}", "/mock/", mcss)
    exam("ssc-gd", "ssc-gd", "SSC GD", "SSC GD ২০২৭: পরীক্ষার খবর, ছক ও বাংলা মডেল টেস্ট",
         "SSC GD কনস্টেবল ২০২৭: বিজ্ঞপ্তির অবস্থা, ৮০ প্রশ্ন ১৬০ নম্বরের ছক, নেগেটিভ মার্কিং, বাংলায় পরীক্ষা দেওয়ার কথা আর দুটো ফ্রি মডেল টেস্ট।",
         "SSC GD কনস্টেবল ২০২৭", "বিজ্ঞপ্তি আসার আগেই প্রস্তুতি শুরু করলে সময় হাতে থাকে।",
         '<h2>এখন কী অবস্থা</h2><p>১৫ ডিসেম্বর ২০২৬ পর্যন্ত ২০২৭-এর বিজ্ঞপ্তি বেরোয়নি। SSC-র ক্যালেন্ডারে পরীক্ষা ধরা ছিল জানুয়ারি–মার্চ ২০২৭-এ, কিন্তু বিজ্ঞপ্তি দেরি করছে, তাই সময় পিছোতে পারে (<a href="https://unstop.com/blog/ssc-gd-exam" rel="nofollow noopener" target="_blank">সূত্র</a>)। পাকা খবর <a href="https://ssc.gov.in" rel="nofollow noopener" target="_blank">ssc.gov.in</a>-এ দেখুন।</p>'
         '<h2>আগের বারের ছক</h2><table><tr><th>বিভাগ</th><th>প্রশ্ন</th><th>নম্বর</th></tr><tr><td>রিজনিং</td><td>২০</td><td>৪০</td></tr><tr><td>জেনারেল নলেজ</td><td>২০</td><td>৪০</td></tr><tr><td>প্রাথমিক গণিত</td><td>২০</td><td>৪০</td></tr><tr><td>ইংরেজি বা হিন্দি</td><td>২০</td><td>৪০</td></tr></table><p>সময় ৬০ মিনিট, ভুলে ০.২৫ নম্বর কাটা। ২০২৬-এর বিজ্ঞপ্তি অনুযায়ী ভাষার অংশ বাদে প্রশ্নপত্র বাংলাতেও পাওয়া যায় (<a href="https://iceacademy.in/resources/ssc-gd/syllabus" rel="nofollow noopener" target="_blank">সূত্র</a>)। নতুন বিজ্ঞপ্তিতে মিলিয়ে নিন।</p>',
         '<li>অঙ্ক দশম শ্রেণির মানের: <a href="/practice/percentage/">শতকরা</a>, <a href="/practice/profit-loss/">লাভ-ক্ষতি</a>, <a href="/practice/time-work/">সময়-কাজ</a> দিয়ে শুরু করুন।</li><li>রিজনিং-এ <a href="/practice/blood-relation/">রক্তের সম্পর্ক</a>, <a href="/practice/analogy/">সাদৃশ্য</a>, <a href="/practice/letter-series/">অক্ষরের ধারা</a>।</li><li>জিকে-র জন্য <a href="/chart/">মুখস্থের তালিকা</a> রোজ একটা করে।</li><li>শারীরিক পরীক্ষাও আছে, তাই দৌড় এখন থেকেই শুরু করুন।</li>',
         "টেস্ট দুটো আসল প্রশ্নপত্র নয়; আগের বারের গড়নে বানানো অনুশীলন।")
    exam("rrb-group-d", "group-d", "রেল গ্রুপ ডি", "RRB Group D: ৩৫,৬০০ পদ অনুমোদন ও ফ্রি মডেল টেস্ট",
         "রেল গ্রুপ ডি-তে ৩৫,৬০০ পদ অনুমোদিত হয়েছে, বিজ্ঞপ্তি বাকি। আগের বারের ১০০ প্রশ্নের ছক, পড়ার পরামর্শ আর বাংলায় দুটো ফ্রি মডেল টেস্ট।",
         "রেল গ্রুপ ডি: পরের নিয়োগের প্রস্তুতি", "বিজ্ঞপ্তি এখনও আসেনি, তাই হাতে সময় আছে।",
         '<h2>এখন কী অবস্থা</h2><p>রেলওয়ে বোর্ড ১৮ ডিসেম্বর ২০২৬-এ লেভেল-১-এর ৩৫,৬০০ পদ অনুমোদন করেছে। বিস্তারিত বিজ্ঞপ্তি (CEN) এখনও বেরোয়নি, আবেদন শুরু হয়নি, পরীক্ষার তারিখও ঘোষণা হয়নি (<a href="https://www.oliveboard.in/rrb-group-d-notification/" rel="nofollow noopener" target="_blank">সূত্র</a>)। পাকা খবর <a href="https://www.rrbcdg.gov.in/" rel="nofollow noopener" target="_blank">RRB-র সাইটে</a> দেখুন।</p>'
         '<h2>আগের বারের ছক</h2><table><tr><th>বিভাগ</th><th>প্রশ্ন</th></tr><tr><td>সাধারণ বিজ্ঞান</td><td>২৫</td></tr><tr><td>গণিত</td><td>২৫</td></tr><tr><td>রিজনিং</td><td>৩০</td></tr><tr><td>সাধারণ সচেতনতা ও কারেন্ট অ্যাফেয়ার্স</td><td>২০</td></tr></table><p>মোট ১০০ প্রশ্ন, ৯০ মিনিট, ভুলে ⅓ নম্বর কাটা। নতুন বিজ্ঞপ্তিতে বদল হতে পারে।</p><p><a href="/pyq/rrb-group-d/">২০২৫-এর আসল ১০০ প্রশ্নের বিষয়ভিত্তিক বিশ্লেষণ দেখুন</a></p>',
         '<li>বিজ্ঞান আর গণিত মিলে অর্ধেক প্রশ্ন; এ দুটো আগে ধরুন।</li><li><a href="/practice/gk-general-science/">সাধারণ বিজ্ঞান</a> আর <a href="/chart/si-units/">SI একক</a> দিয়ে শুরু করুন।</li><li>রিজনিং রোজ ২০ মিনিট।</li><li>শারীরিক সক্ষমতা পরীক্ষা (PET) আছে, সেটার অভ্যাসও রাখুন।</li>',
         "টেস্ট দুটো আসল প্রশ্নপত্র নয়; আগের বারের গড়নে বানানো অনুশীলন। বিজ্ঞান অংশ আপাতত সাধারণ প্রশ্নের, অধ্যায় ধরে আরও যোগ করা দরকার।")
    page("/corrections/", "ভুল জানান — প্রশ্ন ও তথ্য সংশোধন | চাকরির পাঠশালা",
         "কোনো প্রশ্ন, উত্তর বা পরীক্ষার তারিখে ভুল চোখে পড়লে কীভাবে জানাবেন, আমরা কীভাবে যাচাই করি আর কোন সংশোধন হয়েছে, সব এক পাতায়।",
         "ভুল চোখে পড়লে জানান", "একটা ভুল উত্তর পরীক্ষায় নম্বর কাটাতে পারে। তাই আপনার চোখও আমাদের দরকার।",
         """<article class="prose"><h2>কীভাবে জানাবেন</h2><p>প্রশ্নটার স্ক্রিনশট আর পাতার নাম <a href="https://wa.me/916295603204" rel="noopener" target="_blank">WhatsApp 6295603204</a>-এ পাঠান। কেন ভুল মনে হচ্ছে, এক লাইনে লিখলে যাচাই করতে সুবিধা হয়।</p>
<h2>প্রশ্ন কোথা থেকে আসে</h2><p>অঙ্ক ও রিজনিং-এর অনেক প্রশ্ন কম্পিউটার প্রোগ্রাম দিয়ে তৈরি, উত্তরও হিসেব করে বসানো। জিকে ও ইংরেজির প্রশ্ন আলাদা তালিকা থেকে সাজানো। এগুলো মডেল প্রশ্ন। যেখানে কোনো আসল প্রশ্নপত্রের কথা বলা হয়, সেখানে কোন পরীক্ষা ও কোন সূত্র, তা লেখা থাকে।</p>
<h2>তারিখ ও খবর</h2><p>পরীক্ষার পাতায় সূত্রের লিঙ্ক আর যাচাইয়ের তারিখ দেওয়া থাকে। তবু আবেদন বা যাত্রার আগে সরকারি সাইট দেখে নিন।</p>
<h2>সংশোধনের তালিকা</h2><p>২৪ ডিসেম্বর ২০২৬: রেল গ্রুপ ডি-র পরীক্ষা ফেব্রুয়ারি ২০২৭-এ হবে, এমন একটা পুরোনো অনুমান আমাদের খসড়া পরিকল্পনায় ছিল। বিজ্ঞপ্তিই এখনও বেরোয়নি, তাই পাতায় কোনো তারিখ দেওয়া হয়নি।</p></article>""", "সংশোধন", "/", "")
    return out
