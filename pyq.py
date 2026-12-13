# চাকরির পাঠশালা — পরীক্ষা বিশ্লেষণ (আগের বছরের প্রশ্নের ধরন)। build.py থেকে ডাকা হয়।
# নিয়ম: প্রতিটা সংখ্যা সূত্রসহ; অনিশ্চিত/পরস্পরবিরোধী তথ্য হলে সেটা স্পষ্ট লেখা।

EXAMS = [
 dict(slug="wbp-constable", name="WBP কনস্টেবল", full="পশ্চিমবঙ্গ পুলিশ কনস্টেবল (চূড়ান্ত লিখিত)", cat="police", product=2440296,
      qs=85, marks=85, time="৬০ মিনিট", neg="প্রতি ভুলে ¼ নম্বর কাটা",
      sections=[("সাধারণ জ্ঞান ও সচেতনতা", 25), ("প্রাথমিক গণিত (মাধ্যমিক মান)", 25), ("রিজনিং", 25), ("ইংরেজি", 10)],
      last="সর্বশেষ লিখিত পরীক্ষা হয়েছে ৩০ নভেম্বর ২০২৫, ৮৫টি প্রশ্ন, ১ ঘণ্টা, OMR-এ।",
      attempts=[("সাধারণ জ্ঞান", "১৭–২০"), ("রিজনিং", "১৮–২০"), ("গণিত", "১৪–১৭"), ("ইংরেজি", "৭–৯"), ("মোট", "৫৬–৬৩")],
      attempts_src="Testbook-এর পরীক্ষা-পরবর্তী বিশ্লেষণ (প্রার্থীদের মত অনুযায়ী, আনুমানিক)",
      level="সাধারণ জ্ঞান ও গণিত মাঝারি, রিজনিং সহজ থেকে মাঝারি, ইংরেজি সহজ (প্রার্থীদের মত)।",
      topics={"সাধারণ জ্ঞান": "ভারতের ইতিহাস ও স্বাধীনতা আন্দোলন, সংবিধান ও রাজনীতি, ভারত ও পশ্চিমবঙ্গের ভূগোল, পশ্চিমবঙ্গের জিকে, অর্থনীতি ও সরকারি প্রকল্প, সাধারণ বিজ্ঞান, খেলা ও কারেন্ট অ্যাফেয়ার্স",
              "গণিত": "সরল-চক্রবৃদ্ধি সুদ, শতকরা, লাভ-ক্ষতি, অনুপাত, গড়, সময়-দূরত্ব, অংশীদারি, পরিমিতি, দ্বিঘাত সমীকরণ",
              "রিজনিং": "সংখ্যা সিরিজ, দিক নির্ণয়, রক্তের সম্পর্ক, সাদৃশ্য, কোডিং-ডিকোডিং, সময়ের ক্রম",
              "ইংরেজি": "শব্দভাণ্ডার, প্রতিশব্দ-বিপরীতশব্দ, ব্যাকরণ, বাক্যের ভুল"},
      tips=["৮৫ প্রশ্নে ৬০ মিনিট, মানে প্রতি প্রশ্নে ৪২ সেকেন্ডের মতো। সাধারণ জ্ঞান আর ইংরেজি আগে সেরে গণিতের জন্য সময় বাঁচান।",
            "ভুলে ¼ কাটে, তাই দুটো অপশন বাদ দিতে পারলে তবেই আন্দাজ করুন।",
            "পশ্চিমবঙ্গের জেলা, নদী, প্রকল্প আর মনীষীদের নিয়ে প্রশ্ন বেশি আসে, এগুলো আলাদা খাতায় রাখুন।"],
      sources=[("Testbook — WBP Constable Question Paper 2025", "https://testbook.com/news/wbp-constable-question-paper-2025/"),
               ("Adda247 — WBP Constable Syllabus & Exam Pattern", "https://www.adda247.com/jobs/wb-police-constable-syllabus")]),
 dict(slug="wbpsc-clerkship", name="WBPSC Clerkship", full="WBPSC ক্লার্কশিপ পরীক্ষা (Part-I, MCQ)", cat="clerk", product=2441630,
      qs=100, marks=100, time="৯০ মিনিট", neg="ভুলে ¼ কাটা (বেশিরভাগ সূত্রে), অ্যাডমিট কার্ডের নির্দেশে মিলিয়ে নিন",
      sections=[("সাধারণ জ্ঞান (General Studies)", 40), ("ইংরেজি", 30), ("পাটিগণিত", 30)],
      checked="2026-12-10", extra="clerkship",
      h1="WBPSC Clerkship ২০২৬: পরীক্ষার তারিখ, সিলেবাস, নম্বরের ভাগ ও ১৫ দিনের প্রস্তুতি",
      seo_title="WBPSC Clerkship পরীক্ষা ২৬–২৭ ডিসেম্বর ২০২৬ — সিলেবাস ও প্রস্তুতি",
      seo_desc="WBPSC Clerkship Part-I ২৬ ও ২৭ ডিসেম্বর ২০২৬: সেশনের সময়, অ্যাডমিট কার্ড, ১০০ নম্বরের সিলেবাস, নেগেটিভ মার্কিং, ১৫ দিনের রুটিন আর ফ্রি মক — বাংলায়।",
      last="আগের বারের Part-I পরীক্ষা হয়েছিল ১৬ ও ১৭ নভেম্বর ২০২৪; WBPSC প্রশ্নপত্র নিজের সাইটে (psc.wb.gov.in) দিয়েছিল। Part-II-তে ইংরেজি ৫০ + বাংলা/হিন্দি/উর্দু/নেপালি/সাঁওতালি ৫০ নম্বরের লিখিত পরীক্ষা।",
      attempts=[], attempts_src="",
      level="২০২৪-এ সাধারণ জ্ঞান মাঝারি থেকে কঠিন, ইংরেজি মাঝারি, পাটিগণিত সহজ থেকে মাঝারি (Adda247-এর প্রার্থী-মত)।",
      topics={"সাধারণ জ্ঞান": "ভারতের ভূগোল, ইতিহাস ও সংস্কৃতি, রাজনীতি, অর্থনীতি, বিজ্ঞান, বিখ্যাত স্থান, আন্তর্জাতিক বিষয়, কারেন্ট অ্যাফেয়ার্স",
              "পাটিগণিত": "অনুপাত-সমানুপাত, শতকরা, লাভ-ক্ষতি, সরল সুদ, ভগ্নাংশ, ল.সা.গু-গ.সা.গু, গড়, সময় ও কাজ, সময় ও দূরত্ব",
              "ইংরেজি": "প্রতিশব্দ-বিপরীতশব্দ, ব্যাকরণ, বাক্য গঠন, শব্দভাণ্ডার"},
      tips=["সাধারণ জ্ঞানে ৪০ নম্বর, সবচেয়ে বড় ভাগ। কিন্তু পাটিগণিতের ৩০ নম্বর সবচেয়ে নিশ্চিত, অনুশীলনে এটা পুরো তুলে নেওয়া যায়।",
            "আগের বছরের প্রশ্নপত্র psc.wb.gov.in-এ পাওয়া যায়। অন্তত গত ৩টে সেট ঘড়ি ধরে সমাধান করুন।",
            "ইংরেজিতে ভুল বেশি হয় Preposition, Subject-Verb Agreement আর Error Spotting-এ।"],
      sources=[("Adda247 — WBPSC Clerkship Exam Analysis 2024", "https://adda247.com/exams/west-bengal/wbpsc-clerkship-exam-analysis-2024"),
               ("FreeJobAlert — WBPSC Clerkship Syllabus & Exam Pattern", "https://www.freejobalert.com/articles/wbpsc-clerk-syllabus-and-exam-pattern-3071113"),
               ("Adda247 — Clerkship Question Paper 2024 (psc.wb.gov.in-এ প্রকাশ)", "https://adda247.com/exams/west-bengal/wbpsc-clerkship-question-paper-2024-shift-wise-paper"),
               ("Testbook — Clerkship Exam Date 2026 (সেশনের সময়সূচি)", "https://testbook.com/news/wbpsc-clerkship-exam-date-2026-out/"),
               ("Adda247 — Clerkship Exam Date 2026 (নম্বর, নেগেটিভ, পাশ নম্বর)", "https://www.adda247.com/exams/west-bengal/wbpsc-clerkship-exam-date-2026/"),
               ("Adda247 — Clerkship Syllabus", "https://www.adda247.com/exams/west-bengal/wbpsc-clerkship-syllabus/")]),
 dict(slug="wbpsc-miscellaneous", name="WBPSC Miscellaneous", full="WBPSC মিসলেনিয়াস সার্ভিসেস (প্রিলিমস)", cat="clerk", product=None,
      qs=100, marks=200, time="৯০ মিনিট", neg="বিজ্ঞপ্তিতে দেখে নিন",
      sections=[("সাধারণ জ্ঞান (৭৫ প্রশ্ন × ২)", 150), ("পাটিগণিত (২৫ প্রশ্ন × ২)", 50)],
      last="২০২৪-এর প্রিলিমস হয়েছিল ১৫ সেপ্টেম্বর ২০২৪। কম পরিচিত, কিন্তু একসঙ্গে অনেক গ্রুপ-বি/সি পদের পরীক্ষা।",
      attempts=[], attempts_src="",
      level="মোট নম্বরের তিন-চতুর্থাংশ সাধারণ জ্ঞান থেকে, তাই জিকে-ই এখানে আসল লড়াই।",
      topics={"সাধারণ জ্ঞান": "ইতিহাস, ভূগোল, রাজনীতি, অর্থনীতি, বিজ্ঞান, কারেন্ট অ্যাফেয়ার্স (৭৫টি প্রশ্ন)",
              "পাটিগণিত": "শতকরা, লাভ-ক্ষতি, সুদ, অনুপাত, গড়, সময়-কাজ, সময়-দূরত্ব (২৫টি প্রশ্ন)"},
      tips=["প্রতিটা প্রশ্ন ২ নম্বরের, তাই একটা ভুলও দামী।",
            "জিকে-তে ৭৫টি প্রশ্ন। রোজের কারেন্ট অ্যাফেয়ার্স আর আমাদের জিকে অধ্যায়গুলো এখানে সবচেয়ে কাজে লাগবে।"],
      sources=[("PW — WBPSC Miscellaneous Exam Analysis 2024", "https://www.pw.live/state-psc/exams/wbpsc-miscellaneous-exam-analysis-2024")]),
 dict(slug="wb-excise-constable", name="WB আবগারি কনস্টেবল", full="পশ্চিমবঙ্গ আবগারি কনস্টেবল (প্রিলিমিনারি লিখিত)", cat="police", product=None,
      qs=100, marks=100, time="৬০ মিনিট", neg="প্রতি ভুলে ¼ নম্বর কাটা",
      sections=[("বাংলা/নেপালি ভাষা", 50), ("সাধারণ সচেতনতা ও রিজনিং", 50)],
      last="প্রিলিমিনারির পরে PMT/PET, তারপর ৯০ নম্বরের চূড়ান্ত লিখিত (সাধারণ জ্ঞান, ইংরেজি, গণিত, রিজনিং) আর ইন্টারভিউ।",
      attempts=[], attempts_src="",
      level="কম আলোচিত পরীক্ষা। প্রিলিমিনারির অর্ধেক নম্বর বাংলা ভাষায়, যেখানে বাঙালি প্রার্থী অনেকটা এগিয়ে যেতে পারেন।",
      topics={"বাংলা": "ব্যাকরণ (সন্ধি, সমাস, কারক), বানান, বাগধারা, প্রতিশব্দ-বিপরীতশব্দ, অনুচ্ছেদ পড়ে উত্তর",
              "সাধারণ সচেতনতা ও রিজনিং": "পশ্চিমবঙ্গ ও ভারতের জিকে, কারেন্ট অ্যাফেয়ার্স, সাধারণ রিজনিং"},
      tips=["বাংলা ব্যাকরণের ৫০ নম্বর সবচেয়ে বেশি অবহেলা হয়। রোজ ২০ মিনিট দিলেই বড় সুবিধা।",
            "চূড়ান্ত লিখিত পরীক্ষার জন্য WBP কনস্টেবলের প্রস্তুতিই প্রায় কাজে লাগে।"],
      sources=[("Testbook — WB Excise Constable Exam Pattern", "https://testbook.com/amp/wb-excise-constable/exam-analysis"),
               ("Freshersnow — WB Excise Constable Syllabus", "https://www.freshersnow.com/wb-police-excise-constable-syllabus/")]),
 dict(slug="wbssc-group-d", name="WBSSC গ্রুপ ডি", full="WBSSC গ্রুপ-ডি (স্কুলের অশিক্ষক কর্মী)", cat="other", product=None,
      qs=45, marks=45, time="১ ঘণ্টা", neg="নেগেটিভ মার্কিং নেই",
      sections=[("সাধারণ জ্ঞান", 15), ("কারেন্ট অ্যাফেয়ার্স", 15), ("পাটিগণিত", 15)],
      last="লিখিত পরীক্ষার পর ইন্টারভিউ। নতুন নিয়মে নম্বরের ভাগ নিয়ে কিছু সূত্রে ৪০ নম্বরের কথাও আছে, তাই বিজ্ঞপ্তি দেখে নিন।",
      attempts=[], attempts_src="",
      level="প্রশ্ন কম, তাই একটা ভুলেই মেধাতালিকায় অনেক পিছিয়ে পড়া যায়। নির্ভুল হওয়াই আসল কৌশল।",
      topics={"সাধারণ জ্ঞান": "পশ্চিমবঙ্গ ও ভারতের জিকে, ইতিহাস, ভূগোল, বিজ্ঞান",
              "কারেন্ট অ্যাফেয়ার্স": "গত ৬–১২ মাসের জাতীয়, রাজ্য ও আন্তর্জাতিক খবর",
              "পাটিগণিত": "শতকরা, লাভ-ক্ষতি, সুদ, অনুপাত, গড়, সময়-কাজ"},
      tips=["নেগেটিভ নেই, তাই কোনো প্রশ্ন ফাঁকা রাখবেন না।",
            "কারেন্ট অ্যাফেয়ার্সে পুরো এক-তৃতীয়াংশ নম্বর। আমাদের রোজের আর মাসিক কারেন্ট অ্যাফেয়ার্স নিয়মিত পড়ুন।"],
      sources=[("Prepp — WBSSC Group C & D Exam Pattern 2026", "https://prepp.in/wbssc-exam/exam-pattern"),
               ("FreeJobAlert — WBSSC Group D Exam Pattern", "https://www.freejobalert.com/articles/wbssc-group-d-exam-pattern-2025-3012898")]),
 dict(slug="rrb-group-d", name="RRB গ্রুপ ডি", full="রেলওয়ে RRB গ্রুপ-ডি (লেভেল-১) CBT", cat="rail", product=2427095,
      qs=100, marks=100, time="৯০ মিনিট", neg="প্রতি ভুলে ⅓ নম্বর কাটা",
      sections=[("রিজনিং", 30), ("গণিত", 25), ("সাধারণ বিজ্ঞান (দশম শ্রেণি)", 25), ("সাধারণ সচেতনতা ও কারেন্ট অ্যাফেয়ার্স", 20)],
      last="কম্পিউটারে (CBT) একাধিক শিফটে পরীক্ষা। সর্বশেষ বিজ্ঞপ্তি CEN 09/2025, প্রায় ২২,১৯৫টি লেভেল-১ পদ।",
      attempts=[("সাধারণ বিজ্ঞান", "১৭–১৯")], attempts_src="PracticeMock-এর পরীক্ষা-পরবর্তী বিশ্লেষণ (আনুমানিক)",
      level="বিজ্ঞান মূলত NCERT ষষ্ঠ–দশম শ্রেণির ধারণা থেকে, সহজ থেকে মাঝারি।",
      topics={"সাধারণ বিজ্ঞান (২৫)": "পদার্থবিদ্যা ৭–৮, রসায়ন ৯–১০, জীববিদ্যা ৬–৭টি প্রশ্নের মতো আসার সম্ভাবনা (Adda247-এর আনুমানিক ভাগ)। গতি-বল-কাজ-শক্তি, আলো, তড়িৎ, অ্যাসিড-ক্ষার-লবণ, পর্যায় সারণি, কোশ, মানবদেহ",
              "গণিত (২৫)": "সংখ্যাতত্ত্ব, সরলীকরণ, শতকরা, লাভ-ক্ষতি, সুদ, অনুপাত, সময়-কাজ, পরিমিতি, বীজগণিত-জ্যামিতির মূল সূত্র",
              "রিজনিং (৩০)": "সাদৃশ্য, সিরিজ, কোডিং, রক্তের সম্পর্ক, দিক, সিলোজিজম, ছবির রিজনিং, ঘড়ি-ক্যালেন্ডার",
              "সাধারণ সচেতনতা (২০)": "কারেন্ট অ্যাফেয়ার্স, খেলা, পুরস্কার, সংস্কৃতি, সরকারি প্রকল্প, স্ট্যাটিক জিকে"},
      tips=["সবচেয়ে বেশি নম্বর রিজনিংয়ে (৩০)। এটা অনুশীলনে পুরো তোলা যায়, তাই আগে এখানে জোর দিন।",
            "⅓ নেগেটিভ, তাই ১০০টা ছোঁয়ার চেষ্টা নয়, নিশ্চিত ৭০–৮০টা ঠিক করাই লক্ষ্য।",
            "বিজ্ঞান = NCERT। আমাদের রেলের বিজ্ঞান সেট আর 'চোখে দেখা বিজ্ঞান' এখানে সরাসরি কাজে লাগবে।"],
      sources=[("PW — RRB Group D Syllabus 2026 (CEN 09/2025)", "https://www.pw.live/exams/railway/rrb-group-d-syllabus"),
               ("Adda247 — RRB Group D Syllabus (বিজ্ঞানের আনুমানিক ভাগ)", "https://adda247.com/jobs/rrb-group-d-syllabus"),
               ("PracticeMock — RRB Group D Exam Analysis", "https://www.practicemock.com/blog/rrb-group-d-general-science-pdf/amp/?p=180475")]),
 dict(slug="rrb-ntpc", name="RRB NTPC", full="রেলওয়ে RRB NTPC (CBT-1 ও CBT-2)", cat="rail", product=None,
      qs=100, marks=100, time="৯০ মিনিট", neg="প্রতি ভুলে ⅓ নম্বর কাটা",
      sections=[("সাধারণ সচেতনতা", 40), ("গণিত", 30), ("রিজনিং", 30)],
      last="CBT-2-তে ১২০টি প্রশ্ন: সাধারণ সচেতনতা ৫০, গণিত ৩৫, রিজনিং ৩৫, সময় ৯০ মিনিট।",
      attempts=[], attempts_src="",
      level="সাধারণ সচেতনতাই সবচেয়ে বড় ভাগ, প্রায় ৪০%।",
      topics={"সাধারণ সচেতনতা": "কারেন্ট অ্যাফেয়ার্স, ইতিহাস, ভূগোল, রাজনীতি, অর্থনীতি, বিজ্ঞান, খেলা, কম্পিউটারের মূল ধারণা",
              "গণিত": "সংখ্যাতত্ত্ব, দশমিক-ভগ্নাংশ, ল.সা.গু-গ.সা.গু, শতকরা, লাভ-ক্ষতি, সুদ, সময়-কাজ, পরিমিতি, পরিসংখ্যান",
              "রিজনিং": "সিরিজ, কোডিং, সাদৃশ্য, সিলোজিজম, ভেন চিত্র, ধাঁধা, গাণিতিক ক্রিয়া"},
      tips=["সাধারণ সচেতনতায় ৪০ নম্বর। রোজের কারেন্ট অ্যাফেয়ার্স আর মাসিক সংকলন নিয়মিত রিভিশন করুন।",
            "CBT-1 শুধু বাছাই। চূড়ান্ত মেধাতালিকা হয় CBT-2-র নম্বরে, তাই প্রস্তুতি শুরু থেকেই CBT-2-র মানে রাখুন।"],
      sources=[("SATHEE (IIT Kanpur) — RRB NTPC Exam Pattern", "https://rrb.iitk.ac.in/sathee-railway-exams/rrb-exams/rrb-ntpc/rrb-details/exam-pattern"),
               ("Testbook — RRB NTPC Exam Pattern", "https://testbook.com/amp/rrb-ntpc/exam-pattern")]),
 dict(slug="ssc-gd", name="SSC GD কনস্টেবল", full="SSC GD কনস্টেবল (CBE)", cat="police", product=None,
      qs=80, marks=160, time="৬০ মিনিট", neg="প্রতি ভুলে ০.২৫ নম্বর কাটা (সঠিকে +২)",
      sections=[("রিজনিং (২০ × ২)", 40), ("সাধারণ জ্ঞান (২০ × ২)", 40), ("প্রাথমিক গণিত (২০ × ২)", 40), ("ইংরেজি/হিন্দি (২০ × ২)", 40)],
      last="পরীক্ষা ১৩টি আঞ্চলিক ভাষাতেও হয় (বাংলা সহ), প্রশ্ন মাধ্যমিক মানের।",
      attempts=[], attempts_src="",
      level="চারটে ভাগ সমান। ভুলে ০.২৫ কাটে কিন্তু সঠিকে ২ পাওয়া যায়, তাই আন্দাজের ঝুঁকি তুলনায় কম।",
      topics={"রিজনিং": "সাদৃশ্য, সিরিজ, কোডিং, দিক, রক্তের সম্পর্ক, ছবির রিজনিং",
              "সাধারণ জ্ঞান": "ইতিহাস, ভূগোল, সংবিধান, অর্থনীতি, খেলা, সংস্কৃতি, কারেন্ট অ্যাফেয়ার্স",
              "গণিত": "সংখ্যাতত্ত্ব, শতকরা, অনুপাত, গড়, সুদ, লাভ-ক্ষতি, সময়-কাজ, পরিমিতি",
              "ভাষা": "ইংরেজি বা হিন্দির ব্যাকরণ, শব্দভাণ্ডার, অনুচ্ছেদ"},
      tips=["প্রতিটা প্রশ্ন ২ নম্বরের, ৮০টা প্রশ্নে ৬০ মিনিট। প্রতি প্রশ্নে ৪৫ সেকেন্ড।",
            "বাংলায় পরীক্ষা দেওয়া যায়। আমাদের সব নোট বাংলায়, সরাসরি কাজে লাগবে।"],
      sources=[("PW — SSC GD Exam Pattern 2026", "https://store.pw.live/blogs/ssc-exams/ssc-gd-exam-pattern"),
               ("Adda247 — SSC GD Exam Pattern 2026", "https://www.adda247.com/ssc-gd/exam-pattern")]),
]

# ───── সর্বশেষ অবস্থা (১৩ ডিসে ২০২৬ যাচাই): status = পাতার শুরুতে সরাসরি উত্তর, faq_extra = অতিরিক্ত প্রশ্নোত্তর ─────
for _e in EXAMS:
    if _e["slug"] == "rrb-group-d":
        _e.update(checked="2026-12-13",
            status="<b>সর্বশেষ অবস্থা:</b> RRB গ্রুপ ডি (CEN 09/2025, ২২,১৯৫টি লেভেল-১ পদ)-এর CBT হয়েছে ৩ থেকে ২৫ আগস্ট ২০২৬, ফল বেরিয়েছে ১২ নভেম্বর ২০২৬ (জোন ধরে PDF আর স্কোরকার্ড RRB-র আঞ্চলিক সাইটে)। পরের ধাপ শারীরিক পরীক্ষা (PET), তারপর নথি যাচাই ও মেডিক্যাল; PET-এর তারিখ আমরা যে সূত্রগুলো দেখেছি তাতে এখনো ঘোষিত নয়, RRB-র সাইটে দেখুন।",
            last="কম্পিউটারে (CBT) একাধিক শিফটে পরীক্ষা। সর্বশেষ বিজ্ঞপ্তি CEN 09/2025, ২২,১৯৫টি লেভেল-১ পদ; CBT ৩–২৫ আগস্ট ২০২৬-এ হয়ে গেছে।",
            faq_extra=[("RRB গ্রুপ ডি CEN 09/2025-এর ফল কবে বেরিয়েছে?", "CBT-র ফল ১২ নভেম্বর ২০২৬-এ ঘোষণা হয়েছে বলে FreeJobAlert ও অন্য সূত্রে পাওয়া গেছে; জোন ধরে আলাদা PDF আর স্কোরকার্ড আপনার RRB-র সাইটে।"),
                       ("RRB গ্রুপ ডি-র পাশ নম্বর (ন্যূনতম) কত?", "CBT-তে অসংরক্ষিত ও EWS-এর জন্য ৪০%, OBC (নন-ক্রিমি লেয়ার), SC ও ST-র জন্য ৩০%; PwBD প্রার্থীদের ২ নম্বর পর্যন্ত ছাড় থাকতে পারে। কাট-অফ জোনভেদে আলাদা, তাই নিজের RRB-র তালিকা দেখুন।"),
                       ("RRB গ্রুপ ডি-র CBT-র পর কী কী ধাপ?", "শারীরিক দক্ষতা পরীক্ষা (PET), নথি যাচাই ও মেডিক্যাল। PET-এর তারিখ ঘোষণা হলে RRB-র সাইটে, SMS ও ইমেইলে জানানো হবে।")])
        _e["sources"] = _e["sources"] + [("FreeJobAlert — RRB Group D CEN 09/2025 ফল ও স্কোরকার্ড", "https://www.freejobalert.com/articles/rrb-group-d-cen-09-2025-result-2026-3068505"),
                                         ("Shiksha — RRB Group D ২০২৬ (CBT ৩–২৫ আগস্ট, ফল প্রকাশিত)", "https://www.shiksha.com/exams/rrb-group-d-exam")]
    if _e["slug"] == "ssc-gd":
        _e.update(checked="2026-12-13",
            status="<b>সর্বশেষ অবস্থা:</b> SSC GD-র পরের চক্রের (২০২৭) অফিসিয়াল বিজ্ঞপ্তি বেরিয়েছে কিনা আমরা নিশ্চিত সূত্রে মেলাতে পারিনি। অক্টোবর ২০২৬-এর একটা খবরে SSC-র ক্যালেন্ডার ধরে বিজ্ঞপ্তি আসার কথা বলা হয়েছিল, পরীক্ষা পরিকল্পিত ২০২৭-এর জানুয়ারি–মার্চে, আর ৪৫,০০০-এর বেশি পদ 'প্রত্যাশিত' — এগুলো অনুমান, ঘোষণা নয়। আবেদনের আগে ssc.gov.in-এ বিজ্ঞপ্তি দেখে নিন।",
            faq_extra=[("SSC GD-র নতুন বিজ্ঞপ্তি কবে বেরোবে?", "আমরা যে সূত্রগুলো দেখেছি (অক্টোবর ২০২৬ পর্যন্ত) সবই SSC-র ক্যালেন্ডার ধরে অনুমান করছে, অফিসিয়াল তারিখ নয়। সঠিক তারিখ ও পদসংখ্যা ssc.gov.in-এর বিজ্ঞপ্তিতেই পাবেন।")])
        _e["sources"] = _e["sources"] + [("Daily Jagran — SSC GD 2027 (১৯ অক্টোবর ২০২৬, অনুমানভিত্তিক)", "https://www.thedailyjagran.com/education/news/ssc-gd-recruitment-2027-ssc-to-release-gd-constable-notification-likely-to-be-out-soon-check-exam-date-eligibility-and-application-process-10333212")]


COLORS = ["#ff7a1a", "#12b5a5", "#5b6cff", "#ff4d6d", "#ffb020", "#8b5cf6", "#22c55e", "#0ea5e9"]


# ───── পরীক্ষার হাব (১০ ডিসে ২০২৬): ফ্রি মক + অধ্যায়ের লিংক, প্রশ্নোত্তর, Clerkship-এর বিশেষ অংশ ─────
# EXAMS-এর dict-এ ঐচ্ছিক ঘর: h1, seo_title, seo_desc, checked ("YYYY-MM-DD" — তথ্য সত্যি যেদিন মেলানো হলো), extra ("clerkship")।
MOCK = {"wbp-constable": "wbp-constable", "wbpsc-clerkship": "clerkship", "wbpsc-miscellaneous": "wbpsc-misc", "wbssc-group-d": "wbssc-group-d",
        "rrb-group-d": "rrb-group-d", "rrb-ntpc": "rrb-ntpc", "ssc-gd": "ssc-gd"}
# কোন পরীক্ষায় কোন ধরনের লেখা
KIND = {"wbp-constable": ("math", "eng", "gk"), "wbpsc-clerkship": ("math", "eng", "gk"), "wbpsc-miscellaneous": ("math", "gk"), "wb-excise-constable": ("math", "eng", "gk"),
        "wbssc-group-d": ("math", "gk"), "rrb-group-d": ("math", "sci", "gk"), "rrb-ntpc": ("math", "sci", "gk"), "ssc-gd": ("math", "eng", "gk")}
KINDNAME = {"math": "অঙ্ক ও রিজনিং", "eng": "ইংরেজি", "gk": "সাধারণ জ্ঞান", "sci": "বিজ্ঞান"}


def _notes():
    import os, json
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "notes")
    return [json.load(open(os.path.join(d, f), encoding="utf-8")) for f in sorted(os.listdir(d)) if f.endswith(".json")]


def _kind(n):
    import re
    if n["slug"].startswith(("daily-gk-quiz", "current-affairs-", "job-news-")): return None
    if n["cat"] == "clerk":
        return "eng" if re.search(r"preposition|subject-verb|voice|narration|synonym|english|idiom", n["slug"]) else "math"
    if n["cat"] == "rail" or n.get("subject") == "বিজ্ঞান": return "sci"
    return "gk" if n["cat"] == "gk" else None


def hub(e):
    """এই পরীক্ষার ফ্রি অধ্যায় ও মক — নতুন লেখা উঠলে নিজে থেকে যোগ হয়।"""
    ns, out = _notes(), []
    for k in KIND.get(e["slug"], ("gk",)):
        li = "".join(f'<li><a href="/notes/{n["slug"]}/">{(n.get("seo_title") or n["title"])}</a></li>' for n in ns if _kind(n) == k or (k == "gk" and _kind(n) == "sci" and "sci" not in KIND.get(e["slug"], ()) and n["cat"] == "gk"))
        if li: out.append(f"<h3>{KINDNAME[k]}</h3><ul>{li}</ul>")
    m = MOCK.get(e["slug"])
    mk = ""
    if m:
        li = " · ".join(f'<a href="/mock/{m}/{i}/">মক {bnum(i)}</a>' for i in range(1, 6))
        mk = f'<h2>{e["name"]} ফ্রি মক টেস্ট</h2><p>ঘড়ি ধরে, নেগেটিভ মার্কিংসহ, উত্তরের ব্যাখ্যা বাংলায়। প্রথম পাঁচটা ফ্রি: {li}। <a href="/mock/{m}/">সব মকের তালিকা</a></p>'
    return mk + f'<h2>{e["name"]}-এর জন্য ফ্রি অধ্যায়</h2>' + "".join(out)


def bnum(x): return "".join("০১২৩৪৫৬৭৮৯"[int(c)] if c.isdigit() else c for c in str(x))


def clerkship_top():
    return """<h2>WBPSC Clerkship ২০২৬ পরীক্ষা কবে</h2>
<p><b>Part-I পরীক্ষা ২৬ ও ২৭ ডিসেম্বর ২০২৬</b>, মোট তিনটে সেশনে। আপনার সেশন কোনটা, সেটা অ্যাডমিট কার্ডে লেখা থাকবে। অ্যাডমিট কার্ড ১৪ ডিসেম্বর থেকে <a href="https://psc.wb.gov.in" target="_blank" rel="noopener">psc.wb.gov.in</a>-এ পাওয়ার কথা; কমিশন অফিস থেকে আলাদা করে দেয় না, তাই নামিয়ে দুটো প্রিন্ট রেখে দিন।</p>
<table><tr><th>সেশন</th><th>তারিখ</th><th>সময়</th></tr>
<tr><td>প্রথম</td><td>২৬ ডিসেম্বর, শনিবার</td><td>সকাল ১১টা – দুপুর ১২:৩০</td></tr>
<tr><td>দ্বিতীয়</td><td>২৬ ডিসেম্বর, শনিবার</td><td>দুপুর ২:৩০ – বিকেল ৪টে</td></tr>
<tr><td>তৃতীয়</td><td>২৭ ডিসেম্বর, রবিবার</td><td>সকাল ১১টা – দুপুর ১২:৩০</td></tr></table>"""


def clerkship_plan():
    L = lambda u, t: f'<a href="{u}">{t}</a>'
    rows = [
     ("১৫–১৪ দিন আগে", L("/notes/percentage-fraction-table-shortcut/", "শতকরা"), L("/notes/subject-verb-agreement-rules-bengali/", "Subject-Verb Agreement"), L("/notes/fundamental-rights-article-12-35-flowchart/", "মৌলিক অধিকার") + ", " + L("/notes/president-of-india-article-52-78-flowchart/", "রাষ্ট্রপতি")),
     ("১৩–১২ দিন আগে", L("/notes/simple-compound-interest-formula/", "সরল ও চক্রবৃদ্ধি সুদ"), L("/notes/appropriate-preposition-rules-bengali/", "Preposition"), L("/map/wb-districts/", "পশ্চিমবঙ্গের জেলা") + ", " + L("/map/wb-rivers/", "নদী")),
     ("১১–১০ দিন আগে", L("/notes/partnership-formula-shortcut/", "অংশীদারি কারবার"), L("/mock/clerkship/1/", "মক ১") + " দিয়ে ভুলের তালিকা", L("/notes/five-year-plans-india-flowchart-niti-aayog/", "পঞ্চবার্ষিকী পরিকল্পনা")),
     ("৯–৮ দিন আগে", L("/notes/time-work-pipes-cisterns-formula/", "সময়-কার্য, নল-চৌবাচ্চা"), "প্রতিশব্দ, বিপরীতশব্দ", L("/map/india-rivers/", "ভারতের নদী") + ", " + L("/map/india-parks/", "জাতীয় উদ্যান")),
     ("৭–৬ দিন আগে", L("/notes/discount-true-banker-discount/", "বাট্টা ও ছাড়") + ", " + L("/notes/mixture-alligation-rule-shortcut/", "মিশ্রণ"), L("/mock/clerkship/2/", "মক ২"), L("/notes/plassey-to-buxar-british-rule-bengal-flowchart/", "পলাশি থেকে বক্সার")),
     ("৫–৪ দিন আগে", L("/mock/clerkship/3/", "মক ৩") + " ও " + L("/mock/clerkship/4/", "মক ৪"), "আগের ভুলগুলো আবার", L("/current-affairs/monthly/", "মাসিক কারেন্ট অ্যাফেয়ার্স")),
     ("৩–২ দিন আগে", "সূত্রের খাতা একবার", L("/mock/clerkship/5/", "মক ৫"), L("/quiz/polity/", "সংবিধান") + " ও " + L("/quiz/west-bengal-gk/", "পশ্চিমবঙ্গ") + " কুইজ"),
     ("আগের দিন", "নতুন কিছু নয়", "অ্যাডমিট কার্ড, পরিচয়পত্র, কলম গুছিয়ে রাখা", "কেন্দ্রের রাস্তা দেখে নেওয়া, তাড়াতাড়ি ঘুম")]
    tb = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    return f"""<h2>শেষ ১৫ দিনের রুটিন</h2><p>প্রতি দু’দিনে একটা অঙ্কের অধ্যায়, একটা ইংরেজি আর একটা জিকে। নামে চাপলে ফ্রি অধ্যায় বা মক খুলবে। এটা আমাদের সাজানো পরামর্শ, নিজের দুর্বল বিষয় দেখে আগে-পরে করে নিন।</p>
<table><tr><th>কবে</th><th>অঙ্ক</th><th>ইংরেজি / মক</th><th>সাধারণ জ্ঞান</th></tr>{tb}</table>
<h2>ভুলে নম্বর কাটলে আন্দাজ করবেন কিনা — হিসাব</h2>
<p>চারটে অপশন, ঠিক হলে ১, ভুলে ¼ ধরলে: একেবারে না জেনে দাগালে গড়ে লাভ (১ × ¼) − (¼ × ¾) = <b>+০.০৬</b>, প্রায় কিছুই না। একটা অপশন বাদ দিতে পারলে গড়ে <b>+০.১৭</b>, দুটো বাদ দিতে পারলে <b>+০.৩৮</b>। তাই অন্তত একটা অপশন নিশ্চিত বাদ দিতে পারলে তবেই দাগান।</p>
<h2>Part-I-এর পরে কী</h2>
<p>Part-I পেরোলে Part-II লিখিত: ইংরেজি ৫০ আর বাংলা/হিন্দি/উর্দু/নেপালি/সাঁওতালি ৫০, এক ঘণ্টায় — রিপোর্ট, সারাংশ, অনুবাদ। মেধাতালিকা হয় দুই পার্টের নম্বর মিলিয়ে। শেষে কম্পিউটার ও টাইপিং শুধু পাশ করতে হয়: মিনিটে ইংরেজি ২০ বা বাংলা ১০ শব্দ। <a href="/typing/">এখানে ফ্রি টাইপিং প্র্যাকটিস</a> করতে পারেন।</p>"""


CLERK_QA = [
 ("WBPSC Clerkship ২০২৬ পরীক্ষা কবে?", "Part-I পরীক্ষা ২৬ ডিসেম্বর (দুটো সেশন) ও ২৭ ডিসেম্বর ২০২৬ (একটা সেশন)।"),
 ("Clerkship-এর অ্যাডমিট কার্ড কবে, কোথায় পাব?", "১৪ ডিসেম্বর ২০২৬ থেকে psc.wb.gov.in-এ পাওয়ার কথা। কমিশন অফিস থেকে ডুপ্লিকেট দেওয়া হয় না।"),
 ("Clerkship Part-I-এ কোন বিষয়ে কত নম্বর?", "মোট ১০০ প্রশ্ন, ১০০ নম্বর, সময় ৯০ মিনিট: সাধারণ জ্ঞান ৪০, ইংরেজি ৩০, পাটিগণিত ৩০।"),
 ("Clerkship-এ নেগেটিভ মার্কিং আছে?", "Adda247 সহ বেশিরভাগ সূত্র বলছে প্রতি ভুলে ০.২৫ কাটা যায়; Testbook-এর একটা পাতায় লেখা আছে নেগেটিভ নেই। তাই কাটা যাবে ধরে নিয়েই প্রস্তুতি নিন, আর অ্যাডমিট কার্ড বা প্রশ্নপত্রের নির্দেশ দেখে নিশ্চিত হন।"),
 ("পাশ নম্বর কত?", "Adda247-এর তথ্যে সাধারণ ও EWS ৪০%, OBC ৩৮%, SC ৩৫%, ST ও প্রতিবন্ধী ৩০%। এটা ন্যূনতম; ডাক পাওয়ার কাট-অফ সাধারণত আলাদা ও বেশি হয়।"),
]


def qa_list(e):
    if e.get("extra") == "clerkship": return CLERK_QA
    return e.get("faq_extra", []) + [(f"{e['name']} পরীক্ষায় কতগুলো প্রশ্ন থাকে?", f"{bnum(e['qs'])}টি প্রশ্ন, মোট {bnum(e['marks'])} নম্বর, সময় {e['time']}।"),
            (f"{e['name']} পরীক্ষায় নেগেটিভ মার্কিং আছে?", e["neg"] + "।"),
            (f"{e['name']} পরীক্ষায় কোন বিষয়ে কত নম্বর?", "; ".join(f"{n}: {bnum(m)}" for n, m in e["sections"]) + "।")]


def bars(sections, total):
    rows = []
    for i, (n, m) in enumerate(sections):
        pct = round(100 * m / total)
        rows.append(f'<div class="pbar"><div class="pl">{n}</div><div class="pt"><span style="width:{pct}%;background:{COLORS[i % len(COLORS)]}"></span></div><div class="pv">{{bn({m})}} <small>({{bn({pct})}}%)</small></div></div>')
    return rows


PYQ_CSS = """<style>
.pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0}
.pgrid div{background:#fff;border-radius:16px;box-shadow:var(--shadow);padding:14px;text-align:center}
.pgrid b{display:block;font-size:1.5rem;color:var(--navy)}
.pbar{display:grid;grid-template-columns:minmax(120px,38%) 1fr auto;gap:10px;align-items:center;margin:8px 0}
.pt{background:#eef0f6;border-radius:999px;height:16px;overflow:hidden}.pt span{display:block;height:100%;border-radius:999px}
.pv{font-weight:700;white-space:nowrap}
.donut{display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:center;margin:10px 0}
.srcs{font-size:.9rem}.srcs li{margin:4px 0}
@media(max-width:600px){.pbar{grid-template-columns:1fr auto}.pbar .pt{grid-column:1/-1;order:3}}
</style>"""


def donut(sections, total):
    import math
    r, c = 70, 2 * math.pi * 70
    off, segs = 0, []
    for i, (n, m) in enumerate(sections):
        L = c * m / total
        segs.append(f'<circle r="{r}" cx="90" cy="90" fill="none" stroke="{COLORS[i % len(COLORS)]}" stroke-width="34" stroke-dasharray="{L:.2f} {c - L:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 90 90)"/>')
        off += L
    return f'<svg viewBox="0 0 180 180" width="200" height="200" role="img" aria-label="নম্বরের ভাগ">{"".join(segs)}<text x="90" y="86" text-anchor="middle" font-size="22" font-weight="700" fill="#0b1533">{{bn({total})}}</text><text x="90" y="108" text-anchor="middle" font-size="12" fill="#5b6585">মোট নম্বর</text></svg>'


def pages(head, header, FOOT, breadcrumb, tg_band, bn, link, PBY, BASE, TODAY):
    out = {}

    def R(s):  # replace {bn(x)} placeholders with Bengali digits
        import re
        return re.sub(r"\{bn\((\d+)\)\}", lambda m: bn(int(m.group(1))), s)

    cards = []
    for i, e in enumerate(EXAMS):
        import pyq_analysis
        has = e["slug"] in pyq_analysis.load()
        cards.append(f'<a class="ncard rv d{i%3+1}" href="/pyq/{e["slug"]}/{"prosno-bishleshon/" if has else ""}"><span class="ntag">{"✅ আসল প্রশ্ন ধরে সাব-টপিক বিশ্লেষণ" if has else "পরীক্ষা বিশ্লেষণ"}</span><h3>{e["name"]} — কোন বিষয়ে কত নম্বর</h3><p>{bn(e["qs"])}টি প্রশ্ন · {bn(e["marks"])} নম্বর · {e["time"]} · {e["neg"].split(",")[0]}</p><span class="nmeta">বিশ্লেষণ দেখুন →</span></a>')
    h = head("পরীক্ষা বিশ্লেষণ — WBP, WBPSC, রেল, SSC-র প্রশ্নের ধরন ও নম্বরের ভাগ | চাকরির পাঠশালা",
             "WBP কনস্টেবল, WBPSC Clerkship ও Miscellaneous, আবগারি, WBSSC গ্রুপ ডি, RRB গ্রুপ ডি ও NTPC, SSC GD — কোন বিষয়ে কত নম্বর, কোন অধ্যায় পড়বেন, কৌশল, সূত্রসহ।",
             "/pyq/", [breadcrumb([("হোম", "/"), ("পরীক্ষা বিশ্লেষণ", "/pyq/")])])
    out["pyq/index.html"] = h + header("/pyq/") + f"""
<section class="phero"><div class="blob b1"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › পরীক্ষা বিশ্লেষণ</div><h1>আগের পরীক্ষা থেকে শিখুন: কোথা থেকে কত নম্বর</h1>
<p>বড় পরীক্ষার পাশাপাশি এমন পরীক্ষাও আছে যেগুলোর খবর কম লোক রাখে (আবগারি, Miscellaneous, স্কুলের গ্রুপ ডি)। প্রতিটার নম্বরের ভাগ ছবিতে, কোন অধ্যায় পড়বেন, আগের পরীক্ষা কেমন হয়েছিল আর পরীক্ষার হলের কৌশল। প্রতিটা তথ্যের সূত্র পাতার নিচে।</p></div></section>
<section><div class="wrap"><div class="ngrid">{"".join(cards)}</div>
<p style="text-align:center;margin-top:20px;color:var(--muted)">প্রতি সপ্তাহে আসল প্রশ্নপত্র থেকে অধ্যায়ভিত্তিক বিশ্লেষণ যোগ হবে।</p></div></section>
{tg_band()}""" + FOOT

    for e in EXAMS:
        path = f"/pyq/{e['slug']}/"
        title = f"{e['name']} পরীক্ষার বিশ্লেষণ — কোন বিষয়ে কত নম্বর, কী পড়বেন | চাকরির পাঠশালা"
        desc = f"{e['full']}: {e['qs']}টি প্রশ্ন, {e['marks']} নম্বর, {e['time']}। বিষয়ভিত্তিক নম্বরের ভাগ চার্টে, আগের পরীক্ষার ধরন, গুরুত্বপূর্ণ অধ্যায় আর কৌশল — বাংলায়।"
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa_list(e)]}
        title, desc = e.get("seo_title", title), e.get("seo_desc", desc)
        h1 = e.get("h1") or f"{e['name']} পরীক্ষা বিশ্লেষণ: কোন বিষয়ে কত নম্বর, কী পড়বেন"
        clk = e.get("extra") == "clerkship"
        faqh = f"<h2>{e['name']} নিয়ে প্রশ্ন ও উত্তর</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in qa_list(e))
        ck = e.get("checked")
        chk = f"শেষ যাচাই: {bn(int(ck[8:10]))}-{bn(ck[5:7])}-{bn(ck[:4])}" if ck else "তথ্য সংগ্রহ: ডিসেম্বর ২০২৬"
        hh = head(title, desc, path, [breadcrumb([("হোম", "/"), ("পরীক্ষা বিশ্লেষণ", "/pyq/"), (e["name"], path)]), faq])
        legend = "".join(f'<li><span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{COLORS[i % len(COLORS)]};margin-right:6px"></span>{n} — {bn(m)}</li>' for i, (n, m) in enumerate(e["sections"]))
        att = ""
        if e["attempts"]:
            att = "<h2>আগের পরীক্ষায় 'ভালো অ্যাটেম্পট' কত ছিল</h2><table><tr><th>বিষয়</th><th>ভালো অ্যাটেম্পট</th></tr>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in e["attempts"]) + f"</table><p><small>সূত্র: {e['attempts_src']}। এটা আন্দাজ, অফিসিয়াল কাট-অফ নয়।</small></p>"
        topics = "".join(f"<h3>{k}</h3><p>{v}</p>" for k, v in e["topics"].items())
        tips = "".join(f"<li>{t}</li>" for t in e["tips"])
        srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{t}</a></li>' for t, u in e["sources"])
        prod = PBY.get(e["product"]) if e["product"] else None
        cta = ""
        if prod:
            cta = f"""<div class="ctabox rv"><div><span class="kicker">এই পরীক্ষার জন্য তৈরি</span><h3>{prod['exam']} — {prod['title']}</h3><p>{" · ".join(prod['pts'])} — মাত্র <b>₹{bn(prod['price'])}</b></p></div>
<div class="btns"><a class="btn pri" href="{link(prod['id'])}" target="_blank" rel="noopener">📘 সেটটা দেখুন ₹{bn(prod['price'])}</a></div></div>"""
        import pyq_analysis
        an = pyq_analysis.load().get(e["slug"])
        anbox = (pyq_analysis.CSS + pyq_analysis.summary_box(an, bn)) if an else '<div class="an-hl" style="background:#f5f6fb;border-radius:18px;padding:14px 18px"><b>📊 আসল প্রশ্নপত্র ধরে সাব-টপিক বিশ্লেষণ</b> — এই পরীক্ষার জন্য তৈরি হচ্ছে, শিগগিরই যোগ হবে।</div>'
        body = f"""
{clerkship_top() if clk else ""}
{('<div class="an-hl" style="background:#fff7ea;border-radius:18px;padding:14px 18px;margin:0 0 14px">'+e['status']+'</div>') if e.get('status') else ''}
<p class="lead2">{e['full']} — এক নজরে পুরো ছবি। {e['last']}</p>
{anbox}
<div class="pgrid"><div><b>{bn(e['qs'])}</b>প্রশ্ন</div><div><b>{bn(e['marks'])}</b>মোট নম্বর</div><div><b>{e['time']}</b>সময়</div><div><b style="font-size:1rem">{e['neg']}</b>নেগেটিভ</div></div>
<h2>কোন বিষয়ে কত নম্বর</h2>
<div class="donut">{R(donut(e['sections'], e['marks']))}<ul style="list-style:none;padding:0">{legend}</ul></div>
{R("".join(bars(e['sections'], e['marks'])))}
<h2>প্রশ্ন কেমন হয়</h2><p>{e['level']}</p>
{att}
<h2>কোন অধ্যায় থেকে প্রশ্ন আসে</h2>{topics}
<h2>পরীক্ষার হলের কৌশল</h2><ol class="rules">{tips}</ol>
{clerkship_plan() if clk else ""}
{hub(e)}
{faqh}
<h2>আরও অনুশীলন (ফ্রি)</h2><p><a href="/games/india-map/">ভারতের ম্যাপ গেম</a> · <a href="/games/history-timeline/">ইতিহাসের সময়রেখা</a> · <a href="/gk/">ছবি দিয়ে জিকে অধ্যায়</a> · <a href="/current-affairs/">রোজের কারেন্ট অ্যাফেয়ার্স</a> · <a href="/quiz/">আজকের কুইজ</a></p>
<h2>সূত্র</h2><ul class="srcs">{srcs}</ul>
<p><small>নিয়োগের নিয়ম বদলাতে পারে। আবেদনের আগে সবসময় অফিসিয়াল বিজ্ঞপ্তি দেখে নিন। {chk}।</small></p>"""
        out[f"pyq/{e['slug']}/index.html"] = hh + header("/pyq/") + PYQ_CSS + f"""
<section class="phero"><div class="blob b2"></div><div class="wrap" style="position:relative">
<div class="crumb"><a href="/">হোম</a> › <a href="/pyq/">পরীক্ষা বিশ্লেষণ</a> › {e['name']}</div>
<h1>{h1}</h1><p>{e['full']}</p></div></section>
<section><div class="wrap"><article class="prose rv">{body}</article>
<div style="max-width:860px;margin:30px auto 0">{cta}</div></div></section>
{tg_band()}""" + FOOT
    return out
