#!/usr/bin/env python3
"""Place Rules Check for Brilliant Labs Frame and Halo (Python host app).

Frame and Halo have no GPS, so the host app (laptop or phone) supplies the position. This script looks up the published
rule for that position (OpenPlaceRules, static JSON, no key), shows a short heads-up on the glasses, and prints the full
answer with its source link. Information only, not legal advice. It never blocks anything: put your own capture code
after `await heads_up(...)` and let the wearer decide.

    pip install brilliant-ble          # Frame and Halo, auto-detected at connect time
    python3 place_check.py --lat 41.90293 --lng 12.4544 --activity recording
    python3 place_check.py --lat 41.90293 --lng 12.4544 --dry-run     # no glasses needed: prints what it would show
"""
import argparse
import asyncio
import re
import unicodedata

from place_rules import check_place_rules, describe

LINE_CHARS = 16   # fits Halo's 256x256 round display; Frame (640x400) has room to spare
MAX_LINES = 6
LINE_HEIGHT = 36


def ascii_text(s):
    """Frame and Halo draw ASCII with the built-in font; fold accents and drop the rest."""
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def wrap(text, width=LINE_CHARS):
    lines, cur = [], ""
    for word in ascii_text(text).split():
        while len(word) > width:  # break a long word
            if cur:
                lines.append(cur); cur = ""
            lines.append(word[:width]); word = word[width:]
        if len(cur) + len(word) + (1 if cur else 0) > width:
            lines.append(cur); cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def heads_up_lines(r):
    """Short lines for the lenses: the answer, the place, the source host, and the disclaimer."""
    what = r["query"]["activity"].replace("_", " ")
    if r["answer"] == "unknown" and r.get("reason") == "lookup_error":
        body = [f"{what}:", "LOOKUP FAILED", "retry later (not", "the same as", "allowed)"]
    elif r["answer"] == "unknown":
        body = [f"{what}:", "NO RULE FOUND", "(not the same", "as allowed)"]
    else:
        host = re.sub(r"^www\.", "", re.sub(r"^https?://", "", r["source"] or "").split("/")[0])
        body = [f"{what}:", r["answer"].upper()] + wrap(r["deciding_entry"]["name"])[:2] + wrap(host)[:1]
    return (body + ["not legal advice"])[:MAX_LINES]


def lua_for(lines):
    """Lua that works on both devices: Halo clears and draws directly (show() is a no-op); Frame needs show()."""
    out = ["if frame.display.clear then frame.display.clear() end"]
    for i, line in enumerate(lines):
        safe = line.replace("\\", "\\\\").replace('"', '\\"')
        out.append(f'frame.display.text("{safe}", 30, {24 + i * LINE_HEIGHT})')
    out.append("frame.display.show()")
    out.append("print(nil)")
    return "\n".join(out)


async def heads_up(ble, lat, lng, activity="recording"):
    """Check the rule for the position, show it on the glasses (when `ble` is connected), return the full answer."""
    r = check_place_rules(lat, lng, activity)
    if ble is not None:
        await ble.send_lua(lua_for(heads_up_lines(r)), await_print=True)
    return r


async def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lng", type=float, required=True)
    ap.add_argument("--activity", default="recording", choices=["camera_glasses", "recording", "ai_capture", "robots", "drones"])
    ap.add_argument("--dry-run", action="store_true", help="do not connect to glasses; print what would be shown")
    a = ap.parse_args()

    ble = None
    if not a.dry_run:
        from brilliant_ble import BrilliantBle  # pip install brilliant-ble
        ble = BrilliantBle()
        await ble.connect()
        print("Connected to", ble.type)
    try:
        r = await heads_up(ble, a.lat, a.lng, a.activity)
        print("\n".join(heads_up_lines(r)))
        print()
        print(describe(r))
        print(r["disclaimer"])
        # Your own capture code goes here, after the heads-up. The wearer decides.
    finally:
        if ble is not None:
            await ble.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
