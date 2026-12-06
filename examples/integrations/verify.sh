#!/usr/bin/env bash
# Runs every snippet on /integrations/ against the live site and checks the output.
# Needs: node 22.18+, python3, curl, jq, google-chrome (widget; skipped if missing).
# Optional: LC_PY=/path/to/python with langchain-core and llama-index-core installed (agent tools; skipped if unset).
# NO_NPX=1 skips the slow npx cold start (git clone of the repo). SITE=https://openplacerules.org by default.
set -euo pipefail
cd "$(dirname "$0")"
HERE=$PWD; ROOT=$(cd ../.. && pwd); SITE=${SITE:-https://openplacerules.org}
command -v bun >/dev/null && export HAVE_BUN=1
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
ok() { echo "ok: $*"; }; die() { echo "FAIL: $*" >&2; exit 1; }

echo "== MCP: client against a local server and (unless NO_NPX=1) the npx command"
out=$(node mcp/client.mjs node "$ROOT/mcp-server.js"); echo "$out" | grep -q "^tools: check_place_rules, search_place_rules, get_place_rule, validate_place_rules_file" || die "tools list"
echo "$out" | grep -q "^prohibited | .* | https://www.museivaticani.va/" || die "check_place_rules answer"; ok "mcp-server.js"
node -e 'const c=require("./mcp/claude_desktop_config.json").mcpServers.openplacerules; if(c.command!=="npx"||c.args.join(" ")!=="-y github:openplacerules/openplacerules.github.io") process.exit(1)' || die "config json"
[ -n "${NO_NPX:-}" ] || { out=$(node mcp/client.mjs npx -y github:openplacerules/openplacerules.github.io); echo "$out" | grep -q "^prohibited" || die "npx"; ok "npx github:openplacerules/openplacerules.github.io"; }

echo "== static API: curl, JS, Python"
curl_out=$(bash api/curl.sh 2>&1) || die "curl.sh: $curl_out"
echo "$curl_out" | grep -q '"status": "' || die "curl place"; echo "$curl_out" | grep -q '"count": ' || die "curl country"; ok "curl.sh"
curl -sI "$SITE/api/v1/places.json" | tr -d '\r' | grep -qi '^access-control-allow-origin: \*' || die "CORS header"; ok "CORS *"
cp ../typescript/placeRules.ts api/check.ts "$W/"; cp ../python/place_rules.py api/check.py "$W/"
(cd "$W" && node check.ts | head -1 | grep -q '^prohibited$') || die "check.ts (node)"; ok "check.ts on node $(node -v)"
command -v bun >/dev/null && { (cd "$W" && bun check.ts | head -1 | grep -q '^prohibited$') || die "check.ts (bun)"; ok "check.ts on bun"; }
(cd "$W" && python3 check.py | head -1 | grep -q '^prohibited$') || die "check.py"; ok "check.py"

echo "== /examples/ answers match the Python lookup on the live API"
node examples_match.mjs "${PYTHON:-python3}" || die "examples page differs from the live lookup"

echo "== widget: script and iframe endpoints"
for u in /widget/v1.js /embed/rijksmuseum/ /api/v1/places/rijksmuseum.json; do [ "$(curl -s -o /dev/null -w '%{http_code}' "$SITE$u")" = 200 ] || die "$u"; done; ok "widget URLs 200"
if command -v google-chrome >/dev/null; then
  cp widget/embed.html "$W/embed.html"
  google-chrome --headless=new --no-sandbox --disable-gpu --virtual-time-budget=8000 --window-size=700,900 --screenshot="$W/widget.png" "file://$W/embed.html" >/dev/null 2>&1
  [ -s "$W/widget.png" ] && { cp "$W/widget.png" "${WIDGET_SHOT:-/dev/null}" 2>/dev/null || true; ok "widget rendered in headless Chrome (screenshot $(stat -c %s "$W/widget.png") bytes)"; }
fi

echo "== validate-action v1.1.0"
git ls-remote --tags https://github.com/openplacerules/validate-action | grep -q 'refs/tags/v1.1.0$' || die "tag v1.1.0"
git clone -q --branch v1.1.0 --depth 1 https://github.com/openplacerules/validate-action.git "$W/va" 2>/dev/null
mkdir -p "$W/ws/.well-known"; cp "$ROOT/spec/examples/museum-with-zones.json" "$W/ws/.well-known/place-rules.json"
r=$(cd "$W/ws" && env GITHUB_WORKSPACE="$PWD" GITHUB_OUTPUT="$PWD/out" INPUT_PATH=.well-known/place-rules.json node "$W/va/dist/index.js") || die "action on a valid file: $r"
grep -q '^valid=true$' "$W/ws/out" || die "action output"; ok "action validates a good file (outputs: $(tr '\n' ' ' < "$W/ws/out"))"
echo '{"spec":"place-rules/0.1"}' > "$W/ws/bad.json"
(cd "$W/ws" && env GITHUB_WORKSPACE="$PWD" GITHUB_OUTPUT="$PWD/out2" INPUT_PATH=bad.json node "$W/va/dist/index.js" >/dev/null) && die "action should fail on a bad file"; grep -q '^valid=false$' "$W/ws/out2" || die "bad file output"; ok "action fails a bad file"
python3 - "$HERE/actions/place-rules.yml" <<'P' || die "workflow yaml"
import sys, re
t = open(sys.argv[1]).read()
assert "uses: openplacerules/validate-action@v1.1.0" in t and "uses: actions/checkout@v5" in t
try:
    import yaml; yaml.safe_load(t)
except ImportError: pass
P
ok "workflow file mentions the pinned action"

echo "== agent tools"
if [ -n "${LC_PY:-}" ]; then
  cp ../python/place_rules.py agents/*.py "$W/"
  (cd "$W" && "$LC_PY" langchain_tool.py | grep -qi 'drones') || die "langchain"; ok "LangChain tool"
  (cd "$W" && "$LC_PY" llamaindex_tool.py | grep -qi 'drones') || die "llamaindex"; ok "LlamaIndex tool"
else echo "skipped (set LC_PY)"; fi
echo "ALL INTEGRATION SNIPPETS PASSED"
if [ -n "${WRITE_STAMP:-}" ]; then
  node -e '
    const v = (c) => require("child_process").execSync(c, { encoding: "utf8" }).trim();
    const lc = process.env.LC_PY ? v(process.env.LC_PY + " -m pip list --format=freeze | grep -iE \"^(langchain-core|llama-index-core)==\"").split("\n").join(", ") : "";
    const out = { date: new Date().toISOString().slice(0, 10),
      versions: ["Node " + process.version.slice(1), "Python " + v("python3 -V").split(" ")[1], process.env.HAVE_BUN ? "Bun " + v("bun -v") : null, lc || null].filter(Boolean).join(", "),
      not_covered: "Not covered: the desktop apps themselves (the config is the standard mcpServers shape, run here through a plain stdio client), the Docker image, and the GitHub Action on a GitHub runner (its code was run locally at v1.1.0)." };
    require("fs").writeFileSync("verified.json", JSON.stringify(out, null, 2) + "\n");' 
  echo "wrote verified.json"
fi
