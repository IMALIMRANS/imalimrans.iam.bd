"""Generates the MD Sayed Islam portfolio (plain HTML/CSS/JS).
Edit the DATA below (or the HTML files directly), then run:  python3 build.py
"""

import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = "https://mdsayedislam.com"

NAME = "MD Sayed Islam"

import datetime
TODAY = datetime.date.today().isoformat()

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

COURSE_GROUPS = [
 ("Computer & Digital Technology", "cpu", [("Computer Training Course", "Practical computer and digital skills (Save the Children, 30 April 2025)", "")]),
 ("Islamic Education & Teaching", "book", [("Hifz Muallim Training Course", "Teacher training for Qur'an memorization (2024)", ""), ("Noorani Muallim Training Course", "Teacher training for Noorani Qaida (2024)", ""),
   ("Islamic Science (Level 1)", "ZAD Academy (2026)", "Ongoing")]),
 ("Economics, Governance & Political Science", "chart", [
   ("Principles of Macroeconomics", "Saylor Academy (Online Course, 19 Nov 2026)", "Completed"),
   ("Principles of Microeconomics", "Saylor Academy (Online Course, 2026)", ""),
   ("Economic Development", "Saylor Academy (Online Course)", "Completed"),
   ("Introduction to Political Science", "Saylor Academy (Online Course, 2026)", ""),
   ("Monetary History", "Course (2026)", ""),
   ("AI for Government", "UNDP (2026)", ""), ("Data for Government", "UNDP (19 Nov 2026)", ""), ("Digital for Government", "UNDP (2026)", "")]),
]

SKILLS = [
 dict(t="Research & Analysis", icon="search", d="Reading reports, data and policy documents, then turning them into clear, usable insight.",
      ev=["Media and research projects: Burkina Faso Today, IslamicBrief", "Saylor Academy economics and political science courses"], w=.9),
 dict(t="Geopolitics & Economics", icon="globe", d="Understanding how economies, states and global affairs shape one another.",
      ev=["Macroeconomics, Microeconomics, Economic Development", "Next step: Bachelor's in International Relations"], w=.85),
 dict(t="Strategic & Systems Design", icon="layers", d="Connecting policy, data and people into plans that work as a whole.",
      ev=["UNDP: AI, Data and Digital for Government", "Executive, Aemers Math Olympiad 2026"], w=.8),
]

PLACES = [
 dict(k="narsingdi", t="Narsingdi", c="Bangladesh", d="Visited for events and programs.", icon="pin"),
 dict(k="dhaka", t="Dhaka", c="Bangladesh", d="Capital city and a center of learning and opportunities.", icon="landmark"),
 dict(k="cumilla", t="Cumilla", c="Bangladesh", d="My hometown region and academic hub.", icon="train"),
 dict(k="chattogram", t="Chattogram", c="Bangladesh", d="Visited for academic and education events.", icon="cap"),
 dict(k="sylhet", t="Sylhet", c="Bangladesh", d="Visited during my travels across Bangladesh.", icon="pin"),
 dict(k="coxsbazar", t="Cox's Bazar", c="Bangladesh", d="Visited during my travels across Bangladesh.", icon="pin"),
 dict(k="sreemangal", t="Sreemangal", c="Bangladesh", d="Visited during my travels across Bangladesh.", icon="pin"),
 dict(k="sajek", t="Sajek", c="Bangladesh", d="A hill valley in Rangamati, known for its clouds, green hills and sunrise views.", icon="compass"),
 dict(k="khagrachhari", t="Khagrachhari", c="Bangladesh", d="Visited during my travels across Bangladesh.", icon="compass"),
 dict(k="noakhali", t="Noakhali", c="Bangladesh", d="Visited during my travels across Bangladesh.", icon="pin"),
]

INTERESTS = ["Economics", "Development", "International Relations", "Political Science"]

FAQ = [
 ("Who is MD Sayed Islam?", "MD Sayed Islam is a student and young researcher from Bangladesh. He completed Hifz al-Qur'an in 2020, SSC in 2024 and HSC (Alim) in 2026 at Nayatola A U N Model Kamil Madrasah. He is interested in economics, development, international relations and political science."),
 ("What will he study next?", "He plans to study a Bachelor's in International Relations. His plan: IELTS in December 2026, SIELE Spanish B2 in July 2027 and university applications for Fall 2027."),
 ("What projects does he run?", "Two ongoing media and research projects: Burkina Faso Today (news, policy and development in Burkina Faso) and IslamicBrief (news and analysis on the Muslim world, policy and global affairs)."),
 ("What are his main skills?", "Research & Analysis, Geopolitics & Economics, and Strategic & Systems Design."),
 ("Which running events has he joined?", "Hero Inspiring Bangladesh Independence Run (2025), KIDLON Virtual Night Run Uttara 15K (2025), July Run 5K – Run for Freedom (2025), DUCSU July Run Season 2 5K (2026), UCR Half Marathon Edition 5 21.1K (2026) and Narsingdi Marathon 21.1K (2026)."),
 ("Where can I read his full CV?", "On the CV page at " + SITE + "/cv/ (printable), or as plain text at " + SITE + "/cv/md-sayed-islam-cv.md."),
]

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

DESCS = {'': 'MD Sayed Islam is a student from Bangladesh studying economics, development and international relations. See his education, projects, runs, courses and CV.', 'about': 'About MD Sayed Islam: a student from Bangladesh interested in economics, development, international relations and political science. His story, facts and plans.', 'education': "Education of MD Sayed Islam: Hifz al-Qur'an (2020), SSC (2024) and HSC Alim (2026), plus his next steps toward a Bachelor's in International Relations.", 'activities': 'Activities of MD Sayed Islam: campus, district, national and university runs, two half marathons in 2026, and a Math Olympiad committee role.', 'projects': 'Projects by MD Sayed Islam: Burkina Faso Today, on news, policy and development, and IslamicBrief, on the Muslim world and global affairs.', 'courses': 'Courses by MD Sayed Islam: Saylor Academy economics and political science, UNDP AI, Data and Digital for Government, computer and teacher training.', 'skills': 'Skills of MD Sayed Islam: Research & Analysis, Geopolitics & Economics and Strategic & Systems Design, with interests in development and political science.'}
TITLES = {'': 'MD Sayed Islam | Economics, Development & World Affairs', 'about': 'About MD Sayed Islam | Economics & International Relations'}

def head(title, desc, slug, depth, extra=None, otype="website"):
    title = TITLES.get(slug, title); desc = DESCS.get(slug, desc)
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
<meta name="theme-color" content="#2850f0">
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{p}assets/css/site.css">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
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
<div><h4>Pages</h4><ul class="two">{cols}</ul></div>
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
<script src="{p}assets/js/enhance.js"></script>
<script src="{p}assets/js/ui.js"></script>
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

def cta(depth, t="Want to know more or get in touch?", d="Read the full CV or send a message about research, writing, events or collaboration."):
    return sec(f'''<div class="cta reveal" data-a="zoom"><h2>{t}</h2><p>{d}</p>
<div class="row"><a class="btn btn-primary" href="{link(depth, "cv")}">{ic("file")} Read the CV</a><a class="btn btn-ghost" href="{link(depth, "contact")}">{ic("mail")} Contact</a></div></div>''')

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
    L += ["", "## Running events and marathons"] + [f"- {t} - {dt} ({dist or n})" for dt, t, dist, n in RUNS]
    L += ["", "## Leadership and events", "- Executive, Math Olympiad 2026, Aemers LLC (10 March 2026)", "- Participant, Undergraduate Scholarship Bootcamp, Cohort 10, Aemers LLC (15–16 November 2025)", "- Participant: DUCSU '24 campus run, UCR (Pantonix) '24 university run, Narsingdi Run '25, Independence Run '25, Study Abroad '25 (international education event)",
          "", "## Places visited"] + [f"- {x['t']}, {x['c']}: {x['d']}" for x in PLACES]
    L += ["", "## Next steps"] + [f"- {n}" for n in NEXT] + ["", f"Last updated: {TODAY}", ""]
    return "\n".join(L)

def cv():
    d = 1
    def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    ed = "".join(f"<h3>{e(x['h'])} <span class='sub'>({x['year']})</span></h3><p class='sub' style='margin:0'>{e(x['d'])}</p>" for x in EDU)
    cv_ = f'''<article class="cv" id="cv">
<div class="cv-head"><div><h2 class="cv-name">{NAME}</h2><p class="sub">Student and young researcher | Bangladesh | <a href="{SITE}/">mdsayedislam.com</a></p></div>
<div class="row no-print"><button class="btn btn-primary" type="button" onclick="window.print()">{ic("down")} Print or save as PDF</button><a class="btn btn-ghost" href="md-sayed-islam-cv.md" download>{ic("file")} Plain text</a></div></div>
<h2>Profile</h2><p>Interested in economics, development, international relations and political science. Plans to study a Bachelor's in International Relations. Skills: Research &amp; Analysis, Geopolitics &amp; Economics, Strategic &amp; Systems Design.</p>
<h2>Education</h2>{ed}<p class="sub" style="margin-top:.6rem">SSC and HSC: Nayatola A U N Model Kamil Madrasah, Madrasah Education Board (SSC General; HSC Arts, Alim).</p>
<h2>Projects</h2>{ul([f"<strong>{p['t']}</strong> ({p['status']}): {e(p['d'])}" for p in PROJECTS])}
<h2>Skills</h2>{ul([f"<strong>{s['t']}</strong>: {e(s['d'])}" for s in SKILLS])}
<h2>Courses and professional development</h2>{"".join(f"<h3>{t}</h3>" + ul([e(n) + " - " + e(s) + (f" ({st})" if st else "") for n, s, st in items]) for t, _, items in COURSE_GROUPS)}
<h2>Leadership and events</h2>{ul(["Executive, Math Olympiad 2026, Aemers LLC (10 March 2026)", "Participant, Undergraduate Scholarship Bootcamp, Cohort 10, Aemers LLC (15–16 November 2025)", "Participant: DUCSU '24 campus run; UCR (Pantonix) '24 university run; Narsingdi Run '25 district marathon; Independence Run '25 national event; Study Abroad '25 international education event"])}
<h2>Running events and marathons</h2>{ul([f"{e(t)} - {e(dt)} ({dist or n})" for dt, t, dist, n in RUNS])}
<h2>Places visited</h2>{ul([f"{x['t']}, {x['c']}: {e(x['d'])}" for x in PLACES])}
<h2>Next steps</h2>{ul([e(n) for n in NEXT])}
</article>'''
    body = hero("cv", "Curriculum vitae", "Everything in one place. Print it, save it as PDF, or read it as plain text.") + sec(cv_)
    page("cv", "CV | MD Sayed Islam", "Curriculum vitae of MD Sayed Islam: education, projects, skills, courses, running events, leadership and next steps. Printable and available as plain text.", body)
    write("cv/md-sayed-islam-cv.md", cv_md())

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
            "runningEvents": [{"date": dt, "name": t, "distance": dist or n} for dt, t, dist, n in RUNS],
            "leadership": ["Executive, Math Olympiad 2026, Aemers LLC (10 March 2026)", "Participant, Undergraduate Scholarship Bootcamp, Cohort 10, Aemers LLC (15–16 November 2025)"],
            "placesVisited": [{"name": x["t"], "country": x["c"], "note": x["d"]} for x in PLACES],
            "nextSteps": NEXT}
    write("data/profile.json", json.dumps(prof, indent=2, ensure_ascii=False) + "\n")
    write("manifest.webmanifest", json.dumps({"name": NAME, "short_name": "Sayed Islam", "start_url": "/", "display": "standalone", "background_color": "#eaf0ff", "theme_color": "#2850f0",
          "icons": [{"src": "/assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2) + "\n")
    if not os.path.exists(os.path.join(ROOT, "assets/js/config.js")):
        write("assets/js/config.js", "/* Site settings. Put the public contact email here so the contact form works. */\nwindow.SITE_CONFIG = { email: \"\" };\n")
    write("assets/img/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a2a8f"/><stop offset=".6" stop-color="#1740d6"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient></defs><rect width="40" height="40" rx="10" fill="url(#g)"/><path d="M26 13.5c-1.6-1.6-3.6-2.2-5.8-2.2-3.3 0-5.6 1.7-5.6 4.3 0 6 11.2 3.4 11.2 8.2 0 2.2-2 3.6-5.2 3.6-2.5 0-4.7-.9-6.2-2.6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>\n')

IC["camera"] = '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>'

IMGS = {
 "bft_banner": ("project-bft-banner.jpg", 1100, 428, "Burkina Faso Today: logo, tagline The Pulse of Burkina Faso, and the news site shown on a laptop and a phone"),
 "bft_poster": ("project-bft-poster.jpg", 1100, 1100, "Burkina Faso Today poster with the flag map of Burkina Faso, a golden monument at sunset and the website address"),
 "ib_logo": ("project-islamicbrief-logo.jpg", 1400, 466, "IslamicBrief logo: News, Analysis, Muslim World, Perspectives"),
 "ducsu_poster": ("DUCSU.png", 1672, 941, "Poster: DUCSU '24 campus run, participant"),
 "ev_narsingdi": ("event-narsingdi-run-2025.jpg", 1536, 1024, "Poster: Narsingdi Run '25, district marathon, participant"),
 "ev_ucr": ("event-ucr-pantonix-2024.jpg", 1536, 1024, "Poster: UCR (Pantonix) '24 university run, participant"),
 "ev_math": ("event-math-olympiad-2026.jpg", 1536, 1024, 'Poster: Math Olympiad 2026, Executive, Aemers LLC, 10 March 2026'),
 "ev_scholar": ("event-scholarship-bootcamp-2025.jpg", 1600, 900, 'Poster: Undergraduate Scholarship Bootcamp, Cohort 10, participant, 15 to 16 November 2025'),
 "ev_abroad": ("event-study-abroad-2025.jpg", 1600, 900, "Poster: Study Abroad '25, event participant, international education"),
 "c_computer": ("course-computer-training.jpg", 1600, 900, 'Computer Training Course, Save the Children, 30 April 2025'),
 "c_digital": ("course-digital-for-government.jpg", 1600, 900, 'Digital for Government, UNDP 2026'),
 "c_data": ("course-data-for-government.jpg", 1600, 900, 'Data for Government, UNDP, 19 November 2026'),
 "c_ai": ("course-ai-for-government.jpg", 1600, 900, 'AI for Government, UNDP 2026'),
 "c_monetary": ("course-monetary-history.jpg", 1600, 900, 'Monetary History course 2026'),
 "c_polsci": ("course-intro-political-science.jpg", 1600, 900, 'Introduction to Political Science, Saylor Academy 2026'),
 "c_econdev": ("course-economic-development.jpg", 1600, 900, 'Economic Development, Saylor Academy online course'),
 "c_micro": ("course-microeconomics.jpg", 1600, 900, 'Principles of Microeconomics, Saylor Academy 2026'),
 "c_macro": ("course-macroeconomics.jpg", 1600, 900, 'Principles of Macroeconomics, Saylor Academy, 19 November 2026'),
 "c_islam": ("course-islamic-science.jpg", 1600, 900, 'Islamic Science Level 1, ZAD Academy 2026'),
 "c_noorani": ("course-noorani-muallim.jpg", 1600, 900, 'Noorani Muallim Training Course 2024'),
 "c_hifz": ("course-hifz-muallim.jpg", 1600, 900, 'Hifz Muallim Training Course 2024'),
 "hero_global": ("learning-global-affairs.jpg", 1600, 900, 'Desk with a laptop, a globe and books on global affairs, development and international relations'),
 "place_narsingdi": ("place-narsingdi.jpg", 897, 981, 'Illustration of Narsingdi'),
 "place_dhaka": ("place-dhaka.jpg", 876, 981, 'Illustration of Dhaka'),
 "place_cumilla": ("place-cumilla.jpg", 894, 981, 'Illustration of Cumilla'),
 "place_chattogram": ("place-chattogram.jpg", 885, 981, 'Illustration of Chattogram'),
 "place_sylhet": ("place-sylhet.jpg", 891, 981, 'Illustration of Sylhet'),
 "place_coxsbazar": ("place-coxsbazar.jpg", 897, 1008, "Illustration of Cox's Bazar"),
 "place_sreemangal": ("place-sreemangal.jpg", 876, 1008, 'Illustration of Sreemangal'),
 "place_sajek": ("place-sajek.jpg", 894, 1008, 'Illustration of Sajek'),
 "place_khagrachhari": ("place-khagrachhari.jpg", 885, 1008, 'Illustration of Khagrachhari'),
 "place_noakhali": ("place-noakhali.jpg", 891, 1008, 'Illustration of Noakhali'),
 "sajek1": ("travel-sajek-01.jpg", 1600, 1201, 'Sitting at a hilltop viewpoint above the green Sajek hills under a cloudy sky'),
 "sajek2": ("travel-sajek-02.jpg", 1600, 1201, 'Resting on a rocky viewpoint with layered clouds over the Sajek valley'),
 "sajek3": ("travel-sajek-03.jpg", 1600, 900, 'Selfie of two friends in a colourful local jeep on the way up to Sajek'),
 "sajek4": ("travel-sajek-04.jpg", 1201, 1600, 'Standing on a grassy hillside with mountains behind, Sajek'),
 "sajek5": ("travel-sajek-05.jpg", 1201, 1600, 'Standing between two mossy boulders with the valley and clouds behind'),
 "sajek6": ("travel-sajek-06.jpg", 1201, 1600, 'Standing on a green hill under a cloudy sky, Sajek'),
 "sajek7": ("travel-sajek-07.jpg", 1201, 1600, 'Leaning on a wooden bench at a hill viewpoint in Sajek'),
 "sajek8": ("travel-sajek-08.jpg", 1201, 1600, 'Sitting on a hill path with trees and hills in the background'),
 "sajek9": ("travel-sajek-09.jpg", 1201, 1600, 'Two friends at a hill viewpoint with mountains behind'),
 "sajek10": ("travel-sajek-10.jpg", 1201, 1600, 'Local jeep parked under a big tree on the Sajek road'),
 "sajek11": ("travel-sajek-11.jpg", 1600, 1201, 'A cup of tea on a wooden railing with the Sajek hills in the distance'),
 "sajek12": ("travel-sajek-12.jpg", 1069, 1600, 'Two friends sitting on a bench looking out over the clouds and hills'),
 "sajek13": ("travel-sajek-13.jpg", 1600, 900, 'Selfie of two friends at a covered viewpoint above the valley'),
 "wing": ("travel-airplane-wing.jpg", 387, 516, "Aircraft wing above the clouds at sunset"),
 "map": ("travel-world-map.jpg", 700, 438, "World map with a model airplane on top"),
 "finish": ("activities-finish-line.jpg", 540, 360, "Runner crossing a finish line ribbon on a running track"),
 "du_red": ("dhaka-red-brick-building.jpg", 399, 261, "Red brick university building beside a green lawn"),
 "ducsu": ("dhaka-ducsu-building.jpg", 597, 335, "Dhaka University Central Students' Union (DUCSU) building"),
 "court": ("cumilla-green-court.jpg", 326, 312, "Green sports court in front of a long white building"),
 "greenery": ("cumilla-greenery.jpg", 246, 138, "Green treetops with blue buildings seen from above"),
 "cu1": ("chattogram-university-gate-1.jpg", 729, 409, "University of Chittagong entrance gate and tree-lined road"),
 "cu2": ("chattogram-university-gate-2.jpg", 1600, 1067, "University of Chittagong gate with students outside"),
 "night": ("cumilla-night-aerial.jpg", 547, 365, "Aerial view of a city at night with lit roads"),
 "train": ("cumilla-train.jpg", 389, 280, "Blue and yellow train at a station platform"),
 "ahsan": ("dhaka-ahsan-manzil.jpg", 738, 411, "Ahsan Manzil, the pink palace museum in Dhaka"),
 "bridge": ("dhaka-aerial-bridge.jpg", 515, 388, "Aerial view of a river with an arched bridge and the city"),
 "martyrs": ("national-martyrs-memorial.jpg", 678, 452, "National Martyrs' Memorial with a lotus pond"),
}

SLOTS = []

def _p(depth): return "../" * depth

def photo(key, depth, ar="16/10", rv=False, eager=False):
    f, w, h, alt = IMGS[key]; p = _p(depth)
    ld = "" if eager else ' loading="lazy"'
    return (f'<figure class="ph{" reveal" if rv else ""}" style="--ar:{ar}">'
            f'<img class="bg" src="{p}assets/img/{f}" alt="" aria-hidden="true"{ld} decoding="async">'
            f'<img src="{p}assets/img/{f}" alt="{e(alt)}" width="{w}" height="{h}"{ld} decoding="async"></figure>')

def art(icon, g1, g2, ar="16/10"):
    return f'<div class="ph art" style="--ar:{ar};--g1:{g1};--g2:{g2}">{ic(icon)}</div>'

def tile(title, meta, icon, media_html, pill="", href=None, d=0.0, rv=True, num=None):
    tag = "a" if href else "article"
    h = f' href="{href}"' if href else ""
    pl = (f'<span class="pill glass">{pill}</span>' if pill else "")
    return (f'<{tag} class="tile spot{" reveal" if rv else ""}"{h} style="--d:{d:.2f}s"><div class="tile-top">{media_html}{pl}</div>'
            f'<div class="tile-bot"><span class="ic-badge{" num" if num else ""}">{f"{num:02d}" if num else ic(icon)}</span><div><h3>{e(title)}</h3><p>{e(meta)}</p></div></div></{tag}>')

RUNS = [
 ("28 Feb 2025", "Hero Inspiring Bangladesh Independence Run", "", "National run"),
 ("1 Apr – 10 Jun 2025", "KIDLON Virtual Night Run Uttara 15K", "15K", "Virtual run"),
 ("2 Aug 2025", "July Run 5K – Run for Freedom", "5K", ""),
 ("5 Aug 2026", "DUCSU July Run – Season 2", "5K", ""),
 ("9 Oct 2026", "UCR Half Marathon – Edition 5", "21.1K", "Half marathon"),
 ("23 Oct 2026", "Narsingdi Marathon", "21.1K", "Half marathon"),
]

EVENTS = [   # serial order: by year, then by date where known
 dict(year="2024", t="DUCSU '24", kind="Campus Run", role="Participant", icon="pulse", m=("img", "ducsu_poster")),
 dict(year="2024", t="UCR (Pantonix) '24", kind="University Run", role="Participant", icon="pulse", m=("img", "ev_ucr")),
 dict(year="2025", t="Independence Run '25", kind="National Event", role="Participant", icon="flag", m=("img", "martyrs")),
 dict(year="2025", t="Narsingdi Run '25", kind="District Marathon", role="Participant", icon="pulse", m=("img", "ev_narsingdi")),
 dict(year="2025", t="Study Abroad '25", kind="Event Participant", role="International Education", icon="plane", m=("img", "ev_abroad")),
 dict(year="2025", t="Scholarship Bootcamp", kind="Undergraduate Scholarship Bootcamp, Cohort 10", role="Participant, 15–16 Nov 2025", icon="cap", m=("img", "ev_scholar")),
 dict(year="2026", t="Math Olympiad 2026", kind="Executive", role="Aemers LLC, 10 Mar 2026", icon="trophy", m=("img", "ev_math")),
]

PROJECTS = [
 dict(t="Burkina Faso Today", url="https://www.burkinafasotoday.com", icon="globe", g=("#b45309", "#f59e0b"), status="Ongoing", slot="project-burkina-faso-today.jpg",
      d="A digital media platform on Burkina Faso, covering news, policy and development.", tags=["Media", "Policy", "Development"]),
 dict(t="IslamicBrief", icon="news", g=("#0a2a8f", "#0ea5e9"), status="Ongoing", slot="project-islamicbrief.jpg",
      d="A news and analysis platform on the Muslim world, policy and global affairs.", tags=["News", "Analysis", "Global affairs"]),
]

ROAD = [("Dec 2026", "IELTS", "English language test"), ("Jul 2027", "SIELE Spanish B2", "Spanish language certificate"),
        ("Fall 2027", "University application", "Applying for the next degree"), ("Goal", "Bachelor's in International Relations", "The degree I am working toward")]

def hero(slug, h, sub, depth=1, aside=""):
    label = dict(NAV)[slug]
    txt = (f'<nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{link(depth, "")}">Home</a><span aria-hidden="true">/</span><span>{label}</span></nav>'
           f'<h1 class="reveal" style="--d:.05s">{h}</h1><p class="reveal" style="--d:.12s">{sub}</p>')
    inner = f'<div class="hero2"><div>{txt}</div><div class="reveal" data-a="zoom" style="--d:.15s">{aside}</div></div>' if aside else txt
    return f'<section class="page-hero"><div class="container">{inner}</div></section>\n'

def roadmap(depth):
    stops = "".join(f'<li class="stop" style="--d:{i*.2:.1f}s"><small>{a}</small><strong>{e(b)}</strong><span>{e(c)}</span></li>' for i, (a, b, c) in enumerate(ROAD))
    return f'<div class="panel-navy reveal" data-a="zoom"><h2>What comes next</h2><p>The plan for the next two years.</p><ol class="road">{stops}</ol></div>'

STORY_Q = "My roots lie in a rural village, but my vision reaches far beyond borders."
STORY_P = [
 "Growing up in a rural community and later living in the capital exposed me to two contrasting realities within the same country. Traveling across districts, observing the diverse educational environments of schools and madrasas, and meeting people from all walks of life helped me gain a deeper understanding of people’s lived realities, unequal opportunities, and the realities of development.",
 "I gradually realized that GDP growth alone does not define human progress, nor does a single curriculum ensure equal educational opportunities for everyone. These everyday observations led me to question conventional ideas about economics, education, social inequality, and development.",
 "Later, my experiences in education, organizations, international initiatives, leadership, and technology broadened my perspective and taught me to think beyond conventional boundaries. These experiences sparked a deeper interest in international relations, diplomacy, the global economy, development policy, and research. I believe that to truly understand the world, we must question, observe, and examine complex realities from multiple perspectives.",
 "My journey started in a rural village, but my curiosity knows no borders. Through every experience and every question, I seek to understand the wider world, and this journey is still unfolding.",
]

def story():
    paras = "".join(f"<p>{e(x)}</p>" for x in STORY_P)
    return (f'<section id="story" class="section story-sec"><div class="container"><div class="story glass reveal" data-a="zoom">'
            f'<span class="eyebrow">{ic("compass")} My story</span><div class="story-grid"><div><blockquote class="story-q">{e(STORY_Q)}</blockquote><div class="story-steps" aria-hidden="true"><span>Village roots</span><span>Capital city</span><span>Global curiosity</span></div></div>'
            f'<div class="story-body">{paras}</div></div></div></div></section>\n')

def who_block(depth, alt=False):
    badges = (f'<span class="badge-f b1">{ic("book")} Hafiz, 2020</span><span class="badge-f b2">{ic("cap")} HSC (Alim), 2026</span>'
              f'<span class="badge-f b3">{ic("pin")} Bangladesh</span>')
    txt = '''<p class="who-lead">Turning discipline into understanding, from the Qur'an to world affairs.</p>
<div class="clamp">
<p>I am <strong>MD Sayed Islam</strong>, a student and young researcher from Bangladesh. I work at the meeting point of <strong>economics, development, international relations and political science</strong>.</p>
<p>I completed my <strong>Hifz al-Qur'an in 2020</strong>, a journey that built discipline, focus and strong values. I then finished my <strong>SSC in 2024</strong> and my <strong>HSC (Alim) in 2026</strong> at Nayatola A U N Model Kamil Madrasah, and I am now preparing for a <strong>Bachelor's in International Relations</strong>.</p>
<p>I keep learning through <strong>Saylor Academy and UNDP courses</strong>, and I run two ongoing media and research platforms: <strong>Burkina Faso Today</strong> and <strong>IslamicBrief</strong>. Outside class I build endurance as a runner, with <strong>two half marathons (21.1K) in 2026</strong>, and I served as an <strong>Executive of the Aemers Math Olympiad 2026</strong> and joined the <strong>Undergraduate Scholarship Bootcamp (Cohort 10)</strong>.</p>
<p>My next steps are IELTS in December 2026, SIELE Spanish B2 in July 2027 and university applications for Fall 2027.</p>
</div>
<button class="link-more" type="button" data-toggle>See more {down}</button>
<div class="mini"><div><b>2020</b><span>Hifz completed</span></div><div><b>2026</b><span>HSC (Alim)</span></div><div><b>2 x 21.1K</b><span>Half marathons, 2026</span></div></div>'''.replace("{down}", ic("arrow").replace('class="ic "', 'class="ic" style="transform:rotate(90deg)"'))
    body = (f'<div class="who-grid"><div class="who-photo reveal" data-a="left">{slot("profile.jpg", "Portrait of MD Sayed Islam", depth, "4/5", fb=("user", "#0a2a8f", "#0ea5e9", "MSI"))}{badges}</div>'
            f'<div class="reveal" data-a="right">{txt}</div></div>')
    return sec(body, 'Who <span class="grad">am I?</span>', "A student of the big questions: how economies grow, how states cooperate and how people build better futures.", alt=alt, center=True).replace('<section class="section', '<section id="who" class="section who', 1)

def about():
    d = 1
    facts = '''<dl class="kv"><dt>Name</dt><dd>MD Sayed Islam</dd><dt>Country</dt><dd>Bangladesh</dd><dt>Hometown region</dt><dd>Cumilla</dd>
<dt>Interests</dt><dd>Economics, development, international relations, political science</dd><dt>Skills</dt><dd>Research &amp; Analysis; Geopolitics &amp; Economics; Strategic &amp; Systems Design</dd>
<dt>Education</dt><dd>Hifz al-Qur'an (2020), SSC (2024), HSC Alim (2026)</dd><dt>Institution</dt><dd>Nayatola A U N Model Kamil Madrasah (Madrasah Education Board)</dd>
<dt>Projects</dt><dd>Burkina Faso Today, IslamicBrief</dd><dt>Next</dt><dd>Bachelor's in International Relations; IELTS (Dec 2026); SIELE Spanish B2 (Jul 2027); university application (Fall 2027)</dd>
<dt>Website</dt><dd>mdsayedislam.com</dd></dl>'''
    body = hero("about", "About " + NAME, "A student who builds discipline through learning and endurance, and wants to understand how the world works.")
    body += story() + who_block(1).replace('<section id="who" ', '<section ')
    body += sec(f'<div class="card reveal" style="max-width:860px;margin-inline:auto"><h3>Quick facts</h3>{facts}</div>', None, alt=True)
    body += sec(f'''<div class="grid g4">{"".join(f'<div class="card spot reveal" style="--d:{i*.08:.2f}s"><span class="ic-badge">{ic(ico)}</span><h3>{t}</h3></div>' for i, (ico, t) in enumerate([("chart", "Economics"), ("compass", "Development"), ("globe", "International Relations"), ("landmark", "Political Science")]))}</div>''', "What I study", "The four fields I keep coming back to.")
    body += sec(faq_html(FAQ), "Questions people ask", None, alt=True)
    body += cta(d)
    page("about", "About MD Sayed Islam | Student of Economics and International Relations",
         "Learn who MD Sayed Islam is: a student from Bangladesh interested in economics, development, international relations and political science. Quick facts, background and plans.",
         body, [faq_ld(FAQ), {"@type": "ProfilePage", "@id": SITE + "/about/#profile", "url": SITE + "/about/", "mainEntity": {"@id": SITE + "/#person"}}], "profile")

CAT = {"Computer Training Course": "tech", "Hifz Muallim Training Course": "teach", "Noorani Muallim Training Course": "teach",
       "Principles of Macroeconomics": "econ", "Principles of Microeconomics": "econ", "Economic Development": "econ",
       "Introduction to Political Science": "gov", "Islamic Science (Level 1)": "islam", "Monetary History": "econ", "AI for Government": "gov", "Data for Government": "gov", "Digital for Government": "gov"}

CATS = {"islam": ("Islamic Studies", "book", "#8a5a00", "#e8a21c"), "tech": ("Technology", "cpu", "#0b7a5a", "#14b8a6"), "teach": ("Teaching", "book", "#5b2bd9", "#a855f7"),
        "econ": ("Economics", "chart", "#1740d6", "#0891d9"), "gov": ("Governance", "landmark", "#0b5ea8", "#22b3e8")}

CICON = {"AI for Government": "cpu", "Data for Government": "layers", "Digital for Government": "code"}

COURSE_IMG = {"Computer Training Course": "c_computer", "Hifz Muallim Training Course": "c_hifz", "Noorani Muallim Training Course": "c_noorani",
              "Islamic Science (Level 1)": "c_islam", "Principles of Macroeconomics": "c_macro", "Principles of Microeconomics": "c_micro",
              "Economic Development": "c_econdev", "Introduction to Political Science": "c_polsci", "Monetary History": "c_monetary",
              "AI for Government": "c_ai", "Data for Government": "c_data", "Digital for Government": "c_digital"}

def courses():
    d = 1
    ts = ""
    i = 0
    for _, _, items in COURSE_GROUPS:
        for n, s, st in items:
            c = CAT[n]; lab, ico, g1, g2 = CATS[c]
            ico = CICON.get(n, ico)
            m = photo(COURSE_IMG[n], d, "16/9") if n in COURSE_IMG else art(ico, g1, g2, "16/9")
            t = tile(n, s, ico, m, (st or lab), d=(i % 3) * .07)
            ts += t.replace('class="tile spot reveal"', f'class="tile spot reveal" data-cat="{c}"', 1)
            i += 1
    flt = '<div class="filters" data-filters role="group" aria-label="Filter courses"><button class="fbtn" type="button" data-f="all" aria-pressed="true">All</button>' + "".join(f'<button class="fbtn" type="button" data-f="{k}" aria-pressed="false">{v[0]}</button>' for k, v in CATS.items()) + '</div>'
    body = hero("courses", "Courses and learning", "Short courses and online learning to build key competencies.", aside=photo("hero_global", d, "16/9", False, True))
    body += sec(flt + f'<p id="fcount" class="sec-note" style="color:var(--muted);font-weight:600">{i} courses</p><div class="tiles">{ts}</div>', "Courses and professional development", "Technology, teaching, Islamic studies, economics and governance.")
    body += cta(d)
    page("courses", "Courses & Learning | MD Sayed Islam",
         "Courses by MD Sayed Islam: Saylor Academy macroeconomics, microeconomics, economic development and political science; UNDP AI, Data and Digital for Government; computer training; Hifz and Noorani Muallim training.", body)

TRAVEL = [
 dict(k="narsingdi", t="Narsingdi", d='Visited for events and programs.', tags=['Events', 'Programs'], icon="pin",
      imgs=[("img", "place_narsingdi")]),
 dict(k="dhaka", t="Dhaka", d='Capital city and a center of learning and opportunities.', tags=['Learning', 'Opportunities'], icon="landmark",
      imgs=[("img", "ahsan"), ("img", "ducsu"), ("img", "du_red"), ("img", "bridge"), ("img", "place_dhaka")]),
 dict(k="cumilla", t="Cumilla", d='My hometown region and academic hub.', tags=['Hometown', 'Academic hub'], icon="train",
      imgs=[("img", "place_cumilla"), ("img", "train"), ("img", "greenery"), ("img", "court"), ("img", "night")]),
 dict(k="chattogram", t="Chattogram", d='Visited for academic and education events.', tags=['Academic', 'Education events'], icon="cap",
      imgs=[("img", "cu2"), ("img", "cu1"), ("img", "place_chattogram")]),
 dict(k="sylhet", t="Sylhet", d='Visited during my travels across Bangladesh.', tags=['Travel', 'Northeast Bangladesh'], icon="pin",
      imgs=[("img", "place_sylhet")]),
 dict(k="coxsbazar", t="Cox's Bazar", d='Visited during my travels across Bangladesh.', tags=['Travel', 'Sea beach'], icon="pin",
      imgs=[("img", "place_coxsbazar")]),
 dict(k="sreemangal", t="Sreemangal", d='Visited during my travels across Bangladesh.', tags=['Travel', 'Tea gardens'], icon="pin",
      imgs=[("img", "place_sreemangal")]),
 dict(k="sajek", t="Sajek", d='A hill valley in Rangamati, known for its clouds, green hills and sunrise views.', tags=['Travel', 'Hill valley', 'Clouds and views'], icon="compass", ar="4/3",
      imgs=[("img", "sajek1"), ("img", "sajek2"), ("img", "sajek3"), ("img", "sajek4"), ("img", "sajek5"), ("img", "sajek6"), ("img", "sajek7"), ("img", "sajek8"), ("img", "sajek9"), ("img", "sajek10"), ("img", "sajek11"), ("img", "sajek12"), ("img", "sajek13"), ("img", "place_sajek")]),
 dict(k="khagrachhari", t="Khagrachhari", d='Visited during my travels across Bangladesh.', tags=['Travel', 'Hill district'], icon="compass",
      imgs=[("img", "place_khagrachhari")]),
 dict(k="noakhali", t="Noakhali", d='Visited during my travels across Bangladesh.', tags=['Travel', 'Coastal district'], icon="pin",
      imgs=[("img", "place_noakhali")]),
]

def client_readme():
    seen, lines = set(), ["Put the client's photos in this folder using EXACTLY these file names (jpg).",
                          "Until a file is added, the website shows a neat 'Photo coming soon' box, so nothing breaks.",
                          "Open any page with ?slots at the end of the address (for example /about/?slots) to see each empty box's file name.",
                          "Photos are never cropped: the full picture always shows. Any size works; about 1600 px wide is ideal.", ""]
    for n, label, ar in SLOTS:
        if n in seen: continue
        seen.add(n); lines.append(f"{n:40} {label}  (shape {ar})")
    write("assets/img/client/README.txt", "\n".join(lines) + "\n")

# ====================================================================== v3 pages (Aurora Glass)
import re
GRADS = [("#1740d6", "#0891d9"), ("#0b7a5a", "#14b8a6"), ("#b4232c", "#f59e0b"), ("#5b2bd9", "#c026d3"), ("#0f3d3a", "#1d8b7a"), ("#f97316", "#6366f1")]

def slot(name, label, depth, ar="16/10", rv=False, fb=None, eager=False, folder="client/"):
    """A spot for one of the owner's photos. If the file is missing the visitor sees a tidy gradient card, never a broken image."""
    p = _p(depth)
    if folder == "client/": SLOTS.append((name, label, ar))
    icon, g1, g2 = (fb[0], fb[1], fb[2]) if fb else ("camera", "#2850f0", "#0ea5e9")
    face = f'<b class="mono">{fb[3]}</b>' if fb and len(fb) > 3 else ic(icon)
    ld = "" if eager else ' loading="lazy"'
    return (f'<figure class="ph slot{" reveal" if rv else ""}" style="--ar:{ar};--g1:{g1};--g2:{g2}">'
            f'<img class="bg" src="{p}assets/img/{folder}{name}" alt="" aria-hidden="true"{ld} decoding="async">'
            f'<img src="{p}assets/img/{folder}{name}" alt="{e(label)}"{ld} decoding="async" onerror="this.parentNode.classList.add(\'empty\');this.remove()">'
            f'<div class="slot-ui" aria-hidden="true">{face}<span>{e(label)}</span><small>assets/img/{folder}{name}</small></div></figure>')

def media(spec, depth, ar="16/10", rv=False, fb=None):
    if spec[0] == "img": return photo(spec[1], depth, ar, rv)
    if spec[0] == "slot": return slot(spec[1], spec[2], depth, ar, rv, fb)
    return art(spec[1], spec[2], spec[3], ar)

def ev_tiles(depth, rv, step=0.0):
    return "".join(tile(x["t"], x["kind"] + (" | " + x["role"] if x["role"] else ""), x["icon"],
                        media(x["m"], depth, "16/9", False, (x["icon"],) + GRADS[i % len(GRADS)]), x["year"], d=i * step, rv=rv, num=i + 1) for i, x in enumerate(EVENTS))

def home():
    d = 0
    orbit = [(-90, "chart", "Economics"), (0, "globe", "International relations"), (90, "landmark", "Political science"), (180, "search", "Research")]
    chips = "".join(f'<span class="chip3" style="--a:{a}deg"><span class="in" title="{t}">{ic(i)}</span></span>' for a, i, t in orbit)
    cube = "".join(f"<span>{ic(i)}</span>" for i in ["chart", "globe", "landmark", "search", "book", "compass"])
    scene = f'''<div class="portrait reveal" data-a="zoom"><div class="avatar"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="38" r="17" fill="#fff"/><path d="M16 92c2-22 16-34 34-34s32 12 34 34z" fill="#fff"/></svg><span class="init" aria-hidden="true">MSI</span><img src="assets/img/client/profile.jpg" alt="Portrait of {NAME}" width="960" height="1200" fetchpriority="high" onerror="this.remove()"></div>
<span class="fl f1">{ic("book")} Hafiz, 2020</span><span class="fl f2">{ic("cap")} HSC (Alim), 2026</span><span class="fl f3">{ic("pulse")} 2 &times; 21.1K</span></div>'''
    hero_ = f'''<section class="hero hero-photo">
<img class="hero-bg" src="assets/img/client/profile.jpg" alt="" aria-hidden="true" width="960" height="1200" onerror="this.remove()">
<div class="hero-shade" aria-hidden="true"></div>
<figure class="hero-fig"><img src="assets/img/client/profile.jpg" alt="Portrait of {NAME}" width="960" height="1200" fetchpriority="high" onerror="this.parentNode.remove()"></figure>
<div class="container hero-inner">
<div class="hero-copy">
<p class="kicker reveal">Student <i>&middot;</i> Researcher <i>&middot;</i> Policy enthusiast</p>
<h1><span class="sr-only">{NAME}: </span><span class="line"><span class="h-a">Exploring</span></span><span class="line"><span class="h-b">Global Affairs</span></span><span class="line"><span class="h-c">from Bangladesh</span></span></h1>
<span class="rule" aria-hidden="true"></span>
<p class="lead reveal" style="--d:.2s">A student from Bangladesh, passionate about international relations, development and global governance. I explore how states, institutions and people can work together for a more just, resilient and prosperous world.</p>
<div class="row reveal" style="--d:.3s;margin-top:1.6rem"><a class="btn btn-light" href="projects/">Explore my work {ic("arrow")}</a><a class="btn btn-outline" href="#story">{ic("book")} Read my story</a></div>
</div>
<a class="hero-card reveal" data-a="left" style="--d:.45s" href="education/"><small>Currently exploring</small><strong>IELTS preparation and the economic crisis in Bangladesh</strong><span class="go" aria-hidden="true">{ic("arrow")}</span></a>
</div>
<div class="container hero-base"><nav class="hero-strip reveal" style="--d:.55s" aria-label="Highlights">
<a href="education/">{ic("cap")}<span><b>Education</b><small>Hifz &middot; SSC &middot; HSC</small></span></a>
<a href="skills/">{ic("layers")}<span><b>Research</b><small>IR &middot; Development &middot; Economics</small></span></a>
<a href="projects/">{ic("news")}<span><b>Projects</b><small>Media &middot; Research &middot; Policy</small></span></a>
<a href="about/">{ic("globe")}<span><b>Global focus</b><small>Africa &middot; Muslim world &middot; UNDP</small></span></a>
</nav></div>
<a class="scroll-cue" href="#story"><span>{ic("arrow")}</span>Scroll to explore</a>
</section>
'''
    stats = '''<section class="section" style="padding-top:0"><div class="container"><div class="stats">
<div class="stat reveal"><b data-count="3">3</b><span>Academic milestones</span></div>
<div class="stat reveal" style="--d:.07s"><b data-count="6">6</b><span>Running events</span></div>
<div class="stat reveal" style="--d:.14s"><b data-count="12">12</b><span>Courses and trainings</span></div>
<div class="stat reveal" style="--d:.21s"><b data-count="10">10</b><span>Places visited</span></div></div></div></section>
'''
    glance = sec('<div class="bento">'
        + tile("Education", "Hifz 2020, SSC 2024, HSC (Alim) 2026", "cap", slot("education-ssc.jpg", "Nayatola A U N Model Kamil Madrasah", 0, "16/9", False, ("cap", "#1740d6", "#0891d9")), "Journey", "education/", 0)
        + tile("Projects", "Burkina Faso Today and IslamicBrief", "news", slot("projects-icon.png", "Projects icon", 0, "16/9", False, ("news", "#0a2a8f", "#7c3aed"), folder=""), "2 ongoing", "projects/", .07)
        + tile("Learning", "Saylor Academy, UNDP and training courses", "layers", photo("hero_global", 0, "16/9"), "12 courses", "courses/", .14)
        + tile("Travel", "From Sajek and Sylhet to Cox's Bazar and Dhaka", "pin", photo("map", 0, "16/9"), "10 places", "travel/", .21) + '</div>',
        "At a glance", "The short version, in four places.")
    car = sec(f'''<div class="carousel reveal"><div class="track" tabindex="0" role="region" aria-label="Activities, scroll sideways">{ev_tiles(0, False)}</div>
<div class="car-ctl"><button class="icon-btn" data-dir="-1" type="button" aria-label="Previous" style="transform:scaleX(-1)">{ic("arrow")}</button><div class="car-bar"><i></i></div><button class="icon-btn" data-dir="1" type="button" aria-label="Next">{ic("arrow")}</button></div></div>
<p style="margin-top:1.2rem"><a class="link-more" href="activities/">All activities and the running log {ic("arrow")}</a></p>''',
        "Beyond academics", "Leadership, participation and experiences that broaden my perspective.", alt=True)
    skills = sec(f'''<div class="grid g3">{"".join(f'<article class="card spot reveal" style="--d:{i*.1:.1f}s"><span class="ic-badge">{ic(s["icon"])}</span><h3>{s["t"]}</h3><p>{e(s["d"])}</p></article>' for i, s in enumerate(SKILLS))}</div>
<ul class="chips reveal" style="margin-top:1.4rem">{"".join(f"<li>{i}</li>" for i in INTERESTS)}</ul>''', "What I focus on", "Three skills and four fields of interest.")
    chips2 = "".join(f'<span class="chip2">{ic("check")}{e(n)}</span>' for g in COURSE_GROUPS for n, _, _ in g[2])
    market = sec(f'<div class="marquee reveal" aria-label="Courses and trainings"><div class="marquee-in">{chips2}<span aria-hidden="true" style="display:contents">{chips2}</span></div></div>', "Always learning", None, alt=True)
    faq = sec(faq_html(FAQ[:4]) + f'<p style="margin-top:1rem"><a class="link-more" href="about/">More about me {ic("arrow")}</a></p>', "Quick answers", None, alt=True)
    page("", TITLE_HOME, DESC_HOME, hero_ + story() + stats + who_block(0) + glance + car + skills + market + sec(roadmap(0)) + faq + cta(d), [faq_ld(FAQ[:4])])

def education():
    d = 1
    names = ["education-hifz.jpg", "education-ssc.jpg", "education-hsc.jpg"]
    labels = ["Photo for Hifz al-Qur'an (certificate or event)", "Nayatola A U N Model Kamil Madrasah, main building and minaret", "Nayatola A U N Model Kamil Madrasah, courtyard and minaret"]
    fbs = [("book", "#0b7a5a", "#14b8a6"), ("layers", "#1740d6", "#0891d9"), ("cap", "#5b2bd9", "#8b5cf6")]
    stages = ""
    for i, x in enumerate(EDU):
        rows = "".join(f'<li><span class="ic-badge">{ic(a)}</span><div><small>{e(b)}</small><strong>{e(c)}</strong></div></li>' for a, b, c in x["rows"])
        side = "l" if i % 2 == 0 else "r"
        stages += f'''<article class="stage {side} reveal" data-a="{"left" if side == "l" else "right"}"><div class="stage-year">{x["year"]}</div>
<div class="card spot stage-card">{slot(names[i], labels[i], d, "4/3", False, fbs[i])}<div class="body"><div class="t-meta"><span class="ic-badge">{ic(x["icon"])}</span><h3 style="margin:0">{e(x["t"])}</h3><span class="pill ok">{ic("check")} Completed</span></div>
<h3>{e(x["h"])}</h3><p>{e(x["d"])}</p><ul class="facts">{rows}</ul></div></div></article>'''
    path = f'<div class="path" data-path><div class="path-line"><i></i></div><div class="path-cap"><span class="ic-badge">{ic("cap")}</span></div>{stages}</div>'
    medals = "".join(f'<div class="card spot medal reveal" style="--d:{i*.1:.1f}s"><span class="ic-badge">{ic(i_)}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></div>' for i, (a, b, i_) in enumerate(ACH))
    body = hero("education", "My education journey", "Qur'an, school and higher studies that shaped my values, discipline and ambition.")
    body += sec(f'<div class="medals">{medals}</div>', "At a glance", "Three milestones, one line each. The full story follows below.")
    body += sec(path, "Three milestones", "Scroll down and follow the path from 2020 to 2026.", alt=True, center=True)
    body += sec(roadmap(d)) + cta(d)
    ed = [{"@type": "EducationalOccupationalCredential", "name": n} for n in ["Hafiz Certificate (2020)", "SSC (2024)", "HSC Alim (2026)"]]
    page("education", "Education | MD Sayed Islam", "Education of MD Sayed Islam: Hifz al-Qur'an (2020), SSC (2024) and HSC Alim (2026) at Nayatola A U N Model Kamil Madrasah, and next steps toward a Bachelor's in International Relations.", body, ed)

def activities():
    d = 1
    km = sum(float(r[2][:-1]) for r in RUNS if r[2].endswith("K") and r[2][:-1].replace(".", "").isdigit())
    stats = f'''<div class="stats"><div class="stat reveal"><b data-count="{km:.1f}" data-dec="1" data-suffix=" km">{km:.1f} km</b><span>Total of the listed distances</span></div>
<div class="stat reveal" style="--d:.07s"><b data-count="{len(RUNS)}">{len(RUNS)}</b><span>Running events</span></div><div class="stat reveal" style="--d:.14s"><b data-count="2">2</b><span>Half marathons (21.1K)</span></div></div>'''
    lanes = ""
    for i, (dt, t, dist, n) in enumerate(RUNS):
        num = dist[:-1] if dist.endswith("K") else ""
        w = f"{min(1, float(num) / 21.1):.3f}" if num and num.replace(".", "").isdigit() else ""
        meter = f'<div class="meter" style="--w:{w}" aria-hidden="true"><i></i></div>' if w else ""
        tag = f'<span class="dist">{e(dist)}</span>' if dist else (f'<span class="dist txt">{e(n)}</span>' if n else "")
        sub = e(dt) + (f" &middot; {e(n)}" if dist and n else "")
        lanes += f'<li class="lane reveal" style="--d:{i*.05:.2f}s"><span class="num">{i+1}</span><div><h3>{e(t)}</h3><time>{sub}</time></div>{tag}{meter}</li>'
    gal = "".join(slot(f"run-{i}.jpg", f"My running photo {i}", d, "4/3", True, ("pulse", "#1740d6", "#0891d9"), eager=True) for i in range(1, 7))
    body = hero("activities", "Beyond academics", "Leadership, participation and experiences that broaden my perspective.", aside=photo("finish", d, "3/2", False, True))
    body += sec(stats).replace('class="section"', 'class="section" style="padding-bottom:0"', 1)
    body += sec(f'<div class="tiles">{ev_tiles(d, True, .07)}</div>', "Highlights")
    body += sec(f'<ol class="lanes">{lanes}</ol>', "Running events and marathons", f"Six events from 2025 to 2026. The bars compare each run with a half marathon (21.1K).", alt=True)
    body += sec(f'<div class="gal6" data-gallery="hide">{gal}</div>', "From the track", "Photos from my runs and events.")
    body += cta(d)
    page("activities", "Activities & Running Events | MD Sayed Islam",
         "Running events and activities of MD Sayed Islam: DUCSU run, Narsingdi Marathon, UCR Half Marathon, Independence Run, KIDLON Virtual Night Run, and Executive of the Aemers Math Olympiad 2026 and participant in the Undergraduate Scholarship Bootcamp.", body)

def visit(p):
    if not p.get("url"): return ""
    return f'<p style="margin-top:1.2rem"><a class="btn btn-primary" href="{p["url"]}" target="_blank" rel="noopener">{ic("globe")} Visit {p["url"].replace("https://", "")}</a></p>'

PCARDS = [
 dict(t="Burkina Faso Today", kind="Media initiative", sub="An Independent Digital Media Initiative", url="https://www.burkinafasotoday.com",
      d="A digital media platform focused on Burkina Faso, covering national affairs, public policy, development and regional updates.",
      meta=[("layers", "Project type", "Digital Media"), ("cpu", "My role", "Digital Operations (Remote)"), ("pin", "Location", "Burkina Faso")],
      chips=[("news", "Media"), ("landmark", "Policy"), ("chart", "Development")], media=[("bft_banner", "1100/428"), ("bft_poster", "1/1")],
      about="The Pulse of Burkina Faso. The site reports on national affairs, policy analysis, development and regional updates, and is published for readers on the web and on mobile."),
 dict(t="IslamicBrief", kind="News and analysis", sub="News, analysis and perspectives on the Muslim world", url="",
      d="A news and analysis platform on the Muslim world, policy and global affairs.",
      meta=[("layers", "Project type", "News and analysis"), ("globe", "Focus", "Muslim world"), ("landmark", "Coverage", "Policy and global affairs")],
      chips=[("news", "News"), ("search", "Analysis"), ("globe", "Muslim World"), ("compass", "Perspectives")], media=[("ib_logo", "1400/466")],
      about="IslamicBrief brings together news, analysis and perspectives on the Muslim world, with a focus on policy and global affairs."),
]

def projects():
    d = 1
    rows = ""
    for i, c in enumerate(PCARDS):
        media = "".join(photo(k, d, ar, True) for k, ar in c["media"])
        meta = "".join(f'<div>{ic(ico)}<span><dt>{a}</dt><dd>{e(b)}</dd></span></div>' for ico, a, b in c["meta"])
        chips = "".join(f'<li>{ic(ico)}{e(t)}</li>' for ico, t in c["chips"])
        view = f'<a class="btn btn-primary" href="{c["url"]}" target="_blank" rel="noopener">{ic("arrow")} View project</a>' if c["url"] else ""
        rows += f'''<article class="pcard{" flip" if i % 2 else ""} reveal"><div class="pcard-media">{media}</div>
<div class="pcard-body"><div class="pcard-top"><span class="live">Ongoing project</span><span class="pill on">{c["kind"]}</span></div>
<h2 style="font-size:clamp(1.8rem,3.2vw,2.5rem)">{c["t"]}</h2><p class="subt">{e(c["sub"])}</p><p>{e(c["d"])}</p>
<dl class="meta">{meta}</dl><ul class="chips icons">{chips}</ul>
<div class="row" style="margin-top:1.3rem">{view}<details class="about-d"><summary class="btn btn-ghost">About the initiative {ic("arrow")}</summary><p class="about-body">{e(c["about"])}</p></details></div></div></article>'''
    body = hero("projects", "Projects and initiatives", "My media and research projects with real-world impact.")
    body += sec(rows, "Ongoing projects", "Both projects follow policy, development and global affairs.")
    body += cta(d)
    page("projects", "Projects | MD Sayed Islam",
         "Projects by MD Sayed Islam: Burkina Faso Today, a digital media platform on news, policy and development in Burkina Faso, and IslamicBrief, a news and analysis platform on the Muslim world and global affairs.", body)

def travel():
    d = 1
    tabs, panels = "", ""
    pinfb = ("pin", "#0b7a5a", "#14b8a6")
    for i, x in enumerate(TRAVEL):
        tabs += f'<button class="tab" role="tab" type="button" id="tb-{x["k"]}" aria-controls="pl-{x["k"]}" aria-selected="{"true" if x["k"] == "dhaka" else "false"}"><span class="ic-badge">{ic(x["icon"])}</span>{x["t"]}</button>'
        if all(s[0] == "img" for s in x["imgs"]):
            one = len(x["imgs"]) == 1
            k0 = x["imgs"][0][1]
            first = photo(k0, d, f"{IMGS[k0][1]}/{IMGS[k0][2]}" if one else x.get("ar", "3/2"))
            th = "".join(f'<button class="thumb{" on" if j == 0 else ""}" type="button" data-src="{_p(d)}assets/img/{IMGS[s[1]][0]}" data-alt="{e(IMGS[s[1]][3])}" aria-label="Show photo {j+1}"><img src="{_p(d)}assets/img/{IMGS[s[1]][0]}" alt="" width="{IMGS[s[1]][1]}" height="{IMGS[s[1]][2]}" loading="lazy"></button>' for j, s in enumerate(x["imgs"]))
            gal = f'<div class="gal"><div>{first}</div>' + ("" if one else f'<div class="thumbs" role="group" aria-label="More photos of {x["t"]}">{th}</div>') + '</div>'
        else:
            gal = '<div class="gal6" data-gallery="one" style="grid-template-columns:1fr">' + "".join(media(s, d, "3/2", False, pinfb) for s in x["imgs"]) + '</div>'
        tags = "".join(f"<li>{t}</li>" for t in x["tags"])
        panels += f'<div class="panel" role="tabpanel" id="pl-{x["k"]}" aria-labelledby="tb-{x["k"]}">{gal}<div class="info"><h3><span class="ic-badge">{ic(x["icon"])}</span>{x["t"]}</h3><small>Bangladesh</small><p>{e(x["d"])}</p><ul class="chips">{tags}</ul></div></div>'
    explorer = f'<div class="explorer reveal" data-tabs><div class="tabs" role="tablist" aria-label="Places visited">{tabs}</div><div>{panels}</div></div>'
    strip = f'''<div class="strip reveal"><div><span class="ic-badge">{ic("pin")}</span><span><b data-count="10">10</b><small>Places visited</small></span></div>
<div><span class="ic-badge">{ic("cal")}</span><span><b>Across Bangladesh</b><small>Where I have travelled</small></span></div>
<div><span class="ic-badge">{ic("layers")}</span><span><b>Academic, events, learning</b><small>Purpose of visit</small></span></div></div>'''
    band = f'''<div class="panel-navy band reveal" data-a="zoom"><div><span class="pill glass">2025</span><h2 style="margin-top:.8rem">Study Abroad '25</h2><p>Event participant at an international education event, where I met new ideas and new people.</p>
<ul class="chips"><li>International education</li><li>Event participant</li></ul></div>{photo("wing", d, "387/516")}</div>'''
    body = hero("travel", "Places I have visited", "Cities and destinations that enriched my learning, culture and perspective.", aside=photo("map", d, "700/438", False, True))
    body = body.replace('<section class="page-hero">', f'<section class="page-hero"><span class="fly" aria-hidden="true">{ic("plane")}</span>', 1)
    body += sec(explorer, "Explore by place", "Pick a place to see its photos.") + sec(strip, None, alt=True) + sec(band) + cta(d)
    page("travel", "Travel & Places Visited | MD Sayed Islam",
         "Places visited by MD Sayed Islam across Bangladesh: Dhaka, Cumilla, Chattogram, Narsingdi, Sylhet, Cox's Bazar, Sreemangal, Sajek, Khagrachhari and Noakhali.", body)

def contact():
    d = 1
    body = hero("contact", "Get in touch", "Send a message about research, writing, events or collaboration.")
    body += sec(f'''<div class="grid g2" style="align-items:start"><div class="card no-tilt reveal" data-a="left"><h3>Send a message</h3>
<!-- Owner: the form stays switched off until you put your public email in assets/js/config.js -->
<p id="noEmail" class="notice" hidden>The message form is being set up. Until then, please use the links beside it.</p>
<form class="form" id="contactForm" novalidate>
<label class="field">Your name<input name="name" autocomplete="name" required></label>
<label class="field">Your email<input name="email" type="email" autocomplete="email" required></label>
<label class="field">Subject<input name="subject"></label>
<label class="field">Message<textarea name="message" rows="5" required></textarea></label>
<p id="formToast" class="toast" role="status" aria-live="polite" hidden></p>
<button class="btn btn-primary" type="submit">{ic("mail")} Send message</button></form></div>
<div class="card no-tilt reveal" data-a="right"><h3>Find me online</h3>
<p><a data-email href="#" hidden></a></p>
<p>Website: <a href="{SITE}/">mdsayedislam.com</a></p>
<p>Full background: <a href="../cv/">CV</a> &middot; <a href="../about/">About</a> &middot; <a href="../projects/">Projects</a></p></div></div>''', None)
    page("contact", "Contact | MD Sayed Islam", "Contact MD Sayed Islam about research, writing, events or collaboration.", body)

def pages_404():
    out = head("Page not found | MD Sayed Islam", "This page does not exist. Go back to the home page.", "", 0).replace('content="index, follow', 'content="noindex, follow')
    out = out.replace(f'<link rel="canonical" href="{SITE}/">', "")
    body = f'''<section class="page-hero"><div class="container"><h1>Page not found</h1><p>This page does not exist or has moved.</p>
<div class="row" style="margin-top:1.2rem"><a class="btn btn-primary" href="/">{ic("arrow")} Go to home</a><a class="btn btn-ghost" href="/contact/">{ic("mail")} Contact</a></div></div></section>'''
    t = out + header("", 0) + body + footer(0)
    # a 404 can be served from any depth, so every link and file must start with a slash
    t = re.sub(r'(href|src)="(?!https?:|//|/|#|mailto:|data:)([^"]*)"', r'\1="/\2"', t).replace('href="/./"', 'href="/"')
    write("404.html", t)


if __name__ == "__main__":
    home(); about(); education(); activities(); projects(); courses(); travel(); skills(); cv(); contact(); seo_files(); pages_404(); client_readme()
    print("built")
