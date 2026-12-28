"""Phase 46 (2026-12-28): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Adds official sources across corridor categories: SF Bay Area airports, parks/drone zones, watershed land and
universities; London borough park drone rules, museums, stadiums, hospitals and airport filming; NYC parks,
museums, arenas, transit museum and city government filming rules.
Every URL was fetched live and read on 2026-12-28. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-28")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- San Francisco Bay Area (6) ----------------

add(
    name="San Jose Mineta International Airport (SJC): commercial film, video and photography policy, film request at least 45 business days ahead",
    id="san-jose-mineta-international-airport-sjc-commercial-film-video-photography-policy",
    kind="airport", scope="venue", country="US", region="California",
    geo="San Jose Mineta International Airport",
    rules={"recording": "restricted"},
    summary=("San Jose Mineta International Airport's Filming at SJC page sets out its Film, Video and Photography Policy "
             "for commercial film or photo shoots. Applicants complete a Film Request at least 45 business days prior to "
             "production, and the approval process can take up to 45 business days depending on project complexity and "
             "proposed locations. Requests are approved to eligible applicants after SJC determines, in its sole discretion, "
             "that the proposed activity follows federal, state and local laws and the Airport's rules and regulations and "
             "will not interfere with business operations. The project organizer must review and sign the SJC Commercial "
             "Film, Video and Photography Agreement. The listed location fee is $250 per hour with a two-hour minimum, and "
             "escorts are needed if the shoot is post-security."),
    lifecycle_note=("Official text (San Jose Mineta International Airport, Filming at SJC, read 2026-12-28): 'Complete a Film "
                    "Request at least 45 business days prior to production.' 'The approval process can take up to 45 business "
                    "days depending on project complexity and proposed locations of shoot.'"),
    source="https://www.flysanjose.com/filming",
    publisher="San Jose Mineta International Airport (City of San Jose)",
)

add(
    name="Midpeninsula Regional Open Space District preserves (San Mateo, Santa Clara and Santa Cruz counties): drones not permitted, filming and photography permits",
    id="midpeninsula-regional-open-space-district-preserves-drones-not-permitted-filming-permits",
    kind="park", scope="organization", country="US", region="California",
    geo="Midpeninsula Regional Open Space District, Los Altos, California, USA",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The Midpeninsula Regional Open Space District FAQ answers 'Can I use my drone in Midpen preserves?' with 'The "
             "use of drones is not permitted.' Photography is allowed, but filming or photography that uses more than a "
             "single camera and film equipment, lighting, props or other similar materials requires a permit. The District's "
             "Filming/Still Photography Permit page says permits are required for both still and motion photography that "
             "involves film equipment, lighting, props or other similar materials, except photo shoots with only a single "
             "camera, asks for a minimum of two weeks for permit approval and processing, and repeats that the use of drones "
             "is not permitted. The District manages open space preserves in San Mateo, Santa Clara and Santa Cruz counties."),
    lifecycle_note=("Official text (Midpeninsula Regional Open Space District, FAQs, read 2026-12-28): 'Can I use my drone in "
                    "Midpen preserves? The use of drones is not permitted.' Filming/Still Photography Permit page (read "
                    "2026-12-28): 'Permits are required for both still and motion photography that involves the use of film "
                    "equipment, lighting, props, or other similar materials, except for photo shoots where there is only "
                    "single camera (still, motion picture, video, digital or other).'"),
    source="https://www.openspace.org/where-to-go/FAQs",
    publisher="Midpeninsula Regional Open Space District",
)

add(
    name="East Bay Municipal Utility District (EBMUD), Oakland and East Bay Area watershed lands and trails: drones and all remote controlled devices prohibited",
    id="east-bay-municipal-utility-district-ebmud-watershed-lands-drones-remote-controlled-devices-prohibited",
    kind="park", scope="organization", country="US", region="California",
    geo="East Bay Municipal Utility District, Oakland, California, USA",
    rules={"drones": "prohibited"},
    summary=("The East Bay Municipal Utility District trail use permit FAQ asks 'Am I allowed to fly my drone or other remote "
             "controlled device on the trails?' and answers 'No. All remote controlled devices are prohibited on EBMUD land.' "
             "The page links to the EBMUD Rules and Regulations."),
    lifecycle_note=("Official text (EBMUD, Trail use permit FAQ, read 2026-12-28): 'Am I allowed to fly my drone or other "
                    "remote controlled device on the trails? No. All remote controlled devices are prohibited on EBMUD land.'"),
    source="https://www.ebmud.com/features/trail-use-permit-faq-contents/am-i-allowed-fly-my-drone-or-other-remote-controlled-device-trails",
    publisher="East Bay Municipal Utility District (EBMUD)",
)

add(
    name="San Mateo County Parks: drones and other self-propelled model vehicles prohibited",
    id="san-mateo-county-parks-drones-self-propelled-model-vehicles-prohibited",
    kind="local_government", scope="organization", country="US", region="California",
    geo="Coyote Point Recreation Area, San Mateo, California",
    rules={"drones": "prohibited"},
    summary=("The San Mateo County Parks Rules and Regulations page says the operation of drones or other self-propelled model "
             "vehicles, such as remote control airplanes, automobiles and boats, is prohibited in San Mateo County Parks."),
    lifecycle_note=("Official text (County of San Mateo, San Mateo County Parks Rules & Regulations, read 2026-12-28): 'The "
                    "operation of drones or other self-propelled model vehicles (remote control airplanes, automobiles, boats, "
                    "etc.) is prohibited in San Mateo County Parks.'"),
    source="https://www.smcgov.org/parks/rules-regulations",
    publisher="County of San Mateo, Parks Department",
)

add(
    name="San Carlos Airport and Half Moon Bay Airport (San Mateo County): drone operators within 5 miles must notify the airport",
    id="san-carlos-and-half-moon-bay-airports-san-mateo-county-drone-notification-within-5-miles",
    kind="airport", scope="organization", country="US", region="California",
    geo="San Carlos Airport",
    rules={"drones": "restricted"},
    summary=("San Mateo County's Drones & San Mateo County Airports page says that anyone operating an unmanned aircraft "
             "system within 5 miles of the San Carlos Airport must notify the San Carlos Airport Air Traffic Control Tower, "
             "that the notification is mandatory, and that submitting the webform does not replace the phone call to the "
             "tower. Anyone operating a UAS within 5 miles of the Half Moon Bay Airport must notify the Airport Office prior "
             "to flight via the webform. Commercial remote pilots must comply with FAR Part 107 and should contact the tower "
             "as soon as possible before a planned flight, and should not use the webform for Part 107 operations. The page "
             "also lists safety basics such as flying under 400 feet and within line of sight."),
    lifecycle_note=("Official text (County of San Mateo, Drones & San Mateo County Airports, read 2026-12-28): 'If you are "
                    "operating an Unmanned Aircraft System (UAS) within 5 miles of the San Carlos Airport, you must notify the "
                    "San Carlos Airport Air Traffic Control Tower (ATCT) at 650-592-5289 (7:00 AM to 9:00 PM local time).' 'It "
                    "is mandatory.' 'If you are operating an Unmanned Aircraft System (UAS) within 5 miles of the Half Moon Bay "
                    "Airport, you must notify the Airport Office prior to flight via the webform below.'"),
    source="https://www.smcgov.org/publicworks/drones-san-mateo-county-airports",
    publisher="County of San Mateo, Department of Public Works, Airports",
)

add(
    name="Cal State East Bay (Hayward): drone use on university property prohibited without an approved Use/Flight Operations Plan",
    id="cal-state-east-bay-hayward-drone-use-prohibited-without-approved-flight-operations-plan",
    kind="university", scope="venue", country="US", region="California",
    geo="California State University East Bay",
    rules={"drones": "restricted"},
    summary=("The Cal State East Bay policy on operation of unmanned aircraft systems says that, for safety purposes, all "
             "indoor and outdoor UAS/UAV use on campus, regardless of weight, must be reviewed and receive approval from the "
             "CSUEB UAS/UAV Committee. Use or operation of a UAS/UAV on university property, or on behalf of the university "
             "with permission on non-university property, is prohibited unless the operator has a committee approved "
             "Use/Flight Operations Plan. Use includes take-offs, landings and operations of any kind. Operating a UAS/UAV on "
             "a CSUEB campus without a Use/Flight Operations Plan violates the policy and may result in administrative or "
             "disciplinary action."),
    lifecycle_note=("Official text (California State University, East Bay, Operation of Unmanned Aircraft Systems (UAS) and "
                    "Unmanned Aircraft Vehicles (UAV) Policy, read 2026-12-28): 'Use/Flight of a UAS/UAV on University property "
                    "or on behalf of the University with permission on non-University property is prohibited unless the operator "
                    "has a CSUEB UAS/UAV Committee approved Use/Flight Operations Plan.'"),
    source="https://www.csueastbay.edu/orsp/files/docs/policies/uas-policy.pdf",
    publisher="California State University, East Bay",
)

# ---------------- London (11) ----------------

add(
    name="Hackney (London) parks: recreational drones not permitted, drone filming through Screen Hackney",
    id="hackney-council-london-parks-recreational-drones-not-permitted",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Hackney, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("Hackney Council's Parks FAQs say the flying of recreational drones is not permitted in any of Hackney's parks, "
             "and point people who wish to film using a drone to the filming in Hackney page. Screen Hackney's filming page "
             "says filming with an unmanned aircraft system, commonly known as a drone, is permitted provided the operator "
             "has the requisite permissions from the Civil Aviation Authority and holds public liability insurance covering "
             "drone operations for commercial purposes with a minimum coverage of 10 million pounds, and asks productions to "
             "contact Screen Hackney to discuss specific requests."),
    lifecycle_note=("Official text (Hackney Council, Parks FAQs, read 2026-12-28): 'The flying of recreational drones is not "
                    "permitted in any of Hackney's parks. If you wish to film using a drone, please see filming in Hackney.' "
                    "Screen Hackney, Filming in Hackney (read 2026-12-28): 'Filming with an Unmanned Aircraft System (UAS), "
                    "commonly known as a drone, is permitted provided the operator possesses the requisite permissions from the "
                    "Civil Aviation Authority (CAA) and holds public liability insurance covering drone operations for "
                    "commercial purposes, with a minimum coverage of \u00a310 million.'"),
    source="https://www.hackney.gov.uk/libraries-parks-and-leisure/parks-and-green-spaces/parks-faqs",
    publisher="Hackney Council",
)

add(
    name="Royal Borough of Greenwich (London) parks and open spaces: drones not allowed",
    id="royal-borough-of-greenwich-london-parks-open-spaces-drones-not-allowed",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="Royal Borough of Greenwich, London, United Kingdom",
    rules={"drones": "prohibited"},
    summary=("The Royal Borough of Greenwich page on the rules of its parks and open spaces says the council has a set of "
             "byelaws that outline what is allowed. Under 'What we do not allow', the page lists advertising and posting "
             "notices, barbecues and fires, and drones."),
    lifecycle_note=("Official text (Royal Borough of Greenwich, Rules of our parks and open spaces, read 2026-12-28): 'What we "
                    "do not allow: Advertising and posting notices; Barbecues and fires; Drones.'"),
    source="https://www.royalgreenwich.gov.uk/parks-libraries-and-leisure/parks-and-open-spaces/rules-our-parks-and-open-spaces",
    publisher="Royal Borough of Greenwich",
)

add(
    name="Brent (London) parks and open spaces: flying drones or other model aircraft not permitted unless permitted by the Council",
    id="brent-council-london-parks-flying-drones-model-aircraft-not-permitted-unless-permitted",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Brent, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("Brent Council's About our parks page lists the things that are not permitted in its parks. The list includes "
             "flying drones or other model aircraft, unless permitted by the Council."),
    lifecycle_note=("Official text (Brent Council, About our parks, Do's and don'ts of using our parks, read 2026-12-28): "
                    "'Please note, the following things are not permitted in our parks: ... flying drones or other model "
                    "aircraft (unless permitted by the Council)'."),
    source="https://www.brent.gov.uk/parks-leisure-and-healthy-living/parks-and-open-spaces/about-our-parks",
    publisher="Brent Council",
)

add(
    name="Royal Museums Greenwich, London (National Maritime Museum, Cutty Sark, Queen's House, Royal Observatory): drones and commercial photography or filming not allowed, selfie sticks not allowed inside",
    id="royal-museums-greenwich-national-maritime-museum-cutty-sark-drones-commercial-photography-not-allowed",
    kind="museum", scope="organization", country="GB", region="England",
    geo="National Maritime Museum, Greenwich, London, United Kingdom",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The Royal Museums Greenwich visitor regulations list the things not allowed in the Museum Buildings and Grounds, "
             "including commercial photography or filming, including posts promoting a product on any social media platform, "
             "and drones. Inside the Museum Buildings, photography of certain labelled objects and selfie sticks are also not "
             "allowed. The filming and photography terms say commercial filming and photography can only take place with "
             "written permission from Royal Museums Greenwich, and charges and additional license fees may apply. Royal "
             "Museums Greenwich runs the National Maritime Museum, Cutty Sark, the Queen's House and the Royal Observatory."),
    lifecycle_note=("Official text (Royal Museums Greenwich, Visitor regulations, read 2026-12-28): 'The following are not "
                    "allowed in the Museum Buildings and Grounds: ... Commercial photography / filming including posts "
                    "promoting product on any social media platform. ... Drones'. 'The following are not allowed specifically "
                    "inside the Museum Buildings: ... Photography of certain labelled objects ... Selfie sticks'. Filming and "
                    "photography terms and conditions (read 2026-12-28): 'Commercial filming and photography can only take "
                    "place with written permission from Royal Museums Greenwich.'"),
    source="https://www.rmg.co.uk/policies/visitor-regulations",
    publisher="Royal Museums Greenwich",
)

add(
    name="Somerset House (London): personal photography allowed except the King's Barge House, some exhibition restrictions, staff may stop filming",
    id="somerset-house-london-personal-photography-except-kings-barge-house-filming-may-be-stopped",
    kind="museum", scope="venue", country="GB", region="England",
    geo="Somerset House, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("The Somerset House general information page says visitors are welcome to take photographs for personal use "
             "everywhere except the King's Barge House. Some exhibitions may have restrictions on photography. Wedding "
             "photographs should be arranged by contacting Somerset House in advance, and commercial photography and filming "
             "go through the Venue Hire team. The Security and Duty Management Team have the right to ask for any photography "
             "or filming at Somerset House to stop."),
    lifecycle_note=("Official text (Somerset House, General Information, read 2026-12-28): 'We're happy for visitors to take "
                    "photographs for personal use everywhere except the King's Barge House. However, some exhibitions may have "
                    "restrictions on photography'. 'Please note our Security and Duty Management Team have the right to ask for "
                    "any photography/filming at Somerset House to stop.'"),
    source="https://www.somersethouse.org.uk/general-information",
    publisher="Somerset House Trust",
)

add(
    name="Selhurst Park (Crystal Palace FC, London): mobile devices for personal and private use only, other recording of the match not permitted",
    id="selhurst-park-crystal-palace-london-ground-regulations-recording-personal-use-only",
    kind="stadium", scope="venue", country="GB", region="England",
    geo="Selhurst Park, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Crystal Palace FC's ground regulations for Selhurst Park say mobile telephones and other mobile devices are "
             "permitted within the ground only if they are used for personal and private use, which does not include "
             "capturing, recording, transmitting or otherwise communicating any material for commercial purposes, and material "
             "captured by them may not be published or made available to third parties, including via social networking sites. "
             "Save as set out there, no person other than a licence holder may capture, record, transmit or otherwise "
             "communicate any material in relation to the match, players, people present or the ground, or bring into or use "
             "within the ground any equipment or technology capable of doing so."),
    lifecycle_note=("Official text (Crystal Palace F.C., Ground regulations, read 2026-12-28): 'Mobile telephones and other "
                    "mobile devices are permitted within the Ground PROVIDED THAT (i) they are used for personal and private use "
                    "only'. 'Save as set out in paragraph 16 above, no person (other than a person who holds an appropriate "
                    "licence) may capture, log, record, transmit, play, issue, show or otherwise communicate (by digital or "
                    "other means) any Material in relation to the Match'."),
    source="https://www.cpfc.co.uk/information/ground-regulations/",
    publisher="Crystal Palace Football Club",
)

add(
    name="The Kia Oval (London): cameras, mobile phones and electronic equipment may not record or transmit match details, statistics or images without accreditation",
    id="kia-oval-london-ground-regulations-cameras-recording-match-details-accreditation",
    kind="stadium", scope="venue", country="GB", region="England",
    geo="The Oval, Kennington, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("The Kia Oval ground regulations say the use of any cameras, mobile phones, computers and other electronic "
             "equipment for the recording, transmission or communication of match details, statistics, images and similar is "
             "not permitted other than with the appropriate accreditation."),
    lifecycle_note=("Official text (Kia Oval, Ground Regulations, read 2026-12-28): 'The use of any cameras, mobile phones, "
                    "computers and other electronic equipment for the recording, transmission or communication of match details, "
                    "statistics, images etc is not permitted other than with the appropriate accreditation.'"),
    source="https://www.kiaoval.com/ground-regulations/",
    publisher="Kia Oval (Surrey County Cricket Club)",
)

add(
    name="St George's University Hospitals NHS Foundation Trust (Tooting, London): no photography or filming without prior arrangement and agreement",
    id="st-georges-university-hospitals-london-no-photography-or-filming-without-prior-agreement",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="St George's Hospital, Tooting, London, United Kingdom",
    rules={"recording": "prohibited"},
    summary=("The media enquiries page of St George's University Hospitals NHS Foundation Trust says the communications team "
             "coordinates filming and photography requests. No photography or filming is permitted without prior arrangement "
             "and agreement. Anyone found filming or taking photographs on the Trust premises without the permission of the "
             "communications team will be asked to leave by the security department and may face prosecution. All approved "
             "filming and photography requires consent from staff, patients and visitors captured, and approved commercial "
             "filming or photography carries a location charge depending on the project."),
    lifecycle_note=("Official text (St George's University Hospitals NHS Foundation Trust, Media enquiries, read 2026-12-28): "
                    "'No photography or filming is permitted without prior arrangement and agreement.' 'Anyone found filming or "
                    "taking photographs on the Trust premises without the permission of the Trust's communications team will be "
                    "asked to leave by the security department and may face prosecution.'"),
    source="https://www.stgeorges.nhs.uk/news/media-enquiries/",
    publisher="St George's University Hospitals NHS Foundation Trust",
)

add(
    name="Homerton Healthcare NHS Foundation Trust (Hackney, London): recording your care, do not record other patients, consent and no publishing",
    id="homerton-healthcare-london-recording-your-care-do-not-record-other-patients",
    kind="hospital", scope="venue", country="GB", region="England",
    geo="Homerton University Hospital, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Homerton Healthcare's guide 'Recording your care' for patients, carers and family members says that anyone "
             "recording people on a device like a phone or camera should tell people they are recording them, respect people's "
             "wishes if they do not wish to be filmed, keep the recording safe and secure, and not publish it, for example by "
             "posting it on social media. When on the hospital site or another care setting, people should not record other "
             "patients or their carers or family members, especially children, vulnerable people, medical care or anything "
             "that reveals medical information about a person."),
    lifecycle_note=("Official text (Homerton Healthcare NHS Foundation Trust, Recording your care: A guide for patients, carers "
                    "and family members, IG_DW v2 Nov23, read 2026-12-28): 'If you are recording people on a device like a phone "
                    "or camera you should: tell people that you are recording them; respect people's wishes if they do not wish "
                    "to be filmed; keep the recording safe and secure; not publish it'. 'When on the hospital site or another "
                    "care setting you should not record other patients or their carers or family members'."),
    source="https://www.homerton.nhs.uk/download/how-to-record-your-carepdf.pdf?ver=37999",
    publisher="Homerton Healthcare NHS Foundation Trust",
)

add(
    name="London City Airport (LCY): commercial filming and photography only with prior approval, security risk assessment, footage approved before use",
    id="london-city-airport-lcy-commercial-filming-photography-prior-approval",
    kind="airport", scope="venue", country="GB", region="England",
    geo="London City Airport, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("London City Airport's Commercial Filming and Photography Policy applies to all commercial filming and photography "
             "at LCY other than short-term filming by news media, including feature films, television, documentaries, "
             "corporate and student films and professional photography. All filming before and beyond the security checkpoints "
             "is only allowed with prior approval from the airport, and a member of the LCY team escorts production teams. "
             "Permission to film can only be granted after a security risk assessment, which takes three weeks, and any "
             "footage taken must be approved by LCY before use so that it does not feature security equipment or measures. The "
             "brochure says any unapproved filming beyond the security checkpoints could compromise security or safety, so "
             "airport police may arrest anyone, including ticketed passengers, without permission to film. Filming in areas "
             "leased to airlines or businesses also needs permission from that airline or business."),
    lifecycle_note=("Official text (London City Airport, Commercial Filming and Photography Policy, read 2026-12-28): 'All "
                    "filming before and beyond the security checkpoints is subject to the guidelines listed on the previous "
                    "page, and only allowed with prior approval from the airport.' 'We can only grant permission to film after "
                    "you have passed a security risk assessment through the Security Management Systems (SeMS) process. Please "
                    "allow three weeks for this.' 'Any footage you take must be approved by LCY before use'."),
    source="https://assets.ctfassets.net/ggj4kbqgcch2/1QzWn7kZqJoSsCXdwRVMKg/78ce0b65aab920063666a730db0f2962/LCY_Filming_Brochure.pdf",
    publisher="London City Airport",
)

add(
    name="Heathrow Airport: filming permits for non-news and commercial filming and photography, fee and public liability insurance",
    id="heathrow-airport-filming-permits-non-news-commercial-filming-photography",
    kind="airport", scope="venue", country="GB", region="England",
    geo="Heathrow Airport, London",
    rules={"recording": "restricted"},
    summary=("Heathrow's Filming Permits page says accredited members of the media filming a relevant, current news story should "
             "complete the breaking news permit. For all non-news or commercial filming, applicants use Heathrow's filming "
             "permit site, and Heathrow asks for at least five working days for all non-news and commercial requests. An "
             "applicable fee is charged for all commercial filming and photography, excluding accredited news media and filming "
             "or photography done on behalf of Heathrow's business partners, and public liability insurance is required for any "
             "filming or photography at Heathrow. If a request is authorised, the permit must be shown to any Heathrow staff "
             "member or police officer who asks, and anyone who fails to present it will be asked to leave the airport."),
    lifecycle_note=("Official text (Heathrow Airport, Filming Permits at Heathrow, read 2026-12-28): 'Please allow at least five "
                    "working days for all non-news and commercial requests.' 'An applicable fee will be charged for all "
                    "commercial filming and photography - excluding accredited news media and any filming or photography being "
                    "done on behalf of Heathrow's business partners.' 'Public liability insurance is required for any filming or "
                    "photography at Heathrow.'"),
    source="https://mediacentre.heathrow.com/filming_permits",
    publisher="Heathrow Airport Limited",
)

# ---------------- New York City (7) ----------------

add(
    name="Governors Island (New York City): drones may not be brought onto the island",
    id="governors-island-new-york-city-drones-prohibited-items",
    kind="park", scope="venue", country="US", region="New York",
    geo="Governors Island, New York, USA",
    rules={"drones": "prohibited"},
    summary=("The Trust for Governors Island's Rules and Regulations list the items that may not be brought onto Governors "
             "Island. The list includes drones, along with alcoholic beverages, weapons, motorized vehicles and pets outside "
             "Winter Dog Days. Commercial activity or solicitation is listed as a prohibited activity."),
    lifecycle_note=("Official text (Governors Island, Rules & Regulations, read 2026-12-28): 'Prohibited Items. The following "
                    "items may not be brought onto Governors Island: ... Drones'. 'Prohibited Activities ... Commercial activity "
                    "or solicitation'."),
    source="https://www.govisland.com/plan-your-visit/rules",
    publisher="The Trust for Governors Island",
)

add(
    name="The New York Historical (Manhattan): personal non-commercial photos, flash, tripods, selfie sticks and stabilizers prohibited, recording of films, programs and exhibitions prohibited",
    id="new-york-historical-manhattan-personal-photos-flash-tripods-prohibited-recording-prohibited",
    kind="museum", scope="venue", country="US", region="New York",
    geo="New-York Historical Society, Manhattan, New York, USA",
    rules={"recording": "restricted"},
    summary=("The New York Historical visitor guidelines say visitors may take personal, non-commercial photos of the permanent "
             "collection and in designated areas. Flash photography, tripods, selfie sticks and stabilizing equipment are "
             "prohibited throughout the museum. Video or audio recording of films, programs and exhibitions is strictly "
             "prohibited. The guidelines also list unauthorized photography and press conferences by visitors among prohibited "
             "conduct."),
    lifecycle_note=("Official text (The New York Historical, Visitor Guidelines, read 2026-12-28): 'Visitors may take personal, "
                    "non-commercial photos of our permanent collection and in designated areas. Flash photography, tripods, "
                    "selfie sticks, and stabilizing equipment are prohibited throughout the museum. Video or audio recording of "
                    "films, programs, and exhibitions is strictly prohibited.'"),
    source="https://www.nyhistory.org/visit/visitor-guidelines",
    publisher="The New York Historical",
)

add(
    name="Museum of the City of New York (Manhattan): personal noncommercial still photography permitted, tripods, selfie sticks and flash not permitted",
    id="museum-of-the-city-of-new-york-personal-still-photography-tripods-selfie-sticks-flash-not-permitted",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Museum of the City of New York, Manhattan, New York, USA",
    rules={"recording": "restricted"},
    summary=("The Museum of the City of New York FAQ says still photography for personal, noncommercial use is permitted unless "
             "otherwise noted, and that tripods, selfie sticks and flash photography are not permitted. The visitor guidelines "
             "ask visitors to avoid drones."),
    lifecycle_note=("Official text (Museum of the City of New York, FAQs, read 2026-12-28): 'Still photography for personal, "
                    "noncommercial use is permitted unless otherwise noted. Tripods, selfie sticks, and flash photography are "
                    "not permitted.' Guidelines: 'Please avoid yelling, using audible music devices, or drones'."),
    source="https://www.mcny.org/frequentlyaskedquestions",
    publisher="Museum of the City of New York",
)

add(
    name="Forest Hills Stadium (Queens): detachable lens cameras, GoPros, video or audio recording equipment and drones not allowed",
    id="forest-hills-stadium-queens-detachable-lens-cameras-recording-equipment-drones-not-allowed",
    kind="stadium", scope="venue", country="US", region="New York",
    geo="Forest Hills Stadium, Queens, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Forest Hills Stadium FAQ says SLRs, DSLRs, mirrorless cameras or any camera with a detachable lens are not "
             "allowed, while small point and shoot cameras are fine, and notes that certain artists or events may have a more "
             "stringent policy. Its list of prohibited items includes video or audio recording equipment, and professional "
             "cameras with a detachable lens, GoPro cameras or drones."),
    lifecycle_note=("Official text (Forest Hills Stadium, FAQ, read 2026-12-28): 'SLR's, DSLR's, mirrorless cameras or any "
                    "camera with a detachable lens is not allowed at Forest Hills Stadium. Please feel free to bring small point "
                    "and shoot cameras to capture moments with friends during any event.' Prohibited items include 'Video or "
                    "audio recording equipment' and 'Professional cameras (detachable lens), GoPro cameras, or drones'."),
    source="https://www.foresthillsstadium.com/faq/",
    publisher="Forest Hills Stadium",
)

add(
    name="New York Transit Museum (Brooklyn): personal handheld candid photos, no staged photography, tripods, selfie sticks or drones",
    id="new-york-transit-museum-brooklyn-personal-handheld-photos-no-tripods-selfie-sticks-drones",
    kind="museum", scope="venue", country="US", region="New York",
    geo="New York Transit Museum, Brooklyn, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The New York Transit Museum photography policy encourages visitors to capture and share their visit with personal "
             "hand-held devices such as cameras, phones and tablets. Visitors may take candid photos for personal use only and "
             "post images on personal social media if not used for commercial, revenue generating or sponsorship purposes. "
             "Visitors may not do staged photography, use costumes, props or backgrounds, use tripods, lights, selfie sticks, "
             "drones or other external equipment, sell or publish the images, or use them to promote an outside product or "
             "service. Permissions to photograph may be revoked at any time at staff's discretion, and professional photoshoots "
             "are scheduled by email."),
    lifecycle_note=("Official text (New York Transit Museum, Photography Policy, read 2026-12-28): 'VISITORS MAY: Take candid "
                    "photos for personal use only; Use handheld cameras, cellphones, and tablets'. 'VISITORS MAY NOT: No staged "
                    "photography ... Use of tripods, lights, selfie sticks, drones, or other external equipment'."),
    source="https://www.nytransitmuseum.org/photography/",
    publisher="New York Transit Museum",
)

add(
    name="MoMA PS1 (Long Island City, Queens): tripods, selfie sticks and professional video equipment need prior approval, drones prohibited",
    id="moma-ps1-long-island-city-tripods-professional-video-approval-drones-prohibited",
    kind="museum", scope="venue", country="US", region="New York",
    geo="MoMA PS1, Long Island City, Queens, New York, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The MoMA PS1 visitor policy on prohibited items says tripods, monopods, selfie sticks, professional video "
             "equipment, lighting equipment and other equipment that may obstruct pathways or disturb visitors are not "
             "permitted without prior approval. Drones, mini-copters and unmanned aerial devices are prohibited."),
    lifecycle_note=("Official text (MoMA PS1, Visitor Policy: Prohibited Items, read 2026-12-28): 'Tripods, monopods, selfie "
                    "sticks, professional video equipment, lighting equipment, and other equipment that may obstruct pathways or "
                    "disturb visitors are not permitted without prior approval.' 'Drones: Drones, mini-copters, and unmanned "
                    "aerial devices are prohibited.'"),
    source="https://www.momaps1.org/en/post/440-visitor-policy-prohibited-items",
    publisher="MoMA PS1",
)

add(
    name="NYC Department of Citywide Administrative Services (DCAS) buildings, including the David N. Dinkins Municipal Building, Borough Halls and City and State Courts: DCAS approval required for filming and photography shoots",
    id="nyc-dcas-municipal-building-borough-halls-courts-filming-photography-approval-required",
    kind="government", scope="organization", country="US", region="New York",
    geo="Manhattan Municipal Building, New York",
    rules={"recording": "restricted"},
    summary=("The NYC Department of Citywide Administrative Services page on its adopted rules says DCAS has adopted rules that "
             "govern filming and photography conducted on properties and within facilities under its jurisdiction, which "
             "require permits from the Mayor's Office of Film, Theatre and Broadcasting. These properties include various City "
             "buildings such as the David N. Dinkins Municipal Building and Brooklyn Municipal Building, all Borough Halls, and "
             "City and State Courts. To conduct film or photography shoots in DCAS properties, DCAS approval is required prior "
             "to obtaining a permit, and required forms must be submitted no later than four business days before prepping or "
             "rigging begins. Upon approval, a non-refundable fee of $3,200 accompanies any application for a required permit."),
    lifecycle_note=("Official text (NYC DCAS, Film with DCAS Adopted Rules, read 2026-12-28): 'These properties and facilities "
                    "include various City buildings, such as David N. Dinkins Municipal Building and Brooklyn Municipal "
                    "Building, all Borough Halls, and City and State Courts.' 'To conduct film or photography shoots in DCAS "
                    "properties and facilities, DCAS approval is required prior to obtaining a permit from MOFTB.'"),
    source="https://www.nyc.gov/site/dcas/business/film-with-dcas-adopted-rules.page",
    publisher="NYC Department of Citywide Administrative Services (DCAS)",
)
