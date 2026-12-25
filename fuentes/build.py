#!/usr/bin/env python3
"""
Generador de index.html para Indonesia 2027:
- EN ORDENADOR (ESTILO CHINA 2027):
  - Columna izquierda con los 14 dias individuales y columna derecha pegajosa (sticky) con el mapa interactivo.
  - Sincronizacion dinamica con scroll: conforme se hace scroll por los dias, los tramos se van uniendo e iluminando secuencialmente (done / now), la baliza de posicion se traslada a la isla/ciudad activa, la barra de progreso avanza y el titulo del mapa cambia en tiempo real.
- EN MOVIL (APP NATIVA POR SECCIONES):
  - En movil la pagina se divide en 6 pantallas/vistas independientes (Ruta, Mapa, Hoteles, Vuelos, Criterio, Guia) activadas desde la barra inferior (.bottomnav).
  - Rendimiento ultrarrapido: no carga ni desplaza 14 dias juntos al ver hoteles o el mapa, permitiendo navegacion instantanea sin lag.
- Paleta oficial Sarah Renae Clark en modo claro, tipografia DM Serif Display + Plus Jakarta Sans, fotos limpias y cero rayas largas.
"""
import os, json, sys, base64

BASE = os.path.dirname(os.path.abspath(__file__))
CACHE_FILE = os.path.join(BASE, "imgcache.json")
LAND_FILE = os.path.join(BASE, "mapa_land.json")
OUTPUT_FILE = os.path.join(os.path.dirname(BASE), "index.html")

if not os.path.exists(CACHE_FILE) or not os.path.exists(LAND_FILE):
    print("Error: archivos de cache o tierra no encontrados.")
    sys.exit(1)

with open(CACHE_FILE, "r", encoding="utf-8") as f:
    IMG = json.load(f)

with open(LAND_FILE, "r", encoding="utf-8") as f:
    LAND_DATA = json.load(f)

svg_land_path = LAND_DATA["land_svg"]

def get_img(k):
    return IMG.get(k, {}).get("b64", "")

def font_b64(filename):
    with open(os.path.join(BASE, filename), "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

FONT_DM_SERIF_NORMAL = font_b64("dm_serif_display_normal.woff2")
FONT_DM_SERIF_ITALIC = font_b64("dm_serif_display_italic.woff2")
FONT_JAKARTA_VARIABLE = font_b64("plus_jakarta_sans_variable.woff2")

# --- Video de fondo del hero -------------------------------------------------
# Montaje propio a partir de las fotos verificadas del banco. Si el fichero no
# existe, el hero cae limpiamente en una foto fija (mismo encuadre y velo).
# El vídeo hero_loop.mp4 era de Komodo (Padar): la ruta elegida no pasa por allí,
# así que la portada usa la foto fija del amanecer en el Bromo.
HERO_VIDEO_FILE = os.path.join(BASE, "hero_loop_ruta_c.mp4")
HERO_POSTER_KEY = "hero_bromo"

if os.path.exists(HERO_VIDEO_FILE):
    with open(HERO_VIDEO_FILE, "rb") as f:
        _hero_b64 = base64.b64encode(f.read()).decode("utf-8")
    HERO_MEDIA = (
        f'<video class="hero-video" id="heroVideo" autoplay muted loop playsinline '
        f'preload="auto" disablepictureinpicture poster="{get_img(HERO_POSTER_KEY)}">'
        f'<source src="data:video/mp4;base64,{_hero_b64}" type="video/mp4">'
        f'</video>'
    )
    print(f"Video del hero embebido: {os.path.getsize(HERO_VIDEO_FILE)/1024/1024:.2f} MB")
else:
    HERO_MEDIA = (
        f'<img class="hero-poster-img" src="{get_img(HERO_POSTER_KEY)}" alt="" aria-hidden="true">'
    )
    print("Aviso: no hay hero_loop.mp4, el hero usa foto fija de respaldo.")


# =============================================================================
# CRONOLOGIA DE LA HISTORIA DE INDONESIA
# Cada hito lleva su base documental en "source". Los que siguen en debate
# entre especialistas llevan "flag", que se pinta como aviso en la tarjeta,
# para no presentar como cerrado lo que la investigacion mantiene abierto.
# =============================================================================
ERAS_HISTORIA = {
    1: {"name": "Orígenes humanos", "color": "var(--c-coral-dark)"},
    2: {"name": "Reinos hindú-budistas", "color": "var(--c-teal-dark)"},
    3: {"name": "Encuentro con Europa", "color": "var(--c-indigo)"},
    4: {"name": "Descubrimientos y despertar nacional", "color": "var(--c-coral)"},
    5: {"name": "Independencia e Indonesia moderna", "color": "var(--c-teal)"},
}

MILESTONES_HISTORIA = [
    {"n": 1, "era": 1, "badge": "Hacia 1,8 millones de años", "title": "Homo erectus llega a Java",
     "body": 'El "Hombre de Java" (Homo erectus), descubierto en 1891 en Trinil por Eugene Dubois, y los yacimientos posteriores de Sangiran, documentan una de las poblaciones de Homo erectus más antiguas fuera de África, con fechas de hasta 1,6 a 1,8 millones de años. Llegaron caminando por puentes de tierra del banco de Sunda durante glaciaciones, pero nunca cruzaron la Línea de Wallace hacia el este, es decir, nunca llegaron a Flores ni a Bali por esta vía terrestre. Java central, que la pareja recorrerá camino a Yogyakarta, concentra alrededor del 75% de todos los fósiles de Homo erectus conocidos en el mundo.',
     "source": "consenso paleoantropológico internacional (dataciones por nucleidos cosmogénicos)."},
    {"n": 2, "era": 1, "badge": "Hacia 1 millón de años", "title": "Presencia humana temprana en Flores",
     "body": "Herramientas de piedra halladas en Wolo Sege y en la cuenca de So'a, en Flores, demuestran que algún homínido (probablemente una forma temprana relacionada con Homo erectus) ya había logrado cruzar el mar hasta la isla hace aproximadamente un millón de años, mucho antes de la aparición del famoso “hobbit”. Esto convierte a Flores en el escenario de una de las travesías marítimas más antiguas conocidas de la prehistoria humana. Es un dato que cobra sentido al pisar la propia isla de Flores camino a Labuan Bajo.",
     "source": "consenso arqueológico (yacimientos de Mata Menge y Wolo Sege)."},
    {"n": 3, "era": 1, "badge": "Entre 100.000 y 60.000 años", "title": 'El "hobbit" de Flores', "flag": "Fechas debatidas",
     "body": 'En la cueva de Liang Bua, en Flores, se descubrieron en 2003 los restos de Homo floresiensis, un homínido de talla minúscula (poco más de un metro) que los medios apodaron "el hobbit". Fósiles emparentados hallados en Mata Menge, mucho más antiguos (unos 700.000 años), sugieren que esta reducción de tamaño ya se había producido muy pronto en la isla, posiblemente a partir de un antepasado tipo Homo erectus aislado en Flores. La fecha de extinción del hobbit y su relación exacta con la llegada de Homo sapiens siguen siendo objeto de debate activo entre paleoantropólogos. Al visitar Flores en ruta hacia Komodo, la pareja atraviesa el mismo territorio insular donde vivió esta especie humana única en el mundo.',
     "source": "consenso arqueológico con controversia abierta (dataciones revisadas en Nature, 2016, tras el hallazgo de Mata Menge)."},
    {"n": 4, "era": 1, "badge": "Hacia 50.000-60.000 años", "title": "Llegada del Homo sapiens moderno",
     "body": 'Los humanos anatómicamente modernos cruzaron el archipiélago de Wallacea (que incluye Flores) mediante navegación marina, mucho antes de que cualquier otra población humana hubiera hecho una travesía oceánica comparable, en su camino hacia Nueva Guinea y Australia. Esta migración es la base genética y cultural de las poblaciones austronesias y papúas que hoy conviven en el este de Indonesia, incluida Nusa Tenggara.',
     "source": 'consenso arqueológico y genético (modelos de "salida de África" y dispersión por Wallacea).'},
    {"n": 5, "era": 2, "badge": "Hacia 780-840", "title": "La dinastía Sailendra y la construcción de Borobudur",
     "body": "La dinastía budista Sailendra, que dominaba el centro de Java, mandó construir el gran monumento de Borobudur, el templo budista más grande del mundo, probablemente bajo el rey Samaratungga. No existen inscripciones que fijen fechas exactas, por lo que el rango 780-840 es una estimación basada en estilo arquitectónico y epigrafía comparada. Este es precisamente el templo que la pareja visitará en Yogyakarta: sus miles de relieves narran la vida de Buda y la cosmología budista Mahayana tal como se entendía en la corte Sailendra.",
     "source": "consenso arqueológico, sin registro escrito directo de la fecha (National Geographic Institute / World History Encyclopedia)."},
    {"n": 6, "era": 2, "badge": "Hacia 850", "title": "La dinastía Sanjaya y la construcción de Prambanan",
     "body": "Mientras los Sailendra promovían el budismo, la dinastía rival (o pariente, según otra lectura historiográfica) Sanjaya, de fe hindú, erigió el gran complejo de Shivagrha, hoy conocido como Prambanan, bajo el rey Rakai Pikatan hacia el 850. La inscripción Shivagrha menciona incluso obras de ingeniería, como el desvío del río Opak, para proteger el templo. Los historiadores siguen debatiendo si Sailendra y Sanjaya eran dinastías enfrentadas o dos ramas de una misma familia con distinta devoción religiosa; lo que sí está claro es que, en esta época, hinduismo y budismo convivieron en Java central sin fronteras rígidas. Prambanan, que la pareja visitará junto a Borobudur, es el testimonio en piedra de esa convivencia religiosa.",
     "source": "epigrafía javanesa antigua (inscripción Shivagrha, 856 d.C.) y consenso arqueológico."},
    {"n": 7, "era": 2, "badge": "929", "title": "El reino de Mataram traslada su centro a Java oriental", "flag": "Causa debatida",
     "body": "El rey Mpu Sindok trasladó la sede del reino de Mataram desde Java central hacia Java oriental, fundando la dinastía Isyana. La causa exacta se discute: la hipótesis más popular apunta a una erupción del volcán Merapi (que hoy sigue activo y es visible desde Yogyakarta) como desencadenante, aunque otros historiadores señalan también posibles invasiones o luchas de poder. Este traslado explica por qué, tras el esplendor de Borobudur y Prambanan, el centro de gravedad política y religiosa de Java se desplazó hacia el este durante los siglos siguientes, dejando ambos templos progresivamente abandonados a la selva.",
     "source": "hipótesis historiográfica debatida (registros epigráficos javaneses, sin consenso cerrado sobre la causa)."},
    {"n": 8, "era": 2, "badge": "1293-1527", "title": "El imperio de Majapahit y su huella en Bali",
     "body": "Majapahit, con capital en Trowulan (Java oriental), se convirtió en el mayor imperio hindú-budista del archipiélago, y bajo el mando de su primer ministro Gajah Mada conquistó Bali en 1343. Esta conquista integró a Bali en la órbita cultural, artística y religiosa javanesa, sentando las bases del hinduismo balinés tal como se practica hoy. El sistema de castas balinés, partes de la lengua balinesa (con numerosos préstamos del javanés antiguo) y el calendario balinés tienen su origen directo en esta época.",
     "source": "consenso historiográfico (crónicas javanesas como el Nagarakretagama, siglo XIV)."},
    {"n": 9, "era": 2, "badge": "Siglos XV-XVI", "title": "La corte de Majapahit emigra a Bali y funda Gelgel",
     "body": 'Con la decadencia de Majapahit y el avance del islam en Java, sacerdotes, artistas, nobles e intelectuales hindúes emigraron en oleadas hacia Bali. Entre ellos destacó el sacerdote itinerante Nirartha, figura clave que ayudó a estructurar el hinduismo balinés y a quien se atribuye la fundación de templos icónicos como Tanah Lot y Uluwatu. Esta migración dio origen a la dinastía de Gelgel (hacia 1478-1661), cuyo rey Watu Renggong (desde 1550) presidió una edad de oro cultural balinesa. Por eso el hinduismo que la pareja encontrará en los templos y rituales del valle de Sidemen y de Munduk no es un rasgo aislado de Bali, sino un legado directo y casi congelado en el tiempo de la corte javanesa de Majapahit.',
     "source": "consenso historiográfico, con crónicas dinásticas balinesas (babad) de fiabilidad histórica variable."},
    {"n": 10, "era": 2, "badge": "Siglos XV-XVI", "title": "El islam se extiende por el archipiélago, salvo Bali",
     "body": "El islam llegó a las costas del norte de Java (la región conocida como Pasisir) a través de comerciantes y misioneros, favorecido por el declive de Majapahit y el auge de sultanatos como Demak. Hacia el siglo XVI la mayoría de Java se había islamizado, pero Bali quedó protegida por el reino tapón hindú de Blambangan, en el extremo oriental de Java, que resistió la presión islámica durante casi dos siglos. Esa combinación de refugio geográfico y de una base hindú ya arraigada explica por qué Bali sigue siendo hoy, en más de un 85% de su población, hindú, mientras el resto del archipiélago es mayoritariamente musulmán: es la razón cultural de fondo que la pareja notará en cada ofrenda, templo y ceremonia balinesa del viaje.",
     "source": "consenso historiográfico (registros de lápidas musulmanas del siglo XIV en Trowulan y crónicas de sultanatos costeros)."},
    {"n": 11, "era": 3, "badge": "1511", "title": "Primer contacto portugués con el archipiélago",
     "body": "Una expedición portuguesa liderada por Antonio de Abreu, en busca de las islas de las especias, avistó el extremo nororiental de Flores en 1511, iniciando el contacto europeo con Nusa Tenggara. A este primer contacto siguieron décadas de rutas comerciales portuguesas centradas en el comercio de clavo y nuez moscada.",
     "source": "registros de navegación portugueses de la época."},
    {"n": 12, "era": 3, "badge": "Siglos XVI-XVII", "title": 'Portugueses, "topasses" y el legado católico de Flores',
     "body": 'Portugal estableció misiones y puestos comerciales en Solor, Flores oriental (Larantuka) y Timor, combinando comercio de especias con evangelización católica. Cuando los neerlandeses fueron desplazando militarmente a Portugal del resto del archipiélago a lo largo del siglo XVII, una comunidad mestiza luso-asiática conocida como los "topasses" o "larantuqueiros" mantuvo su propio poder de facto en la zona durante generaciones, resistiendo incluso ataques de la VOC. Este es el motivo histórico por el que Flores, a diferencia de la mayoría de Indonesia (musulmana), conserva hoy una identidad mayoritariamente católica, con apellidos de raíz portuguesa y celebraciones como la Semana Santa de Larantuka, algo que la pareja podrá percibir al recorrer Flores camino a Labuan Bajo.',
     "source": 'registros coloniales portugueses y neerlandeses; historiografía sobre los "black Portuguese" de Solor y Timor.'},
    {"n": 13, "era": 3, "badge": "1602 en adelante", "title": "La VOC y el dominio neerlandés de la ruta de las especias",
     "body": "La Compañía Holandesa de las Indias Orientales (VOC), fundada en 1602, fue desplazando progresivamente a portugueses, españoles e ingleses del control del comercio de especias en el archipiélago, imponiendo monopolios muchas veces mediante la fuerza. Aunque la VOC acabó dominando comercialmente casi toda la región, en zonas remotas como Flores y Nusa Tenggara oriental su control efectivo fue tardío y parcial durante mucho tiempo, lo que permitió que la influencia portuguesa y católica sobreviviera allí más tiempo que en el resto del archipiélago. La propia VOC quebró en 1799, y sus posesiones pasaron a ser administradas directamente por el Estado neerlandés.",
     "source": "registros comerciales y administrativos de la VOC."},
    {"n": 14, "era": 3, "badge": "Siglo XIX", "title": "El sistema de cultivos forzados (Cultuurstelsel)",
     "body": "A partir de 1830, el gobierno colonial neerlandés impuso en Java el Cultuurstelsel, un sistema de cultivos forzados que obligaba a los campesinos a dedicar parte de sus tierras y trabajo a cultivos de exportación (café, azúcar, índigo) para la corona neerlandesa. El sistema generó enormes beneficios para los Países Bajos, pero también hambrunas periódicas y un fuerte resentimiento que alimentaría décadas después el nacionalismo indonesio. Java central y oriental, el corazón agrícola que la pareja atraviesa entre Yogyakarta y sus templos, fue una de las regiones más intensamente explotadas bajo este sistema.",
     "source": "registros coloniales neerlandeses; historiografía económica de Indonesia."},
    {"n": 15, "era": 3, "badge": "1883", "title": "La erupción del Krakatoa",
     "body": "El volcán Krakatoa, situado en el estrecho entre Java y Sumatra, entró en erupción catastrófica en agosto de 1883, generando tsunamis que mataron a más de 36.000 personas y un estruendo escuchado a miles de kilómetros de distancia. Aunque no está en la ruta directa del viaje, este episodio recuerda que toda la región, incluido el Merapi que se ve desde Yogyakarta y los volcanes de Flores, forma parte del mismo Cinturón de Fuego del Pacífico, y ayuda a entender por qué la actividad sísmica y volcánica sigue siendo determinante en la vida de la región (como se verá en el hito de 2026).",
     "source": "registros coloniales neerlandeses y sismológicos de la época; consenso geológico."},
    {"n": 16, "era": 4, "badge": "1910-1912", "title": "Descubrimiento científico del dragón de Komodo",
     "body": "En 1910, el teniente neerlandés Van Steyn van Hensbroek recogió en la isla de Komodo los primeros ejemplares de un enorme lagarto que hasta entonces solo se conocía por leyendas locales de pescadores de Flores y Manggarai. El zoólogo Peter Ouwens, director del Museo Zoológico de Bogor, estudió los ejemplares y publicó en 1912 la primera descripción científica formal de la especie, bautizada Varanus komodoensis. Este es el animal, el mayor lagarto vivo del planeta, que la pareja irá a observar directamente en su hábitat natural en las islas de Komodo y Rinca durante la etapa final del viaje.",
     "source": "registros coloniales neerlandeses y publicación científica original (Ouwens, 1912, Bulletin du Jardin Botanique de Buitenzorg)."},
    {"n": 17, "era": 4, "badge": "1908-1928", "title": "El despertar nacional indonesio",
     "body": 'En 1908 se fundó Budi Utomo, considerada la primera organización del movimiento nacionalista indonesio, y en 1928 los jóvenes de todo el archipiélago proclamaron el "Juramento de la Juventud" (Sumpah Pemuda), adoptando la idea de una sola nación, una sola lengua (el indonesio moderno) y una sola patria, pese a la enorme diversidad étnica y religiosa del archipiélago, de Java a las Célebes y Nusa Tenggara. Sukarno emergió en esta época como una de las voces más influyentes del nacionalismo.',
     "source": "consenso historiográfico sobre el movimiento nacional indonesio."},
    {"n": 18, "era": 4, "badge": "1942-1945", "title": "La ocupación japonesa",
     "body": "Japón invadió las Indias Orientales Neerlandesas en 1942, poniendo fin a más de tres siglos de presencia colonial europea de forma abrupta. La ocupación fue dura en términos de trabajo forzado y escasez de alimentos, pero paradójicamente Japón también promovió el uso del idioma indonesio y permitió a los líderes nacionalistas, incluido Sukarno, organizarse y prepararse políticamente para la independencia que llegaría al final de la guerra.",
     "source": "consenso historiográfico; registros japoneses y neerlandeses de posguerra."},
    {"n": 19, "era": 4, "badge": "17 de agosto de 1945", "title": "Proclamación de la independencia",
     "body": "Dos días después de la capitulación de Japón, Sukarno, junto con Mohammad Hatta, proclamó la independencia de Indonesia en Yakarta, leyendo un breve texto redactado esa misma madrugada. Esta fecha, 17 de agosto, es hoy la fiesta nacional de Indonesia y el punto de partida simbólico del país que la pareja visitará, aunque el reconocimiento internacional efectivo tardaría todavía cuatro años más en llegar.",
     "source": "consenso historiográfico; documento original de la proclamación."},
    {"n": 20, "era": 5, "badge": "1945-1949", "title": "La guerra de independencia y el reconocimiento neerlandés",
     "body": "Los Países Bajos intentaron recuperar el control de sus antiguas colonias mediante dos grandes campañas militares (1947 y 1948), en un conflicto conocido como la Revolución Nacional Indonesia. La presión internacional, especialmente de Estados Unidos y de la ONU, obligó finalmente a los neerlandeses a reconocer la soberanía indonesia en la Conferencia de la Mesa Redonda de La Haya, en diciembre de 1949.",
     "source": "consenso historiográfico; actas de la Conferencia de la Mesa Redonda de 1949."},
    {"n": 21, "era": 5, "badge": "1959-1965", "title": 'Sukarno y la "Democracia Guiada"',
     "body": 'Ante la inestabilidad parlamentaria, Sukarno instauró en 1959 la "Democracia Guiada" (Demokrasi Terpimpin), un sistema de poder personalista que combinaba nacionalismo, elementos de socialismo y un papel central del ejército y del Partido Comunista de Indonesia (PKI), uno de los más grandes del mundo fuera del bloque soviético. Este equilibrio inestable entre el ejército y los comunistas estallaría de forma trágica pocos años después.',
     "source": "consenso historiográfico."},
    {"n": 22, "era": 5, "badge": "1965-1966", "title": "La caída de Sukarno y el ascenso de Suharto", "flag": "Cifras debatidas",
     "body": 'Tras un intento de golpe de estado en septiembre de 1965 (atribuido oficialmente al PKI, aunque los detalles siguen siendo objeto de debate historiográfico), el general Suharto lideró una purga violenta contra los comunistas reales o presuntos, con un saldo de varios cientos de miles de muertos en todo el país, incluida Bali, donde la violencia fue particularmente intensa. Suharto desplazó gradualmente a Sukarno del poder e inauguró el "Orden Nuevo" (Orde Baru), un régimen autoritario y desarrollista que gobernaría Indonesia durante más de tres décadas.',
     "source": "consenso historiográfico con cifras de víctimas todavía debatidas entre historiadores."},
    {"n": 23, "era": 5, "badge": "Década de 1970", "title": "El despegue turístico de Bali",
     "body": "Bajo el Orden Nuevo, el gobierno indonesio impulsó deliberadamente a Bali como destino turístico internacional, con la ampliación del aeropuerto de Ngurah Rai y la construcción de grandes hoteles en el sur de la isla desde finales de los años sesenta y durante los setenta. Este desarrollo, concentrado inicialmente en el sur (Kuta, Sanur, Nusa Dua), es el origen del turismo masivo que hoy convive con rincones todavía relativamente tranquilos como el valle de Sidemen o Munduk, que la pareja visitará precisamente buscando el contraste con el Bali más turístico.",
     "source": "consenso historiográfico sobre planificación turística indonesia (planes maestros de desarrollo turístico de Bali, años setenta)."},
    {"n": 24, "era": 5, "badge": "1980", "title": "Creación oficial del Parque Nacional de Komodo",
     "body": "El gobierno indonesio declaró oficialmente el Parque Nacional de Komodo en 1980, con el objetivo inicial de proteger al dragón de Komodo, aunque con el tiempo su misión se amplió a la conservación marina de todo el ecosistema, incluidos arrecifes de coral excepcionales entre Komodo, Rinca y Padar. Este es el marco legal que hoy protege exactamente el territorio, islas de Padar, Rinca y Komodo incluidas, que la pareja visitará desde Labuan Bajo.",
     "source": "legislación indonesia (decreto de creación del parque, 1980); UNESCO."},
    {"n": 25, "era": 5, "badge": "1991", "title": "Borobudur, Prambanan y Komodo, Patrimonio de la Humanidad",
     "body": "En un mismo año, 1991, la UNESCO inscribió tanto los templos de Borobudur y Prambanan como el Parque Nacional de Komodo en la lista de Patrimonio de la Humanidad, junto con el Parque Nacional de Ujung Kulon; fueron de los primeros sitios indonesios en recibir esta distinción. Es una curiosa coincidencia de calendario que conecta directamente los tres grandes destinos del itinerario: los templos de Java y las islas de Komodo recibieron el mismo reconocimiento internacional el mismo año.",
     "source": "UNESCO, Centro de Patrimonio Mundial (listado oficial de inscripciones)."},
    {"n": 26, "era": 5, "badge": "1998", "title": "La caída de Suharto y la Reformasi",
     "body": "La crisis financiera asiática de 1997 desestabilizó gravemente la economía indonesia y desató protestas masivas que forzaron la dimisión de Suharto en mayo de 1998, tras 32 años en el poder. Se inició así el periodo conocido como Reformasi, con la introducción de elecciones multipartidistas libres, una notable descentralización administrativa (que dio más autonomía a provincias como Bali y Nusa Tenggara Oriental) y una prensa mucho más libre.",
     "source": "consenso historiográfico y político sobre la transición indonesia."},
    {"n": 27, "era": 6, "badge": "2007-2011", "title": 'Komodo y las "Nuevas 7 Maravillas de la Naturaleza"', "flag": "Aclaración importante",
     "body": 'Komodo fue votado como una de las "Nuevas 7 Maravillas de la Naturaleza" en una campaña que concluyó en 2011. Conviene aclarar su naturaleza real: se trató de una votación privada y comercial organizada por la fundación suiza New Open World Corporation, sin ningún vínculo oficial con la UNESCO (que se desmarcó explícitamente de la iniciativa), y el proceso fue ampliamente criticado por su sistema de voto por SMS de pago, fácilmente influenciable por campañas nacionales de movilización masiva más que por criterios científicos de rareza o valor ecológico. Es un dato útil para matizar ante los guías o carteles locales que suelen presentar el título como un honor "oficial" equivalente al de la UNESCO, cuando en realidad son reconocimientos de naturaleza completamente distinta.',
     "source": "New Open World Corporation (organización de la votación); UNESCO (desmentido de vínculo oficial); prensa especializada en turismo."},
    {"n": 28, "era": 6, "badge": "2019-2022", "title": "La polémica del cierre de Komodo y la subida de tarifas",
     "body": 'En 2019, el gobernador de Nusa Tenggara Oriental, Viktor Laiskodat, propuso cerrar temporalmente la isla de Komodo para proteger a los dragones, en línea con una estrategia nacional de "turismo súper premium". La isla nunca llegó a cerrarse, pero sí se implementó, tras el parón de la pandemia, una fuerte subida de tarifas de entrada en 2022, junto con un límite anual de visitantes y un proyecto paralelo y polémico de infraestructura turística en la vecina isla de Rinca, apodado por la prensa "Jurassic Park", que generó críticas de la UNESCO y de conservacionistas por su impacto en el hábitat del dragón. Es relevante para la pareja porque explica por qué las tarifas de entrada al parque que pagarán en Labuan Bajo son notablemente más altas que hace pocos años, y por qué existen cupos diarios de visitantes en los senderos de avistamiento de dragones.',
     "source": "registros gubernamentales de Nusa Tenggara Oriental; prensa indonesia e internacional (Washington Post, entre otros)."},
    {"n": 29, "era": 6, "badge": "2018 en adelante", "title": "Labuan Bajo como destino turístico prioritario nacional",
     "body": 'El gobierno indonesio incluyó a Labuan Bajo, la puerta de entrada al Parque Nacional de Komodo, dentro de su estrategia de los "10 Nuevos Bali" y creó en 2018 una autoridad turística especial (Badan Otorita Pariwisata Labuan Bajo Flores) para acelerar inversión en infraestructura: ampliación del aeropuerto, carreteras y hoteles de alta gama. Este impulso explica el crecimiento reciente y notable de la oferta hotelera y de vuelos directos a Labuan Bajo que la pareja aprovechará en su propio viaje, en una localidad que hace apenas una década era un pequeño puerto pesquero de paso.',
     "source": "planificación gubernamental indonesia (Ministerio de Turismo); prensa de desarrollo turístico regional."},
    {"n": 30, "era": 6, "badge": "14-15 de agosto de 2026", "title": "El terremoto de Flores y Nusa Tenggara Oriental", "flag": "Actualidad, verificar antes de salir",
     "body": "En la madrugada del 15 de agosto de 2026 (hora local), un terremoto de magnitud 7,7-7,8 con epicentro frente a la costa norte de Nusa Tenggara Oriental, a unos 68 km al noroeste de Ende, sacudió Flores y generó un pequeño tsunami de unos 30 cm registrado en Labuan Bajo. El seísmo causó al menos 111 muertos y más de 1.600 heridos, con los mayores daños en las regencias de Manggarai y Manggarai Oriental, cerca de la propia Labuan Bajo, dañó edificios y el aeropuerto de la ciudad, y llegó a dejar temporalmente varados a cerca de mil turistas en la isla de Padar por la suspensión de los servicios portuarios. Es el dato de actualidad más directamente relevante para el viaje: conviene verificar antes de la salida el estado de la reconstrucción de infraestructuras hoteleras y portuarias en la zona de Labuan Bajo y Padar, ya que a la fecha de esta investigación (comienzos de septiembre de 2026) la reconstrucción en varias regencias de Flores seguía en curso, con carreteras cortadas por corrimientos de tierra en la carretera Trans-Flores.",
     "source": "Servicio Geológico de Estados Unidos (USGS) y GFZ alemán (datos sismológicos); agencias de noticias internacionales (Reuters/NBC News, NPR) y organismos de respuesta a desastres (Miyamoto International)."},
]


def render_historia_timeline():
    parts = []
    for m in MILESTONES_HISTORIA:
        era = ERAS_HISTORIA[m["era"]]
        flag_html = f'<span class="timeline-flag">{m["flag"]}</span>' if m.get("flag") else ""
        parts.append(
            '<div class="timeline-item" data-era="{era_n}" style="--era-color:{color}">'
            '<div class="timeline-dot"></div>'
            '<div class="timeline-card">'
            '<div class="timeline-card-head">'
            '<span class="timeline-era-tag">{era_name}</span>{flag}'
            '</div>'
            '<span class="timeline-year">{badge}</span>'
            '<h3 class="timeline-title">{title}</h3>'
            '<p class="timeline-body">{body}</p>'
            '<p class="timeline-source">Fuente: {source}</p>'
            '</div></div>'.format(
                era_n=m["era"], color=era["color"], era_name=era["name"], flag=flag_html,
                badge=m["badge"], title=m["title"], body=m["body"], source=m["source"],
            )
        )
    return "".join(parts)


def render_historia_filters():
    buttons = ['<button class="era-filter-btn active" data-era="todos" onclick="filterHistoria(\'todos\')">Todos los hitos</button>']
    for era_n, era in ERAS_HISTORIA.items():
        buttons.append(
            '<button class="era-filter-btn" data-era="{n}" style="--era-color:{color}" onclick="filterHistoria(\'{n}\')">{name}</button>'.format(
                n=era_n, color=era["color"], name=era["name"]
            )
        )
    return "".join(buttons)


_FUERA = {2, 3, 12, 16, 24, 25, 27, 28, 29, 30}  # hitos de Flores y Komodo, fuera de la ruta elegida
MILESTONES_HISTORIA = [m for m in MILESTONES_HISTORIA if m["n"] not in _FUERA]
for _i, _m in enumerate(MILESTONES_HISTORIA, 1):
    _m["n"] = _i
n_hitos = len(MILESTONES_HISTORIA)
filtros_historia = render_historia_filters()
timeline_historia = render_historia_timeline()

# Fuentes de movimiento separadas, incrustadas al reconstruir el HTML autónomo.
def read_source(filename):
    with open(os.path.join(BASE, filename), encoding="utf-8") as source:
        return source.read()

SCROLL_SCENES = read_source("scroll-scenes.html")
SCROLL_CSS = read_source("scroll-motion.css")
SCROLL_JS = read_source("scroll-motion.js")

# =============================================================================
# DIAGRAMA DE LAS OPCIONES AEREAS
# Cada ruta se dibuja como una tira de nodos: el tren en trazo discontinuo y
# los vuelos en trazo continuo, con la escala marcada en un color distinto.
# Es un grafico de informacion generado aqui, no una fotografia.
# =============================================================================
RUTAS_AEREAS = [
    {
        "estado": "buena",
        "titulo": "Singapore Airlines desde Barcelona",
        "resumen": "Una sola escala, corta, y equipaje facturado hasta Bali.",
        "nodos": [
            {"sigla": "ZAZ", "nombre": "Zaragoza", "tipo": "origen"},
            {"sigla": "BCN", "nombre": "Barcelona", "tipo": "enlace", "tramo": "AVE directo", "dato": "1 h 25 min"},
            {"sigla": "SIN", "nombre": "Singapur", "tipo": "escala", "tramo": "Singapore Airlines", "dato": "Escala corta"},
            {"sigla": "DPS", "nombre": "Bali", "tipo": "destino", "tramo": "Conexión directa", "dato": "2 h 40 min"},
        ],
        "claves": [
            "El equipaje va facturado hasta el destino final.",
            "Ante una incidencia, la reubicación es inmediata por ser billete único.",
            "Desde el 27 de octubre de 2026 vuela Singapur, Barcelona y Madrid con el mismo avión.",
        ],
    },
    {
        "estado": "buena",
        "titulo": "Qatar Airways o Emirates desde Madrid",
        "resumen": "Escala cómoda en Oriente Medio y llegada a Bali por la tarde.",
        "nodos": [
            {"sigla": "ZAZ", "nombre": "Zaragoza", "tipo": "origen"},
            {"sigla": "MAD", "nombre": "Madrid", "tipo": "enlace", "tramo": "AVE a Atocha", "dato": "1 h 15 min"},
            {"sigla": "DOH", "nombre": "Doha o Dubái", "tipo": "escala", "tramo": "Qatar o Emirates", "dato": "Escala de 2 a 3 h"},
            {"sigla": "DPS", "nombre": "Bali", "tipo": "destino", "tramo": "Vuelo directo", "dato": "Llegada por la tarde"},
        ],
        "claves": [
            "Hay que contar el enlace de Atocha a la T4 de Barajas.",
            "Para la Ruta A se compra un billete multidestino: se entra por Java y se sale por Bali.",
        ],
    },
    {
        "estado": "mala",
        "titulo": "Volar a Yakarta y comprar los domésticos aparte",
        "resumen": "El ahorro aparente se lo comen las maletas y el cambio de terminal.",
        "nodos": [
            {"sigla": "ZAZ", "nombre": "Zaragoza", "tipo": "origen"},
            {"sigla": "CGK", "nombre": "Yakarta", "tipo": "escala", "tramo": "Vuelo internacional", "dato": "De 100 a 150 € menos"},
            {"sigla": "T1", "nombre": "Cambio de terminal", "tipo": "aviso", "tramo": "Maletas y seguridad otra vez", "dato": "4 h de margen"},
            {"sigla": "DPS", "nombre": "Bali o Flores", "tipo": "destino", "tramo": "Low cost por separado", "dato": "25 a 35 € por maleta"},
        ],
        "claves": [
            "La diferencia de precio se evapora al sumar los domésticos y el equipaje facturado.",
            "Se pierde medio día a la ida y medio a la vuelta de un viaje de 11 noches.",
        ],
    },
    {
        "estado": "mala",
        "titulo": "Aerolíneas chinas con doble escala larga",
        "resumen": "Bajan de 750 € a costa de estirar el viaje más allá de las 32 horas.",
        "nodos": [
            {"sigla": "ZAZ", "nombre": "Zaragoza", "tipo": "origen"},
            {"sigla": "PEK", "nombre": "Pekín o Cantón", "tipo": "aviso", "tramo": "Air China o China Eastern", "dato": "Escala de 10 a 16 h"},
            {"sigla": "DPS", "nombre": "Bali", "tipo": "destino", "tramo": "Segundo vuelo largo", "dato": "Más de 32 h en total"},
        ],
        "claves": [
            "El cansancio se paga con los dos primeros días de viaje en baja forma.",
        ],
    },
]


def render_ruta_svg(nodos):
    """Dibuja una ruta como tira horizontal de nodos conectados."""
    ancho, alto = 1000, 132
    margen = 62
    paso = (ancho - margen * 2) / (len(nodos) - 1)
    y = 52
    colores = {"origen": "#0f766e", "enlace": "#0f766e", "escala": "#4f46e5",
               "destino": "#be123c", "aviso": "#b45309"}
    partes = [f'<svg class="ruta-svg" viewBox="0 0 {ancho} {alto}" role="img" preserveAspectRatio="xMidYMid meet">']
    # Trazos entre nodos: el primer salto es en tren, el resto en avion
    for i in range(len(nodos) - 1):
        x1, x2 = margen + paso * i, margen + paso * (i + 1)
        tren = nodos[i + 1].get("tramo", "").startswith("AVE")
        guion = ' stroke-dasharray="7 6"' if tren else ""
        partes.append(
            f'<line x1="{x1 + 15:.0f}" y1="{y}" x2="{x2 - 15:.0f}" y2="{y}" '
            f'stroke="#cbd5e1" stroke-width="2.5" stroke-linecap="round"{guion}/>'
        )
        medio = (x1 + x2) / 2
        partes.append(
            f'<text x="{medio:.0f}" y="{y - 15}" text-anchor="middle" class="ruta-tramo">'
            f'{nodos[i + 1].get("tramo", "")}</text>'
        )
        partes.append(
            f'<text x="{medio:.0f}" y="{y + 26}" text-anchor="middle" class="ruta-dato">'
            f'{nodos[i + 1].get("dato", "")}</text>'
        )
    # Nodos
    for i, n in enumerate(nodos):
        x = margen + paso * i
        color = colores.get(n["tipo"], "#0f766e")
        relleno = color if n["tipo"] in ("origen", "destino") else "#ffffff"
        texto = "#ffffff" if n["tipo"] in ("origen", "destino") else color
        partes.append(f'<circle cx="{x:.0f}" cy="{y}" r="15" fill="{relleno}" stroke="{color}" stroke-width="2.5"/>')
        partes.append(f'<text x="{x:.0f}" y="{y + 4}" text-anchor="middle" class="ruta-sigla" fill="{texto}">{n["sigla"]}</text>')
        partes.append(f'<text x="{x:.0f}" y="{y + 48}" text-anchor="middle" class="ruta-lugar">{n["nombre"]}</text>')
    partes.append('</svg>')
    return "".join(partes)


def render_rutas_aereas():
    tarjetas = []
    for r in RUTAS_AEREAS:
        buena = r["estado"] == "buena"
        marca = "Recomendada" if buena else "Descartada"
        claves = "".join(f'<li>{k}</li>' for k in r["claves"])
        tarjetas.append(
            f'<article class="ruta-aerea ruta-{r["estado"]}">'
            f'<div class="ruta-cabecera">'
            f'<span class="ruta-marca">{marca}</span>'
            f'<h3 class="ruta-titulo">{r["titulo"]}</h3>'
            f'<p class="ruta-resumen">{r["resumen"]}</p>'
            f'</div>'
            f'<div class="ruta-lienzo">{render_ruta_svg(r["nodos"])}</div>'
            f'<ul class="ruta-claves">{claves}</ul>'
            f'</article>'
        )
    return "".join(tarjetas)


rutas_aereas_html = render_rutas_aereas()

# =============================================================================
# CONTRATAR EL BARCO DE KOMODO
# Ejemplos reales con enlace comprobado. Se distingue expresamente quien es
# armador y quien intermediario, y se marca lo que no se ha podido confirmar.
# =============================================================================
BARCOS_KOMODO = [
    {
        "nombre": "Catnazse Liveaboard",
        "url": "https://catnazseliveaboard.com/",
        "papel": "Armador",
        "clase": "recomendado",
        "ficha": "Goleta de 34 m, 8 camarotes, 18 plazas",
        "precio": "540 USD por persona",
        "detalle": "Camarote Cafasa, tres días y dos noches, tarifa ya publicada para 2027",
        "notas": [
            "Es el único que publica tarifas de 2027, no solo de 2026.",
            "Los ocho camarotes llevan baño privado con agua caliente y aire acondicionado.",
            "Hace tanto salida compartida como barco entero.",
        ],
    },
    {
        "nombre": "Neptune Cruise Phinisi",
        "url": "https://neptunecruisekomodo.com/",
        "papel": "Armador",
        "clase": "recomendado",
        "ficha": "Goleta de 40 m, 7 camarotes, 20 plazas",
        "precio": "610 USD por persona",
        "detalle": "Camarote Deluxe, tres días y dos noches",
        "notas": [
            "Es el que mejor acredita ser propietario del barco y no intermediario: tripulación en plantilla y reserva directa sin agencia.",
            "Todos los camarotes con baño en suite, agua caliente y aire acondicionado.",
            "Los camarotes Mansard van en cubierta superior, que es la zona más alejada del motor.",
        ],
    },
    {
        "nombre": "Phinisi Labuan Bajo",
        "url": "https://phinisilabuanbajo.com/",
        "papel": "Sin confirmar",
        "clase": "barato",
        "ficha": "Goleta Pelita Arunika",
        "precio": "unos 290 € por persona",
        "detalle": "Camarote Padar y Siaba, tres días y dos noches",
        "notas": [
            "Es la opción asequible de la lista, con baño privado y agua caliente en todos los camarotes.",
            "Cuidado: su web no menciona aire acondicionado en ninguna descripción. Hay que preguntarlo antes de nada.",
            "Tampoco declaran ser propietarios del barco ni aclaran si el precio incluye las tasas del parque.",
        ],
    },
    {
        "nombre": "Komodo Luxury",
        "url": "https://www.komodoluxury.com/tour-packages/komodo-island-sailing-tour-packages/one-day-trip/",
        "papel": "Intermediario con flota propia",
        "clase": "dia",
        "ficha": "Excursión de un día en lancha rápida",
        "precio": "90 USD por persona",
        "detalle": "De 06:00 a 17:30, o 800 USD la lancha entera",
        "notas": [
            "Cubre Padar, Pink Beach, la isla de Komodo, Taka Makassar, Manta Point y Kanawa en una sola jornada.",
            "Es la alternativa si se decide no dormir a bordo, aunque deja fuera el amanecer en Padar.",
            "Las tasas del parque van aparte y su web no aclara quién saca el cupo.",
        ],
    },
]


def render_barcos_komodo():
    tarjetas = []
    for b in BARCOS_KOMODO:
        notas = "".join(f'<li>{n}</li>' for n in b["notas"])
        tarjetas.append(
            f'<article class="barco-card barco-{b["clase"]}">'
            f'<div class="barco-cabecera">'
            f'<span class="barco-papel">{b["papel"]}</span>'
            f'<h3 class="barco-nombre">{b["nombre"]}</h3>'
            f'<p class="barco-ficha">{b["ficha"]}</p>'
            f'</div>'
            f'<div class="barco-precio-caja">'
            f'<span class="barco-precio">{b["precio"]}</span>'
            f'<span class="barco-detalle">{b["detalle"]}</span>'
            f'</div>'
            f'<ul class="barco-notas">{notas}</ul>'
            f'<a class="barco-enlace" href="{b["url"]}" target="_blank" rel="noopener">Ver la web del operador</a>'
            f'</article>'
        )
    return "".join(tarjetas)


barcos_komodo_html = render_barcos_komodo()

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<script>
/* En el móvil se abre la app por defecto; ?web=1 fuerza la web y lo recuerda. */
(function(){{try{{var q=location.search,m=localStorage.getItem('indo27-modo');
if(/[?&]web=1/.test(q)){{localStorage.setItem('indo27-modo','web');return}}
if(m==='app'||(!m&&matchMedia('(max-width: 820px)').matches))location.replace('app/'+(location.hash.indexOf('invita=')>=0?location.hash:''));}}catch(e){{}}}})();
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Indonesia 2027: Java y Bali, entre templos y volcanes</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22c%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%220%22%20y2%3D%221%22%3E%3Cstop%20offset%3D%220%22%20stop-color%3D%22%23134e4a%22%2F%3E%3Cstop%20offset%3D%22.68%22%20stop-color%3D%22%23f4a261%22%2F%3E%3C%2FlinearGradient%3E%3CclipPath%20id%3D%22r%22%3E%3Crect%20width%3D%2264%22%20height%3D%2264%22%20rx%3D%2214%22%2F%3E%3C%2FclipPath%3E%3C%2Fdefs%3E%3Cg%20clip-path%3D%22url%28%23r%29%22%3E%3Crect%20width%3D%2264%22%20height%3D%2264%22%20fill%3D%22url%28%23c%29%22%2F%3E%3Ccircle%20cx%3D%2248%22%20cy%3D%2217.5%22%20r%3D%228%22%20fill%3D%22%23ffe2a8%22%2F%3E%3Cpath%20d%3D%22M1.3%2045%2023.8%2020.6H32V45Z%22%20fill%3D%22%232e5454%22%2F%3E%3Cpath%20d%3D%22M32%2020.6h8.2L62.7%2045H32Z%22%20fill%3D%22%23183436%22%2F%3E%3Cellipse%20cx%3D%2228.5%22%20cy%3D%2214.8%22%20rx%3D%226.3%22%20ry%3D%225.6%22%20fill%3D%22%23fff%22%2F%3E%3Crect%20y%3D%2244.8%22%20width%3D%2264%22%20height%3D%2220%22%20fill%3D%22%230d9488%22%2F%3E%3Cpath%20d%3D%22M12%2053q5-2.6%2010%200t10%200%2010%200%2010%200%22%20fill%3D%22none%22%20stroke%3D%22%23ccfbf1%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E">
<link rel="apple-touch-icon" href="app/icono-180.png">

<!-- Fuentes tipograficas con inspiracion costera y de viaje de lujo, autoalojadas en base64 (sin dependencia de red externa) -->
<style>
@font-face {{
  font-family: 'DM Serif Display';
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url(data:font/woff2;base64,{FONT_DM_SERIF_NORMAL}) format('woff2');
}}
@font-face {{
  font-family: 'DM Serif Display';
  font-style: italic;
  font-weight: 400;
  font-display: swap;
  src: url(data:font/woff2;base64,{FONT_DM_SERIF_ITALIC}) format('woff2');
}}
@font-face {{
  font-family: 'Plus Jakarta Sans';
  font-style: normal;
  font-weight: 400 800;
  font-display: swap;
  src: url(data:font/woff2;base64,{FONT_JAKARTA_VARIABLE}) format('woff2-variations'), url(data:font/woff2;base64,{FONT_JAKARTA_VARIABLE}) format('woff2');
}}
</style>

<style>
/* PALETA OFICIAL SARAH RENAE CLARK (TEMA CLARO COSTERO) */
:root {{
  --c-cyan: #14b8a6;          /* Turquesa vibrante de arrecife */
  --c-teal: #0f766e;          /* Verde mar profundo / cerceta */
  --c-teal-dark: #115e59;     /* Cerceta oscura para titulos */
  --c-white: #ffffff;         /* Blanco puro para tarjetas */
  --c-porcelain: #f8fafc;     /* Blanco roto suave para fondo general */
  --c-sand: #f1f5f9;          /* Arena suave para secciones alternas */
  --c-coral: #ea8c84;         /* Coral calido / terracota rosada */
  --c-coral-dark: #be123c;    /* Coral acento */
  --c-indigo: #4f46e5;        /* Azul indigo para distinguir el vuelo en el mapa */
  --c-peach: #fde8e1;         /* Melocoton suave / blush */
  --c-peach-border: #f8c8ba;  /* Borde de melocoton */

  --text-title: #0f172a;      /* Pizarra oscuro para maxima legibilidad */
  --text-body: #334155;       /* Texto de lectura relajado */
  --text-muted: #64748b;      /* Texto secundario y etiquetas */
  
  --border-light: #e2e8f0;    /* Bordes sutiles y limpios */
  --border-focus: #14b8a6;
  
  --radius-sm: 8px;
  --radius-md: 14px;
  --radius-lg: 20px;
  --radius-pill: 999px;
  
  --shadow-sm: 0 2px 8px rgba(15, 23, 42, 0.04);
  --shadow-card: 0 10px 25px -5px rgba(15, 23, 42, 0.06), 0 8px 10px -6px rgba(15, 23, 42, 0.04);
  --shadow-hover: 0 20px 35px -8px rgba(15, 23, 42, 0.12);
}}

* {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}}

body {{
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: var(--c-porcelain);
  color: var(--text-body);
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
  padding-bottom: 90px;
}}

h1, h2, h3, .font-serif {{
  font-family: 'DM Serif Display', Georgia, 'Times New Roman', serif;
  font-weight: 400;
  color: var(--text-title);
  letter-spacing: -0.01em;
}}

/* =========================================================
   HERO CINEMATICO A PANTALLA COMPLETA
   Video de fondo en bucle + velo oscuro para contraste.
   La barra superior flota transparente sobre el video y se
   vuelve solida al entrar en el contenido claro.
   ========================================================= */
.hero {{
  position: relative;
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  padding: 0;
  overflow: hidden;
  background: #03181c;
  isolation: isolate;
}}

.hero-video-layer {{
  position: absolute;
  inset: -2px;
  z-index: 0;
  overflow: hidden;
  will-change: transform;
}}

.hero-video-layer video,
.hero-video-layer .hero-poster-img {{
  position: absolute;
  top: 50%;
  left: 50%;
  width: 100%;
  height: 100%;
  min-width: 100%;
  min-height: 100%;
  transform: translate(-50%, -50%) scale(1.05);
  object-fit: cover;
  display: block;
  filter: saturate(122%) contrast(108%);
}}

/* Velo en dos capas: vertical para legibilidad y radial para foco central */
.hero-scrim {{
  position: absolute;
  inset: 0;
  z-index: 1;
  pointer-events: none;
  background: linear-gradient(180deg,
    rgba(2, 17, 20, 0.74) 0%,
    rgba(2, 17, 20, 0.16) 24%,
    rgba(2, 17, 20, 0.08) 50%,
    rgba(2, 17, 20, 0.5) 82%,
    rgba(2, 17, 20, 0.96) 100%);
}}

/* Foco oscuro solo detras del titular: el paisaje de los bordes queda vivo */
.hero-scrim::after {{
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(64% 44% at 50% 45%, rgba(2, 17, 20, 0.58) 0%, rgba(2, 17, 20, 0.28) 55%, rgba(2, 17, 20, 0) 78%);
}}

.hero-top-bar {{
  position: relative;
  z-index: 120;
  width: 100%;
  max-width: 1280px;
  margin: 0 auto;
  padding: 20px 20px 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 14px;
}}

@media (min-width: 921px) {{
  .hero-top-bar {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 120;
    max-width: none;
    padding: 15px 30px;
    transition: background 0.4s ease, padding 0.4s ease, box-shadow 0.4s ease;
  }}
  .hero-top-bar.bar-solid {{
    padding: 9px 30px;
    background: rgba(255, 255, 255, 0.93);
    backdrop-filter: blur(16px) saturate(170%);
    -webkit-backdrop-filter: blur(16px) saturate(170%);
    box-shadow: 0 4px 26px rgba(15, 23, 42, 0.1);
  }}
}}

.hero-meta-badge {{
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: #ffffff;
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  padding: 7px 16px;
  border-radius: var(--radius-pill);
  transition: color 0.4s ease, background 0.4s ease, border-color 0.4s ease;
}}

.hero-meta-badge.badge-coral {{ color: #ffd9d0; }}

.bar-solid .hero-meta-badge {{
  color: var(--c-teal);
  background: #ffffff;
  border-color: rgba(15, 118, 110, 0.2);
  box-shadow: var(--shadow-sm);
}}
.bar-solid .hero-meta-badge.badge-coral {{
  color: var(--c-coral-dark);
  border-color: var(--c-peach-border);
}}

.hero-nav-pill-group {{
  display: flex;
  gap: 6px;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.22);
  backdrop-filter: blur(14px) saturate(150%);
  -webkit-backdrop-filter: blur(14px) saturate(150%);
  padding: 5px;
  border-radius: var(--radius-pill);
  overflow-x: auto;
  transition: background 0.4s ease, border-color 0.4s ease;
}}

.bar-solid .hero-nav-pill-group {{
  background: #ffffff;
  border-color: var(--border-light);
  box-shadow: var(--shadow-sm);
}}

.nav-pill-link {{
  background: transparent;
  color: rgba(255, 255, 255, 0.84);
  border: none;
  padding: 7px 15px;
  border-radius: var(--radius-pill);
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  white-space: nowrap;
}}

.nav-pill-link:hover {{
  color: #ffffff;
  background: rgba(255, 255, 255, 0.16);
}}

.nav-pill-link.active {{
  background: #ffffff;
  color: var(--c-teal-dark);
}}

.bar-solid .nav-pill-link {{ color: var(--text-muted); }}
.bar-solid .nav-pill-link:hover {{ color: var(--c-teal); background: var(--c-sand); }}
.bar-solid .nav-pill-link.active {{ background: var(--c-teal); color: #ffffff; }}

.hero-main-content {{
  position: relative;
  z-index: 10;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  max-width: 1080px;
  margin: 0 auto;
  padding: 60px 22px 20px;
  text-align: center;
  will-change: transform, opacity;
}}

.hero-kicker {{
  display: inline-block;
  font-size: 0.76rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.26em;
  color: rgba(255, 255, 255, 0.86);
  text-shadow: 0 1px 8px rgba(2, 17, 20, 0.7);
  margin-bottom: 22px;
  padding-bottom: 14px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.24);
}}

.hero-main-content h1 {{
  font-size: clamp(2.7rem, 7.2vw, 5.7rem);
  line-height: 1.02;
  color: #ffffff;
  letter-spacing: -0.02em;
  text-shadow: 0 2px 12px rgba(2, 17, 20, 0.5), 0 8px 50px rgba(2, 17, 20, 0.4);
  margin-bottom: 24px;
}}

.hero-main-content h1 span.highlight {{
  display: block;
  font-style: italic;
  color: var(--c-coral);
}}

.hero-lead-text {{
  max-width: 720px;
  margin: 0 auto 32px;
  font-size: clamp(1rem, 1.15vw, 1.12rem);
  line-height: 1.65;
  color: rgba(255, 255, 255, 0.9);
  text-shadow: 0 1px 10px rgba(2, 17, 20, 0.6);
}}

.hero-stats-deck {{
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 10px;
}}

.stat-chip {{
  background: rgba(255, 255, 255, 0.11);
  border: 1px solid rgba(255, 255, 255, 0.24);
  backdrop-filter: blur(12px) saturate(140%);
  -webkit-backdrop-filter: blur(12px) saturate(140%);
  padding: 9px 17px;
  border-radius: var(--radius-pill);
  font-size: 0.84rem;
  color: rgba(255, 255, 255, 0.8);
  display: flex;
  align-items: center;
  gap: 6px;
}}

.stat-chip strong {{
  color: #ffffff;
  font-weight: 700;
}}

/* Aviso de scroll con gota descendente */
.hero-scroll-cue {{
  position: relative;
  z-index: 10;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  padding: 0 0 34px;
  font-size: 0.68rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: rgba(255, 255, 255, 0.62);
}}

.cue-rail {{
  position: relative;
  width: 1px;
  height: 52px;
  background: rgba(255, 255, 255, 0.22);
  overflow: hidden;
}}

.cue-rail::after {{
  content: "";
  position: absolute;
  top: -52px;
  left: 0;
  width: 1px;
  height: 52px;
  background: linear-gradient(to bottom, transparent, #ffffff);
  animation: cueDrop 2.3s cubic-bezier(0.65, 0, 0.35, 1) infinite;
}}

@keyframes cueDrop {{
  0% {{ transform: translateY(0); }}
  75%, 100% {{ transform: translateY(104px); }}
}}

/* =========================================================
   CRONOLOGIA DE LA HISTORIA DE INDONESIA
   Linea vertical con un punto por hito, coloreado segun la
   era, y filtros por epoca. El color de cada era llega por
   la variable --era-color declarada en cada elemento.
   ========================================================= */
.era-filter-bar {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 32px;
}}

.era-filter-btn {{
  --era-color: var(--c-teal);
  padding: 8px 16px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-light);
  background: #ffffff;
  color: var(--text-muted);
  font-size: 0.82rem;
  font-weight: 650;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}}

.era-filter-btn::before {{
  content: "";
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--era-color);
  flex: 0 0 8px;
}}

.era-filter-btn[data-era="todos"]::before {{ display: none; }}

.era-filter-btn:hover {{
  border-color: var(--era-color);
  color: var(--text-title);
}}

.era-filter-btn.active {{
  background: var(--era-color);
  border-color: var(--era-color);
  color: #ffffff;
}}

.era-filter-btn.active::before {{ background: rgba(255, 255, 255, 0.85); }}

.timeline-track {{
  position: relative;
  padding-left: 38px;
}}

.timeline-track::before {{
  content: "";
  position: absolute;
  left: 10px;
  top: 10px;
  bottom: 10px;
  width: 2px;
  background: linear-gradient(to bottom, var(--border-light), var(--c-cyan), var(--border-light));
  border-radius: 2px;
}}

.timeline-item {{
  position: relative;
  margin-bottom: 20px;
}}

.timeline-item:last-child {{ margin-bottom: 0; }}

.timeline-dot {{
  position: absolute;
  left: -34px;
  top: 24px;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: var(--era-color);
  border: 3px solid var(--c-porcelain);
  box-shadow: 0 0 0 2px var(--era-color);
}}

.timeline-card {{
  background: var(--c-white);
  border: 1px solid var(--border-light);
  border-left: 4px solid var(--era-color);
  border-radius: var(--radius-md);
  padding: 20px 24px;
  box-shadow: var(--shadow-sm);
  transition: box-shadow 0.25s ease, transform 0.25s ease;
}}

.timeline-card:hover {{
  box-shadow: var(--shadow-card);
  transform: translateX(3px);
}}

.timeline-card-head {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}}

.timeline-era-tag {{
  font-size: 0.68rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--era-color);
  /* Respaldo para navegadores sin color-mix: fondo arena y borde suave */
  background: var(--c-sand);
  border: 1px solid var(--border-light);
  background: color-mix(in srgb, var(--era-color) 10%, transparent);
  border-color: color-mix(in srgb, var(--era-color) 24%, transparent);
  padding: 4px 11px;
  border-radius: var(--radius-pill);
}}

/* Aviso de dato debatido o sin consenso cerrado */
.timeline-flag {{
  font-size: 0.68rem;
  font-weight: 700;
  color: var(--c-coral-dark);
  background: var(--c-peach);
  border: 1px solid var(--c-peach-border);
  padding: 4px 11px;
  border-radius: var(--radius-pill);
}}

.timeline-year {{
  display: block;
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
  margin-bottom: 4px;
}}

.timeline-title {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 1.28rem;
  line-height: 1.25;
  color: var(--text-title);
  margin-bottom: 10px;
}}

.timeline-body {{
  font-size: 0.94rem;
  line-height: 1.68;
  color: var(--text-body);
  margin-bottom: 12px;
}}

/* =========================================================
   CONTRATAR EL BARCO: aviso del cupo y fichas de operador
   ========================================================= */
.aviso-siora {{
  border-left: 4px solid var(--c-coral-dark);
  margin-bottom: 22px;
}}

.aviso-siora p {{ margin-bottom: 12px; }}

.aviso-clave {{
  background: var(--c-peach);
  border: 1px solid var(--c-peach-border);
  border-radius: var(--radius-sm);
  padding: 15px 18px;
  margin: 14px 0;
}}

.aviso-clave strong {{
  display: block;
  color: var(--c-coral-dark);
  font-size: 0.86rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 6px;
}}

.aviso-clave p {{ margin-bottom: 0 !important; font-size: 0.95rem; }}

.barcos-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(268px, 1fr));
  gap: 18px;
}}

.barco-card {{
  display: flex;
  flex-direction: column;
  background: var(--c-white);
  border: 1px solid var(--border-light);
  border-top: 4px solid var(--c-teal);
  border-radius: var(--radius-md);
  padding: 20px 22px;
  box-shadow: var(--shadow-sm);
}}

.barco-card.barco-barato {{ border-top-color: var(--c-coral); }}
.barco-card.barco-dia {{ border-top-color: var(--c-indigo); }}

.barco-papel {{
  display: inline-block;
  font-size: 0.64rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: var(--c-teal);
  margin-bottom: 7px;
}}

.barco-barato .barco-papel {{ color: var(--c-coral-dark); }}
.barco-dia .barco-papel {{ color: var(--c-indigo); }}

.barco-nombre {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 1.2rem;
  line-height: 1.2;
  color: var(--text-title);
  margin-bottom: 3px;
}}

.barco-ficha {{
  font-size: 0.83rem;
  color: var(--text-muted);
  margin-bottom: 13px;
}}

.barco-precio-caja {{
  background: var(--c-porcelain);
  border-radius: var(--radius-sm);
  padding: 11px 14px;
  margin-bottom: 13px;
}}

.barco-precio {{
  display: block;
  font-size: 1.06rem;
  font-weight: 800;
  color: var(--c-teal);
}}

.barco-barato .barco-precio {{ color: var(--c-coral-dark); }}
.barco-dia .barco-precio {{ color: var(--c-indigo); }}

.barco-detalle {{
  display: block;
  font-size: 0.8rem;
  color: var(--text-muted);
  line-height: 1.45;
  margin-top: 2px;
}}

.barco-notas {{
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 7px;
  flex: 1;
  margin-bottom: 15px;
}}

.barco-notas li {{
  position: relative;
  padding-left: 17px;
  font-size: 0.855rem;
  line-height: 1.55;
  color: var(--text-body);
}}

.barco-notas li::before {{
  content: "";
  position: absolute;
  left: 2px;
  top: 8px;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--border-light);
}}

.barco-enlace {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 10px 14px;
  border-radius: var(--radius-pill);
  background: var(--c-teal);
  color: #ffffff;
  font-size: 0.84rem;
  font-weight: 700;
  text-decoration: none;
  transition: background 0.18s ease, transform 0.12s ease;
}}

.barco-enlace::after {{ content: "↗"; font-size: 0.9em; }}
.barco-enlace:hover {{ background: var(--c-teal-dark); transform: translateY(-1px); }}
.barco-barato .barco-enlace {{ background: var(--c-coral-dark); }}
.barco-dia .barco-enlace {{ background: var(--c-indigo); }}

/* =========================================================
   DESTINOS DESCARTADOS: foto a la izquierda y motivo a la
   derecha, para que se vea de qué se está hablando.
   ========================================================= */
.descartes-grid {{
  display: flex;
  flex-direction: column;
  gap: 20px;
}}

.descarte-card {{
  display: grid;
  grid-template-columns: 300px 1fr;
  background: var(--c-white);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
}}

.descarte-foto {{
  position: relative;
  background: var(--c-sand);
  min-height: 232px;
}}

.descarte-foto img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  /* Los descartes se muestran algo apagados: ilustran, no invitan */
  filter: saturate(0.82);
}}

.descarte-cuerpo {{
  padding: 22px 26px;
}}

.descarte-marca {{
  display: inline-block;
  font-size: 0.66rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  padding: 4px 12px;
  border-radius: var(--radius-pill);
  background: var(--c-peach);
  color: var(--c-coral-dark);
  margin-bottom: 9px;
}}

.descarte-titulo {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 1.4rem;
  color: var(--text-title);
  margin-bottom: 5px;
}}

.descarte-motivo {{
  font-size: 0.97rem;
  font-weight: 600;
  color: var(--c-coral-dark);
  margin-bottom: 13px;
}}

.descarte-lista {{
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
}}

.descarte-lista li {{
  position: relative;
  padding-left: 19px;
  font-size: 0.92rem;
  line-height: 1.58;
  color: var(--text-body);
}}

.descarte-lista li::before {{
  content: "";
  position: absolute;
  left: 3px;
  top: 9px;
  width: 7px;
  height: 2px;
  border-radius: 2px;
  background: var(--c-coral-dark);
}}

@media (max-width: 820px) {{
  .descarte-card {{ grid-template-columns: 1fr; }}
  .descarte-foto {{ min-height: 0; height: 196px; }}
  .descarte-cuerpo {{ padding: 19px 18px; }}
  .descarte-titulo {{ font-size: 1.22rem; }}
}}

/* =========================================================
   OPCIONES AEREAS: una tarjeta por ruta, con la tira de
   nodos dibujada en SVG en lugar de parrafos seguidos.
   ========================================================= */
.rutas-aereas {{
  display: flex;
  flex-direction: column;
  gap: 18px;
}}

.ruta-aerea {{
  background: var(--c-white);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  padding: 24px 26px 20px;
  box-shadow: var(--shadow-sm);
  border-left: 4px solid var(--c-teal);
}}

.ruta-aerea.ruta-mala {{
  border-left-color: var(--c-coral-dark);
  background: #fffdfc;
}}

.ruta-marca {{
  display: inline-block;
  font-size: 0.68rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  padding: 4px 12px;
  border-radius: var(--radius-pill);
  background: rgba(20, 184, 166, 0.12);
  color: var(--c-teal);
  margin-bottom: 10px;
}}

.ruta-mala .ruta-marca {{
  background: var(--c-peach);
  color: var(--c-coral-dark);
}}

.ruta-titulo {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 1.34rem;
  line-height: 1.2;
  color: var(--text-title);
  margin-bottom: 6px;
}}

.ruta-resumen {{
  font-size: 0.95rem;
  color: var(--text-body);
  margin-bottom: 4px;
}}

/* En pantallas estrechas la tira se desplaza en horizontal dentro de su caja */
.ruta-lienzo {{
  overflow-x: auto;
  margin: 6px -6px 10px;
  padding: 0 6px;
}}

.ruta-svg {{
  display: block;
  width: 100%;
  min-width: 560px;
  height: auto;
}}

.ruta-sigla {{
  font-size: 12px;
  font-weight: 800;
  font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
  letter-spacing: 0.02em;
}}

.ruta-lugar {{
  font-size: 13px;
  font-weight: 700;
  fill: var(--text-title);
  font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
}}

.ruta-tramo {{
  font-size: 12.5px;
  font-weight: 700;
  fill: var(--text-body);
  font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
}}

.ruta-dato {{
  font-size: 11.5px;
  fill: var(--text-muted);
  font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
}}

.ruta-claves {{
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 7px;
  padding-top: 14px;
  border-top: 1px dashed var(--border-light);
}}

.ruta-claves li {{
  position: relative;
  padding-left: 20px;
  font-size: 0.9rem;
  line-height: 1.55;
  color: var(--text-body);
}}

.ruta-claves li::before {{
  content: "";
  position: absolute;
  left: 4px;
  top: 9px;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--c-teal);
}}

.ruta-mala .ruta-claves li::before {{ background: var(--c-coral-dark); }}

@media (max-width: 600px) {{
  .ruta-aerea {{ padding: 19px 17px 17px; }}
  .ruta-titulo {{ font-size: 1.16rem; }}
}}

/* Nota de procedencia al pie de una tarjeta de la guia */
.source-note {{
  font-size: 0.78rem;
  line-height: 1.5;
  color: var(--text-muted);
  padding-top: 10px;
  margin-top: 4px;
  border-top: 1px dashed var(--border-light);
}}

.timeline-source {{
  font-size: 0.78rem;
  line-height: 1.5;
  color: var(--text-muted);
  padding-top: 10px;
  border-top: 1px dashed var(--border-light);
}}

@media (max-width: 600px) {{
  .timeline-track {{ padding-left: 26px; }}
  .timeline-track::before {{ left: 5px; }}
  .timeline-dot {{ left: -25px; top: 22px; width: 12px; height: 12px; }}
  .timeline-card {{ padding: 17px 18px; }}
  .timeline-title {{ font-size: 1.14rem; }}
  .era-filter-btn {{ font-size: 0.76rem; padding: 7px 13px; }}
}}

/* Con siete pestañas, el rótulo necesita algo menos de aire */
@media (max-width: 400px) {{
  .bottomnav .bn-item {{ font-size: 0.6rem; }}
  .bottomnav .bn-item svg {{ width: 20px; height: 20px; }}
}}

/* La barra fija mide unos 66 px: reservamos hueco al saltar con scroll */
.day-card-single,
.hotel-card-item,
.app-screen-view,
section.section,
#seccion-hoteles {{
  scroll-margin-top: 96px;
}}

/* El contenido claro monta sobre el hero oscuro: el corte de contraste */
main.container {{
  position: relative;
  z-index: 15;
  background: var(--c-porcelain);
  border-radius: 36px 36px 0 0;
  margin-top: -44px;
  padding-top: 34px;
  box-shadow: 0 -26px 70px rgba(2, 17, 20, 0.42);
}}

@media (max-width: 920px) {{
  .hero {{ min-height: auto; }}
  /* En movil la barra es solo navegacion: los datos ya salen en el hero
     y en la barra ocupaban tres filas */
  .hero-top-bar {{
    max-width: none;
    background: #03181c;
    padding: 12px 12px 13px;
    gap: 10px;
    justify-content: flex-start;
  }}
  .hero-top-bar .hero-meta-badge {{ display: none; }}
  .hero-nav-pill-group {{ width: 100%; }}
  .hero-main-content {{ padding: 40px 20px 58px; }}
  .hero-kicker {{ letter-spacing: 0.18em; margin-bottom: 18px; font-size: 0.68rem; }}
  .hero-main-content h1 {{ margin-bottom: 18px; }}
  .hero-lead-text {{ font-size: 0.94rem; line-height: 1.6; margin-bottom: 26px; }}
  .hero-stats-deck {{ gap: 8px; }}
  .stat-chip {{ font-size: 0.79rem; padding: 8px 14px; }}
  .hero-scroll-cue {{ display: none; }}
  main.container {{ border-radius: 26px 26px 0 0; margin-top: -30px; padding-top: 26px; }}
}}

@media (prefers-reduced-motion: reduce) {{
  .cue-rail::after {{ animation: none; }}
  .hero-video-layer {{ transform: none !important; }}
}}

/* Contenedor general */
.container {{
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 16px;
}}

/* CAJA DE SELECCION DE RUTAS */
#selector-de-ruta, .ruta-comparativa, #block-opcion-a, #block-opcion-b,
#seccion-fechas, #seccion-vuelos, #app-view-criterio, #bn-criterio, .nav-oculto,
#seccion-hoteles .filter-button-bar, .hotel-oculto, .guia-oculta {{ display: none !important; }}
.opciones-viaje {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 0 0 26px; }}
.op-btn {{ text-align: left; background: #ffffff; border: 2px solid var(--border-light, #e2e8f0); border-radius: 14px; padding: 14px 16px; cursor: pointer; font-family: inherit; display: flex; flex-direction: column; gap: 3px; transition: border-color .2s, box-shadow .2s; }}
.op-btn:hover {{ border-color: var(--c-teal); }}
.op-btn.active {{ border-color: var(--c-teal); box-shadow: 0 6px 18px rgba(15,118,110,0.14); background: #f0fdfa; }}
.op-num {{ font-size: 0.7rem; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; color: var(--c-teal); }}
.op-btn strong {{ font-size: 1.02rem; color: var(--text-title, #0f172a); }}
.op-desc {{ font-size: 0.82rem; color: var(--text-muted, #64748b); line-height: 1.35; }}
@media (max-width: 600px) {{ .opciones-viaje {{ gap: 8px; }} .op-btn {{ padding: 10px 11px; }} .op-btn strong {{ font-size: 0.9rem; }} .op-desc {{ font-size: 0.72rem; }} }}
.route-selector-container {{
  margin: 30px 0 35px;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 16px;
}}

.route-card-toggle {{
  background: #ffffff;
  border: 2px solid var(--border-light);
  border-radius: var(--radius-lg);
  padding: 22px 26px;
  cursor: pointer;
  text-align: left;
  transition: all 0.25s ease;
  box-shadow: var(--shadow-sm);
}}

.route-card-toggle:hover {{
  transform: translateY(-2px);
  box-shadow: var(--shadow-card);
}}

.route-card-toggle.active {{
  border-color: var(--c-teal);
  background: linear-gradient(180deg, #ffffff 0%, rgba(20, 184, 166, 0.05) 100%);
  box-shadow: 0 8px 25px rgba(15, 118, 110, 0.12);
}}

.route-card-toggle.active.coral-active {{
  border-color: var(--c-coral);
  background: linear-gradient(180deg, #ffffff 0%, rgba(234, 140, 132, 0.07) 100%);
  box-shadow: 0 8px 25px rgba(234, 140, 132, 0.15);
}}

.toggle-tag {{
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--c-teal);
  margin-bottom: 6px;
  display: block;
}}

.route-card-toggle.coral-active .toggle-tag {{
  color: var(--c-coral-dark);
}}

.toggle-title {{
  font-size: 1.35rem;
  line-height: 1.2;
  margin-bottom: 6px;
  color: var(--text-title);
}}

.toggle-desc {{
  font-size: 0.88rem;
  color: var(--text-muted);
  line-height: 1.45;
}}

/* SECCIONES Y TITULOS */
.section {{
  margin-bottom: 60px;
}}

.section-head {{
  margin-bottom: 26px;
}}

.section-tag {{
  font-size: 0.78rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--c-teal);
  display: block;
  margin-bottom: 6px;
}}

.section-head h2 {{
  font-size: 2.1rem;
  color: var(--c-teal-dark);
  line-height: 1.18;
  margin-bottom: 8px;
}}

.section-head p {{
  font-size: 1rem;
  color: var(--text-muted);
  max-width: 820px;
}}

/* =======================================================
   LAYOUT DE DOS COLUMNAS EN ESCRITORIO (ESTILO CHINA 2027)
   Columna izquierda: Dias del itinerario
   Columna derecha: Mapa interactivo sticky que se mueve con el scroll
   ======================================================= */
.routegrid {{
  display: flex;
  flex-direction: column;
  gap: 24px;
}}

@media (min-width: 1020px) {{
  .routegrid {{
    display: grid;
    grid-template-columns: minmax(0, 1fr) 460px;
    gap: 36px;
    align-items: start;
  }}

  .routegrid > .route-days-col {{
    order: 1;
    min-width: 0;
  }}

  .routegrid > .route-map-col {{
    order: 2;
    position: sticky;
    top: 24px;
    z-index: 50;
  }}
}}

/* MAPA INTERACTIVO SVG */
.map-interactive-box {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-card);
}}

.map-control-bar {{
  padding: 14px 18px;
  background: linear-gradient(180deg, #ffffff 0%, var(--c-sand) 100%);
  border-bottom: 1px solid var(--border-light);
  display: flex;
  flex-direction: column;
  gap: 10px;
}}

.map-active-status {{
  display: flex;
  align-items: center;
  gap: 10px;
}}

.map-status-pill {{
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  padding: 4px 12px;
  border-radius: var(--radius-pill);
  background: var(--c-teal);
  color: #ffffff;
  flex-shrink: 0;
}}

.map-status-text {{
  font-size: 0.88rem;
  font-weight: 700;
  color: var(--text-title);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}

/* Barra de progreso de la ruta */
.map-progress-bar-wrap {{
  width: 100%;
  height: 3px;
  background: rgba(15, 118, 110, 0.1);
  border-radius: 999px;
  overflow: hidden;
}}

.map-progress-fill {{
  height: 100%;
  width: 7.14%;
  background: linear-gradient(90deg, var(--c-cyan) 0%, var(--c-teal) 100%);
  transition: width 0.35s ease;
}}

.map-day-scrubber {{
  display: flex;
  gap: 4px;
  overflow-x: auto;
  padding: 2px 0;
  max-width: 100%;
}}

.scrub-btn {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  color: var(--text-muted);
  padding: 4px 8px;
  border-radius: var(--radius-pill);
  font-size: 0.72rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
  white-space: nowrap;
}}

.scrub-btn:hover {{
  border-color: var(--c-teal);
  color: var(--c-teal);
}}

.scrub-btn.active {{
  background: var(--c-teal);
  border-color: var(--c-teal);
  color: #ffffff;
}}

.svg-map-wrapper {{
  position: relative;
  background: #e6f6f4; /* Azul verdoso de mar sereno tropical */
  overflow: hidden;
}}

#mapSvg {{
  width: 100%;
  height: auto;
  min-height: 260px;
  display: block;
}}

/* Clases del mapa SVG */
.map-land {{
  fill: #ffffff;
  stroke: rgba(15, 118, 110, 0.22);
  stroke-width: 1;
}}

.map-watermark {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 13px;
  fill: rgba(15, 118, 110, 0.22);
  letter-spacing: 3px;
  font-style: italic;
  pointer-events: none;
}}

.map-leg {{
  fill: none;
  stroke-linecap: round;
  stroke-linejoin: round;
  transition: opacity 0.3s ease, stroke-width 0.3s ease;
}}

.map-leg.avion {{
  stroke: var(--c-indigo);
  stroke-width: 2.8;
  stroke-dasharray: 9 6;
}}

.map-leg.barco {{
  stroke: var(--c-cyan);
  stroke-width: 3.5;
  stroke-dasharray: 2 4;
}}

.map-leg.tierra {{
  stroke: var(--c-coral);
  stroke-width: 2.6;
}}

.map-leg.inactive {{
  opacity: 0.14;
}}

.map-leg.done {{
  opacity: 0.75;
}}

.map-leg.active-now {{
  opacity: 1;
  stroke-width: 5;
  filter: drop-shadow(0 2px 6px rgba(20, 184, 166, 0.65));
}}

.map-node {{
  cursor: pointer;
  transition: transform 0.2s ease;
}}

.map-node circle.hit {{
  fill: transparent;
}}

.map-node circle.pin {{
  fill: #ffffff;
  stroke: var(--c-teal);
  stroke-width: 2.5;
  transition: all 0.25s ease;
}}

.map-node:hover circle.pin {{
  fill: var(--c-cyan);
  stroke: #ffffff;
}}

.map-node.active-stop circle.pin {{
  fill: var(--c-coral-dark);
  stroke: #ffffff;
  stroke-width: 3.5;
}}

.map-node text {{
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 11px;
  font-weight: 700;
  fill: var(--text-title);
  paint-order: stroke;
  stroke: #ffffff;
  stroke-width: 3px;
  stroke-linejoin: round;
}}

@keyframes mapPulse {{
  0% {{ r: 6; opacity: 0.95; stroke-width: 2.5; }}
  100% {{ r: 26; opacity: 0; stroke-width: 1; }}
}}

.beacon-pulse {{
  fill: none;
  stroke: var(--c-coral-dark);
  pointer-events: none;
  animation: mapPulse 1.8s infinite ease-out;
}}

.map-footer-legend {{
  padding: 10px 16px;
  background: #ffffff;
  border-top: 1px solid var(--border-light);
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  font-size: 0.78rem;
  color: var(--text-muted);
}}

.legend-item {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
}}

.legend-line {{
  width: 20px;
  height: 0;
  display: inline-block;
}}

.legend-line.av {{ border-top: 2.5px dashed var(--c-indigo); }}
.legend-line.ba {{ border-top: 3px dotted var(--c-cyan); }}
.legend-line.ti {{ border-top: 2.5px solid var(--c-coral); }}

/* TABLA COMPARATIVA */
.table-wrap {{
  overflow-x: auto;
  background: #ffffff;
  border-radius: var(--radius-lg);
  border: 1px solid var(--border-light);
  box-shadow: var(--shadow-sm);
}}

table.clean-table {{
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.92rem;
}}

table.clean-table th, table.clean-table td {{
  padding: 16px 20px;
  border-bottom: 1px solid var(--border-light);
}}

table.clean-table th {{
  background: var(--c-sand);
  color: var(--text-title);
  font-weight: 700;
  font-size: 0.88rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}}

/* TARJETAS DE DIA INDIVIDUAL */
.day-card-single {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  border-radius: var(--radius-lg);
  overflow: hidden;
  margin-bottom: 28px;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-card);
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease, opacity 0.6s ease;
  scroll-margin-top: 24px;
}}

.day-card-single.active-reading {{
  border-color: var(--c-teal);
  box-shadow: 0 12px 30px -5px rgba(15, 118, 110, 0.15);
}}

/* REVELADO SUAVE AL HACER SCROLL */
.reveal-init {{
  opacity: 0;
  transform: translateY(20px);
}}

.reveal-init.is-visible {{
  opacity: 1;
  transform: none;
}}

@media (prefers-reduced-motion: reduce) {{
  .reveal-init {{
    opacity: 1 !important;
    transform: none !important;
    transition: none !important;
  }}
}}

.day-gallery {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 8px; padding: 10px 12px 0; }}
.day-gal-item {{ margin: 0; cursor: zoom-in; }}
.day-gal-item img {{ width: 100%; aspect-ratio: 3 / 2; object-fit: cover; border-radius: 8px; display: block; }}
@media (max-width: 600px) {{ .day-gallery {{ grid-template-columns: repeat(3, 1fr); gap: 6px; }} .day-gal-item figcaption {{ font-size: 0.66rem; }} }}
.day-gal-item figcaption {{ font-size: 0.72rem; line-height: 1.3; color: var(--text-muted, #64748b); margin-top: 4px; }}
#visorFoto {{ position: fixed; inset: 0; background: rgba(255,255,255,0.96); z-index: 9999; display: none; align-items: center; justify-content: center; flex-direction: column; padding: 24px; cursor: zoom-out; }}
#visorFoto.abierto {{ display: flex; }}
#visorFoto img {{ max-width: 94vw; max-height: 82vh; border-radius: 10px; box-shadow: 0 10px 40px rgba(0,0,0,0.25); }}
#visorFoto p {{ margin-top: 12px; color: #1f2937; font-size: 0.95rem; text-align: center; }}
.day-photo-wrap {{
  position: relative;
  background: var(--c-sand);
  height: 260px;
}}

.day-photo-wrap img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.day-content-wrap {{
  padding: 24px 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}

.day-meta-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 8px;
}}

.day-date-title {{
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--c-teal);
}}

.day-pill-badge {{
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 4px 12px;
  border-radius: var(--radius-pill);
  background: var(--c-peach);
  color: var(--c-coral-dark);
}}

.day-pill-badge.cyan {{
  background: rgba(20, 184, 166, 0.12);
  color: var(--c-teal);
}}

/* =========================================================
   SISTEMA DE LUGAR + MINI-CHIPS DE CADA DIA
   La pastilla superpuesta sobre la foto indica SIEMPRE el
   lugar principal del dia. Los chips resumen vuelo,
   alojamiento (clicable) y actividad destacada.
   ========================================================= */

.day-photo-wrap::before {{
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 110px;
  background: linear-gradient(to bottom, rgba(15, 23, 42, 0.5), rgba(15, 23, 42, 0));
  z-index: 1;
  pointer-events: none;
}}

.day-place-tag {{
  position: absolute;
  top: 14px;
  left: 14px;
  z-index: 2;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 7px 15px;
  border-radius: var(--radius-pill);
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: #ffffff;
  background: rgba(15, 23, 42, 0.52);
  backdrop-filter: blur(12px) saturate(150%);
  -webkit-backdrop-filter: blur(12px) saturate(150%);
  border: 1px solid rgba(255, 255, 255, 0.24);
  box-shadow: 0 4px 16px rgba(15, 23, 42, 0.3);
}}

.day-place-tag .place-dot {{
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--c-cyan);
  box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.32);
}}

.pl-bali .place-dot {{ background: #86efac; box-shadow: 0 0 0 3px rgba(134, 239, 172, 0.3); }}
.pl-java .place-dot {{ background: #fbbf24; box-shadow: 0 0 0 3px rgba(251, 191, 36, 0.3); }}
.pl-flores .place-dot {{ background: #a5b4fc; box-shadow: 0 0 0 3px rgba(165, 180, 252, 0.3); }}
.pl-singapur .place-dot {{ background: #f0abfc; box-shadow: 0 0 0 3px rgba(240, 171, 252, 0.3); }}
.pl-espana .place-dot {{ background: #e2e8f0; box-shadow: 0 0 0 3px rgba(226, 232, 240, 0.28); }}

.day-chip-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 0 0 16px 0;
}}

.day-chip {{
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 6px 13px;
  border-radius: var(--radius-pill);
  font-size: 0.775rem;
  font-weight: 650;
  line-height: 1.25;
  background: var(--c-sand);
  border: 1px solid var(--border-light);
  color: var(--text-body);
  white-space: nowrap;
}}

.day-chip svg {{
  width: 14px;
  height: 14px;
  flex: 0 0 14px;
  fill: none;
  stroke: var(--c-teal);
  stroke-width: 2;
  stroke-linecap: round;
  stroke-linejoin: round;
}}

/* Chip de vuelo: indigo, igual que el tramo aereo del mapa */
.day-chip.chip-flight {{
  background: rgba(79, 70, 229, 0.08);
  border-color: rgba(79, 70, 229, 0.22);
  color: #3730a3;
}}
.day-chip.chip-flight svg {{ stroke: var(--c-indigo); }}

/* Chip de noche a bordo del barco */
.day-chip.chip-boat {{
  background: rgba(20, 184, 166, 0.09);
  border-color: rgba(20, 184, 166, 0.24);
  color: var(--c-teal-dark);
}}

/* Chip de alojamiento clicable: lleva a su ficha en la coleccion */
a.day-chip {{
  cursor: pointer;
  text-decoration: none;
  background: var(--c-peach);
  border-color: var(--c-peach-border);
  color: var(--c-coral-dark);
  transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease, color 0.18s ease;
}}
a.day-chip svg {{ stroke: var(--c-coral-dark); }}
a.day-chip::after {{
  content: "↗";
  font-size: 0.72rem;
  font-weight: 800;
  opacity: 0.55;
  margin-left: 1px;
}}
a.day-chip:hover, a.day-chip:focus-visible {{
  background: var(--c-coral-dark);
  border-color: var(--c-coral-dark);
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 6px 16px -4px rgba(190, 18, 60, 0.45);
  outline: none;
}}
a.day-chip:hover svg, a.day-chip:focus-visible svg {{ stroke: #ffffff; }}
a.day-chip:hover::after, a.day-chip:focus-visible::after {{ opacity: 1; }}

/* Resalte de la ficha de hotel al llegar desde un chip */
.hotel-card-item.hotel-flash {{
  animation: hotelFlashAnim 2.2s ease;
}}
@keyframes hotelFlashAnim {{
  0%, 100% {{ box-shadow: var(--shadow-card); }}
  12%, 62% {{ box-shadow: 0 0 0 3px var(--c-cyan), 0 20px 45px -12px rgba(20, 184, 166, 0.55); }}
}}

@media (max-width: 600px) {{
  .day-chip {{ font-size: 0.73rem; padding: 5px 11px; }}
  .day-place-tag {{ font-size: 0.66rem; padding: 6px 12px; top: 12px; left: 12px; }}
}}

.day-headline {{
  font-size: 1.45rem;
  line-height: 1.25;
  color: var(--text-title);
  margin-bottom: 14px;
}}

/* BLOQUES DE PLANES POR HORARIOS */
.day-slots-list {{
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 18px;
}}

.day-slot-box {{
  background: var(--c-sand);
  border-left: 3px solid var(--c-teal);
  padding: 10px 14px;
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
}}

.day-slot-box.coral-accent {{
  border-left-color: var(--c-coral);
}}

.slot-time {{
  font-size: 0.75rem;
  font-weight: 800;
  text-transform: uppercase;
  color: var(--c-teal-dark);
  letter-spacing: 0.06em;
  margin-bottom: 3px;
  display: block;
}}

.day-slot-box.coral-accent .slot-time {{
  color: var(--c-coral-dark);
}}

.slot-text {{
  font-size: 0.9rem;
  color: var(--text-body);
  line-height: 1.5;
}}

/* FILA DE CONEXIONES Y LOGISTICA */
.day-info-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  background: var(--c-porcelain);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  padding: 12px 16px;
  font-size: 0.82rem;
}}

.info-item strong {{
  color: var(--text-title);
  display: block;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 2px;
}}

.info-item span {{
  color: var(--text-muted);
  line-height: 1.45;
  display: block;
}}

/* ALOJAMIENTOS CON FOTOS TOTALMENTE LIMPIAS */
.filter-button-bar {{
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 26px;
}}

.chip-btn {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  color: var(--text-muted);
  padding: 8px 18px;
  border-radius: var(--radius-pill);
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: var(--shadow-sm);
}}

.chip-btn:hover {{
  border-color: var(--c-teal);
  color: var(--c-teal);
}}

.chip-btn.active {{
  background: var(--c-teal);
  color: #ffffff;
  border-color: var(--c-teal);
}}

.alt-wrap {{ margin-top: 56px; }}
.alt-head {{ max-width: 760px; margin-bottom: 22px; }}
.alt-head h3 {{ font-size: 1.7rem; color: var(--text-title); margin: 6px 0 8px; }}
.alt-head p {{ font-size: 0.92rem; color: var(--text-body); line-height: 1.55; }}
.alt-stop {{ margin-bottom: 28px; }}
.alt-stop-head {{ display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; border-bottom: 1px solid var(--border-light); padding-bottom: 8px; margin-bottom: 14px; }}
.alt-stop-head strong {{ font-size: 1.12rem; color: var(--text-title); }}
.alt-stop-head span {{ font-size: 0.8rem; color: var(--text-muted); }}
.alt-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 16px; }}
.alt-card {{ display: flex; flex-direction: column; background: #ffffff; border: 1px solid var(--border-light); border-radius: 14px; overflow: hidden; text-decoration: none; color: inherit; box-shadow: var(--shadow-card); transition: transform .2s ease, box-shadow .2s ease; }}
.alt-card:hover {{ transform: translateY(-3px); box-shadow: var(--shadow-hover); }}
.alt-photo {{ position: relative; aspect-ratio: 3 / 2; background: var(--c-sand); }}
.alt-photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.alt-score {{ position: absolute; top: 10px; left: 10px; background: #0f3b6e; color: #ffffff; font-weight: 800; font-size: 0.82rem; padding: 3px 8px; border-radius: 8px 8px 8px 0; }}
.alt-body {{ padding: 13px 15px 15px; display: flex; flex-direction: column; gap: 4px; flex-grow: 1; }}
.alt-body h4 {{ font-size: 1.02rem; color: var(--text-title); line-height: 1.25; margin: 0; }}
.alt-place {{ font-size: 0.78rem; font-weight: 600; color: var(--c-teal); margin: 0; }}
.alt-price {{ font-size: 0.86rem; font-weight: 700; color: var(--c-coral-dark, #c2410c); margin: 2px 0; }}
.alt-why {{ font-size: 0.84rem; color: var(--text-body); line-height: 1.45; margin: 0; flex-grow: 1; }}
.alt-aviso {{ font-size: 0.78rem; color: #92400e; background: #fffbeb; border-left: 3px solid #f59e0b; padding: 6px 8px; border-radius: 0 6px 6px 0; margin: 6px 0 0; line-height: 1.4; }}
.alt-meta {{ font-size: 0.72rem; color: var(--text-muted); margin-top: 6px; }}

.fx-wrap {{ margin-bottom: 28px; }}
.fx-intro {{ font-size: .88rem; color: var(--text-muted); margin: 4px 0 14px; }}
.fx-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; }}
.fx-card {{ background: #fff; border: 1px solid var(--border-light); border-radius: 14px; padding: 16px; box-shadow: var(--shadow-card); display: flex; flex-direction: column; gap: 10px; }}
.fx-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }}
.fx-top h4 {{ margin: 2px 0 0; font-size: 1.15rem; color: var(--text-title); }}
.fx-tag {{ font-size: .66rem; font-weight: 800; text-transform: uppercase; letter-spacing: .08em; color: var(--c-teal); }}
.fx-via {{ font-size: .78rem; color: var(--text-muted); }}
.fx-price {{ font-size: 1.5rem; font-weight: 800; color: var(--c-coral-dark, #c2410c); text-align: right; line-height: 1; white-space: nowrap; }}
.fx-price small {{ display: block; font-size: .66rem; font-weight: 600; color: var(--text-muted); margin-top: 3px; }}
.fx-leg {{ display: grid; grid-template-columns: 52px 1fr auto 1fr; align-items: center; gap: 8px; background: var(--c-sand); border-radius: 10px; padding: 9px 10px; }}
.fx-lbl {{ font-size: .66rem; font-weight: 800; text-transform: uppercase; color: var(--text-muted); }}
.fx-pt {{ display: flex; flex-direction: column; line-height: 1.15; }}
.fx-pt b {{ font-size: 1.05rem; color: var(--text-title); }}
.fx-pt span {{ font-size: .78rem; font-weight: 600; }}
.fx-pt small {{ font-size: .7rem; color: var(--text-muted); }}
.fx-r {{ text-align: right; }}
.fx-esc span {{ display: inline-block; font-size: .68rem; text-align: center; background: #fff; border: 1px dashed var(--border-light); border-radius: 999px; padding: 3px 8px; max-width: 120px; line-height: 1.2; }}
.fx-chips {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.fx-chips span {{ font-size: .7rem; background: #f0fdfa; color: var(--c-teal); border-radius: 999px; padding: 3px 9px; font-weight: 600; }}
.fx-lay {{ text-align: center; font-size: .78rem; font-weight: 700; color: var(--c-coral-dark, #c2410c); background: #fff7ed; border-radius: 10px; padding: 7px 10px; }}
.fx-comprado {{ grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); }}
.fx-note {{ font-size: .78rem; color: var(--text-muted); margin: 0; }}
@media (max-width: 600px) {{ .fx-grid {{ grid-template-columns: 1fr; }} .fx-leg {{ grid-template-columns: 1fr auto 1fr; }} .fx-lbl {{ grid-column: 1 / -1; }} .fx-esc span {{ max-width: 96px; }} }}

.pl-sync {{ display:flex; align-items:center; gap:8px; font-size:.82rem; color:var(--text-muted); margin:-6px 0 16px; }}
.pl-sync i {{ width:9px; height:9px; border-radius:50%; background:#cbd5e1; display:inline-block; }}
.pl-sync i.ok {{ background:#10b981; }} .pl-sync i.err {{ background:#ef4444; }}
.pl-prox {{ background:#f0fdfa; border:1px solid #ccfbf1; border-radius:14px; padding:14px 16px; margin-bottom:26px; }}
.pl-prox h4 {{ margin:0 0 8px; font-size:.95rem; color:var(--c-teal); }}
.pl-prox ul {{ list-style:none; margin:0; padding:0; display:grid; gap:8px; }}
.pl-prox li {{ display:flex; gap:12px; align-items:center; }}
.pl-prox .cd {{ min-width:58px; text-align:center; font-weight:800; font-size:1rem; color:var(--text-title); background:#fff; border-radius:10px; padding:5px 4px; line-height:1.1; }}
.pl-prox .cd small {{ display:block; font-size:.62rem; font-weight:600; color:var(--text-muted); }}
.pl-prox .cd.ya {{ color:#b91c1c; }}
.pl-prox b {{ display:block; font-size:.9rem; }} .pl-prox span {{ font-size:.78rem; color:var(--text-muted); }}
.pl-h {{ font-size:1.3rem; color:var(--text-title); margin:30px 0 10px; }}
.pl-lede {{ font-size:.86rem; color:var(--text-muted); margin:0 0 10px; }}
.pl-check {{ list-style:none; margin:0; padding:0; display:grid; gap:8px; }}
.pl-check li {{ display:grid; grid-template-columns:34px 108px 1fr auto; gap:12px; align-items:start; background:#fff; border:1px solid var(--border-light); border-radius:12px; padding:12px 14px; }}
.pl-static li {{ grid-template-columns:108px 1fr; }}
.pl-check strong {{ font-size:.95rem; color:var(--text-title); }}
.pl-check p {{ margin:3px 0 0; font-size:.84rem; color:var(--text-body); line-height:1.45; }}
.pl-check .when {{ font-size:.72rem; font-weight:800; text-transform:uppercase; letter-spacing:.05em; color:var(--c-coral-dark,#c2410c); padding-top:3px; }}
.pl-check .ck {{ width:30px; height:30px; border-radius:50%; border:2px solid #cbd5e1; background:#fff; color:transparent; font-weight:900; cursor:pointer; }}
.pl-check .ck.on {{ background:var(--c-teal); border-color:var(--c-teal); color:#fff; }}
.pl-check li.hecho {{ opacity:.55; }} .pl-check li.hecho strong {{ text-decoration:line-through; }}
.pl-check .del {{ background:none; border:none; color:var(--text-muted); font-size:.75rem; cursor:pointer; text-decoration:underline; }}
#plist li {{ grid-template-columns:34px 1fr auto; }}
.pl-form, .pl-row {{ display:flex; gap:8px; margin-bottom:12px; flex-wrap:wrap; }}
.pl-form input, .pl-row input {{ flex:1; min-width:180px; padding:10px 12px; border:1px solid var(--border-light); border-radius:10px; font:inherit; }}
.pl-form button, .pl-row button {{ background:var(--c-teal); color:#fff; border:none; border-radius:10px; padding:10px 16px; font:inherit; font-weight:700; cursor:pointer; }}
.pl-row button.ghost {{ background:#fff; color:var(--c-teal); border:1px solid var(--c-teal); }}
.pl-cfg {{ margin-top:30px; background:var(--c-sand); border-radius:12px; padding:12px 16px; font-size:.86rem; }}
.pl-cfg summary {{ cursor:pointer; font-weight:700; }}
@media (max-width:600px) {{ .pl-check li {{ grid-template-columns:34px 1fr auto; }} .pl-check .when {{ grid-column:2; grid-row:1; }} .pl-check li > div {{ grid-column:2; }} .pl-static li {{ grid-template-columns:1fr; }} .pl-static li > div {{ grid-column:1; }} .pl-static .when {{ grid-column:1; }} }}

.nav-app-btn {{ text-decoration:none; background:var(--c-coral, #e8603c) !important; color:#fff !important; font-weight:700; }}
.hotel-grid-cards {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 26px;
}}

.hotel-card-item {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  border-radius: var(--radius-lg);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-card);
  transition: transform 0.25s ease, box-shadow 0.25s ease, opacity 0.6s ease;
}}

.hotel-card-item:hover {{
  transform: translateY(-4px);
  box-shadow: var(--shadow-hover);
}}

.hotel-photo-holder {{
  position: relative;
  height: 220px;
  background: var(--c-sand);
}}

.hotel-photo-holder img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.hotel-card-body {{
  padding: 20px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}}

.hotel-tags-line {{
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  margin-bottom: 10px;
}}

.tag-label {{
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 3px 8px;
  border-radius: var(--radius-pill);
  background: var(--c-sand);
  color: var(--text-muted);
}}

.tag-label.espigon {{
  background: rgba(20, 184, 166, 0.12);
  color: var(--c-teal);
}}

.tag-label.playa {{
  background: var(--c-peach);
  color: var(--c-coral-dark);
}}

.hotel-name-title {{
  font-size: 1.35rem;
  line-height: 1.2;
  color: var(--text-title);
  margin-bottom: 4px;
}}

.hotel-place {{
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--c-teal);
  margin-bottom: 10px;
}}

.hotel-short-desc {{
  font-size: 0.88rem;
  color: var(--text-body);
  line-height: 1.5;
  margin-bottom: 16px;
  flex-grow: 1;
}}

.sleep-comfort-box {{
  background: var(--c-sand);
  border-left: 3px solid var(--c-coral);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  padding: 10px 12px;
  margin-bottom: 16px;
  font-size: 0.81rem;
}}

.sleep-comfort-box strong {{
  color: var(--c-coral-dark);
  display: block;
  margin-bottom: 2px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-size: 0.72rem;
}}

.sleep-comfort-box p {{
  color: var(--text-body);
  line-height: 1.4;
}}

.hotel-action-links {{
  display: flex;
  gap: 8px;
  margin-top: auto;
  padding-top: 14px;
  border-top: 1px solid var(--border-light);
}}

.action-btn {{
  flex: 1;
  text-align: center;
  padding: 9px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.82rem;
  font-weight: 700;
  text-decoration: none;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
}}

.btn-official-web {{
  background: var(--c-teal);
  color: #ffffff;
}}

.btn-official-web:hover {{
  background: var(--c-teal-dark);
}}

.btn-booking-com {{
  background: #ffffff;
  color: var(--c-teal-dark);
  border: 1px solid var(--border-light);
}}

.btn-booking-com:hover {{
  background: var(--c-sand);
  border-color: var(--c-teal);
}}

/* PANELES DE ANALISIS */
.two-panel-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}}

.clean-panel {{
  background: #ffffff;
  border: 1px solid var(--border-light);
  border-radius: var(--radius-lg);
  padding: 26px;
  box-shadow: var(--shadow-sm);
  transition: opacity 0.6s ease, transform 0.5s ease;
}}

.clean-panel.panel-recommended {{
  border-top: 4px solid var(--c-teal);
}}

.clean-panel.panel-discarded {{
  border-top: 4px solid var(--c-coral);
}}

.panel-header-title {{
  font-size: 1.25rem;
  margin-bottom: 14px;
  color: var(--text-title);
}}

.clean-panel p, .clean-panel li {{
  font-size: 0.9rem;
  color: var(--text-body);
  line-height: 1.55;
  margin-bottom: 10px;
}}

.clean-panel ul {{
  padding-left: 18px;
  margin-bottom: 14px;
}}

/* =======================================================
   GUIA PRACTICA: TARJETAS CON ICONO (ANTES DE VIAJAR)
   ======================================================= */
.guide-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}}

.guide-card {{
  display: flex;
  flex-direction: column;
}}

.guide-card-wide {{
  grid-column: 1 / -1;
}}

.guide-card-head {{
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}}

.guide-card-icon {{
  width: 44px;
  height: 44px;
  border-radius: var(--radius-md);
  background: var(--c-sand);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}}

.guide-card-icon svg {{
  width: 22px;
  height: 22px;
  stroke: var(--c-teal);
  fill: none;
  stroke-width: 1.8;
  stroke-linecap: round;
  stroke-linejoin: round;
}}

.guide-card .panel-header-title {{
  margin-bottom: 0;
}}

.guide-fact-row {{
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 14px;
}}

.discrepancy-box {{
  background: var(--c-peach);
  border: 1px solid var(--c-peach-border);
  border-radius: var(--radius-md);
  padding: 14px 16px;
  margin: 4px 0 14px;
}}

.discrepancy-box .dx-label {{
  display: block;
  font-size: 0.7rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: var(--c-coral-dark);
  margin-bottom: 6px;
}}

.discrepancy-box p, .discrepancy-box li {{
  font-size: 0.86rem;
  margin-bottom: 6px;
}}

.discrepancy-box p:last-child, .discrepancy-box li:last-child {{
  margin-bottom: 0;
}}

.guide-photo-strip {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 12px;
  margin: 6px 0 20px;
}}

.guide-photo-strip figure {{
  margin: 0;
}}

.guide-photo-strip .photo-frame {{
  border-radius: var(--radius-md);
  overflow: hidden;
  background: var(--c-sand);
  aspect-ratio: 4 / 3;
}}

.guide-photo-strip img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.guide-photo-strip figcaption {{
  font-size: 0.72rem;
  color: var(--text-muted);
  padding-top: 6px;
  line-height: 1.35;
}}

/* Descartes secundarios: mismo criterio, sin foto propia */
.descartes-compactos {{
  margin-top: 22px;
}}

.compactos-titulo {{
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 1.22rem;
  color: var(--text-title);
  margin-bottom: 14px;
}}

.compactos-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(252px, 1fr));
  gap: 14px;
}}

.compacto-item {{
  background: var(--c-white);
  border: 1px solid var(--border-light);
  border-left: 3px solid var(--c-coral);
  border-radius: var(--radius-sm);
  padding: 15px 17px;
}}

.compacto-item strong {{
  display: block;
  font-size: 0.94rem;
  color: var(--text-title);
  margin-bottom: 5px;
}}

.compacto-item p {{
  font-size: 0.875rem;
  line-height: 1.55;
  color: var(--text-body);
  margin: 0;
}}

/* Panel de respaldo editorial y su comparativa de dos fotos */
.respaldo-traveler {{
  margin-top: 24px;
  border-left: 4px solid var(--c-teal);
}}

.respaldo-traveler .tag-label {{
  background: rgba(20, 184, 166, 0.12);
  color: var(--c-teal-dark);
  margin-bottom: 8px;
  display: inline-block;
}}

.respaldo-traveler > p {{ margin-bottom: 14px; }}

.comparativa-fotos {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin: 16px 0 4px;
}}

.comparativa-fotos figure {{ margin: 0; }}

.comparativa-fotos figcaption {{
  font-size: 0.82rem;
  line-height: 1.5;
  color: var(--text-muted);
  padding-top: 8px;
}}

/* Alojamiento considerado y descartado */
.nota-descartado {{
  margin-top: 20px;
  border-left: 4px solid var(--c-coral-dark);
  background: #fffdfc;
}}

.nota-descartado .tag-label {{
  background: var(--c-peach);
  color: var(--c-coral-dark);
  margin-bottom: 8px;
  display: inline-block;
}}

.nota-descartado p {{ margin-bottom: 12px; }}

@media (max-width: 600px) {{
  .comparativa-fotos {{ grid-template-columns: 1fr; }}
}}

/* Respaldo editorial y comparativa de Traveler */
.traveler-points-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
  margin: 18px 0;
}}

.traveler-compare-photos {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-top: 14px;
}}

@media (max-width: 600px) {{
  .traveler-compare-photos {{
    grid-template-columns: 1fr;
  }}
}}

/* =======================================================
   BARRA DE NAVEGACION INFERIOR FIJA TIPO APP (SOLO EN MOVIL)
   Conmutacion de secciones para maxima velocidad y rendimiento
   ======================================================= */
.bottomnav {{
  display: none;
}}

/* Comportamiento de secciones en escritorio vs movil */
@media (min-width: 921px) {{
  .app-screen-view {{
    display: block !important;
  }}
}}

@media (max-width: 920px) {{
  body {{
    padding-bottom: 84px;
  }}

  /* En movil mostramos solo la seccion activa */
  .app-screen-view {{
    display: none;
  }}

  .app-screen-view.active-mobile-view {{
    display: block;
    animation: fadeInView 0.25s ease;
  }}

  @keyframes fadeInView {{
    from {{ opacity: 0; transform: translateY(6px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}

  .bottomnav {{
    position: fixed;
    left: 0;
    right: 0;
    bottom: 0;
    z-index: 999;
    display: flex;
    background: rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(20px) saturate(180%);
    -webkit-backdrop-filter: blur(20px) saturate(180%);
    border-top: 1px solid rgba(15, 23, 42, 0.08);
    box-shadow: 0 -4px 20px rgba(15, 23, 42, 0.06);
    padding: 8px 6px calc(8px + env(safe-area-inset-bottom, 0px));
  }}

  .bottomnav .bn-item {{
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.03em;
    color: var(--text-muted);
    text-decoration: none;
    -webkit-tap-highlight-color: transparent;
    transition: color 0.18s ease, transform 0.12s ease;
    border: none;
    background: none;
    cursor: pointer;
  }}

  .bottomnav .bn-item:active {{
    transform: scale(0.92);
  }}

  .bottomnav .bn-item svg {{
    width: 22px;
    height: 22px;
    stroke: currentColor;
    stroke-width: 2;
    fill: none;
    transition: transform 0.2s ease;
  }}

  .bottomnav .bn-item.active {{
    color: var(--c-teal);
  }}

  .bottomnav .bn-item.active svg {{
    transform: scale(1.1);
    filter: drop-shadow(0 2px 5px rgba(20, 184, 166, 0.35));
  }}

  .route-selector-container {{
    grid-template-columns: 1fr;
  }}
  .two-panel-grid {{
    grid-template-columns: 1fr;
  }}
  .day-info-grid {{
    grid-template-columns: 1fr;
  }}
  .hotel-grid-cards {{
    grid-template-columns: 1fr;
  }}
  .day-photo-wrap {{
    height: 210px;
  }}
  .hero-nav-pill-group {{
    justify-content: flex-start;
    -ms-overflow-style: none;
    scrollbar-width: none;
  }}
  .hero-nav-pill-group::-webkit-scrollbar {{ display: none; }}
}}

/* PIE DE PAGINA */
footer.clean-footer {{
  margin-top: 70px;
  padding: 35px 20px;
  text-align: center;
  border-top: 1px solid var(--border-light);
  color: var(--text-muted);
  font-size: 0.85rem;
}}
{SCROLL_CSS}
</style>
</head>
<body>

<!-- Sprite de iconos en linea: se define una vez y se reutiliza con <use> -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <symbol id="i-vuelo" viewBox="0 0 24 24"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4Z"/></symbol>
  <symbol id="i-tren" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="13" rx="2"/><path d="M4 10h16"/><path d="M12 16v3"/><path d="M8 22l2-3"/><path d="M16 22l-2-3"/><path d="M6 22h12"/></symbol>
  <symbol id="i-cama" viewBox="0 0 24 24"><path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8"/><path d="M2 15h20"/><path d="M6 10V7a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v3"/><path d="M2 20h20"/></symbol>
  <symbol id="i-barco" viewBox="0 0 24 24"><path d="M12 22V8"/><circle cx="12" cy="5" r="3"/><path d="M5 12H2a10 10 0 0 0 20 0h-3"/></symbol>
  <symbol id="i-mar" viewBox="0 0 24 24"><path d="M2 8c2-1.6 4-1.6 6 0s4 1.6 6 0 4-1.6 6 0"/><path d="M2 14c2-1.6 4-1.6 6 0s4 1.6 6 0 4-1.6 6 0"/><path d="M2 20c2-1.6 4-1.6 6 0s4 1.6 6 0 4-1.6 6 0"/></symbol>
  <symbol id="i-templo" viewBox="0 0 24 24"><path d="M12 2 3 8h18Z"/><path d="M5 8v4h14V8"/><path d="M4 12h16"/><path d="M7 12v6h10v-6"/><path d="M3 18h18v3H3Z"/></symbol>
  <symbol id="i-montana" viewBox="0 0 24 24"><path d="M2 20h20L14.5 6.5 11 12.5 8 8.5Z"/></symbol>
  <symbol id="i-fauna" viewBox="0 0 24 24"><circle cx="7" cy="8.5" r="1.9"/><circle cx="11.8" cy="6.4" r="1.9"/><circle cx="16.6" cy="8.5" r="1.9"/><circle cx="19" cy="13.6" r="1.9"/><path d="M6.2 16.6c0-2.6 2.2-4.6 4.9-4.6s4.9 2 4.9 4.6-2.2 4.6-4.9 4.6-4.9-2-4.9-4.6Z"/></symbol>
  <symbol id="i-sol" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.4"/><path d="M12 1.6v2.2"/><path d="M12 20.2v2.2"/><path d="M4.2 4.2l1.6 1.6"/><path d="M18.2 18.2l1.6 1.6"/><path d="M1.6 12h2.2"/><path d="M20.2 12h2.2"/><path d="M4.2 19.8l1.6-1.6"/><path d="M18.2 5.8l1.6-1.6"/></symbol>
  <symbol id="i-agua" viewBox="0 0 24 24"><path d="M12 2.6 6.4 8.2a7.9 7.9 0 1 0 11.2 0Z"/></symbol>
  <symbol id="i-gastro" viewBox="0 0 24 24"><path d="M6 2v7a3 3 0 0 0 6 0V2"/><path d="M9 12v10"/><path d="M17.5 2c-1.6 2.2-2.2 4.2-2.2 6.2 0 1.6.7 2.6 2.2 2.6s2.2-1 2.2-2.6c0-2-.6-4-2.2-6.2Z"/><path d="M17.5 12.4V22"/></symbol>
  <symbol id="i-hoja" viewBox="0 0 24 24"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10Z"/><path d="M2 21c0-3 1.9-5.7 4.5-7.5"/></symbol>
  <symbol id="i-cultura" viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/></symbol>
</svg>

<!-- BARRA DE NAVEGACION FLOTANTE (fuera del hero para quedar siempre encima) -->
<div class="hero-top-bar" id="siteTopBar">
    <div class="hero-meta-badge">Zaragoza · 26 abr al 10 may 2027</div>

    <nav class="hero-nav-pill-group">
      <button class="nav-pill-link active" onclick="document.getElementById('opciones-viaje').scrollIntoView({{behavior:'smooth'}})">El viaje</button>
      
      
      <button class="nav-pill-link" onclick="showAppScreen('app-view-hoteles')">Alojamientos</button>
      <button class="nav-pill-link" onclick="showAppScreen('app-view-vuelos')">Vuelos</button>
      
      <button class="nav-pill-link" onclick="showAppScreen('app-view-historia')">Historia</button>
      <button class="nav-pill-link" onclick="showAppScreen('app-view-guia')">Antes de viajar</button>
      <button class="nav-pill-link" onclick="showAppScreen('app-view-plan')">Plan</button>
      <a class="nav-pill-link nav-app-btn" href="app/" onclick="try{{localStorage.setItem('indo27-modo','app')}}catch(e){{}}">Modo app</a>
    </nav>
    
  <div class="hero-meta-badge badge-coral">15 días · 12 noches</div>
</div>

<!-- HERO CINEMATICO CON VIDEO DE FONDO -->
<header class="hero">
  <div class="hero-video-layer" id="heroVideoLayer">{HERO_MEDIA}</div>
  <div class="hero-scrim"></div>

  <div class="hero-main-content" id="heroMainContent">
    <span class="hero-kicker">Java y Bali · Expedición en pareja</span>
    <h1>Indonesia entre templos<span class="highlight">&amp; volcanes</span></h1>
    <p class="hero-lead-text">
      Java de oeste a este y Bali de norte a sur, del 26 de abril al 10 de mayo de 2027. Amanecer sobre Borobudur, los volcanes Merapi y Bromo (y el Ijen en la opción 2), snorkel en Menjangan y el pecio del Liberty, cascadas de Munduk, arrozales de Sidemen, mantas en Nusa Penida, playa en Lembongan y una tarde en Singapur de vuelta.
    </p>

    <div class="hero-stats-deck">
      <div class="stat-chip">Ida: <strong>lunes 26 abril, Barcelona 12:50</strong></div>
      <div class="stat-chip">Vuelta: <strong>lunes 10 mayo, Barcelona 6:55</strong></div>
      <div class="stat-chip">Temporada: <strong>Inicio de la estación seca</strong></div>
    </div>
    <a class="hero-route-link" href="#opciones-viaje">Ver el viaje día a día <span aria-hidden="true">&nbsp;↗</span></a>
  </div>

  <div class="hero-scroll-cue" aria-hidden="true">
    <span>Desliza. El viaje empieza aquí.</span>
    <span class="cue-rail"></span>
  </div>
</header>

{SCROLL_SCENES}

<main class="container">

  <!-- =======================================================
       PANTALLA 1: ITINERARIO Y MAPA EN ESCRITORIO (.routegrid)
       En movil: Vista "Ruta"
       ======================================================= -->
  <div class="app-screen-view active-mobile-view" id="app-view-ruta">
    
    <!-- Selector de Rutas -->
    <section class="route-selector-container" id="selector-de-ruta">
      <div class="route-card-toggle active" id="card-toggle-a" onclick="switchRoute('opcion-a')">
        <span class="toggle-tag">Opción A · El Gran Triángulo</span>
        <h3 class="toggle-title">Con Java: Templos imperiales, Komodo y Bali</h3>
        <p class="toggle-desc">Yogyakarta (Borobudur y Prambanan) + 3 noches en goleta Phinisi por Komodo + 1 noche en resort con espigón sobre el arrecife + 4 noches en el Valle de Sidemen, con el pecio del Liberty en Tulamben.</p>
      </div>

      <div class="route-card-toggle" id="card-toggle-b" onclick="switchRoute('opcion-b')">
        <span class="toggle-tag">Opción B · Ritmo Equilibrado</span>
        <h3 class="toggle-title">Sin Java: Bali sagrado, Komodo y Munduk</h3>
        <p class="toggle-desc">1 solo vuelo doméstico (Bali a Komodo ida y vuelta). 4 noches en Sidemen con el pecio del Liberty, 3 noches de goleta con los dragones incluidos, 1 noche en resort con espigón y 3 noches en Munduk con Sekumpul.</p>
      </div>

      <div class="route-card-toggle" id="card-toggle-c" onclick="switchRoute('opcion-c')">
        <span class="toggle-tag">Opción C · Sin Komodo</span>
        <h3 class="toggle-title">Java volcánica y Bali marino</h3>
        <p class="toggle-desc">14 días, del 27 de abril al 10 de mayo. Java de punta a punta: Borobudur, Merapi, Bromo e Ijen, ferry a Bali, Menjangan, Munduk, Sidemen y mantas en Nusa Penida. Un solo vuelo interno.</p>
      </div>
    </section>

    <!-- Tabla comparativa rapida -->
    <section class="section ruta-comparativa" style="margin-bottom:40px;">
      <div class="table-wrap">
        <table class="clean-table">
          <thead>
            <tr>
              <th>Criterio</th>
              <th style="color:var(--c-teal);">Ruta A: Con Java (Templos imperiales)</th>
              <th style="color:var(--c-coral-dark);">Ruta B: Sin Java (Ritmo equilibrado)</th>
              <th>Ruta C: Sin Komodo</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Templos y patrimonio</strong></td>
              <td>Máxima escala monumental: Borobudur (budista, siglo IX) y Prambanan (hinduista, siglo IX).</td>
              <td>Templos milenarios de Bali: santuarios de roca de Gunung Kawi, Pura Kehen y manantiales sagrados.</td>
              <td>Borobudur, Prambanan y Yogyakarta, más los volcanes Merapi, Bromo e Ijen, y Tirta Empul y Gunung Kawi en Bali.</td>
            </tr>
            <tr>
              <td><strong>Vida marina y snorkel</strong></td>
              <td>Komodo completo: mantarrayas gigantes en Manta Point, tortugas en Siaba Besar y Pink Beach.</td>
              <td>Komodo completo + opción de snorkel en paredes de coral del Parque Nacional de Menjangan en Bali.</td>
              <td>Sin Komodo ni dragones. Paredes de coral de Menjangan, pecio del Liberty y mantas en Manta Bay (Nusa Penida).</td>
            </tr>
            <tr>
              <td><strong>Vuelos internos</strong></td>
              <td>3 vuelos domésticos: Yakarta a Yogyakarta, Yogyakarta a Bali y Bali a Labuan Bajo.</td>
              <td>1 único trayecto aéreo interno ida y vuelta: Bali a Labuan Bajo (1 h 10 min).</td>
              <td>1 vuelo doméstico (Yakarta a Yogyakarta). Tren, coche y ferry por Java oriental hasta Bali; barco a Penida.</td>
            </tr>
            <tr>
              <td><strong>Ritmo de viaje</strong></td>
              <td>Activo y dinámico, aprovechando madrugones para ver amaneceres inolvidables.</td>
              <td>Pausado, con 4 noches seguidas en Sidemen, 3 en la goleta, 1 en el resort con espigón y 3 en Munduk.</td>
              <td>El más intenso: del día 4 al 6, tres madrugones seguidos en Java oriental (Bromo e Ijen), y luego Bali más tranquila. 11 noches, como A y B.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- CUADRICULA DE RUTA (EN ORDENADOR: 2 COLUMNAS CON MAPA STICKY SINCRONIZADO) -->
    <div class="routegrid">
      
      <!-- COLUMNA 1: LISTADO DE DIAS -->
      <div class="route-days-col">

        <!-- RUTA A: 14 DIAS INDIVIDUALES -->
        <div class="route-block" id="block-opcion-a">
          <div class="section-head">
            <span class="section-tag">Itinerario día a día</span>
            <h2>Ruta A: Con Java (Los 14 días al detalle)</h2>
            <p>Conforme avanzas en la lectura, el mapa de la derecha une los tramos y se sincroniza automáticamente con tu progreso.</p>
          </div>

          <!-- DIA 1 -->
          <article class="day-card-single" id="dia-a-1" data-dia="1" data-title="Zaragoza a Madrid/Barcelona y despegue">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Salida del viaje"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 1 · Miércoles 21 de abril</span>
                </div>
                <h3 class="day-headline">Salida de Zaragoza en AVE y despegue del vuelo internacional</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-tren"></use></svg>AVE a Madrid o Barcelona</span>
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>Vuelo intercontinental</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana y mediodía (12:30 h a 15:45 h)</span>
                    <p class="slot-text">Enlace en tren de alta velocidad AVE o Iryo desde la estación de Zaragoza Delicias hacia Madrid Puerta de Atocha (1 h 15 min) o Barcelona Sants (1 h 25 min). Conexión en tren de Cercanías directo a la terminal del aeropuerto (Barajas T4 o El Prat T1). Facturación del equipaje directamente hasta el destino asiático.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde y noche (17:30 h a 23:00 h)</span>
                    <p class="slot-text">Embarque en vuelo internacional con aerolínea de bandera (Qatar Airways vía Doha, Emirates vía Dubái o Singapore Airlines vía Singapur). Cena a bordo y noche en vuelo transcontinental.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Transporte:</strong><span>AVE Zaragoza Delicias a Madrid/BCN + Vuelo intercontinental con escala corta.</span></div>
                <div class="info-item"><strong>Consejo práctico:</strong><span>Llevar pasaporte con vigencia superior a 6 meses y visado e-VOA previo.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 2 -->
          <article class="day-card-single" id="dia-a-2" data-dia="2" data-title="Llegada a Yakarta y salto a Borobudur">
            <div class="day-photo-wrap"><img src="{get_img("borobudur")}" alt="Llegada a Java"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 2 · Jueves 22 de abril</span>
                </div>
                <h3 class="day-headline">Aterrizaje en Yakarta, salto a Yogyakarta y llegada a Borobudur</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>CGK a YIA</span>
                  <span class="day-chip"><svg><use href="#i-cama"></use></svg>Plataran Heritage Borobudur</span>
                  <span class="day-chip"><svg><use href="#i-hoja"></use></svg>Selva de Java</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (15:00 h a 17:30 h)</span>
                    <p class="slot-text">Aterrizaje en el Aeropuerto Internacional de Yakarta (CGK). Trámite exprés de aduanas con el código QR digital (e-CD). Vuelo de conexión de 55 minutos a Yogyakarta (aeropuerto YIA) con Garuda Indonesia o Batik Air.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Noche (19:00 h a 22:00 h)</span>
                    <p class="slot-text">Recepción con chófer privado en el aeropuerto YIA. Traslado de 1 hora por carretera hacia la zona rural y boscosa de Borobudur. Check-in en hotel boutique con cama king-size de gama superior. Cena tradicional javanesa y descanso reparador.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Conexión aérea:</strong><span>Vuelo doméstico CGK a YIA (55 min) + Traslado privado en coche climatizado a Borobudur.</span></div>
                <div class="info-item"><strong>Alojamiento:</strong><span>Plataran Heritage Borobudur o Villa Borobudur. Silencio absoluto de selva.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 3 -->
          <article class="day-card-single" id="dia-a-3" data-dia="3" data-title="Amanecer en Borobudur y atardecer en Prambanan">
            <div class="day-photo-wrap"><img src="{get_img("prambanan")}" alt="Borobudur y Prambanan"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 3 · Viernes 23 de abril</span>
                </div>
                <h3 class="day-headline">Amanecer entre estupas en Borobudur y atardecer en Prambanan</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Borobudur y Prambanan</span>
                  <span class="day-chip"><svg><use href="#i-gastro"></use></svg>Gudeg de Yogyakarta</span>
                  <span class="day-chip"><svg><use href="#i-cama"></use></svg>Segunda noche en Borobudur</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Amanecer y mañana (06:00 h a 11:30 h)</span>
                    <p class="slot-text">Subida a primera hora a las terrazas monumentales de piedra esculpida de Borobudur (siglo IX) entre campanas de piedra y estatuas de Buda con vistas a la bruma matinal del volcán Merapi. Recorrido guiado con especialista para interpretar los bajorrelieves budistas. Regreso al hotel para desayuno.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 18:30 h)</span>
                    <p class="slot-text">Traslado hacia el este de Yogyakarta para visitar el complejo hinduista de Prambanan, contemplando sus agujas de piedra de 47 metros consagradas a Shiva, Brahma y Vishnu bajo la luz dorada del atardecer.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Entrada regulada:</strong><span>Pase especial con acceso a la estructura monumental de Borobudur reservado previamente.</span></div>
                <div class="info-item"><strong>Gastronomía local:</strong><span>Gudeg Yu Djum en Yogyakarta (yaca tierna cocinada a fuego lento con leche de coco).</span></div>
                <div class="info-item"><strong>Precios de entrada:</strong><span>Borobudur con subida a los niveles superiores: 455.000 IDR (incluye guía y sandalias tejidas); solo recinto sin subir: entre 412.500 y 455.000 IDR según la fuente consultada. Prambanan: entre 375.000 y 400.000 IDR según la fuente. Conviene reconfirmar en borobudurpark.com poco antes de viajar.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 4 -->
          <article class="day-card-single" id="dia-a-4" data-dia="4" data-title="Vuelo a Flores y llegada a Labuan Bajo">
            <div class="day-photo-wrap"><img src="{get_img("labuan_bajo")}" alt="Llegada a Labuan Bajo"><span class="day-place-tag pl-flores"><span class="place-dot"></span>Flores</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 4 · Sábado 24 de abril</span>
                </div>
                <h3 class="day-headline">Vuelo a la isla de Flores y tarde marinera en Labuan Bajo</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>YIA a DPS y DPS a LBJ</span>
                  <a class="day-chip" href="#hotel-ayana" onclick="return goToHotel('hotel-ayana');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>AYANA Komodo</a>
                  <span class="day-chip"><svg><use href="#i-gastro"></use></svg>Marisco en Labuan Bajo</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 13:30 h)</span>
                    <p class="slot-text">Traslado al aeropuerto YIA de Yogyakarta. Vuelo directo a Bali (1 h 15 min) y conexión inmediata a Labuan Bajo (isla de Flores, 1 h 10 min). Vistas panorámicas desde el avión del archipiélago de Komodo con sus arrecifes turquesas.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde y noche (15:30 h a 21:30 h)</span>
                    <p class="slot-text">Llegada al hotel con vistas a la bahía de Labuan Bajo. Paseo por el puerto deportivo y café de especialidad de Flores en una terraza panorámica. Cena de pescado fresco recién capturado a la brasa en el mercado nocturno de Kampung Ujung.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Vuelos:</strong><span>YIA a DPS (09:15 h) + DPS a LBJ (12:20 h). Equipaje recogido en Flores.</span></div>
                <div class="info-item"><strong>Alojamiento:</strong><span>Meruorah Komodo o AYANA Komodo. Cama de 5 estrellas para cargar pilas.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 5 -->
          <article class="day-card-single" id="dia-a-5" data-dia="5" data-title="Embarque en Phinisi, Kelor y Rinca">
            <div class="day-photo-wrap"><img src="{get_img("komodo_dragon")}" alt="Isla Rinca y dragones"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 5 · Domingo 25 de abril</span>
                </div>
                <h3 class="day-headline">Embarque en barco tradicional Phinisi, Isla Kelor y dragones en Rinca</h3>
                <div class="day-chip-row">
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Goleta Phinisi</a>
                  <span class="day-chip"><svg><use href="#i-fauna"></use></svg>Dragones en Rinca</span>
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Isla Kelor</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 13:00 h)</span>
                    <p class="slot-text">Embarque en el puerto de Labuan Bajo en una goleta tradicional indonesia de madera (Phinisi) con camarote privado climatizado y baño en suite. Navegación a Isla Kelor: caminata a la cima de su colina con vistas de 360 grados y primer snorkel en aguas transparentes.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde y atardecer (14:30 h a 19:00 h)</span>
                    <p class="slot-text">Navegación hacia la Isla de Rinca. Caminata guiada con los guardaparques oficiales (*rangers*) observando dragones de Komodo en plena libertad, búfalos salvajes y ciervos. Fondeo al atardecer frente a Isla Kalong para contemplar el vuelo de miles de zorros voladores gigantes.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Vida a bordo:</strong><span>Camarote privado con aire acondicionado, cama con colchón confortable y cocina fresca.</span></div>
                <div class="info-item"><strong>Calzado:</strong><span>Zapatillas deportivas de agarre para colinas de tierra y escarpines para el agua.</span></div>
                <div class="info-item"><strong>Tarifas y cupo del parque nacional:</strong><span>Desde el 1 de abril de 2026 el parque está limitado a 1.000 visitantes al día y la visita se reserva obligatoriamente por la app oficial SIORA, sin venta en taquilla. La estructura oficial va por conceptos (entrada marina, tasa portuaria y guardaparques por grupo) y ronda los 50 dólares por persona; el paquete de 650.000 IDR que citan muchos operadores no está confirmado por la autoridad del parque. Conviene ignorar cualquier web que aún hable de una tasa de 3.500.000 IDR: se anuló oficialmente en diciembre de 2022. Lo gestiona el operador del barco, que dará la cifra exacta al reservar.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 6 -->
          <article class="day-card-single" id="dia-a-6" data-dia="6" data-title="Amanecer en Isla Padar y Pink Beach">
            <div class="day-photo-wrap"><img src="{get_img("padar")}" alt="Isla Padar y Pink Beach"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 6 · Lunes 26 de abril</span>
                </div>
                <h3 class="day-headline">Amanecer en Isla Padar y snorkel en Pink Beach</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Mirador de Padar</span>
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Snorkel en Pink Beach</span>
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Noche a bordo</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Amanecer y mañana (05:15 h a 11:30 h)</span>
                    <p class="slot-text">Subida al alba al mirador de Isla Padar para ver la salida del sol sobre sus tres bahías de arena blanca, negra volcánica y rosa. Desayuno a bordo con fruta fresca tropical. Travesía hacia Pink Beach (Pantai Merah): snorkel directo desde la arena rosada entre jardines de gorgonias y peces payaso.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde y noche (14:00 h a 21:00 h)</span>
                    <p class="slot-text">Navegación hacia una bahía resguardada. Sesión de paddle surf desde el barco en aguas mansas. Cena en cubierta bajo un cielo estrellado sin contaminación lumínica y noche fondeados en calma.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Por qué el amanecer exige dormir a bordo:</strong><span>Desde enero de 2026 la capitanía de Labuan Bajo prohíbe la navegación nocturna de barcos turísticos, tras el naufragio del KM Putri Sakinah en el estrecho de Padar. Ya no se puede salir de madrugada del puerto para llegar al alba: la única vía legal es fondear la tarde anterior cerca de la isla, como hace este itinerario. Eso sí, la cima se comparte: en temporada alta se han contado más de cien barcos fondeados para el amanecer.</span></div>
                <div class="info-item"><strong>Snorkel somero:</strong><span>Arrecifes a apenas 1 o 2 metros de profundidad, ideales para ver colores vivos sin botella.</span></div>
                <div class="info-item"><strong>Protección:</strong><span>Camiseta de licra UV50 y crema biodegradable reef-safe respetuosa con corales.</span></div>
                <div class="info-item"><strong>Subida al mirador:</strong><span>Entre 700 y 1.000 escalones según la fuente (815 es la cifra más citada), 20 a 45 minutos de subida. Sin apenas sombra, por lo que subir al amanecer es muy recomendable.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 7 -->
          <article class="day-card-single" id="dia-a-7" data-dia="7" data-title="Mantas en Manta Point y Taka Makassar">
            <div class="day-photo-wrap"><img src="{get_img("manta_ray")}" alt="Mantas en Manta Point"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 7 · Martes 27 de abril</span>
                </div>
                <h3 class="day-headline">Mantas gigantes en Manta Point y banco de arena Taka Makassar</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Mantas gigantes</span>
                  <span class="day-chip"><svg><use href="#i-sol"></use></svg>Taka Makassar</span>
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Noche a bordo</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 13:00 h)</span>
                    <p class="slot-text">Navegación al mítico arrecife de Manta Point. Snorkel a la deriva flotando suavemente a favor de la corriente mientras mantarrayas oceánicas de 3 a 5 metros planean debajo de vosotros. Parada en el increíble banco de arena blanca de Taka Makassar, una lengua de arena en medio del océano turquesa.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 19:00 h)</span>
                    <p class="slot-text">Navegación hacia el norte del parque nacional fondeando en las proximidades de Siaba Besar. Tarde de baño tranquilo y preparativos para la última noche en el barco tradicional.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Seguridad:</strong><span>Lancha motora auxiliar siguiendo permanentemente a los nadadores a escasos metros.</span></div>
                <div class="info-item"><strong>Condiciones:</strong><span>Finales de abril ofrece aguas templadas (27-28 grados) y máxima visibilidad.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 8 -->
          <article class="day-card-single" id="dia-a-8" data-dia="8" data-title="Tortugas en Siaba y única noche en el resort con espigón">
            <div class="day-photo-wrap"><img src="{get_img("espigon_arrecife")}" alt="Espigón de madera sobre el arrecife turquesa"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 8 · Miércoles 28 de abril</span>
                </div>
                <h3 class="day-headline">Tortugas en Siaba Besar y la única noche en el resort con espigón</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Tortugas en Siaba Besar</span>
                  <span class="day-chip"><svg><use href="#i-sol"></use></svg>Tarde en el espigón</span>
                  <a class="day-chip" href="#seccion-hoteles" onclick="return goToHotel('', 'espigon');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Elegir resort con espigón</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:30 h a 12:30 h)</span>
                    <p class="slot-text">Última mañana a bordo con snorkel a la deriva en la bahía de Siaba Besar, el punto de tortugas verdes del parque, donde se cruzan pastando sobre los jardines de coral. Desembarque y lancha rápida privada hasta el muelle de madera del resort, entre 35 y 45 minutos de travesía.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde y noche (13:00 h a 22:00 h)</span>
                    <p class="slot-text">Comida ya en el resort y tarde entera para el arrecife propio: se baja por las escaleras del espigón y se entra al agua sin depender de ninguna barca, entre peces loro, crías de tiburón punta negra y coral vivo. Kayak o paddle por la bahía, masaje en pareja frente al mar, cóctel en el extremo del espigón al caer el sol y cena de pescado de roca a la brasa con sambal matah sobre las tablas de madera.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Una sola noche, bien aprovechada:</strong><span>Se llega a mediodía y no al anochecer, así que la tarde de arrecife, el atardecer y la cena en el espigón entran completos en la única noche del resort.</span></div>
                <div class="info-item"><strong>Cuál elegir:</strong><span>Los cuatro resorts de la colección tienen espigón propio y arrecife a pie de escalera. Para finales de abril, AYANA Komodo aparece en torno a 214 a 232 euros la noche con desayuno, Sudamala Seraya sobre 272 y TA'AKTANA por encima de 1.100, así que la diferencia de precio entre ellos es enorme para una prestación equivalente.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 9 -->
          <article class="day-card-single" id="dia-a-9" data-dia="9" data-title="Último baño en el arrecife, vuelo a Bali y Valle de Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("sidemen_rice")}" alt="Terrazas de arroz del valle de Sidemen"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 9 · Jueves 29 de abril</span>
                </div>
                <h3 class="day-headline">Último baño en el arrecife, vuelo a Bali y llegada al Valle de Sidemen</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Último baño en el espigón</span>
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>LBJ a DPS</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:30 h a 11:00 h)</span>
                    <p class="slot-text">Desayuno con fruta fresca frente a la bahía y última mañana sin prisas en el arrecife del espigón antes de deshacer la maleta. Lancha rápida de vuelta al puerto de Labuan Bajo y traslado corto al aeropuerto.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (13:00 h a 19:00 h)</span>
                    <p class="slot-text">Vuelo de mediodía a Bali con AirAsia o Batik Air, las dos únicas compañías que cubren la ruta, en poco más de una hora. Coche privado hacia el este rural, evitando por completo el sur masificado, y subida al Valle de Sidemen (1 h 40 min de ruta paisajística). Llegada con luz y primera tarde tranquila entre arrozales.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Por qué el vuelo de mediodía:</strong><span>La ruta Labuan Bajo a Denpasar tiene salidas a lo largo de todo el día. Cogiendo una de mediodía queda la mañana entera en el arrecife y aun así se llega a Sidemen con luz, en lugar de madrugar y perder la última mañana.</span></div>
                <div class="info-item"><strong>Alojamiento:</strong><span>Wapa di Ume Sidemen o Samanvaya Resort. Cuatro noches en el mismo hotel, sin volver a hacer maletas hasta el vuelo de regreso.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 10 -->
          <article class="day-card-single" id="dia-a-10" data-dia="10" data-title="Sidemen a fondo: arrozales al amanecer, telares y arak de palma">
            <div class="day-photo-wrap"><img src="{get_img("agung")}" alt="El volcán Agung sobre los arrozales de Sidemen"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 10 · Viernes 30 de abril</span>
                </div>
                <h3 class="day-headline">El valle a fondo: arrozales al amanecer, telares de songket y arak de palma</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Arrozales al amanecer</span>
                  <span class="day-chip"><svg><use href="#i-cultura"></use></svg>Telar de songket</span>
                  <span class="day-chip"><svg><use href="#i-gastro"></use></svg>Destilería de arak</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:00 h a 11:00 h)</span>
                    <p class="slot-text">Salida a las siete en punto con un guía del pueblo, la única franja en la que el Agung se ve limpio antes de que las nubes lo tapen. Caminata por los diques de las terrazas y los canales de riego del subak de Ogang, cruzando el puente de madera que los vecinos comparten con las motos y pasando por los templos de aldea. Se camina entre fincas privadas en plena cosecha, no por un parque, y por eso se entra acompañado.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (11:30 h a 18:00 h)</span>
                    <p class="slot-text">Demostración privada de tejido de hora y media con maestra tejedora: montaje del telar, urdimbre y entrelazado del hilo metálico del songket. Comida en el valle con nasi sela, el arroz con boniato de Karangasem. Al final de la tarde, visita a una familia destiladora de arak de palma en Tri Eka Buana, cuando los trepadores vuelven a subir a los cocoteros entre las cuatro y las seis.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Guía local:</strong><span>Los operadores del pueblo cobran entre 80.000 y 150.000 IDR por persona según duración (2 a 5 h). No hay senderos señalizados en Sidemen: lo que existe son rutas privadas con guía.</span></div>
                <div class="info-item"><strong>Telar con precio publicado:</strong><span>La demostración privada de songket de 1 h 30 min figura a unas 206.600 IDR por persona más 21 por ciento de impuestos, tarifa de 2025 y 2026 que habrá que reconfirmar para 2027. Se reserva con un día de antelación.</span></div>
                <div class="info-item"><strong>Songket, endek y gringsing:</strong><span>El songket es brocado con hilo metálico entre las tramas y el endek es ikat solo de trama; los dos se tejen en Sidemen. El gringsing, el doble ikat, es de Tenganan, otro pueblo a una hora.</span></div>
                <div class="info-item"><strong>Arak con cabeza:</strong><span>En Tri Eka Buana cerca del 90 por ciento de las familias vive del arak de palma, pero no es una destilería con horario de visita: lo abre el guía. Se cata solo con productor conocido o marca registrada, porque hay antecedentes de adulteración con metanol.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 11 -->
          <article class="day-card-single" id="dia-a-11" data-dia="11" data-title="Pura Kehen, Gunung Kawi y ritual melukat">
            <div class="day-photo-wrap"><img src="{get_img("pura_kehen")}" alt="Pura Kehen, templo escalonado"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 11 · Sábado 1 de mayo</span>
                </div>
                <h3 class="day-headline">Santuarios en roca de Gunung Kawi, Pura Kehen y purificación</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Pura Kehen y Gunung Kawi</span>
                  <span class="day-chip"><svg><use href="#i-agua"></use></svg>Ritual melukat</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 13:00 h)</span>
                    <p class="slot-text">Visita a Pura Kehen en Bangli, un templo escalonado del siglo XI al que se accede por una escalinata monumental bajo un inmenso árbol banyan, sin autobuses turísticos. Descenso a los impresionantes nichos funerarios reales de Gunung Kawi esculpidos en los acantilados sobre el río selvático.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 18:30 h)</span>
                    <p class="slot-text">Ceremonia respetuosa de purificación tradicional del agua (*melukat*) en Pura Mengening, con ofrenda floral artesanal guiada por un sacerdote balinés en sus manantiales naturales. Regreso a Sidemen para cenar pato tradicional ahumado (*Bebek Betutu*).</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Cultura viva:</strong><span>Sin colas de Instagram ni fotos con espejos falsos. Espiritualidad y arte en silencio.</span></div>
                <div class="info-item"><strong>Vestimenta:</strong><span>Sarong tradicional y faja ceremonial proporcionados por vuestro guía balinés.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 12 -->
          <article class="day-card-single" id="dia-a-12" data-dia="12" data-title="Pecio del Liberty en Tulamben y palacio de agua de Tirta Gangga">
            <div class="day-photo-wrap"><img src="{get_img("menjangan_reef")}" alt="Snorkel sobre un arrecife de coral"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 12 · Domingo 2 de mayo</span>
                </div>
                <h3 class="day-headline">Snorkel sobre el pecio del Liberty en Tulamben y palacio de agua de Tirta Gangga</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Pecio del Liberty</span>
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Tirta Gangga</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (06:30 h a 12:30 h)</span>
                    <p class="slot-text">Salida temprana hacia la costa noreste para llegar a Tulamben con el agua en calma y la playa aún vacía. Se entra a nado desde la orilla y a unos treinta metros aparece el casco del USAT Liberty, un buque de carga de la Segunda Guerra Mundial de 120 metros hundido en 1963: la parte alta está a cinco metros, así que se ve entera haciendo snorkel en superficie, tapizada de coral duro y blando, gorgonias y anémonas, con bancos de peces cirujano que se agrupan justo debajo. Segundo baño en el Coral Garden, unos cientos de metros al sur, entre anémonas y peces payaso.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 19:00 h)</span>
                    <p class="slot-text">Regreso parando en Tirta Gangga, el palacio de agua de los reyes de Karangasem, a media tarde, cuando los grupos organizados ya se han marchado: estanques con pasaderas de piedra, surtidores y carpas entre los jardines. Vuelta al valle de Sidemen para la última cena en el hotel.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>El pecio, gratis y sin botella:</strong><span>El acceso es libre desde la playa, sin entrada ni tour: solo se paga el aparcamiento y, si se quiere, el alquiler del equipo. El barco va de 5 a 30 metros de profundidad, de modo que la parte somera se cubre en superficie y el resto ya exige botella.</span></div>
                <div class="info-item"><strong>Tirta Gangga:</strong><span>Entrada de 90.000 IDR por adulto, abierto de 06:00 a 19:00, y unas 20.000 IDR más si se quiere el paseo en barca por el estanque. Mejor a primera hora o entre las 15:00 y las 16:00.</span></div>
                <div class="info-item"><strong>Carretera de montaña:</strong><span>Hay que contar entre 1 h 30 min y 2 h por trayecto desde Sidemen, no lo que estima el navegador: son curvas de montaña y se avanza despacio. No hay socorrista ni duchas públicas en Tulamben.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 13 -->
          <article class="day-card-single" id="dia-a-13" data-dia="13" data-title="Iseh, los pintores del valle y vuelo internacional nocturno">
            <div class="day-photo-wrap"><img src="{get_img("nasi_campur")}" alt="Nasi campur, plato combinado balinés"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 13 · Lunes 3 de mayo</span>
                </div>
                <h3 class="day-headline">Iseh, el valle que pintaron Walter Spies y Theo Meier, y vuelo nocturno</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-cultura"></use></svg>Iseh y sus pintores</span>
                  <span class="day-chip"><svg><use href="#i-gastro"></use></svg>Nasi sela de Karangasem</span>
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>DPS a España, vuelo nocturno</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 12:30 h)</span>
                    <p class="slot-text">Subida corta en coche a Iseh, la aldea de la ladera donde vivieron y pintaron el alemán Walter Spies y el suizo Theo Meier: es exactamente el encuadre del valle con el Agung al fondo que sale en sus cuadros. Paseo por los caminos entre huertos, última compra de café balinés en grano y comida temprana de despedida con platos de Karangasem.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde y noche (14:30 h a 23:00 h)</span>
                    <p class="slot-text">Traslado privado al aeropuerto internacional de Bali (DPS) con margen amplio, porque el corredor sur de la isla se atasca hasta bien entrada la noche. Facturación en el vuelo internacional con salida al anochecer rumbo a Europa.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Por qué Iseh:</strong><span>La casa histórica de Spies y Meier sigue en pie y funciona hoy como villa; por ella pasaron Mick Jagger, David Bowie y Jean Paul Getty Jr.</span></div>
                <div class="info-item"><strong>Traslado con holgura:</strong><span>Salida con cuatro horas de antelación sobre la facturación. El vuelo nocturno permite cenar y dormir a bordo.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 14 -->
          <article class="day-card-single" id="dia-a-14" data-dia="14" data-title="Aterrizaje en España y AVE a Zaragoza">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Estación de Zaragoza Delicias, final del viaje"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 14 · Martes 4 de mayo</span>
                </div>
                <h3 class="day-headline">Aterrizaje en España y tren de alta velocidad directo a Zaragoza</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>Aterrizaje en Madrid o Barcelona</span>
                  <span class="day-chip"><svg><use href="#i-tren"></use></svg>AVE a Zaragoza</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 11:30 h)</span>
                    <p class="slot-text">Aterrizaje en Madrid Barajas (T4) o Barcelona El Prat (T1). Recogida de equipaje y control de aduanas en España. Enlace en tren de Cercanías a la estación de Atocha o tren directo desde Sants.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (13:30 h a 16:30 h)</span>
                    <p class="slot-text">Tren de alta velocidad AVE o Iryo directo a la estación de Zaragoza Delicias (1 h 15 min desde Madrid o 1 h 25 min desde Barcelona). Llegada a Zaragoza durante el día 4 de mayo, cumpliendo con total puntualidad el calendario fijado.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Puntualidad:</strong><span>Dormiréis en vuestra casa en Zaragoza la noche del 4 de mayo con el plan cumplido.</span></div>
                <div class="info-item"><strong>Balance:</strong><span>14 días combinando naturaleza salvaje, templos milenarios y relax exclusivo.</span></div>
              </div>
            </div>
          </article>
        </div>

        <!-- RUTA B: 14 DIAS INDIVIDUALES -->
        <div class="route-block" id="block-opcion-b" style="display:none;">
          <div class="section-head">
            <span class="section-tag">Itinerario día a día</span>
            <h2>Ruta B: Sin Java (Los 14 días al detalle)</h2>
            <p>Un solo vuelo doméstico (Bali - Komodo ida y vuelta), ritmo pausado y estancia en las cascadas y lagos sagrados de Munduk.</p>
          </div>

          <!-- DIA 1 -->
          <article class="day-card-single" id="dia-b-1" data-dia="1" data-title="AVE Zaragoza a BCN/MAD y vuelo a Bali">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Vuelo a Bali"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 1 · Miércoles 21 de abril</span>
                </div>
                <h3 class="day-headline">AVE de Zaragoza a Barcelona o Madrid y vuelo directo a Bali</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-tren"></use></svg>AVE a Madrid o Barcelona</span>
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>Vuelo directo a Bali</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana y mediodía (12:00 h a 16:00 h)</span>
                    <p class="slot-text">Tren AVE de Zaragoza Delicias a Barcelona Sants (enlace con Singapore Airlines vía Singapur) o Madrid Atocha (enlace con Qatar Airways vía Doha). Facturación de maletas directamente a Bali (DPS) en billete único protegido.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde y noche (17:30 h en adelante)</span>
                    <p class="slot-text">Salida del vuelo internacional con escala técnica confortable. Cena a bordo y descanso en vuelo intercontinental rumbo al sudeste asiático.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Gran ventaja:</strong><span>Sin escalas en Yakarta ni cambios de aeropuerto. El billete te lleva directo a Bali.</span></div>
                <div class="info-item"><strong>Equipaje:</strong><span>Facturación directa hasta Denpasar sin retirar maletas en la escala.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 2 -->
          <article class="day-card-single" id="dia-b-2" data-dia="2" data-title="Aterrizaje en Bali y traslado a Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("agung")}" alt="Monte Agung y arrozales de Sidemen"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 2 · Jueves 22 de abril</span>
                </div>
                <h3 class="day-headline">Aterrizaje en Bali y traslado directo al remanso verde de Sidemen</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>Llegada a Denpasar</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                  <span class="day-chip"><svg><use href="#i-hoja"></use></svg>Valle de Sidemen</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (16:30 h a 18:30 h)</span>
                    <p class="slot-text">Aterrizaje en el aeropuerto de Denpasar (DPS). Encuentro con vuestro chófer privado balinés en la terminal y salida inmediata hacia el este rural, evitando por completo el colapso del sur de la isla.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Noche (19:30 h a 22:00 h)</span>
                    <p class="slot-text">Llegada al Valle de Sidemen (1 h 40 min de trayecto). Check-in en vuestro hotel boutique con vistas a los campos de arroz y al volcán Agung. Cena relajada balinesa y descanso profundo en cama king-size con colchón premium.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Ruta terrestre:</strong><span>Coche privado climatizado directo al hotel sin paradas comerciales.</span></div>
                <div class="info-item"><strong>Alojamiento:</strong><span>Wapa di Ume Sidemen o Samanvaya Resort. Cuatro noches seguidas entre ríos y arrozales, sin cambiar de hotel.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 3 -->
          <article class="day-card-single" id="dia-b-3" data-dia="3" data-title="Caminata entre arrozales de Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("sidemen_rice")}" alt="Arrozales de Sidemen"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 3 · Viernes 23 de abril</span>
                </div>
                <h3 class="day-headline">Arrozales al amanecer con el Agung enfrente, telares de songket y arak de palma</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Arrozales al amanecer</span>
                  <span class="day-chip"><svg><use href="#i-cultura"></use></svg>Telar de songket</span>
                  <span class="day-chip"><svg><use href="#i-gastro"></use></svg>Destilería de arak</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:00 h a 12:30 h)</span>
                    <p class="slot-text">Salida a las siete con guía de la aldea, la única franja en la que el Agung se ve limpio antes de que lo tapen las nubes. Recorrido por los diques de los arrozales escalonados y los canales del subak de Ogang, cruzando el puente de madera que los vecinos comparten con las motos, entre árboles de clavo, cacao y nuez moscada. Se camina por fincas privadas en plena cosecha, de ahí que se entre acompañado.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (14:30 h a 18:30 h)</span>
                    <p class="slot-text">Demostración privada de hora y media en telar manual de madera, con el montaje de la urdimbre y el entrelazado del hilo metálico del songket. Al final de la tarde, visita a una familia destiladora de arak de palma en Tri Eka Buana, cuando los trepadores vuelven a subir a los cocoteros. Cierre con baño en la piscina infinita frente al cañón del río y masaje balinés.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Sin masificación:</strong><span>Sidemen conserva el ritmo del Bali de hace cuatro décadas. No hay senderos señalizados: lo que existe son rutas privadas con guía del pueblo, entre 80.000 y 150.000 IDR por persona.</span></div>
                <div class="info-item"><strong>Songket, endek y gringsing:</strong><span>El songket es brocado con hilo metálico entre las tramas y el endek es ikat solo de trama; ambos se tejen en Sidemen. El gringsing, el doble ikat, es de Tenganan, otro pueblo a una hora.</span></div>
                <div class="info-item"><strong>Arak con cabeza:</strong><span>En Tri Eka Buana cerca del 90 por ciento de las familias vive del arak de palma, pero no es una destilería con horario: la abre el guía. Se cata solo con productor conocido o marca registrada, porque hay antecedentes de adulteración con metanol.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 4 -->
          <article class="day-card-single" id="dia-b-4" data-dia="4" data-title="Santuarios Gunung Kawi y purificación">
            <div class="day-photo-wrap"><img src="{get_img("gunung_kawi")}" alt="Gunung Kawi"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 4 · Sábado 24 de abril</span>
                </div>
                <h3 class="day-headline">Santuarios de roca de Gunung Kawi y ritual de purificación sagrada</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Gunung Kawi</span>
                  <span class="day-chip"><svg><use href="#i-agua"></use></svg>Purificación en Pura Mengening</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 13:00 h)</span>
                    <p class="slot-text">Visita a los monumentales santuarios funerarios de Gunung Kawi en Tampaksiring, esculpidos en el siglo XI en las paredes de roca de un acantilado cubierto de helechos y manantiales.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 18:00 h)</span>
                    <p class="slot-text">Ceremonia de purificación tradicional del agua (*melukat*) en Pura Mengening, donde el sacerdote local realiza la bendición en manantiales cristalinos en un ambiente íntimo de recogimiento espiritual. Regreso a Sidemen para cenar.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Experiencia auténtica:</strong><span>Pura Mengening permite vivir el ritual sagrado sin las colas de Tirta Empul, un criterio avalado expresamente por Condé Nast Traveler para preservar la espiritualidad del melukat.</span></div>
                <div class="info-item"><strong>Sugerencia de Traveler:</strong><span>Para una tarde diferente de arte cerca de Ubud, Traveler destaca el Museo Renacimiento Antonio Blanco en Campuhan, una singular mansión bohemia entre jardines y cacatúas.</span></div>
                <div class="info-item"><strong>Descanso:</strong><span>Tercera de las cuatro noches seguidas en el mismo hotel de Sidemen, sin hacer y deshacer maletas.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 5 -->
          <article class="day-card-single" id="dia-b-5" data-dia="5" data-title="Pecio del Liberty en Tulamben y palacio de agua de Tirta Gangga">
            <div class="day-photo-wrap"><img src="{get_img("menjangan_reef")}" alt="Snorkel sobre un arrecife de coral"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 5 · Domingo 25 de abril</span>
                </div>
                <h3 class="day-headline">Snorkel sobre el pecio del Liberty en Tulamben y palacio de agua de Tirta Gangga</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Pecio del Liberty</span>
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Tirta Gangga</span>
                  <a class="day-chip" href="#hotel-wapa-diume" onclick="return goToHotel('hotel-wapa-diume');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Wapa di Ume Sidemen</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (06:30 h a 12:30 h)</span>
                    <p class="slot-text">Salida temprana hacia la costa noreste para llegar a Tulamben con el agua en calma y la playa aún vacía. Se entra a nado desde la orilla y a unos treinta metros aparece el casco del USAT Liberty, un buque de carga de la Segunda Guerra Mundial de 120 metros hundido en 1963: la parte alta está a cinco metros, así que se ve entera haciendo snorkel en superficie, tapizada de coral duro y blando, gorgonias y anémonas, con bancos de peces cirujano que se agrupan justo debajo. Segundo baño en el Coral Garden, unos cientos de metros al sur, entre anémonas y peces payaso.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 19:00 h)</span>
                    <p class="slot-text">Regreso parando en Tirta Gangga, el palacio de agua de los reyes de Karangasem, a media tarde, cuando los grupos organizados ya se han marchado: estanques con pasaderas de piedra, surtidores y carpas entre los jardines. Vuelta al valle de Sidemen, la cuarta y última noche en el mismo hotel antes de volar a Komodo.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>El pecio, gratis y sin botella:</strong><span>El acceso es libre desde la playa, sin entrada ni tour: solo se paga el aparcamiento y, si se quiere, el alquiler del equipo. El barco va de 5 a 30 metros de profundidad, de modo que la parte somera se cubre en superficie y el resto ya exige botella.</span></div>
                <div class="info-item"><strong>Tirta Gangga:</strong><span>Entrada de 90.000 IDR por adulto, abierto de 06:00 a 19:00, y unas 20.000 IDR más si se quiere el paseo en barca por el estanque. Mejor a primera hora o entre las 15:00 y las 16:00.</span></div>
                <div class="info-item"><strong>Carretera de montaña:</strong><span>Hay que contar entre 1 h 30 min y 2 h por trayecto desde Sidemen, no lo que estima el navegador: son curvas de montaña y se avanza despacio. No hay socorrista ni duchas públicas en Tulamben.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 6 -->
          <article class="day-card-single" id="dia-b-6" data-dia="6" data-title="Vuelo a Labuan Bajo y embarque Phinisi">
            <div class="day-photo-wrap"><img src="{get_img("kalong_sunset")}" alt="Zorros voladores en Isla Kalong"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 6 · Lunes 26 de abril</span>
                </div>
                <h3 class="day-headline">Vuelo a Labuan Bajo y embarque en barco tradicional Phinisi</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>DPS a LBJ</span>
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Goleta Phinisi</a>
                  <span class="day-chip"><svg><use href="#i-fauna"></use></svg>Zorros voladores en Kalong</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:00 h a 12:30 h)</span>
                    <p class="slot-text">Traslado al aeropuerto de Bali y vuelo directo de 1 h 10 min a Labuan Bajo (isla de Flores). Embarque directo en goleta tradicional de madera (Phinisi) con camarote doble climatizado y baño privado.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde y atardecer (13:30 h a 19:00 h)</span>
                    <p class="slot-text">Navegación hacia Isla Kelor para trekking panorámico y snorkel en arrecife. Llegada a Isla Rinca para observar dragones de Komodo salvajes con los guardaparques oficiales. Fondeo en Isla Kalong para ver volar a los zorros voladores al anochecer.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Vuelo doméstico:</strong><span>DPS a LBJ (09:10 h a 10:20 h) con Garuda Indonesia o Batik Air.</span></div>
                <div class="info-item"><strong>Barco tradicional:</strong><span>Phinisi de madera con cocinero a bordo, comidas completas y camarote climatizado.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 7 -->
          <article class="day-card-single" id="dia-b-7" data-dia="7" data-title="Amanecer en Padar y Pink Beach">
            <div class="day-photo-wrap"><img src="{get_img("pink_beach")}" alt="Pink Beach en el parque de Komodo"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 7 · Martes 27 de abril</span>
                </div>
                <h3 class="day-headline">Amanecer en Isla Padar, Pink Beach y snorkel en aguas cristalinas</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Mirador de Padar</span>
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Snorkel en Pink Beach</span>
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Noche a bordo</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Amanecer y mañana (05:15 h a 11:30 h)</span>
                    <p class="slot-text">Subida al alba al mirador de Isla Padar con sus tres bahías contiguas de arena de colores. Desayuno en cubierta con vistas a los islotes desérticos. Navegación a Pink Beach para nadar en sus aguas turquesas sobre arena rosada.</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (14:00 h a 20:00 h)</span>
                    <p class="slot-text">Navegación pausada entre calas solitarias del parque nacional. Sesión de snorkel en arrecifes someros y cena bajo las estrellas en cubierta.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Por qué el amanecer exige dormir a bordo:</strong><span>Desde enero de 2026 la capitanía de Labuan Bajo prohíbe la navegación nocturna de barcos turísticos, tras el naufragio del KM Putri Sakinah en el estrecho de Padar. Ya no se puede salir de madrugada del puerto para llegar al alba: la única vía legal es fondear la tarde anterior cerca de la isla, como hace este itinerario. Eso sí, la cima se comparte: en temporada alta se han contado más de cien barcos fondeados para el amanecer.</span></div>
                <div class="info-item"><strong>Vistas icónicas:</strong><span>El sendero de Padar tiene entre 700 y 1.000 escalones de piedra según la fuente (815 es la cifra más citada); subir al alba evita el calor.</span></div>
                <div class="info-item"><strong>Snorkel:</strong><span>Corales sanos y peces tropicales a muy pocos metros de la orilla de Pink Beach.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 8 -->
          <article class="day-card-single" id="dia-b-8" data-dia="8" data-title="Dragones en Loh Liang, mantas gigantes y Taka Makassar">
            <div class="day-photo-wrap"><img src="{get_img("komodo_dragon")}" alt="Dragón de Komodo en su hábitat"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 8 · Miércoles 28 de abril</span>
                </div>
                <h3 class="day-headline">Dragones en Loh Liang, mantas gigantes y el banco de arena de Taka Makassar</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-fauna"></use></svg>Dragones en Loh Liang</span>
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Mantas gigantes</span>
                  <span class="day-chip"><svg><use href="#i-sol"></use></svg>Taka Makassar</span>
                  <a class="day-chip chip-boat" href="#contratar-barco" onclick="return goToBarco();" title="Ver operadores, precios y cómo contratarlo"><svg><use href="#i-barco"></use></svg>Noche a bordo</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:00 h a 12:00 h)</span>
                    <p class="slot-text">Desembarque en Loh Liang, en la propia Isla Komodo, y trekking guiado por guardaparques en el circuito medio: se cruza el cauce seco donde suelen concentrarse los dragones y se sube al mirador sobre la bahía. Los animales se reúnen cerca de los puestos de los rangers, que es lo que hace fiable el avistamiento.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (13:00 h a 19:00 h)</span>
                    <p class="slot-text">Navegación corta al canal central para nadar con las mantas gigantes en Karang Makassar, donde se alimentan en las estaciones de limpieza, y parada en el banco de arena de Taka Makassar, una media luna que emerge solo con la marea baja. Atardecer en cubierta y última noche fondeados.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Todo en el mismo canal:</strong><span>Pink Beach, Loh Liang, Karang Makassar y Taka Makassar están todos entre 35 y 40 km de Labuan Bajo, agrupados en el canal central, así que los saltos entre ellos son de minutos. Quien fija el orden del día es la marea, no la distancia.</span></div>
                <div class="info-item"><strong>Pedirlo por escrito:</strong><span>Los itinerarios publicados desembarcan en Loh Liang (Isla Komodo), pero hay operadores que llevan a Loh Buaya (Rinca) porque el sendero es más corto. Conviene exigir por escrito cuál de las dos, ya que el billete del parque sirve para ambas.</span></div>
                <div class="info-item"><strong>Cupo diario desde 2026:</strong><span>El parque está limitado a 1.000 visitantes al día y la visita se reserva por la app oficial SIORA, sin venta en taquilla. El pago con tarjeta extranjera daba problemas, así que lo habitual es que lo gestione el operador del barco.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 9 -->
          <article class="day-card-single" id="dia-b-9" data-dia="9" data-title="Tortugas en Siaba y única noche en el resort con espigón">
            <div class="day-photo-wrap"><img src="{get_img("espigon_arrecife")}" alt="Espigón de madera sobre el arrecife turquesa"><span class="day-place-tag pl-komodo"><span class="place-dot"></span>Komodo</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 9 · Jueves 29 de abril</span>
                </div>
                <h3 class="day-headline">Tortugas en Siaba Besar y la única noche en el resort con espigón</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-mar"></use></svg>Tortugas en Siaba Besar</span>
                  <span class="day-chip"><svg><use href="#i-sol"></use></svg>Tarde en el espigón</span>
                  <a class="day-chip" href="#seccion-hoteles" onclick="return goToHotel('', 'espigon');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Elegir resort con espigón</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:30 h a 12:30 h)</span>
                    <p class="slot-text">Última mañana a bordo con snorkel a la deriva en la bahía de Siaba Besar, el punto de tortugas verdes del parque, que se cruzan pastando sobre los jardines de coral. Desembarque y lancha rápida privada hasta el muelle de madera del resort, entre 35 y 45 minutos de travesía.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde y noche (13:00 h a 22:00 h)</span>
                    <p class="slot-text">Comida ya en el resort y tarde entera para el arrecife propio: se baja por las escaleras del espigón y se entra al agua sin depender de ninguna barca, entre peces loro, crías de tiburón punta negra y coral vivo. Kayak o paddle por la bahía en calma, masaje en pareja frente al mar, cóctel en el extremo del espigón al caer el sol y cena de pescado de roca a la brasa con sambal matah sobre las tablas de madera.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Una sola noche, bien aprovechada:</strong><span>Se llega a mediodía y no al anochecer, así que la tarde de arrecife, el atardecer y la cena en el espigón entran completos en la única noche del resort.</span></div>
                <div class="info-item"><strong>Cuál elegir:</strong><span>Los cuatro resorts de la colección tienen espigón propio y arrecife a pie de escalera. Para finales de abril, AYANA Komodo aparece en torno a 214 a 232 euros la noche con desayuno, Sudamala Seraya sobre 272 y TA'AKTANA por encima de 1.100, así que la diferencia de precio entre ellos es enorme para una prestación equivalente.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 10 -->
          <article class="day-card-single" id="dia-b-10" data-dia="10" data-title="Vuelo a Bali y ascenso a Munduk">
            <div class="day-photo-wrap"><img src="{get_img("hotel_munduk_moding")}" alt="Ascenso a Munduk"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 10 · Viernes 30 de abril</span>
                </div>
                <h3 class="day-headline">Último amanecer en el resort, vuelo a Bali y ascenso a las montañas y cafetales de Munduk</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>LBJ a DPS</span>
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Cafetales de Munduk</span>
                  <a class="day-chip" href="#hotel-munduk-moding" onclick="return goToHotel('hotel-munduk-moding');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Munduk Moding Plantation</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (06:30 h a 13:30 h)</span>
                    <p class="slot-text">Despertar sin prisas para ver el amanecer desde el espigón de madera, el último café frente al mar de Flores antes de hacer el equipaje. Lancha a Labuan Bajo y vuelo directo de 1 h 10 min a Bali. Traslado en coche privado subiendo por las laderas hacia la cordillera norte de Munduk (a 1.000 m de altitud).</p>
                  </div>
                  <div class="day-slot-box">
                    <span class="slot-time">Tarde (15:00 h a 20:00 h)</span>
                    <p class="slot-text">Check-in en Munduk Moding Plantation, famoso por su piscina infinita sobre las nubes en una finca de café orgánico. Paseo entre cafetales arábica y chimenea en la suite por la noche.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Clima fresco:</strong><span>Temperaturas templadas muy agradables (21 a 24 grados), sin bochorno y aire puro.</span></div>
                <div class="info-item"><strong>Alojamiento:</strong><span>Munduk Moding Plantation. Cama king-size con nórdico de pluma.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 11 -->
          <article class="day-card-single" id="dia-b-11" data-dia="11" data-title="Cascadas de Banyumala y lago Tamblingan">
            <div class="day-photo-wrap"><img src="{get_img("banyumala")}" alt="Cascadas de Banyumala"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 11 · Sábado 1 de mayo</span>
                </div>
                <h3 class="day-headline">Cascadas gemelas de Banyumala y canoa en el Lago Tamblingan</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-agua"></use></svg>Cascadas de Banyumala</span>
                  <span class="day-chip"><svg><use href="#i-hoja"></use></svg>Lago Tamblingan</span>
                  <a class="day-chip" href="#hotel-munduk-moding" onclick="return goToHotel('hotel-munduk-moding');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Munduk Moding Plantation</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 12:30 h)</span>
                    <p class="slot-text">Trekking entre helechos gigantes y orquídeas salvajes hasta las cascadas gemelas de Banyumala. Baño en su piscina natural de agua cristalina y fresca rodeada de un anfiteatro verde natural.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:00 h a 18:00 h)</span>
                    <p class="slot-text">Navegación en canoa tradicional de madera doble (*pedahu*) por las aguas sagradas y silenciosas del lago Tamblingan entre bosques nubosos y pequeños templos de piedra.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Naturaleza virgen:</strong><span>Munduk y Tamblingan no tienen tráfico comercial ni turismo de autobuses.</span></div>
                <div class="info-item"><strong>Gastronomía:</strong><span>Cata de café de especialidad procesado en la propia plantación de altura.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 12 -->
          <article class="day-card-single" id="dia-b-12" data-dia="12" data-title="Trek al valle de cascadas de Sekumpul">
            <div class="day-photo-wrap"><img src="{get_img("munduk")}" alt="Colinas verdes del norte de Bali en Munduk"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 12 · Domingo 2 de mayo</span>
                </div>
                <h3 class="day-headline">Trek al fondo del valle de Sekumpul, el conjunto de cascadas del norte</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Trek de valle</span>
                  <span class="day-chip"><svg><use href="#i-agua"></use></svg>Cascadas de Sekumpul</span>
                  <a class="day-chip" href="#hotel-munduk-moding" onclick="return goToHotel('hotel-munduk-moding');" title="Ver la ficha del alojamiento"><svg><use href="#i-cama"></use></svg>Munduk Moding Plantation</a>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (07:30 h a 13:00 h)</span>
                    <p class="slot-text">Una hora de coche hasta la taquilla de Sekumpul para empezar a las ocho, antes de que suba la humedad y lleguen los grupos. El trek medio baja al fondo del valle por una larga escalera de hormigón pegada a la pared y sigue por sendero de jungla cruzando arroyos: unos 274 metros de desnivel de bajada y subida, con guía local incluido en la tarifa. Abajo, la cascada oculta y el salto principal, con poza natural donde se puede nadar.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (14:30 h a 19:00 h)</span>
                    <p class="slot-text">Vuelta a Munduk, comida tardía y tarde de recuperación en la piscina infinita sobre el mar de nubes de la plantación, con cata del café procesado en la propia finca. Última cena en la montaña antes de bajar al sur.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Tarifas y guía:</strong><span>El trek medio, con la cascada oculta y el salto principal, está entre 125.000 y 150.000 IDR por persona y ya incluye el guía local, que es obligatorio para pasar de los miradores. El trek largo, que añade las cataratas Fiji, sube a entre 200.000 y 250.000. Solo mirador, unas 20.000.</span></div>
                <div class="info-item"><strong>Aviso de falsos controles:</strong><span>En la carretera de acceso, hasta 12 km antes, hay puestos falsos con carteles de registro que piden hasta 250.000 IDR por persona y dan entradas sin valor. Solo se paga en la entrada oficial, junto al cartel de bienvenida, así que hay que avisar al conductor de que no pare en ningún control intermedio.</span></div>
                <div class="info-item"><strong>Esfuerzo real:</strong><span>Entre 324 y 400 escalones de subida a la vuelta según el ramal, terreno resbaladizo por la humedad constante y vadeos que mojan. Calzado con agarre y ropa de cambio. No es un paseo, pero tampoco requiere experiencia técnica.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 13 -->
          <article class="day-card-single" id="dia-b-13" data-dia="13" data-title="Ulun Danu Beratan, Jatiluwih y vuelo internacional nocturno">
            <div class="day-photo-wrap"><img src="{get_img("ulun_danu")}" alt="Templo Ulun Danu Beratan sobre el lago"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 13 · Lunes 3 de mayo</span>
                </div>
                <h3 class="day-headline">Templo sobre el lago Bratan y terrazas de Jatiluwih camino del aeropuerto</h3>
                <div class="day-chip-row">
                  <span class="day-chip"><svg><use href="#i-templo"></use></svg>Ulun Danu Beratan</span>
                  <span class="day-chip"><svg><use href="#i-montana"></use></svg>Jatiluwih, ruta blanca</span>
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>DPS a España, vuelo nocturno</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:00 h a 10:00 h)</span>
                    <p class="slot-text">Bajada de Munduk (entre 30 y 40 min) hasta Pura Ulun Danu Beratan, el templo que parece flotar sobre el lago y que está en la propia carretera, sin desvío. Se llega a primera hora, cuando el agua está en calma y el recinto casi vacío: a media mañana se llena de autocares. Una hora larga entre los jardines y los pabellones sobre el agua.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Mediodía y tarde (10:45 h a 23:00 h)</span>
                    <p class="slot-text">Cuarenta y cinco minutos hasta Jatiluwih, las terrazas de arroz declaradas patrimonio de la Unesco por su sistema de riego subak. Recorrido de la ruta blanca, unas dos horas por dentro de los arrozales, y comida con el valle enfrente. Salida a las tres de la tarde como muy tarde y traslado al aeropuerto para el vuelo internacional nocturno.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>Entradas:</strong><span>Ulun Danu Beratan subió a 100.000 IDR por adulto extranjero el 1 de julio de 2026, solo en taquilla y con descuento del 20 al 30 por ciento si se contrata con agencia. Jatiluwih está en 75.000 IDR verificadas más 5.000 de aparcamiento del coche; alguna guía ya publica 100.000, cifra que no se ha podido confirmar en fuente indonesia.</span></div>
                <div class="info-item"><strong>Cinco rutas por color:</strong><span>Jatiluwih tiene señalizadas cinco: roja (1 h), amarilla (1 h 10 min), blanca (2 h), verde (6 km, 2 h 30 min a 3 h) y azul (7 km, 4 h). La blanca es la que entra de verdad en el paisaje sin comerse el día.</span></div>
                <div class="info-item"><strong>Por qué de mañana:</strong><span>En los dos sitios la niebla y las nubes entran a mediodía, así que las vistas limpias son las de primera hora. Jatiluwih al aeropuerto son entre 2 h 30 min y 3 h por la congestión del sur.</span></div>
              </div>
            </div>
          </article>

          <!-- DIA 14 -->
          <article class="day-card-single" id="dia-b-14" data-dia="14" data-title="Llegada a España y AVE directo a Zaragoza">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Estación de Zaragoza Delicias, final del viaje"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap">
              <div>
                <div class="day-meta-top">
                  <span class="day-date-title">Día 14 · Martes 4 de mayo</span>
                </div>
                <h3 class="day-headline">Aterrizaje en España y tren de alta velocidad a Zaragoza Delicias</h3>
                <div class="day-chip-row">
                  <span class="day-chip chip-flight"><svg><use href="#i-vuelo"></use></svg>Aterrizaje en Madrid o Barcelona</span>
                  <span class="day-chip"><svg><use href="#i-tren"></use></svg>AVE a Zaragoza</span>
                </div>
                <div class="day-slots-list">
                  <div class="day-slot-box">
                    <span class="slot-time">Mañana (08:30 h a 11:30 h)</span>
                    <p class="slot-text">Llegada a primera hora de la mañana a Barcelona El Prat o Madrid Barajas. Recogida de equipaje y traslado inmediato a la estación de tren de Sants o Atocha.</p>
                  </div>
                  <div class="day-slot-box coral-accent">
                    <span class="slot-time">Tarde (13:30 h a 16:30 h)</span>
                    <p class="slot-text">Tren de alta velocidad AVE o Iryo directo a la estación de Zaragoza Delicias. Estaréis en Zaragoza a lo largo de la tarde del 4 de mayo, cumpliendo con total puntualidad vuestro calendario fijado.</p>
                  </div>
                </div>
              </div>
              <div class="day-info-grid">
                <div class="info-item"><strong>En casa el 4 de mayo:</strong><span>Compromiso temporal cumplido con exactitud, descansados y sin perder días.</span></div>
                <div class="info-item"><strong>Balance:</strong><span>Viaje impecable combinando mar virgen, vida submarina mundial y cultura real.</span></div>
              </div>
            </div>
          </article>
        </div>

        <div class="opciones-viaje" id="opciones-viaje">
          <button class="op-btn active" id="op-btn-d" onclick="switchRoute('opcion-d')"><span class="op-num">Opción 1</span><strong>Dos volcanes y playa</strong><span class="op-desc">Merapi y Bromo, y dos noches en la playa de Lembongan</span></button>
          <button class="op-btn" id="op-btn-c" onclick="switchRoute('opcion-c')"><span class="op-num">Opción 2</span><strong>Tres volcanes</strong><span class="op-desc">Merapi, Bromo y el cráter del Ijen</span></button>
        </div>

        <div class="route-block" id="block-opcion-d">
          <div class="section-head">
            <span class="section-tag">Opción 1 · Dos volcanes y playa</span>
            <h2>El viaje día a día</h2>
            <p>Del 26 de abril al 10 de mayo: 15 días de puerta a puerta y 12 noches en Indonesia. Java de oeste a este con dos volcanes, el Merapi en todoterreno y el amanecer del Bromo, y cruce a Bali el mismo día. Bali de norte a sur hasta los acantilados de Nusa Penida, dos noches en la playa de Nusa Lembongan para ver las mantas y la última en Sanur, cerca del aeropuerto. De vuelta, una tarde en Singapur. Sin el madrugón del Ijen.</p>
          </div>
          <article class="day-card-single" id="dia-d-1" data-dia="1" data-title="Tren a Barcelona y vuelo a Singapur">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Tren a Barcelona y vuelo a Singapur" loading="lazy"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 1 · Lunes 26 de abril</span></div>
              <h3 class="day-headline">Tren a Barcelona y vuelo directo a Singapur</h3>
              <div class="day-chip-row"><span class="day-chip">Tren a Barcelona</span><span class="day-chip">Barcelona 12:50</span><span class="day-chip">13 h 20 min de vuelo</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Primera hora</span><p class="slot-text">Primer tren directo de Zaragoza Delicias a Barcelona Sants (alrededor de 1 h 40 min) y taxi a El Prat, unos 25 minutos. Hay que estar en el aeropuerto hacia las 10:00.</p></div><div class="day-slot-box"><span class="slot-time">12:50</span><p class="slot-text">Despega el vuelo directo de Barcelona a Singapur: 13 h 20 min. Se llega el martes 27 a las 8:10, hora de Singapur.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Tren:</strong><span>Comprad uno que llegue a Sants antes de las 9:45. Si no lo hay, lo tranquilo es dormir en Barcelona el domingo 25.</span></div><div class="info-item"><strong>Maletas:</strong><span>Al facturar, preguntad si van directas hasta Yakarta.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-2" data-dia="2" data-title="Escala en Singapur y llegada a Java">
            <div class="day-photo-wrap"><img src="{get_img("borobudur")}" alt="Escala en Singapur y llegada a Java" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_mariposas")}" alt="Jardín de mariposas del aeropuerto de Changi, en la terminal 3" loading="lazy"><figcaption>Jardín de mariposas del aeropuerto de Changi, en la terminal 3</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 2 · Martes 27 de abril</span></div>
              <h3 class="day-headline">Singapur, Yakarta y salto a Yogyakarta</h3>
              <div class="day-chip-row"><span class="day-chip">Singapur 8:10</span><span class="day-chip">Yakarta 13:25</span><span class="day-chip">Vuelo a Yogyakarta</span><span class="day-chip">Plataran Borobudur</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">8:10 a 12:35</span><p class="slot-text">Escala de 4 h 25 min en Singapur, sin salir del aeropuerto: estirar las piernas, desayunar y ver el jardín de mariposas de la terminal 3.</p></div><div class="day-slot-box"><span class="slot-time">12:35 a 13:25</span><p class="slot-text">Vuelo de Singapur a Yakarta, 1 h 50 min. Se gana una hora de reloj.</p></div><div class="day-slot-box"><span class="slot-time">Tarde y noche</span><p class="slot-text">Inmigración y vuelo interno de 1 h 20 min a Yogyakarta (aeropuerto YIA). Chófer a Borobudur, algo más de 1 hora: se llega hacia las 20:00, a cenar y a dormir.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Vuelo interno:</strong><span>Reservad uno que salga a partir de las 16:30, tres horas después de aterrizar.</span></div><div class="info-item"><strong>Alojamiento:</strong><span>Plataran Heritage Borobudur, 1 noche.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-3" data-dia="3" data-title="Borobudur y Prambanan">
            <div class="day-photo-wrap"><img src="{get_img("borobudur_setumbu")}" alt="Borobudur y Prambanan" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("borobudur_relief")}" alt="Relieve tallado en piedra de Borobudur" loading="lazy"><figcaption>Relieve tallado en piedra de Borobudur</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("prambanan")}" alt="Prambanan, templo hinduista (Java)" loading="lazy"><figcaption>Prambanan, templo hinduista (Java)</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("ramayana_ballet")}" alt="Ballet Ramayana (en la foto, el de Prambanan)" loading="lazy"><figcaption>Ballet Ramayana (en la foto, el de Prambanan)</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 3 · Miércoles 28 de abril</span></div>
              <h3 class="day-headline">Borobudur por la mañana y Prambanan por la tarde</h3>
              <div class="day-chip-row"><span class="day-chip">Borobudur</span><span class="day-chip">Prambanan</span><span class="day-chip">Ramayana en Purawisata</span><span class="day-chip">Noche en Yogyakarta</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">5:00, opcional</span><p class="slot-text">Amanecer en la colina de Setumbu, a 10 minutos del hotel, si el cuerpo acompaña y está despejado. Si no, a dormir: queda el amanecer del Bromo.</p></div><div class="day-slot-box"><span class="slot-time">8:30</span><p class="slot-text">Subida a Borobudur, el templo budista más grande del mundo, en el primer turno: menos calor y menos gente. Vuelta al hotel a recoger la maleta y comer.</p></div><div class="day-slot-box"><span class="slot-time">15:00</span><p class="slot-text">Prambanan, el gran conjunto hinduista del siglo IX, con la luz de la tarde. Salid del hotel antes de las 13:30: la última entrada es hacia las 16:00 y cierra hacia las 17:00.</p></div><div class="day-slot-box"><span class="slot-time">Noche</span><p class="slot-text">Llegada al hotel de Yogyakarta y ballet Ramayana en el teatro Purawisata, a 10 minutos en coche.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>The Phoenix Hotel Yogyakarta, 2 noches. A cinco minutos en coche de la estación del tren.</span></div><div class="info-item"><strong>Entradas:</strong><span>La subida a Borobudur va por turnos y con cupo: comprad la de las 8:30 con antelación.</span></div><div class="info-item"><strong>Ramayana:</strong><span>Unas webs ponen la función a las 19:30 y otras a las 20:00: mirad la hora de vuestra entrada.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-4" data-dia="4" data-title="Merapi y Yogyakarta">
            <div class="day-photo-wrap"><img src="{get_img("merapi")}" alt="Merapi y Yogyakarta" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("yogya_kraton")}" alt="Pabellón ceremonial del Kraton de Yogyakarta" loading="lazy"><figcaption>Pabellón ceremonial del Kraton de Yogyakarta</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("yogya_tamansari")}" alt="Taman Sari, el antiguo castillo de agua del sultán" loading="lazy"><figcaption>Taman Sari, el antiguo castillo de agua del sultán</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("gudeg")}" alt="Gudeg, el plato tradicional de Yogyakarta" loading="lazy"><figcaption>Gudeg, el plato tradicional de Yogyakarta</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 4 · Jueves 29 de abril</span></div>
              <h3 class="day-headline">Jeep en el volcán Merapi y Yogyakarta real</h3>
              <div class="day-chip-row"><span class="day-chip">Jeep en el Merapi</span><span class="day-chip">Kraton</span><span class="day-chip">Taman Sari</span><span class="day-chip">Malioboro</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:30</span><p class="slot-text">Coche de 45 minutos y ruta de unas 2 horas en todoterreno por las coladas de lava del Merapi, el volcán más activo de Java. A primera hora el cono suele estar despejado.</p></div><div class="day-slot-box"><span class="slot-time">11:00</span><p class="slot-text">Palacio del sultán (Kraton), que cierra hacia las 14:00, y el antiguo palacio de agua de Taman Sari, abierto hasta las 15:00.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Piscina y descanso. Al caer el sol, la calle Malioboro y cena de gudeg.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>The Phoenix Hotel Yogyakarta, segunda noche.</span></div><div class="info-item"><strong>Volcán:</strong><span>Está en nivel 3 de 4 y suelta lava por la ladera casi a diario. Los todoterrenos van por la zona baja permitida: confirmadlo la víspera con el operador.</span></div><div class="info-item"><strong>Mañana:</strong><span>El tren sale a las 6:35: maleta hecha y desayuno para llevar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-5" data-dia="5" data-title="Tren al Bromo">
            <div class="day-photo-wrap"><img src="{get_img("bromo_caldera")}" alt="Tren al Bromo" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_bromo_caballos")}" alt="Caballos cruzando el mar de arena hacia el Batok" loading="lazy"><figcaption>Caballos cruzando el mar de arena hacia el Batok</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_poten")}" alt="Templo Pura Luhur Poten en el mar de arena" loading="lazy"><figcaption>Templo Pura Luhur Poten en el mar de arena</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 5 · Viernes 30 de abril</span></div>
              <h3 class="day-headline">Tren por Java oriental hasta el Bromo</h3>
              <div class="day-chip-row"><span class="day-chip">Tren de las 6:35</span><span class="day-chip">Coche al Bromo</span><span class="day-chip">Atardecer en la caldera</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:35</span><p class="slot-text">Tren Sancaka de Yogyakarta a Surabaya Gubeng, con llegada a las 10:35. Cuatro horas entre arrozales y volcanes.</p></div><div class="day-slot-box"><span class="slot-time">11:00</span><p class="slot-text">Coche hasta la montaña del Tengger, unas 3 horas más la parada para comer.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Si está despejado, atardecer sobre la caldera desde Cemoro Lawang: es vuestro seguro por si mañana amanece con nubes. Cena pronto y a dormir.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Jiwa Jawa Resort Bromo, 1 noche. A 2.000 metros: unos 10 grados de noche.</span></div><div class="info-item"><strong>Tren:</strong><span>Es el horario en vigor desde el 1 de diciembre de 2026. Confirmadlo en la app KAI Access al comprar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-6" data-dia="6" data-title="Bromo y cruce a Bali">
            <div class="day-photo-wrap"><img src="{get_img("bromo_amanecer")}" alt="Amanecer en el Bromo" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_penanjakan")}" alt="El Bromo desde el mirador de Penanjakan" loading="lazy"><figcaption>El Bromo desde el mirador de Penanjakan</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_penanjakan_gente")}" alt="El mirador de Penanjakan lleno al amanecer" loading="lazy"><figcaption>El mirador de Penanjakan lleno al amanecer</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_bromo_crater")}" alt="Fumarola del cráter del Bromo, con el borde hoy cerrado" loading="lazy"><figcaption>Fumarola del cráter del Bromo, con el borde hoy cerrado</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 6 · Sábado 1 de mayo</span></div>
              <h3 class="day-headline">Amanecer sobre el Bromo y cruce a Bali</h3>
              <div class="day-chip-row"><span class="day-chip">Mirador de Penanjakan</span><span class="day-chip">Mar de arena</span><span class="day-chip">Ferry a Gilimanuk</span><span class="day-chip">Pemuteran</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">3:30</span><p class="slot-text">Todoterreno al mirador de Penanjakan para ver amanecer sobre el Bromo humeante, con el Semeru detrás. Después, el mar de arena.</p></div><div class="day-slot-box"><span class="slot-time">9:00</span><p class="slot-text">Desayuno y coche hasta Ketapang por la costa norte, unas 5 horas y media con la parada para comer.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Ferry de 45 minutos a Gilimanuk (Bali), donde se adelanta el reloj una hora, y 45 minutos más hasta Pemuteran. Llegada hacia las 19:00, hora de Bali.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Taman Sari Bali Resort, en primera línea de playa en Pemuteran, 2 noches.</span></div><div class="info-item"><strong>El cráter:</strong><span>Desde la erupción del 5 de noviembre de 2026 no se puede pasar a menos de 1 km: no contéis con subir al borde. El mirador sigue abierto. Comprobadlo una semana antes.</span></div><div class="info-item"><strong>Entradas:</strong><span>Solo online y con cupo diario. El 1 de mayo es festivo y se llena: que las compre el operador con tiempo.</span></div><div class="info-item"><strong>Ritmo:</strong><span>Es el día más largo del viaje y en el ferry puede haber cola. Un solo operador para el Bromo y el traslado.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-7" data-dia="7" data-title="Snorkel en Menjangan">
            <div class="day-photo-wrap"><img src="{get_img("menjangan_reef")}" alt="Snorkel en Menjangan" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_pemuteran_pez")}" alt="Pez mariposa en el arrecife de Pemuteran" loading="lazy"><figcaption>Pez mariposa en el arrecife de Pemuteran</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 7 · Domingo 2 de mayo</span></div>
              <h3 class="day-headline">Snorkel en las paredes de coral de Menjangan</h3>
              <div class="day-chip-row"><span class="day-chip">Isla de Menjangan</span><span class="day-chip">Paredes de coral</span><span class="day-chip">Biorock</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">Barca de 30 minutos a Menjangan, en el Parque Nacional de Bali Occidental: paredes de coral que caen en vertical a pocos metros de la orilla.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Snorkel frente al hotel sobre el arrecife artificial de Biorock y descanso, después del madrugón del Bromo y el viaje largo.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Excursión:</strong><span>El hotel organiza la barca a Menjangan.</span></div><div class="info-item"><strong>Ritmo:</strong><span>Día tranquilo para recuperar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-8" data-dia="8" data-title="Munduk y Banyumala">
            <div class="day-photo-wrap"><img src="{get_img("banyumala")}" alt="Munduk y Banyumala" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("munduk")}" alt="El pueblo de montaña de Munduk entre colinas verdes" loading="lazy"><figcaption>El pueblo de montaña de Munduk entre colinas verdes</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("tamblingan")}" alt="Lago Tamblingan en canoa tradicional" loading="lazy"><figcaption>Lago Tamblingan en canoa tradicional</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 8 · Lunes 3 de mayo</span></div>
              <h3 class="day-headline">Munduk, cascadas de Banyumala y lago Tamblingan</h3>
              <div class="day-chip-row"><span class="day-chip">Munduk</span><span class="day-chip">Banyumala</span><span class="day-chip">Lago Tamblingan</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">Traslado de 1 h 30 min a Munduk, entre selva, cafetales y niebla. Baño en las cascadas gemelas de Banyumala.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Canoa tradicional en el lago Tamblingan.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Munduk Moding Plantation, 1 noche.</span></div><div class="info-item"><strong>Clima:</strong><span>Fresco por la noche: llevar una capa.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-9" data-dia="9" data-title="Sekumpul y Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("tirta_empul")}" alt="Sekumpul y Sidemen" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sekumpul")}" alt="Cascadas de Sekumpul" loading="lazy"><figcaption>Cascadas de Sekumpul</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 9 · Martes 4 de mayo</span></div>
              <h3 class="day-headline">Sekumpul, Tirta Empul y llegada a Sidemen</h3>
              <div class="day-chip-row"><span class="day-chip">Cascadas de Sekumpul</span><span class="day-chip">Tirta Empul</span><span class="day-chip">Sidemen</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:30</span><p class="slot-text">Coche de 1 h 15 min y trek a las cascadas de Sekumpul, las más espectaculares de Bali: unas 3 horas entre bajada, baño y subida.</p></div><div class="day-slot-box"><span class="slot-time">14:30</span><p class="slot-text">Baño ritual en los manantiales de Tirta Empul, a unas 2 horas de coche.</p></div><div class="day-slot-box"><span class="slot-time">17:30</span><p class="slot-text">Llegada al valle de Sidemen, 1 hora más.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Wapa di Ume Sidemen, 2 noches.</span></div><div class="info-item"><strong>Ropa:</strong><span>Sarong en los templos: se presta en la entrada.</span></div><div class="info-item"><strong>Ritmo:</strong><span>Más de 4 horas de coche en total. Si vais tarde, saltaos Tirta Empul y no Sekumpul.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-10" data-dia="10" data-title="Pecio del Liberty y Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("sidemen_rice")}" alt="Pecio del Liberty y Sidemen" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_liberty")}" alt="El pecio del USAT Liberty bajo el agua en Tulamben" loading="lazy"><figcaption>El pecio del USAT Liberty bajo el agua en Tulamben</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_tirtagangga")}" alt="Estanques con pasaderas de Tirta Gangga" loading="lazy"><figcaption>Estanques con pasaderas de Tirta Gangga</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("agung")}" alt="El monte Agung reflejado en los arrozales" loading="lazy"><figcaption>El monte Agung reflejado en los arrozales</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 10 · Miércoles 5 de mayo</span></div>
              <h3 class="day-headline">Pecio del Liberty y arrozales de Sidemen</h3>
              <div class="day-chip-row"><span class="day-chip">Pecio del Liberty</span><span class="day-chip">Tirta Gangga</span><span class="day-chip">Arrozales</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:00</span><p class="slot-text">Coche a Tulamben, 1 h 20 min, para llegar con el agua tranquila. Snorkel sobre el pecio del USAT Liberty, a pocos metros de la orilla.</p></div><div class="day-slot-box"><span class="slot-time">12:30</span><p class="slot-text">Tirta Gangga, el palacio de agua, de camino de vuelta.</p></div><div class="day-slot-box"><span class="slot-time">16:30</span><p class="slot-text">Paseo entre los arrozales de Sidemen, con el volcán Agung de fondo y la mejor luz del día.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Snorkel:</strong><span>El pecio se ve desde la superficie. Gafas y aletas se alquilan en la playa.</span></div><div class="info-item"><strong>Mañana:</strong><span>El barco sale de Kusamba, a media hora: no hay que madrugar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-11" data-dia="11" data-title="Nusa Penida y Lembongan">
            <div class="day-photo-wrap"><img src="{get_img("kelingking")}" alt="Nusa Penida y Lembongan" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Nusa Penida</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_angels")}" alt="Angel&#39;s Billabong, la poza entre rocas de Nusa Penida" loading="lazy"><figcaption>Angel&#39;s Billabong, la poza entre rocas de Nusa Penida</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 11 · Jueves 6 de mayo</span></div>
              <h3 class="day-headline">Nusa Penida en un día y noche en la playa</h3>
              <div class="day-chip-row"><span class="day-chip">Barco desde Kusamba</span><span class="day-chip">Angel&#39;s Billabong</span><span class="day-chip">Kelingking</span><span class="day-chip">Barca a Lembongan</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">8:00</span><p class="slot-text">Coche al puerto de Kusamba, a media hora de Sidemen, y barco rápido de unos 30 minutos a Nusa Penida.</p></div><div class="day-slot-box"><span class="slot-time">10:30</span><p class="slot-text">Con conductor y las maletas en el coche: Angel&#39;s Billabong y Broken Beach, una poza natural y un arco de roca sobre el mar.</p></div><div class="day-slot-box"><span class="slot-time">13:00</span><p class="slot-text">Comida y mirador de Kelingking, el acantilado con forma de dinosaurio.</p></div><div class="day-slot-box"><span class="slot-time">16:00</span><p class="slot-text">Barca de 15 minutos a Nusa Lembongan. Baño y cena junto a la arena en Mushroom Bay.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Hai Tide Beach Resort, en primera línea de Mushroom Bay, 2 noches.</span></div><div class="info-item"><strong>Barca:</strong><span>Confirmad la hora de la última al llegar al puerto: hay que estar allí antes de las 16:00.</span></div><div class="info-item"><strong>Festivo:</strong><span>El 6 de mayo es festivo en Indonesia: reservad barco y conductor con antelación.</span></div><div class="info-item"><strong>Tasa:</strong><span>25.000 rupias por persona al llegar a las islas, en efectivo.</span></div><div class="info-item"><strong>Seguridad:</strong><span>En Angel&#39;s Billabong, solo mirar: las olas entran sin avisar. En Kelingking, quedaos en el mirador.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-12" data-dia="12" data-title="Mantas y playas de Lembongan">
            <div class="day-photo-wrap"><img src="{get_img("manta_ray")}" alt="Mantas y playas de Lembongan" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Nusa Lembongan</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_crystal")}" alt="Crystal Bay y el islote de Batumejinong" loading="lazy"><figcaption>Crystal Bay y el islote de Batumejinong</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_devils_tear")}" alt="Devil&#39;s Tear, el rompeolas de Lembongan" loading="lazy"><figcaption>Devil&#39;s Tear, el rompeolas de Lembongan</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 12 · Viernes 7 de mayo</span></div>
              <h3 class="day-headline">Mantas por la mañana y tarde de playa</h3>
              <div class="day-chip-row"><span class="day-chip">Manta Bay</span><span class="day-chip">Dream Beach</span><span class="day-chip">Mushroom Bay</span><span class="day-chip">Devil&#39;s Tear</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">8:00</span><p class="slot-text">Barca desde Lembongan, unas 3 horas: en Manta Bay las mantas nadan cerca de la superficie. La salida para en otros dos puntos de coral.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Baño en Mushroom Bay y paseo a Dream Beach, sin maletas ni prisas.</p></div><div class="day-slot-box"><span class="slot-time">Atardecer</span><p class="slot-text">Devil&#39;s Tear, donde las olas revientan contra la roca.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Hai Tide Beach Resort, segunda noche.</span></div><div class="info-item"><strong>Mar:</strong><span>Corrientes fuertes: siempre con barquero y guía locales.</span></div><div class="info-item"><strong>Margen:</strong><span>Si el mar no deja salir, queda la mañana del 8.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-13" data-dia="13" data-title="Playas de Lembongan y Sanur">
            <div class="day-photo-wrap"><img src="{get_img("lembongan_playa")}" alt="Playas de Lembongan y Sanur" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Lembongan</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_blue_lagoon")}" alt="Blue Lagoon de Nusa Ceningan" loading="lazy"><figcaption>Blue Lagoon de Nusa Ceningan</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_puente_amarillo")}" alt="Puente amarillo entre Lembongan y Ceningan" loading="lazy"><figcaption>Puente amarillo entre Lembongan y Ceningan</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sanur")}" alt="Pabellón junto al mar en el paseo de Sanur" loading="lazy"><figcaption>Pabellón junto al mar en el paseo de Sanur</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("babi_guling")}" alt="Babi guling, el cerdo asado ceremonial balinés" loading="lazy"><figcaption>Babi guling, el cerdo asado ceremonial balinés</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 13 · Sábado 8 de mayo</span></div>
              <h3 class="day-headline">Playas de Lembongan y última noche en Sanur</h3>
              <div class="day-chip-row"><span class="day-chip">Blue Lagoon</span><span class="day-chip">Mushroom Bay</span><span class="day-chip">Barco a Sanur</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">En moto o carrito eléctrico por el puente amarillo hasta Nusa Ceningan y su Blue Lagoon. Último baño en Mushroom Bay, de agua turquesa y tranquila.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Comida en la playa y barco rápido a Sanur hacia las 15:00, 30 minutos. Paseo por la playa de Sanur y cena de despedida.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Bebek Cottages Sanur, 1 noche. A una media hora del aeropuerto.</span></div><div class="info-item"><strong>Por qué Sanur:</strong><span>El vuelo sale a las 10:05 del día siguiente: dormir en la isla y depender del primer barco es demasiado justo.</span></div><div class="info-item"><strong>Barco:</strong><span>Los últimos salen hacia las 16:30: no lo dejéis para el final.</span></div><div class="info-item"><strong>Baño:</strong><span>En Dream Beach hay corrientes: bañarse en Mushroom Bay.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-14" data-dia="14" data-title="Escala en Singapur">
            <div class="day-photo-wrap"><img src="{get_img("sg_supertree")}" alt="Escala en Singapur" loading="lazy"><span class="day-place-tag pl-singapur"><span class="place-dot"></span>Singapur</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_chinatown")}" alt="Casas de colores y farolillos en Chinatown" loading="lazy"><figcaption>Casas de colores y farolillos en Chinatown</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_maxwell")}" alt="Maxwell Food Centre: aquí se come el arroz con pollo" loading="lazy"><figcaption>Maxwell Food Centre: aquí se come el arroz con pollo</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_rice")}" alt="Arroz con pollo de Hainan, el plato nacional" loading="lazy"><figcaption>Arroz con pollo de Hainan, el plato nacional</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_buddha")}" alt="Templo de la Reliquia del Diente de Buda, en Chinatown" loading="lazy"><figcaption>Templo de la Reliquia del Diente de Buda, en Chinatown</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_marina")}" alt="Marina Bay Sands visto desde el otro lado de la bahía" loading="lazy"><figcaption>Marina Bay Sands visto desde el otro lado de la bahía</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_cloud")}" alt="La montaña de plantas del Cloud Forest, bajo la cúpula" loading="lazy"><figcaption>La montaña de plantas del Cloud Forest, bajo la cúpula</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("changi_jewel")}" alt="La cascada interior del Jewel, en el aeropuerto de Changi" loading="lazy"><figcaption>La cascada interior del Jewel, en el aeropuerto de Changi</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 14 · Domingo 9 de mayo</span></div>
              <h3 class="day-headline">Adiós a Bali y tarde en Singapur</h3>
              <div class="day-chip-row"><span class="day-chip">Bali 10:05</span><span class="day-chip">Singapur 12:45</span><span class="day-chip">Chinatown</span><span class="day-chip">Gardens by the Bay</span><span class="day-chip">Singapur 23:35</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:00</span><p class="slot-text">Coche de Sanur al aeropuerto de Bali. El vuelo sale a las 10:05 y llega a Singapur a las 12:45.</p></div><div class="day-slot-box"><span class="slot-time">13:45</span><p class="slot-text">Pasar inmigración, dejar el equipaje de mano en la consigna de Changi y taxi al centro, una media hora.</p></div><div class="day-slot-box"><span class="slot-time">14:30</span><p class="slot-text">Chinatown: arroz con pollo en Maxwell Food Centre y el Templo de la Reliquia del Diente de Buda, justo al lado.</p></div><div class="day-slot-box"><span class="slot-time">16:00</span><p class="slot-text">Marina Bay: la estatua del Merlion y el paseo de la bahía frente al Marina Bay Sands.</p></div><div class="day-slot-box"><span class="slot-time">17:15</span><p class="slot-text">Gardens by the Bay: el Cloud Forest, una montaña de plantas con cascada bajo una cúpula. Cena en Satay by the Bay.</p></div><div class="day-slot-box"><span class="slot-time">19:45</span><p class="slot-text">Garden Rhapsody: los superárboles se encienden con música. Es gratis y dura unos 15 minutos.</p></div><div class="day-slot-box"><span class="slot-time">21:00</span><p class="slot-text">De vuelta en Changi: la cascada interior del Jewel, recoger el equipaje y control. El vuelo a Barcelona sale a las 23:35.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Papeles:</strong><span>Para salir del aeropuerto hace falta la SG Arrival Card, la tarjeta de entrada a Singapur: gratis y online, desde el 7 de mayo.</span></div><div class="info-item"><strong>Hora límite:</strong><span>Estad en Changi a las 21:30 como muy tarde.</span></div><div class="info-item"><strong>Maletas:</strong><span>En Bali, pedid que las facturen hasta Barcelona y llevad en la mochila ropa limpia y lo del día.</span></div><div class="info-item"><strong>Si llueve o hay cansancio:</strong><span>El Cloud Forest es cubierto, y el Jewel está en el propio aeropuerto.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-d-15" data-dia="15" data-title="Llegada a Zaragoza">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Llegada a Zaragoza" loading="lazy"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 15 · Lunes 10 de mayo</span></div>
              <h3 class="day-headline">Barcelona y tren a Zaragoza</h3>
              <div class="day-chip-row"><span class="day-chip">Barcelona 6:55</span><span class="day-chip">Tren a Zaragoza</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:55</span><p class="slot-text">Aterrizaje en Barcelona después de 13 h 20 min de vuelo nocturno. Maletas y taxi a Sants.</p></div><div class="day-slot-box"><span class="slot-time">Media mañana</span><p class="slot-text">Tren directo a Zaragoza Delicias, alrededor de 1 h 40 min. En casa hacia el mediodía.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Tren:</strong><span>Reservad uno a partir de las 9:30, por si el vuelo se retrasa.</span></div><div class="info-item"><strong>Balance:</strong><span>Java de oeste a este, Bali de norte a sur, mantas en Nusa Penida, playa en Lembongan y una tarde en Singapur.</span></div></div></div>
          </article>
        </div>

        <div class="route-block" id="block-opcion-c" style="display:none;">
          <div class="section-head">
            <span class="section-tag">Opción 2 · Tres volcanes</span>
            <h2>El viaje día a día</h2>
            <p>Del 26 de abril al 10 de mayo: 15 días de puerta a puerta y 12 noches en Indonesia. Java de oeste a este por tierra (Borobudur, Merapi, Bromo e Ijen) y ferry a Bali, que se recorre de norte a sur hasta las mantas de Nusa Penida, con la última noche en Sanur. De vuelta, una tarde en Singapur. Un solo vuelo interno.</p>
          </div>
          <article class="day-card-single" id="dia-c-1" data-dia="1" data-title="Tren a Barcelona y vuelo a Singapur">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Tren a Barcelona y vuelo a Singapur" loading="lazy"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 1 · Lunes 26 de abril</span></div>
              <h3 class="day-headline">Tren a Barcelona y vuelo directo a Singapur</h3>
              <div class="day-chip-row"><span class="day-chip">Tren a Barcelona</span><span class="day-chip">Barcelona 12:50</span><span class="day-chip">13 h 20 min de vuelo</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Primera hora</span><p class="slot-text">Primer tren directo de Zaragoza Delicias a Barcelona Sants (alrededor de 1 h 40 min) y taxi a El Prat, unos 25 minutos. Hay que estar en el aeropuerto hacia las 10:00.</p></div><div class="day-slot-box"><span class="slot-time">12:50</span><p class="slot-text">Despega el vuelo directo de Barcelona a Singapur: 13 h 20 min. Se llega el martes 27 a las 8:10, hora de Singapur.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Tren:</strong><span>Comprad uno que llegue a Sants antes de las 9:45. Si no lo hay, lo tranquilo es dormir en Barcelona el domingo 25.</span></div><div class="info-item"><strong>Maletas:</strong><span>Al facturar, preguntad si van directas hasta Yakarta.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-2" data-dia="2" data-title="Escala en Singapur y llegada a Java">
            <div class="day-photo-wrap"><img src="{get_img("borobudur")}" alt="Escala en Singapur y llegada a Java" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_mariposas")}" alt="Jardín de mariposas del aeropuerto de Changi, en la terminal 3" loading="lazy"><figcaption>Jardín de mariposas del aeropuerto de Changi, en la terminal 3</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 2 · Martes 27 de abril</span></div>
              <h3 class="day-headline">Singapur, Yakarta y salto a Yogyakarta</h3>
              <div class="day-chip-row"><span class="day-chip">Singapur 8:10</span><span class="day-chip">Yakarta 13:25</span><span class="day-chip">Vuelo a Yogyakarta</span><span class="day-chip">Plataran Borobudur</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">8:10 a 12:35</span><p class="slot-text">Escala de 4 h 25 min en Singapur, sin salir del aeropuerto: estirar las piernas, desayunar y ver el jardín de mariposas de la terminal 3.</p></div><div class="day-slot-box"><span class="slot-time">12:35 a 13:25</span><p class="slot-text">Vuelo de Singapur a Yakarta, 1 h 50 min. Se gana una hora de reloj.</p></div><div class="day-slot-box"><span class="slot-time">Tarde y noche</span><p class="slot-text">Inmigración y vuelo interno de 1 h 20 min a Yogyakarta (aeropuerto YIA). Chófer a Borobudur, algo más de 1 hora: se llega hacia las 20:00, a cenar y a dormir.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Vuelo interno:</strong><span>Reservad uno que salga a partir de las 16:30, tres horas después de aterrizar.</span></div><div class="info-item"><strong>Alojamiento:</strong><span>Plataran Heritage Borobudur, 1 noche.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-3" data-dia="3" data-title="Borobudur y Prambanan">
            <div class="day-photo-wrap"><img src="{get_img("borobudur_setumbu")}" alt="Borobudur y Prambanan" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("borobudur_relief")}" alt="Relieve tallado en piedra de Borobudur" loading="lazy"><figcaption>Relieve tallado en piedra de Borobudur</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("prambanan")}" alt="Prambanan, templo hinduista (Java)" loading="lazy"><figcaption>Prambanan, templo hinduista (Java)</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("ramayana_ballet")}" alt="Ballet Ramayana (en la foto, el de Prambanan)" loading="lazy"><figcaption>Ballet Ramayana (en la foto, el de Prambanan)</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 3 · Miércoles 28 de abril</span></div>
              <h3 class="day-headline">Borobudur por la mañana y Prambanan por la tarde</h3>
              <div class="day-chip-row"><span class="day-chip">Borobudur</span><span class="day-chip">Prambanan</span><span class="day-chip">Ramayana en Purawisata</span><span class="day-chip">Noche en Yogyakarta</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">5:00, opcional</span><p class="slot-text">Amanecer en la colina de Setumbu, a 10 minutos del hotel, si el cuerpo acompaña y está despejado. Si no, a dormir: queda el amanecer del Bromo.</p></div><div class="day-slot-box"><span class="slot-time">8:30</span><p class="slot-text">Subida a Borobudur, el templo budista más grande del mundo, en el primer turno: menos calor y menos gente. Vuelta al hotel a recoger la maleta y comer.</p></div><div class="day-slot-box"><span class="slot-time">15:00</span><p class="slot-text">Prambanan, el gran conjunto hinduista del siglo IX, con la luz de la tarde. Salid del hotel antes de las 13:30: la última entrada es hacia las 16:00 y cierra hacia las 17:00.</p></div><div class="day-slot-box"><span class="slot-time">Noche</span><p class="slot-text">Llegada al hotel de Yogyakarta y ballet Ramayana en el teatro Purawisata, a 10 minutos en coche.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>The Phoenix Hotel Yogyakarta, 2 noches. A cinco minutos en coche de la estación del tren.</span></div><div class="info-item"><strong>Entradas:</strong><span>La subida a Borobudur va por turnos y con cupo: comprad la de las 8:30 con antelación.</span></div><div class="info-item"><strong>Ramayana:</strong><span>Unas webs ponen la función a las 19:30 y otras a las 20:00: mirad la hora de vuestra entrada.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-4" data-dia="4" data-title="Merapi y Yogyakarta">
            <div class="day-photo-wrap"><img src="{get_img("merapi")}" alt="Merapi y Yogyakarta" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("yogya_kraton")}" alt="Pabellón ceremonial del Kraton de Yogyakarta" loading="lazy"><figcaption>Pabellón ceremonial del Kraton de Yogyakarta</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("yogya_tamansari")}" alt="Taman Sari, el antiguo castillo de agua del sultán" loading="lazy"><figcaption>Taman Sari, el antiguo castillo de agua del sultán</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("gudeg")}" alt="Gudeg, el plato tradicional de Yogyakarta" loading="lazy"><figcaption>Gudeg, el plato tradicional de Yogyakarta</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 4 · Jueves 29 de abril</span></div>
              <h3 class="day-headline">Jeep en el volcán Merapi y Yogyakarta real</h3>
              <div class="day-chip-row"><span class="day-chip">Jeep en el Merapi</span><span class="day-chip">Kraton</span><span class="day-chip">Taman Sari</span><span class="day-chip">Malioboro</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:30</span><p class="slot-text">Coche de 45 minutos y ruta de unas 2 horas en todoterreno por las coladas de lava del Merapi, el volcán más activo de Java. A primera hora el cono suele estar despejado.</p></div><div class="day-slot-box"><span class="slot-time">11:00</span><p class="slot-text">Palacio del sultán (Kraton), que cierra hacia las 14:00, y el antiguo palacio de agua de Taman Sari, abierto hasta las 15:00.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Piscina y descanso. Al caer el sol, la calle Malioboro y cena de gudeg.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>The Phoenix Hotel Yogyakarta, segunda noche.</span></div><div class="info-item"><strong>Volcán:</strong><span>Está en nivel 3 de 4 y suelta lava por la ladera casi a diario. Los todoterrenos van por la zona baja permitida: confirmadlo la víspera con el operador.</span></div><div class="info-item"><strong>Mañana:</strong><span>El tren sale a las 6:35: maleta hecha y desayuno para llevar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-5" data-dia="5" data-title="Tren al Bromo">
            <div class="day-photo-wrap"><img src="{get_img("bromo_caldera")}" alt="Tren al Bromo" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_bromo_caballos")}" alt="Caballos cruzando el mar de arena hacia el Batok" loading="lazy"><figcaption>Caballos cruzando el mar de arena hacia el Batok</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_poten")}" alt="Templo Pura Luhur Poten en el mar de arena" loading="lazy"><figcaption>Templo Pura Luhur Poten en el mar de arena</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 5 · Viernes 30 de abril</span></div>
              <h3 class="day-headline">Tren por Java oriental hasta el Bromo</h3>
              <div class="day-chip-row"><span class="day-chip">Tren de las 6:35</span><span class="day-chip">Coche al Bromo</span><span class="day-chip">Atardecer en la caldera</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:35</span><p class="slot-text">Tren Sancaka de Yogyakarta a Surabaya Gubeng, con llegada a las 10:35. Cuatro horas entre arrozales y volcanes.</p></div><div class="day-slot-box"><span class="slot-time">11:00</span><p class="slot-text">Coche hasta la montaña del Tengger, unas 3 horas más la parada para comer.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Si está despejado, atardecer sobre la caldera desde Cemoro Lawang: es vuestro seguro por si mañana amanece con nubes. Cena pronto y a dormir.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Jiwa Jawa Resort Bromo, 1 noche. A 2.000 metros: unos 10 grados de noche.</span></div><div class="info-item"><strong>Tren:</strong><span>Es el horario en vigor desde el 1 de diciembre de 2026. Confirmadlo en la app KAI Access al comprar.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-6" data-dia="6" data-title="Amanecer en el Bromo">
            <div class="day-photo-wrap"><img src="{get_img("bromo_amanecer")}" alt="Amanecer en el Bromo" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_penanjakan")}" alt="El Bromo desde el mirador de Penanjakan" loading="lazy"><figcaption>El Bromo desde el mirador de Penanjakan</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_penanjakan_gente")}" alt="El mirador de Penanjakan lleno al amanecer" loading="lazy"><figcaption>El mirador de Penanjakan lleno al amanecer</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_bromo_crater")}" alt="Fumarola del cráter del Bromo, con el borde hoy cerrado" loading="lazy"><figcaption>Fumarola del cráter del Bromo, con el borde hoy cerrado</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 6 · Sábado 1 de mayo</span></div>
              <h3 class="day-headline">Amanecer sobre el Bromo y bajada hacia el Ijen</h3>
              <div class="day-chip-row"><span class="day-chip">Mirador de Penanjakan</span><span class="day-chip">Mar de arena</span><span class="day-chip">Traslado al Ijen</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">3:30</span><p class="slot-text">Todoterreno al mirador de Penanjakan para ver amanecer sobre el Bromo humeante, con el Semeru detrás. Después, el mar de arena.</p></div><div class="day-slot-box"><span class="slot-time">Mañana y tarde</span><p class="slot-text">Desayuno y coche hacia el Ijen, unas 5 horas. Cena pronto y a dormir: la salida es a la 1:00.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Ijen Resort and Villas, 1 noche, entre arrozales en terraza al pie del parque.</span></div><div class="info-item"><strong>El cráter:</strong><span>Desde la erupción del 5 de noviembre de 2026 no se puede pasar a menos de 1 km: no contéis con subir al borde. El mirador sigue abierto. Comprobadlo una semana antes.</span></div><div class="info-item"><strong>Entradas:</strong><span>Solo online y con cupo diario. El 1 de mayo es festivo y se llena: que las compre el operador con tiempo.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-7" data-dia="7" data-title="Ijen y ferry a Bali">
            <div class="day-photo-wrap"><img src="{get_img("ijen_lago")}" alt="Ijen y ferry a Bali" loading="lazy"><span class="day-place-tag pl-java"><span class="place-dot"></span>Java</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_fuego_azul")}" alt="Fuego azul del Ijen: azufre ardiendo de noche" loading="lazy"><figcaption>Fuego azul del Ijen: azufre ardiendo de noche</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_ijen_minero")}" alt="Minero del Ijen cargando bloques de azufre" loading="lazy"><figcaption>Minero del Ijen cargando bloques de azufre</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_ijen_borde")}" alt="Sendero por el borde del cráter del Ijen" loading="lazy"><figcaption>Sendero por el borde del cráter del Ijen</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 7 · Domingo 2 de mayo</span></div>
              <h3 class="day-headline">Cráter del Ijen de madrugada y ferry a Bali</h3>
              <div class="day-chip-row"><span class="day-chip">Cráter del Ijen</span><span class="day-chip">Ferry a Gilimanuk</span><span class="day-chip">Pemuteran</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">1:00</span><p class="slot-text">Subida de unas 2 horas al borde del cráter: lago turquesa ácido y mineros de azufre. El fuego azul solo se ve de noche. En noviembre de 2026 se desaconsejaba bajar al fondo: contad con verlo, si acaso, de lejos.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Ferry de 45 minutos de Ketapang a Gilimanuk (Bali), donde se adelanta el reloj una hora, y 45 minutos hasta Pemuteran. Siesta y playa.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Taman Sari Bali Resort, en primera línea de playa en Pemuteran, 2 noches.</span></div><div class="info-item"><strong>Entradas:</strong><span>Se compran online antes de ir y piden un certificado médico de los 3 días previos: lo gestiona el operador, igual que la máscara de gas.</span></div><div class="info-item"><strong>Cierre:</strong><span>El parque cierra un viernes al mes (el domingo 2 no coincide) y puede cerrar por gases o incendios: el operador lo confirma la víspera.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-8" data-dia="8" data-title="Snorkel en Menjangan">
            <div class="day-photo-wrap"><img src="{get_img("menjangan_reef")}" alt="Snorkel en Menjangan" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_pemuteran_pez")}" alt="Pez mariposa en el arrecife de Pemuteran" loading="lazy"><figcaption>Pez mariposa en el arrecife de Pemuteran</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 8 · Lunes 3 de mayo</span></div>
              <h3 class="day-headline">Snorkel en las paredes de coral de Menjangan</h3>
              <div class="day-chip-row"><span class="day-chip">Isla de Menjangan</span><span class="day-chip">Paredes de coral</span><span class="day-chip">Biorock</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">Barca de 30 minutos a Menjangan, en el Parque Nacional de Bali Occidental: paredes de coral que caen en vertical a pocos metros de la orilla.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Snorkel frente al hotel sobre el arrecife artificial de Biorock y descanso, después de tres madrugones seguidos.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Excursión:</strong><span>El hotel organiza la barca a Menjangan.</span></div><div class="info-item"><strong>Ritmo:</strong><span>Hoy, sin despertador.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-9" data-dia="9" data-title="Munduk y Banyumala">
            <div class="day-photo-wrap"><img src="{get_img("banyumala")}" alt="Munduk y Banyumala" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("munduk")}" alt="El pueblo de montaña de Munduk entre colinas verdes" loading="lazy"><figcaption>El pueblo de montaña de Munduk entre colinas verdes</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("tamblingan")}" alt="Lago Tamblingan en canoa tradicional" loading="lazy"><figcaption>Lago Tamblingan en canoa tradicional</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 9 · Martes 4 de mayo</span></div>
              <h3 class="day-headline">Munduk, cascadas de Banyumala y lago Tamblingan</h3>
              <div class="day-chip-row"><span class="day-chip">Munduk</span><span class="day-chip">Banyumala</span><span class="day-chip">Lago Tamblingan</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">Traslado de 1 h 30 min a Munduk, entre selva, cafetales y niebla. Baño en las cascadas gemelas de Banyumala.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Canoa tradicional en el lago Tamblingan.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Munduk Moding Plantation, 1 noche.</span></div><div class="info-item"><strong>Clima:</strong><span>Fresco por la noche: llevar una capa.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-10" data-dia="10" data-title="Sekumpul y Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("tirta_empul")}" alt="Sekumpul y Sidemen" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sekumpul")}" alt="Cascadas de Sekumpul" loading="lazy"><figcaption>Cascadas de Sekumpul</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("gunung_kawi")}" alt="Santuarios excavados en la roca de Gunung Kawi" loading="lazy"><figcaption>Santuarios excavados en la roca de Gunung Kawi</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 10 · Miércoles 5 de mayo</span></div>
              <h3 class="day-headline">Sekumpul, Tirta Empul y llegada a Sidemen</h3>
              <div class="day-chip-row"><span class="day-chip">Cascadas de Sekumpul</span><span class="day-chip">Tirta Empul</span><span class="day-chip">Sidemen</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:30</span><p class="slot-text">Coche de 1 h 15 min y trek a las cascadas de Sekumpul, las más espectaculares de Bali: unas 3 horas entre bajada, baño y subida.</p></div><div class="day-slot-box"><span class="slot-time">14:30</span><p class="slot-text">Baño ritual en los manantiales de Tirta Empul, a unas 2 horas de coche. Si da tiempo, los santuarios de roca de Gunung Kawi, muy cerca.</p></div><div class="day-slot-box"><span class="slot-time">17:30</span><p class="slot-text">Llegada al valle de Sidemen, 1 hora más.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Wapa di Ume Sidemen, 2 noches.</span></div><div class="info-item"><strong>Ropa:</strong><span>Sarong en los templos: se presta en la entrada.</span></div><div class="info-item"><strong>Ritmo:</strong><span>Más de 4 horas de coche en total. Si vais tarde, saltaos Tirta Empul y no Sekumpul.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-11" data-dia="11" data-title="Pecio del Liberty y Sidemen">
            <div class="day-photo-wrap"><img src="{get_img("sidemen_rice")}" alt="Pecio del Liberty y Sidemen" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Bali</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_liberty")}" alt="El pecio del USAT Liberty bajo el agua en Tulamben" loading="lazy"><figcaption>El pecio del USAT Liberty bajo el agua en Tulamben</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_tirtagangga")}" alt="Estanques con pasaderas de Tirta Gangga" loading="lazy"><figcaption>Estanques con pasaderas de Tirta Gangga</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("agung")}" alt="El monte Agung reflejado en los arrozales" loading="lazy"><figcaption>El monte Agung reflejado en los arrozales</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 11 · Jueves 6 de mayo</span></div>
              <h3 class="day-headline">Pecio del Liberty y arrozales de Sidemen</h3>
              <div class="day-chip-row"><span class="day-chip">Pecio del Liberty</span><span class="day-chip">Tirta Gangga</span><span class="day-chip">Arrozales</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:00</span><p class="slot-text">Coche a Tulamben, 1 h 20 min, para llegar con el agua tranquila. Snorkel sobre el pecio del USAT Liberty, a pocos metros de la orilla.</p></div><div class="day-slot-box"><span class="slot-time">12:30</span><p class="slot-text">Tirta Gangga, el palacio de agua, de camino de vuelta.</p></div><div class="day-slot-box"><span class="slot-time">16:30</span><p class="slot-text">Paseo entre los arrozales de Sidemen, con el volcán Agung de fondo y la mejor luz del día.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Snorkel:</strong><span>El pecio se ve desde la superficie. Gafas y aletas se alquilan en la playa.</span></div><div class="info-item"><strong>Festivo:</strong><span>El 6 de mayo es festivo en Indonesia: habrá más gente en carretera y playas.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-12" data-dia="12" data-title="Nusa Penida">
            <div class="day-photo-wrap"><img src="{get_img("kelingking")}" alt="Nusa Penida" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Nusa Penida</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_angels")}" alt="Angel&#39;s Billabong, la poza entre rocas de Nusa Penida" loading="lazy"><figcaption>Angel&#39;s Billabong, la poza entre rocas de Nusa Penida</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 12 · Viernes 7 de mayo</span></div>
              <h3 class="day-headline">Barco a Nusa Penida y acantilado de Kelingking</h3>
              <div class="day-chip-row"><span class="day-chip">Barco desde Kusamba</span><span class="day-chip">Angel&#39;s Billabong</span><span class="day-chip">Kelingking</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">8:00</span><p class="slot-text">Coche al puerto de Kusamba, a media hora de Sidemen, y barco rápido de unos 30 minutos a Nusa Penida.</p></div><div class="day-slot-box"><span class="slot-time">10:30</span><p class="slot-text">Con conductor y las maletas en el coche: Angel&#39;s Billabong y Broken Beach, una poza natural y un arco de roca sobre el mar.</p></div><div class="day-slot-box"><span class="slot-time">16:00</span><p class="slot-text">Mirador de Kelingking a última hora, cuando ya se han ido las excursiones de un día.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Blue Harbor Beachfront Villas, en primera línea en Ped, 1 noche.</span></div><div class="info-item"><strong>Tasa:</strong><span>25.000 rupias por persona al llegar a las islas, en efectivo.</span></div><div class="info-item"><strong>Seguridad:</strong><span>En Angel&#39;s Billabong, solo mirar: las olas entran sin avisar. En Kelingking, quedaos en el mirador.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-13" data-dia="13" data-title="Mantas y última noche en Sanur">
            <div class="day-photo-wrap"><img src="{get_img("manta_ray")}" alt="Mantas y última noche en Sanur" loading="lazy"><span class="day-place-tag pl-bali"><span class="place-dot"></span>Nusa Penida</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_crystal")}" alt="Crystal Bay y el islote de Batumejinong" loading="lazy"><figcaption>Crystal Bay y el islote de Batumejinong</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sanur")}" alt="Pabellón junto al mar en el paseo de Sanur" loading="lazy"><figcaption>Pabellón junto al mar en el paseo de Sanur</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("babi_guling")}" alt="Babi guling, el cerdo asado ceremonial balinés" loading="lazy"><figcaption>Babi guling, el cerdo asado ceremonial balinés</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 13 · Sábado 8 de mayo</span></div>
              <h3 class="day-headline">Mantas por la mañana y última noche en Sanur</h3>
              <div class="day-chip-row"><span class="day-chip">Manta Bay</span><span class="day-chip">Crystal Bay</span><span class="day-chip">Barco a Sanur</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">Mañana</span><p class="slot-text">Barca a Manta Bay: las mantas se limpian cerca de la superficie y se nada junto a ellas. La misma salida suele parar en Crystal Bay para hacer snorkel.</p></div><div class="day-slot-box"><span class="slot-time">Tarde</span><p class="slot-text">Comida en Penida y barco rápido a Sanur hacia las 16:00, unos 45 minutos. Paseo por la playa y cena de despedida.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Alojamiento:</strong><span>Bebek Cottages Sanur, 1 noche. A una media hora del aeropuerto.</span></div><div class="info-item"><strong>Por qué Sanur:</strong><span>El vuelo sale a las 10:05 del día siguiente: dormir en la isla y depender del primer barco es demasiado justo.</span></div><div class="info-item"><strong>Mar:</strong><span>Corrientes fuertes: siempre con barquero y guía locales.</span></div><div class="info-item"><strong>Barco:</strong><span>El último sale a las 17:00: no lo dejéis para el final.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-14" data-dia="14" data-title="Escala en Singapur">
            <div class="day-photo-wrap"><img src="{get_img("sg_supertree")}" alt="Escala en Singapur" loading="lazy"><span class="day-place-tag pl-singapur"><span class="place-dot"></span>Singapur</span></div>
            <div class="day-gallery"><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_chinatown")}" alt="Casas de colores y farolillos en Chinatown" loading="lazy"><figcaption>Casas de colores y farolillos en Chinatown</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_maxwell")}" alt="Maxwell Food Centre: aquí se come el arroz con pollo" loading="lazy"><figcaption>Maxwell Food Centre: aquí se come el arroz con pollo</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_rice")}" alt="Arroz con pollo de Hainan, el plato nacional" loading="lazy"><figcaption>Arroz con pollo de Hainan, el plato nacional</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_buddha")}" alt="Templo de la Reliquia del Diente de Buda, en Chinatown" loading="lazy"><figcaption>Templo de la Reliquia del Diente de Buda, en Chinatown</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_marina")}" alt="Marina Bay Sands visto desde el otro lado de la bahía" loading="lazy"><figcaption>Marina Bay Sands visto desde el otro lado de la bahía</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("g_sg_cloud")}" alt="La montaña de plantas del Cloud Forest, bajo la cúpula" loading="lazy"><figcaption>La montaña de plantas del Cloud Forest, bajo la cúpula</figcaption></figure><figure class="day-gal-item" onclick="abrirFoto(this)"><img src="{get_img("changi_jewel")}" alt="La cascada interior del Jewel, en el aeropuerto de Changi" loading="lazy"><figcaption>La cascada interior del Jewel, en el aeropuerto de Changi</figcaption></figure></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 14 · Domingo 9 de mayo</span></div>
              <h3 class="day-headline">Adiós a Bali y tarde en Singapur</h3>
              <div class="day-chip-row"><span class="day-chip">Bali 10:05</span><span class="day-chip">Singapur 12:45</span><span class="day-chip">Chinatown</span><span class="day-chip">Gardens by the Bay</span><span class="day-chip">Singapur 23:35</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">7:00</span><p class="slot-text">Coche de Sanur al aeropuerto de Bali. El vuelo sale a las 10:05 y llega a Singapur a las 12:45.</p></div><div class="day-slot-box"><span class="slot-time">13:45</span><p class="slot-text">Pasar inmigración, dejar el equipaje de mano en la consigna de Changi y taxi al centro, una media hora.</p></div><div class="day-slot-box"><span class="slot-time">14:30</span><p class="slot-text">Chinatown: arroz con pollo en Maxwell Food Centre y el Templo de la Reliquia del Diente de Buda, justo al lado.</p></div><div class="day-slot-box"><span class="slot-time">16:00</span><p class="slot-text">Marina Bay: la estatua del Merlion y el paseo de la bahía frente al Marina Bay Sands.</p></div><div class="day-slot-box"><span class="slot-time">17:15</span><p class="slot-text">Gardens by the Bay: el Cloud Forest, una montaña de plantas con cascada bajo una cúpula. Cena en Satay by the Bay.</p></div><div class="day-slot-box"><span class="slot-time">19:45</span><p class="slot-text">Garden Rhapsody: los superárboles se encienden con música. Es gratis y dura unos 15 minutos.</p></div><div class="day-slot-box"><span class="slot-time">21:00</span><p class="slot-text">De vuelta en Changi: la cascada interior del Jewel, recoger el equipaje y control. El vuelo a Barcelona sale a las 23:35.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Papeles:</strong><span>Para salir del aeropuerto hace falta la SG Arrival Card, la tarjeta de entrada a Singapur: gratis y online, desde el 7 de mayo.</span></div><div class="info-item"><strong>Hora límite:</strong><span>Estad en Changi a las 21:30 como muy tarde.</span></div><div class="info-item"><strong>Maletas:</strong><span>En Bali, pedid que las facturen hasta Barcelona y llevad en la mochila ropa limpia y lo del día.</span></div><div class="info-item"><strong>Si llueve o hay cansancio:</strong><span>El Cloud Forest es cubierto, y el Jewel está en el propio aeropuerto.</span></div></div></div>
          </article>
          <article class="day-card-single" id="dia-c-15" data-dia="15" data-title="Llegada a Zaragoza">
            <div class="day-photo-wrap"><img src="{get_img("zaragoza_delicias")}" alt="Llegada a Zaragoza" loading="lazy"><span class="day-place-tag pl-espana"><span class="place-dot"></span>España</span></div>
            <div class="day-content-wrap"><div>
              <div class="day-meta-top"><span class="day-date-title">Día 15 · Lunes 10 de mayo</span></div>
              <h3 class="day-headline">Barcelona y tren a Zaragoza</h3>
              <div class="day-chip-row"><span class="day-chip">Barcelona 6:55</span><span class="day-chip">Tren a Zaragoza</span></div>
              <div class="day-slots-list"><div class="day-slot-box"><span class="slot-time">6:55</span><p class="slot-text">Aterrizaje en Barcelona después de 13 h 20 min de vuelo nocturno. Maletas y taxi a Sants.</p></div><div class="day-slot-box"><span class="slot-time">Media mañana</span><p class="slot-text">Tren directo a Zaragoza Delicias, alrededor de 1 h 40 min. En casa hacia el mediodía.</p></div></div>
            </div>
            <div class="day-info-grid"><div class="info-item"><strong>Tren:</strong><span>Reservad uno a partir de las 9:30, por si el vuelo se retrasa.</span></div><div class="info-item"><strong>Balance:</strong><span>Java de oeste a este, Bali de norte a sur, mantas en Nusa Penida y una tarde en Singapur.</span></div></div></div>
          </article>
        </div>

      </div>

      <!-- COLUMNA 2: MAPA INTERACTIVO STICKY (EN ESCRITORIO SE QUEDA FIJO Y SE MUEVE AL HACER SCROLL) -->
      <div class="route-map-col">
        <div class="map-interactive-box" id="mapStickyContainer">
          <!-- Control bar del mapa -->
          <div class="map-control-bar">
            <div class="map-active-status">
              <span class="map-status-pill" id="mapStatusPill">Día 01</span>
              <span class="map-status-text" id="mapStatusText">Tren a Barcelona y vuelo a Singapur</span>
            </div>

            <!-- Barra de progreso -->
            <div class="map-progress-bar-wrap">
              <div class="map-progress-fill" id="mapProgressFill"></div>
            </div>

            <!-- Scrubber de dias -->
            <div class="map-day-scrubber" id="dayScrubber"></div>
          </div>

          <!-- SVG -->
          <div class="svg-map-wrapper">
            <svg id="mapSvg" viewBox="0 20 800 400" xmlns="http://www.w3.org/2000/svg">
              <text x="470" y="150" class="map-watermark">MAR DE JAVA</text>
              
              <text x="480" y="405" class="map-watermark">OCÉANO ÍNDICO</text>
              
              <!-- Tierras de Java, Bali, Lombok, Sumbawa y Flores -->
              <path class="map-land" d="{svg_land_path}" />

              <!-- Recuadro origen España / Zaragoza -->
              <g transform="translate(15, 24)">
                <rect width="150" height="48" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
                <text x="32" y="22" font-family="'Plus Jakarta Sans',sans-serif" font-size="10" font-weight="800" fill="var(--c-teal)">ORIGEN / DESTINO</text>
                <text x="32" y="38" font-family="'Plus Jakarta Sans',sans-serif" font-size="11" font-weight="700" fill="var(--text-title)">Zaragoza y Barcelona</text>
              </g>
              <!-- Recuadro de la escala en Singapur (queda fuera del encuadre del mapa) -->
              <g transform="translate(222, 24)">
                <rect width="118" height="48" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5" />
                <text x="32" y="22" font-family="'Plus Jakarta Sans',sans-serif" font-size="10" font-weight="800" fill="var(--c-teal)">ESCALA</text>
                <text x="32" y="38" font-family="'Plus Jakarta Sans',sans-serif" font-size="11" font-weight="700" fill="var(--text-title)">Singapur</text>
              </g>

              <!-- Tramos de la ruta (inyectados dinámicamente) -->
              <g id="mapLegsGroup"></g>

              <!-- Beacon animado que marca la posición actual -->
              <circle id="mapBeaconPulse" class="beacon-pulse" cx="-50" cy="-50" r="10" />

              <!-- Nodos de ciudades / paradas -->
              <g id="mapNodesGroup"></g>
            </svg>
          </div>

          <!-- Leyenda inferior -->
          <div class="map-footer-legend">
            <span class="legend-item"><span class="legend-line av"></span> Vuelo</span>
            <span class="legend-item"><span class="legend-line ba"></span> Barco</span>
            <span class="legend-item"><span class="legend-line ti"></span> Tierra</span>
            <span style="margin-left:auto; font-size:0.75rem; color:var(--text-muted);">Sincronizado con lectura</span>
          </div>
        </div>
      </div>

    </div>
  </div>

  <!-- =======================================================
       PANTALLA 2: VISTA DEDICADA DEL MAPA EN MOVIL
       (En escritorio se oculta porque el mapa ya esta en el grid sticky)
       ======================================================= -->
  <div class="app-screen-view" id="app-view-mapa" style="display:none;">
    <div class="section-head">
      <span class="section-tag">Cartografía interactiva</span>
      <h2>Mapa de la expedición</h2>
      <p>Pulsa en cualquier día o ciudad para iluminar el trazado exacto y ver los detalles del trayecto.</p>
    </div>
    <!-- Contenedor clonado para móvil -->
    <div id="mobileMapContainerSlot"></div>
  </div>

  <!-- =======================================================
       PANTALLA 3: COLECCION DE 12 ALOJAMIENTOS ESPECIALES
       ======================================================= -->
  <div class="app-screen-view" id="app-view-hoteles">
    <section class="section" id="seccion-hoteles">
      <div class="section-head">
        <span class="section-tag">Dónde dormir</span>
        <h2>Dónde dormimos</h2>
        <p>Uno por etapa, en el orden del recorrido: 12 noches en total. Las dos opciones comparten siete hoteles, incluido el de Sanur para la última noche; la opción 1 añade el Hai Tide en la playa de Lembongan y la opción 2, el Ijen Resort. Fotos reales de cada hotel, tomadas de su ficha en Booking, y notas consultadas en diciembre de 2026. Precios y disponibilidad, a confirmar al reservar. Debajo, <a href="#alternativas">alternativas bonitas y más baratas</a> para cada parada.</p>
      </div>

      <!-- Barra de filtros -->
      <div class="filter-button-bar">
        <button class="chip-btn active" onclick="filterHotels('all')">Todos los hoteles (10)</button>
        <button class="chip-btn" onclick="filterHotels('espigon')">Con espigón sobre el mar</button>
        <button class="chip-btn" onclick="filterHotels('playa')">Playa privada / Isla virgen</button>
        <button class="chip-btn" onclick="filterHotels('bambu')">Arquitectura de bambú y selva</button>
      </div>

      <div class="hotel-grid-cards">
        <div class="hotel-card-item" style="order:1">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_plataran_borobudur")}" alt="Piscina del Plataran Heritage Borobudur" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Junto a Borobudur</span><span class="tag-label">9,1 en Booking</span></div>
            <h3 class="hotel-name-title">Plataran Heritage Borobudur</h3>
            <div class="hotel-place">Kretek · Magelang, a los pies de Borobudur</div>
            <p class="hotel-short-desc">Hotel de estilo colonial con piscina, spa y bicicletas, con el templo a la puerta y las colinas de Menoreh detrás. Ideal para el amanecer en Setumbu sin carretera.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche (27 de abril), en las dos opciones.</p></div>
            <div class="hotel-action-links"><a href="https://www.plataran.com/hotels-resorts/heritage-borobudur" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a><a href="https://www.booking.com/hotel/id/plataran-heritage-borobudur.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:2">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_phoenix")}" alt="Piscina de The Phoenix Hotel Yogyakarta" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Colonial de 1918</span><span class="tag-label">8,8 en Booking</span></div>
            <h3 class="hotel-name-title">The Phoenix Hotel Yogyakarta</h3>
            <div class="hotel-place">Jetis · Centro de Yogyakarta</div>
            <p class="hotel-short-desc">Mansión colonial de 1918 con piscina entre balcones, a cinco minutos en coche de la estación. 1.302 comentarios en Booking, que mostraba 77 € por las dos noches para los dos el 25 de diciembre de 2026.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>2 noches (28 y 29 de abril), en las dos opciones. El tren sale a las 6:35 del día 30.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/the-phoenix-yogyakarta-a-member-of-the-mgallery-collection.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:3">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_jiwa_jawa")}" alt="Jardines del Jiwa Jawa Resort Bromo" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">A 2.000 metros</span><span class="tag-label">9,5 en Booking</span></div>
            <h3 class="hotel-name-title">Jiwa Jawa Resort Bromo</h3>
            <div class="hotel-place">Wonotoro · Montañas del Tengger</div>
            <p class="hotel-short-desc">Lodge de 30 habitaciones al este del Bromo, con habitaciones con vistas a la montaña y restaurante. La opción cómoda frente a los alojamientos básicos de Cemoro Lawang.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche (30 de abril), en las dos opciones. Salida al mirador hacia las 3:30.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/jiwa-jawa-resort-bromo.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:4">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_ijen_resort")}" alt="Piscina del Ijen Resort entre arrozales y volcanes" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Solo opción 2</span><span class="tag-label">8,7 en Booking</span></div>
            <h3 class="hotel-name-title">Ijen Resort and Villas</h3>
            <div class="hotel-place">Banyuwangi · Borde del parque del Ijen</div>
            <p class="hotel-short-desc">Hotel de 45 habitaciones a unos 600 metros de altitud, sobre arrozales en terraza y volcanes, con piscina y spa. Organiza la subida al cráter.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche (1 de mayo), solo en la opción 2. Salida al cráter hacia la 1:00.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/ijen-resort-and-villas.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:5">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_taman_sari")}" alt="Taman Sari Bali Resort sobre la bahía de Pemuteran" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Primera línea de playa</span><span class="tag-label">9,2 en Booking</span></div>
            <h3 class="hotel-name-title">Taman Sari Bali Resort</h3>
            <div class="hotel-place">Pemuteran · Noroeste de Bali</div>
            <p class="hotel-short-desc">Resort en la playa de Pemuteran, junto al arrecife artificial de Biorock, con snorkel desde la orilla. Organiza la barca a la isla de Menjangan.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>2 noches. Opción 1: 1 y 2 de mayo. Opción 2: 2 y 3 de mayo.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/taman-sari-bali-resort-and-spa.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:8">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_blue_harbor")}" alt="Villa del Blue Harbor abierta al mar" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Solo opción 2</span><span class="tag-label">9,0 en Booking</span></div>
            <h3 class="hotel-name-title">Blue Harbor Beachfront Villas</h3>
            <div class="hotel-place">Ped · Nusa Penida</div>
            <p class="hotel-short-desc">Villas de pocas habitaciones en primera línea, con dos piscinas y restaurante, y nota de 9 sobre 10 en más de 1.300 opiniones. Cerca del puerto donde llegan los barcos de Sanur.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche (7 de mayo), solo en la opción 2.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/blueharbor-beachfront-villas-amp-resto.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>

        <!-- 1. TA'AKTANA -->
        <div class="hotel-card-item" style="order:9">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_hai_tide")}" alt="Hai Tide Beach Resort sobre la arena de Mushroom Bay" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Solo opción 1</span><span class="tag-label">9,0 en Booking</span></div>
            <h3 class="hotel-name-title">Hai Tide Beach Resort</h3>
            <div class="hotel-place">Mushroom Bay · Nusa Lembongan</div>
            <p class="hotel-short-desc">Cabañas de techo de paja en primera línea de Mushroom Bay, con piscina con bar, restaurante y canoas. Su ubicación tiene un 9,6 en Booking: se baja de la habitación directamente a la arena y al agua turquesa.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>2 noches (6 y 7 de mayo), solo en la opción 1.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/hai-tide-beach-resort.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item" style="order:10">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_bebek")}" alt="Piscina y cabañas del Bebek Cottages Sanur" loading="lazy"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Cerca del aeropuerto</span><span class="tag-label">9,1 en Booking</span></div>
            <h3 class="hotel-name-title">Bebek Cottages Sanur</h3>
            <div class="hotel-place">Sanur · Bali</div>
            <p class="hotel-short-desc">Cabañas balinesas de madera y techo de paja alrededor de una piscina con esculturas, entre mucha vegetación. 911 comentarios en Booking, que mostraba 65 € por la noche para los dos el 25 de diciembre de 2026.</p>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche (8 de mayo), en las dos opciones. Salida al aeropuerto a las 7:00.</p></div>
            <div class="hotel-action-links"><a href="https://www.booking.com/hotel/id/bebek-cottages-sanur.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a></div>
          </div>
        </div>
        <div class="hotel-card-item hotel-oculto" id="hotel-taaktana" data-category="espigon">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_taaktana")}" alt="TA'AKTANA Luxury Collection"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label espigon">Espigón curvado</span><span class="tag-label">Villas sobre el mar</span></div>
            <h3 class="hotel-name-title">TA'AKTANA, Luxury Collection</h3>
            <div class="hotel-place">Labuan Bajo · Mar de Flores</div>
            <p class="hotel-short-desc">Inaugurado en 2024. Cuenta con las únicas villas construidas sobre pilotes de madera suspendidas directamente sobre el agua marina en Flores, conectadas por un gran espigón con acceso privado al mar.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Colchones exclusivos The Luxury Collection Pillow-Top, sábanas de 400 hilos, carta de almohadas y climatización ultrasilenciosa.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://www.marriott.com/en-us/hotels/lbjlc-taaktana-a-luxury-collection-resort-and-spa-labuan-bajo/overview/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/ta-39-aktana-a-luxury-collection-resort-amp-spa-labuan-bajo.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 2. AYANA Komodo -->
        <div class="hotel-card-item hotel-oculto" id="hotel-ayana" data-category="espigon playa">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_ayana")}" alt="AYANA Komodo Waecicu Beach"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label espigon">Espigón de 250 m</span><span class="tag-label playa">Playa dorada</span></div>
            <h3 class="hotel-name-title">AYANA Komodo Waecicu Beach</h3>
            <div class="hotel-place">Bahía de Waecicu · Labuan Bajo</div>
            <p class="hotel-short-desc">Famoso por su icónico espigón de madera de 250 metros que se adentra mar adentro, culminando en el Kisik Bar donde cenar pescado fresco a la brasa rodeado por las olas. Playa privada y kayaks de cristal.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Camas Sealy Posturepedic Custom de gran firmeza, cortinas 100% blackout que bloquean toda la luz y baño con bañera panorámica al mar.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://www.ayana.com/labuan-bajo/ayana-komodo/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/ayana-komodo-resort-waecicu-beach.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 3. Sudamala Resort Seraya -->
        <div class="hotel-card-item hotel-oculto" id="hotel-sudamala" data-category="espigon playa">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_sudamala")}" alt="Sudamala Resort Seraya"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label playa">Isla privada</span><span class="tag-label espigon">Espigón sobre arrecife</span></div>
            <h3 class="hotel-name-title">Sudamala Resort, Seraya</h3>
            <div class="hotel-place">Isla Seraya Kecil · Komodo</div>
            <p class="hotel-short-desc">Pequeña isla privada a 45 minutos en lancha. Sus bungalows de madera están plantados en la misma arena blanca. Su largo espigón de madera cruza la barrera de coral para descender directamente a hacer snorkel.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Camas king con dosel de teca balinesa, colchón ortopédico de alta densidad, mosquitera integral elegante y suave murmullo de olas.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://www.sudamalaresorts.com/seraya/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/sudamala-resort-seraya.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 4. Komodo Resort Sebayur -->
        <div class="hotel-card-item hotel-oculto" id="hotel-komodo-resort" data-category="espigon playa">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_komodo_resort")}" alt="Komodo Resort Sebayur"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label playa">Isla Sebayur</span><span class="tag-label espigon">Muelle privado</span></div>
            <h3 class="hotel-name-title">Komodo Resort & Diving Club</h3>
            <div class="hotel-place">Isla Sebayur Besar · Límite del Parque Nacional</div>
            <p class="hotel-short-desc">El sustituto de alta gama para Le Pirate: bungalows de teca a pie de playa virgen en una isla privada, muelle propio con acceso inmediato a un arrecife que se extiende cerca de 1 km frente al resort y confort hotelero contrastado.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Aire acondicionado individual silencioso, sábanas de algodón egipcio y baño con jardín exterior. Reseñas independientes puntúan la calidad del sueño en 4,8/5 sobre más de 700 opiniones, aunque no hay marca de colchón verificable.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://www.komodoresort.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/komodo-resort-diving-club.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 5. Plataran Komodo -->
        <div class="hotel-card-item hotel-oculto" id="hotel-plataran" data-category="playa">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_plataran")}" alt="Plataran Komodo Resort"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label playa">Cala privada</span><span class="tag-label">Villas Joglo</span></div>
            <h3 class="hotel-name-title">Plataran Komodo Resort & Spa</h3>
            <div class="hotel-place">Playa Waecicu · Labuan Bajo</div>
            <p class="hotel-short-desc">Villas privadas de madera noble javanesa repartidas a lo largo de una cala privada de más de 300 metros, rodeadas de manglares y mar cristalino sin visitantes externos.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Colchones de alta gama con sobrecolchón de pluma hipoalergénica, ambientación de aromaterapia y ausencia total de ruidos urbanos.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://www.plataran.com/plataran-komodo/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/plataran-komodo-beach-resort.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 6. Wapa di Ume Sidemen -->
        <div class="hotel-card-item" style="order:7" id="hotel-wapa-diume" data-category="bambu">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_wapa_diume")}" alt="Wapa di Ume Sidemen"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Vistas al Agung</span><span class="tag-label">Piscina privada</span></div>
            <h3 class="hotel-name-title">Wapa di Ume Sidemen</h3>
            <div class="hotel-place">Valle de Sidemen · Karangasem</div>
            <p class="hotel-short-desc">Villa diseñada por el arquitecto balinés I Ketut Siadana, con techos de paja, pasarelas elevadas sobre el valle del río Telaga Waja y vistas de 360 grados al monte Agung. Las tiendas de piscina de lujo tienen paredes retráctiles que se abren por completo al arrozal.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Cama king de gran tamaño, mosquitera integral, suelos de madera noble y aire acondicionado (no se ha podido confirmar la marca del colchón en ninguna fuente oficial ni independiente).</p>
            </div>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>2 noches. Opción 1: 4 y 5 de mayo. Opción 2: 5 y 6 de mayo.</p></div>
            <div class="hotel-action-links">
              <a href="https://wapadiumesidemen.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/wapa-di-ume-sidemen.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 7. Samanvaya Resort -->
        <div class="hotel-card-item hotel-oculto" id="hotel-samanvaya" data-category="bambu">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_samanvaya")}" alt="Samanvaya Resort Sidemen"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Solo adultos</span><span class="tag-label">Arrozales en terraza</span></div>
            <h3 class="hotel-name-title">Samanvaya Luxury Resort &amp; Spa</h3>
            <div class="hotel-place">Valle de Sidemen · Karangasem</div>
            <p class="hotel-short-desc">Resort solo para adultos, con villas que combinan arquitectura balinesa tradicional y cúpulas abiertas de bambú, tres piscinas infinity sobre los arrozales y el río, y el restaurante Sahaja alojado en un joglo con vistas al valle.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Habitaciones con aire acondicionado y bañeras de piedra o cobre según la villa; varias agencias de reserva citan paredes insonorizadas en algunas categorías, aunque el hotel no lo confirma de forma directa, y no se ha podido verificar la marca del colchón.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://samanvaya-bali.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/samanvaya.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 8. Hideout / Camaya Bali -->
        <div class="hotel-card-item hotel-oculto" id="hotel-camaya" data-category="bambu">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_camaya_hideout")}" alt="Hideout Bali"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Bambú en arrozales</span><span class="tag-label">Volcán Agung</span></div>
            <h3 class="hotel-name-title">Hideout Bali / Camaya Bali</h3>
            <div class="hotel-place">Karangasem · Faldas del volcán Agung</div>
            <p class="hotel-short-desc">Cabañas artesanales de bambú abiertas a la brisa entre arrozales y ríos cristalinos. Camas suspendidas bajo cúpulas de bambú, redes colgantes sobre la selva y bañeras de piedra al aire libre.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Colchones de muelles ensacados con topper mullido, ropa de cama de lino transpirable y arrullo constante del río.</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://hideoutbali.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/hideout-bali.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 9. Munduk Moding Plantation -->
        <div class="hotel-card-item" style="order:6" id="hotel-munduk-moding" data-category="bambu">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_munduk_moding")}" alt="Munduk Moding Plantation"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Piscina en las nubes</span><span class="tag-label">Finca de café</span></div>
            <h3 class="hotel-name-title">Munduk Moding Plantation</h3>
            <div class="hotel-place">Munduk · Montañas del norte de Bali</div>
            <p class="hotel-short-desc">Hotel boutique y plantación de café orgánico a 1.000 metros de altitud. Célebre por su piscina infinita de 18 metros que parece desbordarse directamente sobre el mar de Java y las nubes de la cordillera.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Colchones extra gruesos de gama superior con edredones nórdicos de pluma (para las noches frescas de montaña) y chimenea en la suite.</p>
            </div>
            <div class="sleep-comfort-box"><strong>En el viaje:</strong><p>1 noche. Opción 1: 3 de mayo. Opción 2: 4 de mayo.</p></div>
            <div class="hotel-action-links">
              <a href="https://www.mundukmodingplantation.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.booking.com/hotel/id/munduk-moding-plantation-nature-resort-spa.es.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Booking.com</a>
            </div>
          </div>
        </div>

        <!-- 10. Sanak Retreat Bali -->
        <div class="hotel-card-item hotel-oculto" id="hotel-sanak" data-category="bambu">
          <div class="hotel-photo-holder"><img src="{get_img("hotel_sanak_retreat")}" alt="Sanak Retreat Bali"></div>
          <div class="hotel-card-body">
            <div class="hotel-tags-line"><span class="tag-label">Desconexión digital</span><span class="tag-label">A 5 min de Munduk</span></div>
            <h3 class="hotel-name-title">Sanak Retreat Bali</h3>
            <div class="hotel-place">Kayu Putih · Montañas del norte de Bali</div>
            <p class="hotel-short-desc">Once bungalows de madera con terraza privada, filosofía de desconexión sin pantallas y ambiente hogareño entre arrozales, cafetales de clavo y selva a los pies de las montañas de Munduk.</p>
            <div class="sleep-comfort-box">
              <strong>Confort de sueño comprobado:</strong>
              <p>Cama king o dos camas individuales según el bungalow, ventilador de techo, aire acondicionado y mosquitera bajo petición (no se ha podido verificar la marca del colchón ni datos de insonorización).</p>
            </div>
            <div class="hotel-action-links">
              <a href="https://sanakbali.com/" target="_blank" rel="noopener" class="action-btn btn-official-web">Web oficial</a>
              <a href="https://www.tripadvisor.com/Hotel_Review-g11435643-d6164357-Reviews-Sanak_Retreat_Bali-Kayuputih_Sukasada_Buleleng_Regency_Bali.html" target="_blank" rel="noopener" class="action-btn btn-booking-com">Tripadvisor</a>
            </div>
          </div>
        </div>
      </div>

      <div class="alt-wrap" id="alternativas">
        <div class="alt-head">
          <span class="section-tag">Plan B para ahorrar</span>
          <h3>Alternativas bonitas y más baratas</h3>
          <p>Dos o tres por parada, todas con nota alta en Booking y muchos comentarios. El precio es el total para los dos que mostraba Booking para vuestras fechas el 14 de diciembre de 2026 (el 25 en Borobudur, Yogyakarta, Penida, Lembongan y Sanur), y la cifra por noche sale de dividirlo. Puede no incluir impuestos y cambiará: confirmadlo al reservar. Fotos reales de su ficha en Booking. En Lembongan ninguna está en Mushroom Bay, a unos 10 minutos en moto.</p>
        </div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Borobudur</strong><span>27 de abril · 1 noche · las dos opciones</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/bhumi-kasuryan.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_bhumi")}" alt="Bhumi Kasuryan Borobudur" loading="lazy"><span class="alt-score">9,3</span></div>
            <div class="alt-body"><h4>Bhumi Kasuryan Borobudur</h4><p class="alt-place">Wanurejo · a menos de 1 km del templo</p><p class="alt-price">34 € la noche</p><p class="alt-why">Casas javanesas de madera entre arrozales, con jardín y restaurante. Su ubicación tiene un 9,7: al templo se va andando.</p><span class="alt-meta">294 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/janur-bungalow.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_janur")}" alt="Janur Bungalow" loading="lazy"><span class="alt-score">9,4</span></div>
            <div class="alt-body"><h4>Janur Bungalow</h4><p class="alt-place">Karanganyar · a 5 minutos en coche del templo</p><p class="alt-price">36 € la noche</p><p class="alt-why">Bungalows con camas con dosel y una piscina rodeada de cenadores de tela, en un pueblo entre arrozales.</p><span class="alt-meta">188 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/amata-borobudur-resort.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_amata")}" alt="Amata Borobudur Resort" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Amata Borobudur Resort</h4><p class="alt-place">Mendut · a 2,5 km del templo</p><p class="alt-price">50 € la noche</p><p class="alt-why">Casas de madera de estilo javanés con estanque de lotos y restaurante indonesio. La más cara de las tres, con aire de pequeño resort.</p><span class="alt-meta">115 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Yogyakarta</strong><span>28 y 29 de abril · 2 noches · las dos opciones</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/yats-colony.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_yats")}" alt="YATS Colony" loading="lazy"><span class="alt-score">8,7</span></div>
            <div class="alt-body"><h4>YATS Colony</h4><p class="alt-place">Patangpuluhan · al oeste del centro</p><p class="alt-price">71 € en total · unos 36 € la noche</p><p class="alt-why">Hotel de diseño con una piscina de roca rodeada de jardín tropical y cafetería propia.</p><span class="alt-meta">175 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/sastro-place.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_sastro")}" alt="Sastro Place" loading="lazy"><span class="alt-score">9,3</span></div>
            <div class="alt-body"><h4>Sastro Place</h4><p class="alt-place">Ngampilan · a 1,1 km del centro</p><p class="alt-price">53 € en total · unos 27 € la noche</p><p class="alt-why">Solo adultos: pocas habitaciones en torno a un patio con piscina pequeña. Está en un callejón, a 2 minutos a pie de donde para el coche.</p><span class="alt-meta">371 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Bromo</strong><span>30 de abril · 1 noche · las dos opciones</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/gubuk-ndeso-homestay-probolinggo.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_gubuk")}" alt="Gubuk Ndeso Bromo" loading="lazy"><span class="alt-score">8,3</span></div>
            <div class="alt-body"><h4>Gubuk Ndeso Bromo</h4><p class="alt-place">Sapikerep, Sukapura · la misma subida que el Jiwa Jawa</p><p class="alt-price">28 € la noche</p><p class="alt-why">Bungalows de madera en ladera con vistas a la montaña. Nota algo más baja, pero en la misma carretera que el hotel principal.</p><span class="alt-meta">536 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/maison-manendra.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_manendra")}" alt="Maison Manendra" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Maison Manendra</h4><p class="alt-place">Gubugklakah · cara oeste del Bromo</p><p class="alt-price">34 € la noche</p><p class="alt-why">Pensión con un comedor de madera abierto sobre el valle y balcones con vistas a la montaña.</p><p class="alt-aviso">Está en la cara de Malang: el jeep al mirador funciona igual, pero al día siguiente suma unas 2 horas de coche hacia el este.</p><span class="alt-meta">403 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Ijen</strong><span>1 de mayo · 1 noche · solo opción 2</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/kunang-kunang-tent-resort.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_lintang")}" alt="Lintang Luku Tent Resort" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Lintang Luku Tent Resort</h4><p class="alt-place">Licin · junto a un río</p><p class="alt-price">72 € la noche</p><p class="alt-why">Cúpulas de lona con la pared transparente en mitad de la selva, con piscina y bar. La más especial de toda la lista.</p><span class="alt-meta">249 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/mi-casa-guest-house.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_micasa")}" alt="Mi Casa, the gem of Ijen" loading="lazy"><span class="alt-score">9,4</span></div>
            <div class="alt-body"><h4>Mi Casa, the gem of Ijen</h4><p class="alt-place">Banjar, Licin</p><p class="alt-price">34 € la noche</p><p class="alt-why">Pensión escondida en un jardín tropical con estanque, piscina y restaurante de cocina francesa.</p><span class="alt-meta">222 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/jen-cliff-resort.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_ijencliff")}" alt="Domisili Ijen Cliff" loading="lazy"><span class="alt-score">9,0</span></div>
            <div class="alt-body"><h4>Domisili Ijen Cliff</h4><p class="alt-place">Jelun, Licin</p><p class="alt-price">37 € la noche</p><p class="alt-why">Piscina infinita entre palmeras y habitaciones con vistas a la montaña.</p><span class="alt-meta">109 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Pemuteran</strong><span>2 noches · opción 1: 1 y 2 de mayo · opción 2: 2 y 3 de mayo</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/taruna-homestay.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_taruna")}" alt="Taruna Boutique Homestay" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Taruna Boutique Homestay</h4><p class="alt-place">Palasari, Pemuteran</p><p class="alt-price">57 € en total · unos 28 € la noche</p><p class="alt-why">Jardín balinés con piscina, spa y las montañas del parque de Bali Occidental al fondo.</p><span class="alt-meta">466 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/kubu-padi-wooden-house.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_kubupadi")}" alt="Kubu Padi Wooden House" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Kubu Padi Wooden House</h4><p class="alt-place">a 8 minutos a pie de la playa</p><p class="alt-price">47 € en total · unos 24 € la noche</p><p class="alt-why">Casitas de madera con tejado curvo alrededor de la piscina, con las montañas detrás.</p><span class="alt-meta">345 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/adi-assri-beach-cottage.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_adiassri")}" alt="Adi Assri Beach Resort" loading="lazy"><span class="alt-score">9,0</span></div>
            <div class="alt-body"><h4>Adi Assri Beach Resort</h4><p class="alt-place">en la playa de Pemuteran</p><p class="alt-price">71 € en total · unos 36 € la noche</p><p class="alt-why">Resort en primera línea con piscina junto al mar, spa y restaurante. El único de los tres sobre la misma playa.</p><span class="alt-meta">482 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Munduk</strong><span>1 noche · opción 1: 3 de mayo · opción 2: 4 de mayo</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/mayura-bali-villa.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_mayura")}" alt="Mayura Bali Villa" loading="lazy"><span class="alt-score">9,6</span></div>
            <div class="alt-body"><h4>Mayura Bali Villa</h4><p class="alt-place">Kayuputih · a 2,7 km de Munduk</p><p class="alt-price">68 € la noche</p><p class="alt-why">Terraza de madera abierta al valle y piscina entre arrozales.</p><span class="alt-meta">573 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/bali-de-pardis-cottage.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_pardis")}" alt="Bali De Pardis Cottage" loading="lazy"><span class="alt-score">9,4</span></div>
            <div class="alt-body"><h4>Bali De Pardis Cottage</h4><p class="alt-place">Banyuatis · a 4 km de Munduk</p><p class="alt-price">44 € la noche</p><p class="alt-why">Piscina infinita sobre los arrozales, con palmeras y un cenador para el atardecer.</p><span class="alt-meta">481 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/gumi-ayu.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_gumiayu")}" alt="Gumi Ayu EcoStay" loading="lazy"><span class="alt-score">9,1</span></div>
            <div class="alt-body"><h4>Gumi Ayu EcoStay</h4><p class="alt-place">junto a la cascada de Tutub</p><p class="alt-price">47 € la noche</p><p class="alt-why">Cabañas de madera como casas del árbol, metidas en la selva al lado de una cascada.</p><span class="alt-meta">788 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Sidemen</strong><span>2 noches · opción 1: 4 y 5 de mayo · opción 2: 5 y 6 de mayo</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/pondok-bukit-luah.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_bukitluah")}" alt="Bukit Luah Sidemen" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Bukit Luah Sidemen</h4><p class="alt-place">Banjar Luah, Sidemen</p><p class="alt-price">57 € en total · unos 28 € la noche</p><p class="alt-why">Piscina infinita mirando al valle y casitas de madera con balcón a la montaña.</p><span class="alt-meta">643 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/sandag-hill.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_sandag")}" alt="Sandag Hill" loading="lazy"><span class="alt-score">9,1</span></div>
            <div class="alt-body"><h4>Sandag Hill</h4><p class="alt-place">Sidemen</p><p class="alt-price">73 € en total · unos 36 € la noche</p><p class="alt-why">Villas de bambú con tejado curvo plantadas sobre los arrozales en terraza.</p><span class="alt-meta">709 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Nusa Penida</strong><span>7 de mayo · 1 noche · solo opción 2</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/udara-hideaway-villa-ped-nusa-penida.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_udara")}" alt="Udãra Hideaway Villa" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>Udãra Hideaway Villa</h4><p class="alt-place">Bodong, Ped · a 8 minutos a pie de Sun Sun Beach</p><p class="alt-price">41 € la noche</p><p class="alt-why">Villas blancas abiertas a un jardín tropical, con piscina, en la misma zona que el Blue Harbor.</p><span class="alt-meta">132 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/penida-bambu-green.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_bambu")}" alt="Penida Bambu Green Villas" loading="lazy"><span class="alt-score">9,3</span></div>
            <div class="alt-body"><h4>Penida Bambu Green Villas</h4><p class="alt-place">Ped</p><p class="alt-price">67 € la noche</p><p class="alt-why">Villas de bambú con tejados en punta y vistas al mar. La más cara de las alternativas y la más espectacular.</p><span class="alt-meta">1.140 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/la-semaya-beach-villas.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_semaya")}" alt="La Semaya Beach Villas" loading="lazy"><span class="alt-score">9,5</span></div>
            <div class="alt-body"><h4>La Semaya Beach Villas</h4><p class="alt-place">Semaya · costa este</p><p class="alt-price">22 € la noche</p><p class="alt-why">Piscina y tumbonas sobre el mar, con el amanecer de frente.</p><p class="alt-aviso">Más apartada: queda en la costa este, lejos de Kelingking y de los barcos a Manta Bay.</p><span class="alt-meta">152 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Nusa Lembongan</strong><span>6 y 7 de mayo · 2 noches · solo opción 1</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/water-blow-huts.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_waterblow")}" alt="Water Blow Huts" loading="lazy"><span class="alt-score">9,3</span></div>
            <div class="alt-body"><h4>Water Blow Huts</h4><p class="alt-place">Dream Beach · a 500 m de Devil's Tear</p><p class="alt-price">103 € en total · unos 52 € la noche</p><p class="alt-why">Cabañas con tejado de paja frente al mar y piscina con vistas.</p><span class="alt-meta">744 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/nusa-veranda-sunset-villas-amp-restaurant.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_veranda")}" alt="Nusa Veranda Sunset Villas" loading="lazy"><span class="alt-score">9,2</span></div>
            <div class="alt-body"><h4>Nusa Veranda Sunset Villas</h4><p class="alt-place">Nusa Ceningan</p><p class="alt-price">58 € en total · unos 29 € la noche</p><p class="alt-why">Piscina sobre el mar en Nusa Ceningan y balcón al mar en todas las habitaciones.</p><span class="alt-meta">759 comentarios en Booking</span></div>
          </a>
        </div></div>
        <div class="alt-stop"><div class="alt-stop-head"><strong>Sanur</strong><span>8 de mayo · 1 noche · las dos opciones</span></div><div class="alt-grid">
          <a class="alt-card" href="https://www.booking.com/hotel/id/cening-ayu-sanur.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_cening")}" alt="Cening Ayu Sanur" loading="lazy"><span class="alt-score">9,3</span></div>
            <div class="alt-body"><h4>Cening Ayu Sanur</h4><p class="alt-place">Sanur · a 150 m del centro</p><p class="alt-price">36 € la noche</p><p class="alt-why">Pocas habitaciones en torno a una piscina con jardín, en pleno centro de Sanur.</p><span class="alt-meta">593 comentarios en Booking</span></div>
          </a>
          <a class="alt-card" href="https://www.booking.com/hotel/id/gunakaya-homestay.es.html" target="_blank" rel="noopener">
            <div class="alt-photo"><img src="{get_img("alt_gunakaya")}" alt="Gunakaya Homestay" loading="lazy"><span class="alt-score">9,0</span></div>
            <div class="alt-body"><h4>Gunakaya Homestay</h4><p class="alt-place">Sanur · a 1 km del centro</p><p class="alt-price">34 € la noche</p><p class="alt-why">Piscina rodeada de palmeras y habitaciones con terraza al jardín.</p><span class="alt-meta">1.276 comentarios en Booking</span></div>
          </a>
        </div></div>
      </div>

      <div class="clean-panel panel-recommended guia-oculta" style="margin-top:24px;">
        <h3 class="panel-header-title">Avisos de actualidad 2026 antes de confirmar reserva</h3>
        <ul>
          <li><strong>Terremoto del 15 de agosto de 2026</strong> en la región de Labuan Bajo/Komodo: tanto Komodo Resort &amp; Diving Club como Meruorah Komodo Labuan Bajo confirmaron en sus canales oficiales seguir operando con normalidad, sin daños relevantes. Se recomienda reconfirmar el estado de la zona pocos meses antes de viajar.</li>
          <li><strong>TA'AKTANA</strong> mantiene una valoración excelente (4,9/5 en más de 200 reseñas), pero una reseña detallada de agosto de 2026 describe una rotación reciente de dirección general. Es un caso aislado, no corroborado por otras reseñas del mismo periodo, pero conviene vigilarlo.</li>
          <li><strong>Alternativa reforzada con espigón sobre el mar:</strong> Plataran Komodo Resort &amp; Spa (Waecicu Beach, del mismo grupo que Plataran Heritage Borobudur) ostenta 1 Llave MICHELIN y el puesto nº1 de 43 hoteles de Labuan Bajo en Tripadvisor, sin incidencias recientes reportadas. Merece considerarse junto a TA'AKTANA y Komodo Resort Sebayur.</li>
        </ul>
      </div>

      <div class="guia-oculta clean-panel nota-descartado">
        <span class="tag-label">Mirado y descartado</span>
        <h3 class="panel-header-title">Buahan, A Banyan Tree Escape</h3>
        <p>Es el resort más comentado del centro de Bali y Condé Nast Traveler le dedicó una reseña amplia: dieciséis pabellones de madera <strong>sin una sola pared exterior ni puerta</strong>, solo cortinas y persianas de bambú, cada uno con piscina privada suspendida sobre el valle del Ayung. Solo adultos, cocina vegetal con producto de una hora a la redonda y spa en pabellones abiertos.</p>
        <p><strong>Por qué no está en la colección:</strong> por dos motivos que pesan más que el encanto. Está en Payangan, al norte de Ubud, así que <strong>no cae en ninguna de las dos rutas</strong>. Y sobre todo, no encaja con la prioridad de este viaje: al no haber cerramiento, se duerme con el sonido de la selva y con la fauna que entre, y aquí se ha buscado justo lo contrario. Tiene climatización localizada sobre la cama y mosquitera integral, pero eso no es insonorización.</p>
        <div class="hotel-action-links">
          <a href="https://www.traveler.es/hotels/buahan-kaja/buahan-a-banyan-tree-escape" target="_blank" rel="noopener" class="action-btn btn-official-web">Leer la reseña en Traveler</a>
        </div>
      </div>
    </section>
  </div>

  <!-- =======================================================
       PANTALLA 4: ANALISIS DE VUELOS
       ======================================================= -->
  <div class="app-screen-view" id="app-view-vuelos">
    <section class="section" id="seccion-vuelo-elegido">
      <div class="section-head">
        <span class="section-tag">Vuelos y traslados</span>
        <h2>Vuestro vuelo y cómo se enlaza todo</h2>
        <p>Billete comprado: <strong>de Barcelona a Yakarta y de Bali a Barcelona, siempre por Singapur</strong>. Las horas son las locales de cada ciudad.</p>
      </div>
      <div class="fx-wrap"><div class="fx-grid fx-comprado">
        <div class="fx-card"><div class="fx-top"><div><span class="fx-tag">Comprado</span><h4>Ida</h4><span class="fx-via">Escala de 4 h 25 min en Singapur</span></div></div><div class="fx-leg"><span class="fx-lbl">Vuelo 1</span><div class="fx-pt"><b>12:50</b><span>Barcelona</span><small>lun 26 abr</small></div><div class="fx-esc"><span>13 h 20 min, directo</span></div><div class="fx-pt fx-r"><b>8:10</b><span>Singapur</span><small>mar 27 abr</small></div></div><div class="fx-lay">4 h 25 min en Singapur, sin salir del aeropuerto</div><div class="fx-leg"><span class="fx-lbl">Vuelo 2</span><div class="fx-pt"><b>12:35</b><span>Singapur</span><small>mar 27 abr</small></div><div class="fx-esc"><span>1 h 50 min, directo</span></div><div class="fx-pt fx-r"><b>13:25</b><span>Yakarta</span><small>mar 27 abr</small></div></div></div>
        <div class="fx-card"><div class="fx-top"><div><span class="fx-tag">Comprado</span><h4>Vuelta</h4><span class="fx-via">Escala de 10 h 50 min en Singapur</span></div></div><div class="fx-leg"><span class="fx-lbl">Vuelo 3</span><div class="fx-pt"><b>10:05</b><span>Bali</span><small>dom 9 may</small></div><div class="fx-esc"><span>2 h 40 min, directo</span></div><div class="fx-pt fx-r"><b>12:45</b><span>Singapur</span><small>dom 9 may</small></div></div><div class="fx-lay">10 h 50 min en Singapur: salimos a ver la ciudad</div><div class="fx-leg"><span class="fx-lbl">Vuelo 4</span><div class="fx-pt"><b>23:35</b><span>Singapur</span><small>dom 9 may</small></div><div class="fx-esc"><span>13 h 20 min, directo</span></div><div class="fx-pt fx-r"><b>6:55</b><span>Barcelona</span><small>lun 10 may</small></div></div></div>
      </div></div>
      <div class="fx-wrap guia-oculta"><h3 class="panel-header-title">Alternativas con una escala</h3><p class="fx-intro">Yakarta a la ida y Bali a la vuelta, un solo billete. Precios de Kayak del 20 de diciembre de 2026: cambian a diario.</p><div class="fx-grid"><div class="fx-card"><div class="fx-top"><div><span class="fx-tag">La preferida</span><h4>Turkish</h4><span class="fx-via">Escala en Estambul</span></div><div class="fx-price">957 €<small>por persona</small></div></div><div class="fx-leg"><span class="fx-lbl">Ida</span><div class="fx-pt"><b>18:20</b><span>Madrid</span><small>lun 26 abr</small></div><div class="fx-esc"><span>2 h 10 min en Estambul</span></div><div class="fx-pt fx-r"><b>17:30</b><span>Yakarta</span><small>mar 27 abr</small></div></div><div class="fx-leg"><span class="fx-lbl">Vuelta</span><div class="fx-pt"><b>20:35</b><span>Bali</span><small>dom 9 may</small></div><div class="fx-esc"><span>10 h 50 min en Estambul</span></div><div class="fx-pt fx-r"><b>18:55</b><span>Madrid</span><small>lun 10 may</small></div></div><div class="fx-chips"><span>Encaja con el plan</span><span>La más cara</span></div><p class="fx-note">Variante a 852 €: vuelta lun 10 may 21:20, 14 h 10 min en Estambul, Madrid mar 11 a las 23:15. Una noche más en Bali.</p></div><div class="fx-card"><div class="fx-top"><div><span class="fx-tag">Mejor precio y horario</span><h4>Qatar</h4><span class="fx-via">Escala en Doha</span></div><div class="fx-price">845 €<small>por persona</small></div></div><div class="fx-leg"><span class="fx-lbl">Ida</span><div class="fx-pt"><b>9:05</b><span>Madrid</span><small>lun 26 abr</small></div><div class="fx-esc"><span>2 h 5 min en Doha</span></div><div class="fx-pt fx-r"><b>7:30</b><span>Yakarta</span><small>mar 27 abr</small></div></div><div class="fx-leg"><span class="fx-lbl">Vuelta</span><div class="fx-pt"><b>19:20</b><span>Bali</span><small>dom 9 may</small></div><div class="fx-esc"><span>8 h 35 min en Doha</span></div><div class="fx-pt fx-r"><b>14:15</b><span>Madrid</span><small>lun 10 may</small></div></div><div class="fx-chips"><span>Llega a primera hora a Java</span></div></div><div class="fx-card"><div class="fx-top"><div><span class="fx-tag">Horario del elegido</span><h4>Iberia y Qatar</h4><span class="fx-via">Escala en Doha</span></div><div class="fx-price">847 €<small>por persona</small></div></div><div class="fx-leg"><span class="fx-lbl">Ida</span><div class="fx-pt"><b>15:55</b><span>Madrid</span><small>lun 26 abr</small></div><div class="fx-esc"><span>3 h en Doha</span></div><div class="fx-pt fx-r"><b>15:35</b><span>Yakarta</span><small>mar 27 abr</small></div></div><div class="fx-leg"><span class="fx-lbl">Vuelta</span><div class="fx-pt"><b>19:20</b><span>Bali</span><small>dom 9 may</small></div><div class="fx-esc"><span>8 h 35 min en Doha</span></div><div class="fx-pt fx-r"><b>14:15</b><span>Madrid</span><small>lun 10 may</small></div></div><div class="fx-chips"><span>Un solo billete: sin refacturar maleta</span></div></div><div class="fx-card"><div class="fx-top"><div><span class="fx-tag">La más barata</span><h4>Etihad</h4><span class="fx-via">Escala en Abu Dabi</span></div><div class="fx-price">781 €<small>por persona</small></div></div><div class="fx-leg"><span class="fx-lbl">Ida</span><div class="fx-pt"><b>21:50</b><span>Madrid</span><small>lun 26 abr</small></div><div class="fx-esc"><span>2 h 10 min en Abu Dabi</span></div><div class="fx-pt fx-r"><b>20:35</b><span>Yakarta</span><small>mar 27 abr</small></div></div><div class="fx-leg"><span class="fx-lbl">Vuelta</span><div class="fx-pt"><b>1:30</b><span>Bali</span><small>lun 10 may</small></div><div class="fx-esc"><span>7 h 40 min en Abu Dabi</span></div><div class="fx-pt fx-r"><b>19:40</b><span>Madrid</span><small>lun 10 may</small></div></div><div class="fx-chips"><span>Llega de noche</span><span>Tarifa básica: revisar maleta</span></div><p class="fx-note">La salida de la 1:30 es la noche del domingo 9.</p></div></div></div>
      <div class="guide-grid">
        <div class="clean-panel guide-card">
          <div class="guide-card-head"><h3 class="panel-header-title">De Zaragoza a Barcelona, y vuelta</h3></div>
          <p><strong>Ida, 26 de abril:</strong> primer tren directo a Barcelona Sants, alrededor de 1 h 40 min, y taxi a El Prat, unos 25 minutos. Hay que estar en el aeropuerto hacia las 10:00.</p>
          <p><strong>Más tranquilo:</strong> dormir en Barcelona el domingo 25. Si el primer tren se retrasa, el margen es corto.</p>
          <p><strong>Vuelta, 10 de mayo:</strong> se aterriza a las 6:55. Tren a partir de las 9:30 y en casa hacia el mediodía.</p>
          <p>Los horarios de tren de esas fechas todavía no están a la venta: hay que confirmarlos.</p>
        </div>
        <div class="clean-panel guide-card">
          <div class="guide-card-head"><h3 class="panel-header-title">Las dos escalas en Singapur</h3></div>
          <p><strong>A la ida, 4 h 25 min:</strong> no compensa salir. Se cambia de avión sin pasar inmigración.</p>
          <p><strong>A la vuelta, 10 h 50 min:</strong> da para una tarde en la ciudad. El plan por horas está en el día 14.</p>
          <p><strong>Para salir:</strong> SG Arrival Card, la tarjeta de entrada a Singapur, gratis y online en los 3 días antes de llegar, contando el de llegada. Desde el 7 de mayo.</p>
          <p><strong>Plan B gratis:</strong> Changi organiza un tour guiado de 2 h 30 min para pasajeros en tránsito. El de Marina Bay sale a las 16:00 y hay que presentarse antes de las 14:30, sin haber pasado inmigración.</p>
        </div>
        <div class="clean-panel guide-card">
          <div class="guide-card-head"><h3 class="panel-header-title">Traslados dentro de Indonesia</h3></div>
          <p><strong>27 abril, Yakarta a Yogyakarta:</strong> vuelo interno de 1 h 20 min. Hay entre 16 y 19 al día: reservar uno a partir de las 16:30.</p>
          <p><strong>30 abril, Yogyakarta a Surabaya:</strong> tren Sancaka de las 6:35, con llegada a las 10:35, por la app KAI Access. Después, 3 horas de coche al Bromo.</p>
          <p><strong>Opción 1, 1 de mayo:</strong> tras el amanecer del Bromo, unas 5 horas y media de coche hasta Ketapang y ferry a Gilimanuk (45 minutos). En Bali es una hora más. <strong>Opción 2, 1 y 2 de mayo:</strong> coche al Ijen, noche allí y ferry al día siguiente. En las dos, lo normal es un único operador para Bromo y el cruce a Bali.</p>
          <p><strong>Islas, opción 1:</strong> barco de Kusamba a Nusa Penida el 6 de mayo (30 minutos), barca a Lembongan esa tarde (15 minutos) y barco a Sanur el 8 hacia las 15:00 (30 minutos). <strong>Opción 2:</strong> de Kusamba a Nusa Penida el 7 y a Sanur el 8 hacia las 16:00 (unos 45 minutos).</p>
          <p><strong>9 mayo, Sanur al aeropuerto:</strong> coche a las 7:00, una media hora.</p>
        </div>
        <div class="clean-panel guide-card">
          <div class="guide-card-head"><h3 class="panel-header-title">Lo que falta por apuntar</h3></div>
          <p>La captura del billete no enseñaba el precio, el localizador ni el equipaje incluido. Apuntadlos en la app, en Plan, Reservas y presupuesto.</p>
          <p><strong>Maletas:</strong> preguntad al facturar si van directas hasta el destino final, tanto a la ida (Yakarta) como a la vuelta (Barcelona).</p>
        </div>
      </div>
    </section>

    <section class="section" id="seccion-fechas">
      <div class="section-head">
        <span class="section-tag">Decisión de fechas</span>
        <h2>Marzo o finales de abril: qué franja elegir</h2>
        <p>Revisión del 13 de diciembre de 2026. Las dos franjas en estudio son del 1 al 16 de marzo y del 26 de abril al 11 de mayo de 2027, unos 15 días puerta a puerta. Los festivos indonesios salen del decreto oficial de 2027 (publicado el 15 de septiembre de 2026); las fechas de Lebaran pueden moverse un día según la luna.</p>
      </div>

      <div class="clean-panel guide-card">
        <div class="guide-card-head"><h3 class="panel-header-title">Franja 1 a 16 de marzo: desaconsejada</h3></div>
        <p><strong>Nyepi, lunes 8 de marzo:</strong> el Año Nuevo hindú de Bali. Durante 24 horas, desde las 6:00, la isla entera se apaga, incluido el aeropuerto de Denpasar: no se vuela, no se sale del hotel y no hay luz en la calle. La víspera (domingo 7) hay desfiles de Ogoh-Ogoh, que son espectaculares, pero el día se pierde.</p>
        <p><strong>Lebaran (fin del Ramadán), 10 y 11 de marzo:</strong> con los días puente oficiales, Indonesia encadena 10 días festivos seguidos, del sábado 6 al lunes 15 de marzo. Es la mayor migración interna del país: vuelos domésticos llenos y caros, Yogyakarta y Bali a tope de turismo nacional. Además, hasta el día 9 es Ramadán, y en Java muchos locales de comida cierran de día.</p>
        <p><strong>Clima:</strong> en Komodo marzo es la cola de la temporada de lluvias, con mar más picado en los sitios del norte; en Java y Bali aún llueve a menudo. A favor: es temporada fuerte de mantas.</p>
        <p><strong>Si aun así fuese marzo:</strong> la única combinación que se sostiene es salir el lunes 1 y volver el martes 16 de marzo, con Komodo en los días centrales (6 al 10) para estar fuera de Bali en Nyepi y no depender de vuelos domésticos durante el puente. Java, por el Ramadán y el éxodo, mejor quitarla: Ruta B.</p>
      </div>

      <div class="clean-panel guide-card">
        <div class="guide-card-head"><h3 class="panel-header-title">Franja 26 de abril a 11 de mayo: recomendada</h3></div>
        <p><strong>Clima:</strong> arranque de la temporada seca. En Komodo, abril y mayo son de las mejores épocas del año para el snorkel (agua a 28 o 29°C, buena visibilidad, todavía mantas). Java y Bali, ya con poca lluvia.</p>
        <p><strong>Festivos indonesios dentro de la franja:</strong> sábado 1 de mayo (día del trabajo) y jueves 6 de mayo (Ascensión), que genera puente del 6 al 9 con algo más de turismo nacional. Nada comparable a marzo. El gran puente de mayo (Idul Adha y Waisak, 15 al 23 de mayo) queda fuera.</p>
        <p><strong>Waisak en Borobudur:</strong> el jueves 20 de mayo, fuera de la franja. Mejor así: ese día Borobudur se llena y se restringe el acceso.</p>
      </div>

      <div class="clean-panel guide-card">
        <div class="guide-card-head"><h3 class="panel-header-title">Tres propuestas de días concretos</h3></div>
        <p><strong>Propuesta 1, la completa (Ruta A, con Java):</strong> sale el lunes 26 de abril desde Madrid o Barcelona; llegada a Yakarta el martes 27 y vuelo a Yogyakarta. Vuelta desde Bali la noche del domingo 9 o lunes 10 de mayo; en Zaragoza el martes 11. Unas 12 noches en destino, una más que el plan actual. Billete multidestino: entrada por Yakarta (CGK) y salida por Bali (DPS).</p>
        <p><strong>Propuesta 2, la más barata en vuelos:</strong> sale el martes 27 de abril y vuelve con llegada el lunes 10 de mayo. Martes y miércoles suelen ser los días más baratos para volar largo. 11 noches en destino, igual que el plan actual.</p>
        <p><strong>Propuesta 3, sin Java (Ruta B):</strong> ida y vuelta a Bali (DPS), del lunes 26 de abril al martes 11 de mayo. Billete de ida y vuelta, normalmente algo más barato que el multidestino, y sin el vuelo interno a Yogyakarta.</p>
      </div>

      <div class="clean-panel guide-card">
        <div class="guide-card-head"><h3 class="panel-header-title">Yakarta ida y vuelta o aeropuertos distintos</h3></div>
        <p><strong>No conviene ida y vuelta desde Yakarta.</strong> Obligaría a volver desde Bali a Yakarta el último día (casi 2 horas de vuelo más una conexión) solo para coger el largo. Con la Ruta A lo lógico es multidestino: llegar a Yakarta y volver desde Bali. Con la Ruta B, ida y vuelta a Bali. En las aerolíneas del Golfo y Turkish el multidestino suele costar casi lo mismo que la ida y vuelta.</p>
        <p><strong>Madrid o Barcelona:</strong> desde las dos hay escala única con Qatar (Doha), Emirates (Dubái), Turkish (Estambul) y Etihad (Abu Dabi), y combinaciones vía Singapur. No hay vuelo directo España a Indonesia. Compensa mirar las dos: a veces una sale bastante más barata.</p>
        <p><strong>Desde Zaragoza:</strong> no hay chárter ni ruta a Asia. Las rutas internacionales previstas para 2027 son europeas (Londres, Bérgamo, Milán, Roma, Budapest, entre otras) y encadenar una de ellas con un largo en billetes separados es arriesgado: si se retrasa, se pierde el largo. Lo sensato sigue siendo el AVE a Madrid o Barcelona.</p>
      </div>
      <div class="clean-panel guide-card">
        <div class="guide-card-head"><h3 class="panel-header-title">Precios consultados el 13 de diciembre de 2026</h3></div>
        <p>Precio por persona, ida y vuelta, clase turista, con impuestos. Cambian a diario: sirven para comparar fechas, no como precio cerrado.</p>
        <p><strong>Trip.com, Madrid a Bali, vuelta el 10 de mayo:</strong> salida el 25 de abril 651 euros, el 26 de abril 672, el 27 de abril 662. El de 672 es Qatar con 8 horas de escala en Doha; con la escala corta (1 h 50 min) sube a 723.</p>
        <p><strong>Trip.com, Barcelona a Bali, 26 de abril a 10 de mayo:</strong> 681 euros con Qatar, escala de 2 h 20 min en Doha. La mejor relación precio y horario encontrada.</p>
        <p><strong>Google Vuelos, misma búsqueda:</strong> entre 852 y 889 euros. Trip.com sale unos 200 euros más barato por persona.</p>
        <p><strong>Multidestino con Java (llegar a Yakarta, volver desde Bali), Skyscanner:</strong> desde Madrid, 822 euros saliendo el 26 de abril, 835 el 25 y 837 el 27, con vuelta el 10 de mayo; volviendo el 9 de mayo, 851. Desde Barcelona, 901 el 25 de abril. En Trip.com la diferencia con ir y volver a Bali se queda en unos 130 euros por persona, a lo que hay que sumar el vuelo interno de Yakarta a Yogyakarta.</p>
        <p><strong>Multidestino con Java en Trip.com, Barcelona a Yakarta y Bali a Barcelona:</strong> salida el 26 o el 27 de abril con vuelta el 10 de mayo, 809 euros; salida el 25, 840; volviendo el 9 de mayo, 829. El más barato es Iberia operado por Qatar, escala de 2 h 35 min en Doha, llegada a Yakarta a las 7:30. Trip.com no encontró combinaciones de varias aerolíneas más baratas: las de Skyscanner (793 a 805 euros) llevan dos escalas y hasta 37 horas de viaje.</p>
        <p><strong>Conclusión:</strong> mover las fechas un día arriba o abajo apenas cambia el precio, menos de 30 euros. Lo que de verdad cambia el precio es el buscador (Trip.com) y la ruta: ida y vuelta a Bali es la opción más barata.</p>
      </div>
    </section>

    <section class="section" id="seccion-vuelos">
      <div class="section-head">
        <span class="section-tag">Logística</span>
        <h2>Cómo volar desde Zaragoza</h2>
        <p>Dos formas sensatas de llegar y dos que parecen más baratas pero cuestan días de viaje. Cada tira muestra el recorrido completo, con el tren en trazo discontinuo y los vuelos en trazo continuo.</p>
      </div>

      <div class="guide-photo-strip">
        <figure>
          <div class="photo-frame"><img src="{get_img("zaragoza_delicias")}" alt="Tren AVE saliendo de Zaragoza Delicias"></div>
          <figcaption>El primer tramo siempre es el mismo: AVE desde Zaragoza Delicias.</figcaption>
        </figure>
        <figure>
          <div class="photo-frame"><img src="{get_img("avion_sq")}" alt="Airbus A350 de Singapore Airlines rodando en Changi"></div>
          <figcaption>El A350 de Singapore Airlines, la opción recomendada.</figcaption>
        </figure>
        <figure>
          <div class="photo-frame"><img src="{get_img("changi_jewel")}" alt="Vórtice de agua en Jewel Changi, Singapur"></div>
          <figcaption>Escala en Singapur: el vórtice de agua de Jewel Changi.</figcaption>
        </figure>
        <figure>
          <div class="photo-frame"><img src="{get_img("hamad_doha")}" alt="Interior del aeropuerto de Doha"></div>
          <figcaption>La alternativa, con escala en Doha.</figcaption>
        </figure>
      </div>

      <div class="rutas-aereas">{rutas_aereas_html}</div>

      <div class="section-head" id="contratar-barco" style="margin-top:52px;">
        <span class="section-tag">El barco de Komodo</span>
        <h2>Contratar la goleta: antes o allí</h2>
        <p>La respuesta ha cambiado y conviene saberlo, porque todas las guías en español que circulan dicen lo contrario.</p>
      </div>

      <div class="clean-panel aviso-siora">
        <h3 class="panel-header-title">Ya no se puede llegar y regatear</h3>
        <p>Hasta 2026 la entrada al parque se pagaba en la propia taquilla el mismo día, y por eso funcionaba aterrizar en Labuan Bajo, recorrer las agencias de la calle Soekarno Hatta regateando y zarpar al día siguiente. Eso <strong>ya no es posible</strong>.</p>
        <p>Desde el <strong>1 de abril de 2026</strong> el Parque Nacional de Komodo tiene un <strong>límite de 1.000 visitantes al día</strong> y la entrada se reserva obligatoriamente por la aplicación oficial <strong>SiOra</strong>, con código QR. <strong>Se ha suprimido la venta en taquilla.</strong> Hay tres franjas de acceso: de 05:00 a 08:00, de 08:00 a 11:00 y de 15:00 a 18:00, y la primera, la del amanecer en Padar, es la que antes se agota.</p>
        <div class="aviso-clave">
          <strong>El error que puede costar el viaje:</strong>
          <p>El barco y la entrada al parque son <strong>dos reservas independientes</strong>. Tener la goleta contratada no reserva el cupo. Se puede acabar con un barco pagado que no puede entrar.</p>
        </div>
        <p><strong>Conclusión para abril de 2027:</strong> reservar desde aquí. Abril y mayo son el arranque de la temporada seca, cuando la demanda empieza a subir, y en temporada alta los cupos se agotan entre una y tres semanas antes. El ahorro por negociar en destino que documentan los blogs ronda el 17 por ciento, y hoy no compensa el riesgo de quedarse fuera.</p>
      </div>

      <div class="barcos-grid">{barcos_komodo_html}</div>

      <div class="two-panel-grid" style="margin-top:22px;">
        <div class="clean-panel">
          <h3 class="panel-header-title">Qué preguntar por escrito antes de pagar la señal</h3>
          <ul class="descarte-lista">
            <li><strong>¿A qué hora se apaga el generador?</strong> En indonesio funciona bien preguntar <em>jam berapa generator dimatikan</em>. El aire acondicionado sale del generador, así que si hay aire toda la noche, hay ruido toda la noche.</li>
            <li><strong>¿El barco navega de noche o fondea al anochecer?</strong> Desde enero de 2026 la navegación nocturna está prohibida, pero conviene tenerlo por escrito.</li>
            <li><strong>¿Dónde está exactamente mi camarote?</strong> Pedid el plano de cubiertas con el camarote marcado. La sala de máquinas va a popa: hay que dormir a proa o al centro, y en cubierta alta.</li>
            <li><strong>¿Quién saca el cupo de SiOra, y con cuánta antelación?</strong> Es la pregunta que ninguna web de operador responde.</li>
            <li><strong>¿El precio incluye las tasas del parque?</strong> Pedid el desglose por conceptos: la entrada oficial son 250.000 rupias por persona y día, más 25.000 de puerto y el guardaparques por grupo. Cualquier cifra redonda de 600.000 o 650.000 lleva margen del operador dentro.</li>
            <li><strong>Camarote asignado por nombre</strong>, no por categoría. Si solo reserváis "deluxe", no podréis comprobar nada de lo anterior.</li>
          </ul>
        </div>

        <div class="clean-panel">
          <h3 class="panel-header-title">Los blogs en español: útiles para el método, no para el precio</h3>
          <p>Cuatro parejas españolas lo han contado con detalle y merece la pena leerlos, pero sus viajes son de <strong>2017 a 2020</strong> y ninguno menciona el sistema de cupos. Sus precios están obsoletos; su forma de comprobar un barco, no.</p>
          <ul class="descarte-lista">
            <li><a href="https://randomtrip.es/barco-flores-lombok-komodo/" target="_blank" rel="noopener">RandomTrip</a> es el más completo sobre la negociación. Descubrieron que quien trató directamente con el capitán pagó un 17 por ciento menos que ellos por el mismo barco, y avisan de no pagar todo por adelantado.</li>
            <li><a href="https://todobienmama.com/como-visitar-parque-nacional-de-komodo-guia-completa/" target="_blank" rel="noopener">Todo bien, mamá</a> es el que mejor desglosa el gasto de una pareja y el que sitúa las agencias en la calle Soekarno Hatta.</li>
            <li><a href="https://jerryviaja.com/labuanbajo-dragones-de-komodo-y-pink-beach/" target="_blank" rel="noopener">Jerry Viaja</a> explica el método de regateo, y cuenta algo revelador: ya en el barco descubrieron que cada pasajero había pagado un precio distinto.</li>
            <li><a href="https://lamaletadecarla.com/parque-nacional-komodo-viaje-barco-dos-dias-una-noche/" target="_blank" rel="noopener">La maleta de Carla</a> llegó sin reserva en temporada baja. Durmieron en cubierta, sin camarote, que es justo lo que aquí se quiere evitar.</li>
          </ul>
          <p class="source-note">Si aún queréis mirar agencias en persona al llegar, la calle es Jalan Soekarno Hatta, y Wanua Adventure tiene local físico en el número 8. Sirve para un día de lancha suelto o para buceo, nunca para el barco principal ni para el cupo del parque.</p>
        </div>
      </div>
    </section>
  </div>

  <div class="app-screen-view" id="app-view-criterio">
    <section class="section" id="seccion-criterio">
      <div class="section-head">
        <span class="section-tag">Criterio y autenticidad</span>
        <h2>Lo que se ha dejado fuera, y por qué</h2>
        <p>Tres destinos que salen en todas las listas de Bali y que aquí no están. No por capricho: cada uno tiene un motivo concreto, y en dos de los tres el problema no es el sitio sino lo que se ha convertido.</p>
      </div>

      <div class="descartes-grid">

        <article class="descarte-card">
          <div class="descarte-foto"><img src="{get_img("gili_fiesta")}" alt="Fiesta nocturna en un bar de Gili Trawangan"></div>
          <div class="descarte-cuerpo">
            <span class="descarte-marca">Descartado</span>
            <h3 class="descarte-titulo">Las islas Gili</h3>
            <p class="descarte-motivo">Dos días enteros de viaje para un fondo marino peor que el que ya vais a ver.</p>
            <ul class="descarte-lista">
              <li><strong>Trawangan</strong> vive de la fiesta nocturna y el alcohol barato.</li>
              <li><strong>Meno y Air</strong> son tranquilas, pero buena parte de su arrecife somero está blanqueado por el calentamiento y el fondeo continuo de barcas.</li>
              <li>Llegar cuesta <strong>2 h de carretera hasta Padang Bai y 2 h de lancha</strong> por el estrecho de Lombok, que suele estar movido.</li>
            </ul>
          </div>
        </article>

        <article class="descarte-card">
          <div class="descarte-foto"><img src="{get_img("kelingking")}" alt="El acantilado de Kelingking Beach en Nusa Penida"></div>
          <div class="descarte-cuerpo">
            <span class="descarte-marca">Descartado</span>
            <h3 class="descarte-titulo">Nusa Penida</h3>
            <p class="descarte-motivo">Espectacular en la foto. En tierra, un día entero de coche malo y cola.</p>
            <ul class="descarte-lista">
              <li>Esta es la vista de <strong>Kelingking</strong>, y es real. Lo que no sale en la foto es la <strong>cola de hasta 2 horas al sol</strong> para asomarse a hacerla.</li>
              <li>Carreteras estrechas y con baches grandes, tráfico constante y trayectos lentos entre miradores.</li>
              <li>En la mayoría de sus playas el <strong>baño está desaconsejado</strong> por el oleaje y las corrientes.</li>
            </ul>
          </div>
        </article>

        <article class="descarte-card">
          <div class="descarte-foto"><img src="{get_img("kuta_comercial")}" alt="Centro comercial Beachwalk junto a la playa de Kuta"></div>
          <div class="descarte-cuerpo">
            <span class="descarte-marca">Descartado</span>
            <h3 class="descarte-titulo">Kuta, Seminyak y Canggu</h3>
            <p class="descarte-motivo">Es el sur que este viaje evita a propósito desde el primer día.</p>
            <ul class="descarte-lista">
              <li>Centros comerciales, discotecas y atascos de motos en cadena.</li>
              <li>La foto es la entrada de un centro comercial <strong>a pie de playa</strong>, con flamencos y piñas de plástico. Eso es hoy Kuta.</li>
              <li>Por eso los dos itinerarios salen del aeropuerto <strong>directos hacia el este o el norte</strong>, sin pisar la zona.</li>
            </ul>
          </div>
        </article>

      </div>

      <div class="descartes-compactos">
        <h3 class="compactos-titulo">Y estos tres, por el mismo motivo</h3>
        <div class="compactos-grid">
          <div class="compacto-item">
            <strong>Tegallalang y Alas Harum</strong>
            <p>Los arrozales convertidos en parque de atracciones: columpios de alquiler con vestido incluido para el posado y <strong>civetas enjauladas</strong> para vender café luwak falso.</p>
          </div>
          <div class="compacto-item">
            <strong>Pura Lempuyang, la Puerta del Cielo</strong>
            <p>Colas de hasta tres horas con número para una foto en la que el guía <strong>pone un espejo bajo el móvil</strong> y finge el reflejo de un lago que no existe.</p>
          </div>
          <div class="compacto-item">
            <strong>Tirta Empul</strong>
            <p>La fuente sagrada más conocida, con turnos y cientos de miradas alrededor mientras te sumerges. El itinerario va a Pura Mengening en su lugar.</p>
          </div>
        </div>
      </div>

      <div class="clean-panel respaldo-traveler">
        <span class="tag-label">Respaldo editorial</span>
        <h3 class="panel-header-title">Y adónde manda Condé Nast Traveler en su lugar</h3>
        <p>El reportaje <em>Bali sin Instagram</em> de Condé Nast Traveler España coincide con estos descartes y señala dos zonas como el antídoto al sobreturismo: <strong>los arrozales de Sidemen</strong>, con sus telares familiares y el silencio frente al Agung, y <strong>las montañas y cascadas de Munduk</strong>, con sus cafetales y su bosque nuboso. Son exactamente las dos bases donde duerme este viaje.</p>

        <div class="comparativa-fotos">
          <figure>
            <div class="photo-frame"><img src="{get_img("tirta_empul")}" alt="Colas de visitantes en las fuentes de Tirta Empul"></div>
            <figcaption><strong>Tirta Empul:</strong> la fuente de la foto de rigor, por turnos.</figcaption>
          </figure>
          <figure>
            <div class="photo-frame"><img src="{get_img("pura_mengening")}" alt="Manantiales sagrados de Pura Mengening"></div>
            <figcaption><strong>Pura Mengening:</strong> la que hay en el itinerario, con el ritual en intimidad.</figcaption>
          </figure>
        </div>

        <p class="source-note">Condé Nast Traveler España, reportaje «Bali sin Instagram (y sin estos lugares que puedes evitar)».</p>
      </div>
    </section>
  </div>

  <!-- =======================================================
       PANTALLA: HISTORIA DE INDONESIA
       Cronologia filtrable por era, de Homo erectus a hoy
       ======================================================= -->
  <div class="app-screen-view" id="app-view-historia">
    <section class="section" id="seccion-historia">
      <div class="section-head">
        <span class="section-tag">Contexto para entender lo que se ve</span>
        <h2>Historia de Indonesia en {n_hitos} hitos</h2>
        <p>
          De los primeros homínidos de Java a la Indonesia de hoy, contado para que cada templo, cada ofrenda y cada volcán del itinerario se entiendan en su contexto. Cada hito indica su base documental, y los que siguen en discusión entre especialistas llevan un aviso: aquí no se presenta como cerrado lo que la investigación mantiene abierto.
        </p>
      </div>

      <div class="era-filter-bar">{filtros_historia}</div>

      <div class="timeline-track">{timeline_historia}</div>
    </section>
  </div>

  <div class="app-screen-view" id="app-view-guia">
    <section class="section" id="seccion-guia">
      <div class="section-head">
        <span class="section-tag">Antes de viajar</span>
        <h2>Guía práctica: documentación, salud, dinero y clima</h2>
        <p>Información contrastada en varias fuentes (oficiales, médicas y de viajeros) para preparar el viaje sin sorpresas. Investigación realizada en 2026: los datos de visado, tasas y salud conviene reconfirmarlos 2 o 3 meses antes de volar, ya que Indonesia cambia esta normativa con cierta frecuencia.</p>
      </div>

      <div class="guide-grid">
        <div class="clean-panel guide-card guia-oculta">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg></span>
            <h3 class="panel-header-title">Terremoto de Flores: qué comprobar antes de salir</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label">15 de agosto de 2026</span>
            <span class="tag-label">Magnitud 7,8</span>
            <span class="tag-label espigon">Ya normalizado</span>
          </div>
          <div class="discrepancy-box">
            <span class="dx-label">Situación a día de hoy</span>
            <p>Un terremoto de magnitud 7,8 según el USGS (7,7 para la agencia indonesia BMKG) sacudió Flores en la madrugada del 15 de agosto de 2026, con epicentro en el mar a 64 km al noroeste de Ende. Causó 129 muertos y más de 1.700 heridos, y fue el más letal de Indonesia desde 2022. Labuan Bajo quedó a unos 165 km del epicentro y el tsunami allí se quedó en 30 centímetros.</p>
          </div>
          <p><strong>Lo que se restableció, y cuándo:</strong> el puerto reabrió la navegación esa misma tarde, el aeropuerto de Labuan Bajo operó con restricciones por unas grietas en la calle de rodaje y <strong>volvió a la normalidad el 17 de agosto</strong>, y el 21 de agosto se levantaron las últimas restricciones de navegación alrededor de Komodo y Padar. El parque nacional no llegó a cerrar en ningún momento: el 17 de agosto ya recibía más de 2.000 visitantes al día.</p>
          <p><strong>Lo que sí quedó tocado:</strong> Wae Rebo, Kampung Todo y el lago Kelimutu siguieron cerrados por riesgo de desprendimientos, pero ninguno de los tres está en este itinerario. Entre los hoteles de Labuan Bajo, el Jayakarta sufrió daño estructural y hubo daños leves en AYANA, TA'AKTANA, Meruorah, Luwansa y Sudamala.</p>
          <p><strong>Qué conviene hacer aun así:</strong> el viaje sale ocho meses después, así que lo previsible es que todo funcione con normalidad. Basta con reconfirmar el vuelo y el alojamiento cerca de la fecha y contratar un seguro que cubra catástrofe natural.</p>
          <p class="source-note">Datos sismológicos del Servicio Geológico de Estados Unidos (USGS) y de la BMKG indonesia; restablecimiento de aeropuerto y puerto según la Dirección General de Aviación Civil y el KSOP de Labuan Bajo; estado del parque según el Ministerio de Turismo y la agencia Antara.</p>
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg></span>
            <h3 class="panel-header-title">Visado y entrada</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label">VOA: 500.000 IDR</span>
            <span class="tag-label">Estancia: 30 días + prórroga</span>
            <span class="tag-label espigon">Tasa Bali: 150.000 IDR</span>
          </div>
          <div class="discrepancy-box">
            <span class="dx-label">Fuentes en desacuerdo</span>
            <p>Muchas webs de viajes afirman que España tiene entrada libre de visado durante 30 días en Indonesia. Sin embargo la normativa vigente más autorizada (Perpres 95/2024 sobre exención de visado) redujo esa lista de 169 a solo 16 países, casi todos del sudeste asiático, y España no figura en ella (confirmado en evisa.imigrasi.go.id). Conclusión práctica: como españoles hace falta un visado de llegada (VOA) o su versión electrónica (e-VOA). Conviene volver a comprobarlo poco antes del viaje por si cambia de nuevo.</p>
          </div>
          <p><strong>VOA / e-VOA:</strong> precio oficial de 500.000 IDR (unos 35 USD), visado de entrada única válido 90 días con estancia permitida de 30, prorrogable una vez por 30 días más (total 1.000.000 IDR y 60 días). Se solicita online en evisa.imigrasi.go.id o directamente a la llegada. Base legal: Reglamento PNBP nº45/2024, en vigor desde el 17 de diciembre de 2024.</p>
          <p><strong>Tarjeta electrónica de llegada (App All Indonesia):</strong> la Dirección General de Inmigración exige a todos los viajeros que accedan por Bali (Ngurah Rai · DPS), Yakarta (Soekarno-Hatta · CGK), Surabaya (Juanda) o el puerto de Batam completar la declaración unificada mediante la aplicación oficial gratuita <strong>All Indonesia</strong> (disponible en Google Play Store para Android y App Store para iPhone) o en el portal oficial <code>allindonesia.imigrasi.go.id</code>. Tal como destaca Condé Nast Traveler, este nuevo trámite digital unifica en un solo formulario y código QR inmigración, aduana electrónica (antiguo formulario ECD), sanidad y cuarentena. Se puede cumplimentar como máximo dentro de los <strong>3 días previos al vuelo</strong>. Aviso de fraude: utilizar únicamente dominios oficiales terminados en <code>.go.id</code>; existen plataformas comerciales fraudulentas que cobran por este trámite gratuito.</p>
          <p><strong>Tasa turística y directrices de civismo en Bali:</strong> 150.000 IDR (unos 8 a 9 euros) por persona, pago único oficial en el portal <code>lovebali.baliprov.go.id</code> (tarjeta o QRIS, guardando el comprobante digital). Condé Nast Traveler recuerda además que el gobierno provincial de Bali ha endurecido las directrices para visitantes internacionales: es obligatorio vestir con decoro y respeto (sarong cubriendo hombros y rodillas en templos y recintos sagrados), contratar guías con licencia oficial para excursiones naturales o culturales y respetar escrupulosamente las ceremonias religiosas y ofrendas cotidianas.</p>
          <p><strong>Overstay (exceder la estancia permitida):</strong> la multa es de 1.000.000 IDR por día y por persona, hasta un máximo de 60 días; superado ese margen ya no es una multa administrativa sino deportación y una posible prohibición de reentrada. Conviene llevar la cuenta exacta de los 30 días desde el sello de entrada, sobre todo teniendo en cuenta que el itinerario cruza varias veces de isla y de aeropuerto.</p>
          
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></span>
            <h3 class="panel-header-title">Salud</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label">Hepatitis A y B</span>
            <span class="tag-label">Dengue: sin vacuna</span>
            <span class="tag-label espigon">Seguro con rescate</span>
          </div>
          <p><strong>Obligatoria:</strong> ninguna vacuna es exigida por ley para viajar desde España, salvo la fiebre amarilla, y solo si en los 9 meses previos se ha estado en un país con riesgo de fiebre amarilla (no aplica viajando directo desde España). Sanidad Exterior España no publica una ficha específica de Indonesia, solo páginas genéricas por enfermedad, así que aquí se sigue el criterio combinado de CDC y TravelHealthPro.</p>
          <p><strong>Recomendadas (generales, toda la ruta):</strong> hepatitis A y B, fiebre tifoidea, y refuerzo de tétanos-difteria-tos ferina (Tdap) si hace más de 10 años de la última dosis. Fuentes suizas (centro de medicina del viajero de Zúrich) añaden el refuerzo de polio si hace más de 10 años y sugieren valorar sarampión-rubeola-parotiditis (triple vírica) si no hay dos dosis previas documentadas.</p>
          <p><strong>Recomendadas por zona:</strong></p>
          <p><strong>Java:</strong> riesgo de malaria bajo en las zonas urbanas y de templos que visitará la pareja (Yogyakarta, Borobudur, Prambanan); la encefalitis japonesa está presente en todo el país pero el riesgo práctico es bajo para una visita corta y urbana, por lo que no suele recomendarse la vacuna salvo estancia rural prolongada.</p>
          <p><strong>Bali (Sidemen y Munduk):</strong> riesgo de malaria bajo, similar a Java. La encefalitis japonesa sí conviene "considerarla" para quien pernocta en zonas rurales de arrozales como Sidemen o Munduk, sobre todo llegando en la cola de la temporada de lluvias.</p>
          <p><strong>Java oriental (Bromo e Ijen) y Nusa Penida:</strong> riesgo de malaria bajo, como en el resto de la ruta; basta con protegerse de las picaduras. El CDC emitió el 7 de agosto de 2026 una alerta de nivel 2 sobre Zika para quienes regresan de Bali. Para la subida al Ijen hace falta máscara de gas: los operadores la prestan.</p>
          <p><strong>Rabia:</strong> Indonesia tiene presencia de rabia, incluida Bali, con muchos perros y monos sueltos. En zonas rurales (Bromo, Ijen, Pemuteran, Nusa Penida) el suero antirrábico puede no estar en el hospital más cercano. Valorar la vacuna previa en el centro de vacunación internacional y no acercarse a animales.</p>
          <p><strong>Dengue:</strong> riesgo real y activo en toda Indonesia en 2026, incluyendo Bali y Java, con un repunte en el sur de Bali (Canggu, Legian, Sanur) entre mayo y junio de 2026. No hay vacuna recomendada para viajeros ocasionales, la prevención pasa por repelente con DEET, picaridina, IR3535 o eucalipto de limón.</p>
          <p><strong>Agua:</strong> el agua del grifo no es segura en ningún punto de la ruta. El agua embotellada es barata y está disponible en todas partes (3.000 a 5.000 IDR, 0,20 a 0,35 USD, por 600 ml); conviene revisar el precinto para evitar botellas rellenadas de forma fraudulenta.</p>
          <p><strong>Seguro de viaje:</strong> dado que el itinerario incluye subidas a volcanes activos (Bromo e Ijen) y snorkel en mar abierto con corrientes (Nusa Penida), conviene un seguro con cobertura de deportes de aventura. El producto "IATI Mochilero" aparece citado repetidamente como un buen encaje. Criterios mínimos: gastos médicos de 80.000 a 100.000 euros o más, repatriación o evacuación médica garantizada, asistencia sin pago adelantado, y teléfono 24 horas en español. Indonesia no exige seguro de viaje obligatorio a los turistas.</p>
          <p><strong>Hospitales de referencia:</strong> en Bali, BIMC Kuta, BIMC Nusa Dua y el Siloam Hospital de Bali/Denpasar (único con acreditación JCI en la isla), además de Bali International Hospital, Kasih Ibu, Prima Medika, Surya Husadha y el hospital público Sanglah/Ngoerah. En Yakarta, la red Siloam Hospitals e International SOS Yakarta. Número general de ambulancias: 118. Bali no es un centro médico de referencia como Bangkok o Singapur, los casos complejos se evacúan a Singapur.</p>
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><rect x="1" y="4" width="22" height="16" rx="2" ry="2"></rect><line x1="1" y1="10" x2="23" y2="10"></line></svg></span>
            <h3 class="panel-header-title">Dinero</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label espigon">100 a 200 USD/día en pareja</span>
            <span class="tag-label">Moneda: rupia indonesia (IDR)</span>
          </div>
          <p><strong>Tipo de cambio (referencia septiembre de 2026):</strong> 1 EUR ≈ 20.497 IDR (Banco Central Europeo, 3 de septiembre de 2026) y 1 USD ≈ 17.647 IDR (XE.com, 4 de septiembre de 2026). Es solo una referencia para hacer cuentas rápidas de cabeza, conviene comprobar el cambio real cerca de la fecha de salida porque la rupia se mueve con cierta frecuencia. Desde 2022 circula una serie de billetes rediseñada, pero los billetes antiguos siguen siendo de curso legal y se aceptan sin problema.</p>
          <p><strong>Declaración de efectivo:</strong> llevar más de 100.000.000 IDR (unos 4.900 EUR) en efectivo, en cualquier moneda, obliga a declararlo a la entrada o salida de Indonesia. Para el presupuesto de esta pareja no debería ser relevante, pero conviene tenerlo en cuenta si se decide llevar un colchón grande de efectivo para el buceo o el liveaboard.</p>
          <p><strong>QRIS y pago móvil:</strong> QRIS (el sistema de pago por QR omnipresente en Indonesia) tiene acuerdos bilaterales que permiten pagar con apps de Tailandia, Malasia, Singapur, Japón, Corea del Sur o China directamente desde el móvil del viajero. España y la eurozona no forman parte de ese acuerdo, así que para esta pareja QRIS no es una opción práctica: el plan realista sigue siendo efectivo más tarjeta.</p>
          <p><strong>Cajeros:</strong> es habitual pagar doble comisión (la del cajero indonesio más la del banco español). Conviene rechazar siempre la conversión a la moneda de origen (DCC) en el cajero, ya que aplica un recargo de entre el 3 y el 7%. BCA y Mandiri son las redes de cajeros más fiables. Los cajeros suelen entregar billetes de 100.000 IDR, que conviene cambiar por billetes pequeños en tiendas Indomaret o Alfamart.</p>
          <p><strong>Tarjetas:</strong> la aceptación crece en zonas turísticas pero el efectivo sigue siendo imprescindible en warungs, transporte local y pequeños vendedores. La normativa del Banco de Indonesia prohíbe a los comercios cobrar un recargo por pagar con tarjeta, así que se puede rechazar un intento de recargo del 2 o 3%. Conviene llevar siempre billetes pequeños (10.000, 20.000 y 50.000 IDR).</p>
          <p><strong>Propinas:</strong> no son obligatorias pero cada vez se esperan más en zonas turísticas. Muchos restaurantes ya incluyen un cargo de servicio del 10% (formato "++": precio más impuesto más servicio, conviene revisar la cuenta antes de añadir propina extra). Para un guía o conductor privado de día completo, 50.000 a 100.000 IDR se considera generoso; para un masajista, 20.000 a 50.000 IDR. En las cafeterías no suele haber cargo de servicio y la propina es informal.</p>
          <p><strong>Presupuesto:</strong> para una pareja, con un nivel medio-alto (buenas comidas, conductor privado, actividades diarias), la estimación es de 100 a 200 USD al día, sin contar alojamiento de gama alta, vuelos domésticos ni actividades concretas como el operador del Bromo y el Ijen o las barcas de snorkel.</p>
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><path d="M5 12.55a11 11 0 0 1 14.08 0"></path><path d="M1.42 9a16 16 0 0 1 21.16 0"></path><path d="M8.53 16.11a6 6 0 0 1 6.95 0"></path><line x1="12" y1="20" x2="12.01" y2="20"></line></svg></span>
            <h3 class="panel-header-title">Conectividad</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label espigon">eSIM con red Telkomsel</span>
          </div>
          <p>La red Telkomsel ofrece de forma consistente la mejor cobertura fuera de las zonas turísticas principales, incluidas las montañas del Bromo y el Ijen y Nusa Penida. Las eSIM que solo usan las redes Hutchison, Indosat o Tri flojean fuera de las ciudades.</p>
          <p>Alternativas recomendadas que sí usan la red Telkomsel: "Nomad eSIM" (válida hasta 45 días) y "voilà", citada específicamente para el salto entre islas porque Telkomsel capta señal donde otras fallan; "Jetpac" también aparece conectada a Telkomsel. Holafly ofrece datos "ilimitados" pero con un límite práctico en torno a 90 GB al mes y un precio más alto (unos 4 USD al día), solo interesante con un consumo de datos muy alto.</p>
          <p>Alternativa local: comprar una SIM o eSIM física de Telkomsel, XL Axiata o Indosat directamente en las tiendas oficiales del aeropuerto. Recomendación para este viaje, con tantos días en montaña y fuera de las ciudades: priorizar una eSIM con red Telkomsel (Nomad eSIM o similar) frente a una Airalo pura.</p>
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg></span>
            <h3 class="panel-header-title">Clima en las fechas del viaje</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label espigon">26 abril a 10 mayo 2027</span>
          </div>
          <p><strong>Java y Bali:</strong> máximas de 29 a 32 grados y mínimas de 22 a 24 en la costa y las llanuras. Finales de abril es la cola de la estación de lluvias y mayo ya es la transición a la seca: algún chaparrón por la tarde, pero cada vez menos.</p>
          <p><strong>Montaña:</strong> en los miradores del Bromo (más de 2.000 metros) y en la subida al Ijen de madrugada se baja a unos 5 a 10 grados. Hace falta forro polar, gorro y guantes ligeros. En Munduk las noches son frescas.</p>
          <p><strong>Mar:</strong> agua a unos 28 grados en Menjangan y Tulamben. En Nusa Penida el agua es más fría (puede bajar de 24 grados) y hay corrientes fuertes.</p>
          <p><strong>Conclusión:</strong> buena época, con la estación seca entrando y sin la gente de julio y agosto.</p>
        </div>

        <div class="clean-panel guide-card">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg></span>
            <h3 class="panel-header-title">Equipaje</h3>
          </div>
          <div class="guide-fact-row">
            <span class="tag-label">Protector solar reef-safe</span>
            <span class="tag-label espigon">Calzado cerrado para los volcanes</span>
          </div>
          <p><strong>Snorkel:</strong> no hay un veredicto definitivo entre traer o alquilar máscara y tubo, pero la práctica habitual en foros de buceo recomienda traer máscara y tubo propios por higiene y ajuste, ya que el estado del material de alquiler varía mucho en liveaboards y excursiones de un día. Las aletas sí se pueden alquilar sin problema para ahorrar peso.</p>
          <p><strong>Calzado:</strong> zapatilla de trekking o trail cerrada para el Bromo (arena volcánica suelta) y sobre todo para el Ijen (2 horas de subida de noche, y bajada al cráter por piedra suelta). Nunca chanclas. Para Sekumpul, calzado que se pueda mojar.</p>
          <p><strong>Sol y mosquitos:</strong> protector solar reef-safe (mineral, con óxido de zinc o dióxido de titanio, factor 50+) obligatorio para el snorkel, ya que el protector químico daña el coral; sombrero de ala ancha con cinta de sujeción para el viento en barco; repelente con DEET o picaridina para el dengue y, según la fuente, también para el riesgo de malaria en Flores.</p>
          <p><strong>Vestimenta en templos:</strong> Borobudur aplica el código de vestimenta de forma más estricta (hay que cubrir hombros y rodillas, se pueden alquilar sarongs en el propio recinto por 10.000 a 20.000 IDR); Prambanan es más relajado, solo recomienda una vestimenta discreta sin exigirla de forma estricta.</p>
          <p><strong>General:</strong> ropa ligera y transpirable de manga larga (protege del sol y de los mosquitos a la vez), una toalla pequeña o pañuelo para el sudor y el cuello, y una botella de agua reutilizable para rellenar con agua embotellada o filtrada y reducir el plástico.</p>
        </div>

        <div class="clean-panel guide-card guide-card-wide">
          <div class="guide-card-head">
            <span class="guide-card-icon"><svg viewBox="0 0 24 24"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg></span>
            <h3 class="panel-header-title">Embajada y consulado</h3>
          </div>
          <div class="two-panel-grid">
            <div>
              <p><strong>Embajada de España en Yakarta:</strong> Jl. Haji Agus Salim, 61, Yakarta Pusat, 10350. Teléfono +62-21 314 23 55; teléfono/fax alternativo +62-21 319 35 134; Sección Consular +62-21 319 25 996. Correo de la embajada emb.yakarta@maec.es; correo de la sección consular emb.yakarta.sc@maec.es. La sección consular de Yakarta tiene competencia sobre todo el territorio indonesio, incluyendo registro civil, trámites notariales y de pasaporte.</p>
            </div>
            <div>
              <p><strong>Consulado Honorario en Bali:</strong> cónsul honoraria Sra. Mila Tayeb, Kibarer Building, Jalan Petitenget 9-A, Kerobokan Kelod, Seminyak. Teléfono +62 811 389 8880 (horario de mañana, de lunes a viernes). Correos honorary.cspainbali@gmail.com y ch.bali@maec.es. Importante: tiene competencias limitadas, para registro civil, trámites notariales y de pasaporte hay que acudir a la sección consular de Yakarta.</p>
            </div>
          </div>
        </div>

        <div class="clean-panel guide-card guide-card-wide">
          <div class="guide-card-head">
            <h3 class="panel-header-title">Gastronomía que no os podéis perder</h3>
          </div>
          <p>Un pequeño mapa de sabores para ir sobre aviso, del gudeg dulce de Yogyakarta al lechón ceremonial balinés.</p>
          <div class="guide-photo-strip">
            <figure>
              <div class="photo-frame"><img src="{get_img("gudeg")}" alt="Gudeg, plato tradicional de Yogyakarta"></div>
              <figcaption><strong>Gudeg</strong> (Yogyakarta): guiso dulce de yaca joven cocinada a fuego lento con leche de coco.</figcaption>
            </figure>
            <figure>
              <div class="photo-frame"><img src="{get_img("babi_guling")}" alt="Babi guling, cerdo asado ceremonial balines"></div>
              <figcaption><strong>Babi guling</strong> (Bali): cerdo asado entero relleno de especias, plato ceremonial por excelencia.</figcaption>
            </figure>
            <figure>
              <div class="photo-frame"><img src="{get_img("nasi_campur")}" alt="Nasi campur, plato combinado balines"></div>
              <figcaption><strong>Nasi campur</strong> (Bali): arroz con una selección variada de guarniciones, ideal para probar de todo.</figcaption>
            </figure>
            <figure>
              <div class="photo-frame"><img src="{get_img("bebek_betutu")}" alt="Bebek betutu, pato especiado balines"></div>
              <figcaption><strong>Bebek betutu</strong> (Bali): pato envuelto en hoja de plátano y cocinado lentamente con especias.</figcaption>
            </figure>
            <figure>
              <div class="photo-frame"><img src="{get_img("sate_lilit")}" alt="Sate lilit, brochetas balinesas de pescado especiado"></div>
              <figcaption><strong>Sate lilit</strong> (Bali): pescado especiado enrollado sobre un tallo de citronela y asado.</figcaption>
            </figure>
            <figure>
              <div class="photo-frame"><img src="{get_img("kopi")}" alt="Mercado tradicional de cafe en Indonesia"></div>
              <figcaption><strong>Kopi</strong>: café indonesio de cultivo local, presente en toda la ruta.</figcaption>
            </figure>
          </div>
        </div>

        <div class="clean-panel guide-card guide-card-wide">
          <div class="guide-card-head">
            <h3 class="panel-header-title">Singapur: la tarde de la escala</h3>
          </div>
          <p><strong>Entrada:</strong> la SG Arrival Card es la tarjeta de llegada digital de Singapur. Se rellena gratis en la web oficial de inmigración (ica.gov.sg) en los 3 días antes de llegar, contando el de llegada. No hace falta si no se sale de la zona de tránsito.</p>
          <p><strong>Equipaje:</strong> consigna 24 horas en todas las terminales y en el Jewel. Por cada 24 horas, 11 dólares de Singapur por bulto de menos de 10 kilos y 16 si pesa más.</p>
          <p><strong>Moverse:</strong> taxi o Grab al centro, una media hora. El metro acepta la tarjeta del banco sin contacto y tarda algo más, con un transbordo. Para volver, la parada es Bayfront, junto a los jardines.</p>
          <p><strong>Horarios:</strong> Cloud Forest, de 9:00 a 21:00, última entrada a las 20:00. Garden Rhapsody, todos los días a las 19:45 y a las 20:45, gratis. Maxwell Food Centre: el puesto de arroz con pollo Tian Tian cierra los lunes y abre los domingos.</p>
          <p><strong>Prohibido:</strong> los cigarrillos electrónicos, con multa, aunque sea solo por llevarlos encima. En la calle, nada de fumar fuera de las zonas marcadas.</p>
          <p><strong>Si preferís no organizarlo:</strong> Changi ofrece tours gratis de 2 h 30 min para escalas de 5 h 30 min a 24 horas. Se reservan hasta 50 días antes y hay que quedarse en la zona de tránsito hasta que empiecen.</p>
          <div class="guide-photo-strip">
            <figure><div class="photo-frame"><img src="{get_img("g_sg_rice")}" alt="Arroz con pollo de Hainan"></div><figcaption><strong>Arroz con pollo</strong>: el plato nacional, en Maxwell Food Centre.</figcaption></figure>
            <figure><div class="photo-frame"><img src="{get_img("g_sg_cloud")}" alt="Cloud Forest"></div><figcaption><strong>Cloud Forest</strong>: la montaña de plantas bajo la cúpula.</figcaption></figure>
            <figure><div class="photo-frame"><img src="{get_img("sg_supertree")}" alt="Superárboles iluminados"></div><figcaption><strong>Supertree Grove</strong>: los superárboles, a las 19:45.</figcaption></figure>
          </div>
        </div>
      </div>
    </section>
  </div>

  <div class="app-screen-view" id="app-view-plan">
    <section class="section" id="plan">
      <div class="section-head">
        <span class="section-tag">Que no se nos olvide nada</span>
        <h2>Plan: lo que hay que hacer y cuándo</h2>
        <p>Marcad lo que vayáis haciendo. Los checks y vuestra lista se guardan en GitHub y los veis los dos, en el móvil y en el ordenador.</p>
      </div>
      <div class="pl-sync" id="sync"><i id="syncDot"></i><span id="syncTxt">Comprobando…</span></div>
      <div class="pl-prox" id="prox"></div>
      <h3 class="pl-h">Calendario de compra y trámites</h3>
      <ul class="pl-check" id="checklist"><li><button type="button" class="ck" data-k="c:pasaporte-en-regla" aria-label="Marcar como hecho">✓</button><span class="when">Ya</span><div><strong>Pasaporte en regla</strong><p>Válido al menos 6 meses desde la llegada (hasta finales de octubre de 2027) y con dos páginas libres. Si alguno caduca antes, renovarlo ya.</p></div></li><li><button type="button" class="ck" data-k="c:comprar-el-vuelo-largo" aria-label="Marcar como hecho">✓</button><span class="when">Ya</span><div><strong>Comprar el vuelo largo</strong><p>Comprado: Barcelona a Yakarta el 26 de abril y Bali a Barcelona el 9 de mayo, por Singapur.</p></div></li><li><button type="button" class="ck" data-k="c:datos-del-billete" aria-label="Marcar como hecho">✓</button><span class="when">Ya</span><div><strong>Apuntar los datos del billete</strong><p>Localizador, precio y equipaje incluido, en Reservas y presupuesto. Elegid también los asientos.</p></div></li><li><button type="button" class="ck" data-k="c:reservar-hoteles-con-cancelacion-gratuit" aria-label="Marcar como hecho">✓</button><span class="when">Ya</span><div><strong>Reservar hoteles con cancelación gratuita</strong><p>Ocho en la opción 1 o nueve en la opción 2, con cancelación gratis, para bloquear precio. El 1 de mayo es festivo y el Bromo se llena.</p></div></li><li><button type="button" class="ck" data-k="c:seguro-de-viaje" aria-label="Marcar como hecho">✓</button><span class="when">Ya</span><div><strong>Seguro de viaje</strong><p>Con asistencia médica y evacuación, y que cubra snorkel y senderismo en volcanes. Guardar el teléfono de asistencia en los dos móviles.</p></div></li><li><button type="button" class="ck" data-k="c:cita-en-vacunacion-internacional" aria-label="Marcar como hecho">✓</button><span class="when">15 de enero</span><div><strong>Cita en vacunación internacional</strong><p>En Sanidad Exterior de Zaragoza, de 4 a 8 semanas antes. Hepatitis A, tétanos y fiebre tifoidea; preguntar por la rabia por los monos de templos y bosques.</p></div></li><li><button type="button" class="ck" data-k="c:operador-para-bromo-y-cruce-a-bali" aria-label="Marcar como hecho">✓</button><span class="when">1 de febrero</span><div><strong>Operador para Bromo y cruce a Bali</strong><p>Un solo operador para el coche desde Surabaya, el jeep del amanecer y el traslado al ferry (y el Ijen en la opción 2). Reservar pronto por el festivo del 1 de mayo.</p></div></li><li><button type="button" class="ck" data-k="c:vuelo-interno-yakarta-a-yogyakarta" aria-label="Marcar como hecho">✓</button><span class="when">1 de febrero</span><div><strong>Vuelo interno Yakarta a Yogyakarta</strong><p>27 de abril, a partir de las 16:30: el vuelo largo aterriza a las 13:25. Garuda, Batik o Citilink.</p></div></li><li><button type="button" class="ck" data-k="c:entradas-de-borobudur-con-subida-al-temp" aria-label="Marcar como hecho">✓</button><span class="when">1 de marzo</span><div><strong>Entradas de Borobudur con subida al templo</strong><p>Para el 28 de abril, primer turno (8:30). La subida tiene cupo diario y se reserva en la web oficial de Borobudur. Incluye guía y sandalias upanat.</p></div></li><li><button type="button" class="ck" data-k="c:trenes-zaragoza-barcelona" aria-label="Marcar como hecho">✓</button><span class="when">1 de marzo</span><div><strong>Trenes Zaragoza a Barcelona, ida y vuelta</strong><p>Ida el 26 de abril, llegando a Sants antes de las 9:45. Vuelta el 10 de mayo a partir de las 9:30. Si no hay tren tan temprano, hotel en Barcelona el domingo 25. Mirad cuándo abre la venta.</p></div></li><li><button type="button" class="ck" data-k="c:tren-sancaka-yogyakarta-a-surabaya" aria-label="Marcar como hecho">✓</button><span class="when">16 de marzo</span><div><strong>Tren Sancaka Yogyakarta a Surabaya</strong><p>30 de abril, el de las 6:35, que llega a las 10:35. KAI abre la venta 45 días antes: el 16 de marzo, por la app KAI Access.</p></div></li><li><button type="button" class="ck" data-k="c:ballet-ramayana-del-28-de-abril" aria-label="Marcar como hecho">✓</button><span class="when">1 de abril</span><div><strong>Ballet Ramayana del 28 de abril</strong><p>En el teatro Purawisata de Yogyakarta. Reservar online y mirar la hora: unas webs dicen 19:30 y otras 20:00.</p></div></li><li><button type="button" class="ck" data-k="c:entradas-del-bromo" aria-label="Marcar como hecho">✓</button><span class="when">1 de abril</span><div><strong>Entradas del Bromo</strong><p>Solo online y con cupo diario, en bromotenggersemeru.id. Es para el 1 de mayo, festivo. Suele comprarlas el operador: confirmadlo.</p></div></li><li><button type="button" class="ck" data-k="c:barcos-rapidos-de-nusa-penida-y-lembonga" aria-label="Marcar como hecho">✓</button><span class="when">1 de abril</span><div><strong>Barcos rápidos de las islas</strong><p>Opción 1: Kusamba a Penida el 6 de mayo, a Lembongan esa tarde y a Sanur el 8 hacia las 15:00. Opción 2: Kusamba a Penida el 7 y a Sanur el 8 hacia las 16:00. Reservad también conductor en Penida.</p></div></li><li><button type="button" class="ck" data-k="c:coche-al-aeropuerto-del-9-de-mayo" aria-label="Marcar como hecho">✓</button><span class="when">1 de abril</span><div><strong>Coche al aeropuerto de Bali el 9 de mayo</strong><p>Pedidlo al hotel de Sanur para las 7:00: el vuelo sale a las 10:05.</p></div></li><li><button type="button" class="ck" data-k="c:entradas-del-cloud-forest" aria-label="Marcar como hecho">✓</button><span class="when">1 de abril</span><div><strong>Entradas del Cloud Forest en Singapur</strong><p>Para el 9 de mayo, hacia las 17:15, en la web oficial de Gardens by the Bay.</p></div></li><li><button type="button" class="ck" data-k="c:visado-a-la-llegada-electronico-e-voa" aria-label="Marcar como hecho">✓</button><span class="when">10 de abril</span><div><strong>Visado a la llegada electrónico (e-VOA)</strong><p>En la web oficial de inmigración de Indonesia (evisa.imigrasi.go.id), unos 500.000 rupias por persona, válido 30 días. Imprimirlo.</p></div></li><li><button type="button" class="ck" data-k="c:tasa-turistica-de-bali" aria-label="Marcar como hecho">✓</button><span class="when">10 de abril</span><div><strong>Tasa turística de Bali</strong><p>150.000 rupias por persona en la web oficial Love Bali. Se enseña el QR al llegar a Bali.</p></div></li><li><button type="button" class="ck" data-k="c:esim-y-apps" aria-label="Marcar como hecho">✓</button><span class="when">15 de abril</span><div><strong>eSIM y apps</strong><p>eSIM de Telkomsel (la de mejor cobertura en Java y las islas), Grab y Gojek para coches, mapas sin conexión de Java y Bali, y KAI Access.</p></div></li><li><button type="button" class="ck" data-k="c:estado-de-los-volcanes" aria-label="Marcar como hecho">✓</button><span class="when">23 de abril</span><div><strong>Mirar el estado de los volcanes</strong><p>Hoy el Bromo no deja acercarse a menos de 1 km del cráter y el Merapi está en nivel 3 de 4. Comprobadlo en magma.esdm.go.id y con el operador.</p></div></li><li><button type="button" class="ck" data-k="c:dinero" aria-label="Marcar como hecho">✓</button><span class="when">15 de abril</span><div><strong>Dinero</strong><p>Tarjeta sin comisión de cambio para cada uno y otra de reserva. Avisar al banco de fechas y destino. Algo de efectivo en rupias para las islas.</p></div></li><li><button type="button" class="ck" data-k="c:declaracion-de-llegada-all-indonesia" aria-label="Marcar como hecho">✓</button><span class="when">24 de abril</span><div><strong>Declaración de llegada (All Indonesia)</strong><p>Formulario de aduanas y salud en la web o app oficial All Indonesia, en los 3 días antes de llegar. Guardar el QR.</p></div></li><li><button type="button" class="ck" data-k="c:papeles-en-el-movil-y-en-papel" aria-label="Marcar como hecho">✓</button><span class="when">Antes de salir</span><div><strong>Papeles en el móvil y en papel</strong><p>Pasaportes, e-VOA, seguro, vuelos, hoteles y tren. Copia en la nube y una impresa.</p></div></li><li><button type="button" class="ck" data-k="c:botiquin-y-equipo" aria-label="Marcar como hecho">✓</button><span class="when">Antes de salir</span><div><strong>Botiquín y equipo</strong><p>Repelente con DEET, crema solar respetuosa con el coral, antidiarreico, sales, frontal para el Bromo, chaqueta para los 2.000 metros y escarpines.</p></div></li><li><button type="button" class="ck" data-k="c:tarjeta-de-entrada-a-singapur" aria-label="Marcar como hecho">✓</button><span class="when">7 de mayo</span><div><strong>Tarjeta de entrada a Singapur (SG Arrival Card)</strong><p>Gratis, en ica.gov.sg. Se puede rellenar desde el 7 de mayo y hace falta para salir del aeropuerto en la escala.</p></div></li></ul>
      <h3 class="pl-h">Vuestra lista</h3>
      <p class="pl-lede">Lo que se os ocurra y no esté arriba.</p>
      <form class="pl-form" id="pform"><input id="ptexto" placeholder="Añadir algo por hacer" required><button type="submit">Añadir</button></form>
      <ul class="pl-check" id="plist"></ul>
      <h3 class="pl-h">Plan antijetlag</h3>
      <ul class="pl-check pl-static">
        <li><span class="when">Días antes</span><div><strong>Adelantar el reloj</strong><p>Java va 5 horas por delante de España en abril y Bali, 6. Acostarse y levantarse una hora antes cada día la última semana.</p></div></li>
        <li><span class="when">Al embarcar</span><div><strong>Reloj y móvil en hora de Singapur</strong><p>El vuelo sale a las 12:50, que allí son las 18:50. Cenar pronto y dormir en la segunda mitad: se llega a las 8:10 de la mañana.</p></div></li>
        <li><span class="when">27 de abril</span><div><strong>Nada de siesta al llegar</strong><p>Luz de tarde y a la cama a una hora normal. El 28 lo único con hora fija es Borobudur, a las 8:30.</p></div></li>
        <li><span class="when">La vuelta</span><div><strong>Dormir en el avión</strong><p>Sale de Singapur a las 23:35 y llega a Barcelona a las 6:55 del 10 de mayo. Luz de mañana, siesta corta como mucho y a la cama a las 22:30.</p></div></li>
      </ul>
      <details class="pl-cfg"><summary>Guardar para los dos</summary>
        <p>La forma fácil es la app: quien organiza pega una vez su clave de GitHub en <a href="app/#plan">la app</a> y desde allí comparte el enlace de invitación. Quien lo abre queda conectado sin cuenta ni contraseña, en la app y en esta web.</p>
        <ol>
          <li>Clave: en GitHub, Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.</li>
          <li>Repository access: Only select repositories, y elegid solo <b>indonesia-2027-datos</b>. Permissions: Contents, <b>Read and write</b>. Caducidad: hasta después del viaje.</li>
        </ol>
        <div class="pl-row"><input id="tokIn" type="password" placeholder="Clave de GitHub (github_pat_…)" autocomplete="off"><input id="quienIn" placeholder="Vuestro nombre (opcional)"></div>
        <div class="pl-row"><button type="button" id="tokSave">Guardar clave</button><button type="button" class="ghost" id="tokDel">Olvidar clave</button></div>
      </details>
    </section>
  </div>
</main>

<!-- =======================================================
     BARRA DE NAVEGACION INFERIOR FIJA TIPO APP (SOLO EN MOVIL)
     ======================================================= -->
<nav class="bottomnav" aria-label="Navegación móvil de la app">
  <button class="bn-item active" id="bn-ruta" onclick="switchMobileTab('app-view-ruta', this)">
    <svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
    <span>Ruta</span>
  </button>
  
  <button class="bn-item" id="bn-mapa" onclick="switchMobileTab('app-view-mapa', this)">
    <svg viewBox="0 0 24 24"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"></polygon><line x1="8" y1="2" x2="8" y2="18"></line><line x1="16" y1="6" x2="16" y2="22"></line></svg>
    <span>Mapa</span>
  </button>

  <button class="bn-item" id="bn-hoteles" onclick="switchMobileTab('app-view-hoteles', this)">
    <svg viewBox="0 0 24 24"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>
    <span>Hoteles</span>
  </button>

  <button class="bn-item" id="bn-vuelos" onclick="switchMobileTab('app-view-vuelos', this)">
    <svg viewBox="0 0 24 24"><path d="M22 2L11 13"></path><polygon points="22 2 15 22 11 13 2 9 22 2"></polygon></svg>
    <span>Vuelos</span>
  </button>

  <button class="bn-item" id="bn-criterio" onclick="switchMobileTab('app-view-criterio', this)">
    <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
    <span>Criterio</span>
  </button>

  <button class="bn-item" id="bn-historia" onclick="switchMobileTab('app-view-historia', this)">
    <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"></circle><polyline points="12 7 12 12 16 14"></polyline></svg>
    <span>Historia</span>
  </button>

  <button class="bn-item" id="bn-guia" onclick="switchMobileTab('app-view-guia', this)">
    <svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>
    <span>Guía</span>
  </button>

  <button class="bn-item" id="bn-plan" onclick="switchMobileTab('app-view-plan', this)">
    <svg viewBox="0 0 24 24"><polyline points="9 11 12 14 22 4"></polyline><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path></svg>
    <span>Plan</span>
  </button>
</nav>

<footer class="clean-footer">
  Indonesia 2027 · Cuaderno del viaje · Viaje en pareja de Álvaro (Zaragoza) · 26 de abril al 10 de mayo de 2027<br>
  Fotos de Wikimedia Commons y de las fichas de Booking, uso personal · <a href="app/">Abrir la app</a>
</footer>

<script>
// ==========================================
// CONFIGURACION CARTOGRAFICA Y DE TRAMOS
// ==========================================
const MAP_CONFIG = {{
  nodes: {{
    es:      {{ name: "", x: 33,  y: 48,   labelPos: "right" }},
    sin:     {{ name: "", x: 240, y: 48,   labelPos: "right" }},
    cgk:     {{ name: "Yakarta",          x: 116, y: 82,   labelPos: "right" }},
    yia:     {{ name: "Borobudur / Yogya",x: 339, y: 267,  labelPos: "bottom" }},
    dps:     {{ name: "Bali (Denpasar)",  x: 643, y: 378,  labelPos: "bottom" }},
    sidemen: {{ name: "Valle de Sidemen", x: 661, y: 348,  labelPos: "right" }},
    munduk:  {{ name: "Munduk", x: 636, y: 323,  labelPos: "right" }},
    lbj:     {{ name: "Labuan Bajo",      x: 942, y: 349,  labelPos: "right" }},
    komodo:  {{ name: "Komodo / Padar",   x: 922, y: 368,  labelPos: "bottom" }},
    resort:  {{ name: "Resort Espigón",   x: 931, y: 352,  labelPos: "top" }},
    bromo:   {{ name: "Volcán Bromo",     x: 503, y: 282,  labelPos: "top" }},
    ijen:    {{ name: "Ijen",  x: 585, y: 293,  labelPos: "bottom" }},
    pemuteran: {{ name: "Pemuteran", x: 611, y: 302, labelPos: "top" }},
    penida:  {{ name: "Nusa Penida",      x: 668, y: 373,  labelPos: "right" }},
    lembongan: {{ name: "Lembongan", x: 655, y: 367, labelPos: "left" }}
  }},
  rutas: {{
    'opcion-a': {{
      nombre: "Ruta A: Con Java",
      dias: [
        {{ d: 1,  node: "es",      desc: "Zaragoza Delicias a MAD/BCN y vuelo internacional", legIdx: 0 }},
        {{ d: 2,  node: "yia",     desc: "Llegada a Yakarta y salto a Borobudur (Java)",       legIdx: 1 }},
        {{ d: 3,  node: "yia",     desc: "Amanecer en Borobudur y atardecer en Prambanan",    legIdx: 1 }},
        {{ d: 4,  node: "lbj",     desc: "Vuelo a Bali y conexión a Labuan Bajo (Flores)",    legIdx: 2 }},
        {{ d: 5,  node: "komodo",  desc: "Embarque en Phinisi: Isla Kelor y dragones Rinca",   legIdx: 3 }},
        {{ d: 6,  node: "komodo",  desc: "Amanecer en Isla Padar y snorkel en Pink Beach",    legIdx: 4 }},
        {{ d: 7,  node: "komodo",  desc: "Mantas gigantes en Manta Point y Taka Makassar",    legIdx: 5 }},
        {{ d: 8,  node: "resort",  desc: "Tortugas en Siaba y única noche en el espigón",     legIdx: 6 }},
        {{ d: 9,  node: "sidemen", desc: "Último baño, vuelo a Bali y Valle de Sidemen",      legIdx: 7 }},
        {{ d: 10, node: "sidemen", desc: "Arrozales al amanecer, telares y arak de palma",    legIdx: 8 }},
        {{ d: 11, node: "sidemen", desc: "Pura Kehen, Gunung Kawi y purificación sagrada",    legIdx: 8 }},
        {{ d: 12, node: "sidemen", desc: "Pecio del Liberty en Tulamben y Tirta Gangga",      legIdx: 8 }},
        {{ d: 13, node: "dps",     desc: "Iseh, los pintores del valle y salida al aeropuerto", legIdx: 9 }},
        {{ d: 14, node: "es",      desc: "Llegada a España y AVE directo a Zaragoza Delicias", legIdx: 10 }}
      ],
      legs: [
        {{ id: "l-a-1", from: "es",      to: "cgk",     tipo: "avion",  d: "M 80 40 Q 95 60 116 82" }},
        {{ id: "l-a-2", from: "cgk",     to: "yia",     tipo: "avion",  d: "M 116 82 Q 220 170 339 267" }},
        {{ id: "l-a-3", from: "yia",     to: "lbj",     tipo: "avion",  d: "M 339 267 Q 640 280 942 349" }},
        {{ id: "l-a-4", from: "lbj",     to: "komodo",  tipo: "barco",  d: "M 942 349 Q 935 362 922 368" }},
        {{ id: "l-a-5", from: "komodo",  to: "komodo",  tipo: "barco",  d: "M 922 368 Q 918 380 922 368" }},
        {{ id: "l-a-6", from: "komodo",  to: "komodo",  tipo: "barco",  d: "M 922 368 Q 926 360 922 368" }},
        {{ id: "l-a-7", from: "komodo",  to: "resort",  tipo: "barco",  d: "M 922 368 Q 928 358 931 352" }},
        {{ id: "l-a-8", from: "resort",  to: "sidemen", tipo: "avion",  d: "M 931 352 Q 800 320 661 348" }},
        {{ id: "l-a-9", from: "sidemen", to: "sidemen", tipo: "tierra", d: "M 661 348 Q 668 340 661 348" }},
        {{ id: "l-a-10",from: "sidemen", to: "dps",     tipo: "tierra", d: "M 661 348 Q 652 365 643 378" }},
        {{ id: "l-a-11",from: "dps",     to: "es",      tipo: "avion",  d: "M 643 378 Q 360 140 80 40" }}
      ]
    }},
    'opcion-b': {{
      nombre: "Ruta B: Sin Java",
      dias: [
        {{ d: 1,  node: "es",      desc: "Zaragoza Delicias a BCN/MAD y vuelo directo a Bali", legIdx: 0 }},
        {{ d: 2,  node: "sidemen", desc: "Aterrizaje en Bali y traslado directo a Sidemen",    legIdx: 0 }},
        {{ d: 3,  node: "sidemen", desc: "Arrozales al amanecer, telares y arak de palma",     legIdx: 1 }},
        {{ d: 4,  node: "sidemen", desc: "Santuarios de Gunung Kawi y purificación sagrada",   legIdx: 1 }},
        {{ d: 5,  node: "sidemen", desc: "Pecio del Liberty en Tulamben y Tirta Gangga",       legIdx: 1 }},
        {{ d: 6,  node: "komodo",  desc: "Vuelo a Labuan Bajo y embarque en barco Phinisi",    legIdx: 2 }},
        {{ d: 7,  node: "komodo",  desc: "Amanecer en Isla Padar y snorkel en Pink Beach",     legIdx: 3 }},
        {{ d: 8,  node: "komodo",  desc: "Dragones en Loh Liang, mantas y Taka Makassar",      legIdx: 4 }},
        {{ d: 9,  node: "resort",  desc: "Tortugas en Siaba y única noche en el espigón",      legIdx: 5 }},
        {{ d: 10, node: "munduk",  desc: "Vuelo a Bali y ascenso a las montañas de Munduk",    legIdx: 6 }},
        {{ d: 11, node: "munduk",  desc: "Cascadas de Banyumala y canoa en Lago Tamblingan",   legIdx: 7 }},
        {{ d: 12, node: "munduk",  desc: "Trek al valle de cascadas de Sekumpul",              legIdx: 7 }},
        {{ d: 13, node: "dps",     desc: "Ulun Danu Beratan, Jatiluwih y salida al aeropuerto", legIdx: 8 }},
        {{ d: 14, node: "es",      desc: "Llegada a España y AVE directo a Zaragoza Delicias", legIdx: 9 }}
      ],
      legs: [
        {{ id: "l-b-1", from: "es",      to: "sidemen", tipo: "avion",  d: "M 80 40 Q 360 140 661 348" }},
        {{ id: "l-b-2", from: "sidemen", to: "sidemen", tipo: "tierra", d: "M 661 348 Q 670 340 661 348" }},
        {{ id: "l-b-3", from: "sidemen", to: "komodo",  tipo: "avion",  d: "M 661 348 Q 800 320 922 368" }},
        {{ id: "l-b-4", from: "komodo",  to: "komodo",  tipo: "barco",  d: "M 922 368 Q 918 380 922 368" }},
        {{ id: "l-b-5", from: "komodo",  to: "komodo",  tipo: "barco",  d: "M 922 368 Q 926 360 922 368" }},
        {{ id: "l-b-6", from: "komodo",  to: "resort",  tipo: "barco",  d: "M 922 368 Q 928 358 931 352" }},
        {{ id: "l-b-7", from: "resort",  to: "munduk",  tipo: "avion",  d: "M 931 352 Q 780 310 636 323" }},
        {{ id: "l-b-8", from: "munduk",  to: "munduk",  tipo: "tierra", d: "M 636 323 Q 630 315 636 323" }},
        {{ id: "l-b-9", from: "munduk",  to: "dps",     tipo: "tierra", d: "M 636 323 Q 640 350 643 378" }},
        {{ id: "l-b-10",from: "dps",     to: "es",      tipo: "avion",  d: "M 643 378 Q 360 140 80 40" }}
      ]
    }},
    'opcion-d': {{
      nombre: "Dos volcanes y playa",
      dias: [
        {{ d: 1, node: "es", desc: "Tren a Barcelona y vuelo a Singapur", legIdx: 0 }},
        {{ d: 2, node: "yia", desc: "Escala en Singapur y llegada a Java", legIdx: 2 }},
        {{ d: 3, node: "yia", desc: "Borobudur y Prambanan", legIdx: 2 }},
        {{ d: 4, node: "yia", desc: "Merapi y Yogyakarta", legIdx: 2 }},
        {{ d: 5, node: "bromo", desc: "Tren al Bromo", legIdx: 3 }},
        {{ d: 6, node: "pemuteran", desc: "Bromo y cruce a Bali", legIdx: 4 }},
        {{ d: 7, node: "pemuteran", desc: "Snorkel en Menjangan", legIdx: 4 }},
        {{ d: 8, node: "munduk", desc: "Munduk y Banyumala", legIdx: 5 }},
        {{ d: 9, node: "sidemen", desc: "Sekumpul y Sidemen", legIdx: 6 }},
        {{ d: 10, node: "sidemen", desc: "Pecio del Liberty y Sidemen", legIdx: 6 }},
        {{ d: 11, node: "lembongan", desc: "Nusa Penida y Lembongan", legIdx: 8 }},
        {{ d: 12, node: "lembongan", desc: "Mantas y playas de Lembongan", legIdx: 8 }},
        {{ d: 13, node: "dps", desc: "Playas de Lembongan y Sanur", legIdx: 9 }},
        {{ d: 14, node: "sin", desc: "Escala en Singapur", legIdx: 10 }},
        {{ d: 15, node: "es", desc: "Llegada a Zaragoza", legIdx: 11 }}
      ],
      legs: [
        {{ id: "l-d-0", from: "es", to: "sin", tipo: "avion", d: "M 165 42 Q 193 32 222 42" }},
        {{ id: "l-d-1", from: "sin", to: "cgk", tipo: "avion", d: "M 240 72 Q 180 96 116 82" }},
        {{ id: "l-d-2", from: "cgk", to: "yia", tipo: "avion", d: "M 116 82 Q 220 170 339 267" }},
        {{ id: "l-d-3", from: "yia", to: "bromo", tipo: "tierra", d: "M 339 267 Q 420 262 503 282" }},
        {{ id: "l-d-4", from: "bromo", to: "pemuteran", tipo: "tierra", d: "M 503 282 Q 560 278 611 302" }},
        {{ id: "l-d-5", from: "pemuteran", to: "munduk", tipo: "tierra", d: "M 611 302 Q 625 308 636 323" }},
        {{ id: "l-d-6", from: "munduk", to: "sidemen", tipo: "tierra", d: "M 636 323 Q 652 330 661 348" }},
        {{ id: "l-d-7", from: "sidemen", to: "penida", tipo: "barco", d: "M 661 348 Q 674 360 668 373" }},
        {{ id: "l-d-8", from: "penida", to: "lembongan", tipo: "barco", d: "M 668 373 Q 662 374 655 367" }},
        {{ id: "l-d-9", from: "lembongan", to: "dps", tipo: "barco", d: "M 655 367 Q 648 376 643 378" }},
        {{ id: "l-d-s", from: "dps", to: "sin", tipo: "avion", d: "M 643 378 Q 530 130 340 54" }},
        {{ id: "l-d-v", from: "sin", to: "es", tipo: "avion", d: "M 222 56 Q 193 66 165 56" }}
      ]
    }},
    'opcion-c': {{
      nombre: "Tres volcanes",
      dias: [
        {{ d: 1, node: "es", desc: "Tren a Barcelona y vuelo a Singapur", legIdx: 0 }},
        {{ d: 2, node: "yia", desc: "Escala en Singapur y llegada a Java", legIdx: 2 }},
        {{ d: 3, node: "yia", desc: "Borobudur y Prambanan", legIdx: 2 }},
        {{ d: 4, node: "yia", desc: "Merapi y Yogyakarta", legIdx: 2 }},
        {{ d: 5, node: "bromo", desc: "Tren al Bromo", legIdx: 3 }},
        {{ d: 6, node: "ijen", desc: "Amanecer en el Bromo", legIdx: 4 }},
        {{ d: 7, node: "pemuteran", desc: "Ijen y ferry a Bali", legIdx: 5 }},
        {{ d: 8, node: "pemuteran", desc: "Snorkel en Menjangan", legIdx: 5 }},
        {{ d: 9, node: "munduk", desc: "Munduk y Banyumala", legIdx: 6 }},
        {{ d: 10, node: "sidemen", desc: "Sekumpul y Sidemen", legIdx: 7 }},
        {{ d: 11, node: "sidemen", desc: "Pecio del Liberty y Sidemen", legIdx: 7 }},
        {{ d: 12, node: "penida", desc: "Nusa Penida", legIdx: 8 }},
        {{ d: 13, node: "dps", desc: "Mantas y última noche en Sanur", legIdx: 9 }},
        {{ d: 14, node: "sin", desc: "Escala en Singapur", legIdx: 10 }},
        {{ d: 15, node: "es", desc: "Llegada a Zaragoza", legIdx: 11 }}
      ],
      legs: [
        {{ id: "l-c-0", from: "es", to: "sin", tipo: "avion", d: "M 165 42 Q 193 32 222 42" }},
        {{ id: "l-c-1", from: "sin", to: "cgk", tipo: "avion", d: "M 240 72 Q 180 96 116 82" }},
        {{ id: "l-c-2", from: "cgk", to: "yia", tipo: "avion", d: "M 116 82 Q 220 170 339 267" }},
        {{ id: "l-c-3", from: "yia", to: "bromo", tipo: "tierra", d: "M 339 267 Q 420 262 503 282" }},
        {{ id: "l-c-3b", from: "bromo", to: "ijen", tipo: "tierra", d: "M 503 282 Q 545 280 585 293" }},
        {{ id: "l-c-3c", from: "ijen", to: "pemuteran", tipo: "barco", d: "M 585 293 Q 598 292 611 302" }},
        {{ id: "l-c-4", from: "pemuteran", to: "munduk", tipo: "tierra", d: "M 611 302 Q 625 308 636 323" }},
        {{ id: "l-c-5", from: "munduk", to: "sidemen", tipo: "tierra", d: "M 636 323 Q 652 330 661 348" }},
        {{ id: "l-c-6", from: "sidemen", to: "penida", tipo: "barco", d: "M 661 348 Q 674 360 668 373" }},
        {{ id: "l-c-7", from: "penida", to: "dps", tipo: "barco", d: "M 668 373 Q 655 382 643 378" }},
        {{ id: "l-c-s", from: "dps", to: "sin", tipo: "avion", d: "M 643 378 Q 530 130 340 54" }},
        {{ id: "l-c-v", from: "sin", to: "es", tipo: "avion", d: "M 222 56 Q 193 66 165 56" }}
      ]
    }}
  }}
}};

function abrirFoto(fig) {{
  const v = document.getElementById('visorFoto');
  const img = fig.querySelector('img');
  v.querySelector('img').src = img.src;
  v.querySelector('p').textContent = img.alt;
  v.classList.add('abierto');
}}
document.addEventListener('keydown', e => {{ if (e.key === 'Escape') document.getElementById('visorFoto').classList.remove('abierto'); }});
let rutaActiva = 'opcion-d';
let diaSeleccionado = 1;
let modoManual = false;
let timeoutManual = null;

// Inicializacion del mapa y componentes
function initMap() {{
  renderDayScrubber();
  renderMapRoute();
  setMapDay(1, false);
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}}

function renderDayScrubber() {{
  const container = document.getElementById('dayScrubber');
  if (!container) return;
  container.innerHTML = '';
  const dias = MAP_CONFIG.rutas[rutaActiva].dias;

  dias.forEach(d => {{
    const btn = document.createElement('button');
    btn.className = 'scrub-btn' + (d.d === diaSeleccionado ? ' active' : '');
    btn.textContent = 'D' + d.d;
    btn.onclick = (e) => {{
      e.stopPropagation();
      modoManual = true;
      clearTimeout(timeoutManual);
      timeoutManual = setTimeout(() => {{ modoManual = false; }}, 1200);
      setMapDay(d.d, true);
    }};
    container.appendChild(btn);
  }});
}}

function renderMapRoute() {{
  const ruta = MAP_CONFIG.rutas[rutaActiva];
  const legsGroup = document.getElementById('mapLegsGroup');
  const nodesGroup = document.getElementById('mapNodesGroup');

  if (!legsGroup || !nodesGroup) return;
  legsGroup.innerHTML = '';
  nodesGroup.innerHTML = '';

  // Dibujar tramos
  ruta.legs.forEach((leg, idx) => {{
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    path.setAttribute('id', leg.id);
    path.setAttribute('class', 'map-leg ' + leg.tipo);
    path.setAttribute('data-idx', idx);
    path.setAttribute('d', leg.d);
    legsGroup.appendChild(path);
  }});

  // Dibujar nodos
  const usados = new Set(ruta.legs.flatMap(l => [l.from, l.to]));
  Object.keys(MAP_CONFIG.nodes).filter(k => usados.has(k)).forEach(nodeKey => {{
    const node = MAP_CONFIG.nodes[nodeKey];
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    g.setAttribute('class', 'map-node');
    g.setAttribute('id', 'node-' + nodeKey);
    g.setAttribute('transform', `translate(${{node.x}}, ${{node.y}})`);

    // Zona tactil amplia
    const hit = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    hit.setAttribute('class', 'hit');
    hit.setAttribute('r', '18');
    g.appendChild(hit);

    // Pin visible
    const pin = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    pin.setAttribute('class', 'pin');
    pin.setAttribute('r', '5.5');
    g.appendChild(pin);

    // Etiqueta de texto
    const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
    let dx = 8, dy = 4;
    let anchor = 'start';
    if (node.labelPos === 'bottom') {{ dx = 0; dy = 16; anchor = 'middle'; }}
    else if (node.labelPos === 'top') {{ dx = 0; dy = -10; anchor = 'middle'; }}
    else if (node.labelPos === 'left') {{ dx = -8; dy = 4; anchor = 'end'; }}

    text.setAttribute('x', dx);
    text.setAttribute('y', dy);
    text.setAttribute('text-anchor', anchor);
    text.textContent = node.name;
    g.appendChild(text);

    // Clic en nodo salta al dia de llegada
    g.onclick = () => {{
      const foundDay = ruta.dias.find(item => item.node === nodeKey);
      if (foundDay) {{
        modoManual = true;
        clearTimeout(timeoutManual);
        timeoutManual = setTimeout(() => {{ modoManual = false; }}, 1200);
        setMapDay(foundDay.d, true);
      }}
    }};

    nodesGroup.appendChild(g);
  }});
}}

// =======================================================
// ACTUALIZACION DINAMICA DEL MAPA (DONE / NOW / BEACON / PROGRESO)
// =======================================================
function setMapDay(dayNum, scroll, customTitle) {{
  diaSeleccionado = dayNum;
  const ruta = MAP_CONFIG.rutas[rutaActiva];
  const dayData = ruta.dias.find(d => d.d === dayNum) || ruta.dias[0];

  // Actualizar barra de estado del mapa
  const pill = document.getElementById('mapStatusPill');
  const txt = document.getElementById('mapStatusText');
  const progFill = document.getElementById('mapProgressFill');

  if (pill) pill.textContent = 'Día ' + (dayNum < 10 ? '0' : '') + dayNum;
  if (txt) txt.textContent = customTitle || dayData.desc;
  if (progFill) progFill.style.width = ((dayNum / 14) * 100) + '%';

  // Actualizar botones del scrubber
  const buttons = document.querySelectorAll('.map-day-scrubber .scrub-btn');
  buttons.forEach((btn, idx) => {{
    btn.classList.toggle('active', (idx + 1) === dayNum);
  }});

  // Actualizar posicion de la baliza luminosa y nodo activo
  const nodeKey = dayData.node;
  const nodeInfo = MAP_CONFIG.nodes[nodeKey];

  document.querySelectorAll('.map-node').forEach(nodeEl => {{
    nodeEl.classList.toggle('active-stop', nodeEl.id === 'node-' + nodeKey);
  }});

  const beacon = document.getElementById('mapBeaconPulse');
  if (beacon && nodeInfo) {{
    beacon.setAttribute('cx', nodeInfo.x);
    beacon.setAttribute('cy', nodeInfo.y);
  }}

  // Iluminar tramos: done para los anteriores, active-now para el actual
  const targetLegIdx = dayData.legIdx !== undefined ? dayData.legIdx : -1;
  document.querySelectorAll('.map-leg').forEach((legEl) => {{
    const idx = parseInt(legEl.getAttribute('data-idx'), 10);
    legEl.classList.remove('done', 'active-now', 'inactive');
    
    if (idx === targetLegIdx) {{
      legEl.classList.add('active-now');
    }} else if (idx < targetLegIdx) {{
      legEl.classList.add('done');
    }} else {{
      legEl.classList.add('inactive');
    }}
  }});

  // Resaltar tarjeta activa en el texto
  const prefix = 'dia-' + rutaActiva.slice(-1) + '-';
  document.querySelectorAll('.day-card-single').forEach(c => c.classList.remove('active-reading'));
  const currentCard = document.getElementById(prefix + dayNum);
  if (currentCard) {{
    currentCard.classList.add('active-reading');
    if (scroll) {{
      currentCard.scrollIntoView({{ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }});
    }}
  }}
}}

// =======================================================
// SINCRONIZACION CON SCROLL EN ESCRITORIO (ESTILO CHINA 2027)
// Conforme el usuario hace scroll, los tramos se van uniendo
// =======================================================
let scrollPending = false;

function onWindowScroll() {{
  if (modoManual) return;
  // Solo sincronizamos scroll en resoluciones de escritorio donde el mapa es sticky
  if (window.innerWidth < 1020) return;

  if (!scrollPending) {{
    scrollPending = true;
    requestAnimationFrame(syncMapScrollPosition);
  }}
}}

function syncMapScrollPosition() {{
  scrollPending = false;
  const readingThreshold = window.innerHeight * 0.38; // Linea de lectura al 38% superior
  const cards = document.querySelectorAll('#block-' + rutaActiva + ' .day-card-single');
  
  let currentActiveDay = 1;
  let currentTitle = '';

  cards.forEach((card, idx) => {{
    const rect = card.getBoundingClientRect();
    if (rect.top <= readingThreshold) {{
      currentActiveDay = parseInt(card.getAttribute('data-dia'), 10) || (idx + 1);
      currentTitle = card.getAttribute('data-title') || '';
    }}
  }});

  // Evitar reconstruir el mismo estado del SVG en cada fotograma de scroll.
  if (currentActiveDay !== diaSeleccionado || (currentTitle && document.getElementById('mapStatusText').textContent !== currentTitle)) {{
    setMapDay(currentActiveDay, false, currentTitle);
  }}
}}

window.addEventListener('scroll', onWindowScroll, {{ passive: true }});

// =======================================================
// CONMUTACION DE RUTAS (CON JAVA VS SIN JAVA)
// =======================================================
function switchRoute(routeId) {{
  if (window.innerWidth <= 920 && document.body.classList.contains('mobile-secondary-view')) {{
    switchMobileTab('app-view-ruta', document.getElementById('bn-ruta'));
  }}
  rutaActiva = routeId;
  document.querySelectorAll('.route-block').forEach(panel => {{
    panel.style.display = 'none';
  }});
  const activeBlock = document.getElementById('block-' + routeId);
  if (activeBlock) activeBlock.style.display = 'block';
  
  const cardA = document.getElementById('card-toggle-a');
  const cardB = document.getElementById('card-toggle-b');
  const navBtns = document.querySelectorAll('.hero-nav-pill-group .nav-pill-link');

  ['opcion-c', 'opcion-d'].forEach(id => {{
    const b = document.getElementById('op-btn-' + id.slice(-1));
    if (b) b.classList.toggle('active', id === routeId);
  }});

  renderDayScrubber();
  renderMapRoute();
  setMapDay(1, false);
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}}

// =======================================================
// CONMUTACION DE PANTALLAS / VISTAS EN VERSION MOVIL
// Mejora la velocidad al renderizar solo la seccion seleccionada
// =======================================================
function switchMobileTab(viewId, btn) {{
  // Actualizar boton activo en la barra inferior
  document.querySelectorAll('.bottomnav .bn-item').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');

  // En movil mostramos solo la vista elegida
  if (window.innerWidth <= 920) {{
    document.querySelectorAll('.app-screen-view').forEach(view => {{
      view.classList.remove('active-mobile-view');
      view.style.display = 'none';
    }});

    const targetView = document.getElementById(viewId);
    if (targetView) {{
      targetView.classList.add('active-mobile-view');
      targetView.style.display = 'block';
      
      // Si entra a la pantalla de mapa en móvil, movemos el mapa a su slot
      if (viewId === 'app-view-mapa') {{
        const mapBox = document.getElementById('mapStickyContainer');
        const mobileSlot = document.getElementById('mobileMapContainerSlot');
        if (mapBox && mobileSlot && !mobileSlot.contains(mapBox)) {{
          mobileSlot.appendChild(mapBox);
        }}
      }} else {{
        // Si vuelve a la ruta, restauramos el mapa a su columna de escritorio
        const mapBox = document.getElementById('mapStickyContainer');
        const desktopCol = document.querySelector('.route-map-col');
        if (mapBox && desktopCol && !desktopCol.contains(mapBox)) {{
          desktopCol.appendChild(mapBox);
        }}
      }}
    }}

    document.body.classList.toggle('mobile-secondary-view', viewId !== 'app-view-ruta');
    if (window.refreshScrollMotion) window.refreshScrollMotion();
    window.scrollTo({{ top: 0, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }});
  }} else {{
    // En escritorio simplemente hacemos scroll suave a la seccion
    const target = document.getElementById(viewId);
    if (target) {{
      target.scrollIntoView({{ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }});
    }}
  }}
}}

// Mostrar pantalla desde la barra superior de navegacion
function showAppScreen(viewId) {{
  const mapping = {{
    'app-view-hoteles': 'bn-hoteles',
    'app-view-vuelos': 'bn-vuelos',
    'app-view-criterio': 'bn-criterio',
    'app-view-historia': 'bn-historia',
    'app-view-guia': 'bn-guia',
    'app-view-plan': 'bn-plan'
  }};
  const btn = document.getElementById(mapping[viewId]);
  switchMobileTab(viewId, btn);
}}

// Conservar la pantalla elegida al girar el móvil o cambiar el ancho de ventana.
window.addEventListener('resize', () => {{
  const mobile = window.innerWidth <= 920;
  const active = document.querySelector('.app-screen-view.active-mobile-view');
  document.body.classList.toggle('mobile-secondary-view', mobile && active && active.id !== 'app-view-ruta');
  document.querySelectorAll('.app-screen-view').forEach(view => {{
    view.style.display = !mobile || view === active ? 'block' : 'none';
  }});
  const mapBox = document.getElementById('mapStickyContainer');
  const destination = mobile && active && active.id === 'app-view-mapa'
    ? document.getElementById('mobileMapContainerSlot') : document.querySelector('.route-map-col');
  if (mapBox && destination && !destination.contains(mapBox)) destination.appendChild(mapBox);
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}});

// Filtra la cronologia por era historica
function filterHistoria(era) {{
  document.querySelectorAll('.era-filter-btn').forEach(b => {{
    b.classList.toggle('active', b.getAttribute('data-era') === String(era));
  }});
  document.querySelectorAll('.timeline-item').forEach(item => {{
    const suya = item.getAttribute('data-era');
    item.style.display = (era === 'todos' || suya === String(era)) ? '' : 'none';
  }});
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}}

// Salta desde el chip del barco hasta el bloque de operadores y precios.
function goToBarco() {{
  const isMobile = window.innerWidth <= 920;
  if (isMobile) {{
    switchMobileTab('app-view-vuelos', document.getElementById('bn-vuelos'));
  }}
  setTimeout(() => {{
    const target = document.getElementById('contratar-barco');
    if (!target) return;
    target.scrollIntoView({{ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }});
    // El resplandor se aplica al panel, que es una tarjeta con fondo, y no a
    // la cabecera de texto, donde el recuadro quedaria flotando en el aire.
    const panel = document.querySelector('.aviso-siora');
    if (panel) {{
      panel.classList.remove('hotel-flash');
      void panel.offsetWidth;
      panel.classList.add('hotel-flash');
      setTimeout(() => panel.classList.remove('hotel-flash'), 2400);
    }}
  }}, isMobile ? 360 : 80);
  return false;
}}

// Salta desde el chip de alojamiento de un dia hasta su ficha en la coleccion.
// Si el hotel no es unico (los resorts con espigon son 4 opciones), filtra la coleccion.
function goToHotel(hotelId, filterCat) {{
  const isMobile = window.innerWidth <= 920;
  if (isMobile) {{
    switchMobileTab('app-view-hoteles', document.getElementById('bn-hoteles'));
  }}
  filterHotels(filterCat || 'all');
  setTimeout(() => {{
    const target = hotelId ? document.getElementById(hotelId)
                           : document.getElementById('seccion-hoteles');
    if (!target) return;
    target.scrollIntoView({{ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: hotelId ? 'center' : 'start' }});
    if (hotelId) {{
      target.classList.remove('hotel-flash');
      void target.offsetWidth;
      target.classList.add('hotel-flash');
      setTimeout(() => target.classList.remove('hotel-flash'), 2400);
    }}
  }}, isMobile ? 360 : 80);
  return false;
}}

function filterHotels(category, srcBtn) {{
  const cards = document.querySelectorAll('.hotel-card-item');
  const chips = document.querySelectorAll('.filter-button-bar .chip-btn');

  chips.forEach(c => c.classList.remove('active'));
  // Solo tomamos event.target si de verdad es un boton de la barra de filtros:
  // al llegar desde un chip de dia, el target seria el chip y marcaria el equivocado.
  const desdeEvento = (typeof event !== 'undefined' && event && event.target
    && event.target.classList && event.target.classList.contains('chip-btn')) ? event.target : null;
  const btn = srcBtn || desdeEvento
    || [...chips].find(b => (b.getAttribute('onclick') || '').includes("'" + category + "'"));
  if (btn && btn.classList) btn.classList.add('active');

  cards.forEach(card => {{
    if (category === 'all') {{
      card.style.display = 'flex';
    }} else {{
      const cats = card.getAttribute('data-category') || '';
      if (cats.includes(category)) {{
        card.style.display = 'flex';
      }} else {{
        card.style.display = 'none';
      }}
    }}
  }});
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}}

// Inicializar el mapa al cargar la pagina.
window.addEventListener('DOMContentLoaded', () => {{
  initMap();
  if (window.refreshScrollMotion) window.refreshScrollMotion();
}});

{SCROLL_JS}
</script>

<div id="visorFoto" onclick="this.classList.remove('abierto')"><img alt=""><p></p></div>
<script>
/* Base de datos del plan: estado.json en la rama "datos" del repositorio de GitHub.
   Leer no necesita clave; escribir usa una clave fine-grained que cada uno guarda en su dispositivo.
   Sin clave o sin conexión, los cambios esperan en una cola local. */
(function(){{
  var REPO='alvaroalonsoorigen-eng/indonesia-2027-datos', RAMA='main', API='https://api.github.com/repos/'+REPO+'/contents/estado.json';
  var LS={{est:'indo27-estado',cola:'indo27-cola',tok:'indo27-token',quien:'indo27-quien'}};
  function lee(k,d){{try{{var v=localStorage.getItem(k);return v?JSON.parse(v):d}}catch(e){{return d}}}}
  function pon(k,v){{try{{localStorage.setItem(k,JSON.stringify(v))}}catch(e){{}}}}
  function tok(){{try{{return localStorage.getItem(LS.tok)||''}}catch(e){{return ''}}}}
  function dec(b){{return decodeURIComponent(escape(atob(b.replace(/\\n/g,''))))}}
  function enc(t){{return btoa(unescape(encodeURIComponent(t)))}}
  function esc(t){{return String(t).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
  var vacio={{version:1,checks:{{}},pendientes:[],prefs:{{}}}};
  var base=lee(LS.est,vacio), cola=lee(LS.cola,[]), ocupado=false, ultimo=null;
  function aplica(e,op){{
    e=JSON.parse(JSON.stringify(e||vacio)); e.checks=e.checks||{{}}; e.pendientes=e.pendientes||[];
    if(op.t==='check'){{if(op.v)e.checks[op.k]=op.quando||1;else delete e.checks[op.k]}}
    else if(op.t==='p+'){{if(!e.pendientes.some(function(x){{return x.id===op.x.id}}))e.pendientes.push(op.x)}}
    else if(op.t==='p-'){{e.pendientes=e.pendientes.filter(function(x){{return x.id!==op.id}})}}
    return e;
  }}
  function estado(){{return cola.reduce(aplica,base)}}
  function txt(t,cl){{var d=document.getElementById('syncDot'),x=document.getElementById('syncTxt');if(d)d.className=cl||'';if(x)x.textContent=t}}
  function resumen(){{
    if(!tok()){{txt(cola.length?'Sin clave: '+cola.length+' cambios guardados solo en este dispositivo':'Sin conectar: abrid el enlace de invitación de la app para guardar juntos','');return}}
    if(cola.length){{txt('Pendiente de subir: '+cola.length+' cambios','');return}}
    txt('Sincronizado con GitHub'+(ultimo?' a las '+ultimo:''),'ok');
  }}
  function hora(){{var d=new Date();return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)}}
  function cab(){{var h={{'Accept':'application/vnd.github+json'}};if(tok())h.Authorization='Bearer '+tok();return h}}
  function carga(){{
    return fetch(API+'?ref='+RAMA+'&t='+Date.now(),{{headers:cab(),cache:'no-store'}})
      .then(function(r){{if(!r.ok)throw r.status;return r.json()}})
      .then(function(j){{base=JSON.parse(dec(j.content));pon(LS.est,base);ultimo=hora();pinta();resumen()}})
      .catch(function(){{resumen()}});
  }}
  function sube(re){{
    if(ocupado||!cola.length||!tok())return resumen();
    ocupado=true; txt('Guardando…','');
    var env=cola.slice();
    fetch(API+'?ref='+RAMA+'&t='+Date.now(),{{headers:cab(),cache:'no-store'}})
      .then(function(r){{if(!r.ok)throw r.status;return r.json()}})
      .then(function(j){{
        var nuevo=env.reduce(aplica,JSON.parse(dec(j.content))), q=''; try{{q=localStorage.getItem(LS.quien)||''}}catch(e){{}}
        return fetch(API,{{method:'PUT',headers:Object.assign({{'Content-Type':'application/json'}},cab()),
          body:JSON.stringify({{message:'Plan: '+env.length+' cambios'+(q?' de '+q:''),content:enc(JSON.stringify(nuevo,null,1)),sha:j.sha,branch:RAMA}})}})
          .then(function(r){{if(!r.ok)throw r.status;base=nuevo;cola=cola.slice(env.length);pon(LS.est,base);pon(LS.cola,cola);ultimo=hora()}});
      }})
      .then(function(){{ocupado=false;pinta();resumen();if(cola.length)setTimeout(sube,800)}})
      .catch(function(e){{ocupado=false;
        if((e===409||e===422)&&!re){{setTimeout(function(){{sube(true)}},700);return}}
        txt(e===401||e===403?'La clave no vale o no tiene permiso de escritura':'Sin conexión con GitHub: se subirá luego','err');
        setTimeout(sube,30000)}});
  }}
  function op(o){{cola.push(o);pon(LS.cola,cola);pinta();sube()}}
  var MES={{enero:0,febrero:1,marzo:2,abril:3,mayo:4}};
  function fecha(w){{w=w.toLowerCase(); if(w==='ya')return new Date(2000,0,1); if(/antes de salir/.test(w))return new Date(2027,3,25);
    var m=w.match(/(\\d+) de (enero|febrero|marzo|abril|mayo)/); return m?new Date(2027,MES[m[2]],+m[1]):null}}
  function pinta(){{
    var e=estado();
    document.querySelectorAll('#plan .ck[data-k]').forEach(function(b){{var on=!!e.checks[b.getAttribute('data-k')];b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);var li=b.closest('li');if(li)li.classList.toggle('hecho',on)}});
    var ul=document.getElementById('plist');
    if(ul){{ul.innerHTML=(e.pendientes||[]).map(function(x){{var k='p:'+x.id,on=!!e.checks[k];
      return '<li class="'+(on?'hecho':'')+'"><button type="button" class="ck'+(on?' on':'')+'" data-k="'+k+'" aria-label="Marcar como hecho">✓</button><div><strong>'+esc(x.txt)+'</strong>'+(x.quien?'<p>Añadido por '+esc(x.quien)+'</p>':'')+'</div><button type="button" class="del" data-p="'+x.id+'">Quitar</button></li>'}}).join('')||'<li><div><p>Aún no hay nada en vuestra lista.</p></div></li>'}}
    var caja=document.getElementById('prox'); if(!caja)return;
    var hoy=new Date(); hoy.setHours(0,0,0,0);
    var it=[].slice.call(document.querySelectorAll('#checklist li')).map(function(li){{var b=li.querySelector('.ck');return {{k:b.getAttribute('data-k'),f:fecha(li.querySelector('.when').textContent),t:li.querySelector('strong').textContent,w:li.querySelector('.when').textContent}}}})
      .filter(function(x){{return x.f&&!e.checks[x.k]}}).sort(function(a,b){{return a.f-b.f}});
    var hechos=document.querySelectorAll('#checklist .ck.on').length, total=document.querySelectorAll('#checklist .ck').length;
    var h='<h4>Lo siguiente que toca · '+hechos+' de '+total+' hechos</h4>';
    h+=it.length?'<ul>'+it.slice(0,3).map(function(x){{var d=Math.round((x.f-hoy)/864e5),et,cl='cd';
      if(x.f.getFullYear()<2001){{et='Ya';cl+=' ya'}}else if(d<0){{et='Tarde';cl+=' ya'}}else if(d===0){{et='Hoy'}}else{{et=d+'<small>'+(d===1?'día':'días')+'</small>'}}
      return '<li><div class="'+cl+'">'+et+'</div><div><b>'+esc(x.t)+'</b><span>'+esc(x.w)+'</span></div></li>'}}).join('')+'</ul>':'<p>No queda nada pendiente con fecha.</p>';
    caja.innerHTML=h;
  }}
  document.addEventListener('click',function(ev){{
    var b=ev.target.closest('#plan .ck[data-k]'); if(b){{ev.preventDefault();var k=b.getAttribute('data-k');op({{t:'check',k:k,v:!estado().checks[k],quando:new Date().toISOString().slice(0,10)}});return}}
    var p=ev.target.closest('#plan [data-p]'); if(p){{op({{t:'p-',id:p.getAttribute('data-p')}})}}
  }});
  var pf=document.getElementById('pform'); if(pf)pf.addEventListener('submit',function(ev){{ev.preventDefault();var i=document.getElementById('ptexto');if(!i.value.trim())return;var q='';try{{q=localStorage.getItem(LS.quien)||''}}catch(e){{}}op({{t:'p+',x:{{id:Date.now().toString(36),txt:i.value.trim(),quien:q}}}});i.value=''}});
  var ts=document.getElementById('tokSave'); if(ts)ts.onclick=function(){{var v=document.getElementById('tokIn').value.trim(),q=document.getElementById('quienIn').value.trim();try{{if(v)localStorage.setItem(LS.tok,v);if(q)localStorage.setItem(LS.quien,q)}}catch(e){{}}document.getElementById('tokIn').value='';carga().then(sube)}};
  var td=document.getElementById('tokDel'); if(td)td.onclick=function(){{try{{localStorage.removeItem(LS.tok)}}catch(e){{}}resumen()}};
  addEventListener('online',function(){{sube()}});
  pinta(); resumen(); carga().then(function(){{sube()}});
}})();
</script>

</body>
</html>
"""

# --- Fotos repetidas: se incrustan una sola vez ------------------------------
# Varias fotos se usan en mas de un dia (o como poster del video). En lugar de
# repetir el base64, la primera aparicion conserva la foto y lleva data-img-id;
# las siguientes llevan data-img-from y un script previo a los demas les copia
# la foto antes de que arranquen el mapa y el movimiento del scroll.
import re as _re
from collections import Counter as _Counter

_uri_re = _re.compile(r'(src|poster)="(data:image/webp;base64,[A-Za-z0-9+/=]+)"')
_counts = _Counter(m.group(2) for m in _uri_re.finditer(html))
_ids = {}
_saved = 0

def _dedupe(m):
    global _saved
    attr, uri = m.group(1), m.group(2)
    if _counts[uri] < 2:
        return m.group(0)
    if uri not in _ids:
        _ids[uri] = f"f{len(_ids) + 1}"
        return f'{attr}="{uri}" data-img-id="{_ids[uri]}"'
    _saved += len(uri)
    return f'data-img-from="{_ids[uri]}"'

html = _uri_re.sub(_dedupe, html)
if _ids:
    _filler = (
        "<script>\n"
        "// Copia cada foto repetida desde su primera aparicion (src o poster).\n"
        "document.querySelectorAll('[data-img-from]').forEach(function (img) {\n"
        "  var o = document.querySelector('[data-img-id=\"' + img.dataset.imgFrom + '\"]');\n"
        "  if (o) img.src = o.getAttribute('src') || o.getAttribute('poster');\n"
        "});\n"
        "</script>\n"
    )
    _anchor = html.find("<script>", html.find('<footer class="clean-footer">'))
    assert _anchor > 0, "No se encontro el punto de insercion del script de fotos repetidas."
    html = html[:_anchor] + _filler + html[_anchor:]
    assert html.find("data-img-from") < _anchor, "Hay fotos repetidas despues del script que las rellena."
    print(f"Fotos repetidas incrustadas una sola vez: {len(_ids)} fotos, {_saved/1024/1024:.2f} MB ahorrados")

# Validacion estricta de la regla obligatoria de Alvaro: NINGUNA raya larga (—)
assert "—" not in html, "ERROR CRITICO: Se ha detectado una raya larga (—) en el archivo HTML generado."

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

size_mb = os.path.getsize(OUTPUT_FILE) / (1024 * 1024)
print(f"Exito: Generado {OUTPUT_FILE} ({size_mb:.2f} MB)")
print("Validaciones completadas: Cero rayas largas (—), mapa sincronizado con scroll en escritorio, modo app móvil por secciones independientes.")
