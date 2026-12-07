#!/usr/bin/env python3
"""Source audit of the 80 entries added on 2026-12-07 (bcdfc36, 57e9fb4, 832960d, 876ac05, 07940d7, 8c1b172).
Each entry was re-read against its official source; this script applies the corrections to data/seed.json by id.
Idempotent: every edit asserts the old value, or is skipped if the new value is already in place. owner_verified is untouched."""
import json, os, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = os.path.join(ROOT, "data", "seed.json")
seed = json.load(open(SEED))
by_id = {e["id"]: e for e in seed["entries"]}
changed = []

def edit(id_, **kw):
    e = by_id[id_]
    for k, v in kw.items():
        if k == "rules":
            if e["rules"] != v:
                e["rules"] = v; changed.append((id_, "rules"))
        elif k == "source_url":
            if e["source"]["url"] != v:
                e["source"]["url"] = v; changed.append((id_, "source.url"))
        elif k == "append_summary":
            if v not in e["summary"]:
                e["summary"] = e["summary"].rstrip() + " " + v; changed.append((id_, "summary"))
        elif k == "append_note":
            if v not in (e["lifecycle_note"] or ""):
                e["lifecycle_note"] = (e["lifecycle_note"] or "").rstrip() + " " + v; changed.append((id_, "lifecycle_note"))
        elif k == "replace_summary":
            old, new = v
            if new in e["summary"]:
                continue
            assert old in e["summary"], (id_, old)
            e["summary"] = e["summary"].replace(old, new); changed.append((id_, "summary"))
        elif k == "replace_note":
            old, new = v
            if new in (e["lifecycle_note"] or ""):
                continue
            assert old in e["lifecycle_note"], (id_, old)
            e["lifecycle_note"] = e["lifecycle_note"].replace(old, new); changed.append((id_, "lifecycle_note"))
        else:
            if e[k] != v:
                e[k] = v; changed.append((id_, k))

# 1) Smart glasses are named in T-Mobile Arena's prohibited-items list (Google Glass, Spectacles); video recording is banned but photos without flash are not.
edit("t-mobile-arena-las-vegas",
     rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "restricted"},
     replace_summary=("Smart glasses are not named.",
                      "The arena's prohibited-items list also bans \"Audio/Visual Recording Devices\", which it says include GoPro, Google Glass and Spectacles, so camera glasses are covered. "
                      "Recording is marked restricted, not prohibited: video recording and flash photography are banned, but still photography without flash is not stated to be barred."),
     append_note="Prohibited Items list on the same page: \"Audio/Visual Recording Devices (includes GoPro, Google Glass, Spectacles, etc.)\".")

# 2) The source bars recording with smart glasses, not wearing them: restricted, not prohibited.
edit("equinox-clubs-member-policies", rules={"camera_glasses": "restricted", "recording": "restricted"},
     append_summary="The policy bars recording with smart glasses; it does not say that wearing them is prohibited, so camera glasses are marked restricted.")
edit("old-red-medical-museum-utmb-galveston", rules={"camera_glasses": "restricted", "recording": "prohibited"},
     append_summary="The policy bars photography and video, including with smart glasses; it does not say that wearing them is prohibited, so camera glasses are marked restricted.")
edit("ateneum-art-museum-helsinki", rules={"camera_glasses": "restricted", "recording": "restricted"},
     append_summary="Camera glasses are marked restricted because only recording with them is prohibited.")
edit("kunsthaus-zurich", rules={"camera_glasses": "restricted", "recording": "restricted"},
     append_summary="Camera glasses are marked restricted because only filming with them is prohibited.")

# 3) Person-only recording ban.
edit("bg-klinikum-hamburg-house-rules",
     rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "restricted"},
     append_summary="Recording is marked restricted: the ban covers photos, video and audio of people, and filming the grounds is possible with written consent.")

# 4) Kapolei: the NOTAM is 11 December 0300-0500 UTC (10 December 1700-1900 HST); registry dates are UTC dates so the status flips on the right day.
edit("kapolei-hawaii-faa-security-tfr-fdc-6-1219",
     name="Kapolei, Hawaii drone restriction, evening of 10 December HST (FAA TFR FDC 6/1219)",
     effective_from="2026-12-11", expires="2026-12-11",
     append_note="Registry dates are the NOTAM's UTC dates (11 December 2026, 0300 to 0500 UTC); the restriction is the evening of 10 December in Hawaii.")

# 5) Border TFR segment names: 6/1205 covers CA and AZ, 6/1206 covers AZ, NM and TX.
edit("us-mexico-border-uas-prohibition-faa-tfr-fdc-6-1205",
     name="US-Mexico border drone prohibition, California and western Arizona segment (FAA TFR FDC 6/1205)")
edit("us-mexico-border-uas-prohibition-faa-tfr-fdc-6-1206",
     name="US-Mexico border drone prohibition, Arizona, New Mexico and west Texas segment (FAA TFR FDC 6/1206)")

# 6) Scope notes.
edit("grote-kerk-wageningen",
     append_summary="The announcement refers to the organisations' locations and events; it does not say whether church services are covered.")
edit("blu-sport-und-freizeitbad-potsdam",
     replace_summary=("The rules restrict camera devices (cameras, mobile phones, tablets) in the pool, shower and toilet areas, and in the sauna electronic media devices are allowed only with the camera visibly taped over.",
                      "Taking media devices that can capture images (cameras, mobile phones, tablets or similar) into the pool, shower and toilet areas is prohibited. "
                      "In the sauna area, telephoning, photographing and filming are expressly prohibited; only in the sauna catering area and the fireplace lounge may electronic media devices be used, and then only with the camera visibly taped over."))
edit("sundance-film-festival-2027-boulder-theatre-rules",
     source_url="https://festival.sundance.org/how-to-fest/attend-in-person/")
edit("wef-2027-davos-airspace-restrictions",
     append_note="The page gives 15 January 2027 as the start of the restrictions for model aircraft, UAVs, delta and paragliders and does not state when the 25 NM air-traffic restriction begins or ends, so no end date is claimed and the entry has no expiry.")
edit("assemblee-nationale-public-attending-debates",
     rules={"camera_glasses": "restricted", "recording": "restricted"},
     replace_summary=("The page says nothing more specific about recording by visitors in the galleries.",
                      "The page does not use the words ban or prohibited for connected glasses, phones or cameras; it lists them among the personal effects for the mandatory cloakroom, which implies they are left there rather than taken into the chamber, but it does not say so in terms. "
                      "The page says nothing more specific about recording by visitors in the galleries."))
edit("oireachtas-leinster-house-phone-photography-rules", rules={"recording": "restricted"},
     append_summary="The photography ban is worded for mobile phones; other cameras and video are not addressed, so recording is marked restricted.")
edit("parliament-of-canada-public-galleries",
     replace_summary=("For the House of Commons at West Block the visit page adds that photography and videos are permitted for personal use only, and that flash photography, large filming equipment and professional-grade cameras are prohibited.",
                      "Separately, the House of Commons guided-tour page (visit.parl.ca/en/hoc, for West Block tours) says photography and videos are permitted for personal use only and that flash photography, large filming equipment and professional-grade cameras are prohibited; that wording is not on the debates page cited here."))
edit("supreme-court-of-the-united-states-visitors", rules={"recording": "restricted", "drones": "prohibited"},
     append_summary="Recording is marked restricted: personal non-flash photos and video are allowed in the public areas and the ban is for the Courtroom; drones are prohibited on the grounds.")

if changed:
    seed["generated"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(seed, open(SEED, "w"), indent=1, ensure_ascii=False)
for c in changed: print(*c)
print(len(changed), "edits;", len({c[0] for c in changed}), "entries")
