/**
 * Place Rules Check: before the glasses camera takes a photo, look up the published rule for where the wearer is
 * (OpenPlaceRules, static JSON, no key) and show or speak it with its source. Information only, not legal advice.
 *
 * It never blocks the camera. Press once: the rule is shown and spoken. If a rule says "prohibited" or "restricted",
 * the wearer presses again within CONFIRM_WINDOW_MS to take the photo anyway; otherwise the photo is taken right away.
 * If the lookup fails (no location, no network), the wearer is told and the photo is taken: "unknown" never means allowed,
 * and the wearer decides.
 */
import {registerMiniapp} from "@mentra/miniapp/background";
import type {Channels, Heads} from "../shared/channels";
import {checkPlaceRules, DISCLAIMER, type Activity, type PlaceRulesAnswer} from "./placeRules";

// What a photo from camera glasses touches. Add "ai_capture" if your miniapp sends frames to an AI service.
const ACTIVITIES: Activity[] = ["camera_glasses", "recording"];
const CONFIRM_WHEN = ["prohibited", "restricted"];
const CONFIRM_WINDOW_MS = 8000;
const SHOW_MS = 6000;
const SPEAK = true;

const RANK: Record<string, number> = {unknown: 0, allowed: 1, restricted: 2, prohibited: 3};
/** A failed lookup outranks "allowed" and plain unknown (it must never be hidden behind them), but not a real restriction. */
const rankOf = (r: PlaceRulesAnswer) => (r.reason === "lookup_error" ? 1.5 : RANK[r.answer]);

/** The strictest answer across the activities; ties keep the first. */
async function checkCapture(lat: number, lng: number): Promise<PlaceRulesAnswer> {
  const all = await Promise.all(ACTIVITIES.map((activity) => checkPlaceRules({lat, lng, activity})));
  return all.reduce((best, r) => (rankOf(r) > rankOf(best) ? r : best));
}

function hostOf(url: string | null): string {
  const m = url && /^https?:\/\/([^/]+)/.exec(url);
  return m ? m[1].replace(/^www\./, "") : "";
}

function toHeads(r: PlaceRulesAnswer): Heads {
  const what = r.query.activity.replace("_", " ");
  const name = r.decidingEntry ? r.decidingEntry.name : null;
  const line =
    r.reason === "lookup_error"
      ? "Could not check the rules here. Try again. That does not mean it is allowed."
      : r.answer === "unknown"
      ? "No published rule found here. That does not mean it is allowed."
      : `${name}: ${what} ${r.answer}. Source: ${hostOf(r.source)}.`;
  return {line, answer: r.answer, activity: r.query.activity, name, source: r.source, disclaimer: DISCLAIMER, at: Date.now()};
}

registerMiniapp<Channels>(async (session) => {
  let last: Heads | null = null;
  let confirmUntil = 0;
  let busy = false;

  const d = () => session.capabilities?.display;
  const show = (text: string, ms = SHOW_MS) => {
    void session.display.render([{type: "text", id: "rule", box: {x: 0, y: 0, w: d()?.width ?? 500, h: d()?.height ?? 220}, text}], {durationMs: ms});
  };
  const say = async (text: string) => {
    if (SPEAK) await session.speaker.speak(text).catch(() => undefined);
  };
  const publish = (h: Heads) => {
    last = h;
    session.ui.send("heads-up", h);
  };

  async function takePhoto() {
    if (!session.capabilities?.hasCamera) return;
    try {
      await session.camera.takePhoto({size: "medium"});
      show("Photo taken", 2000);
    } catch (err) {
      show("Photo failed: " + ((err as {message?: string}).message ?? "error"), 3000);
    }
  }

  async function onPress() {
    if (busy) return;
    if (Date.now() < confirmUntil) { // second press after a rule heads-up: the wearer chose to go ahead
      confirmUntil = 0;
      return takePhoto();
    }
    busy = true;
    try {
      let heads: Heads;
      try {
        const fix = await session.location.getOnce();
        heads = toHeads(await checkCapture(fix.lat, fix.lng));
      } catch {
        heads = {line: "Could not check the rules here (no location or network). Unknown is not the same as allowed.", answer: "unavailable", activity: ACTIVITIES[0], name: null, source: null, disclaimer: DISCLAIMER, at: Date.now()};
      }
      publish(heads);
      const needsConfirm = CONFIRM_WHEN.includes(heads.answer);
      show(heads.line + (needsConfirm ? "\nPress again to take the photo anyway." : "") + "\nInformation only, not legal advice.");
      await say(heads.line + (needsConfirm ? " Press again to take the photo anyway." : ""));
      if (needsConfirm) confirmUntil = Date.now() + CONFIRM_WINDOW_MS;
      else await takePhoto();
    } finally {
      busy = false;
    }
  }

  session.input.onButtonPress((press) => {
    if (press.pressType === "long") { confirmUntil = 0; void session.display.render([]); return; } // long press cancels
    void onPress();
  });
  session.ui.on("last", () => { if (last) session.ui.send("heads-up", last); });
  session.ui.onOpen(() => { if (last) session.ui.send("heads-up", last); });
});
