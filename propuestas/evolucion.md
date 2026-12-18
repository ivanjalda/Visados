# Evolucion: sustituciones y motores nuevos

> Motor `evolucion` · VisaGlobo · 2026-12-18
> Estado: **propuesta** (solo propuesta; no se publica ni se envia nada sin pasar por la revision y por el aviso de Telegram con «No publicar»).

Confianza de los datos: **media**

## Candidatos a sustituir (10%% con menos utilidad)

- **calidad_accesibilidad_extra** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **calidad_contraste** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **calidad_og_imagen** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **com_asistente_respuestas_nuevas** (30.0 pts, 2 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **cro_checkout_friccion** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **cro_microcopy_botones** (30.0 pts, 3 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **datos_embudo_real** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_afiliados_rel** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_afirmaciones_absolutas** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_enlaces_legales** (30.0 pts, 14 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_formularios_privacidad** (30.0 pts, 10 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 
- **leg_frases_prohibidas** (30.0 pts, 14 ejec.): casi nunca encuentra ni propone nada nuevo (productividad 0.0, novedad 0.0) → sustituir o bajar a semanal. 

## Motores nuevos para huecos

- «datos_idiomas» encuentra problemas casi todos los dias y nadie los corrige → `datos_idiomas_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_idiomas y pasa la puerta de calidad.
- «visa_fuente_pais_coherente» encuentra problemas casi todos los dias y nadie los corrige → `visa_fuente_pais_coherente_arreglo` (negocio): Aplica automaticamente la correccion segura del hallazgo de visa_fuente_pais_coherente y pasa la puerta de calidad.
- «aprendizaje» encuentra problemas casi todos los dias y nadie los corrige → `aprendizaje_arreglo` (aprendizaje): Aplica automaticamente la correccion segura del hallazgo de aprendizaje y pasa la puerta de calidad.
- «datos_ejecuciones» encuentra problemas casi todos los dias y nadie los corrige → `datos_ejecuciones_arreglo` (datos): Aplica automaticamente la correccion segura del hallazgo de datos_ejecuciones y pasa la puerta de calidad.
- «evolucion» encuentra problemas casi todos los dias y nadie los corrige → `evolucion_arreglo` (aprendizaje): Aplica automaticamente la correccion segura del hallazgo de evolucion y pasa la puerta de calidad.
- «leg_fuentes» encuentra problemas casi todos los dias y nadie los corrige → `leg_fuentes_arreglo` (cumplimiento): Aplica automaticamente la correccion segura del hallazgo de leg_fuentes y pasa la puerta de calidad.

## Detalle sugerido por IA (groq; revisar)

**Reemplazos**

- **calidad_accesibilidad_extra** – Fuente: Open Data del Gobierno de EE. UU. (https://catalog.data.gov) | Métrica de éxito: % de incidencias de accesibilidad corregidas por ejecución | Riesgo: datos incompletos o desactualizados pueden generar falsos negativos.  
- **calidad_contraste** – Fuente: European Union Open Data Portal (https://data.europa.eu/euodp/en/data/) | Métrica de éxito: reducción del número de alertas de contraste en auditorías de UI | Riesgo: variabilidad de normas de contraste entre regiones.  
- **calidad_og_imagen** – Fuente: Unsplash API (uso gratuito con límites) (https://unsplash.com/developers) | Métrica de éxito: % de imágenes que cumplen los criterios de calidad OG tras corrección | Riesgo: dependencia de disponibilidad de la API y licencias.  
- **com_asistente_respuestas_nuevas** – Fuente: Kaggle Datasets (https://www.kaggle.com/datasets) – conjunto “Customer Support Dialogues” | Métrica de éxito: tasa de respuestas relevantes (precision@1) en pruebas A/B | Riesgo: sesgo del dataset puede limitar la diversidad de respuestas.  
- **cro_checkout_friccion** – Fuente: Google Analytics Demo Account (uso gratuito) (https://analytics.google.com/analytics/web/#/demoAccount) | Métrica de éxito: disminución del % de abandono en el checkout | Riesgo: datos agregados pueden ocultar problemas específicos de segmentos.  
- **cro_microcopy_botones** – Fuente: Open Text‑Analytics datasets (https://github.com/awesome-datasets/awesome-public-datasets#text) – “Button Copy Corpus” | Métrica de éxito: incremento del CTR de botones tras microcopy | Riesgo: interpretación subjetiva del “mejor” copy.  
- **datos_embudo_real** – Fuente: Data World (https://data.world) – “Sales Funnel” public dataset | Métrica de éxito: precisión del modelo de embudo (% de predicciones correctas) | Riesgo: dataset puede no reflejar la estructura de nuestro funnel.  
- **leg_afiliados_rel** – Fuente: Open Corporates (https://opencorporates.com) – datos de afiliaciones legales | Métrica de éxito: % de relaciones afiliadas validadas automáticamente | Riesgo: cobertura parcial de jurisdicciones y posibles errores de matching.  

**Nuevos motores**

- **datos_idiomas_arreglo** – Fuente: UN ESCO Language Data (https://data.uis.unesco.org) | Métrica de éxito: % de registros de idioma corregidos sin intervención manual | Riesgo: variaciones dialectales pueden generar correcciones inexactas.  
- **visa_fuente_pais_coherente_arreglo** – Fuente: World Bank Country Metadata (https://datacatalog.worldbank.org/dataset/country-metadata) | Métrica de éxito: coherencia de país‑fuente en > 95 % de los casos | Riesgo: cambios políticos recientes pueden quedar desactualizados.  
- **aprendizaje_arreglo** – Fuente: UCI Machine Learning Repository (https://archive.ics.uci.edu/ml/index.php) – conjunto “Quality‑Issue” | Métrica de éxito: tasa de detección de problemas de aprendizaje (recall) | Riesgo: dataset genérico puede no capturar nuestras particularidades.  
- **datos_ejecuciones_arreglo** – Fuente: GitHub Public Datasets (https://github.com/awesomedata/awesome-public-datasets#execution) – “Job Execution Logs” | Métrica de éxito: % de errores de ejecución automáticamente corregidos |

— Astrolabio, Aprendizaje y evolucion de VisaGlobo
