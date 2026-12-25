# Monta la app en ../../app: datos desde index.html, archivos de static/, iconos,
# manifiesto y service worker con la lista completa para ir sin conexión.
# Uso (desde fuentes/):  python3 build.py  y después  uv run --with beautifulsoup4 --with pillow python app/build_app.py
import os, json, shutil, hashlib, subprocess, sys, re
H = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(H)); SAL = os.path.join(RAIZ, 'app')
if os.path.isdir(os.path.join(SAL, 'img')): shutil.rmtree(os.path.join(SAL, 'img'))
subprocess.check_call([sys.executable, os.path.join(H, 'exporta.py')])
for f in os.listdir(os.path.join(H, 'static')): shutil.copy(os.path.join(H, 'static', f), SAL)

sys.path.insert(0, H)
import logo
logo.genera(SAL)
open(os.path.join(SAL, 'favicon.svg'), 'w').write(logo.SVG)
json.dump({'name': 'Indonesia 2027', 'short_name': 'Indonesia 27', 'start_url': './#hoy', 'scope': './', 'display': 'standalone',
           'background_color': '#f7f6f2', 'theme_color': '#0f766e', 'lang': 'es',
           'icons': [{'src': 'icono-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icono-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'}, {'src': 'icono-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
          open(os.path.join(SAL, 'manifest.webmanifest'), 'w'), ensure_ascii=False)

# calendario con las tareas que tienen fecha, cada una con aviso dos días antes
import re as _re
MES = {'enero': 1, 'febrero': 2, 'marzo': 3, 'abril': 4, 'mayo': 5}
Vc = json.load(open(os.path.join(SAL, 'viaje.json')))
ev = []
for t in Vc['tareas']:
    w = t['cuando'].lower(); m = _re.match(r'(\d+) de (\w+)', w)
    if m: f = '2027%02d%02d' % (MES[m.group(2)], int(m.group(1)))
    elif 'antes de salir' in w: f = '20270424'
    else: continue
    desc = t['d'].replace(',', '\\,').replace(';', '\\;')
    ev.append('BEGIN:VEVENT\r\nUID:%s@indonesia2027\r\nDTSTAMP:20261220T000000Z\r\nDTSTART;VALUE=DATE:%s\r\nSUMMARY:Indonesia: %s\r\nDESCRIPTION:%s\r\nBEGIN:VALARM\r\nTRIGGER:-P2D\r\nACTION:DISPLAY\r\nDESCRIPTION:%s\r\nEND:VALARM\r\nEND:VEVENT' % (t['k'].replace(':', '-'), f, t['t'], desc, t['t']))
# los cuatro vuelos, en hora universal para que cada móvil los enseñe en su hora local, con aviso tres horas antes
for uid, a, b, t in [('v1', '20270426T105000Z', '20270427T001000Z', 'Vuelo Barcelona a Singapur, 12:50'), ('v2', '20270427T043500Z', '20270427T062500Z', 'Vuelo Singapur a Yakarta, 12:35'),
                     ('v3', '20270509T020500Z', '20270509T044500Z', 'Vuelo Bali a Singapur, 10:05'), ('v4', '20270509T153500Z', '20270510T045500Z', 'Vuelo Singapur a Barcelona, 23:35')]:
    ev.append('BEGIN:VEVENT\r\nUID:%s@indonesia2027\r\nDTSTAMP:20261225T000000Z\r\nDTSTART:%s\r\nDTEND:%s\r\nSUMMARY:%s\r\nDESCRIPTION:Hora local del aeropuerto de salida\r\nBEGIN:VALARM\r\nTRIGGER:-PT3H\r\nACTION:DISPLAY\r\nDESCRIPTION:%s\r\nEND:VALARM\r\nEND:VEVENT' % (uid, a, b, t.replace(',', '\\,'), t.replace(',', '\\,')))
open(os.path.join(SAL, 'calendario.ics'), 'w', newline='').write('BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Indonesia 2027//ES\r\nX-WR-CALNAME:Indonesia 2027\r\n' + '\r\n'.join(ev) + '\r\nEND:VCALENDAR\r\n')

# validaciones
for f in ['index.html', 'app.js', 'app.css', 'viaje.json']:
    t = open(os.path.join(SAL, f)).read()
    assert '\u2014' not in t and '\u2013' not in t, 'Raya larga en ' + f
V = json.load(open(os.path.join(SAL, 'viaje.json')))
for o in V['opciones']:
    for d in o['dias']:
        for k in [d['foto']] + [g['f'] for g in d['galeria']]:
            assert k and os.path.exists(os.path.join(SAL, 'img', k + '.webp')), ('falta foto', o['id'], d['n'], k)

# version y service worker
h = hashlib.sha1()
arch = ['./', 'index.html', 'app.css', 'app.js', 'viaje.json', 'manifest.webmanifest', 'icono-192.png', 'icono-512.png', 'icono-180.png', 'calendario.ics', 'favicon.svg', 'favicon-32.png', 'favicon-64.png', 'logo-128.png'] + ['img/' + f for f in sorted(os.listdir(os.path.join(SAL, 'img')))]
for a in arch[1:]: h.update(open(os.path.join(SAL, a), 'rb').read())
ver = h.hexdigest()[:8]
for f in ['index.html']:
    p = os.path.join(SAL, f); t = open(p).read().replace('__V__', ver); open(p, 'w').write(t)
arch = [a.replace('app.css', 'app.css?v=' + ver).replace('app.js', 'app.js?v=' + ver) for a in arch]
sw = '''/* Service worker: guarda la app entera para usarla sin conexión. Version %s */
var CACHE = 'indo27-%s', ARCH = %s;
self.addEventListener('install', function (e) { e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(ARCH); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k.indexOf('indo27-') === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) {
  var u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.slice(-1) === '/' || u.pathname.slice(-10) === 'index.html' || u.pathname.slice(-10) === 'viaje.json') {
    e.respondWith(fetch(e.request).then(function (r) { var c = r.clone(); caches.open(CACHE).then(function (k) { k.put(u.origin + u.pathname, c); }); return r; }).catch(function () { return caches.match(e.request, { ignoreSearch: true }); }));
    return;
  }
  e.respondWith(caches.match(e.request).then(function (r) { return r || fetch(e.request); }));
});
''' % (ver, ver, json.dumps(arch))
open(os.path.join(SAL, 'sw.js'), 'w').write(sw)
tot = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(SAL) for f in fs)
print('App lista en app/, version', ver, '·', len(arch), 'archivos ·', round(tot / 1e6, 1), 'MB')
