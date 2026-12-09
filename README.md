# VisaGlobo 🌍 — visaglobo.com

Ayuda directa, en español e inglés, para quien emigra **legalmente** a cualquier país y no sabe por dónde empezar.
Propiedad de **Community16 LLC** (Albuquerque, Nuevo México, EE. UU.). Contacto: info@visaglobo.com · Redes: social@visaglobo.com.

## Qué ofrece
- **Guías por país** y buscador «Soy de… quiero ir a…» con vías legales y enlaces oficiales.
- **Al llegar**: qué documentos sacar en cada país (por ejemplo, el número de la Seguridad Social en EE. UU. o el NIE y el padrón en España) y dónde pedir ayuda para dormir los primeros días.
- **Fichas de bolsillo de derechos** si te para la policía o inmigración (para guardar en el móvil o imprimir).
- **Parejas reales**: vías oficiales para vivir juntos. Nada de matrimonios por papeles.
- **Abogados y ayuda gratuita** (directorios oficiales) y **asesor con conversación real** solo con abogados o representantes acreditados.
- **Homologa tu título y tu carnet de conducir** (ES/EN, `#homologa`): guía «de país X a país Y» (EE. UU., España, Canadá, Reino Unido, México, Alemania, Australia y reglas de la UE), canje del carnet en España (DGT) y carnet extranjero por estado de EE. UU. Cada regla lleva su fuente oficial y la fecha de revisión; lo no confirmado dice «verificar con la fuente oficial».
- **Comunidad por países** para suscriptores.
- **Plan gratis** (alta con correo, Telegram personal con resumen semanal) y **Premium** (avisos diarios de tus países favoritos).
- **Chat de atención** en la web: responde solo y, si hace falta, pasa la duda a una persona por Telegram.

## Cómo funciona (todo automático, coste 0 €)
- `index.html` — la web (GitHub Pages), a todo lo ancho, móvil y ordenador.
- `scripts/visa_engine.py` — datos, noticias y revisión diaria de todos los enlaces oficiales.
- `scripts/improve_engine.py` — mejora diaria: páginas nuevas de rutas y de noticias, revisión de calidad y puntuación.
- `scripts/growth_engine.py` — escaparate para Google y Bing (páginas por país y sección, mapa del sitio, aviso a Bing) y publicación diaria para redes.
- `scripts/homologa_engine.py` — páginas SEO de «Homologa tu título y tu carnet» a partir de `data/homologacion.json` y `data/carnet.json`.
- `scripts/homologa_check.py` + `.github/workflows/homologa_check.yml` — cada lunes revisa todas las URL oficiales de esos datos (enlaces rotos, páginas que cambian, tasas que ya no coinciden), guarda `data/homologa_report.json` y avisa por Telegram.
- `scripts/maintenance_engine.py` — detecta y repara fallos (archivos dañados, enlaces caídos, páginas que faltan).
- `cloudflare/worker.js` — bot de Telegram personal por suscriptor, altas y soporte. Los datos de usuarios solo en Cloudflare (privado), nunca aquí.
- `yarvis/director.py` — informa a YARVIS del estado del negocio cada 3 horas.

## Regla de oro
Solo vías legales y fuentes oficiales con fecha de comprobación. Si un dato cambia o no se puede verificar, la web lo dice y remite a la fuente oficial.
