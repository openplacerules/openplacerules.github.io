// Live-data test. Run: bun test placeRules.test.ts   |   bun placeRules.test.ts   |   npx tsx placeRules.test.ts
// Uses node:assert only, so it also runs under plain Node 22.6+ (--experimental-strip-types) or tsx.
import assert from "node:assert/strict";
import fs from "node:fs";
import { checkPlaceRules } from "./placeRules.ts";

let failed = 0;
async function t(name: string, fn: () => Promise<void>) {
  try { await fn(); console.log("ok   " + name); } catch (e) { failed++; console.log("FAIL " + name + "\n     " + (e as Error).message); }
}

await t("Sistine Chapel recording = prohibited, with official source", async () => {
  const r = await checkPlaceRules({ lat: 41.90293, lng: 12.4544, activity: "recording" });
  assert.equal(r.answer, "prohibited");
  assert.equal(r.decidingEntry?.id, "sistine-chapel");
  assert.match(r.source ?? "", /^https:\/\/www\.museivaticani\.va\//);
  assert.match(r.disclaimer, /not legal advice/i);
});
await t("Suvarnabhumi Airport drones = prohibited", async () => {
  const r = await checkPlaceRules({ lat: 13.685833, lng: 100.748889, activity: "drones" });
  assert.equal(r.answer, "prohibited");
  assert.ok(r.source && r.source.startsWith("https://"));
});
await t("0,-160 drones = unknown, no source, never allowed", async () => {
  const r = await checkPlaceRules({ lat: 0, lng: -160, activity: "drones" });
  assert.equal(r.answer, "unknown");
  assert.equal(r.source, null);
  assert.notEqual(r.answer as string, "allowed");
  assert.match(r.explanation, /does not mean allowed/i);
});
await t("a proposed entry never decides (Culver City robots point is covered only by a proposed rule or a stricter in-force one)", async () => {
  const r = await checkPlaceRules({ lat: 34.02112, lng: -118.39647, activity: "robots" });
  assert.ok(!r.matches.some((m) => m.state === "proposed"), "proposed entry in matches");
  assert.ok(r.ignored.some((m) => m.id === "culver-city-sidewalk-delivery-robot-pilot" && m.state === "proposed"), "proposed entry should be in ignored");
  assert.notEqual(r.decidingEntry?.id, "culver-city-sidewalk-delivery-robot-pilot");
});
await t("invalid input throws", async () => {
  await assert.rejects(() => checkPlaceRules({ lat: 91, lng: 0 }));
  await assert.rejects(() => checkPlaceRules({ lat: 0, lng: 0, activity: "nope" as never }));
});

// Parity with the registry's own lookup (lib/core.js), reference file written by examples/test/answers.mjs.
const ref = new URL("../test/answers.json", import.meta.url);
if (fs.existsSync(ref)) {
  const answers = JSON.parse(fs.readFileSync(ref, "utf8")) as Record<string, { lat: number; lng: number; activity: string; answer: string; id: string | null; source: string | null }[]>;
  for (const [name, rows] of Object.entries(answers)) {
    await t(`parity with lib/core.js: ${name} (${rows.length} activities)`, async () => {
      for (const x of rows) {
        const r = await checkPlaceRules({ lat: x.lat, lng: x.lng, activity: x.activity as never });
        assert.deepEqual({ a: r.answer, id: r.decidingEntry?.id ?? null, s: r.source }, { a: x.answer, id: x.id, s: x.source }, `${name} ${x.activity}`);
      }
    });
  }
} else console.log("skip parity (examples/test/answers.json not found)");

if (failed) { console.log(`${failed} FAILED`); process.exit(1); }
console.log("ALL CHECKS PASSED");
