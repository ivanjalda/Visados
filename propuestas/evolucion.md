# Evolucion: sustituciones y motores nuevos

> Motor `evolucion` · VisaGlobo · 2026-12-10
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Confianza de los datos: **baja** (aun hay pocas ejecuciones: no tomar decisiones definitivas)

## Candidatos a sustituir (10%% con menos utilidad)

- **leg_avisos_pie** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_enlaces_legales** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_frases_prohibidas** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **soc_calidad_filtro** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **visa_destinos_nuevos** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **web_correo_marca** (30.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **datos_kpi** (35.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.25) → sustituir o bajar a semanal. 
- **visa_verificado_vencido** (35.0 pts, 5 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.25) → sustituir o bajar a semanal. 
- **apr_ranking_ventas** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. 
- **calidad_accesibilidad_extra** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. 
- **calidad_contraste** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. 
- **calidad_og_imagen** (40.0 pts, 1 ejec.): utilidad baja frente al resto (40.0 puntos) → ajustar. 

## Motores nuevos para huecos

- «datos_presupuesto_minutos» encuentra problemas casi todos los dias y nadie los corrige → `datos_presupuesto_minutos_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_presupuesto_minutos y pasa la puerta de calidad.
- «datos_ejecuciones» encuentra problemas casi todos los dias y nadie los corrige → `datos_ejecuciones_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_ejecuciones y pasa la puerta de calidad.
- «aprendizaje» encuentra problemas casi todos los dias y nadie los corrige → `aprendizaje_arreglo` (aprendizaje): Aplica automaticamente la correccion segura del hallazgo de aprendizaje y pasa la puerta de calidad.
- «leg_fuentes» encuentra problemas casi todos los dias y nadie los corrige → `leg_fuentes_arreglo` (cumplimiento): Aplica automaticamente la correccion segura del hallazgo de leg_fuentes y pasa la puerta de calidad.
- «datos_idiomas» encuentra problemas casi todos los dias y nadie los corrige → `datos_idiomas_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_idiomas y pasa la puerta de calidad.
- «leg_paginas_legales» encuentra problemas casi todos los dias y nadie los corrige → `leg_paginas_legales_arreglo` (cumplimiento): Aplica automaticamente la correccion segura del hallazgo de leg_paginas_legales y pasa la puerta de calidad.

— Astrolabio, Aprendizaje y evolucion de VisaGlobo
