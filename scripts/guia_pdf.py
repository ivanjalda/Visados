# -*- coding: utf-8 -*-
"""
Guía en PDF «Tus primeros 30 días en <país>» de VisaGlobo, en español e inglés.
Se construye SOLO con los datos oficiales ya comprobados del repositorio (data/*.json).
Sirve de regalo para quien se da de alta y de producto para Gumroad, Payhip, Hotmart, Amazon KDP, Google Play Libros y Apple Books.
Requiere reportlab (pip install reportlab). Uso: python scripts/guia_pdf.py
"""
import json
import os
from datetime import date

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "productos", "guias-pdf")
LOGO = os.path.join(ROOT, "logo.png")
INK, ACC, GOLD, MUT = colors.HexColor("#0b1118"), colors.HexColor("#14a37a"), colors.HexColor("#b8860b"), colors.HexColor("#5b6b7c")


def J(n):
    with open(os.path.join(ROOT, "data", n), encoding="utf-8") as f:
        return json.load(f)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=INK, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=ACC, spaceBefore=14, spaceAfter=6),
    "p": ParagraphStyle("p", fontName="Helvetica", fontSize=11, leading=15.5, textColor=INK, spaceAfter=6),
    "li": ParagraphStyle("li", fontName="Helvetica", fontSize=11, leading=15, textColor=INK, leftIndent=14, bulletIndent=2, spaceAfter=4),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=9, leading=12, textColor=MUT, spaceAfter=4),
    "box": ParagraphStyle("box", fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=INK),
}

TX = {
    "es": {"title": "Tus primeros 30 días en {c}", "sub": "Guía práctica para emigrar legalmente: vías legales, documentos al llegar, dónde dormir, tus derechos y vías para parejas. Con enlaces oficiales.",
           "routes": "1. Vías legales para entrar, vivir y trabajar", "arr": "2. Documentos y trámites al llegar", "house": "3. Dónde pedir ayuda para dormir los primeros días",
           "rights": "4. Tus derechos si te para la policía o inmigración", "avoid": "Evita", "couple": "5. Si vas con tu pareja (solo vías legales)",
           "tips": "6. Errores que más retrasan un trámite", "check": "7. Tu lista de comprobación", "legal": "8. Ayuda legal: dónde encontrarla",
           "src": "Fuentes oficiales comprobadas el {v}. Las normas cambian: la fuente oficial siempre manda. Esta guía es información general y no sustituye a un abogado colegiado o representante acreditado.",
           "emer": "Emergencias", "who": "Para quién", "ev": "Pruebas que pide la página oficial", "more": "Guía actualizada, tu plan paso a paso y avisos: visaglobo.com",
           "free": "Gratis", "warn": "Los matrimonios de conveniencia o «por papeles» son delito: pueden acabar en expulsión y prohibición de entrada."},
    "en": {"title": "Your first 30 days in {c}", "sub": "A practical guide to moving legally: legal routes, documents on arrival, where to sleep, your rights and partner routes. With official links.",
           "routes": "1. Legal routes to enter, live and work", "arr": "2. Documents and paperwork on arrival", "house": "3. Where to get help with a place to sleep",
           "rights": "4. Your rights if police or immigration stop you", "avoid": "Avoid", "couple": "5. If you go with your partner (legal routes only)",
           "tips": "6. The mistakes that delay applications most", "check": "7. Your checklist", "legal": "8. Legal help: where to find it",
           "src": "Official sources checked on {v}. Rules change: the official source always prevails. This guide is general information, not a substitute for a licensed lawyer or accredited representative.",
           "emer": "Emergencies", "who": "Who it's for", "ev": "Evidence the official page asks for", "more": "Updated guide, your step-by-step plan and alerts: visaglobo.com",
           "free": "Free", "warn": "Marriages of convenience or \"for papers\" are a crime: they can lead to removal and entry bans."},
}


def link(url, text=None):
    return f'<link href="{esc(url)}" color="#1f6fbf"><u>{esc(text or url)}</u></link>'


def build(code, lang, d, arr, pk, cp, guides):
    t = TX[lang]
    cname = ("the " + d[lang]) if lang == "en" and code in ("US", "GB") else d[lang]
    fn = os.path.join(OUT, f"visaglobo-{'primeros-30-dias' if lang == 'es' else 'first-30-days'}-{code.lower()}-{lang}.pdf")

    def deco(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(ACC)
        canvas.rect(0, LETTER[1] - 6, LETTER[0], 6, stroke=0, fill=1)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUT)
        canvas.drawString(0.75 * inch, 0.5 * inch, f"VisaGlobo · visaglobo.com · Community16 LLC · {date.today().year}")
        canvas.drawRightString(LETTER[0] - 0.75 * inch, 0.5 * inch, str(doc.page))
        canvas.restoreState()

    doc = SimpleDocTemplate(fn, pagesize=LETTER, leftMargin=0.8 * inch, rightMargin=0.8 * inch, topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                            title=t["title"].format(c=cname), author="VisaGlobo · Community16 LLC", subject=t["sub"])
    st = []
    if os.path.exists(LOGO):
        st.append(Image(LOGO, width=1.1 * inch, height=1.1 * inch, hAlign="LEFT"))
    st += [Spacer(1, 10), Paragraph(f"{esc(t['title'].format(c=cname))}", S["h1"]), Paragraph(esc(t["sub"]), S["p"]),
           Paragraph(esc(t["src"].format(v=arr.get("_v", ""))), S["small"]), Spacer(1, 6)]
    box = Table([[Paragraph(esc(t["more"]), S["box"])]], colWidths=[6.9 * inch])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#e9f7f2")), ("BOX", (0, 0), (-1, -1), 1, ACC),
                             ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    st.append(box)

    st.append(Paragraph(esc(t["routes"]), S["h2"]))
    for r in d.get("routes_" + lang, []):
        st.append(Paragraph(esc(r), S["li"], bulletText="•"))
    for l in d.get("links", [])[:5]:
        st.append(Paragraph(link(l["url"], l[lang]), S["li"], bulletText="→"))

    a = arr.get(code) or {}
    if a.get("steps"):
        st.append(Paragraph(esc(t["arr"]), S["h2"]))
        for i, x in enumerate(a["steps"], 1):
            st.append(Paragraph(f"<b>{i}. {esc(x[lang])}</b> — {esc(x.get(lang + '_d', ''))} {link(x['url'], x['url'].split('/')[2])}", S["li"]))
    if a.get("housing"):
        st.append(Paragraph(esc(t["house"]), S["h2"]))
        for x in a["housing"]:
            st.append(Paragraph(f"<b>{esc(x[lang])}</b> — {esc(x.get(lang + '_d', ''))} {link(x['url'], x['url'].split('/')[2])}", S["li"], bulletText="•"))
        st.append(Paragraph(f"<b>{esc(t['emer'])}: {esc(a.get('emergency', ''))}</b>", S["p"]))

    k = pk.get(code)
    if k:
        st.append(Paragraph(esc(t["rights"]), S["h2"]))
        st.append(Paragraph(f"<i>{esc(k['title_' + lang])}</i>", S["small"]))
        for x in k["points"]:
            st.append(Paragraph(f"{esc(x[lang])} {link(x['url'], x.get('source') or 'source')}", S["li"], bulletText="✓" if False else "•"))
        if k.get("do_not"):
            st.append(Paragraph(f"<b>{esc(t['avoid'])}</b>", S["p"]))
            for x in k["do_not"]:
                st.append(Paragraph(esc(x[lang]), S["li"], bulletText="–"))

    c = cp.get(code)
    if c:
        st.append(Paragraph(esc(t["couple"]), S["h2"]))
        st.append(Paragraph(f"<b>{esc(t['warn'])}</b> {link(c['warning']['url'], c['warning']['url'].split('/')[2])}" if c.get("warning") else esc(t["warn"]), S["p"]))
        for r in c["routes"]:
            ev = "; ".join(r.get("evidence_" + lang, []))
            st.append(Paragraph(f"<b>{esc(r[lang])}</b> — {esc(t['who'])}: {esc(r.get('for_' + lang, '').rstrip('.'))}" + (f". {esc(t['ev'])}: {esc(ev.rstrip('.'))}." if ev else "") + f" {link(r['url'], r['url'].split('/')[2])}", S["li"], bulletText="•"))

    st.append(Paragraph(esc(t["tips"]), S["h2"]))
    for tp in guides["tips"]:
        st.append(Paragraph(esc(tp[lang]) + (f" {link(tp['url'], tp['url'].split('/')[2])}" if tp.get("url") else ""), S["li"], bulletText="•"))

    st.append(Paragraph(esc(t["check"]), S["h2"]))
    rows = [["", Paragraph(esc(x[lang]), S["p"])] for x in a.get("steps", [])]
    rows += [["", Paragraph(esc(x), S["p"])] for x in (["Copias en papel y digitales de todo", "Fotos tamaño carné", "Traducciones juradas si se exigen"] if lang == "es"
                                                           else ["Paper and digital copies of everything", "Passport-size photos", "Sworn translations if required"])]
    tb = Table(rows, colWidths=[0.22 * inch, 6.6 * inch])
    tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#d9e1e8"))]
                           + [("BOX", (0, i), (0, i), 0.9, INK) for i in range(len(rows))]))
    st.append(tb)

    st.append(Paragraph(esc(t["legal"]), S["h2"]))
    for h in [x for x in guides["legal_help"] if x["c"] in (code, "INT")]:
        st.append(Paragraph(f"{esc(h[lang])}{' (' + t['free'] + ')' if h.get('free') else ''} {link(h['url'], h['url'].split('/')[2])}", S["li"], bulletText="•"))
    st += [Spacer(1, 10), Paragraph(esc(t["src"].format(v=arr.get("_v", ""))), S["small"])]
    doc.build(st, onFirstPage=deco, onLaterPages=deco)
    return fn


def main():
    os.makedirs(OUT, exist_ok=True)
    countries, guides = J("countries.json"), J("global_guides.json")
    arr_all, pk, cp = J("llegada.json"), J("derechos_bolsillo.json")["countries"], J("pareja.json")["countries"]
    arr = dict(arr_all["countries"])
    arr["_v"] = arr_all.get("verified", "")
    dests = {d["code"]: d for d in countries["destinations"]}
    hechos = []
    for code in ("US", "ES", "AU"):
        for lang in ("es", "en"):
            hechos.append(build(code, lang, dests[code], arr, pk, cp, guides))
    for f in hechos:
        print(os.path.relpath(f, ROOT), os.path.getsize(f) // 1024, "KB")


if __name__ == "__main__":
    main()
