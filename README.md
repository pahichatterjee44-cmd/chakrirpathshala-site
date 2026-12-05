# চাকরির পাঠশালা — ওয়েবসাইট

লাইভ: https://chakrirpathshala.pages.dev (Cloudflare Pages, Direct Upload প্রজেক্ট — Cloudflare-এর সঙ্গে Git সরাসরি যুক্ত নয়)। `main`-এ push করলে GitHub Actions (`.github/workflows/deploy.yml`) `build.py` চালিয়ে wrangler দিয়ে সাইট তোলে, ২–৩ মিনিটে। এর জন্য রিপোর Settings → Secrets → Actions-এ `CLOUDFLARE_API_TOKEN` থাকতে হবে; না থাকলে Actions-এ "secret নেই" লেখা আসে আর সাইট বদলায় না।

- Cloudflare build command: `python3 build.py` · output: `dist` · কোনো প্যাকেজ লাগে না (শুধু Python stdlib)।
- `build.py` — সব পাতা বানায়: হোম, `/store/` (দোকান), `/notes/` (ফ্রি পড়া), `/free/`, `/about/`, sitemap.xml, feed.xml, robots.txt। দোকানের প্রোডাক্টের তালিকা `PRODUCTS`-এ (Topmate id, দাম, ফ্রি স্যাম্পলের id)। Topmate-এ এখনো Hidden প্রোডাক্টের id `HIDDEN`-এ রাখো — সেগুলোর বোতাম দোকানের মূল পাতায় যায়।
- `src/` — CSS, JS, ছবি, Google যাচাইয়ের ফাইল (মুছবে না)। `index.html`-এর `google-site-verification` meta ট্যাগও মুছবে না।
- `content/notes/<slug>.json` — একেকটা ফ্রি পড়ার পাতা। নতুন লেখা = নতুন JSON ফাইল যোগ করে push।

## নতুন ফ্রি লেখা যোগ করার নিয়ম (রোজের কাজের জন্য)

ফাইল: `content/notes/<ইংরেজি-ছোট-হাতের-slug>.json` (slug-এ শুধু a-z, 0-9, `-`; আগে থাকা slug আবার নয়)।

```json
{
 "slug": "same-as-file-name",
 "date": "YYYY-MM-DD",            // প্রকাশের তারিখ (IST)
 "order": 1,                      // একই দিনে একাধিক হলে ক্রম (ঐচ্ছিক)
 "cat": "clerk | ido | rail | police | gk | other",
 "exam": "WBPSC Clerkship · অঙ্ক",  // কার্ডের ছোট ট্যাগ
 "product_id": 2434076,           // এই বিষয়ের পেইড সেট (PRODUCTS-এ থাকা id) — না থাকলে null
 "free_id": 2434077,              // (তথ্যের জন্য)
 "title": "৬০ অক্ষরের কাছাকাছি, কীওয়ার্ড শুরুতে, বাংলায়",
 "desc": "১২০–১৬০ অক্ষরের বিবরণ — Google-এ এটা দেখায়",
 "intro": "২–৩ বাক্যের ভূমিকা (HTML চলবে: <b>)",
 "sections": [{"h": "শিরোনাম", "html": "<p>…</p> বা <div class=\"fbox\"><p>সূত্র</p></div> বা <ol class='rules'><li>…</li></ol> বা <table>"}],
 "examples": [{"q": "প্রশ্ন", "a": "ধাপে ধাপে সমাধান, উত্তর <b>…</b>"}],
 "quiz": [{"q": "প্রশ্ন", "o": ["ক","খ","গ","ঘ"], "a": 2, "e": "এক লাইনের ব্যাখ্যা"}]
}
```

নিয়ম: নিজের ভাষায় লেখা (কপি নয়); প্রতিটা অঙ্কের উত্তর Python দিয়ে মিলিয়ে নাও; `a` = সঠিক অপশনের ইনডেক্স (0–3), সঠিক উত্তর ক/খ/গ/ঘ-তে ছড়িয়ে রাখো; পরিবর্তনশীল তথ্য (তারিখ, পদ, প্রকল্প) অফিসিয়াল সূত্রে যাচাই, অনিশ্চিত হলে বাদ; "APEX" বা কোনো অফিসের নাম কোথাও নয়। Push-এর আগে `python3 build.py` চালিয়ে দেখে নাও কোনো error নেই।
