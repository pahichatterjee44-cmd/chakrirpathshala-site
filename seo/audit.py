#!/usr/bin/env python3
"""SEO অডিট — dist/ পড়ে প্রতিটা পাতা যাচাই করে। চালাও: python3 build.py && python3 seo/audit.py [--json out.json]
শুধু stdlib। রোজ রাত ১১:০৭-এর SEO কাজ এটা আগে/পরে চালিয়ে সংখ্যা মেলায়।"""
import json, os, re, sys, html, unicodedata
from html.parser import HTMLParser
from urllib.parse import urlparse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist")
ROOT = os.path.normpath(ROOT)
HOSTS = {"chakrirpathshala.in", "www.chakrirpathshala.in", "chakrirpathshala.pages.dev"}
SKIP_PREFIX = ("/tp/",)  # অন্য প্রজেক্টের পরীক্ষার পাতা


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.title = None; s._in = None; s.desc = None; s.canon = None; s.robots = None
        s.h1 = 0; s.links = []; s.imgs_noalt = 0; s.ld = []; s._ld = None
        s.text = []; s._skip = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "title" and s.title is None: s._in = "title"; s.title = ""
        elif t == "meta" and a.get("name") == "description": s.desc = a.get("content", "")
        elif t == "meta" and a.get("name") == "robots": s.robots = a.get("content", "")
        elif t == "link" and a.get("rel") == "canonical": s.canon = a.get("href")
        elif t == "h1": s.h1 += 1
        elif t == "a" and a.get("href"): s.links.append(a["href"])
        elif t == "img" and "alt" not in a: s.imgs_noalt += 1  # alt="" = সাজসজ্জার ছবি, সেটা ঠিক
        elif t == "script" and a.get("type") == "application/ld+json": s._ld = ""
        if t in ("script", "style", "svg"): s._skip += 1
    def handle_endtag(s, t):
        if t == "title": s._in = None
        if t == "script" and s._ld is not None: s.ld.append(s._ld); s._ld = None
        if t in ("script", "style", "svg"): s._skip = max(0, s._skip - 1)
    def handle_data(s, d):
        if s._in == "title": s.title += d
        if s._ld is not None: s._ld += d
        elif not s._skip: s.text.append(d)


def page_path(fp):
    rel = "/" + os.path.relpath(fp, ROOT).replace(os.sep, "/")
    if rel.endswith("/index.html"): rel = rel[:-10]
    return rel


def norm(href, cur):
    u = urlparse(href)
    if u.scheme in ("mailto", "tel", "javascript", "data"): return None
    if u.netloc and u.netloc not in HOSTS: return None
    p = u.path or cur
    if not p.startswith("/"):
        base = cur if cur.endswith("/") else cur.rsplit("/", 1)[0] + "/"
        p = os.path.normpath(base + p).replace(os.sep, "/") + ("/" if p.endswith("/") else "")
    return p


def exists(p):
    f = os.path.join(ROOT, p.lstrip("/"))
    if p.endswith("/"): return os.path.isfile(os.path.join(f, "index.html"))
    return os.path.isfile(f) or os.path.isfile(f + ".html") or os.path.isfile(os.path.join(f, "index.html"))


def vis(t):
    """দেখা-যাওয়া অক্ষর গোনা: বাংলার হসন্ত/উ-কার ইত্যাদি (Mn) আলাদা জায়গা নেয় না, তাই বাদ।
    Google শিরোনাম কাটে পিক্সেলে (~৬০০px), codepoint গুনলে বাংলা লম্বা দেখায়।"""
    return sum(1 for c in t if unicodedata.category(c) != "Mn")


def words(t):
    return len(re.findall(r"[\wঀ-৿]+", t))


def main():
    pages = {}
    for d, _, fs in os.walk(ROOT):
        for f in fs:
            if f.endswith(".html"):
                fp = os.path.join(d, f); pth = page_path(fp)
                if pth.startswith(SKIP_PREFIX) or f.startswith("google"): continue
                p = P(); p.feed(open(fp, encoding="utf-8").read()); pages[pth] = p
    sm = set()
    smf = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(smf):
        for loc in re.findall(r"<loc>(.*?)</loc>", open(smf, encoding="utf-8").read()):
            sm.add(urlparse(loc).path or "/")
    issues = {k: [] for k in ["title_len", "desc_len", "h1", "canonical", "broken_links", "img_noalt",
                              "not_in_sitemap", "bad_jsonld", "thin_lt300", "orphan", "weak_inbound_le2", "dup_title", "dup_desc", "noindex"]}
    inbound = {k: 0 for k in pages}
    ld_types = {}
    for pth, p in pages.items():
        noindex = p.robots and "noindex" in p.robots
        if noindex:  # Google-এ তোলা হয় না (পেইড মক, ৪০৪) — মানের পরীক্ষায় শুধু ভাঙা লিংক
            issues["noindex"].append(pth)
        if noindex: p.title, p.desc, p.h1, p.canon = "x" * 50, "x" * 130, 1, pth
        t = (p.title or "").strip(); d = (p.desc or "").strip()
        if not (30 <= vis(t) <= 70): issues["title_len"].append(f"{pth} ({vis(t)})")
        if not (110 <= vis(d) <= 160): issues["desc_len"].append(f"{pth} ({vis(d)})")
        if p.h1 != 1: issues["h1"].append(f"{pth} ({p.h1})")
        if not p.canon or urlparse(p.canon).path != pth: issues["canonical"].append(f"{pth} -> {p.canon}")
        if p.imgs_noalt: issues["img_noalt"].append(f"{pth} ({p.imgs_noalt})")
        if not noindex and pth not in sm and pth != "/404.html": issues["not_in_sitemap"].append(pth)
        for j in p.ld:
            try:
                o = json.loads(j)
                for x in (o if isinstance(o, list) else o.get("@graph", [o])):
                    ty = x.get("@type") if isinstance(x, dict) else None
                    ty = ",".join(ty) if isinstance(ty, list) else ty
                    ld_types[ty] = ld_types.get(ty, 0) + 1
            except Exception as e:
                issues["bad_jsonld"].append(f"{pth}: {e}")
        w = words(" ".join(p.text))
        if w < 300 and not noindex and pth != "/404.html": issues["thin_lt300"].append(f"{pth} ({w})")
        for h in set(p.links):
            n = norm(h, pth)
            if n is None or n.startswith(SKIP_PREFIX): continue
            if not exists(n): issues["broken_links"].append(f"{pth} -> {h}")
            elif n != pth:
                k = n if n in inbound else (n + "/" if n + "/" in inbound else None)
                if k: inbound[k] += 1
    for k, v in inbound.items():
        if v == 0 and k not in ("/", "/404.html") and not (pages[k].robots and "noindex" in pages[k].robots):
            issues["orphan"].append(k)
    # ১৩ ডিসে ২০২৬ যোগ: কম ভেতরের লিংক (≤২) আর একই শিরোনাম/বিবরণ
    for k, v in inbound.items():
        if 0 < v <= 2 and k != "/404.html" and not (pages[k].robots and "noindex" in pages[k].robots):
            issues["weak_inbound_le2"].append(f"{k} ({v})")
    seen_t, seen_d = {}, {}
    for pth, p in pages.items():
        if p.robots and "noindex" in p.robots: continue
        seen_t.setdefault((p.title or "").strip(), []).append(pth); seen_d.setdefault((p.desc or "").strip(), []).append(pth)
    issues["dup_title"] = [f"{v}" for t, v in seen_t.items() if len(v) > 1 and pth != "/404.html"]
    issues["dup_desc"] = [f"{v}" for t, v in seen_d.items() if len(v) > 1]
    summary = {"pages": len(pages), "sitemap_urls": len(sm), **{k: len(v) for k, v in issues.items()},
               "jsonld_types": ld_types}
    print(json.dumps(summary, ensure_ascii=False))
    for k, v in issues.items():
        if v:
            print(f"\n## {k} ({len(v)})")
            for x in v[:8 if k == "noindex" else 40]: print("  ", x)
    if "--json" in sys.argv:
        json.dump({"summary": summary, "issues": issues}, open(sys.argv[sys.argv.index("--json") + 1], "w"),
                  ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
