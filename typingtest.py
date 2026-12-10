# ইংরেজি টাইপিং প্র্যাকটিস — /typing/
# প্যারাগ্রাফ: content/typing/passages.txt (এক লাইনে একটা: শিরোনাম|লেখা, শুধু ASCII)। রোজ একটা, ১০ ডিসে ২০২৬ থেকে; তালিকা শেষ হলে আবার প্রথম থেকে।
# নতুন প্যারাগ্রাফ তালিকার শেষে যোগ করবে। পাতার HTML content/typing/page.html, CSS/JS src/assets/typing.css/.js (বদলালে নিচের V বাড়াও)।
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "content", "typing")
V = 1
FAQ = [
 ("WBPSC Clerkship-এ টাইপিং স্পিড কত লাগে?", "রাজ্য সরকারের নিয়মে কম্পিউটারে ইংরেজিতে মিনিটে অন্তত ২০ শব্দ, অথবা বাংলায় মিনিটে অন্তত ১০ শব্দ। কোন ভাষায় টাইপ করবেন, সেটা আবেদনের সময় বেছে নিতে হয়।"),
 ("টাইপিং টেস্টের নম্বর কি মেধাতালিকায় যোগ হয়?", "WBPSC Clerkship-এ এটা শুধু পাশ করার পরীক্ষা। মেধাতালিকা হয় পার্ট ১ আর পার্ট ২-এর নম্বর দিয়ে, তবে টাইপিংয়ে পাশ না করলে বাদ পড়তে হয়।"),
 ("এখানে প্র্যাকটিস করতে টাকা বা লগইন লাগে?", "না, পুরোটা ফ্রি, কোনো লগইন নেই।"),
 ("রোজ কি নতুন প্যারাগ্রাফ আসে?", "হ্যাঁ, তারিখ বদলালেই আজকের নতুন ইংরেজি প্যারাগ্রাফ আসে। আগের দিনেরগুলোও দেওয়া যায়।"),
]

def pages(head, header, FOOT, breadcrumb, tg_band):
    P = [l.strip().split("|", 1) for l in open(os.path.join(D, "passages.txt"), encoding="utf-8") if l.strip()]
    for p in P: assert len(p) == 2 and p[1].isascii(), "প্যারাগ্রাফে শিরোনাম|লেখা আর শুধু ASCII চাই: " + p[0]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    faq = '<section class="faq2"><h2>টাইপিং টেস্ট নিয়ে সাধারণ প্রশ্ন</h2>' + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in FAQ) + '<p>আরও: <a href="/mock/">ফ্রি মক টেস্ট</a> · <a href="/pyq/">পরীক্ষা বিশ্লেষণ</a> · <a href="/quiz/">আজকের কুইজ</a></p></section>'
    body = open(os.path.join(D, "page.html"), encoding="utf-8").read().replace("<!--FAQ-->", faq)
    h = head("ইংরেজি টাইপিং প্র্যাকটিস ও স্পিড টেস্ট (ফ্রি) | চাকরির পাঠশালা",
             "ফ্রি ইংরেজি টাইপিং টেস্ট, বাংলায় বোঝানো। রোজ নতুন প্যারাগ্রাফ, ১–১০ মিনিটের টাইমার, WPM স্পিড, ভুল শব্দের তালিকা। WBPSC Clerkship-এর প্রস্তুতি।",
             "/typing/", [breadcrumb([("হোম", "/"), ("টাইপিং প্র্যাকটিস", "/typing/")]), ld])
    h = h.replace('</head>', f'<link href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">\n<link rel="stylesheet" href="/assets/typing.css?v={V}">\n</head>', 1)
    data = json.dumps(P, ensure_ascii=True).replace("<", "\\u003c")
    return {"typing/index.html": h + header("/typing/") + f'<div class="typ">\n{body}</div>\n<script>window.TYPING_P={data}</script>\n<script src="/assets/typing.js?v={V}"></script>\n' + tg_band() + FOOT}
