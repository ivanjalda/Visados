# -*- coding: utf-8 -*-
"""
Motor 26 de VisaGlobo · Vigilante de fuentes oficiales de «Homologa tu título y tu carnet» (solo librería estándar).

Recorre todas las URL oficiales de data/homologacion.json y data/carnet.json, detecta enlaces rotos, cambios
en la página (huella del texto) y frases esperadas que ya no aparecen (p. ej. una tasa que cambió), escribe
data/homologa_report.json y avisa por Telegram (scripts/telegram_notifier.py) si hay algo que revisar.
No modifica las reglas: una persona decide qué cambiar. Con VISA_OFFLINE=1 no hace peticiones.
"""
import hashlib
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
UA = {"User-Agent": "Mozilla/5.0 (compatible; VisaGloboLinkCheck/1.0; +https://visaglobo.com)", "Accept": "text/html,application/pdf,*/*"}
NOW = datetime.now(timezone.utc)


def load(n, d=None):
    try:
        with open(os.path.join(DATA, n), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return d


def collect():
    items = {}
    hom, car = load("homologacion.json", {}) or {}, load("carnet.json", {}) or {}
    for s in hom.get("sources", []):
        items[s["url"]] = s
    for s in (car.get("spain") or {}).get("sources", []):
        items[s["url"]] = s
    for st in (car.get("us") or {}).get("states", []):
        for s in st.get("sources", []):
            items[s["url"]] = s
        items.setdefault(st["url"], {"id": "us_" + st["abbr"].lower(), "url": st["url"], "status": "verify"})
        if st.get("foreign_url"):
            items.setdefault(st["foreign_url"], {"id": "us_" + st["abbr"].lower() + "_f", "url": st["foreign_url"], "status": "verify"})
    for k in ("apply_url",):
        for d in (hom.get("destinations") or {}).values():
            for t in d["tracks"]:
                items.setdefault(t[k], {"id": "apply_" + d["code"] + "_" + t["id"], "url": t[k], "status": "verify"})
    for o in hom.get("origins", []):
        u = o["apostille"].get("authority_url")
        if u:
            items.setdefault(u, {"id": "hcch_" + o["code"], "url": u, "status": "verify"})
    return items


def fetch(url):
    if os.environ.get("VISA_OFFLINE") == "1":
        return None, "offline", ""
    last = ("error", 0, "")
    for _ in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                raw = r.read(1_500_000)
                ctype = r.headers.get("Content-Type", "")
                txt = raw.decode("utf-8", "replace") if "pdf" not in ctype else ""
                return r.status, "ok", txt
        except urllib.error.HTTPError as e:
            last = (e.code, "http", "")
            if e.code in (401, 403, 429):  # bloqueo anti-bots: no es un enlace roto
                return e.code, "blocked", ""
        except Exception as e:
            last = (type(e).__name__, "error", "")
    return last[0], last[1], last[2]


def clean(html):
    html = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def alert(text):
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_ADMIN_CHAT")
    if not (token and chat):
        print("Homologa: sin TELEGRAM_BOT_TOKEN/TELEGRAM_ADMIN_CHAT, no se avisa por Telegram.")
        return
    try:
        import telegram_notifier as T
        T.send(token, chat, T.esc(text))
    except Exception as e:
        print("Homologa: Telegram no disponible:", type(e).__name__)


def main():
    items = collect()
    prev = load("homologa_report.json", {}) or {}
    prev_fp = prev.get("fingerprints", {})
    res, fps, broken, changed, missing = [], {}, [], [], []
    for url, s in sorted(items.items()):
        code, kind, html = fetch(url)
        text = clean(html) if html else ""
        fp = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16] if text else None
        row = {"id": s.get("id"), "url": url, "status": s.get("status"), "http": code, "result": kind}
        if kind in ("http", "error"):
            broken.append({"id": s.get("id"), "url": url, "http": code})
        if fp:
            fps[url] = fp
            if url in prev_fp and prev_fp[url] != fp and s.get("status") == "verified":
                changed.append({"id": s.get("id"), "url": url})
        if text and s.get("expect"):
            lost = [e for e in s["expect"] if e.lower() not in text.lower()]
            if lost:
                row["missing_expected"] = lost
                missing.append({"id": s.get("id"), "url": url, "missing": lost})
        res.append(row)
    keep = {u: prev_fp[u] for u in prev_fp if u not in fps}
    keep.update(fps)
    rep = {"checked": NOW.strftime("%Y-%m-%d"), "total": len(items), "broken_count": len(broken), "broken": broken,
           "changed_count": len(changed), "changed": changed, "missing_expected": missing, "results": res, "fingerprints": keep}
    with open(os.path.join(DATA, "homologa_report.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(f"Homologa check: {len(items)} URL · rotas {len(broken)} · cambiadas {len(changed)} · frases perdidas {len(missing)}")
    if os.environ.get("VISA_OFFLINE") == "1":
        return
    if broken or changed or missing:
        lines = [f"VisaGlobo · Homologa: revisar fuentes oficiales ({NOW:%Y-%m-%d})",
                 f"URL: {len(items)} · rotas: {len(broken)} · página cambiada: {len(changed)} · dato esperado ausente: {len(missing)}"]
        for x in (missing + changed + broken)[:12]:
            lines.append("- " + x["id"] + " " + x["url"])
        lines.append("Detalle: data/homologa_report.json")
        alert("\n".join(lines))


if __name__ == "__main__":
    main()
