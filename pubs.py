# بيانات الكتب والأبحاث في مكان واحد: منها تُبنى صفحة «كتب وأبحاث» بالعربية والإنجليزية،
# وصفحة لكل بحث فيها وسوم Google Scholar وصيغ الاستشهاد (APA وChicago وBibTeX).
#
# لإضافة بحث: انسخ عنصرًا من القائمة وعدّل حقوله. المؤلفون بالترتيب المنشور، كل واحد (الاسم، اسم العائلة).
# الحقل abstract اختياري، ويحسن ملؤه بملخص البحث لأن Google Scholar يفضّل الصفحات التي فيها ملخص.

import html
import re

SITE = "https://ibrahimalfraih.com"

PUBS = [
    # ── أبحاث محكمة بالإنجليزية ──
    dict(slug="writing-the-body-khatam", kind="article", lang="en", section="article-en",
         title="Writing the Body: Gender and Identity in Raja Alem’s Khatam",
         apa_title="Writing the body: Gender and identity in Raja Alem’s <i>Khatam</i>",
         authors=[("Ibrahim", "Alfraih"), ("Hessa", "Almufarih")],
         year="2026", date="2026/08/08", journal="Contemporary Women’s Writing", volume="20",
         doi="10.1093/cww/vpag007", publisher="Oxford University Press",
         url="https://academic.oup.com/cww/article-abstract/doi/10.1093/cww/vpag007/8756884",
         ar_title="كتابة الجسد: الجندر والهوية في رواية «خاتم» لرجاء عالم"),
    dict(slug="metaphors-of-the-body-rajaa-alem", kind="article", lang="en", section="article-en",
         title="Exploring the Metaphors of the Body in the Novels of Rajaa Alem: Special Focus on Khātam and Ḥubbā",
         apa_title="Exploring the metaphors of the body in the novels of Rajaa Alem: Special focus on <i>Khātam</i> and <i>Ḥubbā</i>",
         authors=[("Ibrahim Abdulrahman", "Alfraih"), ("Hessa", "Almufarih")],
         year="2024", date="2024/10/19", journal="British Journal of Middle Eastern Studies", volume="51", issue="5", pages="1163–1186",
         doi="10.1080/13530194.2023.2215186", publisher="Taylor & Francis",
         url="https://www.tandfonline.com/doi/abs/10.1080/13530194.2023.2215186",
         ar_title="استكشاف استعارات الجسد في روايات رجاء عالم: «خاتم» و«حبى» أنموذجًا"),
    dict(slug="sexuality-politics-body-zainab-hifni", kind="article", lang="en", section="article-en",
         title="Sexuality and the Politics of the Body in Zainab Hifni’s Features",
         apa_title="Sexuality and the politics of the body in Zainab Hifni’s <i>Features</i>",
         authors=[("Zahia Smail", "Salhi"), ("Ibrahim", "Alfraih")],
         year="2020", date="2020/07/30", journal="Journal of Gender Studies", volume="29", issue="8", pages="911–925",
         doi="10.1080/09589236.2020.1799766", publisher="Taylor & Francis",
         url="https://www.tandfonline.com/doi/abs/10.1080/09589236.2020.1799766",
         ar_title="الجنسانية وسياسات الجسد في رواية «ملامح» لزينب حفني"),

    # ── فصول في كتب ──
    dict(slug="troubling-gender-saudi-womens-fiction", kind="chapter", lang="en", section="chapter",
         title="Troubling Gender in Contemporary Saudi Women’s Fiction: Ambiguity, Embodiment, and Resistance",
         apa_title="Troubling gender in contemporary Saudi women’s fiction: Ambiguity, embodiment, and resistance", apa_book="Contemporary Arab women revolutionaries: Radical traditions",
         authors=[("Ibrahim", "Alfraih")],
         year="2026", book="Contemporary Arab Women Revolutionaries: Radical Traditions", editors=[("Raad", "Khair Allah")],
         publisher="Routledge", place="London", isbn="9781041123026", cover="cover-arab-women-revolutionaries",
         url="https://www.routledge.com/Contemporary-Arab-Women-Revolutionaries-Radical-Traditions/KhairAllah/p/book/9781041123026"),
    dict(slug="blurring-boundaries-history-fiction", kind="chapter", lang="en", section="chapter",
         title="Blurring the Boundaries of History and Fiction: Re-imagining the Past and Re-defining the Present through the Lens of Saudi Women Novelists",
         apa_title="Blurring the boundaries of history and fiction: Re-imagining the past and re-defining the present through the lens of Saudi women novelists", apa_book="Necessary travel: New area studies and Canada in comparative perspective",
         authors=[("Ibrahim", "Alfraih"), ("Zahia Smail", "Salhi")],
         year="2018", book="Necessary Travel: New Area Studies and Canada in Comparative Perspective", editors=[("Susan", "Hodgett"), ("Patrick", "James")],
         publisher="Lexington Books", place="Lanham, MD", isbn="9781498545143", cover="cover-necessary-travel"),

    # ── أبحاث محكمة بالعربية ──
    dict(slug="asiy-ala-al-tarjama-maqamat-al-hariri", kind="article", lang="ar", section="article-ar",
         title="عصيّ على الترجمة: دراسة مقارنة لمناهج ترجمات المستعربين الإنجليزية لمقامات الحريري",
         authors=[("إبراهيم", "الفريح")],
         year="2024", date="2024/03", journal="مجلة العلوم الإنسانية، جامعة حائل", volume="1", issue="21", pages="193–204",
         publisher="جامعة حائل", month="مارس",
         en_title="Untranslatable: a comparative study of the approaches taken in Arabists’ English translations of al-Hariri’s Maqamat",
         en_journal="Journal of Human Sciences, University of Hail"),
    dict(slug="al-dhat-al-mubdia-jaihat-korona", kind="article", lang="ar", section="article-ar",
         title="الذات المبدعة في مواجهة الجائحة: تجليات جائحة كورونا في نماذج روائية عربية",
         authors=[("إبراهيم", "الفريح")],
         year="2022", journal="حولية كلية اللغة العربية بجرجا، جامعة الأزهر", issue="26", publisher="جامعة الأزهر",
         en_title="The creative self facing the pandemic: Covid-19 in a selection of Arabic novels",
         en_journal="Annals of the Faculty of Arabic Language in Girga, Al-Azhar University"),
    dict(slug="review-rise-of-the-arabic-book", kind="article", lang="ar", section="article-ar",
         title="مراجعة علمية لكتاب The Rise of the Arabic Book لبياتريس غروندلر",
         authors=[("إبراهيم", "الفريح")],
         year="2022", journal="المركز: مجلة الدراسات العربية", pages="250–256",
         en_title="Review of Beatrice Gruendler’s The Rise of the Arabic Book",
         en_journal="Al-Markaz: Majallat al-Dirasat al-Arabiyya"),
]

def esc(s):
    return html.escape(s or "", quote=True)


def _initials(given):
    return " ".join(p[0] + "." for p in re.split(r"[\s-]+", given) if p)


def _join(names, last_sep):
    if len(names) <= 1:
        return "".join(names)
    if len(names) == 2:
        return names[0] + last_sep + names[1]
    return ", ".join(names[:-1]) + "," + last_sep + names[-1]


def _pages_short(p):
    a, _, b = p.partition("–")
    if b and len(a) == len(b):
        i = 0
        while i < len(a) - 2 and a[i] == b[i]:
            i += 1
        b = b[i:]
    return a + ("–" + b if b else "")


# ── الصيغ الإنجليزية ──
def apa_en(p):
    au = [f"{f}, {_initials(g)}" for g, f in p["authors"]]
    au = au[0] if len(au) == 1 else ", ".join(au[:-1]) + ", & " + au[-1]
    out = f"{esc(au)} ({p['year']}). "
    if p["kind"] == "article":
        out += f"{p.get('apa_title') or esc(p['title'])}. <i>{esc(p['journal'])}</i>"
        if p.get("volume"):
            out += f", <i>{p['volume']}</i>"
            if p.get("issue"):
                out += f"({p['issue']})"
        if p.get("pages"):
            out += f", {p['pages']}"
        out += "."
    else:
        eds = [f"{_initials(g)} {f}" for g, f in p["editors"]]
        eds = " & ".join(eds) if len(eds) == 2 else ", ".join(eds)
        out += f"{p.get('apa_title') or esc(p['title'])}. In {esc(eds)} (Ed{'s' if len(p['editors']) > 1 else ''}.), <i>{esc(p.get('apa_book') or p['book'])}</i>"
        out += f" (pp. {p['pages']})." if p.get("pages") else "."
        out += f" {esc(p['publisher'])}."
    if p.get("doi"):
        out += f" https://doi.org/{p['doi']}"
    return out


def chicago_en(p):
    names = []
    for k, (g, f) in enumerate(p["authors"]):
        names.append(f"{f}, {g}" if k == 0 else f"{g} {f}")
    out = esc(names[0] if len(names) == 1 else (names[0] + ", and " + names[1] if len(names) == 2 else ", ".join(names[:-1]) + ", and " + names[-1])) + ". "
    out += f"“{esc(p['title'])}.” "
    if p["kind"] == "article":
        out += f"<i>{esc(p['journal'])}</i>"
        if p.get("volume"):
            out += f" {p['volume']}"
        if p.get("issue"):
            out += f", no. {p['issue']}"
        out += f" ({p['year']})"
        out += f": {_pages_short(p['pages'])}." if p.get("pages") else "."
    else:
        eds = _join([f"{g} {f}" for g, f in p["editors"]], " and ")
        out += f"In <i>{esc(p['book'])}</i>, edited by {esc(eds)}"
        out += f", {p['pages']}. " if p.get("pages") else ". "
        out += f"{esc(p['place'])}: {esc(p['publisher'])}, {p['year']}."
    if p.get("doi"):
        out += f" https://doi.org/{p['doi']}."
    return out


# ── الصيغ العربية ──
def apa_ar(p):
    au = "، و".join(f"{f}، {g}" for g, f in p["authors"])
    out = f"{esc(au)}. ({p['year']}). {esc(p['title'])}. <i>{esc(p['journal'])}</i>"
    if p.get("volume"):
        out += f"، <i>{p['volume']}</i>"
        if p.get("issue"):
            out += f"({p['issue']})"
    elif p.get("issue"):
        out += f"، ع{p['issue']}"
    if p.get("pages"):
        out += f"، {p['pages']}"
    return out + "."


def chicago_ar(p):
    au = "، و".join((f"{f}، {g}" if k == 0 else f"{g} {f}") for k, (g, f) in enumerate(p["authors"]))
    out = f"{esc(au)}. «{esc(p['title'])}». <i>{esc(p['journal'])}</i>"
    if p.get("volume"):
        out += f"، مج {p['volume']}"
    if p.get("issue"):
        out += f"، ع {p['issue']}"
    when = (p.get("month", "") + " " + p["year"]).strip()
    out += f" ({when})"
    out += f": {p['pages']}." if p.get("pages") else "."
    return out


def bibtex(p):
    key = re.sub(r"\W", "", p["authors"][0][1].lower()) if p["lang"] == "en" else "alfraih"
    key += p["year"] + re.sub(r"[^a-z]", "", p["slug"].split("-")[0])
    f = [("author", " and ".join(f"{fa}, {g}" for g, fa in p["authors"])), ("title", "{" + p["title"] + "}")]
    if p["kind"] == "article":
        f += [("journal", p["journal"]), ("volume", p.get("volume")), ("number", p.get("issue")),
              ("pages", (p.get("pages") or "").replace("–", "--"))]
    else:
        f += [("booktitle", p["book"]), ("editor", " and ".join(f"{fa}, {g}" for g, fa in p["editors"])),
              ("publisher", p["publisher"]), ("address", p.get("place")), ("pages", (p.get("pages") or "").replace("–", "--"))]
    f += [("year", p["year"]), ("doi", p.get("doi")), ("language", "arabic" if p["lang"] == "ar" else None)]
    typ = "article" if p["kind"] == "article" else "incollection"
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f if v)
    return f"@{typ}{{{key},\n{body}\n}}"


def formats(p):
    if p["lang"] == "en":
        return apa_en(p), chicago_en(p), bibtex(p)
    return apa_ar(p), chicago_ar(p), bibtex(p)


def cite_box(p, ui="ar"):
    apa, chi, bib = formats(p)
    t = {"ar": ("استشهد بهذا", "نسخ", "نُسخ"), "en": ("Cite this", "Copy", "Copied")}[ui]
    d = ' dir="ltr" lang="en"' if p["lang"] == "en" else ' dir="rtl" lang="ar"'

    def row(name, body, pre=False):
        inner = f"<pre>{esc(body)}</pre>" if pre else f"<p{d}>{body}</p>"
        return (f'<div class="cite-row"><span class="cite-fmt" dir="ltr">{name}</span>{inner}'
                f'<button type="button" class="cite-copy" data-done="{t[2]}">{t[1]}</button></div>')
    return (f'<details class="cite"><summary>{t[0]}</summary><div class="cite-body">'
            + row("APA", apa) + row("Chicago", chi) + row("BibTeX", bib, True) + "</div></details>")


def scholar_meta(p, page_url):
    m = [("citation_title", p["title"])]
    m += [("citation_author", f"{f}, {g}") for g, f in p["authors"]]
    m.append(("citation_publication_date", p.get("date") or p["year"]))
    if p["kind"] == "article":
        m.append(("citation_journal_title", p["journal"]))
        m += [("citation_volume", p.get("volume")), ("citation_issue", p.get("issue"))]
    else:
        m.append(("citation_inbook_title", p["book"]))
        m += [("citation_editor", f"{f}, {g}") for g, f in p["editors"]]
        m.append(("citation_isbn", p.get("isbn")))
    if p.get("pages"):
        a, _, b = p["pages"].partition("–")
        m += [("citation_firstpage", a), ("citation_lastpage", b)]
    m += [("citation_doi", p.get("doi")), ("citation_publisher", p.get("publisher")),
          ("citation_language", p["lang"]), ("citation_abstract_html_url", page_url)]
    if p.get("abstract"):
        m.append(("citation_abstract", re.sub(r"<[^>]+>", "", p["abstract"])))
    return "\n".join(f'<meta name="{k}" content="{esc(v)}">' for k, v in m if v)


def by_section(sec):
    return [p for p in PUBS if p["section"] == sec]


def data_line(p, ui="ar", coauthors=True):
    """السطر الوصفي تحت العنوان في القوائم."""
    if p["lang"] == "en":
        others = [f"{g} {f}" for g, f in p["authors"] if f != "Alfraih"]
        w = ("With " + " and ".join(others) + ". ") if (others and coauthors) else ""
        if p["kind"] == "article":
            return f"{w}{p['journal']}, {p['year']}"
        eds = " and ".join(f"{g} {f}" for g, f in p["editors"])
        return f"{w}In {p['book']}, edited by {eds}. {p['publisher']}, {p['year']}"
    if ui == "en":
        bits = [p["en_journal"]]
        if p.get("issue"):
            bits.append(f"issue {p['issue']}")
        if p.get("volume"):
            bits.append(f"vol. {p['volume']}")
        bits.append(((p.get("month") and {"مارس": "March"}.get(p["month"], "") + " ") or "") + p["year"])
        if p.get("pages"):
            bits.append("pp. " + p["pages"])
        return ", ".join(bits)
    bits = [p["journal"]]
    if p.get("issue"):
        bits.append(f"العدد {p['issue']}")
    if p.get("volume"):
        bits.append(f"المجلد {p['volume']}")
    bits.append((p.get("month", "") + " " + p["year"]).strip())
    if p.get("pages"):
        a, _, b = p["pages"].partition("–")
        bits.append(f"ص {a} إلى {b}")
    return "، ".join(bits)


KIND_LABEL = {"ar": {"article": "بحث محكّم", "chapter": "فصل في كتاب"}, "en": {"article": "Peer-reviewed article", "chapter": "Book chapter"}}


def pub_list(items, ui="ar", base=""):
    """قائمة الأبحاث في صفحة «كتب وأبحاث»؛ العنوان يفتح صفحة البحث، وتحته زر الاستشهاد."""
    out = []
    for p in items:
        d = ' dir="ltr" lang="en"' if p["lang"] == "en" else ""
        title = p["title"] if (ui == p["lang"] or ui == "ar") else p.get("en_title", p["title"])
        link = f'<a href="{base}{p["slug"]}/">{esc(title)}</a>'
        if p.get("cover"):
            out.append(f'      <li class="book"{d}><div class="cover"><img src="{base}../{"../" if ui == "en" else ""}assets/img/{p["cover"]}.jpg" alt="" loading="lazy"></div>'
                       f'<div><span class="title">{link}</span><span class="data">{esc(data_line(p, ui))}</span>{cite_box(p, ui)}</div></li>')
        else:
            out.append(f'      <li{d}>\n        <span class="title">{link}</span>\n        <span class="data">{esc(data_line(p, ui))}</span>\n        {cite_box(p, ui)}\n      </li>')
    cls = "books" if items and items[0].get("cover") else "thabat"
    return f'    <ul class="{cls}">\n' + "\n".join(out) + "\n    </ul>"


def item_main(p, ui="ar"):
    L = KIND_LABEL[ui][p["kind"]]
    d = ' dir="ltr" lang="en"' if p["lang"] == "en" else ' dir="rtl" lang="ar"'
    if p["lang"] == "en":
        authors = ", ".join(f"{g} {f}" for g, f in p["authors"])
    else:
        authors = "، ".join(f"{g} {f}" for g, f in p["authors"])
    links = []
    if p.get("url"):
        links.append(f'<a href="{esc(p["url"])}">{"الصفحة عند الناشر" if ui == "ar" else "Publisher’s page"}</a>')
    if p.get("doi"):
        links.append(f'<a href="https://doi.org/{esc(p["doi"])}" dir="ltr">doi:{esc(p["doi"])}</a>')
    trans = ""
    if ui == "ar" and p.get("ar_title"):
        trans = f'\n      <p class="pub-trans">{esc(p["ar_title"])}</p>'
    if ui == "en" and p.get("en_title"):
        trans = f'\n      <p class="pub-trans">{esc(p["en_title"])}</p>'
    cover = ""
    if p.get("cover"):
        cover = f'<div class="pub-cover"><img src="../../{"../" if ui == "en" else ""}assets/img/{p["cover"]}.jpg" alt=""></div>'
    abstract = ""
    if p.get("abstract"):
        abstract = f'\n    <section class="pub-abstract"><h2>{"الملخص" if ui == "ar" else "Abstract"}</h2><p{d}>{p["abstract"]}</p></section>'
    box = cite_box(p, ui).replace('<details class="cite">', '<details class="cite" open>')
    back = ("كتب وأبحاث", "../") if ui == "ar" else ("Publications", "../")
    return f"""    <div class="page-head pub-head">
      <p class="post-series">{L}</p>
      <h1{d}>{esc(p["title"])}</h1>{trans}
      <p class="lead"{d}>{esc(authors)}</p>
    </div>
    <div class="pub-body">
      {cover}<p class="pub-data"{d}>{esc(data_line(p, ui, False))}</p>
      <p class="pub-links">{" · ".join(links)}</p>
    </div>{abstract}
    {box}
    <nav class="post-foot"><a href="{back[1]}">{back[0]}</a></nav>"""
