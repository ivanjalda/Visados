# Global Visa Hub 🌍

Plataforma bilingüe (español / inglés) para personas migrantes: guías de visados y residencia con **enlaces oficiales**, derechos y leyes que las amparan, directorios de abogados y ayuda gratuita, trucos legales para agilizar trámites, comunidad, asistente virtual y alertas diarias por Telegram.

Propiedad de **Community16 LLC** (Albuquerque, Nuevo México, EE. UU.).

## Cómo funciona
- `index.html` — la web (GitHub Pages), a pantalla completa y adaptada al móvil.
- `scripts/visa_engine.py` — motor diario: datos de países, noticias y revisión de todos los enlaces oficiales. Escribe `data/status.json` (panel del dueño).
- `scripts/telegram_notifier.py` — resumen diario a Telegram en español e inglés.
- `.github/workflows/visa_update.yml` — lo lanza todo cada día de forma automática.
- `data/site_config.json` — enlaces de Telegram, redes sociales y pago Premium.

Solo librería estándar de Python. Coste de infraestructura: 0 €.

## Regla de oro
Todo se basa en fuentes oficiales. Si un dato cambia o no se puede verificar, la web lo indica y remite a la fuente oficial.
