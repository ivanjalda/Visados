# -*- coding: utf-8 -*-
"""
Motor de crecimiento (escaparate + distribución), solo librería estándar.

Cada día, después del motor de datos:
  1. ESCAPARATE: crea una página propia por país y por idioma (guias/es/..., guias/en/...)
     para que Google y Bing las encuentren, y actualiza sitemap.xml.
  2. DISTRIBUCIÓN: crea la publicación del día para redes (imagen con logo 1080x1350
     y textos en español e inglés con hashtags) en social/, y el canal RSS feed.xml
     (Pinterest e Instagram/Facebook vía herramientas gratuitas publican solos desde él).
  3. AVISO A BUSCADORES: avisa a Bing (IndexNow) de las páginas nuevas o cambiadas.
  4. Añade sus motores al panel del dueño (data/status.json).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.request
from datetime import datetime, timezone, date
from xml.sax.saxutils import escape as xesc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
# Año de las guías completas: desde el 15/12 ya se busca el año siguiente («move to Canada 2027»). El © sigue con el año real.
GUIDE_YEAR = NOW.year + 1 if (NOW.month == 12 and NOW.day >= 15) else NOW.year
TODAY = NOW.strftime("%Y-%m-%d")
INDEXNOW_KEY = "c16visa7f3a9d2e41b8"


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def slug(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def h(t):
    return (str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


CFG = load("site_config.json", {}) or {}
SITE = (CFG.get("site_url") or "https://visaglobo.com/").rstrip("/") + "/"
BRAND = CFG.get("brand", "VisaGlobo")

TX = {
    "es": {"guide": "Guía de visados y residencia", "routes": "Vías legales para entrar, vivir y trabajar",
           "links": "Enlaces oficiales", "steps": "Pasos recomendados", "verified": "Verificado el",
           "note": "La normativa cambia: la fuente oficial siempre manda. Esta web no sustituye a un abogado colegiado.",
           "open": "Abrir el buscador completo", "help": "Abogados y ayuda gratuita", "share": "Compartir",
           "other": "Otros países", "desc": "Cómo emigrar a {c}: vías legales, pasos y enlaces oficiales del gobierno, revisados cada día.",
           "s": ["Elige la vía que encaja con tu objetivo (turismo, estudios, trabajo, familia).",
                 "Abre el portal oficial y descarga la lista de documentos actualizada.",
                 "Prepara pasaporte vigente, antecedentes, solvencia y seguro, legalizados o apostillados.",
                 "Pide cita en el consulado o en la plataforma oficial y paga solo las tasas oficiales.",
                 "Si tu caso es complejo, consulta a un abogado colegiado o a una ONG."],
           "schengen": "{c} forma parte del espacio Schengen: las estancias cortas permiten hasta 90 días en cualquier periodo de 180 días, con o sin visado según tu nacionalidad."},
    "en": {"guide": "Visa & residence guide", "routes": "Legal routes to enter, live and work",
           "links": "Official links", "steps": "Recommended steps", "verified": "Verified on",
           "note": "Rules change: the official source always prevails. This site is not a substitute for a licensed lawyer.",
           "open": "Open the full finder", "help": "Lawyers & free help", "share": "Share",
           "other": "Other countries", "desc": "How to move to {c}: legal routes, steps and official government links, checked daily.",
           "s": ["Pick the route that fits your goal (tourism, study, work, family).",
                 "Open the official portal and download the current document list.",
                 "Prepare valid passport, criminal record, proof of funds and insurance, legalised or apostilled.",
                 "Book at the consulate or official platform and pay only official fees.",
                 "If your case is complex, consult a licensed lawyer or an NGO."],
           "schengen": "{c} is part of the Schengen area: short stays allow up to 90 days in any 180-day period, with or without a visa depending on your nationality."},
}

CSS = """:root{--bg:#0b1118;--card:#131f2c;--line:#1f3042;--txt:#e7eef6;--mut:#8ea3b8;--acc:#2ee6a6;--acc2:#1fa3ff;--gold:#f5c451}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 Inter,system-ui,sans-serif}
a{color:var(--acc2)}.w{width:100%;padding:0 clamp(16px,3vw,48px)}
header{border-bottom:1px solid var(--line);padding:14px 0}header a.b{display:flex;gap:10px;align-items:center;color:var(--txt);text-decoration:none;font-weight:800;font-size:18px}
header img{width:34px}main{padding:28px 0 50px}h1{font-size:clamp(28px,4vw,44px);line-height:1.15;margin:.2em 0}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}.c{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
.t{display:inline-block;font-size:13px;font-weight:600;padding:4px 10px;border-radius:999px;background:#0d2238;color:var(--acc2);margin:3px}
ol li,ul li{padding:6px 0}.n{border-left:3px solid var(--gold);background:#1a1708;padding:12px 14px;border-radius:8px;color:#efe2b5;font-size:14px}
.btn{display:inline-block;padding:11px 16px;border-radius:10px;font-weight:700;text-decoration:none;margin:4px 6px 4px 0;background:var(--card);border:1px solid var(--line);color:var(--txt)}
.btn.p{background:linear-gradient(135deg,var(--acc),var(--acc2));color:#04121a;border:0}
footer{border-top:1px solid var(--line);padding:24px 0;color:var(--mut);font-size:14px}"""


def share_links(url, text):
    from urllib.parse import quote
    u, t = quote(url, safe=""), quote(text, safe="")
    return [("WhatsApp", f"https://wa.me/?text={t}%20{u}"), ("Telegram", f"https://t.me/share/url?url={u}&text={t}"),
            ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"), ("X", f"https://x.com/intent/tweet?url={u}&text={t}"),
            ("Pinterest", f"https://pinterest.com/pin/create/button/?url={u}&description={t}")]


def page_url(lang, d):
    return f"{SITE}guias/{lang}/{slug(d['es' if lang == 'es' else 'en'])}.html"


def build_guide_pages(countries, guides):
    urls = []
    dests = countries["destinations"]
    for lang in ("es", "en"):
        tx = TX[lang]
        for d in dests:
            name = d[lang]
            url = page_url(lang, d)
            other = "en" if lang == "es" else "es"
            title = f"{tx['guide']}: {name} | {BRAND}"
            desc = tx["desc"].format(c=name)
            routes = "".join(f'<span class="t">{h(r)}</span>' for r in d["routes_" + lang])
            links = "".join(f'<li><a href="{h(l["url"])}" target="_blank" rel="noopener">{h(l[lang])}</a></li>' for l in d["links"])
            steps = "".join(f"<li>{h(s)}</li>" for s in tx["s"])
            schengen = f'<p>{h(tx["schengen"].format(c=name))}</p>' if d["schengen"] else ""
            helps = [x for x in guides["legal_help"] if x["c"] in (d["code"], "INT")]
            help_html = "".join(f'<li><a href="{h(x["url"])}" target="_blank" rel="noopener">{h(x[lang])}</a></li>' for x in helps)
            shares = "".join(f'<a class="btn" href="{h(u)}" target="_blank" rel="noopener">{n}</a>' for n, u in share_links(url, title))
            others = " · ".join(f'<a href="{h(page_url(lang, o))}">{h(o[lang])}</a>' for o in dests if o["code"] != d["code"])
            ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": lang,
                             "dateModified": NOW.isoformat(), "publisher": {"@type": "Organization", "name": BRAND,
                             "logo": {"@type": "ImageObject", "url": SITE + "logo.png"}}}, ensure_ascii=False)
            html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{h(url)}">
<link rel="alternate" hreflang="{lang}" href="{h(url)}"><link rel="alternate" hreflang="{other}" href="{h(page_url(other, d))}">
<link rel="icon" href="../../logo.svg"><meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}">
<meta property="og:image" content="{SITE}logo.png"><meta property="og:url" content="{h(url)}">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><small>{h(tx['guide'])}</small><h1>{d['flag']} {h(name)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn p" href="../../?lang={lang}#guias">{h(tx['open'])}</a> <a class="btn" href="{h(page_url(other, d))}">{'English' if lang == 'es' else 'Español'}</a>
<div class="g" style="margin-top:20px"><div class="c"><h2>{h(tx['routes'])}</h2>{routes}{schengen}</div>
<div class="c"><h2>{h(tx['steps'])}</h2><ol>{steps}</ol></div>
<div class="c"><h2>{h(tx['links'])}</h2><ul>{links}</ul></div>
<div class="c"><h2>{h(tx['help'])}</h2><ul>{help_html}</ul></div></div>
<p class="n" style="margin-top:20px">{h(tx['verified'])} {h(countries['verified_on'])}. {h(tx['note'])}</p>
{cta_html(lang)}{related_html(lang, d, skip=slug(name) + ".html")}
<h3>{h(tx['share'])}</h3>{shares}<h3>{h(tx['other'])}</h3><p>{others}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="../../#legal-privacidad">Privacidad / Privacy</a> · <a href="../../#legal-aviso">Aviso legal / Legal notice</a></div></footer>
</body></html>"""
            write(f"guias/{lang}/{slug(d['es' if lang == 'es' else 'en'])}.html", html)
            urls.append(url)
    return urls


# ---------- Alta gratis y enlaces a la guía completa del destino (para que cada visita pueda convertir) ----------
def cta_html(lang):
    """Caja de alta gratis: la misma promesa que las guías completas, sin precios."""
    es = lang == "es"
    txt = ("Crea tu espacio gratis: tu plan paso a paso, tu lista de documentos y tus avisos." if es
           else "Create your free space: your step-by-step plan, document checklist and alerts.")
    return (f'<div class="c" style="border-color:var(--acc);margin-top:18px"><b>{h(txt)}</b><br>'
            f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Empieza gratis" if es else "Start for free"}</a></div>')


def related_html(lang, d, skip=""):
    """Enlaces a las demás páginas del mismo destino que ya existen (guía completa, al llegar, derechos, parejas)."""
    es = lang == "es"
    name = d.get(lang, "")
    cands = [(f"{HUB[lang]}-{slug(name)}.html", ("Guía completa para emigrar a " if es else "Complete guide to moving to ") + name),
             (f"{SEC['llegada.json']['slug'][lang]}-{slug(name)}.html", ("Qué hacer al llegar" if es else "What to do on arrival")),
             (f"{SEC['derechos_bolsillo.json']['slug'][lang]}-{slug(name)}.html", ("Tus derechos si te para la policía o inmigración" if es else "Your rights if police or immigration stop you")),
             (f"{SEC['pareja.json']['slug'][lang]}-{slug(name)}.html", ("Vivir allí con tu pareja" if es else "Living there with your partner")),
             (f"{slug(name)}.html", ("Visados y residencia" if es else "Visas & residence")),
             ("index.html", ("Todas las guías" if es else "All guides"))]
    items = [(f, t) for f, t in cands if f != skip and os.path.exists(os.path.join(ROOT, "guias", lang, f))]
    if not items:
        return ""
    head = f"Siguiente paso: {name}" if es else f"Next step: {name}"
    return (f'<div class="c" style="margin-top:18px"><h2>{d.get("flag", "")} {h(head)}</h2><ul>'
            + "".join(f'<li><a href="{h(f)}">{h(t)}</a></li>' for f, t in items) + "</ul></div>")


def bul_link(lang):
    if not os.path.exists(os.path.join(ROOT, "guias", lang, BUL_SLUG[lang] + ".html")) and not (load("boletin_visas.json", {}) or {}).get("latest"):
        return ""
    nor = f' <a class="btn" href="{NOR_SLUG[lang]}.html">{"📜 Cambios oficiales de inmigración" if lang == "es" else "📜 Official immigration changes"}</a>' if (load("normas.json", {}) or {}) else ""
    return nor + f' <a class="btn p" href="{BUL_SLUG[lang]}.html">{"🇺🇸 Boletín de visas de EE. UU. de este mes" if lang == "es" else "🇺🇸 This month’s US Visa Bulletin"}</a>'


def build_index(countries):
    """Índice de todas las guías por destino (EE. UU. primero): una página que Google y Bing recorren entera."""
    pairs = (load("improvements.json", {}) or {}).get("pairs", [])
    O = {o["code"]: o for o in countries.get("origins", [])}
    dests = list(countries["destinations"])
    if not any(x["code"] == "MX" for x in dests):
        dests.append({"code": "MX", "es": "México", "en": "Mexico", "flag": "🇲🇽"})
    order = ["US", "ES", "CA", "GB", "MX", "AU", "DE", "IE"]
    dests.sort(key=lambda x: (order.index(x["code"]) if x["code"] in order else 99, x["en"]))
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        folder = os.path.join(ROOT, "guias", lang)
        title = "Guías para emigrar legalmente, país por país" if es else "Guides to move abroad legally, country by country"
        desc = ("Todas las guías de VisaGlobo: vías legales, documentos al llegar, derechos y parejas, con enlaces oficiales. En español e inglés."
                if es else "All VisaGlobo guides: legal routes, documents on arrival, rights and partner routes, with official links. In English and Spanish.")
        blocks = []
        hp = "homologar-titulo-y-carnet.html" if es else "validate-degree-and-license.html"
        if os.path.exists(os.path.join(folder, hp)):
            blocks.append(f'<div class="c" id="homologa"><h2>🎓 {"Homologa tu título y tu carnet de conducir" if es else "Validate your degree and driver\'s licence"}</h2><a class="t" href="{hp}">{"Ver guías" if es else "See guides"}</a></div>')
        for d in dests:
            name = d[lang]
            main = []
            for f, t in ((f"{HUB[lang]}-{slug(name)}.html", "Guía completa" if es else "Complete guide"),
                         (f"{SEC['llegada.json']['slug'][lang]}-{slug(name)}.html", "Al llegar" if es else "On arrival"),
                         (f"{SEC['derechos_bolsillo.json']['slug'][lang]}-{slug(name)}.html", "Derechos" if es else "Rights"),
                         (f"{SEC['pareja.json']['slug'][lang]}-{slug(name)}.html", "Parejas" if es else "Partners"),
                         (f"{slug(name)}.html", "Visados y residencia" if es else "Visas & residence")):
                if os.path.exists(os.path.join(folder, f)):
                    main.append(f'<a class="t" href="{h(f)}">{h(t)}</a>')
            routes = []
            for key in pairs:
                oc, dc = key.split("-")
                if dc != d["code"] or oc not in O:
                    continue
                o = O[oc]
                f = (f"de-{slug(o['es'])}-a-{slug(name)}.html" if es else f"from-{slug(o['en'])}-to-{slug(name)}.html")
                if os.path.exists(os.path.join(folder, f)):
                    routes.append(f'<a href="{h(f)}">{h(("Desde " if es else "From ") + o[lang])}</a>')
            if not main and not routes:
                continue
            blocks.append(f'<div class="c" id="{h(d["code"].lower())}"><h2>{d.get("flag", "")} {h(name)}</h2>{"".join(main)}'
                          + (f'<p style="margin:10px 0 0">{" · ".join(routes)}</p>' if routes else "") + "</div>")
        rel = f"guias/{lang}/index.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/index.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/index.html">{'English' if es else 'Español'}</a>{bul_link(lang)}{cta_html(lang)}
<div class="g" style="margin-top:18px">{''.join(blocks)}</div><p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


# ---------- Páginas de Al llegar, Derechos y Parejas por país (para Google y Bing) ----------
SEC = {
    "llegada.json": {"slug": {"es": "al-llegar-a", "en": "arriving-in"}, "hash": "llegada",
                     "t": {"es": "Qué hacer al llegar a {c}: documentos y primeros días", "en": "Arriving in {c}: documents and first days"},
                     "d": {"es": "Qué documentos sacar al llegar a {c} y dónde pedir ayuda para dormir los primeros días, con enlaces oficiales.",
                           "en": "Which documents to get when you arrive in {c} and where to find help with a place to sleep, with official links."}},
    "derechos_bolsillo.json": {"slug": {"es": "derechos-policia-inmigracion", "en": "rights-police-immigration"}, "hash": "derechos",
                     "t": {"es": "Tus derechos si te para la policía o inmigración en {c}", "en": "Your rights if police or immigration stop you in {c}"},
                     "d": {"es": "Ficha de bolsillo con tus derechos en {c}, con fuentes oficiales. Información general, no asesoramiento legal.",
                           "en": "Pocket card with your rights in {c}, with official sources. General information, not legal advice."}},
    "pareja.json": {"slug": {"es": "pareja-matrimonio", "en": "partner-spouse-visa"}, "hash": "parejas",
                     "t": {"es": "Vivir en {c} con tu pareja: vías oficiales", "en": "Living in {c} with your partner: official routes"},
                     "d": {"es": "Vías oficiales para parejas reales que quieren vivir juntas en {c}. Solo caminos legales.",
                           "en": "Official routes for genuine couples who want to live together in {c}. Legal paths only."}},
}


def _items_html(c, lang):
    out = ""
    for key, label in (("steps", {"es": "Documentos y trámites", "en": "Documents and paperwork"}),
                       ("housing", {"es": "Ayuda para dormir los primeros días", "en": "Help with a place to sleep"}),
                       ("points", {"es": "Puedes", "en": "You can"}), ("do_not", {"es": "Evita", "en": "Avoid"})):
        items = c.get(key) or []
        if items:
            lis = "".join(f'<li><b>{h(i.get(lang, ""))}</b> {h(i.get(lang + "_d", ""))} '
                          f'<a href="{h(i["url"])}" target="_blank" rel="noopener">{h(i.get("source") or i["url"].split("/")[2])}</a></li>' for i in items)
            out += f'<div class="c"><h2>{label[lang]}</h2><ul>{lis}</ul></div>'
    for r in c.get("routes") or []:
        ev = "".join(f"<li>{h(e)}</li>" for e in r.get("evidence_" + lang, []))
        out += (f'<div class="c"><h2>{h(r.get(lang, ""))}</h2><p>{h(r.get("for_" + lang, ""))}</p>'
                f'{"<ul>" + ev + "</ul>" if ev else ""}<a class="btn" href="{h(r["url"])}" target="_blank" rel="noopener">Official ↗</a></div>')
    if c.get("warning"):
        out += f'<p class="n">⚠️ {h(c["warning"].get(lang, ""))} <a href="{h(c["warning"]["url"])}" target="_blank" rel="noopener">↗</a></p>'
    if c.get("emergency"):
        out += f'<p class="n">🚨 {"Emergencias" if lang == "es" else "Emergencies"}: <b>{h(c["emergency"])}</b></p>'
    return out


def build_section_pages(countries):
    names = {d["code"]: d for d in countries["destinations"]}
    extra = {"MX": {"es": "México", "en": "Mexico", "flag": "🇲🇽"}}
    urls = []
    for fn, cfg in SEC.items():
        data = load(fn, None)
        if not data or not data.get("countries"):
            continue
        for code, c in data["countries"].items():
            d = names.get(code) or extra.get(code)
            if not d:
                continue
            for lang in ("es", "en"):
                other = "en" if lang == "es" else "es"
                rel = f"guias/{lang}/{cfg['slug'][lang]}-{slug(d[lang])}.html"
                orel = f"guias/{other}/{cfg['slug'][other]}-{slug(d[other])}.html"
                title = cfg["t"][lang].format(c=d[lang])
                desc = cfg["d"][lang].format(c=d[lang])
                body = _items_html(c, lang)
                ver = ("Fuentes oficiales comprobadas el " if lang == "es" else "Official sources checked on ") + h(data.get("verified", ""))
                write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{other}" href="{SITE}{orel}"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{d.get('flag', '')} {h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn p" href="../../?lang={lang}#{cfg['hash']}">{'Abrir en VisaGlobo' if lang == 'es' else 'Open in VisaGlobo'}</a> <a class="btn" href="../../?lang={lang}#cuenta">{'Alta gratis y Telegram personal' if lang == 'es' else 'Free sign-up and personal Telegram'}</a>
<div class="g" style="margin-top:18px">{body}</div><p class="n" style="margin-top:18px">{ver}. {h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
                urls.append(SITE + rel)
    return urls


# ---------- Guías completas por país (lo que busca la gente: "emigrar a Estados Unidos", "move to the US") ----------
HUB = {"es": "emigrar-a", "en": "move-to"}


def build_hubs(countries):
    arr = (load("llegada.json", {}) or {}).get("countries", {})
    pk = (load("derechos_bolsillo.json", {}) or {}).get("countries", {})
    cp = (load("pareja.json", {}) or {}).get("countries", {})
    names = {d["code"]: d for d in countries["destinations"]}
    names.setdefault("MX", {"code": "MX", "es": "México", "en": "Mexico", "flag": "🇲🇽", "links": [], "routes_es": [], "routes_en": []})
    urls = []
    for code, a in arr.items():
        d = names.get(code)
        if not d:
            continue
        for lang in ("es", "en"):
            other = "en" if lang == "es" else "es"
            c = ("the " + d[lang]) if lang == "en" and code in ("US", "GB") else d[lang]
            rel = f"guias/{lang}/{HUB[lang]}-{slug(d[lang])}.html"
            orel = f"guias/{other}/{HUB[other]}-{slug(d[other])}.html"
            es = lang == "es"
            title = (f"Emigrar a {c}: guía completa {GUIDE_YEAR} (visados, documentos al llegar, derechos)" if es
                     else f"Moving to {c}: complete {GUIDE_YEAR} guide (visas, documents on arrival, rights)")
            desc = (f"Todo para emigrar legalmente a {c}: vías legales, qué documentos sacar al llegar, dónde dormir los primeros días, tus derechos y vías para parejas. Con enlaces oficiales."
                    if es else f"Everything to move legally to {c}: legal routes, documents to get on arrival, where to sleep the first days, your rights and partner routes. With official links.")
            routes = d.get("routes_" + lang, [])
            steps = a.get("steps", [])
            housing = a.get("housing", [])
            rights = (pk.get(code) or {}).get("points", [])
            couple = (cp.get(code) or {}).get("routes", [])
            faq = []
            if routes:
                faq.append(((f"¿Qué vías legales hay para emigrar a {c}?" if es else f"What legal routes are there to move to {c}?"),
                            ", ".join(routes) + "."))
            if steps:
                faq.append(((f"¿Qué documentos tengo que sacar al llegar a {c}?" if es else f"Which documents do I need to get when I arrive in {c}?"),
                            "; ".join(x[lang] for x in steps) + "."))
            if housing:
                faq.append(((f"¿Dónde pido ayuda para dormir los primeros días en {c}?" if es else f"Where can I get help with a place to sleep the first days in {c}?"),
                            "; ".join(x[lang] for x in housing) + "."))
            if rights:
                faq.append(((f"¿Qué derechos tengo si me para la policía o inmigración en {c}?" if es else f"What are my rights if police or immigration stop me in {c}?"),
                            " ".join(x[lang] for x in rights[:3])))
            if couple:
                faq.append(((f"¿Cómo puedo vivir en {c} con mi pareja?" if es else f"How can I live in {c} with my partner?"),
                            "; ".join(r[lang] for r in couple) + (". Solo vías legales para parejas reales." if es else ". Legal routes for genuine couples only.")))
            ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]}

            def lis(items, desc_key=True):
                return "".join(f'<li><a href="{h(i["url"])}" target="_blank" rel="noopener"><b>{h(i[lang])}</b></a>'
                               f'{" — " + h(i.get(lang + "_d", "")) if desc_key and i.get(lang + "_d") else ""}</li>' for i in items)

            sec = []
            if routes:
                sec.append(f'<div class="c"><h2>{"1. Vías legales" if es else "1. Legal routes"}</h2>' + "".join(f'<span class="t">{h(r)}</span>' for r in routes)
                           + ("<ul>" + "".join(f'<li><a href="{h(l["url"])}" target="_blank" rel="noopener">{h(l[lang])}</a></li>' for l in d.get("links", [])[:4]) + "</ul>" if d.get("links") else "") + "</div>")
            if steps:
                sec.append(f'<div class="c"><h2>{"2. Al llegar: documentos" if es else "2. On arrival: documents"}</h2><ol>{lis(steps)}</ol></div>')
            if housing:
                sec.append(f'<div class="c"><h2>{"3. Dónde dormir los primeros días" if es else "3. Where to sleep the first days"}</h2><ul>{lis(housing)}</ul>'
                           f'<p class="n">🚨 {"Emergencias" if es else "Emergencies"}: <b>{h(a.get("emergency", ""))}</b></p></div>')
            if rights:
                sec.append(f'<div class="c"><h2>{"4. Tus derechos si te paran" if es else "4. Your rights if stopped"}</h2><ul>'
                           + "".join(f'<li>{h(x[lang])} <a href="{h(x["url"])}" target="_blank" rel="noopener">↗</a></li>' for x in rights) + "</ul></div>")
            if couple:
                sec.append(f'<div class="c"><h2>{"5. Si vas con tu pareja" if es else "5. If you go with your partner"}</h2><ul>'
                           + "".join(f'<li><a href="{h(r["url"])}" target="_blank" rel="noopener">{h(r[lang])}</a> — {h(r.get("for_" + lang, ""))}</li>' for r in couple) + "</ul></div>")
            faq_html = "".join(f"<details style='margin:8px 0'><summary><b>{h(q)}</b></summary><p>{h(t)}</p></details>" for q, t in faq)
            cta = ("Crea tu espacio gratis: tu plan paso a paso, tu lista de documentos y tus avisos." if es
                   else "Create your free space: your step-by-step plan, document checklist and alerts.")
            write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}{orel}"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{d.get('flag', '')} {h(title)}</h1><p style="color:var(--mut);font-size:18px">{h(desc)}</p>
<div class="c" style="border-color:var(--acc)"><b>{h(cta)}</b><br><a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{'Empieza gratis' if es else 'Start for free'}</a> <a class="btn" href="{SITE}{orel}">{'English' if es else 'Español'}</a></div>
<div class="g" style="margin-top:18px">{''.join(sec)}</div>
<h2 style="margin-top:28px">{'Preguntas frecuentes' if es else 'Frequently asked questions'}</h2>{faq_html}
<p class="n" style="margin-top:18px">{'Fuentes oficiales comprobadas el' if es else 'Official sources checked on'} {h((load("llegada.json", {}) or {}).get("verified", ""))}. {h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
            urls.append(SITE + rel)
    return urls


# ---------- Boletín de visas de EE. UU. (motor 11, datos oficiales del Departamento de Estado) ----------
BUL_SLUG = {"es": "boletin-de-visas-estados-unidos", "en": "us-visa-bulletin"}
MESES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
         "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
CAT_ES = {"F1": "F1 · hijos solteros mayores de 21 de ciudadanos", "F2A": "F2A · cónyuges e hijos menores de residentes",
          "F2B": "F2B · hijos solteros mayores de 21 de residentes", "F3": "F3 · hijos casados de ciudadanos",
          "F4": "F4 · hermanos de ciudadanos adultos"}
CAT_EN = {"F1": "F1 · unmarried adult children of citizens", "F2A": "F2A · spouses and minor children of permanent residents",
          "F2B": "F2B · unmarried adult children of permanent residents", "F3": "F3 · married children of citizens",
          "F4": "F4 · brothers and sisters of adult citizens"}


EB = {"1st": "EB-1", "2nd": "EB-2", "3rd": "EB-3", "4th": "EB-4", "Other Workers": "EB-3 Other Workers"}
_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def _bul_date(d, lang):
    """«22JAN21» → «22 ene 2021» / «Jan 22, 2021»; «C» y «U» en palabras."""
    m = re.match(r"^(\d{2})([A-Z]{3})(\d{2})$", d or "")
    if d == "C":
        return "Al día" if lang == "es" else "Current"
    if d == "U":
        return "Sin cupo" if lang == "es" else "Unavailable"
    if not m or m.group(2) not in _MON:
        return d
    i, y = _MON.index(m.group(2)), int(m.group(3))
    y += 2000 if y < 50 else 1900
    return f"{int(m.group(1))} {MESES['es'][i][:3]} {y}" if lang == "es" else f"{MESES['en'][i][:3]} {int(m.group(1))}, {y}"


def _col(c, lang):
    es = lang == "es"
    names = {"All Chargeability Areas Except Those Listed": "Resto del mundo" if es else "Rest of world",
             "CHINA-mainland born": "China", "INDIA": "India", "MEXICO": "México" if es else "Mexico",
             "PHILIPPINES": "Filipinas" if es else "Philippines"}
    return names.get(c, c)


def _bul_table(t, lang):
    es = lang == "es"
    cols = t.get("columns", [])
    head = "".join(f"<th>{h(_col(c, lang))}</th>" for c in cols)
    body = ""
    for r in t.get("rows", []):
        lab = (CAT_ES if es else CAT_EN).get(r["cat"]) or EB.get(r["cat"], r["cat"])
        cells = "".join(f"<td>{h(_bul_date(d, lang))}</td>" for d in r["dates"])
        body += f"<tr><th style='text-align:left'>{h(lab)}</th>{cells}</tr>"
    return (f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px">'
            f'<tr><th></th>{head}</tr>{body}</table></div>')


def bul_cta_html(lang):
    """Alta gratis a mitad del boletín: quien espera su fecha de prioridad vuelve cada mes (sin precios ni promesas)."""
    es = lang == "es"
    t = ("📅 ¿Esperas tu fecha de prioridad? Esta página se actualiza con cada boletín oficial. Crea tu espacio gratis y recibe avisos gratis de los cambios oficiales que afectan a tu ruta."
         if es else "📅 Waiting for your priority date? This page is updated with every official bulletin. Create your free space and get free alerts about official changes that affect your path.")
    return (f'<div class="c" style="border-color:var(--acc);margin-top:18px"><b>{h(t)}</b><br>'
            f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Crear mi espacio gratis" if es else "Create my free space"}</a></div>')


def bul_next_html(yy, mm, lang):
    """Aviso del próximo boletín (turno 18/12 09:13): a mitad de mes la gente ya busca el del mes siguiente
    («Visa Bulletin January 2027»). Si aún no está cargado, se dice tal cual y se ofrece el alta gratis.
    Solo sale si el boletín cargado es el del mes en curso (o anterior): nunca anuncia uno que ya tenemos."""
    ny, nm = (yy + 1, 1) if mm == 12 else (yy, mm + 1)
    if (NOW.year, NOW.month) > (ny, nm):
        return ""
    es = lang == "es"
    mes = f"{MESES[lang][nm - 1]} de {ny}" if es else f"{MESES[lang][nm - 1]} {ny}"
    t = (f"🔜 Boletín de visas de {mes}: todavía no está en esta página. El Departamento de Estado suele publicarlo a mediados del mes anterior y lo añadiremos aquí cuando esté publicado. "
         "Mientras tanto, siguen valiendo las fechas de esta página. Crea tu espacio gratis para recibir los cambios oficiales que afectan a tu ruta."
         if es else f"🔜 Visa Bulletin for {mes}: not on this page yet. The State Department usually publishes it in the middle of the previous month and we will add it here once it is out. "
         "Until then, the dates on this page still apply. Create your free space to get the official changes that affect your path.")
    return (f'<div class="c" data-next-bul="1" style="margin-top:18px"><b>{h(t)}</b><br>'
            f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Crear mi espacio gratis" if es else "Create my free space"}</a></div>')


def build_bulletin():
    b = load("boletin_visas.json", {}) or {}
    key = b.get("latest")
    data = (b.get("bulletins") or {}).get(key or "")
    if not data:
        return []
    yy, mm = int(key[:4]), int(key[5:7])
    mov = [x for x in b.get("movement", []) if x.get("days")]
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        mes = f"{MESES[lang][mm - 1]} de {yy}" if es else f"{MESES[lang][mm - 1]} {yy}"
        title = (f"Boletín de visas de EE. UU. de {mes}: fechas de familia y empleo" if es
                 else f"US Visa Bulletin for {mes}: family and employment dates")
        desc = ("Las fechas oficiales del Visa Bulletin explicadas en español: si tu fecha de prioridad es anterior a la de la tabla, tu caso puede avanzar. Con México y el resto del mundo."
                if es else "The official Visa Bulletin dates explained simply: if your priority date is earlier than the one in the chart, your case can move forward.")
        how = ("<b>Cómo leerlo:</b> busca tu categoría (fila) y tu país de nacimiento (columna). Si tu <b>fecha de prioridad</b> (la del recibo de tu petición, por ejemplo el I-130) es <b>anterior</b> a la fecha de la tabla, ya puede emitirse tu visado o aprobarse tu residencia. «Al día» significa que no hay espera."
               if es else "<b>How to read it:</b> find your category (row) and country of birth (column). If your <b>priority date</b> (on your petition receipt, e.g. I-130) is <b>earlier</b> than the chart date, your visa can be issued or your green card approved. «Current» means no wait.")
        ch = ""
        if mov:
            items = "".join(f"<li>{h(EB.get(x['cat'], x['cat'].split(' (')[0]))} · {h(_col(x['col'], lang))}: "
                            f"{h(_bul_date(x['from'], lang))} → {h(_bul_date(x['to'], lang))} ({'+' if x['days'] > 0 else ''}{x['days']} {'días' if es else 'days'})</li>" for x in mov[:20])
            ch = f"<h2>{'Qué ha cambiado este mes' if es else 'What changed this month'}</h2><ul>{items}</ul>"
        rel = f"guias/{lang}/{BUL_SLUG[lang]}.html"
        sections = [("family_final", "Familia · fechas finales (Final Action Dates)" if es else "Family · Final Action Dates"),
                    ("employment_final", "Empleo · fechas finales (Final Action Dates)" if es else "Employment · Final Action Dates"),
                    ("family_filing", "Familia · fechas para presentar (Dates for Filing)" if es else "Family · Dates for Filing"),
                    ("employment_filing", "Empleo · fechas para presentar (Dates for Filing)" if es else "Employment · Dates for Filing")]
        tables = "".join(f"<h2>{h(t)}</h2>{_bul_table(data[k], lang)}" for k, t in sections if data.get(k))
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{BUL_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS} td,th{{border-bottom:1px solid var(--line);padding:8px 6px;text-align:center}}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{BUL_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="index.html">{'Todas las guías' if es else 'All guides'}</a>
{bul_next_html(yy, mm, lang)}<div class="c" style="margin-top:18px">{how}</div>{ch}{bul_cta_html(lang)}{tables}
<p style="margin-top:16px">{'Fuente oficial' if es else 'Official source'}: <a href="{h(data['url'])}" rel="noopener">travel.state.gov · Visa Bulletin</a> ({'leído el' if es else 'read on'} {h(data.get('fetched', ''))}).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


# ---------- Cambios oficiales de inmigración (motores 14 y 15: Federal Register y BOE) ----------
NOR_SLUG = {"es": "cambios-oficiales-de-inmigracion", "en": "official-immigration-changes"}
NOR_TAG = {"es": {"TPS": "TPS (protección temporal)", "tasas": "Tasas", "norma": "Norma definitiva", "propuesta": "Propuesta (se puede comentar)",
                  "aviso": "Aviso oficial", "BOE": "BOE"},
           "en": {"TPS": "TPS", "tasas": "Fees", "norma": "Final rule", "propuesta": "Proposed rule (open to comments)",
                  "aviso": "Official notice", "BOE": "BOE"}}


TPS_SLUG = {"es": "tps-estados-unidos-por-pais", "en": "tps-united-states-by-country"}
PAIS_ES = {"El Salvador": "El Salvador", "Honduras": "Honduras", "Nicaragua": "Nicaragua", "Venezuela": "Venezuela", "Haiti": "Haití",
           "Nepal": "Nepal", "Somalia": "Somalia", "Sudan": "Sudán", "South Sudan": "Sudán del Sur", "Syria": "Siria", "Yemen": "Yemen",
           "Ukraine": "Ucrania", "Afghanistan": "Afganistán", "Cameroon": "Camerún", "Ethiopia": "Etiopía", "Burma": "Birmania (Myanmar)", "Burma (Myanmar)": "Birmania (Myanmar)",
           "Lebanon": "Líbano"}


def plazos_html(d, lang):
    es = lang == "es"
    pl = d.get("plazos") or []
    if not pl:
        return ""
    li = "".join(f"<li style='margin:6px 0'><b>{'hasta el' if es else 'until'} {h(x['comments_until'])}</b> · <a href='{h(x.get('url', ''))}' rel='noopener'>{h(x.get('title', ''))}</a></li>" for x in pl[:20])
    intro = ("Estas propuestas aún no son ley: cualquiera puede enviar su opinión al Gobierno en la página oficial antes de la fecha indicada."
             if es else "These proposals are not law yet: anyone can send comments to the government on the official page before the date shown.")
    return f"<div class='c' style='margin:16px 0'><h2 style='margin-top:0'>🗓️ {'Plazos abiertos para opinar' if es else 'Open comment periods'}</h2><p class='n'>{h(intro)}</p><ul style='padding-left:18px'>{li}</ul></div>"


def build_tps():
    d = load("normas.json", {}) or {}
    items = (d.get("tps") or {}).get("items", [])
    if not items:
        return []
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        title = "TPS en EE. UU. por país: última decisión oficial (prórroga o fin)" if es else "US TPS by country: latest official decision (extension or end)"
        desc = ("Estatus de Protección Temporal (TPS) de Honduras, El Salvador, Venezuela, Nicaragua, Haití y más: la última decisión publicada en el Federal Register, con fecha y enlace oficial."
                if es else "Temporary Protected Status for Honduras, El Salvador, Venezuela, Nicaragua, Haiti and more: the latest decision published in the Federal Register, with date and official link.")
        rows = ""
        for x in items:
            pais = PAIS_ES.get(x["pais"], x["pais"]) if es else x["pais"]
            acc = x["accion_es"] if es else x["accion_en"]
            vig = x.get("vigor") or ""
            rows += (f"<tr><th style='text-align:left'>{h(pais)}</th><td>{h(acc.capitalize())}</td><td>{h(x.get('fecha', ''))}</td>"
                     f"<td>{h(vig)}</td><td><a href='{h(x.get('url', ''))}' rel='noopener'>{'Aviso oficial' if es else 'Official notice'}</a></td></tr>")
        head = (f"<tr><th></th><th>{'Última decisión' if es else 'Latest decision'}</th><th>{'Publicada' if es else 'Published'}</th>"
                f"<th>{'En vigor' if es else 'Effective'}</th><th></th></tr>")
        how = ("<b>Qué es el TPS:</b> un permiso temporal para vivir y trabajar en EE. UU. para personas de países en crisis. Cada designación tiene fecha de fin: si tu país tiene «prórroga», revisa en el aviso oficial cómo y cuándo volver a inscribirte; si tiene «fin», consulta ya con un abogado o representante acreditado tus otras opciones. <b>Importante:</b> a veces un tribunal suspende una decisión después de publicada; confirma siempre la situación actual en uscis.gov/tps antes de actuar."
               if es else "<b>What TPS is:</b> temporary permission to live and work in the US for people from countries in crisis. Every designation has an end date: if your country has an «extension», check the official notice for how and when to re-register; if it has an «end», talk now to a licensed attorney or accredited representative about other options. <b>Important:</b> courts sometimes pause a decision after it is published; always confirm the current status at uscis.gov/tps before acting.")
        rel = f"guias/{lang}/{TPS_SLUG[lang]}.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{TPS_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS} td,th{{border-bottom:1px solid var(--line);padding:8px 6px;text-align:center}}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{TPS_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="{NOR_SLUG[lang]}.html">{'Todos los cambios oficiales' if es else 'All official changes'}</a>
<div class="c" style="margin-top:18px">{how}</div>
<div style="overflow-x:auto;margin-top:16px"><table style="width:100%;border-collapse:collapse;font-size:14px">{head}{rows}</table></div>
<p style="margin-top:16px">{'Fuente oficial' if es else 'Official source'}: <a href="https://www.uscis.gov/humanitarian/temporary-protected-status" rel="noopener">uscis.gov · Temporary Protected Status</a> · <a href="https://www.federalregister.gov/" rel="noopener">federalregister.gov</a> ({'revisado el' if es else 'checked on'} {h((d.get('tps') or {}).get('checked', ''))}).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


def build_normas():
    d = load("normas.json", {}) or {}
    us, es_ = (d.get("US") or {}).get("items", []), (d.get("ES") or {}).get("items", [])
    if not us and not es_:
        return []
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        title = ("Cambios oficiales de inmigración en EE. UU. y España (últimos 90 días)" if es
                 else "Official immigration changes in the US and Spain (last 90 days)")
        desc = ("Normas, propuestas, TPS y tasas publicadas en el Federal Register de EE. UU. y en el BOE de España, con su enlace oficial. Se actualiza cada día."
                if es else "Rules, proposed rules, TPS and fee changes published in the US Federal Register and Spain's BOE, with the official link. Updated daily.")

        def lst(items):
            if not items:
                return f"<p style='color:var(--mut)'>{'Sin novedades en este periodo.' if es else 'Nothing new in this period.'}</p>"
            li = ""
            for x in items[:60]:
                extra = ""
                if x.get("effective"):
                    extra += f" · {'en vigor el' if es else 'effective'} {h(x['effective'])}"
                if x.get("comments_until"):
                    extra += f" · {'comentarios hasta el' if es else 'comments until'} {h(x['comments_until'])}"
                li += (f"<li style='margin:8px 0'><span class='mono' style='color:var(--gold)'>{h(x.get('date', ''))} · "
                       f"{h(NOR_TAG[lang].get(x.get('tag'), x.get('tag', '')))}</span><br><a href='{h(x.get('url', ''))}' rel='noopener'>{h(x.get('title', ''))}</a>"
                       f"<span style='color:var(--mut)'>{extra}</span></li>")
            return f"<ul style='padding-left:18px'>{li}</ul>"
        note_us = ("Los títulos de EE. UU. salen en inglés, tal como los publica el Gobierno. Las de tipo «Propuesta» aún no son ley: se pueden comentar hasta la fecha indicada."
                   if es else "Titles appear exactly as the government publishes them. Proposed rules are not law yet and accept public comments until the date shown.")
        tps_btn = (f'<p><a class="btn p" href="{TPS_SLUG[lang]}.html">' + ('🛡️ TPS por país: última decisión oficial' if es else '🛡️ TPS by country: latest official decision') + '</a></p>') if (d.get("tps") or {}).get("items") else ""
        rel = f"guias/{lang}/{NOR_SLUG[lang]}.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{NOR_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{NOR_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="index.html">{'Todas las guías' if es else 'All guides'}</a>
{plazos_html(d, lang)}{tps_btn}
<h2>🇺🇸 {'Estados Unidos · Federal Register' if es else 'United States · Federal Register'}</h2><p class="n">{h(note_us)}</p>{lst(us)}
<h2>🇪🇸 {'España · Boletín Oficial del Estado (BOE)' if es else 'Spain · Official State Gazette (BOE)'}</h2>{lst(es_)}
<p style="margin-top:16px">{'Fuentes oficiales' if es else 'Official sources'}: <a href="https://www.federalregister.gov/" rel="noopener">federalregister.gov</a> · <a href="https://www.boe.es/" rel="noopener">boe.es</a> ({'revisado el' if es else 'checked on'} {h(str(d.get('updated', ''))[:10])}).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


# ---------- Visado de trabajo en EE. UU. (hueco de búsqueda nº 1 de Brújula, revisado por Claude 10/12) ----------
WORK_SLUG = {"es": "visado-de-trabajo-en-estados-unidos", "en": "us-work-visas"}
WORK_SRC = "https://travel.state.gov/content/travel/en/us-visas/employment/temporary-worker-visas.html"
WORK = [  # (código, ES, EN) · texto de travel.state.gov «Temporary Worker Visas», comprobado el 2026-12-10
    ("H-1B", "Profesión especializada: hace falta como mínimo un grado universitario o experiencia equivalente. Incluye médicos y modelos.",
     "Specialty occupation: at least a bachelor's degree or equivalent experience. Includes physicians and fashion models."),
    ("H-1B1", "Profesionales de Chile o Singapur por tratado de libre comercio. No necesita petición del empleador: se pide en la embajada de EE. UU. en Chile o Singapur.",
     "Free Trade Agreement professionals from Chile or Singapore. Not petition-based: apply through the US Embassy in Chile or Singapore."),
    ("H-2A", "Trabajo agrícola temporal o de temporada. Solo para ciudadanos de los países designados (con pocas excepciones).",
     "Temporary or seasonal agricultural work. Only for citizens of designated countries (limited exceptions)."),
    ("H-2B", "Trabajo temporal o de temporada no agrícola (hostelería, jardinería, construcción…). Solo para países designados.",
     "Temporary or seasonal non-agricultural work. Only for citizens of designated countries."),
    ("H-3", "Formación que no existe en tu país (no médica ni académica de posgrado), o prácticas en educación especial.",
     "Training not available in your home country (not graduate medical or academic), or special-education practical training."),
    ("L", "Traslado dentro de la misma empresa (directivos o conocimiento especializado). Hace falta 1 año trabajado para esa empresa en el extranjero en los últimos 3.",
     "Intracompany transferee (managers or specialized knowledge). Requires 1 year with the same employer abroad within the last 3 years."),
    ("O", "Capacidad o logros extraordinarios en ciencia, arte, educación, negocios, deporte, cine o televisión, y sus asistentes.",
     "Extraordinary ability or achievement in science, arts, education, business, athletics, film or TV, plus support staff."),
    ("P-1 / P-2 / P-3", "Deportistas y artistas reconocidos, intercambios recíprocos o programas culturales únicos.",
     "Recognized athletes and entertainers, reciprocal exchanges or culturally unique programs."),
    ("Q-1", "Programa internacional de intercambio cultural.", "International cultural exchange program."),
]


def build_work_visas():
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        title = "Visado de trabajo en Estados Unidos: los 11 tipos temporales y cómo se piden" if es else "US work visas: the 11 temporary worker categories and how to apply"
        desc = ("Qué visado de trabajo te corresponde en EE. UU. (H-1B, H-2A, H-2B, L, O, P, Q y TN para mexicanos y canadienses), quién lo pide y los pasos oficiales, con enlaces al Departamento de Estado y a USCIS."
                if es else "Which US work visa fits you (H-1B, H-2A, H-2B, L, O, P, Q and TN for Mexicans and Canadians), who files it and the official steps, with links to the State Department and USCIS.")
        rows = "".join(f"<tr><th style='text-align:left;white-space:nowrap'>{h(c)}</th><td style='text-align:left'>{h(e if es else n)}</td></tr>" for c, e, n in WORK)
        pasos = (["Un empleador de EE. UU. te ofrece el trabajo. En casi todos los tipos es el empleador quien pide el visado por ti, no tú.",
                  "Algunos tipos necesitan antes un certificado laboral del Departamento de Trabajo (por ejemplo H-2A y H-2B).",
                  "El empleador presenta la petición I-129 a USCIS. Algunos tipos tienen cupo anual (como el H-1B).",
                  "Si USCIS la aprueba, el empleador recibe el aviso I-797.",
                  "Con la petición aprobada pides el visado en la embajada o consulado de EE. UU. de tu país (formulario DS-160 y entrevista)."]
                 if es else
                 ["A US employer offers you the job. In almost every category the employer files for you, not you.",
                  "Some categories first need a labor certification from the Department of Labor (for example H-2A and H-2B).",
                  "The employer files Form I-129 with USCIS. Some categories have an annual cap (such as H-1B).",
                  "If USCIS approves it, the employer receives Form I-797.",
                  "With the approved petition you apply at the US embassy or consulate in your country (DS-160 form and interview)."])
        li = "".join(f"<li style='margin:6px 0'>{h(x)}</li>" for x in pasos)
        tn = ("<b>Si eres de México o Canadá:</b> existe además el estatus TN para profesionales del tratado T-MEC (USMCA). Consulta la lista de profesiones en la página oficial de USCIS."
              if es else "<b>If you are from Mexico or Canada:</b> there is also TN status for USMCA professionals. Check the list of professions on the official USCIS page.")
        alerta = ("<b>Cuidado con las estafas:</b> nadie puede venderte un visado de trabajo ni garantizarlo. Desconfía de quien cobre por «conseguirte» una oferta o un cupo H-2A/H-2B: el proceso lo hace el empleador con el Gobierno."
                  if es else "<b>Beware of scams:</b> nobody can sell or guarantee you a work visa. Be wary of anyone charging to «get you» an offer or an H-2A/H-2B slot: the employer handles the process with the government.")
        rel = f"guias/{lang}/{WORK_SLUG[lang]}.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{WORK_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS} td,th{{border-bottom:1px solid var(--line);padding:8px 6px;vertical-align:top}}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{WORK_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="{'emigrar-a-estados-unidos' if es else 'move-to-united-states'}.html">{'Guía completa de EE. UU.' if es else 'Full US guide'}</a>
<h2>{'Los tipos de visado de trabajo temporal' if es else 'Temporary worker visa categories'}</h2>
<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px">{rows}</table></div>{h1b_link(lang)}
<div class="c" style="margin-top:16px">{tn} <a href="https://www.uscis.gov/working-in-the-united-states/temporary-workers/tn-usmca-professionals" rel="noopener">uscis.gov · TN</a></div>
<h2>{'Cómo se consigue, paso a paso' if es else 'How it works, step by step'}</h2><ol style="padding-left:20px">{li}</ol>
<div class="c" style="margin-top:16px;border-left:3px solid #e5534b">{alerta}</div>
<p style="margin-top:16px">{'Fuentes oficiales' if es else 'Official sources'}: <a href="{WORK_SRC}" rel="noopener">travel.state.gov · Temporary Worker Visas</a> · <a href="https://www.uscis.gov/working-in-the-united-states/temporary-nonimmigrant-workers" rel="noopener">uscis.gov · Temporary Workers</a> ({'comprobadas el' if es else 'checked on'} 2026-12-10).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


# ---------- H-1B: sorteo y cupo (turno 17/12 19:13; datos de uscis.gov comprobados el 2026-12-17) ----------
H1B_SLUG = {"es": "h-1b-sorteo-y-cupo", "en": "h-1b-lottery-and-cap"}
H1B_CHECKED = "2026-12-17"
H1B_SRC = [("uscis.gov · H-1B Cap Season", "https://www.uscis.gov/working-in-the-united-states/temporary-workers/h-1b-specialty-occupations/h-1b-cap-season"),
           ("uscis.gov · H-1B Electronic Registration Process", "https://www.uscis.gov/working-in-the-united-states/temporary-workers/h-1b-specialty-occupations/h-1b-electronic-registration-process")]
H1B_HIST = [("2024", "758.994", "188.400", "758,994", "188,400"), ("2025", "470.342", "135.137", "470,342", "135,137"),
            ("2026", "343.981", "120.141", "343,981", "120,141")]  # año fiscal, inscripciones válidas, seleccionadas (tabla oficial de USCIS)


def h1b_link(lang):
    """Botón a la guía H-1B (para la página de visados de trabajo)."""
    es = lang == "es"
    return (f'<p style="margin-top:12px"><a class="btn p" href="{H1B_SLUG[lang]}.html">'
            + ("🎟️ H-1B: cómo funciona el sorteo y el cupo" if es else "🎟️ H-1B: how the lottery and cap work") + "</a></p>")


def build_h1b():
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        title = ("Visado H-1B: cómo funciona el sorteo, el cupo de 85.000 y la selección por nivel salarial" if es
                 else "H-1B visa: how the lottery, the 85,000 cap and wage-level selection work")
        desc = ("El sorteo del H-1B explicado con datos oficiales de USCIS: cupo de 65.000 + 20.000 con máster de EE. UU., quién se inscribe, la selección por nivel salarial desde el año fiscal 2027, fechas y cifras reales."
                if es else "The H-1B lottery explained with official USCIS data: 65,000 + 20,000 US master's cap, who registers, wage-level weighted selection from fiscal year 2027, dates and real numbers.")
        cupo = ("<b>El cupo anual:</b> el Congreso fija <b>65.000</b> visados H-1B al año (el «cupo general»; de ellos se reservan hasta 6.800 para el H-1B1 de Chile y Singapur) y <b>20.000</b> más para quien tiene un <b>máster o doctorado de una universidad de EE. UU.</b> Algunos empleadores no cuentan para el cupo, por ejemplo las universidades de EE. UU."
                if es else "<b>The annual cap:</b> Congress sets <b>65,000</b> H-1B visas a year (the «regular cap»; up to 6,800 are set aside for H-1B1 from Chile and Singapore) plus <b>20,000</b> for people with a <b>master's degree or higher from a US university</b>. Some employers are cap-exempt, for example US institutions of higher education.")
        pasos = ([("Inscripción del empleador", "Tú no te inscribes: lo hace el empleador de EE. UU. desde una cuenta de organización de USCIS, con tu pasaporte y pagando la tasa de inscripción por cada candidato. Solo una inscripción por empleador y persona: si hay duplicados, USCIS anula todas."),
                  ("Plazo de inscripción", "Dura al menos 14 días cada año. Para el año fiscal 2027 fue del 4 de marzo (12:00, hora del Este) al 19 de marzo de 2026 (17:00). No hace falta inscribirse el primer día: el sorteo se hace después del cierre."),
                  ("Sorteo por nivel salarial", "Desde el año fiscal 2027, si hay más inscripciones que plazas, cada persona entra en el sorteo según el nivel salarial oficial (OEWS) de su oferta: nivel IV, 4 veces; nivel III, 3; nivel II, 2; nivel I, 1. Cada persona cuenta una sola vez para el cupo."),
                  ("Petición I-129", "Si te seleccionan, el empleador recibe el aviso y puede presentar la petición I-129 desde el 1 de abril, con fecha de inicio el 1 de octubre o después."),
                  ("Visado y entrada", "Con la petición aprobada, pides el visado en el consulado de EE. UU. de tu país, o cambias de estatus si ya estás legalmente en EE. UU.")]
                 if es else
                 [("Employer registration", "You do not register yourself: the US employer does it from a USCIS organizational account, with your passport details and a registration fee per candidate. Only one registration per employer per person: duplicates void them all."),
                  ("Registration period", "At least 14 days each year. For fiscal year 2027 it ran from March 4 (noon Eastern) to March 19, 2026 (5 p.m.). No need to register on day one: the selection happens after it closes."),
                  ("Wage-level weighted selection", "From fiscal year 2027, if there are more registrations than slots, each person enters the draw by the official OEWS wage level of the offer: level IV, 4 times; level III, 3; level II, 2; level I, 1. Each person counts only once toward the cap."),
                  ("Form I-129 petition", "If selected, the employer gets a notice and can file Form I-129 from April 1, with a start date of October 1 or later."),
                  ("Visa and entry", "With an approved petition you apply at the US consulate in your country, or change status if you are already lawfully in the US.")])
        li = "".join(f"<li style='margin:8px 0'><b>{h(a)}.</b> {h(b)}</li>" for a, b in pasos)
        hist = "".join(f"<tr><th>{y}</th><td>{h(a if es else c)}</td><td>{h(b if es else d)}</td></tr>" for y, a, b, c, d in H1B_HIST)
        hist_t = (f"<h2>{'Cifras reales de los últimos sorteos' if es else 'Real numbers from recent lotteries'}</h2>"
                  f"<div style='overflow-x:auto'><table style='width:100%;border-collapse:collapse;font-size:14px'><tr><th>{'Año fiscal' if es else 'Fiscal year'}</th>"
                  f"<th>{'Inscripciones válidas' if es else 'Eligible registrations'}</th><th>{'Seleccionadas' if es else 'Selected'}</th></tr>{hist}</table></div>"
                  f"<p style='color:var(--mut);font-size:14px'>{'Para el año fiscal 2027, USCIS ya ha recibido peticiones suficientes para cubrir los 65.000 y los 20.000.' if es else 'For fiscal year 2027, USCIS has already received enough petitions to reach both the 65,000 and the 20,000 caps.'}</p>")
        pago = ("<b>El pago de 100.000 $:</b> el Gobierno quiso cobrar 100.000 $ en ciertas peticiones H-1B. El 8 de junio de 2026 un tribunal federal de Massachusetts anuló las instrucciones que lo aplicaban, y el 24 de julio de 2026 el Tribunal de Apelaciones del Primer Circuito rechazó suspender esa decisión. USCIS dice que cumple la orden mientras estudia sus siguientes pasos y que, si se levanta, volverá a cobrarlo. Es un asunto judicial abierto: compruébalo en uscis.gov antes de decidir."
                if es else "<b>The $100,000 payment:</b> the government sought a $100,000 payment on certain H-1B petitions. On June 8, 2026 a federal court in Massachusetts vacated the guidance implementing it, and on July 24, 2026 the First Circuit denied a stay of that ruling. USCIS says it is complying while it considers next steps and that it still plans to collect the payment if the order is lifted. This is an open court matter: check uscis.gov before deciding.")
        prox = ("<b>¿Y el próximo sorteo?</b> En los últimos años la inscripción ha abierto en marzo. USCIS anuncia las fechas oficiales del año fiscal 2028 en su web; aquí las pondremos en cuanto se publiquen. Si buscas trabajo con H-1B, ahora es el momento de hablar con el empleador para que prepare su cuenta de organización."
                if es else "<b>What about the next lottery?</b> In recent years registration has opened in March. USCIS announces the official fiscal year 2028 dates on its website; we will add them here as soon as they are published. If you are job hunting with H-1B, now is the time to talk to the employer so it can set up its organizational account.")
        alerta = ("<b>Cuidado con las estafas:</b> nadie puede venderte ni garantizarte una plaza del sorteo. Solo el empleador inscribe, firmando bajo pena de perjurio que la oferta de trabajo es real; inscribirse varias veces o con datos falsos anula la inscripción y puede acabar en investigación."
                  if es else "<b>Beware of scams:</b> nobody can sell or guarantee you a lottery slot. Only the employer registers, attesting under penalty of perjury that the job offer is real; duplicate or false registrations are voided and may be investigated.")
        faq = ([("¿Puedo inscribirme yo mismo en el sorteo H-1B?", "No. Solo el empleador de EE. UU. (o su abogado) inscribe al candidato desde una cuenta de organización de USCIS."),
                ("¿Cuántos visados H-1B hay al año?", "65.000 del cupo general más 20.000 para titulados con máster o doctorado de una universidad de EE. UU."),
                ("¿Qué cambia desde el año fiscal 2027?", "El sorteo pondera por nivel salarial: una oferta de nivel IV entra 4 veces, nivel III 3, nivel II 2 y nivel I 1."),
                ("¿Hay que pagar 100.000 $?", "A 17/12/2026, un tribunal anuló las instrucciones que aplicaban ese pago y USCIS dice que cumple la orden. Es un asunto judicial abierto: confírmalo en uscis.gov.")]
               if es else
               [("Can I register myself for the H-1B lottery?", "No. Only the US employer (or its attorney) registers the candidate from a USCIS organizational account."),
                ("How many H-1B visas are there per year?", "65,000 under the regular cap plus 20,000 for people with a master's degree or higher from a US university."),
                ("What changes from fiscal year 2027?", "The lottery is weighted by wage level: a level IV offer enters 4 times, level III 3, level II 2 and level I 1."),
                ("Do I have to pay $100,000?", "As of December 17, 2026, a court vacated the guidance implementing that payment and USCIS says it is complying. It is an open court matter: confirm at uscis.gov.")])
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        faq_h = "".join(f"<h3>{h(q)}</h3><p>{h(a)}</p>" for q, a in faq)
        work = WORK_SLUG[lang]
        mid = (f'<div class="c" style="border-color:var(--acc);margin-top:18px"><b>{h("🎟️ ¿Vas a por el H-1B? Crea tu espacio gratis y te avisamos cuando USCIS publique las fechas del próximo sorteo y de cualquier cambio oficial." if es else "🎟️ Going for H-1B? Create your free space and we will alert you when USCIS publishes the next lottery dates and any official change.")}</b><br>'
               f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Crear mi espacio gratis" if es else "Create my free space"}</a></div>')
        src = " · ".join(f'<a href="{u}" rel="noopener">{h(t)}</a>' for t, u in H1B_SRC)
        rel = f"guias/{lang}/{H1B_SLUG[lang]}.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{H1B_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS} td,th{{border-bottom:1px solid var(--line);padding:8px 6px;text-align:center}}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{H1B_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="{work}.html">{'Todos los visados de trabajo' if es else 'All US work visas'}</a>
<div class="c" style="margin-top:18px">{cupo}</div>
<h2>{'Cómo funciona, paso a paso' if es else 'How it works, step by step'}</h2><ol style="padding-left:20px">{li}</ol>
{mid}{hist_t}
<div class="c" style="margin-top:16px;border-left:3px solid var(--gold)">{pago}</div>
<div class="c" style="margin-top:16px">{prox}</div>
<div class="c" style="margin-top:16px;border-left:3px solid #e5534b">{alerta}</div>
<h2>{'Preguntas frecuentes' if es else 'Frequently asked questions'}</h2>{faq_h}
<p style="margin-top:16px">{'Fuentes oficiales' if es else 'Official sources'}: {src} ({'comprobadas el' if es else 'checked on'} {H1B_CHECKED}).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls


def build_sitemap(urls):
    items = [f"<url><loc>{SITE}</loc><lastmod>{TODAY}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>"]
    items += [f"<url><loc>{xesc(u)}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>" for u in urls]
    for legal in ("privacidad.html", "privacy.html", "condiciones.html", "terms.html", "cookies.html", "cookie-policy.html"):
        if os.path.exists(os.path.join(ROOT, legal)):
            items.append(f"<url><loc>{SITE}{legal}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.3</priority></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "\n".join(items) + "\n</urlset>\n")


# ---------- Publicación diaria para redes ----------
def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def pick_topic(countries, guides, news, n=None):
    """Rota cada día entre: país, derecho, consejo, ayuda legal y noticia."""
    if n is None:
        n = (date.today() - date(2026, 1, 1)).days
    kind = ["country", "right", "tip", "help", "news"][n % 5]
    hom = load("homologacion.json", {}) or {}
    if hom.get("facts") and n % 7 == 3:
        f = hom["facts"][(n // 7) % len(hom["facts"])]
        pg = {"LIC": ("canje-carnet-conducir-espana", "exchange-foreign-license-spain")}.get(f["dest"])
        if pg:
            u_es, u_en = f"{SITE}guias/es/{pg[0]}.html", f"{SITE}guias/en/{pg[1]}.html"
        else:
            u_es, u_en = f"{SITE}guias/es/homologar-titulo-y-carnet.html", f"{SITE}guias/en/validate-degree-and-license.html"
        return {"kind": "homologa", "label_es": "¿SABÍAS QUE TU TÍTULO…?", "label_en": "DID YOU KNOW YOUR DEGREE…?",
                "title_es": f["es_t"], "title_en": f["en_t"], "body_es": f["es_b"] + " Verifica siempre la fuente oficial.",
                "body_en": f["en_b"] + " Always check the official source.", "url_es": u_es, "url_en": u_en, "tags": ["homologacion", "validateyourdegree"]}
    dests, rights, tips, helps = countries["destinations"], guides["rights"], guides["tips"], guides["legal_help"]
    items = (news or {}).get("items") or []
    if kind == "news" and not items:
        kind = "tip"
    if kind == "country":
        d = dests[(n // 5) % len(dests)]
        return {"kind": kind, "label_es": "GUÍA DEL DÍA", "label_en": "GUIDE OF THE DAY",
                "title_es": f"¿Quieres vivir en {d['es']}?", "title_en": f"Want to live in {d['en']}?",
                "body_es": f"{len(d['routes_es'])} vías legales: " + ", ".join(d["routes_es"][:4]) + ".",
                "body_en": f"{len(d['routes_en'])} legal routes: " + ", ".join(d["routes_en"][:4]) + ".",
                "url_es": page_url("es", d), "url_en": page_url("en", d), "tags": [slug(d["en"]).replace("-", "")]}
    if kind == "right":
        r = rights[(n // 5) % len(rights)]
        return {"kind": kind, "label_es": "TUS DERECHOS", "label_en": "YOUR RIGHTS",
                "title_es": r["es_t"], "title_en": r["en_t"], "body_es": r["es_d"], "body_en": r["en_d"],
                "url_es": SITE + "?lang=es#derechos", "url_en": SITE + "?lang=en#derechos", "tags": ["humanrights"]}
    if kind == "help":
        x = helps[(n // 5) % len(helps)]
        return {"kind": kind, "label_es": "AYUDA LEGAL", "label_en": "LEGAL HELP",
                "title_es": x["es"], "title_en": x["en"],
                "body_es": ("Servicio gratuito. " if x["free"] else "Profesionales regulados. ") + "Enlace oficial en nuestra web.",
                "body_en": ("Free service. " if x["free"] else "Regulated professionals. ") + "Official link on our site.",
                "url_es": SITE + "?lang=es#ayuda", "url_en": SITE + "?lang=en#ayuda", "tags": ["immigrationlawyer"]}
    if kind == "news":
        it = items[(n // 5) % min(len(items), 10)]
        t = it["title"]
        return {"kind": kind, "label_es": "ÚLTIMA HORA", "label_en": "BREAKING",
                "title_es": t, "title_en": t, "body_es": f"Fuente: {it.get('source', '')}. Resumen y guías oficiales en nuestra web.",
                "body_en": f"Source: {it.get('source', '')}. Summary and official guides on our site.",
                "url_es": SITE + "?lang=es", "url_en": SITE + "?lang=en", "tags": ["visanews"]}
    tp = tips[(n // 5) % len(tips)]
    return {"kind": "tip", "label_es": "TRUCO LEGAL", "label_en": "LEGAL TIP",
            "title_es": "Agiliza tus trámites", "title_en": "Speed up your paperwork",
            "body_es": tp["es"], "body_en": tp["en"],
            "url_es": SITE + "?lang=es#recursos", "url_en": SITE + "?lang=en#recursos", "tags": ["visatips"]}


def post_svg(t, lang):
    title = wrap(t["title_" + lang], 24)[:4]
    body = wrap(t["body_" + lang], 38)[:7]
    y = 430
    tl = ""
    for line in title:
        tl += f'<text x="80" y="{y}" font-size="68" font-weight="800" fill="#e7eef6">{xesc(line)}</text>'
        y += 84
    y += 30
    bl = ""
    for line in body:
        bl += f'<text x="80" y="{y}" font-size="40" fill="#b9c8d8">{xesc(line)}</text>'
        y += 58
    host = SITE.replace("https://", "").rstrip("/")
    cta = "Guía gratis con enlaces oficiales" if lang == "es" else "Free guide with official links"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2ee6a6"/><stop offset="1" stop-color="#1fa3ff"/></linearGradient></defs>
<rect width="1080" height="1350" fill="#0b1118"/><rect x="0" y="0" width="1080" height="12" fill="url(#g)"/>
<circle cx="980" cy="1180" r="320" fill="none" stroke="#13202d" stroke-width="60"/>
<g transform="translate(80,90) scale(0.27)"><rect width="512" height="512" rx="112" fill="#101924"/>
<circle cx="256" cy="256" r="150" fill="none" stroke="url(#g)" stroke-width="22"/><ellipse cx="256" cy="256" rx="62" ry="150" fill="none" stroke="url(#g)" stroke-width="16"/>
<path d="M112 206h288M112 306h288" stroke="url(#g)" stroke-width="16" stroke-linecap="round"/>
<path d="M300 372l92-92m0 0h-64m64 0v64" fill="none" stroke="#f5c451" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/></g>
<text x="240" y="150" font-size="46" font-weight="800" fill="#e7eef6" font-family="DejaVu Sans, Arial, sans-serif">Visa<tspan fill="#2ee6a6">Globo</tspan></text>
<g font-family="DejaVu Sans, Arial, sans-serif">
<rect x="80" y="280" rx="26" width="{40 + 26 * len(t['label_' + lang])}" height="56" fill="#0f2a24"/>
<text x="100" y="319" font-size="30" font-weight="700" fill="#2ee6a6" letter-spacing="2">{xesc(t['label_' + lang])}</text>
{tl}{bl}
<rect x="80" y="1150" rx="20" width="920" height="110" fill="url(#g)"/>
<text x="120" y="1200" font-size="34" font-weight="800" fill="#04121a">{xesc(cta)}</text>
<text x="120" y="1240" font-size="28" fill="#04121a">{xesc(host)}</text></g></svg>"""


def build_social(countries, guides, news):
    os.makedirs(os.path.join(ROOT, "social"), exist_ok=True)
    t = pick_topic(countries, guides, news)
    tags_es = ["#visados", "#inmigracion", "#emigrar", "#extranjeria", "#residencia"] + ["#" + x for x in t["tags"]]
    tags_en = ["#visa", "#immigration", "#moveabroad", "#expat", "#residency"] + ["#" + x for x in t["tags"]]
    png_ok = True
    files = {}
    for lang in ("es", "en"):
        base = f"social/{TODAY}-{lang}"
        write(base + ".svg", post_svg(t, lang))
        files[lang] = base + ".svg"
        if shutil.which("rsvg-convert"):
            r = subprocess.run(["rsvg-convert", "-w", "1080", "-h", "1350", os.path.join(ROOT, base + ".svg"),
                                "-o", os.path.join(ROOT, base + ".png")], capture_output=True)
            if r.returncode == 0:
                files[lang] = base + ".png"
            else:
                png_ok = False
        else:
            png_ok = False
    post = {
        "date": TODAY, "kind": t["kind"],
        "image_es": files["es"], "image_en": files["en"],
        "caption_es": f"{t['title_es']}\n\n{t['body_es']}\n\n👉 {t['url_es']}\n\n" + " ".join(tags_es),
        "caption_en": f"{t['title_en']}\n\n{t['body_en']}\n\n👉 {t['url_en']}\n\n" + " ".join(tags_en),
        "url_es": t["url_es"], "url_en": t["url_en"], "title_es": t["title_es"], "title_en": t["title_en"],
    }
    hist = load("social_posts.json", {"posts": []}) or {"posts": []}
    posts = [p for p in hist.get("posts", []) if p.get("date") != TODAY]
    posts.insert(0, post)
    posts = posts[:30]
    keep = set()
    for p in posts:
        for k in ("image_es", "image_en"):
            keep.add(os.path.basename(p[k]).rsplit(".", 1)[0])
    for f in os.listdir(os.path.join(ROOT, "social")):  # se guardan solo 30 días
        if f.startswith("q-") or f == "cola.json":
            continue
        if f.rsplit(".", 1)[0] not in keep:
            os.remove(os.path.join(ROOT, "social", f))
    with open(os.path.join(DATA, "social_posts.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": NOW.isoformat(), "posts": posts}, f, ensure_ascii=False, indent=1)
    return posts, png_ok


# ---------- Cola de 14 días con veto (la publica scripts/social_publisher.py) ----------
HUB_POSTS = [("US", "Emigrar a Estados Unidos: la guía completa", "Moving to the United States: the complete guide"),
             ("ES", "Emigrar a España: la guía completa", "Moving to Spain: the complete guide"),
             ("AU", "Emigrar a Australia: la guía completa", "Moving to Australia: the complete guide")]


def build_queue(countries, guides, news):
    from datetime import timedelta
    folder = os.path.join(ROOT, "social")
    os.makedirs(folder, exist_ok=True)
    old = (load_json_file(os.path.join(folder, "cola.json")) or {}).get("posts", [])
    estados = {p["id"]: p.get("estado", {}) for p in old}
    posts, keep = [], set()
    base = date.today()
    names = {d["code"]: d for d in countries["destinations"]}
    for i in range(14):
        day = base + timedelta(days=i)
        n = (day - date(2026, 1, 1)).days
        if n % 3 == 0:  # cada 3 días, una guía completa de los mercados principales
            code, tes, ten = HUB_POSTS[(n // 3) % len(HUB_POSTS)]
            d = names[code]
            t = {"kind": "hub", "label_es": "GUÍA COMPLETA", "label_en": "COMPLETE GUIDE", "title_es": tes, "title_en": ten,
                 "body_es": "Vías legales, documentos al llegar, dónde dormir los primeros días y tus derechos. Con enlaces oficiales.",
                 "body_en": "Legal routes, documents on arrival, where to sleep the first days and your rights. With official links.",
                 "url_es": f"{SITE}guias/es/emigrar-a-{slug(d['es'])}.html", "url_en": f"{SITE}guias/en/move-to-{slug(d['en'])}.html",
                 "tags": [slug(d["en"]).replace("-", "")]}
        else:
            t = pick_topic(countries, guides, news, n)
        pid = f"{day.isoformat()}-{t['kind']}"
        imgs = {}
        for lang in ("es", "en"):
            stem = f"q-{day.isoformat()}-{lang}"
            keep.add(stem)
            svg = os.path.join(folder, stem + ".svg")
            write(f"social/{stem}.svg", post_svg(t, lang))
            imgs[lang] = f"social/{stem}.svg"
            if shutil.which("rsvg-convert"):
                if subprocess.run(["rsvg-convert", "-w", "1080", "-h", "1350", svg, "-o", svg[:-4] + ".png"],
                                  capture_output=True).returncode == 0:
                    imgs[lang] = f"social/{stem}.png"
        tes = ["#emigrar", "#inmigracion", "#visados", "#latinosenusa", "#residencia"]
        ten = ["#immigration", "#moveabroad", "#visa", "#immigrants", "#newcomers"]
        posts.append({"id": pid, "date": day.isoformat(), "kind": t["kind"], "image_es": imgs["es"], "image_en": imgs["en"],
                      "caption_es": f"{t['title_es']}\n\n{t['body_es']}\n\n👉 {t['url_es']}\n\n" + " ".join(tes),
                      "caption_en": f"{t['title_en']}\n\n{t['body_en']}\n\n👉 {t['url_en']}\n\n" + " ".join(ten),
                      "revisado": True, "estado": estados.get(pid, {})})
    for f in os.listdir(folder):
        if f.startswith("q-") and f.rsplit(".", 1)[0] not in keep:
            os.remove(os.path.join(folder, f))
    with open(os.path.join(folder, "cola.json"), "w", encoding="utf-8") as fh:
        json.dump({"actualizado": NOW.isoformat(), "regla": "auto_con_veto_2h", "posts": posts}, fh, ensure_ascii=False, indent=1)
    return posts


def load_json_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def build_feed(posts):
    """Canal RSS con imagen: Pinterest lo publica solo (Ajustes > Publicación automática)."""
    items = ""
    for p in posts:
        for lang in ("es", "en"):
            img = SITE + p["image_" + lang]
            items += f"""<item><title>{xesc(p['title_' + lang])}</title><link>{xesc(p['url_' + lang])}</link>
<guid isPermaLink="false">{p['date']}-{lang}</guid><pubDate>{datetime.strptime(p['date'], '%Y-%m-%d').strftime('%a, %d %b %Y 08:00:00 +0000')}</pubDate>
<description>{xesc(p['caption_' + lang])}</description><enclosure url="{xesc(img)}" type="{'image/png' if img.endswith('.png') else 'image/svg+xml'}" length="0"/>
<media:content url="{xesc(img)}" medium="image"/></item>\n"""
    write("feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel>
<title>{xesc(BRAND)}</title><link>{SITE}</link><description>Visados, residencia y derechos del inmigrante · Visas, residency and migrant rights</description>
<image><url>{SITE}logo.png</url><title>{xesc(BRAND)}</title><link>{SITE}</link></image>
{items}</channel></rss>
""")


def ping_indexnow(urls):
    host = SITE.split("/")[2]
    body = json.dumps({"host": host, "key": INDEXNOW_KEY, "keyLocation": SITE + INDEXNOW_KEY + ".txt",
                       "urlList": [SITE] + urls[:9999]}).encode()
    try:
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status in (200, 202)
    except Exception as e:
        print("IndexNow:", e)
        return False

ESTA_SLUG = {"es": "esta-o-visado-b1-b2", "en": "esta-vs-b1-b2-visa"}
ESTA_CHECKED = "2026-12-18"
ESTA_SRC = [("travel.state.gov · Visitor Visa", "https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html"),
            ("USA.gov · Visa Waiver Program and ESTA", "https://www.usa.gov/visa-waiver-esta"),
            ("esta.cbp.dhs.gov · ESTA (CBP)", "https://esta.cbp.dhs.gov/")]


def build_esta():
    """ESTA o visado B-1/B-2: cuál necesitas para viajar a EE. UU. (turno 18/12 18:13)."""
    urls = []
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        title = ("ESTA o visado B-1/B-2: cuál necesitas para viajar a Estados Unidos" if es
                 else "ESTA vs B-1/B-2 visa: which one you need to visit the United States")
        desc = ("Diferencias entre el ESTA (Programa de Exención de Visado) y el visado de visitante B-1/B-2, con datos oficiales: quién puede usar cada uno, cuánto tiempo, qué se puede hacer y cómo pedirlo."
                if es else "The differences between ESTA (Visa Waiver Program) and the B-1/B-2 visitor visa, with official data: who can use each, for how long, what you can do and how to apply.")
        intro = ("<b>En corto:</b> si tu país está en el <b>Programa de Exención de Visado</b> y vas por turismo o negocios <b>90 días o menos</b>, normalmente te basta el <b>ESTA</b>, que se pide por internet. Si tu país no está en el programa, si te deniegan el ESTA o si necesitas quedarte más tiempo, necesitas el <b>visado de visitante B-1/B-2</b>, con formulario DS-160 y, por lo general, entrevista en el consulado. Ninguno de los dos permite trabajar ni estudiar."
                 if es else "<b>In short:</b> if your country is in the <b>Visa Waiver Program</b> and you travel for tourism or business for <b>90 days or less</b>, ESTA, applied for online, is usually enough. If your country is not in the program, if your ESTA is denied or if you need to stay longer, you need the <b>B-1/B-2 visitor visa</b>, with Form DS-160 and, in general, a consular interview. Neither one lets you work or study.")
        rows = ([("Quién puede", "Ciudadanos de los países del Programa de Exención de Visado (lista en dhs.gov)", "Cualquier nacionalidad"),
                 ("Para qué", "Turismo o negocios", "B-1: negocios (reuniones, congresos, contratos, herencias) · B-2: turismo, visitas, tratamiento médico"),
                 ("Tiempo por visita", "Hasta 90 días", "Lo decide el agente de frontera al entrar"),
                 ("Cómo se pide", "Por internet en esta.cbp.dhs.gov", "Formulario DS-160 y, por lo general, entrevista en el consulado"),
                 ("Coste", "40,27 $ en total (USA.gov)", "Tasa de solicitud de 185 $ (no reembolsable) y, según nacionalidad, tasa de emisión"),
                 ("Validez", "Normalmente 2 años, o hasta que caduque el pasaporte", "Según el visado concedido"),
                 ("Plazo de respuesta", "Hasta 72 horas", "Según la cita del consulado")]
                if es else
                [("Who can use it", "Citizens of Visa Waiver Program countries (list at dhs.gov)", "Any nationality"),
                 ("Purpose", "Tourism or business", "B-1: business (meetings, conferences, contracts, estates) · B-2: tourism, visiting, medical treatment"),
                 ("Time per visit", "Up to 90 days", "Set by the border officer at entry"),
                 ("How to apply", "Online at esta.cbp.dhs.gov", "Form DS-160 and, in general, a consular interview"),
                 ("Cost", "$40.27 total (USA.gov)", "$185 application fee (non-refundable) and, depending on nationality, an issuance fee"),
                 ("Validity", "Usually 2 years, or until your passport expires", "Depends on the visa issued"),
                 ("Response time", "Up to 72 hours", "Depends on the consulate appointment")])
        tr = "".join(f"<tr><th style='text-align:left'>{h(a)}</th><td>{h(b)}</td><td>{h(c)}</td></tr>" for a, b, c in rows)
        tabla = (f"<h2>{'ESTA y visado B-1/B-2, lado a lado' if es else 'ESTA and B-1/B-2 visa, side by side'}</h2>"
                 f"<div style='overflow-x:auto'><table style='width:100%;border-collapse:collapse;font-size:14px'><tr><th></th><th>ESTA</th><th>{'Visado B-1/B-2' if es else 'B-1/B-2 visa'}</th></tr>{tr}</table></div>")
        no = ("<b>Lo que no se puede hacer con un visado de visitante:</b> estudiar, trabajar, actuar cobrando o ante público que paga, entrar como tripulante de barco o avión, trabajar como prensa extranjera ni quedarse a vivir. El turismo de parto tampoco está permitido. Sí se permiten cursos cortos de ocio que no cuenten para un título y participar sin cobrar en eventos musicales o deportivos de aficionados."
              if es else "<b>What you cannot do on a visitor visa:</b> study, work, give paid performances or perform before a paying audience, arrive as a ship or aircraft crewmember, work as foreign press, or live permanently in the US. Birth tourism is not allowed either. Short recreational courses that do not count toward a degree, and unpaid participation in amateur music or sports events, are allowed.")
        pasos = ([("Comprueba tu país", "Mira en dhs.gov si tu nacionalidad está en el Programa de Exención de Visado. Si no está, ve directamente al visado B-1/B-2."),
                  ("Pide el ESTA solo en la web oficial", "Solicítalo en esta.cbp.dhs.gov (o la app oficial de CBP). Hay webs que cobran más por hacer lo mismo: el coste oficial total es de 40,27 $. La respuesta puede tardar hasta 72 horas, así que no lo dejes para el último día."),
                  ("Si no puedes usar el ESTA, pide el B-1/B-2", "Rellena el DS-160 en internet (con tu foto) e imprime la hoja de confirmación, paga la tasa de 185 $ si te corresponde y pide cita en el consulado de EE. UU. de tu país para la entrevista."),
                  ("En la frontera", "Ni el ESTA ni el visado garantizan la entrada: el agente de CBP decide al llegar. Lleva tu billete de vuelta, dónde te alojas y con qué medios cuentas.")]
                 if es else
                 [("Check your country", "See at dhs.gov whether your nationality is in the Visa Waiver Program. If it is not, go straight to the B-1/B-2 visa."),
                  ("Apply for ESTA only on the official site", "Apply at esta.cbp.dhs.gov (or the official CBP app). Some websites charge more to do the same thing: the official total cost is $40.27. The answer can take up to 72 hours, so do not leave it to the last day."),
                  ("If you cannot use ESTA, apply for B-1/B-2", "Complete Form DS-160 online (with your photo) and print the confirmation page, pay the $185 fee if it applies to you and book an interview at the US consulate in your country."),
                  ("At the border", "Neither ESTA nor a visa guarantees entry: the CBP officer decides on arrival. Carry your return ticket, where you will stay and how you will support yourself.")])
        li = "".join(f"<li style='margin:8px 0'><b>{h(a)}.</b> {h(b)}</li>" for a, b in pasos)
        emig = ("<b>¿Quieres vivir o trabajar en EE. UU.?</b> El ESTA y el visado de visitante no sirven para eso. Mira las vías legales para trabajar (H-1B, L-1, O-1 y otras) o la guía completa para emigrar a Estados Unidos."
                if es else "<b>Want to live or work in the US?</b> ESTA and the visitor visa are not for that. See the legal routes to work (H-1B, L-1, O-1 and more) or the full guide to moving to the United States.")
        alerta = ("<b>Cuidado con las estafas:</b> nadie puede garantizarte un ESTA ni un visado. Solo CBP aprueba el ESTA y solo el consulado concede el visado. Usa siempre webs que terminen en .gov."
                  if es else "<b>Beware of scams:</b> nobody can guarantee you an ESTA or a visa. Only CBP approves ESTA and only the consulate issues a visa. Always use websites ending in .gov.")
        faq = ([("¿Necesito visado para viajar a EE. UU. como turista?", "Si tu país está en el Programa de Exención de Visado y vas 90 días o menos por turismo o negocios, normalmente basta con el ESTA. Si no, necesitas el visado B-1/B-2."),
                ("¿Cuánto cuesta el ESTA?", "Según USA.gov, el coste total es de 40,27 $. Pídelo solo en esta.cbp.dhs.gov."),
                ("¿Cuánto tiempo puedo quedarme con el ESTA?", "Hasta 90 días por visita. El ESTA suele valer 2 años para varios viajes, o hasta que caduque tu pasaporte."),
                ("¿Puedo trabajar o estudiar con el ESTA o el visado B-1/B-2?", "No. Para trabajar o estudiar necesitas el visado correspondiente (por ejemplo, de trabajo o de estudiante).")]
               if es else
               [("Do I need a visa to visit the US as a tourist?", "If your country is in the Visa Waiver Program and you stay 90 days or less for tourism or business, ESTA is usually enough. Otherwise you need a B-1/B-2 visa."),
                ("How much does ESTA cost?", "According to USA.gov, the total cost is $40.27. Apply only at esta.cbp.dhs.gov."),
                ("How long can I stay with ESTA?", "Up to 90 days per visit. ESTA is usually valid for 2 years for multiple trips, or until your passport expires."),
                ("Can I work or study on ESTA or a B-1/B-2 visa?", "No. To work or study you need the right visa (for example, a work or student visa).")])
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        faq_h = "".join(f"<h3>{h(q)}</h3><p>{h(a)}</p>" for q, a in faq)
        work = WORK_SLUG[lang]
        move = "emigrar-a-estados-unidos" if es else "move-to-united-states"
        mid = (f'<div class="c" style="border-color:var(--acc);margin-top:18px"><b>{h("✈️ ¿Preparas tu viaje o tu mudanza a EE. UU.? Crea tu espacio gratis y te avisamos de cualquier cambio oficial en el ESTA, los visados y las tasas." if es else "✈️ Planning your trip or move to the US? Create your free space and we will alert you to any official change in ESTA, visas and fees.")}</b><br>'
               f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Crear mi espacio gratis" if es else "Create my free space"}</a></div>')
        src = " · ".join(f'<a href="{u}" rel="noopener">{h(t)}</a>' for t, u in ESTA_SRC)
        rel = f"guias/{lang}/{ESTA_SLUG[lang]}.html"
        write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}guias/{other}/{ESTA_SLUG[other]}.html"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS} td,th{{border-bottom:1px solid var(--line);padding:8px 6px;text-align:center;vertical-align:top}}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{ESTA_SLUG[other]}.html">{'English' if es else 'Español'}</a> <a class="btn" href="{move}.html">{'Guía para emigrar a EE. UU.' if es else 'Moving to the US guide'}</a>
<div class="c" style="margin-top:18px">{intro}</div>
{tabla}
<div class="c" style="margin-top:16px;border-left:3px solid var(--gold)">{no}</div>
<h2>{'Qué hacer, paso a paso' if es else 'What to do, step by step'}</h2><ol style="padding-left:20px">{li}</ol>
{mid}
<div class="c" style="margin-top:16px">{emig}<p style="margin-top:12px"><a class="btn p" href="{work}.html">{'💼 Visados de trabajo en EE. UU.' if es else '💼 US work visas'}</a> <a class="btn" href="{move}.html">{'🧭 Emigrar a Estados Unidos' if es else '🧭 Move to the United States'}</a></p></div>
<div class="c" style="margin-top:16px;border-left:3px solid #e5534b">{alerta}</div>
<h2>{'Preguntas frecuentes' if es else 'Frequently asked questions'}</h2>{faq_h}
<p style="margin-top:16px">{'Fuentes oficiales' if es else 'Official sources'}: {src} ({'comprobadas el' if es else 'checked on'} {ESTA_CHECKED}).</p>
{cta_html(lang)}<p class="n" style="margin-top:18px">{h(TX[lang]['note'])}</p></main>
<footer><div class="w">© {NOW.year} {h(CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(CFG.get('contact_email', ''))}">{h(CFG.get('contact_email', ''))}</a></div></footer></body></html>""")
        urls.append(SITE + rel)
    return urls



def main():
    countries, guides, news = load("countries.json"), load("global_guides.json"), load("news_feed.json")
    urls = build_guide_pages(countries, guides)
    hubs = build_hubs(countries)
    urls = hubs + urls
    urls += build_section_pages(countries)
    urls += (load("improvements.json", {}) or {}).get("urls", [])  # páginas de rutas del motor de mejora
    urls += build_bulletin()  # boletín de visas de EE. UU. (motor 11)
    urls += build_normas()  # cambios oficiales de inmigración (motores 14 y 15)
    urls += build_tps()  # TPS por país (motor 22)
    urls += build_work_visas()  # visado de trabajo en EE. UU.
    urls += build_h1b()  # H-1B: sorteo y cupo (turno 17/12 19:13)
    urls += build_esta()  # ESTA o visado B-1/B-2 (turno 18/12 18:13)
    urls += (load("homologa_urls.json", {}) or {}).get("urls", [])  # homologa título y carnet (motor 25)
    urls += build_index(countries)  # índice de todas las guías (EE. UU. primero)
    build_sitemap(urls)
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    posts, png_ok = build_social(countries, guides, news)
    queue = build_queue(countries, guides, news)
    build_feed(posts)
    pinged = False if os.environ.get("VISA_OFFLINE") == "1" else ping_indexnow(urls)

    st = load("status.json", {}) or {}
    engines = [e for e in st.get("engines", []) if e["id"] not in ("seo", "social", "search")]
    engines += [
        {"id": "seo", "es": "Escaparate: páginas para Google y Bing", "en": "Showcase: pages for Google & Bing", "ok": True,
         "detail_es": f"{len(urls)} páginas de guías + mapa del sitio", "detail_en": f"{len(urls)} guide pages + sitemap"},
        {"id": "social", "es": "Distribución: publicación diaria para redes", "en": "Distribution: daily social post", "ok": png_ok,
         "detail_es": f"Hoy: {posts[0]['title_es'][:60]} · {len(posts)} en archivo", "detail_en": f"Today: {posts[0]['title_en'][:60]} · {len(posts)} archived"},
        {"id": "search", "es": "Aviso diario a Bing (IndexNow)", "en": "Daily Bing ping (IndexNow)",
         "ok": pinged or os.environ.get("VISA_OFFLINE") == "1",
         "detail_es": "Bing avisado hoy" if pinged else "Se reintenta mañana", "detail_en": "Bing notified today" if pinged else "Retrying tomorrow"},
    ]
    st["engines"] = engines
    st.setdefault("totals", {})["pages"] = len(urls)
    st["totals"]["posts"] = len(posts)
    if st.get("history"):
        st["history"][-1]["ok"] = all(e["ok"] for e in engines)
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print("Growth OK:", len(urls), "pages,", posts[0]["image_es"], "pinged:", pinged)


if __name__ == "__main__":
    main()
