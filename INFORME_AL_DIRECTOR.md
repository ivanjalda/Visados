# Informe diario al Director — VisaGlobo

**Fecha:** 2026-12-17 · **De:** equipo Meridiano · **Para:** ALTAIR (Direccion de Producto, Contenido y Portafolio) → SIRIUS (CEO) → dueno
**Motores:** 152 reales (29 existentes + 51 de la ola 80 + 72 de la ola 150; 93 de los nuevos son de ventas) · detalle en `MOTORES.md`

## 1. Ventas y clientes nuevos
- premium registrados: **sin dato todavia**
- enlace de pago activo: **False**
- noticias en el feed: **36**
- paginas publicadas: **1349** (+26 vs ayer)
- Premium solo por reserva por correo; el enlace de pago de Stripe espera tu aprobacion (no se toca desde los motores).

## 2. Cinco acciones principales para ALTAIR
1. Pegar los bloques «sigue con tu plan» en las paginas mas visitadas _(motor cro_cross_sell_guias)_
2. Poner una llamada a la accion a mitad de 1 guias largas _(motor cro_cta_mitad_pagina)_
3. Anadir llamada a la accion en condiciones.html _(motor cro_cta_paginas)_
4. Preparar contenido para Despues de Navidad: nuevos objetivos de ano (2026-12-26) _(motor cro_estacional)_
5. Revisar el aviso de salida propuesto (propuestas/cro_popup_salida.md) _(motor cro_popup_salida)_

## 3. Aplicado hoy en la web (solo cambios seguros que pasaron la puerta de calidad)
- Archivos cambiados: **321**; revertidos por la puerta de calidad: **0**
  - seo_migas_schema: 120
  - seo_og: 10
  - seo_titulos_arreglo: 31
  - seo_twitter_cards: 120
  - seo_x_default: 120
- Precios, pagos, Stripe, descuentos, correos a clientes y publicaciones en redes: **no se tocan**; solo propuestas.

## 4. Propuestas y borradores pendientes de revision (79)
Estan en `propuestas/`: apr_ranking_ventas, aprendizaje, calidad_fuentes_web, calidad_imagenes_dimensiones, captacion_afiliacion_lista, captacion_colaboradores, captacion_digital_pr_datos, captacion_directorios, captacion_universidades, checklists, com_nps, com_resenas, com_respuestas_resenas, com_telegram_bienvenida, contenido_actualizacion, contenido_legibilidad, contenido_resumen_arriba, cro_captura_email_cobertura, cro_checkout_friccion, cro_confianza_bloque, cro_cross_sell_guias, cro_cta_flotante_movil, cro_cta_mitad_pagina, cro_estacional, cro_faq_objeciones ...
Todo lo que redacte una IA de respaldo lo revisa Claude antes de publicarse.

## 5. Necesita al dueno
- Aprobar o no el enlace de pago de Stripe de Premium (hoy solo hay reservas por correo).
- Servidor de analitica sin direccion: sin visitas medidas no se pueden puntuar bien las paginas.
- Anadir al menos una clave de IA gratuita como secreto del repositorio (GEMINI_API_KEY, GROQ_API_KEY u OPENROUTER_API_KEY): hasta entonces los borradores usan plantillas propias.
- Crear una clave gratuita de PageSpeed (Google Cloud, API «PageSpeed Insights») y guardarla como secreto PSI_API_KEY: sin ella Google rechaza las mediciones de velocidad (error 429).

## 6. Salud de los motores
- Ejecutados hoy: **73**, con fallo: **0**
- Tiempo total: 16 s · IA usada: ninguna (plantillas propias)
- Aprendizaje: 120 motores puntuados, confianza media; menos utiles: calidad_accesibilidad_extra, calidad_contraste, calidad_og_imagen, com_asistente_respuestas_nuevas, cro_checkout_friccion, cro_microcopy_botones

— Meridiano, equipo de VisaGlobo · reporta a ALTAIR
