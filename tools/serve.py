#!/usr/bin/env python3
"""Serve the static game; Python 3 standard library only."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial
import argparse, socket, webbrowser
p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8080);p.add_argument('--lan',action='store_true');p.add_argument('--no-open',action='store_true');a=p.parse_args()
root=Path(__file__).resolve().parent.parent
server=ThreadingHTTPServer(('0.0.0.0' if a.lan else '127.0.0.1',a.port),partial(SimpleHTTPRequestHandler,directory=str(root/'frontend')))
url=f'http://localhost:{a.port}/index.html';print('TILTFORGE:',url,flush=True)
if a.lan: print('Phone: connect to the same Wi-Fi and open http://<PC LAN IP>:'+str(a.port)+'/index.html. Allow the port on your private-network firewall if needed.',flush=True)
if not a.no_open:webbrowser.open(url)
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()
