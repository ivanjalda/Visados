# -*- coding: utf-8 -*-
"""
Motores 12 y 13 de VisaGlobo (solo librería estándar, sin red):

12 · Frescura de datos oficiales: cada archivo de datos con fecha de revisión («verified») avisa
     cuando pasa de 90 días, para volver a comprobarlo en la fuente oficial antes de que quede viejo.
13 · Revisión SEO de cada página: título, descripción, enlace canónico, versión en el otro idioma
     (hreflang) que exista de verdad, un solo H1 y que esté en el mapa del sitio.
Escribe data/calidad.json y sus dos líneas en el panel del dueño (data/status.json).
"""
import glob
import json
import os
import re
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
MAX_DIAS = 90


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def frescura():
    viejos, revisados = [], 0
    for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        d = load(os.path.basename(path))
        if not isinstance(d, dict):
            continue
        v = d.get("verified") or d.get("verified_on")
        if not isinstance(v, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", v):
            continue
        revisados += 1
        dias = (NOW.date() - date.fromisoformat(v)).days
        if dias > MAX_DIAS:
            viejos.append({"archivo": os.path.basename(path), "revisado": v, "dias": dias})
    return {"archivos": revisados, "viejos": viejos}


def arreglar_descripcion(path, s):
    """Reparación automática: si la descripción es corta, se rehace con el H1 y los dos primeros titulares o párrafos."""
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    extra = re.findall(r"<li><a [^>]*>(.*?)</a>", s, re.S)[:2] or re.findall(r"<p[^>]*>(.*?)</p>", s, re.S)[:1]
    txt = re.sub(r"<[^>]+>", "", (h1.group(1) if h1 else "") + ": " + " · ".join(extra))
    txt = re.sub(r"\s+", " ", txt).strip()[:155].replace('"', "&quot;")
    if len(txt) < 50:
        return s, False
    new = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{txt}"', s, count=1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(new)
    return new, True


def seo():
    site_map = ""
    try:
        site_map = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    except Exception:
        pass
    pages = sorted(glob.glob(os.path.join(ROOT, "guias", "*", "*.html")))
    fallos, arreglados = [], 0
    for p in pages:
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        s = open(p, encoding="utf-8").read()
        prob = []
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        if not t or len(t.group(1).strip()) < 15:
            prob.append("título")
        dsc = re.search(r'<meta name="description" content="([^"]*)"', s)
        if dsc and len(dsc.group(1)) < 50:
            s, ok = arreglar_descripcion(p, s)
            arreglados += ok
            dsc = re.search(r'<meta name="description" content="([^"]*)"', s)
        if not dsc or len(dsc.group(1)) < 50:
            prob.append("descripción")
        if 'rel="canonical"' not in s:
            prob.append("canónico")
        if len(re.findall(r"<h1[ >]", s)) != 1:
            prob.append("H1")
        for href in re.findall(r'hreflang="(?:es|en)" href="https?://[^/]+/([^"]+)"', s):
            if not os.path.exists(os.path.join(ROOT, href)):
                prob.append("otro idioma roto")
                break
        if site_map and rel not in site_map:
            prob.append("fuera del mapa")
        if prob:
            fallos.append({"pagina": rel, "fallos": prob})
    return {"paginas": len(pages), "con_fallos": len(fallos), "arreglados_hoy": arreglados, "fallos": fallos[:200]}


def main():
    f, s = frescura(), seo()
    out = {"updated": NOW.isoformat(), "frescura": f, "seo": s}
    with open(os.path.join(DATA, "calidad.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    st = load("status.json", {}) or {}
    eng = [e for e in st.get("engines", []) if e.get("id") not in ("frescura", "seo_check")]
    nv = len(f["viejos"])
    eng.append({"id": "frescura", "es": "Frescura de datos oficiales", "en": "Official data freshness", "ok": nv == 0,
                "detail_es": f"{f['archivos']} archivos con fecha de revisión; {nv} con más de {MAX_DIAS} días",
                "detail_en": f"{f['archivos']} files with a review date; {nv} older than {MAX_DIAS} days"})
    eng.append({"id": "seo_check", "es": "Revisión SEO de cada página", "en": "On-page SEO check", "ok": s["con_fallos"] == 0,
                "detail_es": f"{s['paginas']} páginas revisadas; {s['arreglados_hoy']} arregladas solas hoy; {s['con_fallos']} con algo pendiente",
                "detail_en": f"{s['paginas']} pages checked; {s['arreglados_hoy']} fixed automatically today; {s['con_fallos']} pending"})
    st["engines"] = eng
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as fh:
        json.dump(st, fh, ensure_ascii=False, indent=1)
    print(f"Calidad: frescura {nv} viejos de {f['archivos']} · SEO {s['con_fallos']}/{s['paginas']} con fallos")


if __name__ == "__main__":
    main()
