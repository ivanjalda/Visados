# Evolucion: sustituciones y motores nuevos

> Motor `evolucion` · VisaGlobo · 2026-12-19
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Confianza de los datos: **media**

## Candidatos a sustituir (10%% con menos utilidad)

- **calidad_accesibilidad_extra** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **calidad_contraste** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **calidad_og_imagen** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **com_asistente_respuestas_nuevas** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **cro_checkout_friccion** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **cro_microcopy_botones** (30.0 pts, 3 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **datos_embudo_real** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_afiliados_rel** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_afirmaciones_absolutas** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_enlaces_legales** (30.0 pts, 15 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_formularios_privacidad** (30.0 pts, 11 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_frases_prohibidas** (30.0 pts, 15 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 

## Motores nuevos para huecos

- «datos_ejecuciones» encuentra problemas casi todos los dias y nadie los corrige → `datos_ejecuciones_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_ejecuciones y pasa la puerta de calidad.
- «aprendizaje» encuentra problemas casi todos los dias y nadie los corrige → `aprendizaje_arreglo` (aprendizaje): Aplica automaticamente la correccion segura del hallazgo de aprendizaje y pasa la puerta de calidad.
- «leg_fuentes» encuentra problemas casi todos los dias y nadie los corrige → `leg_fuentes_arreglo` (cumplimiento): Aplica automaticamente la correccion segura del hallazgo de leg_fuentes y pasa la puerta de calidad.
- «visa_fuente_pais_coherente» encuentra problemas casi todos los dias y nadie los corrige → `visa_fuente_pais_coherente_arreglo` (negocio): Aplica automaticamente la correccion segura del hallazgo de visa_fuente_pais_coherente y pasa la puerta de calidad.
- «visa_tasas_sin_fecha» encuentra problemas casi todos los dias y nadie los corrige → `visa_tasas_sin_fecha_arreglo` (negocio): Aplica automaticamente la correccion segura del hallazgo de visa_tasas_sin_fecha y pasa la puerta de calidad.
- «evolucion» encuentra problemas casi todos los dias y nadie los corrige → `evolucion_arreglo` (aprendizaje): Aplica automaticamente la correccion segura del hallazgo de evolucion y pasa la puerta de calidad.

## Detalle sugerido por IA (groq; revisar)

**Reemplazos**  
calidad_accesibilidad_extra – fuente: Google Lighthouse (open data), métrica: % de mejoras de accesibilidad detectadas, riesgo: falsos positivos en páginas con contenido dinámico.  
calidad_contraste – fuente: WebAIM Contrast Checker (open API), métrica: % de contrastes corregidos, riesgo: sub‑estimación de casos de imágenes con texto incrustado.  
calidad_og_imagen – fuente: Open Graph Image Validator (open source), métrica: % de imágenes OG validadas correctamente, riesgo: dependencia de metadatos incompletos.  
com_asistente_respuestas_nuevas – fuente: Stack Exchange Data Dump (free), métrica: número de respuestas nuevas útiles por sesión, riesgo: sesgo hacia temas populares.  
cro_checkout_friccion – fuente: Google Analytics Demo Account (free), métrica: reducción del abandono en checkout (%), riesgo: variabilidad por cambios estacionales.  
cro_microcopy_botones – fuente: Nielsen Norman Group UX Guidelines (public), métrica: % de clics incrementado en botones, riesgo: interpretación errónea de microcopy en distintos idiomas.  
datos_embudo_real – fuente: Kaggle “E‑commerce Funnel” dataset (free), métrica: precisión del embudo (% de coincidencia con datos reales), riesgo: desalineación con datos internos de VisaGlobo.  
leg_afiliados_rel – fuente: EU Open Data Portal (free), métrica: % de afiliados correctamente vinculados, riesgo: inconsistencias en normas de privacidad entre regiones.  

**Nuevos**  
datos_ejecuciones_arreglo – fuente: GitHub Actions logs (public), métrica: % de errores de ejecución corregidos automáticamente, riesgo: posible sobrescritura de datos válidos.  
aprendizaje_arreglo – fuente: Google Dataset Search (open datasets), métrica: tasa de detección de anomalías de aprendizaje (%), riesgo: sobre‑ajuste a patrones temporales.  
leg_fuentes_arreglo – fuente: UN Data (open), métrica: % de fuentes legales validadas, riesgo: cambios legislativos no reflejados en tiempo real.  
visa_fuente_pais_coherente_arreglo – fuente: World Bank Country Data (free), métrica: coherencia país‑fuente (% de coincidencias), riesgo: desfase entre fuentes oficiales y datos internos.  
visa_tasas_sin_fecha_arreglo – fuente: International Monetary Fund (IMF) API (public), métrica: % de tasas con fecha correcta, riesgo: dependencia de actualizaciones externas.  
evolucion_arreglo – fuente: Google Trends (public), métrica: % de tendencias de evolución detectadas y corregidas, riesgo: ruido en datos de tendencia que genere falsas alarmas.

— Astrolabio, Aprendizaje y evolucion de VisaGlobo
