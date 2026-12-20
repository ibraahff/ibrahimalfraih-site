"""خطوة أخيرة بعد بناء الصفحات (تُستدعى من build.py وbuild_en.py):
- بطاقات المعاينة عند المشاركة (Open Graph وTwitter) ورابط canonical لكل صفحة،
- رابط البحث في الترويسة،
- فهرس البحث search/index.json وen/search/index.json،
- خريطة الموقع sitemap.xml.
تعمل على الصفحات المبنية نفسها، فتصلح كل صفحة جديدة دون تعديل."""
import html
import json
import os
import re

SITE = "https://ibrahimalfraih.com"
DEFAULT_IMG = "assets/img/og-default.jpg"
AR_DESC = "الموقع الشخصي للدكتور إبراهيم الفريح، أستاذ الدراسات الأدبية والثقافية المشارك وعميد كلية العلوم الإنسانية والاجتماعية بجامعة الملك سعود."
EN_DESC = "Personal site of Dr. Ibrahim Alfraih, Associate Professor of Literary and Cultural Studies and Dean of the College of Humanities and Social Sciences, King Saud University."
SEARCH_ICON = ('<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
               '<path d="M12.6 12.6 17 17" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')
SKIP_INDEX = {"", "en/", "latest/", "en/latest/", "search/", "en/search/", "projects/", "en/projects/"}


def text(s):
    s = re.sub(r"<(script|style|svg|details)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def pages(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if not d.startswith((".", "_")) and d not in ("assets", "posts", "content")]
        if "index.html" in fn:
            rel = os.path.relpath(dp, root).replace(os.sep, "/")
            yield ("" if rel == "." else rel + "/"), os.path.join(dp, "index.html")


def og_block(path, doc):
    en = path.startswith("en/")
    title = text(re.search(r"<title>(.*?)</title>", doc, re.S).group(1))
    title = re.sub(r" \| (إبراهيم الفريح|Ibrahim Alfraih)$", "", title)
    lead = re.search(r'<p class="lead"[^>]*>(.*?)</p>', doc, re.S)
    desc = text(lead.group(1)) if lead else ""
    if not desc:
        art = re.search(r'<article class="post">(.*?)</article>', doc, re.S)
        if art:
            desc = text(art.group(1))[:180].rsplit(" ", 1)[0] + "…"
    desc = desc or (EN_DESC if en else AR_DESC)
    cover = re.search(r'<figure class="post-cover"><img src="(?:\.\./)*([^"]+)"', doc)
    img = cover.group(1) if cover else DEFAULT_IMG
    kind = "article" if re.match(r"(en/)?(blog|research)/[^/]+/$", path) else "website"
    url = f"{SITE}/{path}"
    e = lambda s: html.escape(s, quote=True)
    tags = [
        f'<link rel="canonical" href="{url}">',
        f'<meta property="og:site_name" content="{"Ibrahim Alfraih" if en else "إبراهيم الفريح"}">',
        f'<meta property="og:locale" content="{"en_US" if en else "ar_SA"}">',
        f'<meta property="og:type" content="{kind}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE}/{img}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:site" content="@ibalfraih">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{SITE}/{img}">',
        f'<link rel="alternate" type="application/rss+xml" title="مدونة إبراهيم الفريح" href="{SITE}/feed.xml">',
    ]
    if img == DEFAULT_IMG:
        tags[8:8] = ['<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">']
    return "<!--og-->\n" + "\n".join(tags) + "\n<!--/og-->", desc


def add_search_link(path, doc):
    if 'class="search-link"' in doc:
        return doc
    en = path.startswith("en/")
    depth = path.count("/") - (1 if en else 0)
    href = "../" * depth + "search/"
    li = f'      <li><a class="search-link" href="{href}" aria-label="{"Search" if en else "بحث في الموقع"}">{SEARCH_ICON}</a></li>\n'
    m = re.search(r'(<ul class="sections">.*?)(\s*<li><a class="lang"|\s*</ul>)', doc, re.S)
    if not m:
        return doc
    return doc[:m.end(1)] + "\n" + li.rstrip("\n") + doc[m.end(1):]


def index_entries(path, doc):
    """عناصر البحث في الصفحة: كل سطر في القوائم، وكل تدوينة كاملة."""
    title = text(re.search(r"<title>(.*?)</title>", doc, re.S).group(1)).split(" | ")[0]
    main = re.search(r"<main[^>]*>(.*?)</main>", doc, re.S)
    main = main.group(1) if main else ""
    out = []

    def link(chunk):
        a = re.search(r'<a href="([^"]+)"', chunk)
        if not a:
            return path
        h = a.group(1)
        if h.startswith(("http", "mailto")):
            return h
        return os.path.normpath(os.path.join("/" + path, h)).lstrip("/") + ("/" if h.endswith("/") else "")
    if re.match(r"(en/)?research/[^/]+/$", path):
        return out  # صفحات الأبحاث تُفهرس من قائمة «كتب وأبحاث» نفسها
    if re.match(r"(en/)?blog/[^/]+/$", path):
        lead = re.search(r'<p class="lead"[^>]*>(.*?)</p>', main, re.S)
        out.append({"t": title, "s": text(lead.group(1)) if lead else "", "p": "المدونة" if "blog" in path else "كتب وأبحاث",
                    "u": path, "x": text(main)[:6000]})
        if path.startswith("en/"):
            out[-1]["p"] = "Blog" if "blog" in path else "Publications"
        return out
    for m in re.finditer(r"<li\b[^>]*>(.*?)</li>|<div(?: data-kind=\"[^\"]*\")?><dt>(.*?)</dt><dd>(.*?)</dd></div>", main, re.S):
        if m.group(1) is not None:
            chunk = m.group(1)
            t = re.search(r'<span class="title">(.*?)</span>', chunk, re.S)
            if not t:
                continue
            d = re.search(r'<span class="data">(.*?)</span>', chunk, re.S)
            n = re.search(r'<span class="note">(.*?)</span>', chunk, re.S)
            sub = " · ".join(text(x.group(1)) for x in (d, n) if x)
            out.append({"t": text(t.group(1)), "s": sub, "p": title, "u": link(chunk)})
        else:
            out.append({"t": text(m.group(3)), "s": text(m.group(2)), "p": title, "u": link(m.group(3))})
    return out


def run(root):
    idx = {"ar": [], "en": []}
    urls = []
    for path, f in sorted(pages(root)):
        doc = open(f, encoding="utf-8").read()
        doc = re.sub(r"<!--og-->.*?<!--/og-->\n?", "", doc, flags=re.S)
        block, desc = og_block(path, doc)
        doc = doc.replace("</title>\n", "</title>\n" + block + "\n", 1)
        doc = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc, quote=True)}">', doc, 1)
        doc = add_search_link(path, doc)
        open(f, "w", encoding="utf-8").write(doc)
        urls.append(path)
        if path not in SKIP_INDEX:
            idx["en" if path.startswith("en/") else "ar"] += index_entries(path, doc)
    for lang in idx:  # إزالة المكرر: يبقى العنصر الأغنى لكل رابط
        best = {}
        for e in idx[lang]:
            k = (e["u"], e["t"])
            if k not in best or len(e.get("x", "")) > len(best[k].get("x", "")):
                best[k] = e
        seen = set()
        idx[lang] = [best[(e["u"], e["t"])] for e in idx[lang] if (e["u"], e["t"]) not in seen and not seen.add((e["u"], e["t"]))]
    for lang, sub in (("ar", "search"), ("en", "en/search")):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
        with open(os.path.join(root, sub, "index.json"), "w", encoding="utf-8") as fh:
            json.dump(idx[lang], fh, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls if u not in ("search/", "en/search/"))
                 + "</urlset>\n")
    if not os.path.exists(os.path.join(root, "robots.txt")):
        with open(os.path.join(root, "robots.txt"), "w") as fh:
            fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("seo:", len(urls), "pages,", len(idx["ar"]), "+", len(idx["en"]), "search entries")
