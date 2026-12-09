# Motores de VisaGlobo — equipo Meridiano

Informa cada dia a **ALTAIR** (Direccion de Producto, Contenido y Portafolio) con `INFORME_AL_DIRECTOR.md`. Todo queda dentro de este negocio.

**Resumen:** 80 motores reales = 29 que ya existian + 51 nuevos (de ellos 37 impulsan ventas o captacion de clientes, 73%).

Todos los motores nuevos corren en una sola vuelta diaria (`motores/ejecutar.py`, flujo `motores80.yml`), en paralelo y con tope de tiempo. Los que usan IA gratuita (Gemini, Groq, OpenRouter, Cloudflare) se reparten por dias de la semana y, sin claves, usan plantillas propias con datos reales de la web. Los cambios en la web solo son aditivos y pasan una puerta de calidad que revierte lo que falle; precios, pagos, correos a clientes y publicaciones en redes solo son propuestas.

## Equipo

| Rol | Responsable | Que hace |
|---|---|---|
| seo | **Brujula** (Jefa de SEO) | SEO y visibilidad |
| contenido | **Atlas** (Editor de guias) | Contenido y producto |
| conversion | **Puente** (Jefe de conversion) | Conversion y ventas |
| captacion | **Faro** (Captacion y alianzas) | Captacion y alianzas |
| social | **Eco** (Redes sociales) | Redes sociales |
| email | **Correo** (Email y retencion) | Correo y retencion |
| calidad | **Aduana** (Calidad tecnica) | Calidad tecnica |
| datos | **Mapa** (Datos y fiabilidad) | Datos y fiabilidad |
| cumplimiento | **Sello** (Legal y cumplimiento) | Cumplimiento y legal |
| comunidad | **Acogida** (Atencion y comunidad) | Atencion y comunidad |
| aprendizaje | **Astrolabio** (Aprendizaje y evolucion) | Aprendizaje y evolucion |
| negocio | **Visa** (Especialista en visados) | Especialidad del negocio |

## Motores nuevos (51)

| # | Motor | Rol | Que hace | Datos | Frecuencia | Ventas | Cambia la web | Estado |
|---|---|---|---|---|---|---|---|---|
| 1 | `seo_canibalizacion` | Brujula | Detecta paginas que compiten por las mismas palabras clave en el titulo. | sitio | diario | si | no (propuesta/estado) | operativo |
| 2 | `seo_robots` | Brujula | Mantiene robots.txt: mapa del sitio declarado y carpetas internas fuera de buscadores. | sitio | diario |  | si (aditivo) | operativo |
| 3 | `seo_indexnow` | Brujula | Avisa a Bing/Yandex (IndexNow) de las paginas nuevas o cambiadas por los motores. | IndexNow | diario | si | no (propuesta/estado) | operativo |
| 4 | `seo_og` | Brujula | Completa las etiquetas Open Graph (titulo, descripcion, imagen) para que los enlaces compartidos luzcan bien. | sitio | diario | si | si (aditivo) | operativo |
| 5 | `web_correo_marca` | Sello | Decision del dueno: el contacto visible es el correo de la marca, nunca el personal. | sitio | diario |  | si (aditivo) | operativo |
| 6 | `kw_huecos` | Brujula | Cruza las palabras clave semilla del negocio con la web y lista las paginas nuevas que faltan (huecos de busqueda). | sitio | diario | si | no (propuesta/estado) | operativo |
| 7 | `kw_briefs` | Atlas | Redacta briefs completos (esquema, preguntas, enlaces internos) para las 5 paginas nuevas mas prometedoras. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 8 | `kw_preguntas` | Brujula | Genera preguntas largas de busqueda (tipo «como», «cuanto», «que pasa si») por cada tema fuerte de la web. | sitio | diario | si | no (propuesta/estado) | operativo |
| 9 | `cro_cta_paginas` | Puente | Lista las paginas mas visibles que no llevan a la suscripcion o al alta. | sitio | diario | si | no (propuesta/estado) | operativo |
| 10 | `cro_embudo_pasos` | Puente | Mide cuantos clics hay desde la portada hasta el alta/suscripcion (grafo real de enlaces). | sitio | diario | si | no (propuesta/estado) | operativo |
| 11 | `cro_prueba_social` | Puente | Reune cifras reales de la propia web (paginas, secciones, idiomas) para usar como prueba de confianza sin inventar nada. | sitio | diario | si | no (propuesta/estado) | operativo |
| 12 | `cro_titulares` | Puente | Propone 3 variantes de titular y de boton para las 8 paginas mas importantes (pruebas A/B). | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 13 | `cro_faq_objeciones` | Puente | Redacta las objeciones tipicas de compra o registro y sus respuestas honestas, para la FAQ. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 14 | `cro_imanes` | Puente | Propone 5 imanes de captacion gratuitos (guias, listas, plantillas) a partir de los temas reales de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 15 | `cro_estacional` | Puente | Calendario de los proximos 90 dias con fechas y temporadas que mueven la demanda del negocio. | sitio | diario | si | no (propuesta/estado) | operativo |
| 16 | `cro_paquetes` | Puente | Propone estructura de planes y paquetes (gratis, premium, anual) como propuesta. No toca precios ni pagos. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 17 | `soc_calendario` | Eco | Calendario de publicaciones de 30 dias (canal, idioma, gancho, formato, enlace con UTM) con las paginas reales mas fuertes. | sitio | diario | si | no (propuesta/estado) | operativo |
| 18 | `soc_calidad_filtro` | Aduana | Filtro de calidad de redes (redes_calidad.json): rechaza piezas con renders planos, recortes feos o sin logo. | sitio | diario | si | no (propuesta/estado) | operativo |
| 19 | `soc_pinterest` | Eco | Pines listos para revisar: titulo, descripcion con palabras clave, tablero y enlace con UTM por cada tema fuerte. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 20 | `soc_tiktok` | Eco | Guiones de TikTok de 15-30 segundos con gancho, 3 beats y cierre, sobre los temas reales de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 21 | `soc_instagram` | Eco | Carruseles e ideas de reel para Instagram y Facebook con portada, laminas y texto de apoyo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 22 | `soc_ganchos` | Eco | Banco de 40 ganchos de apertura probados (preguntas, cifras, errores, promesas honestas) con los temas reales. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 23 | `soc_hashtags` | Eco | Hashtags y palabras clave por tema, sacados de los textos reales de la web (sin hashtags prohibidos de la marca). | sitio | diario | si | no (propuesta/estado) | operativo |
| 24 | `soc_utm` | Mapa | Hoja de enlaces con UTM para cada canal y tema, para medir de donde llegan las visitas. | sitio | diario | si | no (propuesta/estado) | operativo |
| 25 | `soc_telegram_posts` | Eco | Mensajes para el canal de Telegram del negocio: novedades reales de la semana con enlace. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 26 | `soc_foros` | Eco | Borradores de respuestas utiles (con aviso de que eres de la marca) para foros, Reddit y Quora; sin spam. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 27 | `soc_backlinks` | Faro | Lista de objetivos de enlaces (directorios, blogs, universidades, medios) y borrador de mensaje de contacto. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 28 | `soc_prensa` | Faro | Angulos de prensa con datos reales de la web y borrador de nota para medios y bloggers. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 29 | `mail_bienvenida` | Correo | Secuencia de bienvenida de 5 correos (borradores para Brevo) con la ayuda mas util de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 30 | `mail_reactivacion` | Correo | Correos para recuperar a suscriptores inactivos (win-back), 3 pasos, borradores para Brevo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 31 | `mail_alta_abandonada` | Correo | Correos para quien empezo el alta o miro Premium y no termino (recuperacion), borradores para Brevo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 32 | `mail_asuntos` | Correo | Banco de asuntos de correo (30) por tema real, con longitud adecuada y sin trucos engañosos. | sitio | diario | si | no (propuesta/estado) | operativo |
| 33 | `mail_boletin_semanal` | Correo | Borrador del boletin semanal con las paginas nuevas o mas fuertes de la semana. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 34 | `com_resenas` | Acogida | Mensajes para pedir resenas reales a usuarios satisfechos (borrador; nunca se compran ni se inventan). | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 35 | `com_nps` | Acogida | Encuesta NPS de 3 preguntas para medir satisfaccion y detectar a quienes recomendarian la marca. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 36 | `datos_kpi` | Mapa | Recoge las cifras clave del negocio (altas, suscriptores, paginas, visitas) y su evolucion diaria. | sitio | diario | si | no (propuesta/estado) | operativo |
| 37 | `datos_ejecuciones` | Mapa | Lee de GitHub las ultimas 30 ejecuciones de cada flujo y calcula fiabilidad y duracion. | API de GitHub | diario |  | no (propuesta/estado) | operativo |
| 38 | `datos_presupuesto_minutos` | Mapa | Suma el tiempo diario de todos los flujos del repositorio y avisa si pasa del tope de 20 minutos al dia. | sitio | diario |  | no (propuesta/estado) | operativo |
| 39 | `datos_cambios_dia` | Mapa | Compara la web con la de ayer: paginas nuevas, borradas y cambiadas (crecimiento real). | sitio | diario | si | no (propuesta/estado) | operativo |
| 40 | `datos_idiomas` | Mapa | Compara los idiomas: paginas que no tienen su version en el otro idioma. | sitio | diario |  | no (propuesta/estado) | operativo |
| 41 | `leg_frases_prohibidas` | Sello | Busca en toda la web y en las colas de redes promesas o frases que la marca nunca debe decir. | sitio | diario |  | no (propuesta/estado) | operativo |
| 42 | `leg_paginas_legales` | Sello | Comprueba que existen privacidad, terminos y cookies y que se enlazan desde las paginas. | sitio | diario |  | no (propuesta/estado) | operativo |
| 43 | `leg_avisos_pie` | Sello | Anade el aviso obligatorio de la marca (no es asesoria, juego responsable, seguridad...) a las paginas que lo necesitan. | sitio | diario |  | si (aditivo) | operativo |
| 44 | `leg_fuentes` | Sello | Comprueba que las paginas que dan informacion delicada citan fuentes oficiales o de referencia. | sitio | diario |  | no (propuesta/estado) | operativo |
| 45 | `leg_enlaces_legales` | Sello | Anade enlaces a privacidad y terminos al pie de las paginas que no los tienen (cumplimiento y confianza). | sitio | diario |  | si (aditivo) | operativo |
| 46 | `visa_pares_sin_guia` | Visa | Cruza la matriz de rutas (origen-destino) con las guias publicadas y lista las que faltan. | sitio | diario | si | no (propuesta/estado) | operativo |
| 47 | `visa_verificado_vencido` | Visa | Cola de refresco: guias cuya fecha «Verificado el» tiene mas de 60 dias (hay que volver a comprobar la fuente oficial). | sitio | diario |  | no (propuesta/estado) | operativo |
| 48 | `visa_destinos_nuevos` | Visa | Compara los destinos de la web con los mas buscados y propone paises nuevos para guias. | sitio | diario | si | no (propuesta/estado) | operativo |
| 49 | `aprendizaje` | Astrolabio | Puntua la utilidad de cada motor en sus ultimas 30 ejecuciones (fiabilidad, productividad, novedad, impacto) y ordena el ranking. | sitio | diario |  | no (propuesta/estado) | operativo |
| 50 | `evolucion` | Astrolabio | Propone sustituir el 10% de motores menos utiles y crear motores nuevos para los huecos detectados. Solo propone; no borra nada. | sitio | diario |  | no (propuesta/estado) | operativo |
| 51 | `informe_director` | Astrolabio | Escribe INFORME_AL_DIRECTOR.md: ventas y clientes nuevos, 5 acciones, cambios aplicados y lo que necesita el dueno. | sitio | diario |  | no (propuesta/estado) | operativo |

## Motores que ya existian (29)

| # | Motor | Archivo | Estado |
|---|---|---|---|
| 1 | Datos, guias y noticias del dia | `scripts/visa_engine.py` | operativo |
| 2 | Mejora diaria (paginas nuevas y puntuacion) | `scripts/improve_engine.py` | operativo |
| 3 | Crecimiento: escaparate, mapas y aviso a Bing | `scripts/growth_engine.py` | operativo |
| 4 | Homologa tu titulo y carnet (paginas) | `scripts/homologa_engine.py` | operativo |
| 5 | Homologa: vigilante de fuentes oficiales (semanal) | `scripts/homologa_check.py` | operativo |
| 6 | Mantenimiento y reparacion automatica | `scripts/maintenance_engine.py` | operativo |
| 7 | Frescura de datos oficiales (motor 12) | `scripts/calidad_engine.py` | operativo |
| 8 | Revision SEO por pagina (motor 13) | `scripts/calidad_engine.py` | operativo |
| 9 | Normas oficiales nuevas (motor 14) | `scripts/normas_engine.py` | operativo |
| 10 | Cambios de normas: avisos (motor 15) | `scripts/normas_engine.py` | operativo |
| 11 | Enlaces internos rotos (motor 16) | `scripts/salud_web_engine.py` | operativo |
| 12 | Accesibilidad (motor 17) | `scripts/salud_web_engine.py` | operativo |
| 13 | Titulos y descripciones repetidos (motor 18) | `scripts/salud_web_engine.py` | operativo |
| 14 | Peso de cada pagina (motor 19) | `scripts/salud_web_engine.py` | operativo |
| 15 | Salud del mapa del sitio (motor 20) | `scripts/salud_web_engine.py` | operativo |
| 16 | Ventas y suscripciones (motor 8) | `scripts/ventas_engine.py` | operativo (Premium por reserva; Stripe pendiente de tu si) |
| 17 | Boletin de visas de EE. UU. (motor 11) | `scripts/boletin_engine.py` | operativo |
| 18 | Enlazado interno automatico (motor 24) | `scripts/enlazado_engine.py` | operativo |
| 19 | Guia PDF primeros 30 dias | `scripts/guia_pdf.py` | operativo |
| 20 | Publicacion diaria con veto | `scripts/social_publisher.py` | en seco hasta tener token de Meta |
| 21 | Resumen diario a Telegram | `scripts/telegram_notifier.py` | operativo |
| 22 | Asistente virtual (conocimiento) | `asistente/motor.py` | operativo |
| 23 | Director: informa a YARVIS | `yarvis/director.py` | operativo |
| 24 | Analitica propia con consentimiento | `kit/analitica_engine.py` | en seco hasta tener servidor |
| 25 | Suscriptores gratis y Premium | `kit/suscriptores_engine.py` | en seco hasta tener canal |
| 26 | Viralidad | `kit/viralidad_engine.py` | en seco hasta tener token de Meta |
| 27 | Competencia (mapas publicos) | `kit/competencia_engine.py` | operativo |
| 28 | Prevision semanal a Telegram | `kit/predicciones_engine.py` | operativo |
| 29 | Guardian: relanza motores que fallaron | `kit/relanzar_motores.py` | operativo |

## Autoaprendizaje

`aprendizaje` puntua cada motor con sus ultimas 30 ejecuciones y `evolucion` propone sustituir el 10% menos util y crear motores para los huecos. Resultados en `estado/aprendizaje.json`, `estado/evolucion.json` y `propuestas/`. Nunca borra nada solo.
