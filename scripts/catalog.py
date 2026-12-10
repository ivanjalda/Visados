# -*- coding: utf-8 -*-
"""
Catálogo base del motor de visados.
Solo contiene ENLACES OFICIALES (gobiernos, Naciones Unidas, colegios
profesionales) y reglas estables. Todo lo que cambia con frecuencia
(exenciones de visado, tasas, plazos) NO se inventa: se remite siempre
a la fuente oficial y el motor revisa cada día que el enlace siga vivo.
"""

VERIFIED_ON = "2026-11-29"

# Grupos con libre circulación (regla estable de la UE)
EU = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
      "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]
EEA_EXTRA = ["IS", "LI", "NO"]
SWISS = ["CH"]
SCHENGEN = ["AT", "BE", "BG", "HR", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
            "IS", "IT", "LV", "LI", "LT", "LU", "MT", "NL", "NO", "PL", "PT", "RO",
            "SK", "SI", "ES", "SE", "CH"]

# Países de origen disponibles en el buscador (código, español, inglés)
ORIGINS = [
    ("AR", "Argentina", "Argentina"), ("BO", "Bolivia", "Bolivia"), ("BR", "Brasil", "Brazil"),
    ("CA", "Canadá", "Canada"), ("CL", "Chile", "Chile"), ("CN", "China", "China"),
    ("CO", "Colombia", "Colombia"), ("CR", "Costa Rica", "Costa Rica"), ("CU", "Cuba", "Cuba"),
    ("DO", "República Dominicana", "Dominican Republic"), ("EC", "Ecuador", "Ecuador"),
    ("SV", "El Salvador", "El Salvador"), ("ES", "España", "Spain"), ("US", "Estados Unidos", "United States"),
    ("PH", "Filipinas", "Philippines"), ("FR", "Francia", "France"), ("DE", "Alemania", "Germany"),
    ("GT", "Guatemala", "Guatemala"), ("HN", "Honduras", "Honduras"), ("IN", "India", "India"),
    ("IT", "Italia", "Italy"), ("MA", "Marruecos", "Morocco"), ("MX", "México", "Mexico"),
    ("NI", "Nicaragua", "Nicaragua"), ("NG", "Nigeria", "Nigeria"), ("PA", "Panamá", "Panama"),
    ("PY", "Paraguay", "Paraguay"), ("PE", "Perú", "Peru"), ("PT", "Portugal", "Portugal"),
    ("GB", "Reino Unido", "United Kingdom"), ("RO", "Rumanía", "Romania"), ("RU", "Rusia", "Russia"),
    ("SN", "Senegal", "Senegal"), ("UA", "Ucrania", "Ukraine"), ("UY", "Uruguay", "Uruguay"),
    ("VE", "Venezuela", "Venezuela"), ("PK", "Pakistán", "Pakistan"), ("DZ", "Argelia", "Algeria"),
    ("NL", "Países Bajos", "Netherlands"), ("IE", "Irlanda", "Ireland"), ("AU", "Australia", "Australia"),
]

# Destinos con portales oficiales verificados
DESTINATIONS = {
    "ES": {
        "es": "España", "en": "Spain", "flag": "🇪🇸", "region": "europe",
        "links": [
            ("Guía oficial de visados de España y la UE (Ministerio de Exteriores)", "Official guide to Spanish & EU visas (Foreign Ministry)", "https://exteriores.gob.es/es/ServiciosAlCiudadano/PublicacionesOficiales/Los-Visados-en-el-Derecho-Espanol-y-de-la-Union-Europea_web.pdf"),
            ("Portal de Inmigración (Extranjería)", "Immigration Portal", "https://www.inclusion.gob.es/web/migraciones"),
            ("Cita previa de Extranjería", "Immigration appointments", "https://sede.administracionespublicas.gob.es/icpplus/index.html"),
            ("Ley Orgánica 4/2000 de Extranjería (BOE)", "Organic Law 4/2000 on Foreigners (BOE)", "https://www.boe.es/buscar/act.php?id=BOE-A-2000-544"),
        ],
        "routes_es": ["Estancia de corta duración (Schengen)", "Estudios", "Trabajo por cuenta ajena y propia", "Profesional altamente cualificado", "Teletrabajo de carácter internacional (nómada digital)", "Reagrupación familiar", "Arraigo (social, laboral, familiar, sociolaboral, socioformativo)", "Protección internacional (asilo)"],
        "routes_en": ["Short stay (Schengen)", "Studies", "Employment and self-employment", "Highly qualified professional", "International remote work (digital nomad)", "Family reunification", "Settlement 'arraigo' routes", "International protection (asylum)"],
    },
    "US": {
        "es": "Estados Unidos", "en": "United States", "flag": "🇺🇸", "region": "america",
        "links": [
            ("Visados (Departamento de Estado)", "Visas (State Department)", "https://travel.state.gov/content/travel/en/us-visas.html"),
            ("USCIS – Inmigración y ciudadanía", "USCIS – Immigration & citizenship", "https://www.uscis.gov/"),
            ("ESTA (Programa de Exención de Visado)", "ESTA (Visa Waiver Program)", "https://esta.cbp.dhs.gov/"),
            ("Evitar estafas de inmigración (USCIS)", "Avoid immigration scams (USCIS)", "https://www.uscis.gov/scams-fraud-and-misconduct"),
        ],
        "routes_es": ["Turismo y negocios (visado B1/B2; ESTA solo si tu país está en el Programa de Exención de Visado)", "Estudiantes (F/M/J)", "Trabajo temporal (H, L, O)", "Residencia por familia", "Residencia por empleo", "Lotería de visas de diversidad (solo nacidos en países admitidos ese año)", "Asilo y refugio"],
        "routes_en": ["Tourism & business (B1/B2 visa; ESTA only if your country is in the Visa Waiver Program)", "Students (F/M/J)", "Temporary work (H, L, O)", "Family-based green card", "Employment-based green card", "Diversity Visa lottery (only natives of countries eligible that year)", "Asylum & refugee"],
    },
    "GB": {
        "es": "Reino Unido", "en": "United Kingdom", "flag": "🇬🇧", "region": "europe",
        "links": [
            ("Visados e inmigración (GOV.UK)", "Visas and immigration (GOV.UK)", "https://www.gov.uk/browse/visas-immigration"),
            ("¿Necesito visado? (comprobador oficial)", "Check if you need a visa", "https://www.gov.uk/check-uk-visa"),
            ("Autorización electrónica de viaje (ETA)", "Electronic Travel Authorisation (ETA)", "https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta"),
            ("Buscador de asesores regulados (OISC)", "Find a regulated adviser (OISC)", "https://www.gov.uk/find-an-immigration-adviser"),
        ],
        "routes_es": ["Visitante estándar", "Estudiante", "Trabajador cualificado", "Salud y cuidados", "Talento global", "Familia", "Asilo"],
        "routes_en": ["Standard Visitor", "Student", "Skilled Worker", "Health and Care", "Global Talent", "Family", "Asylum"],
    },
    "CA": {
        "es": "Canadá", "en": "Canada", "flag": "🇨🇦", "region": "america",
        "links": [
            ("Inmigración y ciudadanía (IRCC)", "Immigration and citizenship (IRCC)", "https://www.canada.ca/en/immigration-refugees-citizenship.html"),
            ("¿Necesito visado o eTA? (herramienta oficial)", "Find out if you need a visa (official tool)", "https://ircc.canada.ca/english/visit/visas.asp"),
            ("Consultores regulados (CICC)", "Regulated consultants (CICC)", "https://college-ic.ca/"),
        ],
        "routes_es": ["Visitante / eTA", "Estudiante", "Permiso de trabajo", "Express Entry (residencia permanente)", "Programas provinciales", "Patrocinio familiar", "Refugio"],
        "routes_en": ["Visitor / eTA", "Study permit", "Work permit", "Express Entry (permanent residence)", "Provincial Nominee Programs", "Family sponsorship", "Refugee protection"],
    },
    "AU": {
        "es": "Australia", "en": "Australia", "flag": "🇦🇺", "region": "oceania",
        "links": [
            ("Inmigración y ciudadanía (Home Affairs)", "Immigration and citizenship (Home Affairs)", "https://immi.homeaffairs.gov.au/"),
            ("Agentes de migración registrados (OMARA)", "Registered migration agents (OMARA)", "https://www.mara.gov.au/"),
        ],
        "routes_es": ["Visitante / ETA / eVisitor", "Working Holiday", "Estudiante", "Trabajo cualificado", "Familia y pareja", "Protección humanitaria"],
        "routes_en": ["Visitor / ETA / eVisitor", "Working Holiday", "Student", "Skilled work", "Family and partner", "Humanitarian protection"],
    },
    "DE": {
        "es": "Alemania", "en": "Germany", "flag": "🇩🇪", "region": "europe",
        "links": [
            ("Make it in Germany (portal oficial)", "Make it in Germany (official portal)", "https://www.make-it-in-germany.com/"),
            ("Visados (Ministerio Federal de Exteriores)", "Visas (Federal Foreign Office)", "https://www.auswaertiges-amt.de/en/visa-service"),
        ],
        "routes_es": ["Estancia corta (Schengen)", "Tarjeta Azul UE", "Tarjeta de Oportunidad (Chancenkarte)", "Profesionales cualificados", "Estudios", "Reagrupación familiar", "Asilo"],
        "routes_en": ["Short stay (Schengen)", "EU Blue Card", "Opportunity Card", "Skilled workers", "Studies", "Family reunification", "Asylum"],
    },
    "FR": {
        "es": "Francia", "en": "France", "flag": "🇫🇷", "region": "europe",
        "links": [
            ("France-Visas (portal oficial)", "France-Visas (official portal)", "https://france-visas.gouv.fr/"),
            ("Extranjeros en Francia (trámites oficiales)", "Foreigners in France (official procedures)", "https://www.service-public.fr/particuliers/vosdroits/N19804"),
        ],
        "routes_es": ["Estancia corta (Schengen)", "Estudiante", "Talento (Passeport Talent)", "Asalariado", "Familia", "Asilo"],
        "routes_en": ["Short stay (Schengen)", "Student", "Talent Passport", "Employee", "Family", "Asylum"],
    },
    "IT": {
        "es": "Italia", "en": "Italy", "flag": "🇮🇹", "region": "europe",
        "links": [
            ("Visados para Italia (Ministerio de Exteriores)", "Visas for Italy (Foreign Ministry)", "https://vistoperitalia.esteri.it/"),
        ],
        "routes_es": ["Estancia corta (Schengen)", "Estudio", "Trabajo (Decreto Flussi)", "Nómada digital", "Familia", "Asilo"],
        "routes_en": ["Short stay (Schengen)", "Study", "Work (Flussi Decree)", "Digital nomad", "Family", "Asylum"],
    },
    "PT": {
        "es": "Portugal", "en": "Portugal", "flag": "🇵🇹", "region": "europe",
        "links": [
            ("Visados (Ministerio de Negocios Extranjeros)", "Visas (Foreign Ministry)", "https://vistos.mne.gov.pt/"),
            ("AIMA – Agencia de Integración, Migraciones y Asilo", "AIMA – Integration, Migration and Asylum Agency", "https://aima.gov.pt/"),
        ],
        "routes_es": ["Estancia corta (Schengen)", "Búsqueda de trabajo", "Trabajo", "Rentas pasivas (D7)", "Nómada digital", "Estudio", "Familia"],
        "routes_en": ["Short stay (Schengen)", "Job seeker", "Work", "Passive income (D7)", "Digital nomad", "Study", "Family"],
    },
    "NL": {
        "es": "Países Bajos", "en": "Netherlands", "flag": "🇳🇱", "region": "europe",
        "links": [("IND – Servicio de Inmigración y Naturalización", "IND – Immigration and Naturalisation Service", "https://ind.nl/en")],
        "routes_es": ["Estancia corta (Schengen)", "Migrante altamente cualificado", "Estudio", "Emprendedor", "Familia", "Asilo"],
        "routes_en": ["Short stay (Schengen)", "Highly skilled migrant", "Study", "Start-up", "Family", "Asylum"],
    },
    "IE": {
        "es": "Irlanda", "en": "Ireland", "flag": "🇮🇪", "region": "europe",
        "links": [("Servicio de Inmigración de Irlanda", "Irish Immigration Service", "https://www.irishimmigration.ie/")],
        "routes_es": ["Visita", "Estudio", "Permisos de trabajo", "Familia", "Protección internacional"],
        "routes_en": ["Visit", "Study", "Employment permits", "Family", "International protection"],
    },
    "CH": {
        "es": "Suiza", "en": "Switzerland", "flag": "🇨🇭", "region": "europe",
        "links": [("SEM – Secretaría de Estado de Migración", "SEM – State Secretariat for Migration", "https://www.sem.admin.ch/")],
        "routes_es": ["Estancia corta (Schengen)", "Trabajo", "Estudio", "Familia", "Asilo"],
        "routes_en": ["Short stay (Schengen)", "Work", "Study", "Family", "Asylum"],
    },
    "MX": {
        "es": "México", "en": "Mexico", "flag": "🇲🇽", "region": "america",
        "links": [("Instituto Nacional de Migración", "National Migration Institute", "https://www.gob.mx/inm")],
        "routes_es": ["Visitante", "Residente temporal", "Residente permanente", "Refugio (COMAR)"],
        "routes_en": ["Visitor", "Temporary resident", "Permanent resident", "Refugee status (COMAR)"],
    },
    "AR": {
        "es": "Argentina", "en": "Argentina", "flag": "🇦🇷", "region": "america",
        "links": [("Dirección Nacional de Migraciones", "National Migration Directorate", "https://www.argentina.gob.ar/interior/migraciones")],
        "routes_es": ["Turista", "Residencia MERCOSUR", "Trabajo", "Estudio", "Rentista / pensionado"],
        "routes_en": ["Tourist", "MERCOSUR residence", "Work", "Study", "Investor / pensioner"],
    },
    "CL": {
        "es": "Chile", "en": "Chile", "flag": "🇨🇱", "region": "america",
        "links": [("Servicio Nacional de Migraciones", "National Migration Service", "https://serviciomigraciones.cl/")],
        "routes_es": ["Turista", "Residencia temporal", "Residencia definitiva", "Refugio"],
        "routes_en": ["Tourist", "Temporary residence", "Permanent residence", "Refugee status"],
    },
    "BR": {
        "es": "Brasil", "en": "Brazil", "flag": "🇧🇷", "region": "america",
        "links": [("Vistos – Ministerio de Relaciones Exteriores", "Visas – Ministry of Foreign Affairs", "https://www.gov.br/mre/pt-br/assuntos/portal-consular/vistos")],
        "routes_es": ["Visita", "Residencia MERCOSUR", "Trabajo", "Nómada digital", "Estudio"],
        "routes_en": ["Visit", "MERCOSUR residence", "Work", "Digital nomad", "Study"],
    },
    "NZ": {
        "es": "Nueva Zelanda", "en": "New Zealand", "flag": "🇳🇿", "region": "oceania",
        "links": [("Immigration New Zealand", "Immigration New Zealand", "https://www.immigration.govt.nz/")],
        "routes_es": ["Visitante / NZeTA", "Working Holiday", "Trabajo cualificado", "Estudio", "Familia"],
        "routes_en": ["Visitor / NZeTA", "Working Holiday", "Skilled work", "Study", "Family"],
    },
    "JP": {
        "es": "Japón", "en": "Japan", "flag": "🇯🇵", "region": "asia",
        "links": [("Visados (Ministerio de Exteriores de Japón)", "Visas (Ministry of Foreign Affairs of Japan)", "https://www.mofa.go.jp/j_info/visit/visa/index.html")],
        "routes_es": ["Estancia corta", "Trabajo cualificado", "Estudio", "Working Holiday", "Familia"],
        "routes_en": ["Short stay", "Skilled work", "Study", "Working Holiday", "Family"],
    },
    "AE": {
        "es": "Emiratos Árabes Unidos", "en": "United Arab Emirates", "flag": "🇦🇪", "region": "asia",
        "links": [("ICP – Autoridad Federal de Identidad y Ciudadanía", "ICP – Federal Authority for Identity & Citizenship", "https://icp.gov.ae/en/")],
        "routes_es": ["Visita", "Trabajo", "Visado Dorado (Golden Visa)", "Teletrabajo", "Familia"],
        "routes_en": ["Visit", "Employment", "Golden Visa", "Remote work", "Family"],
    },
}

# Enlaces europeos comunes
EU_COMMON = [
    ("Sistema de Entradas y Salidas (EES) y ETIAS – web oficial UE", "Entry/Exit System (EES) and ETIAS – official EU site", "https://travel-europe.europa.eu/"),
    ("Migración y asilo – Comisión Europea", "Migration and asylum – European Commission", "https://home-affairs.ec.europa.eu/"),
]

# Webs oficiales verificadas a mano que bloquean a los robots de la nube
BOT_BLOCKED = ["www.gov.br", "211.ca", "www.gesetze-im-internet.de", "www.servicesaustralia.gov.au"]  # comprobadas a mano el 06/12/2026

# Derechos y leyes que amparan a la persona migrante
RIGHTS = [
    {"es_t": "Declaración Universal de los Derechos Humanos (art. 13 y 14)", "en_t": "Universal Declaration of Human Rights (arts. 13 and 14)",
     "es_d": "Derecho a salir de cualquier país, incluido el propio, y a buscar asilo en caso de persecución.",
     "en_d": "Right to leave any country, including your own, and to seek asylum from persecution.",
     "url": "https://www.un.org/es/about-us/universal-declaration-of-human-rights"},
    {"es_t": "Convención sobre el Estatuto de los Refugiados (1951)", "en_t": "Convention Relating to the Status of Refugees (1951)",
     "es_d": "Principio de no devolución: nadie puede ser devuelto a un país donde su vida o libertad corran peligro.",
     "en_d": "Non-refoulement: no one may be returned to a country where their life or freedom is threatened.",
     "url": "https://www.acnur.org/convencion-de-1951"},
    {"es_t": "Convención Internacional sobre los Trabajadores Migratorios (1990)", "en_t": "International Convention on Migrant Workers (1990)",
     "es_d": "Protege los derechos laborales y humanos de las personas trabajadoras migrantes y sus familias.",
     "en_d": "Protects the labour and human rights of migrant workers and their families.",
     "url": "https://www.ohchr.org/es/instruments-mechanisms/instruments/international-convention-protection-rights-all-migrant-workers"},
    {"es_t": "Convención de Viena sobre Relaciones Consulares (art. 36)", "en_t": "Vienna Convention on Consular Relations (art. 36)",
     "es_d": "Si te detienen en el extranjero, tienes derecho a pedir que se avise a tu consulado.",
     "en_d": "If detained abroad, you have the right to ask that your consulate be notified.",
     "url": "https://legal.un.org/ilc/texts/instruments/english/conventions/9_2_1963.pdf"},
    {"es_t": "Carta de los Derechos Fundamentales de la UE (art. 18 y 19)", "en_t": "EU Charter of Fundamental Rights (arts. 18 and 19)",
     "es_d": "Garantiza el derecho de asilo y prohíbe las expulsiones colectivas.",
     "en_d": "Guarantees the right to asylum and prohibits collective expulsions.",
     "url": "https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:12012P/TXT"},
    {"es_t": "Conoce tus derechos (EE. UU.) – ACLU", "en_t": "Know your rights (USA) – ACLU",
     "es_d": "Guía práctica sobre qué hacer ante controles migratorios en Estados Unidos.",
     "en_d": "Practical guide on what to do during immigration encounters in the US.",
     "url": "https://www.aclu.org/know-your-rights/immigrants-rights"},
]

# Directorios oficiales de abogados y asesoría (gratuita o regulada)
LEGAL_HELP = [
    {"c": "US", "es": "AILA – Buscador de abogados de inmigración", "en": "AILA – Immigration lawyer search", "url": "https://www.ailalawyer.com/", "free": False},
    {"c": "US", "es": "Directorio nacional de ayuda legal sin ánimo de lucro", "en": "National nonprofit legal services directory", "url": "https://www.immigrationadvocates.org/legaldirectory/", "free": True},
    {"c": "US", "es": "Lista oficial de abogados gratuitos (EOIR, Dpto. de Justicia)", "en": "Official pro bono providers list (EOIR, DOJ)", "url": "https://www.justice.gov/eoir/list-pro-bono-legal-service-providers", "free": True},
    {"c": "ES", "es": "Consejo General de la Abogacía – asistencia jurídica gratuita", "en": "Spanish Bar Council – free legal aid", "url": "https://www.abogacia.es/", "free": True},
    {"c": "ES", "es": "CEAR – Comisión Española de Ayuda al Refugiado", "en": "CEAR – Spanish Commission for Refugees", "url": "https://www.cear.es/", "free": True},
    {"c": "GB", "es": "OISC – asesores de inmigración regulados", "en": "OISC – regulated immigration advisers", "url": "https://www.gov.uk/find-an-immigration-adviser", "free": False},
    {"c": "CA", "es": "CICC – consultores de inmigración con licencia", "en": "CICC – licensed immigration consultants", "url": "https://college-ic.ca/", "free": False},
    {"c": "AU", "es": "OMARA – agentes de migración registrados", "en": "OMARA – registered migration agents", "url": "https://www.mara.gov.au/", "free": False},
    {"c": "INT", "es": "ACNUR – ayuda para personas refugiadas por país", "en": "UNHCR – help for refugees by country", "url": "https://help.unhcr.org/", "free": True},
    {"c": "INT", "es": "OIM – Organización Internacional para las Migraciones", "en": "IOM – International Organization for Migration", "url": "https://www.iom.int/", "free": True},
    {"c": "INT", "es": "Cruz Roja – Restablecimiento del contacto familiar", "en": "Red Cross – Restoring Family Links", "url": "https://familylinks.icrc.org/", "free": True},
]

# Consejos legales para agilizar trámites (generales y válidos en casi todos los países)
TIPS = [
    ("Legaliza o apostilla tus documentos antes de salir: es lo que más retrasa los expedientes.", "Legalise or apostille your documents before leaving: it is the most common cause of delays.", "https://www.hcch.net/es/instruments/conventions/specialised-sections/apostille"),
    ("Usa siempre traducciones juradas u oficiales cuando el país las exija.", "Always use sworn or official translations when the country requires them.", ""),
    ("Escribe tu nombre exactamente igual que en el pasaporte en todos los formularios.", "Write your name exactly as in your passport on every form.", ""),
    ("Pide cita en cuanto la necesites: en muchos consulados hay semanas de espera.", "Book appointments as soon as you need them: many consulates have weeks of waiting time.", ""),
    ("Guarda copias digitales y en papel de todo lo que presentes, con fecha y sello.", "Keep digital and paper copies of everything you submit, dated and stamped.", ""),
    ("Comprueba la validez del pasaporte: muchos países piden 3 a 6 meses más allá de la estancia.", "Check passport validity: many countries require 3 to 6 months beyond your stay.", ""),
    ("Desconfía de quien garantice un visado o pida pagos fuera de los canales oficiales.", "Be wary of anyone guaranteeing a visa or asking for payments outside official channels.", "https://www.uscis.gov/scams-fraud-and-misconduct"),
    ("Las tasas oficiales se pagan solo en la web del gobierno o del centro autorizado.", "Official fees are paid only on the government site or authorised centre.", ""),
]

# Fuentes de noticias (RSS públicos). Se muestra siempre la fuente.
NEWS_FEEDS = [
    ("GOV.UK", "en", "https://www.gov.uk/search/news-and-communications.atom?keywords=visa"),
    ("Google News", "es", "https://news.google.com/rss/search?q=visados+inmigraci%C3%B3n+nueva+ley+when%3A30d&hl=es&gl=ES&ceid=ES:es"),
    ("Google News", "en", "https://news.google.com/rss/search?q=visa+policy+immigration+rules+when%3A30d&hl=en-US&gl=US&ceid=US:en"),
]
