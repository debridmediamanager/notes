"""Check that no page is wider than the window, through an existing Chrome CDP profile.

  uv run --with websocket-client python checks/layout.py --base-url http://127.0.0.1:PORT --cdp http://127.0.0.1:9222

Each width is a fresh load: Retype's drawers slide for a moment after a resize and read as overflow.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import sys
import time
import urllib.request
import websocket

# The header is widest just above Retype's sidebar breakpoints (960 and 1200). The contract pages hold long bold code.
CASES = [(page, width) for page in ("guides/", "ru/guides/") for width in (390, 768, 959, 960, 1024, 1120, 1121, 1199, 1200, 1280, 1361, 1440)]
CASES += [(f"zurg/internals/{page}-client-contract/", 390) for page in ("sabnzbd", "qbittorrent")]


def measure(args, page, width):
    request = urllib.request.Request(args.cdp + "/json/new?about:blank", method="PUT")
    tab = json.load(urllib.request.urlopen(request))
    ws = websocket.create_connection(tab["webSocketDebuggerUrl"], suppress_origin=True, timeout=30)

    def call(method, **params):
        ws.send(json.dumps({"id": 1, "method": method, "params": params}))
        while (reply := json.loads(ws.recv())).get("id") != 1:
            pass
        return reply["result"]

    def evaluate(expression):
        return call("Runtime.evaluate", expression=expression, returnByValue=True)["result"].get("value")

    try:
        call("Emulation.setDeviceMetricsOverride", width=width, height=900, deviceScaleFactor=1, mobile=False)
        call("Page.navigate", url=f"{args.base_url.rstrip('/')}/{page}")
        for _ in range(100):
            time.sleep(0.1)
            if evaluate("document.readyState === 'complete' && !!document.querySelector('.retype-markdown')"):
                break
        else:
            return None
        time.sleep(1.5)
        return evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    finally:
        ws.close()
        urllib.request.urlopen(args.cdp + "/json/close/" + tab["id"]).read()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--base-url", required=True)
parser.add_argument("--cdp", default="http://127.0.0.1:9222")
args = parser.parse_args()
with ThreadPoolExecutor(6) as pool:
    wide = list(pool.map(lambda case: measure(args, *case), CASES))
failed = [f"/{page} at {width}px: {'did not load' if over is None else f'{over}px too wide'}" for (page, width), over in zip(CASES, wide) if over is None or over > 1]
if failed:
    sys.exit("\n".join(failed))
print(f"{len(CASES)} page widths fit.")
