#!/usr/bin/env python3
"""Build the চাকরির পাঠশালা static site into ./dist"""
import json, os, re, shutil, sys, datetime

BASE = os.environ.get("BASE", "https://chakrirpathshala.in").rstrip("/")
STORE = "https://topmate.io/chakrirpathshala"
TG = "https://t.me/ChakrirPathshalaWB"
WA = "https://wa.me/916295603204?text=%E0%A6%86%E0%A6%AE%E0%A6%BF%20%E0%A6%AB%E0%A7%8D%E0%A6%B0%E0%A6%BF%20%E0%A6%A8%E0%A7%8B%E0%A6%9F%20%E0%A6%9A%E0%A6%BE%E0%A6%87"
YT = "https://www.youtube.com/@ChakrirPathshalaWB"
BLOG = "https://chakrirpathshala.blogspot.com"
TODAY = datetime.date.today().isoformat()
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")

# Products that are already visible on Topmate get their own link; the rest open the store.
HIDDEN = {2492327, 2492335, 2499600, 2499604}  # ২৯.১২.২০২৬: NTPC (UG) ইতিহাস PYQ; ১.১.২০২৭: NTPC (UG) ভূগোল PYQ — Topmate-এ মালিকানার টিকের অপেক্ষায় Hidden

DIRECT = {2448846: "/assets/brahma/ChakrirPathshala_Brahmastra_Polity_Free_Sample.pdf", 2448833: "/assets/brahma/ChakrirPathshala_Brahmastra_Geography_Free_Sample.pdf"}

def FATTR(p):
    return "download" if p["id"] in DIRECT else 'target="_blank" rel="noopener"'

def link(pid):
    return STORE if pid in HIDDEN else f"{STORE}/{pid}"

BN = "০১২৩৪৫৬৭৮৯"
def bn(n): return "".join(BN[int(c)] if c.isdigit() else c for c in str(n))

# cat: clerk / ido / rail
PRODUCTS = [
    dict(id=2448725, free=2448722, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 কম্পিউটার — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Computer.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448744, free=2448742, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 পরিবেশ — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Environment.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448768, free=2448765, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 শিল্প ও সংস্কৃতি — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/ArtCulture.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448782, free=2448780, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 স্ট্যাটিক জিকে — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/StaticGK.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448805, free=2448804, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 ইতিহাস — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/History.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448833, free=2448832, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 ভূগোল — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Geography.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448846, free=2448843, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 সংবিধান — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Polity.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448858, free=2448856, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 অর্থনীতি — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Economy.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448867, free=2448866, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 বিজ্ঞান — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/Science.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2448878, free=2448876, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 পশ্চিমবঙ্গ — সম্পূর্ণ সেট (পার্ট ১–৫)", img="/assets/brahma/WestBengal.webp",
         pts=["৫০০০টি সাজেস্টিভ প্রশ্ন, উত্তরমালাসহ", "বিশ্লেষণ + নোট + আগের বছরের আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2449602, free=2449600, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 অঙ্ক (সম্পূর্ণ সিলেবাস) — পার্ট ১–৫", img="/assets/brahma/Math.webp",
         pts=["৫০০০টি সাজেস্টিভ অঙ্ক, সমাধানসহ উত্তরমালা", "রেল সিলেবাসের ১৯ অধ্যায় + ২৬৭টি আসল প্রশ্ন (রেল, WBCS, ক্লার্কশিপ)", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2449876, free=2449872, cat="brahma", exam="ব্রহ্মাস্ত্র · WBCS · WBP · Clerkship · SSC · রেল", title="🔥 রিজনিং (সম্পূর্ণ সিলেবাস) — পার্ট ১–৫", img="/assets/brahma/Reasoning.webp",
         pts=["৫০০০টি সাজেস্টিভ রিজনিং প্রশ্ন, সমাধানসহ উত্তরমালা", "রেল সিলেবাসের ২০ অধ্যায় + NTPC-র নতুন সারণি-প্যাটার্ন + রেলের ২২১টি আসল প্রশ্ন", "চাইলে প্রতিটি পার্ট আলাদা ₹৪৯"], price=199, badge="নতুন"),
    dict(id=2441630, free=None, cat="clerk", exam="WBPSC Clerkship (Part-I)", title="🔥 মেগা প্যাক — ৫টা PDF একসঙ্গে (১০০০+ প্রশ্ন, আসল PYQ, মক সেট)",
         pts=["অঙ্কের PYQ + ৫০০ অঙ্ক + ৫০০ ইংরেজি + ৫ মক + সময় ও কার্য", "সব প্রশ্নের উত্তর ও ব্যাখ্যা", "আলাদা কিনলে ₹২৭৫"], price=149, badge="মেগা"),
    dict(id=2448503, free=2448512, cat="clerk", exam="WBPSC Clerkship · সাধারণ জ্ঞান", title="সাধারণ জ্ঞান — আসল প্রশ্ন (PYQ): ৭৩টি, উত্তর ও ব্যাখ্যাসহ",
         pts=["সেশন I ও II-এর ৭৩টি আসল প্রশ্ন, ৯টা উপ-বিষয়ে", "প্রতিটার সেশন, তারিখ ও প্রশ্ন নম্বর", "চূড়ান্ত উত্তরমালায় মেলানো + রিভিশন পাতা"], price=49, badge="নতুন"),
    dict(id=2474397, free=2474411, cat="clerk", exam="WBPSC Clerkship · ইংরেজি", title="ইংরেজি — আসল প্রশ্ন (PYQ), ৪ সেশন: ১১৮টি, ব্যাখ্যাসহ",
         pts=["১৬–১৭ নভেম্বর ২০২৪-এর চার সেশনের ১১৮টি আসল প্রশ্ন, ৮টা উপ-বিষয়ে", "কমিশনের চূড়ান্ত উত্তরমালায় মেলানো, বাংলা ব্যাখ্যা", "কোন উপ-বিষয় থেকে কতগুলো + ২০ তথ্যের রিভিশন"], price=49, badge="নতুন"),
    dict(id=2466218, free=2466227, cat="clerk", exam="WBPSC Clerkship · সাধারণ জ্ঞান", title="সাধারণ জ্ঞান — আসল প্রশ্ন (PYQ), সেশন III ও IV: ৭৮টি, ব্যাখ্যাসহ",
         pts=["১৭ নভেম্বর ২০২৪-এর দুই সেশনের ৭৮টি আসল প্রশ্ন, ৮টা উপ-বিষয়ে", "কমিশনের চূড়ান্ত উত্তরমালায় মেলানো", "বদলে যাওয়া তথ্যে \"এখন…\" নোট + ২০ তথ্যের রিভিশন"], price=49, badge="নতুন"),
    dict(id=2460613, free=2460616, cat="clerk", exam="WBPSC Clerkship · অঙ্ক ২০১৯", title="পাটিগণিত ২০১৯ — আসল প্রশ্ন (PYQ): ৬০টি অঙ্ক, সমাধানসহ",
         pts=["২৫ জানু ২০২০-র দুই শিফটের ৬০টি আসল অঙ্ক", "প্রতিটার শিফট ও প্রশ্ন নম্বর, ধাপে ধাপে সমাধান", "২৭ জোড়া একই ছাঁচ + সূত্র ও রিভিশন পাতা"], price=49, badge="নতুন"),
    dict(id=2441623, free=2441624, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="পাটিগণিত — আসল প্রশ্ন (PYQ): ৮৮টি অঙ্ক, সমাধানসহ",
         pts=["৮৮টি আসল প্রশ্ন, ৯টা উপ-বিষয়ে সাজানো", "প্রতিটার সেশন, তারিখ ও প্রশ্ন নম্বর", "সূত্রের তালিকা + রিভিশন পাতা"], price=49, badge="নতুন"),
    dict(id=2441626, free=2447480, cat="clerk", exam="WBPSC Clerkship · ইংরেজি", title="ইংরেজি — ৫০০টি সাজেস্টিভ প্রশ্ন (৫৭টি আসল PYQ সহ)",
         pts=["১৭টা অধ্যায়ে ৫০০ প্রশ্ন, ৪৪ পাতা", "২০০৯, ২০১৯, ২০২৪-এর ৫৭টি আসল প্রশ্ন", "বাংলায় উত্তর ও ব্যাখ্যা"], price=49, badge="নতুন"),
    dict(id=2440304, free=None, cat="clerk", exam="WBPSC Clerkship (Part-I)", title="মক টেস্ট — ৫ সেটের বান্ডেল (৩১৬ MCQ + উত্তর ও ব্যাখ্যা)",
         pts=["৫টা পূর্ণ মক, এক PDF-এ ৮৯ পাতা", "প্রতিটা প্রশ্নের ব্যাখ্যা", "আসল পরীক্ষার ধাঁচে"], price=99, badge="সেরা দাম"),
    dict(id=2434826, free=2434834, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="পাটিগণিত — ৫০০টি সাজেস্টিভ প্রশ্ন (সমাধানসহ)",
         pts=["৫০০টি MCQ", "প্রতিটার উত্তর ও সমাধান", "সব অধ্যায় একসঙ্গে"], price=49),
    dict(id=2428667, free=2428679, cat="clerk", exam="WBPSC Clerkship (Part-I)", title="শেষ ১ মাসের প্ল্যান + সম্পূর্ণ রিভিশন নোটস",
         pts=["২৭ পাতার রিভিশন নোট", "দিন-ধরে পড়ার পরিকল্পনা", "সব বিষয়ের সারসংক্ষেপ"], price=29, badge="জনপ্রিয়"),
    dict(id=2430282, free=2430283, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="অংশীদারি কারবার (Partnership)",
         pts=["১৬ পাতার বাংলা নোট", "৬০টি MCQ, উত্তরসহ", "শর্টকাট ও সূত্র"], price=29),
    dict(id=2434072, free=2434075, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="বাট্টা (Discount) — সত্য ও মহাজনী বাট্টাসহ",
         pts=["১৭ পাতা, ৩৬টি সমাধান করা উদাহরণ", "৬০টি MCQ", "ধারাবাহিক ছাড় ও অফারের অঙ্ক"], price=29),
    dict(id=2434076, free=2434077, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="সুদকষা — সরল ও চক্রবৃদ্ধি সুদ",
         pts=["১৯ পাতা, ২৫টি সমাধান করা উদাহরণ", "৬৪টি MCQ", "কিস্তি, CI−SI, বৃদ্ধি ও অবচয়"], price=29),
    dict(id=2434108, free=2434119, cat="clerk", exam="WBPSC Clerkship · রিজনিং", title="ঘড়ি ও ক্যালেন্ডার (Clock & Calendar)",
         pts=["১৮ পাতা, ২৪টি সমাধান করা উদাহরণ", "৬৪টি MCQ", "কোণের সূত্র, বিজোড় দিন, আয়নার ঘড়ি"], price=29),
    dict(id=2438538, free=2438546, cat="clerk", exam="WBPSC Clerkship · ইংরেজি", title="Subject-Verb Agreement ও Error Spotting",
         pts=["১৬ পাতা, ১২টি নিয়ম বাংলায়", "৬৪টি MCQ", "ভুল খোঁজার প্রশ্নের কৌশল"], price=29),
    dict(id=2438548, free=2438550, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="মিশ্রণ ও অ্যালিগেশন (Mixture & Alligation)",
         pts=["১৭ পাতা, ৪৫+ সমাধান করা উদাহরণ", "৬৪টি MCQ", "আড়াআড়ি নিয়ম, বারবার প্রতিস্থাপন"], price=29),
    dict(id=2453659, free=2453665, cat="clerk", exam="WBPSC Clerkship · WBP/KP · রেল · অঙ্ক", title="লাভ-ক্ষতি (Profit & Loss) — ছাড়, ভুল ওজন, শর্টকাটসহ",
         pts=["১৭ পাতার নোট, ২৩টি সমাধান করা উদাহরণ", "৬৪টি MCQ — উত্তর ও ব্যাখ্যাসহ", "৪টি পরীক্ষার ফাঁদ + রিভিশন বক্স"], price=29, badge="নতুন"),
    dict(id=2451891, free=2451899, cat="clerk", exam="WBPSC Clerkship · WBP/KP · রেল · অঙ্ক", title="সময়-দূরত্ব, ট্রেন ও নৌকা-স্রোত",
         pts=["১৬ পাতার PDF, ৯টা অধ্যায়, ২৩টা সমাধান করা উদাহরণ", "৬৪টি MCQ, উত্তর ও ব্যাখ্যাসহ", "খুঁটি-প্ল্যাটফর্ম ও নৌকার শর্টকাট, সব সূত্র এক পাতায়"], price=29, badge="নতুন"),
    dict(id=2440171, free=2440176, cat="clerk", exam="WBPSC Clerkship · অঙ্ক", title="সময় ও কার্য, নল ও চৌবাচ্চা",
         pts=["বাংলায় সম্পূর্ণ নোট", "৬৪টি MCQ", "LCM পদ্ধতির শর্টকাট"], price=29),
    dict(id=2448020, free=2447454, cat="ido", exam="WBPSC IDO", title="🔥 সম্পূর্ণ প্যাক — Part 1 থেকে 9 একসঙ্গে",
         pts=["৯টা PDF, নোট + ১০৭৬টি MCQ", "আলাদা কিনলে ₹২৬১", "উত্তর ও ব্যাখ্যাসহ"], price=99, badge="সাশ্রয়"),
    dict(id=2428612, free=2443721, cat="ido", exam="WBPSC IDO", title="Part 1: শিল্প নিরাপত্তা (Industrial Safety)",
         pts=["বিস্তারিত বাংলা নোট", "১১৭টি MCQ", "আইন ও নিরাপত্তা ব্যবস্থা"], price=29),
    dict(id=2443695, free=2443705, cat="ido", exam="WBPSC IDO", title="Part 2: অগ্নি নিরাপত্তা, PPE ও শিল্প সুরক্ষা",
         pts=["২০ পাতার নোট", "১৪৭টি MCQ", "আগুনের শ্রেণি, PPE, বৈদ্যুতিক ও রাসায়নিক নিরাপত্তা"], price=29, badge="নতুন"),
    dict(id=2443711, free=2443723, cat="ido", exam="WBPSC IDO", title="Part 3: দূষণ নিয়ন্ত্রণ ও বর্জ্য ব্যবস্থাপনা",
         pts=["১৬ পাতার নোট", "১৩১টি MCQ", "NAAQS, CPCB শ্রেণি, বর্জ্য-বিধি ও পরিবেশ আইন"], price=29, badge="নতুন"),
    dict(id=2440221, free=2440230, cat="ido", exam="WBPSC IDO", title="Part 4: পরিবেশ, বাস্তুতন্ত্র ও জলবায়ু পরিবর্তন",
         pts=["১৬ পাতার নোট", "১৫৫টি MCQ", "জলবায়ু চুক্তি ও পরিবেশ আইন"], price=29),
    dict(id=2443712, free=2443724, cat="ido", exam="WBPSC IDO", title="Part 5: টেকসই উন্নয়ন ও শক্তি সংরক্ষণ",
         pts=["১৫ পাতার নোট", "১০১টি MCQ", "SDG, Energy Conservation Act, BEE, PAT"], price=29, badge="নতুন"),
    dict(id=2443714, free=2443725, cat="ido", exam="WBPSC IDO", title="Part 6: পুনর্নবীকরণযোগ্য শক্তি",
         pts=["১৫ পাতার নোট", "১১২টি MCQ", "সৌর, বায়ু, জলবিদ্যুৎ, জৈবভর — ভারত ও পশ্চিমবঙ্গ"], price=29, badge="নতুন"),
    dict(id=2443715, free=2443728, cat="ido", exam="WBPSC IDO", title="Part 7: পশ্চিমবঙ্গের অর্থনৈতিক ভূগোল ও প্রধান শিল্প",
         pts=["১৩ পাতার নোট", "১০০টি MCQ", "পাট, চা, ইস্পাত, শিল্পাঞ্চল, GSDP"], price=29, badge="নতুন"),
    dict(id=2443717, free=2443731, cat="ido", exam="WBPSC IDO", title="Part 8: পশ্চিমবঙ্গের শিল্প পরিকাঠামো ও MSME",
         pts=["১৪ পাতার নোট", "১১৩টি MCQ", "বন্দর, করিডর, শিল্প পার্ক, MSME প্রকল্প"], price=29, badge="নতুন"),
    dict(id=2447468, free=2447454, cat="ido", exam="WBPSC IDO", title="Part 9: শিল্পনীতি ও রাজ্য সরকারের উন্নয়ন উদ্যোগ (শেষ পার্ট)",
         pts=["১৩ পাতার নোট", "১০০টি MCQ", "শিল্পনীতি ১৯৪৮–১৯৯১, PLI, পশ্চিমবঙ্গের বিনিয়োগ নীতি ২০২৬"], price=29, badge="নতুন"),
    dict(id=2450231, free=2450243, cat="clerk", exam="WBPSC Clerkship · WBP/KP · Food SI · পলিটি", title="পঞ্চায়েতি রাজ — ভারত ও পশ্চিমবঙ্গ (৭৩তম সংশোধনী, গ্রাম সংসদ)",
         pts=["১৮ পাতার বাংলা নোট, ১০টা অধ্যায়", "৬৪টি MCQ, উত্তর ও ব্যাখ্যাসহ", "প্রধান-সভাপতি-সভাধিপতি, ২৪৩–২৪৩O সারণি"], price=29, badge="নতুন"),
    dict(id=2446677, free=2446681, cat="police", exam="WBP/KP কনস্টেবল · WBPSC · পশ্চিমবঙ্গ GK", title="পশ্চিমবঙ্গের লোকসংস্কৃতি — লোকনৃত্য, হস্তশিল্প, মেলা ও GI ট্যাগ",
         pts=["১৯ পাতার বাংলা নোট, ১১টা অধ্যায়", "৭৯টি MCQ, উত্তর ও ব্যাখ্যাসহ", "জেলা ধরে এক নজরে + ২০২৫-এর নতুন GI"], price=29, badge="নতুন"),
    dict(id=2451105, free=None, cat="rail", exam="রেল Group D · ALP · Technician · RPF · বিজ্ঞান", title="🔥 বিজ্ঞান নিউমেরিক্যাল ১০০০ — ওয়ান-স্টপ PDF বই", img="/assets/books/sci1000.webp",
         pts=["১৫৮টি আসল PYQ + ৮৪২টি PYQ-ধাঁচ ও সম্ভাব্য প্রশ্ন", "প্রতিটা অঙ্কের ধাপে ধাপে বাংলা সমাধান", "১৫ অধ্যায়ের সূত্র, PYQ বিশ্লেষণ, ১১৪ পাতা"], price=99, badge="নতুন"),
    dict(id=2499600, free=2499604, cat="rail", exam="RRB NTPC (UG) · ভূগোল", title="ভূগোল — আসল প্রশ্ন (PYQ), জুন ২০২৬-এর ২৩ শিফট: ১১০টি",
         pts=["তারিখ, শিফট ও প্রশ্ন নম্বরসহ ১১০টি আসল প্রশ্ন", "৭টি উপ-বিষয়ে সাজানো · সব উত্তর ও ব্যাখ্যা · ১৯ পাতা", "কোন উপ-বিষয় বেশি আসে ও ২০টি রিভিশন তথ্য"], price=49, badge="নতুন"),
    dict(id=2492327, free=2492335, cat="rail", exam="RRB NTPC (UG) · ইতিহাস", title="ইতিহাস — আসল প্রশ্ন (PYQ), জুন ২০২৬-এর ২৩ শিফট: ১৩১টি",
         pts=["তারিখ, শিফট ও প্রশ্ন নম্বরসহ ১৩১টি আসল প্রশ্ন", "সব উত্তর ও ব্যাখ্যা · ২০ পাতা", "কোন অংশ বারবার আসে ও ২০টি রিভিশন তথ্য"], price=49, badge="নতুন"),
    dict(id=2481878, free=2481886, cat="rail", exam="RRB NTPC · সংবিধান ও রাজব্যবস্থা", title="ভারতের সংবিধান — আসল প্রশ্ন (PYQ) ২০২০–২০২৬: ৭৪টি",
         pts=["পরীক্ষার তারিখ ও শিফটসহ ৭৪টি আসল প্রশ্ন", "সব উত্তর ও ব্যাখ্যা · ১৪ পাতা", "বারবার আসা বিষয় ও ২০টি রিভিশন তথ্য"], price=49, badge="নতুন"),
    dict(id=2444711, free=2444714, cat="rail", exam="রেল Group D · NTPC · WBP/KP · বিজ্ঞান", title="ধাতু, আকরিক ও সংকর ধাতু (Metals, Ores & Alloys)",
         pts=["২২ পাতার বাংলা নোট, ১০টা অধ্যায়", "৭৬টি MCQ, উত্তর ও ব্যাখ্যাসহ", "আকরিকের সারণি, থার্মিট, ২০টা সংকর ধাতু"], price=29, badge="নতুন"),
    dict(id=2443694, free=2443703, cat="clerk", exam="WBPSC Clerkship · ইংরেজি", title="সঠিক প্রিপোজিশন (Appropriate Preposition) ও Error Spotting",
         pts=["১৯ পাতার বাংলা নোট", "৬৪টি MCQ, উত্তরসহ", "৭০+ নির্দিষ্ট জোড়া"], price=29, badge="নতুন"),
    dict(id=2427095, free=None, cat="rail", exam="রেল গ্রুপ-D ও NTPC", title="বিজ্ঞান — সেট ১ (১০০ MCQ)",
         pts=["১০০টি বাছাই করা প্রশ্ন", "উত্তর ও ব্যাখ্যা", "পদার্থ, রসায়ন, জীবন বিজ্ঞান"], price=19),
    dict(id=2440296, free=2440289, cat="police", exam="WBP / KP কনস্টেবল", title="⭐ সম্পূর্ণ কিট — রোডম্যাপ + ইন্টারভিউ + ডকুমেন্ট চেকলিস্ট",
         pts=["৩টে PDF একসঙ্গে (১৯ পাতা)", "আলাদা কিনলে ₹১২৭", "লিখিত, PET, ইন্টারভিউ — সব ধাপ"], price=79, badge="কম্বো"),
    dict(id=2440294, free=None, cat="police", exam="WBP / KP কনস্টেবল", title="৯০ দিনের প্রস্তুতি রোডম্যাপ (লিখিত + PET + ইন্টারভিউ)",
         pts=["সপ্তাহ ধরে কী পড়বেন", "দৌড়ের প্রস্তুতির পরিকল্পনা", "ইন্টারভিউয়ের আগের কাজ"], price=49),
    dict(id=2440279, free=2440289, cat="police", exam="WBP / KP কনস্টেবল", title="ইন্টারভিউ প্রশ্নব্যাংক — ১২০ প্রশ্ন + উত্তরের ধরন",
         pts=["১২০টা সম্ভাব্য প্রশ্ন", "নমুনা উত্তর", "পরিস্থিতির প্রশ্ন"], price=49),
    dict(id=2440291, free=None, cat="police", exam="WBP/KP ও রেল (RRB)", title="ডকুমেন্ট ভেরিফিকেশন চেকলিস্ট",
         pts=["টিক দিয়ে মিলিয়ে নেওয়ার তালিকা", "কোনো নথি বাদ যাবে না", "পুলিশ ও রেল দুটোর জন্য"], price=29),
    dict(id=2440297, free=None, cat="other", exam="সব চাকরির জন্য", title="সরকারি চাকরির বায়োডাটা (বাংলা) + Resume (English) — Word টেমপ্লেট",
         pts=["এডিট করার মতো Word ফাইল", "বাংলা ও ইংরেজি দুটোই", "ভর্তি করে সঙ্গে সঙ্গে প্রিন্ট"], price=29),
]
TOTAL_MCQ = 64+76+64+60+60+64+64+64+64+64+117+155+100+500+316+88+500
N_PAID = len(PRODUCTS)
N_FREE = len({p["free"] for p in PRODUCTS if p["free"]})

import unicodedata as _ud
SUFFIX = " | চাকরির পাঠশালা"
def vis(t):
    """দেখা-যাওয়া অক্ষর (বাংলার হসন্ত/উ-কার ইত্যাদি Mn বাদ) — Google শিরোনাম কাটে পিক্সেলে।"""
    return sum(1 for c in t if _ud.category(c) != "Mn")
def seo_title(t):
    """SEO (৮ ডিসে ২০২৬): শিরোনাম লম্বা হলে শেষের ব্র্যান্ড নাম বাদ — Google নিজেই সাইটের নাম আলাদা দেখায়,
    আর লম্বা শিরোনামে দরকারি কথাটা কেটে যায়। ছোট শিরোনামে ব্র্যান্ড থাকে।"""
    if t.endswith(SUFFIX) and vis(t) > 62: return t[:-len(SUFFIX)]
    return t

def trim_title(t, n=62):
    """লম্বা তারিখওয়ালা শিরোনামের শেষের অংশ (কমা/ও ধরে) বাদ দিয়ে Google-এর জন্য ছোট করা; পাতার h1 পুরোটাই থাকে।"""
    while vis(t) > n:
        i = max(t.rfind(", "), t.rfind(" ও "))
        if i < 0 or i < t.find(" — "): break
        t = t[:i]
    return t

def head(title, desc, path, extra_ld=None, og_type="website"):
    url = BASE + path
    title = seo_title(title)
    ld = [{
        "@context": "https://schema.org", "@type": "Organization", "name": "চাকরির পাঠশালা",
        "alternateName": "Chakrir Pathshala", "url": BASE + "/", "logo": BASE + "/assets/logo-512.png",
        "sameAs": [TG, YT, BLOG, STORE]}]
    if extra_ld: ld += extra_ld
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0b1533">
<meta name="google-site-verification" content="1vyGnRssPlPSw2D2Egmm0GjKCkDaRSXvE35PUDnJYVc">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="bn_IN">
<meta property="og:site_name" content="চাকরির পাঠশালা">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/logo-512.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="চাকরির পাঠশালা — ফ্রি পড়া" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=12">
{lds}
<!-- Cloudflare Web Analytics (ভিজিটর গোনা — মুছবে না) --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "f59d1d53ddcd4371986d5fc4716a10a1"}}'></script>
</head>
<body>
<a class="skip" href="#main">মূল লেখায় যান</a>
<div class="progress" aria-hidden="true"></div>
<div class="strip">🎁 প্রতিটা নোটের ফ্রি স্যাম্পল PDF — <a href="/free/">এখনই নামান</a> · পুরো সেট ₹১৯ থেকে</div>
"""

# রোজের অনুপ্রেরণা — নিজেদের লেখা লাইন (৮ ডিসে ২০২৬, মালিক: "সব জায়গায় মোটিভেশন থাকুক")। তারিখ ধরে রোজ বদলায়।
MOTIV = [
 "রোজ ৩০টা প্রশ্ন — এক মাসে ৯০০। ছোট অভ্যাসই বড় ফল আনে।",
 "আজ যে টপিকটা কঠিন লাগছে, সেটাই কাল পরীক্ষায় আপনাকে এগিয়ে রাখবে।",
 "ভুল উত্তর লজ্জার নয় — ভুল থেকে না শেখাটাই আসল ক্ষতি।",
 "সিলেবাস শেষ করার চেয়ে রিভিশন বেশি নম্বর আনে। আজ একবার পুরনো পড়া ঝালিয়ে নিন।",
 "অন্যের সঙ্গে নয়, গতকালের নিজের সঙ্গে তুলনা করুন।",
 "দিনে এক ঘণ্টা মন দিয়ে পড়া, পাঁচ ঘণ্টা অন্যমনস্ক পড়ার চেয়ে ভালো।",
 "আগের বছরের প্রশ্নই পরীক্ষকের মন বোঝার সবচেয়ে সোজা রাস্তা।",
 "চাকরি পাওয়া মানুষেরাও একদিন আপনার জায়গায় বসে ভয় পেয়েছিলেন। থামেননি — এটাই পার্থক্য।",
 "মক টেস্টে কম নম্বর মানে এখনো সময় আছে শোধরানোর।",
 "আজকের কুইজটা দিয়ে দিন — পাঁচ মিনিট, কিন্তু মনে থাকবে অনেক দিন।",
 "ফোন সরিয়ে রেখে ২৫ মিনিট পড়ুন, তারপর ৫ মিনিট বিরতি। আজ চারবার।",
 "কঠিন অঙ্ক আগে সূত্রে ভাঙুন, তারপর ধাপে ধাপে — ভয়টা অর্ধেক হয়ে যাবে।",
 "প্রতিদিনের কারেন্ট অ্যাফেয়ার্স জমিয়ে রাখলে পরীক্ষার আগের রাত শান্ত থাকে।",
 "পরিবারের মুখে হাসি ফোটানোর স্বপ্নটা মনে রাখুন — ক্লান্তি কমে যাবে।",
 "যা পড়লেন, কাউকে বুঝিয়ে বলুন — তবেই বুঝবেন সত্যি শিখেছেন কিনা।",
 "একটা খাতায় শুধু নিজের ভুলগুলো লিখুন। পরীক্ষার আগে ওই খাতাই সবচেয়ে দামি।",
 "ঘুম কম করে পড়া নয় — ভালো ঘুমও প্রস্তুতির অংশ।",
 "প্রথমবারে না হলে দ্বিতীয়বারে হবে। প্রস্তুতি কখনো বৃথা যায় না।",
 "আজ শুধু একটা নতুন জিনিস শিখুন। বছরে ৩৬৫টা হয়ে যাবে।",
 "সময় মেপে প্রশ্ন করার অভ্যাস করুন — পরীক্ষার হলে ঘড়িই সবচেয়ে বড় প্রতিপক্ষ।",
 "নিজের দুর্বল বিষয়টা এড়িয়ে যাবেন না, ওখানেই সবচেয়ে বেশি নম্বর লুকিয়ে আছে।",
 "সাফল্য রাতারাতি আসে না, কিন্তু রোজের চেষ্টায় একদিন ঠিকই আসে।",
 "আজ যতটুকু পড়লেন, তার জন্য নিজেকে একটু বাহবা দিন। কাল আরেকটু বেশি।",
 "প্রশ্ন পড়ে আগে বাদ দেওয়ার মতো অপশনগুলো কাটুন — আধা কাজ ওখানেই।",
 "মন খারাপের দিনে অন্তত ১০টা MCQ করুন। ধারাবাহিকতা ভাঙবেন না।",
 "চাকরির পরীক্ষা ম্যারাথন — দ্রুত নয়, থেমে না থাকাই জয়।",
 "পড়ার টেবিলে বসার আগে ঠিক করুন আজ কী শেষ করবেন। লক্ষ্য ছোট, কিন্তু স্পষ্ট।",
 "যে প্রশ্ন বারবার ভুল হয়, সেটা আজ আরেকবার করুন।",
 "আপনার স্বপ্নের চাকরির নামটা কাগজে লিখে টেবিলের সামনে রাখুন।",
 "আজকের পরিশ্রম কালকের আত্মবিশ্বাস।",
 "আজ বই খুলতে ইচ্ছে না করলে শুধু পাঁচ মিনিটের জন্য খুলুন। শুরুটাই আসল বাধা।",
 "নেগেটিভ মার্কিং মানে ভয় নয় — কোনটা ছাড়তে হবে সেটা জানাও প্রস্তুতি।",
 "সারণি, সাল আর সূত্র রোজ একবার চোখ বোলান। মুখস্থ নয়, চেনা হয়ে যাক।",
 "যে ফর্মটা ভরেছেন, তার পরীক্ষার দিনটা ক্যালেন্ডারে দাগান। তারিখ চোখের সামনে থাকলে পড়াও এগোয়।",
 "এক নম্বরের জন্য যাঁরা আটকে যান, তাঁরাই জানেন একটা প্রশ্নের দাম। আজ একটা বেশি করুন।",
 "পরীক্ষার আগের সপ্তাহে নতুন বই নয় — যা পড়েছেন, সেটাই আরেকবার।",
 "একটা ভুল আজ ধরা পড়লে পরীক্ষার হলে একটা নম্বর বেঁচে গেল।",
 "শীতের সকালে কম্বল ছেড়ে ওঠা কঠিন, কিন্তু ওই আধ ঘণ্টাই আপনাকে এগিয়ে দেয়।",
 "অঙ্ক আটকে গেলে দাগ দিয়ে এগিয়ে যান — একটা প্রশ্ন যেন দশটার সময় না খায়।",
 "আপনি যতটা ভাবছেন, তার চেয়ে অনেকটা বেশি পথ এসে গেছেন।",
]
def motiv_line():
    d = datetime.date.today()
    return MOTIV[d.toordinal() % len(MOTIV)]

def header(active):
    items = [("/", "হোম"), ("/search/", '🔍<span class="nt"> খুঁজুন</span>'), ("/daily/", "📅 আজকের ১০"), ("/mock/", "🎯 মক টেস্ট"), ("/current-affairs/", "কারেন্ট অ্যাফেয়ার্স"), ("/practice/", "অধ্যায় টেস্ট"), ("/quiz/", "কুইজ"), ("/gk/", "জিকে"), ("/pyq/", "পরীক্ষা বিশ্লেষণ"), ("/map/", "🗺️ ম্যাপ"), ("/games/", "🎮 গেম"), ("/typing/", "⌨️ টাইপিং"), ("/tools/", "🧰 টুল"), ("/jobs/", "চাকরির খবর"), ("/store/", "নোটের দোকান")]
    a = "".join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in items)
    return f"""<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="চাকরির পাঠশালা — হোম"><span class="mark">📚</span>চাকরির পাঠশালা</a>
<button class="burger" aria-label="মেনু" aria-expanded="false">☰</button>
<nav class="nav" aria-label="প্রধান মেনু">{a}<a class="cta wa" href="{WA}" target="_blank" rel="noopener">WhatsApp-এ ফ্রি নোট</a><a class="cta" href="{TG}" target="_blank" rel="noopener">Telegram-এ যোগ দিন</a></nav>
</div></header>
<div class="motiv" role="note"><div class="wrap"><span class="mi">💪</span><b>আজকের অনুপ্রেরণা:</b> {motiv_line()}</div></div>
<main id="main">
"""

FOOT = f"""</main>
<footer class="ftr"><div class="wrap">
<div class="cols">
<div><a class="logo" href="/"><span class="mark">📚</span>চাকরির পাঠশালা</a>
<p>পশ্চিমবঙ্গ সরকার ও রেলের চাকরির পরীক্ষার জন্য সহজ বাংলায় নোট আর MCQ — কম দামে, ফ্রি স্যাম্পলসহ।</p></div>
<div><h4>পাতা</h4><a href="/">হোম</a><a href="/store/">নোটের দোকান</a><a href="/notes/">ফ্রি পড়া ও MCQ</a><a href="/current-affairs/">কারেন্ট অ্যাফেয়ার্স</a><a href="/jobs/">চাকরির খবর</a><a href="/quiz/">আজকের কুইজ</a><a href="/gk/">ছবি দিয়ে জিকে</a><a href="/pyq/">পরীক্ষা বিশ্লেষণ</a><a href="/games/">ফ্রি গেম</a><a href="/typing/">টাইপিং প্র্যাকটিস</a><a href="/tools/">ফ্রি টুল ও ক্যালকুলেটর</a><a href="/exam-calendar/">পরীক্ষার ক্যালেন্ডার</a><a href="/clerkship-part-2/">Clerkship পার্ট ২ অনুশীলন</a><a href="/map/">ম্যাপ স্টাডি</a><a href="/current-affairs/monthly/">মাসিক কারেন্ট অ্যাফেয়ার্স</a><a href="/free/">ফ্রি PDF</a><a href="/about/">আমাদের কথা</a></div>
<div><h4>পরীক্ষা</h4><a href="/store/#brahma">🔥 ব্রহ্মাস্ত্র</a><a href="/store/#clerk">WBPSC Clerkship</a><a href="/store/#ido">WBPSC IDO</a><a href="/store/#rail">রেল গ্রুপ-D ও NTPC</a><a href="/store/#police">WBP / KP কনস্টেবল</a></div>
<div><h4>আমাদের সঙ্গে থাকুন</h4><a href="{WA}" target="_blank" rel="noopener">WhatsApp-এ যোগাযোগ</a><a href="{TG}" target="_blank" rel="noopener">Telegram চ্যানেল</a><a href="{YT}" target="_blank" rel="noopener">YouTube</a><a href="{BLOG}" target="_blank" rel="noopener">ব্লগ</a><a href="{STORE}" target="_blank" rel="noopener">Topmate দোকান</a></div>
</div>
<div class="copy">© {bn(datetime.date.today().year)} চাকরির পাঠশালা · সব নোট নিজেদের লেখা · কেনাকাটা নিরাপদে Topmate-এর মাধ্যমে</div>
</div></footer>
<div class="offerbar" id="offerbar" hidden><span>🎁 <b>ফ্রি স্যাম্পল PDF</b> নিন · পুরো সেট মাত্র <b>₹১৯</b> থেকে</span><a href="/store/">দোকান দেখুন →</a><button type="button" aria-label="বন্ধ করুন" id="offerx">✕</button></div>
<a class="wafab" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp-এ যোগাযোগ">💬 WhatsApp</a>
<button class="totop" aria-label="ওপরে যান">↑</button>
<script src="/assets/app.js?v=5" defer></script>
</body></html>
"""

def card(p, i=0):
    cls = {"brahma": "t-ido", "clerk": "t-clerk", "ido": "t-ido", "rail": "t-rail", "police": "t-police", "other": "t-other"}[p["cat"]]
    badge = f'<span class="badge">{p["badge"]}</span>' if p.get("badge") else ""
    pts = "".join(f"<li>{x}</li>" for x in p["pts"])
    free = f'<a class="free" href="{DIRECT.get(p["id"]) or link(p["free"])}" {FATTR(p)}>ফ্রি স্যাম্পল</a>' if p["free"] else ""
    d = f" d{i%3+1}" if i else ""
    src = p.get("img") or f'/assets/pics/{pic_for(p["exam"] + " " + p["title"] + " " + " ".join(p["pts"]), "store")}_s.webp'
    im = f'<img class="pimg" src="{src}" alt="{p["title"]}" loading="lazy" width="640" height="360">'
    return f"""<article class="prod {cls} rv{d}" data-cat="{p['cat']}">{badge}{im}
<div class="top"><div class="exam">{p['exam']}</div><h3>{p['title']}</h3></div>
<div class="body"><ul>{pts}</ul>
<div class="foot"><div class="amt">₹{bn(p['price'])} <small>PDF</small></div>
<div class="acts">{free}<a class="buy" href="{link(p['id'])}" target="_blank" rel="noopener">কিনুন →</a></div></div></div>
</article>"""

def products_ld():
    items = []
    for i, p in enumerate(PRODUCTS, 1):
        items.append({"@type": "ListItem", "position": i, "item": {
            "@type": "Product", "name": f"{p['exam']} — {p['title']} (PDF নোট)",
            "description": " · ".join(p["pts"]), "brand": {"@type": "Brand", "name": "চাকরির পাঠশালা"},
            "image": BASE + "/assets/og.png",
            "offers": {"@type": "Offer", "price": str(p["price"]), "priceCurrency": "INR",
                       "availability": "https://schema.org/InStock", "url": link(p["id"]),
                       "shippingDetails": {"@type": "OfferShippingDetails",
                           "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "INR"},
                           "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "IN"},
                           "deliveryTime": {"@type": "ShippingDeliveryTime",
                               "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"},
                               "transitTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}}},
                       "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "IN",
                           "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted"}}}})
    return {"@context": "https://schema.org", "@type": "ItemList", "name": "চাকরির পাঠশালা — PDF নোট", "itemListElement": items}

FAQ = [
    ("নোট কীভাবে কিনব?", "যে নোট চান তার পাশে ‘কিনুন’ টিপুন। Topmate-এর পাতা খুলবে, সেখানে নাম আর ইমেল দিয়ে UPI বা কার্ডে টাকা দিন। টাকা দেওয়ার সঙ্গে সঙ্গে PDF ডাউনলোডের লিংক পেয়ে যাবেন।"),
    ("কেনার আগে নোট দেখে নেওয়া যায়?", "হ্যাঁ। প্রায় প্রতিটা সেটের ফ্রি স্যাম্পল PDF আছে। ‘ফ্রি PDF’ পাতা থেকে বিনা খরচে নামিয়ে দেখে নিন, পছন্দ হলে তবেই পুরো সেট কিনুন।"),
    ("নোট কোন ভাষায়?", "সব নোট সহজ বাংলায় লেখা। ইংরেজির নিয়মগুলোও বাংলায় বোঝানো, উদাহরণ ইংরেজিতে।"),
    ("মোবাইলে পড়া যাবে?", "হ্যাঁ, সব নোট PDF। মোবাইল, ট্যাবলেট বা কম্পিউটার — যেকোনো জায়গায় পড়তে আর প্রিন্ট করতে পারবেন।"),
    ("নতুন নোটের খবর কোথায় পাব?", "আমাদের Telegram চ্যানেলে যোগ দিন। নতুন সেট আর ফ্রি স্যাম্পল সবার আগে ওখানেই দেওয়া হয়।"),
]
def faq_html():
    return "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
def faq_ld():
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

TOPICS = ["অংশীদারি কারবার", "বাট্টা", "সুদকষা", "ঘড়ি ও ক্যালেন্ডার", "Subject-Verb Agreement", "মিশ্রণ ও অ্যালিগেশন",
          "সময় ও কার্য", "নল ও চৌবাচ্চা", "শিল্প নিরাপত্তা", "অগ্নি নিরাপত্তা ও PPE", "দূষণ ও বর্জ্য", "পরিবেশ ও জলবায়ু", "পুনর্নবীকরণযোগ্য শক্তি", "পশ্চিমবঙ্গের শিল্প ও MSME", "রেলের বিজ্ঞান"]

def filters():
    return """<div class="filters rv" role="group" aria-label="পরীক্ষা বাছুন">
<button class="on" data-f="all" aria-pressed="true">সব নোট</button>
<button data-f="brahma" aria-pressed="false">🔥 ব্রহ্মাস্ত্র</button>
<button data-f="clerk" aria-pressed="false">WBPSC Clerkship</button>
<button data-f="ido" aria-pressed="false">WBPSC IDO</button>
<button data-f="rail" aria-pressed="false">রেল গ্রুপ-D ও NTPC</button>
<button data-f="police" aria-pressed="false">WBP / KP কনস্টেবল</button>
<button data-f="other" aria-pressed="false">অন্যান্য</button></div>"""

def shop_band():
    # প্রতিটা পাতার নিচে দোকানের বাক্স — ৭ ডিসে ২০২৬: মালিক "সেল চাই"
    return f"""<section><div class="wrap"><div class="ctabox rv"><div><span class="kicker">শুধু পড়লে হবে না — আসল প্রশ্নে অভ্যাস</span><h3>বিষয়ভিত্তিক নোট + আসল PYQ সেট — মাত্র ₹১৯ থেকে</h3>
<p>Clerkship, IDO, WBP/KP কনস্টেবল, রেল — {bn(len(PRODUCTS))}টা সেট, প্রতিটার আগে ফ্রি স্যাম্পল নামিয়ে দেখে নিন। UPI-তে পেমেন্ট, সঙ্গে সঙ্গে PDF।</p></div>
<div class="btns"><a class="btn pri" href="/store/">📘 সব সেট দেখুন</a><a class="btn" href="/free/">🎁 আগে ফ্রি PDF নিন</a></div></div></div></section>"""

def tg_band(shop=True):
    return (shop_band() if shop else "") + f"""<section><div class="wrap"><div class="band rv">
<div><span class="kicker">ফ্রি · প্রতিদিন</span><h2>Telegram চ্যানেলে যোগ দিন</h2>
<p>নতুন নোটের ফ্রি স্যাম্পল, পরীক্ষার খবর আর রোজের প্রশ্ন — সবার আগে আপনার ফোনে।</p>
<a class="btn tg" href="{TG}" target="_blank" rel="noopener">✈️ চ্যানেলে যোগ দিন</a></div>
<div class="tgicon" aria-hidden="true">✈️</div></div></div></section>"""

# সামনের বড় পরীক্ষা (শেষ দিন, লেখা, লিংক) — শেষ দিন পেরোলে হোম থেকে নিজে সরে যায়। শুধু যাচাই করা তারিখ।
UPCOMING = [("2026-12-27", "⚡ Clerkship শেষ মুহূর্তের রিভিশন — এক পাতায়", "অঙ্কের সূত্র, ইংরেজির নিয়ম, জিকে ওয়ান-লাইনার, ৯০ মিনিটের কৌশল আর ফ্রি টেস্ট", "/clerkship-last-minute/"), ("2026-12-27", "WBPSC Clerkship Part-I: ২৬ ও ২৭ ডিসেম্বর", "সেশনের সময়, সিলেবাস, শেষ ১৫ দিনের রুটিন আর ৫টা ফ্রি মক এক পাতায়", "/pyq/wbpsc-clerkship/")]
def exam_banner():
    return "".join(f'<a class="brbanner rv" href="{u}" style="margin-bottom:14px"><span class="fire">🗓️</span><div><b>{t}</b><span>{d} →</span></div></a>' for end, t, d, u in UPCOMING if TODAY <= end)

def today_strip(notes):
    latest = {}
    for n in notes:
        k = "ca" if n["slug"].startswith("current-affairs-") else "quiz" if n["slug"].startswith("daily-gk-quiz") else "jobs" if n["slug"].startswith("job-news-") else ("gk" if n.get("cat") == "gk" else None)
        if k and (k not in latest or (n["date"], n.get("order", 0)) > (latest[k]["date"], latest[k].get("order", 0))): latest[k] = n
    lab = [("ca", "📰 আজকের কারেন্ট অ্যাফেয়ার্স"), ("quiz", "✅ আজকের কুইজ"), ("jobs", "💼 আজকের চাকরির খবর"), ("gk", "🧠 নতুন জিকে অধ্যায়")]
    items = "".join(f'<a class="tday rv d{i%3+1}" href="/notes/{latest[k]["slug"]}/"><span class="tk">{t}</span><b>{latest[k]["title"]}</b><span class="tdate">{bn_date(latest[k]["date"])} →</span></a>' for i, (k, t) in enumerate(lab) if k in latest)
    return f"""<section class="today"><div class="wrap"><div class="sec-head rv"><span class="kicker"><span class="live"></span> রোজ নতুন · সব ফ্রি</span><h2>আজকের সব এক জায়গায়</h2></div><div class="tgrid">{items}</div>
{exam_banner()}<a class="brbanner rv" href="/store/#brahma"><span class="fire">🔥</span><div><b>ব্রহ্মাস্ত্র — বিষয়ভিত্তিক মহা-সংকলন</b><span>১২টা বিষয় · প্রতিটায় ৫০০০ প্রশ্ন + নোট + আগের বছরের আসল প্রশ্ন · পুরো বিষয় ₹১৯৯, প্রতি পার্ট ₹৪৯ · আগে ফ্রি স্যাম্পল</span></div><i>দেখুন →</i></a>
</div></section>"""

def page_home(notes=()):
    h = head("চাকরির পাঠশালা — ফ্রি মক টেস্ট, নোট ও MCQ: WBPSC, WBP, রেল, SSC",
             "পশ্চিমবঙ্গের চাকরির পরীক্ষার জন্য বাংলায় ফ্রি মক টেস্ট, কারেন্ট অ্যাফেয়ার্স, জিকে, রঙিন ম্যাপ আর উত্তরসহ MCQ — WBPSC Clerkship, WBP, রেল, SSC। নোট ₹১৯ থেকে।",
             "/", [faq_ld(), {"@context": "https://schema.org", "@type": "WebSite", "name": "চাকরির পাঠশালা", "url": BASE + "/", "inLanguage": "bn"}])
    feat = PRODUCTS[:3]
    marq = "".join(f"<span>{t}</span>" for t in TOPICS * 2)
    cards = "".join(card(p, i) for i, p in enumerate(PRODUCTS))
    return h + header("/") + f"""
<section class="hero" style="padding-top:clamp(60px,9vw,120px)">
<div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="grid-bg"></div>
<div class="wrap">
<div>
<span class="pill rv"><span class="dot"></span>নতুন নোট যোগ হচ্ছে নিয়মিত</span>
<h1 class="rv d1">সরকারি চাকরির প্রস্তুতি,<br><span class="grad">এবার সহজ বাংলায়</span></h1>
<p class="lead rv d2">WBPSC Clerkship, IDO আর রেলের পরীক্ষার জন্য গুছিয়ে লেখা নোট, শর্টকাট আর উত্তরসহ MCQ — PDF-এ, এক কাপ চায়ের দামে।</p>
<div class="btns rv d3"><a class="btn pri" href="/store/">📘 সব নোট দেখুন</a><a class="btn ghost" href="/free/">🎁 ফ্রি PDF নিন</a></div>
<div class="stats rv d3">
<div class="stat"><b data-count="{N_PAID}" data-suf="টি">{bn(N_PAID)}টি</b><span>নোট সেট</span></div>
<div class="stat"><b data-count="{TOTAL_MCQ//100*100}" data-suf="+">{bn(TOTAL_MCQ//100*100)}+</b><span>উত্তরসহ MCQ</span></div>
<div class="stat"><b data-count="{N_FREE}" data-suf="টি">{bn(N_FREE)}টি</b><span>ফ্রি স্যাম্পল</span></div>
</div></div>
<div class="stack" aria-hidden="true">
<div class="fcard c1"><span class="tag">{feat[0]['exam']}</span><h3>{feat[0]['title']}</h3><div class="meta">{feat[0]['pts'][0]}</div><div class="bar"><i style="--w:92%"></i></div><div class="price"><span>পুরো সেট</span><b>₹{bn(feat[0]['price'])}</b></div></div>
<div class="fcard c2"><span class="tag">WBPSC IDO</span><h3>পরিবেশ, বাস্তুতন্ত্র ও জলবায়ু</h3><div class="meta">১৫৫টি MCQ</div><div class="bar"><i style="--w:76%"></i></div><div class="price"><span>পুরো সেট</span><b>₹২৯</b></div></div>
<div class="fcard c3"><span class="tag">রেল গ্রুপ-D</span><h3>বিজ্ঞান — ১০০ MCQ</h3><div class="meta">উত্তর ও ব্যাখ্যাসহ</div><div class="bar"><i style="--w:64%"></i></div><div class="price"><span>পুরো সেট</span><b>₹১৯</b></div></div>
</div></div></section>
<div class="marq" aria-hidden="true"><div class="track">{marq}</div></div>
{today_strip(notes)}

<section class="hsearch"><div class="wrap"><form class="sform" action="/search/" method="get" role="search"><input type="search" name="q" placeholder="🔍 কী পড়তে চান? যেমন: জাতীয় উদ্যান, সমাস, সুদ" aria-label="সাইটে খুঁজুন"><button class="btn pri" type="submit">খুঁজুন</button></form></div></section>
<section class="band2"><div class="wrap">
<div class="sec-head rv"><span class="kicker">সব ফ্রি · রোজ নতুন</span><h2>আজ কী পড়বেন, কী খেলবেন</h2><p>রোজের খবর, কুইজ, ছবি দিয়ে জিকে, পরীক্ষার বিশ্লেষণ আর ম্যাপ গেম — কোনো লগইন ছাড়াই।</p></div>
<div class="ngrid">
<a class="ncard rv" href="/current-affairs/"><span class="ntag">রোজ</span><h3>📰 আজকের কারেন্ট অ্যাফেয়ার্স</h3><p>রোজের দরকারি খবর বাংলায়, দুটো সূত্রে মিলিয়ে, সঙ্গে MCQ।</p><span class="nmeta">পড়ুন →</span></a>
<a class="ncard rv d1" href="/quiz/"><span class="ntag">রোজ</span><h3>✅ আজকের কুইজ</h3><p>দিনে একটা ছোট কুইজ, টিপলেই উত্তর আর ব্যাখ্যা।</p><span class="nmeta">খেলুন →</span></a>
<a class="ncard rv d2" href="/current-affairs/monthly/"><span class="ntag">মাসিক · এক্সক্লুসিভ</span><h3>📅 মাসের কারেন্ট অ্যাফেয়ার্স</h3><p>পুরো মাসের সেরা খবর এক পাতায়, পরীক্ষার আগে রিভিশনের জন্য।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv" href="/gk/"><span class="ntag">ছবি দিয়ে জিকে</span><h3>🧠 অধ্যায় ধরে জিকে</h3><p>ইতিহাস, ভূগোল, পরিবেশ — ছবি আর ফ্লোচার্টে বোঝানো, সঙ্গে সম্ভাব্য প্রশ্ন।</p><span class="nmeta">পড়ুন →</span></a>
<a class="ncard rv d1" href="/pyq/"><span class="ntag">পরীক্ষা বিশ্লেষণ</span><h3>📊 কোন পরীক্ষায় কোথা থেকে কত নম্বর</h3><p>WBP, WBPSC, রেল, SSC আর কম-জানা পরীক্ষার নম্বরের ভাগ ছবিতে।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv d1" href="/daily/"><span class="ntag">রোজ নতুন</span><h3>📅 আজকের ১০ প্রশ্ন</h3><p>পাঁচ মিনিটের কুইজ, টানা দিনের হিসেব আর নিজের ভুল খাতা।</p><span class="nmeta">খেলুন →</span></a>
<a class="ncard rv d3" href="/ssc-gd/"><span class="ntag">নতুন</span><h3>🛡️ SSC GD ২০২৭</h3><p>পরীক্ষার ছক আর দুটো ফ্রি মডেল টেস্ট।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv d1" href="/rrb-group-d/"><span class="ntag">৩৫,৬০০ পদ অনুমোদিত</span><h3>🚂 রেল গ্রুপ ডি</h3><p>প্রস্তুতির ছক আর দুটো ফ্রি মডেল টেস্ট।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv d2" href="/rrb-ntpc-ug/"><span class="ntag">পরীক্ষা ২ জানুয়ারি থেকে</span><h3>🚆 RRB NTPC UG</h3><p>পড়ার ছক আর দুটো ফ্রি মডেল টেস্ট।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv d1" href="/exam-calendar/"><span class="ntag">নতুন</span><h3>📆 পরীক্ষার ক্যালেন্ডার</h3><p>কোন পরীক্ষা কবে, ক'দিন বাকি, কোনটার তারিখ এখনও আসেনি।</p><span class="nmeta">দেখুন →</span></a>
<a class="ncard rv d2" href="/clerkship-part-2/"><span class="ntag">নতুন · ফ্রি</span><h3>✍️ Clerkship পার্ট ২</h3><p>রিপোর্ট, প্রেসি, সারাংশ আর অনুবাদের ১৮টা অনুশীলন, নমুনা উত্তর সহ।</p><span class="nmeta">লিখুন →</span></a>
<a class="ncard rv d3" href="/tools/"><span class="ntag">নতুন · ফ্রি</span><h3>🧰 ক্যালকুলেটর ও টুল</h3><p>বয়স, নম্বর আর বেতনের হিসাব, নিজের টেস্ট, OMR শিট, পড়ার ছক।</p><span class="nmeta">খুলুন →</span></a>
<a class="ncard rv d1" href="/pyq-free/"><span class="ntag">নতুন · ফ্রি</span><h3>📥 আগের বছরের প্রশ্ন PDF</h3><p>অঙ্ক ও রিজনিং সমাধান সহ, জিকে বিশ্লেষণ ছবি আর চার্টে।</p><span class="nmeta">নামান →</span></a>
<a class="ncard rv d2" href="/chart/"><span class="ntag">নতুন · ফ্রি</span><h3>📋 তালিকা ও ফ্ল্যাশকার্ড</h3><p>রাজধানী, দিবস, SI একক, বই-লেখক, বর্গ-ঘন — সঙ্গে ফ্রি PDF।</p><span class="nmeta">পড়ুন →</span></a>
<a class="ncard rv d1" href="/practice/"><span class="ntag">নতুন · ফ্রি</span><h3>📝 অধ্যায়ভিত্তিক টেস্ট</h3><p>অঙ্ক, রিজনিং, ইংরেজি, জিকে — অধ্যায় ধরে ১৯০০+ প্রশ্ন, প্রতিটার ব্যাখ্যা।</p><span class="nmeta">টেস্ট দিন →</span></a>
<a class="ncard rv d2" href="/games/"><span class="ntag">ফ্রি গেম</span><h3>🎮 ছয়টা জিকে গেম</h3><p>অঙ্কের ঝড়, জিকে দৌড়, মিলিয়ে দাও, ম্যাপ, সময়রেখা ও রাজধানী।</p><span class="nmeta">খেলুন →</span></a>
<a class="ncard rv" href="/typing/"><span class="ntag">নতুন · রোজ</span><h3>⌨️ ইংরেজি টাইপিং প্র্যাকটিস</h3><p>রোজ নতুন প্যারাগ্রাফ, টাইমার আর স্পিডের হিসাব — Clerkship-এর ২০ WPM-এর জন্য।</p><span class="nmeta">শুরু করুন →</span></a>
</div></div></section>

<section><div class="wrap">
<div class="sec-head rv"><span class="kicker">কেন আমরা</span><h2>পড়া হোক কম সময়ে, বেশি নম্বরে</h2><p>বাজারের মোটা বইয়ের ভিড়ে যা দরকার শুধু সেটুকু — পরীক্ষার ধাঁচ মেনে।</p></div>
<div class="features">
<div class="feat rv"><div class="ic">🎯</div><h3>সিলেবাস মেনে</h3><p>প্রতিটা সেট পরীক্ষার সিলেবাস আর আগের প্রশ্নের ধরন দেখে বানানো।</p></div>
<div class="feat rv d1"><div class="ic">⚡</div><h3>শর্টকাট ও কৌশল</h3><p>সূত্র, ধাপে ধাপে সমাধান আর মনে রাখার সহজ কৌশল — সময় বাঁচবে পরীক্ষার হলে।</p></div>
<div class="feat rv d2"><div class="ic">✅</div><h3>উত্তরসহ MCQ</h3><p>প্রতিটা টপিকে ৬০–১৫৫টি অনুশীলনের প্রশ্ন, শেষে উত্তর মিলিয়ে নেওয়ার তালিকা।</p></div>
<div class="feat rv d3"><div class="ic">💸</div><h3>কম দাম, ফ্রি স্যাম্পল</h3><p>বেশিরভাগ সেট ₹১৯–₹২৯। কেনার আগে ফ্রি স্যাম্পল পড়ে দেখে নিন।</p></div>
</div></div></section>

<section id="notes" class="band3"><div class="wrap">
<div class="sec-head rv"><span class="kicker">নোটের দোকান</span><h2>আপনার পরীক্ষার নোট বেছে নিন</h2><p>‘কিনুন’ টিপলে Topmate-এ নিরাপদে UPI-তে টাকা দিয়ে সঙ্গে সঙ্গে PDF পাবেন।</p></div>
{filters()}
<div class="products">{cards}</div>
</div></section>

<section><div class="wrap">
<div class="sec-head rv"><span class="kicker">ফ্রি পড়া · নিয়মিত নতুন</span><h2>আজকের পড়া — সূত্র, উদাহরণ আর MCQ</h2><p>টাকা ছাড়াই পড়ুন, উত্তরে টিপে নিজেকে যাচাই করুন।</p></div>
<div class="ngrid">{"".join(note_card(n, i) for i, n in enumerate(list(notes)[:6]))}</div>
<div class="btns rv" style="justify-content:center;margin-top:30px"><a class="btn dark" href="/notes/">সব ফ্রি পড়া দেখুন →</a></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
<div class="sec-head rv"><span class="kicker">কীভাবে পাবেন</span><h2>মাত্র তিন ধাপে নোট আপনার হাতে</h2></div>
<div class="steps">
<div class="step rv"><h3>নোট বাছুন</h3><p>আপনার পরীক্ষা আর টপিক অনুযায়ী সেট বেছে ‘কিনুন’ টিপুন। চাইলে আগে ফ্রি স্যাম্পল দেখে নিন।</p></div>
<div class="step rv d1"><h3>টাকা দিন</h3><p>Topmate-এর পাতায় নাম ও ইমেল দিয়ে UPI, কার্ড বা নেট ব্যাঙ্কিং-এ টাকা দিন।</p></div>
<div class="step rv d2"><h3>PDF নামান</h3><p>সঙ্গে সঙ্গে ডাউনলোডের লিংক পাবেন, ইমেলেও আসবে। মোবাইলেই পড়া শুরু করুন।</p></div>
</div></div></section>

{tg_band()}

<section style="padding-top:0"><div class="wrap">
<div class="sec-head rv"><span class="kicker">প্রশ্ন-উত্তর</span><h2>সাধারণ জিজ্ঞাসা</h2></div>
<div class="faq">{faq_html()}</div></div></section>
""" + FOOT

def page_store():
    h = head("নোটের দোকান — WBPSC Clerkship, IDO ও রেলের বাংলা PDF নোট | চাকরির পাঠশালা",
             "WBPSC Clerkship-এর অঙ্ক, রিজনিং ও ইংরেজি, WBPSC IDO আর রেল গ্রুপ-D বিজ্ঞানের বাংলা নোট ও MCQ PDF — দাম ₹১৯–₹২৯, ফ্রি স্যাম্পলসহ।",
             "/store/", [products_ld(), breadcrumb([("হোম", "/"), ("নোটের দোকান", "/store/")])])
    groups = [("brahma", "🔥 ব্রহ্মাস্ত্র — বিষয়ভিত্তিক মহা-সংকলন", "১২টা বিষয়, প্রতিটায় ৫০০০ প্রশ্ন + নোট + আগের বছরের আসল প্রশ্ন। পুরো বিষয় ₹১৯৯, প্রতিটি পার্ট আলাদা ₹৪৯। আগে ফ্রি স্যাম্পল দেখে নিন।"),
              ("clerk", "WBPSC Clerkship (Part-I)", "অঙ্ক, রিজনিং আর ইংরেজির টপিক ধরে ধরে নোট ও MCQ।"),
              ("ido", "WBPSC IDO", "নতুন সিলেবাসের Part 1–9: শিল্প নিরাপত্তা, দূষণ, পরিবেশ, শক্তি, পশ্চিমবঙ্গের শিল্প ও শিল্পনীতি — পার্ট অনুযায়ী নোট + MCQ।"),
              ("rail", "রেল গ্রুপ-D ও NTPC", "বিজ্ঞানের বাছাই করা প্রশ্ন, উত্তর ও ব্যাখ্যাসহ।"),
              ("police", "WBP / KP কনস্টেবল", "রোডম্যাপ, ইন্টারভিউ প্রশ্নব্যাংক আর ডকুমেন্ট চেকলিস্ট।"),
              ("other", "অন্যান্য", "চাকরির আবেদনের কাজে লাগে এমন টেমপ্লেট।")]
    body = ""
    for g, name, sub in groups:
        cs = "".join(card(p, i) for i, p in enumerate([p for p in PRODUCTS if p["cat"] == g]))
        body += f"""<div id="{g}" style="scroll-margin-top:90px;margin-bottom:60px"><div class="sec-head rv" style="text-align:left;margin:0 0 26px;max-width:none"><h2>{name}</h2><p>{sub}</p></div><div class="products">{cs}</div></div>"""
    return h + header("/store/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › নোটের দোকান</div>
<h1>নোটের দোকান</h1><p>{bn(N_PAID)}টি নোট সেট, সব মিলিয়ে {bn(TOTAL_MCQ//100*100)}+ উত্তরসহ MCQ। বেশিরভাগ সেট ₹১৯–₹২৯ — Topmate-এ নিরাপদে কিনুন, সঙ্গে সঙ্গে PDF পান।</p>
<div class="btns" style="margin-top:24px"><a class="btn pri" href="{STORE}" target="_blank" rel="noopener">🛒 পুরো দোকান Topmate-এ</a><a class="btn ghost" href="/free/">🎁 আগে ফ্রি স্যাম্পল</a></div>
</div></section>
<section><div class="wrap">{body}</div></section>
{tg_band(False)}
""" + FOOT

def page_free():
    h = head("ফ্রি PDF — WBPSC ও রেলের বাংলা নোটের ফ্রি স্যাম্পল | চাকরির পাঠশালা",
             "WBPSC Clerkship, WBPSC IDO ও WBP/KP কনস্টেবল ইন্টারভিউয়ের বাংলা নোটের ফ্রি স্যাম্পল PDF বিনা খরচে নামান। পছন্দ হলে পুরো সেট কিনুন।",
             "/free/", [breadcrumb([("হোম", "/"), ("ফ্রি PDF", "/free/")])])
    rows = ""
    seen = set(); frees = []
    for p in PRODUCTS:
        if p["free"] and p["free"] not in seen: seen.add(p["free"]); frees.append(p)
    for i, p in enumerate(frees):
        im = f'<img class="pimg" src="{p["img"].replace(".webp","_free.webp")}" alt="{p["title"]} — ফ্রি স্যাম্পল" loading="lazy" width="640" height="360">' if p.get("img") else ""
        tcls = {"brahma": "t-ido"}.get(p['cat'], 't-' + p['cat'])
        rows += f"""<article class="prod {tcls} rv d{i%3+1}" data-cat="{p['cat']}">
<span class="badge" style="color:#0b7d70">ফ্রি</span>{im}
<div class="top"><div class="exam">{p['exam']}</div><h3>{p['title']} — স্যাম্পল</h3></div>
<div class="body"><ul><li>প্রতিটা অংশ থেকে বাছাই করা পাতা</li><li>কয়েকটা MCQ, উত্তরসহ</li><li>বিনা খরচে — ₹০</li></ul>
<div class="foot"><div class="amt">₹০</div><div class="acts"><a class="free" href="{DIRECT.get(p['id']) or link(p['free'])}" {FATTR(p)}>ফ্রি নামান</a><a class="buy" href="{link(p['id'])}" target="_blank" rel="noopener">পুরো সেট ₹{bn(p['price'])}</a></div></div></div></article>"""
    return h + header("/free/") + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › ফ্রি PDF</div>
<h1>ফ্রি স্যাম্পল PDF</h1><p>কেনার আগে নিজে পড়ে দেখুন। প্রতিটা স্যাম্পল বিনা খরচে — Topmate-এ শুধু নাম আর ইমেল দিলেই ডাউনলোডের লিংক পাবেন। আরও ফ্রি জিনিস রোজ Telegram চ্যানেলে।</p>
<div class="btns" style="margin-top:24px"><a class="btn tg" href="{TG}" target="_blank" rel="noopener">✈️ Telegram চ্যানেল</a></div>
</div></section>
<section><div class="wrap">{filters()}<div class="products">{rows}</div></div></section>
""" + FOOT

def page_about():
    h = head("আমাদের কথা — কারা বানায়, কীভাবে তথ্য যাচাই হয় | চাকরির পাঠশালা",
             "চাকরির পাঠশালা পশ্চিমবঙ্গ সরকার ও রেলের চাকরির পরীক্ষার্থীদের জন্য সহজ বাংলায় নোট আর MCQ বানায় — কম দামে, ফ্রি স্যাম্পলসহ।",
             "/about/", [breadcrumb([("হোম", "/"), ("আমাদের কথা", "/about/")])])
    return h + header("/about/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › আমাদের কথা</div><h1>আমাদের কথা</h1>
<p>বাংলার চাকরিপ্রার্থীদের জন্য, বাংলায়।</p></div></section>
<section><div class="wrap"><div class="prose rv">
<h2 style="margin-top:0">চাকরির পাঠশালা কী?</h2>
<p>চাকরির পাঠশালা পশ্চিমবঙ্গের সরকারি চাকরি আর রেলের পরীক্ষার প্রস্তুতির জন্য সহজ বাংলায় নোট আর অনুশীলনের প্রশ্ন বানায়। প্রতিটা সেট একটা টপিক ধরে — নিয়ম, সূত্র, ধাপে ধাপে সমাধান করা উদাহরণ আর শেষে উত্তরসহ MCQ।</p>
<h2>আমরা কী ভাবে কাজ করি</h2>
<ul>
<li>পরীক্ষার সিলেবাস আর আগের বছরের প্রশ্নের ধরন দেখে টপিক বাছি।</li>
<li>যে টপিকের গোছানো বাংলা নোট বাজারে কম, সেগুলোকে আগে গুরুত্ব দিই।</li>
<li>প্রতিটা অঙ্কের উত্তর আলাদা করে মিলিয়ে দেখি।</li>
<li>প্রতিটা সেটের ফ্রি স্যাম্পল রাখি, যাতে কেনার আগে আপনি নিজে বিচার করতে পারেন।</li>
</ul>
<h2>কেনাকাটা</h2>
<p>সব PDF বিক্রি হয় <a href="{STORE}" target="_blank" rel="noopener" style="color:#d85a00;font-weight:700">Topmate</a>-এর মাধ্যমে — UPI, কার্ড বা নেট ব্যাঙ্কিং-এ নিরাপদে টাকা দেওয়া যায়, আর সঙ্গে সঙ্গে ডাউনলোডের লিংক আসে।</p>
<h2>যোগাযোগ</h2>
<p>নোট নিয়ে কোনো প্রশ্ন বা কোন টপিকের নোট চান জানাতে আমাদের <a href="{TG}" target="_blank" rel="noopener" style="color:#d85a00;font-weight:700">Telegram চ্যানেলে</a> যোগাযোগ করুন। ইমেল: pathshalachakrir@gmail.com</p>
</div></div></section>
{tg_band()}
""" + FOOT

def page_404():
    h = head("পাতাটা পাওয়া যায়নি | চাকরির পাঠশালা", "আপনি যে পাতাটা খুঁজছেন সেটা নেই।", "/404")
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">')
    return h + header("") + """<section class="phero" style="min-height:60vh;display:grid;place-items:center;text-align:center"><div class="blob b1"></div><div class="wrap" style="position:relative">
<h1 style="font-size:90px;margin:0">৪০৪</h1><p style="margin:0 auto 24px">এই পাতাটা পাওয়া যায়নি। হয়তো ঠিকানা বদলেছে।</p>
<div class="btns" style="justify-content:center"><a class="btn pri" href="/">হোমে ফিরুন</a><a class="btn ghost" href="/store/">নোটের দোকান</a></div></div></section>""" + FOOT

def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items, 1)]}

# ───────────── free study articles (content/notes/*.json) ─────────────
import glob, html as _html
NOTES_DIR = os.path.join(HERE, "content", "notes")
def load_notes():
    out = []
    for f in glob.glob(os.path.join(NOTES_DIR, "*.json")):
        with open(f, encoding="utf-8") as fh: out.append(json.load(fh))
    out.sort(key=lambda a: (a["date"], a.get("order", 0), a["slug"]), reverse=True)
    return out
PBY = {}
def bn_date(iso):
    y, m, d = iso.split("-")
    months = ["জানুয়ারি","ফেব্রুয়ারি","মার্চ","এপ্রিল","মে","জুন","জুলাই","আগস্ট","সেপ্টেম্বর","অক্টোবর","নভেম্বর","ডিসেম্বর"]
    return f"{bn(int(d))} {months[int(m)-1]} {bn(y)}"
CATNAME = {"brahma": "ব্রহ্মাস্ত্র", "clerk": "WBPSC Clerkship", "ido": "WBPSC IDO", "rail": "রেল", "police": "WBP / KP", "other": "সাধারণ", "gk": "সাধারণ জ্ঞান"}
def note_card(a, i=0):
    return f"""<a class="ncard rv d{i%3+1}" href="/notes/{a['slug']}/">
<span class="ntag">{a['exam']}</span><h3>{a['title']}</h3><p>{a['desc']}</p>
<span class="nmeta">{bn_date(a['date'])} · {(bn(len(a['quiz'])) + 'টি MCQ →') if a.get('quiz') else 'পড়ুন →'}</span></a>"""

def quiz_html(qs):
    out = ['<div class="quiz" data-quiz>']
    for i, q in enumerate(qs, 1):
        opts = "".join(f'<button type="button" class="qo" data-ok="{1 if j == q["a"] else 0}">{"কখগঘ"[j]}) {o}</button>' for j, o in enumerate(q["o"]))
        out.append(f'<div class="qq"><p class="qt"><b>{bn(i)}.</b> {q["q"]}</p><div class="qopts">{opts}</div><p class="qe" hidden>✔ সঠিক উত্তর: <b>{"কখগঘ"[q["a"]]}) {q["o"][q["a"]]}</b> — {q["e"]}</p></div>')
    out.append(f'<div class="qscore" aria-live="polite">মোট {bn(len(qs))}টি প্রশ্ন — উত্তর বাছলেই সঠিক-ভুল দেখাবে।</div></div>')
    return "".join(out)


# ───── কারেন্ট অ্যাফেয়ার্সের প্রতিটা খবরে ছবি (৯ ডিসে ২০২৬) ─────
NEWS_RULES = [
    ("ca_space", ["ISRO", "ইসরো", "মহাকাশ", "উপগ্রহ", "রকেট", "চন্দ্র", "মঙ্গল", "NASA", "স্যাটেলাইট", "তিয়ানওয়েন", "গগনযান", "🚀", "🛰"]),
    ("ca_defence", ["সেনা", "নৌ", "বায়ুসেনা", "মিসাইল", "ক্ষেপণাস্ত্র", "প্রতিরক্ষা", "যুদ্ধজাহাজ", "সাবমেরিন", "DRDO", "মহড়া", "SRIJAN", "⚓", "✈️"]),
    ("ca_sports", ["ক্রিকেট", "হকি", "ফুটবল", "অলিম্পিক", "টেনিস", "দাবা", "চ্যাম্পিয়ন", "পদক", "খেলা", "বিশ্বকাপ", "ব্যাডমিন্টন", "🏏", "🏑", "⚽", "🏆", "🥇"]),
    ("ca_award", ["পুরস্কার", "সম্মান", "পদ্ম", "নোবেল", "ভারতরত্ন", "অ্যাওয়ার্ড", "🏅"]),
    ("ca_appoint", ["চেয়ারম্যান", "নিযুক্ত", "নিয়োগ", "দায়িত্ব নিলেন", "প্রধান বিচারপতি", "রাজ্যপাল", "সিইও", "CEO", "গভর্নর", "শপথ"]),
    ("ca_bank", ["RBI", "রিজার্ভ ব্যাংক", "ব্যাংক", "রেপো", "GDP", "জিডিপি", "মুদ্রাস্ফীতি", "শেয়ার", "UPI", "ONGC", "বাজেট", "অর্থনীতি", "রপ্তানি", "💰", "🛢"]),
    ("ca_summit", ["সম্মেলন", "শীর্ষ", "চুক্তি", "দ্বিপাক্ষিক", "জাতিসংঘ", "G20", "BRICS", "সার্ক", "SAARC", "রাষ্ট্রপতি সফর", "সফর", "আন্তর্জাতিক", "🤝", "🌍"]),
    ("ca_infra", ["ট্রেন", "রেল", "সেতু", "সড়ক", "বিমানবন্দর", "বন্দর", "মেট্রো", "Ro-Ro", "হাইওয়ে", "এক্সপ্রেসওয়ে", "🚆", "🌉"]),
    ("ca_health", ["স্বাস্থ্য", "টিকা", "রোগ", "হাসপাতাল", "চিকিৎসা", "ওষুধ", "WHO", "🩺", "💉"]),
    ("ca_tech", ["AI", "কৃত্রিম বুদ্ধিমত্তা", "প্রযুক্তি", "ডিজিটাল", "সেমিকন্ডাক্টর", "চিপ", "সাইবার", "স্টার্টআপ", "💻", "🤖"]),
    ("ca_env", ["পরিবেশ", "জলবায়ু", "বন", "বাঘ", "অভয়ারণ্য", "দূষণ", "সৌর", "COP", "রামসার", "🌳", "🐅", "🌿"]),
    ("ca_govt", ["যোজনা", "প্রকল্প", "সরকার", "মন্ত্রক", "সংসদ", "বিল", "আইন", "কৃষক", "নীতি", "🏛"]),
    ("westbengal", ["পশ্চিমবঙ্গ", "কলকাতা", "বাংলার"]),
    ("history", ["দিবস", "জন্মবার্ষিকী", "প্রয়াণ", "বার্ষিকী", "📅"]),
]
NEWS_ALIAS = {"ca_space": "science", "ca_summit": "current", "ca_award": "gkquiz", "ca_appoint": "jobs", "ca_infra": "railway",
              "ca_bank": "economy", "ca_health": "science", "ca_tech": "analysis", "ca_env": "environment", "ca_govt": "polity"}
def _nk(k): return k if _have(k) else (NEWS_ALIAS.get(k) if _have(NEWS_ALIAS.get(k, "")) else None)
NEWS_POOL = ["ca_govt", "ca_summit", "ca_bank", "ca_infra", "ca_tech", "ca_award", "ca_env", "ca_sports"]
def news_pic(text, avoid=(), seed=0):
    for k, kws in NEWS_RULES:
        r = _nk(k)
        if r and r not in avoid and any(w in text for w in kws): return r
    for k, kws in NEWS_RULES:
        r = _nk(k)
        if r and any(w in text for w in kws): return r
    pool = [_nk(k) for k in NEWS_POOL if _nk(k)] or ["current"]
    for i in range(len(pool)):
        k = pool[(seed + i) % len(pool)]
        if k not in avoid: return k
    return pool[0]
def ca_sections(secs):
    out, prev = [], ()
    for i, x in enumerate(secs):
        t = x["h"] + " " + re.sub(r"<[^>]+>", " ", x["html"])[:400]
        k = news_pic(x["h"], prev, i) if any(_nk(r) and _nk(r) not in prev and any(w in x["h"] for w in kws) for r, kws in NEWS_RULES) else news_pic(t, prev, i)
        prev = prev + (k,) if len(prev) < 6 else (k,)
        out.append(f'<h2>{x["h"]}</h2><figure class="nfig"><img src="/assets/pics/{k}_s.webp" data-k="{k}" alt="" loading="lazy" width="640" height="360"></figure>{x["html"]}')
    return "".join(out)

def note_faq_ld(a):
    if not a.get("faq"): return []
    tx = lambda t: re.sub(r"<[^>]+>", "", t)
    return [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": tx(f["q"]), "acceptedAnswer": {"@type": "Answer", "text": tx(f["a"])}} for f in a["faq"]]}]

def page_note(a, allnotes):
    path = f"/notes/{a['slug']}/"
    prod = PBY.get(a.get("product_id")) or PBY.get(BRAHMA_BY_SUBJECT.get(a.get("subject")))
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"][:110], "description": a["desc"],
           "inLanguage": "bn", "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
           "author": {"@type": "Organization", "name": "চাকরির পাঠশালা", "url": BASE + "/"},
           "publisher": {"@type": "Organization", "name": "চাকরির পাঠশালা", "logo": {"@type": "ImageObject", "url": BASE + "/assets/logo-512.png"}},
           "image": BASE + "/assets/og.png", "mainEntityOfPage": BASE + path}
    h = head((a.get("seo_title") or trim_title(a["title"])) + " | চাকরির পাঠশালা", a["desc"], path,
             [art, breadcrumb([("হোম", "/"), CATPAGE.get(a["cat"], ("/notes/", "ফ্রি পড়া"))[::-1], (a["title"][:60], path)])] + note_faq_ld(a), og_type="article")
    secs = ca_sections(a.get("sections", [])) if a.get("cat") == "ca" else "".join(f"<h2>{x['h']}</h2>{x['html']}" for x in a.get("sections", []))
    exs = ""
    if a.get("examples"):
        exs = "<h2>সমাধান করা উদাহরণ</h2>" + "".join(
            f'<div class="ex"><p class="exq"><b>উদাহরণ {bn(i)}:</b> {e["q"]}</p><p class="exa"><b>সমাধান:</b> {e["a"]}</p></div>' for i, e in enumerate(a["examples"], 1))
    quiz = f"<h2>নিজে যাচাই করুন — {bn(len(a['quiz']))}টি MCQ</h2>" + quiz_html(a["quiz"]) if a.get("quiz") else ""
    if a.get("faq"):  # ২০ ডিসে ২০২৬ SEO: পাতার প্রশ্নোত্তর (দৃশ্যমান লেখা = FAQPage schema-র লেখা)
        quiz += "<h2>প্রায়ই জিজ্ঞাসিত প্রশ্ন</h2>" + "".join(f"<h3>{f['q']}</h3><p>{f['a']}</p>" for f in a["faq"])
    cta = ""
    if prod:
        free_btn = f'<a class="btn ghost2" href="{link(prod["free"])}" target="_blank" rel="noopener">🎁 ফ্রি স্যাম্পল PDF</a>' if prod.get("free") else ""
        cta = f"""<div class="ctabox rv"><div><span class="kicker">পুরো নোট চান?</span><h3>{prod['exam']} — {prod['title']}</h3>
<p>{" · ".join(prod['pts'])} — মাত্র <b>₹{bn(prod['price'])}</b></p></div>
<div class="btns"><a class="btn pri" href="{link(prod['id'])}" target="_blank" rel="noopener">📘 পুরো সেট কিনুন ₹{bn(prod['price'])}</a>{free_btn}</div></div>"""
    rel = related_notes(a, allnotes, 4)
    relh = "".join(note_card(n, i) for i, n in enumerate(rel))
    sec = CATPAGE.get(a["cat"], ("/notes/", "ফ্রি পড়া"))
    nav = series_nav(a, allnotes)
    more = more_links(a)
    return h + header(sec[0]) + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="{sec[0]}">{sec[1]}</a> › {a['exam']}</div>
<h1>{a['title']}</h1><p>{bn_date(a['date'])} · {a['exam']}</p></div></section>
<section><div class="wrap"><article class="prose rv">
<p class="lead2">{a['intro']}</p>
{secs}{exs}{quiz}
{more}{nav}
</article>
<div style="max-width:860px;margin:30px auto 0">{cta}
<div class="share rv"><span>বন্ধুদের পাঠান:</span>
<a href="https://wa.me/?text={_html.escape(a['title'] + ' ' + BASE + path)}" target="_blank" rel="noopener">WhatsApp</a>
<a href="https://t.me/share/url?url={BASE}{path}&text={_html.escape(a['title'])}" target="_blank" rel="noopener">Telegram</a>
<a href="https://www.facebook.com/sharer/sharer.php?u={BASE}{path}" target="_blank" rel="noopener">Facebook</a></div></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head rv"><h2>আরও পড়ুন</h2></div><div class="ngrid">{relh}</div></div></section>
{tg_band()}
""" + FOOT

# ───── SEO: ভেতরের লিংক (৮ ডিসে ২০২৬) ─────
SERIES = ("current-affairs-", "job-news-", "daily-gk-quiz-")
BRAHMA_BY_SUBJECT = {"ইতিহাস": 2448805, "ভূগোল": 2448833, "সংবিধান": 2448846, "অর্থনীতি": 2448858,
                     "বিজ্ঞান": 2448867, "পশ্চিমবঙ্গ": 2448878, "পরিবেশ": 2448744}
QUIZ_BY_SUBJECT = {"ইতিহাস": [("/quiz/ancient-india/", "প্রাচীন ভারতের কুইজ"), ("/quiz/medieval-modern-india/", "মধ্যযুগ ও আধুনিক ভারতের কুইজ")],
                   "ভূগোল": [("/quiz/india-geography/", "ভারতের ভূগোল কুইজ"), ("/games/india-map/", "ভারতের ম্যাপ গেম")],
                   "পরিবেশ": [("/quiz/india-geography/", "ভারতের ভূগোল কুইজ")],
                   "সংবিধান": [("/quiz/polity/", "সংবিধান ও রাজনীতি কুইজ")],
                   "বিজ্ঞান": [("/quiz/general-science/", "সাধারণ বিজ্ঞান কুইজ")],
                   "পশ্চিমবঙ্গ": [("/quiz/west-bengal-gk/", "পশ্চিমবঙ্গের জিকে কুইজ")],
                   "অর্থনীতি": [("/quiz/mock/", "১৫ মিনিটের মক টেস্ট")]}
def _series(a):
    return next((p for p in SERIES if a["slug"].startswith(p)), None)
def related_notes(a, allnotes, k=4):
    """সম্পর্কিত লেখা: একই বিষয়/বিভাগ/পরীক্ষা আগে; রোজের সিরিজের পাতায় অন্য সিরিজের সাম্প্রতিক লেখা।"""
    ser = _series(a)
    def score(n):
        sc = 0
        if ser and _series(n) == ser: return -1  # আগের/পরের দিন series_nav-এ আছে
        if a.get("subject") and n.get("subject") == a.get("subject"): sc += 5
        if n["cat"] == a["cat"]: sc += 3
        if a.get("product_id") and n.get("product_id") == a.get("product_id"): sc += 3
        if not _series(n): sc += 1  # স্থায়ী অধ্যায় আগে
        return sc
    cand = [(score(n), n["date"], n) for n in allnotes if n["slug"] != a["slug"]]
    cand = [c for c in cand if c[0] >= 0]
    cand.sort(key=lambda c: (c[0], c[1]), reverse=True)
    return [c[2] for c in cand[:k]]
def series_nav(a, allnotes):
    ser = _series(a)
    if not ser: return ""
    same = sorted([n for n in allnotes if n["slug"].startswith(ser)], key=lambda n: n["date"])
    i = next(j for j, n in enumerate(same) if n["slug"] == a["slug"])
    prev = same[i-1] if i > 0 else None
    nxt = same[i+1] if i + 1 < len(same) else None
    bits = []
    if prev: bits.append(f'<a href="/notes/{prev["slug"]}/">← আগের দিন ({bn_date(prev["date"])})</a>')
    if nxt: bits.append(f'<a href="/notes/{nxt["slug"]}/">পরের দিন ({bn_date(nxt["date"])}) →</a>')
    return f'<p class="snav">{" · ".join(bits)}</p>' if bits else ""
def more_links(a):
    import mapseo
    L = list(QUIZ_BY_SUBJECT.get(a.get("subject"), [])) + ([] if _series(a) else mapseo.BY_SUBJECT.get(a.get("subject"), []))
    if a["cat"] == "ca": L += [("/current-affairs/monthly/", "মাসিক কারেন্ট অ্যাফেয়ার্স"), ("/quiz/mock/", "১৫ মিনিটের মক টেস্ট")]
    elif a["cat"] == "jobs": L += [("/pyq/", "পরীক্ষা বিশ্লেষণ — কোন বিষয়ে কত নম্বর"), ("/store/", "পরীক্ষার নোট")]
    elif a["cat"] == "gk": L += [("/gk/", "সব জিকে অধ্যায়"), ("/quiz/", "বিষয় ধরে কুইজ")]
    elif a["cat"] in ("clerk", "ido"): L += [("/pyq/wbpsc-clerkship/", "WBPSC Clerkship পরীক্ষার বিশ্লেষণ"), ("/notes/", "আরও অঙ্ক ও ইংরেজির নোট")]
    elif a["cat"] == "rail": L += [("/pyq/rrb-group-d/", "RRB Group D পরীক্ষার বিশ্লেষণ"), ("/quiz/general-science/", "সাধারণ বিজ্ঞান কুইজ")]
    seen, out = set(), []
    for u, t in L:
        if u not in seen: seen.add(u); out.append(f'<a href="{u}">{t}</a>')
    return f'<h2>এরপর অনুশীলন করুন</h2><p>{" · ".join(out)}</p>' if out else ""

def map_cta(group):
    """ম্যাপের পাতার নিচে মানানসই ব্রহ্মাস্ত্র সেট: পশ্চিমবঙ্গের ম্যাপে পশ্চিমবঙ্গ, বাকিতে ভূগোল।"""
    p = PBY[BRAHMA_BY_SUBJECT["পশ্চিমবঙ্গ" if group == "wb" else "ভূগোল"]]
    return f"""<div class="ctabox rv" style="margin-top:26px"><div><span class="kicker">পুরো বিষয় চান?</span><h3>{p['exam']} — {p['title']}</h3>
<p>{" · ".join(p['pts'])} — মাত্র <b>₹{bn(p['price'])}</b></p></div>
<div class="btns"><a class="btn pri" href="{link(p['id'])}" target="_blank" rel="noopener">📘 সেটটা দেখুন ₹{bn(p['price'])}</a></div></div>"""

def item_list(ns):
    return {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n["title"], "url": f"{BASE}/notes/{n['slug']}/"} for i, n in enumerate(ns, 1)]}

# /notes/ হাব — বিষয় ধরে ভাগ (৯ ডিসে ২০২৬)
def note_groups(notes):
    G = [("math", "অঙ্ক, রিজনিং ও ইংরেজি — সূত্র আর শর্টকাট", "WBPSC Clerkship, WBP, রেল ও SSC-র কমন অধ্যায়।", lambda n: n["cat"] == "clerk"),
         ("gk", "সাধারণ জ্ঞান — ছবি ও ফ্লোচার্টে", "ইতিহাস, ভূগোল, সংবিধান, বিজ্ঞান, পশ্চিমবঙ্গ।", lambda n: n["cat"] == "gk" and not _series(n)),
         ("rail", "রেল ও WBPSC IDO", "গ্রুপ-D-র বিজ্ঞান আর IDO-র শিল্প নিরাপত্তা, পরিবেশ।", lambda n: n["cat"] in ("rail", "ido")),
         ("quiz", "রোজের জিকে কুইজ", "প্রতিদিন ১০টা মিশ্র প্রশ্ন, ব্যাখ্যাসহ।", lambda n: n["slug"].startswith("daily-gk-quiz")),
         ("ca", "কারেন্ট অ্যাফেয়ার্স", "দিন ধরে যাচাই করা খবর আর MCQ।", lambda n: n["cat"] == "ca"),
         ("jobs", "চাকরির খবর", "খোলা ফর্ম, শেষ তারিখ, পরীক্ষার দিন।", lambda n: n["cat"] == "jobs")]
    used, out = set(), []
    for k, h, sub, fn in G:
        ns = [n for n in notes if n["slug"] not in used and fn(n)]
        used |= {n["slug"] for n in ns}
        if ns: out.append((k, h, sub, ns))
    rest = [n for n in notes if n["slug"] not in used]
    if rest: out.append(("other", "আরও পড়া", "", rest))
    return out

CATPAGE = {"ca": ("/current-affairs/", "কারেন্ট অ্যাফেয়ার্স"), "jobs": ("/jobs/", "চাকরির খবর"), "gk": ("/gk/", "জিকে")}
def page_cat(notes, cat, path, h1, lead, title, desc):
    items = [n for n in notes if n["cat"] == cat]
    h = head(title, desc, path, [breadcrumb([("হোম", "/"), (h1, path)]), item_list(items)])
    cards = "".join(note_card(n, i) for i, n in enumerate(items)) or '<p style="text-align:center">শিগগিরই আসছে।</p>'
    return h + header(path) + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › {h1}</div><h1>{h1}</h1><p>{lead}</p>
<div class="btns" style="margin-top:24px"><a class="btn tg" href="{TG}" target="_blank" rel="noopener">✈️ রোজের খবর Telegram-এ</a></div></div></section>
<section><div class="wrap"><div class="ngrid">{cards}</div></div></section>
{tg_band()}
""" + FOOT

def page_notes_index(notes):
    h = head("ফ্রি পড়া — WBPSC, রেল ও পুলিশের অঙ্ক, রিজনিং, ইংরেজির নোট ও MCQ | চাকরির পাঠশালা",
             "বিনা খরচে বাংলায় সূত্র, সমাধান করা উদাহরণ আর উত্তরসহ অনুশীলনী MCQ — WBPSC Clerkship, IDO, রেল ও WBP/KP পরীক্ষার জন্য। নিয়মিত নতুন লেখা।",
             "/notes/", [breadcrumb([("হোম", "/"), ("ফ্রি পড়া", "/notes/")]),
                         {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                             {"@type": "ListItem", "position": i, "url": f"{BASE}/notes/{n['slug']}/"} for i, n in enumerate(notes, 1)]}])
    groups = note_groups(notes)
    jump = "".join(f'<a class="btn ghost" href="#{k}">{hh.split(" — ")[0]} ({bn(len(ns))})</a>' for k, hh, _, ns in groups)
    cards = "".join(f'<section id="{k}" style="scroll-margin-top:90px;padding:26px 0"><div class="wrap"><div class="sec-head rv"><h2>{hh}</h2><p>{sub}</p></div><div class="ngrid">{"".join(note_card(n, i) for i, n in enumerate(ns))}</div></div></section>' for k, hh, sub, ns in groups)
    return h + header("/notes/") + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › ফ্রি পড়া</div><h1>ফ্রি পড়া ও অনুশীলনী MCQ</h1>
<p>প্রতিটা টপিকের সূত্র, সমাধান করা উদাহরণ আর নিজে যাচাই করার MCQ — পুরোপুরি বিনা খরচে। উত্তরে টিপলেই সঠিক-ভুল দেখাবে।</p><div class="btns" style="margin-top:20px;flex-wrap:wrap">{jump}</div></div></section>
{cards}
{tg_band()}
""" + FOOT

def rss(notes):
    items = "".join(f"""<item><title>{_html.escape(n['title'])}</title><link>{BASE}/notes/{n['slug']}/</link><guid>{BASE}/notes/{n['slug']}/</guid><pubDate>{datetime.datetime.strptime(n['date'],'%Y-%m-%d').strftime('%a, %d %b %Y 06:00:00 +0530')}</pubDate><description>{_html.escape(n['desc'])}</description></item>""" for n in notes[:30])
    return f"""<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>চাকরির পাঠশালা — ফ্রি পড়া</title><link>{BASE}/notes/</link><description>বাংলায় চাকরির পরীক্ষার নোট ও MCQ</description><language>bn</language>{items}</channel></rss>"""

WM_TEXT = "চাকরির পাঠশালা"
_WM_RE = re.compile(r'(<(?:div|figure) class="dgm"[^>]*>\s*<svg\b[^>]*viewBox="([\d.\- ]+)"[^>]*>)(.*?)(</svg>)', re.S)

def _wm_svg(m):
    try: x, y, w, h = [float(v) for v in m.group(2).split()]
    except ValueError: return m.group(0)
    cx, cy, fs = x + w/2, y + h/2, max(14, min(w, h) * 0.085)
    mark = (f'<g class="wm" pointer-events="none" opacity="0.13" transform="rotate(-28 {cx:.0f} {cy:.0f})">'
            f'<text x="{cx:.0f}" y="{cy:.0f}" text-anchor="middle" dominant-baseline="middle" font-size="{fs:.0f}" font-weight="700" fill="#b45309">{WM_TEXT}</text>'
            f'<text x="{cx:.0f}" y="{cy + fs*1.05:.0f}" text-anchor="middle" font-size="{fs*0.45:.0f}" fill="#b45309">chakrirpathshala.in</text></g>'
            f'<text x="{x + w - 6:.0f}" y="{y + h - 6:.0f}" text-anchor="end" font-size="{max(10, fs*0.42):.0f}" fill="#92400e" opacity="0.55">© চাকরির পাঠশালা</text>')
    return m.group(1) + m.group(3) + mark + m.group(4)

def watermark(s):
    """প্রতিটা ছবি/ফ্লোচার্টের (.dgm) ভেতরে চাকরির পাঠশালার জলছাপ বসায় — স্ক্রিনশট বা কপি করলেও থাকে।"""
    return _WM_RE.sub(_wm_svg, s)


# ---- ছবি: প্রতিটা কার্ড ও পাতার মাথায় বিষয়ের ছবি (src/assets/pics/<key>.webp, <key>_s.webp) ----
PIC_RULES = [
    ("reasoning", ["রিজনিং", "Reasoning", "যুক্তি"]),
    ("ido", ["IDO", "শিল্প নিরাপত্তা", "কারখানা", "Factories"]),
    ("current", ["কারেন্ট", "Current"]),
    ("gkquiz", ["কুইজ", "Quiz", "quiz"]),
    ("jobs", ["চাকরির খবর", "বিজ্ঞপ্তি"]),
    ("analysis", ["বিশ্লেষণ", "PYQ", "নম্বরের ভাগ"]),
    ("english", ["ইংরেজি", "Preposition", "Subject-Verb", "English"]),
    ("westbengal", ["পশ্চিমবঙ্গ", "বাংলার"]),
    ("polity", ["সংবিধান", "রাজনীতি", "মৌলিক অধিকার", "Polity"]),
    ("economy", ["অর্থনীতি", "পরিকল্পনা", "নীতি আয়োগ"]),
    ("environment", ["পরিবেশ", "বায়ুমণ্ডল", "ওজোন"]),
    ("geography", ["ভূগোল", "অক্ষাংশ", "ম্যাপ", "মানচিত্র"]),
    ("history", ["ইতিহাস", "পলাশি", "প্রাচীন", "মধ্যযুগ", "সাল সাজান"]),
    ("science", ["বিজ্ঞান", "হৃৎপিণ্ড", "রক্ত", "বল ও", "শক্তি", "Science"]),
    ("math", ["অঙ্ক", "সুদ", "অংশীদারি", "মিশ্রণ", "বাট্টা", "সময় ও কার্য", "ঘড়ি", "সূত্র"]),
    ("railway", ["রেল", "গ্রুপ-D", "Group D", "NTPC"]),
    ("games", ["গেম", "খেলুন"]),
    ("store", ["দোকান", "PDF", "স্যাম্পল"]),
]
FALLBACK = {"english": "othergk", "reasoning": "math", "railway": "jobs", "ido": "science", "games": "gkquiz", "store": "analysis", "students": "current"}
def _have(k): return os.path.exists(os.path.join(HERE, "src", "assets", "pics", k + ".webp"))
def _ok(k): return k if _have(k) else FALLBACK.get(k, "othergk")
def pic_for(text, default="othergk"):
    for k, kws in PIC_RULES:
        if any(w in text for w in kws): return _ok(k)
    return _ok(default)
_NC_RE = re.compile(r'(<(a|div|article) class="ncard[^"]*"[^>]*>)(.*?)(</\2>)', re.S)
def _nc(m):
    if 'class="nimg"' in m.group(3) or 'data-nopic' in m.group(1): return m.group(0)
    t = re.sub(r"<[^>]+>", " ", m.group(3))
    k = news_pic(t, seed=len(t)) if "current-affairs-20" in m.group(1) else pic_for(t)
    return m.group(1) + f'<img class="nimg" src="/assets/pics/{k}_s.webp" alt="" loading="lazy" width="640" height="360">' + m.group(3) + m.group(4)
PAGE_PIC = [("/store/", "store"), ("/free/", "store"), ("/about/", "students"), ("/current-affairs/", "current"), ("/jobs/", "jobs"), ("/quiz/", "gkquiz"), ("/gk/", "othergk"), ("/pyq/", "analysis"), ("/games/", "games")]
def decorate(s, path):
    s = _NC_RE.sub(_nc, s)
    p = "/" + path.replace("index.html", "")
    m = re.search(r"<h1>(.*?)</h1>", s, re.S)
    h1 = re.sub(r"<[^>]+>", " ", m.group(1)) if m else ""
    key = None
    if p.startswith("/notes/") and p != "/notes/": key = pic_for(h1 + " " + (re.search(r'<div class="crumb">(.*?)</div>', s, re.S) or [None, ""])[1], "othergk")
    else:
        for pre, k in PAGE_PIC:
            if p.startswith(pre): key = k if p == pre else pic_for(h1, k); break
    if p.startswith("/notes/current-affairs-"):
        fm = re.search(r'class="nfig"><img src="/assets/pics/(\w+?)_s\.webp"', s)
        if fm: key = fm.group(1)
    if key and p.startswith("/notes/") and p != "/notes/":  # Article schema-য় পাতার নিজের ছবি (og:image png-ই থাকে, শেয়ারের জন্য)
        s = s.replace(f'"image": "{BASE}/assets/og.png"', f'"image": "{BASE}/assets/pics/{_ok(key)}.webp"', 1)
    if p == "/notes/": key = "students"
    if p == "/": key = "students"
    if key: key = _ok(key)
    if key:
        s = s.replace('<section class="phero"', f'<section class="phero has-pic" style="--pic:url(/assets/pics/{key}.webp)"', 1)
        s = s.replace('<section class="hero"', f'<section class="hero has-pic" style="--pic:url(/assets/pics/{key}.webp)"', 1)
    return s

_SL = re.compile(r"([A-Za-z০-৯)%])/(?=[০-৯])")  # ২৪ ডিসে ২০২৬: "ab/১০০"-তে / আর ১ গায়ে লেগে পড়া যেত না, তাই দু'পাশে সরু ফাঁক
_FB = re.compile(r'<div class="fbox">.*?</div>', re.S)  # সূত্রের বাক্সে / না লিখে ÷, বাকি সূত্রের সঙ্গে মিলিয়ে
def write(path, s):
    if path.endswith(".html"): s = decorate(watermark(s), path)
    if path.endswith((".html", ".json")) and not path.endswith(("sitemap.xml", "site.webmanifest")): s = _SL.sub("\\1\u2009/\u2009", s)
    if path.endswith(".html"): s = _FB.sub(lambda m: m.group(0).replace("\u2009/\u2009", " ÷ "), s)
    full = os.path.join(DIST, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(s)

def main():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(HERE, "src"), DIST)
    for p in PRODUCTS: PBY[p["id"]] = p
    notes = load_notes()
    write("index.html", page_home(notes))
    write("store/index.html", page_store())
    write("free/index.html", page_free())
    write("about/index.html", page_about())
    write("404.html", page_404())
    write("notes/index.html", page_notes_index(notes))
    for n in notes: write(f"notes/{n['slug']}/index.html", page_note(n, notes))
    write("feed.xml", rss(notes))
    import games, pyq, extra, pyq_analysis, mocktest, mapstudy, typingtest, practice, lastmin, freemock, charts, retain, toolkit, part2, searchidx
    pr_pages = practice.pages(head, header, FOOT, breadcrumb, tg_band, BASE)
    lm_pages = lastmin.pages(head, header, FOOT, breadcrumb, tg_band, quiz_html)
    fm_pages = freemock.pages(head, header, FOOT, breadcrumb, tg_band, BASE)
    fm_pages.update(charts.pages(head, header, FOOT, breadcrumb, tg_band, BASE))
    fm_pages.update(retain.pages(head, header, FOOT, breadcrumb, tg_band, BASE))
    fm_pages.update(toolkit.pages(head, header, FOOT, breadcrumb, tg_band, BASE))
    fm_pages.update(part2.pages(head, header, FOOT, breadcrumb, tg_band, BASE))
    for p, d in retain.data_files().items(): write(p, json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    for p, html in list(pr_pages.items()) + list(lm_pages.items()) + list(fm_pages.items()): write(p, html)
    for p, html in typingtest.pages(head, header, FOOT, breadcrumb, tg_band).items(): write(p, html)
    map_pages = mapstudy.pages(head, header, FOOT, breadcrumb, tg_band, bn, quiz_html, BASE, map_cta)
    for p, html in map_pages.items(): write(p, html)
    mock_pages = mocktest.pages(head, header, FOOT, breadcrumb, BASE)
    for p, html in mock_pages.items(): write(p, html)
    md = os.path.join(HERE, "mockdata")
    if os.path.isdir(md):
        for pk in os.listdir(md):
            for fn in os.listdir(os.path.join(md, pk)):
                if fn != "index.json" and fn.endswith(".json"):
                    os.makedirs(os.path.join(DIST, "mock", "data", pk), exist_ok=True)
                    if fn.endswith(".enc.json"): shutil.copy(os.path.join(md, pk, fn), os.path.join(DIST, "mock", "data", pk, fn))
                    else: open(os.path.join(DIST, "mock", "data", pk, fn), "w", encoding="utf-8").write(_SL.sub("\\1\u2009/\u2009", open(os.path.join(md, pk, fn), encoding="utf-8").read()))
    for p, html in games.pages(head, header, FOOT, breadcrumb, tg_band, BASE).items(): write(p, html)
    for p, html in pyq.pages(head, header, FOOT, breadcrumb, tg_band, bn, link, PBY, BASE, TODAY).items(): write(p, html)
    an_pages = pyq_analysis.pages(head, header, FOOT, breadcrumb, tg_band, bn, quiz_html, link, PBY, {e['slug']: e for e in pyq.EXAMS}, TODAY)
    for p, html in an_pages.items(): write(p, html)
    extra_pages = extra.pages(notes, head, header, FOOT, breadcrumb, tg_band, bn, bn_date, note_card, quiz_html, BASE, TODAY)
    for p, html in extra_pages.items(): write(p, html)
    write("current-affairs/index.html", page_cat(notes, "ca", "/current-affairs/", "কারেন্ট অ্যাফেয়ার্স",
        "রোজের গুরুত্বপূর্ণ খবর বাংলায় — প্রতিটা দুটো সূত্রে যাচাই করা, সঙ্গে MCQ। পুরো ফ্রি।",
        "কারেন্ট অ্যাফেয়ার্স বাংলায় — রোজের খবর ও MCQ (WBP, রেল, SSC, WBPSC) | চাকরির পাঠশালা",
        "রোজের কারেন্ট অ্যাফেয়ার্স বাংলায় — জাতীয়, পশ্চিমবঙ্গ, খেলা, পুরস্কার, প্রতিরক্ষার ১০টা খবর, দুটো সূত্রে যাচাই, উত্তরসহ MCQ। WBP, KP, রেল, SSC, WBPSC-র জন্য ফ্রি।"))
    write("jobs/index.html", page_cat(notes, "jobs", "/jobs/", "চাকরির খবর",
        "পশ্চিমবঙ্গ, রেল, SSC ও পুলিশের খোলা ফর্ম আর শেষ তারিখ — বাংলায়, অফিসিয়াল সাইটের ঠিকানাসহ। পুরো ফ্রি।",
        "চাকরির খবর বাংলায় — WBPSC, রেল, SSC, পুলিশের নতুন বিজ্ঞপ্তি ও শেষ তারিখ | চাকরির পাঠশালা",
        "পশ্চিমবঙ্গ ও কেন্দ্রের সরকারি চাকরির নতুন বিজ্ঞপ্তি, পদ সংখ্যা, আবেদনের তারিখ ও অফিসিয়াল সাইট — বাংলায়, রোজ আপডেট, ফ্রি।"))
    # lastmod শুধু যেখানে আসল তারিখ জানা (লেখার তারিখ) — রোজ সব পাতায় আজকের তারিখ দিলে Google lastmod-কে বিশ্বাস করে না (৯ ডিসে ২০২৬)
    def newest(f=lambda n: True): return max((n.get("updated", n["date"]) for n in notes if f(n)), default="")
    D_ALL, D_CA, D_JOB, D_GK = newest(), newest(lambda n: n["cat"] == "ca"), newest(lambda n: n["cat"] == "jobs"), newest(lambda n: n["cat"] == "gk")
    urls = [("/", "1.0", "daily", D_ALL), ("/store/", "0.9", "daily", ""), ("/notes/", "0.9", "daily", D_ALL), ("/current-affairs/", "0.9", "daily", D_CA), ("/jobs/", "0.9", "daily", D_JOB), ("/free/", "0.8", "weekly", ""), ("/about/", "0.4", "monthly", "")]
    urls += [(f"/notes/{n['slug']}/", "0.8", "monthly", n.get("updated", n["date"])) for n in notes]
    urls += [("/typing/", "0.9", "daily", ""), ("/games/", "0.9", "weekly", ""), ("/pyq/", "0.9", "weekly", ""), ("/gk/", "0.9", "daily", D_GK), ("/quiz/", "0.9", "daily", D_GK), ("/current-affairs/monthly/", "0.9", "monthly", "")]
    urls += [("/" + p[:-len("index.html")], "0.9" if p == "map/index.html" else "0.8", "monthly", "") for p in map_pages]
    urls += [("/" + p[:-len("index.html")], "0.9", "weekly", "") for p in an_pages]
    urls += [("/" + p[:-len("index.html")], "0.8", "weekly", "") for p in list(games.pages(head, header, FOOT, breadcrumb, tg_band, BASE)) + list(pyq.pages(head, header, FOOT, breadcrumb, tg_band, bn, link, PBY, BASE, TODAY)) + list(extra_pages) if p.count("/") > 1 and p.endswith("index.html") and p not in ("games/index.html", "pyq/index.html", "gk/index.html", "quiz/index.html", "current-affairs/monthly/index.html")]
    urls += [("/" + p[:-len("index.html")], "0.9" if p.count("/") < 3 else "0.7", "weekly", "") for p, html in mock_pages.items() if 'content="noindex' not in html]
    urls += [("/" + p[:-len("index.html")], "0.9" if p.count("/") < 3 else "0.7", "weekly", "") for p in list(pr_pages) + list(lm_pages) + list(fm_pages)]
    LM = {f"/pyq/{e['slug']}/": e["checked"] for e in pyq.EXAMS if e.get("checked")}
    LM.update({u: "2026-12-10" for u, *_ in urls if u.startswith("/map/")})  # ম্যাপের পাতা বদলালে এই তারিখ বদলাও
    urls = [(u, p, c, lm or LM.get(u, "")) for u, p, c, lm in urls]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{BASE}{u}</loc>{f'<lastmod>{lm}</lastmod>' if lm else ''}<changefreq>{c}</changefreq><priority>{p}</priority></url>\n" for u, p, c, lm in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("search/index.html", searchidx.page(head, header, FOOT, breadcrumb, tg_band, 1))
    write("data/search.json", json.dumps(searchidx.build(DIST, [u for u, *_ in urls]), ensure_ascii=False, separators=(",", ":")))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("site.webmanifest", json.dumps({"name": "চাকরির পাঠশালা", "short_name": "পাঠশালা", "start_url": "/", "display": "standalone",
        "background_color": "#fff8ef", "theme_color": "#0b1533", "icons": [{"src": "/assets/logo-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"}]}, ensure_ascii=False))
    write("_headers", "/assets/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n")
    print("built", DIST, "base", BASE)

if __name__ == "__main__":
    main()
