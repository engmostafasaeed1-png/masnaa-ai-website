"""All website text, English and Arabic. Edit here, then run `python build.py`.

Honesty rules (owner, 2026-11-29): the product is in pilot. No claims of results, customers,
"first", certifications or numbers that are not true. Anything not built is "Coming soon".
"""

# Public contact address. EMPTY until the owner gives it: the page then shows a placeholder.
CONTACT_EMAIL = "info@qurtubatalks.com"
# Full site address once hosting / domain are decided (used for canonical + hreflang links).
SITE_URL = "https://masnaa-ai.com"
# Search engines may list the site (owner, 2026-12-08, after the lawyer review). False = noindex + robots Disallow.
INDEXABLE = True

EN = {
    "lang": "en", "dir": "ltr",
    "meta": {
        "title": "Masnaa AI | Ask your factory — AI assistant for factories on your ERP",
        "description": "Masnaa AI is an AI assistant for factories. It reads your ERP (SAP Business One), "
                       "answers in Arabic and English, shows risks early and prepares changes that a person approves. "
                       "Now in pilot.",
    },
    "skip": "Skip to content",
    "nav": {"product": "Product", "how": "How it works", "features": "Features", "integrations": "Integrations",
            "security": "Security", "faq": "FAQ", "cta": "Join the pilot", "menu": "Menu",
            "lang_label": "العربية", "lang_title": "اقرأ الموقع بالعربية",
            "theme": "Switch light / dark mode"},
    "hero": {
        "eyebrow": "Now in pilot with a small number of factories",
        "title": "Ask your factory.",
        "lead": "Masnaa AI is an AI assistant connected to your ERP. Planners, production, maintenance, purchasing "
                "and quality ask in Arabic or English — it reads the real data, answers with numbers and reasons, "
                "shows risks before they happen and prepares the next step. Nothing changes in the ERP until an "
                "authorised person approves.",
        "cta": "Join the pilot", "cta2": "See how it works",
        "chips": ["Arabic and English", "SAP Business One", "A person approves every change"],
    },
    "mock": {
        "label": "Example conversation (demo data)",
        "q": "Which orders will be late this week, and why?",
        "a": "3 production orders are at risk. The main cause is a shortage of one component.",
        "rows": [("PO-1042", "Steel sheet 2 mm short", "82%"),
                 ("PO-1057", "Line 2 stoppage", "64%"),
                 ("PO-1061", "Supplier 4 days late", "41%")],
        "risk": "Late risk",
        "prop_title": "Proposal: move PO-1042 to Thursday",
        "prop_note": "Waiting for the planning supervisor",
        "approve": "Approve", "reject": "Reject",
    },
    "problem": {
        "kicker": "The problem",
        "title": "The answers are in your ERP. They are buried in screens and reports.",
        "lead": "Every morning the same questions come back. Finding the answer means opening many screens, "
                "exporting to Excel and asking around — and by then the day has started.",
        "questions": ["Which production orders will be late?", "Which materials will run short next week?",
                      "Which machine might stop — and which customer orders does that hit?",
                      "Which supplier keeps delivering late?"],
        "close": "Masnaa AI puts these answers one question away, with the reasons behind them.",
    },
    "how": {
        "kicker": "How it works", "title": "From question to approved action — with a person in control",
        "steps": [
            ("Connect", "Masnaa AI connects to your ERP. Start read-only or in shadow mode until the plant trusts it."),
            ("Ask", "Type a question in Arabic or English, or open the command center for today's risks."),
            ("Understand", "Get the answer with numbers, reasons and a chart from live data — not a guess."),
            ("Approve", "When a change is needed it prepares the request. An authorised person approves; everything is logged."),
        ],
    },
    "features": {
        "kicker": "Features", "title": "One assistant for the whole plant",
        "lead": "Built for planning, production, maintenance, purchasing, inventory and quality teams.",
        "now": "In pilot", "soon": "Coming soon",
        "areas": [
            ("chat", "Smart assistant", "now", [
                "Conversation in Arabic and English",
                "Charts, numbers and tables from live data inside the answer",
                "Dashboards from a simple request — or build them yourself by clicking",
                "Decision support: what to do first, why, and the expected effect",
                "What-if: risk before and after moving a due date",
                "Scrap report from a photo, approved by an authorised person"]),
            ("gauge", "Command center and insights", "now", [
                "Today's open, late and at-risk orders, shortages and cost of delay",
                "Late-risk percentage for every order, with reasons in plain words",
                "Stock-out forecast: days of cover, run-out date, when and how much to order",
                "Accuracy test on past data it has not seen — says \"not enough data\" instead of guessing",
                "Value board: what was proposed, approved, and how fast"]),
            ("calendar", "Planning and production", "now", [
                "Schedule view; date changes go through approval",
                "One-page shift handover: late orders, shortages, pending approvals",
                "Shop-floor screen with large buttons for operators",
                "Plant set-up: make-to-stock, make-to-order, configure-to-order (MTS / MTO / CTO) with an adviser",
                "Ready industry profiles: discrete, food and beverage, process, packaging, metals and plastics, steel rolling"]),
            ("wrench", "Maintenance", "now", [
                "Equipment register, stoppages and maintenance jobs, with data import",
                "Reliability indicators and a breakdown-risk indicator per machine",
                "Which customer orders are hit when a line or machine stops"]),
            ("truck", "Purchasing and suppliers", "now", [
                "Compare supplier quotes: landed cost, score and ranking",
                "Upload a supplier quote (CSV or Excel) as a draft to confirm",
                "Price estimate from purchase history, showing how many records it used",
                "Supplier on-time and quality rate, with a plant timeline"]),
            ("box", "Inventory and quality", "now", [
                "Days of cover, items below reorder point, batches near expiry, slow movers",
                "Stock timeline for MTS and MTO, and the cost of each customer order",
                "Non-conformances and their age, defect Pareto, batch hold and release, corrective actions"]),
        ],
        "soon_title": "Coming soon",
        "soon_lead": "Designed and approved, being built now. We will mark each one available only when it is.",
        "soon_items": [
            ("mic", "Voice conversation", "Talk to the assistant in Arabic (including Egyptian) and English. Approvals stay a click, never by voice."),
            ("search", "Deep investigation and root cause", "Ask about a problem and it follows every related record, then writes: what is happening, why, the impact and what to do."),
            ("route", "Order journey", "A visual view of each step in the supply chain for one order or many — where orders are stuck."),
            ("chart", "Production analysis", "Material variance, scrap, on-time finish, defects and yield over time, with the drivers behind them."),
            ("target", "Quality prediction", "Spot a process drifting before parts go out of tolerance, and link defects to machine, shift or supplier lot."),
            ("spark", "Optimisation and improvement adviser", "Inventory policy, line sequencing and capacity what-ifs, turned into prioritised, measurable recommendations."),
        ],
    },
    "roles": {
        "kicker": "Who it is for", "title": "Each role sees what it needs — and asks for what it may",
        "items": [
            ("Plant and operations managers", "Today's risks, cost of delay and what to decide first."),
            ("Planners", "Late-risk orders, shortages, schedule changes prepared for approval."),
            ("Maintenance", "Breakdown risk, stoppages and their effect on customer orders."),
            ("Purchasing", "Supplier quotes, price estimates and late suppliers."),
            ("Quality", "Non-conformances, defect Pareto, batch hold and release."),
            ("Operators", "A simple shop-floor screen to record output and scrap, and ask."),
        ],
    },
    "integrations": {
        "kicker": "Integrations", "title": "Works with the ERP you already run",
        "lead": "Masnaa AI reads your ERP through a connector and writes only approved changes.",
        "items": [
            ("SAP Business One", "Pilot", "Connected and tested on an SAP test company. Respects SAP's own approval procedures. Not yet run in a live plant."),
            ("Odoo", "Connector under test", "Connector built; being checked against a real Odoo system."),
            ("Oracle Fusion Cloud SCM", "Connector under test", "Connector built; being checked against a real Oracle system."),
            ("Excel", "Demo", "A demo workbook so you can try the assistant before connecting the ERP."),
        ],
        "ai_title": "Your choice of AI service",
        "ai_text": "Use Claude or any OpenAI-compatible service — including a model that runs inside your plant — with a cost calculator and a budget limit.",
    },
    "security": {
        "kicker": "Security and approvals", "title": "The assistant suggests. A person decides.",
        "lead": "Built so a plant can trust it step by step.",
        "items": [
            ("check", "A person approves every change", "The assistant reads and proposes. Nothing is written to the ERP before an authorised person approves."),
            ("user-x", "No self-approval", "Nobody can approve their own request."),
            ("users", "Roles and permissions", "Operator, planner, supervisor, manager, quality engineer, buyer, administrator — each sees and requests only what the role allows."),
            ("eye", "See the effect before approving", "An \"if you approve\" card shows the effect on lateness, other orders and material arrival, computed from ERP data."),
            ("list", "Full audit log", "Every request, approval, rejection and result is recorded."),
            ("shield", "Shadow and read-only modes", "Run it read-only or in shadow mode until the plant is confident."),
        ],
        "deploy_title": "On-premise or cloud",
        "deploy_text": "Install it inside your plant or in the cloud, with an installation wizard. Sign in with your company account (SSO). Remote support only with your permission. Sensitive admin changes need a second administrator.",
        "honest": "Good to know: to answer, your question and the ERP data it needs are sent to the AI service you choose. Choose a model that runs inside your plant to keep everything on site.",
    },
    "status": {
        "kicker": "Where we are", "title": "Honest status",
        "lead": "Masnaa AI is in its first pilot. This is the state of each part today.",
        "cols": ("Part", "Status", "Note"),
        "labels": {"ready": "Ready", "pilot": "Pilot", "building": "Being built", "design": "Designed"},
        "rows": [
            ("Assistant and conversation in Arabic and English", "ready", "Works on demo data and ERP data"),
            ("Approvals, audit log and roles", "ready", "Nothing is written to the ERP before approval"),
            ("Command center, insights and forecasts", "ready", "Statistical estimates, not promises, tested on past data"),
            ("Maintenance and breakdown risk", "ready", "Needs the plant's stoppage data"),
            ("Purchasing, suppliers, inventory and order cost", "ready", "SAP fields need a final check at each plant"),
            ("SAP Business One connection", "pilot", "Tested on an SAP test company; not yet in a live plant"),
            ("Odoo and Oracle Fusion connectors", "pilot", "Being checked against real systems"),
            ("On-premise installation", "pilot", "Test run on Docker passed; not yet installed at a customer"),
            ("Voice conversation", "building", "Needs a live accuracy test before release"),
            ("Deep investigation, order journey, analysis, quality prediction, optimisation", "design", "Designs approved; build in progress"),
        ],
    },
    "pilot": {
        "kicker": "Pilot", "title": "Try it on your own factory's data",
        "lead": "We are starting with a small number of factories. If you run a plant, planning or supply chain, let's talk.",
        "steps": [("Short call", "We learn about your plant, your ERP and your daily questions."),
                  ("Readiness check", "A simple checklist of what the plant needs: ERP access, data, people and roles."),
                  ("Shadow mode", "The assistant works on your data; nothing is written to the ERP."),
                  ("Decide together", "You see what it found and decide what comes next.")],
        "cta": "E-mail us to join the pilot",
        "mail_subject": "Masnaa AI pilot",
        "placeholder": "Contact address coming soon",
    },
    "faq": {
        "kicker": "Questions", "title": "Frequently asked questions",
        "items": [
            ("Can it change our ERP by itself?", "No. It prepares the change and an authorised person approves it. With SAP Business One, SAP's own approval procedure can also hold the document. Every step is in the audit log."),
            ("Which ERP systems does it work with?", "SAP Business One is connected and tested on a test company. Connectors for Odoo and Oracle Fusion are built and being checked against real systems."),
            ("Where does our data go?", "The assistant runs on your server or in the cloud. To answer, your question and the data it needs are sent to the AI service you choose. You can choose a model that runs inside your plant."),
            ("Does it really work in Arabic?", "Yes. The conversation and the whole interface work in Arabic, right to left, as well as in English."),
            ("Do we have to trust it from day one?", "No. Start read-only or in shadow mode: it shows what it would propose without writing anything to the ERP."),
            ("What does a pilot cost?", "Pilot terms are agreed with each plant. Contact us and we will explain."),
        ],
    },
    "footer": {"tagline": "Ask your factory.", "about": "An AI assistant for factories, connected to the ERP.",
               "rights": "© 2026 Masnaa AI. All rights reserved.", "pilot": "In pilot.",
               "lang_label": "العربية"},
}

AR = {
    "lang": "ar", "dir": "rtl",
    "meta": {
        "title": "مصنع AI | اسأل مصنعك — مساعد ذكاء اصطناعي للمصانع على نظام ERP",
        "description": "مصنع AI مساعد ذكاء اصطناعي للمصانع يقرأ بيانات نظام ERP (SAP Business One)، ويجيب بالعربية "
                       "والإنجليزية، ويُظهر المخاطر مبكرًا، ويجهّز التغييرات ليوافق عليها شخص مخوّل. في مرحلة التجربة.",
    },
    "skip": "انتقل إلى المحتوى",
    "nav": {"product": "المنتج", "how": "كيف يعمل", "features": "المزايا", "integrations": "الربط",
            "security": "الأمان", "faq": "أسئلة شائعة", "cta": "انضم للتجربة", "menu": "القائمة",
            "lang_label": "English", "lang_title": "Read the site in English",
            "theme": "تبديل الوضع الفاتح / الداكن"},
    "hero": {
        "eyebrow": "الآن في مرحلة التجربة مع عدد محدود من المصانع",
        "title": "اسأل مصنعك.",
        "lead": "مصنع AI مساعد ذكي يتصل بنظام ERP في مصنعك. يسأله فريق التخطيط والإنتاج والصيانة والمشتريات "
                "والجودة بالعربية أو الإنجليزية، فيقرأ البيانات الحقيقية ويجيب بالأرقام والأسباب، ويُظهر المخاطر قبل "
                "وقوعها، ويجهّز الخطوة التالية. لا يتغير شيء في ERP إلا بعد موافقة شخص مخوّل.",
        "cta": "انضم للتجربة", "cta2": "شاهد كيف يعمل",
        "chips": ["عربي وإنجليزي", "SAP Business One", "شخص مخوّل يوافق على كل تغيير"],
    },
    "mock": {
        "label": "مثال محادثة (بيانات تجريبية)",
        "q": "أي الأوامر ستتأخر هذا الأسبوع، ولماذا؟",
        "a": "٣ أوامر إنتاج معرّضة للتأخير. السبب الرئيسي نقص في مكوّن واحد.",
        "rows": [("PO-1042", "نقص صاج ٢ مم", "82%"),
                 ("PO-1057", "توقف الخط ٢", "64%"),
                 ("PO-1061", "تأخر المورد ٤ أيام", "41%")],
        "risk": "خطر التأخير",
        "prop_title": "اقتراح: نقل PO-1042 إلى الخميس",
        "prop_note": "في انتظار مشرف التخطيط",
        "approve": "موافقة", "reject": "رفض",
    },
    "problem": {
        "kicker": "المشكلة",
        "title": "الإجابات موجودة في نظام ERP… لكنها مدفونة في شاشات وتقارير كثيرة.",
        "lead": "كل صباح تتكرر نفس الأسئلة. والوصول للإجابة يعني فتح شاشات كثيرة والتصدير إلى Excel والسؤال هنا "
                "وهناك — وحتى ذلك الحين يكون اليوم قد بدأ.",
        "questions": ["أي أوامر الإنتاج ستتأخر؟", "ما المواد التي ستنقص الأسبوع القادم؟",
                      "أي ماكينة قد تتوقف — وأي أوامر عملاء ستتأثر؟", "أي مورد يتأخر باستمرار؟"],
        "close": "مصنع AI يضع هذه الإجابات على بُعد سؤال واحد، ومعها الأسباب.",
    },
    "how": {
        "kicker": "كيف يعمل", "title": "من السؤال إلى إجراء موافَق عليه — والقرار للإنسان",
        "steps": [
            ("اربط", "يتصل مصنع AI بنظام ERP. ابدأ بالقراءة فقط أو بوضع الظل حتى يثق المصنع به."),
            ("اسأل", "اكتب سؤالك بالعربية أو الإنجليزية، أو افتح مركز القيادة لترى مخاطر اليوم."),
            ("افهم", "تحصل على الإجابة بالأرقام والأسباب ورسم بياني من البيانات الحية — لا تخمين."),
            ("وافق", "عند الحاجة لتغيير يجهّز الطلب، ويوافق عليه شخص مخوّل، وكل خطوة مسجّلة."),
        ],
    },
    "features": {
        "kicker": "المزايا", "title": "مساعد واحد للمصنع كله",
        "lead": "لفرق التخطيط والإنتاج والصيانة والمشتريات والمخزون والجودة.",
        "now": "في التجربة", "soon": "قريبًا",
        "areas": [
            ("chat", "المساعد الذكي", "now", [
                "محادثة بالعربية والإنجليزية",
                "رسوم وأرقام وجداول من البيانات الحية داخل الإجابة",
                "لوحات مخصصة بطلب بسيط — أو ابنها بنفسك بالنقر",
                "دعم القرار: ماذا تفعل أولًا، ولماذا، والأثر المتوقع",
                "ماذا لو؟ الخطر قبل وبعد تغيير موعد التسليم",
                "تقرير الخردة من صورة، والموافقة لشخص مخوّل"]),
            ("gauge", "مركز القيادة والرؤى", "now", [
                "الأوامر المفتوحة والمتأخرة والمعرّضة للتأخير، نقص المواد وتكلفة التأخير",
                "نسبة احتمال تأخر كل أمر مع أسبابها بكلمات واضحة",
                "توقع نقص المخزون: أيام التغطية وتاريخ النفاد وموعد الطلب والكمية",
                "اختبار الدقة على بيانات سابقة لم يرها — يقول \"بيانات غير كافية\" بدل التخمين",
                "لوحة القيمة: ما اقتُرح وما تمت الموافقة عليه وسرعة القرار"]),
            ("calendar", "التخطيط والإنتاج", "now", [
                "الجدول الزمني، وتغيير المواعيد يمر بالموافقة",
                "تسليم الوردية في صفحة واحدة: المتأخر والنقص والموافقات المعلقة",
                "شاشة أرض المصنع بأزرار كبيرة للمشغل",
                "إعداد المصنع: للمخزون أو حسب الطلب أو التجميع حسب الطلب (MTS / MTO / CTO) مع مستشار",
                "ملفات صناعية جاهزة: تصنيع منفصل، أغذية ومشروبات، صناعات تحويلية، تعبئة، معادن وبلاستيك، درفلة الصلب"]),
            ("wrench", "الصيانة", "now", [
                "سجل المعدات والتوقفات وأوامر الصيانة، مع استيراد البيانات",
                "مؤشرات الاعتمادية ومؤشر خطر الأعطال لكل معدة",
                "أي أوامر عملاء تتأثر عند توقف خط أو ماكينة"]),
            ("truck", "المشتريات والموردون", "now", [
                "مقارنة عروض الموردين: التكلفة الواصلة والتقييم والترتيب",
                "رفع عرض المورد (CSV أو Excel) كمسودة تُؤكَّد",
                "تقدير السعر من تاريخ الشراء مع ذكر عدد السجلات",
                "التزام المورد بالمواعيد والجودة، مع مخطط زمني للمصنع"]),
            ("box", "المخزون والجودة", "now", [
                "أيام التغطية، الأصناف تحت حد الطلب، الدفعات القريبة من الانتهاء، الأصناف بطيئة الحركة",
                "خط زمني للمخزون (للمخزون وحسب الطلب) وتكلفة كل أمر عميل",
                "حالات عدم المطابقة وعمرها، باريتو العيوب، إيقاف أو إفراج دفعة، الإجراءات التصحيحية"]),
        ],
        "soon_title": "قريبًا",
        "soon_lead": "مصممة ومعتمدة وقيد البناء الآن. لن نعلن عن أي منها متاحًا إلا عندما يكون متاحًا فعلًا.",
        "soon_items": [
            ("mic", "المحادثة الصوتية", "تحدّث مع المساعد بالعربية (ومنها اللهجة المصرية) والإنجليزية. الموافقات تبقى بالنقر، لا بالصوت."),
            ("search", "التحقيق المعمّق والسبب الجذري", "اسأل عن مشكلة فيتتبع كل البيانات المرتبطة ويكتب: ماذا يحدث، لماذا، الأثر، وماذا نفعل."),
            ("route", "رحلة الطلب", "عرض مرئي لكل خطوة في سلسلة الإمداد لأمر واحد أو لعدة أوامر — وأين تتعطل."),
            ("chart", "تحليل الإنتاج", "فرق المواد، الخردة، الالتزام بموعد الانتهاء، العيوب والإنتاجية عبر الزمن، مع أسبابها."),
            ("target", "التنبؤ بالجودة", "اكتشاف انحراف العملية قبل خروج القطع عن الحدود، وربط العيوب بالماكينة أو الوردية أو دفعة المورد."),
            ("spark", "التحسين ومستشار التطوير", "سياسة المخزون وترتيب الأوامر على الخطوط وسيناريوهات الطاقة، في توصيات مرتّبة وقابلة للقياس."),
        ],
    },
    "roles": {
        "kicker": "لمن؟", "title": "كل دور يرى ما يحتاجه — ويطلب ما يُسمح له به",
        "items": [
            ("مديرو المصانع والعمليات", "مخاطر اليوم وتكلفة التأخير وما يجب حسمه أولًا."),
            ("المخططون", "الأوامر المعرّضة للتأخير والنقص وتغييرات الجدول الجاهزة للموافقة."),
            ("الصيانة", "خطر الأعطال والتوقفات وأثرها على أوامر العملاء."),
            ("المشتريات", "عروض الموردين وتقدير الأسعار والموردون المتأخرون."),
            ("الجودة", "عدم المطابقة وباريتو العيوب وإيقاف الدفعات والإفراج عنها."),
            ("المشغلون", "شاشة بسيطة لأرض المصنع لتسجيل الإنتاج والخردة والسؤال."),
        ],
    },
    "integrations": {
        "kicker": "الربط", "title": "يعمل مع نظام ERP الذي تستخدمه",
        "lead": "مصنع AI يقرأ بيانات ERP عبر موصل، ولا يكتب إلا التغييرات الموافَق عليها.",
        "items": [
            ("SAP Business One", "تجربة", "تم الربط والاختبار على شركة SAP تجريبية، ويحترم إجراءات الموافقة داخل SAP. لم يُشغَّل بعد في مصنع حقيقي."),
            ("Odoo", "موصل قيد التحقق", "الموصل جاهز، ويجري التحقق منه على نظام Odoo حقيقي."),
            ("Oracle Fusion Cloud SCM", "موصل قيد التحقق", "الموصل جاهز، ويجري التحقق منه على نظام Oracle حقيقي."),
            ("Excel", "عرض تجريبي", "ملف تجريبي لتجربة المساعد قبل ربط نظام ERP."),
        ],
        "ai_title": "اختر خدمة الذكاء الاصطناعي",
        "ai_text": "استخدم Claude أو أي خدمة متوافقة مع OpenAI — ومنها نماذج تعمل داخل المصنع — مع حاسبة تكلفة وحد للميزانية.",
    },
    "security": {
        "kicker": "الأمان والموافقات", "title": "المساعد يقترح. والإنسان يقرر.",
        "lead": "مصمم ليكسب ثقة المصنع خطوة بخطوة.",
        "items": [
            ("check", "شخص مخوّل يوافق على كل تغيير", "المساعد يقرأ ويقترح فقط. لا يُكتب شيء في ERP قبل موافقة شخص مخوّل."),
            ("user-x", "لا موافقة ذاتية", "لا يستطيع أحد الموافقة على طلبه هو."),
            ("users", "أدوار وصلاحيات", "مشغل، مخطط، مشرف، مدير، مهندس جودة، مشترٍ، مسؤول نظام — كلٌّ يرى ويطلب ما يسمح به دوره."),
            ("eye", "معاينة الأثر قبل الموافقة", "بطاقة \"إذا وافقت\" توضح الأثر على التأخير والأوامر الأخرى ووصول المواد، محسوبة من بيانات ERP."),
            ("list", "سجل تدقيق كامل", "كل طلب وموافقة ورفض ونتيجة مسجّلة."),
            ("shield", "وضع الظل والقراءة فقط", "شغّله للقراءة فقط أو في وضع الظل حتى يطمئن المصنع."),
        ],
        "deploy_title": "داخل المصنع أو على السحابة",
        "deploy_text": "ثبّته داخل مصنعك (On-premise) أو على السحابة بمعالج تثبيت. الدخول بحساب الشركة (SSO). الدعم عن بُعد بإذنك فقط. التغييرات الحساسة في الإدارة تحتاج موافقة مسؤول ثانٍ.",
        "honest": "للعلم: للإجابة يُرسَل سؤالك وبيانات ERP اللازمة إلى خدمة الذكاء الاصطناعي التي تختارها. اختر نموذجًا يعمل داخل المصنع لتبقى البيانات كلها في الموقع.",
    },
    "status": {
        "kicker": "أين نحن الآن", "title": "الحالة بصراحة",
        "lead": "مصنع AI في مرحلة التجربة الأولى. هذه حالة كل جزء اليوم.",
        "cols": ("الجزء", "الحالة", "ملاحظة"),
        "labels": {"ready": "جاهز", "pilot": "تجربة", "building": "قيد البناء", "design": "مصمم"},
        "rows": [
            ("المساعد والمحادثة بالعربية والإنجليزية", "ready", "يعمل على بيانات العرض وبيانات ERP"),
            ("الموافقات وسجل التدقيق والأدوار", "ready", "لا يُكتب شيء في ERP قبل الموافقة"),
            ("مركز القيادة والرؤى والتوقعات", "ready", "تقديرات إحصائية وليست وعودًا، مع اختبار على بيانات سابقة"),
            ("الصيانة وخطر الأعطال", "ready", "يحتاج بيانات التوقفات من المصنع"),
            ("المشتريات والموردون والمخزون وتكلفة الأمر", "ready", "حقول SAP تحتاج تحققًا نهائيًا في كل مصنع"),
            ("الربط مع SAP Business One", "pilot", "تم الاختبار على شركة SAP تجريبية، ولم يُشغَّل بعد في مصنع حقيقي"),
            ("موصلات Odoo وOracle Fusion", "pilot", "قيد التحقق على أنظمة حقيقية"),
            ("التثبيت داخل المصنع", "pilot", "نجح التشغيل التجريبي على Docker، ولم يُثبَّت بعد عند عميل"),
            ("المحادثة الصوتية", "building", "تحتاج اختبار دقة حي قبل الإتاحة"),
            ("التحقيق المعمّق ورحلة الطلب والتحليل والتنبؤ بالجودة والتحسين", "design", "التصميمات معتمدة والبناء جارٍ"),
        ],
    },
    "pilot": {
        "kicker": "التجربة", "title": "جرّبه على بيانات مصنعك",
        "lead": "نبدأ مع عدد محدود من المصانع. إذا كنت مدير مصنع أو تخطيط أو سلاسل إمداد، تواصل معنا.",
        "steps": [("مكالمة قصيرة", "نتعرف على مصنعك ونظام ERP وأسئلتك اليومية."),
                  ("فحص الجاهزية", "قائمة بسيطة بما يحتاجه المصنع: الوصول إلى ERP والبيانات والأشخاص والأدوار."),
                  ("وضع الظل", "يعمل المساعد على بياناتك دون أن يكتب شيئًا في ERP."),
                  ("نقرر معًا", "ترى ما وجده المساعد وتقرر الخطوة التالية.")],
        "cta": "راسلنا للانضمام للتجربة",
        "mail_subject": "تجربة مصنع AI",
        "placeholder": "عنوان التواصل قريبًا",
    },
    "faq": {
        "kicker": "أسئلة", "title": "أسئلة شائعة",
        "items": [
            ("هل يغيّر نظام ERP بنفسه؟", "لا. يجهّز التغيير ويوافق عليه شخص مخوّل. ومع SAP Business One يمكن أيضًا لإجراء الموافقة داخل SAP أن يوقف المستند. كل خطوة في سجل التدقيق."),
            ("ما أنظمة ERP التي يعمل معها؟", "SAP Business One مربوط ومختبر على شركة تجريبية. موصلات Odoo وOracle Fusion جاهزة وقيد التحقق على أنظمة حقيقية."),
            ("أين تذهب بياناتنا؟", "يعمل المساعد على خادمك أو على السحابة. للإجابة يُرسَل سؤالك والبيانات اللازمة إلى خدمة الذكاء الاصطناعي التي تختارها، ويمكنك اختيار نموذج يعمل داخل المصنع."),
            ("هل يعمل بالعربية فعلًا؟", "نعم. المحادثة والواجهة كلها بالعربية من اليمين لليسار، وبالإنجليزية أيضًا."),
            ("هل يجب أن نثق به من اليوم الأول؟", "لا. ابدأ بالقراءة فقط أو بوضع الظل: يعرض ما كان سيقترحه دون أن يكتب شيئًا في ERP."),
            ("كم تكلفة التجربة؟", "شروط التجربة يُتفق عليها مع كل مصنع. تواصل معنا ونوضح لك."),
        ],
    },
    "footer": {"tagline": "اسأل مصنعك.", "about": "مساعد ذكاء اصطناعي للمصانع، متصل بنظام ERP.",
               "rights": "© 2026 مصنع AI. جميع الحقوق محفوظة.", "pilot": "في مرحلة التجربة.",
               "lang_label": "English"},
}


# ---------------------------------------------------------------- images, motion and product tour (2026-11-30)
EN.update({
    "img": {
        "hero": "A modern production line at dusk (AI-generated illustration)",
        "problem": "A planner and a plant manager reviewing the schedule in a control room (AI-generated illustration)",
        "flow": "ERP data flowing into the assistant and out as charts and an approval (AI-generated illustration)",
        "team": "Workers at machines on a factory floor",
        "pilot": "A factory hall",
        "areas": ["An operator using a tablet beside a CNC machine (AI-generated illustration)",
                  "An engineer with a tablet in a factory", "A metal part being machined on a lathe",
                  "Two technicians repairing an electric motor", "An aerial view of a container yard",
                  "Warehouse racks with wrapped pallets"],
    },
    "mock_extra": {"approved": "Approved by the planning supervisor · written to the audit log", "typing": "Masnaa AI is checking the ERP…"},
    "ticker_label": "Questions planners ask every day",
    "ticker": ["Which orders will be late this week?", "What runs short next week?", "Which machine is at risk of a breakdown?",
               "Which supplier keeps delivering late?", "What should we do first today?", "What if we move WO-1025 to Monday?",
               "How many days of cover do we have for steel sheet?", "Which customer orders does Line 2 hold up?",
               "Prepare the shift handover", "Compare the three supplier quotes"],
    "tour": {
        "kicker": "Product tour", "title": "Real screens. Demo data.",
        "lead": "These are the actual Masnaa AI screens, running on the built-in demo data. Nothing here is a mock-up.",
        "badge": "Real product · demo data",
        "auto": "Pause the tour", "play": "Play the tour",
        "tabs": [("command", "Command center", "Today's open, late and at-risk orders, shortages and cost of delay, with a daily briefing."),
                 ("insights", "Overview", "Orders by due week and by status, with the risk picture for the plant."),
                 ("board", "Schedule", "Every order on a timeline. Moving a date becomes a request for approval."),
                 ("decisions", "Decision support", "What to do first and why, with a what-if on the due date."),
                 ("handover", "Shift handover", "One page for the next shift: orders needing action, shortages, notes."),
                 ("purchasing", "Purchasing", "Open purchase lines, expected arrival and the orders a late line hurts.")],
    },
    "footer_media": "Photos: Unsplash and Pexels. Some images are AI-generated illustrations. Product screens are real, on demo data.",
})

AR.update({
    "img": {
        "hero": "خط إنتاج حديث في المساء (صورة توضيحية مولّدة بالذكاء الاصطناعي)",
        "problem": "مخطط ومدير مصنع يراجعان الجدول في غرفة التحكم (صورة توضيحية مولّدة بالذكاء الاصطناعي)",
        "flow": "بيانات ERP تتدفق إلى المساعد وتخرج رسومًا وموافقة (صورة توضيحية مولّدة بالذكاء الاصطناعي)",
        "team": "عمال على الماكينات في أرض المصنع",
        "pilot": "صالة مصنع",
        "areas": ["مشغل يستخدم جهازًا لوحيًا بجوار ماكينة CNC (صورة توضيحية مولّدة بالذكاء الاصطناعي)",
                  "مهندس يحمل جهازًا لوحيًا في المصنع", "قطعة معدنية تُشغَّل على المخرطة",
                  "فنيان يصلحان محركًا كهربائيًا", "منظر علوي لساحة حاويات",
                  "أرفف مخزن عليها منصات مغلفة"],
    },
    "mock_extra": {"approved": "وافق مشرف التخطيط · سُجّل في سجل التدقيق", "typing": "مصنع AI يراجع بيانات ERP…"},
    "ticker_label": "أسئلة يسألها المخططون كل يوم",
    "ticker": ["أي الأوامر ستتأخر هذا الأسبوع؟", "ما الذي سينقص الأسبوع القادم؟", "أي ماكينة معرّضة للعطل؟",
               "أي مورد يتأخر باستمرار؟", "ماذا نفعل أولًا اليوم؟", "ماذا لو نقلنا WO-1025 إلى الاثنين؟",
               "كم يوم تغطية لدينا من الصاج؟", "أي أوامر عملاء يعطّلها الخط ٢؟",
               "جهّز تسليم الوردية", "قارن عروض الموردين الثلاثة"],
    "tour": {
        "kicker": "جولة في المنتج", "title": "شاشات حقيقية. بيانات تجريبية.",
        "lead": "هذه شاشات مصنع AI الفعلية، تعمل على بيانات العرض التجريبية المدمجة. لا شيء هنا تصميم وهمي.",
        "badge": "المنتج الحقيقي · بيانات تجريبية",
        "auto": "إيقاف الجولة", "play": "تشغيل الجولة",
        "tabs": [("command", "مركز القيادة", "الأوامر المفتوحة والمتأخرة والمعرّضة للتأخير، والنقص وتكلفة التأخير، مع ملخص يومي."),
                 ("insights", "نظرة عامة", "الأوامر حسب أسبوع الاستحقاق والحالة، مع صورة المخاطر في المصنع."),
                 ("board", "الجدول", "كل أمر على خط زمني، وتغيير الموعد يصبح طلبًا يحتاج موافقة."),
                 ("decisions", "دعم القرار", "ماذا تفعل أولًا ولماذا، مع ماذا لو تغيّر موعد التسليم."),
                 ("handover", "تسليم الوردية", "صفحة واحدة للوردية التالية: الأوامر التي تحتاج إجراء، النقص، الملاحظات."),
                 ("purchasing", "المشتريات", "بنود الشراء المفتوحة وموعد الوصول المتوقع والأوامر التي يضرها التأخير.")],
    },
    "footer_media": "الصور: Unsplash وPexels. بعض الصور توضيحية مولّدة بالذكاء الاصطناعي. شاشات المنتج حقيقية على بيانات تجريبية.",
})


# ---------------------------------------------------------------- disclaimers in the footer (2026-11-30, owner request)
# Plain-language notes, not legal text: the owner should have a lawyer review them before the public launch.
EN["notes"] = {
    "title": "Important notes",
    "link": "Important notes",
    "items": [
        ("Pilot stage", "Masnaa AI is in a pilot with a small number of factories. Features, availability and the status shown on this "
                        "page can change. Nothing on this website is an offer or a contract; pilot terms are agreed in writing with each plant."),
        ("No promised results", "We do not claim savings, results, customers or certifications. Forecasts, risk percentages and "
                                "recommendations are statistical estimates, not promises."),
        ("AI can make mistakes", "Answers come from an AI model and can be wrong or incomplete. Check important figures in your ERP. "
                                 "Nothing is written to the ERP until an authorised person approves it, and that person stays responsible for the decision."),
        ("Coming soon", "Features marked \"Coming soon\" are designed but not released. Their scope and timing may change."),
        ("Demo data", "The product screenshots and the example conversation use demo data. Order numbers, items, figures and names are not real."),
        ("Images", "Photos are from Unsplash and Pexels under their licences. Some images are AI-generated illustrations; the people "
                   "shown are not our customers or staff."),
        ("Trademarks", "SAP and SAP Business One are trademarks of SAP SE, Odoo of Odoo S.A., Oracle and Oracle Fusion of Oracle "
                       "Corporation, Excel of Microsoft, Claude of Anthropic and OpenAI of OpenAI. Masnaa AI is not affiliated with, endorsed "
                       "or certified by these companies; their names only describe what Masnaa AI can connect to."),
        ("Your data", "To answer, a question and the ERP data it needs are sent to the AI service the plant chooses, under that service's "
                      "terms. A model that runs inside the plant keeps the data on site."),
        ("This website", "This website has no tracking scripts, analytics or advertising cookies. Your light / dark choice is kept only in your own browser."),
        ("Not professional advice", "This website is general information about the product. It is not engineering, legal, financial "
                                    "or safety advice; safety-critical decisions follow the plant's own procedures."),
    ],
}
AR["notes"] = {
    "title": "ملاحظات مهمة",
    "link": "ملاحظات مهمة",
    "items": [
        ("مرحلة التجربة", "مصنع AI في مرحلة تجربة مع عدد محدود من المصانع. قد تتغير المزايا ومواعيد الإتاحة والحالة المعروضة في هذه الصفحة. "
                          "لا شيء في هذا الموقع عرض أو عقد؛ شروط التجربة يُتفق عليها كتابةً مع كل مصنع."),
        ("لا وعود بنتائج", "لا ندّعي توفيرًا أو نتائج أو عملاء أو شهادات. التوقعات ونِسَب الخطر والتوصيات تقديرات إحصائية وليست وعودًا."),
        ("الذكاء الاصطناعي قد يخطئ", "الإجابات من نموذج ذكاء اصطناعي وقد تكون خاطئة أو ناقصة. تحقّق من الأرقام المهمة في نظام ERP. "
                                     "لا يُكتب شيء في ERP قبل موافقة شخص مخوّل، ويبقى هذا الشخص مسؤولًا عن القرار."),
        ("قريبًا", "المزايا المكتوب عليها \"قريبًا\" مصممة لكنها غير متاحة بعد، وقد يتغير نطاقها وموعدها."),
        ("بيانات تجريبية", "صور شاشات المنتج ومثال المحادثة تستخدم بيانات تجريبية. أرقام الأوامر والأصناف والأرقام والأسماء ليست حقيقية."),
        ("الصور", "الصور الفوتوغرافية من Unsplash وPexels وفق تراخيصهما. بعض الصور توضيحية مولّدة بالذكاء الاصطناعي، والأشخاص فيها "
                  "ليسوا من عملائنا أو موظفينا."),
        ("العلامات التجارية", "SAP وSAP Business One علامتان تجاريتان لشركة SAP SE، وOdoo لشركة Odoo S.A.، وOracle وOracle Fusion لشركة "
                              "Oracle Corporation، وExcel لشركة Microsoft، وClaude لشركة Anthropic، وOpenAI لشركة OpenAI. مصنع AI غير تابع لهذه "
                              "الشركات ولا معتمد منها؛ أسماؤها تُذكر فقط لبيان ما يمكن لمصنع AI الاتصال به."),
        ("بياناتك", "للإجابة يُرسَل السؤال وبيانات ERP اللازمة إلى خدمة الذكاء الاصطناعي التي يختارها المصنع، وفق شروط تلك الخدمة. "
                    "النموذج الذي يعمل داخل المصنع يُبقي البيانات في الموقع."),
        ("هذا الموقع", "لا يستخدم هذا الموقع أدوات تتبّع أو تحليلات أو ملفات تعريف ارتباط إعلانية. اختيارك للوضع الفاتح أو الداكن يُحفظ في متصفحك فقط."),
        ("ليست استشارة مهنية", "هذا الموقع معلومات عامة عن المنتج، وليس استشارة هندسية أو قانونية أو مالية أو استشارة سلامة؛ "
                               "القرارات المتعلقة بالسلامة تتبع إجراءات المصنع نفسه."),
    ],
}


# ---------------------------------------------------------------- predictions, added value, new features (2026-12-07)
# Source of truth: the factory agent's finished plans 2026-11-30 .. 2026-12-06 (deep investigation, SAP change log,
# order journey, quality prediction, production analysis, optimisation adviser, ERP parity, forecast panels).
# All built and tested on demo data only; never run at a real plant. Voice is built but waits for a live accuracy test.
EN["pred"] = {
    "kicker": "Predictions", "title": "See problems coming, and how sure each forecast is",
    "lead": "Masnaa AI looks ahead across orders, stock, machines, quality and suppliers. Every forecast shows its reasons "
            "and how accurate it has been on your own past data.",
    "value_word": "Value",
    "items": [
        ("calendar", "Late orders", "A percentage chance that each open order finishes late, with the reasons in plain words.",
         "Move or expedite orders while there is still time."),
        ("box", "Stock-outs", "Days of cover, the expected run-out date, and when and how much to order.",
         "Order before the line stops, without overstocking."),
        ("wrench", "Machine breakdowns", "Reliability models per machine estimate breakdown risk; your company decides if and when an alert is raised.",
         "Plan maintenance before a breakdown hits customer orders."),
        ("target", "Quality drift", "Control charts spot a process drifting before parts go out of tolerance and estimate when it will cross the limit.",
         "Correct the process before scrap and rework."),
        ("truck", "Supplier delays", "An expected arrival date for every open purchase line, from each supplier's measured on-time record.",
         "Chase the right supplier early and protect the orders that depend on it."),
        ("chart", "Capacity", "Load against capacity per line and week, the bottleneck, and what-if for an extra shift or another line.",
         "See overloaded weeks in advance and test options before deciding."),
    ],
    "trust_title": "Forecasts you can check",
    "trust": ["Tested on past data the model has not seen; the accuracy is shown next to the forecast.",
              "Says \"not enough data\" instead of giving a number it cannot support.",
              "Several methods compete; each company can choose and tune the model per case, with the effect explained.",
              "A forecast panel on every screen, and a warning when a fixed model measures worse than the others."],
    "note": "Forecasts are statistical estimates, not promises. Accuracy depends on each plant's data and is measured during the pilot.",
    "chart": {"history": "History", "forecast": "Forecast", "range": "Likely range", "limit": "Run-out",
              "caption": "Illustration of how a forecast and its likely range are shown (demo data)."},
}
AR["pred"] = {
    "kicker": "التنبؤات", "title": "اعرف المشكلة قبل وقوعها، وكم أنت واثق من كل توقع",
    "lead": "يتطلع مصنع AI إلى الأمام عبر الأوامر والمخزون والماكينات والجودة والموردين. كل توقع يعرض أسبابه ومدى دقته على بيانات مصنعك السابقة.",
    "value_word": "القيمة",
    "items": [
        ("calendar", "تأخر الأوامر", "نسبة احتمال تأخر كل أمر مفتوح، مع الأسباب بكلمات واضحة.", "قدّم الأوامر أو سرّعها ما دام هناك وقت."),
        ("box", "نفاد المخزون", "أيام التغطية وتاريخ النفاد المتوقع، ومتى وكم تطلب.", "اطلب قبل أن يتوقف الخط، دون تكديس مخزون."),
        ("wrench", "أعطال الماكينات", "نماذج اعتمادية لكل ماكينة تقدّر خطر العطل، وشركتك تقرر هل ومتى يصدر التنبيه.", "خطط للصيانة قبل أن يصيب العطل أوامر العملاء."),
        ("target", "انحراف الجودة", "خرائط التحكم تكتشف انحراف العملية قبل خروج القطع عن الحدود، وتقدّر متى ستتجاوز الحد.", "صحّح العملية قبل الخردة وإعادة التشغيل."),
        ("truck", "تأخر الموردين", "تاريخ وصول متوقع لكل بند شراء مفتوح، من سجل التزام كل مورد المقاس.", "تابع المورد الصحيح مبكرًا واحمِ الأوامر التي تعتمد عليه."),
        ("chart", "الطاقة الإنتاجية", "الحِمل مقابل الطاقة لكل خط وأسبوع، وعنق الزجاجة، وماذا لو أضفنا وردية أو خطًا آخر.", "شاهد الأسابيع المحمّلة مسبقًا وجرّب الخيارات قبل القرار."),
    ],
    "trust_title": "توقعات يمكنك التحقق منها",
    "trust": ["تُختبر على بيانات سابقة لم يرها النموذج، وتظهر الدقة بجوار التوقع.",
              "يقول \"بيانات غير كافية\" بدل أن يعطي رقمًا لا يستطيع دعمه.",
              "عدة طرق تتنافس؛ ويمكن لكل شركة اختيار النموذج وضبطه لكل حالة مع شرح الأثر.",
              "لوحة توقعات في كل شاشة، وتنبيه عندما يقيس نموذج ثابت أسوأ من البدائل."],
    "note": "التوقعات تقديرات إحصائية وليست وعودًا. الدقة تعتمد على بيانات كل مصنع وتُقاس أثناء التجربة.",
    "chart": {"history": "السابق", "forecast": "التوقع", "range": "النطاق المرجّح", "limit": "النفاد",
              "caption": "توضيح لطريقة عرض التوقع ونطاقه المرجّح (بيانات تجريبية)."},
}

EN["value"] = {
    "kicker": "Added value", "title": "What Masnaa AI adds to the plant",
    "lead": "Built for the people who plan, make, maintain, buy and check, every day.",
    "items": [
        ("eye", "Fewer surprises", "Late orders, shortages, breakdown risk, quality drift and supplier delays show up before they happen, not in tomorrow's report."),
        ("chat", "Faster, better decisions", "One question replaces many screens and spreadsheets. Each answer comes with numbers, reasons and options."),
        ("search", "Root cause, not symptoms", "Deep investigation follows the chain across orders, materials, purchasing and quality, and writes what happened, why and what to do."),
        ("spark", "Continuous improvement", "The improvement adviser ranks recommendations by impact, confidence and effort, then follows up the observed change."),
        ("shield", "Control and trust", "A person approves every change. Every request and the ERP's answer are kept in an audit log and an ERP change log you can export."),
        ("users", "One tool, two languages", "The whole team works in Arabic or English, on computer, tablet or phone."),
    ],
    "note": "We do not claim savings yet. With each pilot plant we agree what to measure before we start.",
}
AR["value"] = {
    "kicker": "القيمة المضافة", "title": "ما الذي يضيفه مصنع AI للمصنع",
    "lead": "مصمم للفرق التي تخطط وتنتج وتصون وتشتري وتفحص كل يوم.",
    "items": [
        ("eye", "مفاجآت أقل", "الأوامر المتأخرة والنقص وخطر الأعطال وانحراف الجودة وتأخر الموردين تظهر قبل وقوعها، لا في تقرير الغد."),
        ("chat", "قرارات أسرع وأفضل", "سؤال واحد بدل شاشات وجداول كثيرة، وكل إجابة معها الأرقام والأسباب والخيارات."),
        ("search", "السبب الجذري لا الأعراض", "التحقيق المعمّق يتتبع السلسلة عبر الأوامر والمواد والمشتريات والجودة، ويكتب ماذا حدث ولماذا وماذا نفعل."),
        ("spark", "تحسين مستمر", "مستشار التحسين يرتّب التوصيات حسب الأثر والثقة والجهد، ثم يتابع التغيير الملاحظ."),
        ("shield", "تحكم وثقة", "شخص مخوّل يوافق على كل تغيير، وكل طلب ورد نظام ERP محفوظ في سجل تدقيق وسجل تغييرات ERP يمكن تصديره."),
        ("users", "أداة واحدة بلغتين", "يعمل الفريق كله بالعربية أو الإنجليزية، على الكمبيوتر والتابلت والموبايل."),
    ],
    "note": "لا ندّعي توفيرًا بعد. مع كل مصنع في التجربة نتفق مسبقًا على ما سنقيسه.",
}

EN["features"].update({
    "soon_title": "New in the pilot",
    "soon_lead": "Built since our first announcement and now part of the pilot. Tested on demo data; tests at a first plant come next.",
    "new_tag": "New",
    "soon_items": [
        ("search", "Deep investigation and root cause", "Ask about a problem; the assistant follows every related record and writes what is happening, why, the impact and what to do, with material, yield, schedule and price variances."),
        ("route", "Order journey", "Every open order step by step through purchasing, production, quality and delivery, with a daily list of what to chase."),
        ("chart", "Production analysis", "Material variance, scrap, on-time finish, defects, yield and cycle time over time, with the drivers that explain them."),
        ("target", "Quality prediction", "Import inspection files, then see drift charts, defect links to machine, shift or supplier lot, and quality risk ahead."),
        ("spark", "Optimisation and improvement adviser", "Inventory policy, line sequencing, capacity what-if, maintenance timing and supplier split, turned into ranked improvements with follow-up."),
        ("list", "ERP change log", "Every request to change the ERP is logged from preparation to the ERP's answer, and can be exported to Excel."),
    ],
    "later_title": "Coming soon",
    "later_items": [("mic", "Voice conversation", "Built. A live accuracy test in Arabic (including Egyptian) and English comes before release. Approvals stay a click, never by voice.")],
})
AR["features"].update({
    "soon_title": "جديد في التجربة",
    "soon_lead": "بُنيت منذ إعلاننا الأول وأصبحت جزءًا من التجربة. اختُبرت على بيانات تجريبية، والاختبار في أول مصنع هو الخطوة التالية.",
    "new_tag": "جديد",
    "soon_items": [
        ("search", "التحقيق المعمّق والسبب الجذري", "اسأل عن مشكلة فيتتبع المساعد كل البيانات المرتبطة ويكتب ماذا يحدث ولماذا والأثر وماذا نفعل، مع فروقات المواد والإنتاجية والجدول والسعر."),
        ("route", "رحلة الطلب", "كل أمر مفتوح خطوة بخطوة عبر الشراء والإنتاج والجودة والتسليم، مع قائمة يومية بما يجب متابعته."),
        ("chart", "تحليل الإنتاج", "فرق المواد والخردة والالتزام بموعد الانتهاء والعيوب والإنتاجية وزمن الدورة عبر الزمن، مع العوامل التي تفسرها."),
        ("target", "التنبؤ بالجودة", "استورد ملفات الفحص ثم شاهد خرائط الانحراف وربط العيوب بالماكينة أو الوردية أو دفعة المورد وخطر الجودة القادم."),
        ("spark", "التحسين ومستشار التطوير", "سياسة المخزون وترتيب الأوامر على الخطوط وسيناريوهات الطاقة وتوقيت الصيانة وتقسيم الموردين، في تحسينات مرتّبة مع متابعة."),
        ("list", "سجل تغييرات ERP", "كل طلب لتغيير ERP مسجّل من التجهيز حتى رد النظام، ويمكن تصديره إلى Excel."),
    ],
    "later_title": "قريبًا",
    "later_items": [("mic", "المحادثة الصوتية", "تم بناؤها. يسبق الإتاحة اختبار دقة حي بالعربية (ومنها المصرية) والإنجليزية. الموافقات تبقى بالنقر، لا بالصوت.")],
})

for C, rows, label in (
    (EN, [("Predictions: late orders, stock-outs, breakdowns, quality drift, supplier delays, capacity", "ready", "Back-tested on demo data; accuracy is measured per plant in the pilot"),
          ("Deep investigation, order journey, production analysis, optimisation adviser, ERP change log", "ready", "Built and tested on demo data; not yet run at a plant"),
          ("Voice conversation", "building", "Built; live accuracy test before release")], "Being tested"),
    (AR, [("التنبؤات: تأخر الأوامر، نفاد المخزون، الأعطال، انحراف الجودة، تأخر الموردين، الطاقة", "ready", "مختبرة على بيانات تجريبية سابقة، وتُقاس الدقة لكل مصنع أثناء التجربة"),
          ("التحقيق المعمّق، رحلة الطلب، تحليل الإنتاج، مستشار التحسين، سجل تغييرات ERP", "ready", "مبنية ومختبرة على بيانات تجريبية، ولم تُشغَّل بعد في مصنع"),
          ("المحادثة الصوتية", "building", "تم بناؤها، ويسبق الإتاحة اختبار دقة حي")], "قيد الاختبار"),
):
    kept = [r for r in C["status"]["rows"] if r[1] not in ("building", "design")]
    C["status"]["rows"] = kept[:5] + rows[:2] + kept[5:] + rows[2:]
    C["status"]["labels"]["building"] = label

EN["integrations"]["items"][1] = ("Odoo", "Connector under test", "The connector covers every feature; it is being checked against a real Odoo system.")
EN["integrations"]["items"][2] = ("Oracle Fusion Cloud SCM", "Connector under test", "The connector covers every feature; it is being checked against a real Oracle system.")
AR["integrations"]["items"][1] = ("Odoo", "موصل قيد التحقق", "الموصل يغطي كل المزايا، ويجري التحقق منه على نظام Odoo حقيقي.")
AR["integrations"]["items"][2] = ("Oracle Fusion Cloud SCM", "موصل قيد التحقق", "الموصل يغطي كل المزايا، ويجري التحقق منه على نظام Oracle حقيقي.")

EN["faq"]["items"].insert(1, ("How accurate are the predictions?", "Each forecast is tested on past data the model has not seen, and the screen shows that accuracy. With too little data it says so instead of guessing. Accuracy depends on your own data, so we measure it with you during the pilot."))
AR["faq"]["items"].insert(1, ("ما مدى دقة التنبؤات؟", "كل توقع يُختبر على بيانات سابقة لم يرها النموذج، وتعرض الشاشة هذه الدقة. وإذا كانت البيانات قليلة يقول ذلك بدل التخمين. الدقة تعتمد على بيانات مصنعك، لذلك نقيسها معك أثناء التجربة."))

EN["ticker"] = ["Which orders will be late this week?", "When will steel sheet run out?", "Which machine is at risk of a breakdown this month?",
                "Is the diameter on Line 1 drifting?", "Which supplier will deliver late?", "Which week is Line 2 overloaded?",
                "Why was order WO-1025 late?", "What should we improve first?", "Prepare the shift handover", "Compare the three supplier quotes"]
AR["ticker"] = ["أي الأوامر ستتأخر هذا الأسبوع؟", "متى سينفد الصاج؟", "أي ماكينة معرّضة للعطل هذا الشهر؟",
                "هل يوجد انحراف في القطر على الخط ١؟", "أي مورد سيتأخر في التسليم؟", "في أي أسبوع يكون الخط ٢ محمّلًا فوق طاقته؟",
                "لماذا تأخر الأمر WO-1025؟", "ماذا نحسّن أولًا؟", "جهّز تسليم الوردية", "قارن عروض الموردين الثلاثة"]
EN["hero"]["chips"] = ["Arabic and English", "Predictions with accuracy tests", "SAP Business One", "A person approves every change"]
AR["hero"]["chips"] = ["عربي وإنجليزي", "تنبؤات مع اختبار دقة", "SAP Business One", "شخص مخوّل يوافق على كل تغيير"]
EN["nav"]["pred"] = EN["pred"]["kicker"]; AR["nav"]["pred"] = AR["pred"]["kicker"]
EN["nav"]["value"] = EN["value"]["kicker"]; AR["nav"]["value"] = AR["value"]["kicker"]


# ---------------------------------------------------------------- tour: predictions first; voice released (2026-12-07)
EN["tour"]["tabs"] = [
    ("command", "Forecast ahead", "The command center with its forecast panel: open orders by late risk and the items that run short first, each with its method."),
    ("journey", "Late-order risk", "Orders most likely to be late, with the chance in %, and each order's journey from purchasing to delivery."),
    ("stock", "Stock-out forecast", "Items that run short first: first short date, days of cover and the date to act by."),
    ("board", "Schedule", "Every order on a timeline. Moving a date becomes a request for approval."),
    ("decisions", "Decision support", "What to do first and why, with a what-if on the due date."),
    ("handover", "Shift handover", "One page for the next shift: orders needing action, shortages, notes."),
]
AR["tour"]["tabs"] = [
    ("command", "التوقعات القادمة", "مركز القيادة مع لوحة التوقعات: الأوامر المفتوحة حسب خطر التأخير والأصناف التي تنفد أولًا، ولكلٍ طريقة حسابه."),
    ("journey", "خطر تأخر الأوامر", "الأوامر الأكثر احتمالًا للتأخير مع النسبة، ومسار كل أمر من الشراء حتى التسليم."),
    ("stock", "توقع نفاد المخزون", "الأصناف التي تنفد أولًا: أول تاريخ نقص وأيام التغطية والتاريخ الذي يجب التصرف قبله."),
    ("board", "الجدول", "كل أمر على خط زمني، وتغيير الموعد يصبح طلبًا يحتاج موافقة."),
    ("decisions", "دعم القرار", "ماذا تفعل أولًا ولماذا، مع ماذا لو تغيّر موعد التسليم."),
    ("handover", "تسليم الوردية", "صفحة واحدة للوردية التالية: الأوامر التي تحتاج إجراء، النقص، الملاحظات."),
]

# Owner 2026-12-07: voice is finished -> available in the pilot, no "Coming soon" block.
EN["features"]["soon_items"].append(("mic", "Voice conversation", "Talk to the assistant in Arabic (including Egyptian) and English and hear the answer; what was said also appears as text. Approvals stay a click, never by voice."))
AR["features"]["soon_items"].append(("mic", "المحادثة الصوتية", "تحدّث مع المساعد بالعربية (ومنها المصرية) والإنجليزية واسمع الإجابة، ويظهر ما قيل نصًا أيضًا. الموافقات تبقى بالنقر، لا بالصوت."))
EN["features"]["later_items"] = []
AR["features"]["later_items"] = []
for C, txt in ((EN, "Built; speech accuracy is checked live with each pilot plant"), (AR, "مبنية، وتُفحص دقة الكلام مباشرة مع كل مصنع في التجربة")):
    C["status"]["rows"] = [(a, "pilot", txt) if k == "building" else (a, k, n) for a, k, n in C["status"]["rows"]]
EN["notes"]["items"] = [x for x in EN["notes"]["items"] if x[0] != "Coming soon"]
AR["notes"]["items"] = [x for x in AR["notes"]["items"] if x[0] != "قريبًا"]


# ---------------------------------------------------------------- owner 2026-12-08: no "pilot", no status labels, no "Coming soon";
# integrations: SAP B1, Oracle Fusion, Odoo (connectors exist) + SAP S/4HANA Private Cloud and Public Cloud.
# The S/4HANA connectors are NOT built (agent docs/sap-private-cloud-guide.md: "There is NO adapter"), so their card
# says the connection is set up with the customer's SAP team, never "available". Change it only when a connector exists.
EN["meta"]["description"] = ("Masnaa AI is an AI assistant for factories. It connects to your ERP (SAP, Oracle Fusion, Odoo), answers in "
                             "Arabic and English, predicts late orders, shortages, breakdowns and quality drift, and prepares changes that a person approves.")
AR["meta"]["description"] = ("مصنع AI مساعد ذكاء اصطناعي للمصانع يتصل بنظام ERP لديك (SAP وOracle Fusion وOdoo)، ويجيب بالعربية والإنجليزية، "
                             "ويتنبأ بتأخر الأوامر والنقص والأعطال وانحراف الجودة، ويجهّز التغييرات ليوافق عليها شخص مخوّل.")
EN["nav"]["cta"] = EN["hero"]["cta"] = "Book a demo"
AR["nav"]["cta"] = AR["hero"]["cta"] = "احجز عرضًا"
EN["hero"]["eyebrow"] = "AI for factories, connected to your ERP"
AR["hero"]["eyebrow"] = "ذكاء اصطناعي للمصانع، متصل بنظام ERP لديك"
for C in (EN, AR):
    C["features"]["now"] = ""
    C["features"]["new_tag"] = ""
    C["features"]["later_items"] = []
EN["features"]["soon_title"] = "More capabilities"
EN["features"]["soon_lead"] = "Deeper analysis, root cause, optimisation and voice, in the same assistant."
AR["features"]["soon_title"] = "قدرات إضافية"
AR["features"]["soon_lead"] = "تحليل أعمق وسبب جذري وتحسين ومحادثة صوتية، في المساعد نفسه."

EN["integrations"]["lead"] = "Masnaa AI reads your ERP through a connector and writes only approved changes."
EN["integrations"]["items"] = [
    ("SAP Business One", "", "Production, stock, sales and purchasing. Respects SAP's own approval procedures before anything is added."),
    ("SAP S/4HANA", "", "Private Cloud and Public Cloud: our team sets up the connection to your system together with your SAP team."),
    ("Oracle Fusion Cloud SCM", "", "Work orders, inventory, purchasing, shipments and costs, for every feature of the assistant."),
    ("Odoo", "", "Odoo 17 and newer: manufacturing, inventory, purchase, sales and quality, for every feature of the assistant."),
]
AR["integrations"]["lead"] = "مصنع AI يقرأ بيانات ERP عبر موصل، ولا يكتب إلا التغييرات الموافَق عليها."
AR["integrations"]["items"] = [
    ("SAP Business One", "", "الإنتاج والمخزون والمبيعات والمشتريات، مع احترام إجراءات الموافقة داخل SAP قبل إضافة أي مستند."),
    ("SAP S/4HANA", "", "السحابة الخاصة والسحابة العامة: يجهّز فريقنا الاتصال بنظامك بالتعاون مع فريق SAP لديك."),
    ("Oracle Fusion Cloud SCM", "", "أوامر العمل والمخزون والمشتريات والشحنات والتكاليف، لكل مزايا المساعد."),
    ("Odoo", "", "Odoo 17 والأحدث: التصنيع والمخزون والمشتريات والمبيعات والجودة، لكل مزايا المساعد."),
]

EN["pilot"].update({"kicker": "Get started", "title": "See it on your own factory's data",
                    "lead": "Tell us about your plant and your ERP. We start read-only, so nothing in your ERP changes while you evaluate.",
                    "cta": "E-mail us to book a demo", "mail_subject": "Masnaa AI demo"})
AR["pilot"].update({"kicker": "ابدأ الآن", "title": "شاهده على بيانات مصنعك",
                    "lead": "أخبرنا عن مصنعك ونظام ERP لديك. نبدأ بالقراءة فقط، فلا يتغير شيء في ERP أثناء التقييم.",
                    "cta": "راسلنا لحجز عرض", "mail_subject": "عرض مصنع AI"})

EN["pred"]["note"] = "Forecasts are statistical estimates, not promises. Accuracy depends on each factory's data and is measured on it."
AR["pred"]["note"] = "التوقعات تقديرات إحصائية وليست وعودًا. الدقة تعتمد على بيانات كل مصنع وتُقاس عليها."
EN["value"]["note"] = "With each factory we agree what to measure before we start."
AR["value"]["note"] = "مع كل مصنع نتفق مسبقًا على ما سنقيسه."
EN["footer"]["pilot"] = ""
AR["footer"]["pilot"] = ""

def _faq(C, q_old_start, q, a):
    C["faq"]["items"] = [(q, a) if old.startswith(q_old_start) else (old, ans) for old, ans in C["faq"]["items"]]
_faq(EN, "How accurate", "How accurate are the predictions?", "Each forecast is tested on past data the model has not seen, and the screen shows that accuracy. With too little data it says so instead of guessing. Accuracy depends on your own data, so we measure it with you.")
_faq(EN, "Which ERP", "Which ERP systems does it work with?", "SAP Business One, Oracle Fusion Cloud SCM and Odoo (17 and newer) through ready connectors. For SAP S/4HANA, Private Cloud or Public Cloud, our team sets up the connection with your SAP team.")
_faq(EN, "What does a pilot", "What does it cost?", "Terms are agreed with each company, depending on the plant, the users and the features. Contact us and we will explain.")
_faq(AR, "ما مدى دقة", "ما مدى دقة التنبؤات؟", "كل توقع يُختبر على بيانات سابقة لم يرها النموذج، وتعرض الشاشة هذه الدقة. وإذا كانت البيانات قليلة يقول ذلك بدل التخمين. الدقة تعتمد على بيانات مصنعك، لذلك نقيسها معك.")
_faq(AR, "ما أنظمة", "ما أنظمة ERP التي يعمل معها؟", "SAP Business One وOracle Fusion Cloud SCM وOdoo (17 والأحدث) عبر موصلات جاهزة. ولنظام SAP S/4HANA، السحابة الخاصة أو العامة، يجهّز فريقنا الاتصال مع فريق SAP لديك.")
_faq(AR, "كم تكلفة", "كم التكلفة؟", "تُتفق الشروط مع كل شركة حسب المصنع والمستخدمين والمزايا. تواصل معنا ونوضح لك.")

EN["notes"]["items"][0] = ("Early access", "Masnaa AI is offered to a limited number of factories. Features and availability can change. "
                           "Nothing on this website is an offer or a contract; terms are agreed in writing with each company.")
AR["notes"]["items"][0] = ("إتاحة محدودة", "يُقدَّم مصنع AI لعدد محدود من المصانع، وقد تتغير المزايا ومواعيد الإتاحة. لا شيء في هذا الموقع عرض أو عقد؛ "
                           "الشروط يُتفق عليها كتابةً مع كل شركة.")
EN["notes"]["items"] = [(t, d.replace("The product screenshots and the example conversation use demo data", "The product screenshots and the example conversation use demo data")) for t, d in EN["notes"]["items"]]
EN["notes"]["items"].insert(7, ("Connections", "SAP S/4HANA connections are set up per company with its SAP team; the scope is agreed in writing before work starts."))
AR["notes"]["items"].insert(7, ("الاتصال بالأنظمة", "يُجهَّز الاتصال بنظام SAP S/4HANA لكل شركة مع فريق SAP لديها، ويُتفق على النطاق كتابةً قبل بدء العمل."))


# ---------------------------------------------------------------- WhatsApp contact (owner, 2026-12-08)
# Owner wrote the Egypt number as "+01060420444": local 01060420444 -> international +20 106 042 0444.
# (code, English name, Arabic name, display number, wa.me number)
PHONES = [
    ("eg", "Egypt", "مصر", "+20 106 042 0444", "201060420444"),
    ("sa", "Saudi Arabia", "السعودية", "+966 56 879 7024", "966568797024"),
]
WA_TEXT = {"en": "Hello, I would like to know more about Masnaa AI.", "ar": "مرحبًا، أريد معرفة المزيد عن مصنع AI."}
WA_LABELS = {
    "en": {"chat": "Chat on WhatsApp", "choose": "Chat with us on WhatsApp", "or": "or WhatsApp us", "call": "WhatsApp"},
    "ar": {"chat": "تواصل عبر واتساب", "choose": "تواصل معنا عبر واتساب", "or": "أو راسلنا على واتساب", "call": "واتساب"},
}


# ---------------------------------------------------------------- tour: analytics screens added (2026-12-09)
# Captured from the agent (commit c44daad) on demo data after a 365-day history refresh, demo machine stoppages,
# the sample quality files and "Check now". Order: predictions and analytics first.
EN["tour"]["lead"] = "These are the actual Masnaa AI screens, running on demo data: predictions, analytics and daily planning. Nothing here is a mock-up."
AR["tour"]["lead"] = "هذه شاشات مصنع AI الفعلية تعمل على بيانات تجريبية: التنبؤات والتحليلات والتخطيط اليومي. لا شيء هنا تصميم وهمي."
EN["tour"]["tabs"] = [
    ("command", "Forecast ahead", "The command center forecast panel: orders by late risk, items running short first, line load, machines by breakdown risk and quality risk ahead."),
    ("quality", "Quality drift", "A control chart catches Press 3 drifting on bore diameter and estimates it will go out of tolerance in about 4 readings."),
    ("maint", "Breakdown risk", "Machines ranked by breakdown risk, with the method and a back-test on past stoppages."),
    ("analysis", "Production analysis", "On-time finish and days late, this period against the previous one, with drivers and the trend."),
    ("journey", "Late-order risk", "Orders most likely to be late, with the chance in %, and each order's journey from purchasing to delivery."),
    ("stock", "Stock-out forecast", "Items that run short first: first short date, days of cover and the date to act by."),
    ("board", "Schedule", "Every order on a timeline. Moving a date becomes a request for approval."),
    ("decisions", "Decision support", "What to do first and why, with a what-if on the due date."),
    ("handover", "Shift handover", "One page for the next shift: orders needing action, shortages, notes."),
]
AR["tour"]["tabs"] = [
    ("command", "التوقعات القادمة", "لوحة التوقعات في مركز القيادة: الأوامر حسب خطر التأخير، والأصناف التي تنفد أولًا، وحمل الخطوط، والماكينات حسب خطر العطل، ومخاطر الجودة القادمة."),
    ("quality", "انحراف الجودة", "خريطة تحكم تكتشف انحراف قطر الثقب على المكبس ٣ وتقدّر خروجه عن الحدود بعد نحو ٤ قراءات."),
    ("maint", "خطر الأعطال", "الماكينات مرتبة حسب خطر العطل، مع طريقة الحساب واختبار على التوقفات السابقة."),
    ("analysis", "تحليل الإنتاج", "الالتزام بموعد الانتهاء وأيام التأخير، هذه الفترة مقابل السابقة، مع العوامل والاتجاه."),
    ("journey", "خطر تأخر الأوامر", "الأوامر الأكثر احتمالًا للتأخير مع النسبة، ومسار كل أمر من الشراء حتى التسليم."),
    ("stock", "توقع نفاد المخزون", "الأصناف التي تنفد أولًا: أول تاريخ نقص وأيام التغطية والتاريخ الذي يجب التصرف قبله."),
    ("board", "الجدول", "كل أمر على خط زمني، وتغيير الموعد يصبح طلبًا يحتاج موافقة."),
    ("decisions", "دعم القرار", "ماذا تفعل أولًا ولماذا، مع ماذا لو تغيّر موعد التسليم."),
    ("handover", "تسليم الوردية", "صفحة واحدة للوردية التالية: الأوامر التي تحتاج إجراء، النقص، الملاحظات."),
]
