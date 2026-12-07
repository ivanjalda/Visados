# -*- coding: utf-8 -*-
"""
Publicador diario de VisaGlobo con veto del dueño (solo librería estándar).

Regla del dueño «auto con veto»:
  1. Cada día toma la publicación de hoy de social/cola.json (ya revisada por el motor).
  2. Avisa al Telegram del dueño con el texto, la imagen y el botón «🚫 No publicar».
  3. Si en 2 horas no lo pulsa, la publica sola en las redes conectadas.

Funciona solo cuando existen las claves (secretos de GitHub). Sin ellas no hace nada y lo dice:
  VISAGLOBO_BOT_TOKEN  bot de VisaGlobo (para el aviso con botón)
  OWNER_CHAT_ID        chat del dueño
  VETO_API             dirección del servidor del bot (cloudflare/worker.js), que guarda los «No publicar»
  META_PAGE_ID / META_PAGE_TOKEN   página de Facebook (token de página que no caduca)
  IG_USER_ID                       cuenta de Instagram profesional unida a esa página
Pinterest publica solo desde https://visaglobo.com/feed.xml (no necesita clave aquí).
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLA = os.path.join(ROOT, "social", "cola.json")
SITE = "https://visaglobo.com/"
VETO_HORAS = 2
E = os.environ.get


def post(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode())
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"{}")


def get(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read() or b"{}")


def main(dry=False):
    if not os.path.exists(COLA):
        print("Sin cola de publicaciones.")
        return 0
    cola = json.load(open(COLA, encoding="utf-8"))
    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    try:
        from viralidad_engine import elegir_post
        item = elegir_post(cola, hoy)
    except Exception as ex:
        print("Viralidad no disponible, se sigue el calendario:", ex)
        item = next((p for p in cola.get("posts", []) if p["date"] == hoy), None)
    if not item:
        print("No hay publicación para hoy.")
        return 0
    have_bot = all(E(k) for k in ("VISAGLOBO_BOT_TOKEN", "OWNER_CHAT_ID", "VETO_API"))
    have_meta = all(E(k) for k in ("META_PAGE_ID", "META_PAGE_TOKEN"))
    if dry or not have_bot:
        print("Modo seco (faltan claves del bot):", item["id"], "|", item["caption_es"][:80].replace("\n", " "))
        return 0
    token = E("VISAGLOBO_BOT_TOKEN")
    estado = item.setdefault("estado", {})
    # 1) Aviso con botón, una sola vez
    if not estado.get("avisado"):
        txt = ("📣 VisaGlobo · publicación de hoy (ES/EN)\n\n" + item["caption_es"][:900] +
               f"\n\n⏰ Se publica sola en {VETO_HORAS} h si no pulsas «🚫 No publicar».")
        post(f"https://api.telegram.org/bot{token}/sendPhoto", {
            "chat_id": E("OWNER_CHAT_ID"), "photo": SITE + item["image_es"], "caption": txt[:1020],
            "reply_markup": json.dumps({"inline_keyboard": [[{"text": "🚫 No publicar", "callback_data": "nv:" + item["id"]}]]})})
        estado["avisado"] = time.time()
        json.dump(cola, open(COLA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("Aviso enviado; se publica en", VETO_HORAS, "h si no hay veto.")
        return 0
    if estado.get("publicado") or estado.get("vetado"):
        return 0
    if time.time() - estado["avisado"] < VETO_HORAS * 3600:
        print("Esperando el plazo de veto.")
        return 0
    # 2) ¿Lo ha vetado el dueño?
    try:
        if get(E("VETO_API").rstrip("/") + "/api/veto?id=" + urllib.parse.quote(item["id"])).get("veto"):
            estado["vetado"] = True
            json.dump(cola, open(COLA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print("Vetada por el dueño: no se publica.")
            return 0
    except Exception as ex:
        print("No se pudo comprobar el veto; por seguridad no se publica hoy:", ex)
        return 0
    # 3) Publicar en las redes conectadas
    hechos = []
    if have_meta:
        pg, tk = E("META_PAGE_ID"), E("META_PAGE_TOKEN")
        r_fb = post(f"https://graph.facebook.com/v21.0/{pg}/photos",
             {"url": SITE + item["image_es"], "caption": item["caption_es"], "access_token": tk})
        hechos.append("Facebook")
        estado["fb_id"] = r_fb.get("post_id") or r_fb.get("id")
        if E("IG_USER_ID"):
            c = post(f"https://graph.facebook.com/v21.0/{E('IG_USER_ID')}/media",
                     {"image_url": SITE + item["image_es"], "caption": item["caption_es"][:2100], "access_token": tk})
            if c.get("id"):
                r_ig = post(f"https://graph.facebook.com/v21.0/{E('IG_USER_ID')}/media_publish",
                     {"creation_id": c["id"], "access_token": tk})
                hechos.append("Instagram")
                estado["ig_id"] = r_ig.get("id")
    estado["publicado"] = time.time()
    estado["redes"] = hechos
    json.dump(cola, open(COLA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    post(f"https://api.telegram.org/bot{token}/sendMessage",
         {"chat_id": E("OWNER_CHAT_ID"), "text": "✅ VisaGlobo publicado en: " + (", ".join(hechos) or "Pinterest (desde el canal)")})
    print("Publicado en:", hechos)
    return 0


if __name__ == "__main__":
    sys.exit(main(dry="--seco" in sys.argv))
