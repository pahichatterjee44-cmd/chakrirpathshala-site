#!/usr/bin/env python3
"""দ্বিতীয় দফার অধ্যায় টেস্ট (২৪ ডিসে ২০২৬): অঙ্ক, রিজনিং, ইংরেজি, তালিকা-ভিত্তিক জিকে।
make_practice.py চালানোর পরে চালাও (index.json-এ যোগ করে)।"""
import json, os, random, math
from fractions import Fraction
import make_practice as m
from make_practice import bn, num, mcq, tmcq, ROOT, save, make

R = m.R; R.seed(2612242); ri = R.randint; ch = R.choice

def partnership():
    a, b = R.sample([2, 3, 4, 5, 6, 7, 8, 9], 2); u = ch([1000, 2000, 3000, 5000]); share = ch(range(100, 1001, 100)); tot = (a + b) * share
    if R.random() < .5:
        return mcq(f"ক ও খ যথাক্রমে {bn(a*u)} ও {bn(b*u)} টাকা দিয়ে ব্যবসা শুরু করল। বছর শেষে লাভ {bn(tot)} টাকা হলে ক কত পাবে?", a * share, f"মূলধনের অনুপাত {bn(a)}:{bn(b)}; ক = {bn(tot)}×{bn(a)}/{bn(a+b)} = <b>{bn(a*share)} টাকা</b>।", [b * share, tot // 2], " টাকা")
    t1, t2 = 12, ch([3, 4, 6, 8, 9]); x, y = a * u * t1, b * u * t2; g = math.gcd(x, y); p, q = x // g, y // g; tot = (p + q) * share
    return mcq(f"ক {bn(a*u)} টাকা ১২ মাস ও খ {bn(b*u)} টাকা {bn(t2)} মাস খাটাল। মোট লাভ {bn(tot)} টাকা হলে খ-এর ভাগ কত?", q * share, f"মূলধন×সময়ের অনুপাত {bn(p)}:{bn(q)}; খ = <b>{bn(q*share)} টাকা</b>।", [p * share, tot // 2], " টাকা")

def mixture():
    a, b = R.sample([1, 2, 3, 4, 5, 7], 2); u = ch(range(4, 21)); tot = (a + b) * u
    if R.random() < .5:
        return mcq(f"{bn(tot)} লিটার মিশ্রণে দুধ ও জলের অনুপাত {bn(a)} : {bn(b)}। জলের পরিমাণ কত?", b * u, f"জল = {bn(tot)}×{bn(b)}/{bn(a+b)} = <b>{bn(b*u)} লিটার</b>।", [a * u, u], " লিটার")
    add = (a - b) * u if a > b else (b - a) * u
    big, small = max(a, b) * u, min(a, b) * u
    return mcq(f"একটি মিশ্রণে দুধ {bn(big)} লিটার ও জল {bn(small)} লিটার। আর কত লিটার জল মেশালে দুধ ও জল সমান হবে?", big - small, f"জল হতে হবে {bn(big)} লিটার; মেশাতে হবে {bn(big)}−{bn(small)} = <b>{bn(big-small)}</b>।", [small, big], " লিটার")

def fraction():
    k = ch("ab")
    if k == "a":
        n1, n2 = ch([(2, 3), (3, 4), (4, 5), (3, 5), (5, 6), (7, 8)]); base = n2 * ri(4, 40); v = base * n1 // n2
        return mcq(f"{bn(base)}-এর {bn(n1)}/{bn(n2)} অংশ কত?", v, f"{bn(base)} × {bn(n1)}/{bn(n2)} = <b>{bn(v)}</b>।", [base - v, v + n2])
    d1, d2 = R.sample([2, 4, 5, 10, 20, 25], 2); v = Fraction(1, d1) + Fraction(1, d2)
    fm = lambda f: f"{bn(f.numerator)}/{bn(f.denominator)}"
    wrong = [fm(Fraction(2, d1 + d2)), fm(Fraction(1, d1 * d2)), fm(v + Fraction(1, 20)), fm(v + Fraction(1, 10))]
    return tmcq(f"১/{bn(d1)} + ১/{bn(d2)} = ?", fm(v), wrong, f"ল.সা.গু নিয়ে যোগ করলে <b>{fm(v)}</b>।")

def squares():
    k = ch("abc")
    if k == "a":
        x = ri(12, 45); return mcq(f"{bn(x)}-এর বর্গ কত?", x * x, f"{bn(x)} × {bn(x)} = <b>{bn(x*x)}</b>।", [x * x + 10, x * x - 10, (x + 1) ** 2])
    if k == "b":
        x = ri(12, 60); return mcq(f"√{bn(x*x)} = ?", x, f"{bn(x)}² = {bn(x*x)}, তাই <b>{bn(x)}</b>।", [x + 2, x - 2, x + 10])
    x = ri(4, 20); return mcq(f"{bn(x**3)}-এর ঘনমূল কত?", x, f"{bn(x)}³ = {bn(x**3)}, তাই <b>{bn(x)}</b>।", [x + 1, x - 1, x + 2])

def unitary():
    n = ch(range(3, 16)); price = ch(range(5, 91, 5)); m2 = ch([x for x in range(4, 31) if x != n])
    item = ch(["খাতা", "পেন", "বই", "আম", "ডিম", "টিকিট"])
    return mcq(f"{bn(n)}টা {item}-এর দাম {bn(n*price)} টাকা হলে {bn(m2)}টার দাম কত?", m2 * price, f"১টার দাম {bn(price)} টাকা; {bn(m2)}টার দাম <b>{bn(m2*price)} টাকা</b>।", [n * price + m2, (m2 - 1) * price, (m2 + 1) * price], " টাকা")

def probability():
    fm = lambda f: f"{bn(f.numerator)}/{bn(f.denominator)}"
    a, b, c = ri(2, 8), ri(2, 8), ri(1, 6); t = a + b + c
    col, n = ch([("লাল", a), ("নীল", b), ("সবুজ", c)]); v = Fraction(n, t)
    wrong = [fm(1 - v), fm(Fraction(n, t + 1)), fm(Fraction(n + 1, t + 2)), fm(Fraction(1, t)), fm(Fraction(n, t + 3))]
    return tmcq(f"একটি থলিতে {bn(a)}টা লাল, {bn(b)}টা নীল ও {bn(c)}টা সবুজ বল আছে। না দেখে একটা তুললে {col} হওয়ার সম্ভাবনা কত?", fm(v), wrong, (f"সম্ভাবনা = {bn(n)}/{bn(t)} = <b>{fm(v)}</b>।" if v.denominator != t else f"অনুকূল {bn(n)}, মোট {bn(t)}; সম্ভাবনা <b>{fm(v)}</b>।"))

def indices():
    b = ch([2, 3, 5]); x, y = ri(2, 6), ri(2, 5); sup = lambda e: f"<sup>{bn(e)}</sup>"
    k = ch("abc")
    if k == "a":
        return tmcq(f"{bn(b)}{sup(x)} × {bn(b)}{sup(y)} = ?", f"{bn(b)}{sup(x+y)}", [f"{bn(b)}{sup(x*y)}", f"{bn(b*b)}{sup(x+y)}", f"{bn(b)}{sup(x+y+1)}", f"{bn(b)}{sup(x+y-1)}"], f"একই নিধান গুণ হলে ঘাত যোগ হয়: <b>{bn(b)}{sup(x+y)}</b>।")
    if k == "b":
        x += y
        return mcq(f"{bn(b)}{sup(x)} ÷ {bn(b)}{sup(y)} = ?", b ** (x - y), f"ভাগে ঘাত বিয়োগ: {bn(b)}{sup(x-y)} = <b>{bn(b**(x-y))}</b>।", [b ** (x - y) * b, b ** (x - y) + b, (x - y) * b])
    return mcq(f"{bn(b)}<sup>ক</sup> = {bn(b**x)} হলে ক = কত?", x, f"{bn(b)}{sup(x)} = {bn(b**x)}, তাই ক = <b>{bn(x)}</b>।", [x + 1, x - 1, x + 2])

def blood():
    cases = [("বাবার বোন", "পিসি", ["মাসি", "কাকিমা", "জেঠিমা"]), ("মায়ের বোন", "মাসি", ["পিসি", "মামিমা", "কাকিমা"]), ("বাবার ছোট ভাই", "কাকা", ["মামা", "মেসো", "পিসেমশাই"]),
             ("মায়ের ভাই", "মামা", ["কাকা", "মেসো", "পিসেমশাই"]), ("বাবার মা", "ঠাকুমা", ["দিদিমা", "পিসি", "জেঠিমা"]), ("মায়ের বাবা", "দাদু (মায়ের দিকের)", ["ঠাকুরদা", "মামা", "মেসো"]),
             ("বোনের ছেলে", "ভাগ্নে", ["ভাইপো", "নাতি", "ভাই"]), ("ভাইয়ের ছেলে", "ভাইপো", ["ভাগ্নে", "নাতি", "জামাই"]), ("ছেলের ছেলে", "নাতি", ["ভাইপো", "ভাগ্নে", "জামাই"]),
             ("মেয়ের স্বামী", "জামাই", ["ভাগ্নে", "দেওর", "শ্যালক"]), ("স্ত্রীর ভাই", "শ্যালক", ["দেওর", "ভাসুর", "জামাই"]), ("স্বামীর ছোট ভাই", "দেওর", ["ভাসুর", "শ্যালক", "জামাই"]),
             ("স্বামীর বড় ভাই", "ভাসুর", ["দেওর", "শ্যালক", "ভাইপো"]), ("বাবার বোনের স্বামী", "পিসেমশাই", ["মেসো", "মামা", "কাকা"]), ("মায়ের বোনের স্বামী", "মেসো", ["পিসেমশাই", "মামা", "কাকা"])]
    return cases

def blood_all():
    out = []
    for rel, ans, wrong in R.sample(blood(), 15):
        n = ch(["রাহুল", "পিয়া", "সৌরভ", "নন্দিতা", "অনিক", "মিতা", "তপন", "রিনা"])
        if rel.startswith("স্ত্রীর"): n = ch(["রাহুল", "সৌরভ", "অনিক", "তপন"])
        if rel.startswith("স্বামীর"): n = ch(["পিয়া", "নন্দিতা", "মিতা", "রিনা"])
        out.append(tmcq(f"{n}-এর {rel} সম্পর্কে {n}-এর কে হন?", ans, wrong, f"{rel} মানে <b>{ans}</b>।"))
    return out

def letters():
    k = ri(2, 5); s = ri(0, 25 - 5 * k)
    seq = [chr(65 + s + i * k) for i in range(6)]
    wrong = [chr((ord(seq[5]) - 65 + d) % 26 + 65) for d in (1, -1, 2)]
    return tmcq(f"পরের অক্ষর কী? {', '.join(seq[:5])}, ?", seq[5], wrong, f"প্রতিবার {bn(k)} ঘর এগোচ্ছে: <b>{seq[5]}</b>।")

def odd():
    groups = {"ফল": ["আম", "কলা", "পেয়ারা", "লিচু", "আপেল"], "পাখি": ["দোয়েল", "শালিক", "ময়না", "টিয়া", "কাক"], "গ্রহ": ["বুধ", "শুক্র", "মঙ্গল", "বৃহস্পতি", "শনি"],
              "নদী": ["গঙ্গা", "তিস্তা", "দামোদর", "গোদাবরী", "নর্মদা"], "ধাতু": ["লোহা", "তামা", "সোনা", "রুপো", "দস্তা"], "যানবাহন": ["বাস", "ট্রাম", "ট্রেন", "নৌকা", "বিমান"], "বাদ্যযন্ত্র": ["সেতার", "তবলা", "বাঁশি", "বেহালা", "সরোদ"]}
    g, h = R.sample(list(groups), 2); three = R.sample(groups[g], 3); x = ch(groups[h])
    return tmcq(f"কোনটি বাকি তিনটির থেকে আলাদা? ({', '.join(R.sample(three + [x], 4))})", x, three, f"বাকি তিনটি {g}; <b>{x}</b> {h}।")

def analogy():
    k = ch("abc")
    if k == "a":
        a, b = R.sample(range(3, 21), 2)
        return mcq(f"{bn(a)} : {bn(a*a)} :: {bn(b)} : ?", b * b, f"দ্বিতীয়টা প্রথমটার বর্গ: <b>{bn(b*b)}</b>।", [b * 2, b * b + b, b ** 3])
    if k == "b":
        a, b = R.sample(range(2, 11), 2)
        return mcq(f"{bn(a)} : {bn(a**3)} :: {bn(b)} : ?", b ** 3, f"দ্বিতীয়টা ঘন: <b>{bn(b**3)}</b>।", [b * b, b * 3, b ** 3 + b])
    pairs = [("ডাক্তার", "হাসপাতাল"), ("শিক্ষক", "বিদ্যালয়"), ("বিচারক", "আদালত"), ("কৃষক", "জমি"), ("নাবিক", "জাহাজ"), ("রাঁধুনি", "রান্নাঘর"), ("শ্রমিক", "কারখানা"), ("পাইলট", "ককপিট"), ("গ্রন্থাগারিক", "গ্রন্থাগার"), ("বিজ্ঞানী", "গবেষণাগার")]
    (a, b), (c, d) = R.sample(pairs, 2)
    return tmcq(f"{a} : {b} :: {c} : ?", d, R.sample([y for _, y in pairs if y not in (b, d)], 3), f"কর্মী ও কর্মস্থল: {c}-এর জায়গা <b>{d}</b>।")

def symbols():
    a, b, c, d = ri(4, 20), ri(2, 9), ri(2, 12), ri(2, 6)
    # + মানে ×, × মানে +
    v = a * b + c * d
    return mcq(f"যদি '+' মানে গুণ এবং '×' মানে যোগ হয়, তবে {bn(a)} + {bn(b)} × {bn(c)} + {bn(d)} = ?", v, f"চিহ্ন বদলে: {bn(a)}×{bn(b)} + {bn(c)}×{bn(d)} = <b>{bn(v)}</b>।", [a + b * c + d, (a + b) * (c + d), v + a])

def inequality():
    names = R.sample(["A", "B", "C", "D", "P", "Q", "R", "S"], 4); order = R.sample(names, 4)  # বড় → ছোট
    facts = [f"{order[i]}, {order[i+1]}-এর চেয়ে লম্বা" for i in range(3)]; R.shuffle(facts)
    pos, word = ch([(0, "সবচেয়ে লম্বা"), (3, "সবচেয়ে খাটো"), (1, "দ্বিতীয় লম্বা"), (2, "তৃতীয় লম্বা")])
    return tmcq(f"{'; '.join(facts)}। চার জনের মধ্যে কে {word}?", order[pos], [x for x in order if x != order[pos]], f"বড় থেকে ছোট: {' > '.join(order)}; তাই <b>{order[pos]}</b>।")

SETS = [
 ("partnership", "অঙ্ক", "অংশীদারি", partnership, ["লাভ ভাগ হয় মূলধন × সময়ের অনুপাতে", "সময় সমান হলে শুধু মূলধনের অনুপাত"]),
 ("mixture", "অঙ্ক", "মিশ্রণ", mixture, ["অনুপাতের অংশ যোগ করে ১ ভাগের মান বের করুন", "শুধু জল মেশালে দুধের পরিমাণ বদলায় না"]),
 ("fraction", "অঙ্ক", "ভগ্নাংশ", fraction, ["যোগ-বিয়োগে আগে ল.সা.গু", "'এর' মানে গুণ"]),
 ("square-cube-root", "অঙ্ক", "বর্গ, ঘন ও মূল", squares, ["১-৩০ বর্গ ও ১-২০ ঘন মুখস্থ রাখুন", "শেষ অঙ্ক দেখে অপশন বাদ দিন"]),
 ("unitary-method", "অঙ্ক", "ঐকিক নিয়ম", unitary, ["আগে ১টার মান বের করুন", "তারপর যত চাই তত দিয়ে গুণ"]),
 ("probability", "অঙ্ক", "সম্ভাবনা", probability, ["সম্ভাবনা = অনুকূল ঘটনা / মোট ঘটনা", "মান সবসময় ০ থেকে ১-এর মধ্যে"]),
 ("indices", "অঙ্ক", "সূচক", indices, ["গুণে ঘাত যোগ, ভাগে ঘাত বিয়োগ", "যেকোনো অশূন্য সংখ্যার ঘাত ০ হলে মান ১"]),
 ("blood-relation", "রিজনিং", "রক্তের সম্পর্ক", blood, ["ছবি বা বংশতালিকা এঁকে নিন", "বাবার দিক আর মায়ের দিক আলাদা রাখুন"]),
 ("letter-series", "রিজনিং", "অক্ষরের ধারা", letters, ["অক্ষরের ক্রমসংখ্যা লিখে অন্তর দেখুন", "E=৫, J=১০, O=১৫, T=২০"]),
 ("odd-one-out", "রিজনিং", "বেমানান বাছাই", odd, ["তিনটের মিল আগে খুঁজুন"]),
 ("analogy", "রিজনিং", "সাদৃশ্য (Analogy)", analogy, ["প্রথম জোড়ার সম্পর্কটা এক বাক্যে বলুন, তারপর দ্বিতীয়টায় বসান"]),
 ("symbol-operation", "রিজনিং", "চিহ্ন বদলের অঙ্ক", symbols, ["আগে সব চিহ্ন বদলে নতুন লাইন লিখুন", "তারপর BODMAS"]),
 ("order-ranking", "রিজনিং", "ছোট-বড় সাজানো", inequality, ["প্রতিটা তথ্য > চিহ্ন দিয়ে লিখে জোড়া লাগান"]),
]
TIP = lambda xs: "".join(f"<li>{x}</li>" for x in xs)

def main():
    mf = os.path.join(ROOT, "content", "practice", "index.json")
    meta = json.load(open(mf, encoding="utf-8"))
    mine = [s[0] for s in SETS]
    lists = json.load(open(os.path.join(ROOT, "content", "charts", "lists.json"), encoding="utf-8"))
    eng = json.load(open(os.path.join(ROOT, "content", "practice", "english2.json"), encoding="utf-8"))
    mine += ["gk-" + l["slug"] for l in lists] + [e["slug"] for e in eng]
    meta = [x for x in meta if x["slug"] not in mine]
    for slug, sec, name, fn, tips in SETS:
        pool, seen, tries = (blood_all() if fn is blood else []), set(), 0
        while fn is not blood and len(pool) < 40 and tries < 4000:
            q = fn(); tries += 1
            if q["q"] in seen or len(set(q["o"])) != 4: continue
            seen.add(q["q"]); pool.append(q)
        parts = 2 if len(pool) >= 30 else 1
        size = len(pool) // parts
        assert size >= 12, (slug, len(pool))
        sets = []
        for p in range(1, parts + 1):
            sl = f"{slug}-{p}"; qs = pool[(p - 1) * size: p * size]; sets.append(sl)
            save(sl, f"{name} সেট {bn(p)}", sec, qs, "Clerkship · WBP · রেল · SSC")
        meta.append({"slug": slug, "sec": sec, "name": name, "sets": sets, "n": size * parts, "note": TIP(tips)})
    for l in lists:
        K = [k for k, _ in l["p"]]; V = [v for _, v in l["p"]]
        fwd = [tmcq(l["q"].format(k=k), v, R.sample([x for x in dict.fromkeys(V) if x != v], 3), f"{k} → <b>{v}</b>।") for k, v in l["p"]]
        R.shuffle(fwd); slug = "gk-" + l["slug"]; sets = [slug]
        save(slug, l["name"], "সাধারণ জ্ঞান", fwd, "WBPSC · WBP · রেল · SSC")
        meta.append({"slug": slug, "sec": "সাধারণ জ্ঞান", "name": l["name"], "sets": sets, "n": len(fwd),
                     "note": f'<li><a href="/chart/{l["slug"]}/">পুরো তালিকাটা আগে পড়ে নিন</a></li><li>ভুল হলে ব্যাখ্যাটা খাতায় লিখুন</li>'})
    for e in eng:
        qs = [tmcq(q, a, [b, c, d], ex) for q, a, b, c, d, ex in e["qs"]]
        R.shuffle(qs); save(e["slug"], e["name"], "English", qs, "WBPSC Clerkship · SSC")
        meta.append({"slug": e["slug"], "sec": "ইংরেজি", "name": e["name"], "sets": [e["slug"]], "n": len(qs), "note": e["note"]})
    json.dump(meta, open(mf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(meta), "topics", sum(x["n"] for x in meta), "questions")

if __name__ == "__main__":
    main()
