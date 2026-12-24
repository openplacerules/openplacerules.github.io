"""Phase 15 (2026-12-06): calendar-tied and venue entries, each read from its official page on 2026-12-06.
Summaries say only what the official page says; anything else is "not stated"."""
import json, os, re
E = []

def add(**kw):
    E.append(kw)

# ---- New Year's Eve 2026 ----
add(name="London New Year celebrations 2026: restriction of flying (SI 2026/1221)", id="london-new-year-2026-restriction-of-flying-si-2026-1221",
    kind="airspace", scope="radius", country="GB", region="England",
    lat=51.50333, lng=-0.12028, radius_m=4630, coord_source="SI 2026/1221 reg. 3(1): circle of 2.5 NM centred 513012N 0000713W",
    rules={"drones": "prohibited"},
    summary="The Air Navigation (Restriction of Flying) (New Year Celebrations, London) Regulations 2026 (SI 2026/1221, made 20 November 2026) say that from 2000 UTC on 31 December 2026 to 0200 UTC on 1 January 2027 no aircraft is to fly below 2,500 feet above mean sea level within a circle of 2.5 nautical miles (about 4.6 km) centred at 51 deg 30 min 12 sec N, 0 deg 07 min 13 sec W, in central London. 'Aircraft' in the regulations is not limited to crewed aircraft, so the restriction covers drones and model aircraft. Exceptions in regulation 3(2) include aircraft approaching or departing London City, Heathrow or Battersea Heliport under air traffic control, flights with a permission issued by the Metropolitan Police Service, and police, emergency medical, Maritime and Coastguard Agency and King's Helicopter Flight aircraft. Recording and camera glasses are not stated.",
    status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True, date="2026-11-20",
    lifecycle_note="Official text (SI 2026/1221, reg. 3(1), read 2026-12-06 on legislation.gov.uk): \"beginning with 2000 hours on 31st December 2026 and ending with 0200 hours on 1st January 2027 no aircraft is to fly below 2,500 feet above mean sea level within the area bounded by a circle having a radius of 2.5 nautical miles centred at 513012N 0000713W.\" Times are UTC (the same as GMT in London on that night). The UK CAA's drone pages say airspace restrictions apply to all drones and model aircraft, including those under 250 g.",
    source="https://www.legislation.gov.uk/uksi/2026/1221/made",
    publisher="UK legislation (legislation.gov.uk), Department for Transport")

add(name="Mayor of London's New Year's Eve fireworks 2026 (event area)",
    kind="event", scope="venue", country="GB", region="England",
    geo="Victoria Embankment, London, United Kingdom",
    rules={"drones": "prohibited"},
    summary="The Greater London Authority's terms and conditions for the Mayor of London's New Year's Eve fireworks, lighting and music event (published 16 October 2026) say: 'Use of drones is also strictly prohibited and attempts to fly them in or around the Event area will result in loss thereof and possible prosecution.' The same terms list items that may not be brought into the ticketed viewing areas, including fireworks and sparklers. Recording and camera glasses are not stated in this clause. The point on the map is a landmark for the riverside event area, not an official boundary.",
    status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True, date="2026-10-16",
    lifecycle_note="Official text (London City Hall, 'London New Year's Eve: Terms and conditions', clause 3.6, read 2026-12-06): \"Use of drones is also strictly prohibited and attempts to fly them in or around the Event area will result in loss thereof and possible prosecution.\" A separate statutory airspace restriction (SI 2026/1221) applies over central London from 20:00 on 31 December 2026 to 02:00 on 1 January 2027.",
    source="https://www.london.gov.uk/events/london-new-years-eve-2026/london-new-years-eve-terms-and-conditions",
    publisher="Greater London Authority (London City Hall)")

add(name="Times Square New Year's Eve 2027 viewing areas",
    kind="event", scope="venue", country="US", region="New York",
    geo="Times Square, Manhattan, New York, United States",
    rules={"drones": "prohibited"},
    summary="The Times Square Alliance's official New Year's Eve FAQ for the 2027 Ball Drop lists items that are not permitted in the viewing areas: backpacks, large bags, umbrellas, lawn or folding chairs, picnic blankets, large coolers, alcohol, drones, weapons and other large items that could obstruct someone's view. It says all bags will be searched. Viewing areas open on a first-come, first-served basis on 31 December; the NYPD closes access block by block from 43rd Street and Broadway northward. Recording and camera glasses are not stated.",
    status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (Times Square Alliance, NYE FAQ, read 2026-12-06): \"Note that all bags will be searched. ... Items that are NOT permitted: Backpacks Large bags Umbrellas Lawn chairs or other folding chairs Picnic blankets Large coolers Alcohol Drones Weapons Other large items that could obstruct someone's view\". The Times Square Alliance produces the event with the NYPD; FAA airspace restrictions and New York City's own drone rules apply separately and are not part of this entry.",
    source="https://www.timessquarenyc.org/nye/nye-faq",
    publisher="Times Square Alliance", source_type="official")

VP = {v["slug"]: v for v in json.load(open(os.path.join(os.path.dirname(__file__), "phase15_sydney_nye_vantage_points.json")))["points"]}
VP_PICK = [("mrs-macquaries-point", "Mrs Macquarie's Point"),
           ("sydney-opera-house", "Sydney Opera House, Sydney"),
           ("east-circular-quay", "East Circular Quay, Sydney, Australia"),
           ("west-circular-quay", "Circular Quay West, The Rocks, Sydney, Australia"),
           ("barangaroo", "Barangaroo Reserve, Sydney, Australia"),
           ("darling-harbour", "Darling Harbour, Sydney, Australia"),
           ("observatory-hill", "Observatory Hill, Millers Point, Sydney, Australia"),
           ("dawes-point-tar-ra-park-the-rocks", "Dawes Point Park, Dawes Point, Sydney, Australia"),
           ("bradleys-head", "Bradleys Head, Mosman, Australia"),
           ("taronga-zoo", "Taronga Zoo, Mosman, Australia"),
           ("luna-park", "Luna Park Sydney, Milsons Point, Australia"),
           ("cockatoo-island", "Cockatoo Island, Sydney, Australia"),
           ("north-head", "North Head, Manly, Australia"),
           ("blues-point-reserve", "Blues Point Reserve, McMahons Point, Australia"),
           ("cremorne-point", "Cremorne Point, Cremorne, Australia")]
for slug, geo in VP_PICK:
    v = VP[slug]
    restr = [r for r in v["restr"] if r.startswith("No ")]
    mgr = v["managed"][0]
    hours = v["hours"][0] if v.get("hours") else "not stated"
    adm = " ".join(v.get("adm") or [])
    nm = v["name"].replace("Royal Botanic Garden Sydney: ", "")
    add(name=f"Sydney New Year's Eve 2026: {nm} vantage point", id=f"sydney-nye-2026-{slug}",
        kind="event", scope="venue", country="AU", region="New South Wales", geo=geo,
        rules={"drones": "prohibited"},
        summary=f"The official Sydney New Year's Eve site, produced by the City of Sydney, lists {v['name']} ({v['loc'][0]}) as a New Year's Eve 2026 fireworks vantage point managed by {mgr}. Its restrictions for the night are: {', '.join(restr)}. Hours on the night: {hours}. Admission: {adm} The page does not state recording or camera-glasses rules. CASA's recreational drone rules separately bar flying at night, over people and in populous areas such as events.",
        status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True, date="2026-12-06",
        lifecycle_note=f"Official text (sydneynewyearseve.com vantage-point page, read 2026-12-06), under 'Restrictions': \"No drones\" (full list: {'; '.join(restr)}). 'Managed by: {mgr}'. The listed hours run from 31 December 2026 into 1 January 2027; the entry lapses after the event.",
        source=f"https://www.sydneynewyearseve.com/vantage-points/{slug}",
        publisher="City of Sydney (Sydney New Year's Eve official site)")

# ---- National beginner drone rules ----
add(name="United Kingdom Drone and Model Aircraft Code (CAA)",
    kind="jurisdiction", scope="jurisdiction", country="GB", region=None,
    boundary="United Kingdom",
    rules={"drones": "restricted"},
    summary="The UK Civil Aviation Authority's Drone and Model Aircraft Code (open category, A1 and A3) says: fly below 120 m (400 ft) from the closest point of the earth's surface; keep at least 50 m horizontally from uninvolved people and do not fly over them (drones under 250 g or UK0, UK1 or C0 class may fly closer and over them, and C1 class may too from 1 January 2026 to 31 December 2027); never fly over people who are crowded together, whatever the size of drone; keep at least 150 m from residential, recreational, commercial and industrial areas (the same small-drone exceptions apply); never fly in an airport, airfield or spaceport Flight Restriction Zone without permission; follow airspace restrictions, which can be temporary, for example during events; and keep out of the way of emergency services. Most drones and model aircraft also need a Flyer ID. Recording and camera glasses are not stated (the Code separately covers privacy and data protection).",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (CAA, 'Where you can fly (points 3 to 9)', read 2026-12-06): \"You must keep a minimum horizontal distance of 50m between your drone or model aircraft and people.\" \"Never fly over people who are crowded together, no matter what size of drone or model aircraft you have.\" \"Keep at least 150m away from residential, recreational, commercial and industrial areas\". \"Most airports, airfields and spaceports have a Flight Restriction Zone (FRZ). Never fly in this zone unless you have permission\". Airport FRZs are also listed separately in the registry.",
    source="https://www.caa.co.uk/drones/open-category/drone-code/where-you-can-fly-points-3-to-9/",
    publisher="UK Civil Aviation Authority")

add(name="Australia recreational drone safety rules (CASA)",
    kind="jurisdiction", scope="jurisdiction", country="AU", region=None,
    boundary="Australia",
    rules={"drones": "restricted"},
    summary="CASA's drone safety rules for flying for fun, which it says apply everywhere in Australia and simplify Part 101 of the Civil Aviation Safety Regulations: do not fly higher than 120 m above ground level; keep at least 30 m from other people and never fly over a person; fly one drone at a time; only fly during daylight hours; do not fly in a populous area, including beaches, parks, events or sport ovals during games; keep the drone within visual line of sight; do not fly over or near areas affecting public safety or where emergency operations are underway; and do not fly a drone over 250 g within 5.5 km of a controlled airport (250 g or less may fly up to 45 m within 5.5 km but not in the airport boundary). No licence or registration is needed to fly for fun; flying for work has extra rules. Fines of up to $1,820 per offence can be issued. Recording and camera glasses are not stated (the page says 'Respect others' privacy').",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (CASA 'Drone rules', read 2026-12-06): \"You must not fly your drone higher than 120 m above ground level.\" \"You must keep your drone at least 30 m away from other people and never fly over another person.\" \"Only fly during daylight hours.\" \"You must not fly in a populous area. This includes beaches, parks, events, or sport ovals during games.\" The near-airport rule is also a separate registry entry (australia-flying-drones-near-airports).",
    source="https://www.casa.gov.au/knowyourdrone/drone-rules",
    publisher="Civil Aviation Safety Authority (CASA)")

# ---- CES 2027 ----
CES_REC = "'Cameras and video equipment are allowed on the show floor. Exhibitors and attendees may take pictures/video within the show for purposes of company media pieces, marketing materials, etc. Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of the exhibitor.'"
add(name="CES 2027 at the Las Vegas Convention Center (show rules)",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="Las Vegas Convention Center, Las Vegas, Nevada, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=f"The CES 2027 LVCC Exhibitor Manual (show rules and regulations for 6 to 9 January 2027) says: {CES_REC} Exhibitors may report inappropriate photographing of products to security. Drones, model aircraft and UAVs are permitted only with clearance from show management and the convention services manager, must follow FAA and Department of Homeland Security guidelines, weigh less than 55 lb, carry insurance, and may not fly in lobbies, restaurants or other common areas; indoors they may fly only in a defined exhibit booth with netting or another approved safety feature, not over populated areas; outdoors they need written FAA approval. Livestreaming from booths must not show other exhibitors' booths, identifiable people who are not booth staff (without a written waiver) or venue entrances and exits. Camera glasses are not stated. CES is a trade-only event.",
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-09", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (CES 2027 - LVCC, 'Show Rules & Regulations', read 2026-12-06): \"Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of the exhibitor.\" and \"Drones/Model Aircraft/Unmanned Aerial Vehicles (aka UAVs) are permitted; however, the following guidelines must be strictly adhered to: Must have clearance from show management ... May not be flown in lobbies, restaurants or other common areas.\" The manual is CES's official LVCC Exhibitor Manual, linked from ces.tech/exhibitor-guides/exhibitor-manuals and hosted by CES's official services contractor Freeman.",
    source="https://www.freemanco.com/store/show/ces/template-a?article=ShowRulesRegulations&showID=543082",
    publisher="Consumer Technology Association, CES 2027 LVCC Exhibitor Manual (hosted by Freeman)",
    via="https://www.ces.tech/exhibitor-guides/exhibitor-manuals/")

add(name="CES 2027 at the Venetian Expo (show rules)",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="Venetian Expo, Las Vegas, Nevada, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=f"The CES 2027 Venetian Expo & Convention Center Exhibitor Manual (show dates 6 to 9 January 2027) says: {CES_REC} Exhibitors may report inappropriate recording of products or displays to security. Drones, model aircraft and UAVs are permitted only under the manual's guidelines, starting with submitting a booth plan and a completed Drone Permission Form. Camera glasses are not stated. CES is a trade-only event.",
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-09", temporary=True, date="2026-12-06",
    lifecycle_note="Official text (CES 2027 - Venetian Expo & Convention Center, 'Show Rules & Regulations', read 2026-12-06): \"Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of the exhibitor.\" and \"Drones/Model Aircraft/Unmanned Aerial Vehicles (UAVs) are permitted; however, the following guidelines must be strictly adhered to: Must submit proposed booth plan and completed Drone Permission Form\". Linked from ces.tech's exhibitor manuals page; hosted by CES's official contractor Freeman.",
    source="https://www.freemanco.com/store/show/ces/template-a?article=ShowRulesRegulations&showID=543100",
    publisher="Consumer Technology Association, CES 2027 Venetian Expo Exhibitor Manual (hosted by Freeman)",
    via="https://www.ces.tech/exhibitor-guides/exhibitor-manuals/")

# ---- Stadiums ----
add(name="VELTINS-Arena (Gelsenkirchen)",
    kind="venue", scope="venue", country="DE", region="North Rhine-Westphalia",
    geo="Veltins-Arena, Gelsenkirchen, Germany",
    rules={"camera_glasses": "prohibited", "drones": "prohibited", "recording": "restricted"},
    summary="The VELTINS-Arena's property and stadium regulations (Grundstücks- und Stadionordnung, November 2026), section 5 'Verbote', bar visitors from carrying camera glasses (Kamerabrillen, smartglasses) anywhere in the regulations' scope, which covers the arena, the transit stop on Kurt-Schumacher-Straße, the Parkstadion area and the car parks. They also bar cameras, video cameras and other audio or video recording devices intended for commercial use unless the organizer has consented. Launching, flying, landing and operating drones, model aircraft or other unmanned aircraft is prohibited, and so is bringing or keeping drones; the organizer may use counter-drone measures.",
    status="in_force", date="2026-11-01",
    lifecycle_note="Official text (veltins-arena.de, 'AGB & Hausordnung', § 5 Verbote, read 2026-12-06): visitors may not carry \"u. Kamerabrillen (Smartglasses)\" and \"q. Kameras, Videokameras und sonstige Ton- oder Bildaufnahmegeräte, die für gewerbliche Zwecke bestimmt sind (sofern keine vorherige Einwilligung des Veranstalters vorliegt)\"; \"Das Starten, Fliegen, Landen und der Betrieb von Drohnen, Modellflugzeugen oder sonstigen unbemannten Luftfahrtsystemen ... ist im Geltungsbereich dieser Grundstücks- und Stadionordnung untersagt.\" The page links the 'Stadionordnung November 2026' PDF; the exact start date in November is not stated on the page.",
    source="https://www.veltins-arena.de/service/agb-hausordnung/",
    publisher="VELTINS-Arena (FC Schalke 04 Arena Management)")

VNSW = "Venues NSW's conditions of entry say all patrons, including accredited media, are prohibited from wearing smart glasses or similar wearable recording devices in and around sensitive areas, including change rooms, toilets, back-of-house areas, prayer rooms, parents' rooms and sensory rooms. Prohibited items include drones or operation of drones on Venues NSW land without prior written consent, cameras with detachable lenses larger than 200 mm, and video cameras and equipment including tripods and sound equipment (accredited media excepted). The page also says the precinct uses CCTV, body-worn cameras and facial recognition technology."
VNSW_Q = "Official text (venue conditions of entry, read 2026-12-06): \"All patrons (including accredited media) are prohibited from wearing smart glasses or similar wearable recording devices in and around sensitive areas, including change rooms, toilets, back-of-house areas, prayer rooms, parents' rooms, and sensory rooms.\" and \"Drones or operation of drones on Venues NSW land without prior written consent.\" Event organisers may add conditions."
for nm, geo, url in [("Allianz Stadium (Sydney Football Stadium)", "Allianz Stadium, Moore Park, Sydney, Australia", "https://www.allianzstadium.com.au/venue_entry_conditions"),
                     ("Accor Stadium (Sydney Olympic Park)", "Accor Stadium, Sydney Olympic Park, Australia", "https://www.accorstadium.com.au/venue_entry_conditions"),
                     ("CommBank Stadium (Parramatta)", "CommBank Stadium, Parramatta, Australia", "https://www.commbankstadium.com.au/venue_entry_conditions")]:
    add(name=nm, kind="venue", scope="venue", country="AU", region="New South Wales", geo=geo,
        rules={"camera_glasses": "restricted", "recording": "restricted", "drones": "restricted"},
        summary=VNSW, status="in_force", date="2026-12-06", lifecycle_note=VNSW_Q,
        source=url, publisher="Venues NSW")

# ---- Six Flags parks (park policies pages) ----
SF_UAV = "\"Six Flags prohibits the operation or use of any unmanned aerial vehicle on, from, or above Six Flags' premises absent specific written consent. This includes all UAVs, also commonly known as 'drones,' regardless of their size, weight or purpose.\""
SF = [("Six Flags Fiesta Texas", "fiestatexas", "Texas", "Six Flags Fiesta Texas, San Antonio, Texas", "No cameras (video, still, cell-phone, smart phones, etc.) are allowed on any rides at any time. No exceptions.", None),
      ("Six Flags Magic Mountain", "magicmountain", "California", "Six Flags Magic Mountain, Valencia, California", "No cameras of any kind (cell phones, glasses, body cam, etc.) are allowed on any rides at any time. No Exceptions.", "restricted"),
      ("Six Flags Great Adventure", "greatadventure", "New Jersey", "Six Flags Great Adventure, Jackson, New Jersey", "No cameras of any kind are allowed on any rides and any time. No Exceptions.", None),
      ("Six Flags Great America", "greatamerica", "Illinois", "Six Flags Great America, Gurnee, Illinois", "No cameras (video, still, cell-phone, smart phones, etc.) are allowed on any rides at any time. No exceptions.", None),
      ("Six Flags New England", "newengland", "Massachusetts", "Six Flags New England, Agawam, Massachusetts", "No cameras of any kind are allowed on any rides and any time. No Exceptions.", None),
      ("Six Flags Over Georgia", "overgeorgia", "Georgia", "Six Flags Over Georgia, Austell, Georgia", "No cameras of any kind are allowed on any rides and any time. No Exceptions.", None),
      ("Six Flags Discovery Kingdom", "discoverykingdom", "California", "Six Flags Discovery Kingdom, Vallejo, California", "No cameras of any kind are allowed on any rides at any time. No Exceptions.", None),
      ("Six Flags Darien Lake", "darienlake", "New York", "Six Flags Darien Lake, Darien Center, New York", "No cameras of any kind are allowed on any rides at any time. No Exceptions.", None)]
for nm, slug, reg, geo, ride, glasses in SF:
    rules = {"drones": "prohibited", "recording": "restricted"}
    if glasses: rules["camera_glasses"] = glasses
    add(name=nm, kind="theme_park", scope="venue", country="US", region=reg, geo=geo + ", United States", rules=rules,
        summary=f"{nm}'s park policies page says Six Flags prohibits the operation or use of any unmanned aerial vehicle (drone) on, from or above its premises, whatever its size, weight or purpose, absent specific written consent. Under Photography it says guests may photograph and film for personal use only; commercial photography needs Six Flags' written consent; cameras mounted to a vehicle, drone, cart, scooter or other moving object are not permitted; and '{ride}' " + ("Camera glasses are named in that on-ride ban; elsewhere in the park they are not separately stated." if glasses else "Camera glasses are not separately stated."),
        status="in_force", date="2026-12-06",
        lifecycle_note=f"Official text (sixflags.com/{slug}/code-of-conduct, Park Policies, read 2026-12-06): {SF_UAV} Photography: \"{ride}\"",
        source=f"https://www.sixflags.com/{slug}/code-of-conduct", publisher="Six Flags (park policies)")

add(name="Six Flags Over Texas", kind="theme_park", scope="venue", country="US", region="Texas",
    geo="Six Flags Over Texas, Arlington, Texas, United States",
    rules={"drones": "prohibited", "recording": "restricted", "camera_glasses": "restricted"},
    summary="Six Flags Over Texas's park policies say on-ride photography is strictly prohibited on most attractions without park permission, unless the recording device is a glasses-based micro camera (for example Meta glasses) secured to the head with an approved strap while riding. Small action cameras such as GoPro, DJI Osmo and DJI Pocket are not permitted on rides and attractions, and cameras mounted to a vehicle, drone, cart, scooter or other moving object are not permitted anywhere in the park. Drones are strictly prohibited on park property; requests must be made in writing under the company's drone policy. Commercial photography needs Six Flags' written consent.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (sixflags.com/overtexas/code-of-conduct, read 2026-12-06): \"On-ride photography is strictly prohibited on the majority of our attractions without park permission unless the recording device is a glasses-based micro camera (ex: Meta Glasses) that is secured to the head with an approved strap while riding.\" and \"Drones are strictly prohibited on park property for safety reasons.\" Individual rides may add restrictions.",
    source="https://www.sixflags.com/overtexas/code-of-conduct", publisher="Six Flags (park policies)")
