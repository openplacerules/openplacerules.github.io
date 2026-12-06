// Node 22.18+ (or Bun, or `npx tsx`). Needs placeRules.ts next to this file:
//   curl -O https://raw.githubusercontent.com/openplacerules/openplacerules.github.io/main/examples/typescript/placeRules.ts
import { checkPlaceRules, describe } from "./placeRules.ts";

// Suvarnabhumi Airport, Bangkok: "can I fly a drone here?"
const r = await checkPlaceRules({ lat: 13.685833, lng: 100.748889, activity: "drones" });
console.log(r.answer);    // "prohibited" | "restricted" | "allowed" | "unknown" (unknown is never "allowed")
console.log(r.source);    // the deciding entry's public source URL, or null
console.log(describe(r)); // one sentence with the source and the disclaimer
