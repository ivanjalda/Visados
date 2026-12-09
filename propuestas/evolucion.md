# Evolucion: sustituciones y motores nuevos

> Motor `evolucion` · VisaGlobo · 2026-12-09
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Confianza de los datos: **baja** (aun hay pocas ejecuciones: no tomar decisiones definitivas)

## Candidatos a sustituir (10%% con menos utilidad)

- **datos_cambios_dia** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. Reemplazo sugerido: `datos_embudo_real` — Calcula el embudo visita-alta-premium cuando la analitica propia tenga datos.
- **datos_kpi** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. Reemplazo sugerido: `datos_competencia_precios` — Compara la estructura de planes con los competidores publicos.
- **kw_briefs** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. Reemplazo sugerido: `idiomas_nuevos` — Propone el siguiente idioma a anadir segun demanda de busquedas.
- **leg_avisos_pie** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. Reemplazo sugerido: `cumplimiento_cambios_normativa` — Vigila cambios en las normas oficiales que afectan al negocio.
- **leg_enlaces_legales** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. Reemplazo sugerido: `seo_titulos_arreglo` — Reescribe y aplica titulos demasiado largos o cortos pasando la puerta de calidad.

## Motores nuevos para huecos

- el rol «calidad» tiene solo 1 motores → `calidad_velocidad_real` (calidad): Mide la velocidad real con PageSpeed (API gratuita) de las 10 paginas clave.
- el rol «captacion» tiene solo 2 motores → `captacion_directorios` (captacion): Lista de directorios gratuitos del sector con el estado de alta de cada uno.
- el rol «comunidad» tiene solo 2 motores → `com_respuestas_resenas` (comunidad): Redacta respuestas a resenas recibidas para aprobar.
- el rol «contenido» tiene solo 1 motores → `contenido_actualizacion` (contenido): Reescribe las paginas mas antiguas con datos de este mes.
- idea con impacto en ventas aun sin cubrir → `seo_migas_schema` (seo): Anade datos estructurados de migas de pan (BreadcrumbList) a las secciones con carpetas.
- idea con impacto en ventas aun sin cubrir → `seo_paginas_pais_ciudad` (seo): Crea paginas de aterrizaje nuevas para huecos de busqueda con datos propios de la web.
- idea con impacto en ventas aun sin cubrir → `cro_prueba_ab_real` (conversion): Reparte variantes de titular y mide cual consigue mas altas con la analitica propia.
- idea con impacto en ventas aun sin cubrir → `cro_popup_salida` (conversion): Propone un aviso de salida que ofrece el iman de captacion mas relevante a cada pagina.

— Astrolabio, Aprendizaje y evolucion de VisaGlobo
