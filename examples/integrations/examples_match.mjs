// Checks that every answer on /examples/ (computed at build time by lib/core.js) equals what the standalone
// Python lookup (examples/python/place_rules.py, live static API) says today. Usage: node examples_match.mjs <python>
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
const require = createRequire(import.meta.url);
const root = new URL("../../", import.meta.url).pathname;
const core = require(root + "lib/core.js");
const seed = require(root + "lib/registry").loadPublished(root + "data");
const { EXAMPLES } = require(root + "lib/builder_pages.js");
const py = process.argv[2] || "python3";
let bad = 0;
for (const ex of EXAMPLES) for (const date of ex.dates || [null]) {
  const mine = core.check(seed.entries, { lat: ex.lat, lng: ex.lng, activity: ex.activity, ...(date ? { date } : {}) });
  const code = `import json,sys; sys.path.insert(0, ${JSON.stringify(root + "examples/python")})
from place_rules import check_place_rules
r = check_place_rules(${ex.lat}, ${ex.lng}, ${JSON.stringify(ex.activity)}, date=${date ? JSON.stringify(date) : "None"})
print(json.dumps({"answer": r["answer"], "source": r["source"]}))`;
  const live = JSON.parse(execFileSync(py, ["-c", code], { encoding: "utf8" }));
  const top = mine.matches.find((m) => m.state === "in_force" || m.state === "temporary");
  const ok = live.answer === mine.answer && (live.source || null) === (mine.answer === "unknown" ? null : top.source);
  if (!ok) bad++;
  console.log(ok ? "ok  " : "DIFF", ex.id, date || "today", "page:", mine.answer, "live:", live.answer);
}
process.exit(bad ? 1 : 0);
