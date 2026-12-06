"""Phase 17 (2026-12-06): current FAA security TFRs not yet listed (official FAA TFR API, read 2026-12-06),
and prison drone restriction zones from SI 2023/1101, Schedule rows 0-33."""
from uk_prisons_si_2023_1101 import add_prisons
E = []

def add(**kw):
    E.append(kw)

TFR_NOTE = "Times are those of the NOTAM (UTC, with local time as given). Check tfr.faa.gov for changes before flying."
add(name="Miami G20 Summit Doral restriction (FAA TFR FDC 6/1302)", id="miami-g20-summit-doral-faa-tfr-fdc-6-1302",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.820833, lng=-80.344167, radius_m=3704, coord_source="FAA NOTAM FDC 6/1302 (25 49 15N / 80 20 39W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/1302 (temporary flight restrictions for special security reasons) says no pilots may operate an aircraft, drones included, within 2 nautical miles (about 3.7 km) of the Dolphin VORTAC 016-degree radial at 1.3 NM (25 deg 49 min 15 sec N, 80 deg 20 min 39 sec W, near Doral, Miami), from the surface up to and including 7,000 ft AGL, daily from 0800 to 1700 EST (1300 to 2200 UTC) from 12 to 15 December 2026, except as the NOTAM describes. It is one of the FAA's airspace restrictions for the 2026 G20 Summit in Miami; the 9 NM UAS restriction FDC 6/1301 is a separate entry.",
    status="starts_soon", effective_from="2026-12-12", expires="2026-12-15", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (FAA TFR API, NOTAM 6/1302, read 2026-12-06): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" Effective \"0800 to 1700 EST Daily starting December 12 and ending December 15.\" " + TFR_NOTE,
    source="https://tfr.faa.gov/tfr3/?page=detail_6_1302", publisher="Federal Aviation Administration (TFR)")

add(name="Miami G20 pre-summit drone restriction, 6 to 9 December (FAA TFR FDC 6/0495)", id="miami-g20-pre-summit-drone-restriction-faa-tfr-fdc-6-0495",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.829444, lng=-80.221667, radius_m=16668, coord_source="FAA NOTAM FDC 6/0495 (25 49 46N / 80 13 18W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/0495 (temporary flight restrictions for special security reasons) says no UAS operations are authorized within 9 nautical miles (about 16.7 km) of the Virginia Key VOR/DME 326-degree radial at 5.9 NM (25 deg 49 min 46 sec N, 80 deg 13 min 18 sec W), from the surface up to and including 2,000 ft AGL, daily from 0800 to 1700 EST (1300 to 2200 UTC) from 6 to 9 December 2026, except as the NOTAM describes. The same circle is covered around the clock from 11 to 16 December by FDC 6/1301, a separate entry.",
    status="in_force_temporary", effective_from="2026-12-06", expires="2026-12-09", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (FAA TFR API, NOTAM 6/0495, read 2026-12-06): \"No UAS operations are authorized in the areas covered by this NOTAM (except as described).\" Effective \"0800 to 1700 EST Daily starting December 6 and ending December 9.\" " + TFR_NOTE,
    source="https://tfr.faa.gov/tfr3/?page=detail_6_0495", publisher="Federal Aviation Administration (TFR)")

add(name="Brunswick, Georgia drone restriction (FAA TFR FDC 6/9873)", id="brunswick-georgia-faa-security-tfr-6-9873",
    kind="airspace", scope="radius", country="US", region="Georgia",
    lat=31.238056, lng=-81.473611, radius_m=926, coord_source="FAA NOTAM FDC 6/9873 (31 14 17N / 81 28 25W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/9873 (temporary flight restrictions for special security reasons) says no UAS operations are authorized within 0.5 nautical miles (about 930 m) of the Brunswick VORTAC 357-degree radial at 11.3 NM (31 deg 14 min 17 sec N, 81 deg 28 min 25 sec W), from the surface up to and including 400 ft AGL, daily from 0700 to 1700 EST (1200 to 2200 UTC) from 30 November to 18 December 2026, except as the NOTAM describes. The NOTAM does not name the site being protected.",
    status="in_force_temporary", effective_from="2026-11-30", expires="2026-12-18", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (FAA TFR API, NOTAM 6/9873, read 2026-12-06): \"No UAS operations are authorized in the areas covered by this NOTAM (except as described).\" " + TFR_NOTE,
    source="https://tfr.faa.gov/tfr3/?page=detail_6_9873", publisher="Federal Aviation Administration (TFR)")

add(name="Carmel, Indiana drone restriction (FAA TFR FDC 6/9800)", id="carmel-indiana-faa-security-tfr-6-9800",
    kind="airspace", scope="radius", country="US", region="Indiana",
    lat=39.969167, lng=-86.13, radius_m=926, coord_source="FAA NOTAM FDC 6/9800 (39 58 09N / 86 07 48W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/9800 (temporary flight restrictions for special security reasons) says no UAS operations are authorized within 0.5 nautical miles (about 930 m) of the Brickyard VORTAC 049-degree radial at 14.4 NM (39 deg 58 min 09 sec N, 86 deg 07 min 48 sec W, Carmel), from the surface up to and including 400 ft AGL, daily from 1530 to 2100 EST (2030 to 0200 UTC) from 26 November to 24 December 2026 local time, except as the NOTAM describes. The NOTAM does not name the site being protected.",
    status="in_force_temporary", effective_from="2026-11-26", expires="2026-12-24", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (FAA TFR API, NOTAM 6/9800, read 2026-12-06): \"No UAS operations are authorized in the areas covered by this NOTAM (except as described).\" " + TFR_NOTE,
    source="https://tfr.faa.gov/tfr3/?page=detail_6_9800", publisher="Federal Aviation Administration (TFR)")

add_prisons(E, 0, 34)
