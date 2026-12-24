#!/usr/bin/env python3
"""অধ্যায়ভিত্তিক ফ্রি প্র্যাকটিস টেস্টের প্রশ্ন বানায় (অঙ্ক + রিজনিং) — উত্তর হিসাব করে, তাই ভুলের সুযোগ নেই।
চালাও: python3 tools/make_practice.py  → mockdata/practice/<slug>.json (বীজ স্থির, প্রতিবার একই ফল)।
GK সেট content/quizbank থেকে, ইংরেজি সেট content/practice/english.json থেকে।"""
import json, os, random, math, datetime, glob
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "mockdata", "practice")
BN = "০১২৩৪৫৬৭৮৯"
def bn(x): return "".join(BN[int(c)] if c.isdigit() else c for c in str(x))

def num(v):
    f = Fraction(v).limit_denominator(1000)
    if f.denominator == 1: return bn(f.numerator)
    assert (f * 100).denominator == 1, v
    return bn(f"{float(f):.2f}".rstrip("0").rstrip("."))

R = random.Random(20261224)
ri = R.randint; ch = R.choice

def mcq(q, ans, ex, wrong=(), unit="", pre="", fmt=num):
    """সংখ্যার উত্তর: ভুল অপশন আগে সাধারণ ভুল থেকে, না হলে কাছাকাছি সংখ্যা।"""
    ans = Fraction(ans).limit_denominator(1000)
    opts = [ans]
    for w in wrong:
        w = Fraction(w).limit_denominator(1000)
        if w > 0 and w not in opts and (w * 100).denominator == 1 and len(opts) < 4: opts.append(w)
    step = 1 if ans.denominator != 1 or ans < 15 else max(1, int(ans) // 20)
    k = 1
    while len(opts) < 4:
        for w in (ans + k * step, ans - k * step):
            if w > 0 and w not in opts and len(opts) < 4: opts.append(w)
        k += 1
    R.shuffle(opts)
    return {"q": q, "o": [pre + fmt(o) + unit for o in opts], "a": opts.index(ans), "ex": ex}

def tmcq(q, ans, wrong, ex):
    opts = [ans] + [w for w in dict.fromkeys(wrong) if w != ans][:3]
    assert len(opts) == 4, (q, ans, wrong)
    R.shuffle(opts)
    return {"q": q, "o": opts, "a": opts.index(ans), "ex": ex}

# ───── অঙ্ক ─────
def percentage():
    k = ch("abcd")
    if k == "a":
        p = ch([5, 10, 12, 15, 20, 25, 30, 35, 40, 45, 60, 75]); n = ch(range(200, 2001, 100))
        v = n * p // 100
        return mcq(f"{bn(n)}-এর {bn(p)}% কত?", v, f"{bn(n)} × {bn(p)}/১০০ = <b>{bn(v)}</b>।")
    if k == "b":
        p = ch([10, 20, 25, 50]); v = Fraction(p * 100, 100 + p)
        while v.denominator != 1 and (v * 100).denominator != 1: p = ch([25, 50, 100, 60]); v = Fraction(p * 100, 100 + p)
        return mcq(f"একটি জিনিসের দাম {bn(p)}% বেড়ে গেল। খরচ একই রাখতে ব্যবহার কত শতাংশ কমাতে হবে?", v,
                   f"কমাতে হবে = {bn(p)}/(১০০+{bn(p)}) × ১০০ = <b>{num(v)}%</b>।", [p, Fraction(p, 2)], "%")
    if k == "c":
        a, b = ch([10, 20, 30, 40, 50]), ch([10, 20, 30, 40, 50]); v = a - b - Fraction(a * b, 100)
        if v == 0: return percentage()
        word = "বৃদ্ধি" if v > 0 else "হ্রাস"
        return mcq(f"কোনো সংখ্যা প্রথমে {bn(a)}% বাড়িয়ে পরে {bn(b)}% কমানো হল। মোট কত শতাংশ {word} হল?", abs(v),
                   f"মোট বদল = {bn(a)} − {bn(b)} − ({bn(a)}×{bn(b)})/১০০ = <b>{num(abs(v))}% {word}</b>।", [abs(a - b), a + b], "%")
    p = ch([20, 25, 30, 40, 50, 60]); part = p * ch(range(2, 30));
    if part * 100 % p: return percentage()
    tot = part * 100 // p
    return mcq(f"কোনো সংখ্যার {bn(p)}% হল {bn(part)}। সংখ্যাটি কত?", tot, f"সংখ্যা = {bn(part)} × ১০০/{bn(p)} = <b>{bn(tot)}</b>।", [part * p // 100, tot + part])

def profit_loss():
    k = ch("abc"); cp = ch(range(100, 2001, 50)); p = ch([5, 10, 12, 15, 20, 25, 30, 40])
    if k == "a":
        gain = R.random() < .6; sp = Fraction(cp * (100 + (p if gain else -p)), 100)
        w = "লাভ" if gain else "ক্ষতি"
        return mcq(f"{bn(cp)} টাকায় কেনা একটি জিনিস {num(sp)} টাকায় বিক্রি করলে শতকরা কত {w} হয়?", p,
                   f"{w} = {num(abs(sp-cp))} টাকা; শতকরা = {num(abs(sp-cp))}/{bn(cp)} × ১০০ = <b>{bn(p)}%</b>।", [p + 5, p - 5 if p > 5 else p + 8], "%")
    if k == "b":
        sp = Fraction(cp * (100 + p), 100)
        return mcq(f"{num(sp)} টাকায় বিক্রি করায় {bn(p)}% লাভ হল। ক্রয়মূল্য কত?", cp,
                   f"ক্রয়মূল্য = {num(sp)} × ১০০/{bn(100+p)} = <b>{bn(cp)} টাকা</b>।", [sp * (100 - p) / 100, sp - p], " টাকা")
    d = ch([10, 20, 25]); m = ch([30, 40, 50, 60]); v = m - d - Fraction(m * d, 100)
    if v <= 0: return profit_loss()
    return mcq(f"ক্রয়মূল্যের ওপর {bn(m)}% বেশি দাম লিখে {bn(d)}% ছাড় দিলে শতকরা লাভ কত?", v,
               f"লাভ% = {bn(m)} − {bn(d)} − ({bn(m)}×{bn(d)})/১০০ = <b>{num(v)}%</b>।", [m - d, m - d + 5], "%")

def discount():
    mp = ch(range(200, 3001, 100))
    if R.random() < .5:
        d = ch([5, 10, 12, 15, 20, 25, 30]); v = Fraction(mp * (100 - d), 100)
        return mcq(f"ধার্যমূল্য {bn(mp)} টাকা, ছাড় {bn(d)}%। বিক্রয়মূল্য কত?", v, f"বিক্রয়মূল্য = {bn(mp)} × {bn(100-d)}/১০০ = <b>{num(v)} টাকা</b>।", [mp - d, Fraction(mp * d, 100)], " টাকা")
    a, b = ch([10, 20, 25, 30]), ch([5, 10, 15, 20]); v = a + b - Fraction(a * b, 100)
    return mcq(f"পরপর {bn(a)}% ও {bn(b)}% ছাড় কত শতাংশ একক ছাড়ের সমান?", v, f"একক ছাড় = {bn(a)}+{bn(b)} − ({bn(a)}×{bn(b)})/১০০ = <b>{num(v)}%</b>।", [a + b, a + b + 2], "%")

def simple_interest():
    p = ch(range(500, 10001, 500)); r = ch([4, 5, 6, 8, 10, 12]); t = ch([2, 3, 4, 5]); si = p * r * t // 100
    k = ch("abc")
    if k == "a": return mcq(f"{bn(p)} টাকার বার্ষিক {bn(r)}% সরল সুদে {bn(t)} বছরের সুদ কত?", si, f"সুদ = আসল×হার×সময়/১০০ = {bn(p)}×{bn(r)}×{bn(t)}/১০০ = <b>{bn(si)} টাকা</b>।", [p * r // 100, si + p * r // 100], " টাকা")
    if k == "b": return mcq(f"{bn(p)} টাকা {bn(t)} বছরে সুদে-আসলে {bn(p+si)} টাকা হল। বার্ষিক সরল সুদের হার কত?", r, f"সুদ = {bn(si)}; হার = সুদ×১০০/(আসল×সময়) = <b>{bn(r)}%</b>।", [r + 1, r - 1, r + 2], "%")
    r2 = ch([5, 10, 20, 25]); t2 = Fraction(100, r2)
    return mcq(f"বার্ষিক {bn(r2)}% সরল সুদে কত বছরে কোনো টাকা সুদে-আসলে দ্বিগুণ হবে?", t2, f"দ্বিগুণ হতে সুদ = আসল, তাই সময় = ১০০/{bn(r2)} = <b>{num(t2)} বছর</b>।", [t2 * 2, t2 + 2], " বছর")

def compound_interest():
    p = ch(range(1000, 20001, 1000)); r = ch([5, 10, 20]);
    amt = Fraction(p * (100 + r) ** 2, 10000); ci = amt - p
    k = ch("abc")
    if k == "a": return mcq(f"{bn(p)} টাকার বার্ষিক {bn(r)}% হারে ২ বছরের চক্রবৃদ্ধি সুদ কত?", ci, f"সুদে-আসলে = {bn(p)}×(১+{bn(r)}/১০০)² = {num(amt)}; চক্রবৃদ্ধি সুদ = <b>{num(ci)} টাকা</b>।", [Fraction(p * r * 2, 100), ci + p * r // 100], " টাকা")
    d = Fraction(p * r * r, 10000)
    if k == "b": return mcq(f"{bn(p)} টাকার ওপর {bn(r)}% হারে ২ বছরে চক্রবৃদ্ধি ও সরল সুদের পার্থক্য কত?", d, f"পার্থক্য = আসল×(হার/১০০)² = <b>{num(d)} টাকা</b>।", [d * 2, d / 2], " টাকা")
    return mcq(f"{bn(p)} টাকা বার্ষিক {bn(r)}% চক্রবৃদ্ধি সুদে ২ বছরে সুদে-আসলে কত হবে?", amt, f"{bn(p)}×{bn(100+r)}/১০০×{bn(100+r)}/১০০ = <b>{num(amt)} টাকা</b>।", [p + Fraction(p * r * 2, 100), amt + p * r // 100], " টাকা")

def ratio():
    k = ch("abc"); a, b = R.sample(range(2, 10), 2); u = ch(range(5, 60, 5))
    if k == "a":
        tot = (a + b) * u
        return mcq(f"{bn(tot)} টাকা দুজনের মধ্যে {bn(a)} : {bn(b)} অনুপাতে ভাগ করলে প্রথম জন কত পাবে?", a * u, f"প্রথম জন = {bn(tot)}×{bn(a)}/{bn(a+b)} = <b>{bn(a*u)} টাকা</b>।", [b * u, u], " টাকা")
    if k == "b":
        c = ch(range(2, 10)); l = a * c * 0
        return mcq(f"ক : খ = {bn(a)} : {bn(b)} এবং খ : গ = {bn(b)} : {bn(c)} হলে, ক + খ + গ = {bn((a+b+c)*u)} হলে ক কত?", a * u, f"ক:খ:গ = {bn(a)}:{bn(b)}:{bn(c)}; ক = <b>{bn(a*u)}</b>।", [b * u, c * u])
    return mcq(f"দুটি সংখ্যার অনুপাত {bn(a)} : {bn(b)} এবং তাদের অন্তর {bn(abs(a-b)*u)}। বড় সংখ্যাটি কত?", max(a, b) * u, f"১ ভাগ = {bn(u)}; বড় সংখ্যা = {bn(max(a,b))}×{bn(u)} = <b>{bn(max(a,b)*u)}</b>।", [min(a, b) * u, (a + b) * u])

def average():
    k = ch("abc")
    if k == "a":
        xs = [ri(10, 90) for _ in range(5)]; xs[-1] += (-sum(xs)) % 5; v = sum(xs) // 5
        return mcq(f"{', '.join(bn(x) for x in xs)} — সংখ্যাগুলোর গড় কত?", v, f"যোগফল {bn(sum(xs))} ÷ ৫ = <b>{bn(v)}</b>।")
    n = ch([9, 14, 19, 24, 29, 39]); av = ri(14, 45); up = ch([1, 2])
    if k == "b":
        v = av + up * (n + 1)
        return mcq(f"{bn(n)} জনের গড় বয়স {bn(av)} বছর। আর একজন যোগ দিলে গড় {bn(up)} বছর বাড়ে। নতুন জনের বয়স কত?", v, f"নতুন বয়স = {bn(av)} + {bn(up)}×{bn(n+1)} = <b>{bn(v)} বছর</b>।", [av + up, av + up * n], " বছর")
    m = ch([5, 10, 15, 20, 30, 50])
    v = Fraction(m + 1, 2)
    return mcq(f"১ থেকে {bn(m)} পর্যন্ত স্বাভাবিক সংখ্যার গড় কত?", v, f"গড় = (প্রথম + শেষ)/২ = (১+{bn(m)})/২ = <b>{num(v)}</b>।", [Fraction(m, 2), v + 1])

def work_pairs():
    return [(a, b) for a in range(6, 61) for b in range(a + 1, 91) if a * b % (a + b) == 0 or (a * b * 2 % (a + b) == 0)]

def time_work():
    pairs = [(10, 15), (12, 24), (20, 30), (15, 30), (6, 12), (8, 24), (12, 36), (20, 60), (18, 36), (30, 45), (24, 48), (40, 60), (36, 45)]
    a, b = ch(work_pairs()); t = Fraction(a * b, a + b)
    k = ch("ab")
    if k == "a": return mcq(f"ক একটি কাজ {bn(a)} দিনে ও খ {bn(b)} দিনে করে। দুজনে মিলে কত দিনে করবে?", t, f"একদিনে ১/{bn(a)} + ১/{bn(b)} অংশ; সময় = {bn(a)}×{bn(b)}/({bn(a)}+{bn(b)}) = <b>{num(t)} দিন</b>।", [Fraction(a + b, 2), t + 2], " দিন")
    v = ri(4, 30); m2 = ch([6, 8, 10, 12, 15, 16, 18, 20, 24, 25]); m = ch([x for x in range(5, 61) if x != m2 and v * m2 % x == 0]); d = v * m2 // m
    return mcq(f"{bn(m)} জন লোক একটি কাজ {bn(d)} দিনে করে। {bn(m2)} জন লোক কত দিনে করবে?", v, f"ম₁দ₁ = ম₂দ₂ → {bn(m)}×{bn(d)}/{bn(m2)} = <b>{bn(v)} দিন</b>।", [d * m2 // m, v + 3], " দিন")

def speed_distance():
    k = ch("abcd")
    if k == "a":
        s = ch([36, 54, 72, 90, 108, 18, 144]); v = s * 5 // 18
        return mcq(f"ঘণ্টায় {bn(s)} কিমি = সেকেন্ডে কত মিটার?", v, f"{bn(s)} × ৫/১৮ = <b>{bn(v)} মি/সে</b>।", [s * 18 // 5, v + 5], " মিটার")
    s = ch([30, 40, 45, 50, 60, 75, 80]); t = ch([2, 3, 4, 5, 6]); d = s * t
    if k == "b": return mcq(f"ঘণ্টায় {bn(s)} কিমি বেগে একটি গাড়ি {bn(t)} ঘণ্টায় কত পথ যাবে?", d, f"দূরত্ব = বেগ × সময় = <b>{bn(d)} কিমি</b>।", [d + s, d - s], " কিমি")
    if k == "c": return mcq(f"{bn(d)} কিমি পথ {bn(t)} ঘণ্টায় গেলে গড় বেগ ঘণ্টায় কত?", s, f"বেগ = দূরত্ব/সময় = <b>{bn(s)} কিমি/ঘণ্টা</b>।", [s + 5, s - 5, s + 10], " কিমি")
    a, b = ch([(30, 60), (40, 60), (20, 30), (60, 90), (45, 90)]); v = Fraction(2 * a * b, a + b)
    if (v * 100).denominator != 1: return speed_distance()
    return mcq(f"যাওয়ার সময় ঘণ্টায় {bn(a)} কিমি ও ফেরার সময় {bn(b)} কিমি বেগে গেলে গড় বেগ কত?", v, f"গড় বেগ = ২কখ/(ক+খ) = <b>{num(v)} কিমি/ঘণ্টা</b>।", [Fraction(a + b, 2)], " কিমি")

def train():
    ms = ch([10, 15, 20, 25, 30]); kmh = Fraction(ms * 18, 5); t = ch([6, 8, 9, 10, 12, 15, 18]); L = ms * t
    k = ch("abc")
    if k == "a": return mcq(f"{bn(L)} মিটার লম্বা ট্রেন ঘণ্টায় {num(kmh)} কিমি বেগে একটি খুঁটি কত সেকেন্ডে পার করবে?", t, f"বেগ = {bn(ms)} মি/সে; সময় = {bn(L)}/{bn(ms)} = <b>{bn(t)} সেকেন্ড</b>।", [t + 3, t - 2, t + 6], " সেকেন্ড")
    if k == "b": return mcq(f"একটি ট্রেন ঘণ্টায় {num(kmh)} কিমি বেগে একটি খুঁটি {bn(t)} সেকেন্ডে পার করে। ট্রেনটি কত লম্বা?", L, f"দৈর্ঘ্য = {bn(ms)} × {bn(t)} = <b>{bn(L)} মিটার</b>।", [kmh * t, L + 50], " মিটার")
    T = t + ch([5, 10, 12]); P = ms * T - L
    return mcq(f"{bn(L)} মিটার লম্বা ট্রেন ঘণ্টায় {num(kmh)} কিমি বেগে {bn(P)} মিটার লম্বা প্ল্যাটফর্ম কত সেকেন্ডে পার করবে?", T, f"মোট পথ {bn(L)}+{bn(P)} = {bn(L+P)} মিটার; সময় = {bn(L+P)}/{bn(ms)} = <b>{bn(T)} সেকেন্ড</b>।", [Fraction(P, ms), t], " সেকেন্ড")

def boat():
    u, v = ch(range(8, 25)), ch(range(2, 7)); d = u + v; up = u - v
    k = ch("abc")
    if k == "a": return mcq(f"স্থির জলে নৌকার বেগ {bn(u)} কিমি/ঘণ্টা, স্রোত {bn(v)} কিমি/ঘণ্টা। স্রোতের অনুকূলে বেগ কত?", d, f"অনুকূল বেগ = {bn(u)}+{bn(v)} = <b>{bn(d)}</b>।", [up, u], " কিমি/ঘণ্টা")
    if k == "b": return mcq(f"নৌকা স্রোতের অনুকূলে ঘণ্টায় {bn(d)} কিমি ও প্রতিকূলে {bn(up)} কিমি যায়। স্রোতের বেগ কত?", v, f"স্রোত = (অনুকূল − প্রতিকূল)/২ = <b>{bn(v)}</b>।", [u, 2 * v], " কিমি/ঘণ্টা")
    t = ch([2, 3, 4]); dist = up * t
    return mcq(f"স্থির জলে বেগ {bn(u)} ও স্রোত {bn(v)} কিমি/ঘণ্টা হলে স্রোতের প্রতিকূলে {bn(dist)} কিমি যেতে কত সময় লাগবে?", t, f"প্রতিকূল বেগ {bn(up)}; সময় = {bn(dist)}/{bn(up)} = <b>{bn(t)} ঘণ্টা</b>।", [t + 1, t + 2, t - 1], " ঘণ্টা")

def pipes():
    a, b = ch(work_pairs())
    if R.random() < .5:
        t = Fraction(a * b, a + b)
        if (t * 100).denominator != 1: return pipes()
        return mcq(f"দুটি নল একটি চৌবাচ্চা যথাক্রমে {bn(a)} ও {bn(b)} মিনিটে ভর্তি করে। দুটি একসঙ্গে খুললে কত মিনিট লাগবে?", t, f"সময় = {bn(a)}×{bn(b)}/({bn(a)}+{bn(b)}) = <b>{num(t)} মিনিট</b>।", [Fraction(a + b, 2), a + b], " মিনিট")
    a, b = ch([(x, y) for x in range(4, 31) for y in range(x + 1, 61) if x * y % (y - x) == 0 and x * y // (y - x) <= 120])
    t = Fraction(a * b, b - a)
    return mcq(f"একটি নল {bn(a)} ঘণ্টায় চৌবাচ্চা ভর্তি করে, অন্যটি {bn(b)} ঘণ্টায় খালি করে। দুটি একসঙ্গে খোলা থাকলে কত ঘণ্টায় ভর্তি হবে?", t, f"একঘণ্টায় ১/{bn(a)} − ১/{bn(b)}; সময় = <b>{num(t)} ঘণ্টা</b>।", [Fraction(a * b, a + b), b - a], " ঘণ্টা")

def lcm_hcf():
    g = ch([4, 6, 8, 9, 12, 15, 18]); x, y = R.sample([2, 3, 5, 7], 2); a, b = g * x, g * y; l = g * x * y
    k = ch("abc")
    if k == "a": return mcq(f"{bn(a)} ও {bn(b)}-এর ল.সা.গু কত?", l, f"গ.সা.গু {bn(g)}; ল.সা.গু = {bn(a)}×{bn(b)}/{bn(g)} = <b>{bn(l)}</b>।", [a * b, g, l * 2])
    if k == "b": return mcq(f"{bn(a)} ও {bn(b)}-এর গ.সা.গু কত?", g, f"সবচেয়ে বড় সাধারণ গুণনীয়ক <b>{bn(g)}</b>।", [g // 2, g * 2, g + 3])
    return mcq(f"দুটি সংখ্যার ল.সা.গু {bn(l)}, গ.সা.গু {bn(g)}। একটি সংখ্যা {bn(a)} হলে অন্যটি কত?", b, f"অন্যটি = ল.সা.গু × গ.সা.গু / {bn(a)} = <b>{bn(b)}</b>।", [l // g, a + g, b + g])

def number_system():
    k = ch("abcd")
    if k == "a":
        b, e = ch([2, 3, 7, 8]), ri(21, 99); v = pow(b, e, 10)
        cyc = [pow(b, i, 10) for i in range(1, 5)]
        return mcq(f"{bn(b)}<sup>{bn(e)}</sup>-এর একক স্থানের অঙ্ক কত?", v, f"{bn(b)}-এর ঘাতের শেষ অঙ্ক ৪ ঘর পরপর ঘোরে: {', '.join(bn(c) for c in cyc)}। {bn(e)} ÷ ৪-এর ভাগশেষ {bn(e%4)}, তাই <b>{bn(v)}</b>।", [c for c in cyc if c != v])
    if k == "b":
        n = ch([10, 20, 25, 30, 40, 50, 100]); v = n * (n + 1) // 2
        return mcq(f"১ থেকে {bn(n)} পর্যন্ত সংখ্যার যোগফল কত?", v, f"যোগফল = ন(ন+১)/২ = <b>{bn(v)}</b>।", [n * n // 2, v + n])
    if k == "c":
        d = ch([7, 9, 11, 13]); q = ri(12, 60); r = ri(1, d - 1); n = d * q + r
        return mcq(f"{bn(n)}-কে {bn(d)} দিয়ে ভাগ করলে ভাগশেষ কত?", r, f"{bn(d)}×{bn(q)} = {bn(d*q)}; ভাগশেষ <b>{bn(r)}</b>।", [r + 1, d - r, r + 2])
    d = 9; base = ri(1000, 9000); v = (-sum(map(int, str(base * 10)))) % 9
    if v == 0: return number_system()
    s = str(base)
    return mcq(f"{bn(s)}* সংখ্যাটি ৯ দিয়ে বিভাজ্য হলে * = কত?", v, f"অঙ্কগুলোর যোগফল ৯-এর গুণিতক হতে হবে; {bn(sum(map(int,s)))} + * → <b>* = {bn(v)}</b>।", [(v + 1) % 9 or 1, (v + 3) % 9 or 2])

def mensuration():
    k = ch("abcde")
    if k == "a":
        r = ch([7, 14, 21, 28]); v = 22 * r * r // 7
        return mcq(f"{bn(r)} সেমি ব্যাসার্ধের বৃত্তের ক্ষেত্রফল কত? (π = ২২/৭)", v, f"πr² = ২২/৭ × {bn(r)}² = <b>{bn(v)} বর্গ সেমি</b>।", [44 * r // 7, v * 2], " বর্গ সেমি")
    if k == "b":
        r = ch([7, 14, 21, 35]); v = 44 * r // 7
        return mcq(f"{bn(r)} সেমি ব্যাসার্ধের বৃত্তের পরিধি কত? (π = ২২/৭)", v, f"২πr = <b>{bn(v)} সেমি</b>।", [v // 2, 22 * r * r // 7], " সেমি")
    l, b = ri(12, 40), ri(5, 11)
    if k == "c": return mcq(f"দৈর্ঘ্য {bn(l)} মি ও প্রস্থ {bn(b)} মি আয়তক্ষেত্রের ক্ষেত্রফল কত?", l * b, f"দৈর্ঘ্য × প্রস্থ = <b>{bn(l*b)}</b>।", [2 * (l + b), l * b + l], " বর্গমিটার")
    if k == "d": return mcq(f"দৈর্ঘ্য {bn(l)} মি ও প্রস্থ {bn(b)} মি আয়তাকার মাঠের পরিসীমা কত?", 2 * (l + b), f"২(দৈর্ঘ্য+প্রস্থ) = <b>{bn(2*(l+b))}</b>।", [l * b, l + b], " মিটার")
    a = ri(4, 15)
    return mcq(f"{bn(a)} সেমি বাহুর ঘনকের আয়তন কত?", a ** 3, f"বাহু³ = <b>{bn(a**3)} ঘন সেমি</b>।", [6 * a * a, a * a], " ঘন সেমি")

def age():
    m = ch([3, 4, 5]); s = ri(5, 12); f = m * s; y = ri(3, 8)
    if R.random() < .5:
        return mcq(f"বাবার বয়স ছেলের বয়সের {bn(m)} গুণ। দুজনের বয়সের যোগফল {bn(f+s)} বছর। বাবার বয়স কত?", f, f"ছেলে = {bn(f+s)}/{bn(m+1)} = {bn(s)}; বাবা = <b>{bn(f)} বছর</b>।", [f + y, s * (m + 1)], " বছর")
    return mcq(f"বাবার বর্তমান বয়স {bn(f)} ও ছেলের {bn(s)} বছর। {bn(y)} বছর পরে দুজনের বয়সের যোগফল কত?", f + s + 2 * y, f"{bn(f)}+{bn(s)}+২×{bn(y)} = <b>{bn(f+s+2*y)}</b>।", [f + s + y, f + s], " বছর")

def simplification():
    a, b, c, d = ri(12, 60), ri(2, 12), ri(3, 15), ri(2, 9)
    k = ch("abc")
    if k == "a": return mcq(f"{bn(a)} + {bn(b)} × {bn(c)} − {bn(d)} = ?", a + b * c - d, f"আগে গুণ: {bn(b)}×{bn(c)}={bn(b*c)}; তারপর যোগ-বিয়োগ = <b>{bn(a+b*c-d)}</b>।", [(a + b) * c - d, a + b * c + d])
    if k == "b": return mcq(f"{bn(b*c*d)} ÷ {bn(b)} + {bn(c)} × {bn(d)} = ?", 2 * c * d, f"{bn(c*d)} + {bn(c*d)} = <b>{bn(2*c*d)}</b>।", [c * d, 2 * c * d + d])
    x = ri(11, 35)
    return mcq(f"√{bn(x*x)} + {bn(d)}² = ?", x + d * d, f"√{bn(x*x)} = {bn(x)}, {bn(d)}² = {bn(d*d)}; যোগফল <b>{bn(x+d*d)}</b>।", [x + 2 * d, x + d])

# ───── রিজনিং ─────
def series():
    k = ch(["ap", "gp", "sq", "diff", "mix"])
    if k == "ap": a, d = ri(2, 30), ri(3, 12); s = [a + d * i for i in range(6)]; why = f"প্রতিবার {bn(d)} করে বাড়ছে"
    elif k == "gp": a, r = ri(2, 7), ch([2, 3]); s = [a * r ** i for i in range(6)]; why = f"প্রতিবার {bn(r)} গুণ হচ্ছে"
    elif k == "sq": a, c = ri(2, 9), ch([0, 1, -1]); s = [(a + i) ** 2 + c for i in range(6)]; why = "পরপর সংখ্যার বর্গ" + (" + ১" if c == 1 else " − ১" if c == -1 else "")
    elif k == "diff": a, d = ri(3, 20), ri(2, 6); s = [a + d * i * (i + 1) // 2 for i in range(6)]; why = f"অন্তর {bn(d)}, {bn(2*d)}, {bn(3*d)}… করে বাড়ছে"
    else: a, c = ri(2, 6), ri(1, 4); s = [a]; [s.append(s[-1] * 2 + c) for _ in range(5)]; why = f"প্রতিটা পদ = আগেরটা ×২ + {bn(c)}"
    return mcq(f"পরের সংখ্যা কত? {', '.join(bn(x) for x in s[:5])}, ?", s[5], f"{why}; তাই <b>{bn(s[5])}</b>।", [s[5] + 2, s[5] - 2, s[4] + (s[4] - s[3])])

WORDS = ["CAT", "DOG", "SUN", "BOOK", "RAIN", "FISH", "TREE", "LAMP", "BIRD", "MILK", "ROAD", "GOLD", "STAR", "MOON", "KING", "SHIP", "WIND", "HAND", "FIRE", "DESK"]
def coding():
    w = ch(WORDS); k = ch([1, 2, 3, -1])
    sh = lambda s, n: "".join(chr((ord(c) - 65 + n) % 26 + 65) for c in s)
    if R.random() < .65:
        w2 = ch([x for x in WORDS if x != w]); ans = sh(w2, k)
        return tmcq(f"কোনো সাংকেতিক ভাষায় {w}-কে {sh(w,k)} লেখা হয়। সেই ভাষায় {w2} কী হবে?", ans, [sh(w2, k + 1), sh(w2, -k), sh(w2, k)[::-1], sh(w2, k + 2)],
                    f"প্রতিটা অক্ষর {bn(abs(k))} ঘর {'এগিয়ে' if k>0 else 'পিছিয়ে'} লেখা হয়েছে; তাই <b>{ans}</b>।")
    v = sum(ord(c) - 64 for c in w)
    return mcq(f"A = ১, B = ২, … Z = ২৬ হলে {w}-এর অক্ষরগুলোর যোগফল কত?", v, " + ".join(bn(ord(c) - 64) for c in w) + f" = <b>{bn(v)}</b>।", [v + 3, v - 2, v + 5])

def direction():
    a, b = ch([(3, 4), (6, 8), (5, 12), (9, 12), (8, 15), (12, 16), (7, 24)]); c = int(math.hypot(a, b))
    d1, d2 = ch([("উত্তরে", "পূর্বে"), ("উত্তরে", "পশ্চিমে"), ("দক্ষিণে", "পূর্বে"), ("দক্ষিণে", "পশ্চিমে")])
    n = ch(["রমেন", "সুমি", "অজয়", "রিনা", "তপন", "মিতা"])
    if R.random() < .6:
        return mcq(f"{n} {bn(a)} কিমি {d1} গিয়ে ঘুরে {bn(b)} কিমি {d2} গেল। যাত্রা শুরুর জায়গা থেকে সে এখন কত দূরে?", c, f"সমকোণী ত্রিভুজ: √({bn(a)}² + {bn(b)}²) = <b>{bn(c)} কিমি</b>।", [a + b, b - a], " কিমি")
    dirs = ["উত্তর", "পূর্ব", "দক্ষিণ", "পশ্চিম"]; s = ch(range(4)); turns = [ch([("ডান", 1), ("বাঁ", -1)]) for _ in range(3)]
    e = (s + sum(t[1] for t in turns)) % 4
    return tmcq(f"{n} {dirs[s]} দিকে মুখ করে ছিল। সে পরপর {', '.join(t[0]+' দিকে' for t in turns)} ঘুরল (প্রতিবার ৯০°)। এখন তার মুখ কোন দিকে?", dirs[e], dirs, f"ঘড়ির কাঁটার ক্রমে উত্তর→পূর্ব→দক্ষিণ→পশ্চিম ধরে ঘুরলে শেষে <b>{dirs[e]}</b>।")

def ranking():
    n = ri(25, 70); l = ri(5, n - 5); r = n - l + 1
    who = ch(["রাহুল", "পিয়া", "সৌরভ", "নন্দিতা", "অনিক"])
    if R.random() < .5: return mcq(f"{bn(n)} জনের সারিতে {who} বাঁ দিক থেকে {bn(l)}তম। ডান দিক থেকে তার স্থান কত?", r, f"ডান থেকে = {bn(n)} − {bn(l)} + ১ = <b>{bn(r)}</b>।", [n - l, r + 1])
    return mcq(f"এক সারিতে {who} বাঁ দিক থেকে {bn(l)}তম ও ডান দিক থেকে {bn(r)}তম। সারিতে মোট কত জন?", n, f"মোট = {bn(l)} + {bn(r)} − ১ = <b>{bn(n)}</b>।", [l + r, n - 1])

DAYS = ["সোমবার", "মঙ্গলবার", "বুধবার", "বৃহস্পতিবার", "শুক্রবার", "শনিবার", "রবিবার"]
MON = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
def calendar():
    if R.random() < .5:
        s = ch(range(7)); k = ri(30, 400); e = (s + k) % 7
        return tmcq(f"আজ {DAYS[s]} হলে {bn(k)} দিন পরে কী বার?", DAYS[e], [DAYS[(e + i) % 7] for i in (1, 6, 2)], f"{bn(k)} ÷ ৭-এর ভাগশেষ {bn(k%7)}; {DAYS[s]} থেকে {bn(k%7)} দিন পরে <b>{DAYS[e]}</b>।")
    d = datetime.date(ri(1995, 2030), ri(1, 12), ri(1, 28)); e = d.weekday()
    ref = datetime.date(d.year, 1, 1)
    return tmcq(f"{bn(d.year)} সালের ১ জানুয়ারি {DAYS[ref.weekday()]} হলে, সেই বছরের {bn(d.day)} {MON[d.month-1]} কী বার?", DAYS[e], [DAYS[(e + i) % 7] for i in (1, 6, 2)],
                f"১ জানুয়ারি থেকে {bn((d-ref).days)} দিন পরে; ৭ দিয়ে ভাগশেষ {bn((d-ref).days%7)} → <b>{DAYS[e]}</b>।")

def clock():
    h = ri(1, 12); m = ch([0, 10, 20, 30, 40, 50])
    a = abs(Fraction(30 * (h % 12)) - Fraction(11 * m, 2)); a = min(a, 360 - a)
    if a == 0: return clock()
    return mcq(f"ঘড়িতে {bn(h)}টা {bn(f'{m:02d}')} মিনিটে ঘণ্টা ও মিনিটের কাঁটার মধ্যে কোণ কত?", a, f"কোণ = |৩০×{bn(h%12)} − ৫.৫×{bn(m)}| (১৮০°-এর বেশি হলে ৩৬০ থেকে বাদ) = <b>{num(a)}°</b>।", [a + 10, abs(30 * (h % 12) - 6 * m) or 30, a + 30], "°")

SETS = [
 # slug, বিভাগ, নাম, ফাংশন, সূত্র-ঘর
 ("percentage", "অঙ্ক", "শতকরা", percentage), ("profit-loss", "অঙ্ক", "লাভ-ক্ষতি", profit_loss), ("discount", "অঙ্ক", "ছাড়", discount),
 ("simple-interest", "অঙ্ক", "সরল সুদ", simple_interest), ("compound-interest", "অঙ্ক", "চক্রবৃদ্ধি সুদ", compound_interest),
 ("ratio", "অঙ্ক", "অনুপাত", ratio), ("average", "অঙ্ক", "গড়", average), ("time-work", "অঙ্ক", "কাজ ও সময়", time_work),
 ("speed-distance", "অঙ্ক", "গতি ও দূরত্ব", speed_distance), ("train", "অঙ্ক", "ট্রেনের অঙ্ক", train), ("boat-stream", "অঙ্ক", "নৌকা ও স্রোত", boat),
 ("pipes-cisterns", "অঙ্ক", "নল ও চৌবাচ্চা", pipes), ("lcm-hcf", "অঙ্ক", "ল.সা.গু ও গ.সা.গু", lcm_hcf), ("number-system", "অঙ্ক", "সংখ্যা পদ্ধতি", number_system),
 ("mensuration", "অঙ্ক", "পরিমিতি", mensuration), ("age", "অঙ্ক", "বয়সের অঙ্ক", age), ("simplification", "অঙ্ক", "সরলীকরণ", simplification),
 ("number-series", "রিজনিং", "সংখ্যার ধারা", series), ("coding-decoding", "রিজনিং", "সাংকেতিক ভাষা", coding), ("direction", "রিজনিং", "দিক নির্ণয়", direction),
 ("ranking", "রিজনিং", "সারিতে স্থান", ranking), ("calendar", "রিজনিং", "দিনপঞ্জি", calendar), ("clock", "রিজনিং", "ঘড়ি", clock),
]

def make(fn, n):
    seen, out, tries = set(), [], 0
    while len(out) < n:
        q = fn(); tries += 1
        assert tries < 3000, fn.__name__
        if q["q"] in seen or len(set(q["o"])) != 4: continue
        seen.add(q["q"]); out.append(q)
    return out

def save(slug, title, sec, qs, exam):
    for q in qs: q.setdefault("t", title)
    json.dump({"title": f"{title} — প্র্যাকটিস টেস্ট", "exam": exam, "dur": max(10, round(len(qs) * .75)), "pos": 1, "neg": 0.25,
               "sec": [{"n": sec, "qs": qs}]}, open(os.path.join(OUT, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

def main():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for slug, sec, name, fn in SETS:
        pool = make(fn, 40)
        for part in (1, 2):
            sl = f"{slug}-{part}"; qs = pool[(part - 1) * 20: part * 20]
            save(sl, f"{name} সেট {bn(part)}", sec, qs, "Clerkship · WBP · রেল · SSC")
        meta.append({"slug": slug, "sec": sec, "name": name, "sets": [f"{slug}-1", f"{slug}-2"], "n": 40})
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "quizbank", "*.json"))):
        d = json.load(open(f, encoding="utf-8")); slug = "gk-" + os.path.basename(f)[:-5]
        qs = [{"q": q["q"], "o": q["o"], "a": q["a"], "ex": q["e"]} for q in d["qs"]]
        R.shuffle(qs); name = d["title"].split(" কুইজ")[0].split(" — ")[0].strip()
        save(slug, name, "সাধারণ জ্ঞান", qs, "WBPSC · WBP · রেল · SSC")
        meta.append({"slug": slug[:], "sec": "সাধারণ জ্ঞান", "name": name, "sets": [slug], "n": len(qs)})
    ef = os.path.join(ROOT, "content", "practice", "english.json")
    for e in json.load(open(ef, encoding="utf-8")):
        qs = []
        for q, ans, w1, w2, w3, ex in e["qs"]:
            qs.append(tmcq(q, ans, [w1, w2, w3], ex))
        save(e["slug"], e["name"], "English", qs, "WBPSC Clerkship · SSC")
        meta.append({"slug": e["slug"], "sec": "ইংরেজি", "name": e["name"], "sets": [e["slug"]], "n": len(qs), "note": e["note"]})
    json.dump(meta, open(os.path.join(ROOT, "content", "practice", "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(meta), "topics", sum(m["n"] for m in meta), "questions")

if __name__ == "__main__":
    main()
