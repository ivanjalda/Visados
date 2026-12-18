# -*- coding: utf-8 -*-
"""
Páginas legales propias de VisaGlobo (ES/EN) a partir de data/site_config.json:
privacidad.html / privacy.html, condiciones.html / terms.html y cookies.html / cookie-policy.html.
Se regeneran en cada pasada diaria para que los datos de la empresa estén siempre al día.
El mismo texto que la sección «Legal» de la portada, más condiciones de uso y política de cookies.
"""
import html
import json
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "data", "site_config.json"), encoding="utf-8"))
SITE = (CFG.get("site_url") or "https://visaglobo.com/").rstrip("/") + "/"
YEAR = datetime.now(timezone.utc).year
FECHA = {"es": "10 de diciembre de 2026", "en": "December 10, 2026"}


def h(t):
    return html.escape(str(t or ""), quote=True)


CO, ADDR, MAIL = h(CFG.get("company")), h(CFG.get("company_address")), h(CFG.get("contact_email"))
REG = {"es": h(CFG.get("company_state_es")), "en": h(CFG.get("company_state_en"))}
PHONE = h(CFG.get("company_phone"))
M = f'<a href="mailto:{MAIL}">{MAIL}</a>'

PAGES = {
    "privacidad": {"es": "privacidad.html", "en": "privacy.html"},
    "condiciones": {"es": "condiciones.html", "en": "terms.html"},
    "cookies": {"es": "cookies.html", "en": "cookie-policy.html"},
}
TITLES = {
    "privacidad": {"es": "Política de privacidad", "en": "Privacy policy"},
    "condiciones": {"es": "Condiciones de uso y aviso legal", "en": "Terms of use and legal notice"},
    "cookies": {"es": "Política de cookies", "en": "Cookie policy"},
}

BODY = {
    "privacidad": {
        "es": f"""<p>Responsable: {CO}, {ADDR}. Contacto: {M}.</p>
<h2>Qué datos tratamos</h2><p>Si creas tu espacio, tu nombre, correo, favoritos y preferencias se guardan en tu propio navegador. Si te suscribes a Premium, el pago lo gestiona Stripe; nunca vemos tus datos de tarjeta. Si confirmas tu alta o reservas Premium por correo, guardamos tu nombre, tu correo y tu ruta solo para enviarte lo que pediste; puedes pedir que lo borremos cuando quieras. Para medir visitas usamos Cloudflare Web Analytics, que no usa cookies ni rastrea a personas. Además, solo si pulsas «Aceptar» en el aviso de medición, registramos eventos anónimos de esta web (página vista, registro, clic en Premium) sin IP guardada, sin datos personales y sin terceros.</p>
<h2>Para qué</h2><p>Para mostrarte tu espacio, enviarte los avisos que pidas y mejorar la web. No vendemos datos a terceros.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, corrección o borrado de tus datos escribiendo a {M}. También puedes borrarlos tú mismo pulsando «Salir» en Mi espacio.</p>
<h2>Datos sensibles</h2><p>Nunca te pediremos tu situación migratoria, pasaporte ni documentos de identidad. No los compartas en la web ni en la comunidad.</p>
<h2>Menores</h2><p>VisaGlobo está pensada para personas mayores de 18 años. No recogemos a sabiendas datos de menores; si eres madre, padre o tutor y crees que un menor nos ha dado datos, escríbenos a {M} y los borramos.</p>
<h2>Transferencias internacionales</h2><p>{CO} es una empresa de EE. UU. y algunos proveedores que usamos (Stripe para los pagos, Cloudflare para la web y la medición sin cookies, Google Fonts para las letras) tratan datos en EE. UU. u otros países. Cuando vives en la Unión Europea, esas transferencias se hacen con las garantías que ofrecen esos proveedores: cláusulas contractuales tipo aprobadas por la Comisión Europea o el Marco de Privacidad de Datos UE-EE. UU.</p>
<h2>Cuánto tiempo guardamos los datos</h2><p>Lo que está en tu navegador lo controlas tú. Lo que nos envías por correo lo guardamos mientras sea necesario para atenderte o hasta que pidas que lo borremos.</p>""",
        "en": f"""<p>Controller: {CO}, {ADDR}. Contact: {M}.</p>
<h2>What data we process</h2><p>If you create your space, your name, email, favourites and preferences are stored in your own browser. If you subscribe to Premium, payment is handled by Stripe; we never see your card details. If you confirm your sign-up or reserve Premium by email, we keep your name, email and route only to send you what you asked for; you can ask us to delete it at any time. We use Cloudflare Web Analytics, which uses no cookies and does not track individuals. In addition, only if you press "Accept" on the measurement notice, we record anonymous events on this site (page view, sign-up, Premium click) with no stored IP, no personal data and no third parties.</p>
<h2>Why</h2><p>To show your space, send the alerts you request and improve the site. We do not sell data.</p>
<h2>Your rights</h2><p>You can request access, correction or deletion by writing to {M}, or delete it yourself by tapping "Log out" in My space.</p>
<h2>Sensitive data</h2><p>We will never ask for your immigration status, passport or ID documents. Do not share them on the site or in the community.</p>
<h2>Children</h2><p>VisaGlobo is intended for people aged 18 or over. We do not knowingly collect data from minors; if you are a parent or guardian and believe a minor has given us data, write to {M} and we will delete it.</p>
<h2>International transfers</h2><p>{CO} is a US company and some providers we use (Stripe for payments, Cloudflare for hosting and cookie-free measurement, Google Fonts for typefaces) process data in the US or other countries. If you live in the European Union, these transfers rely on the safeguards those providers offer: European Commission standard contractual clauses or the EU-US Data Privacy Framework.</p>
<h2>How long we keep data</h2><p>What is stored in your browser is under your control. What you send us by email is kept as long as needed to help you or until you ask us to delete it.</p>""",
    },
    "condiciones": {
        "es": f"""<p>Titular: {CO}. {REG['es']}. Domicilio: {ADDR}. Teléfono: {PHONE}. Contacto: {M}.</p>
<h2>Qué es VisaGlobo</h2><p>VisaGlobo ofrece información general recopilada de fuentes oficiales y enlaces a organismos públicos. <b>No es un despacho de abogados, no tramita visados y no es asesoría legal</b>: no sustituye el consejo de un abogado colegiado o de un representante acreditado. La normativa migratoria cambia: la fuente oficial siempre prevalece.</p>
<h2>Uso de la web</h2><p>Puedes usar la web y el plan gratis sin pagar nada. Te comprometes a no publicar datos personales de terceros, a no ofrecer ni pedir visados a cambio de dinero y a respetar las normas de la comunidad. VisaGlobo solo informa de vías legales: nunca ayuda con matrimonios de conveniencia ni con trucos para saltarse la ley.</p>
<h2>Plan Premium</h2><p>Premium es una suscripción opcional. El precio y la periodicidad se muestran antes de pagar; el cobro lo gestiona Stripe. Puedes cancelar cuando quieras y conservas el acceso hasta el final del periodo pagado.</p>
<h2>Reembolsos</h2><p>Si te cobramos por error o dos veces, te devolvemos ese importe. Si vives en la Unión Europea, tienes derecho a desistir en los 14 días siguientes a la contratación, salvo que hayas pedido empezar a usar Premium antes y aceptado perder ese derecho. Para cualquier reembolso escribe a {M} con el correo que usaste al pagar; el dinero vuelve al mismo medio de pago a través de Stripe.</p>
<h2>Responsabilidad</h2><p>Revisamos los enlaces oficiales cada día, pero no respondemos de cambios en webs de terceros. Nadie puede garantizar la concesión de un visado: la decisión es siempre de la autoridad competente.</p>
<h2>Propiedad</h2><p>Diseño y textos propios © {YEAR} {CO}. Los textos oficiales enlazados pertenecen a sus organismos.</p>""",
        "en": f"""<p>Owner: {CO}. {REG['en']}. Address: {ADDR}. Phone: {PHONE}. Contact: {M}.</p>
<h2>What VisaGlobo is</h2><p>VisaGlobo provides general information gathered from official sources and links to public bodies. <b>It is not a law firm, does not process visas and is not legal advice</b>: it is not a substitute for a licensed attorney or accredited representative. Immigration rules change: the official source always prevails.</p>
<h2>Using the site</h2><p>You can use the site and the free plan at no cost. You agree not to post other people's personal data, not to offer or request visas for money, and to follow the community rules. VisaGlobo only covers legal routes: it never helps with sham marriages or ways around the law.</p>
<h2>Premium plan</h2><p>Premium is an optional subscription. Price and billing period are shown before you pay; payment is handled by Stripe. You can cancel at any time and keep access until the end of the paid period.</p>
<h2>Refunds</h2><p>If we charge you by mistake or twice, we refund that amount. If you live in the European Union, you may withdraw within 14 days of subscribing, unless you asked to start using Premium earlier and accepted losing that right. For any refund write to {M} from the email you used to pay; the money goes back to the same payment method through Stripe.</p>
<h2>Liability</h2><p>We check official links daily but are not responsible for changes on third-party sites. Nobody can guarantee a visa: the decision always belongs to the competent authority.</p>
<h2>Ownership</h2><p>Original design and texts © {YEAR} {CO}. Linked official texts belong to their agencies.</p>""",
    },
    "cookies": {
        "es": f"""<p><b>VisaGlobo no usa cookies propias de publicidad ni de seguimiento.</b></p>
<h2>Qué guardamos en tu navegador</h2><p>Con el almacenamiento local de tu navegador (no son cookies que viajen a nuestros servidores) guardamos solo: tu idioma, tu espacio (nombre, favoritos y plan de llegada, si lo creas) y tu respuesta al aviso de medición. Lo borras pulsando «Salir» en Mi espacio o borrando los datos del sitio en tu navegador.</p>
<h2>Medición de visitas</h2><p>Cloudflare Web Analytics cuenta visitas sin cookies y sin identificar a nadie. La medición de eventos anónimos solo se activa si pulsas «Aceptar».</p>
<h2>Servicios de terceros</h2><p>Las letras se cargan desde Google Fonts. Si pagas Premium, el pago se hace en la página de Stripe, que tiene su propia política de cookies. Los enlaces a organismos oficiales abren sus webs, con sus propias políticas.</p>
<h2>Contacto</h2><p>Dudas: {M}.</p>""",
        "en": f"""<p><b>VisaGlobo does not use its own advertising or tracking cookies.</b></p>
<h2>What we store in your browser</h2><p>Using your browser's local storage (not cookies sent to our servers) we keep only: your language, your space (name, favourites and arrival plan, if you create it) and your answer to the measurement notice. Delete it by tapping "Log out" in My space or clearing site data in your browser.</p>
<h2>Visit measurement</h2><p>Cloudflare Web Analytics counts visits without cookies and without identifying anyone. Anonymous event measurement only turns on if you press "Accept".</p>
<h2>Third-party services</h2><p>Fonts load from Google Fonts. If you pay for Premium, payment happens on Stripe's page, which has its own cookie policy. Links to official agencies open their sites, with their own policies.</p>
<h2>Contact</h2><p>Questions: {M}.</p>""",
    },
}

CSS = """:root{--bg:#0b1118;--card:#131f2c;--line:#1f3042;--txt:#e7eef6;--mut:#8ea3b8;--acc:#2ee6a6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 Inter,system-ui,sans-serif}
a{color:var(--acc)}.w{width:100%;max-width:none;margin:0 auto;padding:0 clamp(16px,3vw,48px)}p,li{max-width:110ch}header,footer{border-bottom:1px solid var(--line);padding:14px 0}
footer{border-top:1px solid var(--line);border-bottom:0;margin-top:40px;color:var(--mut);font-size:14px}.b{display:flex;gap:10px;align-items:center;color:var(--txt);text-decoration:none;font-weight:800}
.b img{width:30px}main{padding:24px 0}h1{font-size:clamp(28px,4vw,40px);margin:8px 0}h2{font-size:20px;margin:26px 0 6px}.n{color:var(--mut);font-size:14px}
nav.l a{margin-right:16px}
.cta{background:var(--card);border:1px solid var(--acc);border-radius:14px;padding:18px 20px;margin-top:32px;max-width:110ch}.cta p{margin:6px 0 14px;color:var(--mut)}
.btn{display:inline-block;background:var(--acc);color:#04140d;font-weight:800;text-decoration:none;border-radius:10px;padding:10px 16px;margin:4px 8px 4px 0}.btn.s{background:transparent;color:var(--acc);border:1px solid var(--acc)}"""


# Llamada a la acción al final de cada página legal (motor cro_cta_paginas: quien lee las condiciones o la
# privacidad suele estar decidiendo si confía; se le deja el siguiente paso a mano, sin urgencia ni precios).
CTA = {
    "es": ('<div class="cta"><b>¿Empiezas tu plan para emigrar?</b><p>Crea tu espacio gratis: guarda tu ruta, '
           'sigue tu plan de llegada y recibe avisos gratis cuando cambie algo oficial que te afecte. '
           'Sin tarjeta y sin pedirte documentos.</p><a class="btn" href="./?lang=es#cuenta">Crear mi espacio gratis</a> '
           '<a class="btn s" href="./?lang=es#planes">Ver planes gratis y Premium</a></div>'),
    "en": ('<div class="cta"><b>Starting your plan to move abroad?</b><p>Create your free space: save your route, '
           'follow your arrival plan and get free alerts when an official change affects you. '
           'No card and no documents needed.</p><a class="btn" href="./?lang=en#cuenta">Create my free space</a> '
           '<a class="btn s" href="./?lang=en#planes">See free and Premium plans</a></div>'),
}


def page(kind, lang):
    other = "en" if lang == "es" else "es"
    me, alt = PAGES[kind][lang], PAGES[kind][other]
    t = TITLES[kind][lang]
    links = " ".join(f'<a href="{PAGES[k][lang]}">{TITLES[k][lang]}</a>' for k in PAGES)
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} | VisaGlobo</title><meta name="description" content="{t} de VisaGlobo, de {CO}: qué datos tratamos, condiciones de uso y cookies.">
<link rel="canonical" href="{SITE}{me}"><link rel="alternate" hreflang="{lang}" href="{SITE}{me}"><link rel="alternate" hreflang="{other}" href="{SITE}{alt}">
<link rel="icon" href="logo.svg"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header><div class="w"><a class="b" href="./?lang={lang}"><img src="logo.svg" alt="VisaGlobo">VisaGlobo</a></div></header>
<main class="w"><h1>{t}</h1><p class="n">{'Última actualización' if lang == 'es' else 'Last updated'}: {FECHA[lang]} · <a href="{alt}">{'English' if lang == 'es' else 'Español'}</a></p>
{BODY[kind][lang]}
{CTA[lang]}
<nav class="l" style="margin-top:30px">{links}</nav></main>
<footer><div class="w">© {YEAR} {CO} · {ADDR} · {M}</div></footer></body></html>"""


def main():
    n = 0
    for kind in PAGES:
        for lang in ("es", "en"):
            with open(os.path.join(ROOT, PAGES[kind][lang]), "w", encoding="utf-8") as f:
                f.write(page(kind, lang))
            n += 1
    print("Páginas legales:", n)


if __name__ == "__main__":
    main()
