# চাকরির পাঠশালা — ম্যাপ স্টাডি (ফ্রি)। content/mapstudy/pages.json থেকে (জেনারেটর: /home/claude/maps). build.py থেকে ডাকা হয়।
import json, os
import mapseo
HERE = os.path.dirname(os.path.abspath(__file__))
GROUPS = [("india", "🇮🇳 ভারত", "রাজ্য, নদী, পর্বত, উদ্যান, বাঁধ, খনিজ, বন্দর, সীমান্ত, UNESCO"),
          ("wb", "🟢 পশ্চিমবঙ্গ", "জেলা, নদনদী, অরণ্য, শিল্প-খনি, প্রাকৃতিক বিভাগ"),
          ("world", "🌍 পৃথিবী", "মহাদেশ, নদী, পর্বত, মরুভূমি, প্রণালী-খাল, সীমারেখা, হ্রদ")]
PDF_URL = None  # পেইড PDF তৈরি হলে Topmate লিংক বসবে

CSS = """<style>
.mgrp{margin:34px 0 10px;font-size:clamp(22px,3vw,30px)}
.mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.mcard{display:block;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 18px 14px;box-shadow:var(--shadow);text-decoration:none;color:var(--ink);transition:.2s}
.mcard:hover{transform:translateY(-3px);box-shadow:var(--shadow2)}
.mcard .ic{font-size:30px}.mcard h3{margin:6px 0 4px;font-size:19px}.mcard p{margin:0;color:var(--muted);font-size:14.5px;line-height:1.5}
.mcard .mm{display:inline-block;margin-top:10px;font-size:13px;font-weight:700;color:#0b63ce}
.mapbox{background:#fff;border:1px solid var(--line);border-radius:20px;box-shadow:var(--shadow);padding:10px;overflow:hidden}
.mapbar{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.mapbar button{border:0;border-radius:999px;padding:8px 14px;font:inherit;font-size:14.5px;font-weight:700;cursor:pointer;background:#eef2ff;color:#1e3a8a}
.mapbar button.on{background:#1e3a8a;color:#fff}
.mapscroll{overflow:auto;-webkit-overflow-scrolling:touch;border-radius:14px}
.mapscroll svg{display:block;width:100%;height:auto;min-width:320px;transition:width .2s}
.mapscroll.zoom svg{width:200%}
.mapbox.hide .lbls{opacity:0;transition:opacity .2s}
.mapbox.hide .lbls.peek{opacity:1}
.mnote{font-size:14px;color:var(--muted);margin:8px 4px 0}
.ftable{width:100%;border-collapse:collapse;font-size:15.5px;background:#fff;border-radius:14px;overflow:hidden}
.ftable th{background:#1e3a8a;color:#fff;text-align:left;padding:9px 10px;font-weight:700;position:sticky;top:0}
.ftable td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.ftable tr:nth-child(even) td{background:#f7f9ff}
.tscroll{overflow:auto;max-height:620px;border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}
.epts{background:linear-gradient(135deg,#fff7e6,#fff);border:1px solid #ffd9a0;border-radius:18px;padding:16px 20px 8px}
.epts li{margin:0 0 8px}
.mnav{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:26px 0 0}
.mnav a{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px;text-decoration:none;font-weight:700;color:#1e3a8a}
.pdfband{margin:30px 0 0;background:linear-gradient(135deg,#1e3a8a,#7209b7);color:#fff;border-radius:20px;padding:22px 24px}
.pdfband a{color:#fff;font-weight:800}
.mfilter{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 0}
.mfilter a{background:rgba(255,255,255,.14);color:#fff;border-radius:999px;padding:7px 14px;text-decoration:none;font-weight:700}
</style>"""

JS = """<script>
(function(){var b=document.querySelector('.mapbox');if(!b)return;var s=b.querySelector('.mapscroll');
document.querySelectorAll('[data-act]').forEach(function(x){x.addEventListener('click',function(){var a=x.dataset.act;
if(a==='hide'){b.classList.toggle('hide');x.classList.toggle('on');x.textContent=b.classList.contains('hide')?'👁️ লেবেল দেখান':'🙈 লেবেল লুকিয়ে অনুশীলন';}
if(a==='zoom'){s.classList.toggle('zoom');x.classList.toggle('on');x.textContent=s.classList.contains('zoom')?'🔍 ছোট করুন':'🔍 বড় করে দেখুন';}
if(a==='full'){var el=b;(el.requestFullscreen||el.webkitRequestFullscreen||function(){}).call(el);}
});});
var l=b.querySelector('.lbls');if(l){b.addEventListener('pointerdown',function(e){if(b.classList.contains('hide')&&e.target.closest('svg'))l.classList.add('peek');});
document.addEventListener('pointerup',function(){l.classList.remove('peek');});}
})();
</script>"""

def load():
    p = os.path.join(HERE, "content", "mapstudy", "pages.json")
    if not os.path.exists(p): return []
    return json.load(open(p, encoding="utf-8"))

def pages(head, header, FOOT, breadcrumb, tg_band, bn, quiz_html, BASE, cta=None):
    P = load()
    if not P: return {}
    out = {}
    gname = {g: n for g, n, d in GROUPS}
    pdf = (f'<div class="pdfband"><h3 style="margin:0 0 6px">📘 মানচিত্রে বিগত বছরের প্রশ্ন ও উত্তর — PDF</h3><p style="margin:0">WBCS, WBPSC, রেল, SSC, WBP-র ম্যাপভিত্তিক আসল প্রশ্ন, প্রতিটা উত্তর ম্যাপ এঁকে বোঝানো। <a href="{PDF_URL}" target="_blank" rel="noopener">PDF দেখুন →</a></p></div>'
           if PDF_URL else "")
    # হাব
    secs = ""
    for g, nm, d in GROUPS:
        ps = sorted([p for p in P if p["group"] == g], key=lambda p: p["order"])
        cards = "".join(f'<a class="mcard rv d{i%3+1}" href="/map/{p["slug"]}/"><span class="ic">{p["icon"]}</span><h3>{p["title"]}</h3><p>{p["sub"]}</p><span class="mm">ম্যাপ + {bn(len(p["rows"]))}টি তথ্য + {bn(len(p["quiz"]))}টি MCQ →</span></a>' for i, p in enumerate(ps))
        secs += f'<h2 class="mgrp" id="{g}">{nm}</h2><p style="color:var(--muted);margin:0 0 14px">{d}</p><div class="mgrid">{cards}</div>'
    nq = sum(len(p["quiz"]) for p in P)
    h = head("ম্যাপ স্টাডি — ভারত, পশ্চিমবঙ্গ ও পৃথিবীর রঙিন মানচিত্রে ভূগোল (ফ্রি) | চাকরির পাঠশালা",
             f"ভারত, পশ্চিমবঙ্গ ও পৃথিবীর নদী, পর্বত, জেলা, জাতীয় উদ্যান, বাঁধ, প্রণালী রঙিন মানচিত্রে। {bn(len(P))}টি ম্যাপ, {bn(nq)}টি MCQ — WBPSC, WBP, রেল, SSC-র জন্য ফ্রি।",
             "/map/", [breadcrumb([("হোম", "/"), ("ম্যাপ স্টাডি", "/map/")]),
              {"@context": "https://schema.org", "@type": "ItemList", "name": "ম্যাপ স্টাডি", "itemListElement": [
                  {"@type": "ListItem", "position": i, "name": mapseo.SEO.get(p["slug"], ("", p["title"]))[1], "url": f"{BASE}/map/{p['slug']}/"} for i, p in enumerate(P, 1)]}])
    out["map/index.html"] = h + header("/map/") + CSS + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › ম্যাপ স্টাডি</div><h1>ম্যাপ স্টাডি 🗺️ — মানচিত্রে ভূগোল</h1>
<p>পরীক্ষায় ভূগোলের যত প্রশ্ন আসে — কোন নদী কোথা থেকে, কোন উদ্যান কোন রাজ্যে, কোন প্রণালী কোন দুটো দেশের মাঝে — সব রঙিন মানচিত্রে। প্রতিটা ম্যাপের সঙ্গে তথ্যের সারণি, ‘পরীক্ষায় প্রায়ই আসে’ পয়েন্ট আর উত্তরসহ MCQ। লেবেল লুকিয়ে নিজেকে যাচাইও করতে পারবেন। পুরো ফ্রি।</p>
<div class="mfilter"><a href="#india">🇮🇳 ভারত</a><a href="#wb">🟢 পশ্চিমবঙ্গ</a><a href="#world">🌍 পৃথিবী</a></div></div></section>
<section><div class="wrap">{secs}{pdf}
<article class="prose rv" style="margin-top:36px"><h2>ম্যাপে পড়লে কেন বেশি মনে থাকে</h2>
<p>‘নর্মদা পশ্চিমে বয়’ মুখস্থ করার চেয়ে একবার ম্যাপে দেখে নিলে বোঝা যায় কেন — বিন্ধ্য আর সাতপুরার মাঝের উপত্যকা দিয়ে আরব সাগরে যাচ্ছে। জায়গাটা চোখে দেখলে প্রশ্ন ঘুরিয়ে এলেও উত্তর মেলানো সহজ হয়। প্রতিটা পাতায় ‘🙈 লেবেল লুকিয়ে অনুশীলন’ টিপুন — নাম মুছে যাবে, নিজে মনে করুন, তারপর ম্যাপে আঙুল চেপে ধরে মিলিয়ে নিন।</p>
<p>আরও: <a href="/games/india-map/">ভারতের ম্যাপ গেম</a> · <a href="/quiz/india-geography/">ভারতের ভূগোল কুইজ</a> · <a href="/quiz/west-bengal-gk/">পশ্চিমবঙ্গের জিকে কুইজ</a> · <a href="/pyq/">পরীক্ষা বিশ্লেষণ</a></p></article></div></section>
{tg_band()}""" + FOOT
    # প্রতিটি পাতা
    h1of = {f"/map/{p['slug']}/": mapseo.SEO.get(p["slug"], ("", p["title"]))[1] for p in P}
    h1of.update(mapseo.EXTRA_NAME)
    for g, gn, _ in GROUPS:
        ps = sorted([p for p in P if p["group"] == g], key=lambda p: p["order"])
        for i, p in enumerate(ps):
            url = f"/map/{p['slug']}/"
            th = "".join(f"<th>{c}</th>" for c in p["cols"])
            tb = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in p["rows"])
            pts = "".join(f"<li>{x}</li>" for x in p["points"])
            qs = [dict(q=q, o=o, a=a, e=e or "") for q, o, a, e in p["quiz"]]
            prv = f'<a href="/map/{ps[i-1]["slug"]}/">← {ps[i-1]["title"]}</a>' if i > 0 else '<span></span>'
            nxt = f'<a href="/map/{ps[i+1]["slug"]}/">{ps[i+1]["title"]} →</a>' if i + 1 < len(ps) else '<a href="/map/">সব ম্যাপ →</a>'
            note = f'<p class="mnote">ℹ️ {p["note"]}</p>' if p.get("note") else ""
            title = f"{p['title']} — রঙিন ম্যাপ, তথ্য ও MCQ ({gn.split(' ',1)[1]}) | চাকরির পাঠশালা"
            desc = f"{p['sub']}। ম্যাপের সঙ্গে {len(p['rows'])}টি তথ্য, পরীক্ষায় আসা পয়েন্ট ও {len(p['quiz'])}টি উত্তরসহ MCQ — WBCS, WBPSC, রেল, SSC, WBP-র জন্য ফ্রি।"
            h1 = p["title"]
            if p["slug"] in mapseo.SEO:
                title, h1, lead = mapseo.SEO[p["slug"]]
                desc = f"{lead}। {bn(len(p['rows']))}টি তথ্যের সারণি আর উত্তরসহ {bn(len(qs))}টি MCQ, ফ্রি।"
            fq = mapseo.FAQ.get(p["slug"])
            ld = [breadcrumb([("হোম", "/"), ("ম্যাপ স্টাডি", "/map/"), (h1, url)]),
                  {"@context": "https://schema.org", "@type": "LearningResource", "name": h1, "description": desc, "url": BASE + url, "inLanguage": "bn",
                   "learningResourceType": "মানচিত্র ও MCQ", "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": "চাকরির পাঠশালা", "url": BASE + "/"}}]
            faq = ""
            if fq:
                ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq["qa"]]})
                faq = '<article class="prose" style="margin-top:30px"><h2>প্রশ্ন ও উত্তর</h2>' + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in fq["qa"]) + '<p><small>সূত্র: ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener nofollow">{t}</a>' for t, u in fq["src"]) + '</small></p></article>'
            rl = [(u, h1of[u]) for u in mapseo.REL.get(p["slug"], []) if u in h1of] + mapseo.BASE_Q[g]
            relbox = '<article class="prose" style="margin-top:26px"><h2>এর সঙ্গে পড়ুন</h2><p>' + " · ".join(f'<a href="{u}">{t}</a>' for u, t in rl) + "</p></article>"
            h = head(title, desc, url, ld)
            out[f"map/{p['slug']}/index.html"] = h + header("/map/") + CSS + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/map/">ম্যাপ স্টাডি</a> › <a href="/map/#{g}">{gn.split(' ',1)[1]}</a> › {h1}</div><h1>{p['icon']} {h1}</h1><p>{p['sub']}</p></div></section>
<section style="padding-top:10px"><div class="wrap">
<div class="mapbox"><div class="mapbar"><button type="button" data-act="hide">🙈 লেবেল লুকিয়ে অনুশীলন</button><button type="button" data-act="zoom">🔍 বড় করে দেখুন</button><button type="button" data-act="full">⛶ পুরো স্ক্রিন</button></div>
<div class="mapscroll">{p['svg']}</div>{note}</div>
<h2 style="margin-top:30px">⭐ পরীক্ষায় প্রায়ই আসে</h2><div class="epts rv"><ul>{pts}</ul></div>
<h2 style="margin-top:30px">📋 তথ্যের সারণি</h2><div class="tscroll"><table class="ftable"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>
<h2 style="margin-top:30px">✍️ নিজেকে যাচাই করুন — {bn(len(qs))}টি MCQ</h2>{quiz_html(qs)}
{faq}{relbox}{cta(g) if cta else ""}
{pdf}<div class="mnav">{prv}{nxt}</div></div></section>
{tg_band()}{JS}""" + FOOT
    return out
