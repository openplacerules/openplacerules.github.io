# Place Rules Check for Brilliant Labs Frame and Halo

A Python host app that looks up the published rule for a position in [OpenPlaceRules](https://openplacerules.org/developers/) (static JSON, no key), shows a short heads-up on the glasses, and prints the full answer with its source link. Information only, not legal advice.

Frame and Halo have no GPS, so the host (laptop or phone) supplies the position. The example uses [`brilliant-ble`](https://docs.brilliant.xyz/halo/halo-sdk-python/), which detects Frame or Halo when it connects. The Lua it sends works on both: Halo clears the screen and draws directly (`show()` is a no-op there), Frame needs `show()`. Text is ASCII and wrapped to 16 characters for Halo's 256 x 256 round display.

```bash
pip install brilliant-ble
python3 place_check.py --lat 41.90293 --lng 12.4544 --activity recording
python3 place_check.py --lat 41.90293 --lng 12.4544 --dry-run     # no glasses: prints what it would show
```

What the lenses show for the Sistine Chapel:

```
recording:
PROHIBITED
Sistine Chapel
museivaticani.va
not legal advice
```

and the terminal prints the full line with the source: `Sistine Chapel, recording: prohibited. Source: https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html. Informational, not legal advice.`

Where there is no published rule it shows `NO RULE FOUND (not the same as allowed)`. A rule that is only proposed never decides the answer.

## Use it before your own capture code

`heads_up(ble, lat, lng, activity)` returns the full answer and shows it on the glasses. Call it before you ask the camera for a photo, and then let the wearer decide: the check informs, it does not block.

```python
from place_check import heads_up
r = await heads_up(ble, lat, lng, "recording")   # r["answer"], r["source"], r["disclaimer"]
# ... your capture code (brilliant-msg RxPhoto, frame.camera.capture, ...) goes here
```

## Files

| File | What it is |
| --- | --- |
| `place_check.py` | The example: arguments, heads-up lines, Lua for Frame and Halo, optional `--dry-run`. |
| `place_rules.py` | A copy of [`../python/place_rules.py`](../python/place_rules.py), standard library only. Keep the two identical. |
| `test_place_check.py` | `python3 test_place_check.py`: live-data tests with a fake Bluetooth object (Sistine Chapel prohibited, Suvarnabhumi drones prohibited, 0,-160 unknown, lines fit the display; a failed lookup shows "LOOKUP FAILED", not "NO RULE FOUND"). |

Not tested on a Frame or Halo (no hardware here): the tests cover the lookup, the text layout and the Lua string, not the Bluetooth link. Code MIT, data ODbL-1.0 (credit "OpenPlaceRules", keep source links).
