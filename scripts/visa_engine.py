# -*- coding: utf-8 -*-
"""
Motor principal de la web de visados.
Solo usa la librería estándar de Python (coste cero).

Hace cada día, en GitHub Actions:
  1. Genera los datos de países, guías, derechos y ayuda legal (data/*.json).
  2. Recoge noticias de cambios en visados de fuentes públicas (con su fuente).
  3. Revisa que TODOS los enlaces oficiales sigan funcionando.
  4. Escribe data/status.json con el estado de cada motor (panel del dueño).
Si algo falla, conserva los datos del día anterior y lo indica claramente.
"""
import json
import os
import re
import sys
import time
import html
import ssl
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog as C  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)
UA = "Mozilla/5.0 (compatible; VisaHubBot/1.0; +https://github.com/ivanjalda/Visados)"


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


# ---------- 1. Datos de países y guías ----------
def free_movement(o, d):
    zone = C.EU + C.EEA_EXTRA + C.SWISS
    return o in zone and d in zone


def build_countries():
    origins = [{"code": c, "es": es, "en": en} for c, es, en in C.ORIGINS]
    dests = []
    for code, d in C.DESTINATIONS.items():
        links = [{"es": a, "en": b, "url": u} for a, b, u in d["links"]]
        if code in C.SCHENGEN or code in C.EU:
            links += [{"es": a, "en": b, "url": u, "eu": True} for a, b, u in C.EU_COMMON]
        dests.append({
            "code": code, "es": d["es"], "en": d["en"], "flag": d["flag"],
            "region": d["region"], "schengen": code in C.SCHENGEN,
            "routes_es": d["routes_es"], "routes_en": d["routes_en"], "links": links,
        })
    return origins, dests


def build_matrix(origins, dests):
    """Reglas estables que se pueden afirmar con seguridad.
    Lo que no es estable se remite a la herramienta oficial del destino."""
    m = {}
    for o in origins:
        for d in dests:
            oc, dc = o["code"], d["code"]
            if oc == dc:
                rule = "own"
            elif free_movement(oc, dc):
                rule = "free_movement"
            elif d["schengen"]:
                rule = "schengen_check"
            else:
                rule = "official_check"
            m[f"{oc}-{dc}"] = rule
    return m


# ---------- 2. Noticias ----------
def clean(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    return re.sub(r"\s+", " ", t).strip()


def parse_feed(raw, source, lang):
    items = []
    root = ET.fromstring(raw)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        link = (it.findtext("link") or "").strip()
        date = it.findtext("pubDate") or ""
        src = it.find("source")
        items.append({"title": title, "url": link, "date": date, "lang": lang,
                      "source": (src.text if src is not None and src.text else source)})
    for e in root.findall("a:entry", ns):
        title = clean(e.findtext("a:title", default="", namespaces=ns))
        le = e.find("a:link", ns)
        link = le.get("href") if le is not None else ""
        date = e.findtext("a:updated", default="", namespaces=ns)
        items.append({"title": title, "url": link, "date": date, "lang": lang, "source": source})
    return items


# Solo noticias de visados e inmigración: el feed de GOV.UK con «visa» trae también
# presupuestos, acuerdos comerciales o diplomacia que no ayudan al visitante.
RELEVANT = re.compile(
    r"visa|visad|immigra|inmigra|migra|residen|green card|citizenship|ciudadan|nacionalidad|"
    r"asylum|asilo|refugi|settle|deport|extranjer|uscis|\bice\b|h-1b|passport|pasaporte|"
    r"permiso de trabajo|work permit|sponsor licence|boletín de visas|visa bulletin|daca|tps\b|parole",
    re.I)


def news_date(it):
    d = it.get("date") or ""
    try:
        from email.utils import parsedate_to_datetime
        dt = parsedate_to_datetime(d) if "," in d[:5] else datetime.fromisoformat(d.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        return datetime(1970, 1, 1, tzinfo=timezone.utc)


def relevant_sorted(items):
    """Quita lo que no habla de visados o inmigración y deja lo más reciente primero."""
    keep = [it for it in items if RELEVANT.search(it.get("title", ""))]
    return sorted(keep, key=news_date, reverse=True)


def build_news():
    prev = load("news_feed.json", {"items": []})
    all_items, errors = [], []
    for source, lang, url in C.NEWS_FEEDS:
        try:
            _, raw = fetch(url)
            all_items += parse_feed(raw, source, lang)[:15]
        except Exception as ex:
            errors.append(f"{source} ({lang}): {type(ex).__name__}")
    seen, out = set(), []
    for it in relevant_sorted(all_items):
        key = it["title"].lower()[:90]
        if it["title"] and it["url"].startswith("http") and key not in seen:
            seen.add(key)
            out.append(it)
    if not out:  # sin noticias nuevas: se conserva lo anterior y se avisa
        return {"updated": prev.get("updated"), "stale": True, "errors": errors,
                "items": relevant_sorted(prev.get("items", []))}, errors
    return {"updated": NOW.isoformat(), "stale": False, "errors": errors, "items": out[:40]}, errors


# ---------- 3. Revisión diaria de enlaces ----------
def all_links(dests):
    urls = set()
    for d in dests:
        for l in d["links"]:
            urls.add(l["url"])
    for r in C.RIGHTS:
        urls.add(r["url"])
    for l in C.LEGAL_HELP:
        urls.add(l["url"])
    for _, _, u in C.TIPS:
        if u:
            urls.add(u)
    # Enlaces oficiales de Al llegar, fichas de derechos y parejas
    for fn in ("llegada.json", "derechos_bolsillo.json", "pareja.json"):
        data = load(fn, {}) or {}
        for c in (data.get("countries") or {}).values():
            for k in ("steps", "housing", "points", "do_not", "routes"):
                for it in c.get(k, []) or []:
                    if isinstance(it, dict) and str(it.get("url", "")).startswith("http"):
                        urls.add(it["url"])
            w = c.get("warning") or {}
            if str(w.get("url", "")).startswith("http"):
                urls.add(w["url"])
    return sorted(urls)


def reachable_lenient(url):
    """Algunas webs oficiales tienen certificados mal encadenados o bloquean
    servidores en la nube. Solo para comprobar que la web existe (no se envía
    ningún dato), se reintenta sin validar el certificado."""
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code if e.code in (401, 403, 405, 406, 429) else None
    except Exception:
        return None


def check(url):
    from urllib.parse import urlparse
    if urlparse(url).hostname in getattr(C, "BOT_BLOCKED", []):
        return url, "manual", True
    for attempt in range(2):
        try:
            code, _ = fetch(url, timeout=25)
            return url, code, True
        except urllib.error.HTTPError as e:
            # 401/403/405/429: la web existe pero bloquea robots; se considera viva
            if e.code in (401, 403, 405, 406, 429):
                return url, e.code, True
            last = e.code
        except Exception as e:
            last = type(e).__name__
        time.sleep(2)
    if not isinstance(last, int):
        code = reachable_lenient(url)
        if code:
            return url, code, True
    return url, last, False


def run_link_check(urls):
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(check, urls))
    broken = [{"url": u, "code": str(c)} for u, c, ok in res if not ok]
    return {"checked": len(res), "ok": len(res) - len(broken), "broken": broken,
            "date": NOW.isoformat()}


# ---------- Principal ----------
def main():
    started = time.time()
    origins, dests = build_countries()
    matrix = build_matrix(origins, dests)
    save("countries.json", {"updated": NOW.isoformat(), "verified_on": C.VERIFIED_ON,
                            "origins": origins, "destinations": dests})
    save("visa_matrix.json", {"updated": NOW.isoformat(), "pairs": len(matrix), "matrix": matrix})
    save("global_guides.json", {
        "updated": NOW.isoformat(), "verified_on": C.VERIFIED_ON,
        "tips": [{"es": a, "en": b, "url": u} for a, b, u in C.TIPS],
        "rights": C.RIGHTS, "legal_help": C.LEGAL_HELP,
    })

    news, news_err = build_news()
    save("news_feed.json", news)

    offline = os.environ.get("VISA_OFFLINE") == "1"
    links = load("link_check.json", {"checked": 0, "ok": 0, "broken": [], "date": None}) if offline \
        else run_link_check(all_links(dests))
    save("link_check.json", links)

    def eng(id_, es, en, ok, detail_es, detail_en):
        return {"id": id_, "es": es, "en": en, "ok": ok, "detail_es": detail_es, "detail_en": detail_en}

    engines = [
        eng("data", "Motor de datos y guías", "Data & guides engine", True,
            f"{len(dests)} destinos, {len(origins)} orígenes, {len(matrix)} combinaciones",
            f"{len(dests)} destinations, {len(origins)} origins, {len(matrix)} combinations"),
        eng("news", "Motor de noticias", "News engine", not news["stale"],
            f"{len(news['items'])} noticias" + (" (se mantienen las de ayer)" if news["stale"] else ""),
            f"{len(news['items'])} news" + (" (keeping yesterday's)" if news["stale"] else "")),
        eng("links", "Revisor de enlaces oficiales", "Official link checker", not links["broken"],
            f"{links['ok']}/{links['checked']} enlaces correctos",
            f"{links['ok']}/{links['checked']} links working"),
        eng("assistant", "Asistente virtual", "Virtual assistant", True,
            "Responde con la base oficial de la web", "Answers from the site's official base"),
    ]
    prev_status = load("status.json", {"history": []})
    history = (prev_status.get("history") or [])[-29:]
    history.append({"date": NOW.strftime("%Y-%m-%d"), "ok": all(e["ok"] for e in engines),
                    "news": len(news["items"]), "broken": len(links["broken"])})
    save("status.json", {
        "updated": NOW.isoformat(), "seconds": round(time.time() - started, 1),
        "engines": engines, "news_errors": news_err, "history": history,
        "totals": {"destinations": len(dests), "origins": len(origins), "pairs": len(matrix),
                   "rights": len(C.RIGHTS), "legal": len(C.LEGAL_HELP), "news": len(news["items"])},
    })
    print("OK:", json.dumps([(e["id"], e["ok"]) for e in engines]))


if __name__ == "__main__":
    main()
