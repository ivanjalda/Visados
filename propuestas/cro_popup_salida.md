# Aviso de salida con recurso gratuito

> Motor `cro_popup_salida` · VisaGlobo · 2026-12-17
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Sin cuenta atras, sin «ultima oportunidad» y sin descuentos: solo un recurso util.

Oferta por pagina:

| Pagina | Idioma | Texto de la oferta |
|---|---|---|
| guias/es/index.html | es | Lista de pasos de «Guías para emigrar legalmente, país por país» para guardar (gratis) |
| guias/es/boletin-de-visas-estados-unidos.html | es | Lista de pasos de «Boletín de visas de EE. UU. de diciembre de 2026» para guardar (gratis) |
| guias/es/cambios-oficiales-de-inmigracion.html | es | Lista de pasos de «Cambios oficiales de inmigración en EE. UU. y España (últimos 90 días)» para guardar (gratis) |
| guias/es/tps-estados-unidos-por-pais.html | es | Lista de pasos de «TPS en EE. UU. por país» para guardar (gratis) |
| guias/en/index.html | en | Step-by-step checklist for “Guides to move abroad legally, country by country” (free) |
| guias/en/us-visa-bulletin.html | en | Step-by-step checklist for “US Visa Bulletin for December 2026” (free) |
| guias/en/official-immigration-changes.html | en | Step-by-step checklist for “Official immigration changes in the US and Spain (last 90 days)” (free) |
| guias/en/tps-united-states-by-country.html | en | Step-by-step checklist for “US TPS by country” (free) |

Codigo base (sustituir {OFERTA} por el texto de la pagina):

```html
<div id="salida" role="dialog" aria-modal="true" aria-labelledby="salida-t" hidden style="position:fixed;inset:0;background:#0009;display:flex;align-items:center;justify-content:center;z-index:9999">
  <div style="background:#fff;color:#111;padding:24px;border-radius:12px;width:min(92vw,420px)">
    <p id="salida-t"><strong>{OFERTA}</strong></p>
    <p><a href="https://visaglobo.com/?lang=es#planes">Guia gratuita</a></p>
    <button type="button" id="salida-x">Cerrar</button>
  </div>
</div>
<script>
(function(){var d=document.getElementById('salida'),k='salida_vista';if(sessionStorage.getItem(k)||matchMedia('(pointer:coarse)').matches)return;
function m(){d.hidden=false;sessionStorage.setItem(k,1);document.getElementById('salida-x').focus();}
document.addEventListener('mouseout',function(e){if(e.clientY<=0&&!e.relatedTarget)m();});
function c(){d.hidden=true;}document.getElementById('salida-x').onclick=c;document.addEventListener('keydown',function(e){if(e.key==='Escape')c();});})();
</script>
```

> Borrador informativo: VisaGlobo no ofrece asesoria legal; comprobar siempre la fuente oficial antes de publicar.

— Puente, Jefe de conversion de VisaGlobo
