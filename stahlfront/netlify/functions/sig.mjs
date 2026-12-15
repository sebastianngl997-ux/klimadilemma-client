// Vermittler ("Briefkasten") für den Online-Mehrspieler.
// Das Spiel selbst läuft auf den PCs; hier werden nur die kurzen Verbindungsangebote (WebRTC)
// zwischen den Spielern hinterlegt und abgeholt. Danach spielen die PCs direkt miteinander.
//   POST /sig?room=R   Körper {to,from,data}  -> legt eine Nachricht für "to" ab
//   GET  /sig?room=R&me=ID                    -> holt alle Nachrichten für ID ab (und löscht sie)
//   GET  /sig?info=1                          -> {ips:[]} (nur im LAN-Server sinnvoll)
import { getStore } from '@netlify/blobs';

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
  'Cache-Control': 'no-store',
};
const ok = (body, status = 200) =>
  new Response(typeof body === 'string' ? body : JSON.stringify(body), {
    status, headers: { ...CORS, 'Content-Type': 'application/json' },
  });
const clean = (s) => String(s || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 40);
const MAXAGE = 5 * 60 * 1000; // ältere Nachrichten verfallen

export default async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  const u = new URL(req.url);
  if (u.searchParams.has('info')) return ok({ ips: [] });
  const room = clean(u.searchParams.get('room'));
  if (!room) return ok({ err: 'room' }, 400);
  const store = getStore({ name: 'kk-sig', consistency: 'strong' });

  if (req.method === 'POST') {
    const txt = await req.text();
    if (txt.length > 64 * 1024) return ok({ err: 'zu groß' }, 413);
    let to = '';
    try { to = clean(JSON.parse(txt).to); } catch { return ok({ err: 'json' }, 400); }
    if (!to) return ok({ err: 'to' }, 400);
    const key = `${room}/${to}/${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
    await store.set(key, txt);
    return ok({ ok: 1 });
  }

  const me = clean(u.searchParams.get('me'));
  if (!me) return ok({ err: 'me' }, 400);
  const { blobs } = await store.list({ prefix: `${room}/${me}/` });
  blobs.sort((a, b) => (a.key < b.key ? -1 : 1));
  const out = [];
  const now = Date.now();
  for (const b of blobs) {
    const t = parseInt(b.key.split('/')[2], 10) || 0;
    if (now - t < MAXAGE) {
      const v = await store.get(b.key);
      if (v) out.push(v);
    }
    await store.delete(b.key);
  }
  return ok('[' + out.join(',') + ']');
};

export const config = { path: '/sig' };
