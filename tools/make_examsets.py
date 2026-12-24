# পরীক্ষা ধরে ফ্রি মিশ্র মক — অধ্যায় টেস্টের প্রশ্ন থেকে (mockdata/practice) প্যাটার্ন অনুযায়ী বাছাই। আগে make_practice.py চালাতে হবে।
import json, os, random
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = os.path.join(R, "mockdata", "practice"); OUT = os.path.join(R, "mockdata", "examfree")
M = json.load(open(os.path.join(R, "content", "practice", "index.json"), encoding="utf-8"))

def qs(sid): return json.load(open(os.path.join(P, sid + ".json"), encoding="utf-8"))["sec"][0]["qs"]
pool = {}
for m in M:
    key = "computer" if m["slug"] == "gk-computer-basics" else {"অঙ্ক": "math", "রিজনিং": "reason", "ইংরেজি": "eng", "সাধারণ জ্ঞান": "gk"}[m["sec"]]
    pool.setdefault(key, {})[m["slug"]] = [dict(q, t=m["name"]) for s in m["sets"] for q in qs(s)]
NAMES = {"gk": "সাধারণ জ্ঞান", "eng": "ইংরেজি", "math": "পাটিগণিত", "reason": "রিজনিং", "computer": "কম্পিউটার"}
EXAMS = {
 "wbssc-clerk": ("WBSSC Group-C Clerk", 0, [("gk", 20), ("eng", 10), ("reason", 10), ("math", 20)]),
 "wbp-warder": ("WB Police Warder", 0.25, [("gk", 25), ("eng", 25), ("math", 20), ("reason", 10), ("computer", 10)]),
}
os.makedirs(OUT, exist_ok=True)
for slug, (exam, neg, pat) in EXAMS.items():
    rnd = random.Random("exam-" + slug)
    mixed = {}
    for key, _ in pat:
        lists = [rnd.sample(v, len(v)) for _, v in sorted(pool[key].items())]
        rnd.shuffle(lists)
        flat, seen = [], set()
        while any(lists):
            for l in lists:
                if l:
                    q = l.pop()
                    if q["q"] not in seen: seen.add(q["q"]); flat.append(q)
        mixed[key] = flat
    for s in (1, 2):
        sec = []
        for key, n in pat:
            take, mixed[key] = mixed[key][:n], mixed[key][n:]
            assert len(take) == n, (slug, s, key, len(take))
            sec.append({"n": NAMES[key], "qs": take})
        json.dump({"title": f"{exam} ফ্রি মক টেস্ট {s}", "exam": exam, "dur": 60, "pos": 1, "neg": neg, "sec": sec},
                  open(os.path.join(OUT, f"{slug}-{s}.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print(slug, s, sum(len(x["qs"]) for x in sec))
