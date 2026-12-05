/** Typed messages between the background (glasses logic) and the WebView. */
export interface Heads {
  /** Short text shown on the lenses and spoken. */
  line: string;
  /** "prohibited" | "restricted" | "allowed" | "unknown" | "unavailable" (location or network failed) */
  answer: string;
  /** Activity that produced the answer, e.g. "camera_glasses". */
  activity: string;
  name: string | null;
  /** Official source link of the rule, or null. */
  source: string | null;
  disclaimer: string;
  at: number;
}

export interface Channels {
  // WebView -> background
  "last": {};
  // background -> WebView
  "heads-up": Heads;
}

declare global {
  // eslint-disable-next-line no-var
  var mentra: import("@mentra/miniapp/ui").MentraTyped<Channels>;
}
