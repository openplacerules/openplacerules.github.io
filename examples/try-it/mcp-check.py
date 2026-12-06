#!/usr/bin/env python3
# OpenPlaceRules try-it: decision at a point via the MCP server (stdio).
# The first npx run clones the repo and can take 30 s to several minutes; later runs are cached (about 10 s).
# Faster: use ["node", "/path/to/openplacerules.github.io/mcp-server.js"] from a `git clone --depth 1`.
import json, subprocess
def check(lat, lng, activity):
    p = subprocess.Popen(["npx", "-y", "github:openplacerules/openplacerules.github.io"],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    def call(i, method, params):
        p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n"); p.stdin.flush()
        while True:
            msg = json.loads(p.stdout.readline())
            if msg.get("id") == i: return msg["result"]
    call(1, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "try-it", "version": "1"}})
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n"); p.stdin.flush()
    r = call(2, "tools/call", {"name": "check_place_rules", "arguments": {"lat": lat, "lng": lng, "activity": activity}})
    p.stdin.close(); p.terminate()
    return json.loads(r["content"][0]["text"])

for lat, lng, act in [(41.90293, 12.4544, "recording"), (13.685833, 100.748889, "drones"), (0, -160, "drones")]:
    r = check(lat, lng, act)
    src = r["matches"][0]["source"] if r.get("matches") else "-"
    print(f"({lat}, {lng}) {act}: {r['answer']} | source: {src}")
