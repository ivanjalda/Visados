# -*- coding: utf-8 -*-
"""
Envía el resumen diario a Telegram (español e inglés).
Necesita estos secretos en GitHub (Settings > Secrets and variables > Actions):
  TELEGRAM_BOT_TOKEN   -> token del bot
  TELEGRAM_CHAT_ES     -> canal o grupo en español (ej. @mi_canal)
  TELEGRAM_CHAT_EN     -> canal o grupo en inglés (opcional)
  TELEGRAM_ADMIN_CHAT  -> chat privado del dueño para avisos de fallos (opcional)
Si faltan, el script lo indica y termina sin error (la web sigue funcionando).
"""
import json
import os
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://ivanjalda.github.io/Visados/")


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def send(token, chat, text):
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "parse_mode": "HTML",
                                   "disable_web_page_preview": "true"}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=data)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status == 200


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(lang):
    news = load("news_feed.json").get("items", [])
    mine = [n for n in news if n.get("lang") == lang][:6] or news[:6]
    if lang == "es":
        head = "🌍 <b>Resumen diario de visados e inmigración</b>\n"
        foot = f"\n🔎 Guías oficiales y buscador por país:\n{SITE}?lang=es"
    else:
        head = "🌍 <b>Daily visa & immigration briefing</b>\n"
        foot = f"\n🔎 Official guides and country finder:\n{SITE}?lang=en"
    lines = [head]
    for n in mine:
        lines.append(f"• <a href=\"{esc(n['url'])}\">{esc(n['title'][:160])}</a> — <i>{esc(n.get('source',''))}</i>")
    return "\n".join(lines) + "\n" + foot


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        print("Telegram: falta TELEGRAM_BOT_TOKEN, no se envía nada todavía.")
        return
    sent = []
    for lang, var in (("es", "TELEGRAM_CHAT_ES"), ("en", "TELEGRAM_CHAT_EN")):
        chat = os.environ.get(var)
        if chat:
            sent.append((lang, send(token, chat, build(lang))))
    admin = os.environ.get("TELEGRAM_ADMIN_CHAT")
    if admin:
        st = load("status.json")
        bad = [e["es"] for e in st["engines"] if not e["ok"]]
        msg = "✅ Visados: todos los motores funcionan." if not bad else \
              "⚠️ Visados: revisar → " + ", ".join(bad)
        send(token, admin, msg)
    print("Telegram enviado:", sent)


if __name__ == "__main__":
    main()
