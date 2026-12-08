#!/usr/bin/env python3
"""Generates the MD Sayed Islam portfolio (plain HTML/CSS/JS).
Edit the DATA below (or the HTML files directly), then run:  python3 build.py
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://mdsayedislam.com"
NAME = "MD Sayed Islam"
TODAY = "2026-12-08"
TITLE_HOME = "MD Sayed Islam | Economics, Development & International Relations"
DESC_HOME = ("Official portfolio of MD Sayed Islam from Bangladesh: Hafiz of the Qur'an (2020), HSC (Alim) 2026, "
             "interested in economics, development, international relations and political science. "
             "Education, projects, running events, courses, travel and CV.")

NAV = [("", "Home"), ("about", "About"), ("education", "Education"), ("activities", "Activities"),
       ("projects", "Projects"), ("courses", "Learning"), ("travel", "Travel"), ("skills", "Skills"),
       ("cv", "CV"), ("contact", "Contact")]

IC = {
 "arrow": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
 "check": '<polyline points="20 6 9 17 4 12"/>',
 "menu": '<line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>',
 "sun": '<circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/>',
 "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 "award": '<circle cx="12" cy="8" r="7"/><polyline points="8.2 13.9 7 23 12 20 17 23 15.8 13.9"/>',
 "chart": '<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>',
 "pin": '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
 "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
 "down": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>',
 "mail": '<path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><polyline points="22 6 12 13 2 6"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><polygon points="16.2 7.8 14.1 14.1 7.8 16.2 9.9 9.9 16.2 7.8"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "pulse": '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>',
 "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="15"/>',
 "plane": '<path d="M17.8 19.2L16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 "landmark": '<line x1="3" y1="22" x2="21" y2="22"/><line x1="6" y1="18" x2="6" y2="11"/><line x1="10" y1="18" x2="10" y2="11"/><line x1="14" y1="18" x2="14" y2="11"/><line x1="18" y1="18" x2="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
 "train": '<rect x="4" y="3" width="16" height="16" rx="2"/><path d="M4 11h16M12 3v8M8 19l-2 3M18 22l-2-3M8 15h.01M16 15h.01"/>',
 "cap": '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.7V17c0 .6-.5 1-1.2 1.2C7.8 18.8 7 20.2 7 22M14 14.7V17c0 .6.5 1 1.2 1.2 1 .6 1.8 2 1.8 3.8M18 2H6v7a6 6 0 0 0 12 0V2z"/>',
 "search": '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
 "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/>',
 "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
 "news": '<path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"/><path d="M18 14h-8M15 18h-5M10 6h8v4h-8z"/>',
 "build": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M8 10h.01M16 10h.01M12 10h.01M8 14h.01M16 14h.01M12 14h.01"/>',
}

def ic(n, c=""):
    return ('<svg class="ic %s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % (c, IC[n]))

def e(s):
    return html.escape(s, quote=True)

# ------------------------------------------------------------------ DATA
EVENTS = [
 dict(year="2024", t="DUCSU '24", kind="Campus Run", role="Participant", icon="pulse", g=("#1740d6", "#0891d9")),
 dict(year="2025", t="Narsingdi Run '25", kind="District Marathon", role="Participant", icon="pulse", g=("#0b7a5a", "#14b8a6")),
 dict(year="2025", t="Independence Run '25", kind="National Event", role="Participant", icon="flag", g=("#b4232c", "#f59e0b")),
 dict(year="2024", t="UCR (Pantonix) '24", kind="University Run", role="Participant", icon="pulse", g=("#5b2bd9", "#c026d3")),
 dict(year="2026", t="AEMERS Math Olympic", kind="Executive Committee Member", role="", icon="trophy", g=("#0f3d3a", "#1d8b7a")),
 dict(year="2025", t="Study Abroad '25", kind="Event Participant", role="International Education", icon="plane", g=("#f97316", "#6366f1")),
]
RUNS = [
 ("28 Feb 2025", "Hero Inspiring Bangladesh Independence Run", "2025", "National run"),
 ("1 Apr – 10 Jun 2025", "KIDLON Virtual Night Run Uttara 15K", "15K", "Virtual run"),
 ("2 Aug 2025", "July Run 5K – Run for Freedom", "5K", "2025"),
 ("5 Aug 2026", "DUCSU July Run – Season 2", "5K", "2026"),
 ("9 Oct 2026", "UCR Half Marathon – Edition 5", "21.1K", "Half marathon"),
 ("23 Oct 2026", "Narsingdi Marathon", "21.1K", "Half marathon"),
]
EDU = [
 dict(t="Hifz al-Qur'an", year="2020", h="Hifz Completion", icon="book",
      d="Completed the memorization of the Holy Qur'an (Hifzul Qur'an) in 2020, which built a strong foundation of discipline, focus, and spiritual values in life.",
      rows=[("landmark", "Program", "Hifzul Qur'an (Full Memorization)"), ("award", "Certificate", "Hafiz Certificate (2020)"), ("book", "Board", "Recognized Islamic Education")]),
 dict(t="SSC", year="2024", h="Secondary School Certificate (SSC)", icon="layers",
      d="Completed SSC in 2024 under the Madrasah Education Board.",
      rows=[("build", "Institution", "Nayatola A U N Model Kamil Madrasah"), ("layers", "Board", "Madrasah Education Board"), ("book", "Stream", "General (Madrasah)")]),
 dict(t="HSC (Alim)", year="2026", h="Higher Secondary Certificate (Alim)", icon="cap",
      d="Completed HSC (Alim) in 2026 from the same institution.",
      rows=[("build", "Institution", "Nayatola A U N Model Kamil Madrasah"), ("layers", "Board", "Madrasah Education Board"), ("book", "Stream", "Arts (Alim)")]),
]
NEXT = ["Bachelor's in International Relations (IR)", "IELTS (Dec 2026)", "SIELE Spanish B2 (Jul 2027)", "University Application (Fall 2027)"]
ACH = [("Hafiz of the Qur'an (2020)", "Memorized the Holy Qur'an", "book"), ("SSC (2024)", "Completed Secondary School Certificate", "trophy"), ("HSC (Alim) (2026)", "Completed Higher Secondary Certificate (Alim)", "award")]
PROJECTS = [
 dict(t="Burkina Faso Today", icon="globe", g=("#7c2d12", "#f59e0b"), status="Ongoing",
      d="A digital media platform on Burkina Faso, covering news, policy and development."),
 dict(t="Islamicbrief", icon="news", g=("#0a2a8f", "#0ea5e9"), status="Ongoing",
      d="A news and analysis platform on the Muslim world, policy and global affairs."),
]
COURSE_GROUPS = [
 ("Computer & Digital Technology", "cpu", [("Computer Training Course", "Practical computer and digital skills (Save the Children, 2025)", "")]),
 ("Islamic Education & Teaching", "book", [("Hifz Muallim Training Course", "Teacher training for Qur'an memorization", ""), ("Noorani Muallim Training Course", "Teacher training for Noorani Qaida", "")]),
 ("Economics, Governance & Political Science", "chart", [
   ("Principles of Macroeconomics", "Saylor Academy (Online Course)", "Completed"),
   ("Principles of Microeconomics", "Saylor Academy (Online Course)", ""),
   ("Economic Development", "Saylor Academy (Online Course)", "Completed"),
   ("Introduction to Political Science", "Saylor Academy (Online Course)", ""),
   ("AI for Government", "UNDP", ""), ("Data for Government", "UNDP", ""), ("Digital for Government", "UNDP", "")]),
]
SKILLS = [
 dict(t="Research & Analysis", icon="search", d="Reading reports, data and policy documents, then turning them into clear, usable insight.",
      ev=["Media and research projects: Burkina Faso Today, Islamicbrief", "Saylor Academy economics and political science courses"], w=.9),
 dict(t="Geopolitics & Economics", icon="globe", d="Understanding how economies, states and global affairs shape one another.",
      ev=["Macroeconomics, Microeconomics, Economic Development", "Next step: Bachelor's in International Relations"], w=.85),
 dict(t="Strategic & Systems Design", icon="layers", d="Connecting policy, data and people into plans that work as a whole.",
      ev=["UNDP: AI, Data and Digital for Government", "Executive Committee Member, AEMERS Math Olympic (2026)"], w=.8),
]
PLACES = [
 dict(k="narsingdi", t="Narsingdi", c="Bangladesh", d="Visited for events and programs.", icon="pin"),
 dict(k="dhaka", t="Dhaka", c="Bangladesh", d="Capital city and a center of learning and opportunities.", icon="landmark"),
 dict(k="cumilla", t="Cumilla", c="Bangladesh", d="My hometown region and academic hub.", icon="train"),
 dict(k="chattogram", t="Chattogram", c="Bangladesh", d="Visited for academic and education events.", icon="cap"),
]
INTERESTS = ["Economics", "Development", "International Relations", "Political Science"]
FAQ = [
 ("Who is MD Sayed Islam?", "MD Sayed Islam is a student and young researcher from Bangladesh. He completed Hifz al-Qur'an in 2020, SSC in 2024 and HSC (Alim) in 2026 at Nayatola A U N Model Kamil Madrasah. He is interested in economics, development, international relations and political science."),
 ("What will he study next?", "He plans to study a Bachelor's in International Relations. His plan: IELTS in December 2026, SIELE Spanish B2 in July 2027 and university applications for Fall 2027."),
 ("What projects does he run?", "Two ongoing media and research projects: Burkina Faso Today (news, policy and development in Burkina Faso) and Islamicbrief (news and analysis on the Muslim world, policy and global affairs)."),
 ("What are his main skills?", "Research & Analysis, Geopolitics & Economics, and Strategic & Systems Design."),
 ("Which running events has he joined?", "Hero Inspiring Bangladesh Independence Run (2025), KIDLON Virtual Night Run Uttara 15K (2025), July Run 5K – Run for Freedom (2025), DUCSU July Run Season 2 5K (2026), UCR Half Marathon Edition 5 21.1K (2026) and Narsingdi Marathon 21.1K (2026)."),
 ("Where can I read his full CV?", "On the CV page at " + SITE + "/cv/ (printable), or as plain text at " + SITE + "/cv/md-sayed-islam-cv.md."),
]

# ------------------------------------------------------------------ helpers
def link(depth, slug):
    p = "../" * depth
    if slug == "":
        return p or "./"
    return p + slug + "/"

def logo_svg():
    return ('<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#0a2a8f"/><stop offset=".6" stop-color="#1740d6"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient></defs>'
            '<rect width="40" height="40" rx="12" fill="url(#lg)"/><path d="M26 13.5c-1.6-1.6-3.6-2.2-5.8-2.2-3.3 0-5.6 1.7-5.6 4.3 0 6 11.2 3.4 11.2 8.2 0 2.2-2 3.6-5.2 3.6-2.5 0-4.7-.9-6.2-2.6" '
            'fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')

def person_ld(full=True):
    p = {"@type": "Person", "@id": SITE + "/#person", "name": NAME, "url": SITE + "/",
         "jobTitle": "Student and researcher in economics, development and international relations",
         "description": "MD Sayed Islam is a student from Bangladesh interested in economics, development, international relations and political science.",
         "alumniOf": {"@type": "EducationalOrganization", "name": "Nayatola A U N Model Kamil Madrasah"},
         "knowsAbout": INTERESTS + ["Geopolitics", "Research and analysis", "Systems design"],
         "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": "Hafiz Certificate (2020)"},
            {"@type": "EducationalOccupationalCredential", "name": "Secondary School Certificate (SSC), 2024"},
            {"@type": "EducationalOccupationalCredential", "name": "Higher Secondary Certificate (HSC, Alim), 2026"}]}
    return p

def head(title, desc, slug, depth, extra=None, otype="website"):
    p = "../" * depth
    url = SITE + "/" + (slug + "/" if slug else "")
    graph = [
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "inLanguage": "en",
         "description": DESC_HOME, "publisher": {"@id": SITE + "/#person"}},
        person_ld(),
    ]
    if slug:
        label = dict(NAV).get(slug, slug.title())
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": url}]})
    for x in (extra or []):
        graph.append(x)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{NAME}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#1740d6">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" href="{SITE}/llms.txt" title="LLM summary">
<link rel="alternate" type="application/json" href="{SITE}/data/profile.json" title="Machine-readable profile">
<meta property="og:type" content="{otype}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/og-image.png">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{p}manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{p}assets/css/style.css">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
'''

def header(slug, depth):
    links = ""
    for s, l in NAV:
        cur = ' aria-current="page"' if s == slug else ""
        links += f'<a href="{link(depth, s)}"{cur}>{l}</a>'
    return f'''<header class="site-header"><div class="container bar">
<a class="brand" href="{link(depth, "")}" aria-label="{NAME} home">{logo_svg()}<span>{NAME}</span></a>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
<div class="tools">
<button class="icon-btn" id="themeBtn" type="button" aria-label="Switch light or dark theme">{ic("sun","sun")}{ic("moon","moon")}</button>
<button class="icon-btn menu-btn" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav">{ic("menu")}</button>
</div></div></header>
<main id="main">
'''

def footer(depth):
    p = "../" * depth
    cols = "".join(f'<li><a href="{link(depth, s)}">{l}</a></li>' for s, l in NAV)
    return f'''</main>
<footer class="site-footer"><div class="container">
<div class="foot-grid">
<div><a class="brand" href="{link(depth, "")}">{logo_svg()}<span>{NAME}</span></a>
<p style="margin-top:.8rem">Student and young researcher from Bangladesh, interested in economics, development, international relations and political science.</p></div>
<div><h4>Pages</h4><ul>{cols}</ul></div>
<div><h4>For people and AI tools</h4><ul>
<li><a href="{p}cv/">Full CV (printable)</a></li>
<li><a href="{p}cv/md-sayed-islam-cv.md">CV as plain text</a></li>
<li><a href="{p}data/profile.json">Profile data (JSON)</a></li>
<li><a href="{p}llms.txt">llms.txt summary</a></li>
<li><a href="{p}sitemap.xml">Sitemap</a></li></ul></div>
</div>
<p class="copy">&copy; <span id="year">2026</span> {NAME}. Last updated {TODAY}. Website: {SITE}</p>
</div></footer>
<button class="to-top" id="toTop" type="button" aria-label="Back to top">{ic("arrow")}</button>
<script src="{p}assets/js/config.js"></script>
<script src="{p}assets/js/main.js"></script>
</body>
</html>
'''

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)

def page(slug, title, desc, body, extra=None, otype="website"):
    depth = 1 if slug else 0
    out = head(title, desc, slug, depth, extra, otype) + header(slug, depth) + body + footer(depth)
    write((slug + "/" if slug else "") + "index.html", out)

def hero(slug, h, sub, depth=1):
    label = dict(NAV)[slug]
    return f'''<section class="page-hero"><div class="container">
<nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{link(depth, "")}">Home</a><span aria-hidden="true">/</span><span>{label}</span></nav>
<h1 class="reveal" style="--d:.05s">{h}</h1><p class="reveal" style="--d:.12s">{sub}</p></div></section>
'''

def sec(inner, title=None, sub=None, alt=False, center=False, eyebrow=None):
    head_ = ""
    if title:
        eb = f'<span class="eyebrow">{eyebrow}</span><br>' if eyebrow else ""
        head_ = f'<div class="sec-head reveal{" center" if center else ""}">{eb}<h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div>'
    return f'<section class="section{" alt" if alt else ""}"><div class="container">{head_}{inner}</div></section>\n'

def faq_html(items):
    return "".join(f'<details class="reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def event_card(ev, i=0):
    meta = ev["kind"] + (" | " + ev["role"] if ev["role"] else "")
    return f'''<article class="event reveal" style="--g1:{ev["g"][0]};--g2:{ev["g"][1]};--d:{i*0.07:.2f}s">
<div class="event-top"><span class="pill yr">{ev["year"]}</span>{ic(ev["icon"])}</div>
<div class="event-bot"><span class="ic-badge">{ic(ev["icon"])}</span><div><h3>{e(ev["t"])}</h3><p>{e(meta)}</p></div></div></article>'''

def edu_card(x, i=0):
    rows = "".join(f'<li><span class="ic-badge">{ic(a)}</span><div><small>{e(b)}</small><strong>{e(c)}</strong></div></li>' for a, b, c in x["rows"])
    return f'''<article class="card reveal" style="--d:{i*0.1:.1f}s">
<div class="t-meta"><span class="ic-badge">{ic(x["icon"])}</span><h3 style="margin:0">{e(x["t"])}</h3><span class="pill ok">{ic("check")} Completed</span></div>
<div class="t-meta"><span class="pill yr">{x["year"]}</span></div>
<h3>{e(x["h"])}</h3><p>{e(x["d"])}</p><ul class="facts">{rows}</ul></article>'''

def scene(k):
    sky = {"narsingdi": ("#ffd9a0", "#6aa8ff"), "dhaka": ("#ffc9d8", "#7fb6ff"), "cumilla": ("#fff0b3", "#8ac7ff"), "chattogram": ("#ffd2a8", "#7fa6ff")}[k]
    base = f'<defs><linearGradient id="s-{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="400" height="220" fill="url(#s-{k})"/><circle cx="318" cy="64" r="26" fill="#fff6d6" opacity=".95"/>'
    if k == "narsingdi":
        art = ('<rect y="150" width="400" height="70" fill="#3b82c4"/><path d="M0 168 Q100 158 200 168 T400 168" stroke="#fff" stroke-opacity=".4" stroke-width="3" fill="none"/>'
               '<path d="M60 146 Q130 62 200 146" stroke="#e11d48" stroke-width="7" fill="none"/><path d="M200 146 Q270 62 340 146" stroke="#e11d48" stroke-width="7" fill="none"/>'
               '<path d="M96 146V104M130 146V86M165 146V98M235 146V98M270 146V86M304 146V104" stroke="#e11d48" stroke-width="2.5"/><rect x="30" y="144" width="340" height="8" rx="3" fill="#64748b"/>'
               '<circle cx="36" cy="140" r="26" fill="#2f9e5b"/><circle cx="66" cy="148" r="20" fill="#25804a"/><circle cx="372" cy="142" r="24" fill="#2f9e5b"/>')
    elif k == "dhaka":
        art = ('<rect y="170" width="400" height="50" fill="#4aa564"/><rect x="90" y="118" width="220" height="58" fill="#f4a3be"/><rect x="170" y="96" width="60" height="30" fill="#f08cac"/>'
               '<path d="M176 96Q200 44 224 96z" fill="#e8628f"/><rect x="198" y="34" width="4" height="16" fill="#be3a6a"/>'
               + "".join(f'<rect x="{104+i*26}" y="134" width="12" height="26" rx="6" fill="#fff3f7"/>' for i in range(8))
               + '<rect x="58" y="120" width="5" height="52" fill="#7a5230"/><path d="M60 122c-18-4-28 4-34 12M60 122c18-4 28 4 34 12M60 122c-6-14-2-22 0-26M60 122c8-12 18-14 26-12" stroke="#2f9e5b" stroke-width="5" fill="none" stroke-linecap="round"/>')
    elif k == "cumilla":
        art = ('<rect y="120" width="400" height="100" fill="#6fbf73"/><path d="M200 220L168 120M200 220L232 120" stroke="#475569" stroke-width="5"/>'
               + "".join(f'<path d="M{190-(i*5)} {212-i*22}H{210+(i*5)}" stroke="#7a5a3a" stroke-width="5"/>' for i in range(4))
               + '<rect x="40" y="92" width="116" height="62" rx="6" fill="#fff" stroke="#334155" stroke-width="4"/><rect x="52" y="154" width="6" height="40" fill="#334155"/><rect x="138" y="154" width="6" height="40" fill="#334155"/>'
               '<text x="98" y="118" text-anchor="middle" font-family="sans-serif" font-size="17" font-weight="700" fill="#0f172a">Cumilla</text><text x="98" y="140" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#475569">railway station</text>'
               '<circle cx="330" cy="116" r="22" fill="#2f9e5b"/><rect x="327" y="116" width="6" height="30" fill="#7a5230"/>')
    else:
        art = ('<path d="M0 150Q60 90 130 140T260 120T400 140V220H0z" fill="#3a9d5d"/><path d="M0 175Q90 130 190 170T400 160V220H0z" fill="#2c7f49"/>'
               '<path d="M120 190V122Q200 56 280 122V190" stroke="#c2410c" stroke-width="18" fill="none" stroke-linejoin="round"/><path d="M120 190V122Q200 56 280 122V190" stroke="#fdba74" stroke-width="3" fill="none" stroke-dasharray="6 8"/>'
               '<rect x="100" y="188" width="200" height="10" rx="3" fill="#92400e"/><circle cx="200" cy="108" r="11" fill="#fff" stroke="#c2410c" stroke-width="3"/>')
    return f'<svg class="scene" viewBox="0 0 400 220" role="img" aria-label="Illustration for {k.title()}" preserveAspectRatio="xMidYMid slice">{base}{art}</svg>'

def place_card(x, i=0):
    return f'''<article class="place reveal" style="--d:{i*0.08:.2f}s"><div class="sw">{scene(x["k"])}</div>
<div class="place-body"><h3><span class="ic-badge">{ic(x["icon"])}</span>{x["t"]}</h3><small>{x["c"]}</small><p>{e(x["d"])}</p></div></article>'''

def cta(depth, t="Want to know more or get in touch?", d="Read the full CV or send a message about research, writing, events or collaboration."):
    return sec(f'''<div class="cta reveal" data-a="zoom"><h2>{t}</h2><p>{d}</p>
<div class="row"><a class="btn btn-ghost" href="{link(depth, "cv")}">{ic("file")} Read the CV</a><a class="btn btn-ghost" href="{link(depth, "contact")}">{ic("mail")} Contact</a></div></div>''')

# ------------------------------------------------------------------ pages
def home():
    d = 0
    PHOTO = ('<img src="assets/img/profile.jpg" alt="Portrait of ' + NAME + '" width="400" height="400">') if os.path.exists(os.path.join(ROOT, 'assets/img/profile.jpg')) else ''
    orbit = f'''<div class="orbit reveal" data-a="zoom"><span class="ring"></span><span class="ring r2"></span>
<span class="chip c1" title="Economics">{ic("chart")}</span><span class="chip c2" title="International relations">{ic("globe")}</span>
<span class="chip c3" title="Political science">{ic("landmark")}</span><span class="chip c4" title="Research">{ic("search")}</span>
<div class="avatar"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="38" r="17" fill="rgba(255,255,255,.25)"/><path d="M16 92c2-22 16-34 34-34s32 12 34 34z" fill="rgba(255,255,255,.25)"/></svg>
<span class="init" aria-hidden="true">MSI</span>{PHOTO}</div></div>'''
    hero_ = f'''<section class="hero"><div class="container hero-grid"><div>
<span class="eyebrow reveal">{ic("compass")} Bangladesh</span>
<h1><span class="line"><span>{NAME}</span></span><span class="line"><span class="grad">Economics, development and world affairs</span></span></h1>
<p class="lead reveal" style="--d:.25s">I am a student and young researcher. I completed my Hifz in 2020 and my HSC (Alim) in 2026, and I plan to study International Relations.</p>
<span class="typed reveal" style="--d:.3s" data-typed="Research & Analysis|Geopolitics & Economics|Strategic & Systems Design|Future International Relations student">Research &amp; Analysis</span>
<div class="row reveal" style="--d:.38s;margin-top:1.4rem"><a class="btn btn-primary" href="education/">{ic("cap")} See my journey</a><a class="btn btn-ghost" href="cv/">{ic("down")} Read my CV</a></div>
</div>{orbit}</div></section>
'''
    stats = '''<section class="section" style="padding-top:0"><div class="container"><div class="stats">
<div class="stat reveal"><b data-count="3">3</b><span>Academic milestones</span></div>
<div class="stat reveal" style="--d:.07s"><b data-count="6">6</b><span>Running events</span></div>
<div class="stat reveal" style="--d:.14s"><b data-count="10">10</b><span>Courses and trainings</span></div>
<div class="stat reveal" style="--d:.21s"><b data-count="4">4</b><span>Places visited</span></div></div></div></section>
'''
    glance = sec(f'''<div class="grid g4">
<a class="card reveal tilt" href="education/" style="text-decoration:none;color:inherit"><span class="ic-badge">{ic("cap")}</span><h3>Education</h3><p>Hifz 2020, SSC 2024, HSC (Alim) 2026.</p><span class="link-more">Open {ic("arrow")}</span></a>
<a class="card reveal tilt" href="projects/" style="--d:.07s;text-decoration:none;color:inherit"><span class="ic-badge">{ic("news")}</span><h3>Projects</h3><p>Burkina Faso Today and Islamicbrief.</p><span class="link-more">Open {ic("arrow")}</span></a>
<a class="card reveal tilt" href="courses/" style="--d:.14s;text-decoration:none;color:inherit"><span class="ic-badge">{ic("layers")}</span><h3>Learning</h3><p>Saylor Academy, UNDP and training courses.</p><span class="link-more">Open {ic("arrow")}</span></a>
<a class="card reveal tilt" href="travel/" style="--d:.21s;text-decoration:none;color:inherit"><span class="ic-badge">{ic("pin")}</span><h3>Travel</h3><p>Narsingdi, Dhaka, Cumilla and Chattogram.</p><span class="link-more">Open {ic("arrow")}</span></a></div>''',
        "At a glance", "The short version, in four places.")
    car = sec(f'''<div class="carousel reveal"><div class="track">{"".join(event_card(x) .replace(" reveal", "") for x in EVENTS)}</div>
<div class="car-ctl"><button class="icon-btn" data-dir="-1" type="button" aria-label="Previous" style="transform:scaleX(-1)">{ic("arrow")}</button><div class="car-bar"><i></i></div><button class="icon-btn" data-dir="1" type="button" aria-label="Next">{ic("arrow")}</button></div></div>
<p style="margin-top:1.2rem"><a class="link-more" href="activities/">All activities and the running log {ic("arrow")}</a></p>''',
        "Beyond academics", "Leadership, participation and experiences that broaden my perspective.", alt=True)
    skills = sec(f'''<div class="grid g3">{"".join(f'<article class="card reveal" style="--d:{i*.1:.1f}s"><span class="ic-badge">{ic(s["icon"])}</span><h3>{s["t"]}</h3><p>{e(s["d"])}</p></article>' for i, s in enumerate(SKILLS))}</div>
<div class="chips reveal" style="margin-top:1.4rem">{"".join(f"<li>{i}</li>" for i in INTERESTS)}</div>''', "What I focus on", "Three skills and four fields of interest.")
    chips = "".join(f'<span class="chip2">{ic("check")}{e(n)}</span>' for g in COURSE_GROUPS for n, _, _ in g[2])
    market = sec(f'<div class="marquee reveal" aria-label="Courses and trainings"><div class="marquee-in">{chips}<span aria-hidden="true" style="display:contents">{chips}</span></div></div>', "Always learning", None, alt=True)
    nxt = sec(f'''<div class="panel-navy reveal" data-a="zoom"><h2>What comes next</h2><p>The plan for the next two years.</p><ul class="checklist">{"".join(f"<li>{ic('target')}{e(n)}</li>" for n in NEXT)}</ul></div>''')
    faq = sec(faq_html(FAQ[:4]) + f'<p style="margin-top:1rem"><a class="link-more" href="about/">More about me {ic("arrow")}</a></p>', "Quick answers", None, alt=True)
    page("", TITLE_HOME, DESC_HOME, hero_ + stats + glance + car + skills + market + nxt + faq + cta(d), [faq_ld(FAQ[:4])])

def about():
    d = 1
    facts = '''<dl class="kv"><dt>Name</dt><dd>MD Sayed Islam</dd><dt>Country</dt><dd>Bangladesh</dd><dt>Hometown region</dt><dd>Cumilla</dd>
<dt>Interests</dt><dd>Economics, development, international relations, political science</dd><dt>Skills</dt><dd>Research &amp; Analysis; Geopolitics &amp; Economics; Strategic &amp; Systems Design</dd>
<dt>Education</dt><dd>Hifz al-Qur'an (2020), SSC (2024), HSC Alim (2026)</dd><dt>Institution</dt><dd>Nayatola A U N Model Kamil Madrasah (Madrasah Education Board)</dd>
<dt>Projects</dt><dd>Burkina Faso Today, Islamicbrief</dd><dt>Next</dt><dd>Bachelor's in International Relations; IELTS (Dec 2026); SIELE Spanish B2 (Jul 2027); university application (Fall 2027)</dd>
<dt>Website</dt><dd>mdsayedislam.com</dd></dl>'''
    body = hero("about", "About " + NAME, "A student who builds discipline through learning and endurance, and wants to understand how the world works.")
    body += sec(f'''<div class="grid g2" style="align-items:start"><div class="reveal" data-a="left">
<p>I am MD Sayed Islam from Bangladesh. I completed the memorization of the Qur'an in 2020, then finished my SSC in 2024 and my HSC (Alim) in 2026 at Nayatola A U N Model Kamil Madrasah.</p>
<p>My interests are economics, development, international relations and political science. I study them through online courses (Saylor Academy and UNDP) and through two media and research projects: Burkina Faso Today and Islamicbrief.</p>
<p>Outside class I run. I have joined campus, district, national and university runs, including two half marathons in 2026, and I served on the Executive Committee of the AEMERS Math Olympic.</p>
<p>Next I plan to study International Relations at university, and I am preparing IELTS and SIELE Spanish B2 for that.</p></div>
<div class="card reveal" data-a="right"><h3>Quick facts</h3>{facts}</div></div>''', "Who I am")
    body += sec(f'''<div class="grid g4">{"".join(f'<div class="card reveal" style="--d:{i*.08:.2f}s"><span class="ic-badge">{ic(ico)}</span><h3>{t}</h3></div>' for i, (ico, t) in enumerate([("chart", "Economics"), ("compass", "Development"), ("globe", "International Relations"), ("landmark", "Political Science")]))}</div>''', "What I study", "The four fields I keep coming back to.", alt=True)
    body += sec(faq_html(FAQ), "Questions people ask", None)
    body += cta(d)
    page("about", "About MD Sayed Islam | Student of Economics and International Relations",
         "Learn who MD Sayed Islam is: a student from Bangladesh interested in economics, development, international relations and political science. Quick facts, background and plans.",
         body, [faq_ld(FAQ), {"@type": "ProfilePage", "@id": SITE + "/about/#profile", "url": SITE + "/about/", "mainEntity": {"@id": SITE + "/#person"}}], "profile")

def education():
    d = 1
    body = hero("education", "My education journey", "Qur'an, school and higher studies that shaped my values, discipline and ambition.")
    body += sec(f'<div class="edu">{"".join(edu_card(x, i) for i, x in enumerate(EDU))}</div>', "Three milestones", "Hifz in 2020, SSC in 2024 and HSC (Alim) in 2026.")
    body += sec(f'''<div class="grid g2" style="align-items:stretch"><div class="panel-navy reveal" data-a="left"><h2>Next steps</h2><ul class="checklist">{"".join(f"<li>{ic('target')}{e(n)}</li>" for n in NEXT)}</ul></div>
<div class="card reveal" data-a="right"><h2 style="font-size:1.6rem">Key achievements</h2><ul class="facts">{"".join(f'<li><span class="ic-badge">{ic(i)}</span><div><strong>{e(a)}</strong><small>{e(b)}</small></div></li>' for a, b, i in ACH)}</ul></div></div>''', "Looking ahead", None, alt=True)
    body += cta(d)
    ed = [{"@type": "EducationalOccupationalCredential", "name": n} for n in ["Hafiz Certificate (2020)", "SSC (2024)", "HSC Alim (2026)"]]
    page("education", "Education | MD Sayed Islam", "Education of MD Sayed Islam: Hifz al-Qur'an (2020), SSC (2024) and HSC Alim (2026) at Nayatola A U N Model Kamil Madrasah, and next steps toward a Bachelor's in International Relations.", body, ed)

def activities():
    d = 1
    body = hero("activities", "Beyond academics", "Leadership, participation and experiences that broaden my perspective.")
    body += sec(f'<div class="events">{"".join(event_card(x, i) for i, x in enumerate(EVENTS))}</div>', "Highlights")
    runs = "".join(f'<li class="reveal" style="--d:{i*.05:.2f}s"><span class="num">{i+1}</span><div><h3>{e(t)}</h3><time>{e(dt)} &middot; {e(n)}</time></div><span class="dist">{e(dist)}</span></li>' for i, (dt, t, dist, n) in enumerate(RUNS))
    body += sec(f'<ol class="log">{runs}</ol>', "Running events and marathons", "Six events from 2025 to 2026, from 5K runs to 21.1K half marathons.", alt=True)
    body += sec(f'''<div class="grid g2"><div class="card reveal" data-a="left"><span class="ic-badge">{ic("trophy")}</span><h3>AEMERS Math Olympic (2026)</h3><p>Executive Committee Member.</p></div>
<div class="card reveal" data-a="right"><span class="ic-badge">{ic("plane")}</span><h3>Study Abroad '25</h3><p>Event participant in an international education event.</p></div></div>''', "Leadership and learning events")
    body += cta(d)
    page("activities", "Activities & Running Events | MD Sayed Islam",
         "Running events and activities of MD Sayed Islam: DUCSU run, Narsingdi Marathon, UCR Half Marathon, Independence Run, KIDLON Virtual Night Run, and Executive Committee Member of AEMERS Math Olympic 2026.", body)

def projects():
    d = 1
    cards = "".join(f'''<article class="card reveal" style="--d:{i*.1:.1f}s"><div class="logo-tile" style="background:linear-gradient(135deg,{p["g"][0]},{p["g"][1]})">{ic(p["icon"])}</div>
<div class="t-meta"><h3 style="margin:0">{p["t"]}</h3><span class="pill on">{p["status"]}</span></div><p>{e(p["d"])}</p></article>''' for i, p in enumerate(PROJECTS))
    body = hero("projects", "Projects and initiatives", "My media and research projects with real-world impact.")
    body += sec(f'<div class="proj">{cards}</div>', "Ongoing projects", "Both projects follow policy, development and global affairs.")
    body += cta(d)
    page("projects", "Projects | MD Sayed Islam",
         "Projects by MD Sayed Islam: Burkina Faso Today, a digital media platform on news, policy and development in Burkina Faso, and Islamicbrief, a news and analysis platform on the Muslim world and global affairs.", body)

def courses():
    d = 1
    gs = ""
    for gi, (t, ico, items) in enumerate(COURSE_GROUPS):
        lis = "".join(f'<li><span class="ic-badge">{ic("check")}</span><div><strong>{e(n)}</strong><small>{e(s)}</small></div>{f'<span class="pill ok">{ic("check")} {st}</span>' if st else ""}</li>' for n, s, st in items)
        gs += f'<article class="card reveal" style="--d:{gi*.1:.1f}s"><div class="t-meta"><span class="ic-badge">{ic(ico)}</span><h3 style="margin:0">{t}</h3></div><ul class="course-list">{lis}</ul></article>'
    body = hero("courses", "Courses and learning", "Short courses and online learning to build key competencies.")
    body += sec(f'<div class="grid g2" style="align-items:start">{gs}</div>', "Courses and professional development", "Ten courses and trainings across technology, teaching, economics and governance.")
    body += cta(d)
    page("courses", "Courses & Learning | MD Sayed Islam",
         "Courses by MD Sayed Islam: Saylor Academy macroeconomics, microeconomics, economic development and political science; UNDP AI, Data and Digital for Government; computer training; Hifz and Noorani Muallim training.", body)

def travel():
    d = 1
    body = hero("travel", "Places I have visited", "Cities and destinations that enriched my learning, culture and perspective.")
    body += sec(f'<div class="places">{"".join(place_card(x, i) for i, x in enumerate(PLACES))}</div>', "Four places in Bangladesh")
    body += sec(f'''<div class="strip reveal"><div><span class="ic-badge">{ic("pin")}</span><span><b data-count="4">4</b><small>Places visited</small></span></div>
<div><span class="ic-badge">{ic("cal")}</span><span><b>2024 – 2025</b><small>Travel period</small></span></div>
<div><span class="ic-badge">{ic("layers")}</span><span><b>Academic, events, learning</b><small>Purpose of visit</small></span></div></div>''', None, alt=True)
    body += cta(d)
    page("travel", "Travel & Places Visited | MD Sayed Islam",
         "Places visited by MD Sayed Islam in Bangladesh between 2024 and 2025: Narsingdi, Dhaka, Cumilla and Chattogram, for academic work, events and learning.", body)

def skills():
    d = 1
    cards = "".join(f'''<article class="card skill reveal" style="--d:{i*.1:.1f}s"><span class="ic-badge">{ic(s["icon"])}</span><h3>{s["t"]}</h3><p>{e(s["d"])}</p>
<ul class="facts">{"".join(f'<li><span class="ic-badge">{ic("check")}</span><strong>{e(x)}</strong></li>' for x in s["ev"])}</ul></article>''' for i, s in enumerate(SKILLS))
    body = hero("skills", "Skills and interests", "What I do well, and the fields I want to go deeper in.")
    body += sec(f'<div class="grid g3" style="align-items:start">{cards}</div>', "Core skills")
    body += sec(f'''<ul class="chips reveal">{"".join(f"<li>{i}</li>" for i in INTERESTS)}</ul>''', "Fields of interest", "The areas I read, study and write about.", alt=True)
    body += sec(f'''<div class="grid g2"><div class="card reveal"><span class="ic-badge">{ic("globe")}</span><h3>Language goals</h3><p>IELTS planned for December 2026 and SIELE Spanish B2 planned for July 2027.</p></div>
<div class="card reveal" style="--d:.1s"><span class="ic-badge">{ic("cap")}</span><h3>Study goal</h3><p>Bachelor's in International Relations, with university applications for Fall 2027.</p></div></div>''', "Goals")
    body += cta(d)
    page("skills", "Skills & Interests | MD Sayed Islam",
         "Skills of MD Sayed Islam: Research & Analysis, Geopolitics & Economics, Strategic & Systems Design. Interests: economics, development, international relations and political science.", body)

def cv_md():
    L = [f"# {NAME}", "", f"Website: {SITE}", "Country: Bangladesh (hometown region: Cumilla)", "",
         "## Profile", "Student and young researcher interested in economics, development, international relations and political science. Plans to study a Bachelor's in International Relations.", "",
         "## Education"]
    for x in EDU:
        L.append(f"- {x['h']} ({x['year']}): {x['d']}")
    L += ["- Institution (SSC and HSC): Nayatola A U N Model Kamil Madrasah, Madrasah Education Board", "- Streams: SSC General (Madrasah); HSC Arts (Alim)", "", "## Projects"]
    for p in PROJECTS:
        L.append(f"- {p['t']} ({p['status']}): {p['d']}")
    L += ["", "## Skills"] + [f"- {s['t']}: {s['d']}" for s in SKILLS]
    L += ["", "## Interests", "- " + ", ".join(INTERESTS), "", "## Courses and professional development"]
    for t, _, items in COURSE_GROUPS:
        L.append(f"### {t}")
        for n, s, st in items:
            L.append(f"- {n} - {s}" + (f" ({st})" if st else ""))
    L += ["", "## Running events and marathons"] + [f"- {t} - {dt} ({dist})" for dt, t, dist, n in RUNS]
    L += ["", "## Leadership and events", "- Executive Committee Member, AEMERS Math Olympic (2026)", "- Participant: DUCSU '24 campus run, UCR (Pantonix) '24 university run, Narsingdi Run '25, Independence Run '25, Study Abroad '25 (international education event)",
          "", "## Places visited (2024-2025)"] + [f"- {x['t']}, {x['c']}: {x['d']}" for x in PLACES]
    L += ["", "## Next steps"] + [f"- {n}" for n in NEXT] + ["", f"Last updated: {TODAY}", ""]
    return "\n".join(L)

def cv():
    d = 1
    def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    ed = "".join(f"<h3>{e(x['h'])} <span class='sub'>({x['year']})</span></h3><p class='sub' style='margin:0'>{e(x['d'])}</p>" for x in EDU)
    cv_ = f'''<article class="cv" id="cv">
<div class="cv-head"><div><h1>{NAME}</h1><p class="sub">Student and young researcher | Bangladesh | <a href="{SITE}/">mdsayedislam.com</a></p></div>
<div class="row no-print"><button class="btn btn-primary" type="button" onclick="window.print()">{ic("down")} Print or save as PDF</button><a class="btn btn-ghost" href="md-sayed-islam-cv.md" download>{ic("file")} Plain text</a></div></div>
<h2>Profile</h2><p>Interested in economics, development, international relations and political science. Plans to study a Bachelor's in International Relations. Skills: Research &amp; Analysis, Geopolitics &amp; Economics, Strategic &amp; Systems Design.</p>
<h2>Education</h2>{ed}<p class="sub" style="margin-top:.6rem">SSC and HSC: Nayatola A U N Model Kamil Madrasah, Madrasah Education Board (SSC General; HSC Arts, Alim).</p>
<h2>Projects</h2>{ul([f"<strong>{p['t']}</strong> ({p['status']}): {e(p['d'])}" for p in PROJECTS])}
<h2>Skills</h2>{ul([f"<strong>{s['t']}</strong>: {e(s['d'])}" for s in SKILLS])}
<h2>Courses and professional development</h2>{"".join(f"<h3>{t}</h3>" + ul([e(n) + " - " + e(s) + (f" ({st})" if st else "") for n, s, st in items]) for t, _, items in COURSE_GROUPS)}
<h2>Leadership and events</h2>{ul(["Executive Committee Member, AEMERS Math Olympic (2026)", "Participant: DUCSU '24 campus run; UCR (Pantonix) '24 university run; Narsingdi Run '25 district marathon; Independence Run '25 national event; Study Abroad '25 international education event"])}
<h2>Running events and marathons</h2>{ul([f"{e(t)} - {e(dt)} ({dist})" for dt, t, dist, n in RUNS])}
<h2>Places visited (2024 - 2025)</h2>{ul([f"{x['t']}, {x['c']}: {e(x['d'])}" for x in PLACES])}
<h2>Next steps</h2>{ul([e(n) for n in NEXT])}
</article>'''
    body = hero("cv", "Curriculum vitae", "Everything in one place. Print it, save it as PDF, or read it as plain text.") + sec(cv_)
    page("cv", "CV | MD Sayed Islam", "Curriculum vitae of MD Sayed Islam: education, projects, skills, courses, running events, leadership and next steps. Printable and available as plain text.", body)
    write("cv/md-sayed-islam-cv.md", cv_md())

def contact():
    d = 1
    body = hero("contact", "Get in touch", "Send a message about research, writing, events or collaboration.")
    body += sec(f'''<div class="grid g2" style="align-items:start"><div class="card reveal" data-a="left"><h3>Message</h3>
<p id="noEmail" class="notice" hidden>The contact email is not set yet. Add it in <code>assets/js/config.js</code> and this form will work.</p>
<form class="form" id="contactForm" novalidate>
<label class="field">Your name<input name="name" autocomplete="name" required></label>
<label class="field">Your email<input name="email" type="email" autocomplete="email" required></label>
<label class="field">Subject<input name="subject"></label>
<label class="field">Message<textarea name="message" rows="5" required></textarea></label>
<button class="btn btn-primary" type="submit">{ic("mail")} Send message</button></form></div>
<div class="card reveal" data-a="right"><h3>Find me online</h3><p>Website: <a href="{SITE}/">mdsayedislam.com</a></p>
<p>Full background: <a href="../cv/">CV</a> &middot; <a href="../about/">About</a></p></div></div>''', None)
    page("contact", "Contact | MD Sayed Islam", "Contact MD Sayed Islam about research, writing, events or collaboration.", body)

def seo_files():
    pages = [s for s, _ in NAV]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for s in pages:
        sm += f'  <url><loc>{SITE}/{s + "/" if s else ""}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>{"1.0" if s == "" else "0.8"}</priority></url>\n'
    sm += f'  <url><loc>{SITE}/cv/md-sayed-islam-cv.md</loc><lastmod>{TODAY}</lastmod><priority>0.6</priority></url>\n</urlset>\n'
    write("sitemap.xml", sm)
    bots = ["*", "Googlebot", "Bingbot", "GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "cohere-ai", "Meta-ExternalAgent", "DuckAssistBot", "YouBot"]
    write("robots.txt", "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n")
    pg = "\n".join(f"- [{l}]({SITE}/{s + '/' if s else ''})" for s, l in NAV)
    write("llms.txt", f"# {NAME}\n\n> Student and young researcher from Bangladesh interested in economics, development, international relations and political science. Completed Hifz al-Qur'an (2020), SSC (2024) and HSC Alim (2026). Plans a Bachelor's in International Relations.\n\n## Pages\n{pg}\n\n## Machine-readable\n- [Profile JSON]({SITE}/data/profile.json)\n- [CV as plain text]({SITE}/cv/md-sayed-islam-cv.md)\n- [Full text for LLMs]({SITE}/llms-full.txt)\n")
    write("llms-full.txt", cv_md())
    prof = {"name": NAME, "website": SITE, "country": "Bangladesh", "hometownRegion": "Cumilla", "updated": TODAY,
            "interests": INTERESTS, "skills": [s["t"] for s in SKILLS],
            "education": [{"title": x["h"], "year": x["year"], "institution": None if x["year"] == "2020" else "Nayatola A U N Model Kamil Madrasah", "board": "Madrasah Education Board" if x["year"] != "2020" else "Recognized Islamic Education"} for x in EDU],
            "projects": [{"name": p["t"], "status": p["status"], "description": p["d"]} for p in PROJECTS],
            "courses": [{"group": t, "name": n, "provider": s, "status": st or None} for t, _, it in COURSE_GROUPS for n, s, st in it],
            "runningEvents": [{"date": dt, "name": t, "distance": dist} for dt, t, dist, n in RUNS],
            "leadership": ["Executive Committee Member, AEMERS Math Olympic (2026)"],
            "placesVisited": [{"name": x["t"], "country": x["c"], "note": x["d"]} for x in PLACES],
            "nextSteps": NEXT}
    write("data/profile.json", json.dumps(prof, indent=2, ensure_ascii=False) + "\n")
    write("manifest.webmanifest", json.dumps({"name": NAME, "short_name": "Sayed Islam", "start_url": "/", "display": "standalone", "background_color": "#f4f7ff", "theme_color": "#1740d6",
          "icons": [{"src": "/assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2) + "\n")
    write("assets/js/config.js", "/* Site settings. Put the public contact email here so the contact form works. */\nwindow.SITE_CONFIG = { email: \"\" };\n")
    write("assets/img/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a2a8f"/><stop offset=".6" stop-color="#1740d6"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient></defs><rect width="40" height="40" rx="10" fill="url(#g)"/><path d="M26 13.5c-1.6-1.6-3.6-2.2-5.8-2.2-3.3 0-5.6 1.7-5.6 4.3 0 6 11.2 3.4 11.2 8.2 0 2.2-2 3.6-5.2 3.6-2.5 0-4.7-.9-6.2-2.6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>\n')

def pages_404():
    out = head("Page not found | MD Sayed Islam", "This page does not exist. Go back to the home page.", "", 0).replace('content="index, follow', 'content="noindex, follow')
    out = out.replace(f'<link rel="canonical" href="{SITE}/">', "")
    body = f'''<section class="page-hero"><div class="container"><h1>Page not found</h1><p>This page does not exist or has moved.</p>
<div class="row" style="margin-top:1.2rem"><a class="btn btn-primary" href="/">{ic("arrow")} Go to home</a></div></div></section>'''
    import re
    t = re.sub(r'(href|src)="(assets/|manifest)', r'\1="/\2', out + header("", 0) + body + footer(0)).replace('href="./"', 'href="/"')
    write("404.html", t)

if __name__ == "__main__":
    home(); about(); education(); activities(); projects(); courses(); travel(); skills(); cv(); contact(); seo_files(); pages_404()
    print("built")
