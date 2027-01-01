"""Serve the controller app on your own network and give it a live link to the frame.

    python3 bridge.py --host life-frame.local
    then open http://<this machine>:8080/ in a browser on the same network.

Opened from disk or from GitHub Pages, the controller page cannot reach a
http:// device on your network (the browser forbids it), so it stays a
simulator. Served by this script over plain http, the page finds the API below
(it asks /api/hello on load) and its Device pane grows a Live card:

    GET  /api/hello   {"bridge": true, "wled": host, "offline": bool, "public": bool}
    GET  /api/info    the controller's /json/info, passed through
    POST /api/state   a WLED state (JSON), passed through to /json/state
    POST /api/pixels  raw RGB bytes, 3 per pixel, sent on to the frame over DDP

Everything else is a file from the controller folder. Standard library only.

There is no password, so the API only answers pages this script served itself:
a request from another website, or one that reaches us under a public name, is
refused. Anyone on your own network can still open the page.
"""

import argparse
import functools
import ipaddress
import json
import os
import sys
import threading
import time
import urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from wled import WLED, WLEDError

HERE = os.path.dirname(os.path.abspath(__file__))
CONTROLLER = os.path.normpath(os.path.join(HERE, "..", "controller"))
MAX_BODY = 1 << 20
FX_STROBE = 23
STROBE_MAX_SPEED = 240       # WLED's Strobe at this speed is 2.9 flashes a second
CLOCK_EVERY = 600            # seconds between telling WLED the time
STATE_KEYS = ("on", "bri", "transition", "seg")      # what the page sends; no reboot, no presets
LOCAL_NAMES = (".local", ".lan", ".home", ".localdomain", ".internal", ".home.arpa", ".fritz.box")


def is_local_name(host_header):
    """True for an IP address, a bare hostname or a home-network name.

    Stops DNS rebinding, where a website points its own name at this machine.
    """
    try:
        name = urllib.parse.urlsplit("//" + host_header).hostname or ""
    except ValueError:
        return False
    try:
        ipaddress.ip_address(name)
        return True
    except ValueError:
        name = name.rstrip(".")
        return bool(name) and ("." not in name or name.endswith(LOCAL_NAMES))


def calm(state):
    """Hold WLED's strobe at 3 flashes a second or less, whatever the page asked."""
    seg = state.get("seg")
    for s in seg if isinstance(seg, list) else [seg]:
        if isinstance(s, dict) and s.get("fx") == FX_STROBE:
            speed = s.get("sx")
            s["sx"] = min(speed, STROBE_MAX_SPEED) if isinstance(speed, int) else 0


def keep_clock(wled):
    """Tell WLED the time now and then, so its schedule also runs without internet."""
    while True:
        try:
            wled.set_time()
            time.sleep(CLOCK_EVERY)
        except WLEDError:
            time.sleep(30)                   # not there yet; try again soon


class Handler(SimpleHTTPRequestHandler):
    wled = None                     # set in main()
    public = False                  # --public
    timeout = 10                    # seconds; a stalled client may not hold a thread

    def _json(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        """The request body, or None after answering with an error."""
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = -1
        if 0 <= n <= MAX_BODY:
            return self.rfile.read(n)
        self.close_connection = True         # the unread body is still in the pipe
        if n < 0:
            self._json(400, {"error": "bad Content-Length"})
        else:
            self._json(413, {"error": "body too large"})
        return None

    def _refused(self):
        """True after answering 403 to a request that is not from our own page."""
        host = self.headers.get("Host", "")
        origin = self.headers.get("Origin")
        if is_local_name(host) and origin in (None, "http://" + host):
            return False
        self.close_connection = True
        self._json(403, {"error": "only pages served by this bridge may use the API"})
        return True

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path.startswith("/api/") and self._refused():
            return None
        if path == "/api/hello":
            try:
                self.wled.info()
                offline = False
            except WLEDError:
                offline = True
            return self._json(200, {"bridge": True, "wled": self.wled.host, "offline": offline,
                                    "public": self.public})
        if path == "/api/info":
            try:
                return self._json(200, self.wled.info())
            except WLEDError as e:
                return self._json(502, {"error": str(e)})
        return super().do_GET()

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        if self._refused():
            return None
        body = self._body()
        if body is None:
            return None
        kind = self.headers.get("Content-Type", "").split(";")[0].strip().lower()
        wanted = {"/api/state": "application/json", "/api/pixels": "application/octet-stream"}.get(path)
        if wanted and kind != wanted:
            return self._json(415, {"error": "expected " + wanted})
        if path == "/api/state":
            try:
                state = json.loads(body.decode("utf-8"))
            except ValueError:
                return self._json(400, {"error": "not JSON"})
            if not isinstance(state, dict):
                return self._json(400, {"error": "expected a JSON object"})
            state = {k: v for k, v in state.items() if k in STATE_KEYS}
            if self.public:
                calm(state)
            try:
                return self._json(200, self.wled.set_state(state))
            except WLEDError as e:
                return self._json(502, {"error": str(e)})
        if path == "/api/pixels":
            if len(body) % 3:
                return self._json(400, {"error": "expected 3 bytes per pixel"})
            try:
                self.wled.send_ddp(body)
            except OSError as e:
                return self._json(502, {"error": str(e)})
            self.send_response(204)
            self.end_headers()
            return None
        return self._json(404, {"error": "unknown endpoint"})

    def log_message(self, fmt, *args):
        if "/api/pixels" not in str(args[0] if args else ""):   # 30 a second is noise
            super().log_message(fmt, *args)


def main(argv=None):
    p = argparse.ArgumentParser(description="Serve the L.I.F.E. controller with a live link to the frame.")
    p.add_argument("--host", default="life-frame.local", help="the WLED controller (default %(default)s)")
    p.add_argument("--port", type=int, default=8080)
    p.add_argument("--bind", default="0.0.0.0", help="address to listen on (default: every interface)")
    p.add_argument("--public", action="store_true",
                   help="lock the page in public mode: no more than 3 flashes a second")
    p.add_argument("--check", action="store_true", help="only check the options and the files, then stop")
    a = p.parse_args(argv)

    if not os.path.isfile(os.path.join(CONTROLLER, "index.html")):
        print("error: controller not found at %s" % CONTROLLER, file=sys.stderr)
        return 1
    if a.check:
        return 0
    Handler.wled = WLED(a.host)
    Handler.public = a.public
    handler = functools.partial(Handler, directory=CONTROLLER)
    server = ThreadingHTTPServer((a.bind, a.port), handler)
    print("Serving %s on http://%s:%d/ -> WLED at %s" % (CONTROLLER, a.bind, a.port, a.host))
    threading.Thread(target=keep_clock, args=(Handler.wled,), daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        Handler.wled.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
