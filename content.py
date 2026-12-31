# -*- coding: utf-8 -*-
"""Content for the Services storefront.

Every figure, price, term and review here is taken from the live Portfolio site
(islamkhattab1.github.io/Portfolio: services.html, start.html, data/packages.json,
data/stats.json, data/reviews.json) and from the Profile site for the published
English renderings of the reviews. Nothing is invented: see README.md.
"""

SITE = {
    "name_ar": "إسلام خطاب",
    "name_en": "Islam Khattab",
    "tagline_ar": "محلل بيانات ومستشار ذكاء أعمال",
    "tagline_en": "Data Analyst & Business Intelligence Consultant",
    "title_ar": "إسلام خطاب — محلل بيانات ومستشار ذكاء أعمال",
    "title_en": "Islam Khattab — Data Analyst & BI Consultant",
    "wa": "201146349905",
    "email": "islaamkhattab@gmail.com",
    "linkedin": "https://www.linkedin.com/in/islaamkhattab",
    "portfolio": "https://islamkhattab1.github.io/Portfolio/",
    "canonical_base": "https://islamkhattab1.github.io/Services/",
}

# 341 projects / 156 clients / 12 countries / 5.0 from 65 reviews
STATS = [
    {"n": "341", "ar": "مشروع منفَّذ", "en": "projects delivered"},
    {"n": "156", "ar": "عميل", "en": "clients"},
    {"n": "12", "ar": "دولة", "en": "countries"},
    {"n": "5.0", "ar": "من 65 تقييمًا", "en": "from 65 reviews"},
]

RATING = {"score": "5.0", "count": 65}

PACKAGES = [
    {
        "slug": "quick",
        "ar": "تقرير سريع",
        "en": "Quick report",
        "for_ar": "ملف واحد ومؤشرات محدودة تحتاجها قبل اجتماع.",
        "for_en": "One file and a few KPIs you need before a meeting.",
        "price": 69,
        "was": 75,
        "sar": 259,
        "dur_ar": "2–3 أيام عمل",
        "dur_en": "2–3 working days",
        "days_ar": "2–3 أيام عمل",
        "days_en": "2–3 working days",
        "rev_ar": "تعديلان",
        "rev_en": "2 revisions",
        "inc_ar": [
            "لوحة أو تقرير من صفحة واحدة",
            "حتى 6 مؤشرات",
            "تنظيف أساسي للبيانات",
            "ملف Excel قابل للتعديل",
        ],
        "inc_en": [
            "A one-page dashboard or report",
            "Up to 6 KPIs",
            "Basic data cleaning",
            "An editable Excel file",
        ],
        "popular": False,
    },
    {
        "slug": "dashboard",
        "ar": "لوحة تفاعلية",
        "en": "Interactive dashboard",
        "for_ar": "متابعة شهرية لفريق مبيعات أو تحصيل أو إدارة.",
        "for_en": "Monthly tracking for a sales, collections or management team.",
        "price": 149,
        "was": 160,
        "sar": 559,
        "dur_ar": "3–5 أيام عمل",
        "dur_en": "3–5 working days",
        "days_ar": "3–5 أيام عمل",
        "days_en": "3–5 working days",
        "rev_ar": "ثلاثة تعديلات",
        "rev_en": "3 revisions",
        "inc_ar": [
            "صفحتان بمرشّحات تفاعلية",
            "حتى 12 مؤشرًا",
            "تنظيف البيانات وربطها بـ Power Query",
            "مراجعة أولى معك قبل التسليم",
            "شرح للتحديث في مكالمة قصيرة",
        ],
        "inc_en": [
            "Two pages with interactive filters",
            "Up to 12 KPIs",
            "Data cleaning and refresh with Power Query",
            "A first review with you before delivery",
            "A short call on how to refresh it",
        ],
        "popular": True,
    },
    {
        "slug": "system",
        "ar": "نظام تقارير متكامل",
        "en": "Full reporting build",
        "for_ar": "أكثر من مصدر بيانات، وتقرير يحتاجه فريق كامل كل أسبوع.",
        "for_en": "More than one data source, and a report a whole team needs every week.",
        "price": 259,
        "was": 300,
        "sar": 971,
        "dur_ar": "5–7 أيام عمل",
        "dur_en": "5–7 working days",
        "days_ar": "5–7 أيام عمل",
        "days_en": "5–7 working days",
        "rev_ar": "أربعة تعديلات",
        "rev_en": "4 revisions",
        "inc_ar": [
            "Power BI أو لوحة Excel متعددة الصفحات",
            "نموذج بيانات ومقاييس DAX",
            "حتى ثلاثة مصادر بيانات",
            "جلسة شرح 45 دقيقة",
            "متابعة 14 يومًا بعد التسليم",
        ],
        "inc_en": [
            "Power BI or a multi-page Excel dashboard",
            "A data model and DAX measures",
            "Up to three data sources",
            "A 45-minute walkthrough session",
            "14 days of follow-up after delivery",
        ],
        "popular": False,
    },
]

ADDONS = [
    {"slug": "fast", "price": 30,
     "ar": "تسليم أسرع", "ar_d": "الباقة قبل موعدها بيومين إلى ثلاثة.",
     "en": "Faster delivery", "en_d": "The package delivered two to three days earlier."},
    {"slug": "revision", "price": 15,
     "ar": "تعديل إضافي", "ar_d": "تعديل واحد إضافي بعد التعديلات المشمولة في الباقة.",
     "en": "Extra revision", "en_d": "One more revision after the ones included in the package."},
    {"slug": "page", "price": 40,
     "ar": "صفحة إضافية", "ar_d": "صفحة لوحة إضافية بنفس الأسلوب ومؤشراتها.",
     "en": "Extra page", "en_d": "One more dashboard page in the same style, with its own metrics."},
    {"slug": "source", "price": 50,
     "ar": "مصدر بيانات إضافي", "ar_d": "ربط مصدر بيانات آخر وتوحيده مع الأول.",
     "en": "Extra data source", "en_d": "Connecting another data source and reconciling it with the first."},
    {"slug": "call", "price": 20,
     "ar": "مكالمة شرح", "ar_d": "نصف ساعة لشرح طريقة التحديث وقراءة الأرقام.",
     "en": "Walkthrough call", "en_d": "Half an hour on how to refresh it and read the numbers."},
]

DELIVERABLES = [
    {"t_ar": "ملف قابل للتعديل", "t_en": "An editable file",
     "d_ar": "تعمل عليه بعد التسليم، وتضيف بياناتك الجديدة دون إعادة بناء اللوحة.",
     "d_en": "You work on it after delivery and add new data without rebuilding the dashboard."},
    {"t_ar": "مؤشرات معرّفة قبل التصميم", "t_en": "KPIs defined before design",
     "d_ar": "نتفق على معنى كل رقم وطريقة حسابه قبل أن تُبنى اللوحة.",
     "d_en": "We agree what each number means and how it is calculated before the build."},
    {"t_ar": "شرح للتحديث", "t_en": "A walkthrough",
     "d_ar": "مكالمة قصيرة أو دليل مكتوب لطريقة تحديث البيانات.",
     "d_en": "A short call or a written guide on how to refresh the data."},
    {"t_ar": "مراجعة أولى قبل التسليم", "t_en": "A first review before delivery",
     "d_ar": "ترى النسخة الأولى وتطلب ما تريد تعديله قبل أن تُسلَّم.",
     "d_en": "You see the first version and ask for changes before it is handed over."},
    {"t_ar": "سرية البيانات", "t_en": "Data confidentiality",
     "d_ar": "بياناتك لا تُشارك مع أي طرف، وأوقّع اتفاقية سرية إذا طلبت ذلك.",
     "d_en": "Your data is not shared with anyone, and I sign an NDA if you ask."},
]

STEPS = [
    {"ar": "ترسل ملفك وفكرة ما تحتاجه.", "en": "You send your file and what you need."},
    {"ar": "أراجع البيانات وأحدد المؤشرات معك.", "en": "I review the data and we agree the KPIs."},
    {"ar": "أبني اللوحة وأشاركك نسخة أولى.", "en": "I build the dashboard and share a first version."},
    {"ar": "نراجع معًا وأعدّل ما اتفقنا عليه.", "en": "We review it and I make the agreed changes."},
    {"ar": "تستلم الملف وشرح التحديث.", "en": "You get the file and the walkthrough."},
]

NEEDS = [
    {"ar": "ملف البيانات كما هو، دون ترتيب مسبق.", "en": "The data file as it is, with no tidying needed first."},
    {"ar": "القرار الذي تريد أن تخدمه اللوحة، والمؤشرات المهمة لك.",
     "en": "The decision the dashboard should serve, and the KPIs that matter to you."},
    {"ar": "الموعد الذي تحتاج التسليم قبله.", "en": "The date you need it delivered by."},
]

PAYMENT = {
    "head_ar": "50% مقدم، والباقي عند التسليم.",
    "head_en": "50% upfront, the balance on delivery.",
    "rows": [
        {"ar_l": "دولي", "ar_d": "تحويل بنكي بالدولار أو PayPal.",
         "en_l": "International", "en_d": "USD bank transfer or PayPal."},
        {"ar_l": "السعودية", "ar_d": "تحويل بنكي سعودي.",
         "en_l": "Saudi Arabia", "en_d": "Saudi bank transfer."},
        {"ar_l": "مصر", "ar_d": "تحويل بنكي مصري.",
         "en_l": "Egypt", "en_d": "Egyptian bank transfer."},
    ],
    "note_ar": "تفاصيل الدفع تُرسل لك على انفراد بعد تأكيد الطلب، ولا تُنشر على الموقع.",
    "note_en": "Payment details are sent to you privately after the order is confirmed; they are never published on this site.",
}

FAQ = [
    {"q_ar": "كم يستغرق المشروع؟",
     "a_ar": "المدة تعتمد على حجم البيانات وعدد المؤشرات المطلوبة. أحدّد لك تقديرًا واضحًا بعد مراجعة ملفك، ولا أبدأ التنفيذ قبل الاتفاق على النطاق.",
     "q_en": "How long does a project take?",
     "a_en": "It depends on the size of the data and the number of KPIs you need. I give you a clear estimate after reviewing your file, and I do not start before we agree the scope."},
    {"q_ar": "لو بياناتي غير مرتبة؟",
     "a_ar": "هذا هو الوضع المعتاد. أراجع الملف وأرتّبه داخل الباقة، ولو الترتيب أكبر من الباقة أقول لك قبل ما أبدأ.",
     "q_en": "What if my data is messy?",
     "a_en": "That is the usual case. I review and tidy the file inside the package; if the clean-up is bigger than the package, I tell you before starting."},
    {"q_ar": "هل أستطيع تحديث اللوحة بنفسي؟",
     "a_ar": "نعم. التسليم ملف قابل للتعديل مع شرح قصير لطريقة التحديث، وتستطيع إضافة بيانات جديدة دون إعادة بناء اللوحة.",
     "q_en": "Can I update the dashboard myself?",
     "a_en": "Yes. You receive an editable file with a short walkthrough, and you can add new data without rebuilding the dashboard."},
    {"q_ar": "ما الأدوات التي تعمل بها؟",
     "a_ar": "Excel مع Power Query وPower Pivot، وPower BI مع DAX، وLooker Studio، وGoogle Sheets، وSQL بمستوى أساسي.",
     "q_en": "Which tools do you work with?",
     "a_en": "Excel with Power Query and Power Pivot, Power BI with DAX, Looker Studio, Google Sheets, and SQL at a basic level."},
    {"q_ar": "كيف أدفع؟",
     "a_ar": "الدفع: 50% مقدم، والباقي عند التسليم. تحويل بنكي بالدولار، أو تحويل بنكي سعودي، أو PayPal. للعملاء في مصر: تحويل بنكي مصري.",
     "q_en": "How do I pay?",
     "a_en": "Payment: 50% upfront, the balance on delivery. USD bank transfer, Saudi bank transfer, or PayPal. Clients in Egypt: Egyptian bank transfer."},
    {"q_ar": "هل أقدر أزيد التعديلات؟",
     "a_ar": "نعم، التعديل الإضافي له سعر ثابت نتفق عليه قبل تنفيذه.",
     "q_en": "Can I get more revisions?",
     "a_en": "Yes. An extra revision has a fixed price we agree before the work."},
    {"q_ar": "هل بياناتي آمنة؟",
     "a_ar": "بياناتك لا تُشارك مع أي طرف، وأوقّع اتفاقية سرية (NDA) إذا طلبت ذلك.",
     "q_en": "Is my data safe?",
     "a_en": "Your data is not shared with anyone, and I sign an NDA if you ask."},
]

# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "excel",
        "num": "01",
        "img": "svc-excel.webp",
        "t_ar": "لوحات Excel التفاعلية",
        "t_en": "Interactive Excel dashboards",
        "short_ar": "لوحة تفاعلية داخل ملف Excel واحد، تعمل على أي جهاز دون اشتراك.",
        "short_en": "An interactive dashboard inside one Excel file, running on any machine with no subscription.",
        "suits_ar": "الشركات التي تعمل على Excel ولا تريد اشتراكًا أو تدريبًا لفريقها على أداة جديدة.",
        "suits_en": "Teams that already work in Excel and do not want a subscription or to retrain on a new tool.",
        "get_ar": [
            "ملف Excel قابل للتعديل، ولوحة جاهزة للاستخدام.",
            "شرح قصير لطريقة تحديث البيانات.",
        ],
        "get_en": [
            "An editable Excel file with a dashboard ready to use.",
            "A short walkthrough of how to refresh the data.",
        ],
        "tech_ar": [
            "لوحة داخل ملف Excel واحد، تعمل على أي جهاز دون اشتراك.",
            "Power Query لتنظيف البيانات وتحديثها، Power Pivot وPivotTables للمؤشرات.",
            "مرشّحات تفاعلية ورسوم بيانية مرتبطة بجدول واحد للبيانات.",
        ],
        "tech_en": [
            "A dashboard inside one Excel file that runs on any machine with no subscription.",
            "Power Query to clean and refresh the data, Power Pivot and PivotTables for the measures.",
            "Interactive filters and charts tied to a single data table.",
        ],
        "meta_ar": "الأكثر طلبًا: متابعة المبيعات والتحصيل والمخزون.",
        "meta_en": "Most requested for: sales, collections and inventory tracking.",
    },
    {
        "slug": "powerbi",
        "num": "02",
        "img": "svc-powerbi.webp",
        "t_ar": "لوحات Power BI",
        "t_en": "Power BI dashboards",
        "short_ar": "تقرير مشترك يتحدّث من المصدر ويتابعه أكثر من شخص.",
        "short_en": "A shared report that refreshes from the source and is followed by more than one person.",
        "suits_ar": "الفرق التي تحتاج تقريرًا مشتركًا يتحدّث تلقائيًا ويتابعه أكثر من شخص.",
        "suits_en": "Teams that need one shared report that refreshes on its own and is followed by several people.",
        "get_ar": [
            "ملف .pbix مع نموذج البيانات والمقاييس.",
            "شرح لطريقة التحديث وإضافة صفحات جديدة.",
        ],
        "get_en": [
            "A .pbix file with the data model and measures.",
            "A walkthrough of how to refresh it and add new pages.",
        ],
        "tech_ar": [
            "تقرير Power BI مبني على نموذج بيانات ومقاييس DAX.",
            "تحديث من المصدر، وصلاحيات ومشاركة مع الفريق.",
            "تصدير PDF أو مشاركة عبر Power BI Service.",
        ],
        "tech_en": [
            "A Power BI report built on a data model with DAX measures.",
            "Refresh from the source, with sharing and access for your team.",
            "Export to PDF or share through Power BI Service.",
        ],
        "meta_ar": "الأنسب عندما يتجاوز التقرير شخصًا واحدًا.",
        "meta_en": "Best when more than one person reads the report.",
    },
    {
        "slug": "looker",
        "num": "03",
        "img": "svc-looker.webp",
        "t_ar": "تقارير Looker Studio",
        "t_en": "Looker Studio reporting",
        "short_ar": "تقرير يُشارَك برابط واحد، دون تثبيت أي برنامج.",
        "short_en": "A report shared by a single link, with no software to install.",
        "suits_ar": "من يحتاج تقريرًا يُشارَك برابط سريع مع عميل أو فريق دون تثبيت برنامج.",
        "suits_en": "Anyone who needs a report shared by a quick link with a client or a team, without installing software.",
        "get_ar": [
            "رابط التقرير وصلاحية الوصول لمن تختار.",
            "نسخة من مصدر البيانات مرتبة وجاهزة للتحديث.",
        ],
        "get_en": [
            "The report link with access for whoever you choose.",
            "A tidy copy of the data source, ready to refresh.",
        ],
        "tech_ar": [
            "تقرير مرتبط بـ Google Sheets أو مصدر بيانات Google.",
            "تحديث تلقائي عند تعديل البيانات، ومشاركة برابط واحد.",
            "صفحات للمؤشرات والاتجاهات والتفاصيل.",
        ],
        "tech_en": [
            "A report connected to Google Sheets or another Google data source.",
            "Automatic refresh when the data changes, shared as one link.",
            "Pages for KPIs, trends and detail.",
        ],
        "meta_ar": "مناسب للتقرير الذي يُفتح من الهاتف.",
        "meta_en": "Good for a report opened from a phone.",
    },
    {
        "slug": "cleaning",
        "num": "04",
        "img": "svc-cleaning.webp",
        "t_ar": "تنظيف البيانات وتحضيرها",
        "t_en": "Data cleaning and preparation",
        "short_ar": "ملفات متراكمة تُرتَّب في جدول واحد نظيف قابل للتحليل.",
        "short_en": "Messy files tidied into one clean table that is ready for analysis.",
        "suits_ar": "من عنده ملفات متراكمة أو تصديرات من أنظمة مختلفة ولا يثق في أرقامها.",
        "suits_en": "Anyone with accumulated files or exports from different systems whose numbers they do not trust.",
        "get_ar": [
            "ملف بيانات نظيف مع توثيق ما تغيّر.",
            "استعلامات Power Query أو خطوات قابلة للتكرار عند وصول بيانات جديدة.",
        ],
        "get_en": [
            "A clean data file with a note of what changed.",
            "Power Query steps you can repeat when new data arrives.",
        ],
        "tech_ar": [
            "إزالة التكرار وتوحيد التنسيقات والتواريخ والأسماء.",
            "معالجة القيم الناقصة وبناء أعمدة محسوبة عند الحاجة.",
            "ترتيب الملف في جدول واحد صالح للتحليل.",
        ],
        "tech_en": [
            "Removing duplicates and standardising formats, dates and names.",
            "Handling missing values and building calculated columns where needed.",
            "Restructuring the file into one table that is ready for analysis.",
        ],
        "meta_ar": "غالبًا الخطوة الأولى قبل أي لوحة.",
        "meta_en": "Often the first step before any dashboard.",
    },
    {
        "slug": "analysis",
        "num": "05",
        "img": "svc-analysis.webp",
        "t_ar": "التقارير والتحليل",
        "t_en": "Reporting and analysis",
        "short_ar": "قراءة دورية للأرقام قبل اجتماع أو قرار، بمؤشرات ثابتة.",
        "short_en": "A regular read of the numbers before a meeting or a decision, on a fixed set of KPIs.",
        "suits_ar": "الإدارة التي تحتاج قراءة دورية للأرقام قبل اجتماع أو قرار.",
        "suits_en": "Managements that need a regular read of the numbers before a meeting or a decision.",
        "get_ar": [
            "تقرير مكتوب أو لوحة تحتوي المؤشرات والاتجاهات.",
            "ملاحظات قصيرة عمّا تحتاج متابعته.",
        ],
        "get_en": [
            "A written report or a dashboard carrying the KPIs and trends.",
            "Short notes on what needs following up.",
        ],
        "tech_ar": [
            "تحليل أداء المبيعات والتحصيل والموارد البشرية والأداء العام.",
            "تقارير دورية شهرية أو أسبوعية بمؤشرات ثابتة.",
            "قراءة الاتجاهات ومقارنة الفترات والفروع والفرق.",
        ],
        "tech_en": [
            "Analysis of sales, collections, HR and overall performance.",
            "Monthly or weekly reports on a fixed set of KPIs.",
            "Reading trends and comparing periods, branches and teams.",
        ],
        "meta_ar": "تقرير شهري أو أسبوعي بمؤشرات لا تتغيّر.",
        "meta_en": "A monthly or weekly report on KPIs that stay the same.",
    },
]

# Reviews: Arabic text from the live Portfolio (data/reviews.json);
# English text is the rendering already published on the live Profile site.
REVIEWS = [
    {
        "name_ar": "خالد ج", "name_en": "Khaled G.", "rating": "5.0",
        "work_ar": "لوحة Excel تفاعلية", "work_en": "Excel dashboard",
        "text_ar": "أود أن أعبّر عن شكري وامتناني لمقدم الخدمة على العمل الرائع والاحترافي الذي قدّمه. أنجز مهمة تصميم داشبورد الإكسل بكل كفاءة، وفي وقت قياسي، وبدقة عالية وبدون أي أخطاء. تعامل في غاية الوضوح والمرونة، وخدمة تفوق التوقعات بكل معنى الكلمة. أنصح بالتعامل معه وبشدة، ولن يكون آخر تعامل بإذن الله.",
        "text_en": "I'd like to thank him for the excellent, professional work. He built the Excel dashboard efficiently, in record time, with high accuracy and no mistakes. Clear and flexible to deal with, service beyond expectations.",
        "featured": True,
    },
    {
        "name_ar": "حمد ش", "name_en": "Hamad S.", "rating": "5.0",
        "work_ar": "تقرير Looker Studio", "work_en": "Looker Studio report",
        "text_ar": "إذا كنت صاحب مشروع تبحث عن شخص أمين وفنان في شغله ويعرف يسمع وأخلاقه في العال، مالكش إلا إسلام، احترافية في الشغل، دقة في المواعيد فاهم شغله كويس، يعرف يسأل حتى يجيب لك إلي تحتاجه في شغلك، ودي أكون شاعر حتى أمدحه بس مافيه كلام يسعف، شكرا لك إسلام على المعرفة الطيبة دي، حمد، مطور أعمال بيحاول يعمل حاجة أحسن",
        "text_en": "If you are a project owner looking for someone honest, an artist in his craft, who knows how to listen, then Islam is the only choice: professionalism in the work, precision with the deadlines, and he understands his craft well.",
        "featured": True,
    },
    {
        "name_ar": "Najma A.", "name_en": "Najma A.", "rating": "5.0",
        "work_ar": "ملف Excel ولوحة", "work_en": "Excel file and dashboard",
        "text_ar": "والله العظيـــم إني أوصي به وبشدة. أردت أن أشكره من كل قلبي على كل المساعدة التي قدمها لي في ملفات Excel. كان تفانيه والتزامه بتعليمي كل شيء من الألف إلى الياء مذهلاً حقًا، وكانت إرشاداته الخبيرة غاية في القيمة.",
        "text_en": "I swear by God, I strongly recommend him. I wanted to thank him from all my heart for all the help he gave me with the Excel files. His dedication and commitment to teaching me everything from A to Z was truly amazing, and his expert guidance was extremely valuable.",
        "featured": True,
    },
    {
        "name_ar": "يحيى ج", "name_en": "Yahya G.", "rating": "5.0",
        "work_ar": "لوحة Excel تفاعلية", "work_en": "Excel dashboard",
        "text_ar": "اخي المبدع والخلوق إسلام .. أتشرف بكتابة هذه الرسالة لتقديم تقييم ممتاز لأدائك الرائع في مهمتك. لقد برزت بإتقان وابداع في كل جوانب العمل، وكنت دائماً ملتزماً بتحقيق الأهداف بكفاءة عالية.",
        "text_en": "My creative and well-mannered brother Islam. I am honored to write this message to give an excellent rating for your great performance on your task. You stood out with mastery and creativity in every aspect of the work, and you were always committed to achieving the goals with high efficiency.",
        "featured": False,
    },
    {
        "name_ar": "معتصم ا", "name_en": "Mutasim A.", "rating": "5.0",
        "work_ar": "لوحة Excel تفاعلية", "work_en": "Excel dashboard",
        "text_ar": "اسلام محترف في عمله و يؤدي المطلوب على اكمل وجه.",
        "text_en": "Islam is a professional in his work and carries out what is required in the most complete way.",
        "featured": False,
    },
]
