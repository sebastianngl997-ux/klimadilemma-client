#!/usr/bin/env python3
"""Kommando & Kontrolle: kleiner Webserver für Spiel und Heimnetz-Mehrspieler.
Liefert den Spielordner aus und stellt unter /sig einen Briefkasten bereit, über den
sich die Rechner im Heimnetz finden (und notfalls Spielzüge austauschen)."""
import json, os, socket, sys, threading, time, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if os.path.basename(os.path.dirname(os.path.abspath(__file__))) == 'start' else os.getcwd()
BOX, LOCK = {}, threading.Lock()


def lan_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('10.255.255.255', 1))
        ips.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(i[4][0])
    except OSError:
        pass
    return sorted(i for i in ips if not i.startswith('127.'))


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, *a):
        pass

    def cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Private-Network', 'true')

    def end_headers(self):
        if self.path.endswith(('index.html', '/', 'version.json', 'sw.js')):
            self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def reply(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.cors()
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(b)

    def do_OPTIONS(self):
        self.send_response(204)
        self.cors()
        self.end_headers()

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == '/sig':
            q = parse_qs(u.query)
            if 'info' in q:
                return self.reply({'ips': lan_ips()})
            key = q.get('room', [''])[0] + '|' + q.get('me', [''])[0]
            with LOCK:
                msgs = BOX.pop(key, [])
            return self.reply(msgs)
        return super().do_GET()

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != '/sig':
            return self.reply({'error': 'unbekannt'}, 404)
        n = int(self.headers.get('Content-Length') or 0)
        if n > 256 * 1024:
            return self.reply({'error': 'zu groß'}, 413)
        try:
            m = json.loads(self.rfile.read(n) or b'{}')
        except ValueError:
            return self.reply({'error': 'kaputt'}, 400)
        room = parse_qs(u.query).get('room', [''])[0]
        key = room + '|' + str(m.get('to', ''))
        with LOCK:
            box = BOX.setdefault(key, [])
            box.append({'from': m.get('from'), 'data': m.get('data'), 't': time.time()})
            del box[:-500]
        return self.reply({'ok': True})


def main():
    srv = None
    for port in range(8765, 8786):
        try:
            srv = ThreadingHTTPServer(('0.0.0.0', port), H)
            break
        except OSError:
            continue
    if not srv:
        sys.exit('Kein freier Port zwischen 8765 und 8785 gefunden.')
    port = srv.server_address[1]
    url = f'http://localhost:{port}/index.html'
    print(f'Kommando & Kontrolle läuft: {url}')
    for ip in lan_ips():
        print(f'Im Heimnetz erreichbar unter: {ip}:{port}')
    print('Dieses Fenster offen lassen, solange gespielt wird. Beenden mit Strg+C.')
    if '--no-browser' not in sys.argv:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
