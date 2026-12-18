# -*- coding: utf-8 -*-
"""
Motor 24 de VisaGlobo · enlazado interno automático (solo librería estándar, sin red).

Cada guía «De X a Y» recibe abajo un bloque «Sigue con tu plan» con las guías que la persona necesita
después en ese mismo destino (guía completa del país, qué hacer al llegar, derechos, parejas) y, si el
destino es EE. UU., el boletín de visas, el TPS por país y los cambios oficiales. Solo enlaza páginas que
existen. Ayuda a Google a entender la web y al visitante a seguir leyendo (más páginas por visita).
Desde el 10/12/2026 también lo llevan las guías de cada país (guía completa, al llegar, derechos, pareja),
que antes eran un callejón sin salida, y todos los bloques enlazan al índice de guías y a los planes.
Se recalcula cada día, así que las páginas nuevas entran solas.
"""
import glob
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOW = datetime.now(timezone.utc)

ES = [("emigrar-a-{d}", "🧭 Guía completa del país"), ("al-llegar-a-{d}", "🛬 Qué hacer al llegar"),
      ("derechos-policia-inmigracion-{d}", "🪪 Tus derechos ante policía o inmigración"),
      ("pareja-matrimonio-{d}", "💍 Si vas con tu pareja")]
EN = [("move-to-{d}", "🧭 Full country guide"), ("arriving-in-{d}", "🛬 What to do on arrival"),
      ("rights-police-immigration-{d}", "🪪 Your rights with police or immigration"),
      ("partner-spouse-visa-{d}", "💍 If you go with your partner")]
US_ES = [("visado-de-trabajo-en-estados-unidos", "💼 Visado de trabajo en EE. UU."), ("h-1b-sorteo-y-cupo", "🎟️ H-1B: sorteo y cupo"), ("esta-o-visado-b1-b2", "✈️ ESTA o visado B-1/B-2"), ("boletin-de-visas-estados-unidos", "🟢 Boletín de visas de este mes"), ("tps-estados-unidos-por-pais", "🛡️ TPS por país"),
         ("cambios-oficiales-de-inmigracion", "📜 Normas nuevas y tasas")]
US_EN = [("us-work-visas", "💼 US work visas"), ("h-1b-lottery-and-cap", "🎟️ H-1B lottery and cap"), ("esta-vs-b1-b2-visa", "✈️ ESTA vs B-1/B-2 visa"), ("us-visa-bulletin", "🟢 This month’s Visa Bulletin"), ("tps-united-states-by-country", "🛡️ TPS by country"),
         ("official-immigration-changes", "📜 New rules and fees")]


HUB_ES = r"^(?:emigrar-a|al-llegar-a|derechos-policia-inmigracion|pareja-matrimonio)-(.+)\.html$"
HUB_EN = r"^(?:move-to|arriving-in|rights-police-immigration|partner-spouse-visa)-(.+)\.html$"


def bloque(lang, dest, propia=""):
    folder = os.path.join(ROOT, "guias", lang)
    pares = [(slug.format(d=dest), t) for slug, t in (ES if lang == "es" else EN)]
    if dest in ("estados-unidos", "united-states"):
        pares += US_ES if lang == "es" else US_EN
    links = [(s, t) for s, t in pares if s != propia and os.path.exists(os.path.join(folder, s + ".html"))]
    if not links:
        return ""
    tit = "Sigue con tu plan" if lang == "es" else "Keep going with your plan"
    a = "".join(f'<a class="btn" href="{s}.html" style="margin:4px 6px 4px 0">{t}</a>' for s, t in links)
    # Siempre: índice de guías y los planes (alta gratis y Premium) en la portada, en el idioma de la página
    if os.path.exists(os.path.join(folder, "index.html")):
        a += f'<a class="btn" href="index.html" style="margin:4px 6px 4px 0">{"📚 Todas las guías" if lang == "es" else "📚 All guides"}</a>'
    # Alta gratis directa (turno 16/12 20:13): antes el bloque solo llevaba a los planes y la guía no tenía
    # botón de alta; ahora, como las noticias y las páginas de homologación, «Crear mi espacio gratis» va primero.
    txt = ("Recibe gratis los cambios que afectan a tu ruta: crea tu espacio con tu plan paso a paso, tu lista de documentos y tus avisos."
           if lang == "es" else "Get the changes that affect your route for free: create your space with your step-by-step plan, document checklist and alerts.")
    alta = (f'<p style="margin:0 0 8px">{txt}</p><a class="btn p" href="../../?lang={lang}#cuenta" style="margin:4px 6px 4px 0">'
            f'{"Crear mi espacio gratis" if lang == "es" else "Create my free space"}</a>')
    a += (f'<a class="btn" href="../../?lang={lang}#planes" style="margin:4px 6px 4px 0">'
          f'{"⭐ Avisos diarios: plan gratis y Premium" if lang == "es" else "⭐ Daily alerts: free and Premium plans"}</a>')
    return f'<div class="c" data-rel="1" style="margin:18px 0"><h2 style="margin-top:0">{tit}</h2>{alta}<p style="margin:12px 0 4px">{a}</p></div>\n'


CTA_MID = {"es": ("📋 <b>Convierte esta guía en tu plan.</b> Crea gratis tu espacio: pasos en orden, tu lista de documentos y avisos cuando cambie algo.", "Crear mi plan gratis"),
           "en": ("📋 <b>Turn this guide into your plan.</b> Create your free space: steps in order, your document checklist and alerts when something changes.", "Create my free plan")}


def cta_mitad(p, lang):
    """Llamada a la acción a mitad de las guías largas (propuesta de Puente, revisada por Claude 15/12)."""
    s = open(p, encoding="utf-8").read()
    s0 = re.sub(r'<div class="c" data-cta-mid="1".*?</div>\n?', "", s, count=1, flags=re.S)
    if 'name="robots" content="noindex' in s0 or "<main" not in s0:
        return False, False
    main = s0[s0.index("<main"):s0.index("</main>")] if "</main>" in s0 else ""
    palabras = len(re.sub(r"<[^>]+>", " ", main).split())
    if palabras < 900:
        new = s0
    else:
        h2 = [m.start() for m in re.finditer(r"<h2[ >]", s0)]
        if len(h2) < 2:
            new = s0
        else:
            mid = s0.index("<main") + len(s0[s0.index("<main"):s0.index("</main>")]) // 2
            pos = min(h2, key=lambda x: abs(x - mid))
            txt, boton = CTA_MID[lang]
            caja = (f'<div class="c" data-cta-mid="1" style="margin:18px 0;border-left:3px solid var(--acc)">{txt} '
                    f'<a class="btn p" href="../../?lang={lang}#cuenta">{boton}</a></div>\n')
            new = s0[:pos] + caja + s0[pos:]
    if new != s:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new)
    return "data-cta-mid" in new, new != s


def main():
    con_cta = 0
    for lang in ("es", "en"):
        for p in sorted(glob.glob(os.path.join(ROOT, "guias", lang, "*.html"))):
            puesto, _ = cta_mitad(p, lang)
            con_cta += puesto
    puestos, cambiados = 0, 0
    for lang, patron, hub in (("es", r"^de-.+-a-(.+)\.html$", HUB_ES), ("en", r"^from-.+-to-(.+)\.html$", HUB_EN)):
        for p in sorted(glob.glob(os.path.join(ROOT, "guias", lang, "*.html"))):
            base = os.path.basename(p)
            m = re.match(patron, base) or re.match(hub, base)
            if not m:
                continue
            s = open(p, encoding="utf-8").read()
            s0 = re.sub(r'<div class="c" data-rel="1".*?</div>\n?', "", s, count=1, flags=re.S)
            b = bloque(lang, m.group(1), base[:-5])
            if not b or "</main>" not in s0:
                continue
            new = s0.replace("</main>", b + "</main>", 1)
            puestos += 1
            if new != s:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(new)
                cambiados += 1
    st_path = os.path.join(ROOT, "data", "status.json")
    try:
        st = json.load(open(st_path, encoding="utf-8"))
    except Exception:
        st = {}
    eng = [e for e in st.get("engines", []) if e.get("id") != "enlazado"]
    eng.append({"id": "enlazado", "es": "Enlazado interno automático", "en": "Automatic internal linking", "ok": puestos > 0,
                "detail_es": f"{puestos} guías (rutas y páginas de país) con su bloque «Sigue con tu plan» ({cambiados} actualizadas hoy)",
                "detail_en": f"{puestos} guides (routes and country pages) with a «Keep going with your plan» block ({cambiados} updated today)"})
    st["engines"] = eng
    with open(st_path, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print(f"Enlazado: {puestos} guías con bloque, {cambiados} actualizadas · {con_cta} guías largas con llamada a mitad de página")


if __name__ == "__main__":
    main()
