# AGENTS.md · Indonesia 2027, entre templos y dragones

Instrucciones para el agente que abra esta carpeta (Antigravity, Claude Code, Cursor o cualquier otro). Léelas enteras antes de tocar nada.

---

## 1. Qué es esto

Un **documento de decisión** interactivo de viaje para dos personas de 32 años muy activas, centrado en naturaleza salvaje, snorkel, cultura ancestral y desconexión en alojamientos únicos sobre el mar o playas privadas.

Compara dos rutas para las fechas exactas del 21 de abril al 4 de mayo (11 noches netas en destino, con salida y regreso cerrados en Zaragoza):
- **Ruta A (Con Java):** Yogyakarta (Borobudur y Prambanan) + Komodo (barco tradicional Phinisi y resort de espigón) + Bali rural (Sidemen).
- **Ruta B (Sin Java):** Bali sagrado (Sidemen y templos de roca) + Komodo (barco y resort) + Norte místico (Munduk y cascadas).

El entregable es **un único `index.html` autónomo de unos 8 MB que funciona 100% sin conexión**: fotos reales verificadas a ojo (destinos y 10 alojamientos), vídeo de portada y tipografías van incrustados en base64. Cada foto se incrusta una sola vez aunque se repita en varios días. Sin CDN, sin librerías externas que requieran internet, sin llamadas a red.

> **Decisión tomada (13 de diciembre de 2026):** se elige la **Ruta C, sin Komodo** (Java de oeste a este por tierra y Bali de norte a sur), del 26 de abril al 10 de mayo de 2027, con el vuelo multidestino de Trip.com: IB391 Madrid a Doha 15:55 y QR956 a Yakarta (27 abril 15:35); vuelta QR961 Bali 0:35 del 10 de mayo y QR149 a Madrid 14:15. 1.744 euros los dos. Las rutas A y B, la comparativa de fechas, los vuelos alternativos, el criterio y los hoteles de Komodo **siguen en `build.py` pero ocultos por CSS** (clases `hotel-oculto`, `guia-oculta` y la regla al principio de `.route-selector-container`). La ruta C se genera en el bloque `block-opcion-c`. La portada usa la foto fija `hero_bromo` porque el vídeo `hero_loop.mp4` es de Komodo. Cada día de la ruta C lleva una galería de fotos (clase `day-gallery`, visor al pulsar) con fotos de Commons revisadas a ojo en `fuentes/hoja_contactos_ruta_c.jpg`. El mapa está encuadrado en Java y Bali (`viewBox="0 20 800 400"`), con los puntos colocados por coordenadas reales según la proyección de `fuentes/map_coords.py`. **Actualización del 13 de diciembre de 2026:** hay dos opciones seleccionables sobre el itinerario (`#opciones-viaje`). La opción 1, por defecto, es `block-opcion-d` (ruta `opcion-d` del mapa): dos volcanes (Merapi y Bromo), cruce a Bali el mismo día del Bromo y una noche de playa en Nusa Lembongan (Hai Tide Beach Resort). La opción 2 es la ruta C de siempre, con el Ijen. Las fichas de hotel llevan fotos reales tomadas de su ficha en Booking, revisadas en `fuentes/hoja_contactos_hoteles.jpg`. Debajo de las fichas hay una sección `#alternativas` con 22 alojamientos más baratos (2 o 3 por parada, nota alta en Booking y precios consultados el 14 de diciembre de 2026 para las fechas del viaje), con fotos de Booking revisadas en `fuentes/hoja_contactos_alternativas.jpg` (claves `alt_*` en `imgcache.json`). **App (20 de diciembre de 2026):** además de la web hay una app instalable en `app/` (publicada en `/app/`), con pantallas separadas Hoy, Días, Dormir, Vuelos, Plan y Guía (guía en fichas cortas, `fuentes/app/guia.py`), sin conexión gracias a `sw.js`. En el móvil la web redirige a la app (con `?web=1` se fuerza la web) y en el ordenador hay un botón "Modo app". Se monta con `cd fuentes && python3 build.py && ~/.local/bin/uv run --with beautifulsoup4 --with pillow python app/build_app.py`: `app/exporta.py` saca los datos del `index.html` generado a `app/viaje.json` y las fotos a `app/img/`. **Base de datos:** `estado.json` del repositorio privado `alvaroalonsoorigen-eng/indonesia-2027-datos` (checks `c:` y `p:`, lista `pendientes`, `prefs.opcion`), compartido por la app y el apartado `#plan` de la web. La clave fine-grained (solo ese repositorio, Contents read and write) la pega quien organiza en la app, que genera un enlace de invitación `app/#invita=CLAVE`; quien lo abre queda conectado. La rama `datos` del repositorio de la web quedó sin uso. **Mejoras tomadas de la app de China (20 de diciembre de 2026):** en Plan hay "Reservas y presupuesto" (estado, localizador, importe en EUR o IDR y nota por reserva, guardado en `reservas` de `estado.json` con la operación `res`), un botón para añadir las fechas al calendario (`app/calendario.ics`, generado en `build_app.py` con aviso dos días antes), un buscador en la cabecera y la barra lateral, y una pantalla "Para el taxi" con el nombre del hotel en grande y la frase en indonesio. La Guía avisa si el dispositivo ya funciona sin conexión.

---

## 2. Reglas obligatorias de Álvaro

1. **Responde en español.**
2. **Nunca uses la raya larga** en ningún texto: ni en las webs, ni en los commits, ni en los mensajes. Usa coma, punto, dos puntos o reformula.
3. **Mayúsculas a la española** en los títulos: solo la primera palabra y los nombres propios.
4. **Fotos reales verificadas a ojo.** Nada de stock. Cada foto está revisada en `fuentes/hoja_contactos.jpg`.
5. **No toques otros proyectos de la colección.** Este proyecto es totalmente independiente.
6. **Pregunta antes de subir a GitHub.** Tras cada cambio local, consulta si se desea crear repositorio remoto o subir cambios.

---

## 3. Estructura de la carpeta

```
Indonesia 2027 - Templos y dragones/
├── index.html                      <- ARCHIVO GENERADO. Documento de decisión interactivo.
├── AGENTS.md                       <- Este archivo de instrucciones.
└── fuentes/
    ├── build.py                    <- Monta index.html inyectando imgcache.json.
    ├── build_cache.py              <- Genera imgcache.json y la hoja de contactos.
    ├── imgcache.json               <- Las 58 fotos codificadas en base64 WebP.
    ├── hoja_contactos.jpg          <- Mosaico de comprobación visual de todas las fotos.
    ├── raw/                        <- Fotos individuales procesadas en WebP (800x520).
    └── descargar_y_procesar.py     <- Script de descarga original de imágenes.
```

---

## 4. Cómo reconstruir

Para regenerar el `index.html`:

```bash
cd "fuentes"
python3 build.py
```

El script valida automáticamente que no existan rayas largas antes de escribir el archivo de salida.

---

## 5. Cómo verificar localmente

Por restricciones de permisos de macOS sobre carpetas de escritorio con espacios, copia el archivo a `/tmp` para servirlo:

```bash
mkdir -p /tmp/viaje && cp index.html /tmp/viaje/ && cd /tmp/viaje && python3 -m http.server 8901
```

Abre `http://localhost:8901/` en el navegador para comprobar:
- Alternancia instantánea entre la Ruta A (con Java) y la Ruta B (sin Java).
- Filtrado por categorías de la sección de 10 alojamientos especiales (espigón, playa privada, bambú).
- Carga nítida e instantánea de todas las fotografías sin conexión a internet.

**Cloudflare (20 de diciembre de 2026, pendiente de activar):** servicio propio gratuito en `fuentes/servicio/` (Workers y D1), desplegado en `https://indonesia27.servicio-publico.workers.dev`, base `indonesia27` con el viaje ya dado de alta. Recibe cambios sueltos, los valida y guarda historial; el enlace llevará `?v=CÓDIGO` en vez de la clave de GitHub. El código del viaje y el secreto de alta están en `fuentes/servicio/viaje.codigo` y `alta.secreto` (fuera de git). La app ya tiene el modo (`SERVICIO` en `fuentes/app/static/app.js`), apagado mientras la dirección contenga `SUBDOMINIO`. No se activó porque desde la conexión de Álvaro `workers.dev` no respondía el domingo (probable bloqueo de LaLiga a Cloudflare). Siguiente paso: probar `/estado` con el código, poner la dirección real en `SERVICIO`, reconstruir, probar, subir y dar el enlace nuevo.

**Cloudflare, descartado (20 de diciembre de 2026):** Álvaro pidió dejarlo simple: el mismo enlace, un toque tacha la reserva y copia en `fuentes/copias/`. La app guarda en GitHub (`indonesia-2027-datos`). El servicio sigue desplegado sin uso y sin coste.

**Vuelo comprado (25 de diciembre de 2026, sustituye al de Trip.com):** ida Barcelona 12:50 del 26 de abril a Singapur 8:10 del 27, y Singapur 12:35 a Yakarta 13:25. Vuelta Bali 10:05 del 9 de mayo a Singapur 12:45, y Singapur 23:35 a Barcelona 6:55 del 10 de mayo. Aerolínea, números de vuelo, precio y equipaje no salían en la captura: no darlos por sabidos. Consecuencias: la noche del 8 de mayo es siempre en Sanur (Bebek Cottages), porque el primer barco de las islas no da margen para el vuelo de las 10:05. Opción 1: Penida el 6, Lembongan el 7, Sanur el 8. Opción 2: Penida el 7, Sanur el 8. Siguen siendo 12 noches. El 9 de mayo hay plan por horas en Singapur (día 14 de las dos opciones) y ficha propia en la guía. Las alternativas de vuelo están ocultas con `guia-oculta`. Fotos nuevas revisadas en `fuentes/hoja_contactos_singapur.jpg`. El orden de las fichas de hotel (`order:N`) y el de las paradas de `#alternativas` tienen que coincidir: la app los empareja por posición.

**Optimización del viaje (25 de diciembre de 2026):** revisión crítica con horarios verificados. Borobudur pasa de 3 noches a 1 y se añaden 2 en Yogyakarta (The Phoenix, 28 y 29 de abril), junto a la estación del tren. Opción 1: 2 noches en Lembongan (6 y 7 de mayo) y ninguna en Penida, que se visita de paso el día 6; las mantas salen desde Lembongan. Opción 2: 1 noche en Penida (7 de mayo). El barco a Penida sale de Kusamba, no de Sanur. Sancaka 6:35 a 10:35 (horario desde el 1 de diciembre de 2026). Bromo: sin subir al borde del cráter desde la erupción del 5 de noviembre de 2026 (1 km de distancia mínima) y entradas online con cupo. Merapi en nivel 3 de 4. Ijen: entradas online y certificado médico de 3 días. Siguen siendo 12 noches. Orden de fichas de hotel y de `#alternativas`: Borobudur, Yogyakarta, Bromo, Ijen, Pemuteran, Munduk, Sidemen, Penida, Lembongan, Sanur. Fotos nuevas en `fuentes/hoja_contactos_optimizacion.jpg`.
