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

## রোজের কাজের তালিকা (৬ ডিসেম্বর ২০২৬ থেকে) — প্রতিদিন এগুলো সব

1. **কারেন্ট অ্যাফেয়ার্স ১০টা** — `cat: "ca"`, slug `current-affairs-YYYY-MM-DD`। আগের ২৪–৪৮ ঘণ্টার ১০টা খবর (জাতীয়, রাজ্য/পশ্চিমবঙ্গ, আন্তর্জাতিক, অর্থনীতি, প্রতিরক্ষা, খেলা, পুরস্কার, দিবস), প্রতিটা অন্তত দুটো আলাদা সূত্রে (PIB/newsonair/সরকারি সাইট আগে) মিলিয়ে, নিজের ভাষায়। সঙ্গে ৫টা MCQ।
2. **আজকের কুইজ** — `cat: "gk"`, slug `daily-gk-quiz-YYYY-MM-DD` (শুরুটা ঠিক `daily-gk-quiz` রাখো — `/quiz/` পাতা এটা খোঁজে)। ১০টা প্রশ্ন: আগের বছরের প্রশ্নের ধাঁচে মিশ্র জিকে (ইতিহাস, ভূগোল, বিজ্ঞান, সংবিধান, পশ্চিমবঙ্গ)।
3. **একটা নতুন জিকে অধ্যায়** — `cat: "gk"` + `"subject": "ইতিহাস | ভূগোল | পরিবেশ | বিজ্ঞান | সংবিধান | অর্থনীতি | পশ্চিমবঙ্গ"`। ভেতরে অন্তত একটা inline SVG ছবি/ফ্লোচার্ট `<div class="dgm"><svg …>…</svg></div>` (নমুনা: `content/notes/plassey-to-buxar-british-rule-bengal-flowchart.json`), "আগে যা এসেছে" অংশ, "এই অধ্যায় থেকে আর কী আসতে পারে" অংশ, ১০টা MCQ। বিষয় ঘুরিয়ে ঘুরিয়ে, একই বিষয় পরপর দুদিন নয়। মানানসই পেইড সেট থাকলে `product_id` দাও — প্রতিটা ফ্রি অধ্যায়ের শেষে পুরো পেইড সংকলনের দিকে টানবে।
4. **মাসের ১ তারিখে** — আগের মাসের এক্সক্লুসিভ মাসিক সংকলন `content/monthly/YYYY-MM.json` (নমুনা: `content/monthly/2026-11.json`; ঘর: month, desc, intro, sections[{h, items[{t,d}]}], quiz, sources[[নাম, url]])। ২০–৩০টা বাছাই খবর + গুরুত্বপূর্ণ দিবস + ১০টা কুইজ। `/current-affairs/YYYY-MM/`-এ নিজে থেকে তৈরি হয়।
5. **প্রতি রবিবার** — `pyq.py`-এর `EXAMS`-এ যেকোনো একটা পরীক্ষার পাতায় নতুন যাচাই করা তথ্য (সাম্প্রতিক নোটিস, কাট-অফ, প্যাটার্ন বদল) যোগ করো, সূত্রসহ। নিশ্চিত না হলে কিছু বদলাবে না।

শেষে `python3 build.py` → push → ৩ মিনিট পরে লাইভ পাতা খুলে মিলিয়ে নাও।

## জলছাপ (৬ ডিসে ২০২৬, মালিকের নির্দেশ: "ওয়েবসাইটে যা ছাড়বেন সবেতে চাকরির পাঠশালার ওয়াটারমার্ক")
- `build.py`-র `watermark()` প্রতিটা `<div class="dgm"><svg viewBox=…>` ছবি/ফ্লোচার্টের ভেতরে নিজে থেকে "চাকরির পাঠশালা" জলছাপ আর কোণে "© চাকরির পাঠশালা" বসায় — তাই নতুন ছবিতে সবসময় `viewBox` দেবে আর `class="dgm"`-এর ভেতরে রাখবে।
- `style.css`-এ পুরো পাতায় হালকা তির্যক "চাকরির পাঠশালা" (স্ক্রিনশট আর প্রিন্টেও থাকে) আর কুইজ-বাক্সের কোণে ©। এগুলো মুছবে না।
- ছবি (PNG/JPG) যোগ করলে আগে তাতে জলছাপ বসিয়ে নেবে।

## ভিজিটর গোনা আর Google (৬ ডিসে ২০২৬)
- Cloudflare Web Analytics (অ্যাকাউন্ট Pathshalachakrir@gmail.com, site tag cca124df3f8f4e1683bfff7b4ece863a): `build.py`-র `<head>`-এ beacon স্ক্রিপ্ট আছে — মুছবে না। সংখ্যা দেখা যায় dash.cloudflare.com → Web analytics-এ।
- Google Search Console: pahichatterjee44@gmail.com-এ যাচাই করা (ফাইল `src/google0715f95c1c913f65.html` — মুছবে না), sitemap.xml জমা দেওয়া।
- নিজের ডোমেন কিনলে Web Analytics-এ নতুন hostname আর Search Console-এ নতুন property যোগ করতে হবে।
