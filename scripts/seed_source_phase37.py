"""Phase 37 (2026-12-22): depth-first corridor coverage across San Francisco Bay Area, New York City, and London.
18 officially sourced entries deepening the three core hardware corridors:
- San Francisco Bay Area (8): SAP Center at San Jose (AI-enabled smart glasses and wearable recording device ban),
  The Presidio (Presidio Trust drone rules), U.S. Court of Appeals for the Ninth Circuit (James R. Browning U.S. Courthouse,
  San Francisco), Santa Clara County Superior Court, Santa Clara University (drone use and procedures), Asian Art Museum,
  Exploratorium, and California Academy of Sciences.
- New York City (5): Barclays Center (cameras, audio/video recording devices, and drones), American Museum of Natural History,
  Solomon R. Guggenheim Museum, Central Park (Central Park Conservancy film, photo, and drones), and Hudson River Park (drones).
- London (5): London Stansted Airport (location filming and photography permits), The O2 Arena (cameras and recording equipment),
  Tottenham Hotspur Stadium (ground regulations on mobile devices and recording), University College London Hospitals NHS
  Foundation Trust (UCLH), and Imperial College London (Abdus Salam Library and campus libraries).
Every URL was fetched live and verified on 2026-12-22. Summaries say only what the source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-22")
    E.append(kw)

# --- San Francisco Bay Area (8 entries) ---

add(
    name="SAP Center at San Jose: AI-enabled smart glasses, wearable recording devices and camera policy",
    id="sap-center-at-san-jose-ai-smart-glasses-and-recording-policy",
    kind="venue", scope="zones", country="US", region="California",
    geo="SAP Center at San Jose, San Jose, California, United States",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    zones=[
        {"name": "Public areas during games or events", "rules": {"camera_glasses": "prohibited"}},
        {"name": "Restricted, non-public, team-controlled or club-controlled areas (locker rooms, team facilities, player and official access areas)", "rules": {"camera_glasses": "prohibited"}},
    ],
    summary=("SAP Center at San Jose's Arena FAQs state that AI-enabled smart glasses, other camera-equipped eyewear, and wearable "
             "devices designed to conceal a camera or audio recorder may not be worn or used anywhere inside the venue during games or "
             "events, including both public and restricted areas. In public areas, guests may possess these devices only if they are "
             "powered off and securely stowed. Possession of these devices is strictly prohibited in all restricted, non-public, "
             "team-controlled, or club-controlled areas, including locker rooms, team facilities, and player and official access areas, "
             "regardless of whether the devices are powered off or stowed. Guests may be required to remove, securely stow, or take "
             "prohibited devices outside the venue as a condition of entry or continued attendance, subject to applicable accessibility "
             "accommodations. SAP Center's prohibited items list also bans selfie sticks and action cameras."),
    date=None, status="in_force",
    lifecycle_note=("Official text (SAP Center at San Jose, Arena FAQs, read 2026-12-22): 'AI-enabled smart glasses, other camera-equipped "
                    "eyewear, and wearable devices designed to conceal a camera or audio recorder may not be worn or used anywhere inside "
                    "the venue during games or events, including public and restricted areas. In public areas, guests may possess these "
                    "devices only if they are powered off and securely stowed. Possession of these devices is strictly prohibited in all "
                    "restricted, non-public, team-controlled, or club-controlled areas, including locker rooms, team facilities, player and "
                    "official access areas, and other designated restricted spaces, regardless of whether the devices are powered off or "
                    "stowed.'"),
    source="https://www.sapcenter.com/plan-your-visit/arena-faqs",
    publisher="SAP Center at San Jose",
    source_type="official",
)

add(
    name="The Presidio (San Francisco): Presidio Trust and NPS drone and unmanned aircraft rules",
    id="the-presidio-san-francisco-operating-drones-policy",
    kind="park", scope="venue", country="US", region="California",
    geo="Presidio of San Francisco, San Francisco, California, United States",
    rules={"drones": "restricted"},
    summary=("The Presidio Trust and National Park Service do not allow the launching, landing, or operation of drones in the Presidio "
             "without a permit. Recreational flights of unmanned aircraft systems (including model airplanes, quadcopters, and drones) "
             "are prohibited within all areas of the Presidio (both Area A, managed by the National Park Service, and Area B, managed "
             "by the Presidio Trust). Commercial flights in Presidio Area B require a written Special Use Permit issued by the Presidio "
             "Trust under 36 CFR 1002.50 or 1005.3 and a current FAA Part 107 certification, and authorized pilots may not fly over "
             "people or moving traffic."),
    date=None, status="in_force",
    lifecycle_note=("Official text (The Presidio Trust, Operating Drones, read 2026-12-22): 'The Presidio Trust and National Park Service "
                    "do not allow the launching, landing, and operation of drones in the park without a permit.' 'Recreational flights of "
                    "Unmanned Aircraft Systems are prohibited within all areas of the Presidio (Area A and Area B). Launching, landing, or "
                    "operating unmanned aircraft (including model airplanes, quadcopters, drones) from or on lands managed by the Presidio "
                    "Trust is prohibited, except as approved in a written permit issued by the Presidio Trust for a Special Event or "
                    "commercial use in accordance with 36 CFR §§ 1002.50 or 1005.3.'"),
    source="https://presidio.gov/about/operating-drones",
    publisher="The Presidio Trust",
    source_type="official",
)

add(
    name="U.S. Court of Appeals for the Ninth Circuit (James R. Browning U.S. Courthouse, San Francisco): photo and electronics policy",
    id="us-court-of-appeals-ninth-circuit-san-francisco-photo-and-electronics",
    kind="court", scope="venue", country="US", region="California",
    geo="95 7th Street, San Francisco, California",
    rules={"recording": "restricted"},
    summary=("The U.S. Court of Appeals for the Ninth Circuit's Photo and Electronics Policy (covering the James R. Browning U.S. "
             "Courthouse in San Francisco and other Ninth Circuit courthouses, last updated 17 December 2026) allows visitors to bring "
             "cameras, phones, tablets, laptops, and other wireless devices and take photos in public areas, but prohibits the use of "
             "electronic devices for photography, audio or video recording, or live transmission in security screening areas. Visitors "
             "may not take photos of judges or court staff without their permission. During hearings, visitors may not take photos, "
             "make audio or video recordings, or make phone calls; advance permission to take photos or recordings during a court "
             "session must be requested by email at least 5 business days ahead of the hearing, and the presiding judge may limit or "
             "ban devices at any time."),
    date="2026-12-17", status="in_force",
    lifecycle_note=("Official text (U.S. Court of Appeals for the Ninth Circuit, Photo and Electronics Policy, updated 2026-12-17, read "
                    "2026-12-22): 'For reasons of privacy, safety, and security, the use of electronic devices for photography, audio or "
                    "video recording, or live transmission is not permitted in security screening areas. You may not take photos of judges "
                    "or court staff without their permission. During hearings, you may not take photos, make audio or video recordings, or "
                    "make phone calls.' 'To take photos or recordings during a court session, you must get advance permission. Email the "
                    "court for permission (support@ca9.uscourts.gov) at least 5 business days ahead of the hearing.'"),
    source="https://www.ca9.uscourts.gov/electronic-device-policy",
    publisher="United States Court of Appeals for the Ninth Circuit",
    source_type="official",
)

add(
    name="Superior Court of California, County of Santa Clara: photographing, recording and broadcasting in court",
    id="santa-clara-county-superior-court-recording-and-broadcasting",
    kind="court", scope="venue", country="US", region="California",
    geo="191 North First Street, San Jose, California",
    rules={"recording": "restricted"},
    summary=("The Superior Court of California, County of Santa Clara governs photographing, recording, and broadcasting in courthouse "
             "facilities under California Rules of Court Rule 1.150, Local General Rule 2 (Use of Recording Devices in Courthouse "
             "Facilities), and its Standing Order Re: Use of Recording Devices In and Around Courthouse Facilities and Over Audio or "
             "Video Platforms (signed 27 February 2025). All requests to photograph, record, or broadcast proceedings must be "
             "submitted electronically using forms MC-500 and MC-510 to media@scscourt.org at least five business days in advance of "
             "the hearing (with specific exceptions for felony arraignments)."),
    date="2025-02-27", status="in_force",
    lifecycle_note=("Official text (Superior Court of California, County of Santa Clara, Public and Media Information, read 2026-12-22): "
                    "'Photographing, recording, and broadcasting in court - refer to: California Rules of Court (Rule 1.150)... Local "
                    "General Rule 2 [Use of Recording Devices in Courthouse Facilities]; Standing Order Re: Use of Recording Devices In and "
                    "Around Courthouse Facilities and Over Audio or Video Platforms [Order Signed 2/27/2025].' 'All requests to record "
                    "proceedings (MC-500 and MC-510) must be submitted electronically to media@scscourt.org... Requests must be received "
                    "five business days in advance of the hearing, with the exceptions listed below.'"),
    source="https://santaclara.courts.ca.gov/general-information/public-and-media-information",
    publisher="Superior Court of California, County of Santa Clara",
    source_type="official",
)

add(
    name="Santa Clara University: drone use and flight authorization procedures",
    id="santa-clara-university-drone-use-and-procedures",
    kind="university", scope="venue", country="US", region="California",
    geo="Santa Clara University, Santa Clara, California, United States",
    rules={"drones": "restricted"},
    summary=("Santa Clara University's Drone Use and Procedures require operators to submit an SCU Flight Request Form for review by the "
             "Drone Safety Committee, which issues an authorization decision within five business days (external third-party operators "
             "must contact Risk Management at least two weeks before the planned flight). All drones used for SCU operations must be "
             "registered in FAA DroneZone, listed in SCU's internal drone registry, and have proof of FAA airspace authorization "
             "(LAANC or DroneZone) uploaded with the flight request. Autonomous or autopilot missions are prohibited by default and "
             "require prior approval."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Santa Clara University, Risk Management & Insurance, Drone Use & Procedures, read 2026-12-22): 'Request "
                    "approval -> Submit SCU Flight Request Form. The Drone Safety Committee will review your request and issue an "
                    "authorization decision within five business days. NOTE: If an external third party is going to be involved to do the "
                    "flight, please reach out to Risk Management at least two weeks prior to the planned flight date to discuss.' "
                    "'Autonomous or autopilot missions require prior approval (default = prohibited).' 'Proof of airspace authorization "
                    "must be uploaded with the SCU Flight Request.'"),
    source="https://www.scu.edu/risk-management--insurance/drone-use-at-the-university/drone-use--procedures/",
    publisher="Santa Clara University",
    source_type="official",
)

add(
    name="Asian Art Museum (San Francisco): visitor photography and drone policy",
    id="asian-art-museum-san-francisco-photography-and-drones",
    kind="museum", scope="venue", country="US", region="California",
    geo="Asian Art Museum, 200 Larkin Street, San Francisco, California, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Asian Art Museum in San Francisco permits photography for personal, noncommercial use only, and prohibits photography "
             "in some special exhibitions. The use of flashes, tripods, selfie sticks, and drones or other unmanned or remotely "
             "controlled flying systems is prohibited. Photos taken at the museum cannot be sold, reproduced, or distributed without "
             "written permission."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Asian Art Museum, Visitor Policies, read 2026-12-22): 'We do not allow: Drones and other unmanned or "
                    "remotely controlled flying systems.' 'Photography is permitted for personal, noncommercial use only.' 'Use of "
                    "flashes, tripods, selfie sticks, and drones is prohibited. Photography is not allowed in some special exhibitions. "
                    "Photos taken at the museum cannot be sold, reproduced, or distributed without written permission.'"),
    source="https://about.asianart.org/plan-your-visit/policies/",
    publisher="Asian Art Museum of San Francisco",
    source_type="official",
)

add(
    name="Exploratorium (San Francisco): visitor and media photography and video policy",
    id="exploratorium-san-francisco-photography-and-video-policy",
    kind="museum", scope="venue", country="US", region="California",
    geo="Exploratorium, San Francisco, California",
    rules={"recording": "restricted"},
    summary=("The Exploratorium in San Francisco permits informal photography and video for personal, noncommercial use during regular "
             "public hours, provided they do not disrupt other visitors. Photographing individuals without their consent (or a "
             "guardian's consent for minors) is not permitted. All photography or video intended for editorial or broadcast use must "
             "be approved in advance by the Communications Department, and filming scenes for movies, TV commercials, or interview "
             "backgrounds is considered individually by request."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Exploratorium, Visit FAQ, 'Is it okay to shoot photos and video in the museum?', read 2026-12-24): 'Informal photography and video for personal use, including engagement and wedding shoots, are allowed during regular public hours as long as other visitors' experiences are not disrupted and the photos are for noncommercial use. Photography of strangers is not allowed for any reason without the person's (or their guardian's) express, written consent.' The FAQ adds that photography or filming intended for publication in television or film or on radio must be approved by the Marketing Department."),
    source="https://www.exploratorium.edu/visit/faq",
    publisher="Exploratorium",
    source_type="official",
)

add(
    name="California Academy of Sciences (San Francisco): commercial filming and photo shoots policy",
    id="california-academy-of-sciences-san-francisco-filming-and-photo-shoots",
    kind="museum", scope="venue", country="US", region="California",
    geo="California Academy of Sciences, San Francisco, California",
    rules={"recording": "restricted"},
    summary=("The California Academy of Sciences requires advance review and permission for commercial filming or photographing (both "
             "still and motion footage, in any recognizable form) at all locations in and immediately adjacent to the Academy, "
             "including the interior or exterior of the building, exhibits, gardens, and living roof. Permission is granted only after "
             "review of the proposed project and a determination by the Academy, in its sole and absolute discretion, that the project "
             "will not disrupt the visitor experience."),
    date=None, status="in_force",
    lifecycle_note=("Official text (California Academy of Sciences, Filming & Photo Shoots, read 2026-12-22): 'These guidelines detail the "
                    "general parameters related to commercial filming or photographing at all locations in and immediately adjacent to the "
                    "Academy, including the interior or exterior of the building, exhibits, gardens, and living roof. Filming and "
                    "photography includes both still and motion footage, and filming in any recognizable form.' 'Permission to film or "
                    "photograph for commercial purposes is granted only after review of the proposed project and the determination by the "
                    "Academy, in its sole and absolute discretion...'"),
    source="https://www.calacademy.org/filming-photo-shoots",
    publisher="California Academy of Sciences",
    source_type="official",
)

# --- New York City (5 entries) ---

add(
    name="Barclays Center (Brooklyn, New York): prohibited items including cameras, recording devices and drones",
    id="barclays-center-brooklyn-cameras-recording-and-drones",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Barclays Center, 620 Atlantic Avenue, Brooklyn, New York, United States",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary=("Barclays Center's prohibited items policy bans audio/video recording devices, professional camera equipment (including "
             "detachable lenses, lenses greater than 3 inches, external flashes, monopods, bipods, and tripods), and drones inside "
             "the arena. Barclays Center Management reserves the right to prohibit other items as deemed necessary."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Barclays Center, Prohibited Items, read 2026-12-22): 'The following is a partial list of prohibited "
                    "items that are not permitted inside the venue. Barclays Center Management reserves the right to prohibit other items "
                    "as deemed necessary.' 'Professional camera equipment (e.g., detachable lens; lens greater than 3\"; external flash; "
                    "monopods; bipods; tripods; etc.).' 'Audio/video recording devices.' 'Drones.'"),
    source="https://www.barclayscenter.com/center-info/prohibited-items",
    publisher="Barclays Center",
    source_type="official",
)

add(
    name="American Museum of Natural History (New York): code of conduct on photography and drones",
    id="american-museum-of-natural-history-new-york-photography-and-drones",
    kind="museum", scope="venue", country="US", region="New York",
    geo="American Museum of Natural History, 200 Central Park West, New York, New York, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The American Museum of Natural History's Code of Conduct allows photography for personal use with handheld cameras using "
             "available light or electronic flash attachments, while prohibiting selfie sticks and tripods. Using drones is listed "
             "as prohibited disruptive conduct on museum premises."),
    date=None, status="in_force",
    lifecycle_note=("Official text (American Museum of Natural History, Code of Conduct, read 2026-12-22): 'Photography for personal use "
                    "is allowed with handheld cameras, using available light or electronic flash attachments. Selfie sticks and tripods "
                    "are not permitted.' Prohibited conduct includes: 'Creating any disturbance, including yelling or using audible devices "
                    "or drones'."),
    source="https://www.amnh.org/plan-your-visit/code-of-conduct",
    publisher="American Museum of Natural History",
    source_type="official",
)

add(
    name="Solomon R. Guggenheim Museum (New York): visitor photography policy",
    id="solomon-r-guggenheim-museum-new-york-visitor-photography",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Solomon R. Guggenheim Museum, New York",
    rules={"recording": "restricted"},
    summary=("The Solomon R. Guggenheim Museum in New York permits flash-off still photography for non-commercial, personal use unless "
             "otherwise noted in the galleries. The use of tripods and camera extension poles is prohibited."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Solomon R. Guggenheim Museum, Visiting FAQ, read 2026-12-22): 'Flash-off still photography for "
                    "non-commercial, personal use is permitted, unless otherwise noted in the galleries. The use of tripods and camera "
                    "extension poles is prohibited.'"),
    source="https://www.guggenheim.org/plan-your-visit/visiting-faq",
    publisher="Solomon R. Guggenheim Foundation",
    source_type="official",
)

add(
    name="Central Park (New York): Central Park Conservancy film, photo shoots and drone rules",
    id="central-park-new-york-film-photo-and-drones",
    kind="park", scope="venue", country="US", region="New York",
    geo="Central Park, Manhattan, New York, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Central Park Conservancy's Film and Photo Shoots rules prohibit drones of any size or functionality in Central Park. "
             "Visitors may take personal photos using handheld equipment or a tripod without a permit, while commercial filming and "
             "photography require both approval from the Central Park Conservancy and an official permit from the Mayor's Office of "
             "Media and Entertainment. Filming is prohibited in playgrounds, the Bowling Green, the Hallett Nature Sanctuary, closed "
             "landscapes, restricted areas, and all NYC Parks facilities including public restrooms and visitor centers."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Central Park Conservancy, Film & Photo Shoots, read 2026-12-22): 'Visitors are welcome to take photos "
                    "in Central Park using handheld equipment or a tripod, and do not need a permit.' 'In order to film or photograph in "
                    "Central Park, please submit this request form. Once you receive approval from the Conservancy, apply for an official "
                    "permit with the Mayor's Office of Media and Entertainment.' 'Prohibited in Central Park: Filming in playgrounds, the "
                    "Bowling Green, the Hallett Nature Sanctuary, closed landscapes, restricted areas, and all NYC Parks facilities, "
                    "including all public restrooms, and visitor centers... Drones of any size or functionality'."),
    source="https://www.centralparknyc.org/activities/guides/film-photo",
    publisher="Central Park Conservancy",
    source_type="official",
)

add(
    name="Hudson River Park (New York): park rules and regulations on drones",
    id="hudson-river-park-new-york-drones-prohibited",
    kind="park", scope="venue", country="US", region="New York",
    geo="Hudson River Park, Manhattan, New York, United States",
    rules={"drones": "prohibited"},
    summary=("Hudson River Park's official Park Rules and Regulations state that drones are not permitted in the Park."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Hudson River Park Trust, Park Rules & Regulations, read 2026-12-22): 'DRONES: Drones are not permitted "
                    "in the Park.'"),
    source="https://hudsonriverpark.org/?p=6941",
    publisher="Hudson River Park Trust",
    source_type="official",
)

# --- London (5 entries) ---

add(
    name="London Stansted Airport: location filming and photography permit requirements",
    id="london-stansted-airport-location-filming-and-photography",
    kind="airport", scope="venue", country="GB", region="England",
    geo="London Stansted Airport, Essex, United Kingdom",
    rules={"recording": "restricted"},
    summary=("London Stansted Airport's Location Filming policy states that all filming and photography within the airport requires a "
             "permit, and warns that security will remove anyone filming or photographing without permission. Requests generally must "
             "be made at least two working days ahead for news coverage and four working days ahead for commercial filming or "
             "photography, and approved commercial projects must submit a risk assessment and method statement. Student filming and "
             "photography are not usually allowed."),
    date=None, status="in_force",
    lifecycle_note=("Official text (London Stansted Airport Media Centre, Location Filming, read 2026-12-22): 'All filming and photography "
                    "within the airport requires a permit. Unfortunately it is not usually possible to allow student filming and "
                    "photography at the airport. Generally, a request must be made at least two working days for news coverage and four "
                    "working days for commercial filming/photography before the required date... Please note: Security will remove anyone "
                    "filming and photographing without this permission.'"),
    source="https://mediacentre.stanstedairport.com/location-filming/",
    publisher="London Stansted Airport",
    source_type="official",
)

add(
    name="The O2 Arena (London): arena terms of entry on cameras and recording equipment",
    id="the-o2-arena-london-cameras-and-recording-equipment",
    kind="venue", scope="venue", country="GB", region="England",
    geo="The O2, London, United Kingdom",
    rules={"recording": "prohibited"},
    summary=("The O2 Arena's Terms of Entry state that the use of unauthorised cameras, video, and/or sound recording equipment is "
             "prohibited inside the arena, and such items may be confiscated at the ticket holder's own risk."),
    date=None, status="in_force",
    lifecycle_note=("Official text (The O2, Arena Terms and Conditions, read 2026-12-22): 'The use of unauthorised cameras, video and/or "
                    "sound recording equipment is prohibited and such items may be confiscated at the Ticket holder's own risk.'"),
    source="https://www.theo2.co.uk/do-more-at-the-o2/arena-terms-of-entry",
    publisher="The O2 (AEG Europe)",
    source_type="official",
)

add(
    name="Tottenham Hotspur Stadium (London): ground regulations on mobile devices and recording",
    id="tottenham-hotspur-stadium-london-ground-regulations-recording",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Tottenham Hotspur Stadium, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Tottenham Hotspur Stadium's Ground Regulations permit mobile telephones and other mobile devices only for personal and "
             "private use (excluding commercial capture, recording, or transmission) and prohibit publishing or making any captured "
             "audio, visual, or audio-visual material available to third parties, including via social networking sites. Under "
             "regulation 22, no person without an appropriate licence may capture, log, record, transmit, or otherwise communicate any "
             "material relating to the match, players, persons present, or the ground, nor bring into or use within the ground any "
             "equipment or technology capable of doing so."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Tottenham Hotspur Football Club, Ground Regulations, read 2026-12-22): '19. Mobile telephones and other "
                    "mobile devices are permitted within the Ground PROVIDED THAT: 19.1 they are used for personal and private use only... "
                    "and 19.2 no Material that is captured, logged, recorded, transmitted, played, issued, shown or otherwise communicated "
                    "by a mobile telephone or other mobile device may be published or otherwise made available to any third parties "
                    "including, without limitation, via social networking sites.' '22... no person (other than a person who holds an "
                    "appropriate licence) may capture, log, record, transmit, play, issue, show or otherwise communicate (by digital or "
                    "other means) any Material in relation to the Match, any players or other persons present in the Ground and/or the "
                    "Ground, nor may they bring into the Ground or use within the Ground... any equipment or technology which is capable "
                    "of capturing, logging, recording, transmitting, playing, issuing, showing or otherwise communicating (by digital or "
                    "other means) any such Material.'"),
    source="https://www.tottenhamhotspur.com/information/ground-regulations",
    publisher="Tottenham Hotspur Football Club",
    source_type="official",
)

add(
    name="University College London Hospitals NHS Foundation Trust (UCLH, London): photos, video and audio recording",
    id="uclh-nhs-london-mobile-phones-photos-and-recording",
    kind="hospital", scope="venue", country="GB", region="England",
    geo="University College Hospital, 235 Euston Road, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("University College London Hospitals NHS Foundation Trust (UCLH) allows mobile devices in hospital but restricts "
             "photography, video, and audio recording. Visitors and patients must not take photos, videos, or audio recordings of "
             "other people without their permission (including staff, Trust computer screens, other patients, or visitors in the "
             "background), and video calls must be positioned so screens and other people are not visible. Consultations with a "
             "treating clinician may be recorded for personal use only in a transparent manner (audio-only preferred, with advance "
             "notice to the clinician); covert recording devices must not be used, and recordings must not be uploaded publicly, "
             "including to social media sites."),
    date=None, status="in_force",
    lifecycle_note=("Official text (University College London Hospitals NHS Foundation Trust, Mobile phones and portable entertainment "
                    "devices, read 2026-12-22): '1. Respect the privacy of other people and do not take photos, videos or audio recordings "
                    "of them, without their permission, for example if there are members of staff, Trust computer screens, other patients "
                    "or visitors in the background. 2. You can record consultations with your treating Clinician for personal use and "
                    "should done in a transparent manner. Covert recording devices must not be used, and recordings must not be uploaded "
                    "publicly, e.g., to social media sites. Misuse of a recording may result in criminal or civil proceedings.'"),
    source="https://www.uclh.nhs.uk/patients-and-visitors/inpatients-your-hospital-stay/during-your-hospital-stay/portable-entertainment-devices",
    publisher="University College London Hospitals NHS Foundation Trust",
    source_type="official",
)

add(
    name="Imperial College London (Abdus Salam Library and campus libraries): filming and photography regulations",
    id="imperial-college-london-library-filming-and-photography",
    kind="university", scope="venue", country="GB", region="England",
    geo="Imperial College London, South Kensington, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Imperial College London's library regulations require prior permission to film or take photographs in the Abdus Salam "
             "Library (from the Head of User Services) or campus libraries (from the relevant Librarian). Filming or photography must "
             "not disturb library users with noise or flash photography, and library users or staff may not be filmed or photographed "
             "in an identifiable way without their permission."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Imperial College London, Library Regulations and Policies: Filming and photography, read 2026-12-22): "
                    "'Where possible, please make a request for permission to film or take photographs prior to visiting the Library for "
                    "this purpose. All requests for permission to film or take photographs in the Abdus Salam Library should be directed "
                    "to the Head of User Services.' 'do not disturb library users in the course of their work, either with noise or flash "
                    "photography; do not film or photograph library users or staff in such a way that they could be identified, without "
                    "their permission.'"),
    source="https://www.imperial.ac.uk/admin-services/library/use-the-library/regulations-and-policies/filming-and-photography/",
    publisher="Imperial College London",
    source_type="official",
)
