// Run: bun demo.ts   |   npx tsx demo.ts   |   node --experimental-strip-types demo.ts (Node 22.6+)
import { checkPlaceRules, describe } from "./placeRules.ts";

const points = [
  { name: "Sistine Chapel", lat: 41.90293, lng: 12.4544, activity: "recording" as const },
  { name: "Suvarnabhumi Airport", lat: 13.685833, lng: 100.748889, activity: "drones" as const },
  { name: "Mid-Pacific", lat: 0, lng: -160, activity: "drones" as const },
];
for (const p of points) {
  const r = await checkPlaceRules(p);
  console.log(`${p.name.padEnd(22)} ${r.answer.padEnd(10)} ${describe(r)}`);
}
