// Flow test with a fake session and the live OpenPlaceRules API. Run: bun test
import {expect, mock, test} from "bun:test";

let handler: (s: unknown) => unknown;
mock.module("@mentra/miniapp/background", () => ({registerMiniapp: (h: (s: unknown) => unknown) => { handler = h; }}));
await import("../src/background/index.ts");

async function run(lat: number, lng: number, presses: number) {
  const log: string[] = [];
  let press: (p: {pressType: string}) => void = () => {};
  const session = {
    capabilities: {hasCamera: true},
    location: {getOnce: async () => ({lat, lng})},
    display: {render: async (els: {text?: string}[]) => { if (els[0]?.text) log.push("show:" + els[0].text); }},
    speaker: {speak: async (t: string) => { log.push("say:" + t); }},
    camera: {takePhoto: async () => { log.push("photo"); return {photoUrl: "x"}; }},
    input: {onButtonPress: (f: typeof press) => { press = f; }},
    ui: {send: () => {}, on: () => {}, onOpen: () => {}},
  };
  await handler(session);
  for (let i = 0; i < presses; i++) { press({pressType: "short"}); await new Promise((r) => setTimeout(r, 4000)); }
  return log;
}

test("failed lookup: says it could not check (not \"no published rule\"), never allowed, and the wearer still decides", async () => {
  const real = globalThis.fetch;
  globalThis.fetch = (async () => { throw new Error("offline"); }) as unknown as typeof fetch; // runs first: nothing is cached yet
  try {
    const log = await run(1.5, 1.5, 1);
    expect(log.some((l) => l.startsWith("show:") && l.includes("Could not check") && l.includes("does not mean it is allowed"))).toBe(true);
    expect(log.some((l) => l.includes("No published rule"))).toBe(false);
    expect(log).toContain("photo");
  } finally { globalThis.fetch = real; }
}, 30000);

test("prohibited place: shows rule and source, speaks it, takes the photo only after a second press", async () => {
  const one = await run(41.90293, 12.4544, 1);
  expect(one.some((l) => l.startsWith("show:") && l.includes("prohibited") && l.includes("museivaticani.va") && l.includes("not legal advice"))).toBe(true);
  expect(one.some((l) => l.startsWith("say:") && l.includes("prohibited"))).toBe(true);
  expect(one).not.toContain("photo");
  const two = await run(41.90293, 12.4544, 2);
  expect(two).toContain("photo");
}, 30000);

test("unknown place: says unknown is not allowed, then takes the photo (wearer decides)", async () => {
  const log = await run(0, -160, 1);
  expect(log.some((l) => l.startsWith("show:") && l.includes("does not mean it is allowed"))).toBe(true);
  expect(log).toContain("photo");
}, 30000);
