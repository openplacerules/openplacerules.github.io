"""Phase 14 (2026-12-06): three time-sensitive entries, each read from its official page on 2026-12-06.
Summaries say only what the official page says; anything else is "not stated"."""
E = []

def add(**kw):
    E.append(kw)

add(name="UK Parliament, Westminster estate (visitor security)",
    kind="legislature", scope="venue", country="GB", region="England",
    geo="Palace of Westminster, London, United Kingdom",
    rules={"camera_glasses": "prohibited"},
    summary="UK Parliament's visitor 'Security information' page lists camera-enabled wearable technology such as 'smart glasses', or anything with a camera that can be worn, under restricted items. A visitor who has one when going through security must hand it in and collect it on leaving, from the entrance where they were screened. For wearable technology used for accessibility or assistance, the page says reasonable adjustments may be available and asks visitors to contact the Security and Access hub in advance of their visit. Separately, Parliament's photography page allows personal, non-commercial photos only in Westminster Hall, St Stephen's Hall and the visitor area of New Palace Yard, and does not permit cameras or mobile phones in other parts of the tour routes or in the public galleries. Drones are not stated.",
    status="starts_soon", effective_from="2026-12-07", date="2026-12-07",
    lifecycle_note="Official text on the Security information page (read 2026-12-06), under 'Restricted items': \"If you have any of the following items when going through security, you will need to hand them in and collect them when you leave from the entrance at which you were screened: camera-enabled wearable technology such as 'smart glasses' or anything with a camera that can be worn\" and \"If you use wearable technology for accessibility or assistance purposes, reasonable adjustments may be available. Please contact the Security and Access hub (SecurityandAccessHub@parliament.uk) in advance of your visit.\" The page itself does not state a start date. The 7 December 2026 start is from a Parliament spokesperson's statement as quoted by BBC News and Reuters on 2 December 2026, so treat the date as reported, not official-page text; the entry shows as in force from that date.",
    source="https://www.parliament.uk/visiting/access/security/",
    publisher="UK Parliament")

add(name="Randwick City Council (Sydney): smart glasses resolution",
    kind="local_government", scope="multi_site", country="AU", region="New South Wales",
    geo="Randwick City Council, New South Wales, Australia",
    rules={"camera_glasses": "prohibited"},
    summary="On 22 September 2026 Randwick City Council carried resolution 273/26 (Notice of Motion NM78/26, Cr Veitch, 'Ban on Smart Glasses'). It resolves that Council receive a report as soon as practicable; update Council's conditions of entry and other policies to ban the use of smart glasses at Council owned or managed open spaces and facilities, including but not limited to Council's beaches, playgrounds, leisure and sport centres, surf clubs, sports fields and childcare centres, subject to any necessary provisions for people with significant vision impairments or other disabilities; communicate the change to users and stakeholders, including installing signage as necessary; and advocate to the federal government on the Privacy Act and a temporary ban on smart glasses imports. The minutes record a decision to change policy. They do not show that the conditions of entry have been updated or that a ban is in force at any site. Drones are not stated.",
    status="proposed", date="2026-09-22",
    lifecycle_note="Official text (minutes of the Ordinary Council meeting of 22 September 2026, item NM78/26, resolution 273/26, read 2026-12-06; the minutes were confirmed at the 27 October 2026 meeting): \"update Council's conditions of entry and other policies to ban the use of smart glasses at Council owned or managed open spaces and facilities including but not limited to Council's beaches, playgrounds, leisure and sport centres, surf clubs, sports fields and childcare centres, subject to any necessary provisions for people with significant vision impairments or other disabilities\". Status proposed: the resolution is adopted, but the minutes do not show the policy change itself, so the registry does not treat the ban as in force at these sites. The source is Randwick City Council's own agenda and minutes site (randwick.infocouncil.biz); the council's main website did not load for the registry's fetcher.",
    source="https://randwick.infocouncil.biz/Open/2026/09/OC_22092026_MIN_4129_AT.PDF",
    publisher="Randwick City Council (minutes of Ordinary Council, 22 September 2026)")

add(name="Miami G20 Summit drone restriction (FAA TFR FDC 6/1301)",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.829444, lng=-80.221667, radius_m=16668, coord_source="FAA NOTAM FDC 6/1301 (254946N/0801318W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/1301 (Special Security Instructions, 14 CFR 99.7): no UAS operations are authorized within a 9 nautical mile radius (about 16.7 km) of 25 deg 49 min 46 sec N, 80 deg 13 min 18 sec W (the Virginia Key VOR/DME 326-degree radial at 5.9 NM), from the surface up to and including 2,000 ft AGL, from 11 December 2026 at 0500 UTC (0000 EST) to 17 December 2026 at 0459 UTC (16 December 2026 at 2359 EST). Exceptions need an approved Special Governmental Interest (SGI) airspace waiver, requested at waivers.faa.gov, for UAS operations in direct support of national defense, homeland security, law enforcement, firefighting, search and rescue or disaster response; in support of event operations; or commercial operations with a valid statement of work. The FAA's G20 Summit flight advisory names this area among the airspace restrictions for the 2026 G20 Summit in Miami, 12 to 16 December 2026.",
    status="starts_soon", effective_from="2026-12-11", expires="2026-12-16", temporary=True, date="2026-12-05",
    lifecycle_note="Official text of NOTAM FDC 6/1301 (issued 2026-12-05 at 1505 UTC, read 2026-12-06 on tfr.faa.gov): \"No UAS operations are authorized in the areas covered by this NOTAM (except as described).\" Dates and times are those of the NOTAM, in UTC with local EST given. The registry holds one circle; other FAA restrictions for the same summit are separate entries or NOTAMs, for example FDC 6/1302 (2 NM around Doral, all aircraft, 12 to 15 December) and the VIP restrictions the FAA's flight advisory says will be issued (12 NM and 32 NM areas). Check tfr.faa.gov for changes before flying.",
    source="https://tfr.faa.gov/tfr3/?page=detail_6_1301",
    publisher="Federal Aviation Administration (TFR)",
    via="https://www.faasafety.gov/files/notices/2026/Nov/G20_Flight_Advisory_Final.pdf")
