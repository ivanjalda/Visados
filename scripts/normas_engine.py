# -*- coding: utf-8 -*-
"""
Motores 14 y 15 de VisaGlobo · Normas oficiales nuevas de inmigración (solo librería estándar).

14 · EE. UU.: cada día pregunta a la API pública del Federal Register (federalregister.gov) por lo que
     han publicado USCIS, el Departamento de Estado, Seguridad Nacional, ICE, CBP y los tribunales de
     inmigración. Se quedan las normas definitivas y las propuestas, y de los avisos solo los que importan
     a quien emigra (TPS, tasas, parole, visados, registro, H-1B, H-2A/H-2B, asilo).
15 · España: lee el sumario diario del BOE (API de datos abiertos) de los últimos 7 días y se queda con
     lo que trata de extranjería, visados, residencia, nacionalidad o protección internacional.

Guarda data/normas.json (90 días). growth_engine.py publica con ello la página «Cambios oficiales de
inmigración» en ES/EN. Si una fuente no responde, se conservan los datos anteriores de esa fuente.
"""
import json
import os
import re
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
UA = {"User-Agent": "VisaGlobo/1.0 (+https://visaglobo.com; info@visaglobo.com)", "Accept": "application/json"}

US_AGENCIES = ["u-s-citizenship-and-immigration-services", "state-department", "homeland-security-department",
               "u-s-immigration-and-customs-enforcement", "u-s-customs-and-border-protection",
               "executive-office-for-immigration-review"]
US_IMPORTANT = re.compile(r"temporary protected status|\bTPS\b|\bfee|parole|\bvisa|registration|H-1B|H-2A|H-2B|asylum|"
                          r"refugee|naturalization|green card|adjustment of status|DACA|deferred action|work authorization|"
                          r"employment authorization|public charge|biometric", re.I)
US_ROUTINE = re.compile(r"Agency Information Collection Activities|Proposed Information Collection|Privacy Act of 1974|Sunshine Act|"
                        r"Meeting|Safety Zone|Security Zone|Special Local Regulation|Drawbridge|Fireworks|Import Restrictions|"
                        r"User Fee Airports|Regatta|Anchorage|Customs Broker|Cooperative Research|Currently Approved Collection", re.I)
ES_KEYS = re.compile(r"extranjer|inmigra|visado|permiso de residencia|autorizaci[oó]n de residencia|nacionalidad espa|"
                     r"protecci[oó]n internacional|asilo|arraigo|reagrupaci|apatrid|tarjeta de identidad de extranjero", re.I)


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def get_json(url):
    if os.environ.get("VISA_OFFLINE") == "1":
        return None
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:
        print("Normas: sin respuesta de", url.split("/")[2], type(e).__name__, getattr(e, "code", ""))
        return None


def relevant(code, x):
    """Filtro final (también limpia lo guardado antes): solo lo que importa a quien emigra."""
    t = x.get("title") or ""
    if code == "US":
        return bool(US_IMPORTANT.search(t)) and not US_ROUTINE.search(t)
    return bool(ES_KEYS.search(t)) and not re.match(r"^\s*Anuncio", t)


def tag_us(title, typ):
    t = title.lower()
    if "temporary protected status" in t or re.search(r"\btps\b", t):
        return "TPS"
    if re.search(r"\bfee", t):
        return "tasas"
    if typ == "Rule":
        return "norma"
    if typ == "Proposed Rule":
        return "propuesta"
    return "aviso"


def fetch_us():
    since = (NOW - timedelta(days=90)).strftime("%Y-%m-%d")
    base = [("per_page", "100"), ("order", "newest"), ("conditions[publication_date][gte]", since)]
    base += [("conditions[agencies][]", a) for a in US_AGENCIES]
    base += [("fields[]", f) for f in ("title", "type", "publication_date", "html_url", "effective_on", "comments_close_on", "document_number")]
    results = []
    for page in range(1, 6):
        d = get_json("https://www.federalregister.gov/api/v1/documents.json?" + urllib.parse.urlencode(base + [("page", str(page))]))
        if not d or "results" not in d:
            if page == 1:
                return None
            break
        results += d.get("results", [])
        if page >= (d.get("total_pages") or 1):
            break
    d = {"results": results}
    out = []
    for r in d.get("results", []):
        title, typ = r.get("title") or "", r.get("type") or ""
        if typ == "Presidential Document" and not US_IMPORTANT.search(title):
            continue
        if typ == "Notice" and (US_ROUTINE.search(title) or not US_IMPORTANT.search(title)):
            continue
        out.append({"id": r.get("document_number"), "date": r.get("publication_date"), "title": title, "type": typ,
                    "tag": tag_us(title, typ), "url": r.get("html_url"), "effective": r.get("effective_on"),
                    "comments_until": r.get("comments_close_on")})
    return out


def _walk(x, found, seccion=""):
    if isinstance(x, dict):
        sec = x.get("nombre") if "departamento" in x else seccion
        if "titulo" in x and "identificador" in x:
            found.append((x, seccion))
        for v in x.values():
            _walk(v, found, sec or seccion)
    elif isinstance(x, list):
        for v in x:
            _walk(v, found, seccion)


def fetch_es():
    out, ok = [], False
    for i in range(7):
        day = NOW - timedelta(days=i)
        if day.weekday() == 6:
            continue  # el BOE no se publica en domingo
        d = get_json("https://www.boe.es/datosabiertos/api/boe/sumario/" + day.strftime("%Y%m%d"))
        if d is None:
            continue
        ok = True
        items = []
        _walk(d.get("data") or d, items)
        for it, sec in items:
            title = it.get("titulo") or ""
            if not ES_KEYS.search(title):
                continue
            url = it.get("url_html") or ""
            if isinstance(url, dict):
                url = url.get("texto", "")
            out.append({"id": it.get("identificador"), "date": day.strftime("%Y-%m-%d"), "title": title,
                        "type": "BOE", "tag": "BOE", "url": url or f"https://www.boe.es/diario_boe/txt.php?id={it.get('identificador')}"})
    return out if ok else None


def merge(old, new):
    keep = {x["id"]: x for x in (old or []) if x.get("id")}
    added = [x for x in new if x.get("id") and x["id"] not in keep]
    for x in new:
        if x.get("id"):
            keep[x["id"]] = x
    limit = (NOW - timedelta(days=90)).strftime("%Y-%m-%d")
    items = sorted((x for x in keep.values() if (x.get("date") or "") >= limit), key=lambda x: x.get("date") or "", reverse=True)
    return items, added


def main():
    prev = load("normas.json", {}) or {}
    res = {"updated": NOW.isoformat(), "sources": {
        "US": "https://www.federalregister.gov/", "ES": "https://www.boe.es/"}}
    st_lines = []
    for code, fn, name in (("US", fetch_us, "Federal Register"), ("ES", fetch_es, "BOE")):
        new = fn()
        old = (prev.get(code) or {}).get("items", [])
        if new is None:
            res[code] = dict(prev.get(code) or {"items": []}, ok=False)
            st_lines.append((code, False, f"{name} sin respuesta hoy; se mantienen {len(old)} normas"))
            continue
        items, added = merge(old, new)
        items = [x for x in items if relevant(code, x)]
        added = [x for x in added if relevant(code, x)]
        res[code] = {"items": items, "ok": True, "checked": NOW.strftime("%Y-%m-%d"), "new_today": [x["id"] for x in added]}
        st_lines.append((code, True, f"{name} leído hoy: {len(added)} novedades, {len(items)} en los últimos 90 días"))
    save("normas.json", res)
    st = load("status.json", {}) or {}
    eng = [e for e in st.get("engines", []) if e.get("id") not in ("normas_us", "normas_es")]
    for code, ok, det in st_lines:
        eid = "normas_us" if code == "US" else "normas_es"
        eng.append({"id": eid, "es": "Normas nuevas de inmigración · " + ("EE. UU." if code == "US" else "España"),
                    "en": "New immigration rules · " + ("US" if code == "US" else "Spain"), "ok": ok,
                    "detail_es": det, "detail_en": det.replace("leído hoy", "read today").replace("novedades", "new").replace(
                        "en los últimos 90 días", "in the last 90 days").replace("sin respuesta hoy; se mantienen", "no answer today; kept").replace("normas", "rules")})
    st["engines"] = eng
    save("status.json", st)
    for code, ok, det in st_lines:
        print("Normas", code + ":", det)


if __name__ == "__main__":
    main()
