# -*- coding: utf-8 -*-
"""
Motor 11 · Boletín de visas de EE. UU. (Visa Bulletin oficial del Departamento de Estado).

Cada día mira la página oficial del boletín del mes actual y del siguiente (sale a mediados de mes),
lee las fechas de las tablas de familia y de empleo («Final Action Dates» y «Dates for Filing»)
y guarda data/boletin_visas.json con lo que ha avanzado cada categoría respecto al mes anterior.
Con esos datos growth_engine.py publica la página «Boletín de visas de EE. UU.» en ES/EN.
Solo librería estándar. Si la web oficial no responde, se conservan los últimos datos buenos.
"""
import html
import json
import os
import re
import urllib.error
import urllib.request
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
BASE = "https://travel.state.gov/content/travel/en/legal/visa-law0/visa-bulletin/{fy}/visa-bulletin-for-{m}-{y}.html"
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december"]
MES = {"JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12}


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def url_for(y, m):
    fy = y + 1 if m >= 10 else y  # el año fiscal de EE. UU. empieza en octubre
    return BASE.format(fy=fy, m=MONTHS[m - 1], y=y)


def fetch(url, key=""):
    """Lee la página oficial. VB_DIR permite cargar copias guardadas de la página oficial (AAAA-MM.html)."""
    seed = os.environ.get("VB_DIR")
    if seed:
        p = os.path.join(seed, key + ".html")
        return open(p, encoding="utf-8").read() if os.path.exists(p) else None
    if os.environ.get("VISA_OFFLINE") == "1":
        p = os.environ.get("VB_FILE")
        return open(p, encoding="utf-8").read() if p else None
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
               "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
               "Accept-Language": "en-US,en;q=0.9", "Connection": "close"}
    for intento in range(2):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=40) as r:
                if r.status == 200:
                    return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            print("Boletín:", key, "respuesta", e.code)
            if e.code == 404:
                return None  # ese mes aún no está publicado
        except Exception as e:
            print("Boletín:", key, "sin respuesta:", type(e).__name__)
    return None


def rows(table):
    out = []
    for r in re.findall(r"<tr.*?</tr>", table, re.S | re.I):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S | re.I)]
        if cells:
            out.append(cells)
    return out


def parse(page):
    """Devuelve las 4 tablas oficiales: familia y empleo, fechas finales y fechas para presentar."""
    tables = [rows(t) for t in re.findall(r"<table.*?</table>", page, re.S | re.I)]
    fam = [t for t in tables if len(t) >= 5 and t[0] and t[0][0].lower().startswith("family")]
    emp = [t for t in tables if len(t) >= 5 and t[0] and t[0][0].lower().startswith("employment")]
    if not fam or not emp:
        return None

    def norm(t):
        head = [re.sub(r"\s*-\s*", "-", c) for c in t[0]]
        return {"columns": head[1:], "rows": [{"cat": r[0], "dates": r[1:len(head)]} for r in t[1:] if len(r) >= len(head)]}

    out = {"family_final": norm(fam[0]), "employment_final": norm(emp[0])}
    if len(fam) > 1:
        out["family_filing"] = norm(fam[1])
    if len(emp) > 1:
        out["employment_filing"] = norm(emp[1])
    return out


def to_date(s):
    """«22JAN21» → fecha; «C» (al día) y «U» (sin cupo) se devuelven tal cual."""
    m = re.match(r"^(\d{2})([A-Z]{3})(\d{2})$", s or "")
    if not m or m.group(2) not in MES:
        return None
    y = int(m.group(3))
    y += 2000 if y < 50 else 1900
    try:
        return date(y, MES[m.group(2)], int(m.group(1)))
    except ValueError:
        return None


def movement(cur, prev):
    """Días que avanza cada fecha respecto al boletín anterior (positivo = avanza)."""
    res = []
    if not prev:
        return res
    for key in ("family_final", "employment_final"):
        a, b = cur.get(key) or {}, prev.get(key) or {}
        pmap = {r["cat"]: r["dates"] for r in b.get("rows", [])}
        for r in a.get("rows", []):
            old = pmap.get(r["cat"])
            if not old:
                continue
            for i, col in enumerate(a.get("columns", [])):
                if i >= len(r["dates"]) or i >= len(old):
                    continue
                d1, d0 = to_date(r["dates"][i]), to_date(old[i])
                if d1 and d0 and d1 != d0:
                    res.append({"table": key, "cat": r["cat"], "col": col, "from": old[i], "to": r["dates"][i], "days": (d1 - d0).days})
                elif r["dates"][i] != old[i]:
                    res.append({"table": key, "cat": r["cat"], "col": col, "from": old[i], "to": r["dates"][i], "days": None})
    return res


def main():
    prev = load("boletin_visas.json", {}) or {}
    bulletins = dict(prev.get("bulletins") or {})
    y, m = NOW.year, NOW.month
    nm_y, nm_m = (y + 1, 1) if m == 12 else (y, m + 1)
    pm_y, pm_m = (y - 1, 12) if m == 1 else (y, m - 1)
    got = []
    for yy, mm in ((pm_y, pm_m), (y, m), (nm_y, nm_m)):
        key = f"{yy}-{mm:02d}"
        if key in bulletins and key != f"{nm_y}-{nm_m:02d}" and bulletins[key].get("family_final"):
            continue  # los meses ya leídos no cambian; el siguiente se mira cada día hasta que sale
        url = url_for(yy, mm)
        page = fetch(url, key)
        data = parse(page) if page else None
        if data:
            data["url"] = url
            data["fetched"] = NOW.strftime("%Y-%m-%d")
            bulletins[key] = data
            got.append(key)
    keys = sorted(k for k in bulletins if bulletins[k].get("family_final"))[-6:]
    bulletins = {k: bulletins[k] for k in keys}
    latest = keys[-1] if keys else None
    before = keys[-2] if len(keys) > 1 else None
    mov = movement(bulletins[latest], bulletins.get(before)) if latest else []
    out = {"updated": NOW.isoformat(), "latest": latest, "previous": before, "new_today": got,
           "source": "https://travel.state.gov/content/travel/en/legal/visa-law0/visa-bulletin.html",
           "movement": mov, "bulletins": bulletins}
    if latest:
        save("boletin_visas.json", out)
    al_dia = bool(latest) and latest >= f"{y}-{m:02d}"
    ok = al_dia
    if got:
        det_es = f"Boletín {latest} leído hoy de la web oficial; {len(mov)} fechas cambian respecto al anterior"
        det_en = f"Bulletin {latest} read today from the official site; {len(mov)} dates changed vs previous"
    elif al_dia:
        det_es = f"Publicado el boletín {latest} ({len(mov)} cambios); el del mes siguiente se busca cada día"
        det_en = f"Bulletin {latest} published ({len(mov)} changes); next month checked daily"
    else:
        det_es = "Falta el boletín de este mes: la web oficial no deja leerlo desde GitHub; se carga en el siguiente turno de Claude"
        det_en = "This month's bulletin missing: the official site blocks GitHub; loaded on Claude's next run"
    st = load("status.json", {}) or {}
    eng = [e for e in st.get("engines", []) if e.get("id") != "boletin"]
    eng.append({"id": "boletin", "es": "Boletín de visas de EE. UU.", "en": "US Visa Bulletin", "ok": ok,
                "detail_es": det_es, "detail_en": det_en})
    st["engines"] = eng
    save("status.json", st)
    print("Boletín:", det_es, "| nuevos:", got)


if __name__ == "__main__":
    main()
