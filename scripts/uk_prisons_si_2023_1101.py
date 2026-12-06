"""Entries for the prisons and young offender institutions in the Schedule of SI 2023/1101 (read 2026-12-06).
add_prisons(E, start, end) appends Schedule rows [start:end] to a phase's entry list."""
import json, os, re
WALES = {"Berwyn", "Cardiff", "Parc", "Prescoed", "Swansea", "Usk"}
SRC = "https://www.legislation.gov.uk/uksi/2023/1101/made"

def add_prisons(E, start, end):
    rows = json.load(open(os.path.join(os.path.dirname(__file__), "phase17_uk_prisons_si_2023_1101.json")))["prisons"]
    for r in rows[start:end]:
        ring = r["ring"]
        pts = ring[:-1] if ring[0] == ring[-1] else ring
        lng = round(sum(p[0] for p in pts) / len(pts), 5); lat = round(sum(p[1] for p in pts) / len(pts), 5)
        nm = r["name"]
        plural = "/" in nm
        what = "these facilities" if plural else "the facility"
        E.append(dict(
            name=f"{nm} prison drone restriction zone (SI 2023/1101)", id=re.sub(r"[^a-z0-9]+", "-", nm.lower()).strip("-") + "-prison-drone-zone-si-2023-1101",
            kind="airspace", scope="venue", country="GB", region="Wales" if nm in WALES else "England",
            lat=lat, lng=lng, polygon=[ring], coord_source=f"SI 2023/1101 Schedule ({nm})",
            rules={"drones": "prohibited"},
            summary=(f"The Air Navigation (Restriction of Flying) (Prisons and Young Offender Institutions) (England and Wales) Regulations 2023 (SI 2023/1101, in force 25 January 2024) list {nm} in their Schedule. "
                     f"No unmanned aircraft may fly over {what}, an area bounded by straight lines joining the Schedule's points, below {r['alt_ft_amsl']} feet above mean sea level. "
                     "The restriction does not apply to unmanned aircraft operated by or on behalf of the Ministry of Justice, HM Prison and Probation Service, or a police force or fire service of England and Wales responding to an emergency, "
                     "or flying with the permission of the National Incident Management Unit, HM Prison and Probation Service, or whoever manages an overlapping Flight Restriction Zone or Restricted Area; where flying is already prohibited by other listed regulations, those apply instead. "
                     "The map area is the Schedule's polygon. Recording and camera glasses are not stated."),
            status="in_force", effective_from="2024-01-25", date="2023-10-16",
            lifecycle_note=(f"Official text (SI 2023/1101, reg. 3(2) and Schedule, read 2026-12-06 on legislation.gov.uk): \"No unmanned flight shall fly over a facility to which these Regulations apply below the altitude specified in Column 3 of the Schedule.\" "
                            f"Schedule entry: {nm}; Column 2: \"Straight lines successively joining the following points - {r['points_text']}\"; Column 3: {r['alt_ft_amsl']} (feet above mean sea level)."),
            source=SRC, publisher="UK legislation (legislation.gov.uk), Ministry of Justice"))
