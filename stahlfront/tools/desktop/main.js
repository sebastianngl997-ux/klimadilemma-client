// Kommando & Kontrolle als eigenständiges PC-Programm (Electron).
// Startet einen kleinen eingebauten Server (Spieldateien + Heimnetz-Briefkasten unter /sig)
// und zeigt das Spiel in einem eigenen Fenster, ohne Browser.
// Spielstände liegen neben dem Programm im Ordner "Spielstaende", wandern also mit dem USB-Stick mit.
const { app, BrowserWindow, Menu, shell } = require('electron');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');

const EXE_DIR = process.env.PORTABLE_EXECUTABLE_DIR || path.dirname(process.execPath);
try { const d = path.join(EXE_DIR, 'Spielstaende'); fs.mkdirSync(d, { recursive: true }); fs.accessSync(d, fs.constants.W_OK); app.setPath('userData', d); } catch (e) { /* schreibgeschützt: Standardordner */ }

// Flüssige Darstellung: Grafikkarte nutzen, Bildrate nicht drosseln, wenn das Fenster im Hintergrund ist
app.commandLine.appendSwitch('ignore-gpu-blocklist');
app.commandLine.appendSwitch('enable-gpu-rasterization');
app.commandLine.appendSwitch('disable-renderer-backgrounding');
app.commandLine.appendSwitch('disable-background-timer-throttling');
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
app.commandLine.appendSwitch('disable-component-update');

const ROOT = path.join(__dirname, 'spiel');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.webmanifest': 'application/manifest+json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.css': 'text/css', '.svg': 'image/svg+xml', '.txt': 'text/plain; charset=utf-8' };
const BOX = new Map();
const lanIps = () => Object.values(os.networkInterfaces()).flat().filter(i => i && i.family === 'IPv4' && !i.internal).map(i => i.address);
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Allow-Private-Network': 'true' };
const json = (res, obj, code = 200) => { res.writeHead(code, { ...CORS, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(obj)); };

function handle(req, res) {
  const u = new URL(req.url, 'http://x');
  if (req.method === 'OPTIONS') { res.writeHead(204, CORS); return res.end(); }
  if (u.pathname === '/sig') {
    if (req.method === 'POST') {
      let body = ''; req.on('data', c => { body += c; if (body.length > 256 * 1024) req.destroy(); });
      req.on('end', () => {
        let m; try { m = JSON.parse(body || '{}'); } catch (e) { return json(res, { error: 'kaputt' }, 400); }
        const key = (u.searchParams.get('room') || '') + '|' + String(m.to || '');
        const box = BOX.get(key) || []; box.push({ from: m.from, data: m.data, t: Date.now() / 1000 }); BOX.set(key, box.slice(-500));
        json(res, { ok: true });
      });
      return;
    }
    if (u.searchParams.has('info')) return json(res, { ips: lanIps() });
    const key = (u.searchParams.get('room') || '') + '|' + (u.searchParams.get('me') || '');
    const msgs = BOX.get(key) || []; BOX.delete(key); return json(res, msgs);
  }
  let rel = decodeURIComponent(u.pathname); if (rel.endsWith('/')) rel += 'index.html';
  const file = path.normalize(path.join(ROOT, rel));
  if (!file.startsWith(ROOT)) { res.writeHead(404); return res.end(); }
  fs.stat(file, (err, st) => {
    if (err || !st.isFile()) { res.writeHead(404); return res.end('nicht gefunden'); }
    const ext = path.extname(file).toLowerCase(), h = { 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Content-Length': st.size, 'Accept-Ranges': 'bytes' };
    if (/index\.html$|version\.json$|sw\.js$/.test(file)) h['Cache-Control'] = 'no-cache';
    const range = req.headers.range && /bytes=(\d*)-(\d*)/.exec(req.headers.range);
    if (range) { const s = range[1] ? +range[1] : 0, e = range[2] ? +range[2] : st.size - 1;
      return send(file, { res, h: { ...h, 'Content-Length': e - s + 1, 'Content-Range': `bytes ${s}-${e}/${st.size}` } }, 206, { start: s, end: e }); }
    send(file, { res, h }, 200, {});
  });
}

// Datei ausliefern. Liegt das Spiel in OneDrive/Dropbox, kann eine Datei beim Synchronisieren kurz gesperrt
// oder nur als Platzhalter vorhanden sein: dann bis zu 4-mal kurz warten und neu versuchen, statt abzustürzen.
function send(file, head, code, opt, tries = 0) {
  const st = fs.createReadStream(file, opt);
  st.once('open', () => { head.res.writeHead(code, head.h); st.pipe(head.res); });
  st.once('error', err => {
    if (head.res.headersSent) { head.res.destroy(); return; }
    if (tries < 4) return setTimeout(() => send(file, head, code, opt, tries + 1), 250 * (tries + 1));
    head.res.writeHead(503); head.res.end('Datei gerade nicht lesbar');
  });
}
process.on('uncaughtException', e => { try { fs.appendFileSync(path.join(EXE_DIR, 'fehler.log'), new Date().toISOString() + ' ' + (e && e.stack || e) + '\n'); } catch (x) { } });

function listen(port) {
  return new Promise((ok, no) => { const s = http.createServer(handle); s.once('error', no); s.listen(port, '0.0.0.0', () => ok(s)); });
}

app.whenReady().then(async () => {
  let port = 0;
  for (let p = 8765; p <= 8785 && !port; p++) { try { await listen(p); port = p; } catch (e) { } }
  if (!port) { const { dialog } = require('electron'); dialog.showErrorBox('Kommando & Kontrolle', 'Kein freier Netzwerk-Port (8765–8785) gefunden.'); return app.quit(); }
  Menu.setApplicationMenu(null);
  const win = new BrowserWindow({ width: 1600, height: 900, minWidth: 1024, minHeight: 640, backgroundColor: '#0b0e11', title: 'Kommando & Kontrolle', autoHideMenuBar: true, show: false,
    icon: path.join(ROOT, 'icons', 'icon-512.png'), webPreferences: { backgroundThrottling: false, spellcheck: false } });
  win.once('ready-to-show', () => { win.maximize(); win.show(); });
  // F11: Vollbild an/aus
  win.webContents.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && i.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); } });
  // Links nach außen im normalen Browser öffnen
  win.webContents.setWindowOpenHandler(({ url }) => { if (!/^http:\/\/(localhost|127\.0\.0\.1)/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.loadURL(`http://localhost:${port}/index.html`);
});
app.on('window-all-closed', () => app.quit());
