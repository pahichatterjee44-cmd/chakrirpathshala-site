# চাকরির পাঠশালা — জিকে হাব, আজকের কুইজ, মাসিক কারেন্ট অ্যাফেয়ার্স। build.py থেকে ডাকা হয়।
import glob, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
MOCK_CSS = """<style>
.mock{max-width:820px;margin:0 auto}
.mbar{position:sticky;top:70px;z-index:5;display:flex;gap:12px;align-items:center;justify-content:space-between;background:#fff;border-radius:16px;box-shadow:var(--shadow);padding:10px 14px;margin-bottom:14px;font-weight:700}
#mtime{font-size:1.3rem;color:#ef4444}
.mq{background:#fff;border-radius:16px;box-shadow:var(--shadow);padding:14px 16px;margin:12px 0}
.mq p{margin:0 0 8px}.mq label{display:block;padding:8px 10px;border:1px solid #e6e8f0;border-radius:12px;margin:6px 0;cursor:pointer}
.mq label.sel{border-color:#3b82f6;background:#eef6ff}.mq label.ok{border-color:#10b981;background:#ecfdf5}.mq label.bad{border-color:#ef4444;background:#fef2f2}
.mq .ex{font-size:.92rem;color:#2b3350;margin-top:6px}.mtag{font-size:.75rem;color:var(--muted)}
#mres{background:linear-gradient(135deg,#fff7ed,#eef6ff);border-radius:18px;padding:18px;margin:14px 0;box-shadow:var(--shadow)}
#mres h2{margin:0 0 6px}
</style>"""
MOCK_JS = r"""(function(){var bn=function(n){return String(n).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})};
var N=25,T=15*60,t,left,cur=[],done=false;var box=document.getElementById('mqs'),res=document.getElementById('mres');
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=a[i];a[i]=a[j];a[j]=x}return a}
function start(){done=false;res.hidden=true;cur=shuffle(MOCK.slice()).slice(0,N);box.innerHTML=cur.map(function(q,i){return '<div class="mq" data-i="'+i+'"><p><b>'+bn(i+1)+'.</b> '+q.q+' <span class="mtag">('+q.s+')</span></p>'+q.o.map(function(o,j){return '<label><input type="radio" name="q'+i+'" value="'+j+'" hidden> '+'কখগঘ'[j]+') '+o+'</label>'}).join('')+'<div class="ex" hidden></div></div>'}).join('');
box.querySelectorAll('input').forEach(function(r){r.addEventListener('change',function(){if(done)return;var m=r.closest('.mq');m.querySelectorAll('label').forEach(function(l){l.classList.remove('sel')});r.parentNode.classList.add('sel');prog()})});
left=T;clearInterval(t);tick();t=setInterval(tick,1000);prog();window.scrollTo({top:box.offsetTop-120,behavior:'smooth'})}
function prog(){var a=box.querySelectorAll('input:checked').length;document.getElementById('mprog').textContent=bn(a)+'/'+bn(N)+' উত্তর'}
function tick(){var m=Math.floor(left/60),s=left%60;document.getElementById('mtime').textContent=bn((m<10?'0':'')+m)+':'+bn((s<10?'0':'')+s);if(left<=0){finish();return}left--}
function finish(){if(done)return;done=true;clearInterval(t);var r=0,w=0,sub={};
cur.forEach(function(q,i){var m=box.querySelector('.mq[data-i="'+i+'"]'),c=m.querySelector('input:checked'),L=m.querySelectorAll('label');sub[q.s]=sub[q.s]||[0,0];sub[q.s][1]++;
L[q.a].classList.add('ok');if(c){var v=+c.value;if(v===q.a){r++;sub[q.s][0]++}else{w++;L[v].classList.add('bad')}}var e=m.querySelector('.ex');e.hidden=false;e.innerHTML='✔ সঠিক: <b>'+'কখগঘ'[q.a]+') '+q.o[q.a]+'</b> — '+q.e});
var sc=r-w/4;var rows=Object.keys(sub).map(function(k){return '<li>'+k+': '+bn(sub[k][0])+'/'+bn(sub[k][1])+'</li>'}).join('');
res.innerHTML='<h2>আপনার নম্বর: '+bn(sc.toFixed(2).replace(/\.00$/,''))+' / '+bn(N)+'</h2><p>সঠিক '+bn(r)+' · ভুল '+bn(w)+' · বাদ '+bn(N-r-w)+' (ভুলে ¼ কাটা হয়েছে)</p><ul>'+rows+'</ul><p>নিচে প্রতিটা প্রশ্নের সঠিক উত্তর আর ব্যাখ্যা দেখুন। দুর্বল বিষয়ের <a href="/quiz/">কুইজ</a> আর <a href="/gk/">জিকে অধ্যায়</a> পড়ে আবার দিন।</p><div class="ctabox mockcta"><div><span class="kicker">নম্বর বাড়াতে চান?</span><h3>আসল প্রশ্নে অভ্যাস করুন — বিষয়ভিত্তিক সেট ₹১৯ থেকে</h3><p>WBP/KP কনস্টেবল, Clerkship, রেল — নোট + শত শত MCQ, উত্তর ও ব্যাখ্যাসহ। আগে ফ্রি স্যাম্পল দেখে নিন।</p></div><div class="btns"><a class="btn pri" href="/store/">📘 সেটগুলো দেখুন</a><a class="btn" href="/free/">🎁 ফ্রি PDF</a></div></div>';
res.hidden=false;window.scrollTo({top:res.offsetTop-100,behavior:'smooth'})}
document.getElementById('msubmit').addEventListener('click',finish);document.getElementById('mnew').addEventListener('click',start);start()})();"""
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

    # ---------- /quiz/ : কুইজ ব্যাংক + আজকের কুইজ + মক টেস্ট ----------
    bank = []
    for f in sorted(glob.glob(os.path.join(HERE, "content", "quizbank", "*.json"))):
        bank.append(json.load(open(f, encoding="utf-8")))
    total_q = sum(len(b["qs"]) for b in bank)
    qnotes = [n for n in notes if n.get("quiz")]
    today_q = next((n for n in qnotes if n["slug"].startswith("daily-gk-quiz")), None) or (qnotes[0] if qnotes else None)
    ca_q = next((n for n in qnotes if n["cat"] == "ca"), None)
    def qblock(n, label):
        if not n: return ""
        return f'<h2>{label} — {bn_date(n["date"])}</h2><p><a href="/notes/{n["slug"]}/">{n["title"]}</a></p>' + quiz_html(n["quiz"])
    tiles = "".join(f'<a class="ncard rv d{i%3+1}" href="/quiz/{b["slug"]}/"><span class="ntag">{b["subject"]} · {bn(len(b["qs"]))}টি প্রশ্ন</span><h3>{b["title"].split(" — ")[0]}</h3><p>{b["desc"]}</p><span class="nmeta">শুরু করুন →</span></a>' for i, b in enumerate(bank))
    daily_arch = "".join(note_card(n, i) for i, n in enumerate([x for x in qnotes if x is not today_q][:12]))
    h = head(f"ফ্রি জিকে কুইজ বাংলায় — {bn(total_q)}+ প্রশ্ন, বিষয় ধরে, মক টেস্ট আর রোজের কুইজ | চাকরির পাঠশালা",
             "ইতিহাস, ভূগোল, পশ্চিমবঙ্গ, সংবিধান, বিজ্ঞান, খেলা, কম্পিউটার — বিষয় ধরে MCQ, ১৫ মিনিটের মক টেস্ট (নেগেটিভ মার্কিং), রোজের কুইজ। WBP, রেল, SSC, WBPSC-র জন্য ফ্রি।",
             "/quiz/", [breadcrumb([("হোম", "/"), ("কুইজ", "/quiz/")])])
    out["quiz/index.html"] = h + header("/quiz/") + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › কুইজ</div><h1>ফ্রি কুইজ ✅ {bn(total_q)}+ প্রশ্ন</h1>
<p>বিষয় বেছে অনুশীলন করুন, নয়তো আসল পরীক্ষার মতো ঘড়ি ধরে মক টেস্ট দিন। উত্তরে টিপলেই সঠিক-ভুল আর ব্যাখ্যা। রোজ নতুন কুইজ যোগ হয়।</p>
<div class="btns" style="margin-top:14px"><a class="btn pri" href="/quiz/mock/">🎯 ১৫ মিনিটের মক টেস্ট দিন</a><a class="btn" href="#today">আজকের কুইজ</a></div></div></section>
<section><div class="wrap"><div class="sec-head rv"><h2>বিষয় ধরে কুইজ</h2></div><div class="ngrid">{tiles}</div></div></section>
<section id="today"><div class="wrap"><article class="prose rv">{qblock(today_q, "আজকের জিকে কুইজ")}{qblock(ca_q, "কারেন্ট অ্যাফেয়ার্স কুইজ") if ca_q is not today_q else ""}</article>
<div class="sec-head rv" style="margin-top:40px"><h2>আগের দিনের কুইজ</h2></div><div class="ngrid">{daily_arch}</div></div></section>
{tg_band()}""" + FOOT
    for i, b in enumerate(bank):
        others = "".join(f'<a href="/quiz/{x["slug"]}/">{x["title"].split(" — ")[0]}</a> · ' for x in bank if x is not b)
        hh = head(f"{b['title']} — উত্তর ও ব্যাখ্যাসহ ফ্রি MCQ | চাকরির পাঠশালা", b["desc"] + " প্রতিটা প্রশ্নের উত্তর আর ব্যাখ্যা, বাংলায়, ফ্রি।",
                  f"/quiz/{b['slug']}/", [breadcrumb([("হোম", "/"), ("কুইজ", "/quiz/"), (b["title"].split(" — ")[0], f"/quiz/{b['slug']}/")])])
        out[f"quiz/{b['slug']}/index.html"] = hh + header("/quiz/") + f"""
<section class="phero"><div class="blob b{i%2+1}"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/quiz/">কুইজ</a> › {b['title'].split(" — ")[0]}</div><h1>{b['title']}</h1><p>{b['desc']}</p></div></section>
<section><div class="wrap"><article class="prose rv">{quiz_html(b['qs'])}
<h2>আরও কুইজ</h2><p>{others}<a href="/quiz/mock/">🎯 মক টেস্ট</a></p></article></div></section>
{tg_band()}""" + FOOT
    allq = [dict(q["q"] and q, s=b["subject"]) for b in bank for q in b["qs"]]
    data = json.dumps(allq, ensure_ascii=False).replace("</", "<\\/")
    hh = head("১৫ মিনিটের জিকে মক টেস্ট — ২৫টি প্রশ্ন, নেগেটিভ মার্কিং, সঙ্গে সঙ্গে নম্বর | চাকরির পাঠশালা",
              "প্রতিবার নতুন ২৫টি প্রশ্ন (ইতিহাস, ভূগোল, সংবিধান, বিজ্ঞান, পশ্চিমবঙ্গ), ১৫ মিনিটের ঘড়ি, ভুলে ¼ কাটা — WBP ও রেলের পরীক্ষার মতো। শেষে উত্তর আর ব্যাখ্যা। ফ্রি।",
              "/quiz/mock/", [breadcrumb([("হোম", "/"), ("কুইজ", "/quiz/"), ("মক টেস্ট", "/quiz/mock/")])])
    out["quiz/mock/index.html"] = hh + header("/quiz/") + MOCK_CSS + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/quiz/">কুইজ</a> › মক টেস্ট</div><h1>🎯 ১৫ মিনিটের মক টেস্ট</h1>
<p>{bn(total_q)}টি প্রশ্নের ভাণ্ডার থেকে প্রতিবার আলাদা ২৫টি। সঠিকে +১, ভুলে −¼, না দিলে ০ — ঠিক WBP-র মতো। শেষে নম্বর, বিষয়ভিত্তিক ফল আর প্রতিটা উত্তরের ব্যাখ্যা।</p></div></section>
<section><div class="wrap"><div class="mock" id="mock">
<div class="mbar"><span id="mtime">১৫:০০</span><span id="mprog">০/২৫ উত্তর</span><button class="btn pri" id="msubmit" type="button">জমা দিন</button></div>
<div id="mqs"></div><div id="mres" hidden></div>
<p style="text-align:center"><button class="btn" id="mnew" type="button">🔄 নতুন ২৫টি প্রশ্নে আবার</button></p></div></div></section>
<section style="padding-top:0"><div class="wrap"><article class="prose rv"><h2>মক টেস্টের নিয়ম</h2>
<ol class="rules"><li>প্রতিবার {bn(total_q)}টি প্রশ্নের ভাণ্ডার থেকে এলোমেলো ২৫টি প্রশ্ন আসে — তাই বারবার দিলেও একই সেট পাবেন না।</li>
<li>সময় ১৫ মিনিট; ঘড়ি শেষ হলে নিজে থেকে জমা হয়ে যায়।</li><li>সঠিক উত্তরে +১, ভুলে −¼, ছেড়ে দিলে ০।</li>
<li>জমা দেওয়ার পর মোট নম্বর, বিষয় ধরে কোথায় কত পেলেন, আর প্রতিটা প্রশ্নের সঠিক উত্তর ও ব্যাখ্যা দেখায়।</li></ol>
<h2>কীভাবে কাজে লাগাবেন</h2><p>নেগেটিভ মার্কিং থাকলে আন্দাজে উত্তর দেওয়ার আগে ভাবুন — দুটো অপশন বাদ দিতে পারলে তবেই ঝুঁকি নিন। ফল দেখে যে বিষয়ে কম পেলেন, সেই বিষয়ের কুইজ আগে করুন: <a href="/quiz/ancient-india/">প্রাচীন ভারত</a> · <a href="/quiz/medieval-modern-india/">মধ্যযুগ ও আধুনিক ভারত</a> · <a href="/quiz/india-geography/">ভারতের ভূগোল</a> · <a href="/quiz/polity/">সংবিধান</a> · <a href="/quiz/general-science/">বিজ্ঞান</a> · <a href="/quiz/west-bengal-gk/">পশ্চিমবঙ্গ</a>। কোন পরীক্ষায় জিকে থেকে কত নম্বর আসে, দেখুন <a href="/pyq/">পরীক্ষা বিশ্লেষণে</a>।</p></article></div></section>
<script>var MOCK={data};</script><script>{MOCK_JS}</script>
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
        # রোজের সব খবর এক পাতায় (তারিখ ধরে) — মাসের পুরো সংকলন
        inline = ""
        for n in sorted(daily, key=lambda x: x["date"]):
            parts = "".join(f"<h3>{x['h']}</h3>{x['html']}" for x in n.get("sections", []) if "এক নজরে" not in x["h"])
            inline += f'<h2 id="d{n["date"][8:]}">📅 {bn_date(n["date"])}</h2>{parts}<p><a href="/notes/{n["slug"]}/">এই দিনের কুইজসহ পুরো পাতা →</a></p>'
        if inline:
            secs += f'<h2>{name}-এর রোজের সব খবর — তারিখ ধরে</h2><p>নিচে এই মাসের প্রতিদিনের কারেন্ট অ্যাফেয়ার্স একসঙ্গে, যাতে এক বসায় পুরো মাস রিভিশন হয়। নতুন দিনের খবর রোজ এখানে যোগ হয়।</p>' + inline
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
<section><div class="wrap"><div class="ngrid">{"".join(ix) or "<p>শিগগিরই আসছে।</p>"}</div>
<article class="prose rv" style="margin-top:36px"><h2>মাসিক সংকলন কীভাবে বানানো হয়</h2>
<p>প্রতিদিন <a href="/current-affairs/">রোজের কারেন্ট অ্যাফেয়ার্সে</a> ১০টা খবর যায়। মাস শেষ হলে তার থেকে পরীক্ষায় আসার মতো খবরগুলো বেছে বিষয় ধরে সাজানো হয় — জাতীয়, পশ্চিমবঙ্গ, আন্তর্জাতিক, অর্থনীতি, প্রতিরক্ষা, বিজ্ঞান, খেলা, পুরস্কার আর গুরুত্বপূর্ণ দিবস — সঙ্গে রিভিশনের জন্য কুইজ। প্রতিটা খবর অন্তত দুটো সূত্রে (সরকারি সূত্র আগে) মিলিয়ে নেওয়া।</p>
<h2>কোন পরীক্ষায় কাজে লাগে</h2><p>WBP ও KP কনস্টেবল, রেল NTPC ও গ্রুপ-D, SSC GD আর WBPSC ক্লার্কশিপ — এসব পরীক্ষার জিকে অংশে সাম্প্রতিক খবর থেকে প্রশ্ন আসে। তাই পরীক্ষার আগে মাস ধরে পরপর পড়ে নিন, তারপর <a href="/quiz/mock/">মক টেস্ট</a> দিয়ে যাচাই করুন। কোন পরীক্ষায় কোন বিষয় থেকে কত প্রশ্ন আসে, দেখুন <a href="/pyq/">পরীক্ষা বিশ্লেষণে</a>।</p></article></div></section>
{tg_band()}""" + FOOT
    return out
