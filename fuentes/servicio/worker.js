/* Servicio de datos compartidos del viaje a Indonesia (Cloudflare Workers + D1, plan gratuito).
   El viaje se identifica con un código secreto largo que va en el enlace de la app; aquí solo
   se guarda su hash. El servicio no acepta un estado entero: recibe cambios sueltos de tipos
   conocidos, los comprueba y los aplica él mismo, así nadie con el enlace puede romper los datos.
     GET  /estado    cabecera X-Viaje         -> {estado, version}
     POST /cambios   cabecera X-Viaje         cuerpo {quien, ops:[...]}  -> {estado, version}
     POST /viaje     cabecera X-Alta          cuerpo {estado?} -> {codigo}   (solo quien despliega)
     GET  /historial cabecera X-Alta, ?viaje=código -> últimos 200 cambios */
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET,POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type,X-Viaje,X-Alta', 'Access-Control-Max-Age': '86400' };
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...CORS } });
const hash = async t => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(x => x.toString(16).padStart(2, '0')).join('');
const txt = (v, n) => typeof v === 'string' ? v.slice(0, n) : '';
const clave = v => typeof v === 'string' && /^[\w:.\-]{1,80}$/.test(v);
const vacio = () => ({ version: 1, checks: {}, pendientes: [], prefs: {}, reservas: {} });

function normal(e) {
  e = e && typeof e === 'object' ? e : {};
  const n = vacio();
  for (const [k, v] of Object.entries(e.checks || {})) if (clave(k)) n.checks[k] = typeof v === 'number' || typeof v === 'string' ? v : 1;
  n.pendientes = (Array.isArray(e.pendientes) ? e.pendientes : []).filter(x => x && clave(x.id)).slice(0, 300).map(x => ({ id: x.id, txt: txt(x.txt, 300), quien: txt(x.quien, 40) }));
  for (const [k, v] of Object.entries(e.prefs || {})) if (clave(k) && (typeof v === 'string' || typeof v === 'number' || typeof v === 'boolean')) n.prefs[k] = typeof v === 'string' ? v.slice(0, 80) : v;
  for (const [k, v] of Object.entries(e.reservas || {})) if (clave(k) && v && typeof v === 'object') n.reservas[k] = reserva(v);
  return n;
}
function reserva(v) {
  return { estado: ['pendiente', 'reservado', 'pagado', 'no'].includes(v.estado) ? v.estado : 'pendiente', loc: txt(v.loc, 60), importe: Number.isFinite(+v.importe) ? Math.max(0, Math.min(+v.importe, 1e9)) : 0,
    moneda: v.moneda === 'IDR' ? 'IDR' : 'EUR', nota: txt(v.nota, 300), t: Number.isFinite(+v.t) ? +v.t : 0, quien: txt(v.quien, 40) };
}
// Aplica un cambio comprobado. Devuelve false si el cambio no es válido (se ignora).
function aplica(e, op) {
  if (!op || typeof op !== 'object') return false;
  if (op.t === 'check' && clave(op.k)) { if (op.v) e.checks[op.k] = typeof op.quando === 'string' ? op.quando.slice(0, 40) : 1; else delete e.checks[op.k]; return true; }
  if (op.t === 'p+' && op.x && clave(op.x.id) && e.pendientes.length < 300) { if (!e.pendientes.some(x => x.id === op.x.id)) e.pendientes.push({ id: op.x.id, txt: txt(op.x.txt, 300), quien: txt(op.x.quien, 40) }); return true; }
  if (op.t === 'p-' && clave(op.id)) { e.pendientes = e.pendientes.filter(x => x.id !== op.id); delete e.checks['p:' + op.id]; return true; }
  if (op.t === 'set' && clave(op.k) && ['string', 'number', 'boolean'].includes(typeof op.v)) { e.prefs[op.k] = typeof op.v === 'string' ? op.v.slice(0, 80) : op.v; return true; }
  if (op.t === 'res' && clave(op.id) && op.v && typeof op.v === 'object') { e.reservas[op.id] = reserva(op.v); return true; }
  return false;
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { headers: CORS });
    const alta = env.ALTA && req.headers.get('X-Alta') === env.ALTA;
    try {
      if (url.pathname === '/viaje' && req.method === 'POST') {
        if (!alta) return json({ error: 'no autorizado' }, 401);
        const b = await req.json().catch(() => ({}));
        const codigo = [...crypto.getRandomValues(new Uint8Array(18))].map(x => x.toString(16).padStart(2, '0')).join('');
        await env.DB.prepare('INSERT INTO estado (viaje, json, version) VALUES (?, ?, 1)').bind(await hash(codigo), JSON.stringify(normal(b.estado))).run();
        return json({ codigo });
      }
      if (url.pathname === '/historial' && req.method === 'GET') {
        if (!alta) return json({ error: 'no autorizado' }, 401);
        const r = await env.DB.prepare('SELECT cuando, quien, ops FROM historial WHERE viaje = ? ORDER BY id DESC LIMIT 200').bind(await hash(url.searchParams.get('viaje') || '')).all();
        return json(r.results);
      }
      if (url.pathname !== '/estado' && url.pathname !== '/cambios') return json({ error: 'no existe' }, 404);
      const cod = req.headers.get('X-Viaje') || '';
      if (cod.length < 24) return json({ error: 'falta el código del viaje' }, 401);
      const id = await hash(cod);
      let cuerpo = null;
      for (let intento = 0; intento < 4; intento++) {
        const fila = await env.DB.prepare('SELECT json, version FROM estado WHERE viaje = ?').bind(id).first();
        if (!fila) return json({ error: 'viaje desconocido' }, 401);
        const e = normal(JSON.parse(fila.json));
        if (req.method === 'GET' && url.pathname === '/estado') return json({ estado: e, version: fila.version });
        if (req.method !== 'POST' || url.pathname !== '/cambios') return json({ error: 'método no permitido' }, 405);
        if (!intento) cuerpo = await req.json().catch(() => null); const b = cuerpo;
        if (!b || !Array.isArray(b.ops) || b.ops.length > 200) return json({ error: 'cuerpo no válido' }, 400);
        const validas = b.ops.filter(op => aplica(e, op));
        if (!validas.length) return json({ estado: e, version: fila.version });
        const texto = JSON.stringify(e);
        if (texto.length > 400000) return json({ error: 'demasiado grande' }, 413);
        const r = await env.DB.prepare('UPDATE estado SET json = ?, version = version + 1, cambiado = CURRENT_TIMESTAMP WHERE viaje = ? AND version = ?').bind(texto, id, fila.version).run();
        if (!r.meta.changes) continue; // otro móvil guardó a la vez: se vuelve a aplicar sobre lo nuevo
        await env.DB.prepare('INSERT INTO historial (viaje, quien, ops) VALUES (?, ?, ?)').bind(id, txt(b.quien, 40), JSON.stringify(validas)).run();
        return json({ estado: e, version: fila.version + 1 });
      }
      return json({ error: 'mucho tráfico, reintentad' }, 503);
    } catch (err) { return json({ error: 'fallo del servicio' }, 500); }
  }
};
