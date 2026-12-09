# চাকরির পাঠশালা — আসল প্রশ্নপত্র ধরে বিষয় → টপিক → সাব-টপিক বিশ্লেষণ।
# ডেটা: content/pyq-analysis/<exam>.json — প্রতিটা প্রশ্ন একটা item: p (সাল), s (বিষয়), t (টপিক), st (সাব-টপিক), q (কী জিজ্ঞাসা করেছিল, নিজের ভাষায়)।
# নতুন সালের প্রশ্নপত্র যোগ করতে papers-এ একটা এন্ট্রি আর items-এ প্রতিটা প্রশ্ন যোগ করো — বাকি সব নিজে থেকে হিসাব হয়।
import glob, json, os
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
COL = ["#ff7a45", "#3b82f6", "#10b981", "#a855f7", "#f59e0b", "#ef4444", "#14b8a6", "#6366f1"]

CSS = """<style>
.an-tbl{width:100%;border-collapse:collapse;margin:10px 0 18px;font-size:.95rem}
.an-tbl th,.an-tbl td{border-bottom:1px solid #e6e8f0;padding:8px 6px;text-align:left;vertical-align:top}
.an-tbl th{background:#f5f6fb;color:#0b1533;font-weight:700}.an-tbl td.n{text-align:center;font-weight:700;white-space:nowrap}
.an-bar{height:10px;border-radius:99px;background:#eef0f6;overflow:hidden;min-width:60px}.an-bar span{display:block;height:100%;border-radius:99px}
.an-sub details{background:#fff;border-radius:14px;box-shadow:var(--shadow);margin:10px 0;padding:10px 14px}
.an-sub summary{cursor:pointer;font-weight:700;display:flex;justify-content:space-between;gap:10px}
.an-sub summary small{color:var(--muted);font-weight:600}
.an-q{margin:6px 0 2px;padding-left:18px;font-size:.92rem;color:#2b3350}.an-q li{margin:3px 0}
.an-yr{display:inline-block;font-size:.75rem;font-weight:700;border-radius:6px;padding:1px 6px;margin-right:6px;color:#fff}
.an-top{counter-reset:k}.an-top li{margin:6px 0}
.an-hl{background:linear-gradient(135deg,#fff7ed,#eef6ff);border-radius:18px;padding:16px 18px;margin:16px 0;box-shadow:var(--shadow)}
.an-hl h3{margin:0 0 6px}
</style>"""


def load():
    out = OrderedDict()
    for f in sorted(glob.glob(os.path.join(HERE, "content", "pyq-analysis", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        out[d["exam"]] = d
    return out


def _yrcol(years):
    return {y: COL[i % len(COL)] for i, y in enumerate(years)}


def top_subtopics(d, k=10):
    c = Counter((x["s"], x["t"], x["st"]) for x in d["items"])
    return c.most_common(k)


def summary_box(d, bn):
    """পরীক্ষার পাতায় ওপরে বসানোর ছোট বাক্স।"""
    years = [p["id"] for p in d["papers"]]
    top = top_subtopics(d, 6)
    li = "".join(f"<li><b>{st}</b> <small>({s} › {t})</small> — {bn(n)}টি প্রশ্ন</li>" for (s, t, st), n in top)
    return f"""<div class="an-hl"><h3>📊 আসল প্রশ্নপত্র ধরে বিশ্লেষণ ({" ও ".join(bn(y) for y in years)})</h3>
<p>{bn(len(d['items']))}টি আসল প্রশ্ন একটা একটা করে বিষয় → টপিক → সাব-টপিকে ভাগ করা হয়েছে। সবচেয়ে বেশি এসেছে:</p><ol class="an-top">{li}</ol>
<p><a class="btn pri" href="/pyq/{d['exam']}/prosno-bishleshon/">পুরো বিশ্লেষণ দেখুন — কোন সাব-টপিক থেকে কোন সালে কত প্রশ্ন →</a></p></div>"""


def pages(head, header, FOOT, breadcrumb, tg_band, bn, quiz_html, link, PBY, exams_by_slug, TODAY):
    out = {}
    for slug, d in load().items():
        ex = exams_by_slug.get(slug, {})
        name = ex.get("name", slug)
        years = [p["id"] for p in d["papers"]]
        yc = _yrcol(years)
        items = d["items"]
        subjects = list(OrderedDict.fromkeys(x["s"] for x in items))
        cnt = Counter((x["p"], x["s"]) for x in items)
        tot_y = Counter(x["p"] for x in items)

        def badge(y):
            return f'<span class="an-yr" style="background:{yc[y]}">{bn(y)}</span>'

        # ১. বিষয়ভিত্তিক ভাগ
        rows = ""
        for s in subjects:
            cells = "".join(f'<td class="n">{bn(cnt[(y, s)])} <small>({bn(round(100 * cnt[(y, s)] / max(1, tot_y[y])))}%)</small></td>' for y in years)
            rows += f"<tr><td><b>{s}</b></td>{cells}</tr>"
        subj_tbl = f'<table class="an-tbl"><tr><th>বিষয়</th>{"".join(f"<th>{p["label"]}</th>" for p in d["papers"])}</tr>{rows}<tr><td><b>মোট</b></td>{"".join(f"<td class=n>{bn(tot_y[y])}</td>" for y in years)}</tr></table>'

        # ২. প্রতিটা বিষয়ের টপিক → সাব-টপিক
        blocks = ""
        for s in subjects:
            its = [x for x in items if x["s"] == s]
            topics = Counter(x["t"] for x in its)
            stot = len(its)
            trows = ""
            for t, n in topics.most_common():
                per = "".join(f'<td class="n">{bn(sum(1 for x in its if x["t"] == t and x["p"] == y))}</td>' for y in years)
                pct = round(100 * n / stot)
                trows += f'<tr><td>{t}</td>{per}<td class="n">{bn(n)}</td><td><div class="an-bar"><span style="width:{pct}%;background:{COL[subjects.index(s) % len(COL)]}"></span></div></td></tr>'
            ttbl = f'<table class="an-tbl"><tr><th>টপিক</th>{"".join(f"<th>{bn(y)}</th>" for y in years)}<th>মোট</th><th>ভাগ</th></tr>{trows}</table>'
            det = ""
            for t, _ in topics.most_common():
                subs = Counter(x["st"] for x in its if x["t"] == t)
                inner = ""
                for st, n in subs.most_common():
                    qs = [x for x in its if x["t"] == t and x["st"] == st]
                    py = " · ".join(f"{bn(y)}: {bn(sum(1 for x in qs if x['p'] == y))}" for y in years)
                    li = "".join(f"<li>{badge(x['p'])}{x['q']}</li>" for x in qs)
                    inner += f'<p style="margin:10px 0 0"><b>{st}</b> — মোট {bn(n)}টি <small>({py})</small></p><ul class="an-q">{li}</ul>'
                det += f'<details><summary><span>{t}</span><small>{bn(sum(subs.values()))}টি প্রশ্ন · {bn(len(subs))}টি সাব-টপিক</small></summary>{inner}</details>'
            blocks += f'<h2 id="s{subjects.index(s)}">{s} — কোন টপিক থেকে কত প্রশ্ন</h2>{ttbl}<p><b>সাব-টপিক ধরে, আর ঠিক কী জিজ্ঞাসা করেছিল</b> (টিপে খুলুন):</p><div class="an-sub">{det}</div>'

        # ৩. সেরা সাব-টপিক
        top = top_subtopics(d, 15)
        toplist = "".join(f"<li><b>{st}</b> <small>({s} › {t})</small> — {bn(n)}টি</li>" for (s, t, st), n in top)

        # ৪. দুই সালেই এসেছে এমন সাব-টপিক
        both = [k for k in {(x["s"], x["t"], x["st"]) for x in items} if all(any(x["p"] == y and (x["s"], x["t"], x["st"]) == k for x in items) for y in years)]
        both_li = "".join(f"<li>{st} <small>({s} › {t})</small></li>" for s, t, st in sorted(both)) if len(years) > 1 else ""

        papers = "".join(f"<li><b>{p['label']}</b> — {bn(p['total'])}টি প্রশ্ন। {p['note']}</li>" for p in d["papers"])
        srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{t}</a></li>' for p in d["papers"] for t, u in p["src"])
        prod = PBY.get(ex.get("product")) if ex.get("product") else None
        cta = ""
        if prod:
            cta = f"""<div class="ctabox rv"><div><span class="kicker">পুরো প্রশ্ন, উত্তর আর ব্যাখ্যা চাই?</span><h3>{prod['exam']} — {prod['title']}</h3><p>{" · ".join(prod['pts'])} — মাত্র <b>₹{bn(prod['price'])}</b></p></div>
<div class="btns"><a class="btn pri" href="{link(prod['id'])}" target="_blank" rel="noopener">📘 সেটটা দেখুন ₹{bn(prod['price'])}</a><a class="btn" href="/store/">সব বিষয়ভিত্তিক PYQ সেট →</a></div></div>"""
        quiz = ""
        if d.get("quiz"):
            quiz = f"<h2>আগের প্রশ্নের ধাঁচে ফ্রি অনুশীলন — {bn(len(d['quiz']))}টি প্রশ্ন</h2><p>যে তথ্যগুলো আসল পরীক্ষায় জিজ্ঞাসা হয়েছিল, সেগুলো দিয়েই বানানো। টিপলেই উত্তর আর ব্যাখ্যা।</p>" + quiz_html(d["quiz"])

        path = f"/pyq/{slug}/prosno-bishleshon/"
        title = f"{name} আগের বছরের প্রশ্ন বিশ্লেষণ — সাব-টপিক ধরে ({' ও '.join(years)})"
        desc = f"{name}-এর আসল প্রশ্নপত্র ({', '.join(years)}) একটা একটা প্রশ্ন ধরে ভাগ: ইতিহাস, ভূগোল, বিজ্ঞান, গণিত, রিজনিং — কোন সাব-টপিক থেকে কত প্রশ্ন, কী জিজ্ঞাসা করেছিল।"
        title, desc = d.get("seo_title", title), d.get("desc", desc)
        hh = head(title, desc, path, [breadcrumb([("হোম", "/"), ("পরীক্ষা বিশ্লেষণ", "/pyq/"), (name, f"/pyq/{slug}/"), ("প্রশ্ন বিশ্লেষণ", path)])])
        nav = " · ".join(f'<a href="#s{i}">{s}</a>' for i, s in enumerate(subjects))
        body = f"""
<p class="lead2">শুধু "কোন বিষয়ে কত নম্বর" সবাই জানে। এখানে আসল প্রশ্নপত্রের <b>প্রতিটা প্রশ্ন</b> আলাদা করে দেখে ঠিক করা হয়েছে সেটা কোন বিষয়ের কোন টপিকের কোন সাব-টপিক থেকে এসেছে, আর কী জিজ্ঞাসা করা হয়েছিল। এতে বোঝা যায় কোথায় সময় দিলে সবচেয়ে বেশি নম্বর ওঠে।</p>
<h2>কোন প্রশ্নপত্র দেখা হয়েছে</h2><ul>{papers}</ul>
<h2>বিষয়ভিত্তিক ভাগ (আসল প্রশ্ন গুনে)</h2>{subj_tbl}
<p><b>সরাসরি যান:</b> {nav}</p>
<h2>সবচেয়ে বেশি প্রশ্ন এসেছে যেসব সাব-টপিক থেকে</h2><ol class="an-top">{toplist}</ol>
{f'<h2>দুই প্রশ্নপত্রেই এসেছে (বারবার আসে)</h2><ul>{both_li}</ul>' if both_li else ''}
{blocks}
{quiz}
<h2>সূত্র</h2><ul class="srcs">{srcs}</ul>
<p><small>প্রশ্নের তালিকা পরীক্ষার পরে প্রকাশিত সূত্র থেকে নেওয়া; প্রশ্নের লেখা হুবহু নয়, কী জিজ্ঞাসা করা হয়েছিল সেটা নিজের ভাষায় ছোট করে লেখা। নতুন সালের প্রশ্নপত্র পেলেই যোগ হবে। শেষ হালনাগাদ: {bn(TODAY[8:10])}-{bn(TODAY[5:7])}-{bn(TODAY[:4])}।</small></p>"""
        out[f"pyq/{slug}/prosno-bishleshon/index.html"] = hh + header("/pyq/") + CSS + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/pyq/">পরীক্ষা বিশ্লেষণ</a> › <a href="/pyq/{slug}/">{name}</a> › প্রশ্ন বিশ্লেষণ</div>
<h1>{name}: আগের প্রশ্ন বিশ্লেষণ — কোন সাব-টপিক থেকে কত প্রশ্ন</h1><p>{bn(len(items))}টি আসল প্রশ্ন · {bn(len(years))}টি প্রশ্নপত্র ({" ও ".join(bn(y) for y in years)}) · বিষয় → টপিক → সাব-টপিক</p></div></section>
<section><div class="wrap"><article class="prose rv">{body}</article>
<div style="max-width:860px;margin:30px auto 0">{cta}</div></div></section>
{tg_band()}""" + FOOT
    return out
