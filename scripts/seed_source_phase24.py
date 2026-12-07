"""Phase 24 (2026-12-07): registry expansion batch 4, January and February 2027 events and venues. Five more CES 2027 venues read from
CES's own Freeman-hosted exhibitor manuals and the CES hospitality-suite guide, the SoFi Stadium (Super Bowl LXI) and Allegiant Stadium
(2027 CFP National Championship) policies, Hard Rock Stadium, Allianz Stadium Twickenham, Daytona International Speedway, Messe Berlin
house rules, the Sundance Film Festival 2027 theatre rules, Dakar 2027 service-team regulations and the WEF 2027 airspace notice from the
Swiss Armed Forces. Each read from its official page on 2026-12-07. Summaries say only what the source says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

FM = "https://www.freemanco.com/store/show/ces/template-a?article=ShowRulesRegulations&showID="
MANUALS = "https://www.ces.tech/exhibitor-guides/exhibitor-manuals/"
NOTE_PHOTO = ("Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of the "
              "exhibitor")

# ---------------- CES 2027 venues ----------------
add(
    name="CES 2027 at ARIA (show rules)",
    id="ces-2027-at-aria-show-rules",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="ARIA Resort & Casino, Las Vegas, Nevada",
    rules={"recording": "restricted"},
    summary=(
        "The CES 2027 ARIA Exhibitor Manual (show dates 6 to 8 January 2027) says: 'Cameras and video equipment are allowed on the show floor. "
        "Exhibitors and attendees may take pictures/video within the show for purposes of company media pieces, marketing materials, etc. "
        "Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of the exhibitor.' "
        "Exhibitors may report inappropriate recording of products or displays to security. Exhibitors that stream from their booth may "
        "stream on site only during live show hours (6 to 8 January 2027), with cameras directed at their own booth and never showing "
        "entrances or exits to the show floor or CES venues. Camera glasses and drones are not stated. CES is a trade-only event."
    ),
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-08", temporary=True,
    lifecycle_note=("Official text (CES 2027 - ARIA, 'Show Rules & Regulations', Photography & Video Regulations, read 2026-12-07): \"" + NOTE_PHOTO +
                    ".\" Linked from ces.tech's exhibitor manuals page; hosted by CES's official contractor Freeman."),
    source=FM + "543085",
    publisher="Consumer Technology Association, CES 2027 ARIA Exhibitor Manual (hosted by Freeman)",
    via=MANUALS,
)
add(
    name="CES 2027 at Mandalay Bay (Media Days show rules)",
    id="ces-2027-at-mandalay-bay-media-days-show-rules",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="Mandalay Bay Convention Center, Las Vegas, Nevada",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "The CES 2027 Mandalay Bay Convention Center Exhibitor Manual (Media Days, 4 and 5 January 2027) says: 'Drones are not permitted "
        "anywhere on Mandalay Bay Property.' On photography it says: 'Cameras and video equipment are allowed at media events. Exhibitors and "
        "media may take pictures within the event for purposes of company media pieces, marketing materials, etc. Under no circumstances will "
        "anyone be permitted to take pictures of an exhibitor's product without permission of the exhibitor.' Exhibitors may report "
        "inappropriate photographing of company products or displays to security. Camera glasses are not stated. The event is for exhibitors and media."
    ),
    status="starts_soon", effective_from="2027-01-04", expires="2027-01-05", temporary=True,
    lifecycle_note=("Official text (CES 2027 - Mandalay Bay Convention Center, 'Show Rules & Regulations', read 2026-12-07): \"Drones are not "
                    "permitted anywhere on Mandalay Bay Property.\" and \"Under no circumstances will anyone be permitted to take pictures of an "
                    "exhibitor's product without permission of the exhibitor.\" Linked from ces.tech's exhibitor manuals page; hosted by Freeman."),
    source=FM + "543097",
    publisher="Consumer Technology Association, CES 2027 Mandalay Bay Exhibitor Manual (hosted by Freeman)",
    via=MANUALS,
)
add(
    name="CES 2027 at the Venetian Exhibit Suites (show rules)",
    id="ces-2027-at-the-venetian-exhibit-suites-show-rules",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="The Venetian Resort, Las Vegas, Nevada",
    rules={"recording": "restricted"},
    summary=(
        "The CES 2027 Venetian Exhibit Suites Exhibitor Manual (show dates 6 to 9 January 2027) says: 'Cameras and video equipment are allowed "
        "on the show floor. Exhibitor and attendees may take pictures/video within the show for purposes of company media pieces, marketing "
        "materials, etc. Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of "
        "the exhibitor.' Exhibitors may report inappropriate recording of company products or displays to security. Exhibitors that stream "
        "may do so on site only during live show hours, with cameras directed at their own booth. Camera glasses and drones are not stated. "
        "CES is a trade-only event."
    ),
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-09", temporary=True,
    lifecycle_note=("Official text (CES 2027 - Venetian Exhibit Suites, 'Show Rules & Regulations', read 2026-12-07): \"" + NOTE_PHOTO +
                    ".\" This is the separate Exhibit Suites manual, not the Venetian Expo manual. Linked from ces.tech's exhibitor manuals page; "
                    "hosted by Freeman."),
    source=FM + "543098",
    publisher="Consumer Technology Association, CES 2027 Venetian Exhibit Suites Exhibitor Manual (hosted by Freeman)",
    via=MANUALS,
)
add(
    name="CES 2027 at the Fontainebleau Las Vegas (show rules)",
    id="ces-2027-at-the-fontainebleau-las-vegas-show-rules",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="Fontainebleau Las Vegas, Nevada",
    rules={"recording": "restricted"},
    summary=(
        "The CES 2027 Fontainebleau Exhibitor Manual (show dates 6 to 8 January 2027) says: 'Fontainebleau Las Vegas maintains a strict no "
        "filming policy throughout the entire resort without prior approval.' Groups that want to film or photograph at the resort must request "
        "approval with the Filming and Photography Request Form, submitted to their Fontainebleau Event Manager. 'Once approval is received, "
        "cameras and video equipment are allowed on the show floor.' Under no circumstances may anyone take pictures/video of an exhibitor's "
        "product without the exhibitor's permission. Camera glasses and drones are not stated. CES is a trade-only event."
    ),
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-08", temporary=True,
    lifecycle_note=("Official text (CES 2027 - Fontainebleau, 'Show Rules & Regulations', read 2026-12-07): \"Fontainebleau Las Vegas maintains a "
                    "strict no filming policy throughout the entire resort without prior approval.\" Linked from ces.tech's exhibitor manuals "
                    "page; hosted by Freeman."),
    source=FM + "543104",
    publisher="Consumer Technology Association, CES 2027 Fontainebleau Exhibitor Manual (hosted by Freeman)",
    via=MANUALS,
)
add(
    name="CES 2027 at Wynn and Encore (hospitality suites guide)",
    id="ces-2027-at-wynn-and-encore-hospitality-suites",
    kind="event", scope="venue", country="US", region="Nevada",
    geo="Wynn Las Vegas, Nevada",
    rules={"recording": "restricted"},
    summary=(
        "The CES 2027 Exhibitor Guide for Wynn/Encore Hospitality Suites (CES dates 6 to 9 January 2027) says: 'Cameras and video equipment are "
        "permitted in suites. Exhibitors and attendees may take pictures/video within the show for purposes of company media pieces, marketing "
        "materials, etc. Under no circumstances will anyone be permitted to take pictures/video of an exhibitor's product without permission of "
        "the exhibitor.' Exhibitors may report inappropriate recording of company products or displays to security. The guide covers the hospitality "
        "suites, not the whole resort. Camera glasses and drones are not stated."
    ),
    status="starts_soon", effective_from="2027-01-06", expires="2027-01-09", temporary=True,
    lifecycle_note=("Official text (CES 2027 Exhibitor Guide: Wynn/Encore Hospitality Suites, Photography/Video Regulations, read 2026-12-07 on "
                    "ces.tech): \"Cameras and video equipment are permitted in suites.\" Wynn's own property-rules page was not found, so this "
                    "entry rests on CES's guide only."),
    source="https://www.ces.tech/media/njmjwuwb/revised-928-ces-2027-wynn_encore-hosp-suites-exhibitor-guide.pdf",
    publisher="Consumer Technology Association, CES 2027 Wynn/Encore Hospitality Suites Exhibitor Guide",
    via=MANUALS,
)

# ---------------- Stadiums ----------------
add(
    name="SoFi Stadium, Inglewood (Super Bowl LXI venue)",
    id="sofi-stadium-inglewood",
    kind="venue", scope="venue", country="US", region="California",
    geo="SoFi Stadium, Inglewood, California",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "SoFi Stadium's official Stadium Policies page says that, on event days, these are prohibited inside SoFi Stadium and Hollywood Park: "
        "professional-grade cameras or video-recording devices; cameras with detachable lenses or lenses greater than 6 inches; GoPro cameras; "
        "drones and remote-controlled unmanned aerial vehicles; and selfie sticks or hand-held extension poles for cameras or other electronic "
        "devices. Small, personal-use, non-professional cameras are permitted. Computers, laptops and tablets are prohibited except where needed for "
        "accessibility. Bags must be clear and no bigger than 12 x 6 x 12 inches (small clutch bags up to 4.5 x 6.5 inches are allowed), and NFL "
        "events follow the NFL Clear Bag Policy. The page says bag policy may vary per event. Camera glasses are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (SoFi Stadium, Stadium Policies, Prohibited & Permitted Items, read 2026-12-07): \"Drones, remote-controlled "
                    "unmanned aerial vehicles.\" and \"Professional-grade cameras or video-recording devices.\" NFL.com lists Super Bowl LXI - Game Day "
                    "at SoFi Stadium on Sunday, 14 Feb 2027. Event-specific rules for the game may differ. The FAA's Super Bowl LXI special air "
                    "traffic notice says Temporary Flight Restrictions will be issued 3 to 5 days before the event; the TFR is not published on "
                    "tfr.faa.gov yet, so it is not in the registry."),
    source="https://www.sofistadium.com/stadium-policies",
    publisher="SoFi Stadium",
)
add(
    name="Allegiant Stadium, Las Vegas (2027 CFP National Championship venue)",
    id="allegiant-stadium-las-vegas",
    kind="venue", scope="venue", country="US", region="Nevada",
    geo="Allegiant Stadium, Las Vegas, Nevada",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Allegiant Stadium's official A-Z Guide says handheld and still cameras with lenses less than 6 inches when fully extended are permitted, "
        "and that professional-grade cameras (including those with detachable lenses), tripods, monopods, selfie sticks and camera bags are "
        "prohibited. Video and movie cameras are not permitted without proper media credentials, and photos cannot be used for commercial "
        "purposes. The use of drones, unmanned aircraft vehicles or any remote-controlled aircraft on stadium property, including parking lots, "
        "is strictly prohibited; violators may face civil and criminal penalties. The guide says the camera policy is subject to change without "
        "notice. Camera glasses are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Allegiant Stadium, A-Z Guide, Cameras and Video Cameras and Drones, read 2026-12-07): \"Professional grade cameras, "
                    "including those with detachable lenses, are prohibited.\" and \"The use of drones, unmanned aircraft vehicles, or any "
                    "remote-controlled aircraft on Allegiant Stadium property, including parking lots is strictly prohibited.\" The stadium's "
                    "events page lists the 2027 College Football Playoff National Championship on 25 Jan 2027; event-specific rules may differ."),
    source="https://www.allegiantstadium.com/stadium-info/a-z-guide",
    publisher="Allegiant Stadium (Las Vegas Raiders)",
)
add(
    name="Hard Rock Stadium, Miami Gardens",
    id="hard-rock-stadium-miami-gardens",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Hard Rock Stadium, Miami Gardens, Florida",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Hard Rock Stadium's official Prohibited Items list says video cameras, monopods, tripods, audio recording devices, professional cameras "
        "(those including telephoto or zoom lenses) and selfie sticks may not be carried in. Its Cameras page adds that when a performing artist "
        "prefers a phone-free environment, cellphones, smart watches, cameras and recording devices are prohibited. The A-Z Guide says the use of "
        "any unmanned aircraft systems, radio-controlled model aircraft and other devices that can be operated in airspace (drones) on stadium "
        "property, including parking lots, is expressly prohibited, and violators will be subject to prosecution. Camera glasses are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Hard Rock Stadium, Prohibited Items and Cameras, read 2026-12-07): \"Video cameras, monopods, tripods, audio "
                    "recording devices, and professional cameras (those including telephoto or zoom lenses)\"; A-Z Guide, Drones: \"on Hard Rock "
                    "Stadium property, including parking lots, is expressly prohibited\"."),
    source="https://www.hardrockstadium.com/faq-items/prohibited-items/",
    publisher="Hard Rock Stadium",
)
add(
    name="Allianz Stadium Twickenham",
    id="allianz-stadium-twickenham",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Allianz Stadium, Twickenham, London",
    rules={"recording": "restricted"},
    summary=(
        "Allianz Stadium Twickenham's official FAQs list professional recording equipment among the items not permitted through the turnstiles, "
        "alongside alcohol, glass, cans, knives, air horns, pushchairs and flagpoles of 1.5 m or longer. Mobile phones, other mobile or tablet "
        "devices and cameras (including SLRs) are permitted in the ground provided they are used for personal and private use only, with no "
        "commercial use or publication of event content, and without obstructing the views of other spectators. Bags larger than A4 go to the bag "
        "drop. Camera glasses and drones are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Allianz Stadium Twickenham FAQs, read 2026-12-07): \"Professional recording equipment\" is not permitted; "
                    "devices and cameras \"are permitted within the Ground provided that (i) they are used for personal and private use only\". "
                    "The RFU Ground Rules, which the FAQ points to, were not readable."),
    source="https://allianzstadiumtwickenham.com/faqs",
    publisher="Allianz Stadium Twickenham (Rugby Football Union)",
)
add(
    name="Daytona International Speedway",
    id="daytona-international-speedway",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Daytona International Speedway, Daytona Beach, Florida",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=(
        "Daytona International Speedway's official Fan Guide lists cameras, binoculars, scanners and headsets that can be worn over the neck or "
        "belt, or carried inside a permitted bag, among permitted items. Its prohibited items include selfie sticks, tripods and monopods "
        "(solid or collapsible), and unmanned aerial vehicles, also known as drones. The guide says drones are strictly prohibited and that "
        "Speedway personnel may remove a guest using a UAV from the premises and confiscate it until the event ends. The guide is written for "
        "the Coke Zero Sugar 400 weekend and says the entry guidelines are continuously updated; whether it applies unchanged to the Daytona 500 "
        "on 14 Feb 2027 is not stated. Camera glasses are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Daytona International Speedway Fan Guide, Permitted/Prohibited Items, read 2026-12-07): \"Unmanned aerial "
                    "vehicles (UAV's), also known as drones, are strictly prohibited.\" The page is the Coke Zero Sugar 400 fan guide; check the "
                    "Daytona 500 page for event-specific rules."),
    source="https://www.daytonainternationalspeedway.com/fanguide/",
    publisher="Daytona International Speedway",
)

# ---------------- Events, fairs, airspace ----------------
add(
    name="Messe Berlin exhibition grounds (house rules)",
    id="messe-berlin-exhibition-grounds-house-rules",
    kind="venue", scope="venue", country="DE", region="Berlin",
    geo="Messe Berlin, Berlin",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=(
        "Messe Berlin's House Rules for the Berlin ExpoCenter City (version June 2026) apply to the entire exhibition grounds, including all "
        "halls, buildings and outdoor areas. They say the taking of photographs, film, video and audio recordings for commercial purposes, in "
        "particular of exhibition stands and exhibits, is prohibited without Messe Berlin's prior written permission, and that the use of "
        "drones and other unmanned flying objects requires approval. Messe Berlin may check bags and may ban bags from certain events, areas "
        "or periods. Messe Berlin reserves the right to photograph and record video on the premises. Private photography and camera glasses "
        "are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Messe Berlin, House Rules Berlin ExpoCenter City, version June 2026, clauses 4.3 and 5.3, read 2026-12-07): "
                    "\"The use of drones and other unmanned flying objects requires approval.\" and \"The taking of photographs, film, video and "
                    "audio recordings for commercial purposes, in particular of exhibition stands and exhibits, is prohibited without the prior "
                    "written permission of Messe Berlin.\" The German version prevails if the two differ."),
    source=("https://messe-berlinprod-media.e-spirit.cloud/e2026709-d681-4621-89e6-fa8d2bfbdbca/globale-medien/globale-pdfs/"
            "downloads-english/house-rules/house-rules-berlin-expocenter-city.pdf"),
    publisher="Messe Berlin GmbH",
)
add(
    name="Sundance Film Festival 2027 (theatre rules, Boulder)",
    id="sundance-film-festival-2027-boulder-theatre-rules",
    kind="event", scope="multi_site", country="US", region="Colorado",
    geo="Boulder, Colorado",
    rules={"recording": "prohibited"},
    summary=(
        "The Sundance Film Festival's official 'Attend in Person' page for the 2027 festival in Boulder says all patrons must follow its Theater "
        "Rules: 'All cell phones and electronic devices must be turned off prior to the start of the film. The use of cameras or other recording "
        "equipment during screenings is strictly prohibited.' Its anti-piracy section adds that cameras and recording devices are strictly "
        "prohibited during screenings and that staff may eject anyone recording or photographing during a screening without authorization. By "
        "entering the theater, patrons consent to be photographed or filmed by Sundance Institute and its partners. Smart glasses are not named. The "
        "coordinates are a representative point; the festival uses several Boulder venues."
    ),
    status="starts_soon", effective_from="2027-01-21", expires="2027-01-31", temporary=True,
    lifecycle_note=("Official text (Sundance Film Festival, How to Fest - Attend in Person, Theater Rules & Regulations, read 2026-12-07; page "
                    "modified 3 Dec 2026): \"The use of cameras or other recording equipment during screenings is strictly prohibited.\" "
                    "Read from the festival's content server at live-fest-cms.pantheonsite.io, which backs festival.sundance.org. The registry "
                    "dates follow the festival's Thursday 21 to Sunday 31 January 2027 listings."),
    source="https://live-fest-cms.pantheonsite.io/how-to-fest/attend-in-person/",
    publisher="Sundance Institute (Sundance Film Festival)",
    via="https://festival.sundance.org/",
)
add(
    name="Dakar Rally 2027 (service team regulations)",
    id="dakar-rally-2027-service-team-regulations",
    kind="event", scope="multi_site", country="MA", region=None,
    geo="Marrakech, Morocco",
    rules={"drones": "prohibited"},
    summary=(
        "The Dakar 2027 Service Team Regulations (rally from 9 to 23 January 2027, on a route in Portugal, Spain and Morocco) say that for safety "
        "reasons the use of drones is strictly forbidden throughout the rally, including over Bivouacs, Stage Towns and Cities, Road Sections "
        "and Selective Sections. Any infringement results in immediate seizure of the drone and legal action before local authorities. The "
        "regulations are written for service crews. The organiser's Spectator Zones page asks spectators to use only the designated, secured "
        "spectator areas. Coordinates are a representative point only."
    ),
    status="starts_soon", effective_from="2027-01-09", expires="2027-01-23", temporary=True,
    lifecycle_note=("Official text (Dakar 2027 Supplementary Regulation - Service Crew / Service Team Regulations, Drones, read 2026-12-07): \"the "
                    "use of drones is strictly forbidden throughout the rally\". These are the organiser's rules for service teams; the "
                    "document does not set out a separate rule for spectators."),
    source="https://storage-aso.lequipe.fr/ASO/motorSports_ccr/dk27-service-team-regulations.pdf",
    publisher="A.S.O. (Dakar Rally organiser)",
    via="https://www.dakar.com/en/spectator-zones",
)
add(
    name="World Economic Forum 2027, Davos (airspace restrictions)",
    id="wef-2027-davos-airspace-restrictions",
    kind="airspace", scope="multi_site", country="CH", region="Graub\u00fcnden",
    geo="Davos, Switzerland",
    rules={"drones": "restricted"},
    summary=(
        "The Swiss Armed Forces' WEF 2027 page (published 18 November 2026) says the WEF annual meeting runs 18 to 22 January 2027 and the army "
        "mission 12 to 28 January. Air traffic within a radius of 25 nautical miles (about 46 km) of the centre of Davos over Swiss, Austrian and "
        "Liechtenstein territory will be restricted, with flights subject to authorisation. Model aircraft, UAVs, delta and paragliders are "
        "subject to restrictions that come into force on 15 January 2027, and the regulations for them are issued by the Graub\u00fcnden cantonal "
        "police. The page does not give the drone zone or an end date. The Federal Office of Civil Aviation's drone map and the daily airspace "
        "bulletin show the live restrictions. Coordinates are a representative point only."
    ),
    status="starts_soon", effective_from="2027-01-15", temporary=True,
    lifecycle_note=("Official text (Swiss Armed Forces, World Economic Forum (WEF), Airspace protection / air force services, read 2026-12-07): "
                    "\"all other airspace users are also subject to restrictions that come into force on 15 January 2027. The regulations for "
                    "model aircraft, UAVs, delta and paragliders are issued by the Graub\u00fcnden cantonal police.\" The cantonal order was not "
                    "published at the time of reading, so the drone zone and end date are not stated here."),
    source="https://www.vtg.admin.ch/en/wef-en",
    publisher="Swiss Armed Forces (VBS/DDPS)",
    via="https://www.bazl.admin.ch/en/geographical-flight-restrictions",
)
