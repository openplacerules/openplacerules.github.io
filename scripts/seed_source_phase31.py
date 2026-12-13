"""Phase 31 (2026-12-13): the FAA VIP temporary flight restrictions over Doral, Florida for the 2026 G20 Summit in Miami, each a 12 NM inner core
inside a 32 NM outer ring (FDC 6/2803, 13 to 14 December, and FDC 6/2809, 14 to 15 December local time); the camera-free Janet Jackson night at
Amerant Bank Arena, Sunrise, Florida on 12 December 2026; and visitor rules at Edinburgh Zoo, Alton Towers Resort, Windsor Castle, Chester Zoo,
the Royal Albert Hall and Madame Tussauds London. Each read from its official page or official account on 2026-12-13. Summaries say only what the
source says. No sourced rule found is not permission: entries leave out any activity the source does not mention."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-13")
    E.append(kw)

NM = 1852
DORAL_CENTER = "FAA NOTAM (DHP 066 degree radial at 3.8 NM, 25 49 46N / 80 17 15W)"

# ---------------- FAA VIP restrictions, Doral (G20 Summit) ----------------
add(
    name="Doral, Florida VIP restriction, 13 to 14 December, 32 NM outer ring (FAA TFR FDC 6/2803)",
    id="doral-florida-vip-tfr-32-nm-fdc-6-2803",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.829444, lng=-80.2875, radius_m=32 * NM,
    coord_source=DORAL_CENTER,
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2803 (temporary flight restrictions for VIP movement, 14 CFR 91.141) says no pilots may operate an aircraft, drones included, in the areas covered, "
        "except as the NOTAM describes. Area A is a 32 nautical mile outer ring (about 59.3 km) and Area B a 12 nautical mile inner core, both centred on the Dolphin VORTAC (DHP) "
        "066-degree radial at 3.8 NM (25 deg 49 min 46 sec N, 80 deg 17 min 15 sec W, Doral), from the surface up to and including 17,999 ft MSL, from 13 December 2026 at 2145 UTC "
        "(1645 EST) to 14 December 2026 at 2245 UTC (1745 EST). The 32 NM ring is the circle drawn here. Inside the 12 NM inner core, aircraft operations are prohibited except for "
        "listed law enforcement, military, air ambulance and screened scheduled commercial flights; in the outer ring, aircraft are limited to those arriving at or departing from local "
        "airfields, with transit allowed by ATC workload permitting, and must be on a flight plan with a discrete code and two-way radio contact. It lists unmanned aircraft systems (UAS) "
        "and model aircraft among operations not authorised in the TFR, and warns that federal agencies may seize or destroy drones that do not comply. It replaces FDC 6/2067 because of a change in times. "
        "The FAA's flight advisory for the 2026 G20 Summit in Miami (12 to 16 December 2026) describes this 12 NM inner core and 32 NM outer area around the same point, under 14 CFR 91.141, "
        "for UAS and crewed aircraft near Doral. The G20 restrictions FDC 6/1671 (9 NM, UAS) and FDC 6/1302 (2 NM, Doral) are separate entries."
    ),
    status="starts_soon", date="2026-12-11", effective_from="2026-12-13", expires="2026-12-14", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2803, issued 2026-12-11 at 2300 UTC, read 2026-12-13): \"Reason for NOTAM: Temporary flight restrictions for VIP Movement\"; "
        "\"Replaced NOTAM(s): 6/2067: Due to change in times\"; \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\"; "
        "\"THE FOLLOWING OPS ARE NOT AUTH WI THIS TFR: ... MODEL ACFT OPS, MODEL ROCKETRY, UNMANNED ACFT SYSTEMS (UAS)\". "
        "Overall \"Beginning Date and Time: December 13, 2026 at 2145 UTC\", \"Ending Date and Time: December 14, 2026 at 2245 UTC\". The registry end date is the NOTAM end date in UTC. "
        "The FAA flight advisory \"National Special Security Event 2026 G20 Summit, December 12 through December 16\" lists the 12 NM inner core and 32 NM outer area at 254946N/0801715W near Doral. "
        "The NOTAM does not name the event or a protectee. Times are those of the NOTAM (UTC, with local time as given). Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2803",
    publisher="Federal Aviation Administration (TFR)",
    via="https://www.faasafety.gov/files/notices/2026/Nov/G20_Flight_Advisory_Final.pdf", source_type="official",
)
add(
    name="Doral, Florida VIP restriction, 14 to 15 December, 32 NM outer ring (FAA TFR FDC 6/2809)",
    id="doral-florida-vip-tfr-32-nm-fdc-6-2809",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=25.829444, lng=-80.2875, radius_m=32 * NM,
    coord_source=DORAL_CENTER,
    rules={"drones": "prohibited"},
    summary=(
        "FAA NOTAM FDC 6/2809 (temporary flight restrictions for VIP movement, 14 CFR 91.141) says no pilots may operate an aircraft, drones included, in the areas covered, "
        "except as the NOTAM describes. Area A is a 32 nautical mile outer ring (about 59.3 km) and Area B a 12 nautical mile inner core, both centred on the Dolphin VORTAC (DHP) "
        "066-degree radial at 3.8 NM (25 deg 49 min 46 sec N, 80 deg 17 min 15 sec W, Doral), from the surface up to and including 17,999 ft MSL, from 15 December 2026 at 0200 UTC "
        "(14 December at 2100 EST) to 16 December 2026 at 0130 UTC (15 December at 2030 EST). The 32 NM ring is the circle drawn here. The operating rules match FDC 6/2803: "
        "inside the 12 NM inner core, aircraft operations are prohibited except for listed law enforcement, military, air ambulance and screened scheduled commercial flights; in the outer ring, "
        "aircraft are limited to those arriving at or departing from local airfields, with transit allowed by ATC workload permitting. It lists unmanned aircraft systems (UAS) and model aircraft "
        "among operations not authorised in the TFR, and warns that federal agencies may seize or destroy drones that do not comply. It replaces FDC 6/2802 because of a change in times. "
        "The FAA's flight advisory for the 2026 G20 Summit in Miami describes this 12 NM inner core and 32 NM outer area around the same point. FDC 6/2803 covers the earlier period from 13 December 2145 UTC."
    ),
    status="starts_soon", date="2026-12-12", effective_from="2026-12-15", expires="2026-12-16", temporary=True,
    lifecycle_note=(
        "Official text (FAA TFR detail, NOTAM FDC 6/2809, issued 2026-12-12 at 0034 UTC, read 2026-12-13): \"Reason for NOTAM: Temporary flight restrictions for VIP Movement\"; "
        "\"Replaced NOTAM(s): 6/2802: Due to change in times\"; \"No pilots may operate an aircraft in the areas covered by this NOTAM (except as described).\"; "
        "\"THE FOLLOWING OPS ARE NOT AUTH WI THIS TFR: ... MODEL ACFT OPS, MODEL ROCKETRY, UNMANNED ACFT SYSTEMS (UAS)\". "
        "Overall \"Beginning Date and Time: December 15, 2026 at 0200 UTC\", \"Ending Date and Time: December 16, 2026 at 0130 UTC\". The registry start and end dates are the NOTAM dates in UTC "
        "(the FAA list describes it as 14 to 15 December local time). The NOTAM does not name the event or a protectee. Check tfr.faa.gov for changes before flying."
    ),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_2809",
    publisher="Federal Aviation Administration (TFR)",
    via="https://www.faasafety.gov/files/notices/2026/Nov/G20_Flight_Advisory_Final.pdf", source_type="official",
)

# ---------------- Event ----------------
add(
    name="Janet Jackson at Amerant Bank Arena, 12 December 2026 (camera-free night)",
    id="janet-jackson-amerant-bank-arena-camera-free-night-2026-12-12",
    kind="event", scope="venue", country="US", region="Florida",
    geo="Amerant Bank Arena, Sunrise, Florida",
    rules={"recording": "prohibited"},
    summary=(
        "Amerant Bank Arena in Sunrise, Florida, said that, per the artist's request, 12 December 2026 was a camera-free night with Janet Jackson. Guests' phones stayed with them in a Yondr pouch: "
        "the screen still worked for tickets, texts and payments, but the cameras stayed covered all night, and guests were asked to keep the pouch sealed until they left. "
        "Guests who opened it or recorded would be removed without refund, and pouching happened in line. The post does not mention camera glasses or drones by name. "
        "This is an event rule for that night only; the arena's general policy is not recorded here."
    ),
    status="starts_soon", date="2026-12-10", effective_from="2026-12-12", expires="2026-12-12", temporary=True,
    lifecycle_note=(
        "Official text (Amerant Bank Arena, @AmerantArena on X, posted 2026-12-10 at 00:00 UTC, read 2026-12-13): \"Per the artist's request, December 12 at Amerant Bank Arena is a camera-free night with Janet Jackson.\" "
        "\"Your phone stays with you in a Yondr pouch. The screen still works for tickets, texts and payments; the cameras stay covered all night. Keep your pouch sealed until you leave. "
        "Guests who open it or record will be removed without refund. Arrive early: pouching happens in line.\" The same text was posted on the arena's Instagram account. "
        "The event was on 12 December 2026, so the entry is kept as a record and shows as expired after that date."
    ),
    source="https://x.com/AmerantArena/status/2130814754314740145",
    publisher="Amerant Bank Arena (official account)",
    via="https://www.instagram.com/amerantbankarena/p/Dgv0PfVPil_/", source_type="official",
)

# ---------------- Venues ----------------
add(
    name="Edinburgh Zoo (Royal Zoological Society of Scotland)",
    id="edinburgh-zoo-rzss",
    kind="venue", scope="venue", country="GB", region="Scotland",
    geo="Edinburgh Zoo, Edinburgh",
    rules={"camera_glasses": "restricted", "recording": "restricted", "drones": "prohibited"},
    summary=(
        "The Royal Zoological Society of Scotland's entry terms say the use of any device or technology to photograph, film, video or audio record other visitors, staff or other individuals "
        "without their knowledge and appropriate consent is prohibited, and name wearable technology such as smart glasses among the devices covered. RZSS may ask people to stop recording, "
        "delete unauthorised recordings or leave. Photos and videos taken on RZSS premises may only be used for personal, non-commercial purposes. Edinburgh Zoo and Highland Wildlife Park are "
        "strictly no-fly zones, and drones are strictly forbidden without the express written permission of the Communications and Animals departments."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (RZSS Entry Terms and Conditions, Photography, filming and recording, read 2026-12-13): \"The use of any device or technology to photograph, film, video or audio record other visitors, staff or other individuals "
        "without their knowledge and appropriate consent is prohibited. This includes, but is not limited to, mobile phones, cameras, tablets, wearable technology such as smart glasses and any other devices capable of capturing images, video or audio.\" "
        "Regulations: \"both Edinburgh Zoo and Highland Wildlife Park are strictly no fly zones. This includes drones which are strictly forbidden without the express written permission of the Communications and Animals departments\"."
    ),
    source="https://www.edinburghzoo.org.uk/entry-terms", publisher="Royal Zoological Society of Scotland", source_type="official",
)
add(
    name="Alton Towers Resort",
    id="alton-towers-resort",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Alton Towers, Staffordshire",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Alton Towers Resort lists drones among the prohibited items that cannot be brought into the resort. For safety, on-ride filming by guests is strictly prohibited on all attractions, "
        "including phones, cameras, GoPros or any other recording devices while rides are in motion. In the Waterpark, filming and photography should be kept to a minimum and only of a guest's "
        "immediate group; underwater filming and photography are strictly prohibited, phones and cameras are not allowed within the pools or on Waterpark attractions, and filming and photography "
        "of any kind are strictly prohibited in the changing room area. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Alton Towers Resort, Security Information, Prohibited items, read 2026-12-13): \"Drones\". "
        "Help centre, \"Can I film on the rides using a GoPro/Other filming Equipment?\": \"on-ride filming by guests is strictly prohibited on all attractions. This includes the use of phones, cameras, GoPros, or any other recording devices while rides are in motion.\" "
        "Help centre, Waterpark: \"Underwater filming/photography is strictly prohibited and the use of phones/cameras is not allowed within the pools or on our Waterpark attractions. Filming and photography of any kind is strictly prohibited in the changing room area.\""
    ),
    source="https://www.altontowers.com/about-alton-towers/security/", publisher="Alton Towers Resort (Merlin Entertainments)",
    via="https://support.altontowers.com/hc/en-us/articles/115003511892-Can-I-film-on-the-rides-using-a-GoPro-Other-filming-Equipment", source_type="official",
)
add(
    name="Windsor Castle",
    id="windsor-castle",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Windsor Castle, Windsor",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "The Royal Collection Trust's practical information for Windsor Castle says photography and filming, including wearable devices, are not permitted inside the State Apartments or St George's Chapel, "
        "and the use of drones is not permitted anywhere in Windsor Castle. Photography and filming for non-commercial purposes are encouraged in the outside areas of the Castle Precincts. "
        "No part of the castle may be used as the setting for wedding photography, and commercial filming needs an application."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Royal Collection Trust, Windsor Castle practical information, Photography, filming and mobile phones, read 2026-12-13): \"Photography and filming including wearable devices are not permitted inside the State Apartments or St George's Chapel. "
        "The use of drones is not permitted anywhere in Windsor Castle.\" \"Photography and filming for non-commercial purposes are encouraged in the outside areas of the Castle Precincts.\""
    ),
    source="https://www.rct.uk/visit/windsor-castle/practical-information", publisher="Royal Collection Trust", source_type="official",
)
add(
    name="Chester Zoo",
    id="chester-zoo",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Chester Zoo, Chester",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Chester Zoo's terms and conditions say strictly no drone filming can be carried out above the zoo and surrounding land owned by the zoo. Photos, video and other image recordings taken on the zoo premises "
        "are deemed for personal domestic use only; filming or photography for public broadcast, commercial purposes, training or student projects is prohibited without the zoo's prior written agreement. "
        "The zoo's guest charter asks visitors to respect the privacy of team members and other guests and not to photograph or film anyone without gaining their permission first. Camera glasses are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Chester Zoo Terms and Conditions, 11.4 and 11.2, read 2026-12-13): \"Strictly no drone filming can be carried out above the zoo and surrounding land owned by the zoo.\" "
        "\"Any photographs and/or video or other image recordings which you take whilst on the Zoo premises (Images) are deemed to be for personal domestic use only.\" "
        "Guest Charter: \"Please respect the privacy of our team members and other guests. Do not photograph or film anyone without gaining their permission first.\""
    ),
    source="https://www.chesterzoo.org/footer/corporate-information/terms-and-conditions", publisher="Chester Zoo (North of England Zoological Society)",
    via="https://www.chesterzoo.org/tickets-membership-experiences/plan-your-visit/guest-charter", source_type="official",
)
add(
    name="Royal Albert Hall, London",
    id="royal-albert-hall-london",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Royal Albert Hall, London",
    rules={"recording": "restricted"},
    summary=(
        "The Royal Albert Hall's terms and conditions say photography and recording policies are set by the promoter of each event and are often only confirmed on the day of the performance. "
        "In general the Hall encourages customers to enjoy performances as live events and not to persistently photograph or record them. Its visitor FAQs say a few photos or a short video at an "
        "appropriate moment may be fine, ask visitors not to persistently photograph or record a performance, and say never to use flash. Camera glasses and drones are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Royal Albert Hall Terms and Conditions, 2.2 Photography and Recording, read 2026-12-13): \"Photography / recording policies are set by the promoter of each event and are often only confirmed on the day of the performance. "
        "In general the Hall encourages customers to enjoy performances as live events and not to persistently photograph or record them.\" "
        "FAQs: \"Please do not persistently photograph or record a performance and never use flash.\""
    ),
    source="https://www.royalalberthall.com/site/terms-and-conditions", publisher="Royal Albert Hall",
    via="https://www.royalalberthall.com/visit/general-information/faqs", source_type="official",
)
add(
    name="Madame Tussauds London",
    id="madame-tussauds-london",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Madame Tussauds, Marylebone Road, London",
    rules={"recording": "restricted"},
    summary=(
        "Madame Tussauds London's help centre says visitors can bring their own camera and take photographs of themselves and their party with the figures and sets, "
        "but photography and filming are not permitted on the Spirit of London ride. Camera crews who want to film on the premises are asked to contact the press office. "
        "Camera glasses and drones are not mentioned."
    ),
    status="in_force", date=None,
    lifecycle_note=(
        "Official text (Madame Tussauds London help centre, \"Can I bring a camera?\", read 2026-12-13): \"Of course, you can bring your own camera and take photographs of you and your party with our figures and incredible sets!\" "
        "\"Please note: Photography and filming are not permitted on the Spirit of London ride.\""
    ),
    source="https://support.madametussauds.co.uk/hc/en-us/articles/212061389-Can-I-bring-a-camera", publisher="Madame Tussauds London (Merlin Entertainments)", source_type="official",
)
