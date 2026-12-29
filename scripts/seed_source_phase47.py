"""Phase 47 (2026-12-29): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Adds official sources across corridor categories: SF Bay Area courts, colleges, transit, airport, arena and city
government; London airport and river drones, railways, university and City of London properties; NYC hospitals,
colleges, transit, court and government venues.
Every URL was fetched live and read on 2026-12-29. Summaries say only what the official source says."""

E = []


def add(**kw):
    kw.setdefault("retrieved", "2026-12-29")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

add(
    name="Cow Palace Arena (Daly City): no professional photography or detachable-lens cameras, drones need written consent",
    id="cow-palace-daly-city-arena-professional-photography-detachable-lenses-drones",
    kind="stadium",
    scope="venue",
    country="US",
    region="California",
    geo="Cow Palace, Daly City",
    rules={"recording":"restricted","drones":"restricted"},
    summary="The Cow Palace Arena & Event Center venue policies say that for all events no professional or commercial photography is allowed, personal point and shoot and phone cameras are allowed, and cameras with detachable lenses are prohibited. Operating drones, unmanned aircraft and remote controlled aircraft anywhere on, around or over the premises is strictly prohibited without the advanced written consent of the Cow Palace. Photography policy is subject to change for specific shows.",
    lifecycle_note="Official text (Cow Palace, Venue Policies and Guidelines, read 2026-12-29): \"No professional/commercial photography is allowed\" \"Cameras with detachable lenses are prohibited\" \"The operation of drones, unmanned aircraft, and remote controlled aircraft anywhere on, around, or over the premises is strictly prohibited without the advanced written consent of the Cow Palace.\"",
    source="https://www.cowpalace.com/cow-palace-arena-event-center/host-your-event/venue-policies-and-guidelines/",
    publisher="Cow Palace Arena & Event Center",
)

add(
    name="Saint Mary's College of California (Moraga): commercial filming needs written authorization, drones generally prohibited",
    id="saint-marys-college-of-california-moraga-commercial-filming-drones",
    kind="university",
    scope="venue",
    country="US",
    region="California",
    geo="Saint Mary's College of California, Moraga",
    rules={"recording":"restricted","drones":"restricted"},
    summary="Saint Mary's College of California says commercial entities, including motion picture and advertising companies and photographers, need written authorization and proof of appropriate insurance and must pay location and other applicable fees to film on campus. The use of remote-controlled aircraft, including drones, is generally prohibited on and above the College's property, except by campus affiliates over open hills or fields such as sports fields. Using cameras on these aircraft to look into buildings is prohibited. Exceptions for non-affiliates must be authorized in writing through SMC Media Relations.",
    lifecycle_note="Official text (Saint Mary's College of California, Visiting Media Guidelines, read 2026-12-29): \"The use of remote-controlled aircraft is generally prohibited on and above the property of the College except by campus affiliates over open hills or fields such as the sports fields.\" \"The use of cameras on these vehicles to look into buildings is prohibited.\"",
    source="https://www.stmarys-ca.edu/offices-services/marcom/media",
    publisher="Saint Mary's College of California",
)

add(
    name="San Francisco Permit Center: recording limited, rules apply to wearable cameras including eyeglasses",
    id="san-francisco-permit-center-recording-policy-wearable-cameras",
    kind="government",
    scope="venue",
    country="US",
    region="California",
    geo="San Francisco Permit Center",
    rules={"recording":"restricted","camera_glasses":"restricted"},
    summary="The City of San Francisco's Permit Center recording policy says video and audio recording may be prohibited where it interferes with permitting operations or poses a threat to the safety of staff, customers or the public. Video and photography of computer screens or written or digital materials containing personally identifiable or copyrighted information, including official building plans and permit application documents, is prohibited except in limited circumstances with the consent of the relevant individuals. Anyone told by staff to stop recording must stop immediately, or may be removed. The rules apply to any camera or recording device, including wearable cameras such as eyeglasses, microphones and body cameras.",
    lifecycle_note="Official text (SF.gov, Permit Center Recording Policy, read 2026-12-29): \"Video and audio recording may be prohibited where such conduct interferes with permitting operations or poses a threat to the safety of staff, customers or the public.\" \"These rules apply to filming with any camera or recording device, including wearable cameras and audio recording devices, including eyeglasses, microphones and body cameras.\"",
    source="https://www.sf.gov/permit-center-recording-policy",
    publisher="City and County of San Francisco",
)

add(
    name="Salesforce Transit Center (San Francisco): TJPA film permit required for film, video or photo production",
    id="salesforce-transit-center-san-francisco-film-permit-required",
    kind="transit",
    scope="venue",
    country="US",
    region="California",
    geo="Salesforce Transit Center, San Francisco",
    rules={"recording":"restricted"},
    summary="The Transbay Joint Powers Authority (TJPA), owner and operator of Salesforce Transit Center, requires a Film Permit for all film, video or photo production at the transit center, which includes Salesforce Park. Because TJPA has jurisdiction, there is no need to go through SF Film. Anyone interested in any type of filming or photography must complete a Photo/Film/Video Inquiry Information Form, and all requests must be received at least 10 business days before the desired filming dates. Corporate and commercial shoots pay an hourly site fee, and an onsite walkthrough is typically required before approval.",
    lifecycle_note="Official text (TJPA, Film & Photo Shoot Information, read 2026-12-29): \"All film, video or photo production at Salesforce Transit Center requires a Film Permit from the TJPA, owner and operator of the facility.\" \"All requests must be received at least 10 business days prior to your desired filming date(s).\"",
    source="https://www.tjpa.org/node/6646",
    publisher="Transbay Joint Powers Authority",
)

add(
    name="Superior Court of California, County of Marin (San Rafael): courtroom and hallway recording requires advance approval",
    id="marin-county-superior-court-courtroom-hallway-recording-approval",
    kind="court",
    scope="venue",
    country="US",
    region="California",
    geo="Marin County Civic Center",
    rules={"recording":"restricted"},
    summary="Marin County Superior Court Local Rule 1.6 prohibits photographic, video or audio recording or transmission equipment in the courtroom without advance approval of the judge under California Rules of Court 1.150. Photography through courtroom windows or into a courtroom from the hallway needs prior approval by the judge of that courtroom, and photography in the hallway itself needs prior approval by the presiding judge or designee and the County of Marin. The rule adds that television, video and still photography inside the Marin County Civic Center, other than in a courtroom with the judge's express authorization, requires a special permit from the Marin County Community Development Agency.",
    lifecycle_note="Official text (Marin County Superior Court, Local Rule 1.6, read 2026-12-29): \"The use of photographic, video, or audio recording or transmission equipment in the courtroom is prohibited without advance approval of the judge pursuant to CRC 1.150.\" \"Any and all video, cell phone and other photography in the hallway itself shall require prior approval by the presiding judge, or designee, and the County of Marin.\"",
    source="https://www.marin.courts.ca.gov/system/files/local-rules/5-general-administrative-rules-final-2026_2.pdf",
    publisher="Superior Court of California, County of Marin",
)

add(
    name="Superior Court of California, County of San Mateo: cameras and recording devices require judicial permission",
    id="san-mateo-county-superior-court-recording-permission-media-requests",
    kind="court",
    scope="venue",
    country="US",
    region="California",
    geo="Hall of Justice, Redwood City, California",
    rules={"recording":"restricted"},
    summary="The San Mateo County Superior Court says no court facilities or court proceedings may be photographed, recorded or broadcast except as provided in California Rule of Court 1.150 and Court Standing Order 22-168. Cameras and other recording devices require permission from the Presiding Judge or the judicial officer presiding over the proceeding. Requests must be submitted 5 court days before the proceeding unless good cause is shown, using forms MC-500 and MC-510.",
    lifecycle_note="Official text (Superior Court of California, County of San Mateo, Media, read 2026-12-29): \"Under these rules, the use of cameras and other recording devices requires permission from the Presiding Judge, or the judicial officer presiding over the proceeding.\" \"Requests to photograph must be submitted 5 court days before the proceeding, unless good cause is shown.\"",
    source="https://sanmateo.courts.ca.gov/general-information/public-access-policy/media",
    publisher="Superior Court of California, County of San Mateo",
)

add(
    name="College of San Mateo: filming requires permission and insurance",
    id="college-of-san-mateo-filming-permission-insurance",
    kind="university",
    scope="venue",
    country="US",
    region="California",
    geo="College of San Mateo",
    rules={"recording":"restricted"},
    summary="The College of San Mateo filming guidelines make permission to film on campus contingent on the film crew allowing the college community to access the filming locations. Filming is not permitted if the finished product uses the college's image in content involving drug use, excessive violence, nudity, racism or sexism, or other content the college deems obscene or derogatory. Film crews must provide liability and property insurance naming the college as an additional insured, and must set up filming equipment so that it does not create safety hazards.",
    lifecycle_note="Official text (College of San Mateo, Guidelines for Filming at CSM, read 2026-12-29): \"Permission to film on campus is contingent upon the film crew allowing for access to the location(s) where filming is taking place.\" \"Filming equipment (e.g. Cameras, tracks, props, generators, and electrical cords) shall be set up in a manner that does not create safety hazards.\"",
    source="https://collegeofsanmateo.edu/facilitiesrental/docs/GuidelinesforFilmingatCSM.pdf",
    publisher="College of San Mateo",
)

add(
    name="San Francisco State University (SFSU): drone operators must submit a flight operations proposal",
    id="san-francisco-state-university-sfsu-drone-flight-proposal",
    kind="university",
    scope="venue",
    country="US",
    region="California",
    geo="San Francisco State University",
    rules={"drones":"restricted"},
    summary="San Francisco State University says all prospective operators of uncrewed aircraft vehicles (drones), on or off campus, must submit a flight operations proposal to the SFSU Uncrewed Aircraft Review Board. The board reviews proposals and may ask for revisions to comply with University guidelines and Federal Aviation Administration requirements. Once approved, drone use must follow the flight operations.",
    lifecycle_note="Official text (San Francisco State University, Uncrewed Aircraft Vehicle / Drone, read 2026-12-29): \"All prospective operators of uncrewed aircraft vehicles (UAVs), or drones, on or off campus, must submit a flight operations proposal to the SFSU Uncrewed Aircraft Review Board.\"",
    source="https://www.sfsu.edu/departments/research-and-sponsored-programs/research-integrity-and-compliance/uncrewed-aircraft-vehicle-drone",
    publisher="San Francisco State University",
)

add(
    name="Livermore Municipal Airport: commercial filming request application and fees",
    id="livermore-municipal-airport-commercial-filming-request-fees",
    kind="airport",
    scope="venue",
    country="US",
    region="California",
    geo="Livermore Municipal Airport",
    rules={"recording":"restricted"},
    summary="The City of Livermore's Livermore Municipal Airport rates and fees page lists commercial filming fees for eight hours, plus $500 for each additional hour. Filming requires the Livermore Airport Filming Request Application, which is completed and sent to the Airport Manager. The listed fees are $2,500 for the airport operations area and $1,000 for the landside public area. Staff assistance charges are separate and depend on whether the filming needs safety staff or airport management.",
    lifecycle_note="Official text (City of Livermore, Airport Rates & Fees, read 2026-12-29): \"Commercial Filming Fees Filming fee for eight (8) hours, plus $500 per hour thereafter.\" \"Livermore Airport Filming Request Application\" \"On Airport operations area: $2,500\" \"On Landside public area: $1,000\"",
    source="https://www.livermoreca.gov/departments/public-works/airport/airport-rates-fees",
    publisher="City of Livermore",
)

add(
    name="London Biggin Hill Airport: drones need prior approval in the flight restricted zone",
    id="london-biggin-hill-airport-drone-flight-restricted-zone",
    kind="airport",
    scope="venue",
    country="GB",
    region="England",
    geo="London Biggin Hill Airport",
    rules={"drones":"restricted"},
    summary="London Biggin Hill Airport says it is illegal to fly any drone at any time within its Flight Restricted Zone unless the operator has permission from air traffic control at the airport. The zone extends up to 2,000 feet above the airfield and includes the Aerodrome Traffic Zone, with a radius of two and a half nautical miles, and Runway Protected Zones five kilometres by one kilometre at both ends of the runway. All drone operations in the zone require prior approval from the airport's Drone Coordination team, with a minimum of 72 hours' notice, through the Air Portal platform. Recreational applications have no fee but still need permission; commercial applications cost £25 plus VAT.",
    lifecycle_note="Official text (London Biggin Hill Airport, Drones, read 2026-12-29): \"It is illegal to fly any drone at any time within the Flight Restricted Zone (FRZ) unless you have permission from air traffic control at the airport.\" \"All drone operations within the Flight Restriction Zone (FRZ) require prior approval from our Drone Coordination team.\"",
    source="https://bigginhillairport.com/community/noise/drones/",
    publisher="London Biggin Hill Airport",
)

add(
    name="St Pancras International railway station (London): professional photography and filming in public areas require an application",
    id="st-pancras-international-london-professional-photography-filming-application",
    kind="transit",
    scope="venue",
    country="GB",
    region="England",
    geo="St Pancras International",
    rules={"recording":"restricted"},
    summary="London St. Pancras Highspeed requires any professional photography or filming in its public areas to be applied for through its stated processes. Network Rail represents London St. Pancras Highspeed for large-scale filming such as commercials, feature films, TV fiction and music videos. For small-scale filming at its stations, applicants are asked to review the station's guidance and follow the separate application steps.",
    lifecycle_note="Official text (London St. Pancras Highspeed, Filming & Photography, read 2026-12-29): \"we require that any professional photography or filming in our public areas are applied for via the processes below so that we can discuss your request with you.\"",
    source="https://stpancras-highspeed.com/our-company/commercial/filming-photography/",
    publisher="London St. Pancras Highspeed",
)

add(
    name="South Western Railway (south west London and beyond): commercial filming requests reviewed over 10 working days",
    id="south-western-railway-london-commercial-filming-requests",
    kind="transit",
    scope="organization",
    country="GB",
    region="England",
    geo="London Waterloo station",
    rules={"recording":"restricted"},
    summary="South Western Railway, whose stations are across south west London and neighbouring counties, charges filming and photography fees based on crew size and time on site. Filming requests need a period of 10 working days for review. Applicants must provide insurance documents, a risk assessment (RAMS) and a work plan detailing crew and cast numbers and the shoot. Filming crews may be accompanied by a South Western Railway staff member.",
    lifecycle_note="Official text (South Western Railway, Commercial Filming, read 2026-12-29): \"Filming requests need a period of 10 working days to be reviewed.\" \"Our stations are located across south west London, Hampshire, Surrey, Berkshire, Dorset, Wiltshire and Devon\"",
    source="https://www.southwesternrailway.com/other/news-and-media/commercial-filming",
    publisher="South Western Railway",
)

add(
    name="Gatwick Express railway (London Victoria): advance permission needed to film on trains or at stations",
    id="gatwick-express-london-trains-stations-filming-permission",
    kind="transit",
    scope="organization",
    country="GB",
    region="England",
    geo="London Victoria station",
    rules={"recording":"restricted"},
    summary="Gatwick Express says anyone who would like to film on its trains or at one of its stations needs to get permission in advance. Commercial projects are directed to its business development contact, and news broadcasters needing a quick response are directed to its press office.",
    lifecycle_note="Official text (Gatwick Express, Media centre, read 2026-12-29): \"If you’d like to film on our trains or at one of our stations, you’ll need to get permission in advance.\"",
    source="https://www.gatwickexpress.com/media-centre",
    publisher="Gatwick Express",
)

add(
    name="c2c railway (London Fenchurch Street): commercial filming outside peak hours, public liability insurance required",
    id="c2c-railway-london-fenchurch-street-filming-insurance-off-peak",
    kind="transit",
    scope="organization",
    country="GB",
    region="England",
    geo="Fenchurch Street railway station",
    rules={"recording":"restricted"},
    summary="c2c, whose trains run to London Fenchurch Street, says that for commercial filming, all filming and photography needs to take place outside peak hours: between 10:00 and 16:00, or between 20:00 and 23:00, Monday to Friday. Filming is usually possible at any time on Saturdays, Sundays and Bank Holidays. Productions need public liability insurance of up to £5m. Platform filming is likely to need a staff escort, which may cost extra, and filming is not normally free.",
    lifecycle_note="Official text (c2c, Commercial filming FAQs, read 2026-12-29): \"Yes, all filming and photography needs to take place outside of peak hours.\" \"We need you to have cover of up to £5m for all productions.\"",
    source="https://www.c2c-online.co.uk/media-centre/commercial-filming/faqs/",
    publisher="c2c",
)

add(
    name="University of East London campus: drones not permitted without express permission",
    id="university-of-east-london-campus-drones-express-permission",
    kind="university",
    scope="venue",
    country="GB",
    region="England",
    geo="University of East London, London",
    rules={"drones":"restricted"},
    summary="The University of East London's campus rules state that the University reserves all rights to its airspace and that the use of drones is not permitted without the express permission of the University.",
    lifecycle_note="Official text (University of East London, Campus Exclusion, read 2026-12-29): \"The University reserves all rights to its airspace and the use of drones is not permitted without the express permission of the University.\"",
    source="https://www.uel.ac.uk/about/governance/campus-exclusion",
    publisher="University of East London",
)

add(
    name="City of London Corporation buildings and properties (Guildhall, Old Bailey, Mansion House): contact Film team before any filming or photography",
    id="city-of-london-corporation-guildhall-old-bailey-mansion-house-filming",
    kind="government",
    scope="organization",
    country="GB",
    region="England",
    geo="Guildhall, London",
    rules={"recording":"restricted"},
    summary="The City of London Corporation says anyone wishing to film on City Corporation private property should contact its Film team first, and that this applies to all filming and photography regardless of crew size. Listed properties include Guildhall and Guildhall Yard, the Old Bailey, Mansion House, Tower Bridge and other City bridges, markets and most parks and gardens in the City. Only small crews can film on City bridges, and there is still an application fee. A successful applicant receives a contract to film that must be returned before filming starts.",
    lifecycle_note="Official text (City of London Corporation, Film and photography permissions, read 2026-12-29): \"If you wish to film on City Corporation private property please contact the Film team in the first instance.\" \"This applies to all filming and photography regardless of crew size.\"",
    source="https://www.cityoflondon.gov.uk/about-us/filming/film-photography-permissions",
    publisher="City of London Corporation",
)

add(
    name="Port of London Authority, tidal River Thames (London): drone notification, permission and separate filming permits",
    id="port-of-london-authority-tidal-thames-drone-operations",
    kind="airspace",
    scope="organization",
    country="GB",
    region="England",
    geo="Tower Bridge, London",
    rules={"drones":"restricted","recording":"restricted"},
    summary="The Port of London Authority (PLA) says drone operators over the tidal Thames must comply with Civil Aviation Authority regulations. The PLA must be notified at least three working days in advance when taking off or landing on a vessel or on the foreshore, and for multi-drone operations or displays regarded as events. Where the PLA has direct authority, permission must be granted before flight, and flights needing PLA permission that involve filming or photography also need a separate filming permit. Drone operators must have the prior written permission of the riverside landowner from whose land they take off and land. Multi-drone operations deemed an event require at least four weeks' notice.",
    lifecycle_note="Official text (Port of London Authority, Drone operations, read 2026-12-29): \"Where the Port of London Authority (PLA) has direct authority under General Directions, Byelaws, or as the landowner, permission must be granted prior to flight.\" \"If your drone flight requires PLA permission and involves filming or photography, you must obtain both flight approval and a separate filming permit.\"",
    source="https://pla.co.uk/drone-operations",
    publisher="Port of London Authority",
)

add(
    name="Mount Sinai Health System (New York City): news media and promotional recording require Public Affairs authorization",
    id="mount-sinai-health-system-new-york-city-media-professional-recording-authorization",
    kind="hospital",
    scope="organization",
    country="US",
    region="New York",
    geo="Mount Sinai Hospital, Manhattan",
    rules={"recording":"restricted"},
    summary="The Icahn School of Medicine at Mount Sinai faculty handbook says no news media or promotional audio or video recording, filming, or still photography may be conducted within the Mount Sinai Health System without authorization and advance arrangement through Public Affairs. Security will prevent any news media or professional photographer or camera crew arriving unexpectedly from entering a Mount Sinai Health System facility. Public Affairs or other designated personnel accompany camera crews, and patients interviewed, recorded, filmed or photographed by the news media must sign authorization forms.",
    lifecycle_note="Official text (Icahn School of Medicine at Mount Sinai, Press Relations, read 2026-12-29): \"No news media or promotional audio or video recording, filming, or still photography may be conducted within the Mount Sinai Health System without authorization and advance arrangement through Public Affairs, which will advise Security of all such arrangements.\"",
    source="https://icahn.mssm.edu/about/faculty-resources/handbook/institutional/press",
    publisher="Icahn School of Medicine at Mount Sinai",
)

add(
    name="Maimonides Medical Center (Brooklyn): patients and visitors restricted from photographing or recording",
    id="maimonides-medical-center-brooklyn-patient-visitor-photography-recording",
    kind="hospital",
    scope="venue",
    country="US",
    region="New York",
    geo="Maimonides Medical Center, Brooklyn",
    rules={"recording":"prohibited"},
    summary="Maimonides Health privacy policy HIPAA-001, revised September 19, 2025, says patients, family members and visitors are not permitted to photograph or record other patients under any circumstance, or Maimonides Health personnel, equipment or facilities, such as the Emergency Department. Photographing themselves or their own family member receiving care is not permitted unless consent is obtained from Maimonides staff. Anyone recording in violation may be asked to stop and, if they refuse, asked to leave.",
    lifecycle_note="Official text (Maimonides Health, HIPAA-001 Privacy Policy, read 2026-12-29): \"Patients, family members, and visitors are not permitted to photograph or record:\" \"Maimonides Health personnel, equipment, or facilities (e.g., Emergency Department)\"",
    source="https://maimo.org/wp-content/uploads/2025/09/HIPAA-001_PRIVACY-POLICY_20250919.pdf",
    publisher="Maimonides Health",
    date="2025-09-19",
)

add(
    name="United Nations Headquarters (New York City): personal photography permitted, video recording not permitted",
    id="united-nations-headquarters-new-york-city-visitor-photography-video-recording",
    kind="government",
    scope="venue",
    country="US",
    region="New York",
    geo="United Nations Headquarters, New York",
    rules={"recording":"restricted"},
    summary="The United Nations visitor FAQ says that on visits to UN Headquarters, personal cameras or camera phones may be used for photography, but video recording is not permitted. Depending on the meetings taking place, a tour guide might indicate that photography is not permitted in certain chambers.",
    lifecycle_note="Official text (United Nations, Visit FAQ, read 2026-12-29): \"Yes. The use of photography (with personal cameras or camera phones) is permitted, but video recording is not.\" \"depending on the meetings taking place, your Tour Guide might indicate that photography is not permitted in certain Chambers.\"",
    source="https://www.un.org/en/visit/faq",
    publisher="United Nations",
)

add(
    name="Roosevelt Island Tram, New York City transit (RIOC): filming only during set weekday hours",
    id="roosevelt-island-tram-new-york-city-filming-weekdays-only",
    kind="transit",
    scope="venue",
    country="US",
    region="New York",
    geo="Roosevelt Island Tramway",
    rules={"recording":"restricted"},
    summary="The Roosevelt Island Operating Corporation says filming on the Roosevelt Island Tramway may be permitted on weekdays only, between 10:30 a.m. and 2:30 p.m. or between 8 p.m. and 6 a.m. It does not permit filming on weekends or during rush hour. RIOC works under the New York State Governor's Office of Motion Picture and Television Development and requires separate filming and photography permits from the Mayor's Office of Film, Theater, and Broadcasting, and it decides whether an exclusive use permit is required.",
    lifecycle_note="Official text (Roosevelt Island Operating Corporation, Filming, read 2026-12-29): \"Filming on the Tram may be permitted on weekdays ONLY between 10:30 a.m. and 2:30 p.m., or between 8 p.m. and 6 a.m.\" 'We do not permit filming on weekends or during \"rush hour\" times.'",
    source="https://www.rioc.ny.gov/community/permits/filming",
    publisher="Roosevelt Island Operating Corporation",
)

add(
    name="U.S. Bankruptcy Court, Brooklyn Bankruptcy Courthouse (New York City): recording, photographing or broadcasting court proceedings prohibited",
    id="brooklyn-bankruptcy-court-recording-photographing-prohibited",
    kind="court",
    scope="venue",
    country="US",
    region="New York",
    geo="Conrad Duberstein",
    rules={"recording":"prohibited"},
    summary="The U.S. Bankruptcy Court for the Eastern District of New York's Brooklyn Wireless Device Policy says recording, photographing or broadcasting court proceedings is prohibited within the Brooklyn Bankruptcy Courthouse. Portable communication devices carried by the general public, including smartphones, audio recorders and wireless still and video cameras, are not allowed into the courthouse and must be checked in at the entrance security desk. Certain groups, including court staff, members of the Bar and law enforcement officers, may bring such devices under conditions.",
    lifecycle_note="The published court policy states it became effective November 26, 2007. Official text (U.S. Bankruptcy Court, Eastern District of New York, Brooklyn Wireless Device Policy, read 2026-12-29): \"Recording, photographing or broadcasting court proceedings is prohibited within the Brooklyn Bankruptcy Courthouse.\"",
    source="https://www.nyeb.uscourts.gov/brooklyn-wireless-device-policy",
    publisher="U.S. Bankruptcy Court, Eastern District of New York",
    date="2007-11-26",
)

add(
    name="Fashion Institute of Technology (New York City): video, photography and audio recording need advance approval, except curriculum-based work",
    id="fashion-institute-of-technology-new-york-city-recording-approval",
    kind="university",
    scope="venue",
    country="US",
    region="New York",
    geo="Fashion Institute of Technology, Manhattan",
    rules={"recording":"restricted"},
    summary="Fashion Institute of Technology policy CR005 covers videography, photography and audio recordings. Employees, students, other college-affiliated individuals and all external parties, including media, must work directly with Communications and External Relations in planning, approving and carrying out recording related to FIT, with the exception of curriculum-based work. Requests must be submitted in advance.",
    lifecycle_note="Official text (Fashion Institute of Technology, Videography, Photography, and Audio Recording Policy CR005, read 2026-12-29): \"Employees and students, other college-affiliated individuals, and all external parties, including media, must work directly with Communications and External Relations (CER) in planning, approving and carrying out Recording related to FIT (with the exception of curriculum-based work).\"",
    source="https://www.fitnyc.edu/about/policies/communications/filming-photography-audio.php",
    publisher="Fashion Institute of Technology, SUNY",
)

add(
    name="Borough of Manhattan Community College (BMCC, New York City): filming location permits, class projects need faculty requests",
    id="borough-of-manhattan-community-college-bmcc-new-york-city-filming-permits",
    kind="university",
    scope="venue",
    country="US",
    region="New York",
    geo="199 Chambers Street, New York",
    rules={"recording":"restricted"},
    summary="Borough of Manhattan Community College says only BMCC student filming projects required by a faculty member for class credit are exempt from requesting a filming location permit. Requests for student class filming are submitted by the professor, and students must obtain permission from the appropriate departments and secure required releases from people on camera. Outdoor space requests go to the Office of Public Affairs. Filming must not be disruptive or create a safety hazard, and filming in restrooms is not allowed.",
    lifecycle_note="Official text (Borough of Manhattan Community College, Student Filming Projects at BMCC, read 2026-12-29): \"Only BMCC student filming projects required by a faculty member for class credit would be exempt from requesting a filming location permit.\" \"Filming in restrooms is not allowed.\"",
    source="https://www.bmcc.cuny.edu/about-bmcc/public-affairs/college-communications-guidelines-and-procedures/student-filming-projects-at-bmcc/",
    publisher="Borough of Manhattan Community College, CUNY",
)

add(
    name="Port Authority Bus Terminal (New York City): extended photography rules for exclusive use or non-handheld equipment",
    id="port-authority-bus-terminal-new-york-city-extended-photography-filming",
    kind="transit",
    scope="venue",
    country="US",
    region="New York",
    geo="Port Authority Bus Terminal, Manhattan",
    rules={"recording":"restricted"},
    summary="The Port Authority Bus Terminal Rules and Regulations say films, video recordings, drawings and other visual depictions are subject to the same prohibitions, restrictions and procedures as photography. Photography must also comply with the Extended Photography Policy and Procedures if it involves exclusive use of any area, exclusion of members of the public or Port Authority personnel or contractors, or use of equipment other than handheld equipment with self-contained power sources.",
    lifecycle_note="Official text (Port Authority of New York and New Jersey, Port Authority Bus Terminal Rules and Regulations, read 2026-12-29): \"The taking or making of films, video recordings, and drawings or other visual depictions are subject to the same prohibitions, restrictions and procedures as are applicable to photography.\" \"Use of equipment other than handheld equipment with self- contained power sources.\"",
    source="https://www.panynj.gov/content/dam/bus-terminals/pabt-rules-and-regulations.pdf",
    publisher="Port Authority of New York and New Jersey",
)
