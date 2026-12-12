"""Phase 30 (2026-12-12): registry expansion batch 8. The FAA VIP temporary flight restriction over Newark and East Rutherford on the day of the
Army-Navy Game at MetLife Stadium (FDC 6/2175, with the same restriction issued as 6/2177 and 6/2178 for other centres), which reaches all of New York City;
other FAA temporary flight restrictions published for 12 to 18 December 2026 (Palm Beach drone restriction 6/2225, Middleburg VIP 6/2593, Doral VIP 6/2592,
West Palm Beach VIP 6/2800, Santa Rosa Island / Eglin 6/2761, Idaho National Laboratory 6/2436); and visitor rules at the Library of Congress, Shakespeare's Globe,
Kennedy Space Center Visitor Complex and Warner Bros. Studio Tour London. Each read from its official page on 2026-12-12. Summaries say only what the source says.
No sourced rule found is not permission: entries leave out any activity the source does not mention.

Dubai / UAE delivery robots (Yango): checked on 2026-12-12. The public sources found are news of deployments (Yango with noon in Sobha Hartland, the Dubai
Internet City agreement) and Dubai's general autonomous-vehicle law and bylaw (Law No. 9 of 2023, Administrative Resolution No. 939 of 2025, Executive Council
Resolution No. 14 of 2026), which list vehicle categories and licensing but do not mention delivery robots or where they may operate on pavements.
No public Dubai or UAE rule on where delivery robots may operate was found, so no entry was added."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-12")
    E.append(kw)

NM = 1852

# ---------------- FAA temporary flight restrictions ----------------
add(
    name="Army-Navy Game, MetLife Stadium and New York area VIP restriction, 12 December (FAA TFR FDC 6/2175)",
    id="army-navy-game-metlife-stadium-vip-tfr-fdc-6-2175",
    kind="airspace", scope="radius", country="US", region="New Jersey",
    lat=40.808611, lng=-74.065, radius_m=30 * NM,
    coord_source="FAA NOTAM FDC 6/2175 Areas C and D (TEB 194 degree radial at 2.4 NM, 40 48 31N / 74 03 54W)",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2175 (temporary flight restrictions for VIP movement, 14 CFR 91.141; FAA local name \"261212 Newark/East Rutherford VIP\") says no pilots may operate an aircraft, "
        "drones included, in the areas covered, except as the NOTAM describes. It lists unmanned aircraft systems (UAS) and model aircraft among operations not authorised in the TFR, and warns "
        "that the Defense Department, Homeland Security or Justice Department may seize or destroy drones that do not comply. Each area is a 10 nautical mile inner core inside a 30 nautical mile "
        "outer ring (about 55.6 km), from the surface up to and including 17,999 ft MSL, on Saturday 12 December 2026: from 1815 to 1930 UTC (1315 to 1430 EST) around the Teterboro VOR/DME 218-degree "
        "radial at 10.5 NM (40 deg 41 min 33 sec N, 74 deg 10 min 07 sec W, near Newark); from 1845 to 2345 UTC (1345 to 1845 EST) around the Teterboro VOR/DME 194-degree radial at 2.4 NM "
        "(40 deg 48 min 31 sec N, 74 deg 03 min 54 sec W, near MetLife Stadium, East Rutherford), which is the circle drawn here; and from 2245 UTC to 0045 UTC on 13 December (1745 to 1945 EST) "
        "back around the Newark point. The same restriction was issued as FDC 6/2177 (Boston Center) and FDC 6/2178 (Washington Center). The NOTAM does not name the event or a protectee. "
        "The FAA publicly called the Army-Navy Game at MetLife Stadium on 12 December a No Drone Zone, and the 30 NM rings cover New York City. The standing FAA stadium restriction "
        "(FDC 4/3621, 3 NM around stadiums during NFL and NCAA Division One football games) is a separate entry. UAS exceptions go through a Special Governmental Interest (SGI) waiver at waivers.faa.gov."
    ),
    status="in_force_temporary", date="2026-12-09", effective_from="2026-12-12", expires="2026-12-13", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2175, issued 2026-12-09 at 1723 UTC, read 2026-12-12): \"Reason for NOTAM: Temporary flight restrictions for VIP Movement\"; "
        "\"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\"; \"THE FOLLOWING OPS ARE NOT AUTH WI THIS TFR: ... MODEL ACFT OPS, MODEL ROCKETRY, UNMANNED ACFT SYSTEMS (UAS)\". "
        "Overall \"Beginning Date and Time: December 12, 2026 at 1815 UTC\", \"Ending Date and Time: December 13, 2026 at 0045 UTC\". The registry end date is the NOTAM end date in UTC. "
        "The FAA's No Drone Zone message for the Army-Navy Game was posted by @FAANews on 11 December 2026. The FAA lists the NOTAM under Newark, New Jersey and East Rutherford, New Jersey. "
        "Times are those of the NOTAM (UTC, with local time as given). Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2175",
    publisher="Federal Aviation Administration (TFR)",
    via="https://x.com/FAANews/status/2131464140262674581", source_type="official",
)
add(
    name="Palm Beach, Florida drone restriction, 12 to 13 December (FAA TFR FDC 6/2225)",
    id="palm-beach-florida-drone-restriction-faa-tfr-fdc-6-2225",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=26.688056, lng=-80.104722, radius_m=2 * NM,
    coord_source="FAA NOTAM FDC 6/2225 (PBI 299 degree radial at 1.1 NM, 26 41 17N / 80 06 17W)",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2225 (temporary flight restrictions for special security reasons, 14 CFR 99.7) says no UAS operations are authorized within 2 nautical miles (about 3.7 km) of the Palm Beach "
        "VORTAC (PBI) 299-degree radial at 1.1 NM (26 deg 41 min 17 sec N, 80 deg 06 min 17 sec W), from the surface up to and including 2,000 ft AGL, from 12 December 2026 at 2359 UTC "
        "(1859 EST) to 13 December 2026 at 2330 UTC (1830 EST), except as the NOTAM describes. Exceptions need an approved Special Governmental Interest (SGI) airspace waiver for UAS operations in direct "
        "support of national defense, homeland security, law enforcement, firefighting, search and rescue or disaster response; in support of event operations; or commercial operations with a valid statement of work. "
        "The NOTAM does not name the site being protected. The standing Palm Beach security TFR FDC 6/0100 (1 NM) is a separate entry."
    ),
    status="starts_soon", date="2026-12-09", effective_from="2026-12-12", expires="2026-12-13", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2225, issued 2026-12-09 at 2203 UTC, read 2026-12-12): \"No UAS operations are authorized in the areas covered by this NOTAM (except as described).\" "
        "Effective \"From December 12, 2026 at 2359 UTC (December 12, 2026 at 1859 EST) To December 13, 2026 at 2330 UTC (December 13, 2026 at 1830 EST)\". Registry dates are the NOTAM's UTC dates. "
        "Times are those of the NOTAM (UTC, with local time as given). Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2225",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)
add(
    name="Middleburg, Virginia VIP restriction, 12 to 13 December (FAA TFR FDC 6/2593)",
    id="middleburg-virginia-vip-tfr-fdc-6-2593",
    kind="airspace", scope="radius", country="US", region="Virginia",
    lat=38.964722, lng=-77.755833, radius_m=5 * NM,
    coord_source="FAA NOTAM FDC 6/2593 (AML 286 degree radial at 13.7 NM, 38 57 53N / 77 45 21W)",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2593 (temporary flight restrictions for VIP movement, 14 CFR 91.141) says no pilots may operate an aircraft, drones included, within 5 nautical miles (about 9.3 km) of the Armel "
        "VOR/DME (AML) 286-degree radial at 13.7 NM (38 deg 57 min 53 sec N, 77 deg 45 min 21 sec W, Middleburg), from the surface up to and including 4,999 ft AGL, from 13 December 2026 at 0100 UTC "
        "(12 December at 2000 EST) to 13 December 2026 at 2230 UTC (1730 EST), except as the NOTAM describes: aircraft must squawk a discrete ATC code and stay in two-way radio contact with ATC; law enforcement, "
        "firefighting and air ambulance flights on active missions are listed as exceptions; transient operations are authorised for safety of flight or operational demands, and aircraft may not loiter. "
        "It warns that drones that do not comply may be seized or destroyed by federal agencies. The NOTAM does not name a protectee. UAS waivers go through waivers.faa.gov."
    ),
    status="starts_soon", date="2026-12-11", effective_from="2026-12-13", expires="2026-12-13", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2593, issued 2026-12-11 at 1219 UTC, read 2026-12-12): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" "
        "Effective \"From December 13, 2026 at 0100 UTC (December 12, 2026 at 2000 EST) To December 13, 2026 at 2230 UTC (December 13, 2026 at 1730 EST)\". It is an all-aircraft restriction, coded drones prohibited "
        "as in the registry's other all-aircraft security and VIP TFRs. Registry dates are the NOTAM's UTC dates. Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2593",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)
add(
    name="Doral, Florida VIP restriction, 12 December (FAA TFR FDC 6/2592)",
    id="doral-florida-vip-tfr-fdc-6-2592",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.8025, lng=-80.313056, radius_m=6 * NM,
    coord_source="FAA NOTAM FDC 6/2592 (DHP 090 degree radial at 2 NM, 25 48 09N / 80 18 47W)",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2592 (temporary flight restrictions for VIP movement, 14 CFR 91.141) says no pilots may operate an aircraft, drones included, within 6 nautical miles (about 11.1 km) of the Dolphin "
        "VORTAC (DHP) 090-degree radial at 2 NM (25 deg 48 min 09 sec N, 80 deg 18 min 47 sec W, Doral), from the surface up to and including 4,999 ft AGL, from 12 December 2026 at 1915 UTC (1415 EST) to "
        "2345 UTC (1845 EST), except as the NOTAM describes: aircraft must squawk a discrete ATC code and stay in two-way radio contact with ATC; law enforcement, firefighting and air ambulance flights on active "
        "missions are listed as exceptions; transient operations are authorised for safety of flight or operational demands, and aircraft may not loiter. It warns that drones that do not comply may be seized or "
        "destroyed by federal agencies. It replaces FDC 6/2404 because of a change in times. The G20 restrictions FDC 6/1671 and 6/1302 are separate entries."
    ),
    status="starts_soon", date="2026-12-11", effective_from="2026-12-12", expires="2026-12-12", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2592, issued 2026-12-11 at 1203 UTC, read 2026-12-12): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" "
        "\"Replaced NOTAM(s): 6/2404: due to change in times\". Effective \"From December 12, 2026 at 1915 UTC (December 12, 2026 at 1415 EST) To December 12, 2026 at 2345 UTC (December 12, 2026 at 1845 EST)\". "
        "All-aircraft restriction, coded drones prohibited as in the registry's other all-aircraft TFRs. Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2592",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)
add(
    name="West Palm Beach, Florida VIP restriction, 12 to 13 December (FAA TFR FDC 6/2800)",
    id="west-palm-beach-florida-vip-tfr-fdc-6-2800",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=26.679722, lng=-80.0575, radius_m=30 * NM,
    coord_source="FAA NOTAM FDC 6/2800 Area A (PBI 094 degree radial at 1.6 NM, 26 40 47N / 80 03 27W)",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2800 (temporary flight restrictions for VIP movement, 14 CFR 91.141) says no pilots may operate an aircraft, drones included, in the areas covered, except as the NOTAM describes. "
        "Area A is a 30 nautical mile radius (about 55.6 km) around the Palm Beach VORTAC (PBI) 094-degree radial at 1.6 NM (26 deg 40 min 47 sec N, 80 deg 03 min 27 sec W), excluding two 2 NM circles, "
        "from the surface up to and including 17,999 ft MSL; Area B is the 10 nautical mile inner core around the same point. Both run from 13 December 2026 at 0130 UTC (12 December at 2030 EST) to "
        "13 December 2026 at 2230 UTC (1730 EST). Inside the 10 NM core, operations other than those listed are prohibited except for approved law enforcement, military aircraft directly supporting the Secret Service "
        "and the Office of the President, approved air ambulances and certain scheduled commercial carriers; in the outer ring, aircraft are limited to those arriving at or departing local airfields, with transit only "
        "as ATC allows. It replaces FDC 6/2193 because of a change in TSA gateway times. The map circle shows the 30 NM outer ring without the excluded circles."
    ),
    status="starts_soon", date="2026-12-11", effective_from="2026-12-13", expires="2026-12-13", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2800, issued 2026-12-11 at 2216 UTC, read 2026-12-12): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" "
        "\"Replaced NOTAM(s): 6/2193: Due to change in TSA Gateway times\". Effective \"From December 13, 2026 at 0130 UTC (December 12, 2026 at 2030 EST) To December 13, 2026 at 2230 UTC (December 13, 2026 at 1730 EST)\". "
        "All-aircraft restriction, coded drones prohibited as in the registry's other all-aircraft TFRs. Registry dates are the NOTAM's UTC dates. Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2800",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)
add(
    name="Santa Rosa Island, Florida (Eglin AFB munitions test) restriction, 14 to 18 December (FAA TFR FDC 6/2761)",
    id="santa-rosa-island-eglin-florida-faa-security-tfr-fdc-6-2761",
    kind="airspace", scope="venue", country="US", region="Florida",
    lat=30.19, lng=-86.76,
    polygon=[[
        [-86.823611, 30.392778], [-86.786944, 30.397778], [-86.656667, 30.324167], [-86.570833, 30.2475],
        [-86.549722, 30.156944], [-86.608611, 30.05], [-86.66, 30.000278], [-86.776389, 29.981389],
        [-86.852222, 30.011111], [-86.952222, 30.092222], [-86.969444, 30.186389], [-86.916667, 30.286944],
        [-86.823611, 30.392778],
    ]],
    coord_source="FAA NOTAM FDC 6/2761 boundary points",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2761 (temporary flight restrictions for special security reasons, 14 CFR 99.7; FAA local name \"261214-18 Eglin AFB Munitions Test\") says no pilots may operate an aircraft, drones included, "
        "in a polygon over Santa Rosa Island, Florida, from the surface up to and including 60,000 ft MSL, daily from 1330 to 2000 UTC (0730 to 1400 CST) from 14 to 18 December 2026, except as the NOTAM describes "
        "and excluding airspace over international waters: aircraft entering or exiting must be on an active IFR or VFR flight plan with a discrete ATC code and stay in two-way radio contact with ATC."
    ),
    status="starts_soon", date="2026-12-11", effective_from="2026-12-14", expires="2026-12-18", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail and NOTAM data, FDC 6/2761, issued 2026-12-11 at 1854 UTC, read 2026-12-12): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" "
        "\"In UTC: 1330 to 2000 UTC Daily starting December 14 and ending December 18.\" All-aircraft restriction, coded drones prohibited as in the registry's other all-aircraft security TFRs. "
        "The polygon is drawn from the NOTAM boundary points. Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2761",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)
add(
    name="Idaho National Laboratory restriction, 14 to 18 December (FAA TFR FDC 6/2436)",
    id="idaho-national-laboratory-faa-security-tfr-fdc-6-2436",
    kind="airspace", scope="venue", country="US", region="Idaho",
    lat=43.73, lng=-112.79,
    polygon=[[
        [-112.75, 43.916667], [-112.65, 43.916667], [-112.833333, 43.55], [-112.933333, 43.583333], [-112.75, 43.916667],
    ]],
    coord_source="FAA NOTAM FDC 6/2436 boundary points",
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2436 (temporary flight restrictions for special security reasons, 14 CFR 99.7; FAA local name \"261214-18 Idaho National Laboratory\") says no pilots may operate an aircraft, drones included, "
        "in a four-sided area west of Idaho Falls, Idaho, from the surface up to and including 8,000 ft MSL, daily from 1400 to 0200 UTC (0700 to 1900 MST) from 14 to 18 December 2026 local time, except as the NOTAM "
        "describes: aircraft entering or exiting must be on an active IFR or VFR flight plan with a discrete ATC code and stay in two-way radio contact with ATC."
    ),
    status="starts_soon", date="2026-12-10", effective_from="2026-12-14", expires="2026-12-19", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail and NOTAM data, FDC 6/2436, issued 2026-12-10 at 1828 UTC, read 2026-12-12): \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\" "
        "\"In UTC: 1400 to 0200 UTC Daily starting December 14 and ending December 19. In Local MST: 0700 to 1900 MST Daily starting December 14 and ending December 18.\" The last daily window ends on 19 December UTC, "
        "so the registry keeps it until then. All-aircraft restriction, coded drones prohibited as in the registry's other all-aircraft security TFRs. The polygon is drawn from the NOTAM boundary points. "
        "Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2436",
    publisher="Federal Aviation Administration (TFR)", source_type="official",
)

# ---------------- Venues ----------------
add(
    name="Library of Congress (Thomas Jefferson Building), Washington",
    id="library-of-congress-washington-photography-rules",
    kind="venue", scope="venue", country="US", region="District of Columbia",
    geo="Library of Congress, Washington",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "The Library of Congress says that during a regular timed-entry visit, visitors may take informal photographs for personal use: spontaneous casual tourist photography with no supplemental equipment beyond "
        "the single device capturing the images (no selfie sticks, supplemental lighting, microphones or other props). Formal photography for personal use, such as posed or staged portraits, engagement or wedding "
        "photography, graduation photos and non-commercial content creation, and commercial, promotional, media or news photography, is strictly prohibited on a regular timed-entry ticket and needs a permit or "
        "permission; formal photography is permitted only in the Great Hall and Mezzanine of the Thomas Jefferson Building. \"Photography\" includes all photography, videography or other filming through any device "
        "or technology. Drones are not permitted anywhere on U.S. Capitol Complex grounds, including in any Library facilities. Camera glasses are not mentioned by name."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Library of Congress, Rules of Behavior for Photography on Library Premises, read 2026-12-12): \"During a regular timed-entry ticket, you may take informal photographs for your personal use.\" "
        "\"Regular timed-entry tickets are NOT valid for: Formal photography for personal use ... Engaging in these types of photography during a regular timed-entry ticket is strictly prohibited.\" "
        "\"Drones are not permitted anywhere on U.S. Capitol Complex grounds, including in any Library facilities.\""
    ),
    source="https://www.loc.gov/visit/rules-of-behavior/", publisher="Library of Congress", source_type="official",
)
add(
    name="Shakespeare's Globe, London",
    id="shakespeares-globe-london",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Shakespeare's Globe, Bankside, London",
    rules={"recording": "restricted"},
    summary=(
        "Shakespeare's Globe's visitor code of conduct says filming and photography are not allowed without prior permission, and asks visitors to ask a volunteer, tour guide or member of staff for advice for shows "
        "and guided tours. The code covers the site, including the Piazza outside the Globe Theatre. Camera glasses and drones are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Shakespeare's Globe, Code of Conduct, read 2026-12-12): \"Filming and photography are not allowed without prior permission.\""),
    source="https://www.shakespearesglobe.com/policies/visitor-guidelines/", publisher="Shakespeare's Globe", source_type="official",
)
add(
    name="Kennedy Space Center Visitor Complex",
    id="kennedy-space-center-visitor-complex",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Kennedy Space Center Visitor Complex, Florida",
    rules={"drones": "prohibited"},
    summary=(
        "The Kennedy Space Center Visitor Complex security page lists prohibited items and says UAS or drones are strictly prohibited and will be confiscated if operated on Kennedy Space Center property. "
        "Photography and camera glasses are not addressed in the list read."
    ),
    status="in_force", date=None,
    lifecycle_note=("Official text (Kennedy Space Center Visitor Complex, Security Information, read 2026-12-12): \"UAS or drones are strictly prohibited and will be confiscated if operated on Kennedy Space Center property\"."),
    source="https://www.kennedyspacecenter.com/info/plan-your-visit/security/", publisher="Kennedy Space Center Visitor Complex", source_type="official",
)
add(
    name="Warner Bros. Studio Tour London",
    id="warner-bros-studio-tour-london",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Warner Bros. Studio Tour London, Leavesden",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Warner Bros. Studio Tour London says photographs and video footage with handheld cameras and mobile devices are allowed in most areas, apart from within the pre-show cinema and green screen areas. "
        "Filming with tripods and other specialist photographic equipment, such as drones, is not permitted across the site, including exterior areas such as the car park; press, camera crews and commercial "
        "photographers are asked to contact the tour. Photography is also not permitted in the bag-check area. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Warner Bros. Studio Tour London, Tour Experience FAQs, read 2026-12-12): \"The taking of photographs and video footage with handheld cameras and mobile devices is allowed in most areas, apart from "
        "within the pre-show cinema and green screen areas.\" \"filming with the use of tripods and other specialist photographic equipment (such as drones) is not permitted across the site, including in exterior areas such as the car park.\""
    ),
    source="https://www.wbstudiotour.co.uk/faqs/tour-experience/", publisher="Warner Bros. Studio Tour London", source_type="official",
)
