# Aviso de salida con recurso gratuito

> Motor `cro_popup_salida` · VisaGlobo · 2026-12-10
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Sin cuenta atras, sin «ultima oportunidad» y sin descuentos: solo un recurso util.

Oferta por pagina:

| Pagina | Idioma | Texto de la oferta |
|---|---|---|
| guias/es/index.html | es | Lista de pasos de «Guías para emigrar legalmente, país por país» para guardar (gratis) |
| guias/es/espana.html | es | Lista de pasos de «Guía de visados y residencia» para guardar (gratis) |
| guias/es/estados-unidos.html | es | Lista de pasos de «Guía de visados y residencia» para guardar (gratis) |
| guias/es/alemania.html | es | Lista de pasos de «Guía de visados y residencia» para guardar (gratis) |
| guias/en/index.html | en | Step-by-step checklist for “Guides to move abroad legally, country by country” (free) |
| guias/en/spain.html | en | Step-by-step checklist for “Visa & residence guide” (free) |
| guias/en/united-states.html | en | Step-by-step checklist for “Visa & residence guide” (free) |
| guias/en/germany.html | en | Step-by-step checklist for “Visa & residence guide” (free) |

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
