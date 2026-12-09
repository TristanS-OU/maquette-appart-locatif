#!/usr/bin/env python3
"""Génère le site (FR + EN) depuis content/ : pages HTML, sitemap.xml, robots.txt, llms.txt.

  python3 optimize_images.py      # une fois : images WebP responsives
  python3 build.py                # ville d'exemple
  python3 build.py VILLE=Annecy VILLE_A="à Annecy" VILLE_DE="d'Annecy" QUARTIER=Vieille-Ville

Toute clé de CONFIG peut être surchargée en ligne de commande (CLE=valeur).
Les textes de content/ (quartier, guide…) sont écrits pour la ville d'exemple :
pour une autre ville, il faut les réécrire avec les vrais lieux — c'est le but du référencement local.
"""
import datetime
import glob
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from site_data import CONFIG, S, PAGES  # noqa: E402

for arg in sys.argv[1:]:
    if "=" in arg:
        k, v = arg.split("=", 1)
        CONFIG[k] = v

SIZES = json.loads((HERE / "images/opt/sizes.json").read_text())
LANGS = ["fr", "en"]
OTHER = {"fr": "en", "en": "fr"}


def fill(text):
    for k, v in CONFIG.items():
        if isinstance(v, str):
            text = text.replace("{{" + k + "}}", v)
    return text


def filename(lang, key):
    return PAGES[key][lang]["file"]


def href(frm, to, key, anchor=""):
    f = filename(to, key)
    if frm == to:
        return f + anchor
    return ("en/" + f if to == "en" else "../" + f) + anchor


def abs_url(lang, key, anchor=""):
    f = filename(lang, key)
    path = ("en/" if lang == "en" else "") + ("" if f == "index.html" else f)
    return f"https://{CONFIG['DOMAINE']}/{path}{anchor}"


def pic(name, alt, sizes, root, eager=False):
    ws = sorted(int(re.search(r"-(\d+)\.webp$", p).group(1)) for p in glob.glob(str(HERE / f"images/opt/{name}-*.webp")))
    srcset = ", ".join(f"{root}images/opt/{name}-{w}.webp {w}w" for w in ws)
    w, h = SIZES[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img src="{root}images/opt/{name}-fallback.jpg" width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" {load} decoding="async"></picture>')


STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'


def reviews_html(lang):
    items = ""
    for name, ctx, text in S[lang]["reviews"]:
        items += (f'<li class="rev"><div class="stars" role="img" aria-label="{S[lang]["stars"]}">{STAR * 5}</div>'
                  f'<p>{html.escape(text)}</p><footer><b>{html.escape(name)}</b>{html.escape(ctx)}</footer></li>')
    return f'<ul class="rev-set">{items}</ul><ul class="rev-set" aria-hidden="true">{items}</ul>'


def faq_html(lang):
    out = ""
    for q, a in S[lang]["faq"]:
        out += f'<details><summary>{html.escape(q)}{PLUS}</summary><p>{html.escape(a)}</p></details>'
    return out


def dist_html(lang, n=None):
    rows = S[lang]["dist"][:n]
    return "".join(f"<li><b>{html.escape(a)}</b><span>{html.escape(b)}</span></li>" for a, b in rows)


def dist_rows(lang):
    return "".join(f"<tr><th scope=\"row\">{html.escape(a)}</th><td>{html.escape(b)}</td></tr>" for a, b in S[lang]["dist"])


def map_html(lang):
    lat, lon = float(CONFIG["LAT"]), float(CONFIG["LON"])
    bbox = f"{lon-0.005:.4f}%2C{lat-0.003:.4f}%2C{lon+0.005:.4f}%2C{lat+0.003:.4f}"
    s = S[lang]
    return (f'<div class="map"><iframe title="{s["map_title"]}" loading="lazy" referrerpolicy="no-referrer" '
            f'src="https://www.openstreetmap.org/export/embed.html?bbox={bbox}&amp;layer=mapnik&amp;marker={lat}%2C{lon}"></iframe></div>'
            f'<p class="map-links"><a href="https://www.openstreetmap.org/?mlat={lat}&amp;mlon={lon}#map=17/{lat}/{lon}" rel="noopener">{s["map_big"]}</a>'
            f'<a href="https://www.google.com/maps/dir/?api=1&amp;destination={lat},{lon}" rel="noopener" data-track="Itineraire">{s["map_route"]}</a></p>')


def expand(content, lang, root):
    content = re.sub(r"\{\{PIC:([^|}]+)\|([^|}]+)\|([^}]+)\}\}", lambda m: pic(m.group(1), m.group(2), m.group(3), root), content)
    content = re.sub(r"\{\{L:(\w+)(#[\w-]+)?\}\}", lambda m: href(lang, lang, m.group(1), m.group(2) or ""), content)
    content = content.replace("{{REVIEWS_HTML}}", reviews_html(lang)).replace("{{FAQ_HTML}}", faq_html(lang))
    content = content.replace("{{DIST_HTML}}", dist_html(lang, 6)).replace("{{DIST_ROWS}}", dist_rows(lang))
    content = content.replace("{{MAP_HTML}}", map_html(lang))
    return content


def nav_html(lang, key):
    s = S[lang]
    items = ""
    for label, kind, target in s["nav"]:
        if kind == "sec":
            h = f"#{target}" if key == "home" else href(lang, lang, "home", f"#{target}")
            cur = ' aria-current="true"' if (key == "home" and target == "logement") else ""
            items += f'<a href="{h}" data-sec="{target}"{cur}>{label}</a>' if key == "home" else f'<a href="{h}">{label}</a>'
        else:
            cur = ' aria-current="page"' if key == target else ""
            items += f'<a href="{href(lang, lang, target)}"{cur}>{label}</a>'
    other = OTHER[lang]
    lang_toggle = (f'<div class="lang" role="group" aria-label="{s["lang_label"]}">'
                   + "".join(
                       (f'<a href="{href(lang, l, key)}" lang="{l}" hreflang="{l}" data-track="Langue" aria-current="{"true" if l == lang else "false"}"'
                        f' aria-label="{S[l]["lang_name"]}">{l.upper()}</a>') for l in LANGS) + "</div>")
    home = href(lang, lang, "home")
    return (f'<div class="nav"><a class="brand" href="{home}" aria-label="{s["brand_aria"]}">{CONFIG["NOM"]}<small>{CONFIG["VILLE"]}</small></a>'
            f'<nav aria-label="{s["nav_label"]}"><div class="menu" id="menu">{items}</div></nav>'
            f'<div class="nav-right"><a class="tel" href="tel:{CONFIG["TEL_INTL"]}" data-track="Appel-entete">{CONFIG["TEL"]}</a>{lang_toggle}'
            f'<button class="burger" type="button" aria-expanded="false" aria-controls="menu">{s["menu"]}</button></div></div>')


def hero_html(lang, key, root, meta):
    s = S[lang]
    nav = nav_html(lang, key)
    if key == "home":
        h = s["home"]
        chips = "".join(f"<span>{c}</span>" for c in h["chips"])
        opts = "".join(f'<option{" selected" if i == 2 else ""}>{i} {h["guest_one"] if i == 1 else h["guest_many"]}</option>' for i in (1, 2, 3, 4))
        return (f'<header class="hero">{pic("salon", h["hero_alt"], "100vw", root, eager=True)}{nav}'
                f'<div class="hero-body"><div><h1>{h["h1"]}</h1><p class="hero-sub">{h["sub"]}</p></div>'
                f'<div><div class="chips" aria-label="{h["chips_label"]}">{chips}</div>'
                f'<address class="hero-address">{CONFIG["RUE"]}<br>{CONFIG["CP"]} {CONFIG["VILLE"]}</address></div></div>'
                f'<form class="book" action="#contact" aria-label="{h["book_label"]}" id="quick">'
                f'<label for="q-in">{h["arr"]}<input id="q-in" type="date" required></label>'
                f'<label for="q-out">{h["dep"]}<input id="q-out" type="date" required></label>'
                f'<label for="q-n">{h["guests"]}<select id="q-n">{opts}</select></label>'
                f'<button class="btn btn-accent" type="submit">{h["cta"]}</button></form></header>')
    if meta.get("hero"):
        return (f'<header class="hero hero-sm">{pic(meta["hero"], meta["hero_alt"], "100vw", root, eager=True)}{nav}'
                f'<div class="hero-body"><div><h1>{meta["h1"]}</h1><p class="hero-sub">{meta["sub"]}</p></div></div></header>')
    return f'<header class="hero hero-plain">{nav}<div class="hero-body"><div><h1>{meta["h1"]}</h1></div></div></header>'


def breadcrumb(lang, key, meta):
    s = S[lang]
    return (f'<nav class="crumbs wrap" aria-label="{s["crumbs"]}"><ol><li><a href="{href(lang, lang, "home")}">{s["home_crumb"]}</a></li>'
            f'<li aria-current="page">{meta["crumb"]}</li></ol></nav>')


def aside_html(lang, key):
    s = S[lang]
    rel = "".join(f'<li><a href="{href(lang, lang, k)}">{PAGES[k][lang]["crumb"]}</a></li>' for k in ("quartier", "pro", "longue", "guide") if k != key)
    return (f'<aside class="aside"><div class="box"><h2>{s["aside_h"]}</h2><p>{s["aside_p"]}</p>'
            f'<a class="btn btn-accent" href="{href(lang, lang, "home", "#contact")}" data-track="Demande-dates">{s["aside_cta"]}</a>'
            f'<a class="btn btn-ghost" href="tel:{CONFIG["TEL_INTL"]}" data-track="Appel-encart">{CONFIG["TEL"]}</a></div>'
            f'<div class="box"><h2>{s["aside_more"]}</h2><ul>{rel}</ul></div></aside>')


def footer_html(lang):
    s = S[lang]
    pages = "".join(f'<li><a href="{href(lang, lang, k)}">{PAGES[k][lang]["crumb"]}</a></li>' for k in ("home", "quartier", "pro", "longue", "guide"))
    legal = "".join(f'<li><a href="{href(lang, lang, k)}">{PAGES[k][lang]["crumb"]}</a></li>' for k in ("mentions", "conditions"))
    social = ""
    for label, url in (("Google", CONFIG["GBP_URL"]), ("Instagram", CONFIG["INSTAGRAM"]), ("Facebook", CONFIG["FACEBOOK"])):
        if url:
            social += f'<li><a href="{url}" rel="me noopener">{label}</a></li>'
    return (f'<footer class="site"><div class="wrap"><div class="foot">'
            f'<div><h2>{CONFIG["NOM"]}</h2><address>{CONFIG["RUE"]}<br>{CONFIG["CP"]} {CONFIG["VILLE"]}'
            f'<a href="tel:{CONFIG["TEL_INTL"]}" data-track="Appel-pied">{CONFIG["TEL"]}</a><a href="mailto:{CONFIG["EMAIL"]}">{CONFIG["EMAIL"]}</a></address></div>'
            f'<div><h2>{s["foot_pages"]}</h2><ul>{pages}</ul></div>'
            f'<div><h2>{s["foot_info"]}</h2><ul>{legal}<li>{s["reg"]} : {CONFIG["REG_NUM"]}</li></ul></div>'
            f'<div><h2>{s["foot_follow"]}</h2><ul>{social or "<li>" + s["foot_none"] + "</li>"}</ul></div></div>'
            f'<div class="foot-bottom"><p>© {CONFIG["ANNEE"]} {CONFIG["NOM"]} · {s["foot_tag"]}</p><p>{s["foot_tax"]}</p></div></div></footer>')


def jsonld(lang, key, meta):
    c = CONFIG
    s = S[lang]
    lat, lon = float(c["LAT"]), float(c["LON"])
    graph = []
    biz_id = f"https://{c['DOMAINE']}/#logement"
    if key == "home":
        biz = {
            "@type": "LodgingBusiness", "@id": biz_id,
            "name": fill(s["biz_name"]), "description": fill(s["biz_desc"]),
            "url": abs_url(lang, "home"), "inLanguage": lang,
            "image": [f"https://{c['DOMAINE']}/images/opt/{n}-1280.webp" for n in ("salon", "chambre-poutres", "cuisine")],
            "telephone": c["TEL_INTL"], "email": c["EMAIL"],
            "priceRange": fill(s["price_range"]), "checkinTime": "16:00", "checkoutTime": "10:30", "petsAllowed": False,
            "identifier": {"@type": "PropertyValue", "name": s["reg"], "value": c["REG_NUM"]},
            "address": {"@type": "PostalAddress", "streetAddress": c["RUE"], "postalCode": c["CP"], "addressLocality": c["VILLE"], "addressRegion": c["REGION"], "addressCountry": "FR"},
            "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon},
            "hasMap": f"https://www.google.com/maps/search/?api=1&query={lat},{lon}",
            "areaServed": {"@type": "City", "name": c["VILLE"]},
            "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in s["amenities"]],
            "containsPlace": {"@type": "Apartment", "name": fill(s["apt_name"]), "numberOfRooms": 2, "numberOfBedrooms": 1,
                              "floorSize": {"@type": "QuantitativeValue", "value": int(c["SURFACE"]), "unitCode": "MTK"},
                              "occupancy": {"@type": "QuantitativeValue", "maxValue": int(c["COUCHAGES"])}, "petsAllowed": False},
            "makesOffer": [
                {"@type": "Offer", "name": s["offer_short"], "priceCurrency": "EUR",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": c["PRIX"], "priceCurrency": "EUR", "unitCode": "DAY", "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": 2, "maxValue": 6, "unitCode": "DAY"}}},
                {"@type": "Offer", "name": s["offer_week"], "priceCurrency": "EUR",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": c["PRIX_SEMAINE"], "priceCurrency": "EUR", "unitCode": "DAY", "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": 7, "maxValue": 27, "unitCode": "DAY"}}},
                {"@type": "Offer", "name": s["offer_month"], "priceCurrency": "EUR",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": c["PRIX_MOIS"].replace(" ", "").replace("\u00a0", ""), "priceCurrency": "EUR", "unitCode": "MON"}},
            ],
        }
        same = [u for u in (c["GBP_URL"], c["INSTAGRAM"], c["FACEBOOK"]) if u]
        if same:
            biz["sameAs"] = same
        graph.append(biz)
        graph.append({"@type": "FAQPage", "inLanguage": lang,
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]})
        crumbs = [(s["home_crumb"], abs_url(lang, "home"))]
    else:
        graph.append({"@type": "WebPage", "@id": abs_url(lang, key) + "#page", "url": abs_url(lang, key), "name": meta["title"], "description": meta["desc"],
                      "inLanguage": lang, "isPartOf": {"@id": biz_id}, "about": {"@id": biz_id}})
        crumbs = [(s["home_crumb"], abs_url(lang, "home")), (meta["crumb"], abs_url(lang, key))]
    graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def head_html(lang, key, meta, root):
    c = CONFIG
    s = S[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(l, key)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{abs_url("fr", key)}">'
    hero = "salon" if key == "home" else meta.get("hero")
    preload = ""
    if hero:
        ws = sorted(int(re.search(r"-(\d+)\.webp$", p).group(1)) for p in glob.glob(str(HERE / f"images/opt/{hero}-*.webp")))
        srcset = ", ".join(f"{root}images/opt/{hero}-{w}.webp {w}w" for w in ws)
        preload = f'<link rel="preload" as="image" type="image/webp" imagesrcset="{srcset}" imagesizes="100vw" fetchpriority="high">'
    analytics = ""
    if c["PLAUSIBLE_DOMAIN"]:
        analytics = ('<script>window.plausible=window.plausible||function(){(window.plausible.q=window.plausible.q||[]).push(arguments)}</script>'
                     f'<script defer data-domain="{c["PLAUSIBLE_DOMAIN"]}" src="https://plausible.io/js/script.tagged-events.js"></script>')
    gsc = f'<meta name="google-site-verification" content="{c["GSC_TOKEN"]}">' if c["GSC_TOKEN"] else ""
    robots = "noindex, nofollow" if c["NOINDEX"] else "index, follow, max-image-preview:large"
    og_img = f"https://{c['DOMAINE']}/images/opt/{hero or 'salon'}-1280.webp"
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(meta["title"])}</title>
<meta name="description" content="{html.escape(meta["desc"], quote=True)}">
<link rel="canonical" href="{abs_url(lang, key)}">
{alts}
<meta name="robots" content="{robots}">
<meta name="geo.region" content="{c["GEO_REGION"]}"><meta name="geo.placename" content="{c["VILLE"]}"><meta name="geo.position" content="{c["LAT"]};{c["LON"]}"><meta name="ICBM" content="{c["LAT"]}, {c["LON"]}">
<meta name="theme-color" content="#101a2b">
{gsc}
<meta property="og:type" content="website"><meta property="og:locale" content="{s["og_locale"]}"><meta property="og:locale:alternate" content="{S[OTHER[lang]]["og_locale"]}">
<meta property="og:title" content="{html.escape(meta["title"], quote=True)}"><meta property="og:description" content="{html.escape(meta["desc"], quote=True)}">
<meta property="og:url" content="{abs_url(lang, key)}"><meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="font" type="font/woff2" href="{root}fonts/figtree-var.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="{root}fonts/instrument-serif-italic.woff2" crossorigin>
{preload}
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css">
{analytics}
<script type="application/ld+json">
{jsonld(lang, key, meta)}
</script>'''


def render(lang, key):
    meta = {k: fill(v) if isinstance(v, str) else v for k, v in PAGES[key][lang].items()}
    root = "../" if lang == "en" else ""
    s = S[lang]
    content = (HERE / "content" / lang / (meta["content"] + ".html")).read_text(encoding="utf-8")
    content = expand(content, lang, root)
    if key == "home":
        main = content
    elif key in ("mentions", "conditions"):
        main = f'{breadcrumb(lang, key, meta)}<div class="wrap article" style="grid-template-columns:minmax(0,1fr)"><div class="prose">{content}</div></div>'
    else:
        main = f'{breadcrumb(lang, key, meta)}<div class="wrap article"><div class="prose">{content}</div>{aside_html(lang, key)}</div>'
    contact = href(lang, lang, "home", "#contact") if key != "home" else "#contact"
    callbar = (f'<div class="callbar"><a class="btn btn-accent" href="tel:{CONFIG["TEL_INTL"]}" data-track="Appel-mobile">{s["call"]}</a>'
               f'<a class="btn btn-white" href="{contact}" data-track="Dates-mobile">{s["dates"]}</a></div>')
    page = f'''<!DOCTYPE html>
<html lang="{lang}" data-page="{key}">
<head>
{head_html(lang, key, meta, root)}
</head>
<body>
<a class="skip" href="#main">{s["skip"]}</a>
<div class="demo" role="note">{s["demo"]}</div>
{hero_html(lang, key, root, meta)}
<main id="main" class="on-light">
{main}
</main>
{footer_html(lang)}
{callbar}
<script src="{root}assets/app.js" defer></script>
</body>
</html>
'''
    page = fill(page)
    left = sorted(set(re.findall(r"\{\{([A-Za-z_:]+)\}\}", page)))
    if left:
        sys.exit(f"[{lang}/{key}] variables non remplacées : {', '.join(left)}")
    out = HERE / ("en" if lang == "en" else "") / filename(lang, key)
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


written = [render(l, k) for l in LANGS for k in PAGES]

d = CONFIG["DOMAINE"]
today = datetime.date.today().isoformat()
urls = ""
for k in PAGES:
    for l in LANGS:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{abs_url(a, k)}"/>' for a in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("fr", k)}"/>'
        pr = "1.0" if k == "home" else ("0.3" if k in ("mentions", "conditions") else "0.8")
        urls += f"  <url><loc>{abs_url(l, k)}</loc><lastmod>{today}</lastmod><priority>{pr}</priority>{alts}</url>\n"
(HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n", encoding="utf-8")
(HERE / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if CONFIG["NOINDEX"] else f"User-agent: *\nAllow: /\n\nSitemap: https://{d}/sitemap.xml\n", encoding="utf-8")
(HERE / "llms.txt").write_text(fill(
    "# {{NOM}} — location meublée {{VILLE_A}} / furnished apartment in {{VILLE}}\n\n"
    "> Appartement meublé de {{SURFACE}} m² dans le quartier {{QUARTIER}} ({{VILLE}}), {{COUCHAGES}} couchages, loué en direct par le propriétaire, de 2 nuits à 3 mois.\n"
    "> Furnished {{SURFACE}} m² apartment in the {{QUARTIER}} district of {{VILLE}}, sleeps {{COUCHAGES}}, rented direct by the owner, 2 nights to 3 months.\n\n"
    "- Adresse / Address : {{RUE}}, {{CP}} {{VILLE}}\n- Téléphone / Phone : {{TEL}}\n- Email : {{EMAIL}}\n"
    "- Tarifs / Rates : {{PRIX}} € la nuit (2-6 nuits), {{PRIX_SEMAINE}} € (7-27), {{PRIX_MOIS}} € par mois (28+)\n"
    "- Arrivée dès 16 h, départ avant 10 h 30 / Check-in from 4 pm, check-out before 10:30 am\n\n"
    f"## Pages\n" + "".join(f"- {abs_url(l, k)}\n" for k in PAGES for l in LANGS)), encoding="utf-8")
print("OK →", len(written), "pages, sitemap.xml, robots.txt, llms.txt")
