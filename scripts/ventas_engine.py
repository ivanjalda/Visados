# -*- coding: utf-8 -*-
"""
Motor 8 · Ventas, suscripciones y cobros de VisaGlobo (solo librería estándar).

Cada día comprueba que el camino del dinero funciona, sin tocar Stripe ni crear nada:
  1. ¿Hay enlace de pago de Premium (data/site_config.json → premium_checkout_url)? ¿Responde?
  2. ¿Responde el servidor del bot (api_url), que recibe los avisos de pago de Stripe y activa Premium?
  3. ¿Siguen en la web los botones de alta gratis y de reserva/compra de Premium?
Escribe data/ventas.json y su línea en el panel del dueño (data/status.json).
La activación de Premium al pagar la hace cloudflare/worker.js (ruta /stripe, firma comprobada).
"""
import json
import os
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
NOW = datetime.now(timezone.utc)


def load(name, default=None):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def alive(url):
    if os.environ.get("VISA_OFFLINE") == "1":
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "VisaGloboVentas/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status < 400
    except Exception:
        return False


def main():
    cfg = load("site_config.json", {}) or {}
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    pago = cfg.get("premium_checkout_url") or ""
    api = (cfg.get("api_url") or "").rstrip("/")
    checks = {
        "boton_alta_gratis": 'id="regForm"' in html,
        "boton_premium": 'id="premiumBtn"' in html and "mailLink(\"premium\")" in html,
        "enlace_pago": bool(pago),
        "enlace_pago_responde": alive(pago) if pago else None,
        "servidor_bot": bool(api),
        "servidor_bot_responde": alive(api + "/") if api else None,
    }
    if pago and api:
        estado_es, estado_en, ok = ("Cobro activo: pago → Premium automático y aviso a Telegram",
                                    "Payments live: payment → automatic Premium and Telegram notice", checks["enlace_pago_responde"] is not False and checks["servidor_bot_responde"] is not False)
    elif pago:
        estado_es, estado_en, ok = ("Cobro activo; falta encender el servidor del bot para activar Premium solo",
                                    "Payments live; bot server needed to activate Premium automatically", checks["enlace_pago_responde"] is not False)
    else:
        estado_es, estado_en, ok = ("Reservas de Premium por correo a info@; falta tu sí al enlace de Stripe",
                                    "Premium reservations by email to info@; Stripe link pending owner approval", checks["boton_alta_gratis"] and checks["boton_premium"])
    out = {"updated": NOW.isoformat(), "estado_es": estado_es, "estado_en": estado_en, "ok": bool(ok), "checks": checks}
    with open(os.path.join(DATA, "ventas.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    st = load("status.json", {}) or {}
    eng = [e for e in st.get("engines", []) if e.get("id") != "ventas"]
    eng.append({"id": "ventas", "es": "Ventas, suscripciones y cobros", "en": "Sales, subscriptions and payments",
                "ok": bool(ok), "detail_es": estado_es, "detail_en": estado_en})
    st["engines"] = eng
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print("Ventas:", estado_es, "| ok" if ok else "| revisar")


if __name__ == "__main__":
    main()
