# -*- coding: utf-8 -*-
"""
Motor de MEJORA DIARIA (crecimiento continuo), solo librería estándar.

Cada día, sin intervención:
  1. Crea nuevas páginas "De [país] a [país]" (hasta 24 al día, en español e inglés),
     empezando por las rutas migratorias más buscadas. Solo usa datos verificados
     (reglas estables + enlaces oficiales), nunca inventa requisitos.
  2. Revisa la calidad de todas las páginas (título, descripción, enlaces) y corrige
     solo lo que se pueda corregir de forma segura.
  3. Guarda un diario de mejoras (data/improvements.json) que se ve en el panel del dueño.
"""
import json
import os
import re
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_engine as G  # reutiliza estilos, slug y textos  # noqa: E402

ROOT, DATA, NOW = G.ROOT, G.DATA, G.NOW
PER_DAY = 12  # parejas por día (x2 idiomas = 24 páginas nuevas)

# Rutas con más demanda primero (origen, destino)
PRIORITY_ORIGINS = ["MX", "CO", "VE", "AR", "PE", "EC", "CU", "DO", "HN", "GT", "SV", "NI", "BO",
                    "CL", "UY", "PY", "BR", "MA", "IN", "PH", "NG", "PK", "SN", "DZ", "UA", "RU",
                    "CN", "ES", "US", "GB", "IT", "FR", "DE", "PT", "RO", "CA", "AU", "IE", "NL", "PA", "CR"]
PRIORITY_DESTS = ["ES", "US", "CA", "DE", "GB", "IT", "PT", "AU", "FR", "MX", "CH", "NL", "IE",
                  "NZ", "AR", "CL", "BR", "AE", "JP"]

RULES = {
    "free_movement": ("Como ciudadano de {o}, tienes libre circulación en {d} (normas de la UE/EEE/Suiza): puedes vivir y trabajar sin visado. Para estancias de más de 3 meses suele exigirse registrarte como residente.",
                      "As a citizen of {o}, you have free movement in {d} (EU/EEA/Swiss rules): you can live and work without a visa. Stays over 3 months usually require registering as a resident."),
    "schengen_check": ("{d} forma parte del espacio Schengen. Las estancias cortas permiten hasta 90 días en cualquier periodo de 180 días, con o sin visado según tu nacionalidad: compruébalo en el enlace oficial antes de viajar.",
                       "{d} is part of the Schengen area. Short stays allow up to 90 days in any 180-day period, with or without a visa depending on your nationality: check the official link before travelling."),
    "official_check": ("Los requisitos para ciudadanos de {o} los publica el gobierno de {d} en su portal oficial (enlaces abajo). Es la única fuente válida y cambia con frecuencia.",
                       "Requirements for citizens of {o} are published by the government of {d} on its official portal (links below). It is the only valid source and changes often."),
}


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def pair_rel(lang, o, d):
    if lang == "es":
        return f"guias/es/de-{G.slug(o['es'])}-a-{G.slug(d['es'])}.html"
    return f"guias/en/from-{G.slug(o['en'])}-to-{G.slug(d['en'])}.html"


def pair_page(lang, o, d, rule, guides, verified):
    tx = G.TX[lang]
    other = "en" if lang == "es" else "es"
    url = G.SITE + pair_rel(lang, o, d)
    if lang == "es":
        title = f"De {o['es']} a {d['es']}: visados y residencia | {G.BRAND}"
        h1 = f"De {o['es']} a {d['es']}"
        desc = f"Guía para personas de {o['es']} que quieren ir a {d['es']}: vías legales, pasos y enlaces oficiales revisados cada día."
    else:
        title = f"From {o['en']} to {d['en']}: visas & residence | {G.BRAND}"
        h1 = f"From {o['en']} to {d['en']}"
        desc = f"Guide for people from {o['en']} moving to {d['en']}: legal routes, steps and official links checked daily."
    rtxt = RULES[rule][0 if lang == "es" else 1].format(o=o[lang], d=d[lang])
    routes = "".join(f'<span class="t">{G.h(r)}</span>' for r in d["routes_" + lang])
    links = "".join(f'<li><a href="{G.h(l["url"])}" target="_blank" rel="noopener">{G.h(l[lang])}</a></li>' for l in d["links"])
    steps = "".join(f"<li>{G.h(s)}</li>" for s in tx["s"])
    helps = [x for x in guides["legal_help"] if x["c"] in (d["code"], "INT")]
    help_html = "".join(f'<li><a href="{G.h(x["url"])}" target="_blank" rel="noopener">{G.h(x[lang])}</a></li>' for x in helps)
    shares = "".join(f'<a class="btn" href="{G.h(u)}" target="_blank" rel="noopener">{n}</a>' for n, u in G.share_links(url, h1))
    country_page = G.page_url(lang, d)
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{G.h(title)}</title><meta name="description" content="{G.h(desc)}"><link rel="canonical" href="{G.h(url)}">
<link rel="alternate" hreflang="{lang}" href="{G.h(url)}"><link rel="alternate" hreflang="{other}" href="{G.h(G.SITE + pair_rel(other, o, d))}"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{G.h(title)}"><meta property="og:description" content="{G.h(desc)}"><meta property="og:image" content="{G.SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{G.CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{G.h(G.BRAND)}">{G.h(G.BRAND)}</a></div></header>
<main class="w"><small>{G.h(tx['guide'])}</small><h1>{d['flag']} {G.h(h1)}</h1><p style="color:var(--mut)">{G.h(desc)}</p>
<a class="btn p" href="../../?lang={lang}">{G.h(tx['open'])}</a> <a class="btn" href="{G.h(country_page)}">{G.h(d[lang])}</a>
<div class="c" style="margin-top:18px"><p style="margin:0;font-size:17px">{G.h(rtxt)}</p></div>
<div class="g" style="margin-top:18px"><div class="c"><h2>{G.h(tx['routes'])}</h2>{routes}</div>
<div class="c"><h2>{G.h(tx['steps'])}</h2><ol>{steps}</ol></div>
<div class="c"><h2>{G.h(tx['links'])}</h2><ul>{links}</ul></div>
<div class="c"><h2>{G.h(tx['help'])}</h2><ul>{help_html}</ul></div></div>
<p class="n" style="margin-top:20px">{G.h(tx['verified'])} {G.h(verified)}. {G.h(tx['note'])}</p>
{G.cta_html(lang)}{G.related_html(lang, d)}
<h3>{G.h(tx['share'])}</h3>{shares}</main>
<footer><div class="w">© {NOW.year} {G.h(G.CFG.get('company', 'Community16 LLC'))}</div></footer></body></html>"""


def quality_audit():
    """Revisa todas las páginas generadas y corrige lo seguro."""
    fixed, issues, total = 0, [], 0
    base = os.path.join(ROOT, "guias")
    for lang in ("es", "en"):
        folder = os.path.join(base, lang)
        if not os.path.isdir(folder):
            continue
        for fn in os.listdir(folder):
            p = os.path.join(folder, fn)
            total += 1
            html = open(p, encoding="utf-8").read()
            orig = html
            m = re.search(r"<title>(.*?)</title>", html)
            if not m or not m.group(1).strip():
                issues.append(f"{lang}/{fn}: sin título")
            if 'name="description"' not in html:
                issues.append(f"{lang}/{fn}: sin descripción")
            if 'target="_blank"' in html and 'rel="noopener"' not in html:
                html = html.replace('target="_blank"', 'target="_blank" rel="noopener"')
            if html != orig:
                open(p, "w", encoding="utf-8").write(html)
                fixed += 1
    return total, fixed, issues


def build_digest(news):
    """Página diaria de noticias reales (archivo que crece cada día, con fuente y enlace)."""
    items = (news or {}).get("items") or []
    if not items:
        return []
    urls = []
    for lang in ("es", "en"):
        mine = [i for i in items if i.get("lang") == lang] or items
        title = (f"Noticias de visados e inmigración — {G.TODAY}" if lang == "es"
                 else f"Visa & immigration news — {G.TODAY}")
        rel = f"guias/{lang}/{'noticias' if lang == 'es' else 'news'}-{G.TODAY}.html"
        lis = "".join(f'<li><a href="{G.h(i["url"])}" target="_blank" rel="noopener">{G.h(i["title"])}</a>'
                      f' <small style="color:var(--mut)">— {G.h(i.get("source", ""))}</small></li>' for i in mine[:25])
        note = ("Titulares recogidos automáticamente de medios y fuentes oficiales. Abre cada enlace para leer la noticia completa en su fuente."
                if lang == "es" else "Headlines collected automatically from media and official sources. Open each link to read the full story at its source.")
        G.write(rel, f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{G.h(title)} | {G.h(G.BRAND)}</title><meta name="description" content="{G.h((title + ': ' + ' · '.join(i['title'] for i in mine[:2]))[:155])}"><link rel="canonical" href="{G.SITE}{rel}">
<link rel="icon" href="../../logo.svg"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{G.CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}"><img src="../../logo.svg" alt="{G.h(G.BRAND)}">{G.h(G.BRAND)}</a></div></header>
<main class="w"><h1>{G.h(title)}</h1><p class="n">{G.h(note)}</p><div class="c"><ol>{lis}</ol></div>
{news_next_html(lang)}</main>
<footer><div class="w">© {NOW.year} {G.h(G.CFG.get('company', 'Community16 LLC'))}</div></footer></body></html>""")
        urls.append(G.SITE + rel)
    patch_news_archive()
    return urls


NEWS_MARK = "<!--vg-news-next-->"
NEWS_LINKS = {
    "es": [("cambios-oficiales-de-inmigracion.html", "🏛️ Cambios oficiales de inmigración, con su fuente"),
           ("boletin-de-visas-estados-unidos.html", "📅 Boletín de visas de EE. UU. (fechas de prioridad)"),
           ("tps-estados-unidos-por-pais.html", "🛡️ TPS en EE. UU. por país"),
           ("index.html", "📚 Todas las guías por país")],
    "en": [("official-immigration-changes.html", "🏛️ Official immigration changes, with their source"),
           ("us-visa-bulletin.html", "📅 U.S. Visa Bulletin (priority dates)"),
           ("tps-united-states-by-country.html", "🛡️ TPS in the U.S. by country"),
           ("index.html", "📚 All guides by country")],
}


def news_next_html(lang):
    """Final de la página diaria de noticias: qué significa para ti (guías oficiales), alta gratis y Premium.
    Antes solo había un botón a la portada: quien llegaba por una noticia no tenía camino al alta."""
    es = lang == "es"
    links = [(f, t) for f, t in NEWS_LINKS[lang] if os.path.exists(os.path.join(ROOT, "guias", lang, f))]
    head = "¿Te afecta? Compruébalo en la fuente oficial" if es else "Does it affect you? Check the official source"
    box = ("Recibe gratis los cambios que afectan a tu ruta: crea tu espacio con tu plan paso a paso, tu lista de documentos y tus avisos."
           if es else "Get the changes that affect your route for free: create your space with your step-by-step plan, document checklist and alerts.")
    note = ("Los titulares son de sus medios y fuentes; la fuente oficial siempre manda. VisaGlobo no sustituye a un abogado colegiado."
            if es else "Headlines belong to their outlets and sources; the official source always prevails. VisaGlobo is not a substitute for a licensed attorney.")
    email = G.CFG.get("contact_email", "info@visaglobo.com")
    return (NEWS_MARK
            + f'<div class="c" style="margin-top:18px"><h2>{G.h(head)}</h2><ul>'
            + "".join(f'<li><a href="{G.h(f)}">{G.h(t)}</a></li>' for f, t in links) + "</ul></div>"
            + f'<div class="c" style="border-color:var(--acc);margin-top:18px"><b>{G.h(box)}</b><br>'
            + f'<a class="btn p" style="margin-top:10px" href="../../?lang={lang}#cuenta">{"Crear mi espacio gratis" if es else "Create my free space"}</a> '
            + f'<a class="btn" style="margin-top:10px" href="../../?lang={lang}#planes">{"⭐ Avisos diarios: plan gratis y Premium" if es else "⭐ Daily alerts: free plan and Premium"}</a></div>'
            + f'<p class="n" style="margin-top:14px">{G.h(note)} · <a href="mailto:{G.h(email)}">{G.h(email)}</a></p>')


def patch_news_archive():
    """Pone el mismo final (y el enlace entre la versión ES y EN del mismo día) en las páginas de noticias ya
    publicadas. Idempotente: si la página ya lleva la marca, no se toca."""
    n = 0
    for lang, pre, other, opre in (("es", "noticias", "en", "news"), ("en", "news", "es", "noticias")):
        folder = os.path.join(ROOT, "guias", lang)
        if not os.path.isdir(folder):
            continue
        for fn in sorted(os.listdir(folder)):
            m = re.match(pre + r"-(\d{4}-\d\d-\d\d)\.html$", fn)
            if not m:
                continue
            p = os.path.join(folder, fn)
            html = open(p, encoding="utf-8").read()
            orig = html
            if NEWS_MARK not in html:
                html, k = re.subn(r'<p><a class="btn p" href="\.\./\.\./\?lang=(?:es|en)">[^<]*</a></p></main>',
                                  lambda _m: news_next_html(lang) + "</main>", html, count=1)
                if not k:
                    html = html.replace("</main>", news_next_html(lang) + "</main>", 1)
            ofn = f"{opre}-{m.group(1)}.html"
            if 'hreflang=' not in html and os.path.exists(os.path.join(ROOT, "guias", other, ofn)):
                alt = (f'<link rel="alternate" hreflang="{lang}" href="{G.SITE}guias/{lang}/{fn}">'
                       f'<link rel="alternate" hreflang="{other}" href="{G.SITE}guias/{other}/{ofn}">')
                html = html.replace('<link rel="icon"', alt + '<link rel="icon"', 1)
            if html != orig:
                open(p, "w", encoding="utf-8").write(html)
                n += 1
    return n


def site_score(pages, news, links):
    """Puntuación diaria 0-100 para ver si la web crece y mejora."""
    ok = links.get("ok", 0)
    checked = max(links.get("checked", 0), 1)
    s = min(pages / 400, 1) * 40 + (ok / checked) * 35 + min(len((news or {}).get("items") or []) / 30, 1) * 25
    return round(s)


def main():
    countries, guides = load("countries.json", None), load("global_guides.json", None)
    matrix = (load("visa_matrix.json", {}) or {}).get("matrix", {})
    if not countries or not guides:
        print("Sin datos base: el mantenimiento lo restaurará.")
        return
    reg = load("improvements.json", {"pairs": [], "log": []})
    done = set(reg.get("pairs", []))
    O = {o["code"]: o for o in countries["origins"]}
    D = {d["code"]: d for d in countries["destinations"]}
    queue = [(o, d) for d in PRIORITY_DESTS for o in PRIORITY_ORIGINS
             if o in O and d in D and o != d and f"{o}-{d}" not in done]
    # intercalar destinos para variedad diaria
    queue.sort(key=lambda x: (PRIORITY_ORIGINS.index(x[0]), PRIORITY_DESTS.index(x[1])))
    # Mejora aprendida de la competencia: si sus temas nuevos (de los últimos 7 días) nombran países,
    # adelantamos nuestras rutas con esos países. Solo se usa el tema; el contenido es siempre nuestro y oficial.
    comp = load("competencia.json", {}) or {}
    names = {}
    for o in countries["origins"]:
        for k in ("es", "en"):
            names[G.slug(o[k]).replace("-", " ")] = o["code"]
    for d_ in countries["destinations"]:
        for k in ("es", "en"):
            names[G.slug(d_[k]).replace("-", " ")] = d_["code"]
    recientes = [i for i in comp.get("ideas", []) if i.get("fecha", "") >= (NOW.date().fromordinal(NOW.date().toordinal() - 7)).isoformat()]
    hot = {}
    for i in recientes:
        t = " " + G.slug(i.get("tema", "")).replace("-", " ") + " "
        for nm, code in names.items():
            if len(nm) > 3 and f" {nm} " in t:
                hot[code] = hot.get(code, 0) + 1
    comp_note = ""
    if hot:
        queue.sort(key=lambda x: -(hot.get(x[0], 0) + hot.get(x[1], 0)))
        top = sorted(hot.items(), key=lambda kv: -kv[1])[:3]
        comp_note = "Mejora aprendida de la competencia: se adelantan rutas de " + ", ".join(f"{c} ({n} tema{'s' if n != 1 else ''})" for c, n in top)
    new = []
    for oc, dc in queue[:PER_DAY]:
        rule = matrix.get(f"{oc}-{dc}", "official_check")
        if rule == "own":
            continue
        for lang in ("es", "en"):
            G.write(pair_rel(lang, O[oc], D[dc]), pair_page(lang, O[oc], D[dc], rule, guides, countries["verified_on"]))
        new.append(f"{oc}-{dc}")
    # regenera las ya creadas (así heredan cada día los enlaces y datos actualizados)
    for key in done:
        oc, dc = key.split("-")
        if oc in O and dc in D:
            rule = matrix.get(key, "official_check")
            for lang in ("es", "en"):
                G.write(pair_rel(lang, O[oc], D[dc]), pair_page(lang, O[oc], D[dc], rule, guides, countries["verified_on"]))
    pairs = sorted(done | set(new))
    total, fixed, issues = quality_audit()
    actions = []
    if new:
        actions.append(f"+{len(new) * 2} páginas nuevas de rutas ({', '.join(new[:6])}{'…' if len(new) > 6 else ''})")
    actions.append(f"Calidad revisada en {total} páginas, {fixed} corregidas automáticamente")
    if comp_note:
        actions.append(comp_note)
    if issues:
        actions.append(f"{len(issues)} avisos de calidad para revisar")
    log = [l for l in reg.get("log", []) if l.get("date") != G.TODAY][-59:]
    log.append({"date": G.TODAY, "actions": actions, "new_pages": len(new) * 2})
    remaining = len([1 for o in PRIORITY_ORIGINS for d in PRIORITY_DESTS
                     if o in O and d in D and o != d and f"{o}-{d}" not in pairs])
    urls = []
    for key in pairs:
        oc, dc = key.split("-")
        if oc in O and dc in D:
            urls += [G.SITE + pair_rel("es", O[oc], D[dc]), G.SITE + pair_rel("en", O[oc], D[dc])]
    prev_digests = reg.get("digests", [])
    new_digests = build_digest(load("news_feed.json", {}))
    digests = (new_digests + [u for u in prev_digests if u not in new_digests])[:180]
    if new_digests:
        log[-1]["actions"].append("Nueva página de noticias del día (español e inglés)")
    urls += digests
    total_pages = total + len(digests)
    score = site_score(total_pages, load("news_feed.json", {}), load("link_check.json", {}))
    prev_score = (reg.get("log") or [{}])[-1].get("score") if reg.get("log") else None
    log[-1]["score"] = score
    log[-1]["actions"].append(f"Puntuación de la web: {score}/100" + (f" (ayer {prev_score})" if prev_score is not None else ""))
    with open(os.path.join(DATA, "improvements.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": NOW.isoformat(), "pairs": pairs, "urls": urls, "remaining": remaining,
                   "quality_issues": issues[:30], "digests": digests, "score": score, "log": log}, f, ensure_ascii=False, indent=1)
    print(f"Mejora diaria: {len(new)} rutas nuevas, {len(pairs)} en total, quedan {remaining}")


if __name__ == "__main__":
    main()
