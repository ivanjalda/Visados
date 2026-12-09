# -*- coding: utf-8 -*-
"""
Motores 16 a 20 de VisaGlobo · salud completa de la web (solo librería estándar, sin red).
Revisan TODAS las páginas cada día (el CEO solo mira una muestra) y escriben data/salud_web.json:

16 · Enlaces internos rotos: cada enlace a otra página de visaglobo.com debe existir.
17 · Accesibilidad: idioma de la página, imágenes con texto alternativo y enlaces o botones con texto.
18 · Títulos y descripciones repetidos: dos páginas iguales compiten entre sí en Google.
19 · Peso de cada página: aviso si el HTML pasa de 200 KB (tarda en móvil).
20 · Salud del mapa del sitio: cada página está en sitemap.xml y cada URL del mapa existe.
"""
import glob
import json
import os
import re
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
SITE = "https://visaglobo.com/"
MAX_KB = 200
LEGALES = ["privacidad.html", "privacy.html", "condiciones.html", "terms.html", "cookies.html", "cookie-policy.html"]


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def pages():
    out = sorted(glob.glob(os.path.join(ROOT, "guias", "*", "*.html")))
    out += [os.path.join(ROOT, p) for p in LEGALES if os.path.exists(os.path.join(ROOT, p))]
    return out


def rel(p):
    return os.path.relpath(p, ROOT).replace(os.sep, "/")


def text(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def main():
    ps = pages()
    rotos, acc, pesadas = [], [], []
    titulos, descs = defaultdict(list), defaultdict(list)
    for p in ps:
        r = rel(p)
        s = open(p, encoding="utf-8").read()
        # 16 · enlaces internos
        for href in set(re.findall(r'href=["\']([^"\'#?]+)', s)):
            if href.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            if href.startswith("http"):
                if not href.startswith(SITE):
                    continue
                dest = href[len(SITE):]
            else:
                dest = os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(p), href)), ROOT)
            dest = dest.replace(os.sep, "/")
            if dest in ("", ".", "./"):
                continue
            full = os.path.join(ROOT, dest)
            if not (os.path.exists(full) or os.path.exists(os.path.join(full, "index.html"))):
                rotos.append({"pagina": r, "enlace": href})
        # 17 · accesibilidad
        prob = []
        if not re.search(r'<html[^>]+lang="(es|en)"', s):
            prob.append("sin idioma")
        for img in re.findall(r"<img\b[^>]*>", s):
            if not re.search(r'\balt="[^"]+"', img):
                prob.append("imagen sin texto alternativo")
                break
        for a in re.findall(r"<a\b[^>]*>(.*?)</a>", s, re.S):
            if not text(a) and "<img" not in a and "aria-label" not in a:
                prob.append("enlace sin texto")
                break
        for b in re.findall(r"<button\b([^>]*)>(.*?)</button>", s, re.S):
            if not text(b[1]) and "aria-label" not in b[0]:
                prob.append("botón sin texto")
                break
        if prob:
            acc.append({"pagina": r, "fallos": prob})
        # 18 · títulos y descripciones
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', s)
        if t:
            titulos[text(t.group(1))].append(r)
        if d:
            descs[d.group(1).strip()].append(r)
        # 19 · peso
        kb = os.path.getsize(p) / 1024
        if kb > MAX_KB:
            pesadas.append({"pagina": r, "kb": round(kb)})
    dup_t = [{"titulo": k, "paginas": v} for k, v in titulos.items() if len(v) > 1]
    dup_d = [{"descripcion": k[:120], "paginas": v} for k, v in descs.items() if len(v) > 1]
    # 20 · mapa del sitio
    try:
        sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    except Exception:
        sm = ""
    locs = re.findall(r"<loc>(.*?)</loc>", sm)
    en_mapa = {u[len(SITE):] for u in locs if u.startswith(SITE)}
    fuera = [rel(p) for p in ps if rel(p) not in en_mapa]
    fantasma = [u for u in en_mapa if u and not os.path.exists(os.path.join(ROOT, u))]

    out = {"updated": NOW.isoformat(), "paginas": len(ps),
           "enlaces_rotos": rotos[:200], "accesibilidad": acc[:200], "titulos_repetidos": dup_t[:100],
           "descripciones_repetidas": dup_d[:100], "pesadas": pesadas, "fuera_del_mapa": fuera[:200],
           "mapa_sin_pagina": fantasma[:200], "urls_en_mapa": len(locs)}
    with open(os.path.join(DATA, "salud_web.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    n = len(ps)
    lines = [
        ("enlaces_internos", "Enlaces internos rotos", "Broken internal links", len(rotos),
         f"{n} páginas; {len(rotos)} enlaces internos rotos", f"{n} pages; {len(rotos)} broken internal links"),
        ("accesibilidad", "Accesibilidad de cada página", "Accessibility of every page", len(acc),
         f"{n} páginas; {len(acc)} con algo que mejorar (idioma, texto alternativo, enlaces o botones sin texto)",
         f"{n} pages; {len(acc)} to improve (language, alt text, empty links or buttons)"),
        ("duplicados", "Títulos y descripciones repetidos", "Duplicate titles and descriptions", len(dup_t) + len(dup_d),
         f"{len(dup_t)} títulos y {len(dup_d)} descripciones repetidos", f"{len(dup_t)} titles and {len(dup_d)} descriptions repeated"),
        ("peso", "Peso de cada página", "Page weight", len(pesadas),
         f"{len(pesadas)} páginas de más de {MAX_KB} KB", f"{len(pesadas)} pages over {MAX_KB} KB"),
        ("mapa", "Salud del mapa del sitio", "Sitemap health", len(fuera) + len(fantasma),
         f"{len(locs)} direcciones en el mapa; {len(fuera)} páginas fuera y {len(fantasma)} direcciones sin página",
         f"{len(locs)} URLs in the sitemap; {len(fuera)} pages missing and {len(fantasma)} URLs without a page"),
    ]
    st = load("status.json", {}) or {}
    ids = {x[0] for x in lines}
    eng = [e for e in st.get("engines", []) if e.get("id") not in ids]
    for eid, es, en, bad, des, den in lines:
        eng.append({"id": eid, "es": es, "en": en, "ok": bad == 0, "detail_es": des, "detail_en": den})
    st["engines"] = eng
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    for x in lines:
        print("Salud web ·", x[1] + ":", x[4])


if __name__ == "__main__":
    main()
