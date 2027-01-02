#!/usr/bin/env python3
"""يبني صفحات الموقع العربية من المحتوى أدناه.
التشغيل: python3 build.py
المحتوى مأخوذ من سيرة الدكتور إبراهيم المحدثة (نوفمبر 2026) ومصادر مسجلة في sources.txt خارج المستودع."""
import os
import pubs
import re, datetime
import html as _h
YEAR = datetime.date.today().year

ROOT = os.path.dirname(os.path.abspath(__file__))

NAV = [
    ("bio", "نبذة"),
    ("blog", "المدونة"),
    ("translations", "ترجمات"),
    ("research", "كتب وأبحاث"),
    ("talks", "صوت وصورة"),
    ("articles", "مقالات وحوارات"),
    # ("projects", "المشاريع"),  مخفية مؤقتًا حتى يراجعها
    ("contact", "التواصل"),
]
MARKS = ["أ", "ب", "ج", "د", "هـ", "و", "ز"]
WHAT = {
    "bio": "الدراسة والمناصب والجوائز",
    "translations": "الكتب المترجمة، وترجمات في منصتي معنى وحكمة، وترجمة قيد الإعداد",
    "research": "الكتب والمقالات المحكمة وفصول الكتب",
    "talks": "المؤتمرات والمحاضرات واللقاءات المصورة",
    "articles": "مقالات وحوارات صحفية",
    "blog": "مقالاته العامة التي ينشرها هنا",
    "projects": "كرسي الأدب السعودي، شبكة «ألسن»، والعمل التحريري",
    "contact": "البريد والحسابات",
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">')


ICON_PATHS = {
    "x": '<path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/>',
    "linkedin": '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "scholar": '<path d="M5.242 13.769 0 9.5 12 0l12 9.5-5.242 4.269C17.548 11.249 14.978 9.5 12 9.5c-2.977 0-5.548 1.748-6.758 4.269zM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14z"/>',
    "orcid": '<path d="M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 4.022-2.484 4.022-3.722 0-2.016-1.284-3.722-4.097-3.722h-2.222z"/>',
    "substack": '<path d="M22.539 8.242H1.46V5.406h21.08v2.836zM1.46 10.812V24L12 18.11 22.54 24V10.812H1.46zM22.54 0H1.46v2.836h21.08V0z"/>',
    "researchgate": '<path d="M3 0h18a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H3a3 3 0 0 1-3-3V3a3 3 0 0 1 3-3z"/><text x="12" y="16.2" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="11" letter-spacing="-.4" fill="var(--ico-bg, #fff)">RG</text>',
    "wos": '<path d="M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24z"/><text x="12" y="15.6" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="8.2" letter-spacing="-.3" fill="var(--ico-bg, #fff)">WoS</text>',
    "mail": '<path d="M2 4h20a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm0 2.3V18h20V6.3l-10 7.2zM3.6 6 12 12.05 20.4 6z"/>',
}

def icon(name):
    return f'<svg class="ico" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="currentColor">{ICON_PATHS[name]}</svg>'

SOCIAL = [
    ("x", "https://x.com/ibalfraih", "X"),
    ("linkedin", "https://www.linkedin.com/in/ibalfraih", "LinkedIn"),
    ("scholar", "https://scholar.google.com/citations?user=lIjFvCMAAAAJ", "Google Scholar"),
    ("orcid", "https://orcid.org/0000-0002-1049-971X", "ORCID"),
    ("researchgate", "https://www.researchgate.net/profile/Ibrahim-Alfraih-3", "ResearchGate"),
    ("wos", "https://www.webofscience.com/wos/author/record/AFQ-8548-2022", "Web of Science"),
    ("substack", "https://alcsn.substack.com", "Substack"),
    ("mail", "mailto:ialfraih@ksu.edu.sa", "Email"),
]


def social_list():
    return "\n".join(f'      <li><a href="{u}" aria-label="{t}" title="{t}">{icon(k)}</a></li>' for k, u, t in SOCIAL)


def footer(base):
    return f"""  <footer class="colophon">
    <img class="sig" src="{base}assets/img/signature-light.png?v=2" alt="إبراهيم الفريح" width="246" height="59">
    <form class="foot-subscribe" action="https://ialfraih.substack.com/api/v1/free?nojs=true" method="post" target="_blank">
      <label for="foot-email">اشترك في النشرة البريدية</label>
      <div><input id="foot-email" type="email" name="email" required placeholder="اكتب بريدك" autocomplete="email" dir="ltr"><button type="submit">اشترك</button></div>
    </form>
    <span class="rights">جميع الحقوق محفوظة © {YEAR} إبراهيم الفريح</span>
    <ul class="social">
{social_list()}
    </ul>
    <a class="made-by" href="https://wajh.net" aria-label="تصميم وتطوير: وجه">
      <span>تصميم وتطوير</span>
      <img src="{base}assets/img/wajh-light.svg" alt="وجه" width="46" height="43">
    </a>
  </footer>"""


def shell(base, title, head_right, head_left, main, main_class="", before="", body_class=""):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="الموقع الشخصي للدكتور إبراهيم الفريح، أستاذ الدراسات الأدبية والثقافية المشارك وعميد كلية العلوم الإنسانية والاجتماعية بجامعة الملك سعود.">
{FONTS}
<link rel="icon" type="image/png" sizes="32x32" href="{base}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{base}assets/img/favicon-16.png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{base}assets/fonts.css">
<link rel="stylesheet" href="{base}assets/style.css?v=1221ns">
<script src="{base}assets/site.js?v=1221ns" defer></script>
<script defer src="https://cloud.umami.is/script.js" data-website-id="a4fe59d3-a80c-4d97-a36a-3ac11690a0ce"></script>
</head>
<body{(' class="' + body_class + '"') if body_class else ""}>
{before}<div class="sheet">

  <header class="running-head">
    {head_right}
    {head_left}
  </header>

  <main{' class="' + main_class + '"' if main_class else ''}>
{main}
  </main>

{footer(base)}

</div>
<dialog class="lightbox" aria-label="صورة مكبرة"><button type="button" aria-label="إغلاق">إغلاق</button><figure><img alt=""><figcaption></figcaption></figure></dialog>
</body>
</html>
"""


def page(slug, title, kashida, lead, body):
    cur = ' aria-current="page"'
    nav = "\n".join(f'      <li><a href="../{s}/"{cur if s == slug else ""}>{n}</a></li>' for s, n in NAV)
    main = f"""    <div class="page-head">
      <h1 aria-label="{title}">{kashida}</h1>
{f"""
      <p class="lead">{lead}</p>""" if lead else ""}
    </div>
{body}"""
    return shell("../", f"{title} | إبراهيم الفريح", '<a class="logo" href="../" aria-label="إبراهيم الفريح، الصفحة الرئيسة"><img src="../assets/img/signature.png?v=2" alt="إبراهيم الفريح" width="267" height="64"></a>',
                 f'<ul class="sections">\n{nav}\n      <li><a class="lang" href="../en/{slug}/" lang="en" dir="ltr">English</a></li>\n    </ul>', main, "inner")


def sijill(rows, cls=""):
    items = "\n".join(
        '      <div' + (f' data-kind="{r[2]}"' if len(r) > 2 else '') + f'><dt>{r[0]}</dt><dd>{r[1]}</dd></div>'
        for r in rows)
    return f'    <dl class="sijill {cls}">\n{items}\n    </dl>'


def thabat(rows, ltr=False):
    out = []
    for title, data, note, href in rows:
        t = f'<a href="{href}">{title}</a>' if href else title
        n = f'\n        <span class="note">{note}</span>' if note else ""
        out.append(f'      <li>\n        <span class="title">{t}</span>\n        <span class="data">{data}</span>{n}\n      </li>')
    attr = ' dir="ltr" lang="en"' if ltr else ""
    return f'    <ul class="thabat"{attr}>\n' + "\n".join(out) + "\n    </ul>"


def h2(text, kashida=None):
    return f'    <h2 aria-label="{text}">{kashida or text}</h2>'


def prose(text):
    return f'    <p class="prose">{text}</p>'


def figure(base, name, caption, cls=""):
    return (f'<figure class="shot {cls}"><button type="button" class="zoom" data-full="{base}assets/img/{name}.jpg" data-caption="{caption}">'
            f'<img src="{base}assets/img/{name}.jpg" alt="{caption}" loading="lazy"></button><figcaption>{caption}</figcaption></figure>')


def book(base, img, title, data, note=None, url=None):
    n = f'<span class="note">{note}</span>' if note else ""
    t = f'<a href="{url}">{title}</a>' if url else title
    return (f'      <li class="book"><div class="cover"><img src="{base}assets/img/{img}.jpg" alt="غلاف كتاب {title}" loading="lazy"></div>'
            f'<div><span class="title">{t}</span><span class="data">{data}</span>{n}</div></li>')


def video(vid, title, source):
    return (f'      <li><button type="button" class="video" data-id="{vid}" aria-label="تشغيل: {title}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></button>'
            f'<span class="title">{title}</span><span class="data">{source}</span></li>')


PHOTOS = [
    ("award-hamad", "مع جائزة الشيخ حمد للترجمة والتفاهم الدولي، ديسمبر 2023"),
    ("gruendler", "مع بياتريس غروندلر مؤلفة «نشأة الكتاب العربي»، جامعة الملك سعود، أكتوبر 2022"),
    ("kapsarc", "تكريم الفائزين بجائزة كابسارك للغة العربية، مسار الترجمة، ديسمبر 2025"),
    ("brussels", "ورقته في مؤتمر ESPRit عن الدوريات والعالم، بروكسل، سبتمبر 2026"),
    ("acla", "في مؤتمر الجمعية الأمريكية للأدب المقارن ACLA 2026، مونتريال، فبراير 2026"),
    ("literary-partner", "محكّمًا في النسخة الخامسة من مبادرة «الشريك الأدبي»، مع د. عبداللطيف الواصل الرئيس التنفيذي لهيئة الأدب والنشر والترجمة، وأ. خالد البكر الرئيس التنفيذي لمركز برنامج جودة الحياة، وأ. خالد الصامطي مدير عام قطاع الأدب في الهيئة، يوليو 2026"),
    ("philosophy", "مع د. حمّو النقاري ود. عبدالرزاق بلعقروز، مؤتمر الرياض الدولي للفلسفة، ديسمبر 2025"),
    ("camels", "مؤتمر الإبل في الثقافة العربية، جامعة الملك سعود، يناير 2025"),
    ("kitab-munataf", "مع د. سعد البازعي ود. رضوان السيد بعد تسجيل حلقة من برنامج «كتاب ومنعطف»، أبريل 2025"),
    ("bookfair", "معرض الرياض الدولي للكتاب، أكتوبر 2025"),
]

VIDEOS = [
    ("dvjgk2ptvWs", "الترجمة بوصفها حياةً أخرى للنص: قراءة في تحوّلات المعنى عبر اللغات", "محاضرة في مركز الترجمة والتعريب والاهتمام باللغة العربية، الأمانة العامة لمجلس التعاون، فبراير 2026"),
    ("kL3QoMiqeTo", "ما الذي جذب الألمان إلى الثقافة العربية؟", "برنامج «كتاب ومنعطف» مع د. سعد البازعي، بمشاركة أ.د. رضوان السيد، القناة الثقافية، أبريل 2025"),
    ("X9KpVIHDa70", "نشأة الكتاب العربي", "محاضرة في مقهى أدب، الشريك الأدبي، نوفمبر 2024"),
    ("6jZ_wSifmQ0", "حين تحول العرب من أمة شفاهية إلى أمة كتابية", "رسالة الجامعة، يناير 2024"),
    ("XKYafk1bin8", "لقاء بمناسبة الدورة 2023 لجائزة الشيخ حمد للترجمة", "قناة الجائزة، يناير 2024"),
    ("FmExwL3nRwE", "عن جمعية الأدب المقارن والإدارة الثقافية والترجمة وشجونها", "بودكاست قارب، مايو 2023"),
]

# (التاريخ، النص، النوع)  الأنواع: paper ورقة علمية، lecture محاضرة، panel جلسة حوارية، chair إدارة ندوة، media لقاء إعلامي
EN = lambda s: f'<span dir="ltr" lang="en">{s}</span>'
TALKS = [
    ("سبتمبر 2026", EN("World-Making Elsewhere: Translation and the Epistemic Invisibility of Arabic Periodicals") + "، مؤتمر ESPRit 2026، المكتبة الملكية البلجيكية، بروكسل", "paper"),
    ("سبتمبر 2026", "في ذكرى أحمد أبو دهمان: رواية «الحزام»، قراءات متعددة في الذاكرة والسرد والهوية. كرسي الأدب السعودي", "chair"),
    ("يونيو 2026", EN("Sport Orientalism as Imperial Mediation: Discursive Patterns in Western Coverage of Gulf Mega-Events") + "، مؤتمر BRISMES السنوي، جامعة SOAS، لندن", "paper"),
    ("أبريل 2026", "الذكاء الاصطناعي وعلاقته بالكتابة القصصية. وحدة أبحاث السرديات، جامعة الملك سعود", "chair"),
    ("فبراير 2026", EN("Performing Gender and Memory: Voice and Cultural Negotiation in Contemporary Saudi Women’s Fiction") + "، الاجتماع السنوي لجمعية الأدب المقارن الأمريكية ACLA، مونتريال", "paper"),
    ("فبراير 2026", "الترجمة بوصفها حياةً أخرى للنص: قراءة في تحوّلات المعنى عبر اللغات. مركز الترجمة والتعريب والاهتمام باللغة العربية، مجلس التعاون الخليجي", "lecture"),
    ("ديسمبر 2025", "الدرعية: واحة اللغة والثقافات. ملتقى الدرعية الدولي", "panel"),
    ("ديسمبر 2025", EN("Cinematic Reflections: Exploring Cultural Identity in Contemporary Saudi Cinema") + "، مؤتمر المستشرقين الألمان DOT، جامعة إرلانغن نورنبرغ", "paper"),
    ("ديسمبر 2025", "ماهية التفلسف وطبيعته، مع د. حمّو النقاري ود. عبدالرزاق بلعقروز. مؤتمر الرياض الدولي للفلسفة", "chair"),
    ("نوفمبر 2025", "فنون التراجم الأدبية: أحاسيس اللغة ولغة الأحاسيس. ملتقى الترجمة الدولي", "panel"),
    ("نوفمبر 2025", "عصيّ على الترجمة: دراسة مقارنة لمناهج الترجمات الإنجليزية لمقامات الحريري. ملتقى الترجمة الدولي", "lecture"),
    ("أكتوبر 2025", "اللغة والتراث الحرفي: قراءة في المعجم والأنطولوجيا، مع أ.د. نوال الحلوة. معرض الرياض الدولي للكتاب", "chair"),
    ("أكتوبر 2025", "صالون الأدب السعودي الصيني: بصمات العصر وأصداء الأدب. جامعة الملك سعود", "panel"),
    ("سبتمبر 2025", "كيف تساهم معارض الكتاب الدولية في تعزيز السياحة الثقافية؟ هيئة الأدب والنشر والترجمة", "panel"),
    ("مايو 2025", "كتابة الظل: الأبعاد النظرية والمفاهيمية والتطبيقية. جامعة الأميرة نورة", "lecture"),
    ("أبريل 2025", "ما الذي جذب الألمان إلى الثقافة العربية؟ وهل كان استشراقهم مختلفًا؟ برنامج «كتاب ومنعطف» مع د. سعد البازعي، بمشاركة أ.د. رضوان السيد. القناة الثقافية", "media"),
    ("فبراير 2025", "قراءة في رواية «أنا ذئب كان». مختبر السرديات، الإسكندرية", "lecture"),
    ("فبراير 2025", "واقع النقد الأكاديمي وعلاقته بالنقد الإعلامي. القناة الثقافية", "media"),
    ("يناير 2025", "مؤتمر الإبل في الثقافة العربية. قناة الإخبارية وإذاعة العربية FM", "media"),
    ("2025", "الرواية السعودية وحوارات الذات والآخر. معرض أبوظبي الدولي للكتاب", "paper"),
    ("نوفمبر 2024", "نشأة الكتاب العربي. الشريك الأدبي، مقهى أدب", "lecture"),
    ("نوفمبر 2024", "كتابة الظل: الفرص والتحديات. نادي بصيرة الثقافي", "lecture"),
    ("يونيو 2024", "برنامج «اللغة جسر التثاقف»، مع د. امتنان الصمادي، عن الترجمة. إذاعة مجمع اللغة العربية الأردني", "media"),
    ("مايو 2024", "برنامج «تجوال»، عن مرور 66 عامًا على تأسيس كلية العلوم الإنسانية والاجتماعية. إذاعة جدة", "media"),
    ("2024", "أثر مختبرات النقد على الحراك النقدي في العالم العربي. معرض الرياض الدولي للكتاب", "panel"),
    ("2024", "التحديات اللغوية في السينما العربية. مجمع الملك سلمان العالمي للغة العربية", "paper"),
    ("يناير 2024", "صورة الرجل في كتب مكارم الأخلاق. كرسي غازي القصيبي للدراسات التنموية والثقافية", "chair"),
    ("يناير 2024", "لقاء بمناسبة جائزة الشيخ حمد للترجمة، ولقاء «رسالة الجامعة» عن جائزة الترجمة", "media"),
    ("يناير 2024", "مجالس اللغة العربية. إذاعة القرآن الكريم", "media"),
    ("ديسمبر 2023", "أزمة الإنسانيات. مركز حمد الجاسر", "chair"),
    ("ديسمبر 2023", "محاضرة في اليوم العالمي للغة العربية. نادي الرياض السعودي", "lecture"),
    ("2023", "حكايا نجيب محفوظ. معرض جدة الدولي للكتاب", "paper"),
    ("مايو 2023", "جمعية الأدب المقارن والإدارة الثقافية والترجمة وشجونها. بودكاست قارب", "media"),
    ("مارس 2023", "بودكاست «بهو الجامعة»، في جزأين: التقنية في التعليم والتخصص، ثم الترجمة", "media"),
    ("أكتوبر 2022", "لقاء مفتوح مع البروفيسورة بياتريس غروندلر، رئيسة قسم الدراسات العربية في جامعة برلين الحرة. قسم اللغة العربية", "chair"),
    ("ديسمبر 2016", EN("Gendered Voices: The Politics of the Body in the Contemporary Saudi Women’s Novel") + "، جامعة فرايبورغ، ألمانيا", "paper"),
    ("أكتوبر 2016", EN("The Body, Veiling and the Politics of Location in Umayma al-Khamīs’ al-Wārifa") + "، جامعة غدانسك، بولندا", "paper"),
]
KINDS = [("all", "الكل"), ("paper", "أوراق علمية"), ("lecture", "محاضرات"), ("panel", "جلسات حوارية"), ("chair", "إدارة ندوات"), ("media", "لقاءات إعلامية")]

# المقالات والحوارات: (العنوان، البيانات، ملاحظة، الرابط، تاريخ النشر للترتيب)
ARTICLES = [
            ("حين تُتيح الجامعة العالم لطلابها", "صحيفة مكة، 31 ديسمبر 2026", None, "https://www.makkahnews.sa/5534884.html", '2026-12-31'),
            ('<span dir="ltr" lang="en">After Eighteen Novels: The Long Silence of Rabee Jaber</span>', "ArabLit، ديسمبر 2026، بالإنجليزية", None,
             "https://arablit.org/2026/12/16/after-eighteen-novels-the-long-silence-of-rabee-jaber/", '2026-12-16'),
            ("أن تعود المدينة إلى الإنسان: جائزة الأمير عبدالعزيز بن عياف مدخلًا إلى سؤال الأنسنة والعلوم الإنسانية (2-2)", "صحيفة الجزيرة، 11 ديسمبر 2026", None, "https://www.al-jazirah.com/2026/20261211/ph1.htm", '2026-12-11'),
            ("أن تعود المدينة إلى الإنسان: جائزة الأمير عبدالعزيز بن عياف مدخلًا إلى سؤال الأنسنة والعلوم الإنسانية (1-2)", "صحيفة الجزيرة، 10 ديسمبر 2026", None, "https://www.al-jazirah.com/2026/20261210/ph1.htm", '2026-12-10'),
            ("العالم القادم عبر (نوافذ): في سياسات الترجمة وجغرافيا العبور", "الجزيرة الثقافية، 20 سبتمبر 2026", None, "https://www.al-jazirah.com/2026/20260920/cu1.htm", '2026-09-20'),
            ("الدراسات الثقافية: تشكّل الحقل وحدود التلقي", "المجلة العربية، أغسطس 2025", None, "https://arabicmagazine.net/Arabic/articleDetails.aspx?Id=10813", '2025-08-00'),
            ("الترجمة وتحليق العنقاء: رحلة النصوص من رماد اللغة إلى تجدد الروح", "مجلة ساتا، العدد الثالث، أبريل 2025 (الرابط يفتح العدد كاملًا)", None,
             "https://www.flipsnack.com/F6B5CECC5A8/%E2%80%93z9ehgdrqwd/full-view.html", '2025-04-00'),
            ("مقدمة كتاب «الإبل في الثقافة العربية»", "مجمع الملك سلمان العالمي للغة العربية", None, None, None),
]

X_ESSAYS = [
            ("من الفهرس المطبوع إلى البيانات المفتوحة: (نوافذ) والإنسانيات الرقمية", "5 أكتوبر 2026", None, "https://x.com/ibalfraih/status/2107189951796335097", '2026-10-05'),
            ("هل يمكن إنقاذ الجامعة بإضعافها؟ تأملات في تجربة جامعة إكستر", "7 أغسطس 2026", None, "https://x.com/ibalfraih/status/2085683881148113124", '2026-08-07'),
            ("سوق العمل بوصفه حجة مضلِّلة", "23 أبريل 2026", None, "https://x.com/ibalfraih/status/2047384740550914541", '2026-04-23'),
]

INTERVIEWS = [
            ('<span dir="ltr" lang="en">Writing Is Rediscovering the Tangible</span>', "حوار مع أحمد الحقيل. ArabLit، أكتوبر 2026، بالإنجليزية", None,
             "https://arablit.org/2026/10/08/writing-is-rediscovering-the-tangible/", '2026-10-08'),
            ("كرسي الأدب السعودي أصدر أكثر من 100 كتاب ودراسة وترجمة", "حاوره علي القحطاني. الجزيرة الثقافية، يونيو 2024", None,
             "https://www.al-jazirah.com/2024/20240607/cm3.htm", '2024-06-07'),
]


# نموذج الاشتراك في النشرة البريدية (Substack: ialfraih.substack.com)
SUBSTACK = "https://ialfraih.substack.com"


def subscribe_box(title="اشترك في النشرة"):
    head = f"      <h2>{title}</h2>\n" if title else ""
    return f"""    <aside class="subscribe">
{head}      <p>تصلك الرسائل الجديدة وجديد الموقع في بريدك.</p>
      <form class="subscribe-form" action="{SUBSTACK}/api/v1/free?nojs=true" method="post" target="_blank">
        <label class="visually-hidden" for="sub-email">بريدك الإلكتروني</label>
        <input id="sub-email" type="email" name="email" required placeholder="اكتب بريدك" autocomplete="email" dir="ltr">
        <button type="submit">اشترك</button>
      </form>
      <p class="subscribe-alt">بعد الضغط تُفتح صفحة النشرة لتأكيد الاشتراك.</p>
    </aside>"""



PAGES = {}

PAGES["bio"] = ("نبذة", "نبـــذة",
    "أستاذ الدراسات الأدبية والثقافية المشارك، وعميد كلية العلوم الإنسانية والاجتماعية بجامعة الملك سعود.",
    "\n".join([
        '    <div class="with-figure">',
        '      <div>',
        prose("أكاديمي ومترجم ومستشار في الشؤون الثقافية والأكاديمية. نال الماجستير والدكتوراه من جامعة مانشستر في المملكة المتحدة."),
        prose("تتركز اهتماماته البحثية في الأدب السعودي المعاصر، والدراسات الثقافية والمقارنة، والترجمة، والسينما والثقافة البصرية، وله أبحاث وترجمات منشورة في هذه المجالات."),
        prose("عميد كلية العلوم الإنسانية والاجتماعية، وكان قبل ذلك وكيلها للتطوير والجودة. يرأس وحدة الأعمال فيها، ويشرف على كرسي الأدب السعودي، وأسس شبكة الدراسات الأدبية والثقافية العربية «ألسن»."),
        '      </div>',
        '      ' + (f'<figure class="shot portrait-shot"><button type="button" class="zoom" data-full="../assets/img/portrait.png" data-caption="إبراهيم الفريح">'
              f'<img src="../assets/img/portrait.png" alt="إبراهيم الفريح" loading="lazy"></button></figure>'),
        '    </div>',
        h2("الاهتمامات البحثية", "الاهتمامـــات البحثية"),
        '    <ul class="tags"><li>الدراسات الثقافية</li><li>الأدب السعودي المعاصر</li><li>دراسات الجندر والجسد</li><li>الترجمة والدراسات المقارنة</li><li>السينما والثقافة البصرية</li></ul>',
        h2("الدراسة", "الدراســـة"),
        sijill([
            ("2018", "دكتوراه الدراسات الشرق الأوسطية (الدراسات الأدبية والثقافية العربية)، جامعة مانشستر"),
            ("2011", "ماجستير الدراسات العربية (الأدب المقارن)، جامعة مانشستر"),
            ("2007", "بكالوريوس اللغة العربية، جامعة الإمام محمد بن سعود الإسلامية"),
        ]),
        h2("المناصب", "المناصـــب"),
        sijill([
            ("2026", "عميد كلية العلوم الإنسانية والاجتماعية، جامعة الملك سعود"),
            ("2024", "أستاذ مشارك، قسم اللغة العربية وآدابها"),
            ("2023", "المشرف على كرسي الأدب السعودي، ورئيس وحدة الأعمال بالكلية"),
            ("2023 إلى 2026", "وكيل كلية العلوم الإنسانية والاجتماعية للتطوير والجودة"),
            ("2023 إلى 2024", "مستشار غير متفرغ في المركز الوطني للوثائق والمخطوطات"),
            ("2022 إلى 2023", "مدير مركز التدريب اللغوي، جامعة الملك سعود"),
            ("2021 إلى 2023", "مساعد رئيس قسم اللغة العربية وآدابها"),
            ("2019 إلى 2021", "مساعد وكيل كلية الآداب للتطوير والجودة"),
            ("2018 إلى 2024", "أستاذ مساعد، قسم اللغة العربية وآدابها"),
            ("2016", "محاضر متعاون، قسم الدراسات الشرق الأوسطية، جامعة مانشستر"),
            ("2008 إلى 2018", "معيد ثم محاضر، قسم اللغة العربية وآدابها"),
        ]),
        h2("الجوائز والمنح", "الجوائـــز والمنح"),
        sijill([
            ("2025", "المرتبة الأولى في جائزة كابسارك للغة العربية، مسار الترجمة"),
            ("2024", "التميز في النشر العلمي، جامعة الملك سعود (وسبق أن نالها عام 2021)"),
            ("2024", "منحة بحثية من مرصد الترجمة"),
            ("2024", "وثيقة مترجم معتمد ضمن مسار ذوي الخبرة، هيئة الأدب والنشر والترجمة"),
            ("2023", "جائزة الشيخ حمد للترجمة والتفاهم الدولي، عن ترجمة «نشأة الكتاب العربي»"),
            ("2022", "منحة جائزة التميز في التعلم والتعليم، جامعة الملك سعود (وسبق أن نالها عام 2020)"),
            ("2017", "جائزة التفوق من الملحقية الثقافية السعودية في بريطانيا (وسبق أن نالها عام 2016)"),
            ("2017", "جائزة عالم جديد من جامعة الملك سعود (وسبق أن نالها عام 2015)"),
        ]),
        h2("العضويات", "العضويـــات"),
        '    <ul class="tags"><li>جمعية الأدب المقارن الأمريكية ACLA</li><li>الجمعية البريطانية لدراسات الشرق الأوسط BRISMES</li><li>الجمعية السعودية للأدب المقارن، عضو مجلس الإدارة</li><li>جمعية الأدب</li><li>جمعية الترجمة</li></ul>',
    ]))

PAGES["translations"] = ("ترجمات", "ترجمـــات",
    "كتب مترجمة من الإنجليزية وإليها، وترجمات في منصتي معنى وحكمة، وترجمة قيد الإعداد.",
    "\n".join([
        h2("قيد الإعداد", "قيـــد الإعداد"),
        '    <ul class="books">',
        book("../", "cover-romanov", "الإنسانيات الرقمية للدراسات العربية والإسلامية: تصور مقترح للحقل",
             "مكسيم رومانوف. ترجمة عن الإنجليزية، والأصل صادر عن دار بريل"),
        '    </ul>',
        h2("كتب منشورة", "كتـــب منشورة"),
        '    <ul class="books">',
        book("../", "cover-rise", "نشأة الكتاب العربي", "بياتريس غروندلر. دار معنى، 2022",
             "جائزة الشيخ حمد للترجمة والتفاهم الدولي 2023"),
        book("../", "cover-critique", "هل النقد علماني؟", "طلال أسد، ويندي براون، جوديث بتلر، صبا محمود. دار جداول، 2017"),
        book("../", "cover-handicrafts", "الحرف اليدوية", "ترجمة إلى الإنجليزية. مبادرة من جائزة الأمير محمد بن سلمان للتعاون الثقافي ومكتبة الملك عبدالعزيز العامة، ضمن عام الحرف اليدوية 2025",
             "ينقل شيئًا من ثراء الموروث الثقافي السعودي وحكايات الحرفيين وإبداعهم إلى القارئ في أنحاء العالم"),
        '    </ul>',
        '    ' + figure("../", "gruendler", PHOTOS[1][1], "wide"),
        h2("ترجمات في منصة معنى", "ترجمـــات في منصة معنى"),
        thabat([
            ("المخطوطات العربية", "بياتريس غروندلر. أبريل 2021", None, None),
            ("المحاكاة السردية بوصفها سبيلًا إلى معرفة الذات وتطويرها", "موجكا كوبلين. مارس 2021", None, None),
            ("هل يتمحور السرد الأدبي حول الحقيقة أو المعنى؟", "لين فيرهاين. نوفمبر 2020", None, None),
        ]),
        h2("ترجمات في منصة حكمة", "ترجمـــات في منصة حكمة"),
        thabat([
            ("الفكر الديني والعاطفة العلمانية: انقسام غير قابل للقياس", "مارس 2018", None, None),
            ("حوار مع الروائي الياباني هاروكي موراكامي", "أغسطس 2016", None, None),
            ("حوار مع صبا محمود: الحرية الدينية والأقليات والإسلام", "مارس 2016", None, None),
        ]),
    ]))

PAGES["research"] = ("كتب وأبحاث", "كتـــب وأبحاث",
    "كتب، وفصول في كتب، وأبحاث محكّمة، بالعربية والإنجليزية.",
    "\n".join([
        h2("كتب", "كتـــب"),
        '    <ul class="books">',
        book("../", "cover-saudi-cinema", "السينما السعودية: السياقات والأنماط", "تحرير: إبراهيم بن عبدالرحمن الفريح<br>دار جامعة الملك سعود للنشر",
             "كتاب جماعي في ثمانية فصول، كتب مقدمته العامة وفصلًا عن تحولات السينما السعودية المؤسسية",
             url="https://saudi-literature.com/cinema/p937888620"),
        '    </ul>',
        h2("فصول في كتب", "فصـــول في كتب"),
        pubs.pub_list(pubs.by_section("chapter"), "ar"),
        h2("أبحاث محكّمة بالإنجليزية", "أبحـــاث محكّمة بالإنجليزية"),
        pubs.pub_list(pubs.by_section("article-en"), "ar"),
        h2("أبحاث محكّمة بالعربية", "أبحـــاث محكّمة بالعربية"),
        pubs.pub_list(pubs.by_section("article-ar"), "ar"),
        h2("قيد الإعداد", "قيـــد الإعداد"),
        thabat([
            ("كتابة الظل: المؤلف الخفي وصناعة الصوت في العصر الحديث", "تأليف", None, None),
            ('<span dir="ltr" lang="en">Medical Humanities at the Intersection of Arts and Culture: Arabic and Islamic Perspectives</span>', "تحرير مشترك", None, None),
        ]),
    ]))

PAGES["talks"] = ("صوت وصورة", "صـــوت وصورة",
    "",
    "\n".join([
        '    <ul class="videos">',
        "\n".join(video(*v) for v in VIDEOS),
        '    </ul>',
        thabat([
            ("برنامج «اللغة جسر التثاقف»، مع د. امتنان الصمادي، عن الترجمة", "إذاعة مجمع اللغة العربية الأردني، يونيو 2024", None, "https://facebook.com/share/v/LBGLWM1GbpgxHaCQ/"),
            ("برنامج «تجوال»: 66 عامًا على تأسيس كلية العلوم الإنسانية والاجتماعية", "إذاعة جدة، مايو 2024 (المقطع في حساب الإذاعة على X)", None, "https://x.com/Jeddah_Radio/status/1788222808645910830"),
            ("بودكاست «بهو الجامعة»، الجزء الأول: التقنية في التعليم والتخصص", "مارس 2023", None, "https://on.soundcloud.com/MMxPDU8ZhF"),
            ("بودكاست «بهو الجامعة»، الجزء الثاني: الترجمة", "مارس 2023", None, "https://soundcloud.com/maher-team/cr8xgjo3ejgy"),
        ]),
        h2("سجل المشاركات", "سجـــل المشاركات"),
        '    <div class="filter" role="group" aria-label="تصفية المشاركات">'
        + "".join('<button type="button" data-filter="%s" aria-pressed="%s">%s</button>' % (k, "true" if k == "all" else "false", n)
                  for k, n in KINDS)
        + '<span class="count" aria-live="polite"></span></div>',
        sijill(TALKS, "talks"),
        h2("صور", "صـــور"),
        '    <div class="gallery">' + "".join(figure("../", n, c) for n, c in PHOTOS[2:]) + '</div>',
    ]))

PAGES["articles"] = ("مقالات وحوارات", "مقـــالات وحـــوارات",
    "",
    "\n".join([
        h2("مقالات", "مقـــالات"),
        thabat([r[:4] for r in ARTICLES]),
        h2("مقالات في منصة X", "مقـــالات في منصة X"),
        thabat([r[:4] for r in X_ESSAYS]),
        h2("حوارات", "حـــوارات"),
        thabat([r[:4] for r in INTERVIEWS]),
    ]))

PAGES["projects"] = ("المشاريع", "المشـــاريع",
    "كرسي بحثي، وشبكة علمية، وعمل تحريري في مجلات محكمة.",
    "\n".join([
        h2("كرسي الأدب السعودي", "كرســـي الأدب السعودي"),
        prose("كرسي بحثي في جامعة الملك سعود يُعنى بالأدب السعودي ودراساته. يشرف عليه منذ عام 2023، وأصدر الكرسي أكثر من 100 كتاب ودراسة وترجمة."),
        prose('<a href="https://saudi-literature.com" dir="ltr" lang="en">saudi-literature.com</a>'),
        h2("شبكة ألسن", "شبكـــة ألسن"),
        prose("شبكة الدراسات الأدبية والثقافية العربية ALCSN، أسسها عام 2026 ويرأس تحرير نشرتها الصادرة بالعربية والإنجليزية."),
        prose('<a href="https://alcsn.substack.com" dir="ltr" lang="en">alcsn.substack.com</a>'),
        h2("العمل التحريري", "العمـــل التحريري"),
        sijill([
            ("2026", 'قائد مشروع تأسيس مجلة <span dir="ltr" lang="en">Journal of Arabian Heritage Studies</span>، بالشراكة بين وزارة الثقافة وجامعة الملك سعود و Wiley'),
            ("2026", "عضو هيئة تحرير المجلة الدولية لتطوير التعليم والقيادة الأكاديمية، جامعة الملك عبدالعزيز"),
            ("2026", "عضو الهيئة الاستشارية لمجلة الدراسات الثقافية والأنثروبولوجية"),
            ("2024", "عضو هيئة تحرير مجلة «تجسير»، مركز ابن خلدون للعلوم الإنسانية والاجتماعية، جامعة قطر"),
            ("2022", "مؤسس ورئيس تحرير نشرة «سياق»، الجمعية السعودية للأدب المقارن"),
        ]),
        h2("مجموعة السرد السعودي الحديث", "مجموعـــة السرد السعودي الحديث"),
        prose("مجموعة بحثية أسسها في جامعة الملك سعود، وهو الباحث الرئيس فيها."),
        h2("مشاريع قادها", "مشاريـــع قادها"),
        sijill([
            ("2025", "خدمات استشارية لإنشاء وتشغيل مجلة علمية محكمة في الدراسات الثقافية، لوزارة الثقافة"),
            ("2024", "دراسة سمات الفيلم السعودي، لهيئة الأفلام"),
            ("2024", "دبلوم التصحيح اللغوي، لمجمع الملك سلمان العالمي للغة العربية"),
            ("2023", "تطوير المرجع الموحد لمعايير الخطوط العربية ومنهاج الإجازة، لوزارة الثقافة"),
            ("2023", "دراسات بحثية ثقافية، لوزارة الثقافة"),
        ]),
    ]))

PAGES["contact"] = ("التواصل", "التواصـــل",
    "",
    "\n".join([
        h2("النشرة البريدية", "النشـــرة البريدية"),
        subscribe_box(""),
        h2("قنوات التواصل", "قنـــوات التواصل"),
        sijill([
            ("للتواصل العلمي", '<a href="mailto:ialfraih@ksu.edu.sa" dir="ltr" lang="en">' + icon("mail") + 'ialfraih@ksu.edu.sa</a>'),
            ("للتواصل العام", '<a href="mailto:ialfraih@gmail.com" dir="ltr" lang="en">' + icon("mail") + 'ialfraih@gmail.com</a>'),
            ("X", '<a href="https://x.com/ibalfraih" dir="ltr" lang="en">' + icon("x") + '@ibalfraih</a>'),
            ("LinkedIn", '<a href="https://www.linkedin.com/in/ibalfraih" dir="ltr" lang="en">' + icon("linkedin") + 'linkedin.com/in/ibalfraih</a>'),
            ("Scholar", '<a href="https://scholar.google.com/citations?user=lIjFvCMAAAAJ" dir="ltr" lang="en">' + icon("scholar") + 'Google Scholar</a>'),
            ("ORCID", '<a href="https://orcid.org/0000-0002-1049-971X" dir="ltr" lang="en">' + icon("orcid") + '0000-0002-1049-971X</a>'),
            ("ResearchGate", '<a href="https://www.researchgate.net/profile/Ibrahim-Alfraih-3" dir="ltr" lang="en">' + icon("researchgate") + 'ResearchGate</a>'),
            ("Web of Science", '<a href="https://www.webofscience.com/wos/author/record/AFQ-8548-2022" dir="ltr" lang="en">' + icon("wos") + 'AFQ-8548-2022</a>'),
        ], "contact"),
        h2("نشرة ألسن", "نشـــرة ألسن"),
        '    <div class="newsletter">',
        '      <p class="nl-title">نشرة شبكة الدراسات الأدبية والثقافية العربية (ألسن)</p>',
        prose("نشرة بالإنجليزية تتابع الجوائز والكتب والمؤتمرات وأبرز الفرص الدولية في الدراسات الأدبية والثقافية العربية."),
        '      <p><a class="nl-link" href="https://alcsn.substack.com" dir="ltr" lang="en">' + icon("substack") + 'alcsn.substack.com</a></p>',
        '    </div>',
    ]))



# القسم الافتتاحي: أسئلة تشغله، تُحرَّر من content/hero.json
import json
HERO = json.load(open(os.path.join(ROOT, "content", "hero.json"), encoding="utf-8"))
INK_SHAPE = "M299,8.2 C252,12.4 172,17.2 106,16.9 C63,16.6 31,11.9 2,3.4 C28,13.6 60,22.4 105,24.1 C172,26 252,19.6 299,10.1 Z"
INK_PEN = "M299,9.1 C252,16 172,21.6 105,20.5 C62,19.6 30,13 2,3.4"


def ink(k):
    return (f'<svg class="ink" viewBox="0 0 300 28" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            f'<defs><mask id="ink-{k}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="320" height="44">'
            f'<path class="ink-pen" d="{INK_PEN}" pathLength="1" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/></mask></defs>'
            f'<path d="{INK_SHAPE}" fill="currentColor" mask="url(#ink-{k})"/></svg>')


ARROW = ('<svg class="q-arrow" viewBox="0 0 26 12" aria-hidden="true" focusable="false">'
         '<path d="M25 6H1.6M6.2 1.4 1.6 6l4.6 4.6" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PAUSE = '<svg class="i-pause" viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 2v8M8.5 2v8" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'
PLAY = '<svg class="i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 2.2 9.5 6l-6 3.8z" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linejoin="round"/></svg>'


def hero_block(lang="ar", name="إبراهيم الفريح"):
    is_ar = lang == "ar"
    qs = []
    for k, q in enumerate(HERO["questions"]):
        t = q if is_ar else dict(q, **q["en"])
        text = t["question"]
        hl = t["highlight"]
        if hl in text:
            text = text.replace(hl, '<span class="hl">' + hl + ink(lang + str(k)) + '</span>', 1)
        on = k == 0
        cls = "q is-on" if on else "q"
        hid = "" if on else ' aria-hidden="true"'
        tab = "" if on else ' tabindex="-1"'
        qs.append(
            f'          <article class="{cls}" data-photo="{q.get("photo", "")}"{hid}>\n'
            f'            <p class="q-domain"><span>{t["domain"]}</span></p>\n'
            f'            <p class="q-text">{text}</p>\n'
            f'            <a class="q-link" href="{q["link_href"]}"{tab}>{t["link_text"]}{ARROW}</a>\n'
            f'          </article>')
    n = len(qs)
    if is_ar:
        lab = ("أسئلة تشغله", "السؤال السابق", "السؤال التالي", "إيقاف التنقل التلقائي", "→", "←")
    else:
        lab = ("Questions he works on", "Previous question", "Next question", "Pause automatic rotation", "←", "→")
    interval = int(float(HERO.get("interval_seconds", 8)) * 1000)
    return (f'        <h1 class="vh">{name}</h1>\n'
            f'        <div class="qs" data-interval="{interval}" aria-roledescription="carousel" aria-label="{lab[0]}">\n'
            f'          <div class="qs-stage">\n' + "\n".join(qs) + '\n          </div>\n'
            f'          <div class="qs-ctrl">\n'
            f'            <button type="button" class="qs-prev" aria-label="{lab[1]}">{lab[4]}</button>\n'
            f'            <button type="button" class="qs-pause" aria-label="{lab[3]}" aria-pressed="false">{PAUSE}{PLAY}</button>\n'
            f'            <button type="button" class="qs-next" aria-label="{lab[2]}">{lab[5]}</button>\n'
            f'            <span class="qs-count" aria-hidden="true"><b>1</b> / {n}</span>\n'
            f'          </div>\n'
            f'        </div>')


def home():
    nav = "\n".join(f'      <li><a href="{s}/">{n}</a></li>' for s, n in NAV)

    def lem(key, mark, href, text):
        return f'<a class="lemma" href="{href}">{text}</a>'

    def note(key, mark, href, name, gloss, pics=""):
        p = f'<span class="pics">{pics}</span>' if pics else ""
        return (f'        <li id="h-{key}" data-note="{key}"><a href="{href}"><span class="mark">{mark}</span>'
                f'<span class="name">{name}</span><span class="gloss">{gloss}</span>{p}</a></li>')

    matn = ("إبراهيــم الفريــح " + lem("bio", "أ", "bio/", "أكاديمــي") + " و" + lem("trans", "ب", "translations/", "متــرجم")
            + " ومستشار في الشؤون الثقافية والأكاديمية. يبحث في " + lem("research", "ج", "research/", "الأدب السعــودي المعــاصر")
            + " والدراسات الثقافية والمقارنة والترجمة و" + lem("cinema", "د", "translations/", "السيــنما")
            + ". يشرف على " + lem("chair", "هـ", "https://saudi-literature.com", "كرســي الأدب السعــودي")
            + " في جامعة الملك سعود، وأسس شبكة الدراسات الأدبية والثقافية العربية " + lem("alsun", "و", "https://alcsn.substack.com", "«ألسن»")
            + ". له " + lem("talks", "ز", "talks/", "مشــاركات") + " في المؤتمرات والندوات، و"
            + lem("articles", "ح", "articles/", "مقــالات وحــوارات") + " في الصحافة.")
    right = "\n".join([
        note("bio", "أ", "bio/", "نبذة", "دكتوراه من جامعة مانشستر عام 2018. عميد كلية العلوم الإنسانية والاجتماعية منذ 2026."),
        note("trans", "ب", "translations/", "ترجمات", "كتابان عن الإنجليزية، نال أولهما جائزتين.",
             '<img src="assets/img/cover-rise.jpg" alt="غلاف كتاب نشأة الكتاب العربي"><img src="assets/img/cover-critique.jpg" alt="غلاف كتاب هل النقد علماني؟">'),
        note("research", "ج", "research/", "كتب وأبحاث", "كتاب محرَّر، وثلاث مقالات محكمة بالإنجليزية، وفصلان في كتب، وأبحاث بالعربية."),
        note("cinema", "د", "translations/", "قيد الإعداد", "يحرر كتابًا علميًا عنوانه «السينما السعودية: السياقات والأنماط»."),
    ])
    left = "\n".join([
        note("chair", "هـ", "https://saudi-literature.com", "كرسي الأدب السعودي", "يشرف عليه منذ عام 2023."),
        note("alsun", "و", "https://alcsn.substack.com", "شبكة «ألسن»", "يرأس تحرير نشرتها، وتصدر بالعربية والإنجليزية."),
        note("talks", "ز", "talks/", "صوت وصورة", f"{len(TALKS)} مشاركة وأربعة لقاءات مصورة.",
             '<img class="wide" src="https://i.ytimg.com/vi/X9KpVIHDa70/mqdefault.jpg" alt="محاضرة نشأة الكتاب العربي">'),
        note("articles", "ح", "articles/", "مقالات وحوارات", "مقالات وحوارات صحفية."),
    ])
    news = [("brussels", "سبتمبر 2026", "ورقة في مؤتمر ESPRit عن الدوريات والعالم، بروكسل"),
            ("literary-partner", "يوليو 2026", "محكّمًا في النسخة الخامسة من مبادرة «الشريك الأدبي»"),
            ("acla", "فبراير 2026", "في مؤتمر الجمعية الأمريكية للأدب المقارن ACLA 2026، مونتريال"),
            ("kapsarc", "ديسمبر 2025", "المرتبة الأولى في جائزة كابسارك للغة العربية، مسار الترجمة"),
            ("philosophy", "ديسمبر 2025", "مؤتمر الرياض الدولي للفلسفة"),
            ("bookfair", "أكتوبر 2025", "معرض الرياض الدولي للكتاب"),
            ("kitab-munataf", "أبريل 2025", "ضيفًا في برنامج «كتاب ومنعطف» مع د. سعد البازعي ود. رضوان السيد"),
            ("camels", "يناير 2025", "مؤتمر الإبل في الثقافة العربية، جامعة الملك سعود")]
    cards = "\n".join(
        f'        <li><a class="print" href="talks/"><img src="assets/img/{n}.jpg" alt="" loading="lazy"><span class="date">{d}</span><span class="title">{x}</span></a></li>'
        for n, d, x in news)
    stack = list(PHOTOS)
    prints = "\n".join(
        f'          <button type="button" class="print" data-pos="{k}" data-key="{n}"><img src="assets/img/{n}.jpg" alt="{c}"><span class="cap">{c}</span></button>'
        for k, (n, c) in enumerate(stack))
    fihris = "\n".join(
        f'        <li><a href="{s}/"><span class="dot" aria-hidden="true"></span><span class="name">{n}</span><span class="what">{WHAT[s]}</span></a></li>'
        for k, (s, n) in enumerate(NAV))
    latest = ""
    if POSTS:
        x = POSTS[0]
        sub = f'<span class="sub">{x["subtitle"]}</span>' if x["subtitle"] else ""
        latest = f"""    <section class="from-blog">
      <h2 aria-label="من المدونة">مـــن المدونة</h2>
      <a class="post-card" href="blog/{x["slug"]}/"><span class="date">{x["date"]}</span><span class="title">{x["title"]}</span>{sub}
        <span class="excerpt">{x["excerpt"]}</span><span class="go"><span class="hl">أكمل القراءة{ink("go-ar")}</span>{ARROW}</span></a>
    </section>

"""
    main = f"""    <div class="title-page">
      <div class="title-text">
{hero_block("ar")}
      </div>
      <div class="prints-wrap">
        <div class="prints" aria-label="صور">
{prints}
        </div>
        <p class="prints-hint">اضغط الصورة لترى التالية</p>
      </div>
    </div>

    <div class="safha safha-latest">
{latest_section(LATEST[:9], "أحدث الإضافات", "أحـــدث الإضافات", "latest/", "عرض الكل", "السابق", "التالي", "→", "←", "أحدث الإضافات")}    </div>


    <section class="memories">
      <h2 aria-label="صور">صـــور</h2>
      <ul>
        <li><figure class="print"><button type="button" class="zoom" data-full="assets/img/wing.jpg" data-caption="في طائرة العودة إلى الوطن، أبريل 2020"><img src="assets/img/wing.jpg" alt="جناح طائرة فوق الغيم وقت الغروب" loading="lazy"></button>
          <figcaption><span class="date">أبريل 2020</span><p class="story">من نافذة الطائرة في رحلة عودته إلى الوطن ليستقر فيه، بعد سنوات طويلة من الاغتراب.</p></figcaption></figure></li>
        <li><figure class="print"><button type="button" class="zoom" data-full="assets/img/krumlov.jpg" data-caption="قرية في جنوب التشيك وقت الغروب"><img src="assets/img/krumlov.jpg" alt="قرية على نهر في جنوب التشيك وقت الغروب" loading="lazy"></button>
          <figcaption><span class="date">جنوب التشيك</span><p class="story">التقطها في قرية على النهر وقت الغروب. والذي شدّه مع الغروب عاشقان جالسان على حافة النهر.</p></figcaption></figure></li>
      </ul>
    </section>

    <section class="news">
      <h2 aria-label="آخر المشاركات">آخـــر المشاركات</h2>
      <div class="news-strip" data-auto="5">
        <button type="button" class="news-nav prev" aria-label="السابق">→</button>
        <ul>
{cards}
        </ul>
        <button type="button" class="news-nav next" aria-label="التالي">←</button>
      </div>
      <p class="more"><a href="talks/">كل المشاركات واللقاءات المصورة</a></p>
    </section>"""
    return shell("", "إبراهيم الفريح", '<a class="logo" href="./" aria-label="إبراهيم الفريح، الصفحة الرئيسة"><img src="assets/img/signature.png?v=2" alt="إبراهيم الفريح" width="267" height="64"></a>',
                 f'<ul class="sections">\n{nav}\n      <li><a class="lang" href="en/" lang="en" dir="ltr">English</a></li>\n    </ul>', main, body_class="home")


# المدونة: كل مقالة ملف نصي في مجلد posts، سطره الأول title: والثاني date: ثم سطر --- ثم الفقرات
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def _img_src(u):
    u = u.strip().split(" ")[0].strip("<>")
    if u.startswith(("http://", "https://", "/")):
        return u
    return "/assets/img/" + os.path.basename(u)


def _img_size(src):
    """عرض الصورة وارتفاعها (JPEG أو PNG)."""
    try:
        data = open(os.path.join(ROOT, src.lstrip("/")), "rb").read()
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        i = 2
        while i < len(data) - 9:
            if data[i + 1] in (0xC0, 0xC1, 0xC2):
                return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    except OSError:
        pass
    return 1, 1


def post_figure(imgs):
    cap = imgs[0][0].strip()
    tags = []
    for _, u in imgs:
        src = _img_src(u)
        w, h = _img_size(src)
        flex = f' style="flex:{w / h:.3f} 1 0"' if len(imgs) > 1 else ""  # لتتساوى ارتفاعات صور الصف
        tags.append(f'<img src="{src}" alt="{_h.escape(cap, quote=True)}" loading="lazy"{flex}>')
    body = f'<div class="post-row">{"".join(tags)}</div>' if len(imgs) > 1 else tags[0]
    return f'<figure class="post-img">{body}' + (f"<figcaption>{_h.escape(cap)}</figcaption>" if cap else "") + "</figure>"


def inline(s):
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: f'<img src="{_img_src(m.group(2))}" alt="{m.group(1)}" loading="lazy">', s)
    s = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)[^)]*\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: f"<strong>{m.group(1) or m.group(2)}</strong>", s)
    s = re.sub(r"(?<!\*)\*(?![\s*])(.+?)(?<![\s*])\*(?!\*)|(?<![\w_])_(?![\s_])(.+?)(?<![\s_])_(?![\w_])", lambda m: f"<em>{m.group(1) or m.group(2)}</em>", s)
    s = re.sub(r"~~(.+?)~~", r"<del>\1</del>", s)
    s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!>^%~|])", r"\1", s)
    return s.replace("  \n", "<br>").replace("\\\n", "<br>")


def plain(s):
    return re.sub(r"[*>^#]", "", s).strip()


def render_post(blocks):
    """فقرات المقالة: ## باب، ### عنوان فرعي، > بيت شعر (الشطران بينهما /)، >> عبارة مُبرَزة، - مرجع، ^ خاتمة صغيرة."""
    out, refs = [], []

    def close():
        if refs:
            out.append('      <ul class="refs">\n' + "\n".join(f"        <li>{inline(r)}</li>" for r in refs) + "\n      </ul>")
            refs.clear()
    for b in blocks:
        b = re.sub(r"^\\([>^%])", r"\1", b)  # المحرر قد يهرّب الرموز في أول السطر
        if re.fullmatch(r"(!\[[^\]]*\]\([^)]+\)\s*)+", b):  # صورة أو صف صور، ونص الأولى تعليق يظهر تحتها
            close(); out.append("      " + post_figure(re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", b))); continue
        if re.match(r"[*+] ", b):
            b = "- " + b[2:]
        if b.startswith("- ") and "\n" in b:
            close(); out.append("      <ul>" + "".join(f"<li>{inline(re.sub(r'^[-*+] ', '', l))}</li>" for l in b.split("\n") if l.strip()) + "</ul>"); continue
        if re.match(r"\d+[.)] ", b):
            close(); out.append("      <ol>" + "".join(f"<li>{inline(re.sub(r'^\d+[.)] ', '', l))}</li>" for l in b.split("\n") if l.strip()) + "</ol>"); continue
        if b.startswith("- "):
            refs.append(b[2:]); continue
        close()
        if b.startswith("### "):
            out.append(f"      <h3>{inline(b[4:])}</h3>")
        elif b.startswith("## "):
            out.append(f"      <h2>{inline(b[3:])}</h2>")
        elif b.startswith("> "):
            rows = []
            for line in b.split("\n"):
                halves = [h.strip() for h in line.lstrip("> ").split(" / ")]
                rows.append('<span class="bayt">' + "".join(f"<span>{inline(h)}</span>" for h in halves) + "</span>")
            out.append('      <p class="verse">' + "".join(rows) + "</p>")
        elif b.startswith(">> "):  # عبارة مُبرَزة
            out.append(f'      <p class="pull">{inline(b[3:])}</p>')
        elif b.startswith("% "):
            out.append(f'      <p class="sub-title">{b[2:]}</p>')
        elif b.startswith("^ "):
            out.append(f'      <p class="signoff">{inline(b[2:])}</p>')
        else:
            out.append(f"      <p>{inline(b)}</p>")
    close()
    return "\n".join(out)


def load_posts():
    folder = os.path.join(ROOT, "posts")
    posts = []
    if not os.path.isdir(folder):
        return posts
    for name in sorted(os.listdir(folder)):
        if name.startswith("_") or not name.endswith(".md"):
            continue
        raw = open(os.path.join(folder, name), encoding="utf-8").read().replace("\r\n", "\n")
        if raw.startswith("---\n"):  # رأس قياسي (كما يحفظه المحرر)
            raw = raw[4:]
        head, _, text = raw.partition("\n---\n")
        meta = {}
        for line in head.splitlines():
            if ":" not in line or line.startswith((" ", "-", "#")):
                continue
            k, _, v = line.partition(":")
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1].replace("''", "'") if v[0] == "'" else v[1:-1].replace('\\"', '"')
            meta[k.strip()] = v
        meta["date"] = str(meta["date"])[:10]
        meta["image"] = os.path.basename(meta.get("image", "") or "")
        y, m, d = meta["date"].split("-")
        paras = [x.strip() for x in text.split("\n\n") if x.strip()]
        first = plain(next(x for x in paras if not x.startswith(("#", ">", "-", "^", "%"))))
        excerpt = first if len(first) <= 190 else first[:190].rsplit(" ", 1)[0] + "…"
        posts.append({"slug": meta.get("slug") or name[:-3], "title": meta["title"], "subtitle": meta.get("subtitle", ""), "series": meta.get("series", ""), "image": meta.get("image", ""), "sort": meta["date"],
                      "date": f"{int(d)} {AR_MONTHS[int(m) - 1]} {y}", "paras": paras, "excerpt": excerpt})
    return sorted(posts, key=lambda x: x["sort"], reverse=True)


POSTS = load_posts()
if POSTS:
    items = "\n".join(
        f'      <li><a href="{x["slug"]}/"><span class="date">{x["date"]}</span><span class="title">{x["title"]}</span>'
        + (f'<span class="sub">{x["subtitle"]}</span>' if x["subtitle"] else "")
        + f'<span class="excerpt">{x["excerpt"]}</span></a></li>' for x in POSTS)
    blog_body = f'    <ul class="posts">\n{items}\n    </ul>'
else:
    blog_body = '    <p class="empty">لم تُنشر مقالات بعد.</p>'
PAGES["blog"] = ("المدونة", "المدونـــة", "", blog_body)

PAGES["search"] = ("بحث في الموقع", "بحـــث في الموقع", "",
    '    <form class="site-search" role="search" onsubmit="return false">'
    '<label for="q" class="visually-hidden">ابحث في الموقع</label>'
    '<input id="q" type="search" placeholder="ابحث في المقالات والأبحاث والترجمات واللقاءات…" autocomplete="off" '
    'data-index="index.json" data-none="لا نتائج. جرّب كلمة أخرى." data-count="نتيجة"></form>\n'
    '    <p class="search-count" aria-live="polite"></p>\n    <ol class="search-results"></ol>')


# أحدث الإضافات: تُجمع تلقائيًّا من المدونة والمقالات والحوارات والمشاركات، وتُرتَّب من الأحدث إلى الأقدم
KIND_ONE = {"paper": "ورقة علمية", "lecture": "محاضرة", "panel": "جلسة حوارية", "chair": "إدارة ندوة", "media": "لقاء إعلامي"}


def ar_date(iso):
    y, m, d = iso.split("-")
    return (f"{int(d)} " if d != "00" else "") + f"{AR_MONTHS[int(m) - 1]} {y}"


def month_key(text, months):
    m = re.search(r"(\d{4})", text)
    for i, name in enumerate(months):
        if name in text and m:
            return f"{m.group(1)}-{i + 1:02d}-00"
    return None


def collect_latest(posts, rows_by_cat, talks, kinds, months, base, blog_href, blog_cat, fmt_date):
    items = []
    for p in posts:
        items.append({"sort": p["sort"], "cat": blog_cat, "title": p["title"], "date": p["date"], "href": blog_href(p)})
    for rows, cat in rows_by_cat:
        for t, _, _, h, d in rows:
            if d:
                items.append({"sort": d, "cat": cat, "title": t, "date": fmt_date(d), "href": h or f"{base}articles/"})
    for d, text, kind in talks:
        k = month_key(d, months)
        if k:
            items.append({"sort": k, "cat": kinds[kind], "title": text, "date": d, "href": f"{base}talks/"})
    return sorted(items, key=lambda x: x["sort"], reverse=True)


def latest_section(items, heading, kashida, all_href, all_label, prev_label, next_label, prev_arrow, next_arrow, label):
    lis = "\n".join(
        f'        <li><a href="{x["href"]}"><span class="cat">{x["cat"]}</span><span class="title">{x["title"]}</span><span class="date">{x["date"]}</span></a></li>'
        for x in items)
    return f"""    <section class="latest" aria-label="{label}">
      <div class="latest-head">
        <h2 aria-label="{heading}">{kashida}</h2>
        <div class="latest-nav">
          <button type="button" class="prev" aria-label="{prev_label}">{prev_arrow}</button>
          <button type="button" class="next" aria-label="{next_label}">{next_arrow}</button>
          <a class="all" href="{all_href}">{all_label}</a>
        </div>
      </div>
      <ol class="latest-track">
{lis}
      </ol>
    </section>
"""


LATEST = collect_latest(POSTS, [(ARTICLES, "مقالة"), (X_ESSAYS, "مقالة في منصة X"), (INTERVIEWS, "حوار")], TALKS, KIND_ONE, AR_MONTHS,
                        "", lambda p: f'blog/{p["slug"]}/', "المدونة", ar_date)
PAGES["latest"] = ("أحدث الإضافات", "أحـــدث الإضافات", "كل ما أُضيف إلى الموقع، من الأحدث إلى الأقدم.",
    '    <ul class="thabat latest-all">\n' + "\n".join(
        f'      <li>\n        <span class="cat">{x["cat"]}</span>\n        <span class="title"><a href="{x["href"].replace("blog/", "../blog/", 1) if x["href"].startswith("blog/") else ("../" + x["href"] if not x["href"].startswith("http") else x["href"])}">{x["title"]}</a></span>\n        <span class="data">{x["date"]}</span>\n      </li>'
        for x in LATEST) + "\n    </ul>")



# صفحة السلسلة: «العَجَب مما استحسنه العَرَب»
SERIES = {
    "slug": "al-ajab",
    "key": "العجب مما استحسنه العرب",
    "title": "العَجَب مما استحسنه العَرَب",
    "subtitle": "رسائل في غرائب العادات المستحدثة ومثالبها",
}


def series_posts():
    return sorted([x for x in POSTS if SERIES["key"] in x.get("series", "")], key=lambda x: x["sort"])


def series_bayan():
    """نص «بيان هذه الرسائل» محفوظ في content/series-al-ajab.md"""
    path = os.path.join(ROOT, "content", "series-al-ajab.md")
    if not os.path.exists(path):
        return []
    return [x.strip() for x in open(path, encoding="utf-8").read().split("\n\n") if x.strip()]


def series_page():
    nav = "\n".join(f'      <li><a href="../../{s}/"' + (' aria-current="page"' if s == "blog" else "") + f'>{n}</a></li>' for s, n in NAV)
    ords = ["الأولى", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة", "العاشرة",
            "الحادية عشرة", "الثانية عشرة", "الثالثة عشرة", "الرابعة عشرة", "الخامسة عشرة"]
    items = "\n".join(
        f'      <li><a href="../{x["slug"]}/"><span class="ord">الرسالة {ords[k] if k < len(ords) else k + 1}</span><span class="date">{x["date"]}</span><span class="title">{x["title"]}</span>'
        + (f'<span class="sub">{x["subtitle"]}</span>' if x["subtitle"] else "") + '</a></li>' for k, x in enumerate(series_posts()))
    main = f"""    <div class="page-head">
      <p class="post-series">سلسلة رسائل</p>
      <h1>{SERIES["title"]}</h1>
      <p class="lead">{SERIES["subtitle"]}</p>
    </div>
    <article class="post">
      <h2>بيان هذه الرسائل</h2>
{render_post(series_bayan())}
    </article>
    <section class="series-list">
      <h2>الرسائل</h2>
      <ol class="posts">
{items}
      </ol>
    </section>
{subscribe_box()}
    <nav class="post-foot"><a href="../">العودة إلى المدونة{ARROW}</a></nav>"""
    return shell("../../", f'{SERIES["title"]} | إبراهيم الفريح', '<a class="logo" href="../../" aria-label="إبراهيم الفريح، الصفحة الرئيسة"><img src="../../assets/img/signature.png?v=2" alt="إبراهيم الفريح" width="267" height="64"></a>',
                 f'<ul class="sections">\n{nav}\n    </ul>', main, "inner post-page")


if series_posts():
    _d = os.path.join(ROOT, "blog", SERIES["slug"])
    os.makedirs(_d, exist_ok=True)
    with open(os.path.join(_d, "index.html"), "w", encoding="utf-8") as f:
        f.write(series_page())
    print("built series", SERIES["slug"])


def post_page(x):
    nav = "\n".join(f'      <li><a href="../../{s}/"' + (' aria-current="page"' if s == "blog" else "") + f'>{n}</a></li>' for s, n in NAV)
    body = render_post(x["paras"])
    ser_text = x["series"]
    if ser_text and SERIES["key"] in ser_text:
        ser_text = f'<a href="../{SERIES["slug"]}/">{ser_text}</a>'
    ser = f'\n      <p class="post-series">{ser_text}</p>' if x["series"] else ""
    cw = _img_size("assets/img/" + x["image"])[0] if x.get("image") else 0
    small = f' style="width:{cw}px;max-width:100%;margin-inline:auto;box-shadow:none"' if 1 < cw < 500 else ""  # الصورة الصغيرة بحجمها، لا تُمطّ
    cover = (f'    <figure class="post-cover"><img src="../../assets/img/{x["image"]}" alt="" loading="eager"{small}></figure>\n'
             if x.get("image") else "")
    if x["series"] and SERIES["key"] in x["series"]:
        back = f'<a href="../{SERIES["slug"]}/">رسائل «{SERIES["title"]}»{ARROW}</a><a href="../">المدونة{ARROW}</a>'
    else:
        back = f'<a href="../">العودة إلى المدونة{ARROW}</a>'
    sub = f'\n      <p class="lead">{x["subtitle"]}</p>' if x["subtitle"] else ""
    main = f"""    <div class="page-head">
      <p class="post-date">{x["date"]}</p>{ser}
      <h1 aria-label="{x["title"]}">{re.sub(r"ط(?=[\u0621-\u064A])", "طـ", x["title"])}</h1>{sub}
    </div>
{cover}    <article class="post">
{body}
    </article>
{subscribe_box()}
    <nav class="post-foot">{back}</nav>"""
    return shell("../../", f'{x["title"]} | إبراهيم الفريح', '<a class="logo" href="../../" aria-label="إبراهيم الفريح، الصفحة الرئيسة"><img src="../../assets/img/signature.png?v=2" alt="إبراهيم الفريح" width="267" height="64"></a>',
                 f'<ul class="sections">\n{nav}\n    </ul>', main, "inner post-page")


for x in POSTS:
    d = os.path.join(ROOT, "blog", x["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(post_page(x))
    print("built post", x["slug"])

with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(home())
print("built home")
for slug, (title, kashida, lead, body) in PAGES.items():
    d = os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(slug, title, kashida, lead, body))
    print("built", slug)


# صفحة لكل بحث: وسوم Google Scholar وصيغ الاستشهاد (البيانات في pubs.py)
def pub_page(p):
    nav = "\n".join(f'      <li><a href="../../{s}/"' + (' aria-current="page"' if s == "research" else "") + f'>{n}</a></li>' for s, n in NAV)
    html_ = shell("../../", f'{p["title"]} | إبراهيم الفريح', '<a class="logo" href="../../" aria-label="إبراهيم الفريح، الصفحة الرئيسة"><img src="../../assets/img/signature.png?v=2" alt="إبراهيم الفريح" width="267" height="64"></a>',
                  f'<ul class="sections">\n{nav}\n      <li><a class="lang" href="../../en/research/{p["slug"]}/" lang="en" dir="ltr">English</a></li>\n    </ul>',
                  pubs.item_main(p, "ar"), "inner pub-page")
    if p["lang"] == "ar":
        html_ = html_.replace("</title>", "</title>\n" + pubs.scholar_meta(p, f'{pubs.SITE}/research/{p["slug"]}/'), 1)
    return html_


for p in pubs.PUBS:
    d = os.path.join(ROOT, "research", p["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(pub_page(p))
print("built", len(pubs.PUBS), "publication pages")


# خلاصة RSS للمدونة
def feed():
    from email.utils import format_datetime
    e = lambda t: t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    items = "".join(
        f"""  <item>
    <title>{e(x["title"])}</title>
    <link>{pubs.SITE}/blog/{x["slug"]}/</link>
    <guid>{pubs.SITE}/blog/{x["slug"]}/</guid>
    <pubDate>{format_datetime(datetime.datetime.strptime(x["sort"], "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc))}</pubDate>
    <description>{e(x["subtitle"] or x["excerpt"])}</description>
  </item>
""" for x in POSTS)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>مدونة إبراهيم الفريح</title>
  <link>{pubs.SITE}/blog/</link>
  <atom:link href="{pubs.SITE}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>رسائل ومقالات ينشرها إبراهيم الفريح في موقعه</description>
  <language>ar</language>
{items}</channel>
</rss>
"""


with open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8") as f:
    f.write(feed())

import seo
seo.run(ROOT)
