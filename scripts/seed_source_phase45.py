"""Phase 45 (2026-12-27): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Focus on the thinnest corridor categories: SF Bay Area transit, hospitals and stadiums; London
courthouses/government, transit-adjacent and stadiums; NYC stadiums and arenas.
Every URL was fetched live and read on 2026-12-27. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-27")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- San Francisco Bay Area: transit (3) ----------------

add(
    name="VTA (Santa Clara Valley Transportation Authority) transit: filming, photography and videography on VTA property, license for commercial use",
    id="vta-santa-clara-valley-transportation-authority-filming-photography-license",
    kind="transit", scope="organization", country="US", region="California",
    geo="Santa Clara Valley Transportation Authority, San Jose, California, USA",
    rules={"recording": "restricted"},
    summary=("VTA's policy on permission to film or photograph on VTA property says VTA allows filming, photography and "
             "videography on VTA property, including transit stations, buses and light rail vehicles. A license is required "
             "for individuals or organizations that wish to videotape, film or shoot still photos on VTA property while "
             "engaged in commercial, educational or non-profit activity. Non-commercial, personal use photography and news "
             "media are exempt from the license requirement. No VTA insignia, uniform, vehicle or personnel identified or "
             "identifiable as such may be used or filmed or photographed without the express consent of VTA. VTA may revoke "
             "a license if an emergency arises or the licensee fails to meet its conditions."),
    lifecycle_note=("Official text (VTA, Permission to Film or Photograph on VTA Property, document EA-MR-PL-1000, version 01, "
                    "original date 1/26/2010, read 2026-12-27): 'VTA allows filming, photography, and videography on VTA "
                    "property, including transit stations, buses, and light rail vehicles, however, a license (Attachment 1) is "
                    "required for individuals or organizations that wish to videotape, film, or shoot still photos on VTA "
                    "property while engaged in commercial, educational, or non-profit activity. Non-commercial, personal use "
                    "photography and news media are exempt from the license requirement.'"),
    source="https://www.vta.org/sites/default/files/documents/permission_to_film_vta_property.pdf",
    publisher="Santa Clara Valley Transportation Authority (VTA)",
)

add(
    name="SamTrans (San Mateo County Transit District): film permit required for filming on SamTrans buses, transit centers and Caltrain trains and stations",
    id="samtrans-san-mateo-county-transit-district-film-permit-buses-caltrain",
    kind="transit", scope="organization", country="US", region="California",
    geo="San Mateo County Transit District, San Carlos, California, USA",
    rules={"recording": "restricted"},
    summary=("The SamTrans filming page offers the San Mateo County Transit District's transit centers, SamTrans buses, and "
             "Caltrain trains and stations as filming locations. It asks requesters to complete the SamTrans film request "
             "form and provide contact information. The requester must also provide a Certificate of Insurance and meet the "
             "SamTrans minimum insurance requirements in order to be issued a film permit. Film permits generally take 2 "
             "weeks to process. SamTrans operates buses throughout San Mateo County and into Palo Alto and San Francisco."),
    lifecycle_note=("Official text (SamTrans, Filming, read 2026-12-27): 'The requester also must provide a Certificate of "
                    "Insurance and meet the SamTrans minimum insurance requirements in order to be issued a film permit. Film "
                    "permits generally take 2 weeks to process.'"),
    source="https://www.samtrans.com/filming",
    publisher="San Mateo County Transit District (SamTrans)",
)

add(
    name="SMART (Sonoma-Marin Area Rail Transit): permission required to film videos or photos on SMART property",
    id="smart-sonoma-marin-area-rail-transit-permission-required-filming-photography",
    kind="transit", scope="venue", country="US", region="California",
    geo="Petaluma Downtown station",
    rules={"recording": "restricted"},
    summary=("Sonoma-Marin Area Rail Transit's page on filming and photography on SMART property says filming videos or "
             "photos on SMART property requires permission. Anyone who would like to film videos or photos on SMART property "
             "is asked to contact SMART's Real Estate Department."),
    lifecycle_note=("Official text (Sonoma-Marin Area Rail Transit, Filming and Photography on SMART Property, read "
                    "2026-12-27): 'Filming videos or photos on SMART property requires permission.'"),
    source="https://www.sonomamarintrain.org/node/213",
    publisher="Sonoma-Marin Area Rail Transit District (SMART)",
)

# ---------------- San Francisco Bay Area: hospitals (1) ----------------

add(
    name="Santa Clara Valley Healthcare (Santa Clara Valley Medical Center, O'Connor Hospital, St. Louise Regional Hospital): patient and visitor photography and recording policy",
    id="santa-clara-valley-healthcare-scvmc-oconnor-st-louise-patient-visitor-photography-recording",
    kind="hospital", scope="organization", country="US", region="California",
    geo="Santa Clara Valley Medical Center, San Jose, California, USA",
    rules={"recording": "restricted"},
    summary=("Santa Clara Valley Healthcare Enterprise policy 0188, Patient and Visitor Photography, Video, Digital and Audio "
             "Recording (dated 12/15/2022), says patients and their family members or visitors may not take or use "
             "photography on the SCVMC, OCH and SLRH campuses or in any of their buildings, except with the permission of "
             "both the patient and the workforce member involved. The policy defines photography to include still photos, "
             "video, audio recordings and live video streaming, taken by camera, cell phone or other equipment. Patients, "
             "visitors and workforce members at any Enterprise site are not permitted to take photography of other "
             "individuals or activities in public areas of the Enterprise, or of equipment containing patient information. "
             "Secretly photographing, filming, recording or observing an individual or equipment is prohibited. If a patient, "
             "family member or visitor takes photography in violation of the policy, staff should instruct the individual to "
             "stop, and if permission was not obtained the individual may be asked to destroy or delete the photography."),
    lifecycle_note=("Official text (Santa Clara Valley Healthcare, Enterprise #0188, Patient and Visitor Photography, Video, "
                    "Digital and Audio Recording, dated 12/15/2022, read 2026-12-27): 'Patients and their family members or "
                    "visitors may not take or use Photography on the SCVMC, OCH, and SLRH campuses or in any of their "
                    "buildings, except with the permission of both the patient and the Workforce Member involved.' 'Secretly "
                    "photographing, filming, recording or observing an individual or equipment is prohibited.'"),
    source="http://sccgov.iqm2.com/Citizens/FileOpen.aspx?Type=4&ID=232540",
    publisher="Santa Clara Valley Healthcare, County of Santa Clara",
)

# ---------------- San Francisco Bay Area: stadiums (3) ----------------

add(
    name="California Memorial Stadium (Berkeley): cameras with lenses 6 inches or shorter permitted, video cameras and professional cameras prohibited",
    id="california-memorial-stadium-berkeley-cameras-video-cameras-prohibited",
    kind="stadium", scope="venue", country="US", region="California",
    geo="California Memorial Stadium, Berkeley, California, USA",
    rules={"recording": "restricted"},
    summary=("California Golden Bears Athletics' Football Gameday Policies list permitted and prohibited items inside "
             "California Memorial Stadium. Permitted items include cameras with lenses 6 inches or shorter. Prohibited "
             "items include video cameras, monopods and tripods, professional cameras, sticks and poles, and laser pointers. "
             "A clear bag policy is in effect and all guests are subject to search before being admitted."),
    lifecycle_note=("Official text (California Golden Bears Athletics, Football Gameday Policies, read 2026-12-27): "
                    "'Permitted Items ... Cameras with lenses 6 inches or shorter'. 'Prohibited Items ... Video Cameras, "
                    "Monos / Tripods, Professional Cameras (see policy below)'."),
    source="https://calbears.com/sports/2019/8/12/fan-code-of-conduct",
    publisher="California Golden Bears Athletics, UC Berkeley",
)

add(
    name="Stanford Athletics facilities (Stanford Stadium): video cameras, long lenses, tripods and drones prohibited",
    id="stanford-athletics-facilities-stanford-stadium-video-cameras-long-lenses-drones-prohibited",
    kind="stadium", scope="organization", country="US", region="California",
    geo="Stanford Stadium, Stanford, California, USA",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Stanford Athletics Fan Policies list prohibited items for Stanford Athletics facilities. The list includes "
             "cameras with lenses longer than six inches, poles, selfie sticks, monopods and tripods, remote controlled "
             "devices of any kind (cars, drones), and video cameras. Fans can carry binoculars and/or a camera around the "
             "neck or in the hands without the case. Additional items may be denied without notice, and prohibited items "
             "and facility rules are subject to change during post-season events."),
    lifecycle_note=("Official text (Stanford Athletics, Stanford Athletics Fan Policies, read 2026-12-27), prohibited items: "
                    "'Cameras with lenses longer than six inches' 'Poles, selfie-sticks, monopods and tripods' 'Remote "
                    "controlled devices of any kind (cars, drones)' 'Video Cameras'."),
    source="https://gostanford.com/stanford-athletics-fan-policies",
    publisher="Stanford Athletics, Stanford University",
)

add(
    name="Excite Ballpark (San Jose Giants): hand-held cameras with lenses 9 inches or smaller, tripods need permission",
    id="excite-ballpark-san-jose-giants-cameras-lenses-tripods-permission",
    kind="stadium", scope="venue", country="US", region="California",
    geo="Excite Ballpark, San Jose, California, USA",
    rules={"recording": "restricted"},
    summary=("The San Jose Giants A-Z Guide for Excite Ballpark says guests are welcome to bring still and hand-held video "
             "cameras with lenses 9 inches or smaller, as long as the equipment does not interfere with another guest's "
             "enjoyment of the game. Guests wishing to use equipment that requires a tripod at a fixed position in the "
             "stadium must contact the San Jose Giants staff for permission. Any rebroadcast or reproduction of the game or "
             "the event without the express written consent of the San Jose Giants is prohibited. The ballpark policies list "
             "camera tripods among prohibited items."),
    lifecycle_note=("Official text (San Jose Giants, A-Z Guide, Excite Ballpark, read 2026-12-27): 'Guests are welcome to "
                    "bring still and hand-held video cameras with lenses 9\" or smaller into Excite Ballpark as long as the "
                    "equipment does not interfere with another guest's enjoyment of the game. Guests wishing to use equipment "
                    "that requires the use of a tri-pod at a fixed position in the stadium must contact the San Jose Giants "
                    "staff for permission.'"),
    source="https://www.milb.com/san-jose/ballpark/a-z-guide",
    publisher="San Jose Giants (Minor League Baseball)",
)

# ---------------- London: courts and government (3) ----------------

add(
    name="Royal Courts of Justice (London): photography, live-streaming and filming in the court building strictly prohibited",
    id="royal-courts-of-justice-london-photography-live-streaming-filming-prohibited",
    kind="court", scope="venue", country="GB", region="England",
    geo="Royal Courts of Justice, Strand, London, United Kingdom",
    rules={"recording": "prohibited"},
    summary=("The HM Courts and Tribunals Service leaflet for attending the Royal Courts of Justice (May 2026), linked from "
             "GOV.UK, says photography, live-streaming and filming in the court building is strictly prohibited. Phones must "
             "be silenced or switched off in courtrooms. The leaflet says there are rules on what items can be brought into "
             "court and that prohibited items will be confiscated."),
    lifecycle_note=("Official text (HMCTS, Attending the Royal Courts of Justice leaflet, May 2026, read 2026-12-27): "
                    "'Photography, live-streaming and filming in the court building is strictly prohibited.' 'Phones must be "
                    "silenced or switched off in courtrooms.'"),
    source="https://assets.publishing.service.gov.uk/media/6a16c1df0026f30a6d421d94/HMCTS973_RCJ_Leaflets_-_accessibility_trifold_PRINT_MAY_2026.pdf",
    publisher="HM Courts & Tribunals Service (GOV.UK)",
)

add(
    name="Rolls Building (London): photography, live-streaming and filming in the court building strictly prohibited",
    id="rolls-building-london-courts-photography-live-streaming-filming-prohibited",
    kind="court", scope="venue", country="GB", region="England",
    geo="Rolls Building, London",
    rules={"recording": "prohibited"},
    summary=("The HM Courts and Tribunals Service leaflet for attending the Rolls Building (June 2026), linked from GOV.UK, "
             "says photography, live-streaming and filming in the court building is strictly prohibited. Phones must be "
             "silenced or switched off in courtrooms. The leaflet says bicycles, scooters and e-scooters are not allowed on "
             "the premises."),
    lifecycle_note=("Official text (HMCTS, Attending the Rolls Building leaflet, June 2026, read 2026-12-27): 'Photography, "
                    "live-streaming and filming in the court building is strictly prohibited.' 'Phones must be silenced or "
                    "switched off in courtrooms.'"),
    source="https://assets.publishing.service.gov.uk/media/6a20269e31d692299df80cf5/HMCTS973_Rolls_Leaflets_-_accessibility_trifold_PRINT_June_2026.pdf",
    publisher="HM Courts & Tribunals Service (GOV.UK)",
)

add(
    name="City Hall (Greater London Authority): no photography of security arrangements, no commercial filming without written agreement, covert recording equipment prohibited",
    id="city-hall-greater-london-authority-photography-filming-admissions-policy",
    kind="government", scope="venue", country="GB", region="England",
    geo="City Hall, Kamal Chunchie Way, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("The City Hall admissions policy says no photography or filming of City Hall security and reception "
             "arrangements or equipment is permitted. Using camera or audio-video recording equipment in a way that causes "
             "alarm, distress or harassment of staff or visitors, or interferes with their duties or visit, is prohibited. "
             "No commercial photography or filming at City Hall is permitted without prior written agreement from the "
             "Greater London Authority. The list of items prohibited from being brought into City Hall includes covert "
             "surveillance and recording equipment."),
    lifecycle_note=("Official text (Greater London Authority, City Hall Admissions Policy, read 2026-12-27): 'No photography "
                    "or filming of City Hall security and reception arrangements or equipment is permitted.' 'No commercial "
                    "photography or filming at City Hall is permitted without prior written agreement from the Greater London "
                    "Authority.' Prohibited items include 'Covert surveillance and recording equipment'."),
    source="https://www.london.gov.uk/who-we-are/city-halls-buildings-and-squares/what-you-can-visit-city-hall/city-hall-admissions-policy",
    publisher="Greater London Authority",
)

# ---------------- London: stadium and hospitals (4) ----------------

add(
    name="London Stadium (Queen Elizabeth Olympic Park): tripods and video camera equipment prohibited, drones not permitted over the park except commercial flights",
    id="london-stadium-queen-elizabeth-olympic-park-camera-equipment-and-drones",
    kind="stadium", scope="venue", country="GB", region="England",
    geo="London Stadium, Queen Elizabeth Olympic Park, London, United Kingdom",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The London Stadium Venue Regulations, Summer 2026, list among items that may not be brought into the stadium "
             "any tripods or video camera equipment whatsoever, whether or not for personal use, and any camera or other "
             "photographic or recording device other than for personal use. Mobile phones and other mobile devices are "
             "permitted if used for personal and private use only, and material captured by them may not be published or "
             "made available to third parties, including via social networking sites. The stadium's guest services page says "
             "general use of drones and remote-controlled flying models is not permitted over any area of Queen Elizabeth "
             "Olympic Park, and only commercial drone activity is permitted, requiring a 10-day notice period."),
    lifecycle_note=("Official text (London Stadium Venue Regulations, Summer 2026, read 2026-12-27): 'any tripods or video "
                    "camera equipment whatsoever (whether or not for personal use); and any camera or other type of "
                    "photographic or recording device (of any nature whatsoever and whether capturing still or moving "
                    "pictures) other than for personal use.' London Stadium Guest Services (read 2026-12-27): 'General use of "
                    "drones and remote-controlled flying models is not permitted over any area of Queen Elizabeth Olympic "
                    "Park.'"),
    source="https://www.london-stadium.com/download/987.html",
    publisher="London Stadium 185 Ltd",
)

add(
    name="The Royal Marsden (London): patients may record their own care after telling staff, no recording others without consent or in secret",
    id="royal-marsden-london-recording-filming-and-photography-guidance",
    kind="hospital", scope="venue", country="GB", region="England",
    geo="The Royal Marsden Hospital, Fulham Road, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("The Royal Marsden's page on recording, filming and photography says patients may record (audio or video) their "
             "own consultation or treatment for personal use if they let staff know before they start recording, only record "
             "their own conversation or care, make sure no other patients or visitors are included, and keep the recording "
             "for private, personal use. It is not permitted to film or photograph other patients, visitors or staff without "
             "their consent, to record secretly or live-stream without telling staff, or to capture confidential information "
             "such as screens, paperwork or notes. Patients who want to share recordings or photos publicly are asked to "
             "speak to their clinical team first. The page says the Trust policy is currently under internal review."),
    lifecycle_note=("Official text (The Royal Marsden NHS Foundation Trust, Recording, filming and photography at The Royal "
                    "Marsden, read 2026-12-27): 'Our Trust policy on recording, filming and photography is currently under "
                    "internal review. In the meantime, please follow the guidance below.' 'The following are not permitted: "
                    "filming or photographing other patients, visitors or staff without their consent; recording secretly or "
                    "live-streaming without telling staff'."),
    source="https://www.royalmarsden.nhs.uk/your-care/your-visit/recording-filming-and-photography-royal-marsden",
    publisher="The Royal Marsden NHS Foundation Trust",
)

add(
    name="Whittington Health (London): live broadcasts banned without approval, no filming or photographing people without consent",
    id="whittington-health-london-filming-and-photography-live-broadcast-consent",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="Whittington Hospital, Magdala Avenue, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Whittington Health's filming and photography page says the broadcast of live footage, via platforms such as "
             "Instagram, YouTube, TikTok or FaceTime, is explicitly banned unless formal approval has been obtained in "
             "advance by everyone who may appear in the broadcast. Staff may ask people to stop filming or taking photos if "
             "doing so is causing or could cause distress or a breach of confidentiality, and people who continue may be "
             "asked to leave. Patients and visitors should not film or photograph patients, visitors, members of the public "
             "or staff who have not given consent, should obtain verbal consent from staff before filming or photographing "
             "them, and should not take anyone's photo without permission, including people in the background."),
    lifecycle_note=("Official text (Whittington Health NHS Trust, Filming and Photography, read 2026-12-27): 'The broadcast "
                    "of live footage, via platforms such as Instagram, YouTube, TikTok or FaceTime is explicitly banned, "
                    "unless formal approval has been obtained in advance by everyone who may appear in the broadcast.' 'Do "
                    "not film or photograph patients, visitors, members of the public or members of staff who have not given "
                    "their consent to be filmed or photographed.'"),
    source="https://www.whittington.nhs.uk/default.asp?c=48495",
    publisher="Whittington Health NHS Trust",
)

add(
    name="Evelina London Children's Hospital: photography and filming not allowed in some areas, permission of communications team required",
    id="evelina-london-childrens-hospital-filming-and-photography",
    kind="hospital", scope="venue", country="GB", region="England",
    geo="Evelina London Children's Hospital",
    rules={"recording": "restricted"},
    summary=("Evelina London's filming and photography page says that, to protect the confidentiality of patients, "
             "photography and filming is not allowed in some areas, such as accident and emergency. Anyone found filming or "
             "photographing without the permission of the communications team will be asked to leave immediately, and "
             "footage and photographs may be confiscated. The hospital charges for filming or photography requests for "
             "commercial gain, but says it is currently unable to facilitate any commercial filming. Film crews and "
             "photographers must have a member of staff with them at all times, and no patients or staff should be filmed "
             "without proper consent."),
    lifecycle_note=("Official text (Evelina London, Filming and photography, read 2026-12-27): 'We have a duty to protect the "
                    "confidentiality of our patients, so photography and filming is not allowed in some areas, such as "
                    "accident and emergency.' 'Anyone found filming or photographing without the permission of our "
                    "communications team will be asked to leave immediately and footage and photographs may be confiscated.' "
                    "'However, we are currently unable to facilitate any commercial filming.'"),
    source="https://www.evelinalondon.nhs.uk/about-us/news-events/filming-photography.aspx",
    publisher="Evelina London Children's Hospital, Guy's and St Thomas' NHS Foundation Trust",
)

# ---------------- London: parks and drone zones (5) ----------------

add(
    name="Ealing Council parks (London): drone flying at the park ranger's discretion, no flying in Gunnersbury Park, Hanwell Zoo or nature conservation areas",
    id="ealing-council-london-parks-drones-ranger-discretion",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Ealing, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("Ealing Council's page on drones in parks says permission to fly a drone is at the park ranger's discretion. No "
             "flying is allowed in Gunnersbury Park, Hanwell Zoo, or in nature conservation areas. Anyone asking for "
             "permission to fly in a park is asked to contact the parks team with the park name and date of the flight. If "
             "permitted to fly, the drone code must be followed. To film in the parks, the council directs people to the "
             "West London Film Office."),
    lifecycle_note=("Official text (Ealing Council, Drones in parks, Park rules and bylaws, read 2026-12-27): 'Permission to "
                    "fly a drone is at the park ranger's discretion. No flying is allowed in Gunnersbury Park, Hanwell Zoo, "
                    "or in nature conservation areas'."),
    source="https://www.ealing.gov.uk/info/201132/parks_and_open_spaces/643/park_rules_and_bylaws/5",
    publisher="Ealing Council",
)

add(
    name="Hillingdon Council (London): zero tolerance for recreational drones in council parks and open spaces without consent",
    id="hillingdon-council-london-drone-policy-parks-open-spaces-zero-tolerance",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Hillingdon, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("Hillingdon Council's drone policy takes a total airspace approach to unauthorised drone activity in parks, open "
             "spaces and other land owned by the council. The council notes that about 74% of the borough's airspace is "
             "covered by national drone no-fly zones around airfields, including Heathrow Airport, RAF Northolt and Denham "
             "Aerodrome. The policy sets zero tolerance for any recreational drone use in council parks and open spaces "
             "outside flight restricted zones without consent; those using drones are liable to an on-the-spot fine of 100 "
             "pounds and, if it is not paid, a 1,000 pound penalty. Drones are prohibited for any filming on council land "
             "unless in a highly exceptional case, and commercial use of drones on council land is prohibited unless it "
             "relates to essential public or industrial safety use. Local model flying clubs may use council land only with "
             "the council's consent and any airport permissions required."),
    lifecycle_note=("Official text (Hillingdon Council, Drone policy, read 2026-12-27): 'Zero tolerance for any recreational "
                    "drone or SUA use in council parks and open spaces outside flight restricted zones without consent. Those "
                    "using drones are liable to an on-the-spot fine of \u00a3100, and in the event of a failure to pay, a "
                    "\u00a31,000 penalty.'"),
    source="https://pre.hillingdon.gov.uk/environment/drones",
    publisher="Hillingdon Council",
)

add(
    name="Tower Hamlets parks (London): taking off, flying or landing power-driven model aircraft, including drones, not permitted",
    id="tower-hamlets-london-parks-rules-drones-model-aircraft-not-permitted",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Tower Hamlets, London, United Kingdom",
    rules={"drones": "prohibited"},
    summary=("Tower Hamlets Council's parks rules apply to all parks and open spaces managed by the council. Under model "
             "aircraft, the rules say taking off, controlling the flight, or landing of any power-driven model aircraft is "
             "not permitted, and that this includes drones."),
    lifecycle_note=("Official text (Tower Hamlets Council, Parks rules, read 2026-12-27): 'Taking off, controlling the "
                    "flight, or landing of any power-driven model aircrafts is not permitted. This includes drones.'"),
    source="https://www.towerhamlets.gov.uk/lgnl/leisure_and_culture/parks_and_open_spaces/Parks-rules.aspx",
    publisher="Tower Hamlets Council",
)

add(
    name="Wandsworth (London): no on-street drone filming, drone filming permission only in three Battersea Park areas",
    id="wandsworth-london-drone-filming-guidelines-battersea-park",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Wandsworth, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("The Wandsworth Film Office drone filming guidelines say Wandsworth Highways do not permit on-street drone "
             "filming in the borough of Wandsworth. Filming permission may be given if the flight path is within three areas "
             "of Battersea Park: the British Genius Site, the All Weather Pitches and the Fountains. All locations are "
             "subject to availability and must be policed by Parks Police. If filming is agreed, CAA permission must be "
             "sought in advance, drones may only be piloted by professional pilots holding a CAA drone pilot licence, drones "
             "may not overfly the boundary of any park or open space, and flights are limited to 400 ft. Productions may fly "
             "drones over private land in the borough with the land owner's permission and a CAA licence."),
    lifecycle_note=("Official text (Wandsworth Film Office, Drone Filming Guidelines, read 2026-12-27): 'NB - Wandsworth "
                    "Highways do not permit on street drone filming in the borough of Wandsworth.' 'Filming permission may be "
                    "given if the flight path is within these 3 areas of Battersea Park; The British Genius Site, All Weather "
                    "Pitches, The Fountains'."),
    source="https://enablelc.org/wp-content/uploads/2025/03/Drone-Filming-Guidelines-1.pdf",
    publisher="Wandsworth Film Office (Enable Leisure and Culture)",
)

add(
    name="Richmond upon Thames (London): Public Spaces Protection Order 2026, no power-driven model aircraft or drones on council public land without written consent",
    id="richmond-upon-thames-london-pspo-2026-drones-power-driven-model-aircraft",
    kind="local_government", scope="jurisdiction", country="GB", region="England",
    geo="London Borough of Richmond upon Thames, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("The London Borough of Richmond upon Thames Public Spaces Protection Order 2026 (Anti-Social Behaviour), made "
             "under the Anti-social Behaviour, Crime and Policing Act 2014, says in Article 13 that no person shall, without "
             "express prior written consent, cause any power-driven model aircraft to take off or otherwise be released for "
             "flight, control the flight of such an aircraft in the restricted area, or land in the restricted area without "
             "reasonable excuse. Model aircraft means any small unmanned aircraft used for sporting, recreational or any "
             "other purposes, of any mass, and power-driven includes aircraft driven by electric motors. For Article 13 the "
             "restricted area is all open public land owned, adopted or managed by the council, including roads, footpaths, "
             "pavements, alleyways, towpaths, grass verges, and parks and open spaces including wooded areas. The order was "
             "extended from 21 September 2026 for a period of 3 years."),
    lifecycle_note=("Official text (London Borough of Richmond upon Thames Public Spaces Protection Order 2026, read "
                    "2026-12-27): 'The Order was further extended from 21 September 2026 for a period of 3 years.' Article "
                    "13(2): 'No person shall, without express prior written consent, cause any power-driven model aircraft "
                    "to: (a) take off or otherwise be released for flight or control the flight of such an aircraft in the "
                    "restricted area; or (b) land in the restricted area without reasonable excuse'. The end date of "
                    "2029-09-21 is counted as 3 years from 21 September 2026."),
    source="https://www.richmond.gov.uk/media/qi3dysx1/pspo_anti_social_behaviour_order_2026.pdf",
    publisher="London Borough of Richmond upon Thames",
    temporary=True, effective_from="2017-10-16", expires="2029-09-21",
)

add(
    name="Queen Elizabeth Olympic Park (London): recreational drones not allowed, commercial drone flights only under an LLDC permit",
    id="queen-elizabeth-olympic-park-london-drone-use-policy-2026",
    kind="park", scope="venue", country="GB", region="England",
    geo="Queen Elizabeth Olympic Park, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("The London Legacy Development Corporation's 2026 Policy on the Use of Unmanned Aircraft Systems (Drones) says "
             "the LLDC only processes commercial drone flights and recreational drone use is not permitted at Queen "
             "Elizabeth Olympic Park. Commercial or media operators may only use drones for aerial work at events or filming "
             "run under an LLDC permit, with written permission from the LLDC. Sub-250 g drones require an Operator ID, "
             "flight plans, public and aviation liability insurance of at least 5 million pounds, and risk assessments and "
             "method statements; drones of 250 g or more also require a Flyer ID and a PDRA01 operational authorisation. "
             "Applications are assessed case by case."),
    lifecycle_note=("Official text (London Legacy Development Corporation, Policy on the Use of Unmanned Aircraft Systems "
                    "('Drones'), 2026, read 2026-12-27): 'The LLDC only process commercial drone flights and recreational "
                    "drone use is not permitted at Queen Elizabeth Olympic Park'. 'Recreational use of a UAS/drone is not "
                    "allowed at the QEOP.'"),
    source="https://www.queenelizabetholympicpark.co.uk/sites/default/files/attachments/QEOP%20Drone%20Use%20Policy%202026.pdf",
    publisher="London Legacy Development Corporation",
)

# ---------------- New York City: stadiums and arenas (2) ----------------

add(
    name="UBS Arena (Belmont Park, Elmont): professional camera equipment, audio/video recording devices and drones prohibited",
    id="ubs-arena-belmont-park-elmont-professional-cameras-recording-devices-drones-prohibited",
    kind="stadium", scope="venue", country="US", region="New York",
    geo="UBS Arena",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("UBS Arena's bag policy and prohibited items page lists professional camera equipment (for example detachable "
             "lenses, lenses greater than 3 inches, external flash, monopods, bipods and tripods), audio/video recording "
             "devices, selfie sticks and poles, and drones among prohibited items. Backpacks of all sizes are prohibited, "
             "and bags larger than 12 by 12 by 6 inches are not allowed. UBS Arena management reserves the right to prohibit "
             "other items."),
    lifecycle_note=("Official text (UBS Arena, Bag Policy & Prohibited Items, read 2026-12-27), prohibited items include: "
                    "'Professional camera equipment (e.g., detachable lens; lens greater than 3\"; external flash; monopods; "
                    "bipods; tripods; etc.)' 'Audio/video recording devices' 'Drones'."),
    source="https://ubsarena.com/bag-policy-prohibited-items/",
    publisher="UBS Arena",
)

add(
    name="USTA Billie Jean King National Tennis Center and Arthur Ashe Stadium (US Open, Queens): video cameras and recording devices, tripods and drones prohibited",
    id="usta-billie-jean-king-national-tennis-center-us-open-cameras-recording-drones-prohibited",
    kind="stadium", scope="venue", country="US", region="New York",
    geo="USTA Billie Jean King National Tennis Center",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The official US Open prohibited items list for the USTA Billie Jean King National Tennis Center says video "
             "cameras or recording devices may not be brought into the facility, with an exception for cell phones and SLR "
             "cameras with lenses up to and not exceeding 300 mm that have video or recording capabilities. Monopods, "
             "bipods, tripods or other professional camera equipment are prohibited. Drones (unmanned aircraft systems), "
             "drone controllers, or model or miniature aircraft are prohibited, as are selfie sticks or other telescopic "
             "devices. The list also prohibits transmitting devices or any device used for recording or transmitting scoring "
             "data or other statistical information for commercial purposes."),
    lifecycle_note=("Official text (US Open, Bag Policy & Prohibited Items, official site of the 2027 US Open Tennis "
                    "Championships, read 2026-12-27): 'Video cameras or recording devices (Exception: cell phones and SLR "
                    "cameras, with lenses up to and not exceeding 300mm, with video or recording capabilities), and "
                    "mono/bipods/tripods or other professional camera equipment.' 'Drones (UAS-Unmanned Aircraft Systems), "
                    "drone controllers, or model/miniature aircraft.'"),
    source="https://www.usopen.org/en_US/visit/prohibited_items.html",
    publisher="United States Tennis Association (USTA)",
)
