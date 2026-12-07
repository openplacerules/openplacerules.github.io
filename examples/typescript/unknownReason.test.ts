// Offline fixture test: every unknown carries a reason. Run: node --experimental-strip-types unknownReason.test.ts | bun unknownReason.test.ts
// Same coordinate, same HTTP 404 tile response in every case, only the near index changes
// (../test/unknown_reason_fixtures.json is shared with the Python, Kotlin and Swift tests).
import assert from "node:assert/strict";
import fs from "node:fs";
import { checkPlaceRules, describe, retryDelaysMs } from "./placeRules.ts";

type Spec = { status: number; body?: unknown; raw?: string };
type Case = { name: string; index: Spec; tile?: Spec; expect: { answer: string; reason: string; retryable: boolean; tiles_requested: string[]; index_version: string | null; index_generated_at: string | null } };
const FIX = JSON.parse(fs.readFileSync(new URL("../test/unknown_reason_fixtures.json", import.meta.url), "utf8")) as {
  point: { lat: number; lng: number }; own_tile: string; activity: "recording"; tile_404: Spec; cases: Case[];
};
const BASE = "https://example.test/api/v1";
retryDelaysMs.splice(0, retryDelaysMs.length, 0, 0);

function respond(spec: Spec): Response {
  const ok = spec.status >= 200 && spec.status < 300;
  return { status: spec.status, ok, json: async () => (spec.raw !== undefined ? JSON.parse(spec.raw) : spec.body) } as Response;
}
function server(c: Case) {
  const requests: string[] = [];
  const fetch = (async (url: string) => {
    const path = String(url).slice(BASE.length);
    requests.push(path);
    if (path === "/near/index.json") return respond(c.index);
    if (/^\/near\/-?\d+\/-?\d+\.json$/.test(path)) return respond(c.tile ?? FIX.tile_404);
    return respond({ status: 404 });
  }) as typeof globalThis.fetch;
  const tiles = () => requests.filter((p) => p !== "/near/index.json").map((p) => p.slice("/near/".length, -".json".length)).sort();
  return { fetch, requests, tiles };
}
async function run(c: Case) {
  const s = server(c);
  const r = await checkPlaceRules({ ...FIX.point, activity: FIX.activity, fetch: s.fetch, cache: new Map(), baseUrl: BASE });
  return { r, s };
}

let failed = 0;
async function t(name: string, fn: () => Promise<void>) {
  try { await fn(); console.log("ok   " + name); } catch (e) { failed++; console.log("FAIL " + name + "\n     " + (e as Error).message); }
}

for (const c of FIX.cases) {
  await t(c.name, async () => {
    const { r, s } = await run(c);
    const x = c.expect;
    assert.equal(r.answer, x.answer);
    assert.equal(r.reason, x.reason);
    assert.equal(r.retryable, x.retryable);
    assert.deepEqual(s.tiles(), x.tiles_requested, "tiles requested");
    assert.equal(r.index?.version ?? null, x.index_version);
    assert.equal(r.index?.generatedAt ?? null, x.index_generated_at);
    assert.equal(r.tile, FIX.own_tile);
    assert.equal(r.source, null);
    assert.equal(r.decidingEntry, null);
    assert.match(r.explanation, /does not mean allowed/i);
    assert.match(r.disclaimer, /not legal advice/i);
    if (x.reason === "lookup_error") assert.ok(r.error); else assert.equal(r.error, null);
  });
}
await t("same 404 tile: the reason follows the index (lists it -> lookup_error, does not -> tile_not_listed)", async () => {
  assert.deepEqual([(await run(FIX.cases[0])).r.reason, (await run(FIX.cases[1])).r.reason], ["lookup_error", "tile_not_listed"]);
});
await t("unreadable index: retried 3 times, then no tile is requested", async () => {
  const c = FIX.cases.find((x) => x.name.endsWith("HTTP 503 on every try"))!;
  const { r, s } = await run(c);
  assert.deepEqual(s.requests, ["/near/index.json", "/near/index.json", "/near/index.json"]);
  assert.equal(r.reason, "lookup_error");
});
await t("a failed index is not cached: the next call can succeed", async () => {
  const cache = new Map();
  const bad = server(FIX.cases[3]), good = server(FIX.cases[1]);
  const o = { ...FIX.point, activity: FIX.activity, cache, baseUrl: BASE };
  assert.equal((await checkPlaceRules({ ...o, fetch: bad.fetch })).reason, "lookup_error");
  assert.equal((await checkPlaceRules({ ...o, fetch: good.fetch })).reason, "tile_not_listed");
});
await t("a network failure never throws and never reads as allowed", async () => {
  const fetch = (async () => { throw new Error("no route"); }) as typeof globalThis.fetch;
  const r = await checkPlaceRules({ ...FIX.point, fetch, cache: new Map(), baseUrl: BASE });
  assert.deepEqual([r.answer, r.reason, r.retryable], ["unknown", "lookup_error", true]);
  assert.match(describe(r), /retry/i);
  assert.match(describe(r), /not the same as allowed/);
});
await t("a decided answer has reason null", async () => {
  const place = { id: "x", name: "X", kind: "venue", scope: "venue", rules: { recording: "prohibited" }, status: "in_force", location: { lat: 51.5, lng: -0.1 }, source: { url: "https://example.test/rule" }, summary: "No filming." };
  const files: Record<string, unknown> = {
    "/near/index.json": { version: "v1", generated_at: "t", tiles: ["51/-1"] },
    "/near/51/-1.json": { places: [{ id: "x", rules: { recording: "prohibited" } }] },
    "/places/x.json": { place: place },
  };
  const fetch = (async (url: string) => respond(files[String(url).slice(BASE.length)] ? { status: 200, body: files[String(url).slice(BASE.length)] } : { status: 404 })) as typeof globalThis.fetch;
  const r = await checkPlaceRules({ ...FIX.point, fetch, cache: new Map(), baseUrl: BASE });
  assert.deepEqual([r.answer, r.reason, r.retryable], ["prohibited", null, false]);
});
await t("a listed place file that is missing is a lookup_error, not a skip", async () => {
  const files: Record<string, unknown> = {
    "/near/index.json": { version: "v1", generated_at: "t", tiles: ["51/-1"] },
    "/near/51/-1.json": { places: [{ id: "gone", rules: { recording: "prohibited" } }] },
  };
  const fetch = (async (url: string) => respond(files[String(url).slice(BASE.length)] ? { status: 200, body: files[String(url).slice(BASE.length)] } : { status: 404 })) as typeof globalThis.fetch;
  const r = await checkPlaceRules({ ...FIX.point, fetch, cache: new Map(), baseUrl: BASE });
  assert.deepEqual([r.answer, r.reason], ["unknown", "lookup_error"]);
  assert.match(r.error ?? "", /places\/gone\.json/);
});

if (failed) { console.log(`${failed} FAILED`); process.exit(1); } else { console.log("ALL CHECKS PASSED"); }
