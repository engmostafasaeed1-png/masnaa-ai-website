"""Legal pages (Privacy, Terms, Cookies, Accessibility), English and Arabic.

Plain-language drafts written for the owner (2026-12-07): operator Qurtuba Talks, Egypt, Egyptian Personal Data
Protection Law No. 151 of 2020. They describe only what the website really does (GitHub Pages hosting, no cookies,
no analytics, a light/dark setting kept in the visitor's browser, e-mails to info@qurtubatalks.com).
A lawyer must review them before the site is listed in search engines.
"""

UPDATED = {"en": "Last updated: 8 December 2026", "ar": "آخر تحديث: ٨ ديسمبر ٢٠٢٦"}
OPERATOR = {"en": "Qurtuba Talks, Arab Republic of Egypt", "ar": "قرطبة توكس، جمهورية مصر العربية"}
EMAIL = "info@qurtubatalks.com"

# Order of the pages in the footer: slug -> labels
PAGES = ["privacy", "terms", "cookies", "accessibility"]
LABELS = {
    "en": {"privacy": "Privacy Policy", "terms": "Terms of Use", "cookies": "Cookie notice", "accessibility": "Accessibility",
           "legal": "Legal", "operated": "Masnaa AI is operated by Qurtuba Talks, Egypt.", "contact": "Contact",
           "back": "Back to the home page", "draft": ""},
    "ar": {"privacy": "سياسة الخصوصية", "terms": "شروط الاستخدام", "cookies": "ملفات تعريف الارتباط", "accessibility": "إمكانية الوصول",
           "legal": "قانوني", "operated": "يُدار مصنع AI بواسطة قرطبة توكس، مصر.", "contact": "تواصل",
           "back": "العودة إلى الصفحة الرئيسية", "draft": ""},
}

E = EMAIL

PRIVACY = {
    "en": {
        "title": "Privacy Policy",
        "intro": "This policy explains what personal data the Masnaa AI website (masnaa-ai.com) handles, why, and your rights. "
                 "We wrote it in plain language and it describes only what this website really does.",
        "sections": [
            ("Who we are", [
                f"The website is operated by Qurtuba Talks in the Arab Republic of Egypt (\"we\"). We are the controller of the personal "
                f"data described here. Contact: {E}."]),
            ("What we collect", [
                "Visiting the website: we do not use cookies, analytics, advertising or tracking tools, and we do not build visitor profiles.",
                "Hosting: the website is hosted on GitHub Pages (GitHub, Inc.). To deliver the pages and protect the service, GitHub processes "
                "technical data such as your IP address, browser type and the pages requested, under GitHub's own privacy statement. "
                "We do not receive these records.",
                "Your browser: if you switch between light and dark mode, that choice is saved only in your own browser (local storage). "
                "It is never sent to us.",
                f"E-mails to us: when you write to {E} (for example to book a demo), we receive your e-mail address and whatever you "
                "choose to tell us, such as your name, company, role and phone number.",
                "WhatsApp: when you message our WhatsApp numbers (Egypt +20 106 042 0444, Saudi Arabia +966 56 879 7024), we receive your "
                "phone number, your WhatsApp name and what you write. WhatsApp is run by WhatsApp LLC (Meta) under its own terms and privacy policy."]),
            ("Why we use it, and on what basis", [
                "We use the content of your e-mails and WhatsApp messages only to answer you, to discuss working together and to keep a record of that conversation. "
                "We do this because you asked us to contact you, and with your consent, which you can withdraw at any time.",
                "We do not sell personal data, and we do not use it for advertising."]),
            ("Who receives it", [
                "Our e-mail provider, which stores the messages you send us, WhatsApp (Meta) for WhatsApp messages, and GitHub as the website host. They act on our behalf or "
                "under their own terms. We may disclose data if the law requires it.",
                "These providers may process data outside Egypt. Where that happens, we rely on the safeguards the law allows."]),
            ("How long we keep it", [
                "We keep these e-mails for as long as needed to answer you and follow up with you, and then delete them, "
                "unless the law requires us to keep them longer or a written agreement with your company says otherwise."]),
            ("Data in a project", [
                "If your company uses Masnaa AI, the handling of its ERP and business data is agreed in a separate written agreement. "
                "This policy covers the website and e-mails to us only."]),
            ("Your rights", [
                "Under the Egyptian Personal Data Protection Law (No. 151 of 2020) you may ask to know what data we hold about you, to "
                "receive a copy, to correct or complete it, to have it deleted, to restrict or object to its use, and to withdraw consent.",
                f"Write to {E}. We answer within the time the law sets. You may also complain to the Personal Data Protection Center in Egypt."]),
            ("Children", ["The website is meant for businesses and is not directed at children under 18."]),
            ("Security", ["The website is served over HTTPS only and holds no visitor accounts or forms. "
                          "No system is perfectly secure, but we take reasonable steps to protect the data we receive."]),
            ("Changes", ["We may update this policy. The date at the top shows the latest version."]),
        ],
    },
    "ar": {
        "title": "سياسة الخصوصية",
        "intro": "توضح هذه السياسة البيانات الشخصية التي يتعامل معها موقع مصنع AI (masnaa-ai.com)، ولماذا، وما حقوقك. "
                 "كتبناها بلغة بسيطة، وهي تصف فقط ما يفعله هذا الموقع فعلًا.",
        "sections": [
            ("من نحن", [f"يُدار الموقع بواسطة قرطبة توكس في جمهورية مصر العربية (\"نحن\")، ونحن المتحكم في البيانات الشخصية الموضحة هنا. "
                        f"للتواصل: {E}."]),
            ("ما الذي نجمعه", [
                "زيارة الموقع: لا نستخدم ملفات تعريف الارتباط أو أدوات التحليل أو الإعلانات أو التتبّع، ولا ننشئ ملفات تعريف للزوار.",
                "الاستضافة: الموقع مستضاف على GitHub Pages (شركة GitHub). لتقديم الصفحات وحماية الخدمة تعالج GitHub بيانات تقنية مثل "
                "عنوان IP ونوع المتصفح والصفحات المطلوبة، وفق بيان الخصوصية الخاص بها. نحن لا نستلم هذه السجلات.",
                "متصفحك: إذا غيّرت بين الوضع الفاتح والداكن يُحفظ اختيارك في متصفحك فقط (التخزين المحلي) ولا يُرسل إلينا أبدًا.",
                f"الرسائل إلينا: عندما تراسلنا على {E} (مثلًا لحجز عرض) نستلم بريدك الإلكتروني وما تختار إخبارنا به، "
                "مثل اسمك وشركتك ووظيفتك ورقم هاتفك.",
                "واتساب: عندما تراسل أرقام واتساب الخاصة بنا (مصر ‎+20 106 042 0444، السعودية ‎+966 56 879 7024) نستلم رقم هاتفك واسمك في واتساب "
                "وما تكتبه. تدير واتساب شركة WhatsApp LLC (ميتا) وفق شروطها وسياسة الخصوصية الخاصة بها."]),
            ("لماذا نستخدمها وعلى أي أساس", [
                "نستخدم محتوى رسائلك عبر البريد وواتساب فقط للرد عليك ومناقشة العمل معًا والاحتفاظ بسجل لهذه المحادثة. نفعل ذلك لأنك طلبت التواصل معك، "
                "وبموافقتك التي يمكنك سحبها في أي وقت.",
                "لا نبيع البيانات الشخصية ولا نستخدمها في الإعلانات."]),
            ("من يتلقى البيانات", [
                "مزوّد البريد الإلكتروني الذي يحفظ الرسائل التي ترسلها إلينا، وواتساب (ميتا) لرسائل واتساب، وGitHub بصفتها مستضيف الموقع. يعملان نيابةً عنا أو وفق "
                "شروطهما. وقد نفصح عن بيانات إذا ألزمنا القانون بذلك.",
                "قد يعالج هؤلاء المزوّدون البيانات خارج مصر، وفي هذه الحالة نعتمد على الضمانات التي يسمح بها القانون."]),
            ("مدة الاحتفاظ", ["نحتفظ بهذه الرسائل طالما كان ذلك لازمًا للرد عليك ومتابعتك ثم نحذفها، "
                              "ما لم يُلزمنا القانون بالاحتفاظ بها مدة أطول أو ينص اتفاق مكتوب مع شركتك على غير ذلك."]),
            ("البيانات أثناء العمل", ["إذا استخدمت شركتك مصنع AI، يُتفق على التعامل مع بيانات نظام ERP وبيانات العمل في اتفاق مكتوب منفصل. "
                                         "هذه السياسة تخص الموقع والرسائل إلينا فقط."]),
            ("حقوقك", [
                "وفق قانون حماية البيانات الشخصية المصري رقم ١٥١ لسنة ٢٠٢٠ يحق لك أن تعرف البيانات التي نحتفظ بها عنك، وأن تحصل على نسخة منها، "
                "وأن تصححها أو تكملها، وأن تطلب حذفها، وأن تقيّد استخدامها أو تعترض عليه، وأن تسحب موافقتك.",
                f"راسلنا على {E}، ونرد خلال المدة التي يحددها القانون. ويمكنك أيضًا تقديم شكوى إلى مركز حماية البيانات الشخصية في مصر."]),
            ("الأطفال", ["الموقع موجّه للشركات وليس موجّهًا للأطفال دون ١٨ عامًا."]),
            ("الأمان", ["يُقدَّم الموقع عبر HTTPS فقط، ولا يحتوي على حسابات للزوار أو نماذج. لا يوجد نظام آمن تمامًا، "
                        "لكننا نتخذ خطوات معقولة لحماية البيانات التي نستلمها."]),
            ("التغييرات", ["قد نحدّث هذه السياسة، والتاريخ في الأعلى يوضح أحدث نسخة."]),
        ],
    },
}

TERMS = {
    "en": {
        "title": "Terms of Use",
        "intro": "These terms apply when you use the Masnaa AI website (masnaa-ai.com). By using the website you accept them.",
        "sections": [
            ("Who runs the website", [f"The website is operated by Qurtuba Talks, Arab Republic of Egypt. Contact: {E}."]),
            ("Information only", [
                "The website gives general information about Masnaa AI. It is not an offer, a quotation or a contract. "
                "Terms, prices and service levels are agreed in writing with each company.",
                "Features and availability can change without notice."]),
            ("No advice and no guarantee", [
                "Nothing on the website is engineering, legal, financial or safety advice. Examples, screenshots and figures use demo data. "
                "The website is provided \"as is\": we try to keep it accurate but do not guarantee that it is complete, current or free of errors."]),
            ("Limitation of liability", [
                "To the extent the law allows, Qurtuba Talks is not liable for losses resulting from the use of, or reliance on, this website. "
                "Nothing in these terms limits liability that cannot be limited by law."]),
            ("Intellectual property", [
                "The Masnaa AI name and logo, the text and the product screenshots belong to Qurtuba Talks. You may share links to the "
                "website, but you may not copy, change or reuse its content for commercial purposes without our written permission.",
                "Photos come from Unsplash and Pexels under their licences; some images are AI-generated illustrations. "
                "SAP, Odoo, Oracle, Excel, Claude and OpenAI are trademarks of their owners and are named only to describe compatibility; "
                "Masnaa AI is not affiliated with or endorsed by them."]),
            ("Acceptable use", ["Do not try to disrupt, overload or gain unauthorised access to the website or its hosting, "
                                "and do not use it for anything unlawful."]),
            ("Links", ["Links to other websites are for convenience. We are not responsible for their content or their privacy practices."]),
            ("Governing law", ["These terms are governed by the laws of the Arab Republic of Egypt, and the competent Egyptian courts "
                               "have jurisdiction over any dispute about them."]),
            ("Changes", ["We may update these terms. The date at the top shows the latest version."]),
        ],
    },
    "ar": {
        "title": "شروط الاستخدام",
        "intro": "تنطبق هذه الشروط عند استخدامك موقع مصنع AI (masnaa-ai.com). باستخدامك الموقع فإنك توافق عليها.",
        "sections": [
            ("من يدير الموقع", [f"يُدار الموقع بواسطة قرطبة توكس، جمهورية مصر العربية. للتواصل: {E}."]),
            ("معلومات فقط", [
                "يقدّم الموقع معلومات عامة عن مصنع AI. ليس عرضًا ولا عرض سعر ولا عقدًا. "
                "الشروط والأسعار ومستويات الخدمة يُتفق عليها كتابةً مع كل شركة.",
                "قد تتغير المزايا ومواعيد الإتاحة دون إشعار."]),
            ("لا استشارة ولا ضمان", [
                "لا شيء في الموقع استشارة هندسية أو قانونية أو مالية أو استشارة سلامة. الأمثلة وصور الشاشات والأرقام تستخدم بيانات تجريبية. "
                "يُقدَّم الموقع \"كما هو\": نحرص على دقته لكننا لا نضمن اكتماله أو حداثته أو خلوه من الأخطاء."]),
            ("حدود المسؤولية", ["في الحدود التي يسمح بها القانون، لا تتحمل قرطبة توكس مسؤولية الخسائر الناتجة عن استخدام هذا الموقع أو الاعتماد عليه. "
                                "ولا يحدّ أي شيء في هذه الشروط من مسؤولية لا يجوز تحديدها قانونًا."]),
            ("الملكية الفكرية", [
                "اسم مصنع AI وشعاره والنصوص وصور شاشات المنتج مملوكة لقرطبة توكس. يمكنك مشاركة روابط الموقع، لكن لا يجوز نسخ محتواه أو تعديله "
                "أو إعادة استخدامه لأغراض تجارية دون إذن مكتوب منا.",
                "الصور الفوتوغرافية من Unsplash وPexels وفق تراخيصهما، وبعض الصور توضيحية مولّدة بالذكاء الاصطناعي. "
                "SAP وOdoo وOracle وExcel وClaude وOpenAI علامات تجارية لأصحابها وتُذكر فقط لبيان التوافق، ومصنع AI غير تابع لهم ولا معتمد منهم."]),
            ("الاستخدام المقبول", ["لا تحاول تعطيل الموقع أو استضافته أو إثقالهما أو الوصول إليهما دون إذن، ولا تستخدم الموقع لأي غرض غير قانوني."]),
            ("الروابط", ["الروابط إلى مواقع أخرى للتيسير فقط، ولسنا مسؤولين عن محتواها أو ممارسات الخصوصية فيها."]),
            ("القانون الواجب التطبيق", ["تخضع هذه الشروط لقوانين جمهورية مصر العربية، وتختص المحاكم المصرية المختصة بأي نزاع بشأنها."]),
            ("التغييرات", ["قد نحدّث هذه الشروط، والتاريخ في الأعلى يوضح أحدث نسخة."]),
        ],
    },
}

COOKIES = {
    "en": {
        "title": "Cookie notice",
        "intro": "Short version: this website uses no cookies.",
        "sections": [
            ("No cookies, no tracking", ["The website does not set cookies and uses no analytics, advertising or social-media tracking. "
                                         "Fonts and images are served from the website itself, not from outside services."]),
            ("One setting in your browser", ["If you switch between light and dark mode, the choice is stored in your browser's local storage "
                                             "under the name \"masnaa-theme\". It stays on your device, is never sent to us, and you can remove it "
                                             "at any time by clearing your browser's site data."]),
            ("Hosting", ["GitHub Pages, our host, does not set cookies on this website. It processes technical request data as described "
                         "in our Privacy Policy."]),
            ("If this changes", ["If we ever add cookies or analytics, we will update this notice first and ask for your consent where the law requires it."]),
        ],
    },
    "ar": {
        "title": "ملفات تعريف الارتباط",
        "intro": "باختصار: هذا الموقع لا يستخدم ملفات تعريف الارتباط.",
        "sections": [
            ("لا ملفات تعريف ارتباط ولا تتبّع", ["لا يضع الموقع ملفات تعريف ارتباط، ولا يستخدم أدوات تحليل أو إعلانات أو تتبّع لوسائل التواصل. "
                                                  "الخطوط والصور تُقدَّم من الموقع نفسه وليس من خدمات خارجية."]),
            ("إعداد واحد في متصفحك", ["إذا غيّرت بين الوضع الفاتح والداكن يُحفظ اختيارك في التخزين المحلي لمتصفحك باسم \"masnaa-theme\". "
                                       "يبقى على جهازك ولا يُرسل إلينا أبدًا، ويمكنك حذفه في أي وقت بمسح بيانات الموقع من متصفحك."]),
            ("الاستضافة", ["لا تضع GitHub Pages، مستضيف الموقع، ملفات تعريف ارتباط على هذا الموقع، وتعالج بيانات الطلبات التقنية كما توضح سياسة الخصوصية."]),
            ("إذا تغيّر ذلك", ["إذا أضفنا يومًا ملفات تعريف ارتباط أو أدوات تحليل، سنحدّث هذا الإشعار أولًا ونطلب موافقتك حيث يشترط القانون ذلك."]),
        ],
    },
}

ACCESSIBILITY = {
    "en": {
        "title": "Accessibility statement",
        "intro": "We want everyone, including people with disabilities, to be able to use this website in English and Arabic.",
        "sections": [
            ("What we have done", [
                "We aim to follow the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA. We have not had the website audited, "
                "so we do not claim full conformance.",
                "The pages work with a keyboard and show a visible focus outline; images have text descriptions; headings follow a clear "
                "order; colours were chosen for contrast in light and dark mode; Arabic pages read right to left; and the layout works on "
                "phones and with zoom. If your device asks for reduced motion, animations stop."]),
            ("Known limits", [
                "The product tour shows screenshots of the software. They have short descriptions, but the small text inside them is not "
                "read aloud. The production-line scroll indicator appears only on wide screens; the normal scrollbar and keyboard work everywhere."]),
            ("Tell us about a problem", [f"If something is hard to use, write to {E} and tell us the page and what happened. "
                                         "We will try to fix it or give you the information another way."]),
        ],
    },
    "ar": {
        "title": "إمكانية الوصول",
        "intro": "نريد أن يتمكن الجميع، ومنهم الأشخاص ذوو الإعاقة، من استخدام هذا الموقع بالعربية والإنجليزية.",
        "sections": [
            ("ما الذي فعلناه", [
                "نسعى لاتباع إرشادات إتاحة محتوى الويب (WCAG) 2.1 بالمستوى AA. لم يخضع الموقع لتدقيق رسمي، لذلك لا ندّعي التوافق الكامل.",
                "تعمل الصفحات بلوحة المفاتيح مع إطار تركيز ظاهر، وللصور أوصاف نصية، والعناوين مرتبة بوضوح، واخترنا الألوان لتباين جيد في "
                "الوضعين الفاتح والداكن، والصفحات العربية من اليمين لليسار، والتصميم يعمل على الهاتف ومع التكبير. وإذا طلب جهازك تقليل الحركة تتوقف الرسوم المتحركة."]),
            ("حدود معروفة", ["تعرض جولة المنتج صورًا لشاشات البرنامج مع أوصاف قصيرة، لكن النص الصغير داخلها لا يُقرأ صوتيًا. "
                              "ومؤشر خط الإنتاج للتمرير يظهر فقط على الشاشات العريضة، بينما يعمل شريط التمرير العادي ولوحة المفاتيح في كل مكان."]),
            ("أخبرنا بأي مشكلة", [f"إذا كان شيء صعب الاستخدام، راسلنا على {E} واذكر الصفحة وما حدث، وسنحاول إصلاحه أو تقديم المعلومة بطريقة أخرى."]),
        ],
    },
}

DOCS = {"privacy": PRIVACY, "terms": TERMS, "cookies": COOKIES, "accessibility": ACCESSIBILITY}


# ---------------------------------------------------------------- footer pages added 2026-12-08: image credits + HTML sitemap
# A paragraph may be a dict {"links": [(text, href), ...]}: it is rendered as a list of links.
_PHOTOS = [
    ("Factory interior", "Shavr IK", "Unsplash", "https://unsplash.com/photos/a-factory-filled-with-lots-of-machines-and-machinery-Mv_e78hOVkE"),
    ("Engineer with a tablet", "Sergey Sergeev", "Pexels", "https://www.pexels.com/photo/engineer-in-industrial-factory-using-tablet-32845694/"),
    ("Metal part on a lathe", "Sven Daniel", "Unsplash", "https://unsplash.com/photos/metal-rod-machining-on-lathe-eaanLTG7TCU"),
    ("Technicians repairing a motor", "Tania Melnyczuk", "Unsplash", "https://unsplash.com/photos/two-person-fixing-ac-motor-RVR4WGEJh4A"),
    ("Warehouse with pallets", "Tiger Lily", "Pexels", "https://www.pexels.com/photo/wares-in-foils-on-pallets-in-warehouse-4487363/"),
    ("Container yard", "CHUTTERSNAP", "Unsplash", "https://unsplash.com/photos/aerial-view-of-shipping-container-yard-9cCeS9Sg6nU"),
    ("Digital caliper", "Hans Westbeek", "Unsplash", "https://unsplash.com/photos/hands-using-a-digital-caliper-to-measure-metal-part-_luiFaaZU6k"),
    ("Workers at machines", "Cemrecan Yurtman", "Pexels", "https://www.pexels.com/photo/industrial-workers-operating-machinery-in-factory-29224559/"),
]
CREDITS = {
    "en": {
        "title": "Image credits",
        "intro": "The pictures and fonts on this website and where they come from.",
        "sections": [
            ("Photos", ["Free photos from Unsplash (Unsplash License) and Pexels (Pexels License). Thank you to the photographers.",
                        {"links": [(f"{t} — {who}, {site}", url) for t, who, site, url in _PHOTOS]}]),
            ("AI-generated illustrations", ["The large factory image at the top, the control-room scene, the operator with a tablet and the "
                                            "data-flow picture are illustrations made with an AI image tool. The people in them are not real "
                                            "and are not our customers or staff."]),
            ("Product screenshots", ["The screens in the product tour are the real Masnaa AI software running on built-in demo data. "
                                     "Order numbers, items and figures are not real."]),
            ("Fonts", ["IBM Plex Sans Arabic and Readex Pro, both under the SIL Open Font License, served from this website."]),
            ("Logo and icons", ["The Masnaa AI logo belongs to Qurtuba Talks. The small icons were drawn for this website."]),
        ],
    },
    "ar": {
        "title": "حقوق الصور",
        "intro": "الصور والخطوط المستخدمة في هذا الموقع ومصدرها.",
        "sections": [
            ("الصور الفوتوغرافية", ["صور مجانية من Unsplash (رخصة Unsplash) وPexels (رخصة Pexels). شكرًا للمصورين.",
                                    {"links": [(f"{t} — {who}، {site}", url) for t, who, site, url in _PHOTOS]}]),
            ("صور توضيحية مولّدة بالذكاء الاصطناعي", ["صورة المصنع الكبيرة في الأعلى ومشهد غرفة التحكم والمشغل مع الجهاز اللوحي وصورة تدفق البيانات "
                                                     "صور توضيحية مولّدة بأداة ذكاء اصطناعي. الأشخاص فيها ليسوا حقيقيين وليسوا من عملائنا أو موظفينا."]),
            ("صور شاشات المنتج", ["الشاشات في جولة المنتج هي برنامج مصنع AI الحقيقي يعمل على بيانات تجريبية مدمجة. أرقام الأوامر والأصناف والأرقام ليست حقيقية."]),
            ("الخطوط", ["IBM Plex Sans Arabic وReadex Pro، وكلاهما برخصة SIL Open Font License، ويُقدَّمان من هذا الموقع."]),
            ("الشعار والأيقونات", ["شعار مصنع AI مملوك لقرطبة توكس، والأيقونات الصغيرة رُسمت لهذا الموقع."]),
        ],
    },
}

def _site_links(lang: str) -> dict:
    r = "/ar/" if lang == "ar" else "/"
    if lang == "ar":
        main = [("الصفحة الرئيسية", r), ("كيف يعمل", r + "#how"), ("التنبؤات", r + "#predictions"), ("جولة في المنتج", r + "#tour"),
                ("المزايا", r + "#features"), ("القيمة المضافة", r + "#value"), ("الربط", r + "#integrations"), ("الأمان", r + "#security"),
                ("ابدأ الآن", r + "#pilot"), ("أسئلة شائعة", r + "#faq"), ("ملاحظات مهمة", r + "#notes")]
        info = [(LABELS["ar"][s], f"{r}{s}/") for s in ("privacy", "terms", "cookies", "accessibility", "credits")]
        return {"title": "خريطة الموقع", "intro": "كل صفحات موقع مصنع AI في مكان واحد.",
                "sections": [("الصفحة الرئيسية", [{"links": main}]), ("معلومات وقانوني", [{"links": info}]),
                             ("English", [{"links": [("Masnaa AI in English", "/")]}])]}
    main = [("Home", r), ("How it works", r + "#how"), ("Predictions", r + "#predictions"), ("Product tour", r + "#tour"),
            ("Features", r + "#features"), ("Added value", r + "#value"), ("Integrations", r + "#integrations"), ("Security", r + "#security"),
            ("Get started", r + "#pilot"), ("FAQ", r + "#faq"), ("Important notes", r + "#notes")]
    info = [(LABELS["en"][s], f"{r}{s}/") for s in ("privacy", "terms", "cookies", "accessibility", "credits")]
    return {"title": "Sitemap", "intro": "Every page of the Masnaa AI website in one place.",
            "sections": [("Home page", [{"links": main}]), ("Information and legal", [{"links": info}]),
                         ("العربية", [{"links": [("مصنع AI بالعربية", "/ar/")]}])]}

LABELS["en"].update({"credits": "Image credits", "sitemap": "Sitemap", "info": "Information", "product": "Product", "company": "Company",
                     "top": "Back to top", "demo": "Book a demo", "location": "Egypt", "follow": "Language",
                     "nf_title": "Page not found", "nf_text": "The page you asked for does not exist or has moved.", "nf_home": "Go to the home page"})
LABELS["ar"].update({"credits": "حقوق الصور", "sitemap": "خريطة الموقع", "info": "معلومات", "product": "المنتج", "company": "الشركة",
                     "top": "العودة للأعلى", "demo": "احجز عرضًا", "location": "مصر", "follow": "اللغة",
                     "nf_title": "الصفحة غير موجودة", "nf_text": "الصفحة التي طلبتها غير موجودة أو تم نقلها.", "nf_home": "اذهب إلى الصفحة الرئيسية"})
DOCS["credits"] = CREDITS
DOCS["sitemap"] = {"en": _site_links("en"), "ar": _site_links("ar")}
LEGAL_PAGES = ["privacy", "terms", "cookies", "accessibility"]   # the Legal column
INFO_PAGES = ["credits", "sitemap"]                                # the Company column
PAGES = LEGAL_PAGES + INFO_PAGES                                   # every page built from DOCS
