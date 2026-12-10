# Motores de VisaGlobo — equipo Meridiano

Informa cada dia a **ALTAIR** (Direccion de Producto, Contenido y Portafolio) con `INFORME_AL_DIRECTOR.md`. Todo queda dentro de este negocio.

**Resumen:** 152 motores reales = 29 que ya existian + 51 de la ola 80 + 72 de la ola 150 (de los 123 nuevos, 93 impulsan ventas o captacion de clientes, 76%; de la ola 150: 56).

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

## Motores nuevos (123: ola 80 + ola 150)

| # | Motor | Ola | Rol | Que hace | Datos | Frecuencia | Ventas | Cambia la web | Estado |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `seo_canibalizacion` | 80 | Brujula | Detecta paginas que compiten por las mismas palabras clave en el titulo. | sitio | diario | si | no (propuesta/estado) | operativo |
| 2 | `seo_robots` | 80 | Brujula | Mantiene robots.txt: mapa del sitio declarado y carpetas internas fuera de buscadores. | sitio | diario |  | si (aditivo) | operativo |
| 3 | `seo_indexnow` | 80 | Brujula | Avisa a Bing/Yandex (IndexNow) de las paginas nuevas o cambiadas por los motores. | IndexNow | diario | si | no (propuesta/estado) | operativo |
| 4 | `seo_og` | 80 | Brujula | Completa las etiquetas Open Graph (titulo, descripcion, imagen) para que los enlaces compartidos luzcan bien. | sitio | diario | si | si (aditivo) | operativo |
| 5 | `web_correo_marca` | 80 | Sello | Decision del dueno: el contacto visible es el correo de la marca, nunca el personal. | sitio | diario |  | si (aditivo) | operativo |
| 6 | `kw_huecos` | 80 | Brujula | Cruza las palabras clave semilla del negocio con la web y lista las paginas nuevas que faltan (huecos de busqueda). | sitio | diario | si | no (propuesta/estado) | operativo |
| 7 | `kw_briefs` | 80 | Atlas | Redacta briefs completos (esquema, preguntas, enlaces internos) para las 5 paginas nuevas mas prometedoras. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 8 | `kw_preguntas` | 80 | Brujula | Genera preguntas largas de busqueda (tipo «como», «cuanto», «que pasa si») por cada tema fuerte de la web. | sitio | diario | si | no (propuesta/estado) | operativo |
| 9 | `cro_cta_paginas` | 80 | Puente | Lista las paginas mas visibles que no llevan a la suscripcion o al alta. | sitio | diario | si | no (propuesta/estado) | operativo |
| 10 | `cro_embudo_pasos` | 80 | Puente | Mide cuantos clics hay desde la portada hasta el alta/suscripcion (grafo real de enlaces). | sitio | diario | si | no (propuesta/estado) | operativo |
| 11 | `cro_prueba_social` | 80 | Puente | Reune cifras reales de la propia web (paginas, secciones, idiomas) para usar como prueba de confianza sin inventar nada. | sitio | diario | si | no (propuesta/estado) | operativo |
| 12 | `cro_titulares` | 80 | Puente | Propone 3 variantes de titular y de boton para las 8 paginas mas importantes (pruebas A/B). | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 13 | `cro_faq_objeciones` | 80 | Puente | Redacta las objeciones tipicas de compra o registro y sus respuestas honestas, para la FAQ. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 14 | `cro_imanes` | 80 | Puente | Propone 5 imanes de captacion gratuitos (guias, listas, plantillas) a partir de los temas reales de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 15 | `cro_estacional` | 80 | Puente | Calendario de los proximos 90 dias con fechas y temporadas que mueven la demanda del negocio. | sitio | diario | si | no (propuesta/estado) | operativo |
| 16 | `cro_paquetes` | 80 | Puente | Propone estructura de planes y paquetes (gratis, premium, anual) como propuesta. No toca precios ni pagos. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 17 | `soc_calendario` | 80 | Eco | Calendario de publicaciones de 30 dias (canal, idioma, gancho, formato, enlace con UTM) con las paginas reales mas fuertes. | sitio | diario | si | no (propuesta/estado) | operativo |
| 18 | `soc_calidad_filtro` | 80 | Aduana | Filtro de calidad de redes (redes_calidad.json): rechaza piezas con renders planos, recortes feos o sin logo. | sitio | diario | si | no (propuesta/estado) | operativo |
| 19 | `soc_pinterest` | 80 | Eco | Pines listos para revisar: titulo, descripcion con palabras clave, tablero y enlace con UTM por cada tema fuerte. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 20 | `soc_tiktok` | 80 | Eco | Guiones de TikTok de 15-30 segundos con gancho, 3 beats y cierre, sobre los temas reales de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 21 | `soc_instagram` | 80 | Eco | Carruseles e ideas de reel para Instagram y Facebook con portada, laminas y texto de apoyo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 22 | `soc_ganchos` | 80 | Eco | Banco de 40 ganchos de apertura probados (preguntas, cifras, errores, promesas honestas) con los temas reales. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 23 | `soc_hashtags` | 80 | Eco | Hashtags y palabras clave por tema, sacados de los textos reales de la web (sin hashtags prohibidos de la marca). | sitio | diario | si | no (propuesta/estado) | operativo |
| 24 | `soc_utm` | 80 | Mapa | Hoja de enlaces con UTM para cada canal y tema, para medir de donde llegan las visitas. | sitio | diario | si | no (propuesta/estado) | operativo |
| 25 | `soc_telegram_posts` | 80 | Eco | Mensajes para el canal de Telegram del negocio: novedades reales de la semana con enlace. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 26 | `soc_foros` | 80 | Eco | Borradores de respuestas utiles (con aviso de que eres de la marca) para foros, Reddit y Quora; sin spam. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 27 | `soc_backlinks` | 80 | Faro | Lista de objetivos de enlaces (directorios, blogs, universidades, medios) y borrador de mensaje de contacto. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 28 | `soc_prensa` | 80 | Faro | Angulos de prensa con datos reales de la web y borrador de nota para medios y bloggers. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 29 | `mail_bienvenida` | 80 | Correo | Secuencia de bienvenida de 5 correos (borradores para Brevo) con la ayuda mas util de la web. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 30 | `mail_reactivacion` | 80 | Correo | Correos para recuperar a suscriptores inactivos (win-back), 3 pasos, borradores para Brevo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 31 | `mail_alta_abandonada` | 80 | Correo | Correos para quien empezo el alta o miro Premium y no termino (recuperacion), borradores para Brevo. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 32 | `mail_asuntos` | 80 | Correo | Banco de asuntos de correo (30) por tema real, con longitud adecuada y sin trucos engañosos. | sitio | diario | si | no (propuesta/estado) | operativo |
| 33 | `mail_boletin_semanal` | 80 | Correo | Borrador del boletin semanal con las paginas nuevas o mas fuertes de la semana. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 34 | `com_resenas` | 80 | Acogida | Mensajes para pedir resenas reales a usuarios satisfechos (borrador; nunca se compran ni se inventan). | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 35 | `com_nps` | 80 | Acogida | Encuesta NPS de 3 preguntas para medir satisfaccion y detectar a quienes recomendarian la marca. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 36 | `datos_kpi` | 80 | Mapa | Recoge las cifras clave del negocio (altas, suscriptores, paginas, visitas) y su evolucion diaria. | sitio | diario | si | no (propuesta/estado) | operativo |
| 37 | `datos_ejecuciones` | 80 | Mapa | Lee de GitHub las ultimas 30 ejecuciones de cada flujo y calcula fiabilidad y duracion. | API de GitHub | diario |  | no (propuesta/estado) | operativo |
| 38 | `datos_presupuesto_minutos` | 80 | Mapa | Suma el tiempo diario de todos los flujos del repositorio y avisa si pasa del tope de 20 minutos al dia. | sitio | diario |  | no (propuesta/estado) | operativo |
| 39 | `datos_cambios_dia` | 80 | Mapa | Compara la web con la de ayer: paginas nuevas, borradas y cambiadas (crecimiento real). | sitio | diario | si | no (propuesta/estado) | operativo |
| 40 | `datos_idiomas` | 80 | Mapa | Compara los idiomas: paginas que no tienen su version en el otro idioma. | sitio | diario |  | no (propuesta/estado) | operativo |
| 41 | `leg_frases_prohibidas` | 80 | Sello | Busca en toda la web y en las colas de redes promesas o frases que la marca nunca debe decir. | sitio | diario |  | no (propuesta/estado) | operativo |
| 42 | `leg_paginas_legales` | 80 | Sello | Comprueba que existen privacidad, terminos y cookies y que se enlazan desde las paginas. | sitio | diario |  | no (propuesta/estado) | operativo |
| 43 | `leg_avisos_pie` | 80 | Sello | Anade el aviso obligatorio de la marca (no es asesoria, juego responsable, seguridad...) a las paginas que lo necesitan. | sitio | diario |  | si (aditivo) | operativo |
| 44 | `leg_fuentes` | 80 | Sello | Comprueba que las paginas que dan informacion delicada citan fuentes oficiales o de referencia. | sitio | diario |  | no (propuesta/estado) | operativo |
| 45 | `leg_enlaces_legales` | 80 | Sello | Anade enlaces a privacidad y terminos al pie de las paginas que no los tienen (cumplimiento y confianza). | sitio | diario |  | si (aditivo) | operativo |
| 46 | `visa_pares_sin_guia` | 80 | Visa | Cruza la matriz de rutas (origen-destino) con las guias publicadas y lista las que faltan. | sitio | diario | si | no (propuesta/estado) | operativo |
| 47 | `visa_verificado_vencido` | 80 | Visa | Cola de refresco: guias cuya fecha «Verificado el» tiene mas de 60 dias (hay que volver a comprobar la fuente oficial). | sitio | diario |  | no (propuesta/estado) | operativo |
| 48 | `visa_destinos_nuevos` | 80 | Visa | Compara los destinos de la web con los mas buscados y propone paises nuevos para guias. | sitio | diario | si | no (propuesta/estado) | operativo |
| 49 | `aprendizaje` | 80 | Astrolabio | Puntua la utilidad de cada motor en sus ultimas 30 ejecuciones (fiabilidad, productividad, novedad, impacto) y ordena el ranking. | sitio | diario |  | no (propuesta/estado) | operativo |
| 50 | `evolucion` | 80 | Astrolabio | Propone sustituir el 10% de motores menos utiles y crear motores nuevos para los huecos detectados. Solo propone; no borra nada. | sitio | diario |  | no (propuesta/estado) | operativo |
| 51 | `informe_director` | 80 | Astrolabio | Escribe INFORME_AL_DIRECTOR.md: ventas y clientes nuevos, 5 acciones, cambios aplicados y lo que necesita el dueno. | sitio | diario |  | no (propuesta/estado) | operativo |
| 52 | `seo_titulos_arreglo` | 150 | Brujula | Acorta en vivo los titulos de mas de 70 caracteres quitando solo el sufijo repetido de la marca; lista el resto con una version corta propuesta. | sitio | diario | si | si (aditivo) | operativo |
| 53 | `seo_migas_schema` | 150 | Brujula | Anade en vivo datos estructurados de migas de pan (BreadcrumbList) a las paginas dentro de carpetas, con los nombres reales de sus secciones. | sitio | diario | si | si (aditivo) | operativo |
| 54 | `seo_paginas_pais_ciudad` | 150 | Brujula | Crea borradores de paginas nuevas para los huecos de busqueda (HTML con el estilo de la marca, guias relacionadas y fuentes de la propia web); nunca se publican solos. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 55 | `seo_intencion_compra` | 150 | Brujula | Clasifica la intencion de cada pagina (informarse, comparar, actuar) y lista las de intencion de actuar que no llevan a la conversion. | sitio | diario | si | no (propuesta/estado) | operativo |
| 56 | `seo_fragmentos_destacados` | 150 | Brujula | Busca preguntas en los encabezados sin respuesta directa de 40-60 palabras justo debajo (el formato que Google muestra como fragmento destacado) y propone el esqueleto. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 57 | `seo_x_default` | 150 | Brujula | Anade en vivo hreflang x-default a las paginas con version en dos idiomas que no lo tienen (Google sabe cual mostrar a quien no es de ninguno de los dos). | sitio | diario |  | si (aditivo) | operativo |
| 58 | `seo_twitter_cards` | 150 | Brujula | Anade en vivo la tarjeta grande de X/Twitter a las paginas que ya tienen imagen Open Graph y no tienen tarjeta (vista previa al compartir el enlace). | sitio | diario | si | si (aditivo) | operativo |
| 59 | `seo_anclas_genericas` | 150 | Brujula | Detecta enlaces internos con texto generico («haz clic aqui») y propone el texto descriptivo con el titulo real de la pagina destino. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 60 | `seo_profundidad_clics` | 150 | Brujula | Mide a cuantos clics de la portada esta cada pagina; las que quedan a mas de 3 clics o sin camino se ven peor en buscadores. Propone portales intermedios. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 61 | `seo_descripciones_arreglo` | 150 | Brujula | Revisa la longitud de las meta descripciones (120-160) y propone una version a partir del primer parrafo real; mejora el porcentaje de clics en Google. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 62 | `contenido_actualizacion` | 150 | Atlas | Ordena las paginas por urgencia de renovar (antiguedad de su fecha de comprobacion x enlaces entrantes) y deja la cola de la semana con lo que hay que verificar. | sitio | diario | si | no (propuesta/estado) | operativo |
| 63 | `contenido_glosario` | 150 | Atlas | Reune los terminos que se repiten en los encabezados de varias paginas y deja un borrador de glosario por idioma enlazando a cada guia (SEO de definiciones). | sitio | semanal | si | no (propuesta/estado) | operativo |
| 64 | `contenido_resumen_arriba` | 150 | Atlas | Detecta guias largas sin resumen al principio y propone el resumen de 2-3 lineas (lo que mas leen los visitantes con prisa y lo que Google suele citar). | sitio | semanal | si | no (propuesta/estado) | operativo |
| 65 | `contenido_legibilidad` | 150 | Atlas | Mide la longitud media de las frases de cada pagina clave; mas de 25 palabras por frase aleja a quien lee en movil. Lista las mas densas. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 66 | `calidad_velocidad_real` | 150 | Aduana | Mide la velocidad real con PageSpeed Insights (API gratuita) de 3 paginas clave al dia en movil y guarda la tendencia. | PageSpeed Insights | diario |  | no (propuesta/estado) | operativo |
| 67 | `calidad_contraste` | 150 | Aduana | Calcula el contraste de los colores de texto sobre el fondo (variables CSS de cada tema, claro y oscuro) frente al minimo de accesibilidad 4.5:1 y avisa de los pares que no llegan. | sitio | diario |  | no (propuesta/estado) | operativo |
| 68 | `calidad_schema_valido` | 150 | Aduana | Comprueba que cada bloque de datos estructurados (JSON-LD) se lee como JSON valido y tiene @context y @type; un bloque roto hace perder los resultados enriquecidos. | sitio | diario |  | no (propuesta/estado) | operativo |
| 69 | `calidad_imagenes_dimensiones` | 150 | Aduana | Cuenta las imagenes sin ancho y alto declarados (provocan saltos de diseno al cargar) y las pagina con mas casos. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 70 | `calidad_accesibilidad_extra` | 150 | Aduana | Revisa lo que otros motores no miran: saltos en el orden de encabezados, iframes sin titulo, tablas sin cabecera y enlaces con solo un icono. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 71 | `calidad_og_imagen` | 150 | Aduana | Comprueba que la imagen social (og:image) de cada pagina existe, es PNG/JPG y mide al menos 1200x630 (si es PNG); si no, el enlace compartido sale sin imagen o recortado. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 72 | `calidad_fuentes_web` | 150 | Aduana | Detecta paginas que cargan fuentes de Google sin preconexion ni font-display (retrasan el primer texto visible) y prepara la linea exacta. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 73 | `cro_prueba_ab_real` | 150 | Puente | Define experimentos A/B listos para medir (titular y boton de las 5 paginas clave, con reparto estable y muestra minima) y lee el resultado cuando la analitica propia tenga datos. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 74 | `cro_popup_salida` | 150 | Puente | Prepara un aviso de salida accesible (una vez por visita, se cierra con Esc, solo escritorio) que ofrece el recurso gratuito mas relevante de cada pagina; sin descuentos ni urgencia. Solo propuesta. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 75 | `cro_checkout_friccion` | 150 | Puente | Puntua de 0 a 100 las paginas de alta y de Premium: pasos hasta pagar, campos pedidos, precio y cancelacion visibles, salidas por correo; solo lectura, no toca precios ni pagos. | sitio | diario | si | no (propuesta/estado) | operativo |
| 76 | `cro_cta_flotante_movil` | 150 | Puente | Cuenta las paginas sin boton de conversion fijo en movil y prepara el bloque (HTML y CSS) de barra inferior discreta con el texto de la marca. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 77 | `cro_upsell_premium_bloques` | 150 | Puente | Redacta bloques de venta cruzada dentro de la misma marca (de la guia gratuita al plan de pago) usando solo lo que el plan incluye hoy segun la propia web; sin precios nuevos. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 78 | `cro_cross_sell_guias` | 150 | Puente | Para las paginas mas visibles genera el bloque «sigue con tu plan» con 3 guias relacionadas de la misma marca y el paso gratuito, en HTML listo para pegar. | sitio | diario | si | no (propuesta/estado) | operativo |
| 79 | `cro_cta_mitad_pagina` | 150 | Puente | En las guias largas con un solo enlace de conversion (o ninguno) propone un bloque de llamada a la accion tras la mitad del contenido, ya redactado en el idioma de la pagina. | sitio | diario | si | no (propuesta/estado) | operativo |
| 80 | `cro_pagina_gracias` | 150 | Puente | Comprueba que exista una pagina de confirmacion tras el alta y, si falta, deja el borrador por idioma con los siguientes pasos (3 guias utiles y compartir). | sitio | semanal | si | no (propuesta/estado) | operativo |
| 81 | `cro_404_util` | 150 | Puente | Comprueba que exista una pagina 404 con enlaces utiles y, si falta, deja el borrador con las mejores paginas y el boton de conversion para no perder visitas. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 82 | `cro_confianza_bloque` | 150 | Puente | Calcula cifras de confianza verificables en el propio repositorio (paginas, idiomas, fuentes oficiales citadas, fecha de la ultima revision) y las deja en un bloque HTML sin superlativos. | sitio | diario | si | no (propuesta/estado) | operativo |
| 83 | `cro_microcopy_botones` | 150 | Puente | Revisa el texto de los botones (Enviar, Aqui, Mas) y propone textos que dicen la accion y el beneficio; un boton claro convierte mas. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 84 | `cro_embudo_por_idioma` | 150 | Puente | Compara los idiomas: porcentaje de paginas que llevan a la conversion y clics medios desde la portada; si un idioma convierte peor, lo senala. | sitio | diario | si | no (propuesta/estado) | operativo |
| 85 | `cro_captura_email_cobertura` | 150 | Puente | Lista las guias con contenido que no ofrecen ningun formulario ni enlace de suscripcion o aviso (cada visita sin captura es un contacto perdido) y propone donde ponerlo. | sitio | diario | si | no (propuesta/estado) | operativo |
| 86 | `captacion_directorios` | 150 | Faro | Comprueba que sitio esta verificado en Search Console, Bing, Pinterest y Facebook (etiquetas de verificacion) y deja el estado de alta de cada directorio gratuito del sector. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 87 | `captacion_colaboradores` | 150 | Faro | Para cada tipo de colaborador del negocio genera busquedas para encontrarlos, criterios de calidad y el mensaje de propuesta (honesto, con intercambio claro); nunca se envia solo. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 88 | `captacion_digital_pr_datos` | 150 | Faro | Convierte cifras reales y verificables de la web (rutas cubiertas, paginas, cambios oficiales detectados) en 3 angulos de nota de prensa o de dato para medios y bloggers. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 89 | `captacion_afiliacion_lista` | 150 | Faro | Lista categorias de afiliacion gratuita que encajan con el negocio, con las reglas para hacerlo bien (aviso visible, rel sponsored, nunca ligado a un resultado) y cuenta cuantos enlaces de afiliado hay hoy. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 90 | `soc_mejor_hora` | 150 | Eco | Aprende el mejor dia y hora de publicacion de los datos de viralidad; mientras no haya datos usa una hipotesis razonada por zona horaria del publico y la deja como plan a medir 14 dias. | sitio | diario | si | no (propuesta/estado) | operativo |
| 91 | `soc_reciclaje_contenido` | 150 | Eco | Reutiliza cada 60 dias las piezas ya publicadas con un gancho nuevo (las colas de redes de la propia marca) y avisa de cuando habra la primera pieza elegible. | sitio | diario | si | no (propuesta/estado) | operativo |
| 92 | `soc_videos_cortos_guion_largo` | 150 | Eco | Convierte las guias mas leidas en guiones de video de 3-5 minutos (gancho, un apartado por encabezado, fuentes en pantalla y cierre), con la IA gratuita si hay clave. | sitio + IA gratuita | semanal | si | no (propuesta/estado) | operativo |
| 93 | `soc_bio_link` | 150 | Eco | Prepara la pagina «enlace en la bio» (Instagram y TikTok) con las mejores paginas y la conversion, con UTM por red y el logo de la marca; borrador listo. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 94 | `mail_segmentos` | 150 | Correo | Define los segmentos de Brevo (idioma, interes por tema, nuevos, activos, dormidos, Premium) con los atributos y filtros exactos para crearlos; solo propuesta. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 95 | `mail_pruebas_asunto` | 150 | Correo | Revisa los asuntos de correo (repetidos, largos, con palabras que activan el spam) y propone 3 variantes por asunto con un plan de prueba 20/20/60. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 96 | `mail_baja_encuesta` | 150 | Correo | Borrador de la encuesta de 3 preguntas al darse de baja y del correo de recuperacion a los 14 dias con novedades reales de la web. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 97 | `com_respuestas_resenas` | 150 | Acogida | Redacta respuestas tipo para resenas recibidas (positiva, neutra, queja, peticion de consejo que no se puede dar) en cada idioma, para aprobar; nunca se publican solas. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 98 | `com_telegram_bienvenida` | 150 | Acogida | Redacta el mensaje de bienvenida y las normas fijadas del canal o grupo de Telegram de la marca, con los avisos obligatorios del negocio. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 99 | `com_asistente_respuestas_nuevas` | 150 | Acogida | Redacta preguntas y respuestas listas para anadir a la base del asistente virtual para los temas fuertes que aun no conoce, con enlace a la pagina y cita de fuente. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 100 | `apr_ranking_ventas` | 150 | Astrolabio | Pone en un solo ranking los motores de ventas: cuantas acciones y hallazgos han producido en 14 dias y cuales llevan una semana sin aportar nada (candidatos a cambiar). | sitio | diario | si | no (propuesta/estado) | operativo |
| 101 | `cumplimiento_cambios_normativa` | 150 | Sello | Vigila cada dia 12 paginas oficiales citadas por la web (rotando): guarda una huella del texto y avisa si cambia de forma notable o si el enlace deja de existir; lista las guias afectadas. | paginas oficiales | diario | si | no (propuesta/estado) | operativo |
| 102 | `leg_afirmaciones_absolutas` | 150 | Sello | Busca afirmaciones absolutas o de resultado («100 % seguro», «sin riesgo», «el mejor», «siempre») en la web y las colas de redes, descartando las que van negadas; son las que mas problemas dan. | sitio | diario | si | no (propuesta/estado) | operativo |
| 103 | `leg_formularios_privacidad` | 150 | Sello | Comprueba que cada pagina que recoge un correo o datos (formulario o campo email) enlaza la politica de privacidad y, si hay casilla de consentimiento, que esta sin marcar de antemano. | sitio | diario |  | no (propuesta/estado) | operativo |
| 104 | `leg_afiliados_rel` | 150 | Sello | Marca en vivo con rel="sponsored nofollow" los enlaces de afiliado detectados que no lo llevan (exigencia de Google y de la FTC) y avisa si la pagina no explica que hay comision. | sitio | diario |  | si (aditivo) | operativo |
| 105 | `leg_privacidad_contenido` | 150 | Sello | Revisa que la politica de privacidad cubra los puntos habituales (quien responde, para que, derechos, conservacion, terceros, cookies, contacto, menores) y lista lo que falta. | sitio | diario |  | no (propuesta/estado) | operativo |
| 106 | `leg_terminos_cancelacion` | 150 | Sello | Revisa que los terminos digan lo que el cliente necesita antes de pagar (como cancelar, reembolsos, renovacion, cambios de precio, edad minima, ley aplicable) y lista lo que falta; da confianza y evita disputas. | sitio | diario | si | no (propuesta/estado) | operativo |
| 107 | `datos_embudo_real` | 150 | Mapa | Calcula el embudo visita, clic en conversion, alta y plan de pago con la analitica propia (consentida) en cuanto tenga datos; mientras tanto indica exactamente que falta conectar. | sitio | diario | si | no (propuesta/estado) | operativo |
| 108 | `datos_competencia_precios` | 150 | Mapa | Lee cada semana las paginas publicas de planes de los competidores (respetando robots.txt) y apunta sus precios y nombres de plan para compararlos con los propios; solo informacion. | webs publicas | semanal | si | no (propuesta/estado) | operativo |
| 109 | `visa_huecos_tipo_guia` | 150 | Visa | Cruza cada pais de destino con los 5 tipos de guia (llegada, emigrar, pareja, derechos, homologar) y lista cuales faltan, con el esqueleto de cada una sacado de las vias y fuentes oficiales ya registradas. | sitio | diario | si | no (propuesta/estado) | operativo |
| 110 | `visa_normas_a_guias` | 150 | Visa | Relaciona cada cambio oficial reciente (data/normas.json) con las guias del pais afectado y deja la cola de revision: que guias hay que volver a comprobar hoy. | data/normas.json | diario | si | no (propuesta/estado) | operativo |
| 111 | `visa_pilar_cluster_enlaces` | 150 | Visa | Comprueba el enlazado entre la guia principal de cada pais y sus guias hijas (llegada, emigrar, pareja, derechos, homologar y rutas «de X a Y»): lo que no se enlaza en los dos sentidos pierde fuerza. | sitio | diario | si | no (propuesta/estado) | operativo |
| 112 | `visa_fuente_pais_coherente` | 150 | Visa | Comprueba que cada guia de un pais cita al menos una fuente oficial de ESE pais (o de la UE/ONU) y senala las que solo citan fuentes de otro pais: un error de fuente es un error de contenido. | sitio | diario |  | no (propuesta/estado) | operativo |
| 113 | `visa_tasas_sin_fecha` | 150 | Visa | Detecta guias que mencionan tasas o importes en dinero sin una fecha de comprobacion visible o sin enlace oficial: las cifras de dinero caducan y son lo que mas se denuncia. | sitio | diario |  | no (propuesta/estado) | operativo |
| 114 | `datos_fuentes_inventario` | 150 | Mapa | Inventario de cada dominio al que enlaza la web (oficial o no) con cuantas paginas lo citan; separa lo oficial de lo demas para ver de que fuentes depende el contenido. | sitio | semanal |  | no (propuesta/estado) | operativo |
| 115 | `idiomas_nuevos` | 150 | Atlas | Propone el siguiente idioma a anadir ordenando los idiomas candidatos por cuantos paises de origen y destino lo hablan en las rutas que la web ya cubre; con plan de 20 paginas para empezar. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 116 | `visa_checklists_documentos` | 150 | Atlas | Convierte los pasos de las guias clave en listas de comprobacion imprimibles (HTML con casillas, logo y fuente oficial): un recurso gratuito que se descarga y se comparte; 4 al dia. | sitio | diario | si | no (propuesta/estado) | operativo |
| 117 | `visa_comparador_destinos` | 150 | Atlas | Prepara borradores de comparativas «Pais A frente a Pais B» (vias legales, Schengen, fuentes oficiales) con los datos ya registrados en countries.json; 3 al dia, nunca se publican solas. | sitio | diario | si | no (propuesta/estado) | operativo |
| 118 | `captacion_universidades` | 150 | Faro | Prepara el paquete de contacto para oficinas de estudiantes internacionales y servicios de acogida (que pagina ofrecer, busqueda para localizarlas por pais y mensaje honesto); nunca se envia solo. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 119 | `visa_calculadora_schengen` | 150 | Visa | Genera la calculadora gratuita de dias Schengen (regla 90/180) como pagina autonoma ES/EN con el logo de la marca: una herramienta que la gente enlaza y comparte (captacion de enlaces); lista como propuesta. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 120 | `soc_carrusel_pasos` | 150 | Eco | Convierte los pasos de las guias en carruseles de 7 laminas (portada, 5 pasos, fuente oficial y llamada a la accion) con el texto de cada lamina y la nota visual con logo; 3 al dia. | sitio | diario | si | no (propuesta/estado) | operativo |
| 121 | `soc_pinterest_tableros` | 150 | Eco | Disena la estructura de tableros de Pinterest por pais de destino (nombre y descripcion con palabras clave en ES y EN) y la formula de titulo de cada pin por tipo de guia. | sitio | semanal | si | no (propuesta/estado) | operativo |
| 122 | `soc_noticias_a_posts` | 150 | Eco | Convierte los cambios oficiales nuevos (normas.json) en borradores de publicacion neutros ES/EN con la fuente, la fecha y el enlace a la guia afectada; pasan por el veto de Telegram. | sitio | diario | si | no (propuesta/estado) | operativo |
| 123 | `mail_secuencia_pais` | 150 | Correo | Redacta por pais de destino una secuencia de 5 correos (bienvenida, vias, primeros 30 dias, derechos, invitacion al plan de pago) con vias y fuentes reales de countries.json; 3 paises al dia, solo borrador. | sitio | diario | si | no (propuesta/estado) | operativo |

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
