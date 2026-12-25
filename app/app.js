/* Indonesia 2027 · app del viaje.
   Datos fijos en viaje.json (se generan desde la web). Lo que se edita (checks, lista propia
   y opción elegida) vive en estado.json del repositorio privado indonesia-2027-datos, el mismo
   que usa el apartado Plan de la web. La clave llega dentro del enlace de invitación (#invita=...),
   que nunca viaja al servidor porque va detrás de la almohadilla. */
(function () {
  'use strict';
  var V = null;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function img(k) { return k ? 'img/' + k + '.webp' : ''; }
  var CK = '<svg viewBox="0 0 24 24"><polyline points="5 12.5 10 17 19 7"/></svg>';

  /* ---------- base de datos en GitHub ---------- */
  var DB = (function () {
    var REPO = 'alvaroalonsoorigen-eng/indonesia-2027-datos', RAMA = 'main';
    var API = 'https://api.github.com/repos/' + REPO + '/contents/estado.json';
    // Servicio propio en Cloudflare (plan gratuito). Si el dispositivo tiene código de viaje se usa
    // este servicio; si solo tiene la clave antigua de GitHub, se sigue usando GitHub.
    var SERVICIO = 'https://indonesia27.SUBDOMINIO.workers.dev';
    var LS = { est: 'indo27-estado', cola: 'indo27-cola', tok: 'indo27-token', quien: 'indo27-quien', viaje: 'indo27-viaje' };
    function viaje() { try { return localStorage.getItem(LS.viaje) || ''; } catch (e) { return ''; } }
    function cf() { return !!viaje() && SERVICIO.indexOf('SUBDOMINIO') < 0; }
    function conectado() { return cf() || !!tok(); }
    function lee(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
    function pon(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
    function tok() { try { return localStorage.getItem(LS.tok) || ''; } catch (e) { return ''; } }
    function quien() { try { return localStorage.getItem(LS.quien) || ''; } catch (e) { return ''; } }
    function dec(b) { return decodeURIComponent(escape(atob(b.replace(/\n/g, '')))); }
    function enc(t) { return btoa(unescape(encodeURIComponent(t))); }
    var vacio = { version: 1, checks: {}, pendientes: [], prefs: {}, reservas: {} };
    var base = lee(LS.est, vacio), cola = lee(LS.cola, []), ocupado = false, ultimo = null, st = { t: 'Comprobando…', c: 'wait' };
    var oyentes = [];
    function aplica(e, op) {
      e = JSON.parse(JSON.stringify(e || vacio)); if (!op) { e.checks = e.checks || {}; e.pendientes = e.pendientes || []; e.prefs = e.prefs || {}; e.reservas = e.reservas || {}; return e; } e.checks = e.checks || {}; e.pendientes = e.pendientes || []; e.prefs = e.prefs || {}; e.reservas = e.reservas || {};
      if (op.t === 'check') { if (op.v) e.checks[op.k] = op.quando || 1; else delete e.checks[op.k]; }
      else if (op.t === 'p+') { if (!e.pendientes.some(function (x) { return x.id === op.x.id; })) e.pendientes.push(op.x); }
      else if (op.t === 'p-') { e.pendientes = e.pendientes.filter(function (x) { return x.id !== op.id; }); delete e.checks['p:' + op.id]; }
      else if (op.t === 'set') { e.prefs[op.k] = op.v; }
      else if (op.t === 'res') { e.reservas[op.id] = op.v; }
      return e;
    }
    function estado() { return cola.reduce(aplica, aplica(base, null)); }
    function hora() { var d = new Date(); return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2); }
    function avisa() { oyentes.forEach(function (f) { f(); }); }
    function marca(t, c) { st = { t: t, c: c }; $$('.synccorto').forEach(function (x) { x.textContent = c === 'ok' ? 'Guardado' : c === 'err' ? 'Error' : /Guardando/.test(t) ? 'Guardando' : /Pendiente/.test(t) ? 'Pendiente' : /Comprobando/.test(t) ? '…' : 'Sin conectar'; }); $$('.synctxt').forEach(function (x) { x.textContent = t; }); $$('.dot').forEach(function (d) { d.className = 'dot ' + (c || ''); }); }
    function resumen() {
      if (!conectado()) { marca(cola.length ? 'Sin conectar: ' + cola.length + ' cambios solo aquí' : 'Sin conectar: abrid el enlace de invitación', 'wait'); return; }
      if (cola.length) { marca('Pendiente de subir: ' + cola.length, 'wait'); return; }
      marca('Guardado para los dos' + (ultimo ? ' · ' + ultimo : ''), 'ok');
    }
    function cab() { var h = { 'Accept': 'application/vnd.github+json' }; if (tok()) h.Authorization = 'Bearer ' + tok(); return h; }
    function cabCf() { return { 'Content-Type': 'application/json', 'X-Viaje': viaje() }; }
    function carga() {
      if (cf()) return fetch(SERVICIO + '/estado', { headers: cabCf(), cache: 'no-store' })
        .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (j) { base = j.estado; pon(LS.est, base); ultimo = hora(); resumen(); avisa(); })
        .catch(function (e) { if (e === 401) marca('El enlace del viaje no vale', 'err'); else resumen(); });
      return fetch(API + '?ref=' + RAMA + '&t=' + Date.now(), { headers: cab(), cache: 'no-store' })
        .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (j) { base = JSON.parse(dec(j.content)); pon(LS.est, base); ultimo = hora(); resumen(); avisa(); })
        .catch(function (e) { if (e === 401 || e === 403) marca('La clave no vale o ha caducado', 'err'); else resumen(); });
    }
    function sube(re) {
      if (ocupado || !cola.length || !conectado()) return resumen();
      ocupado = true; marca('Guardando…', 'wait');
      var env = cola.slice();
      if (cf()) {
        fetch(SERVICIO + '/cambios', { method: 'POST', headers: cabCf(), body: JSON.stringify({ quien: quien(), ops: env }) })
          .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
          .then(function (j) { base = j.estado; cola = cola.slice(env.length); pon(LS.est, base); pon(LS.cola, cola); ultimo = hora(); ocupado = false; resumen(); avisa(); if (cola.length) setTimeout(sube, 800); })
          .catch(function (e) { ocupado = false; marca(e === 401 ? 'El enlace del viaje no vale' : e === 400 ? 'Cambio no válido' : 'Sin conexión: se subirá luego', 'err'); if (e === 400) { cola = cola.slice(env.length); pon(LS.cola, cola); } else setTimeout(sube, 30000); });
        return;
      }
      fetch(API + '?ref=' + RAMA + '&t=' + Date.now(), { headers: cab(), cache: 'no-store' })
        .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (j) {
          var nuevo = env.reduce(aplica, JSON.parse(dec(j.content))), q = quien();
          return fetch(API, { method: 'PUT', headers: Object.assign({ 'Content-Type': 'application/json' }, cab()),
            body: JSON.stringify({ message: 'App: ' + env.length + ' cambios' + (q ? ' de ' + q : ''), content: enc(JSON.stringify(nuevo, null, 1)), sha: j.sha, branch: RAMA }) })
            .then(function (r) { if (!r.ok) throw r.status; base = nuevo; cola = cola.slice(env.length); pon(LS.est, base); pon(LS.cola, cola); ultimo = hora(); });
        })
        .then(function () { ocupado = false; resumen(); avisa(); if (cola.length) setTimeout(sube, 800); })
        .catch(function (e) {
          ocupado = false;
          if ((e === 409 || e === 422) && !re) { setTimeout(function () { sube(true); }, 700); return; }
          marca(e === 401 || e === 403 ? 'La clave no vale o no puede escribir' : 'Sin conexión: se subirá luego', 'err');
          setTimeout(sube, 30000);
        });
    }
    function op(o) { cola.push(o); pon(LS.cola, cola); avisa(); sube(); }
    addEventListener('online', function () { sube(); });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) carga().then(function () { sube(); }); });
    return {
      estado: estado, op: op, carga: carga, sube: sube, resumen: resumen, tok: tok, viaje: viaje, cf: cf, conectado: conectado, quien: quien, st: function () { return st; },
      on: function (f) { oyentes.push(f); },
      guardaClave: function (t, q) { try { if (t) localStorage.setItem(LS.tok, t); if (q != null) localStorage.setItem(LS.quien, q); } catch (e) {} return carga().then(function () { sube(); }); },
      olvida: function () { try { localStorage.removeItem(LS.tok); } catch (e) {} resumen(); }
    };
  })();

  /* ---------- utilidades de fechas ---------- */
  var MES = { enero: 0, febrero: 1, marzo: 2, abril: 3, mayo: 4 };
  var INI = new Date(2027, 3, 26), FIN = new Date(2027, 4, 10);
  function hoy() { var d = new Date(); d.setHours(0, 0, 0, 0); return d; }
  function fechaTarea(w) {
    w = (w || '').toLowerCase();
    if (w === 'ya') return new Date(2000, 0, 1);
    if (/antes de salir/.test(w)) return new Date(2027, 3, 25);
    var m = w.match(/(\d+) de (enero|febrero|marzo|abril|mayo)/); return m ? new Date(2027, MES[m[2]], +m[1]) : null;
  }
  function etiquetaPlazo(f) {
    if (!f) return { t: '', c: '' };
    if (f.getFullYear() < 2001) return { t: 'Ya', c: 'late' };
    var d = Math.round((f - hoy()) / 864e5);
    if (d < 0) return { t: 'Tarde', c: 'late' };
    if (d === 0) return { t: 'Hoy', c: 'late' };
    if (d <= 14) return { t: 'En ' + d + ' d', c: 'soon' };
    return { t: '', c: '' };
  }
  function opcion() { var o = DB.estado().prefs; return (o && o.opcion) || 'd'; }
  function O() { var id = opcion(); return V.opciones.filter(function (o) { return o.id === id; })[0] || V.opciones[0]; }
  function diaHoy() { var n = Math.round((hoy() - INI) / 864e5); return n >= 0 && n < O().dias.length ? n : -1; }
  function corto(f) { return f.replace(/^(Lunes|Martes|Miércoles|Jueves|Viernes|Sábado|Domingo) /, function (m) { return m.slice(0, 3).toLowerCase() + ' '; }); }
  function tareasPend() {
    var e = DB.estado();
    return V.tareas.filter(function (t) { return !e.checks[t.k]; }).length + (e.pendientes || []).filter(function (p) { return !e.checks['p:' + p.id]; }).length;
  }

  /* ---------- navegación ---------- */
  var ICO = {
    hoy: '<svg viewBox="0 0 24 24"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>',
    dias: '<svg viewBox="0 0 24 24"><rect x="3" y="4.5" width="18" height="16.5" rx="2.5"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/></svg>',
    dormir: '<svg viewBox="0 0 24 24"><path d="M3 19V7M3 14h18v5M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="2"/></svg>',
    vuelos: '<svg viewBox="0 0 24 24"><path d="M10.5 13.5 3 11l1.5-1.5 7 1L16 6a2 2 0 0 1 3 3l-4.5 4.5 1 7L14 22l-2.5-7.5L8 18v2.5L6.5 22 5 19l-3-1.5L3.5 16H6l3.5-3.5"/></svg>',
    plan: '<svg viewBox="0 0 24 24"><path d="M9 11.5 11.5 14 21 4.5"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h11"/></svg>',
    guia: '<svg viewBox="0 0 24 24"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7M8 11h5"/></svg>'
  };
  var PANT = [['hoy', 'Hoy'], ['dias', 'Días'], ['dormir', 'Dormir'], ['vuelos', 'Vuelos'], ['plan', 'Plan'], ['guia', 'Guía']];
  function pintaNav(act) {
    var n = tareasPend();
    var h = PANT.map(function (p) {
      return '<button type="button" class="tab' + (p[0] === act ? ' on' : '') + '" data-go="#' + p[0] + '" aria-label="' + p[1] + '"' + (p[0] === act ? ' aria-current="page"' : '') + '>' + ICO[p[0]] +
        '<span>' + p[1] + '</span>' + (p[0] === 'plan' && n ? '<i class="badge">' + n + '</i>' : '') + '</button>';
    }).join('');
    $('#tabs').innerHTML = h; $('#snav').innerHTML = h;
  }

  /* ---------- pantallas ---------- */
  function pHoy() {
    var e = DB.estado(), o = O(), n = diaHoy(), dh = Math.round((INI - hoy()) / 864e5);
    var hechas = V.tareas.filter(function (t) { return e.checks[t.k]; }).length, tot = V.tareas.length;
    var cuenta = n >= 0 ? '<b>' + (n + 1) + '</b><small>día de ' + o.dias.length + '</small>' : dh > 0 ? '<b>' + dh + '</b><small>' + (dh === 1 ? 'día' : 'días') + ' para salir</small>' : '<b>✓</b><small>viaje hecho</small>';
    var h = '<section class="hero fade"><img src="' + img('hero_bromo') + '" alt="Amanecer sobre el Bromo"><div class="hero-in"><div><div class="eyebrow" style="color:#a7f3d0">Java y Bali · 26 abr a 10 may 2027</div><h1>Entre templos y volcanes</h1><p>' + esc(o.nombre.replace(/^Opción \d · /, '')) + '</p></div></div><div class="count">' + cuenta + '</div></section>';
    h += '<div class="kpis"><div class="card kpi"><b>' + hechas + '/' + tot + '</b><span>hechos</span><div class="bar"><i style="width:' + Math.round(hechas / tot * 100) + '%"></i></div></div>' +
      '<div class="card kpi"><b>' + (o.dias.length - 3) + '</b><span>noches</span></div><a class="card kpi" href="#plan" style="text-decoration:none;color:inherit"><b>' + tareasPend() + '</b><span>pendientes</span></a></div>';
    if (n >= 0) {
      var D = o.dias[n];
      h += '<div class="sec"><h2>Hoy</h2></div><a class="card hoydia" href="#dia/' + D.n + '"><img src="' + img(D.foto) + '" alt=""><div><div class="eyebrow">Día ' + D.n + ' · ' + esc(corto(D.fecha)) + '</div><h3 style="font-size:17px;margin:3px 0">' + esc(D.titulo) + '</h3><div class="chips">' + D.chips.slice(0, 3).map(function (c) { return '<span class="chip">' + esc(c) + '</span>'; }).join('') + '</div></div></a>';
    }
    var prox = V.tareas.filter(function (t) { return !e.checks[t.k]; }).map(function (t) { return { t: t, f: fechaTarea(t.cuando) }; }).sort(function (a, b) { return a.f - b.f; }).slice(0, 4);
    h += '<div class="sec"><h2>Lo siguiente que toca</h2><a href="#plan">Ver todo</a></div><div class="card hoy-list"><ul class="tasks">' +
      (prox.length ? prox.map(function (x) { return tareaHTML(x.t, e); }).join('') : '<li class="empty">Todo hecho. A disfrutar.</li>') + '</ul></div>';
    h += '<div class="sec"><h2>La ruta</h2><a href="#dias">Día a día</a></div><div class="stops">' + paradas(o).map(function (p) {
      return '<a class="card stop" href="#dia/' + p.n + '"><img src="' + img(p.foto) + '" alt="" loading="lazy"><div><b>' + esc(p.t) + '</b><span>' + esc(p.f) + ' · ' + p.noches + (p.noches === 1 ? ' noche' : ' noches') + '</span></div></a>';
    }).join('') + '</div>';
    h += '<div class="sec"><h2>Vuelo</h2><a href="#vuelos">Detalles</a></div>' + vueloElegidoMini();
    return h;
  }
  function paradas(o) {
    var aloj = [];
    o.dias.forEach(function (d, i) {
      var a = d.info.filter(function (x) { return x.h === 'Alojamiento'; })[0]; if (!a) return;
      var idx = -1; V.hoteles.forEach(function (h, k) { if (a.t.indexOf(h.nombre) === 0) idx = k; });
      if (idx >= 0) aloj.push({ i: i, h: idx });
    });
    var fin = o.dias.length - 2;
    return aloj.map(function (x, k) {
      var d = o.dias[x.i], hasta = k + 1 < aloj.length ? aloj[k + 1].i : fin, alt = V.alternativas[x.h];
      return { n: d.n, t: alt ? alt.parada : V.hoteles[x.h].nombre, f: corto(d.fecha), foto: (o.dias[x.i + 1] && x.i + 1 < hasta ? o.dias[x.i + 1] : d).foto, noches: hasta - x.i };
    });
  }
  function vueloElegidoMini(entero) {
    if (entero) return '<div class="grid g2">' + V.vuelos.map(function (v) {
      return '<div class="card fl pick"><div class="fl-h"><div><div class="eyebrow">Comprado</div><h3>' + esc(v.nombre) + '</h3><div class="sm mute">' + esc(v.via) + '</div></div></div>' +
        v.legs.map(function (l) { return legHTML(l) + (l.luego ? '<div class="lay">' + esc(l.luego) + '</div>' : ''); }).join('') + '</div>';
    }).join('') + '</div>';
    return '<div class="card fl"><div class="fl-h"><div><div class="eyebrow">Billete comprado</div><h3>Barcelona a Yakarta y Bali a Barcelona</h3></div></div>' + V.vuelos.map(function (v) {
      var a = v.legs[0], b = v.legs[v.legs.length - 1];
      return legHTML({ tipo: v.nombre, sale: a.sale, escala: v.via.replace('Escala de ', ''), llega: b.llega });
    }).join('') + '</div>';
  }
  function legHTML(l) {
    return '<div class="leg"><div class="leg-l">' + esc(l.tipo) + '</div><div class="leg-r"><div class="pt"><b>' + esc(l.sale.h) + '</b><span>' + esc(l.sale.c) + '</span><small>' + esc(l.sale.d) + '</small></div>' +
      '<div class="esc">' + esc(l.escala) + '</div><div class="pt r"><b>' + esc(l.llega.h) + '</b><span>' + esc(l.llega.c) + '</span><small>' + esc(l.llega.d) + '</small></div></div></div>';
  }
  function segOpciones() {
    var id = opcion();
    return '<div class="seg" role="tablist">' + V.opciones.map(function (o) {
      return '<button type="button" role="tab" data-opcion="' + o.id + '" class="' + (o.id === id ? 'on' : '') + '" aria-selected="' + (o.id === id) + '">' + '<b class="segt">' + esc(o.nombre.replace(/^Opción (\d) · /, 'Opción $1 · ')) + '</b><small>' + esc(o.desc) + '</small></button>';
    }).join('') + '</div>';
  }
  function pDias() {
    var o = O(), n = diaHoy();
    return '<div class="fade">' + segOpciones() + '<p class="sm mute" style="margin:10px 2px 14px">La opción que elijáis se guarda para los dos.</p><div class="days">' + o.dias.map(function (d, i) {
      return '<a class="card dcard' + (i === n ? ' today' : '') + '" href="#dia/' + d.n + '"><div class="ph"><img src="' + img(d.foto) + '" alt="" loading="lazy"><span class="dnum">Día ' + d.n + '</span></div><div class="b"><span class="f">' + esc(corto(d.fecha)) + '</span><h3>' + esc(d.titulo) + '</h3><div class="chips">' +
        d.chips.slice(0, 3).map(function (c) { return '<span class="chip">' + esc(c) + '</span>'; }).join('') + (d.galeria.length ? '<span class="chip t">' + (d.galeria.length + 1) + ' fotos</span>' : '') + '</div></div></a>';
    }).join('') + '</div></div>';
  }
  var galActual = [];
  function pDia(num) {
    var o = O(), i = o.dias.findIndex(function (d) { return d.n === +num; }); if (i < 0) return pDias();
    var d = o.dias[i], ant = o.dias[i - 1], sig = o.dias[i + 1];
    galActual = [{ f: d.foto, t: d.titulo }].concat(d.galeria);
    var h = '<section class="dhero fade"><img src="' + img(d.foto) + '" alt="" data-ver="0" style="cursor:zoom-in"><a class="back" href="#dias" aria-label="Volver a los días">‹</a><div class="in"><div class="f">Día ' + d.n + ' de ' + o.dias.length + ' · ' + esc(d.fecha) + '</div><h1>' + esc(d.titulo) + '</h1></div></section>';
    h += '<div class="chips" style="margin-top:12px">' + d.chips.map(function (c) { return '<span class="chip">' + esc(c) + '</span>'; }).join('') + '</div>';
    h += '<div class="dlay"><div><div class="card"><ul class="tl">' + d.franjas.map(function (f) { return '<li><span class="h">' + esc(f.h) + '</span><p>' + esc(f.t) + '</p></li>'; }).join('') + '</ul></div>';
    if (d.galeria.length) h += '<div class="sec"><h2>Para reconocer los sitios</h2></div><div class="gal">' + d.galeria.map(function (g, k) { return '<button type="button" data-ver="' + (k + 1) + '"><img src="' + img(g.f) + '" alt="' + esc(g.t) + '" loading="lazy"><span>' + esc(g.t) + '</span></button>'; }).join('') + '</div>';
    h += '</div><div class="aside infos">' + d.info.map(function (x) {
      var ho = x.h === 'Alojamiento' ? V.hoteles.filter(function (y) { return x.t.indexOf(y.nombre) === 0; })[0] : null;
      return '<div class="card info"><h4>' + esc(x.h) + '</h4><p>' + esc(x.t) + '</p>' + (ho ? '<div class="row" style="margin-top:10px"><button type="button" class="btn small ghost" data-taxi="' + esc(ho.nombre) + '">Para el taxi</button><button type="button" class="btn small ghost" data-res="h-' + slugi(ho.nombre) + '">Reserva</button></div>' : '') + '</div>';
    }).join('') + '</div></div>';
    h += '<div class="dnav">' + (ant ? '<a class="card" href="#dia/' + ant.n + '"><small>‹ Día ' + ant.n + '</small>' + esc(ant.corto) + '</a>' : '<span></span>') + (sig ? '<a class="card r" href="#dia/' + sig.n + '"><small>Día ' + sig.n + ' ›</small>' + esc(sig.corto) + '</a>' : '') + '</div>';
    return h;
  }
  var dormirVista = 'principal';
  function vale(txt) { var id = opcion(); txt = (txt || '').toLowerCase(); if (/solo (en la )?opción 2/.test(txt)) return id === 'c'; if (/solo (en la )?opción 1/.test(txt)) return id === 'd'; return true; }
  function nochesOpcion(txt) {
    var id = opcion(), m = (txt || '').match(id === 'd' ? /opción 1: ([^.·]+)/i : /opción 2: ([^.·]+)/i);
    return m ? txt.split(/Opción 1|opción 1/)[0].replace(/[.·\s]+$/, '') + ': ' + m[1].trim() : txt;
  }
  function pDormir() {
    var h = '<div class="fade">' + segOpciones() + '<div class="filt" style="margin-top:12px"><button type="button" data-dormir="principal" class="' + (dormirVista === 'principal' ? 'on' : '') + '">Los elegidos</button><button type="button" data-dormir="alt" class="' + (dormirVista === 'alt' ? 'on' : '') + '">Más baratos y bonitos</button></div>';
    if (dormirVista === 'principal') {
      h += '<div class="grid g3" style="margin-top:12px">' + V.hoteles.filter(function (x) { return vale(x.noches); }).map(function (x) {
        var nota = x.tags.filter(function (t) { return /Booking/.test(t); })[0];
        return '<article class="card hcard"><div class="ph"><img src="' + img(x.foto) + '" alt="' + esc(x.nombre) + '" loading="lazy">' + (nota ? '<span class="score">' + esc(nota.replace(' en Booking', '')) + '</span>' : '') + '</div><div class="b"><div class="pl">' + esc(x.lugar) + '</div><h3>' + esc(x.nombre) + '</h3><p>' + esc(x.desc) + '</p>' +
          (x.noches ? '<div class="nights">' + esc(nochesOpcion(x.noches)) + '</div>' : '') + '<div class="chips">' + chipRes('h-' + slugi(x.nombre)) + '</div><div class="links"><button type="button" class="btn small" data-res="h-' + slugi(x.nombre) + '">Reserva</button><button type="button" class="btn small ghost" data-taxi="' + esc(x.nombre) + '">Para el taxi</button>' + x.links.map(function (l, k) { return '<a class="btn small' + (k ? ' ghost' : ' ghost') + '" href="' + esc(l.u) + '" target="_blank" rel="noopener">' + esc(l.t) + '</a>'; }).join('') + '</div></div></article>';
      }).join('') + '</div>';
    } else {
      h += '<p class="sm mute" style="margin:12px 2px 0">Precio de la habitación para los dos, consultado en Booking en diciembre de 2026 para vuestras fechas. Confirmadlo al reservar.</p>';
      V.alternativas.filter(function (a) { return vale(a.cuando); }).forEach(function (a) {
        h += '<div class="stopt"><h3>' + esc(a.parada) + '</h3><span>' + esc(a.cuando) + '</span></div><div class="grid g3">' + a.items.map(function (x) {
          return '<a class="card hcard" href="' + esc(x.u) + '" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="ph"><img src="' + img(x.foto) + '" alt="' + esc(x.nombre) + '" loading="lazy"><span class="score">' + esc(x.nota) + '</span><span class="price">' + esc(x.precio) + '</span></div><div class="b"><div class="pl">' + esc(x.lugar) + '</div><h3>' + esc(x.nombre) + '</h3><p>' + esc(x.desc) + '</p>' + (x.aviso ? '<div class="warn">' + esc(x.aviso) + '</div>' : '') + '<div class="pl">' + esc(x.meta) + ' · Ver en Booking ›</div></div></a>';
        }).join('') + '</div>';
      });
    }
    return h + '</div>';
  }
  function pVuelos() {
    var h = '<div class="fade"><div class="sec" style="margin-top:6px"><h2>Vuestro billete</h2></div>' + vueloElegidoMini(true);
    h += '<p class="sm mute" style="margin:10px 2px">Horas locales de cada ciudad.</p><div class="row" style="margin:0 0 12px"><button type="button" class="btn small" data-res="vuelo">Apuntar localizador y precio</button><a class="btn small ghost" href="#dia/14">Plan en Singapur</a></div>';
    h += '<div class="grid">' + V.elegido.bloques.map(function (b) { return '<details class="card acc"><summary>' + esc(b.t) + '</summary><div class="in">' + b.p.map(function (p) { return '<p>' + esc(p) + '</p>'; }).join('') + '</div></details>'; }).join('') + '</div></div>';
    return h;
  }
  function tareaHTML(t, e) {
    var on = !!e.checks[t.k], pl = on ? { t: '', c: '' } : etiquetaPlazo(fechaTarea(t.cuando));
    return '<li class="task' + (on ? ' done' : '') + '"><button type="button" class="ck' + (on ? ' on' : '') + '" data-k="' + t.k + '" aria-pressed="' + on + '" aria-label="Marcar: ' + esc(t.t) + '">' + CK + '</button><div class="task-b"><strong>' + esc(t.t) + '</strong><p>' + esc(t.d) + '</p></div>' +
      '<span class="when ' + pl.c + '">' + esc(pl.t || t.cuando) + '</span></li>';
  }
  var planFiltro = 'pend';
  function pPlan() {
    var e = DB.estado(), hechas = V.tareas.filter(function (t) { return e.checks[t.k]; }).length, tot = V.tareas.length;
    var h = '<div class="fade"><div class="card pad"><div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="font-size:19px">Que no se nos olvide nada</h2><b>' + hechas + ' de ' + tot + '</b></div><div class="bar"><i style="width:' + Math.round(hechas / tot * 100) + '%"></i></div>' +
      '<button type="button" class="syncpill" data-open="sync" style="display:flex;margin-top:12px;border:0;background:var(--sand);border-radius:10px;padding:8px 10px;gap:8px;align-items:center;font-size:12.5px;color:var(--mute);width:100%"><i class="dot"></i><span class="synctxt">' + esc(DB.st().t) + '</span><span style="margin-left:auto;color:var(--teal);font-weight:700">Ajustes</span></button></div>';
    h += '<a class="btn ghost small" href="calendario.ics" download style="margin-top:12px">Añadir las fechas al calendario del móvil, con avisos</a>';
    h += '<div class="filt" style="margin-top:14px"><button type="button" data-pf="pend" class="' + (planFiltro === 'pend' ? 'on' : '') + '">Pendientes</button><button type="button" data-pf="todo" class="' + (planFiltro === 'todo' ? 'on' : '') + '">Todo</button></div>';
    var grupos = [], idx = {};
    V.tareas.forEach(function (t) {
      if (planFiltro === 'pend' && e.checks[t.k]) return;
      var f = fechaTarea(t.cuando), g = f.getFullYear() < 2001 ? 'Cuanto antes' : t.cuando === 'Antes de salir' ? 'Antes de salir' : ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo'][f.getMonth()];
      if (!(g in idx)) { idx[g] = grupos.length; grupos.push({ g: g, t: [] }); } grupos[idx[g]].t.push(t);
    });
    h += grupos.length ? grupos.map(function (g) { return '<div class="groupt">' + g.g + '</div><div class="card"><ul class="tasks">' + g.t.map(function (t) { return tareaHTML(t, e); }).join('') + '</ul></div>'; }).join('') : '<div class="card empty" style="margin-top:12px">Todo el calendario hecho.</div>';
    var pend = (e.pendientes || []);
    h += '<div class="sec"><h2>Vuestra lista</h2></div><div class="card"><ul class="tasks">' + (pend.length ? pend.map(function (p) {
      var k = 'p:' + p.id, on = !!e.checks[k];
      return '<li class="task' + (on ? ' done' : '') + '"><button type="button" class="ck' + (on ? ' on' : '') + '" data-k="' + k + '" aria-pressed="' + on + '" aria-label="Marcar: ' + esc(p.txt) + '">' + CK + '</button><div class="task-b"><strong>' + esc(p.txt) + '</strong>' + (p.quien ? '<span class="who">' + esc(p.quien) + '</span>' : '') + '</div><button type="button" class="del" data-del="' + esc(p.id) + '" aria-label="Quitar">×</button></li>';
    }).join('') : '<li class="empty">Lo que se os ocurra y no esté en el calendario.</li>') + '</ul><form class="add" id="addf"><input id="addt" placeholder="Añadir algo por hacer" autocomplete="off" enterkeyhint="done"><button class="btn" type="submit">Añadir</button></form></div>';
    h += bloqueReservas();
    h += '<div class="sec"><h2>Plan antijetlag</h2></div><div class="card"><ul class="tl">' + V.jetlag.map(function (j) { return '<li><span class="h">' + esc(j.cuando) + '</span><p><b>' + esc(j.t) + '.</b> ' + esc(j.d) + '</p></li>'; }).join('') + '</ul></div></div>';
    return h;
  }
  function pGuia() {
    var h = '<div class="fade"><div class="gtiles">' + V.guia.map(function (g) {
      return '<a class="card gtile" href="#guia/' + g.id + '"><span class="gico">' + g.ico + '</span><div><h3>' + esc(g.t) + '</h3><p>' + esc(g.res) + '</p></div><span class="gar">›</span></a>';
    }).join('') + '</div>';
    h += '<div class="card pad" style="margin-top:16px"><div class="eyebrow">Instalarla en el móvil</div><h3 style="margin:6px 0">Funciona sin conexión</h3><p class="sm offst" id="offst">Comprobando si ya funciona sin conexión en este dispositivo…</p><p class="sm" style="margin:0">iPhone: en Safari, botón Compartir y «Añadir a pantalla de inicio». Android: menú de Chrome e «Instalar aplicación». Abridla una vez con conexión y luego va sin internet.</p></div>';
    h += '<a class="card gtile" href="../?web=1" style="margin-top:12px"><span class="gico">🗺️</span><div><h3>Web completa del viaje</h3><p>El documento largo, con mapa y toda la historia.</p></div><span class="gar">›</span></a></div>';
    return h;
  }
  function pFicha(id) {
    var g = V.guia.filter(function (x) { return x.id === id; })[0]; if (!g) return pGuia();
    var h = '<div class="fade"><a class="backrow" href="#guia">‹ Guía práctica</a><div class="fhead"><span class="gico big">' + g.ico + '</span><div><h1>' + esc(g.t) + '</h1><p>' + esc(g.res) + '</p></div></div>';
    if (g.datos) h += '<div class="facts">' + g.datos.map(function (d) { return '<div class="card fact"><span>' + esc(d[0]) + '</span><b>' + esc(d[1]) + '</b></div>'; }).join('') + '</div>';
    h += '<div class="dlay"><div>';
    if (g.hacer) h += '<div class="sec"><h2>Qué hay que hacer</h2></div><div class="card"><ul class="flist do">' + g.hacer.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>';
    if (g.contactos) h += '<div class="sec"><h2>Contactos</h2></div><div class="grid">' + g.contactos.map(function (c) {
      return '<div class="card pad"><h3 style="font-size:16px">' + esc(c.n) + '</h3><p class="sm mute" style="margin:4px 0 10px">' + esc(c.d) + '</p><div class="row"><a class="btn small" href="tel:' + c.tel + '">Llamar · ' + esc(c.telt) + '</a><a class="btn small ghost" href="mailto:' + c.mail + '">' + esc(c.mail) + '</a></div></div>';
    }).join('') + '</div>';
    if (g.platos) h += '<div class="sec"><h2>Platos para probar</h2></div><div class="grid g2">' + g.platos.map(function (p) { return '<div class="card pad"><div class="eyebrow">' + esc(p[1]) + '</div><h3 style="font-size:16px;margin:4px 0">' + esc(p[0]) + '</h3><p class="sm" style="margin:0">' + esc(p[2]) + '</p></div>'; }).join('') + '</div>';
    h += '</div><div class="aside">';
    if (g.ojo) h += '<div class="sec"><h2>Ojo con esto</h2></div><div class="card"><ul class="flist warnl">' + g.ojo.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>';
    h += '</div></div>';
    if (g.detalle) h += '<details class="card acc" style="margin-top:16px"><summary>Leer la explicación completa y las fuentes</summary><div class="in">' + g.detalle + '</div></details>';
    var i = V.guia.indexOf(g), sig = V.guia[(i + 1) % V.guia.length];
    h += '<div class="dnav"><span></span><a class="card r" href="#guia/' + sig.id + '"><small>Siguiente ›</small>' + esc(sig.t) + '</a></div></div>';
    return h;
  }

  /* ---------- reservas y presupuesto ---------- */
  var EUR_IDR = 20500;
  function listaReservas() {
    var o = opcion(), L = [
      { id: 'vuelo', t: 'Vuelo largo, ida y vuelta', g: 'Vuelos', d: 'Barcelona a Yakarta y Bali a Barcelona, por Singapur' },
      { id: 'vuelo-yogya', t: 'Vuelo Yakarta a Yogyakarta', g: 'Vuelos', d: '27 de abril, a partir de las 16:30' },
      { id: 'ave', t: 'Tren Zaragoza y Barcelona, ida y vuelta', g: 'Transporte', d: '26 de abril y 10 de mayo' },
      { id: 'tren', t: 'Tren Sancaka Yogyakarta a Surabaya', g: 'Transporte', d: '30 de abril, 6:35, app KAI Access' },
      { id: 'operador', t: 'Operador del Bromo y cruce a Bali', g: 'Transporte', d: o === 'c' ? 'Coche, jeep del amanecer, Ijen y ferry' : 'Coche, jeep del amanecer y ferry' },
      { id: 'barcos', t: 'Barcos rápidos a Nusa Penida' + (o === 'd' ? ' y Lembongan' : ''), g: 'Transporte', d: o === 'd' ? 'Kusamba a Penida, a Lembongan y vuelta a Sanur' : 'Kusamba a Penida y vuelta a Sanur' },
      { id: 'conductor-penida', t: 'Conductor en Nusa Penida', g: 'Transporte', d: (o === 'd' ? '6' : '7') + ' de mayo, con las maletas en el coche' },
      { id: 'coche-dps', t: 'Coche al aeropuerto de Bali', g: 'Transporte', d: '9 de mayo, 7:00, desde Sanur' }
    ];
    V.hoteles.filter(function (h) { return vale(h.noches); }).forEach(function (h) { L.push({ id: 'h-' + slugi(h.nombre), t: h.nombre, g: 'Hoteles', d: h.lugar, hotel: h }); });
    L.push({ id: 'borobudur', t: 'Entradas de Borobudur con subida', g: 'Entradas y extras', d: '28 de abril, turno de las 8:30' });
    L.push({ id: 'bromo', t: 'Entradas del Bromo', g: 'Entradas y extras', d: '1 de mayo, solo online y con cupo' });
    L.push({ id: 'ramayana', t: 'Ballet Ramayana', g: 'Entradas y extras', d: '28 de abril por la noche, en Purawisata' });
    L.push({ id: 'cloud-forest', t: 'Cloud Forest de Singapur', g: 'Entradas y extras', d: '9 de mayo, hacia las 17:15' });
    L.push({ id: 'seguro', t: 'Seguro de viaje', g: 'Entradas y extras', d: 'Asistencia médica y evacuación' });
    L.push({ id: 'esim', t: 'eSIM con red Telkomsel', g: 'Entradas y extras', d: 'Una por móvil' });
    return L;
  }
  function slugi(t) { return String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function res(id) { return (DB.estado().reservas || {})[id] || {}; }
  function aEuros(x) { var n = parseFloat(String(x.importe || '').replace(',', '.')); if (!n) return 0; return x.moneda === 'IDR' ? n / EUR_IDR : n; }
  function eur(n) { return Math.round(n).toLocaleString('es-ES') + ' €'; }
  var ESTADOS = { pendiente: ['Por reservar', ''], reservado: ['Reservado', 't'], pagado: ['Pagado', 't'], no: ['No hace falta', ''] };
  function chipRes(id) { var x = res(id), e = ESTADOS[x.estado || 'pendiente']; return '<span class="chip ' + e[1] + '">' + e[0] + (x.loc ? ' · ' + esc(x.loc) : '') + '</span>'; }
  function bloqueReservas() {
    var L = listaReservas(), total = 0, hechas = 0, grupos = {};
    L.forEach(function (x) { var y = res(x.id); total += aEuros(y); if (y.estado === 'reservado' || y.estado === 'pagado' || y.estado === 'no') hechas++; (grupos[x.g] = grupos[x.g] || []).push(x); });
    var h = '<div class="sec"><h2>Reservas y presupuesto</h2></div><div class="kpis" style="grid-template-columns:1fr 1fr;margin-top:0"><div class="card kpi"><b>' + hechas + '/' + L.length + '</b><span>cerradas</span><div class="bar"><i style="width:' + Math.round(hechas / L.length * 100) + '%"></i></div></div><div class="card kpi"><b>' + eur(total) + '</b><span>gastado hasta ahora, los dos</span></div></div>';
    Object.keys(grupos).forEach(function (g) {
      h += '<div class="groupt">' + g + '</div><div class="card"><ul class="tasks">' + grupos[g].map(function (x) {
        var y = res(x.id), e = aEuros(y);
        return '<li class="task rrow' + (ESTADOS[y.estado || 'pendiente'][1] || y.estado === 'no' ? ' done' : '') + '" data-res="' + x.id + '"><span class="rico ' + (ESTADOS[y.estado || 'pendiente'][1] ? 'on' : '') + '" role="button" tabindex="0" data-rq="' + x.id + '" aria-label="Marcar como hecho: ' + esc(x.t) + '">' + (y.estado === 'no' ? '×' : ESTADOS[y.estado || 'pendiente'][1] ? '✓' : '') + '</span><div class="task-b"><strong>' + esc(x.t) + '</strong><span class="who">' + esc(x.d) + '</span><div class="chips" style="margin-top:5px">' + chipRes(x.id) + (e ? '<span class="chip">' + eur(e) + '</span>' : '') + '</div></div><span class="gar">›</span></li>';
      }).join('') + '</ul></div>';
    });
    return h + '<p class="sm mute" style="margin:8px 2px 0">Tocad cada línea para apuntar el localizador y lo pagado. Las rupias se pasan a euros a 20.500 por euro.</p>';
  }
  function hojaReserva(id) {
    var x = listaReservas().filter(function (y) { return y.id === id; })[0]; if (!x) return;
    var y = res(id);
    $('#sheetBody').innerHTML = '<div class="eyebrow">' + esc(x.g) + '</div><h2 id="sheetTitle">' + esc(x.t) + '</h2><p class="sm mute" style="margin:0 0 12px">' + esc(x.d) + '</p>' +
      '<label class="sm mute" for="rEst">Estado</label><select class="field" id="rEst"><option value="pendiente">Por reservar</option><option value="reservado">Reservado</option><option value="pagado">Pagado</option><option value="no">No hace falta</option></select>' +
      '<label class="sm mute" for="rLoc">Localizador o número de reserva</label><input class="field" id="rLoc" autocomplete="off">' +
      '<div class="row" style="flex-wrap:nowrap"><div style="flex:2"><label class="sm mute" for="rImp">Importe total</label><input class="field" id="rImp" type="number" inputmode="decimal" step="0.01"></div><div style="flex:1"><label class="sm mute" for="rMon">Moneda</label><select class="field" id="rMon"><option>EUR</option><option>IDR</option></select></div></div>' +
      '<label class="sm mute" for="rNota">Nota (horario, quién lo tiene, cancelación…)</label><textarea class="field" id="rNota" rows="2"></textarea>' +
      '<div class="row"><button type="button" class="btn" id="rOk">Guardar</button>' + (x.hotel ? '<button type="button" class="btn ghost" data-taxi="' + esc(x.hotel.nombre) + '">Enseñar al conductor</button>' : '') + '<button type="button" class="btn ghost" data-close>Cerrar</button></div>' +
      (y.t ? '<p class="sm mute" style="margin-top:10px">Último cambio: ' + new Date(y.t).toLocaleString('es-ES') + (y.quien ? ', ' + esc(y.quien) : '') + '</p>' : '');
    $('#rEst').value = y.estado || 'pendiente'; $('#rLoc').value = y.loc || ''; $('#rImp').value = y.importe || ''; $('#rMon').value = y.moneda || 'EUR'; $('#rNota').value = y.nota || '';
    $('#sheet').hidden = false;
    $('#rOk').onclick = function () { DB.op({ t: 'res', id: id, v: { estado: $('#rEst').value, loc: $('#rLoc').value.trim(), importe: $('#rImp').value, moneda: $('#rMon').value, nota: $('#rNota').value.trim(), t: Date.now(), quien: DB.quien() } }); cierraSheet(); toast('Reserva guardada'); };
  }

  /* ---------- modo taxista ---------- */
  function taxista(nombre) {
    var h = V.hoteles.filter(function (x) { return x.nombre === nombre; })[0]; if (!h) return;
    var zona = h.lugar.split('·').map(function (s) { return s.trim(); });
    var q = encodeURIComponent(h.nombre + ', ' + zona[0]);
    $('#sheetBody').innerHTML = '<div class="taxi"><div class="eyebrow">Enseñad esta pantalla al conductor</div><p class="taxi-f">Tolong antar saya ke:</p><p class="taxi-n">' + esc(h.nombre) + '</p><p class="taxi-z">' + esc(zona.join(', ')) + '</p><p class="sm mute">«Por favor, lléveme a». Si el conductor no lo conoce, abrid el mapa y enseñádselo.</p></div>' +
      '<div class="row"><a class="btn" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=' + q + '">Abrir en Google Maps</a><button type="button" class="btn ghost" data-close>Cerrar</button></div>';
    $('#sheet').hidden = false;
  }

  /* ---------- buscador ---------- */
  function abreBusca() {
    $('#sheetBody').innerHTML = '<h2 id="sheetTitle">Buscar en el viaje</h2><input class="field" id="bq" type="search" placeholder="Bromo, visado, ferry, mantas…" autocomplete="off" enterkeyhint="search"><div id="bres" class="bres"></div>';
    $('#sheet').hidden = false; var i = $('#bq'); setTimeout(function () { i.focus(); }, 50);
    i.oninput = function () { pintaBusca(i.value); };
  }
  function norm(t) { return String(t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function pintaBusca(q) {
    q = norm(q.trim()); var out = [];
    if (q.length >= 2) {
      O().dias.forEach(function (d) { var txt = [d.titulo, d.chips.join(' '), d.franjas.map(function (f) { return f.t; }).join(' '), d.info.map(function (f) { return f.t; }).join(' '), d.galeria.map(function (g) { return g.t; }).join(' ')].join(' '); if (norm(txt).indexOf(q) >= 0) out.push({ h: '#dia/' + d.n, e: 'Día ' + d.n + ' · ' + corto(d.fecha), t: d.titulo }); });
      V.guia.forEach(function (g) { var txt = [g.t, g.res, (g.hacer || []).join(' '), (g.ojo || []).join(' '), (g.datos || []).map(function (x) { return x.join(' '); }).join(' '), (g.platos || []).map(function (x) { return x.join(' '); }).join(' ')].join(' '); if (norm(txt).indexOf(q) >= 0) out.push({ h: '#guia/' + g.id, e: 'Guía', t: g.t }); });
      V.hoteles.forEach(function (x) { if (norm(x.nombre + ' ' + x.lugar + ' ' + x.desc).indexOf(q) >= 0) out.push({ h: '#dormir', e: 'Hotel', t: x.nombre }); });
      V.tareas.forEach(function (x) { if (norm(x.t + ' ' + x.d).indexOf(q) >= 0) out.push({ h: '#plan', e: 'Plan · ' + x.cuando, t: x.t }); });
    }
    $('#bres').innerHTML = q.length < 2 ? '<p class="sm mute">Escribid al menos dos letras.</p>' : out.length ? out.slice(0, 30).map(function (x) { return '<a class="bhit" href="' + x.h + '" data-close><small>' + esc(x.e) + '</small>' + esc(x.t) + '</a>'; }).join('') : '<p class="sm mute">Nada con esa palabra.</p>';
  }

  /* ---------- hoja de ajustes ---------- */
  function enlaceInv() { return location.origin + location.pathname + (DB.cf() ? '?v=' + encodeURIComponent(DB.viaje()) : '?k=' + encodeURIComponent(DB.tok())); }
  function abreSync() {
    var t = DB.conectado();
    var h = '<h2 id="sheetTitle">Guardar para los dos</h2><div class="status"><i class="dot"></i><span class="synctxt">' + esc(DB.st().t) + '</span></div>';
    if (t) {
      h += '<p class="sm">Este dispositivo está conectado: lo que marquéis o añadáis se guarda en la base de datos y el otro lo ve al abrir la app.</p>' +
        '<div class="card pad" style="background:var(--tealbg);border-color:#b7e4dc;margin:12px 0"><b>Invitar a quien viaja contigo</b><p class="sm" style="margin:4px 0 10px">Mándale este enlace. Al abrirlo queda conectado, sin cuenta ni contraseña. Podéis pasarlo a quien queráis: solo sirve para marcar y apuntar cosas del viaje, no puede tocar la app y cada cambio queda guardado.</p>' +
        '<div class="row"><button type="button" class="btn" id="invShare">Compartir enlace</button><button type="button" class="btn ghost" id="invCopy">Copiar</button></div></div>';
    } else {
      h += '<p class="sm">Para guardar juntos, abrid el <b>enlace de invitación</b> que os haya mandado quien organiza el viaje. Mientras tanto, todo funciona y los cambios se quedan en este dispositivo.</p>' +
        '<details style="margin:10px 0"><summary class="sm" style="cursor:pointer;font-weight:700">Soy quien organiza: crear la clave (una sola vez)</summary><ol><li>En GitHub: Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.</li><li>Repository access: Only select repositories, y elegid solo <b>indonesia-2027-datos</b>. Permissions: Contents, <b>Read and write</b>. Caducidad: hasta después del viaje.</li><li>Pegad la clave aquí y guardad. Después aparecerá el botón para compartir el enlace de invitación.</li></ol>' +
        '<input class="field" id="tokIn" type="password" placeholder="Clave de GitHub (github_pat_…)" autocomplete="off"></details>';
    }
    h += '<label class="sm mute" for="quienIn">Tu nombre (aparece en lo que añadas a la lista)</label><input class="field" id="quienIn" placeholder="Por ejemplo, Álvaro" value="' + esc(DB.quien()) + '">' +
      '<div class="row"><button type="button" class="btn" id="tokSave">Guardar</button>' + (t ? '<button type="button" class="btn ghost" id="tokDel">Desconectar este dispositivo</button>' : '') + '<button type="button" class="btn ghost" data-close>Cerrar</button></div>';
    $('#sheetBody').innerHTML = h; $('#sheet').hidden = false; DB.resumen();
    $('#tokSave').onclick = function () { var ti = $('#tokIn'), v = ti ? ti.value.trim() : '', q = $('#quienIn').value.trim(); DB.guardaClave(v, q).then(function () { toast(v ? 'Conectado' : 'Guardado'); if (v) abreSync(); else cierraSheet(); }); };
    var d = $('#tokDel'); if (d) d.onclick = function () { DB.olvida(); toast('Dispositivo desconectado'); cierraSheet(); };
    var sh = $('#invShare'); if (sh) sh.onclick = function () { var u = enlaceInv(); if (navigator.share) navigator.share({ title: 'Indonesia 2027', text: 'La app de nuestro viaje a Indonesia. Ábrela y quedas conectado:', url: u }).catch(function () {}); else copia(u); };
    var cp = $('#invCopy'); if (cp) cp.onclick = function () { copia(enlaceInv()); };
  }
  function copia(u) { (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { toast('Enlace copiado'); }, function () { prompt('Copia este enlace:', u); }); }
  function cierraSheet() { $('#sheet').hidden = true; }
  var tt; function toast(t) { var x = $('#toast'); x.textContent = t; x.hidden = false; clearTimeout(tt); tt = setTimeout(function () { x.hidden = true; }, 2200); }

  /* ---------- visor ---------- */
  var vi = 0;
  function ver(i) { vi = (i + galActual.length) % galActual.length; var g = galActual[vi]; var v = $('#viewer'); $('img', v).src = img(g.f); $('img', v).alt = g.t; $('.v-cap', v).textContent = g.t + '  ·  ' + (vi + 1) + '/' + galActual.length; v.hidden = false; }
  function cierraVer() { $('#viewer').hidden = true; }

  /* ---------- router ---------- */
  var TIT = { hoy: 'Inicio', dias: 'Día a día', dormir: 'Dónde dormimos', vuelos: 'Vuelos', plan: 'Plan', guia: 'Guía práctica' };
  var actual = '';
  function ruta() {
    var h = (location.hash || '#hoy').slice(1), p = h.split('/'), scr = p[0], html;
    if (scr === 'dia') { html = pDia(p[1]); scr = 'dias'; }
    else if (scr === 'dias') html = pDias(); else if (scr === 'dormir') html = pDormir(); else if (scr === 'vuelos') html = pVuelos();
    else if (scr === 'plan') html = pPlan(); else if (scr === 'guia') html = p[1] ? pFicha(p[1]) : pGuia(); else { scr = 'hoy'; html = pHoy(); }
    $('#app').innerHTML = html; pintaNav(scr);
    var off = $('#offst'); if (off && window.caches) caches.keys().then(function (k) { var ok = k.some(function (x) { return x.indexOf('indo27-') === 0; }); off.textContent = ok ? '✓ Lista: en este dispositivo ya funciona sin conexión.' : 'Todavía no está guardada para usar sin conexión: abridla una vez con internet.'; off.className = 'sm offst ' + (ok ? 'ok' : ''); });
    var d = p[0] === 'dia' ? O().dias.filter(function (x) { return x.n === +p[1]; })[0] : null;
    var gf = scr === 'guia' && p[1] ? V.guia.filter(function (x) { return x.id === p[1]; })[0] : null;
    $('#toptitle').textContent = d ? 'Día ' + d.n + ' · ' + d.corto : gf ? gf.t : scr === 'hoy' ? 'Indonesia 2027' : TIT[scr];
    document.title = (d ? d.corto : TIT[scr]) + ' · Indonesia 2027';
    DB.resumen();
    if (h !== actual) { scrollTo(0, 0); actual = h; }
  }
  function repinta() { var y = scrollY; ruta(); scrollTo(0, y); }

  /* ---------- eventos ---------- */
  document.addEventListener('click', function (ev) {
    var t = ev.target;
    var go = t.closest('[data-go]'); if (go) { location.hash = go.getAttribute('data-go'); return; }
    var rq = t.closest('[data-rq]'); if (rq) { var id = rq.getAttribute('data-rq'), y = Object.assign({}, res(id)), hecho = ESTADOS[y.estado || 'pendiente'][1]; y.estado = hecho ? 'pendiente' : 'reservado'; y.t = Date.now(); y.quien = DB.quien(); if (navigator.vibrate) navigator.vibrate(8); DB.op({ t: 'res', id: id, v: y }); return; }
    var ck = t.closest('.ck[data-k]'); if (ck) { var k = ck.getAttribute('data-k'), on = !DB.estado().checks[k]; if (navigator.vibrate) navigator.vibrate(8); DB.op({ t: 'check', k: k, v: on, quando: new Date().toISOString().slice(0, 10) }); return; }
    var dl = t.closest('[data-del]'); if (dl) { DB.op({ t: 'p-', id: dl.getAttribute('data-del') }); toast('Quitado de la lista'); return; }
    var op = t.closest('[data-opcion]'); if (op) { DB.op({ t: 'set', k: 'opcion', v: op.getAttribute('data-opcion') }); return; }
    var dm = t.closest('[data-dormir]'); if (dm) { dormirVista = dm.getAttribute('data-dormir'); repinta(); return; }
    var pf = t.closest('[data-pf]'); if (pf) { planFiltro = pf.getAttribute('data-pf'); repinta(); return; }
    var rs = t.closest('[data-res]'); if (rs) { hojaReserva(rs.getAttribute('data-res')); return; }
    var tx = t.closest('[data-taxi]'); if (tx) { taxista(tx.getAttribute('data-taxi')); return; }
    if (t.closest('[data-busca]')) { abreBusca(); return; }
    var tb = t.closest('.task-b'); if (tb && tb.querySelector('p')) { tb.classList.toggle('abierta'); return; }
    var vr = t.closest('[data-ver]'); if (vr) { ver(+vr.getAttribute('data-ver')); return; }
    if (t.closest('[data-open="sync"]')) { abreSync(); return; }
    if (t.closest('[data-close]')) { cierraSheet(); if (t.closest('a[href]')) return; return; }
    if (t.closest('.v-close')) { cierraVer(); return; }
    if (t.closest('.v-prev')) { ver(vi - 1); return; }
    if (t.closest('.v-next')) { ver(vi + 1); return; }
    if (t.id === 'viewer') cierraVer();
  });
  document.addEventListener('submit', function (ev) {
    if (ev.target.id !== 'addf') return; ev.preventDefault();
    var i = $('#addt'), v = i.value.trim(); if (!v) return;
    DB.op({ t: 'p+', x: { id: Date.now().toString(36), txt: v, quien: DB.quien() } }); toast('Añadido a vuestra lista');
    setTimeout(function () { var n = $('#addt'); if (n) n.focus(); }, 30);
  });
  document.addEventListener('keydown', function (e) {
    if (!$('#viewer').hidden) { if (e.key === 'Escape') cierraVer(); if (e.key === 'ArrowLeft') ver(vi - 1); if (e.key === 'ArrowRight') ver(vi + 1); }
    else if (!$('#sheet').hidden && e.key === 'Escape') cierraSheet();
  });
  var sx = null;
  $('#viewer').addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  $('#viewer').addEventListener('touchend', function (e) { if (sx == null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) ver(vi + (dx < 0 ? 1 : -1)); sx = null; });
  addEventListener('scroll', function () { $('.top').classList.toggle('scrolled', scrollY > 4); }, { passive: true });
  addEventListener('hashchange', ruta);
  DB.on(function () { if (!$('#addt') || document.activeElement !== $('#addt')) repinta(); else pintaNav((location.hash.slice(1).split('/')[0]) || 'hoy'); });

  (function () {
    // Enlace único: #invita=CLAVE (o ?k=CLAVE). Se guarda la clave y, en iPhone, se deja en la
    // dirección para que "Añadir a pantalla de inicio" la conserve (allí la app instalada no
    // comparte memoria con Safari). En Android y ordenador la memoria es compartida.
    var mv = location.search.match(/[?&]v=([\w-]{24,})/) || location.hash.match(/viaje=([\w-]{24,})/);
    var m = location.hash.match(/invita=([^&]+)/) || location.search.match(/[?&]k=([^&]+)/);
    var ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    var instalada = window.navigator.standalone || matchMedia('(display-mode: standalone)').matches;
    if (mv || m) {
      var lsk = mv ? 'indo27-viaje' : 'indo27-token', nueva = decodeURIComponent((mv || m)[1]), antes = null;
      try { antes = localStorage.getItem(lsk); localStorage.setItem(lsk, nueva); } catch (e) {}
      var dest = location.pathname + (ios && !instalada ? (mv ? '?v=' : '?k=') + encodeURIComponent(nueva) : '') + (/invita=|viaje=/.test(location.hash) ? '#hoy' : (location.hash || '#hoy'));
      history.replaceState(null, '', dest);
      if (antes !== nueva) setTimeout(function () { toast(ios && !instalada ? 'Conectado. Para tenerla como app: Compartir y "Añadir a pantalla de inicio"' : 'Conectado: ya guardáis juntos'); }, 600);
    }
    // En iPhone, sin el manifiesto la app instalada abre la dirección actual, con la clave dentro.
    if (ios && !instalada && /[?&][kv]=/.test(location.search)) { var mf = document.querySelector('link[rel="manifest"]'); if (mf) mf.remove(); }
  })();
  fetch('viaje.json').then(function (r) { return r.json(); }).then(function (j) {
    V = j; try { ruta(); } catch (e) { console.error(e); }
    DB.carga().then(function () { DB.sube(); });
  }, function () { return Promise.reject(); }).catch(function () { $('#app').innerHTML = '<div class="card empty" style="margin-top:20px">No se han podido cargar los datos del viaje. Abrid la app una vez con conexión.</div>'; });
  if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js').catch(function () {});
})();
