# -*- coding: utf-8 -*-
"""Ola 150 · motores propios de VisaGlobo (visados y residencia). Solo informacion con fuente oficial: nada de asesoria legal ni promesas de aprobacion."""
import json
import re

from h150 import *  # noqa: F401,F403
from m_ola_cro import _lb, _cta, _conv_url  # noqa: F401

TIPOS = [("al-llegar-a-%s", "arriving-in-%s", "Que hacer al llegar", "What to do on arrival"),
         ("emigrar-a-%s", "emigrate-to-%s", "Como emigrar", "How to move"),
         ("pareja-matrimonio-%s", "partner-marriage-%s", "Visado de pareja y matrimonio", "Partner and marriage visas"),
         ("derechos-policia-inmigracion-%s", "rights-immigration-police-%s", "Tus derechos ante inmigracion", "Your rights with immigration"),
         ("homologar-titulo-en-%s", "recognise-degree-in-%s", "Homologar el titulo", "Recognise your degree")]

# patrones de dominios oficiales esperados por pais de destino (para detectar fuentes de otro pais)
OFICIAL_PAIS = {
    "ES": r"gob\.es|boe\.es|exteriores|inclusion|administracionespublicas|policia\.es|sepe",
    "US": r"uscis|state\.gov|dhs\.gov|usa\.gov|justice\.gov|ice\.gov|cbp\.gov|dol\.gov|federalregister|eoir|travel\.state",
    "GB": r"gov\.uk|ukri",
    "CA": r"canada\.ca|gc\.ca|cic\.gc",
    "AU": r"homeaffairs|\.gov\.au|immi\.",
    "DE": r"make-it-in-germany|auswaertiges|bamf|germany\.info|bund\.de|\.de/",
    "FR": r"gouv\.fr|diplomatie|france-visas|service-public",
    "IT": r"esteri\.it|interno\.gov|portaleimmigrazione|\.gov\.it|visto|\.it/",
    "PT": r"aima|vistos\.mne|portugal\.gov|sef\.pt|\.gov\.pt|\.pt/",
    "NL": r"ind\.nl|netherlandsworldwide|government\.nl|\.nl/",
    "IE": r"irishimmigration|ireland\.ie|gov\.ie|citizensinformation",
    "CH": r"sem\.admin|admin\.ch|eda\.admin|\.ch/",
    "MX": r"inm\.gob|gob\.mx|sre\.gob",
    "AR": r"migraciones\.gob|argentina\.gob|cancilleria|\.gob\.ar",
    "CL": r"serviciomigraciones|chileatiende|minrel|\.gob\.cl|\.cl/",
    "BR": r"\.gov\.br|itamaraty|policiafederal",
    "NZ": r"immigration\.govt|govt\.nz",
    "JP": r"moj\.go\.jp|mofa\.go\.jp|isa\.go\.jp|\.go\.jp",
    "AE": r"icp\.gov\.ae|u\.ae|government\.ae|\.gov\.ae|mofa\.gov\.ae",
}
GENERICAS_OK = r"europa\.eu|unhcr|iom\.int|icrc|un\.org|oecd|schengen"
COMPARTIR = r"wa\.me|t\.me|facebook\.com|x\.com|twitter\.com|pinterest\.|linkedin\.com|instagram\.com|youtube\.com|fonts\.g|google\.com|schema\.org|w3\.org|tiktok\.com"


def destinos(ctx):
    c = leer_json("data/countries.json", {}) or {}
    out = []
    for d in c.get("destinations", []):
        d = dict(d)
        d["slug_es"], d["slug_en"] = slug(d["es"]), slug(d["en"])
        out.append(d)
    return out


def _pais_de_ruta(ctx, ruta):
    """Codigo del pais de destino de una guia por el final del nombre del archivo."""
    base = ruta.rsplit("/", 1)[-1].replace(".html", "")
    mejor, cod = 0, None
    for d in destinos(ctx):
        for s in (d["slug_es"], d["slug_en"]):
            if (base == s or base.endswith("-" + s)) and len(s) > mejor:
                mejor, cod = len(s), d["code"]
    return cod


@motor("visa_huecos_tipo_guia", "negocio", "Cruza cada pais de destino con los 5 tipos de guia (llegada, emigrar, pareja, derechos, homologar) y lista cuales faltan, con el esqueleto de cada una sacado de las vias y fuentes oficiales ya registradas.", ventas=True)
def visa_huecos_tipo_guia(ctx):
    arch = ctx.sitio.conjunto()
    falta, hay = [], 0
    for i, d in enumerate(destinos(ctx)):
        for j, (pe, pn, te, tn) in enumerate(TIPOS):
            ruta = "guias/es/%s.html" % (pe % d["slug_es"])
            if ruta in arch:
                hay += 1
            else:
                falta.append((i * 10 + j, d, pe % d["slug_es"], te))
    falta.sort(key=lambda x: x[0])
    ctx.estado("visa_huecos_tipo_guia", {"existentes": hay, "faltan": len(falta), "siguientes": [{"pais": f[1]["es"], "tipo": f[3], "archivo": f[2] + ".html"} for f in falta[:30]]})
    filas = [(f[1]["es"], f[3], "guias/es/%s.html" % f[2], len(f[1].get("routes_es", [])), len(f[1].get("links", []))) for f in falta[:40]]
    cuerpo = "Hay %d guias de este tipo y faltan %d. Para cada hueco, el esqueleto sale de las vias (`routes_es`) y de los enlaces oficiales (`links`) que ya estan en `data/countries.json`; hay que verificar cada dato en la fuente antes de publicar.\n\n" % (hay, len(falta))
    cuerpo += tabla(["Pais", "Tipo de guia", "Archivo propuesto", "Vias ya registradas", "Fuentes oficiales registradas"], filas, 40)
    if falta:
        d = falta[0][1]
        cuerpo += "\n\n### Esqueleto del primer hueco: %s — %s\nVias: %s\nFuentes oficiales: %s" % (d["es"], falta[0][3], "; ".join(d.get("routes_es", [])), "; ".join(l["url"] for l in d.get("links", [])[:4]))
    prop(ctx, "visa_huecos_tipo_guia", "Guias que faltan por pais y tipo", cuerpo)
    return R("%d guias por tipo existen y faltan %d" % (hay, len(falta)), len(falta), 1 if falta else 0, top=("Crear la guia «%s: %s» (faltan %d)" % (falta[0][1]["es"], falta[0][3], len(falta))) if falta else None)


@motor("visa_normas_a_guias", "negocio", "Relaciona cada cambio oficial reciente (data/normas.json) con las guias del pais afectado y deja la cola de revision: que guias hay que volver a comprobar hoy.", ventas=True, fuente="data/normas.json")
def visa_normas_a_guias(ctx):
    nm = leer_json("data/normas.json", {}) or {}
    mapa = {"US": "estados-unidos|united-states|tps|boletin|visa-bulletin", "ES": "espana|spain"}
    lim = (ahora().date() - datetime.timedelta(days=14)).isoformat()
    cola = []
    for pais, rx in mapa.items():
        items = (nm.get(pais) or {}).get("items", [])
        nuevos = [i for i in items if str(i.get("date", ""))[:10] >= lim][:8]
        if not nuevos:
            continue
        afect = sorted(p.ruta for p in indexables(ctx) if p.ruta.startswith("guias/") and re.search(rx, p.ruta))[:40]
        for it in nuevos:
            cola.append({"pais": pais, "fecha": it.get("date"), "titulo": (it.get("title") or "")[:140], "url": it.get("url"), "guias_a_revisar": afect[:6], "total_guias": len(afect)})
    ctx.estado("visa_normas_a_guias", {"cambios_recientes": len(cola), "cola": cola[:30]})
    if cola:
        prop(ctx, "visa_normas_a_guias", "Cambios oficiales recientes y guias que hay que comprobar",
             "Para cada cambio: abrir la fuente, ver si toca requisitos, tasas o plazos y solo entonces renovar la fecha de comprobacion de las guias.\n\n" + tabla(["Pais", "Fecha", "Cambio oficial", "Guias a revisar (ejemplos)", "Guias totales del pais"], [(c["pais"], c["fecha"], c["titulo"], ", ".join(c["guias_a_revisar"][:3]), c["total_guias"]) for c in cola], 20))
    return R("%d cambios oficiales de los ultimos 14 dias con guias asociadas" % len(cola), len(cola), 1 if cola else 0, top=("Revisar guias de %s por el cambio «%s»" % (cola[0]["pais"], cola[0]["titulo"][:60])) if cola else None)


@motor("visa_pilar_cluster_enlaces", "negocio", "Comprueba el enlazado entre la guia principal de cada pais y sus guias hijas (llegada, emigrar, pareja, derechos, homologar y rutas «de X a Y»): lo que no se enlaza en los dos sentidos pierde fuerza.", ventas=True)
def visa_pilar_cluster_enlaces(ctx):
    por = ctx.sitio.por_ruta()
    g = ctx.sitio.grafo()
    falta_ida, falta_vuelta, total = [], [], 0
    for d in destinos(ctx):
        pil = por.get("guias/es/%s.html" % d["slug_es"])
        if not pil:
            continue
        hijas = [por[r] for r in por if r.startswith("guias/es/") and _pais_de_ruta(ctx, r) == d["code"] and r != pil.ruta and not r.endswith("index.html")]
        for h in hijas:
            total += 1
            if pil.ruta not in g.get(h.ruta, set()):
                falta_vuelta.append((d["es"], h.ruta))
        tipadas = [h for h in hijas if any(h.ruta.endswith((t[0] % d["slug_es"]) + ".html") for t in TIPOS)]
        for h in tipadas:
            if h.ruta not in g.get(pil.ruta, set()):
                falta_ida.append((d["es"], h.ruta))
    ctx.estado("visa_pilar_cluster_enlaces", {"guias_hijas": total, "la_hija_no_enlaza_a_la_principal": len(falta_vuelta), "la_principal_no_enlaza_a_la_tipada": len(falta_ida), "ejemplos_ida": falta_ida[:20], "ejemplos_vuelta": falta_vuelta[:20]})
    if falta_ida or falta_vuelta:
        prop(ctx, "visa_pilar_cluster_enlaces", "Enlazado entre guia principal y guias hijas",
             "La guia principal de cada pais debe enlazar a sus guias tipadas y cada guia hija debe volver a la principal.\n\n## La principal no enlaza a la guia tipada (%d)\n\n%s\n\n## La hija no vuelve a la principal (%d)\n\n%s" % (
                 len(falta_ida), tabla(["Pais", "Guia hija"], falta_ida, 30), len(falta_vuelta), tabla(["Pais", "Guia hija"], falta_vuelta, 30)))
    return R("%d guias hijas; %d sin enlace de vuelta y %d sin enlace de ida" % (total, len(falta_vuelta), len(falta_ida)), len(falta_ida) + len(falta_vuelta), 1 if (falta_ida or falta_vuelta) else 0)


@motor("visa_fuente_pais_coherente", "negocio", "Comprueba que cada guia de un pais cita al menos una fuente oficial de ESE pais (o de la UE/ONU) y senala las que solo citan fuentes de otro pais: un error de fuente es un error de contenido.", fuente="sitio")
def visa_fuente_pais_coherente(ctx):
    oficial = re.compile(ctx.cfg.get("dominios_fuente") or r"$^", re.I)
    ok, mal, sin = 0, [], []
    for p in indexables(ctx):
        if not p.ruta.startswith("guias/"):
            continue
        cod = _pais_de_ruta(ctx, p.ruta)
        if not cod or cod not in OFICIAL_PAIS:
            continue
        of = [h for h in p.enlaces if h.startswith("http") and oficial.search(h) and not re.search(COMPARTIR, h)]
        if not of:
            sin.append(p.ruta)
            continue
        if any(re.search(OFICIAL_PAIS[cod], h, re.I) or re.search(GENERICAS_OK, h, re.I) for h in of):
            ok += 1
        else:
            mal.append((p.ruta, cod, urllib.parse.urlparse(of[0]).netloc))
    ctx.estado("visa_fuente_pais_coherente", {"coherentes": ok, "fuente_de_otro_pais": len(mal), "sin_fuente_oficial": len(sin), "ejemplos": mal[:25], "sin_ejemplos": sin[:20]})
    if mal or sin:
        prop(ctx, "visa_fuente_pais_coherente", "Guias cuya fuente oficial no coincide con su pais",
             "Cada guia debe citar la web oficial del pais de destino. Si el dominio es correcto y no esta en la lista de patrones, anadir el patron en `OFICIAL_PAIS` (m_visa150.py).\n\n## Fuente de otro pais (%d)\n\n%s\n\n## Sin ninguna fuente oficial (%d)\n\n%s" % (len(mal), tabla(["Guia", "Pais", "Dominio citado"], mal, 25), len(sin), ", ".join(sin[:20]) or "ninguna"))
    return R("%d guias coherentes, %d con fuente de otro pais, %d sin fuente oficial" % (ok, len(mal), len(sin)), len(mal) + len(sin), 1 if (mal or sin) else 0, top=("Corregir la fuente oficial de %d guias" % (len(mal) + len(sin))) if (mal or sin) else None)


@motor("visa_tasas_sin_fecha", "negocio", "Detecta guias que mencionan tasas o importes en dinero sin una fecha de comprobacion visible o sin enlace oficial: las cifras de dinero caducan y son lo que mas se denuncia.", fuente="sitio")
def visa_tasas_sin_fecha(ctx):
    dinero = re.compile(r"\b\d[\d.,]*\s?(?:€|eur\b|euros?|usd|\$|d[oó]lares|dollars|£|gbp|cad|aud|chf)", re.I)
    contexto = re.compile(r"tasa|fee|cost|coste|precio|price|arancel|importe|cuesta", re.I)
    oficial = re.compile(ctx.cfg.get("dominios_fuente") or r"$^", re.I)
    mal, con = [], 0
    for p in grandes(ctx, 120):
        t = p.texto
        hallados = [m for m in dinero.finditer(t) if contexto.search(t[max(0, m.start() - 60):m.end() + 40])]
        if not hallados:
            continue
        con += 1
        tiene_fecha = bool(re.search(r"(?i)comprobad|verificad|verified|checked|actualizad|updated|\b20\d\d\b", t)) or bool(p.fechas)
        tiene_fuente = any(h.startswith("http") and oficial.search(h) for h in p.enlaces)
        if not (tiene_fecha and tiene_fuente):
            mal.append((p.ruta, hallados[0].group(0), "sin fecha" if not tiene_fecha else "", "sin fuente oficial" if not tiene_fuente else ""))
    ctx.estado("visa_tasas_sin_fecha", {"paginas_con_importes": con, "sin_fecha_o_fuente": len(mal), "lista": mal[:40]})
    if mal:
        prop(ctx, "visa_tasas_sin_fecha", "Importes en dinero sin fecha o sin fuente", "Cada importe debe llevar al lado la fecha de comprobacion y el enlace a la tarifa oficial.\n\n" + tabla(["Pagina", "Importe", "Falta", "Falta"], mal, 40))
    return R("%d paginas con importes; %d sin fecha o sin fuente oficial" % (con, len(mal)), len(mal), 1 if mal else 0, top=("Poner fecha y fuente a los importes de %d guias" % len(mal)) if mal else None)


@motor("datos_fuentes_inventario", "datos", "Inventario de cada dominio al que enlaza la web (oficial o no) con cuantas paginas lo citan; separa lo oficial de lo demas para ver de que fuentes depende el contenido.", fuente="sitio", freq="semanal")
def datos_fuentes_inventario(ctx):
    oficial = re.compile(ctx.cfg.get("dominios_fuente") or r"$^", re.I)
    cuenta, pags = Counter(), defaultdict(set)
    for p in ctx.sitio.paginas():
        for h in p.enlaces:
            if h.startswith("http") and not re.search(COMPARTIR, h):
                d = urllib.parse.urlparse(h).netloc.replace("www.", "")
                if d and d != ctx.sitio.web.replace("https://", "").replace("www.", ""):
                    cuenta[d] += 1
                    pags[d].add(p.ruta)
    of = [(d, n, len(pags[d])) for d, n in cuenta.most_common() if oficial.search(d)]
    otros = [(d, n, len(pags[d])) for d, n in cuenta.most_common() if not oficial.search(d)]
    ctx.estado("datos_fuentes_inventario", {"dominios_oficiales": len(of), "otros_dominios": len(otros), "oficiales_top": of[:30], "otros_top": otros[:30]})
    prop(ctx, "datos_fuentes_inventario", "De que fuentes depende el contenido", "## Oficiales (%d dominios)\n\n%s\n\n## No oficiales (%d dominios): revisar que ninguno sustituya a una fuente oficial\n\n%s" % (len(of), tabla(["Dominio", "Enlaces", "Paginas"], of, 25), len(otros), tabla(["Dominio", "Enlaces", "Paginas"], otros, 25)))
    return R("%d dominios oficiales y %d no oficiales enlazados" % (len(of), len(otros)), len(otros), 1)


LENG = {"BR": "pt", "PT": "pt", "FR": "fr", "SN": "fr", "MA": "fr", "DZ": "fr", "DE": "de", "IT": "it", "CN": "zh", "IN": "hi", "PH": "tl", "RU": "ru", "UA": "uk", "RO": "ro", "PK": "ur", "NL": "nl", "NG": "en"}
NOMBRE_LENG = {"pt": "portugues", "fr": "frances", "de": "aleman", "it": "italiano", "zh": "chino", "hi": "hindi", "tl": "tagalo", "ru": "ruso", "uk": "ucraniano", "ro": "rumano", "ur": "urdu", "nl": "neerlandes"}


@motor("idiomas_nuevos", "contenido", "Propone el siguiente idioma a anadir ordenando los idiomas candidatos por cuantos paises de origen y destino lo hablan en las rutas que la web ya cubre; con plan de 20 paginas para empezar.", ventas=True, freq="semanal")
def idiomas_nuevos(ctx):
    c = leer_json("data/countries.json", {}) or {}
    pts = Counter()
    det = defaultdict(list)
    for o in c.get("origins", []):
        l = LENG.get(o["code"])
        if l and l != "en":
            pts[l] += 2
            det[l].append(o["es"] + " (origen)")
    for d in c.get("destinations", []):
        l = LENG.get(d["code"])
        if l and l != "en":
            pts[l] += 1
            det[l].append(d["es"] + " (destino)")
    top = pts.most_common(4)
    n_es = len([p for p in indexables(ctx) if p.lang == "es"])
    ctx.estado("idiomas_nuevos", {"candidatos": [{"idioma": l, "puntos": n, "paises": det[l]} for l, n in top], "paginas_en_idioma_base": n_es})
    if top:
        l = top[0][0]
        prop(ctx, "idiomas_nuevos", "Siguiente idioma propuesto: %s" % NOMBRE_LENG.get(l, l),
             "Puntos = 2 por pais de origen y 1 por pais de destino que habla ese idioma (rutas ya cubiertas por la web).\n\n" + tabla(["Idioma", "Puntos", "Paises"], [(NOMBRE_LENG.get(a, a), b, ", ".join(det[a][:6])) for a, b in top]) +
             "\n\nPlan para empezar con **%s**: portada, 8 guias de pais de destino mas buscadas, 6 guias «al llegar» y la pagina de derechos; traducir con revision humana y mantener las mismas fuentes oficiales (nunca traducir a ciegas un requisito). El resto de las %d paginas del idioma base se traduce por demanda." % (NOMBRE_LENG.get(l, l), n_es))
    return R("idioma siguiente propuesto: %s (%d puntos)" % (NOMBRE_LENG.get(top[0][0], top[0][0]), top[0][1]) if top else "sin candidatos", len(top), 1 if top else 0)


@motor("visa_checklists_documentos", "contenido", "Convierte los pasos de las guias clave en listas de comprobacion imprimibles (HTML con casillas, logo y fuente oficial): un recurso gratuito que se descarga y se comparte; 4 al dia.", ventas=True)
def visa_checklists_documentos(ctx):
    logo = ctx.cfg.get("logo_url", "")
    cand = [p for p in indexables(ctx) if p.ruta.startswith("guias/") and re.search(r"al-llegar|arriving|emigrar|emigrate|pareja|partner|homologar|recognise", p.ruta)]
    hechas = []
    oficial = re.compile(ctx.cfg.get("dominios_fuente") or r"$^", re.I)
    for p in rot(ctx, cand, 4):
        h = crudo(ctx, p)
        pasos = pasos_de(h, 4, 10)
        if len(pasos) < 4:
            continue
        items = [(a + (": " + b if b else "")) for a, b in pasos]
        fuente = next((u for u in p.enlaces if u.startswith("http") and oficial.search(u) and not re.search(COMPARTIR, u)), "")
        es = p.lang == "es"
        lis = "".join('<li><label><input type="checkbox"> %s</label></li>' % esc(i) for i in items)
        doc = ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | %s</title>'
               '<style>body{font:16px/1.6 system-ui,sans-serif;margin:0}main{width:100%%;padding:24px clamp(16px,4vw,64px)}li{list-style:none;padding:6px 0}@media print{a{color:#000}}</style></head>'
               '<body><main><img src="%s" alt="%s" width="48" height="48"><h1>%s</h1><ul>%s</ul><p>%s <a href="%s">%s</a> · %s</p><p><small>%s</small></p></main></body></html>\n') % (
            p.lang, esc("Lista: " + p.h1[0] if es else "Checklist: " + p.h1[0]), esc(ctx.marca), esc(logo), esc(ctx.marca), esc(p.h1[0]), lis,
            "Fuente oficial:" if es else "Official source:", esc(fuente), esc(urllib.parse.urlparse(fuente).netloc if fuente else "[añadir]"), esc(ctx.sitio.web),
            esc(aviso_borrador(ctx, p.lang)))
        escribir_texto("propuestas/checklists/%s-%s.html" % (p.lang, slug(p.ruta.rsplit("/", 1)[-1].replace(".html", ""))), doc)
        hechas.append((p.ruta, len(items), bool(fuente)))
    ctx.estado("visa_checklists_documentos", {"hoy": [list(h) for h in hechas], "candidatas": len(cand)})
    if hechas:
        prop(ctx, "visa_checklists_documentos", "Listas de comprobacion descargables", "Archivos en `propuestas/checklists/`. Pensadas como recurso gratuito a cambio de correo (con consentimiento) o como pieza para Pinterest. Verificar cada paso con la fuente oficial antes de publicarlas.\n\n" + tabla(["Guia de origen", "Pasos", "Con fuente oficial"], hechas))
    return R("%d listas de comprobacion preparadas (de %d guias candidatas)" % (len(hechas), len(cand)), len(cand), len(hechas), top="Publicar las listas descargables (propuestas/checklists/)" if hechas else None)


@motor("visa_comparador_destinos", "contenido", "Prepara borradores de comparativas «Pais A frente a Pais B» (vias legales, Schengen, fuentes oficiales) con los datos ya registrados en countries.json; 3 al dia, nunca se publican solas.", ventas=True)
def visa_comparador_destinos(ctx):
    ds = destinos(ctx)
    pares = [(a, b) for i, a in enumerate(ds[:10]) for b in ds[i + 1:10]]
    hechas = []
    for a, b in rot(ctx, pares, 3):
        for lang in ("es", "en"):
            es = lang == "es"
            ra, rb = a.get("routes_" + lang, []), b.get("routes_" + lang, [])
            fila = lambda k, x, y: "<tr><th>%s</th><td>%s</td><td>%s</td></tr>" % (esc(k), x, y)
            tb = fila("Schengen" if True else "", "si" if a.get("schengen") else "no", "si" if b.get("schengen") else "no") if es else fila("Schengen", "yes" if a.get("schengen") else "no", "yes" if b.get("schengen") else "no")
            tb += fila("Vias registradas" if es else "Registered routes", "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in ra), "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in rb))
            tb += fila("Fuentes oficiales" if es else "Official sources", "<ul>%s</ul>" % "".join('<li><a href="%s">%s</a></li>' % (esc(l["url"]), esc(l.get(lang, l["url"]))) for l in a.get("links", [])[:3]),
                       "<ul>%s</ul>" % "".join('<li><a href="%s">%s</a></li>' % (esc(l["url"]), esc(l.get(lang, l["url"]))) for l in b.get("links", [])[:3]))
            titulo = ("%s o %s: vias legales para vivir allí" % (a["es"], b["es"])) if es else ("%s or %s: legal routes to live there" % (a["en"], b["en"]))
            h = ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | %s</title><meta name="robots" content="noindex"></head>'
                 '<body><main style="width:100%%;padding:24px clamp(16px,3vw,48px)"><p><strong>%s</strong></p><h1>%s</h1><table border="1" cellpadding="8" style="width:100%%;border-collapse:collapse"><tr><th></th><th>%s</th><th>%s</th></tr>%s</table><p>%s</p></main></body></html>\n') % (
                lang, esc(titulo), esc(ctx.marca), "BORRADOR: verificar con la fuente oficial" if es else "DRAFT: verify with the official source", esc(titulo), esc(a[lang]), esc(b[lang]), tb, esc(aviso_borrador(ctx, lang)))
            escribir_texto("propuestas/landings/vs-%s-%s-%s.html" % (lang, a["code"].lower(), b["code"].lower()), h)
        hechas.append((a["es"], b["es"]))
    ctx.estado("visa_comparador_destinos", {"hoy": [list(x) for x in hechas], "pares_posibles": len(pares)})
    prop(ctx, "visa_comparador_destinos", "Comparativas entre destinos (borradores)", "Archivos `vs-*.html` en `propuestas/landings/`. Solo contienen datos ya registrados; anadir los plazos y requisitos concretos verificados antes de publicar.\n\n" + tabla(["Pais A", "Pais B"], hechas))
    return R("%d comparativas ES/EN preparadas (de %d pares posibles)" % (len(hechas), len(pares)), len(pares), len(hechas), top="Revisar las comparativas de destinos en propuestas/landings/" if hechas else None)


@motor("captacion_universidades", "captacion", "Prepara el paquete de contacto para oficinas de estudiantes internacionales y servicios de acogida (que pagina ofrecer, busqueda para localizarlas por pais y mensaje honesto); nunca se envia solo.", ventas=True, freq="semanal")
def captacion_universidades(ctx):
    est = [p for p in indexables(ctx) if re.search(r"estudi|student|study", p.titulo + " " + p.ruta, re.I)][:5]
    L = []
    for d in destinos(ctx)[:8]:
        L.append("- **%s**: `\"oficina de estudiantes internacionales\" universidad %s` · `international student services %s immigration resources`" % (d["es"], d["es"], d["en"]))
    ofrece = "\n".join("- %s (%s)" % (p.h1[0], p.url) for p in est) or "- (anadir una guia de visado de estudiante, hoy no hay una pagina dedicada)"
    msg = ("Hola, escribimos desde VisaGlobo (%s). Preparamos guias gratuitas de visados y residencia con enlaces oficiales para estudiantes internacionales. Si os resulta util para vuestros estudiantes, podeis enlazarla desde vuestra pagina de recursos. Somos informativos, no ofrecemos asesoria legal. Gracias." % ctx.sitio.web)
    ctx.estado("captacion_universidades", {"paginas_para_ofrecer": [p.ruta for p in est], "paises": len(L)})
    prop(ctx, "captacion_universidades", "Contacto con oficinas de estudiantes internacionales", "Paginas que se pueden ofrecer:\n%s\n\nBusquedas por pais:\n%s\n\nMensaje base:\n\n> %s\n\nUn solo recordatorio a los 7 dias; nada de insistir ni de enviar en masa." % (ofrece, "\n".join(L), msg))
    return R("%d busquedas por pais y %d paginas para ofrecer" % (len(L), len(est)), len(L), 1)


WIDGET = r"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Calculadora de dias Schengen (regla 90/180) | VisaGlobo</title><meta name="robots" content="noindex">
<style>:root{--bg:#0b1118;--card:#131f2c;--txt:#e7eef6;--mut:#a9bccf;--acc:#2ee6a6;--line:#1f3042}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.6 system-ui,sans-serif}
main{width:100%;padding:24px clamp(16px,4vw,64px)}h1{margin:.2em 0}.c{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:14px 0}
label{display:block;margin:6px 0;color:var(--mut)}input{padding:8px;border-radius:8px;border:1px solid var(--line);background:#0b1118;color:var(--txt)}button{padding:10px 16px;border:0;border-radius:10px;background:var(--acc);color:#04121a;font-weight:700;cursor:pointer}
.r{font-size:1.3rem;font-weight:700}a{color:#7cc7ff}</style></head><body><main>
<img src="{LOGO}" alt="VisaGlobo" width="40" height="40"><h1 id="t">Calculadora de dias Schengen (regla 90/180)</h1>
<p id="d">Introduce tus estancias en el espacio Schengen y la fecha que quieres comprobar. Es una ayuda orientativa: la cuenta oficial la hace la autoridad fronteriza.</p>
<div class="c" id="stays"></div><button type="button" id="add">+ estancia</button>
<div class="c"><label>Fecha a comprobar <input type="date" id="ref"></label><button type="button" id="go">Calcular</button><p class="r" id="out" aria-live="polite"></p></div>
<p><small id="av">Informacion general, no es asesoria legal. Comprueba siempre con la fuente oficial: <a href="https://travel-europe.europa.eu/">travel-europe.europa.eu</a>.</small></p>
<script>
var L=(new URLSearchParams(location.search).get('lang')||'es')==='en'?'en':'es';
var T={es:{t:'Calculadora de dias Schengen (regla 90/180)',add:'+ estancia',go:'Calcular',in:'Entrada',out:'Salida',ref:'Fecha a comprobar',used:'Dias usados en los 180 anteriores: ',left:'Dias que te quedan: ',over:'Has superado el limite de 90 dias.',bad:'Revisa las fechas.'},
en:{t:'Schengen days calculator (90/180 rule)',add:'+ stay',go:'Calculate',in:'Entry',out:'Exit',ref:'Date to check',used:'Days used in the previous 180: ',left:'Days left: ',over:'You have exceeded the 90-day limit.',bad:'Check the dates.'}}[L];
document.documentElement.lang=L;document.getElementById('t').textContent=T.t;document.getElementById('add').textContent=T.add;document.getElementById('go').textContent=T.go;
var box=document.getElementById('stays');function add(){var d=document.createElement('div');d.innerHTML='<label>'+T.in+' <input type="date" class="e"></label> <label>'+T.out+' <input type="date" class="s"></label>';box.appendChild(d);}
add();document.getElementById('add').onclick=add;document.getElementById('ref').valueAsDate=new Date();
function dia(s){return Date.UTC(+s.slice(0,4),+s.slice(5,7)-1,+s.slice(8,10))/864e5;}
function usados(stays,ref){var a=ref-179,n=0;stays.forEach(function(x){var i=Math.max(x[0],a),f=Math.min(x[1],ref);if(f>=i)n+=f-i+1;});return n;}
document.getElementById('go').onclick=function(){var st=[],ok=true;box.querySelectorAll('div').forEach(function(d){var e=d.querySelector('.e').value,s=d.querySelector('.s').value;if(e&&s){var a=dia(e),b=dia(s);if(b<a)ok=false;st.push([a,b]);}});
var r=document.getElementById('ref').value;var o=document.getElementById('out');if(!ok||!r){o.textContent=T.bad;return;}var u=usados(st,dia(r));o.textContent=u>90?T.over+' ('+u+')':T.used+u+' · '+T.left+(90-u);};
</script></main></body></html>
"""


@motor("visa_calculadora_schengen", "negocio", "Genera la calculadora gratuita de dias Schengen (regla 90/180) como pagina autonoma ES/EN con el logo de la marca: una herramienta que la gente enlaza y comparte (captacion de enlaces); lista como propuesta.", ventas=True, freq="semanal")
def visa_calculadora_schengen(ctx):
    html_ = WIDGET.replace("{LOGO}", esc(ctx.cfg.get("logo_url", "")))
    clave = hash_obj(html_)
    if ha_cambiado(ctx, "visa_calculadora_schengen", clave):
        escribir_texto("propuestas/widgets/calculadora-schengen.html", html_)
    ctx.estado("visa_calculadora_schengen", {"clave": clave, "archivo": "propuestas/widgets/calculadora-schengen.html"})
    prop(ctx, "visa_calculadora_schengen", "Calculadora Schengen 90/180", "Archivo listo: `propuestas/widgets/calculadora-schengen.html` (ES/EN con `?lang=en`, ancho completo, sin cookies ni envio de datos). Para publicarla: copiarla como `herramientas/calculadora-schengen.html`, quitar el `noindex`, enlazarla desde la portada y desde las guias Schengen y anadir su enlace en las notas de prensa. Probarla con casos reales antes de publicar.")
    return R("calculadora Schengen ES/EN preparada (propuesta)", 1, 1, {"clave": clave}, top="Publicar la calculadora Schengen como herramienta enlazable")


@motor("soc_carrusel_pasos", "social", "Convierte los pasos de las guias en carruseles de 7 laminas (portada, 5 pasos, fuente oficial y llamada a la accion) con el texto de cada lamina y la nota visual con logo; 3 al dia.", ventas=True)
def soc_carrusel_pasos(ctx):
    cand = [p for p in indexables(ctx) if p.ruta.startswith("guias/") and re.search(r"al-llegar|arriving|emigrar|emigrate|pareja|partner|derechos|rights", p.ruta)]
    oficial = re.compile(ctx.cfg.get("dominios_fuente") or r"$^", re.I)
    L = []
    for p in rot(ctx, cand, 3):
        h = crudo(ctx, p)
        pasos = [a for a, _ in pasos_de(h, 3, 5)]
        if len(pasos) < 3:
            continue
        fuente = next((urllib.parse.urlparse(u).netloc for u in p.enlaces if u.startswith("http") and oficial.search(u) and not re.search(COMPARTIR, u)), "")
        es = p.lang == "es"
        sl = [("1. Portada: %s" if es else "1. Cover: %s") % p.h1[0]] + [("%d. Paso %d: %s" if es else "%d. Step %d: %s") % (i + 2, i + 1, s) for i, s in enumerate(pasos)]
        sl.append(("%d. Fuente oficial: %s (comprobado el %s)" if es else "%d. Official source: %s (checked on %s)") % (len(sl) + 1, fuente or "[add]", hoy()))
        sl.append("%d. %s: %s" % (len(sl) + 1, _cta(ctx, p.lang), utm(p.url, "instagram", "carrusel")))
        L.append("### %s (%s)\n%s\nVisual: fotos de aspecto real y el logo de la marca en todas las laminas; nada de renders planos ni recortes con borde feo.\nPie: %s" % (p.ruta, p.lang, "\n".join("- " + x for x in sl), aviso_borrador(ctx, p.lang)))
    ctx.estado("soc_carrusel_pasos", {"carruseles": len(L), "candidatas": len(cand)})
    if L:
        prop(ctx, "soc_carrusel_pasos", "Carruseles con los pasos de las guias", "Entran en el calendario solo tras el filtro de calidad y el aviso de Telegram con «No publicar».\n\n" + "\n\n".join(L))
    return R("%d carruseles preparados de %d guias candidatas" % (len(L), len(cand)), len(L), len(L))


@motor("soc_pinterest_tableros", "social", "Disena la estructura de tableros de Pinterest por pais de destino (nombre y descripcion con palabras clave en ES y EN) y la formula de titulo de cada pin por tipo de guia.", ventas=True, freq="semanal")
def soc_pinterest_tableros(ctx):
    tab = []
    for d in destinos(ctx):
        tab.append((d["es"], "Guias para vivir en %s: visados, residencia y que hacer al llegar, con enlaces oficiales" % d["es"], "Guides to live in %s: visas, residence and what to do on arrival, with official links" % d["en"]))
    ctx.estado("soc_pinterest_tableros", {"tableros": len(tab)})
    prop(ctx, "soc_pinterest_tableros", "Tableros de Pinterest por pais",
         "Formula de titulo del pin: «[Tipo de guia] en [Pais]: [lo esencial] (2027)» hasta 100 caracteres; descripcion con 2 frases, la palabra clave al principio y el enlace con UTM. Imagen vertical 1000x1500 con foto de aspecto real y el logo.\n\n" +
         tabla(["Tablero", "Descripcion ES", "Descripcion EN"], tab, 25) + "\n\nTipos de guia que alimentan cada tablero: " + ", ".join(t[2] for t in TIPOS) + ".")
    return R("%d tableros por pais con descripcion bilingue" % len(tab), len(tab), 1)


@motor("soc_noticias_a_posts", "social", "Convierte los cambios oficiales nuevos (normas.json) en borradores de publicacion neutros ES/EN con la fuente, la fecha y el enlace a la guia afectada; pasan por el veto de Telegram.", ventas=True)
def soc_noticias_a_posts(ctx):
    nm = leer_json("data/normas.json", {}) or {}
    lim = (ahora().date() - datetime.timedelta(days=3)).isoformat()
    posts = []
    guia = {"US": "https://visaglobo.com/guias/es/estados-unidos.html", "ES": "https://visaglobo.com/guias/es/espana.html"}
    for pais in ("US", "ES"):
        for it in (nm.get(pais) or {}).get("items", [])[:6]:
            if str(it.get("date", ""))[:10] >= lim:
                t = (it.get("title") or "")[:150]
                posts.append((pais, it.get("date"), "Cambio oficial (%s, %s): «%s». Fuente: %s. Guia de referencia: %s" % (pais, it.get("date"), t, it.get("url"), utm(guia[pais], "instagram", "normas")),
                              "Official update (%s, %s): “%s”. Source: %s. Guide: %s" % (pais, it.get("date"), t, it.get("url"), utm(guia[pais].replace("/es/", "/en/").replace("estados-unidos", "united-states").replace("espana", "spain"), "instagram", "normas"))))
    ctx.estado("soc_noticias_a_posts", {"posts": len(posts)})
    if posts:
        prop(ctx, "soc_noticias_a_posts", "Borradores de publicaciones sobre cambios oficiales", "Tono neutro: se cuenta el cambio y se remite a la fuente; no se interpreta ni se aconseja. Imagen con logo.\n\n" + tabla(["Pais", "Fecha", "ES", "EN"], posts, 8))
    return R("%d borradores sobre cambios oficiales de los ultimos 3 dias" % len(posts), len(posts), len(posts))


@motor("mail_secuencia_pais", "email", "Redacta por pais de destino una secuencia de 5 correos (bienvenida, vias, primeros 30 dias, derechos, invitacion al plan de pago) con vias y fuentes reales de countries.json; 3 paises al dia, solo borrador.", ventas=True)
def mail_secuencia_pais(ctx):
    hechas = []
    arch = ctx.sitio.conjunto()
    for d in rot(ctx, destinos(ctx), 3):
        for lang in ("es", "en"):
            es = lang == "es"
            rutas = d.get("routes_" + lang, [])[:5]
            f = d.get("links", [{}])[0]
            llegada = "guias/%s/%s.html" % (lang, (TIPOS[0][0] if es else TIPOS[0][1]) % (d["slug_es"] if es else d["slug_en"]))
            der = "guias/%s/%s.html" % (lang, (TIPOS[3][0] if es else TIPOS[3][1]) % (d["slug_es"] if es else d["slug_en"]))
            E = []
            E.append(("Dia 0", ("Bienvenida: tu guia de %s" % d["es"]) if es else ("Welcome: your guide to %s" % d["en"]), ("Aqui tienes la guia principal y la fuente oficial: %s." % f.get("url", "")) if es else ("Here is the main guide and the official source: %s." % f.get("url", ""))))
            E.append(("Dia 2", "Las vias legales" if es else "The legal routes", "; ".join(rutas)))
            E.append(("Dia 5", "Tus primeros 30 dias" if es else "Your first 30 days", (ctx.sitio.web + "/" + llegada) if llegada in arch else "[guia «al llegar» aun por crear]"))
            E.append(("Dia 9", "Tus derechos" if es else "Your rights", (ctx.sitio.web + "/" + der) if der in arch else "[guia de derechos aun por crear]"))
            E.append(("Dia 14", "Si quieres ir mas lejos" if es else "If you want to go further", "Invitacion al plan Premium: que incluye, [precio vigente], como cancelar. Sin presion." if es else "Invitation to Premium: what is included, [current price], how to cancel. No pressure."))
            cuerpo = "# %s (%s)\n\n" % (d[lang], lang) + "\n".join("- **%s** · Asunto: «%s» · %s" % e for e in E) + "\n\n" + aviso_borrador(ctx, lang)
            escribir_texto("propuestas/mail_secuencias/%s-%s.md" % (lang, d["code"].lower()), cuerpo + "\n")
        hechas.append(d["es"])
    ctx.estado("mail_secuencia_pais", {"hoy": hechas, "paises": len(destinos(ctx))})
    prop(ctx, "mail_secuencia_pais", "Secuencias de correo por pais", "Hoy: %s. Los archivos estan en `propuestas/mail_secuencias/` (variables de Brevo, sin envio automatico). Se completan los %d paises en una semana." % (", ".join(hechas), len(destinos(ctx))))
    return R("%d paises con secuencia de 5 correos ES/EN" % len(hechas), len(hechas), len(hechas) * 2)
