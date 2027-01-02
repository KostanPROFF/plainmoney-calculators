"""Build the iOS app's pages (ios/PlainMoney/web) from the English site in public/.

The app runs these pages from its bundle, offline. The calculators and texts are the site's; the site's header, footer,
ads and analytics are left out, and the app's own look and navigation (ios/app/app.css, app.js) go in.
Run after `python3 build.py`, before building in Xcode. Standard library only.
"""
from html import escape, unescape
from pathlib import Path
import re
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "public"
OUT = HERE / "PlainMoney" / "web"

# One line under each name on the home screen, and extra words the search should find.
ABOUT = {
    "mortgage": ("Payment with taxes and PMI", "house home loan hoa amortization"),
    "home-affordability": ("The price your income supports", "house mortgage 28/36 buy"),
    "auto-loan": ("Payment with trade-in and sales tax", "car vehicle"),
    "personal-loan": ("Payment and true APR after fees", "borrow origination"),
    "credit-card-payoff": ("When the balance reaches zero", "debt interest apr"),
    "debt-to-income": ("The ratio lenders check", "dti debt"),
    "paycheck": ("Take-home pay after 2026 taxes", "salary net tax withholding state"),
    "salary-to-hourly": ("Any pay rate, by hour to year", "wage pay convert"),
    "401k": ("Balance at retirement with a match", "401(k) retire employer pension"),
    "compound-interest": ("Growth with monthly deposits", "invest savings"),
    "savings-goal": ("What to set aside each month", "save target deadline emergency fund"),
    "bmi": ("Body mass index and healthy range", "weight height body"),
    "calorie": ("To maintain, lose or gain weight", "diet food tdee"),
    "due-date": ("Due date and current week", "pregnancy baby trimester"),
    "percentage": ("Percent of, and percent change", "% discount increase"),
    "tip": ("Tip and total, split any way", "restaurant bill split"),
    "age": ("Years, months and days", "birthday date born"),
    "gpa": ("Semester and cumulative", "grade college school credits"),
}
# Where people usually go from each answer.
NEXT = {
    "mortgage": ["home-affordability", "debt-to-income", "savings-goal"], "home-affordability": ["mortgage", "debt-to-income", "savings-goal"],
    "auto-loan": ["debt-to-income", "personal-loan"], "personal-loan": ["credit-card-payoff", "debt-to-income"],
    "credit-card-payoff": ["personal-loan", "debt-to-income", "savings-goal"], "debt-to-income": ["home-affordability", "mortgage", "credit-card-payoff"],
    "paycheck": ["salary-to-hourly", "401k", "home-affordability"], "salary-to-hourly": ["paycheck", "savings-goal"],
    "401k": ["compound-interest", "paycheck"], "compound-interest": ["savings-goal", "401k"], "savings-goal": ["compound-interest", "paycheck"],
    "bmi": ["calorie"], "calorie": ["bmi"], "due-date": ["age"], "percentage": ["tip"], "tip": ["percentage"], "age": ["due-date"], "gpa": ["percentage"],
}
ICONS = {
    "calc": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4.5" y="2.5" width="15" height="19" rx="3"/><path d="M8 7h8M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16.500h.01M12 16.500h.01M15.500 16.500h.01"/></svg>',
    "guides": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.500C10 5 7 4.500 3 4.500v14c4 0 7 .5 9 2 2-1.500 5-2 9-2v-14c-4 0-7 .5-9 2zM12 6.500v14"/></svg>',
    "more": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.200"/><path d="M12 11v5.500M12 7.500h.01"/></svg>',
    "back": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4.500 7.500 12l7.500 7.500"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="m15.500 15.500 5 5"/></svg>',
}
TABS = [("calc", "/", "Calculators"), ("guides", "articles", "Guides"), ("more", "more", "About")]
MORE = [("about", "About PlainMoney", "Who makes it and how the numbers are checked"), ("contact", "Contact", "Report a mistake or suggest a calculator"),
        ("privacy", "Privacy policy", ""), ("terms", "Terms of use", "")]
css = (SRC / "assets" / "style.css").read_text() + (HERE / "app" / "app.css").read_text()
js = (HERE / "app" / "app.js").read_text()


def page(name, title, kind, main, scripts="", back=None, reset=False, tab="calc"):
    left = f'<a id="back" href="{back[0]}" aria-label="Back to {back[1]}">{ICONS["back"]}</a>' if back else "<span></span>"
    right = '<button id="reset" type="button" hidden>Reset</button>' if reset else "<span></span>"
    tabs = "".join(f'<a href="{href}"{" aria-current=page" if key == tab else ""}>{ICONS[key]}{label}</a>' for key, href, label in TABS)
    bar = f'<header class="app-bar"><div>{left}<h1>{escape(title)}</h1>{right}</div></header>'
    if kind == "reading":  # the text has its own heading
        bar = bar.replace("<h1>", '<h1 aria-hidden="true">')
    slug = name.removesuffix(".html")
    (OUT / name).write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark"><meta name="format-detection" content="telephone=no">
<title>{escape(title)}</title><link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/app.css"></head>
<body class="{kind} p-{slug.removesuffix('-calculator')}" data-page="{slug}">{bar}
{main}
<nav class="app-tabs" aria-label="Sections"><div>{tabs}</div></nav>
{scripts}<script src="/assets/app.js"></script></body></html>
""")


def short(title):
    return title.replace(" Calculator", "")


shutil.rmtree(OUT, ignore_errors=True)
(OUT / "assets").mkdir(parents=True)
for f in (SRC / "assets").rglob("*"):
    if f.is_file() and not f.name.startswith("i18n-") and f.name != "style.css":
        dest = OUT / "assets" / f.relative_to(SRC / "assets")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)
(OUT / "assets" / "app.css").write_text(css)
(OUT / "assets" / "app.js").write_text(js)

index = (SRC / "index.html").read_text()
groups, seen, row_of = [], set(), {}
for heading, cards in re.findall(r'<h2>([^<]*)</h2><div class="calc-grid">(.*?)</div>', index, re.S):
    rows = ""
    for href, art, name in re.findall(r'<a class="calc-card" href="([^"]+)">(<svg.*?</svg>)<strong>([^<]+)</strong>', cards, re.S):
        about, find = ABOUT[href.removesuffix("-calculator")]
        seen.add(href)
        row_of[href.removesuffix("-calculator")] = f'<a class="row has-art" href="{href}" data-find="{escape(find)}">{art.replace("0 0 120 96", "18 10 84 80")}<div><strong>{short(name)}</strong><span>{escape(about)}</span></div></a>'
        rows += row_of[href.removesuffix("-calculator")]
    groups.append(f'<section><h2 class="group-title">{heading}</h2><div class="group">{rows}</div></section>')
assert len(seen) == len(ABOUT), f"home page lists {len(seen)} calculators, ABOUT has {len(ABOUT)}"
guides = re.findall(r'<li><a href="([^"]+)">([^<]+)</a>', (SRC / "articles.html").read_text())
groups.append('<section data-search-only hidden><h2 class="group-title">Guides</h2><div class="group">'
              + "".join(f'<a class="row" href="{href}" data-find="guide"><div><strong>{name}</strong></div></a>' for href, name in guides) + "</div></section>")
page("index.html", "PlainMoney", "p-home", f"""<main class="wrap">
<div class="search">{ICONS["search"]}<input id="search" type="text" inputmode="search" enterkeyhint="search" placeholder="Find a calculator or guide" aria-label="Find a calculator or guide" autocomplete="off" autocorrect="off" spellcheck="false"></div>
<section id="recent" hidden><div class="recent-head"><h2 class="group-title">Your numbers</h2><button id="clear" type="button">Clear</button></div><div id="recent-list" class="recent"></div></section>
<div id="groups">{"".join(groups)}</div><p id="empty" class="empty" hidden>Nothing matches that. Try a shorter word, like loan or tax.</p></main>""")

count = 0
for path in sorted(SRC.glob("*.html")):
    html = path.read_text()
    slug = path.stem
    if slug in ("index", "offline", "404"):
        continue
    main = re.search(r'<main class="wrap">.*?</main>', html, re.S).group(0)
    title = unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", main, re.S).group(1)))
    main = re.sub(r'<aside class="author-note">.*?</aside>', "", main, flags=re.S)
    count += 1
    if slug in seen:
        main = re.sub(r'<header class="calc-hero">.*?</header>', "", main, flags=re.S)
        if slug == "gpa-calculator":  # short labels for the two-column form, full ones for VoiceOver
            main = re.sub(r">(Class \d) grade<", r'>\1<span class="vh"> grade</span><', main)
            main = re.sub(r">(Class \d) credits<", r'><span class="vh">\1 </span>Credits<', main)
        following = "".join(row_of[n] for n in NEXT[slug.removesuffix("-calculator")])
        main = main.replace("</main>", f'<section id="try-next" hidden><h2 class="sub">Try next</h2><div class="group">{following}</div></section></main>')
        page(path.name, short(title), "p-calc", main, "".join(re.findall(r'<script defer src="/assets/[^"]+"></script>', html)), ("/", "calculators"), True)
    elif slug == "articles":
        rows = "".join(f'<a class="row" href="{href}"><div><strong>{name}</strong></div></a>'
                       for href, name in guides)
        page(path.name, "Guides", "p-list", f'<main class="wrap"><div class="group">{rows}</div></main>', tab="guides")
    elif slug in [m[0] for m in MORE]:
        if slug == "privacy":  # the site's policy covers ads and analytics the app does not have
            main = re.sub(r"(</h1>)", r'\1<p class="lede">This app has no ads and no analytics, and it sends nothing you type anywhere. Your last numbers are kept on this device so they are there next time; Reset and Clear remove them. The policy below is for our website, plainmoneycalc.com.</p>', main, count=1)
        page(path.name, {"about": "About", "contact": "Contact"}.get(slug, title), "reading", main.replace("this site", "PlainMoney") if slug == "contact" else main, back=("more", "About"), tab="more")
    else:
        page(path.name, "Guide", "reading", main, back=("articles", "guides"), tab="guides")
rows = "".join(f'<a class="row" href="{href}"><div><strong>{name}</strong>{f"<span>{note}</span>" if note else ""}</div></a>' for href, name, note in MORE)
page("more.html", "About", "p-list", f'<main class="wrap"><div class="group">{rows}</div><aside class="disclaimer"><p>The numbers you type stay on this device. Results are estimates for planning, not financial, tax, legal or medical advice.</p></aside></main>', tab="more")
print(f"Built {count + 2} pages in {OUT.relative_to(ROOT)}")
