#!/usr/bin/env python3
"""Builds the English pages under en/. Run: python3 build_en.py (it also rebuilds the Arabic pages).
Arabic titles of talks and works are given in English translation; the translations are ours unless the work has a published English title."""
import os
import build as ar

ROOT = ar.ROOT
OUT = os.path.join(ROOT, "en")
NAV = [("bio", "About"), ("translations", "Translations"), ("research", "Publications"), ("talks", "Audio and Video"),
       ("articles", "Essays and Interviews"), ("blog", "Blog"), ("contact", "Contact")]  # projects hidden for now
WHAT = {
    "bio": "Education, appointments and awards",
    "translations": "Translated books, translations for Mana and Hekmah, and a translation in preparation",
    "research": "Books, journal articles and book chapters",
    "talks": "Conferences, lectures and recorded interviews",
    "articles": "Essays and press interviews",
    "blog": "His general essays, published here in Arabic",
    "projects": "Saudi Literature Chair, ALCSN, and editorial work",
    "contact": "Email and accounts",
}
LOGO = '<a class="logo" href="{home}" aria-label="Ibrahim Alfraih, home"><img src="{base}assets/img/signature.png?v=2" alt="Ibrahim Alfraih" width="267" height="64"></a>'
AR = lambda s: f'<span dir="rtl" lang="ar">{s}</span>'


def footer(base):
    return f"""  <footer class="colophon">
    <img class="sig" src="{base}assets/img/signature-light.png?v=2" alt="Ibrahim Alfraih" width="246" height="59">
    <span class="rights">© {ar.YEAR} Ibrahim Alfraih. All rights reserved.</span>
    <ul class="social">
{ar.social_list()}
    </ul>
    <a class="made-by" href="https://wajh.net" aria-label="Designed and developed by Wajh">
      <span>Designed and developed by</span>
      <img src="{base}assets/img/wajh-light.svg" alt="Wajh" width="46" height="43">
    </a>
  </footer>"""


def shell(base, title, head_right, head_left, main, main_class="", body_class="", ar_href="../"):
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Personal site of Dr. Ibrahim Alfraih, Associate Professor of Literary and Cultural Studies and Dean of the College of Humanities and Social Sciences, King Saud University.">
<link rel="alternate" hreflang="ar" href="{ar_href}">
{ar.FONTS}
<link rel="icon" type="image/png" sizes="32x32" href="{base}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{base}assets/fonts.css">
<link rel="stylesheet" href="{base}assets/style.css?v=1219z">
<script src="{base}assets/site.js?v=1219i" defer></script>
</head>
<body{(' class="' + body_class + '"') if body_class else ""}>
<div class="sheet">

  <header class="running-head">
    {head_right}
    {head_left}
  </header>

  <main{' class="' + main_class + '"' if main_class else ''}>
{main}
  </main>

{footer(base)}

</div>
<dialog class="lightbox" aria-label="Enlarged photo"><button type="button" aria-label="Close">Close</button><figure><img alt=""><figcaption></figcaption></figure></dialog>
</body>
</html>
"""


def page(slug, title, lead, body):
    cur = ' aria-current="page"'
    nav = "\n".join(f'      <li><a href="../{s}/"{cur if s == slug else ""}>{n}</a></li>' for s, n in NAV)
    main = f"""    <div class="page-head">
      <h1>{title}</h1>
{f"""      <p class="lead">{lead}</p>
""" if lead else ""}    </div>
{body}"""
    return shell("../../", f"{title} | Ibrahim Alfraih", LOGO.format(home="../", base="../../"),
                 f'<ul class="sections">\n{nav}\n      <li><a class="lang" href="../../{slug}/" lang="ar" dir="rtl">العربية</a></li>\n    </ul>',
                 main, "inner", ar_href=f"../../{slug}/")


h2 = lambda text: f"    <h2>{text}</h2>"
prose = ar.prose
sijill = ar.sijill
thabat = lambda rows: ar.thabat(rows)
figure = ar.figure


def book(base, img, title, data, note=None):
    n = f'<span class="note">{note}</span>' if note else ""
    return (f'      <li class="book"><div class="cover"><img src="{base}assets/img/{img}.jpg" alt="Cover of the Arabic edition of {title}" loading="lazy"></div>'
            f'<div><span class="title">{title}</span><span class="data">{data}</span>{n}</div></li>')


def video(vid, title, source):
    return (f'      <li><button type="button" class="video" data-id="{vid}" aria-label="Play: {title}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></button>'
            f'<span class="title">{title}</span><span class="data">{source}</span></li>')


PHOTOS = [
    ("award-hamad", "With the Sheikh Hamad Award for Translation and International Understanding, December 2023"),
    ("gruendler", "With Beatrice Gruendler, author of The Rise of the Arabic Book, King Saud University, October 2022"),
    ("kapsarc", "Winners of the KAPSARC Arabic Language Award, translation track, December 2025"),
    ("brussels", "Presenting at the ESPRit conference on periodicals and the world, Brussels, September 2026"),
    ("philosophy", "With Dr. Hammou Naqari and Dr. Abderrazak Belagrouz, Riyadh International Philosophy Conference, December 2025"),
    ("camels", "Conference on Camels in Arab Culture, King Saud University, January 2025"),
    ("bookfair", "Riyadh International Book Fair, October 2025"),
]
VIDEOS = [
    ("dvjgk2ptvWs", "Translation as another life for the text: how meaning shifts across languages", "Lecture at the Centre for Translation, Arabization and the Arabic Language, Gulf Cooperation Council Secretariat, February 2026. In Arabic"),
    ("kL3QoMiqeTo", "What drew the Germans to Arab culture?", "Kitab wa Mun‘ataf with Saad Albazei, alongside Ridwan al-Sayyid. Al-Thaqafiya channel, April 2025. In Arabic"),
    ("X9KpVIHDa70", "The Rise of the Arabic Book", "Lecture at Adab Café, Literary Partner programme, November 2024. In Arabic"),
    ("6jZ_wSifmQ0", "When the Arabs turned from an oral culture to a written one", "Risalat Al-Jamiah, January 2024. In Arabic"),
    ("XKYafk1bin8", "Interview on the 2023 Sheikh Hamad Award for Translation", "The award’s channel, January 2024. In Arabic"),
    ("FmExwL3nRwE", "On the comparative literature association, cultural management and translation", "Qareb podcast, May 2023. In Arabic"),
]
TALKS = [
    ("September 2026", "World-Making Elsewhere: Translation and the Epistemic Invisibility of Arabic Periodicals. ESPRit 2026, Royal Library of Belgium, Brussels", "paper"),
    ("September 2026", "In memory of Ahmed Abodehman: the novel The Belt, readings in memory, narrative and identity. Saudi Literature Chair", "chair"),
    ("June 2026", "Sport Orientalism as Imperial Mediation: Discursive Patterns in Western Coverage of Gulf Mega-Events. BRISMES annual conference, SOAS, London", "paper"),
    ("April 2026", "Artificial intelligence and short-story writing. Narrative Research Unit, King Saud University", "chair"),
    ("February 2026", "Performing Gender and Memory: Voice and Cultural Negotiation in Contemporary Saudi Women’s Fiction. ACLA annual meeting, Montreal", "paper"),
    ("February 2026", "Translation as another life for the text: how meaning shifts across languages. Centre for Translation, Arabization and the Arabic Language, Gulf Cooperation Council", "lecture"),
    ("December 2025", "Diriyah: an oasis of language and cultures. Diriyah International Forum", "panel"),
    ("December 2025", "Cinematic Reflections: Exploring Cultural Identity in Contemporary Saudi Cinema. Deutscher Orientalistentag (DOT), University of Erlangen-Nuremberg", "paper"),
    ("December 2025", "The essence and nature of philosophising, with Dr. Hammou Naqari and Dr. Abderrazak Belagrouz. Riyadh International Philosophy Conference", "chair"),
    ("November 2025", "The arts of literary translation. International Translation Forum", "panel"),
    ("November 2025", "Untranslatable: a comparative study of the approaches taken in the English translations of al-Hariri’s Maqamat. International Translation Forum", "lecture"),
    ("October 2025", "Language and craft heritage: the lexicon and the ontology, with Prof. Nawal Al-Hilwah. Riyadh International Book Fair", "chair"),
    ("October 2025", "Saudi-Chinese literary salon. King Saud University", "panel"),
    ("September 2025", "How do international book fairs strengthen cultural tourism? Literature, Publishing and Translation Commission", "panel"),
    ("May 2025", "Ghostwriting: theory, concepts and practice. Princess Nourah bint Abdulrahman University", "lecture"),
    ("April 2025", "What drew the Germans to Arab culture, and was their Orientalism different? Kitab wa Mun‘ataf with Saad Albazei, alongside Ridwan al-Sayyid. Al-Thaqafiya channel", "media"),
    ("February 2025", "A reading of the novel " + AR("«أنا ذئب كان»") + ". Narrative Lab, Alexandria", "lecture"),
    ("February 2025", "Academic criticism and its relation to criticism in the media. Al-Thaqafiya channel", "media"),
    ("January 2025", "The conference on Camels in Arab Culture. Al-Ekhbariya channel and Al Arabiya FM", "media"),
    ("2025", "The Saudi novel and dialogues of self and other. Abu Dhabi International Book Fair", "paper"),
    ("November 2024", "The Rise of the Arabic Book. Literary Partner programme, Adab Café", "lecture"),
    ("November 2024", "Ghostwriting: opportunities and challenges. Baseera Cultural Club", "lecture"),
    ("June 2024", "Language as a bridge between cultures, with Imtinan Al-Smadi, on translation. Radio of the Jordan Academy of Arabic", "media"),
    ("May 2024", "Tajwal programme, on 66 years since the founding of the College of Humanities and Social Sciences. Jeddah Radio", "media"),
    ("2024", "The effect of criticism labs on critical activity in the Arab world. Riyadh International Book Fair", "panel"),
    ("2024", "Linguistic challenges in Arab cinema. King Salman Global Academy for Arabic Language", "paper"),
    ("January 2024", "The image of the man in books of noble character. Ghazi Al-Gosaibi Chair for Development and Cultural Studies", "chair"),
    ("January 2024", "Interview on the Sheikh Hamad Award for Translation, and an interview with Risalat Al-Jamiah on the award", "media"),
    ("January 2024", "Majalis of the Arabic language. Holy Quran Radio", "media"),
    ("December 2023", "The crisis of the humanities. Hamad Al-Jassir Cultural Centre", "chair"),
    ("December 2023", "Lecture on World Arabic Language Day. Riyadh Saudi Club", "lecture"),
    ("2023", "The tales of Naguib Mahfouz. Jeddah International Book Fair", "paper"),
    ("May 2023", "The comparative literature association, cultural management and translation. Qareb podcast", "media"),
    ("March 2023", "Bahw Al-Jamiah podcast, in two parts: technology in education and his field, then translation", "media"),
    ("October 2022", "Open meeting with Professor Beatrice Gruendler, chair of Arabic Studies at Freie Universität Berlin. Department of Arabic", "chair"),
    ("December 2016", "Gendered Voices: The Politics of the Body in the Contemporary Saudi Women’s Novel. University of Freiburg, Germany", "paper"),
    ("October 2016", "The Body, Veiling and the Politics of Location in Umayma al-Khamīs’ al-Wārifa. University of Gdańsk, Poland", "paper"),
]
assert len(TALKS) == len(ar.TALKS)
KINDS = [("all", "All"), ("paper", "Papers"), ("lecture", "Lectures"), ("panel", "Panels"), ("chair", "Sessions chaired"), ("media", "Media")]

# (title, data, note, href, publication date for ordering)
ARTICLES = [
            ("After Eighteen Novels: The Long Silence of Rabee Jaber", "ArabLit, December 2026", None,
             "https://arablit.org/2026/12/16/after-eighteen-novels-the-long-silence-of-rabee-jaber/", '2026-12-16'),
            (AR("أن تعود المدينة إلى الإنسان (2‑2)"), "When the city returns to people, part 2. Al-Jazirah, 11 December 2026, in Arabic", None, "https://www.al-jazirah.com/2026/20261211/ph1.htm", '2026-12-11'),
            (AR("جائزة الأمير عبدالعزيز بن عيّاف مدخلًا إلى سؤال الأنسنة والعلوم الإنسانية (1‑2)"), "The Prince Abdulaziz bin Ayyaf Award as a way into humanization and the humanities, part 1. Al-Jazirah, 10 December 2026, in Arabic", None, "https://www.al-jazirah.com/2026/20261210/ph1.htm", '2026-12-10'),
            (AR("العالم القادم عبر (نوافذ): في سياسات الترجمة وجغرافيا العبور"), "The world arriving through Nawafidh: on the politics of translation. Al-Jazirah cultural supplement, 20 September 2026, in Arabic", None, "https://www.al-jazirah.com/2026/20260920/cu1.htm", '2026-09-20'),
            (AR("الدراسات الثقافية: تشكّل الحقل وحدود التلقي"), "On cultural studies: the formation of the field and the limits of its reception. Al-Majalla Al-Arabiya, August 2025", None, "https://arabicmagazine.net/Arabic/articleDetails.aspx?Id=10813", '2025-08-00'),
            (AR("الترجمة وتحليق العنقاء: رحلة النصوص من رماد اللغة إلى تجدد الروح"), "Translation and the flight of the phoenix. SATA magazine, issue 3, April 2025, in Arabic (link opens the full issue)", None, "https://www.flipsnack.com/F6B5CECC5A8/%E2%80%93z9ehgdrqwd/full-view.html", '2025-04-00'),
            (AR("مقدمة كتاب «الإبل في الثقافة العربية»"), "Introduction to the book Camels in Arab Culture. King Salman Global Academy for Arabic Language", None, None, None),
]

X_ESSAYS = [
            (AR("من الفهرس المطبوع إلى البيانات المفتوحة: (نوافذ) والإنسانيات الرقمية"), "From printed index to open data: Nawafidh and the digital humanities. 5 October 2026, in Arabic", None, "https://x.com/ibalfraih/status/2107189951796335097", '2026-10-05'),
            (AR("هل يمكن إنقاذ الجامعة بإضعافها؟ تأملات في تجربة جامعة إكستر"), "Can a university be saved by weakening it? On the University of Exeter. 7 August 2026, in Arabic", None, "https://x.com/ibalfraih/status/2085683881148113124", '2026-08-07'),
            (AR("سوق العمل بوصفه حجة مضلِّلة"), "The labour market as a misleading argument. 23 April 2026, in Arabic", None, "https://x.com/ibalfraih/status/2047384740550914541", '2026-04-23'),
]

INTERVIEWS = [
            ("Writing Is Rediscovering the Tangible", "Interviewed by Ahmed Alhokail. ArabLit, October 2026", None,
             "https://arablit.org/2026/10/08/writing-is-rediscovering-the-tangible/", '2026-10-08'),
            (AR("كرسي الأدب السعودي أصدر أكثر من 100 كتاب ودراسة وترجمة"), "On the Saudi Literature Chair and its more than 100 books, studies and translations. Interviewed by Ali Al-Qahtani. Al-Jazirah cultural supplement, June 2024, in Arabic", None,
             "https://www.al-jazirah.com/2024/20240607/cm3.htm", '2024-06-07'),
]

PAGES = {}
PAGES["bio"] = ("About",
    "Associate Professor of Literary and Cultural Studies, and Dean of the College of Humanities and Social Sciences at King Saud University.",
    "\n".join([
        '    <div class="with-figure">',
        '      <div>',
        prose("An academic, translator and adviser on cultural and academic affairs. He holds an MA and a PhD from the University of Manchester in the United Kingdom."),
        prose("His research centres on contemporary Saudi literature, cultural and comparative studies, translation, and cinema and visual culture, with published research and translations in these fields."),
        prose("He is Dean of the College of Humanities and Social Sciences, and was previously its Vice Dean for Development and Quality. He heads the college’s Business Unit, supervises the Saudi Literature Chair, and founded the Arabic Literary and Cultural Studies Network (ALCSN)."),
        '      </div>',
        '      ' + (f'<figure class="shot portrait-shot"><button type="button" class="zoom" data-full="../../assets/img/portrait.png" data-caption="Ibrahim Alfraih">'
              f'<img src="../../assets/img/portrait.png" alt="Ibrahim Alfraih" loading="lazy"></button></figure>'),
        '    </div>',
        h2("Research interests"),
        '    <ul class="tags"><li>Cultural studies</li><li>Contemporary Saudi literature</li><li>Gender and the body</li><li>Translation and comparative studies</li><li>Cinema and visual culture</li></ul>',
        h2("Education"),
        sijill([
            ("2018", "PhD in Middle Eastern Studies (Arabic literary and cultural studies), University of Manchester"),
            ("2011", "MA in Arabic Studies (comparative literature), University of Manchester"),
            ("2007", "BA in Arabic Language, Imam Mohammad Ibn Saud Islamic University"),
        ]),
        h2("Appointments"),
        sijill([
            ("2026", "Dean, College of Humanities and Social Sciences, King Saud University"),
            ("2024", "Associate Professor, Department of Arabic Language and Literature"),
            ("2023", "Supervisor of the Saudi Literature Chair, and head of the college’s Business Unit"),
            ("2023 to 2026", "Vice Dean for Development and Quality, College of Humanities and Social Sciences"),
            ("2023 to 2024", "Part-time adviser, National Center for Documents and Manuscripts"),
            ("2022 to 2023", "Director, Language Training Centre, King Saud University"),
            ("2021 to 2023", "Assistant Head, Department of Arabic Language and Literature"),
            ("2019 to 2021", "Assistant Vice Dean for Development and Quality, College of Arts"),
            ("2018 to 2024", "Assistant Professor, Department of Arabic Language and Literature"),
            ("2016", "Adjunct lecturer, Middle Eastern Studies, University of Manchester"),
            ("2008 to 2018", "Teaching assistant, then lecturer, Department of Arabic Language and Literature"),
        ]),
        h2("Awards and grants"),
        sijill([
            ("2025", "First place, KAPSARC Arabic Language Award, translation track"),
            ("2024", "Excellence in Scientific Publishing, King Saud University (also in 2021)"),
            ("2024", "Research grant from the Translation Observatory"),
            ("2024", "Certified translator, experienced-practitioner track, Literature, Publishing and Translation Commission"),
            ("2023", "Sheikh Hamad Award for Translation and International Understanding, for the Arabic translation of The Rise of the Arabic Book"),
            ("2022", "Grant of the Excellence in Learning and Teaching Award, King Saud University (also in 2020)"),
            ("2017", "Excellence award, Saudi Arabian Cultural Bureau in the United Kingdom (also in 2016)"),
            ("2017", "New Scholar award, King Saud University (also in 2015)"),
        ]),
        h2("Memberships"),
        '    <ul class="tags"><li>American Comparative Literature Association (ACLA)</li><li>British Society for Middle Eastern Studies (BRISMES)</li><li>Saudi Comparative Literature Association, board member</li><li>Literature Association</li><li>Translation Association</li></ul>',
    ]))

PAGES["translations"] = ("Translations",
    "Books translated from and into English, shorter translations for the Mana and Hekmah platforms, and a translation in preparation. Arabic pieces are listed under their Arabic titles.",
    "\n".join([
        h2("In preparation"),
        '    <ul class="books">',
        book("../../", "cover-romanov", "Digital Humanities for Arabic and Islamic Studies: A Proposition for the Field",
             "Maxim Romanov. Brill. Arabic translation in preparation, under the title " + AR("الإنسانيات الرقمية للدراسات العربية والإسلامية: تصور مقترح للحقل")),
        '    </ul>',
        h2("Published books"),
        '    <ul class="books">',
        book("../../", "cover-rise", "The Rise of the Arabic Book", "Beatrice Gruendler. Arabic edition: Dar Mana, 2022",
             "Sheikh Hamad Award for Translation and International Understanding 2023"),
        book("../../", "cover-critique", "Is Critique Secular?", "Talal Asad, Wendy Brown, Judith Butler, Saba Mahmood. Arabic edition: Dar Jadawel, 2017"),
        '      <li class="book"><div class="cover"><img src="../../assets/img/cover-handicrafts.jpg" alt="Cover of the Arabic book Handicrafts" loading="lazy"></div>'
        '<div><span class="title">Handicrafts</span><span class="data">English translation of the Arabic book ' + AR("الحرف اليدوية") + '. An initiative of the Prince Mohammed bin Salman Award for Cultural Cooperation and King Abdulaziz Public Library, for the Year of Handicrafts 2025</span>'
        '<span class="note">Carrying something of Saudi cultural heritage, and the stories and craft of Saudi artisans, to readers around the world</span></div></li>',
        '    </ul>',
        '    ' + figure("../../", "gruendler", PHOTOS[1][1], "wide"),
        h2("Translations for the Mana platform"),
        thabat([
            (AR("المخطوطات العربية"), "Arabic manuscripts, by Beatrice Gruendler. April 2021", None, None),
            (AR("المحاكاة السردية بوصفها سبيلًا إلى معرفة الذات وتطويرها"), "On narrative simulation as a path to self-knowledge. March 2021", None, None),
            (AR("هل يتمحور السرد الأدبي حول الحقيقة أو المعنى؟"), "On whether literary narrative turns on truth or meaning. November 2020", None, None),
        ]),
        h2("Translations for the Hekmah platform"),
        thabat([
            (AR("الفكر الديني والعاطفة العلمانية: انقسام غير قابل للقياس"), "On religious reason and secular affect. March 2018", None, None),
            (AR("حوار مع الروائي الياباني هاروكي موراكامي"), "An interview with the Japanese novelist Haruki Murakami. August 2016", None, None),
            (AR("حوار مع صبا محمود: الحرية الدينية والأقليات والإسلام"), "An interview with Saba Mahmood on religious freedom, minorities and Islam. March 2016", None, None),
        ]),
    ]))

PAGES["research"] = ("Publications",
    "Books, book chapters and peer-reviewed articles, in English and Arabic.",
    "\n".join([
        h2("Books"),
        '    <ul class="books">',
        '      <li class="book"><div class="cover"><img src="../../assets/img/cover-saudi-cinema.jpg" alt="Cover of Saudi Cinema: Contexts and Modes" loading="lazy"></div>'
        '<div><span class="title">Saudi Cinema: Contexts and Modes</span><span class="data">Editor. King Saud University Press, in Arabic: ' + AR("السينما السعودية: السياقات والأنماط") + '</span>'
        '<span class="note">A collective volume in eight chapters; he wrote its general introduction and a chapter on the institutional transformation of Saudi cinema</span></div></li>',
        '    </ul>',
        h2("Book chapters"),
        '    <ul class="books" dir="ltr" lang="en">',
        '      <li class="book"><div class="cover"><img src="../../assets/img/cover-arab-women-revolutionaries.jpg" alt="" loading="lazy"></div><div><span class="title">Troubling Gender in Contemporary Saudi Women’s Fiction: Ambiguity, Embodiment, and Resistance</span><span class="data">In Radical Voices of Change: Contemporary Arab Women Revolutionaries, edited by Raad Khair Allah, 2026</span></div></li>',
        '      <li class="book"><div class="cover"><img src="../../assets/img/cover-necessary-travel.jpg" alt="" loading="lazy"></div><div><span class="title">Blurring the Boundaries of History and Fiction: Re-imagining the Past and Re-defining the Present through the Lens of Saudi Women Novelists</span><span class="data">With Zahia Salhi. In Necessary Travel: New Area Studies and Canada in Comparative Perspective, edited by Susan Hodgett and Patrick James, 2018</span></div></li>',
        '    </ul>',
        h2("Peer-reviewed articles in English"),
        thabat([
            ("Writing the Body: Gender and Identity in Rajaa Alem’s Khatam", "With Hessa Almufarih. Contemporary Women’s Writing, 2026", None,
             "https://academic.oup.com/cww/article-abstract/doi/10.1093/cww/vpag007/8756884"),
            ("Exploring the Metaphors of the Body in the Novels of Rajaa Alem: Special Focus on Khātam and Ḥubbā", "With Hessa Almufarih. British Journal of Middle Eastern Studies, 2024", None,
             "https://www.tandfonline.com/doi/abs/10.1080/13530194.2023.2215186"),
            ("Sexuality and the Politics of the Body in Zainab Hifni’s Features", "With Zahia Salhi. Journal of Gender Studies, 2022", None,
             "https://www.tandfonline.com/doi/abs/10.1080/09589236.2020.1799766"),
        ]),
        h2("Peer-reviewed articles in Arabic"),
        thabat([
            ("Untranslatable: a comparative study of the approaches taken in Arabists’ English translations of al-Hariri’s Maqamat", "Journal of Human Sciences, University of Hail, issue 21, vol. 1, March 2024, pp. 193 to 204", None, None),
            ("The creative self facing the pandemic: Covid-19 in a selection of Arabic novels", "Annals of the Faculty of Arabic Language in Girga, Al-Azhar University, issue 26, 2022", None, None),
            ("Review of Beatrice Gruendler’s The Rise of the Arabic Book", "Al-Markaz: Majallat al-Dirasat al-Arabiyya, 2022, pp. 250 to 256", None, None),
        ]),
        h2("In preparation"),
        thabat([
            ("Ghostwriting: The Hidden Author and the Making of Voice in the Modern Age", "Authored book, in Arabic", None, None),
            ("Medical Humanities at the Intersection of Arts and Culture: Arabic and Islamic Perspectives", "Co-edited volume", None, None),
        ]),
        prose('<a href="https://scholar.google.com/citations?user=lIjFvCMAAAAJ">His Google Scholar page</a>'),
    ]))

PAGES["talks"] = ("Audio and Video",
    "",
    "\n".join([
        '    <ul class="videos">',
        "\n".join(video(*v) for v in VIDEOS),
        '    </ul>',
        thabat([
            ("Language as a bridge between cultures, with Imtinan Al-Smadi, on translation", "Radio of the Jordan Academy of Arabic, June 2024. In Arabic", None, "https://facebook.com/share/v/LBGLWM1GbpgxHaCQ/"),
            ("Tajwal: 66 years of the College of Humanities and Social Sciences", "Jeddah Radio, May 2024 (clip on the station’s X account). In Arabic", None, "https://x.com/Jeddah_Radio/status/1788222808645910830"),
            ("Bahw Al-Jamiah podcast, part 1: technology in education and his field", "March 2023. In Arabic", None, "https://on.soundcloud.com/MMxPDU8ZhF"),
            ("Bahw Al-Jamiah podcast, part 2: translation", "March 2023. In Arabic", None, "https://soundcloud.com/maher-team/cr8xgjo3ejgy"),
        ]),
        h2("Record of talks"),
        '    <div class="filter" role="group" aria-label="Filter talks">'
        + "".join('<button type="button" data-filter="%s" aria-pressed="%s">%s</button>' % (k, "true" if k == "all" else "false", n) for k, n in KINDS)
        + '<span class="count" aria-live="polite"></span></div>',
        sijill(TALKS, "talks"),
        h2("Photos"),
        '    <div class="gallery">' + "".join(figure("../../", n, c) for n, c in PHOTOS[2:]) + '</div>',
    ]))

PAGES["articles"] = ("Essays and Interviews",
    "Essays he wrote and press interviews with him. Arabic pieces are listed under their Arabic titles.",
    "\n".join([
        h2("Essays"),
        thabat([r[:4] for r in ARTICLES]),
        h2("Essays on X"),
        thabat([r[:4] for r in X_ESSAYS]),
        h2("Interviews"),
        thabat([r[:4] for r in INTERVIEWS]),
    ]))

PAGES["projects"] = ("Projects",
    "A research chair, a scholarly network, and editorial work in peer-reviewed journals.",
    "\n".join([
        h2("Saudi Literature Chair"),
        prose("A research chair at King Saud University devoted to Saudi literature and its study. He has supervised it since 2023, and the chair has issued more than 100 books, studies and translations."),
        prose('<a href="https://saudi-literature.com">saudi-literature.com</a>'),
        h2("ALCSN"),
        prose("The Arabic Literary and Cultural Studies Network, which he founded in 2026. He is editor-in-chief of its newsletter, published in Arabic and English."),
        prose('<a href="https://alcsn.substack.com">alcsn.substack.com</a>'),
        h2("Editorial work"),
        sijill([
            ("2026", "Project lead for founding the Journal of Arabian Heritage Studies, a partnership between the Ministry of Culture, King Saud University and Wiley"),
            ("2026", "Editorial board member, International Journal of Educational Development and Academic Leadership, King Abdulaziz University"),
            ("2026", "Advisory board member, Journal of Cultural and Anthropological Studies"),
            ("2024", "Editorial board member, Tajseer journal, Ibn Khaldon Center for Humanities and Social Sciences, Qatar University"),
            ("2022", "Founder and editor-in-chief of the newsletter Siyaq, Saudi Comparative Literature Association"),
        ]),
        h2("Modern Saudi Narrative Group"),
        prose("A research group he founded at King Saud University, where he is principal investigator."),
        h2("Projects he led"),
        sijill([
            ("2025", "Advisory services for establishing and running a peer-reviewed journal in cultural studies, for the Ministry of Culture"),
            ("2024", "A study of the characteristics of Saudi film, for the Film Commission"),
            ("2024", "Diploma in Arabic proofreading, for the King Salman Global Academy for Arabic Language"),
            ("2023", "Developing the unified reference for Arabic calligraphy standards and the licensing curriculum, for the Ministry of Culture"),
            ("2023", "Cultural research studies, for the Ministry of Culture"),
        ]),
    ]))

PAGES["contact"] = ("Contact",
    "For academic invitations, lectures, and translation and publishing enquiries.",
    "\n".join([
        sijill([
            ("Email", '<a href="mailto:ialfraih@ksu.edu.sa">' + ar.icon("mail") + 'ialfraih@ksu.edu.sa</a>'),
            ("X", '<a href="https://x.com/ibalfraih">' + ar.icon("x") + '@ibalfraih</a>'),
            ("LinkedIn", '<a href="https://www.linkedin.com/in/ibalfraih">' + ar.icon("linkedin") + 'linkedin.com/in/ibalfraih</a>'),
            ("Scholar", '<a href="https://scholar.google.com/citations?user=lIjFvCMAAAAJ">' + ar.icon("scholar") + 'Google Scholar</a>'),
            ("ORCID", '<a href="https://orcid.org/0000-0002-1049-971X">' + ar.icon("orcid") + '0000-0002-1049-971X</a>'),
            ("ResearchGate", '<a href="https://www.researchgate.net/profile/Ibrahim-Alfraih-3">' + ar.icon("researchgate") + 'ResearchGate</a>'),
            ("Web of Science", '<a href="https://www.webofscience.com/wos/author/record/AFQ-8548-2022">' + ar.icon("wos") + 'AFQ-8548-2022</a>'),
            ("Newsletter", '<a href="https://alcsn.substack.com">' + ar.icon("substack") + 'alcsn.substack.com</a>'),
        ], "contact"),
    ]))

if ar.POSTS:
    items = "\n".join(
        f'      <li><a href="../../blog/{x["slug"]}/" lang="ar" dir="rtl"><span class="date">{x["date"]}</span><span class="title">{x["title"]}</span>'
        + (f'<span class="sub">{x["subtitle"]}</span>' if x["subtitle"] else "") + '</a></li>' for x in ar.POSTS)
    blog_body = f'    <ul class="posts">\n{items}\n    </ul>'
else:
    blog_body = '    <p class="empty">No essays have been published yet.</p>'
PAGES["blog"] = ("Blog", "General essays by Ibrahim Alfraih. They are written and published in Arabic.", blog_body)


EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
KIND_ONE = {"paper": "Paper", "lecture": "Lecture", "panel": "Panel", "chair": "Session chaired", "media": "Media"}


def en_date(iso):
    y, m, d = iso.split("-")
    return (f"{int(d)} " if d != "00" else "") + f"{EN_MONTHS[int(m) - 1]} {y}"


LATEST = ar.collect_latest(
    [dict(p, title=AR(p["title"]), date=en_date(p["sort"])) for p in ar.POSTS],
    [(ARTICLES, "Essay"), (X_ESSAYS, "Essay on X"), (INTERVIEWS, "Interview")], TALKS, KIND_ONE, EN_MONTHS,
    "", lambda p: f'../blog/{p["slug"]}/', "Blog", en_date)


def _rel(h):
    if h.startswith("http") or h.startswith("../"):
        return "../" + h if h.startswith("../") else h
    return "../" + h


PAGES["latest"] = ("Latest additions", "Everything added to the site, newest first.",
    '    <ul class="thabat latest-all">\n' + "\n".join(
        f'      <li>\n        <span class="cat">{x["cat"]}</span>\n        <span class="title"><a href="{_rel(x["href"])}">{x["title"]}</a></span>\n        <span class="data">{x["date"]}</span>\n      </li>'
        for x in LATEST) + "\n    </ul>")


def home():
    nav = "\n".join(f'      <li><a href="{s}/">{n}</a></li>' for s, n in NAV)
    lem = lambda href, text: f'<a class="lemma" href="{href}">{text}</a>'
    matn = ("Ibrahim Alfraih is an " + lem("bio/", "academic") + ", a " + lem("translations/", "translator")
            + " and an adviser on cultural and academic affairs. He works on " + lem("research/", "contemporary Saudi literature")
            + ", cultural and comparative studies, translation and cinema. He supervises the " + lem("https://saudi-literature.com", "Saudi Literature Chair")
            + " at King Saud University and founded the Arabic Literary and Cultural Studies Network, " + lem("https://alcsn.substack.com", "ALCSN")
            + ". He " + lem("talks/", "speaks") + " at conferences and seminars, and his "
            + lem("articles/", "essays and interviews") + " appear in the press.")
    news = [("brussels", "September 2026", "Paper at the ESPRit conference on periodicals and the world, Brussels"),
            ("kapsarc", "December 2025", "First place, KAPSARC Arabic Language Award, translation track"),
            ("philosophy", "December 2025", "Riyadh International Philosophy Conference")]
    cards = "\n".join(
        f'        <li><a class="print" href="talks/"><img src="../assets/img/{n}.jpg" alt="" loading="lazy"><span class="date">{d}</span><span class="title">{x}</span></a></li>'
        for n, d, x in news)
    stack = [PHOTOS[0], PHOTOS[1], PHOTOS[2], PHOTOS[4], PHOTOS[6]]
    prints = "\n".join(
        f'          <button type="button" class="print" data-pos="{k}"><img src="../assets/img/{n}.jpg" alt="{c}"><span class="cap">{c}</span></button>'
        for k, (n, c) in enumerate(stack))
    fihris = "\n".join(
        f'        <li><a href="{s}/"><span class="dot" aria-hidden="true"></span><span class="name">{n}</span><span class="what">{WHAT[s]}</span></a></li>'
        for s, n in NAV)
    latest = ""
    if ar.POSTS:
        x = ar.POSTS[0]
        sub = f'<span class="sub">{x["subtitle"]}</span>' if x["subtitle"] else ""
        latest = f"""    <section class="from-blog">
      <h2>From the blog</h2>
      <a class="post-card" href="../blog/{x["slug"]}/"><span class="date">In Arabic</span><span class="title" lang="ar" dir="rtl">{x["title"]}</span>
        <span class="excerpt">His latest essay, published in Arabic.</span><span class="go">Read the essay</span></a>
    </section>

"""
    main = f"""    <div class="title-page">
      <div class="title-text">
        <h1 class="identity rotating" aria-label="Literature, Criticism, Identity, Heritage, Cinema, the Arts, Writing, Translation, Cultural Studies, Comparative Studies, Digital Humanities"><span class="pairs" aria-hidden="true"><span class="pair is-on"><b>Literature</b> <i>∵</i> <b>Criticism</b></span><span class="pair"><b>Identity</b> <i>∵</i> <b>Heritage</b></span><span class="pair"><b>Cinema</b> <i>∵</i> <b>the Arts</b></span><span class="pair"><b>Writing</b> <i>∵</i> <b>Translation</b></span><span class="pair"><b>Cultural Studies</b><i class="stack">∵</i><b>Comparative Studies</b><i class="stack">∵</i><b>Digital Humanities</b></span></span></h1>
      </div>
      <div class="prints-wrap">
        <div class="prints" aria-label="Photos">
{prints}
        </div>
        <p class="prints-hint">Click the photo to see the next one</p>
      </div>
    </div>

{ar.latest_section(LATEST[:9], "Latest additions", "Latest additions", "latest/", "View all", "Previous", "Next", "←", "→", "Latest additions")}
    <div class="safha">
      <div class="matn"><p>{matn}</p></div>
      <ol class="fihris">
{fihris}
      </ol>
    </div>

    <section class="rows">
      <a class="row" href="translations/">
        <span class="cover"><img src="../assets/img/cover-rise.jpg" alt="Cover of the Arabic edition of The Rise of the Arabic Book" loading="lazy"></span>
        <span class="row-text"><h2>The Rise of the Arabic Book</h2>
        <p>His Arabic translation of Beatrice Gruendler’s book, published by Dar Mana in 2022.</p>
        <p class="note">Sheikh Hamad Award for Translation and International Understanding 2023, and first place in the KAPSARC Arabic Language Award 2025.</p></span>
      </a>
      <a class="row" href="translations/">
        <span class="cover"><img src="../assets/img/cover-critique.jpg" alt="Cover of the Arabic edition of Is Critique Secular?" loading="lazy"></span>
        <span class="row-text"><h2>Is Critique Secular?</h2>
        <p>His Arabic translation of the book by Talal Asad, Wendy Brown, Judith Butler and Saba Mahmood, published by Dar Jadawel in 2017.</p></span>
      </a>
    </section>

{latest}    <section class="memories">
      <h2>Photographs</h2>
      <ul>
        <li><figure class="print"><button type="button" class="zoom" data-full="../assets/img/wing.jpg" data-caption="On the flight home, April 2020"><img src="../assets/img/wing.jpg" alt="An aircraft wing above the clouds at sunset" loading="lazy"></button>
          <figcaption><span class="date">April 2020</span><p class="story">From the aircraft window on his final flight home, after long years abroad.</p></figcaption></figure></li>
        <li><figure class="print"><button type="button" class="zoom" data-full="../assets/img/krumlov.jpg" data-caption="A village in South Bohemia at sunset"><img src="../assets/img/krumlov.jpg" alt="A riverside village in the south of the Czech Republic at sunset" loading="lazy"></button>
          <figcaption><span class="date">Southern Czech Republic</span><p class="story">Taken in a riverside village at sunset. What held him, along with the sunset, was a couple sitting on the riverbank.</p></figcaption></figure></li>
      </ul>
    </section>

    <section class="news">
      <h2>Recent talks</h2>
      <ul>
{cards}
      </ul>
      <p class="more"><a href="talks/">All talks and recorded interviews</a></p>
    </section>"""
    return shell("../", "Ibrahim Alfraih", LOGO.format(home="./", base="../"),
                 f'<ul class="sections">\n{nav}\n      <li><a class="lang" href="../" lang="ar" dir="rtl">العربية</a></li>\n    </ul>', main, body_class="home", ar_href="../")


os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(home())
print("built en home")
for slug, (title, lead, body) in PAGES.items():
    d = os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(slug, title, lead, body))
    print("built en", slug)
