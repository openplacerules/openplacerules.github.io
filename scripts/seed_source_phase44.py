"""Phase 44 (2026-12-26): Sprint Batch #6, London and NYC sidewalk / micromobility rules plus London, NYC and SF Bay Area venues.
London and NYC "Delivery robots and sidewalks" gaps: re-checked on 2026-12-26.
- UK: the Department for Transport answered written question UIN 29823 on 16 October 2026:
  "There is currently no specific legislative framework governing pavement delivery robot services."
  No official London delivery-robot rule was found. Deliveroo and Coco Robotics announced robot deliveries in
  Canary Wharf from October 2026, but that is a company announcement, not an official place rule.
- NYC: NY Senate bill S9950 (personal delivery devices) is still listed as in the Transportation Committee.
  No official NYC delivery-robot rule in force was found.
The gap entries below are official sidewalk and micromobility rules (TfL, London boroughs, NYC DOT, NYC Parks),
which the "Delivery robots and sidewalks" category covers. Their summaries say they are about e-scooters,
bicycles and e-bikes, not delivery robots. The rules key "robots" is used because it is the registry's key for
ground devices on sidewalks and paths; no separate micromobility key exists.
Every URL was fetched live and read on 2026-12-26. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-26")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- London: sidewalks and micromobility (4) ----------------

add(
    name="Transport for London (TfL): e-scooters and powered transporters on London pavements (sidewalks) and public roads",
    id="transport-for-london-tfl-e-scooters-powered-transporters-pavements-sidewalks",
    kind="jurisdiction", scope="jurisdiction", country="GB", region="England",
    geo="London, United Kingdom",
    rules={"robots": "restricted"},
    summary=("Transport for London says rental e-scooters are the only way to legally ride an e-scooter on public roads or in "
             "other public places within London, and even this is limited to specific boroughs. It is still illegal to use "
             "privately owned e-scooters or other powered transporters on public roads. TfL says driving vehicles on "
             "pavements is generally an offence, and that this applies at all times to all types of e-scooters and powered "
             "transporters. Some of these laws do not apply to mobility scooters or e-bikes (electrically assisted pedal "
             "cycles), which are not treated as motor vehicles. Rental e-scooters are available in Camden, City of London, "
             "Ealing, Hammersmith and Fulham, Kensington and Chelsea, Lambeth, Richmond upon Thames, Southwark, Tower Hamlets "
             "(limited parking at Canary Wharf and some TfL stations), Wandsworth and Westminster. E-scooters and e-unicycles "
             "may not be carried on TfL services or in its stations. This is a micromobility rule; TfL's page does not set a "
             "delivery-robot rule."),
    lifecycle_note=("Official text (Transport for London, E-scooters, read 2026-12-26): 'Rental e-scooters are the only way "
                    "to legally ride an e-scooter on public roads or in other public places within London - and even this is "
                    "limited to specific boroughs.' 'Driving vehicles on pavements is generally an offence - this applies at "
                    "all times to all types of e-scooters and powered transporters'. The page says the second phase of the "
                    "rental trial is in line with Department for Transport national guidance that allows e-scooter trials "
                    "across the UK to run until 31 May 2028."),
    source="https://tfl.gov.uk/modes/driving/electric-scooter-rental-trial",
    publisher="Transport for London",
)

add(
    name="Lambeth (London): rental e-scooters on roads and cycle space, pavement riding an offence, sidewalks and parking bays",
    id="lambeth-london-rental-e-scooters-pavement-riding-offence-sidewalks",
    kind="jurisdiction", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Lambeth, London, United Kingdom",
    rules={"robots": "restricted"},
    summary=("Lambeth Council says it takes part in the trial rental e-scooter scheme run by Transport for London, operated "
             "by Lime and Voi. Trial e-scooters can only be parked within a designated bay, so that footways are clear for "
             "all users. Riders of trial e-scooters must be 18 or over and have a full or provisional driving licence. The "
             "council says it is an offence to drive a motor vehicle, including rental e-scooters, on the pavement, and that "
             "riders can generally use the same space as bicycles; breaching this law can result in a 50 pound fine. It is "
             "still illegal to use privately owned e-scooters or other powered transporters on public roads, parks and open "
             "spaces. This is a micromobility rule; the page does not set a delivery-robot rule."),
    lifecycle_note=("Official text (Lambeth Council, Electric scooter trial rental scheme, read 2026-12-26): 'It is an "
                    "offence to drive a motor vehicle including rental e-scooters on the pavement. You can generally use the "
                    "same space as bicycles. Breaching this law can result in a \u00a350 fine.' 'Trial e-scooters can only be "
                    "parked within a designated bay to ensure that footways are clear for all users.'"),
    source="https://www.lambeth.gov.uk/shared-mobility-lambeth/electric-scooter-trial-rental-scheme",
    publisher="Lambeth Council",
)

add(
    name="City of London: rental e-scooters only where cycles can go, illegal to ride an e-scooter on the pavement (sidewalks)",
    id="city-of-london-rental-e-scooters-illegal-on-pavement-sidewalks",
    kind="jurisdiction", scope="jurisdiction", country="GB", region="England",
    geo="City of London, London, United Kingdom",
    rules={"robots": "restricted"},
    summary=("The City of London Corporation says rented e-scooters are the only legal way to ride an e-scooter on public "
             "roads, limited to the City and other London boroughs participating in the rental e-scooter trials. These "
             "e-scooters can be used where cycles can. It is illegal to ride an e-scooter on the pavement. There are no-go "
             "areas where an e-scooter cannot be ridden and will automatically stop, and go-slow areas where its speed is "
             "limited to eight miles per hour. It is illegal to use privately owned e-scooters that are not part of the "
             "rental scheme on public roads. This is a micromobility rule; the page does not set a delivery-robot rule."),
    lifecycle_note=("Official text (City of London Corporation, E-scooters in the City of London, read 2026-12-26): 'These "
                    "e-scooters can be used where cycles can. It is illegal to ride an e-scooter on the pavement.' 'It is "
                    "illegal to use privately-owned e-scooters that are not part of the rental scheme on public roads.'"),
    source="https://www.cityoflondon.gov.uk/services/streets/travelling-in-the-city-of-london/e-scooters-in-the-city-of-london",
    publisher="City of London Corporation",
)

add(
    name="Richmond upon Thames (London): rental e-scooters on roads and cycle infrastructure, not on pavements (sidewalks)",
    id="richmond-upon-thames-london-rental-e-scooters-not-on-pavements-sidewalks",
    kind="jurisdiction", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Richmond upon Thames, London, United Kingdom",
    rules={"robots": "restricted"},
    summary=("Richmond upon Thames Council says only e-scooters authorised as part of the public hire trial are legal for "
             "use on roads or other public spaces. Privately owned e-scooters are currently illegal, and users can be "
             "subject to fines of up to 300 pounds and up to six penalty points on their driving licence. E-scooters rented "
             "from the scheme are permitted to ride on Richmond's public roads and cycle infrastructure, not on the "
             "borough's pavements. Riders must be 18 or over and have a full or provisional driving licence. This is a "
             "micromobility rule; the page does not set a delivery-robot rule."),
    lifecycle_note=("Official text (London Borough of Richmond upon Thames, E-scooters, read 2026-12-26): 'E-scooters rented "
                    "from the scheme are permitted to ride on Richmond's public roads and cycle infrastructure - not on the "
                    "borough's pavements.' 'Privately owned e-scooters are currently illegal and users can be subject to "
                    "fines of up to \u00a3300 and up to six penalty points on their driving licence.'"),
    source="https://www.richmond.gov.uk/services/roads_and_transport/vehicles/escooter_public_hire_trial",
    publisher="London Borough of Richmond upon Thames",
)

# ---------------- New York City: sidewalks, micromobility and autonomous vehicles (4) ----------------

add(
    name="New York City sidewalks: bicycle and e-bike riding on sidewalks not permitted (NYC DOT bicycle rules summary)",
    id="new-york-city-sidewalks-bicycle-and-e-bike-riding-not-permitted-nyc-dot",
    kind="jurisdiction", scope="jurisdiction", country="US", region="New York",
    geo="New York City, New York, USA",
    rules={"robots": "restricted"},
    summary=("The New York City Department of Transportation's summary listing of bicycle laws, rules and regulations says "
             "that, under NYC Traffic Rules section 4-07(c)(3), bicycles are not permitted to operate on sidewalks unless a "
             "sign allows it, or the wheels are less than 26 inches in diameter and the bicyclist is twelve years or "
             "younger. For these rules, the term bicycle includes bicycles with electric assist. The summary also cites "
             "Administrative Code section 19-176, bicycle operation on sidewalks prohibited, and says bicycles ridden on "
             "sidewalks may be confiscated and bicyclists may be subject to legal sanctions. Under section 4-14(c), no "
             "person shall ride a bicycle in any park except in places designated for bicycle riding. This is a sidewalk "
             "and micromobility rule; the document does not set a delivery-robot rule."),
    lifecycle_note=("Official text (NYC DOT, Safe Bicycling in New York City, Summary Listing of Bicycle Laws, Rules & "
                    "Regulations, created March 31, 2026, read 2026-12-26): 'Bicycles are not permitted to operate on "
                    "sidewalks unless sign allows or wheels are less than 26 inches in diameter and bicyclist is twelve "
                    "years or younger. See also Administrative Code \u00a719-176.' 'For the purposes of these rules, the term "
                    "\"bicycle\" includes pedal-assist commercial bicycles and bicycles with electric assist'."),
    source="https://www.nyc.gov/html/dot/downloads/pdf/bicyclerules-english.pdf",
    publisher="New York City Department of Transportation",
)

add(
    name="New York City sidewalks: e-scooter riders may not ride on the sidewalk (NYC DOT Shared E-Scooter Program)",
    id="new-york-city-sidewalks-e-scooter-riders-may-not-ride-on-sidewalk",
    kind="jurisdiction", scope="jurisdiction", country="US", region="New York",
    geo="New York City, New York, USA",
    rules={"robots": "restricted"},
    summary=("The FAQ of the NYC DOT Shared E-Scooter Program says e-scooters should be operated and treated in the same way "
             "as bicycles. E-scooter users are permitted to ride in bike lanes and on streets with speed limits no greater "
             "than 30 mph. E-scooter users may not ride on the sidewalk and must obey all local traffic laws. The citywide "
             "speed limit for e-scooters is 15 mph. New Yorkers must be 16 or older to ride a privately owned e-scooter, and "
             "18 or older to use a shared e-scooter. Shared e-scooters must be parked upright on the sidewalk in the "
             "furniture zone, or inside a designated parking corral in mandatory corral zones, without blocking the "
             "pedestrian path. This is a sidewalk and micromobility rule; the FAQ does not set a delivery-robot rule."),
    lifecycle_note=("Official text (NYC DOT Shared E-Scooter Program, Frequently Asked Questions, read 2026-12-26): "
                    "'E-scooter users are permitted to ride in bike lanes and on streets with speed limits no greater than "
                    "30 MPH. E-scooter users may not ride on the sidewalk and must obey all local traffic laws.' The FAQ "
                    "says the long-term e-scooter share program runs until 2029."),
    source="https://nycdotscootershare.info/faq",
    publisher="New York City Department of Transportation (Shared E-Scooter Program)",
)

add(
    name="New York City Parks: electric micromobility pilot for e-bikes and e-scooters on park drives and greenways",
    id="new-york-city-parks-electric-micromobility-pilot-e-bikes-and-e-scooters",
    kind="park", scope="organization", country="US", region="New York",
    geo="New York City, New York, USA",
    rules={"robots": "restricted"},
    summary=("NYC Parks is piloting a rule that allows electric bikes and electric scooters to use park drives and "
             "greenways. The pilot program is in effect from June 20, 2023 through December 31, 2026. During the pilot, "
             "e-bikes and e-scooters are allowed to be operated on New York City park drives and greenways. NYC Parks says "
             "no other motorized vehicles or devices are allowed to be operated in New York City Parks. This is a park "
             "micromobility rule; the page does not set a delivery-robot rule."),
    lifecycle_note=("Official text (NYC Parks, NYC Parks Electric Micromobility Pilot, read 2026-12-26): 'The pilot program "
                    "is in effect from June 20, 2023 through December 31, 2026.' 'No other motorized vehicles or devices are "
                    "allowed to be operated in New York City Parks.' The pilot end date is December 31, 2026."),
    source="https://www.nyc.gov/parks/ebikes",
    publisher="New York City Department of Parks and Recreation",
    status="in_force_temporary", temporary=True, effective_from="2023-06-20", expires="2026-12-31",
)

add(
    name="New York City autonomous vehicle testing permit program (NYC DOT)",
    id="new-york-city-autonomous-vehicle-testing-permit-program-nyc-dot",
    kind="jurisdiction", scope="jurisdiction", country="US", region="New York",
    geo="New York City, New York, USA",
    rules={"robots": "restricted"},
    summary=("NYC DOT oversees the testing of autonomous vehicles on streets and highways within the City of New York "
             "through its AV testing permit program. Applicants may apply to test AVs anywhere in New York City. New York "
             "State law requires that a test vehicle operator be present and ready to assume control of the vehicle while "
             "the AV technology is in operation. Entities seeking to test AVs in New York City must obtain an Autonomous "
             "Vehicle Technology Demonstration / Testing Permit from the New York State Department of Motor Vehicles, then "
             "apply for an NYC DOT Autonomous Vehicle Testing Permit and pay an annual permit fee of 5,000 dollars. "
             "Permit holders must meet monthly and narrative data reporting requirements. AVs used in for-hire service must "
             "also comply with Taxi and Limousine Commission rules. The page lists no active permits, and lists Waymo's "
             "permit as expired (August 22, 2025 to March 31, 2026). This concerns autonomous vehicles on streets, not "
             "sidewalk delivery robots."),
    lifecycle_note=("Official text (NYC DOT, Autonomous Vehicles in New York City, read 2026-12-26): 'NYC DOT oversees the "
                    "testing of autonomous vehicles on streets and highways within the City of New York through our AV "
                    "testing permit program.' 'Active permits: None'. 'Waymo: August 22, 2025 to March 31, 2026.'"),
    source="https://www.nyc.gov/html/dot/html/motorist/autonomous-vehicles.shtml",
    publisher="New York City Department of Transportation",
)

# ---------------- London venues (11) ----------------

add(
    name="National Portrait Gallery (London): personal photography allowed, tripods, monopods and flash prohibited",
    id="national-portrait-gallery-london-personal-photography-tripods-and-flash-prohibited",
    kind="museum", scope="venue", country="GB", region="England",
    geo="National Portrait Gallery, London",
    rules={"recording": "restricted"},
    summary=("The National Portrait Gallery says visitors may take photographs or film for personal, non-commercial use, and all "
             "other uses require prior permission from the Rights and Images department. Photography and filming in the main "
             "galleries is allowed for personal, non-commercial purposes only. Photography is not permitted in some temporary "
             "exhibitions or displays with loans, where clear signage will be visible. Tripods, monopods and flash lighting "
             "are prohibited at all times. Visitors are asked not to take photographs of, stream or film staff or other "
             "visitors without prior permission."),
    lifecycle_note=("Official text (National Portrait Gallery, Photography policy, read 2026-12-26): 'Visitors to the Gallery "
                    "are permitted to take photographs or film for personal, non-commercial use. All other uses require prior "
                    "permission from the Rights & Images department.' 'Tripods, monopods and flash lighting are prohibited at "
                    "all times'."),
    source="https://www.npg.org.uk/about/gallery-planning-and-policies/photography-policy",
    publisher="National Portrait Gallery",
)

add(
    name="British Library reading rooms (London): self-service photography limits, no audio or video recording",
    id="british-library-reading-rooms-london-self-service-photography-no-audio-or-video-recording",
    kind="venue", scope="venue", country="GB", region="England",
    geo="British Library, London",
    rules={"recording": "restricted"},
    summary=("The British Library says readers using its Reading Rooms may photograph certain materials themselves with a "
             "compact camera, tablet or mobile phone, free of charge, but not all items are available for photography, and "
             "restrictions apply under its preservation policy and copyright and data protection laws. Photographs must only "
             "be used for personal reference and not for commercial use. Tripods, cameras with detachable lenses and handheld "
             "scanners are not permitted, and flash and audible sounds on devices must be turned off. Photography of "
             "individuals or of collection items being used by others is not permitted, and audio or video recording is not "
             "allowed."),
    lifecycle_note=("Official text (British Library, Self-Service Photography, read 2026-12-26): 'You may use a compact "
                    "camera, tablet, or smartphone for photography. However, tripods, cameras with detachable lenses, and "
                    "handheld scanners are not permitted'. 'We also do not allow any audio or video recording'."),
    source="https://bl.libguides.com/using-the-library/self-service-photography",
    publisher="The British Library",
)

add(
    name="National Theatre (London): personal photos welcome, unauthorised commercial or editorial filming prohibited",
    id="national-theatre-london-personal-photos-unauthorised-commercial-filming-prohibited",
    kind="venue", scope="venue", country="GB", region="England",
    geo="National Theatre, South Bank, London",
    rules={"recording": "restricted"},
    summary=("The National Theatre says visitors are welcome to take photographs of its building for personal use, but should "
             "be mindful of others in and around the building. Commercial and student requests must be submitted to the "
             "Business Development team with at least five days' notice before the shoot date. Unauthorised filming or "
             "photography for commercial or editorial use is strictly prohibited, and security staff may ask people to stop "
             "and delete content if prior written approval has not been granted. Commercial shoots must provide public "
             "liability insurance, a site-specific risk assessment, a signed hire agreement and payment in advance."),
    lifecycle_note=("Official text (National Theatre, Filming and photography, read 2026-12-26): 'Visitors are welcome to take "
                    "photographs of our building for personal use, but please be mindful of others in and around the "
                    "building.' 'Unauthorised filming or photography for commercial or editorial use is strictly prohibited.'"),
    source="https://www.nationaltheatreevents.com/filming-and-photography/",
    publisher="National Theatre",
)

add(
    name="Design Museum (London): personal photography and filming allowed without flash, no tripods or selfie sticks",
    id="design-museum-london-personal-photography-no-flash-tripods-or-selfie-sticks",
    kind="museum", scope="venue", country="GB", region="England",
    geo="Design Museum, Kensington, London",
    rules={"recording": "restricted"},
    summary=("The Design Museum FAQ says photography and filming on personal devices are permitted in the museum, but no "
             "flash is allowed. Visitors are asked to keep other members of the public out of the shot. Tripods and selfie "
             "sticks are not permitted. Visitors should follow the 'No Photography' signs in use and any guidance given by "
             "staff. Press requests to film or photograph the museum and its exhibitions go to the press office."),
    lifecycle_note=("Official text (Design Museum, FAQ for visitors, read 2026-12-26): 'Photography and filming on personal "
                    "devices are permitted in the museum, but no flash is allowed.' 'The use of tripods and selfie sticks is "
                    "not permitted.'"),
    source="https://designmuseum.org/plan-your-visit/faq-for-visitors",
    publisher="Design Museum",
)

add(
    name="Wallace Collection (London): personal photography with hand-held cameras, drones and extra equipment not permitted",
    id="wallace-collection-london-personal-photography-drones-and-equipment-not-permitted",
    kind="museum", scope="venue", country="GB", region="England",
    geo="Wallace Collection, Manchester Square, London",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Wallace Collection says visitors may take photographs and film for personal use with hand-held cameras and "
             "phones. Additional equipment such as tripods, monopods, gimbals, selfie sticks, drones, flashes, reflectors and "
             "modelling lights are not permitted in the galleries. Visitors may share personal photos on social media for "
             "private, non-commercial purposes, but the museum does not allow visitors to create media for commercial "
             "advantage or private monetary compensation. Visitors are asked not to photograph loans, temporary exhibitions "
             "or displays with no-photography signage, and not to take professional portraits, fashion shoots or special "
             "event shoots such as weddings."),
    lifecycle_note=("Official text (Wallace Collection, Visitor Photography Policy Statement, updated June 2025, read "
                    "2026-12-26): 'Visitors to the Wallace Collection are permitted to take photographs and film for personal "
                    "use, using hand-held cameras and phones. Additional equipment such as tripods, monopods, gimbals, selfie "
                    "sticks, drones, flashes, reflectors and modelling lights are not permitted in the galleries.'"),
    source="https://www.wallacecollection.org/documents/584/Visitor_Photography_Policy_Statement_2025.pdf",
    publisher="The Wallace Collection",
)

add(
    name="Wellcome Collection (London): personal photography without flash or tripods, professional filming by arrangement",
    id="wellcome-collection-london-personal-photography-professional-filming-by-arrangement",
    kind="museum", scope="venue", country="GB", region="England",
    geo="Wellcome Collection, Euston Road, London",
    rules={"recording": "restricted"},
    summary=("Wellcome Collection says visitors are welcome to take photographs for their own personal use in most of its "
             "exhibitions and other public areas of the building, except where signs indicate otherwise, without flash or "
             "tripods. The same conditions apply at events unless photography is specifically prohibited. Photography or "
             "filming for professional, publication or broadcast purposes is only permitted with prior arrangement with the "
             "Wellcome Trust Media Office, which usually arranges a time outside visitor hours."),
    lifecycle_note=("Official text (Wellcome Collection, Photography, read 2026-12-26): 'You are welcome to take photographs "
                    "for your own personal use in most of our exhibitions and in other public areas of the building, except "
                    "where signs indicate otherwise. Please do not use flash or tripods.' 'Photography or filming for "
                    "professional, publication or broadcast purposes is only permitted with prior arrangement with the "
                    "Wellcome Trust Media Office.'"),
    source="https://wellcomecollection.org/visit-us/photography",
    publisher="Wellcome Collection",
)

add(
    name="Courtauld Gallery (London): personal photos and videos allowed, avoid flash and selfie sticks",
    id="courtauld-gallery-london-personal-photos-and-videos-no-flash-or-selfie-sticks",
    kind="museum", scope="venue", country="GB", region="England",
    geo="Courtauld Gallery, Somerset House, London",
    rules={"recording": "restricted"},
    summary=("The Courtauld Gallery FAQ says visitors are welcome to take photos and videos for their own, non-commercial use "
             "in the Gallery. Visitors are asked to respect other visitors, keep a safe distance from the works, avoid flash "
             "photography and not use selfie sticks. Photography and video for media purposes and for commercial purposes "
             "are handled by separate contacts."),
    lifecycle_note=("Official text (Courtauld, Gallery FAQs, read 2026-12-26): 'We are very happy for you to take photos and "
                    "videos for your own, non-commercial, use in the Gallery. Please respect other visitors when doing so, "
                    "and keep a safe distance from the works. Avoid flash photography and don't use selfie sticks.'"),
    source="https://courtauld.ac.uk/gallery/plan-your-visit/frequently-asked-questions/",
    publisher="The Courtauld",
)

add(
    name="Sadler's Wells (London): no cameras, mobile phones or other recording equipment in the auditorium",
    id="sadlers-wells-london-no-cameras-phones-or-recording-equipment-in-auditorium",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Sadler's Wells Theatre, Rosebery Avenue, London",
    rules={"recording": "prohibited"},
    summary=("Sadler's Wells says on its visit page, under filming and photography, that it does not allow any cameras, "
             "mobile phones or other recording equipment in the auditorium."),
    lifecycle_note=("Official text (Sadler's Wells, Your visit, read 2026-12-26): 'Filming and photography: We don't allow any "
                    "cameras, mobile phones or other recording equipment in the auditorium.'"),
    source="https://www.sadlerswells.com/your-visit/",
    publisher="Sadler's Wells",
)

add(
    name="The Old Vic (London): photos and filming not allowed in the auditorium during a performance or curtain call",
    id="the-old-vic-london-photos-and-filming-not-allowed-during-performance",
    kind="venue", scope="venue", country="GB", region="England",
    geo="The Old Vic, Waterloo Road, London",
    rules={"recording": "restricted"},
    summary=("The Old Vic says photos and filming are not allowed in the auditorium at any point during a performance or "
             "curtain call. Photographs are permitted before the lights go down, so long as no element of the stage and "
             "scenery is included. Audience members are advised to turn phones to aeroplane mode or off."),
    lifecycle_note=("Official text (The Old Vic, Plan your visit, read 2026-12-26): 'Photos and filming are not allowed in the "
                    "auditorium at any point during a performance or curtain call. However, we do understand that you may "
                    "want to record and share a memory of your visit to us, so we do permit photographs before the lights go "
                    "down so long as no element of our stage and scenery is included.'"),
    source="https://www.oldvictheatre.com/your-visit/plan-your-visit/",
    publisher="The Old Vic",
)

add(
    name="English National Opera, London Coliseum: please do not photograph or record the performance",
    id="english-national-opera-london-coliseum-do-not-photograph-or-record-performance",
    kind="venue", scope="venue", country="GB", region="England",
    geo="London Coliseum, St Martin's Lane, London",
    rules={"recording": "restricted"},
    summary=("English National Opera says that, like other theatres, it asks audiences not to use mobile phones to photograph "
             "or record the performance. It encourages photography beforehand in the auditorium, foyers and bars, and "
             "audiences can film curtain calls at the end of the opera."),
    lifecycle_note=("Official text (English National Opera, Attending opera for the first time, read 2026-12-26): 'Like all "
                    "other theatres we ask that you do not use your mobile phone to photograph or record the performance "
                    "though we positively encourage photography beforehand, in the auditorium, the foyers, bars - everywhere "
                    "and you can film our curtain calls as the end of the opera.'"),
    source="https://www.eno.org/your-visit/attending-opera-for-the-first-time/",
    publisher="English National Opera",
)

add(
    name="Barbican Centre (London): photographs, images and recording devices prohibited during performances",
    id="barbican-centre-london-photographs-and-recording-devices-prohibited-during-performances",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Barbican Centre, Silk Street, London",
    rules={"recording": "prohibited"},
    summary=("The Barbican's box office and ticketing information says the taking of photographs, capturing of images or the "
             "use of any recording devices, including mobile phones, during any performance is strictly prohibited. The "
             "Barbican or permitted third parties may carry out general filming and sound recording in or about the venue."),
    lifecycle_note=("Official text (Barbican, Box office & ticketing information, read 2026-12-26): 'The taking of photographs, "
                    "capturing of images or the use of any recording devices including mobile phones during any performance "
                    "is strictly prohibited.'"),
    source="https://www.barbican.org.uk/your-visit/general-info/box-office-ticketing-information",
    publisher="Barbican Centre",
)

# ---------------- New York City venues (11) ----------------

add(
    name="The High Line (New York City): film, video and photo shoots need approval, drones not permitted",
    id="the-high-line-new-york-city-film-and-photo-shoots-approval-drones-not-permitted",
    kind="park", scope="venue", country="US", region="New York",
    geo="High Line, Manhattan, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The High Line says all film, video and photo shoots that take place on the High Line require approval. It can "
             "accommodate small-scale shoots that do not negatively affect visitor flow or park operations, and large-scale "
             "shoots may be accommodated case by case. Small shoots cannot block the paths, enter the plant beds or have "
             "exclusive use of the space, and must fall within operating hours. Crews are limited to no more than 10 people, "
             "and any equipment or props, except one tripod, must be handheld. Drones are not permitted on the High Line and "
             "in all other New York City parks."),
    lifecycle_note=("Official text (Friends of the High Line, Film & Photo Shoots, read 2026-12-26): 'All film, video, and "
                    "photo shoots that take place on the High Line require approval.' 'Drones are not permitted on the High "
                    "Line and in all other New York City parks.'"),
    source="https://www.thehighline.org/film-photoshoots/",
    publisher="Friends of the High Line",
)

add(
    name="The New York Public Library: handheld cameras permitted for personal photos, flash, lights and tripods prohibited",
    id="new-york-public-library-handheld-cameras-personal-photos-flash-and-tripods-prohibited",
    kind="venue", scope="organization", country="US", region="New York",
    geo="Stephen A. Schwarzman Building, New York Public Library, New York, USA",
    rules={"recording": "restricted"},
    summary=("The New York Public Library says readers may take photographs of collection materials for their personal use, "
             "but staff may restrict or prohibit photography that may damage materials, disrupt other readers, violate donor "
             "restrictions, or involve items already digitized. Handheld cameras are permitted. Flash, lights and tripods "
             "are prohibited, and scanners are prohibited. Cameras must be set on mute. No photographs of staff, other "
             "researchers or certain reading rooms may be taken, and photographing or filming in certain departments may "
             "only be done at assigned reading room tables."),
    lifecycle_note=("Official text (The New York Public Library, Photography & Photocopying Policy, read 2026-12-26): "
                    "'Readers may take photographs of collection materials for their personal use.' 'Handheld cameras are "
                    "permitted. Flash, lights, and tripods are prohibited.' 'No photographs of the staff, other researchers "
                    "or certain reading rooms may be taken.'"),
    source="https://www.nypl.org/help/legal-notices/photography-photocopying-policy",
    publisher="The New York Public Library",
)

add(
    name="The Frick Collection (New York City): no photography in the galleries, no videography or tripods",
    id="frick-collection-new-york-city-no-photography-in-galleries-no-videography",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Frick Collection, 1 East 70th Street, New York, USA",
    rules={"recording": "restricted"},
    summary=("The Frick Collection says photography is not allowed in the galleries. Still photography without flash for "
             "personal use, by phones, hand-held cameras and tablet devices, is permitted only in the Garden Court and other "
             "public spaces outside the galleries. Camera extension poles, videography and tripods are not permitted at any "
             "time. Use of such photography for commercial purposes is not allowed."),
    lifecycle_note=("Official text (The Frick Collection, Visitor Guidelines, read 2026-12-26): 'Photography is not allowed in "
                    "the galleries. Still photography without flash for personal use by means of phones, hand-held cameras, "
                    "and tablet devices is permitted only in the Garden Court and other public spaces outside of the "
                    "galleries.' 'Camera extension poles, videography, and use of a tripod are not permitted at any time.'"),
    source="https://www.frick.org/visit/guidelines",
    publisher="The Frick Collection",
)

add(
    name="Intrepid Museum (New York City): personal pictures only, video and recording devices need approval, drones prohibited",
    id="intrepid-museum-new-york-city-personal-pictures-recording-devices-approval-drones-prohibited",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Intrepid Museum, Pier 86, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Intrepid Museum says visitors are welcome to take pictures for personal use only, with a hand-held camera "
             "and electronic flash. Photographs cannot be published, sold, reproduced or otherwise commercially exploited. "
             "Selfie sticks or other camera-extension devices, professional photographic equipment, video cameras, recording "
             "devices, tripods, monopods, lights and similar equipment are not permitted without prior written approval from "
             "the museum. The takeoff, landing or use of a remote-controlled or unmanned aircraft or drone is prohibited."),
    lifecycle_note=("Official text (Intrepid Museum, Code of Conduct, read 2026-12-26): 'Visitors are welcome to take pictures "
                    "for personal use only, with a hand-held camera and electronic flash.' 'Selfie sticks (or any other "
                    "camera-extension devices), professional photographic equipment, video cameras, recording devices, "
                    "tripods, monopods, lights and other such equipment are not permitted without prior written approval from "
                    "the Museum.' 'The takeoff, landing or use of a remote-controlled or unmanned aircraft or drone is "
                    "prohibited.'"),
    source="https://intrepidmuseum.org/code-conduct",
    publisher="Wildlife Conservation Society (Intrepid Museum)",
)

add(
    name="Bronx Zoo (New York City): personal photography allowed, commercial photography or filming needs permission",
    id="bronx-zoo-new-york-city-personal-photography-commercial-filming-permission",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Bronx Zoo, Bronx, New York, USA",
    rules={"recording": "restricted"},
    summary=("The Bronx Zoo visitor rules say commercial photography or filming is prohibited without the express permission "
             "of the Wildlife Conservation Society. Non-commercial photography for personal use is allowed, but tripods are "
             "restricted in several exhibits and at the discretion of zoo staff. Commercial photography and filming requests "
             "go through the Communications Department."),
    lifecycle_note=("Official text (Bronx Zoo, Visitor Rules, read 2026-12-26): 'Commercial photography or filming is "
                    "prohibited without express permission of WCS.' 'Non-commercial photography for personal use is allowed, "
                    "but tripods are restricted in several exhibits, and at the discretion of zoo staff.'"),
    source="https://bronxzoo.com/plan-your-visit/rules",
    publisher="Wildlife Conservation Society (Bronx Zoo)",
)

add(
    name="New York Botanical Garden (Bronx): photography rules and drone use prohibited",
    id="new-york-botanical-garden-bronx-photography-rules-and-drone-use-prohibited",
    kind="park", scope="venue", country="US", region="New York",
    geo="New York Botanical Garden, Bronx, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The New York Botanical Garden says tripods, monopods, easels, selfie sticks and lighting equipment are not "
             "permitted in the Conservatory, Mertz Library Art Galleries and Ross Hall. Drone use is prohibited on the "
             "Garden grounds, and drones may not fly over NYBG property. Outdoor photography for personal use is allowed, "
             "but not wedding, engagement, staged or group photography, and visitors must stay on the paths. In the "
             "Conservatory, photography is permitted with hand-held cameras only. Commercial photography or filming is "
             "prohibited without the express written permission of NYBG's Marketing and Communications department."),
    lifecycle_note=("Official text (New York Botanical Garden, Visitor Tips & Policies, read 2026-12-26): 'Drone use is "
                    "prohibited on the Garden grounds and may not fly over NYBG property.' 'Commercial photography or filming "
                    "is prohibited without the express written permission of NYBG's Marketing & Communications department.'"),
    source="https://www.nybg.org/visit/visitor-guidelines/",
    publisher="New York Botanical Garden",
)

add(
    name="Radio City Music Hall (New York City): photos and videos not permitted during performances, recording devices and drones prohibited",
    id="radio-city-music-hall-new-york-city-photos-videos-recording-devices-and-drones-prohibited",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Radio City Music Hall, 1260 6th Avenue, New York, USA",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary=("The Radio City Music Hall FAQ says video cameras, monopods, tripods, selfie sticks, audio recording devices and "
             "professional cameras with telephoto or zoom lenses are not permitted inside Radio City Music Hall. Taking "
             "photographs or videos, with a traditional camera, cell phone or any other device, is not permitted during the "
             "performance. The prohibited items list includes drones and audio/visual recording devices, which does not "
             "include phones, though certain events may be designated device free."),
    lifecycle_note=("Official text (Radio City Music Hall, Christmas Spectacular FAQ, read 2026-12-26): 'video cameras, "
                    "monopods, tripods, selfie sticks, audio recording devices and professional cameras (those including "
                    "telephoto or zoom lenses) are not permitted inside Radio City Music Hall.' 'Taking photographs or videos "
                    "(with a traditional camera, cell phone or any other device) is not permitted during the performance.'"),
    source="https://www.rockettes.com/christmas/faq/",
    publisher="Radio City Music Hall (MSG Entertainment)",
)

add(
    name="Brooklyn Botanic Garden (New York City): personal photography allowed, permits for professional shoots, drones not permitted",
    id="brooklyn-botanic-garden-new-york-city-personal-photography-permits-drones-not-permitted",
    kind="park", scope="venue", country="US", region="New York",
    geo="Brooklyn Botanic Garden, Brooklyn, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Brooklyn Botanic Garden says visitors may take personal, nonprofessional photographs in all public areas if "
             "they follow the Garden's rules and photo policies. No permit is necessary for personal-use, nonprofessional "
             "photography with consumer cameras or cell phones during public hours, with equipment limited to one camera and "
             "one tripod, body mount or selfie stick. Unless a permit allows it, tripods, body mounts and selfie sticks may "
             "not be used in the Japanese Hill-and-Pond Garden, the Conservatory or flower beds. Drones are not permitted. "
             "Permits are required for professional portrait and group photography, student projects, and commercial or "
             "editorial photography and filming."),
    lifecycle_note=("Official text (Brooklyn Botanic Garden, Taking Photos at BBG, read 2026-12-26): 'Visitors may take "
                    "personal, nonprofessional photographs in all public areas as long as they abide by the Garden's general "
                    "rules and photo policies.' 'Drones are not permitted.' 'No permit is necessary for visitors taking "
                    "personal-use, nonprofessional photography with consumer cameras or cell phones during public hours.'"),
    source="https://www.bbg.org/visit/taking_photos_at_bbg",
    publisher="Brooklyn Botanic Garden",
)

add(
    name="Brooklyn Academy of Music (BAM): photography and personal recording devices strictly prohibited",
    id="brooklyn-academy-of-music-bam-photography-and-personal-recording-devices-prohibited",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Brooklyn Academy of Music, 30 Lafayette Avenue, Brooklyn, New York, USA",
    rules={"recording": "prohibited"},
    summary=("BAM's house and ticket policies say photography and personal recording devices are strictly prohibited, and "
             "all cell phones, pagers and other electronic devices must be turned off inside its venues."),
    lifecycle_note=("Official text (BAM, House and Ticket Policies, read 2026-12-26): 'Photography and personal recording "
                    "devices are strictly prohibited. All cell phones, pagers, and other electronic devices must be turned "
                    "off inside our venues.'"),
    source="https://www.bam.org/about/house-and-ticket-policies",
    publisher="Brooklyn Academy of Music",
)

add(
    name="New Museum (New York City): personal photography and video permitted, drones not allowed",
    id="new-museum-new-york-city-personal-photography-and-video-permitted-drones-not-allowed",
    kind="museum", scope="venue", country="US", region="New York",
    geo="New Museum, 235 Bowery, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The New Museum visitor guidelines list drones or any other flying devices among prohibited items. Photography "
             "and video for personal, non-commercial use is permitted in the galleries unless otherwise noted. Visitors are "
             "asked to refrain from using tripods, flashes and selfie sticks, and not to photograph staff or other visitors "
             "without their consent."),
    lifecycle_note=("Official text (New Museum, Visitor Guidelines, read 2026-12-26): 'Photography and video for personal, "
                    "non-commercial use is permitted in the Museum galleries unless otherwise noted. We ask that visitors "
                    "refrain from using tripods, flashes, and selfie-sticks.' Prohibited items include 'Drones or any other "
                    "flying devices'."),
    source="https://www.newmuseum.org/visit/guidelines/",
    publisher="New Museum",
)

add(
    name="Little Island (New York City): personal photos and videos allowed, commercial shoots not permitted, drones prohibited",
    id="little-island-new-york-city-personal-photos-allowed-commercial-shoots-and-drones-prohibited",
    kind="park", scope="venue", country="US", region="New York",
    geo="Little Island, Pier 55, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Little Island's rules and FAQ say anyone is welcome to take photos and videos in the park, provided it does not "
             "create an unsafe condition or make exclusive use of any area. Commercial photography and film shoots are not "
             "permitted. Photographers and broadcast crews from accredited news outlets may cover Little Island events, "
             "subject to approval by the communications team. Flying drones is listed among prohibited activities. Little "
             "Island is part of Hudson River Park."),
    lifecycle_note=("Official text (Little Island, Rules & FAQ, read 2026-12-26): 'Anyone is welcome to take photos and videos "
                    "in the park, provided it does not create an unsafe condition or make exclusive use of any area. "
                    "Commercial photography and film shoots are not permitted.' Prohibited activities include 'Flying "
                    "drones'."),
    source="https://littleisland.org/rules-faq/",
    publisher="Little Island",
)

# ---------------- San Francisco Bay Area venues (9) ----------------

add(
    name="Computer History Museum (Mountain View): personal non-flash photography allowed, professional cameras and tripods prohibited",
    id="computer-history-museum-mountain-view-personal-photography-professional-cameras-prohibited",
    kind="museum", scope="venue", country="US", region="California",
    geo="Computer History Museum, Mountain View, California, USA",
    rules={"recording": "restricted"},
    summary=("The Computer History Museum visitor guidelines say personal non-flash photography is allowed. Use of flash, "
             "tripods or other professional equipment is prohibited. Devices should be used respectfully and should not "
             "disrupt other visitors. Prohibited items include professional cameras, tripods, monopods and selfie sticks. "
             "Professional or commercial filming and photography follow the museum's filming and photography guidelines."),
    lifecycle_note=("Official text (Computer History Museum, Visitor Guidelines, last updated September 6, 2025, read "
                    "2026-12-26): 'Personal non-flash photography is allowed. Use of flash, tripods, or other professional "
                    "equipment is prohibited.' 'Prohibited items include but are not limited to weapons, illegal substances, "
                    "professional cameras, tripods, monopods, selfie sticks, and large bags or backpacks.'"),
    source="https://computerhistory.org/visitor-guidelines/",
    publisher="Computer History Museum",
)

add(
    name="Oakland Museum of California: personal still photography, no tripods, selfie sticks or drones",
    id="oakland-museum-of-california-personal-photography-no-tripods-selfie-sticks-or-drones",
    kind="museum", scope="venue", country="US", region="California",
    geo="Oakland Museum of California, 1000 Oak Street, Oakland, California, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Oakland Museum of California FAQ says visitors are encouraged to capture and share still photography for "
             "personal, noncommercial use. Only handheld cameras with attached standard flash equipment are allowed. No "
             "auxiliary flash, lighting equipment, tripods, monopods, selfie sticks or drones are permitted. Some special "
             "exhibitions, galleries and individual artworks may have photography restrictions due to loan and copyright "
             "requirements, which will be clearly marked."),
    lifecycle_note=("Official text (Oakland Museum of California, FAQs, read 2026-12-26): 'Visitors to the Oakland Museum of "
                    "California are encouraged to capture and share still photography for personal, noncommercial use. Only "
                    "handheld cameras with attached standard flash equipment are allowed. No auxiliary flash, lighting "
                    "equipment, tripods, monopods, selfie sticks, or drones are permitted.'"),
    source="https://museumca.org/faqs-contact-us/",
    publisher="Oakland Museum of California",
)

add(
    name="Moscone Center (San Francisco): permission required for filming",
    id="moscone-center-san-francisco-permission-required-for-filming",
    kind="venue", scope="venue", country="US", region="California",
    geo="Moscone Center, San Francisco, California, USA",
    rules={"recording": "restricted"},
    summary=("The Moscone Center filming and video recording page says permission is required for filming on Moscone Center "
             "property during a convention from the convention's sponsoring organization. During non-convention days, "
             "permission is required for filming from Moscone Center management. Event videography and motion picture "
             "capture for events at Moscone Center are governed by the City of San Francisco's labor jurisdictions."),
    lifecycle_note=("Official text (The Moscone Center, Filming & Video Recording, read 2026-12-26): 'Permission is required "
                    "for filming on The Moscone Center property during a convention from the convention's sponsoring "
                    "organization. During non-convention days, permission is required for filming from The Moscone Center "
                    "management.'"),
    source="https://moscone.com/filming-video-recording",
    publisher="The Moscone Center",
)

add(
    name="Stanford University campus: filming, photography, livestreaming and recording restricted",
    id="stanford-university-campus-filming-photography-livestreaming-and-recording-restricted",
    kind="university", scope="venue", country="US", region="California",
    geo="Stanford University, Stanford, California, USA",
    rules={"recording": "restricted"},
    summary=("Stanford University Communications says Stanford restricts filming and photography on Stanford-owned lands, "
             "including its Redwood City campus and open space areas such as the Dish walking trail, and reserves the right "
             "to refuse or revoke permission for any reason. The policy applies to filming, photography, livestreaming, "
             "podcasts and other recording on Stanford land. The university prohibits filming and photography that disrupt "
             "academic, research, business or student activities, and filming in student residences, dining halls, "
             "libraries, classrooms and laboratories without advance written permission. Filming by individuals for their "
             "own personal use must comply with this and all Stanford policies."),
    lifecycle_note=("Official text (Stanford University Communications, Filming and photography on campus, read 2026-12-26): "
                    "'Stanford restricts filming and photography on Stanford-owned lands, including its Redwood City campus "
                    "and open space areas such as The Dish walking trail.' 'This policy applies to filming, photography, "
                    "livestreaming, podcasts and other recording on Stanford land.'"),
    source="https://ucomm.stanford.edu/policies-and-guidance/filming-and-photography-campus",
    publisher="Stanford University Communications",
)

add(
    name="SFJAZZ Center (San Francisco): no cameras or photography allowed",
    id="sfjazz-center-san-francisco-no-cameras-or-photography-allowed",
    kind="venue", scope="venue", country="US", region="California",
    geo="SFJAZZ Center, 201 Franklin Street, San Francisco, California, USA",
    rules={"recording": "prohibited"},
    summary=("The SFJAZZ Center first-timer guide answers whether cameras are allowed in the theatre: no cameras or "
             "photography are allowed in the SFJAZZ Center."),
    lifecycle_note=("Official text (SFJAZZ, First-Timer Guide, read 2026-12-26): 'Are cameras allowed in the theatre? No "
                    "cameras or photography are allowed in the SFJAZZ Center.'"),
    source="https://www.sfjazz.org/visit/first-timer-guide/",
    publisher="SFJAZZ",
)

add(
    name="Oakland Zoo: drones and other flying objects not allowed",
    id="oakland-zoo-drones-and-flying-objects-not-allowed",
    kind="venue", scope="venue", country="US", region="California",
    geo="Oakland Zoo, Oakland, California, USA",
    rules={"drones": "prohibited"},
    summary=("Oakland Zoo protocols list prohibited items that include objects that are thrown or fly, such as balloons, "
             "balls, frisbees, kites or drones, and toys with wheels such as scooters, skateboards and remote control cars. "
             "Commercial filming requests are handled by the zoo."),
    lifecycle_note=("Official text (Oakland Zoo, Protocols, read 2026-12-26): 'Prohibited items include but are not limited "
                    "to: ... Objects that are thrown or fly, such as balloons, balls, frisbees, kites, or drones'."),
    source="https://www.oaklandzoo.org/protocols/",
    publisher="Oakland Zoo",
)

add(
    name="San Jose Museum of Art: personal non-flash photography allowed, professional filming needs approval",
    id="san-jose-museum-of-art-personal-non-flash-photography-professional-filming-approval",
    kind="museum", scope="venue", country="US", region="California",
    geo="San Jose Museum of Art, San Jose, California, USA",
    rules={"recording": "restricted"},
    summary=("San Jose Museum of Art visitor guidelines say non-flash photography is allowed for personal, non-commercial "
             "use, unless otherwise noted. Professional equipment such as selfie sticks, tripods, external lighting and "
             "large detachable lenses are not permitted. Professional filming of artworks, galleries and interior spaces is "
             "not permitted without prior approval by museum staff. Photographing, filming or recording staff is not "
             "permitted without their consent."),
    lifecycle_note=("Official text (San Jose Museum of Art, Visitor Guidelines, read 2026-12-26): 'Non-flash photography is "
                    "allowed for personal, non-commercial use, unless otherwise noted.' 'Professional filming of artworks, "
                    "galleries, and interior spaces is not permitted without prior approval by Museum staff.'"),
    source="https://sjmusart.org/sjma-visitor-guidelines",
    publisher="San Jose Museum of Art",
)

add(
    name="BAMPFA, UC Berkeley Art Museum and Pacific Film Archive: photos and short videos without flash, no recording devices in the theater",
    id="bampfa-uc-berkeley-photos-and-short-videos-no-flash-no-recording-in-theater",
    kind="museum", scope="venue", country="US", region="California",
    geo="Berkeley Art Museum and Pacific Film Archive, Berkeley, California, USA",
    rules={"recording": "restricted"},
    summary=("BAMPFA visitor policies invite visitors to take photos and short videos without flash in the galleries, unless "
             "otherwise noted. Tripods and selfie sticks are not permitted. Recording devices are not permitted in the "
             "theater."),
    lifecycle_note=("Official text (BAMPFA, Visitor Policies, read 2026-12-26): 'You are invited to take photos and short "
                    "videos without flash in the galleries, unless otherwise noted.' 'Tripods and selfie sticks are not "
                    "permitted.' 'Recording devices are not permitted in the theater.'"),
    source="https://bampfa.org/node/196358",
    publisher="UC Berkeley Art Museum and Pacific Film Archive (BAMPFA)",
)

add(
    name="Gardens of Golden Gate Park (San Francisco Botanical Garden): photography permits and tripod rules",
    id="gardens-of-golden-gate-park-san-francisco-photography-permits-and-tripod-rules",
    kind="park", scope="venue", country="US", region="California",
    geo="San Francisco Botanical Garden, Golden Gate Park, San Francisco, California, USA",
    rules={"recording": "restricted"},
    summary=("The Gardens of Golden Gate Park FAQ says the gardens are available for photography and filming. A permit "
             "through San Francisco Recreation and Parks is required for exterior commercial shoots, and for large "
             "non-commercial shoots depending on the scope of the production. For daytime interior shoots in the "
             "Conservatory of Flowers and Japanese Tea Garden with a maximum of five people, a permit is not required. For "
             "daytime photography, no tripods or free-standing equipment are allowed in the Conservatory of Flowers, but "
             "they are allowed in the Botanical Garden and Japanese Tea Garden. Bags or equipment cannot be left in "
             "pathways, and plants or garden property may not be moved."),
    lifecycle_note=("Official text (Gardens of Golden Gate Park, FAQs, read 2026-12-26): 'A permit through San Francisco "
                    "Recreation and Parks is required for exterior commercial shoots, and large non-commercial shoots "
                    "depending on the scope of the production.' 'No tripods or free-standing equipment allowed in the "
                    "Conservatory of Flowers, but allowed in the Botanical Garden and Japanese Tea Garden'."),
    source="https://gggp.org/visit/frequently-asked-questions/",
    publisher="Gardens of Golden Gate Park",
)

# ---------------- Two more venue entries (NYC, SF Bay Area) ----------------

add(
    name="Cooper Hewitt, Smithsonian Design Museum (New York City): non-commercial photography without flash, no tripods or selfie sticks",
    id="cooper-hewitt-smithsonian-design-museum-new-york-city-photography-no-tripods-selfie-sticks",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Cooper Hewitt, Smithsonian Design Museum, New York, USA",
    rules={"recording": "restricted"},
    summary=("Cooper Hewitt's FAQ says non-commercial photography without flash is welcomed. For the safety of visitors and "
             "collections, tripods, monopods, selfie sticks and related equipment are not permitted. Hand-stabilizers and "
             "gimbals are permitted when used as an accessibility accommodation with prior approval."),
    lifecycle_note=("Official text (Cooper Hewitt, Smithsonian Design Museum, Frequently Asked Questions, read 2026-12-26): "
                    "'Yes, non-commercial photography without flash is welcomed. For the safety of our visitors and "
                    "collections, the use of tripods, monopods, selfie sticks and related equipment are not permitted.'"),
    source="https://www.cooperhewitt.org/visit/frequently-asked-questions/",
    publisher="Cooper Hewitt, Smithsonian Design Museum",
)

add(
    name="San Francisco Ballet, War Memorial Opera House: photographs and recordings of the performance strictly forbidden",
    id="san-francisco-ballet-war-memorial-opera-house-photographs-and-recordings-forbidden",
    kind="venue", scope="venue", country="US", region="California",
    geo="War Memorial Opera House, San Francisco, California, USA",
    rules={"recording": "prohibited"},
    summary=("San Francisco Ballet's plan your visit page says photographs and recordings of the performance are strictly "
             "forbidden."),
    lifecycle_note=("Official text (San Francisco Ballet, Plan Your Visit, read 2026-12-26): 'It's tempting to take a picture "
                    "to share with a friend or record a video to post on social media, but photographs and recordings of the "
                    "performance are strictly forbidden.'"),
    source="https://www.sfballet.org/venue/plan-your-visit/",
    publisher="San Francisco Ballet",
)

add(
    name="Cantor Arts Center (Stanford): personal non-flash photography, no videography, photo shoots or tripods",
    id="cantor-arts-center-stanford-personal-non-flash-photography-no-videography-or-photo-shoots",
    kind="museum", scope="venue", country="US", region="California",
    geo="Cantor Arts Center, Stanford, California, USA",
    rules={"recording": "restricted"},
    summary=("Cantor Arts Center museum policies say non-flash photography is allowed for personal, noncommercial use, except "
             "where indicated. No flashes, tripods, selfie sticks, monopods or videography. No photo shoots are allowed, "
             "and no engagement, wedding, prom or portrait photography. Special or commercial interior and exterior "
             "photography or videography sessions on museum grounds must be pre-approved by the Stanford Public Relations "
             "Office."),
    lifecycle_note=("Official text (Cantor Arts Center, Museum Policies, read 2026-12-26): 'Non-flash photography is allowed "
                    "for personal, noncommercial use (except where indicated). No flashes, tripods, selfie sticks, monopods, "
                    "or videography.' 'No photo shoots are allowed.'"),
    source="https://museum.stanford.edu/visit/museum-policies",
    publisher="Cantor Arts Center, Stanford University",
)
