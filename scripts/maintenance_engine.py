# -*- coding: utf-8 -*-
"""
Motor de MANTENIMIENTO automático, solo librería estándar.
Se ejecuta el último cada día. Busca errores y corrige solo los que tienen
arreglo seguro; el resto los deja anotados en el panel del dueño.

Arreglos automáticos:
  - Archivo de datos dañado o vacío  -> se recupera la última versión buena (git).
  - Un motor ha fallado               -> se conservan los datos del día anterior.
  - Enlace oficial caído 2 días       -> se oculta en la web; vuelve solo cuando funciona.
  - Faltan páginas de guías/mapa/RSS  -> se regeneran.
  - Web publicada sin responder       -> se anota para revisión.
"""
import json
import os
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
TODAY = NOW.strftime("%Y-%m-%d")

REQUIRED = {
    "countries.json": lambda j: len(j.get("destinations", [])) > 0 and len(j.get("origins", [])) > 0,
    "global_guides.json": lambda j: len(j.get("rights", [])) > 0 and len(j.get("legal_help", [])) > 0,
    "visa_matrix.json": lambda j: len(j.get("matrix", {})) > 0,
    "news_feed.json": lambda j: isinstance(j.get("items"), list),
    "site_config.json": lambda j: bool(j.get("contact_email")),
    "status.json": lambda j: isinstance(j.get("engines"), list),
    "llegada.json": lambda j: len(j.get("countries", {})) > 0,
    "derechos_bolsillo.json": lambda j: len(j.get("countries", {})) > 0,
    "pareja.json": lambda j: len(j.get("countries", {})) > 0,
}


def git_restore(rel):
    r = subprocess.run(["git", "checkout", "HEAD", "--", rel], cwd=ROOT, capture_output=True, text=True)
    return r.returncode == 0


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def main():
    fixes, warnings = [], []

    # 1. Motores que fallaron hoy (GitHub Actions pasa el resultado de cada paso)
    for var, name in (("OUT_DATA", "Motor de datos"), ("OUT_IMPROVE", "Motor de mejora"),
                      ("OUT_GROWTH", "Motor de escaparate y redes")):
        if os.environ.get(var) == "failure":
            warnings.append(f"{name} falló hoy; se mantienen los datos del día anterior")

    # 2. Archivos de datos dañados o vacíos -> recuperar la última versión buena
    for fn, ok in REQUIRED.items():
        rel = f"data/{fn}"
        j = load(fn)
        good = False
        try:
            good = j is not None and ok(j)
        except Exception:
            good = False
        if not good:
            if git_restore(rel):
                fixes.append(f"Recuperado {fn} (estaba dañado o vacío)")
            else:
                warnings.append(f"{fn} dañado y sin copia anterior")

    # 3. Enlaces oficiales caídos: ocultar tras 2 días seguidos, reactivar al volver
    m = load("maintenance.json", {}) or {}
    streak = m.get("broken_streak", {})
    links = load("link_check.json", {"broken": []}) or {"broken": []}
    broken_now = {b["url"] for b in links.get("broken", [])}
    for u in list(streak):
        if u not in broken_now:
            fixes.append(f"Enlace recuperado y visible de nuevo: {u}")
            streak.pop(u)
    for u in broken_now:
        streak[u] = streak.get(u, 0) + 1
    hidden = sorted(u for u, n in streak.items() if n >= 2)
    for u in hidden:
        if streak[u] == 2:
            fixes.append(f"Enlace caído 2 días, ocultado en la web: {u}")
    save("hidden_links.json", {"updated": NOW.isoformat(), "hidden": hidden})

    # 4. Páginas, mapa del sitio y RSS: si faltan o están mal, regenerar
    countries = load("countries.json", {}) or {}
    n_dest = len(countries.get("destinations", []))
    pages = 0
    for lang in ("es", "en"):
        folder = os.path.join(ROOT, "guias", lang)
        if os.path.isdir(folder):
            pages += len(os.listdir(folder))
    xml_ok = True
    for fn in ("sitemap.xml", "feed.xml"):
        try:
            ET.parse(os.path.join(ROOT, fn))
        except Exception:
            xml_ok = False
    if pages < n_dest * 2 or not xml_ok:
        try:
            import growth_engine
            growth_engine.main()
            fixes.append("Regeneradas páginas de guías, mapa del sitio y RSS")
        except Exception as e:
            warnings.append(f"No se pudieron regenerar las páginas: {type(e).__name__}")

    # 5. ¿Responde la web publicada?
    site = ((load("site_config.json", {}) or {}).get("site_url") or "https://visaglobo.com/")
    live = False
    try:
        with urllib.request.urlopen(urllib.request.Request(site, headers={"User-Agent": "VisaHubMaint/1.0"}), timeout=20) as r:
            live = r.status == 200
    except Exception:
        pass
    if not live:
        warnings.append("La web publicada no respondió en la revisión (se vuelve a comprobar mañana)")

    # 6. Noticias viejas
    news = load("news_feed.json", {}) or {}
    if news.get("stale"):
        warnings.append("Sin noticias nuevas hoy: se muestran las del día anterior")

    # Guardar informe y añadir el motor al panel
    hist = (m.get("history") or [])[-29:]
    hist.append({"date": TODAY, "fixes": len(fixes), "warnings": len(warnings)})
    save("maintenance.json", {"updated": NOW.isoformat(), "broken_streak": streak, "fixes": fixes,
                              "warnings": warnings, "live": live, "history": hist})
    st = load("status.json", {}) or {}
    engines = [e for e in st.get("engines", []) if e["id"] not in ("maint", "improve")]
    imp = load("improvements.json", {}) or {}
    last = (imp.get("log") or [{}])[-1]
    engines.append({"id": "improve", "es": "Mejora diaria automática", "en": "Daily auto-improvement",
                    "ok": os.environ.get("OUT_IMPROVE") != "failure",
                    "detail_es": f"Hoy +{last.get('new_pages', 0)} páginas · {len(imp.get('pairs', [])) * 2} páginas de rutas · quedan {imp.get('remaining', 0)} rutas",
                    "detail_en": f"Today +{last.get('new_pages', 0)} pages · {len(imp.get('pairs', [])) * 2} route pages · {imp.get('remaining', 0)} routes left"})
    engines.append({"id": "maint", "es": "Mantenimiento automático", "en": "Automatic maintenance",
                    "ok": not warnings,
                    "detail_es": f"{len(fixes)} arreglos automáticos · {len(warnings)} avisos" + (" · web en línea" if live else ""),
                    "detail_en": f"{len(fixes)} auto-fixes · {len(warnings)} warnings" + (" · site online" if live else "")})
    st["engines"] = engines
    st.setdefault("totals", {})["route_pages"] = len(imp.get("pairs", [])) * 2
    if st.get("history"):
        st["history"][-1]["ok"] = all(e["ok"] for e in engines)
    save("status.json", st)
    print("Mantenimiento:", len(fixes), "arreglos,", len(warnings), "avisos")


if __name__ == "__main__":
    main()
