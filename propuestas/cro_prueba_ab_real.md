# Plan de pruebas A/B

> Motor `cro_prueba_ab_real` · VisaGlobo · 2026-12-10
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Estado de la medicion: **sin datos todavia (la analitica propia no esta activa)**.

Regla de decision: no elegir ganador con menos de 400 visitas por variante ni antes de 14 dias; solo se cambia el titular si la variante B mejora la tasa de clics en la conversion de forma estable.

| Experimento | Pagina | Idioma | A (actual) | B (variante) |
|---|---|---|---|---|
| ab-es-guias-es-index-html | guias/es/index.html | es | Guías para emigrar legalmente, país por país | Guías para emigrar legalmente, país por país: lo esencial, p |
| ab-es-guias-es-espana-html | guias/es/espana.html | es | 🇪🇸 España | 🇪🇸 España: lo esencial, paso a paso |
| ab-es-guias-es-estados-unidos-html | guias/es/estados-unidos.html | es | 🇺🇸 Estados Unidos | 🇺🇸 Estados Unidos: lo esencial, paso a paso |
| ab-en-guias-en-index-html | guias/en/index.html | en | Guides to move abroad legally, country by country | Guides to move abroad legally, country by country: the essen |
| ab-en-guias-en-spain-html | guias/en/spain.html | en | 🇪🇸 Spain | 🇪🇸 Spain: the essentials, step by step |
| ab-en-guias-en-united-states-html | guias/en/united-states.html | en | 🇺🇸 United States | 🇺🇸 United States: the essentials, step by step |

```js
// reparto estable por navegador (sin cookies de seguimiento): A o B segun un numero guardado en localStorage
var v=localStorage.getItem('ab_v')||(Math.random()<.5?'A':'B');localStorage.setItem('ab_v',v);
if(v==='B'){var h=document.querySelector('h1');if(h)h.textContent=window.AB_TITULAR_B;}
// al hacer clic en el boton de conversion: registrar {experimento, variante} en la analitica propia con consentimiento
```

> Borrador informativo: VisaGlobo no ofrece asesoria legal; comprobar siempre la fuente oficial antes de publicar.

— Puente, Jefe de conversion de VisaGlobo
