"""Static site generator for musafurkankeskin.github.io.

Run from anywhere:  python _build/build.py
Reads content.py and pubs.json, writes the HTML pages, logo SVGs, sitemap and robots.txt to the repo root.
The _build folder is ignored by GitHub Pages (Jekyll skips folders starting with "_").
"""
import html, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import art  # noqa: E402
import content as C  # noqa: E402

PUBS = json.load(open(os.path.join(HERE, "pubs.json"), encoding="utf-8"))
# Preprints and papers that are not in the CV yet. An entry is dropped once the CV lists the same title.
_norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())  # noqa: E731
_known = {_norm(p["title"]) for p in PUBS}
PUBS += [p for p in json.load(open(os.path.join(HERE, "extra_pubs.json"), encoding="utf-8")) if _norm(p["title"]) not in _known]
PUB_BY_ID = {p["id"]: p for p in PUBS}
assert len(PUB_BY_ID) == len(PUBS), "duplicate publication id: renumber extra_pubs.json"
# Links for papers whose CV entry has no DOI (found via Crossref/arXiv, checked by title and author)
_extra = os.path.join(HERE, "extra_links.json")
EXTRA = json.load(open(_extra, encoding="utf-8")) if os.path.exists(_extra) else {}
esc = html.escape


def write(rel, text):
    if rel.endswith(".html") and not rel.startswith("slides/"):
        text = re.sub(r"<a href='([^']*)'", r'<a href="\1"', text)
        text = new_tab(text)
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


# ------------------------------------------------------------------ logo
def wave_points(x0, x1, yc, amp, period, n=160):
    """Sinusoid whose phase jitter fades out from left to right: an impaired signal becoming clean."""
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        u = i / n
        jitter = (1 - u) ** 1.6 * (0.9 * math.sin(23 * u + 0.4) + 0.6 * math.sin(57 * u + 1.3) + 0.35 * math.sin(131 * u))
        y = yc - amp * math.sin(2 * math.pi * (x - x0) / period + jitter)
        pts.append(f"{x:.2f},{y:.2f}")
    return " ".join(pts)


def mark_svg(size=64, gid="g"):
    w = wave_points(9, 55, 32, 11, 18)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4B2CC3"/>'
            f'<stop offset="1" stop-color="#087F8C"/></linearGradient></defs>'
            f'<rect width="64" height="64" rx="14" fill="url(#{gid})"/>'
            f'<polyline points="{w}" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="55" cy="{32 - 11 * math.sin(2 * math.pi * 46 / 18):.2f}" r="3.2" fill="#fff"/></svg>')


def wordmark_svg(text_fill="currentColor", sub_fill="#6b6b78", gid="gw"):
    w = wave_points(9, 55, 32, 11, 18)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 112" role="img" aria-label="IMPACT: {esc(C.LAB["long"])}">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4B2CC3"/>'
            f'<stop offset="1" stop-color="#087F8C"/></linearGradient></defs>'
            f'<g transform="translate(0,8) scale(1.5)"><rect width="64" height="64" rx="14" fill="url(#{gid})"/>'
            f'<polyline points="{w}" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="55" cy="{32 - 11 * math.sin(2 * math.pi * 46 / 18):.2f}" r="3.2" fill="#fff"/></g>'
            f'<text x="120" y="66" font-family="Arial, Helvetica, sans-serif" font-weight="800" font-size="66" '
            f'letter-spacing="7" fill="{text_fill}">IMPACT</text>'
            f'<text x="122" y="98" font-family="Arial, Helvetica, sans-serif" font-size="16.5" letter-spacing="0.4" '
            f'fill="{sub_fill}">Impairment-Aware Communication &amp; Sensing Technologies</text></svg>')


# ------------------------------------------------------------------ icons
ICONS = {
    "mail": '<path d="M3 6h18v12H3z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m3 7 9 6 9-6" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "scholar": '<path d="M12 3 1 9l11 6 9-4.9V17h2V9z" fill="currentColor"/><path d="M5 13.2v3.3C5 18.4 8.1 20 12 20s7-1.6 7-3.5v-3.3l-7 3.8z" fill="currentColor"/>',
    "orcid": '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.3 9.5v7M8.3 7.2v.1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M11.3 9.5h2.4a3.5 3.5 0 0 1 0 7h-2.4z" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V17M8 7.4v.1M11.5 17v-6.5M11.5 13.2c0-1.6 1-2.8 2.5-2.8s2.3 1 2.3 2.8V17" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" fill="none"/>',
    "chalmers": '<path d="M4 20V9l8-5 8 5v11" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 20v-6h6v6" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 12h6M9 16h6" stroke="currentColor" stroke-width="1.8"/>',
    "play": '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m10 8 6 4-6 4z" fill="currentColor"/>',
}


def icon(key, size=18):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" aria-hidden="true">{ICONS[key]}</svg>'


# ------------------------------------------------------------------ publications
TOPICS = [
    ("ISAC & sensing", r"ISAC|Sensing|Radar|Sensing and Communication|JCAS|Radar[- ]Communication|RADCOM|Dual-Functional|Joint Radar|Communication and Sensing|Communications and Sensing|Sensing, Localization"),
    ("Localization", r"Locali[sz]ation|Positioning|SLAM|Synchronization|Mapping|AoD|Angle-of-Departure|Ranging|Distance Estimation"),
    ("Impairments", r"Phase Noise|Hardware|Impairment|ICI|Non-Ideal|Pixel Failure|Mutual Coupling|Calibration|Mismatch|Misspecification|Amplitude Variations|Limited-Resolution|CFO|Imperfect Synchronization|Clock|Gain-Phase|Non-Stationarity"),
    ("Distributed", r"Distributed|D-MIMO|Cell-Free|Multistatic|Cooperative|Radio Stripes|Multi-Panel|Phase-Coherent"),
    ("RIS", r"(?-i:\bRIS)|Reconfigurable Intelligent|Intelligent Surface|Metasurface"),
    ("Security & privacy", r"Security|Privacy|Jamming|Spoofing|Attack|Obfuscation|Deceptive|Threat"),
    ("AI/ML", r"Learning|Neural|\bAI\b|Deep|Autoencoder|Retrieval|Charting|Data Augmentation"),
    ("Satellite/NTN", r"LEO|NTN|Satellite|Non-Terrestrial"),
    ("Vehicular", r"Vehicular|V2X|Automotive|Vehicle|Traffic|Driving|Transportation"),
    ("Visible light", r"Visible Light|VLP|Infrared"),
]


def topics_of(p):
    return [name for name, rx in TOPICS if re.search(rx, p["title"], re.I)]  # title only: venues add noise


def fmt_authors(a):
    a = esc(a)
    for me in ("M. F. Keskin", "F. Keskin"):
        if me in a:
            return a.replace(me, f"<b class='me'>{me}</b>", 1)
    return a


def venue_text(p):
    """Venue without the 'accepted for publication' phrase when the badge already says so."""
    v = p["venue"]
    if p["status"] == "accepted":
        v = re.sub(r",?\s*accepted for publication\.?,?", ",", v).strip(" ,")
    return v


def pub_url(p):
    return f"https://doi.org/{p['doi']}" if p.get("doi") else p.get("url") or EXTRA.get(p["id"])


def pub_html(p, show_id=True, tags=True):
    title = esc(p["title"])
    url = pub_url(p)
    t_html = f'<a href="{url}">{title}</a>' if url else title
    badges = ""
    if p["status"] == "accepted":
        badges += '<span class="badge acc">accepted</span>'
    if p["type"] == "preprint":
        badges += '<span class="badge pre">preprint</span>'
    tops = topics_of(p)
    tag_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in tops) if tags else ""
    data = f'data-type="{p["type"]}" data-topics="{esc("|".join(tops))}" data-year="{p["year"] or ""}"'
    pid = f'<span class="pid">{p["id"]}</span>' if show_id else ""
    return (f'<li class="pub" {data}>{pid}<div><div class="ptitle">{t_html} {badges}</div>'
            f'<div class="pauth">{fmt_authors(p["authors"])}</div>'
            f'<div class="pvenue">{esc(venue_text(p))}</div>'
            f'{"<div class=tags>" + tag_html + "</div>" if tag_html else ""}</div></li>')


def sort_key(p):
    return (p["year"] or 0, {"journal": 2, "conference": 1, "chapter": 0, "preprint": -1}[p["type"]], int(p["id"][1:]))


# ------------------------------------------------------------------ data for search engines (schema.org)
PERSON_ID = C.BASE_URL + "/#person"
CHALMERS = {"@type": "CollegeOrUniversity", "name": "Chalmers University of Technology", "url": "https://www.chalmers.se/en/"}


def ld_script(data):
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + text.replace("<", "\\u003c") + "</script>"


def ld_person():
    return ld_script({"@type": "ProfilePage", "url": C.BASE_URL + "/", "mainEntity": {
        "@type": "Person", "@id": PERSON_ID, "name": C.PROFILE["name"], "alternateName": C.NAME_VARIANTS,
        "jobTitle": C.PROFILE["title"], "url": C.BASE_URL + "/", "email": C.PROFILE["email"],
        "image": C.BASE_URL + "/" + C.PROFILE["photo"], "description": C.DESCRIPTIONS["index.html"],
        "affiliation": CHALMERS, "alumniOf": {"@type": "CollegeOrUniversity", "name": "Bilkent University"},
        "sameAs": [u for _, u, k in C.LINKS if k in ("scholar", "orcid", "linkedin", "chalmers")],
        "knowsAbout": C.KNOWS_ABOUT}})


def ld_authors(text):
    """Author list of a paper; Furkan's entry points to his profile."""
    names = [n.strip() for n in re.split(r",\s*(?:and\s+)?|\s+and\s+", text) if n.strip() and not re.match(r"et\.? al", n.strip())]
    if not {"M. F. Keskin", "F. Keskin"} & set(names):  # list shortened with "et al." in the CV
        names.append("M. F. Keskin")
    return [{"@type": "Person", "name": C.PROFILE["name"], "@id": PERSON_ID} if n in ("M. F. Keskin", "F. Keskin")
            else {"@type": "Person", "name": n} for n in names]


def ld_publications(pubs):
    items = []
    for i, p in enumerate(pubs, 1):
        art = {"@type": "Chapter" if p["type"] == "chapter" else "ScholarlyArticle", "name": p["title"], "author": ld_authors(p["authors"])}
        if p["year"]:
            art["datePublished"] = str(p["year"])
        if pub_url(p):
            art["url"] = pub_url(p)
        items.append({"@type": "ListItem", "position": i, "item": art})
    return ld_script({"@type": "CollectionPage", "url": C.BASE_URL + "/publications.html", "name": "Publications",
                      "about": {"@id": PERSON_ID}, "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}})


def ld_slides():
    return ld_script({"@type": "LearningResource", "name": "Monostatic and Distributed ISAC: Trade-Offs and Non-Idealities",
                      "description": C.DESCRIPTIONS["slides.html"], "url": C.BASE_URL + "/slides/", "inLanguage": "en",
                      "learningResourceType": "Interactive slides", "isAccessibleForFree": True,
                      "image": C.BASE_URL + "/" + C.SLIDES_PREVIEW,
                      "author": {"@type": "Person", "@id": PERSON_ID, "name": C.PROFILE["name"], "url": C.BASE_URL + "/"},
                      "about": [t for _, _, items in C.SLIDES for _, t, _ in items]})


# ------------------------------------------------------------------ layout
NAV = [("index.html", "Home"), ("research.html", "Research"), ("publications.html", "Publications"),
       ("slides.html", "Interactive Slides"),
       ("projects.html", "Projects"), ("people.html", "People"), ("talks.html", "Talks & Teaching"),
       ("cv.html", "CV & Service")]


def page(fname, title, body, ld="", image=None):
    desc = C.DESCRIPTIONS[fname]
    verify = "".join(f'<meta name="{n}" content="{esc(v)}">\n' for n, v in C.VERIFICATION.items() if v and fname == "index.html")
    card = '\n<meta name="twitter:card" content="summary_large_image">' if image else ""
    nav = "".join(f'<a href="{h}"{" class=active aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    full_title = f"{title} | {C.PROFILE['name']}" if fname != "index.html" else f"{C.PROFILE['name']} | IMPACT @ Chalmers"
    url = C.BASE_URL + "/" + ("" if fname == "index.html" else fname)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.BASE_URL}/{image or C.PROFILE['photo']}">{card}
{verify}<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
{ld}
</head>
<body>
<header class="topbar">
 <div class="wrap bar">
  <a class="brand" href="index.html">{mark_svg(34, "gnav")}<span><b>{C.PROFILE['short']}</b><small>IMPACT @ Chalmers</small></span></a>
  <button class="menu" aria-label="Open menu" aria-expanded="false">&#9776;</button>
  <nav class="nav">{nav}</nav>
 </div>
</header>
<main>
{body}
</main>
<footer class="foot">
 <div class="wrap">
  <div>&copy; 2026 {C.PROFILE['name']} &middot; {C.LAB['name']}: {C.LAB['long']} &middot; Chalmers University of Technology</div>
  <div class="muted">Last updated {C.UPDATED}</div>
 </div>
</footer>
<script src="assets/js/site.js"></script>
</body>
</html>
"""


def new_tab(html_text):
    """Open external links and hosted documents in a new tab."""
    return re.sub(r'<a (?![^>]*target=)([^>]*?)href="(https?://|assets/docs/|slides/)',
                  r'<a target="_blank" rel="noopener" \1href="\2', html_text)


def links_row():
    return '<div class="links">' + "".join(
        f'<a href="{u}" title="{esc(l)}">{icon(k)}<span>{esc(l)}</span></a>' for l, u, k in C.LINKS) + "</div>"


# ------------------------------------------------------------------ pages
def recent_talks(n):
    """Latest n talks for the home page. The same talk given at several places in a row is shown once."""
    groups = []
    for date, event, title, kind, url in C.TALKS:
        if groups and groups[-1]["title"] == title and groups[-1]["kind"] == kind:
            groups[-1]["stops"].append((date, event, url))
        else:
            groups.append({"title": title, "kind": kind, "stops": [(date, event, url)]})
    out = ""
    for g in groups[:n]:
        stops = g["stops"]
        single = len(stops) == 1
        title = f"<b>{esc(g['title'])}</b>"
        if single and stops[0][2]:
            title = f'<a href="{stops[0][2]}">{title}</a>'
        places = "; ".join(f'<a href="{u}">{esc(e)}</a>' if u and not single else esc(e) for _, e, u in stops)
        kind = g["kind"] if single or g["kind"].endswith("s") else g["kind"] + "s"
        out += (f'<li><span class="ndate">{stops[0][0]}</span><span><span class="kind">{esc(kind)}</span> {title}'
                f'<span class="muted place">{places}</span></span></li>')
    return out


def build_index():
    recent = sorted([p for p in PUBS if p["type"] == "journal"], key=sort_key, reverse=True)[:5]
    areas = "".join(
        f'<a class="area {a["color"]}" href="research.html#{a["key"]}">{art.svg(a["key"])}<h3>{esc(a["title"])}</h3>'
        f'<p class="atag">{esc(a["tag"])}</p></a>' for a in C.RESEARCH)
    bio = "".join(f"<p>{b}</p>" if isinstance(b, str) else "<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>"
                  for b in C.BIO)
    body = f"""
<section class="hero">
 <div class="wrap">
  <div class="lab-logo">{wordmark_svg(gid="ghero")}</div>
  <p class="lab-tag">{esc(C.LAB['tagline'])}</p>
  <div class="profile">
   <div class="pinfo">
    <h1>{C.PROFILE['name']}</h1>
    <p class="affil">{C.PROFILE['title']}<br>{C.PROFILE['unit']}<br>{C.PROFILE['org']}</p>
    {links_row()}
    <div class="bio">{bio}</div>
   </div>
   <img class="photo" src="{C.PROFILE['photo']}" alt="Portrait of {C.PROFILE['name']}" width="320" height="320">
  </div>
 </div>
</section>
<section class="wrap">
 <h2 class="sec">Research at a glance</h2>
 <div class="areas">{areas}</div>
</section>
<section class="wrap two">
 <div>
  <h2 class="sec">Recent talks</h2>
  <ul class="news">{recent_talks(6)}</ul>
  <a class="arrow" href="talks.html">All talks &rarr;</a>
 </div>
 <div>
  <h2 class="sec">Recent journal papers</h2>
  <ul class="pubs compact">{"".join(pub_html(p, show_id=False, tags=False) for p in recent)}</ul>
  <a class="arrow" href="publications.html">All publications &rarr;</a>
 </div>
</section>
"""
    write("index.html", page("index.html", "Home", body, ld_person()))


def build_research():
    blocks = ""
    for a in C.RESEARCH:
        plist = "".join(pub_html(PUB_BY_ID[i], show_id=False, tags=False) for i in a["pubs"] if i in PUB_BY_ID)
        blocks += f"""
<section class="rblock {a['color']}" id="{a['key']}">
 <div class="rhead"><h2>{esc(a['title'])}</h2><p class="atag">{esc(a['tag'])}</p></div>
 <p class="rtext">{esc(a['text'])}</p>
 <h3 class="small">Key papers</h3>
 <ul class="pubs compact">{plist}</ul>
</section>"""
    demos = "".join(
        f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p>'
        + "".join(f'<a class="chip" href="{u}">{icon("play", 15) if "video" in l.lower() else ""}{esc(l)}</a>' for l, u in links)
        + "</div>" for t, d, links in C.DEMOS)
    body = f"""
<section class="wrap pagehead">
 <h1>Research</h1>
 <p class="lead wide">IMPACT develops signal processing for networks that communicate and sense with the same radio signals.
 We work across theory (bounds and trade-offs), algorithms (detection, estimation and tracking) and
 validation with <a href="#demos">experimental demonstrations</a>. Some of the main ideas are explained in these
 <a href="slides/#slide-1">interactive slides</a>.</p>
</section>
<div class="wrap">{blocks}</div>
<section class="wrap" id="demos">
 <h2 class="sec">Experimental demonstrations</h2>
 <div class="grid3">{demos}</div>
</section>
"""
    write("research.html", page("research.html", "Research", body))


def build_publications():
    by_year = {}
    for p in sorted(PUBS, key=sort_key, reverse=True):
        by_year.setdefault(p["year"], []).append(p)
    groups = "".join(f'<section class="yeargroup" data-year="{y}"><h2 class="year">{y}</h2>'
                     f'<ul class="pubs">{"".join(pub_html(p) for p in ps)}</ul></section>' for y, ps in by_year.items())
    chips = "".join(f'<button class="topic" data-topic="{esc(n)}">{esc(n)}</button>' for n, _ in TOPICS)
    body = f"""
<section class="wrap pagehead">
 <h1>Publications</h1>
 <p class="lead">Journal articles, conference papers, book chapters and arXiv preprints.
 See also <a href="{C.SCHOLAR}">Google Scholar</a>.</p>
 <div class="filters">
  <div class="seg" role="group" aria-label="Type">
   <button class="type on" data-type="all">All</button><button class="type" data-type="journal">Journal</button>
   <button class="type" data-type="conference">Conference</button><button class="type" data-type="chapter">Book chapter</button>
   <button class="type" data-type="preprint">Preprint</button>
  </div>
  <input id="q" type="search" placeholder="Search title, author or venue" aria-label="Search publications">
 </div>
 <div class="topics">{chips}</div>
 <p class="muted" id="shown"></p>
</section>
<div class="wrap" id="publist">{groups}</div>
"""
    write("publications.html", page("publications.html", "Publications", body,
                                    ld_publications(sorted(PUBS, key=sort_key, reverse=True))))


def build_slides():
    """Page with the live deck. Copies the finished deck from the Interactive_Slides project when it is on this computer."""
    src = os.path.join(ROOT, "..", "Interactive_Slides", "Monostatic_ISAC_pilot.html")
    if os.path.exists(src):
        write("slides/index.html", open(src, encoding="utf-8").read())
    groups = "".join(
        f'<div class="area {color}"><h3>{esc(name)}</h3><ul class="slist">'
        + "".join(f'<li><a href="slides/#slide-{n}" target="deck">{esc(t)}</a><span class="muted">{esc(q)}</span></li>' for n, t, q in items)
        + "</ul></div>" for name, color, items in C.SLIDES)
    body = f"""
<section class="wrap pagehead"><h1>Interactive Slides</h1>
<p class="lead">Move the sliders and see how data and sensing compete for the same signal, and how oscillator phase noise
can hurt or help. Select a topic below the slides to jump to it.</p></section>
<section class="wrap">
 <div class="deck"><iframe name="deck" src="slides/" title="Monostatic and Distributed ISAC: Trade-Offs and Non-Idealities" allow="fullscreen"></iframe></div>
 <p><a class="arrow" href="slides/">Open the slides in a new tab &rarr;</a></p>
 <div class="areas" id="topics">{groups}</div>
</section>
"""
    write("slides.html", page("slides.html", "Interactive Slides", body, ld_slides(), C.SLIDES_PREVIEW))


def build_projects():
    def card(pr):
        name, funder, period, role, desc, url, _ = pr
        n = f'<a href="{url}">{esc(name)}</a>' if url else esc(name)
        return (f'<div class="card proj"><div class="prow"><h3>{n}</h3><span class="role r-{role.split()[0].lower()}">{esc(role)}</span></div>'
                f'<p>{esc(desc)}</p><p class="muted">{esc(funder)}{" &middot; " + period if period else ""}</p></div>')
    cur = "".join(card(p) for p in C.PROJECTS if p[6])
    past = "".join(card(p) for p in C.PROJECTS if not p[6])
    body = f"""
<section class="wrap pagehead"><h1>Projects</h1>
<p class="lead">Research projects I lead or contribute to, funded by the Swedish Research Council, Vinnova, WASP,
the European Commission and Chalmers Areas of Advance.</p></section>
<section class="wrap"><h2 class="sec">Current</h2><div class="grid2">{cur}</div></section>
<section class="wrap"><h2 class="sec">Completed</h2><div class="grid2">{past}</div></section>
"""
    write("projects.html", page("projects.html", "Projects", body))


def person_name(n):
    """Name in bold, linked to the person's own website when one is listed in HOMEPAGES."""
    url = C.HOMEPAGES.get(n)
    return f'<a href="{url}"><b>{esc(n)}</b></a>' if url else f"<b>{esc(n)}</b>"


def build_people():
    groups = ""
    for g, ppl in C.PEOPLE.items():
        items = "".join(f'<div class="person"><div class="avatar">{esc("".join(w[0] for w in n.split()[:2]))}</div>'
                        f'<div>{person_name(n)}<p>{esc(t)}</p>'
                        f'{"<span class=main>main supervisor</span>" if r == "main" else ""}</div></div>' for n, t, r in ppl)
        groups += f'<section class="wrap"><h2 class="sec">{esc(g)}</h2><div class="grid3">{items}</div></section>'
    alumni = "".join(f"<li>{person_name(n)}, {esc(t)}</li>" for n, t in C.ALUMNI)
    body = f"""
<section class="wrap pagehead"><h1>People</h1>
<p class="lead">Researchers I supervise or co-supervise at Chalmers and in collaboration with partner universities.
Several are co-supervised with colleagues in the Communication Systems group.</p></section>
{groups}
<section class="wrap"><h2 class="sec">Alumni and past visitors</h2><ul class="plain cols">{alumni}</ul></section>

"""
    write("people.html", page("people.html", "People", body))


def build_talks():
    def talk_title(t, u):
        return f'<a href="{u}"><b>{esc(t)}</b></a>' if u else f"<b>{esc(t)}</b>"
    rows = "".join(f'<tr><td class="nowrap">{d}</td><td><span class="kind">{esc(k)}</span> {talk_title(t, u)}'
                   f'<div class="muted">{esc(e)}</div></td></tr>' for d, e, t, k, u in C.TALKS)
    teach = "".join(f'<tr><td class="nowrap">{esc(when)}</td><td><b>{esc(what)}</b>'
                    f'{"<div class=muted>" + esc(topic) + "</div>" if topic else ""}</td></tr>' for what, when, topic in C.TEACHING)
    body = f"""
<section class="wrap pagehead"><h1>Talks &amp; Teaching</h1>
<p class="lead">Tutorials, invited talks and lectures on ISAC trade-offs, non-idealities and radio localization.</p></section>
<section class="wrap"><h2 class="sec">Teaching</h2><table class="talks">{teach}</table></section>
<section class="wrap"><h2 class="sec">Tutorials and invited talks</h2><table class="talks">{rows}</table></section>
"""
    write("talks.html", page("talks.html", "Talks & Teaching", body))


def build_cv():
    def tl(items):
        return "".join(f'<li><span class="ndate">{d}</span><span>{esc(t)}</span></li>' for d, t in items)
    edu = "".join(f'<li><span class="ndate">{y}</span><span>{esc(d)}'
                  + (f'<span class="muted thesis">Thesis: <a href="{esc(u)}">{esc(t)}</a></span>' if t else "")
                  + "</span></li>" for y, d, t, u in C.EDUCATION)
    tiles = "".join(f'<div class="ed"><h4>{esc(j)}</h4><p>{esc(r)}<span>{esc(w)}</span></p></div>' for j, r, w in C.EDITORIAL)
    awards = "".join(f'<li><span class="ndate">{w}</span><span>{esc(t)}' + "".join(f' <a class="alink" href="{u}">{esc(l)}</a>' for l, u in links)
                     + "</span></li>" for w, t, links in C.AWARDS)

    def entry(when, what, detail):
        return (f'<li>{f"<span class=ndate>{esc(when)}</span>" if when else ""}<span><b>{esc(what)}</b>'
                f'{"<span class=muted>" + esc(detail) + "</span>" if detail else ""}</span></li>')
    serv = "".join(f'<div class="srow"><h3>{esc(h)}</h3><ul>{"".join(entry(*i) for i in its)}</ul></div>'
                   for h, its in C.SERVICE)
    body = f"""
<section class="wrap pagehead"><h1>CV &amp; Service</h1></section>
<section class="wrap two">
 <div><h2 class="sec">Positions</h2><ul class="news">{tl(C.CAREER)}</ul></div>
 <div><h2 class="sec">Education</h2><ul class="news">{edu}</ul></div>
</section>
<section class="wrap"><h2 class="sec">Grants and Awards</h2><ul class="news">{awards}</ul></section>
<section class="wrap"><h2 class="sec">Service</h2>
 <div class="srow edrow"><h3>Editorial Boards</h3><div class="eds">{tiles}</div></div>
 {serv}</section>
"""
    write("cv.html", page("cv.html", "CV & Service", body))


def build_assets():
    write("assets/img/favicon.svg", mark_svg(64, "gf"))
    write("assets/img/impact-mark.svg", mark_svg(256, "gm"))
    write("assets/img/impact-logo.svg", wordmark_svg(text_fill="#2a2140", gid="gl"))
    write("assets/img/impact-logo-dark.svg", wordmark_svg(text_fill="#ffffff", sub_fill="#c9c6d8", gid="gd"))
    urls = [C.BASE_URL + "/"] + [f"{C.BASE_URL}/{h}" for h, _ in NAV[1:]] + [C.BASE_URL + "/slides/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C.BASE_URL}/sitemap.xml\n")


if __name__ == "__main__":
    build_assets()
    build_index(); build_research(); build_publications(); build_slides(); build_projects(); build_people(); build_talks(); build_cv()
    print("built", len(PUBS), "publications;", len(C.TALKS), "talks")
