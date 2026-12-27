# চাকরির পাঠশালা — ফ্রি গেম (ম্যাপ, ইতিহাস, বিশ্ব)। build.py থেকে ডাকা হয়।
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

# রাজ্য/কেন্দ্রশাসিত অঞ্চল — বাংলা নাম, রাজধানী (দ্ব্যর্থহীন হলে), খেলায় খোঁজার যোগ্য কিনা (খুব ছোট বাদ)
REG = {
 "an": ("আন্দামান ও নিকোবর দ্বীপপুঞ্জ", "শ্রী বিজয়পুরম (পুরনো নাম পোর্ট ব্লেয়ার)", True, "ut"),
 "ap": ("অন্ধ্রপ্রদেশ", None, True, "st"),
 "ar": ("অরুণাচল প্রদেশ", "ইটানগর", True, "st"),
 "as": ("অসম", "দিসপুর", True, "st"),
 "br": ("বিহার", "পাটনা", True, "st"),
 "ch": ("চণ্ডীগড়", "চণ্ডীগড়", False, "ut"),
 "ct": ("ছত্তীসগঢ়", "রায়পুর", True, "st"),
 "dn": ("দাদরা ও নগর হাভেলি এবং দমন ও দিউ", "দমন", False, "ut"),
 "dd": ("দাদরা ও নগর হাভেলি এবং দমন ও দিউ", "দমন", False, "ut"),
 "dl": ("দিল্লি", "নয়াদিল্লি", False, "ut"),
 "ga": ("গোয়া", "পানাজি", True, "st"),
 "gj": ("গুজরাট", "গান্ধীনগর", True, "st"),
 "hr": ("হরিয়ানা", "চণ্ডীগড়", True, "st"),
 "hp": ("হিমাচল প্রদেশ", "শিমলা", True, "st"),
 "jk": ("জম্মু-কাশ্মীর ও লাদাখ (দুটি কেন্দ্রশাসিত অঞ্চল)", None, False, "ut"),
 "jh": ("ঝাড়খণ্ড", "রাঁচি", True, "st"),
 "ka": ("কর্ণাটক", "বেঙ্গালুরু", True, "st"),
 "kl": ("কেরল", "তিরুবনন্তপুরম", True, "st"),
 "ld": ("লাক্ষাদ্বীপ", "কাভারাত্তি", False, "ut"),
 "mp": ("মধ্যপ্রদেশ", "ভোপাল", True, "st"),
 "mh": ("মহারাষ্ট্র", "মুম্বই", True, "st"),
 "mn": ("মণিপুর", "ইম্ফল", True, "st"),
 "ml": ("মেঘালয়", "শিলং", True, "st"),
 "mz": ("মিজোরাম", "আইজল", True, "st"),
 "nl": ("নাগাল্যান্ড", "কোহিমা", True, "st"),
 "or": ("ওড়িশা", "ভুবনেশ্বর", True, "st"),
 "py": ("পুদুচেরি", "পুদুচেরি", False, "ut"),
 "pb": ("পাঞ্জাব", "চণ্ডীগড়", True, "st"),
 "rj": ("রাজস্থান", "জয়পুর", True, "st"),
 "sk": ("সিকিম", "গ্যাংটক", True, "st"),
 "tn": ("তামিলনাড়ু", "চেন্নাই", True, "st"),
 "tg": ("তেলেঙ্গানা", "হায়দরাবাদ", True, "st"),
 "tr": ("ত্রিপুরা", "আগরতলা", True, "st"),
 "up": ("উত্তরপ্রদেশ", "লখনউ", True, "st"),
 "ut": ("উত্তরাখণ্ড", None, True, "st"),
 "wb": ("পশ্চিমবঙ্গ", "কলকাতা", True, "st"),
}
# "সবগুলো খুঁজুন" ধাঁচের প্রশ্ন — পাঠ্যবইয়ের স্থির তথ্য
SETS = [
 {"q": "কোন কোন রাজ্যের সঙ্গে বাংলাদেশের সীমান্ত আছে?", "ids": ["wb", "as", "ml", "tr", "mz"],
  "e": "পাঁচটি রাজ্য: পশ্চিমবঙ্গ (সবচেয়ে দীর্ঘ সীমান্ত), অসম, মেঘালয়, ত্রিপুরা, মিজোরাম।"},
 {"q": "কোন কোন রাজ্যের সঙ্গে নেপালের সীমান্ত আছে?", "ids": ["ut", "up", "br", "wb", "sk"],
  "e": "পাঁচটি রাজ্য: উত্তরাখণ্ড, উত্তরপ্রদেশ, বিহার, পশ্চিমবঙ্গ, সিকিম।"},
 {"q": "কোন কোন রাজ্যের সঙ্গে ভুটানের সীমান্ত আছে?", "ids": ["sk", "wb", "as", "ar"],
  "e": "চারটি রাজ্য: সিকিম, পশ্চিমবঙ্গ, অসম, অরুণাচল প্রদেশ।"},
 {"q": "কোন কোন রাজ্যের সঙ্গে মায়ানমারের সীমান্ত আছে?", "ids": ["ar", "nl", "mn", "mz"],
  "e": "চারটি রাজ্য: অরুণাচল প্রদেশ, নাগাল্যান্ড, মণিপুর, মিজোরাম।"},
 {"q": "কর্কটক্রান্তি রেখা কোন ৮টি রাজ্যের ওপর দিয়ে গেছে?", "ids": ["gj", "rj", "mp", "ct", "jh", "wb", "tr", "mz"],
  "e": "পশ্চিম থেকে পূর্বে: গুজরাট, রাজস্থান, মধ্যপ্রদেশ, ছত্তীসগঢ়, ঝাড়খণ্ড, পশ্চিমবঙ্গ, ত্রিপুরা, মিজোরাম।"},
 {"q": "পশ্চিমবঙ্গের সঙ্গে সীমান্ত আছে এমন সব রাজ্য খুঁজুন।", "ids": ["or", "jh", "br", "sk", "as"],
  "e": "পাঁচটি রাজ্য: ওড়িশা, ঝাড়খণ্ড, বিহার, সিকিম, অসম। (দেশ: বাংলাদেশ, নেপাল, ভুটান)"},
 {"q": "উত্তর-পূর্বের 'সাত বোন' রাজ্যগুলো খুঁজুন।", "ids": ["ar", "as", "ml", "mn", "mz", "nl", "tr"],
  "e": "অরুণাচল প্রদেশ, অসম, মেঘালয়, মণিপুর, মিজোরাম, নাগাল্যান্ড, ত্রিপুরা। (সিকিম 'ভাই'।)"},
 {"q": "গঙ্গা নদী কোন পাঁচটি রাজ্যের ওপর দিয়ে গেছে?", "ids": ["ut", "up", "br", "jh", "wb"],
  "e": "উত্তরাখণ্ড, উত্তরপ্রদেশ, বিহার, ঝাড়খণ্ড, পশ্চিমবঙ্গ।"},
 {"q": "আরব সাগরের উপকূল আছে এমন পাঁচটি রাজ্য খুঁজুন।", "ids": ["gj", "mh", "ga", "ka", "kl"],
  "e": "গুজরাট, মহারাষ্ট্র, গোয়া, কর্ণাটক, কেরল।"},
 {"q": "বঙ্গোপসাগরের উপকূল আছে এমন চারটি রাজ্য খুঁজুন।", "ids": ["wb", "or", "ap", "tn"],
  "e": "পশ্চিমবঙ্গ, ওড়িশা, অন্ধ্রপ্রদেশ, তামিলনাড়ু।"},
]

# ইতিহাসের সময়রেখা — বহুল প্রতিষ্ঠিত সাল
EVENTS = [
 ("পানিপথের প্রথম যুদ্ধ (বাবর বনাম ইব্রাহিম লোদি)", 1526), ("পানিপথের দ্বিতীয় যুদ্ধ", 1556), ("হলদিঘাটির যুদ্ধ", 1576),
 ("পানিপথের তৃতীয় যুদ্ধ", 1761), ("পলাশির যুদ্ধ", 1757), ("বক্সারের যুদ্ধ", 1764), ("রেগুলেটিং অ্যাক্ট", 1773),
 ("চিরস্থায়ী বন্দোবস্ত", 1793), ("সতীদাহ প্রথা নিষিদ্ধ (বেন্টিঙ্ক)", 1829), ("মহাবিদ্রোহ / সিপাহি বিদ্রোহ", 1857),
 ("কলকাতা বিশ্ববিদ্যালয় প্রতিষ্ঠা", 1857), ("ভারতীয় জাতীয় কংগ্রেস প্রতিষ্ঠা", 1885), ("বঙ্গভঙ্গ", 1905),
 ("মুসলিম লিগ প্রতিষ্ঠা", 1906), ("বঙ্গভঙ্গ রদ ও রাজধানী দিল্লিতে সরানোর ঘোষণা", 1911), ("জালিয়ানওয়ালাবাগ হত্যাকাণ্ড", 1919),
 ("অসহযোগ আন্দোলন শুরু", 1920), ("চৌরিচৌরা ঘটনা", 1922), ("সাইমন কমিশন ভারতে আসে", 1928),
 ("লাহোর কংগ্রেসে পূর্ণ স্বরাজের প্রস্তাব", 1929), ("লবণ সত্যাগ্রহ / ডান্ডি অভিযান", 1930), ("ভারত শাসন আইন", 1935),
 ("ভারত ছাড়ো আন্দোলন", 1942), ("ক্যাবিনেট মিশন", 1946), ("ভারতের স্বাধীনতা", 1947), ("সংবিধান কার্যকর", 1950),
 ("রাজ্য পুনর্গঠন আইন", 1956), ("প্রথম পঞ্চবার্ষিকী পরিকল্পনা শুরু", 1951), ("ব্যাংক জাতীয়করণ (১৪টি ব্যাংক)", 1969),
 ("জরুরি অবস্থা ঘোষণা", 1975),
 ("ব্রাহ্ম সভা প্রতিষ্ঠা (রামমোহন রায়)", 1828), ("বিধবা বিবাহ আইন", 1856), ("ভার্নাকুলার প্রেস অ্যাক্ট", 1878),
 ("ইলবার্ট বিল", 1883), ("চম্পারণ সত্যাগ্রহ", 1917), ("পুনা চুক্তি", 1932), ("আজাদ হিন্দ সরকার গঠন (সিঙ্গাপুর)", 1943),
 ("পোখরানে প্রথম পরমাণু পরীক্ষা", 1974),
]

# বিশ্ব: দেশ, রাজধানী, মুদ্রা (দ্ব্যর্থহীনগুলোই)
WORLD = [
 ("বাংলাদেশ", "ঢাকা", "টাকা"), ("নেপাল", "কাঠমান্ডু", "নেপালি রুপি"), ("ভুটান", "থিম্পু", "এনগুলট্রাম"),
 ("মায়ানমার", "নেপিডো", "কিয়াত"), ("পাকিস্তান", "ইসলামাবাদ", "পাকিস্তানি রুপি"), ("আফগানিস্তান", "কাবুল", "আফগানি"),
 ("মালদ্বীপ", "মালে", "রুফিয়া"), ("চিন", "বেজিং", "রেনমিনবি (ইউয়ান)"), ("জাপান", "টোকিও", "ইয়েন"),
 ("দক্ষিণ কোরিয়া", "সিওল", "ওন"), ("থাইল্যান্ড", "ব্যাংকক", "বাত"), ("রাশিয়া", "মস্কো", "রুবল"),
 ("ইরান", "তেহরান", "রিয়াল"), ("সৌদি আরব", "রিয়াদ", "রিয়াল"), ("সংযুক্ত আরব আমিরশাহি", "আবু ধাবি", "দিরহাম"),
 ("তুরস্ক", "আঙ্কারা", "লিরা"), ("মিশর", "কায়রো", "মিশরীয় পাউন্ড"), ("কেনিয়া", "নাইরোবি", "শিলিং"),
 ("নাইজেরিয়া", "আবুজা", "নাইরা"), ("যুক্তরাজ্য", "লন্ডন", "পাউন্ড স্টার্লিং"), ("ফ্রান্স", "প্যারিস", "ইউরো"),
 ("জার্মানি", "বার্লিন", "ইউরো"), ("ইতালি", "রোম", "ইউরো"), ("স্পেন", "মাদ্রিদ", "ইউরো"),
 ("সুইজারল্যান্ড", "বার্ন", "সুইস ফ্রাঁ"), ("সুইডেন", "স্টকহোম", "ক্রোনা"), ("নরওয়ে", "অসলো", "ক্রোন"),
 ("আমেরিকা যুক্তরাষ্ট্র", "ওয়াশিংটন ডি.সি.", "ডলার"), ("কানাডা", "অটোয়া", "কানাডিয়ান ডলার"),
 ("মেক্সিকো", "মেক্সিকো সিটি", "পেসো"), ("ব্রাজিল", "ব্রাসিলিয়া", "রিয়াল"), ("আর্জেন্টিনা", "বুয়েনোস আইরেস", "পেসো"),
 ("অস্ট্রেলিয়া", "ক্যানবেরা", "অস্ট্রেলিয়ান ডলার"),
 ("ভিয়েতনাম", "হ্যানয়", "ডং"), ("মালয়েশিয়া", "কুয়ালালামপুর", "রিংগিত"), ("পোল্যান্ড", "ওয়ারশ", "জ্লোটি"), ("মঙ্গোলিয়া", "উলানবাটোর", "তুগরিক"),
]

GAMES = [
 ("india-map", "🗺️", "ভারতের ম্যাপ চিনুন", "নাম শুনে রাজ্য খুঁজুন, রাজধানী মেলান, সীমান্তের রাজ্য আর কর্কটক্রান্তি — ম্যাপে টিপে খেলুন।"),
 ("history-timeline", "⏳", "ইতিহাসের সময়রেখা", "৪টে ঘটনা আগে-পরে সাজান — পলাশি থেকে স্বাধীনতা, সাল মনে রাখার সেরা খেলা।"),
 ("world-quiz", "🌍", "বিশ্বের রাজধানী ও মুদ্রা", "দেশ দেখে রাজধানী বা মুদ্রা বাছুন — প্রতিবেশী দেশ থেকে ইউরোপ-আমেরিকা।"),
]
GAMES += [
 ("math-sprint", "⚡", "অঙ্কের ঝড় — ৬০ সেকেন্ড", "যোগ, বিয়োগ, গুণ, ভাগ, শতকরা — এক মিনিটে কটা পারেন? পরীক্ষার হিসাবের গতি বাড়ান।"),
 ("gk-run", "🏃", "জিকে দৌড় — ৩টে জীবন", "একটার পর একটা প্রশ্ন, তিনবার ভুল হলেই শেষ। নিজের সেরা স্কোর ভাঙুন।"),
 ("match", "🧩", "মিলিয়ে দাও", "জাতীয় উদ্যান, নৃত্য, বই, ভিটামিন — জোড়া মিলিয়ে মনে রাখুন।"),
]

GAME_CSS = """<style>
.gwrap{max-width:980px;margin:0 auto}
.gbar{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 0 14px}
.gbar button{border:2px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;font:inherit;cursor:pointer}
.gbar button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.gq{background:#fff;border-radius:18px;box-shadow:var(--shadow);padding:16px 18px;text-align:center;font-size:1.15rem;margin-bottom:12px}
.gq b{color:var(--saffron)}
.gstat{display:flex;gap:14px;justify-content:center;font-size:.95rem;color:var(--muted);margin:6px 0 0}
.gmap{background:#fff;border-radius:18px;box-shadow:var(--shadow);padding:10px}
.gmap svg{width:100%;height:auto;max-height:78vh;display:block;margin:auto}
.gmap path{fill:#dff3ef;stroke:#0b1533;stroke-width:.6;cursor:pointer;transition:fill .15s}
.gmap path:hover{fill:#bfe7df}
.gmap path.na{fill:#eee;cursor:default}
.gmap path.ok{fill:#22c55e}.gmap path.bad{fill:#ff4d6d}.gmap path.hint{fill:#ffb020}.gmap path.sel{fill:#60a5fa}
.gopts{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.gopts button{border:2px solid var(--line);background:#fff;border-radius:14px;padding:12px;font:inherit;cursor:pointer;text-align:left}
.gopts button.sel{background:#dbeafe;border-color:#3b82f6}
.gopts button.ok{background:#dcfce7;border-color:#22c55e}.gopts button.bad{background:#ffe4e6;border-color:#ff4d6d}
.gnext{display:inline-block;margin-top:12px}.gnext[hidden]{display:none}
.tl{display:flex;flex-direction:column;gap:8px}
.tl .ev{display:flex;align-items:center;gap:10px;background:#fff;border:2px solid var(--line);border-radius:14px;padding:10px 12px}
.tl .ev .n{min-width:34px;height:34px;border-radius:50%;background:var(--cream);display:flex;align-items:center;justify-content:center;font-weight:700}
.tl .ev .t{flex:1}.tl .ev .y{font-weight:700;color:var(--teal)}
.tl .ev button{border:0;background:var(--cream);border-radius:10px;padding:6px 10px;cursor:pointer;font-size:1rem}
.tl .ev.ok{border-color:#22c55e}.tl .ev.bad{border-color:#ff4d6d}
.gcredit{font-size:.8rem;color:var(--muted);text-align:center;margin-top:8px}
@media(max-width:600px){.gopts{grid-template-columns:1fr}}
</style>"""


def india_svg():
    m = json.load(open(os.path.join(HERE, "content", "maps", "india.json"), encoding="utf-8"))
    ps = "".join(f'<path id="r-{r["id"]}" d="{r["d"]}"><title>{REG[r["id"]][0]}</title></path>' for r in m["regions"])
    return f'<svg viewBox="{m["viewBox"]}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ভারতের রাজ্যভিত্তিক মানচিত্র">{ps}</svg>'


def india_js():
    data = {k: {"n": v[0], "c": v[1], "f": v[2]} for k, v in REG.items()}
    return """<script>
(function(){
var R=%s, SETS=%s, mode='find', score=0, tot=0, cur=null, picked=[], lock=false;
var svg=document.querySelector('.gmap svg'), Q=document.getElementById('gq'), S=document.getElementById('gs'), NX=document.getElementById('gnext'), OP=document.getElementById('gopts');
function P(id){return document.getElementById('r-'+id)}
function clr(){svg.querySelectorAll('path').forEach(function(p){p.classList.remove('ok','bad','hint','sel')})}
function bn(n){return String(n).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})}
function stat(){S.textContent='সঠিক '+bn(score)+' / '+bn(tot)}
function pool(cap){return Object.keys(R).filter(function(k){return R[k].f&&(!cap||R[k].c)})}
function rnd(a){return a[Math.floor(Math.random()*a.length)]}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
function next(){clr();lock=false;picked=[];OP.innerHTML='';NX.hidden=true;
 if(mode==='find'){cur=rnd(pool());Q.innerHTML='ম্যাপে টিপে দেখান: <b>'+R[cur].n+'</b>';}
 else if(mode==='cap'){cur=rnd(pool(true));P(cur).classList.add('sel');Q.innerHTML='নীল রঙের রাজ্যটির রাজধানী কোনটি?';
   var opts=[cur];while(opts.length<4){var x=rnd(pool(true));if(opts.indexOf(x)<0&&R[x].c!==R[cur].c)opts.push(x)}
   shuffle(opts).forEach(function(k){var b=document.createElement('button');b.textContent=R[k].c;b.onclick=function(){if(lock)return;lock=true;tot++;
     if(k===cur){score++;b.classList.add('ok')}else{b.classList.add('bad');[].forEach.call(OP.children,function(c){if(c.textContent===R[cur].c)c.classList.add('ok')})}
     Q.innerHTML='<b>'+R[cur].n+'</b> — রাজধানী <b>'+R[cur].c+'</b>';stat();NX.hidden=false};OP.appendChild(b)});}
 else{cur=rnd(SETS);Q.innerHTML=cur.q+'<br><small>সবগুলো রাজ্যে টিপুন, তারপর "মিলিয়ে দেখুন"।</small>';
   var b=document.createElement('button');b.textContent='✔ মিলিয়ে দেখুন';b.className='btn pri';b.onclick=check;OP.appendChild(b);}
}
function check(){if(lock)return;lock=true;tot++;var ok=cur.ids.length===picked.length&&cur.ids.every(function(i){return picked.indexOf(i)>=0});
 picked.forEach(function(i){P(i).classList.remove('sel');P(i).classList.add(cur.ids.indexOf(i)>=0?'ok':'bad')});
 cur.ids.forEach(function(i){if(picked.indexOf(i)<0)P(i).classList.add('hint')});
 if(ok)score++;Q.innerHTML=(ok?'✅ দারুণ! ':'❌ পুরোটা মেলেনি। ')+cur.e+'<br><small>সবুজ = ঠিক, লাল = ভুল, হলুদ = বাদ পড়েছিল</small>';stat();NX.hidden=false;OP.innerHTML=''}
svg.querySelectorAll('path').forEach(function(p){var id=p.id.slice(2);if(!R[id].f&&id!=='jk')p.classList.add('na');if(id==='jk')p.classList.add('na');
 p.addEventListener('click',function(){if(!R[id].f||lock)return;
  if(mode==='find'){lock=true;tot++;if(id===cur){score++;p.classList.add('ok');Q.innerHTML='✅ ঠিক! এটাই <b>'+R[cur].n+'</b>'+(R[cur].c?' — রাজধানী '+R[cur].c:'')}
    else{p.classList.add('bad');P(cur).classList.add('ok');Q.innerHTML='❌ আপনি টিপেছেন '+R[id].n+'। সঠিক: <b>'+R[cur].n+'</b> (সবুজ)'}stat();NX.hidden=false}
  else if(mode==='set'){var i=picked.indexOf(id);if(i>=0){picked.splice(i,1);p.classList.remove('sel')}else{picked.push(id);p.classList.add('sel')}}
 })});
document.querySelectorAll('.gbar button').forEach(function(b){b.onclick=function(){document.querySelectorAll('.gbar button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');mode=b.dataset.m;score=0;tot=0;stat();next()}});
NX.onclick=next;stat();next();
})();
</script>""" % (json.dumps(data, ensure_ascii=False), json.dumps(SETS, ensure_ascii=False))


def timeline_js():
    return """<script>
(function(){
var E=%s, L=document.getElementById('tl'), Q=document.getElementById('gq'), S=document.getElementById('gs'), NX=document.getElementById('gnext'), CK=document.getElementById('gcheck'), score=0, tot=0, cur=[];
function bn(n){return String(n).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
function draw(done){L.innerHTML='';cur.forEach(function(e,i){var d=document.createElement('div');d.className='ev'+(done?(e.ok?' ok':' bad'):'');
 d.innerHTML='<span class="n">'+bn(i+1)+'</span><span class="t">'+e[0]+'</span>'+(done?'<span class="y">'+bn(e[1])+'</span>':'<button aria-label="ওপরে">▲</button><button aria-label="নিচে">▼</button>');
 if(!done){var bs=d.querySelectorAll('button');bs[0].onclick=function(){if(i>0){var t=cur[i-1];cur[i-1]=cur[i];cur[i]=t;draw()}};bs[1].onclick=function(){if(i<cur.length-1){var t=cur[i+1];cur[i+1]=cur[i];cur[i]=t;draw()}}}
 L.appendChild(d)})}
function next(){var pick=[],ys={};shuffle(E.slice()).forEach(function(e){if(pick.length<4&&!ys[e[1]]){ys[e[1]]=1;pick.push(e.slice())}});cur=shuffle(pick);
 Q.innerHTML='ঘটনাগুলো <b>আগে থেকে পরে</b> সাজান (▲▼ দিয়ে), তারপর "মিলিয়ে দেখুন"।';NX.hidden=true;CK.hidden=false;draw()}
CK.onclick=function(){tot++;var s=cur.slice().sort(function(a,b){return a[1]-b[1]});var ok=true;cur.forEach(function(e,i){e.ok=(e[1]===s[i][1]);if(!e.ok)ok=false});
 if(ok)score++;cur=cur;draw(true);Q.innerHTML=(ok?'✅ একদম ঠিক!':'❌ ক্রম মেলেনি। সঠিক ক্রম: '+s.map(function(e){return e[0]+' ('+bn(e[1])+')'}).join(' → '));
 S.textContent='সঠিক '+bn(score)+' / '+bn(tot);CK.hidden=true;NX.hidden=false};
NX.onclick=next;S.textContent='সঠিক ০ / ০';next();
})();
</script>""" % json.dumps([list(e) for e in EVENTS], ensure_ascii=False)


def world_js():
    return """<script>
(function(){
var W=%s, mode='cap', score=0, tot=0, lock=false, Q=document.getElementById('gq'), S=document.getElementById('gs'), NX=document.getElementById('gnext'), OP=document.getElementById('gopts');
function bn(n){return String(n).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})}
function rnd(a){return a[Math.floor(Math.random()*a.length)]}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
function next(){lock=false;NX.hidden=true;OP.innerHTML='';var k=mode==='cap'?1:2,c=rnd(W);
 Q.innerHTML='<b>'+c[0]+'</b>-এর '+(mode==='cap'?'রাজধানী':'মুদ্রা')+' কোনটি?';
 var opts=[c[k]];while(opts.length<4){var x=rnd(W)[k];if(opts.indexOf(x)<0)opts.push(x)}
 shuffle(opts).forEach(function(o){var b=document.createElement('button');b.textContent=o;b.onclick=function(){if(lock)return;lock=true;tot++;
  if(o===c[k]){score++;b.classList.add('ok')}else{b.classList.add('bad');[].forEach.call(OP.children,function(x){if(x.textContent===c[k])x.classList.add('ok')})}
  Q.innerHTML='<b>'+c[0]+'</b> — রাজধানী '+c[1]+', মুদ্রা '+c[2];S.textContent='সঠিক '+bn(score)+' / '+bn(tot);NX.hidden=false};OP.appendChild(b)})}
document.querySelectorAll('.gbar button').forEach(function(b){b.onclick=function(){document.querySelectorAll('.gbar button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');mode=b.dataset.m;score=0;tot=0;S.textContent='সঠিক ০ / ০';next()}});
NX.onclick=next;S.textContent='সঠিক ০ / ০';next();
})();
</script>""" % json.dumps(WORLD, ensure_ascii=False)


PAIRS = [
 ("জাতীয় উদ্যান → রাজ্য", [("কাজিরাঙা", "অসম"), ("জিম করবেট", "উত্তরাখণ্ড"), ("গির", "গুজরাট"), ("পেরিয়ার", "কেরল"), ("কানহা", "মধ্যপ্রদেশ"), ("রণথম্ভোর", "রাজস্থান"), ("বান্দিপুর", "কর্ণাটক"), ("সিমলিপাল", "ওড়িশা")]),
 ("নৃত্য → রাজ্য", [("ভরতনাট্যম", "তামিলনাড়ু"), ("কথাকলি", "কেরল"), ("কুচিপুড়ি", "অন্ধ্রপ্রদেশ"), ("ওডিসি", "ওড়িশা"), ("সত্রিয়া", "অসম"), ("গরবা", "গুজরাট"), ("ভাংড়া", "পাঞ্জাব"), ("লাবণী", "মহারাষ্ট্র")]),
 ("বই → লেখক", [("গীতাঞ্জলি", "রবীন্দ্রনাথ ঠাকুর"), ("আনন্দমঠ", "বঙ্কিমচন্দ্র"), ("পথের পাঁচালী", "বিভূতিভূষণ"), ("অগ্নিবীণা", "নজরুল ইসলাম"), ("মেঘনাদবধ কাব্য", "মধুসূদন দত্ত"), ("নীল দর্পণ", "দীনবন্ধু মিত্র"), ("গণদেবতা", "তারাশঙ্কর"), ("ডিসকভারি অফ ইন্ডিয়া", "জওহরলাল নেহরু")]),
 ("ভিটামিন → অভাবের রোগ", [("ভিটামিন A", "রাতকানা"), ("ভিটামিন B1", "বেরিবেরি"), ("ভিটামিন B3", "পেলেগ্রা"), ("ভিটামিন C", "স্কার্ভি"), ("ভিটামিন D", "রিকেট"), ("ভিটামিন K", "রক্ত জমাট না বাঁধা"), ("আয়োডিন", "গলগণ্ড"), ("লোহা", "রক্তাল্পতা")]),
 ("যন্ত্র → কী মাপে", [("ব্যারোমিটার", "বায়ুর চাপ"), ("হাইগ্রোমিটার", "আর্দ্রতা"), ("সিসমোগ্রাফ", "ভূমিকম্প"), ("অ্যানিমোমিটার", "বায়ুর বেগ"), ("ল্যাক্টোমিটার", "দুধের বিশুদ্ধতা"), ("অ্যামিটার", "তড়িৎ প্রবাহ"), ("ওডোমিটার", "গাড়ির অতিক্রান্ত দূরত্ব"), ("স্ফিগমোম্যানোমিটার", "রক্তচাপ")]),
]

COMMON_JS = """function bn(n){return String(n).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})}
function ri(a,b){return a+Math.floor(Math.random()*(b-a+1))}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=ri(0,i);var t=a[i];a[i]=a[j];a[j]=t}return a}
function best(k,v){try{var b=+localStorage.getItem(k)||0;if(v>b){localStorage.setItem(k,v);b=v}return b}catch(e){return v||0}}
var Q=document.getElementById('gq'),S=document.getElementById('gs'),OP=document.getElementById('gopts'),NX=document.getElementById('gnext');
function opt(t,fn){var b=document.createElement('button');b.textContent=t;b.onclick=function(){fn(b)};OP.appendChild(b);return b}"""

def sprint_js():
    return "<script>(function(){" + COMMON_JS + """
var score=0,left=60,timer=null,on=false;
function make(){var k=ri(0,4),a,b,q,v;
 if(k===0){a=ri(17,99);b=ri(17,99);q=a+' + '+b;v=a+b}
 else if(k===1){a=ri(50,200);b=ri(11,49);q=a+' − '+b;v=a-b}
 else if(k===2){a=ri(6,25);b=ri(3,12);q=a+' × '+b;v=a*b}
 else if(k===3){b=ri(3,15);v=ri(4,25);q=(b*v)+' ÷ '+b}
 else{var p=[10,20,25,50,75][ri(0,4)];b=ri(2,30)*20;q=b+'-এর '+p+'%';v=b*p/100}
 return [bn(q),v]}
function next(){if(!on)return;var m=make();Q.innerHTML='<b style="font-size:1.8rem">'+m[0]+' = ?</b>';OP.innerHTML='';var o=[m[1]];while(o.length<4){var x=m[1]+[-10,-2,-1,1,2,10][ri(0,5)];if(x>=0&&o.indexOf(x)<0)o.push(x)}
 shuffle(o).forEach(function(x){opt(bn(x),function(){if(!on)return;if(x===m[1])score++;else left=Math.max(0,left-3);show();next()})})}
function show(){S.textContent='সময় '+bn(left)+' সে · স্কোর '+bn(score)+' · সেরা '+bn(best('cp-sprint',0))}
function start(){score=0;left=60;on=true;NX.hidden=true;show();next();timer=setInterval(function(){left--;if(left<=0){left=0;clearInterval(timer);on=false;OP.innerHTML='';var b=best('cp-sprint',score);Q.innerHTML='⏱ সময় শেষ! সঠিক <b>'+bn(score)+'</b>টা · সেরা '+bn(b);NX.textContent='আবার খেলুন';NX.hidden=false}show()},1000)}
NX.onclick=start;Q.innerHTML='৬০ সেকেন্ড। ভুল হলে ৩ সেকেন্ড কাটবে।';NX.textContent='▶ শুরু';NX.hidden=false;show();
})();</script>"""

def gkrun_js():
    bank = []
    qd = os.path.join(HERE, "content", "quizbank")
    for f in sorted(os.listdir(qd)):
        if f.endswith(".json"):
            bank += [[q["q"], q["o"], q["a"], q["e"]] for q in json.load(open(os.path.join(qd, f), encoding="utf-8"))["qs"]]
    return "<script>(function(){" + COMMON_JS + """
var B=%s,order=[],i=0,score=0,life=3,lock=false;
function show(){S.textContent='জীবন '+'❤️'.repeat(life)+' · স্কোর '+bn(score)+' · সেরা '+bn(best('cp-gkrun',score))}
function next(){if(i>=order.length){order=shuffle(B.slice());i=0}var q=order[i++];lock=false;NX.hidden=true;OP.innerHTML='';Q.textContent=q[0];
 q[1].forEach(function(t,k){opt(t,function(b){if(lock)return;lock=true;if(k===q[2]){score++;b.classList.add('ok')}else{life--;b.classList.add('bad');OP.children[q[2]].classList.add('ok')}
  var d=document.createElement('div');d.style.marginTop='8px';d.style.fontSize='.95rem';d.textContent=q[3];Q.appendChild(d);show();NX.textContent=life?'পরের প্রশ্ন →':'আবার খেলুন';NX.hidden=false})})}
NX.onclick=function(){if(!life){life=3;score=0;order=[];show()}next()};order=shuffle(B.slice());show();next();
})();</script>""" % json.dumps(bank, ensure_ascii=False).replace("</", "<\\/")

def match_js():
    return "<script>(function(){" + COMMON_JS + """
var P=%s,cat=0,sel=null,done=0,miss=0,set=[];
var bar=document.querySelector('.gbar');
P.forEach(function(c,i){var b=document.createElement('button');b.textContent=c[0];if(!i)b.className='on';b.onclick=function(){[].forEach.call(bar.children,function(x){x.classList.remove('on')});b.classList.add('on');cat=i;next()};bar.appendChild(b)});
function stat(){S.textContent='মিলেছে '+bn(done)+' / '+bn(set.length)+' · ভুল '+bn(miss)}
function next(){sel=null;done=0;miss=0;NX.hidden=true;OP.innerHTML='';set=shuffle(P[cat][1].slice()).slice(0,5);Q.innerHTML='বাঁ দিকের একটায় টিপুন, তারপর ডান দিকের জোড়ায়।';
 var R=shuffle(set.map(function(p){return p[1]}));
 set.forEach(function(p,i){var a=opt(p[0],function(b){if(b.disabled)return;if(sel)sel.classList.remove('sel');sel=b;b.classList.add('sel')});a.dataset.v=p[1];
  opt(R[i],function(b){if(!sel||b.disabled)return;if(sel.dataset.v===b.textContent){sel.classList.remove('sel');sel.classList.add('ok');b.classList.add('ok');sel.disabled=b.disabled=true;sel=null;done++;if(done===set.length){Q.innerHTML=miss?'✅ সব মিলেছে!':'🏆 একবারও ভুল না করে সব মিলিয়েছেন!';NX.hidden=false}}else{miss++;b.classList.add('bad');setTimeout(function(){b.classList.remove('bad')},600)}stat()})});
 stat()}
NX.onclick=next;next();
})();</script>""" % json.dumps(PAIRS, ensure_ascii=False)

def pages(head, header, FOOT, breadcrumb, tg_band, BASE):
    out = {}
    cards = "".join(f'<a class="ncard rv d{i%3+1}" href="/games/{s}/"><span class="ntag">ফ্রি গেম</span><h3>{ic} {t}</h3><p>{d}</p><span class="nmeta">খেলুন →</span></a>' for i, (s, ic, t, d) in enumerate(GAMES))
    h = head("ফ্রি জিকে গেম — ভারতের ম্যাপ, ইতিহাসের সময়রেখা, বিশ্বের রাজধানী | চাকরির পাঠশালা",
             "খেলতে খেলতে জিকে: ভারতের ম্যাপে রাজ্য-রাজধানী-সীমান্ত, ইতিহাসের সাল সাজানো, বিশ্বের রাজধানী ও মুদ্রা — WBP, রেল, SSC, WBPSC পরীক্ষার জন্য, পুরো ফ্রি।",
             "/games/", [breadcrumb([("হোম", "/"), ("ফ্রি গেম", "/games/")])])
    out["games/index.html"] = h + header("/games/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › ফ্রি গেম</div><h1>খেলতে খেলতে জিকে 🎮</h1>
<p>মুখস্থ নয়, খেলে মনে রাখুন। ম্যাপে টিপে রাজ্য চিনুন, ইতিহাসের সাল সাজান, দেশের রাজধানী মেলান। কোনো লগইন লাগে না, পুরো ফ্রি।</p></div></section>
<section><div class="wrap"><div class="ngrid">{cards}</div>
<article class="prose rv" style="margin-top:36px"><h2>খেলে পড়া কেন কাজে দেয়</h2>
<p>জিকের তথ্য শুধু পড়ে গেলে মনে থাকে কম; নিজে উত্তর খুঁজে বের করলে — ম্যাপে রাজ্য চিনলে, ঘটনা আগে-পরে সাজালে — সেটা অনেক বেশি দিন মনে থাকে। তাই প্রতিটা গেম পরীক্ষায় বারবার আসা অংশ নিয়ে বানানো: ভারতের রাজ্য-রাজধানী-সীমান্ত, ইতিহাসের সাল, আর বিশ্বের দেশের রাজধানী ও মুদ্রা। রোজ ১০ মিনিট খেললেই যথেষ্ট।</p>
<p>গেমের পর বিষয় ধরে অনুশীলন করুন: <a href="/quiz/">বিষয় ধরে কুইজ</a> · <a href="/quiz/mock/">১৫ মিনিটের মক টেস্ট</a> · <a href="/gk/">ছবি দিয়ে জিকে অধ্যায়</a> · <a href="/pyq/">কোন পরীক্ষায় কোন বিষয়ে কত নম্বর</a></p></article></div></section>
{tg_band()}""" + FOOT

    ALL_GAMES = [("india-map", "ভারতের ম্যাপ গেম"), ("history-timeline", "ইতিহাসের সাল সাজানো"), ("world-quiz", "বিশ্বের রাজধানী ও মুদ্রা"), ("math-sprint", "অঙ্কের ঝড়"), ("gk-run", "জিকে দৌড়"), ("match", "মিলিয়ে দাও")]
    GUIDE = {
        "india-map": """<h2>পরীক্ষায় ম্যাপ থেকে কী ধরনের প্রশ্ন আসে</h2>
<p>WBP কনস্টেবল, রেল গ্রুপ-D, SSC GD আর WBPSC-র জিকে অংশে ভারতের ভূগোল থেকে নিয়মিত প্রশ্ন আসে। বেশি আসে: কোন রাজ্যের রাজধানী কী, কোন রাজ্যগুলো বাংলাদেশ বা নেপালের সঙ্গে সীমান্ত ভাগ করে, আর কর্কটক্রান্তি রেখা কোন কোন রাজ্যের ওপর দিয়ে গেছে। ম্যাপে নিজে খুঁজে বের করলে এগুলো মুখস্থের চেয়ে অনেক বেশি দিন মনে থাকে।</p>
<h2>কীভাবে খেলবেন</h2><ol class="rules"><li><b>রাজ্য খুঁজুন</b> — নাম দেখে ম্যাপে সেই রাজ্যে টিপুন।</li><li><b>রাজধানী</b> — রাজ্যের নাম দেখে ৪টে অপশন থেকে রাজধানী বাছুন।</li><li><b>সীমান্ত ও কর্কটক্রান্তি</b> — প্রশ্নে বলা রাজ্যগুলো ম্যাপে বেছে নিন।</li></ol>
<p>আরও পড়ুন: <a href="/notes/india-latitude-longitude-tropic-of-cancer-ist/">ভারতের অক্ষাংশ, দ্রাঘিমাংশ ও কর্কটক্রান্তি — ছবিসহ নোট</a> · <a href="/quiz/india-geography/">ভারতের ভূগোল কুইজ</a> · <a href="/quiz/west-bengal-gk/">পশ্চিমবঙ্গের জিকে কুইজ</a> · <a href="/games/world-quiz/">বিশ্বের রাজধানী ও মুদ্রা গেম</a></p>""",
        "history-timeline": """<h2>সাল মনে রাখার সহজ উপায়</h2>
<p>ইতিহাসের প্রশ্নে প্রায়ই সরাসরি সাল জিজ্ঞাসা করে ("পলাশির যুদ্ধ কত সালে?"), আবার কখনো ঘটনাগুলো আগে-পরে সাজাতে বলে। আলাদা আলাদা সাল মুখস্থ না করে ঘটনাগুলোকে একটা সময়রেখায় বসালে বোঝা যায় কোনটার পরে কোনটা এসেছে আর কেন — তাতে ভুলের সম্ভাবনা কমে।</p>
<h2>কীভাবে খেলবেন</h2><ol class="rules"><li>প্রতিবার ৪টে ঘটনা আসে।</li><li>▲▼ বোতাম দিয়ে সবচেয়ে আগের ঘটনা ওপরে, সবচেয়ে পরেরটা নিচে সাজান।</li><li>"মিলিয়ে দেখুন" টিপলে প্রতিটার সাল আর সঠিক ক্রম দেখাবে।</li></ol>
<p>আরও পড়ুন: <a href="/notes/plassey-to-buxar-british-rule-bengal-flowchart/">পলাশি থেকে বক্সার — এক ফ্লোচার্টে</a> · <a href="/quiz/medieval-modern-india/">মধ্যযুগ ও আধুনিক ভারতের কুইজ</a> · <a href="/quiz/ancient-india/">প্রাচীন ভারতের কুইজ</a> · <a href="/gk/">ছবি দিয়ে জিকে</a></p>""",
        "world-quiz": """<h2>কেন দেশ-রাজধানী-মুদ্রা দরকারি</h2>
<p>স্ট্যাটিক জিকের এই অংশটা ছোট কিন্তু নিশ্চিত নম্বরের জায়গা — রেল NTPC, গ্রুপ-D, SSC আর WBPSC-র পরীক্ষায় প্রতিবেশী দেশ (নেপাল, ভুটান, বাংলাদেশ, মায়ানমার, শ্রীলঙ্কা) আর বড় দেশগুলোর রাজধানী ও মুদ্রা বারবার আসে। খবরে যে দেশের নাম বেশি আসছে, তার রাজধানী আর মুদ্রা বিশেষ করে মনে রাখুন।</p>
<h2>কীভাবে খেলবেন</h2><ol class="rules"><li>ওপরে "রাজধানী" বা "মুদ্রা" বাছুন।</li><li>প্রতিবার একটা দেশ আর ৪টে অপশন আসে — সঠিকটা টিপুন।</li><li>ভুল হলে সঠিক উত্তর সবুজ হয়ে যায়, আর দেশটার রাজধানী ও মুদ্রা দুটোই দেখায়।</li></ol>
<p>আরও পড়ুন: <a href="/quiz/sports-books-awards/">খেলা, বই ও পুরস্কার কুইজ</a> · <a href="/quiz/computer-basics/">কম্পিউটার ও বিবিধ কুইজ</a> · <a href="/current-affairs/">রোজের কারেন্ট অ্যাফেয়ার্স</a> · <a href="/games/india-map/">ভারতের ম্যাপ গেম</a></p>""",
    }

    def game_page(slug, title, desc, h1, lead, body, js):
        hh = head(title, desc, f"/games/{slug}/", [breadcrumb([("হোম", "/"), ("ফ্রি গেম", "/games/"), (h1, f"/games/{slug}/")])])
        return hh + header("/games/") + GAME_CSS + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/games/">ফ্রি গেম</a> › {h1}</div><h1>{h1}</h1><p>{lead}</p></div></section>
<section style="padding-top:10px"><div class="wrap gwrap">{body}</div></section>
<section style="padding-top:0"><div class="wrap"><article class="prose rv">{GUIDE.get(slug, "")}<h2>আরও ফ্রি গেম</h2><p>{" · ".join(f'<a href="/games/{s2}/">{n2}</a>' for s2, n2 in ALL_GAMES if s2 != slug)}</p></article></div></section>
{tg_band()}{js}""" + FOOT

    out["games/india-map/index.html"] = game_page("india-map",
        "ভারতের ম্যাপ গেম — রাজ্য, রাজধানী, সীমান্ত, কর্কটক্রান্তি চিনুন | চাকরির পাঠশালা",
        "ম্যাপে টিপে ভারতের রাজ্য খুঁজুন, রাজধানী মেলান, বাংলাদেশ-নেপাল-ভুটান-মায়ানমার সীমান্তের রাজ্য আর কর্কটক্রান্তির ৮ রাজ্য — বাংলায় ফ্রি জিকে গেম।",
        "ভারতের ম্যাপ চিনুন", "চারটে খেলা এক জায়গায়। পরীক্ষায় বারবার আসে: কোন রাজ্য কোথায়, রাজধানী, কোন দেশের সঙ্গে সীমান্ত, কর্কটক্রান্তি কোথা দিয়ে গেছে।",
        """<div class="gbar"><button class="on" data-m="find">📍 রাজ্য খুঁজুন</button><button data-m="cap">🏛️ রাজধানী</button><button data-m="set">🧭 সীমান্ত ও কর্কটক্রান্তি</button></div>
<div class="gq" id="gq" aria-live="polite"></div><div class="gstat"><span id="gs"></span></div>
<div class="gopts" id="gopts"></div><div style="text-align:center"><button class="btn pri gnext" id="gnext" hidden>পরের প্রশ্ন →</button></div>
<div class="gmap" style="margin-top:12px">""" + india_svg() + """</div>
<p class="gcredit">ধূসর অঞ্চলগুলো খেলায় নেই (খুব ছোট কেন্দ্রশাসিত অঞ্চল, আর জম্মু-কাশ্মীর ও লাদাখ, যা এই ম্যাপে একসঙ্গে আঁকা)। ম্যাপের রেখা: mapsvg.com (CC BY 4.0), সাজানো চাকরির পাঠশালার। কেন্দ্রশাসিত অঞ্চলের নাম ও রাজধানী ২০২৬ অনুযায়ী।</p>""",
        india_js())

    out["games/history-timeline/index.html"] = game_page("history-timeline",
        "ইতিহাসের সময়রেখা গেম — পলাশি থেকে স্বাধীনতা, ঘটনা আগে-পরে সাজান | চাকরির পাঠশালা",
        "ভারতের ইতিহাসের গুরুত্বপূর্ণ ঘটনা আগে-পরে সাজিয়ে সাল মনে রাখুন — পানিপথ, পলাশি, বঙ্গভঙ্গ, ভারত ছাড়ো। WBP, রেল, WBPSC পরীক্ষার জন্য ফ্রি গেম।",
        "ইতিহাসের সময়রেখা", "প্রতিবার ৪টে ঘটনা আসবে। ▲▼ দিয়ে আগের ঘটনা ওপরে আর পরেরটা নিচে সাজান। মিলিয়ে দেখলে সাল দেখাবে, তাতেই মনে থাকবে।",
        """<div class="gq" id="gq" aria-live="polite"></div><div class="gstat"><span id="gs"></span></div>
<div class="tl" id="tl" style="margin-top:12px"></div>
<div style="text-align:center"><button class="btn pri gnext" id="gcheck">✔ মিলিয়ে দেখুন</button> <button class="btn pri gnext" id="gnext" hidden>পরের সেট →</button></div>""",
        timeline_js())

    out["games/world-quiz/index.html"] = game_page("world-quiz",
        "বিশ্বের দেশ, রাজধানী ও মুদ্রা কুইজ গেম (বাংলায়) | চাকরির পাঠশালা",
        "দেশ দেখে রাজধানী বা মুদ্রা বাছুন — প্রতিবেশী দেশ, এশিয়া, ইউরোপ, আমেরিকা। রেল, SSC, WBP, WBPSC-র স্ট্যাটিক জিকে খেলতে খেলতে, পুরো ফ্রি।",
        "বিশ্বের রাজধানী ও মুদ্রা", "পরীক্ষায় স্ট্যাটিক জিকের সহজ নম্বর। প্রতিবার একটা দেশ, ৪টে অপশন। ভুল হলে সঠিকটা দেখাবে।",
        """<div class="gbar"><button class="on" data-m="cap">🏛️ রাজধানী</button><button data-m="cur">💰 মুদ্রা</button></div>
<div class="gq" id="gq" aria-live="polite"></div><div class="gstat"><span id="gs"></span></div>
<div class="gopts" id="gopts"></div><div style="text-align:center"><button class="btn pri gnext" id="gnext" hidden>পরের প্রশ্ন →</button></div>""",
        world_js())
    for slug, ic, name, d, body, js, guide in [
        ("math-sprint", "⚡", "অঙ্কের ঝড়", "৬০ সেকেন্ডে যত পারেন হিসাব করুন।", "", sprint_js(),
         "<h2>হিসাবের গতি কেন দরকার</h2><p>Clerkship, রেল বা SSC-র অঙ্কে পদ্ধতি জানা থাকলেও সময় যায় গুণ-ভাগে। রোজ তিনবার খেলুন আর সেরা স্কোর বাড়ান।</p><p><a href='/practice/simplification/'>সরলীকরণ টেস্ট</a> · <a href='/practice/percentage/'>শতকরা টেস্ট</a></p>"),
        ("gk-run", "🏃", "জিকে দৌড়", "তিনটে জীবন — কত দূর যেতে পারেন?", "", gkrun_js(),
         "<h2>কীভাবে খেলবেন</h2><p>প্রশ্নগুলো ইতিহাস, ভূগোল, সংবিধান, বিজ্ঞান, পশ্চিমবঙ্গ, কম্পিউটার ও খেলা থেকে। উত্তর দিলেই এক লাইনের ব্যাখ্যা দেখা যায়।</p><p><a href='/practice/'>অধ্যায়ভিত্তিক টেস্ট</a> · <a href='/quiz/'>বিষয় ধরে কুইজ</a></p>"),
        ("match", "🧩", "মিলিয়ে দাও", "পাঁচটা জোড়া মেলান।", '<div class="gbar"></div>', match_js(),
         "<h2>জোড়া মিলিয়ে মনে রাখা</h2><p>উদ্যান-রাজ্য, নৃত্য-রাজ্য, বই-লেখক, ভিটামিন-রোগ, যন্ত্র-কাজ — পরীক্ষায় এগুলো জোড়া হিসেবেই আসে।</p><p><a href='/practice/gk-general-science/'>বিজ্ঞান টেস্ট</a> · <a href='/map/'>ম্যাপে পড়া</a></p>")]:
        GUIDE[slug] = guide + "<h2>পরীক্ষার প্রস্তুতিতে কীভাবে কাজে লাগাবেন</h2><p>পড়ার ফাঁকে পাঁচ মিনিট খেলুন। যে প্রশ্ন বা হিসাবে আটকাবেন, সেটা খাতায় লিখে রাখুন এবং সেই অধ্যায়ের টেস্ট দিন। খেলা পুরো পড়ার বদলি নয়, তবে ঝালিয়ে নেওয়ার সহজ উপায়। কোনো অ্যাপ নামাতে বা অ্যাকাউন্ট খুলতে হয় না, আর সেরা স্কোর আপনার নিজের ফোনেই থাকে।</p><p><a href='/mock/'>পুরো পেপারের ফ্রি মক টেস্ট</a> · <a href='/games/'>আরও গেম</a></p>"
        out[f"games/{slug}/index.html"] = game_page(slug, f"{name} — ফ্রি অনলাইন গেম (বাংলায়) | চাকরির পাঠশালা",
            f"{name}: {d} WBPSC, WBP, রেল ও SSC-র চাকরির পরীক্ষার প্রস্তুতি খেলতে খেলতে — মোবাইল বা কম্পিউটারে, লগইন ছাড়া, পুরো ফ্রি।", f"{ic} {name}", d,
            body + """<div class="gq" id="gq" aria-live="polite"></div><div class="gstat"><span id="gs"></span></div>
<div class="gopts" id="gopts" %s></div><div style="text-align:center"><button class="btn pri gnext" id="gnext" hidden>আবার →</button></div>""" % ('style="grid-template-columns:1fr 1fr"' if slug == "match" else ""), js)
    return out
