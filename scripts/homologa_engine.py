# -*- coding: utf-8 -*-
"""
Motor 25 de VisaGlobo · Homologa tu título y tu carnet de conducir (solo librería estándar).

Lee data/homologacion.json y data/carnet.json (cada regla lleva su fuente oficial y su fecha de revisión)
y genera las páginas SEO ES/EN en guias/{es,en}/: portal, un destino por página, canje del carnet en España
y carnet extranjero en EE. UU. Escribe data/homologa_urls.json (growth_engine.py lo añade al mapa del sitio,
que reconstruye cada día) y su entrada en data/status.json.
Todo lo que no se ha podido confirmar en una fuente oficial se muestra como «verificar con la fuente oficial».
"""
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import growth_engine as G  # noqa: E402  (plantillas, CSS, helpers y configuración comunes)

ROOT, DATA, SITE, BRAND, CSS, h, slug, write = G.ROOT, G.DATA, G.SITE, G.BRAND, G.CSS, G.h, G.slug, G.write
HOM = G.load("homologacion.json", {}) or {}
CAR = G.load("carnet.json", {}) or {}

HUB = {"es": "homologar-titulo-y-carnet", "en": "validate-degree-and-license"}
DEST = {"es": "homologar-titulo-en", "en": "validate-degree-in"}
LIC_ES = {"es": "canje-carnet-conducir-espana", "en": "exchange-foreign-license-spain"}
LIC_US = {"es": "carnet-extranjero-en-estados-unidos", "en": "foreign-license-in-the-united-states"}
EXTRA_CSS = (".bd{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;margin-left:6px}"
             ".ok{background:#0d2a20;color:#2ee6a6}.vf{background:#2a2209;color:#f5c451}"
             "table{border-collapse:collapse;width:100%;font-size:14px}td,th{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}"
             ".al{border-left:3px solid #ff7a59;background:#2a1510;padding:12px 14px;border-radius:8px;margin:12px 0}")


def dest_slug(lang, d):
    name = d[lang]
    if d["code"] == "EU":
        name = "Unión Europea" if lang == "es" else "European Union"
    return f"{DEST[lang]}-{slug(name)}"


def src_map():
    return {s["id"]: s for s in HOM.get("sources", [])}


def badge(lang, ok):
    if ok == "verified":
        return f'<span class="bd ok">{"verificado" if lang == "es" else "verified"}</span>'
    return f'<span class="bd vf">{"verificar con la fuente oficial" if lang == "es" else "verify with the official source"}</span>'


def src_html(lang, ids, smap):
    es = lang == "es"
    out = []
    for i in ids:
        s = smap.get(i)
        if not s:
            continue
        when = (f" · {'revisado el' if es else 'checked on'} {h(s['last_verified'])}" if s.get("last_verified")
                else f" · {'sin revisar: verificar con la fuente oficial' if es else 'not read: verify with the official source'}")
        out.append(f'<li><a href="{h(s["url"])}" rel="noopener">{h(s["label_" + lang])}</a>{when}</li>')
    return "<ul>" + "".join(out) + "</ul>"


def plan_block(lang, pais="", es_portal=False):
    """«Sigue con tu plan» al final de cada página de homologación y carnet (turno 15/12): antes eran un callejón
    sin salida (sin alta gratis ni Premium). Solo enlaza guías que existen; el aviso de cambios es el mismo que
    promete la portada para Premium («te avisamos cuando cambie una norma de homologación o de canje»)."""
    es = lang == "es"
    folder = os.path.join(ROOT, "guias", lang)
    pares = []
    if pais:
        pares = ([(f"emigrar-a-{pais}", "🧭 Guía completa del país"), (f"al-llegar-a-{pais}", "🛬 Qué hacer al llegar")] if es
                 else [(f"move-to-{pais}", "🧭 Full country guide"), (f"arriving-in-{pais}", "🛬 What to do on arrival")])
    if not es_portal:
        pares.append((HUB[lang], "🎓 Títulos y carnet en otros países" if es else "🎓 Degrees and licences in other countries"))
    a = "".join(f'<a class="btn" href="{s}.html" style="margin:4px 6px 4px 0">{t}</a>'
                for s, t in pares if os.path.exists(os.path.join(folder, s + ".html")))
    txt = ("🔔 <b>¿Te avisamos si cambia una norma que te afecte?</b> Crea gratis tu espacio y guarda tus países. "
           "Con Premium te avisamos cuando cambie una norma de homologación o de canje de carnet que te afecte. "
           "Todo lo de esta página sigue siendo gratis." if es else
           "🔔 <b>Want to know if a rule that affects you changes?</b> Create your free space and save your countries. "
           "With Premium we alert you when a degree-recognition or licence-exchange rule that affects you changes. "
           "Everything on this page stays free.")
    a += (f'<a class="btn p" href="../../?lang={lang}#cuenta" style="margin:4px 6px 4px 0">{"Crear mi espacio gratis" if es else "Create my free space"}</a>'
          f'<a class="btn" href="../../?lang={lang}#planes" style="margin:4px 6px 4px 0;border-color:var(--gold);color:var(--gold)">{"⭐ Ver plan gratis y Premium" if es else "⭐ See free and Premium plans"}</a>')
    return (f'<div class="c" data-plan="1" style="margin:22px 0 0;border-color:var(--gold)"><h2 style="margin-top:0">'
            f'{"Sigue con tu plan" if es else "Keep going with your plan"}</h2><p>{txt}</p>{a}</div>')


def shell(lang, rel, title, desc, alt_rel, body, pais="", es_portal=False):
    es, other = lang == "es", ("en" if lang == "es" else "es")
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} | {h(BRAND)}</title><meta name="description" content="{h(desc)}"><link rel="canonical" href="{SITE}{rel}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{rel}"><link rel="alternate" hreflang="{other}" href="{SITE}{alt_rel}"><link rel="icon" href="../../logo.svg">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}"><meta property="og:image" content="{SITE}logo.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS}{EXTRA_CSS}</style></head><body>
<header><div class="w"><a class="b" href="../../?lang={lang}" style="display:flex;padding:0;background:none"><img src="../../logo.svg" alt="{h(BRAND)}">{h(BRAND)}</a></div></header>
<main class="w"><h1>{h(title)}</h1><p style="color:var(--mut)">{h(desc)}</p>
<a class="btn" href="../{other}/{alt_rel.split('/')[-1]}">{'English' if es else 'Español'}</a> <a class="btn" href="index.html">{'Todas las guías' if es else 'All guides'}</a> <a class="btn p" href="../../?lang={lang}#homologa">{'Abrir el buscador interactivo' if es else 'Open the interactive finder'}</a>
{body}
{plan_block(lang, pais, es_portal)}
<p class="n" style="margin-top:18px">{h(HOM['disclaimer_' + lang])}</p></main>
<footer><div class="w">© {datetime.now(timezone.utc).year} {h(G.CFG.get('company', 'Community16 LLC'))} · <a href="mailto:{h(G.CFG.get('contact_email', ''))}">{h(G.CFG.get('contact_email', ''))}</a></div></footer></body></html>"""


def dest_body(lang, d, smap):
    es = lang == "es"
    p = [f"<p>{h(d['summary'][lang])}</p><p><b>{'Autoridad' if es else 'Authority'}:</b> {h(d['authority'][lang])}</p>"]
    for a in d.get("alerts", []):
        p.append(f'<div class="al"><b>{"Aviso" if es else "Alert"}:</b> {h(a[lang])}<br><small>{"Fuente" if es else "Source"}: '
                 f'<a href="{h(smap[a["source"]]["url"])}" rel="noopener">{h(smap[a["source"]]["label_" + lang])}</a></small></div>')
    ar = d["apostille_rule"]
    p.append(f"<h2>{'Apostilla, legalización y traducción' if es else 'Apostille, legalisation and translation'}{badge(lang, ar['status'])}</h2><p>{h(ar[lang])}</p>")
    for t in d["tracks"]:
        steps = "".join(f"<li>{h(x)}</li>" for x in t["steps"][lang])
        docs = "".join(f"<li>{h(x)}</li>" for x in t["docs"][lang])
        form = ""
        if t.get("form"):
            form = (f"<h4>{'Cómo rellenar el formulario, campo a campo' if es else 'How to fill in the form, field by field'}{badge(lang, t['form_status'])}</h4>"
                    f"<ol>{''.join('<li>' + h(x) + '</li>' for x in t['form'][lang])}</ol>")
        p.append(f"""<div class="c" style="margin:16px 0" id="{h(t['id'])}"><h3>{h(t['title'][lang])}</h3>
<p><b>{'Para quién' if es else 'Who it is for'}:</b> {h(t['applies'][lang])}</p><p><b>{'Qué efecto tiene' if es else 'What it does'}:</b> {h(t['effect'][lang])}</p>
<h4>{'Pasos' if es else 'Steps'}</h4><ol>{steps}</ol><h4>{'Documentos' if es else 'Documents'}</h4><ul>{docs}</ul>
<p><b>{'Coste' if es else 'Cost'}:</b> {h(t['cost'][lang])}{badge(lang, t['cost_status'])}</p>
<p><b>{'Plazo' if es else 'Time'}:</b> {h(t['time'][lang])}{badge(lang, t['time_status'])}</p>
<p><a class="btn p" href="{h(t['apply_url'])}" rel="noopener">{'Solicitud oficial' if es else 'Official application'}</a></p>{form}
<h4>{'Fuentes oficiales' if es else 'Official sources'}</h4>{src_html(lang, t['sources'], smap)}</div>""")
    if d.get("regulated"):
        rows = "".join(f'<tr><td>{h(r["profession"][lang])}</td><td>{h(r["body"][lang])}</td><td><a href="{h(r["url"])}" rel="noopener">{"Oficial" if es else "Official"}</a>{badge(lang, r["status"])}</td></tr>' for r in d["regulated"])
        p.append(f"<h2>{'Profesiones reguladas' if es else 'Regulated professions'}</h2><table><tr><th>{'Profesión' if es else 'Profession'}</th><th>{'Organismo' if es else 'Body'}</th><th>URL</th></tr>{rows}</table>")
    ap = []
    for o in HOM["origins"]:
        if o["code"] == d["code"] or o["code"] == "OTHER":
            continue
        a = o["apostille"]
        ap.append(f'<tr><td>{o["flag"]} {h(o[lang])}</td><td>{h(a["note_" + lang])}</td></tr>')
    p.append(f"<h2>{'Desde tu país de origen' if es else 'From your country of origin'}</h2><table><tr><th>{'País' if es else 'Country'}</th><th>{'Apostilla (HCCH)' if es else 'Apostille (HCCH)'}</th></tr>{''.join(ap)}</table>"
             f"<p><a href='{h(HOM['apostille']['url'])}' rel='noopener'>HCCH</a></p>")
    p.append(f"<h2>{'Fuentes del destino' if es else 'Destination sources'}</h2>{src_html(lang, d['sources'], smap)}")
    return "".join(p)


def main():
    if not HOM or not CAR:
        print("Homologa: faltan datos")
        return
    smap = src_map()
    urls = []
    dests = [HOM["destinations"][c] for c in HOM["destinations_order"]]
    for lang in ("es", "en"):
        es, other = lang == "es", ("en" if lang == "es" else "es")
        # destinos
        for d in dests:
            rel = f"guias/{lang}/{dest_slug(lang, d)}.html"
            alt = f"guias/{other}/{dest_slug(other, d)}.html"
            nm = d[lang]
            title = (f"Homologa tu título universitario en {nm}: pasos, documentos y web oficial" if es
                     else f"Validate your degree in {nm}: steps, documents and official website")
            desc = (f"Cómo homologar o convalidar un título extranjero en {nm}: qué se reconoce, pasos, documentos, apostilla, coste solo si es oficial y enlace a la solicitud oficial."
                    if es else f"How to validate or recognise a foreign degree in {nm}: what is recognised, steps, documents, apostille, cost only when official and the official application link.")
            write(rel, shell(lang, rel, title, desc, alt, dest_body(lang, d, smap), "" if d["code"] == "EU" else slug(d[lang])))
            urls.append(SITE + rel)
        # carnet España
        rel = f"guias/{lang}/{LIC_ES[lang]}.html"
        alt = f"guias/{other}/{LIC_ES[other]}.html"
        title = "Canje del carnet de conducir extranjero en España (DGT): países con convenio" if es else "Exchange a foreign driving licence in Spain (DGT): countries with agreements"
        desc = ("Qué países tienen convenio con España para canjear el permiso de conducir, condiciones, plazos de residencia, cómo pedir cita y la web oficial de la DGT."
                if es else "Which countries have an agreement with Spain for driving licence exchange, conditions, residence limits, how to apply and the official DGT website.")
        write(rel, shell(lang, rel, title, desc, alt, carnet_es_body(lang), "espana" if es else "spain"))
        urls.append(SITE + rel)
        # carnet EE. UU.
        rel = f"guias/{lang}/{LIC_US[lang]}.html"
        alt = f"guias/{other}/{LIC_US[other]}.html"
        title = "Carnet de conducir extranjero en EE. UU.: validez y canje por estado" if es else "Foreign driver's licence in the U.S.: validity and exchange by state"
        desc = ("Qué se puede conducir con un carnet extranjero en cada estado de EE. UU., cuándo hay que sacar la licencia local, reciprocidad y el enlace oficial del DMV."
                if es else "What you can drive with a foreign licence in each U.S. state, when you must get a local licence, reciprocity and the official DMV link.")
        write(rel, shell(lang, rel, title, desc, alt, carnet_us_body(lang), "estados-unidos" if es else "united-states"))
        urls.append(SITE + rel)
        # portal
        rel = f"guias/{lang}/{HUB[lang]}.html"
        alt = f"guias/{other}/{HUB[other]}.html"
        title = "Homologa tu título y tu carnet de conducir en el extranjero" if es else "Validate your degree and driver's licence abroad"
        desc = ("Guía gratuita para homologar títulos y canjear el carnet de conducir al emigrar: EE. UU., España, Canadá, Reino Unido, México, Alemania y Australia, con fuentes oficiales y fecha de revisión."
                if es else "Free guide to validate degrees and exchange your driving licence when you move: US, Spain, Canada, UK, Mexico, Germany and Australia, with official sources and review dates.")
        cards = "".join(f'<div class="c"><h3>{d["flag"]} {h(d[lang])}</h3><p style="color:var(--mut)">{h(d["summary"][lang][:170])}…</p><a class="btn" href="{dest_slug(lang, d)}.html">{"Ver guía" if es else "See guide"}</a></div>' for d in dests)
        body = (f"<h2>{'Títulos universitarios' if es else 'Degrees'}</h2><div class='g'>{cards}</div>"
                f"<h2>{'Carnet de conducir' if es else 'Driving licence'}</h2><div class='g'>"
                f"<div class='c'><h3>🇪🇸 {'Canje en España (DGT)' if es else 'Exchange in Spain (DGT)'}</h3><a class='btn' href='{LIC_ES[lang]}.html'>{'Ver guía' if es else 'See guide'}</a></div>"
                f"<div class='c'><h3>🇺🇸 {'Carnet extranjero en EE. UU.' if es else 'Foreign licence in the U.S.'}</h3><a class='btn' href='{LIC_US[lang]}.html'>{'Ver guía' if es else 'See guide'}</a></div></div>"
                f"<h2>{HOM['apostille']['title'][lang]}</h2><ul>{''.join('<li>' + h(x) + '</li>' for x in HOM['apostille'][lang])}</ul>"
                f"<p><a href='{h(HOM['apostille']['url'])}' rel='noopener'>HCCH</a></p>")
        write(rel, shell(lang, rel, title, desc, alt, body, es_portal=True))
        urls.append(SITE + rel)
    with open(os.path.join(DATA, "homologa_urls.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "urls": urls}, f, ensure_ascii=False, indent=1)
    st = G.load("status.json", {}) or {}
    engines = [e for e in st.get("engines", []) if e["id"] != "homologa"]
    rep = G.load("homologa_report.json", {}) or {}
    engines.append({"id": "homologa", "es": "Homologa tu título y tu carnet", "en": "Validate your degree and licence", "ok": True,
                    "detail_es": f"{len(urls)} páginas · {len(HOM.get('routes', {}))} rutas · enlaces rotos: {rep.get('broken_count', '—')}",
                    "detail_en": f"{len(urls)} pages · {len(HOM.get('routes', {}))} routes · broken links: {rep.get('broken_count', '—')}"})
    st["engines"] = engines
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print("Homologa OK:", len(urls), "páginas")


def carnet_es_body(lang):
    es = lang == "es"
    sp = CAR["spain"]
    out = [f"<p><b>{'Autoridad' if es else 'Authority'}:</b> {h(sp['authority'][lang])}</p>",
           f"<p><a class='btn p' href='{h(sp['apply_url'])}' rel='noopener'>{'Solicitud oficial (sede DGT)' if es else 'Official application (DGT online office)'}</a> "
           f"<a class='btn' href='{h(sp['list_url'])}' rel='noopener'>{'Tabla oficial de países' if es else 'Official country table'}</a></p>"]
    out.append(f"<h2>{'Condiciones' if es else 'Conditions'}</h2><ul>" + "".join(f"<li>{h(x)}</li>" for x in sp["rules"][lang]) + "</ul>")
    out.append(f"<h2>{'Cómo se pide' if es else 'How to apply'}</h2><ol>" + "".join(f"<li>{h(x)}</li>" for x in sp["steps"][lang]) + "</ol>")
    out.append(f"<h2>{'Visitantes' if es else 'Visitors'}</h2><p>{h(sp['visitors'][lang])}</p>")
    f = sp["fees"]
    out.append(f"<h2>{'Tasas' if es else 'Fees'}</h2><p>{'Coche y moto' if es else 'Car and motorcycle'}: {str(f['car_moto_eur']).replace('.', ',') if es else f['car_moto_eur']} € · "
               f"{'Camión y autobús' if es else 'Truck and bus'}: {str(f['truck_bus_eur']).replace('.', ',') if es else f['truck_bus_eur']} €. {h(f['note_' + lang])}</p>")
    rows = ""
    for r in sp["countries"]:
        tb = r["truck_bus"]["tests_" + lang]
        rows += (f"<tr><td>{h(r[lang])}</td><td>{h(r['iso'])}</td><td>{h(r.get('in_force') or '')}</td><td>{h(r.get('modified') or '')}</td>"
                 f"<td>{h(r['car_moto']['tests_' + lang])}</td><td>{h(tb)}</td></tr>")
    out.append(f"<h2>{'Países con convenio de canje' if es else 'Countries with an exchange agreement'}</h2><div style='overflow:auto'><table><tr><th>{'País' if es else 'Country'}</th><th>ISO</th><th>{'En vigor' if es else 'In force'}</th><th>{'Modificado' if es else 'Modified'}</th><th>{'Coche/moto' if es else 'Car/moto'}</th><th>{'Camión/autobús' if es else 'Truck/bus'}</th></tr>{rows}</table></div>")
    nl = ", ".join(h(x[lang]) for x in sp["not_listed"])
    out.append(f"<p>{'No figuran en la tabla de la DGT' if es else 'Not on the DGT table'}: {nl} ({'verificar con la fuente oficial' if es else 'verify with the official source'}).</p>")
    out.append(f"<h2>{'Permiso Internacional de Conducción' if es else 'International Driving Permit'}</h2><ul>" + "".join(f"<li>{h(x)}</li>" for x in CAR["us"]["idp"][lang]) + "</ul>")
    out.append(f"<h2>{'Fuentes oficiales' if es else 'Official sources'}</h2>" + sources_list(lang, sp["sources"]))
    return "".join(out)


def sources_list(lang, items):
    es = lang == "es"
    out = []
    for s in items:
        when = (f" · {'revisado el' if es else 'checked on'} {h(s['last_verified'])}" if s.get("last_verified")
                else f" · {'verificar con la fuente oficial' if es else 'verify with the official source'}")
        out.append(f'<li><a href="{h(s["url"])}" rel="noopener">{h(s.get("label_" + lang, s["url"]))}</a>{when}</li>')
    return "<ul>" + "".join(out) + "</ul>"


def carnet_us_body(lang):
    es = lang == "es"
    us = CAR["us"]
    out = ["".join(f"<p>{h(x)}</p>" for x in us["intro"][lang])]
    rows = ""
    allsrc = []
    for s in us["states"]:
        links = f'<a href="{h(s["url"])}" rel="noopener">{h(s["agency"])}</a>'
        if s.get("foreign_url"):
            links += f' · <a href="{h(s["foreign_url"])}" rel="noopener">{"Extranjeros" if es else "Foreign licences"}</a>'
        rec = (", ".join(s["reciprocity"]) if s.get("reciprocity") else "")
        rows += f'<tr id="{h(s["abbr"].lower())}"><td>{h(s["name"])}</td><td>{h(s["rule_" + lang])}{badge(lang, s["status"])}{(" <small>" + h(rec) + "</small>") if rec else ""}</td><td>{links}</td></tr>'
        allsrc += [x for x in s["sources"] if x["status"] == "verified" and x["url"] != s["url"]]
    out.append(f"<div style='overflow:auto'><table><tr><th>{'Estado' if es else 'State'}</th><th>{'Regla' if es else 'Rule'}</th><th>{'Enlace oficial' if es else 'Official link'}</th></tr>{rows}</table></div>")
    out.append(f"<h2>{'Permiso Internacional de Conducción' if es else 'International Driving Permit'}</h2><ul>" + "".join(f"<li>{h(x)}</li>" for x in us["idp"][lang]) + "</ul>")
    out.append(f"<h2>{'Fuentes verificadas' if es else 'Verified sources'}</h2>" + sources_list(lang, allsrc))
    return "".join(out)


if __name__ == "__main__":
    main()
