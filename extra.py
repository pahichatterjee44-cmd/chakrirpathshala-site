# চাকরির পাঠশালা — জিকে হাব, আজকের কুইজ, মাসিক কারেন্ট অ্যাফেয়ার্স। build.py থেকে ডাকা হয়।
import glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
SUBJECTS = ["ইতিহাস", "ভূগোল", "পরিবেশ", "রাজনীতি ও সংবিধান", "অর্থনীতি", "বিজ্ঞান", "পশ্চিমবঙ্গ", "অন্যান্য"]


def load_monthly():
    out = {}
    for f in glob.glob(os.path.join(HERE, "content", "monthly", "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        out[d["month"]] = d
    return out


def pages(notes, head, header, FOOT, breadcrumb, tg_band, bn, bn_date, note_card, quiz_html, BASE, TODAY):
    out = {}
    gk = [n for n in notes if n["cat"] == "gk"]
    chapters = [n for n in gk if n.get("subject")]
    dailies = [n for n in gk if not n.get("subject")]

    # ---------- /gk/ ----------
    blocks = []
    for sub in SUBJECTS:
        items = [n for n in chapters if n.get("subject") == sub]
        if items:
            blocks.append(f'<h2 class="subhead">{sub}</h2><div class="ngrid">' + "".join(note_card(n, i) for i, n in enumerate(items)) + "</div>")
    if dailies:
        blocks.append('<h2 class="subhead">রোজের জিকে কুইজ</h2><div class="ngrid">' + "".join(note_card(n, i) for i, n in enumerate(dailies[:9])) + "</div>")
    h = head("ছবি দিয়ে জিকে — ইতিহাস, ভূগোল, পরিবেশ অধ্যায় ধরে, সম্ভাব্য প্রশ্নসহ | চাকরির পাঠশালা",
             "ফ্লোচার্ট আর ছবিতে বোঝানো জিকে অধ্যায়: ইতিহাস, ভূগোল, পরিবেশ, সংবিধান, বিজ্ঞান। প্রতিটায় মনে রাখার কৌশল, পরীক্ষার ফাঁদ আর ১০টা MCQ — বাংলায়, ফ্রি।",
             "/gk/", [breadcrumb([("হোম", "/"), ("জিকে", "/gk/")])])
    out["gk/index.html"] = h + header("/gk/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › জিকে</div><h1>ছবি দিয়ে জিকে 🧠</h1>
<p>আগের পরীক্ষায় যে অধ্যায়গুলো থেকে বারবার প্রশ্ন আসে, সেগুলো ছবি আর ফ্লোচার্টে বোঝানো, যাতে একবার দেখলেই মনে থাকে। প্রতিটার শেষে এই অধ্যায় থেকে যেমন প্রশ্ন আসতে পারে, উত্তর আর ব্যাখ্যাসহ। নতুন অধ্যায় যোগ হয় নিয়মিত।</p></div></section>
<section><div class="wrap">{"".join(blocks) or "<p>শিগগিরই আসছে।</p>"}</div></section>
{tg_band()}""" + FOOT

    # ---------- /quiz/ ----------
    qnotes = [n for n in notes if n.get("quiz")]
    today_q = next((n for n in qnotes if n["slug"].startswith("daily-gk-quiz")), None) or (qnotes[0] if qnotes else None)
    ca_q = next((n for n in qnotes if n["cat"] == "ca"), None)
    def qblock(n, label):
        if not n: return ""
        return f'<h2>{label} — {bn_date(n["date"])}</h2><p><a href="/notes/{n["slug"]}/">{n["title"]}</a></p>' + quiz_html(n["quiz"])
    arch = "".join(note_card(n, i) for i, n in enumerate([x for x in qnotes if x is not today_q][:9]))
    h = head("আজকের জিকে কুইজ — রোজের ফ্রি MCQ, উত্তর ও ব্যাখ্যাসহ (বাংলায়) | চাকরির পাঠশালা",
             "রোজের ছোট জিকে ও কারেন্ট অ্যাফেয়ার্স কুইজ: টিপলেই সঠিক-ভুল আর ব্যাখ্যা। WBP, রেল, SSC, WBPSC পরীক্ষার অনুশীলন, পুরো ফ্রি।",
             "/quiz/", [breadcrumb([("হোম", "/"), ("আজকের কুইজ", "/quiz/")])])
    out["quiz/index.html"] = h + header("/quiz/") + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › আজকের কুইজ</div><h1>আজকের কুইজ ✅</h1>
<p>রোজ নতুন প্রশ্ন। উত্তরে টিপলেই সঠিক-ভুল আর এক লাইনের ব্যাখ্যা দেখাবে। শেষে নিজের নম্বর দেখুন, আর বন্ধুদের পাঠিয়ে চ্যালেঞ্জ দিন।</p></div></section>
<section><div class="wrap"><article class="prose rv">{qblock(today_q, "জিকে কুইজ")}{qblock(ca_q, "কারেন্ট অ্যাফেয়ার্স কুইজ") if ca_q is not today_q else ""}</article>
<div class="sec-head rv" style="margin-top:40px"><h2>আগের কুইজ</h2></div><div class="ngrid">{arch}</div></div></section>
{tg_band()}""" + FOOT

    # ---------- মাসিক কারেন্ট অ্যাফেয়ার্স ----------
    monthly = load_monthly()
    ca = [n for n in notes if n["cat"] == "ca"]
    months = sorted({n["date"][:7] for n in ca} | set(monthly), reverse=True)
    ix = []
    for m in months:
        y, mo = m.split("-")
        name = f"{MONTHS[int(mo)-1]} {bn(y)}"
        daily = [n for n in ca if n["date"].startswith(m)]
        ex = monthly.get(m)
        path = f"/current-affairs/{m}/"
        ix.append(f'<a class="ncard rv" href="{path}"><span class="ntag">মাসিক{" · এক্সক্লুসিভ" if ex else ""}</span><h3>📅 {name}-এর কারেন্ট অ্যাফেয়ার্স</h3><p>{(bn(sum(len(s["items"]) for s in ex["sections"])) + "টি বাছাই করা খবর · ") if ex else ""}{bn(len(daily))} দিনের রোজের খবর এক জায়গায়</p><span class="nmeta">পড়ুন →</span></a>')
        secs = ""
        if ex:
            for s in ex["sections"]:
                rows = "".join(f'<li><b>{it["t"]}</b> — {it["d"]}</li>' for it in s["items"])
                secs += f"<h2>{s['h']}</h2><ol class='rules'>{rows}</ol>"
            if ex.get("quiz"):
                secs += f"<h2>মাসের রিভিশন কুইজ — {bn(len(ex['quiz']))}টি প্রশ্ন</h2>" + quiz_html(ex["quiz"])
            if ex.get("sources"):
                secs += "<h2>সূত্র</h2><ul class='srcs'>" + "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{t}</a></li>' for t, u in ex["sources"]) + "</ul>"
        dl = "".join(note_card(n, i) for i, n in enumerate(daily))
        title = f"{name}-এর কারেন্ট অ্যাফেয়ার্স (বাংলায়) — মাসের সেরা খবর ও কুইজ | চাকরির পাঠশালা"
        desc = (ex or {}).get("desc") or f"{name}-এর গুরুত্বপূর্ণ খবর এক পাতায়: জাতীয়, পশ্চিমবঙ্গ, আন্তর্জাতিক, খেলা, পুরস্কার, নিয়োগ — WBP, রেল, SSC, WBPSC পরীক্ষার রিভিশনের জন্য, ফ্রি।"
        hh = head(title, desc, path, [breadcrumb([("হোম", "/"), ("কারেন্ট অ্যাফেয়ার্স", "/current-affairs/"), ("মাসিক", "/current-affairs/monthly/"), (name, path)])])
        out[f"current-affairs/{m}/index.html"] = hh + header("/current-affairs/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/current-affairs/">কারেন্ট অ্যাফেয়ার্স</a> › <a href="/current-affairs/monthly/">মাসিক</a> › {name}</div>
<h1>{name}-এর কারেন্ট অ্যাফেয়ার্স</h1><p>{(ex or {}).get("intro", "এই মাসের রোজের কারেন্ট অ্যাফেয়ার্স এক জায়গায়, পরীক্ষার আগে এক বসায় রিভিশনের জন্য।")}</p></div></section>
<section><div class="wrap"><article class="prose rv">{secs}</article>
{('<div class="sec-head rv" style="margin-top:40px"><h2>এই মাসের রোজের খবর</h2></div><div class="ngrid">' + dl + '</div>') if dl else ''}</div></section>
{tg_band()}""" + FOOT
    h = head("মাসিক কারেন্ট অ্যাফেয়ার্স বাংলায় — চাকরির পাঠশালা এক্সক্লুসিভ, প্রতি মাসে ফ্রি",
             "প্রতি মাসের সেরা খবর এক পাতায়: জাতীয়, পশ্চিমবঙ্গ, আন্তর্জাতিক, খেলা, পুরস্কার, প্রতিরক্ষা, বিজ্ঞান — সঙ্গে রিভিশন কুইজ। WBP, রেল, SSC, WBPSC-র জন্য ফ্রি।",
             "/current-affairs/monthly/", [breadcrumb([("হোম", "/"), ("কারেন্ট অ্যাফেয়ার্স", "/current-affairs/"), ("মাসিক", "/current-affairs/monthly/")])])
    out["current-affairs/monthly/index.html"] = h + header("/current-affairs/") + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/current-affairs/">কারেন্ট অ্যাফেয়ার্স</a> › মাসিক</div>
<h1>মাসিক কারেন্ট অ্যাফেয়ার্স 📅</h1><p>চাকরির পাঠশালার নিজের বাছাই: প্রতি মাসের যে খবরগুলো পরীক্ষায় আসার মতো, বিষয় ধরে সাজানো, সঙ্গে রিভিশন কুইজ। প্রতিটা খবর দুটো সূত্রে মিলিয়ে নেওয়া।</p></div></section>
<section><div class="wrap"><div class="ngrid">{"".join(ix) or "<p>শিগগিরই আসছে।</p>"}</div></div></section>
{tg_band()}""" + FOOT
    return out
