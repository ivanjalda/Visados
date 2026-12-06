# Bot personal de Telegram de VisaGlobo (gratis, en Cloudflare)

Qué hace:
- Cada persona que se da de alta gratis en visaglobo.com recibe **su propio enlace** de Telegram (`t.me/<bot>?start=<código>`).
- Al abrirlo, el bot le escribe **en privado** sus avisos: gratis = resumen semanal (lunes); Premium = resumen diario.
- Si la persona escribe al bot o usa el chat de la web y pide hablar con alguien, el mensaje llega al Telegram del dueño. Respondiendo a ese mensaje, la respuesta le llega a la persona.
- Al dueño le llega un aviso por cada alta nueva.
- Los datos (correo, chat, plan) se guardan solo en Cloudflare (privado), nunca en GitHub.

Lo que falta para encenderlo está en `noche/autorizaciones.md` (YARVIS): crear el bot con @BotFather y pegar 3 claves en Cloudflare. Cuando esté, poner la dirección del servidor en `data/site_config.json` → `"api_url"`.

Comando del dueño en Telegram: `/premium <código>` activa Premium a mano (hasta que exista el cobro con Stripe).
