# -*- coding: utf-8 -*-
"""
Motor 24 de VisaGlobo · enlazado interno automático (solo librería estándar, sin red).

Cada guía «De X a Y» recibe abajo un bloque «Sigue con tu plan» con las guías que la persona necesita
después en ese mismo destino (guía completa del país, qué hacer al llegar, derechos, parejas) y, si el
destino es EE. UU., el boletín de visas, el TPS por país y los cambios oficiales. Solo enlaza páginas que
existen. Ayuda a Google a entender la web y al visitante a seguir leyendo (más páginas por visita).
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
US_ES = [("visado-de-trabajo-en-estados-unidos", "💼 Visado de trabajo en EE. UU."), ("boletin-de-visas-estados-unidos", "🟢 Boletín de visas de este mes"), ("tps-estados-unidos-por-pais", "🛡️ TPS por país"),
         ("cambios-oficiales-de-inmigracion", "📜 Normas nuevas y tasas")]
US_EN = [("us-work-visas", "💼 US work visas"), ("us-visa-bulletin", "🟢 This month’s Visa Bulletin"), ("tps-united-states-by-country", "🛡️ TPS by country"),
         ("official-immigration-changes", "📜 New rules and fees")]


def bloque(lang, dest):
    folder = os.path.join(ROOT, "guias", lang)
    pares = [(slug.format(d=dest), t) for slug, t in (ES if lang == "es" else EN)]
    if dest in ("estados-unidos", "united-states"):
        pares += US_ES if lang == "es" else US_EN
    links = [(s, t) for s, t in pares if os.path.exists(os.path.join(folder, s + ".html"))]
    if not links:
        return ""
    tit = "Sigue con tu plan" if lang == "es" else "Keep going with your plan"
    a = "".join(f'<a class="btn" href="{s}.html" style="margin:4px 6px 4px 0">{t}</a>' for s, t in links)
    return f'<div class="c" data-rel="1" style="margin:18px 0"><h2 style="margin-top:0">{tit}</h2>{a}</div>\n'


def main():
    puestos, cambiados = 0, 0
    for lang, patron in (("es", r"^de-.+-a-(.+)\.html$"), ("en", r"^from-.+-to-(.+)\.html$")):
        for p in sorted(glob.glob(os.path.join(ROOT, "guias", lang, "*.html"))):
            m = re.match(patron, os.path.basename(p))
            if not m:
                continue
            s = open(p, encoding="utf-8").read()
            s0 = re.sub(r'<div class="c" data-rel="1".*?</div>\n?', "", s, count=1, flags=re.S)
            b = bloque(lang, m.group(1))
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
                "detail_es": f"{puestos} guías «De X a Y» con su bloque «Sigue con tu plan» ({cambiados} actualizadas hoy)",
                "detail_en": f"{puestos} route guides with a «Keep going with your plan» block ({cambiados} updated today)"})
    st["engines"] = eng
    with open(st_path, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print(f"Enlazado: {puestos} guías con bloque, {cambiados} actualizadas")


if __name__ == "__main__":
    main()
