# Monta la app en ../../app: datos desde index.html, archivos de static/, iconos,
# manifiesto y service worker con la lista completa para ir sin conexión.
# Uso (desde fuentes/):  python3 build.py  y después  uv run --with beautifulsoup4 --with pillow python app/build_app.py
import os, json, shutil, hashlib, subprocess, sys, re
H = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(H)); SAL = os.path.join(RAIZ, 'app')
if os.path.isdir(os.path.join(SAL, 'img')): shutil.rmtree(os.path.join(SAL, 'img'))
subprocess.check_call([sys.executable, os.path.join(H, 'exporta.py')])
for f in os.listdir(os.path.join(H, 'static')): shutil.copy(os.path.join(H, 'static', f), SAL)

from PIL import Image, ImageDraw
def icono(n, nombre):
    im = Image.new('RGB', (n, n), '#0f766e'); d = ImageDraw.Draw(im); s = n / 100
    d.ellipse([58 * s, 16 * s, 80 * s, 38 * s], fill='#fbbf77')
    d.polygon([(12 * s, 80 * s), (42 * s, 34 * s), (50 * s, 40 * s), (58 * s, 34 * s), (88 * s, 80 * s)], fill='#ffffff')
    d.polygon([(42 * s, 34 * s), (50 * s, 40 * s), (58 * s, 34 * s), (54 * s, 46 * s), (46 * s, 46 * s)], fill='#e8603c')
    d.rectangle([0, 80 * s, n, n], fill='#14b8a6')
    im.save(os.path.join(SAL, nombre))
icono(192, 'icono-192.png'); icono(512, 'icono-512.png'); icono(180, 'icono-180.png')
json.dump({'name': 'Indonesia 2027', 'short_name': 'Indonesia 27', 'start_url': './#hoy', 'scope': './', 'display': 'standalone',
           'background_color': '#f7f6f2', 'theme_color': '#0f766e', 'lang': 'es',
           'icons': [{'src': 'icono-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icono-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]},
          open(os.path.join(SAL, 'manifest.webmanifest'), 'w'), ensure_ascii=False)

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
arch = ['./', 'index.html', 'app.css', 'app.js', 'viaje.json', 'manifest.webmanifest', 'icono-192.png', 'icono-512.png', 'icono-180.png'] + ['img/' + f for f in sorted(os.listdir(os.path.join(SAL, 'img')))]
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
    e.respondWith(fetch(e.request).then(function (r) { var c = r.clone(); caches.open(CACHE).then(function (k) { k.put(e.request, c); }); return r; }).catch(function () { return caches.match(e.request, { ignoreSearch: true }); }));
    return;
  }
  e.respondWith(caches.match(e.request).then(function (r) { return r || fetch(e.request); }));
});
''' % (ver, ver, json.dumps(arch))
open(os.path.join(SAL, 'sw.js'), 'w').write(sw)
tot = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(SAL) for f in fs)
print('App lista en app/, version', ver, '·', len(arch), 'archivos ·', round(tot / 1e6, 1), 'MB')
