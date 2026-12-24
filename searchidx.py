# searchidx.py: সাইটের ভিতরে খোঁজার সূচি (/data/search.json) আর /search/ পাতা — ২৪ ডিসে ২০২৬।
# build.py সাইটম্যাপ লেখার পরে build() ডাকে; সাইটম্যাপের প্রতিটা পাতার h1, বিবরণ আর মূল লেখার শুরুটা সূচিতে যায়। JS: src/assets/search.js।
import json, os, re, html
KIND = [("/notes/", "পড়া"), ("/practice/", "অধ্যায় টেস্ট"), ("/mock/", "মক টেস্ট"), ("/tools/", "টুল"), ("/chart/", "তালিকা"), ("/map/", "ম্যাপ"), ("/games/", "গেম"),
        ("/current-affairs/", "কারেন্ট অ্যাফেয়ার্স"), ("/pyq", "আগের প্রশ্ন"), ("/quiz/", "কুইজ"), ("/jobs/", "চাকরির খবর"), ("/typing/", "টাইপিং"), ("/store/", "দোকান")]
LONG = ("/notes/", "/chart/", "/map/", "/tools/", "/clerkship", "/exam-calendar/", "/rrb-", "/ssc-gd/")
def text(s):
    s = re.sub(r"<(script|style|svg|nav|form|button|select|textarea)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()
def build(dist, urls):
    out = []
    for u in urls:
        f = os.path.join(dist, u.strip("/"), "index.html")
        if not os.path.exists(f): continue
        s = open(f, encoding="utf-8").read()
        if 'content="noindex' in s: continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S); d = re.search(r'<meta name="description" content="([^"]*)"', s)
        main = re.search(r'<main id="main">(.*?)</main>', s, re.S)
        body = text(main.group(1) if main else "")
        t = text(m.group(1)) if m else ""
        if not t: continue
        if body.startswith(t): body = body[len(t):]
        body = re.sub(r"চাকরির পাঠশালা|Telegram-এ যোগ দিন|WhatsApp-এ ফ্রি নোট", " ", body)
        cap = 1600 if u.startswith(LONG) and not re.search(r"-20\d\d-\d\d-\d\d", u) else 350
        k = next((n for p, n in KIND if u.startswith(p)), "পাতা")
        out.append({"u": u, "t": t, "d": html.unescape(d.group(1)) if d else "", "b": body[:cap], "k": k})
    return out
def page(head, header, FOOT, breadcrumb, tg_band, V):
    h = head("সাইটে খুঁজুন — নোট, টেস্ট, তালিকা, টুল | চাকরির পাঠশালা", "চাকরির পাঠশালার সব পড়া, অধ্যায় টেস্ট, মক টেস্ট, তালিকা, ম্যাপ আর টুলের মধ্যে খুঁজুন। যেমন: জাতীয় উদ্যান, সমাস, রেলের সূত্র, বয়স ক্যালকুলেটর।",
             "/search/", [breadcrumb([("হোম", "/"), ("খুঁজুন", "/search/")])])
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex,follow">')
    assert "noindex" in h
    chips = "".join(f'<a href="/search/?q={q}">{q}</a>' for q in ["জাতীয় উদ্যান", "সমাস", "রেলের সূত্র", "জেলা", "বয়স", "Clerkship", "ভিটামিন", "সংবিধান", "Tense", "মক টেস্ট", "কারেন্ট অ্যাফেয়ার্স", "বাগধারা"])
    return h + header("/search/") + f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="/">হোম</a> › খুঁজুন</div><h1>🔍 সাইটে খুঁজুন</h1><p>নোট, অধ্যায় টেস্ট, মক টেস্ট, তালিকা, ম্যাপ, টুল: সব এক জায়গা থেকে।</p></div></section>
<section><div class="wrap"><form class="sform" action="/search/" method="get" role="search"><input type="search" name="q" id="sq" placeholder="যেমন: জাতীয় উদ্যান, সমাস, রেলের সূত্র" aria-label="কী খুঁজছেন" autocomplete="off"><button class="btn pri" type="submit">খুঁজুন</button></form>
<div class="schips">{chips}</div><div id="sres" aria-live="polite"></div>
<noscript><p>খোঁজার জন্য জাভাস্ক্রিপ্ট চালু রাখুন। না হলে <a href="/notes/">সব পড়া</a>, <a href="/practice/">অধ্যায় টেস্ট</a> বা <a href="/tools/">টুলের তালিকা</a> দেখুন।</p></noscript>
<script src="/assets/search.js?v={V}" defer></script></div></section>""" + tg_band() + FOOT
