"""Phase 41 (2026-12-24): Sprint Batch #3, Tier 2 hardware cities.
35 official entries: Phoenix (10), Austin (6), Dallas-Fort Worth (6), Miami (6), Tokyo (7).
Every URL was fetched live (HTTP 200) and read on 2026-12-24. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-24")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- Phoenix (10) ----------------

add(
    name="Musical Instrument Museum (Phoenix): gallery photography and Music Theater recording rules",
    id="musical-instrument-museum-phoenix-photography-and-recording-rules",
    kind="museum", scope="venue", country="US", region="Arizona",
    geo="Musical Instrument Museum, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The Musical Instrument Museum allows photography for personal use in the galleries unless otherwise indicated, "
             "but flash photography is not allowed. Its FAQ adds that tripods, selfie sticks and other stabilizing equipment "
             "are not allowed, and that professional, commercial or editorial shoots require prior approval from MIM. In the "
             "MIM Music Theater, audio and video recording are prohibited unless guests are notified otherwise, and photography "
             "is at the discretion of the performers but is often permitted with the flash off."),
    lifecycle_note=("Official text (Musical Instrument Museum, Museum Policies, read 2026-12-24): 'Photography is permitted for "
                    "personal use in the galleries unless otherwise indicated, but flash photography is not allowed.' 'Audio and "
                    "video recording in the theater are prohibited unless guests are notified otherwise.'"),
    source="https://mim.org/museum-policies/",
    publisher="Musical Instrument Museum",
)

add(
    name="Taliesin West (Scottsdale): visitor photography and commercial filming rules",
    id="taliesin-west-scottsdale-photography-and-videography-rules",
    kind="heritage", scope="venue", country="US", region="Arizona",
    geo="Taliesin West, Scottsdale, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The Frank Lloyd Wright Foundation encourages visitors to photograph Taliesin West for personal enjoyment, and "
             "visitors on a guided tour may take photos without a tripod in all exterior and interior spaces unless otherwise "
             "stated. Visitor photos may not be published, sold, reproduced, distributed or otherwise commercially exploited. "
             "Private portrait shoots for families, weddings and graduations must be arranged at least four weeks ahead with the "
             "Events Department, and commercial, advertising or corporate photography and videography requires an access permit "
             "and a signed agreement."),
    lifecycle_note=("Official text (Frank Lloyd Wright Foundation, Photography and Videography at Taliesin and Taliesin West, read "
                    "2026-12-24): 'Visitors may take non-tripod photos of the property while on tour with a Taliesin and Taliesin "
                    "West guide. Photography is permitted in all exterior and interior spaces unless otherwise stated.' 'Photographs "
                    "may not be published, sold, reproduced, distributed, or otherwise commercially exploited.'"),
    source="https://franklloydwright.org/photography-and-videography-at-taliesin-and-taliesin-west/",
    publisher="Frank Lloyd Wright Foundation",
)

add(
    name="Arizona Science Center (Phoenix): photography and videography guidelines",
    id="arizona-science-center-phoenix-photography-and-videography-guidelines",
    kind="museum", scope="venue", country="US", region="Arizona",
    geo="Arizona Science Center, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("Arizona Science Center says personal use photography is allowed outside the building as long as shoots do not block "
             "walkways, entrances or exits, do not interfere with programs, exhibits or other guests, and follow staff instructions, "
             "with no outfit changes in public spaces. Commercial photography, professional photo shoots, advertising or promotional "
             "content, or photography for compensation, require prior approval, and the Center directs applicants to the City of "
             "Phoenix Film Office permit. The page covers shoots outside the building and does not state a rule for photography "
             "inside the exhibits."),
    lifecycle_note=("Official text (Arizona Science Center, Photography and Videography, read 2026-12-24): 'Personal use photography "
                    "is allowed outside Arizona Science Center pending the following guidelines'. 'Commercial photography, "
                    "professional photo shoots, advertising, promotional content, or photography conducted for compensation require "
                    "prior approval and may be subject to additional requirements.'"),
    source="https://www.azscience.org/visit/event-spaces-rentals/photography-and-videography/",
    publisher="Arizona Science Center",
)

add(
    name="Superior Court of Arizona in Maricopa County courthouses: filming in empty courtrooms and facilities",
    id="maricopa-county-superior-court-phoenix-filming-empty-courtrooms",
    kind="court", scope="organization", country="US", region="Arizona",
    geo="Maricopa County Superior Court",
    rules={"recording": "restricted"},
    summary=("The Judicial Branch of Arizona in Maricopa County says courtrooms and related interior court space in any Maricopa "
             "County courthouse or justice court, including jury rooms and hallways, are meant for judicial proceedings, and using "
             "them as a backdrop for a news story, promotion, broadcast or advertisement is normally contrary to that purpose. "
             "Requests to use empty courtrooms and adjacent areas must be submitted in writing to the Media Relations Department, "
             "and the appropriate judicial officer then approves or rejects the request in writing."),
    lifecycle_note=("Official text (Judicial Branch of Arizona in Maricopa County, Media Guidelines, Policy on Use of Empty "
                    "Courtrooms and Facilities, read 2026-12-24): 'Requests for use of empty courtrooms and areas immediately "
                    "adjacent thereto, including jury rooms and hallways, shall be submitted in writing to the Media Relations "
                    "Department Office.'"),
    source="https://superiorcourt.maricopa.gov/about/communications-office/media-guidelines/",
    publisher="Judicial Branch of Arizona in Maricopa County",
)

add(
    name="Scottsdale parks and preserve: where flying drones is not allowed",
    id="scottsdale-parks-and-preserve-drone-rules",
    kind="park", scope="organization", country="US", region="Arizona",
    geo="Scottsdale City Hall, Scottsdale, Arizona, United States",
    rules={"drones": "restricted"},
    summary=("The City of Scottsdale says drones are welcome in most Scottsdale parks, but flying drones is not allowed at Mescal "
             "Park, Stonegate Park, WestWorld, McCormick-Stillman Railroad Park, Pinnacle Peak Park, the McDowell Sonoran Preserve "
             "(per Ordinance 4276) and the Cactus, Chaparral, Eldorado and McDowell Mountain Ranch aquatic centers. Near Scottsdale "
             "Airport, airport rules prohibit flying model aircraft or drones within two miles of the airport if it would create a "
             "hazard to aircraft operations, and the city says all drones must use LAANC for airspace authorizations."),
    lifecycle_note=("Official text (City of Scottsdale, Flying Drones Safely, last updated Oct 7, 2024, read 2026-12-24): 'Drones are "
                    "welcome in most Scottsdale parks, however there are some rules you should be aware of before you fly. Flying "
                    "drones is not allowed in the following areas: Mescal Park, Stonegate Park, WestWorld, McCormick-Stillman "
                    "Railroad Park, Pinnacle Peak Park, McDowell Sonoran Preserve (per Ord. 4276)'."),
    source="https://www.scottsdaleaz.gov/scottsdale-airport/flying-drones-safely",
    publisher="City of Scottsdale",
)

add(
    name="City of Scottsdale public property: commercial filming permit",
    id="city-of-scottsdale-commercial-filming-permit",
    kind="local_government", scope="jurisdiction", country="US", region="Arizona",
    geo="Scottsdale, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The City of Scottsdale requires a film permit for the commercial use of any public street, road, alley or "
             "right-of-way, while no permit is required for filming on private property or for news gathering. Requests for photo "
             "shoots, commercials, television, feature films or other productions that use the right-of-way need a permit and a "
             "certificate of insurance naming the City as additional insured. City facilities such as City Parks, the McDowell "
             "Sonoran Preserve, the Civic Center and Scottsdale Airport handle their own film permit process, and the city says it "
             "does not issue permits for drone footage, though drones may be used to film if FAA guidelines are followed."),
    lifecycle_note=("Official text (City of Scottsdale, Filming in Scottsdale, last updated Jul 15, 2026, read 2026-12-24): 'A film "
                    "permit is required for the commercial use of any public street, road, alley, or right-of-way.' 'Although the "
                    "city does not issue permits for drone footage, you may use drones to film if you follow these outlined "
                    "guidelines.'"),
    source="https://www.scottsdaleaz.gov/codes-and-ordinances/film-permit",
    publisher="City of Scottsdale",
)

add(
    name="City of Tempe parks and preserves: hobbyist drone takeoff and landing restrictions",
    id="city-of-tempe-parks-hobbyist-drone-restrictions",
    kind="park", scope="jurisdiction", country="US", region="Arizona",
    geo="Tempe, Arizona, United States",
    rules={"drones": "restricted"},
    summary=("The City of Tempe says recreational drone flying in Tempe is subject to FAA restrictions and needs prior "
             "authorization because the city is inside airport controlled (Class B) airspace. Under Ordinance O2017.36, adopted "
             "June 15, 2017, hobbyist drone takeoffs and landings are prohibited in Tempe Beach Park, the Tempe section of Papago "
             "Park, Rio Salado Park and city preserves."),
    lifecycle_note=("Official text (City of Tempe, Hobbyist Drone Use in Tempe, read 2026-12-24): 'The amendment prohibits takeoffs "
                    "and landings with UAVs in Tempe Beach Park, Papago Park (Tempe section), Rio Salado Park, and city preserves.' "
                    "'Prior authorization is needed because the city is located inside airport controlled (Class B) airspace.'"),
    source="https://www.tempe.gov/government/aviation/hobbyist-drones",
    publisher="City of Tempe",
)

add(
    name="City of Mesa parks: drones allowed only in designated retention basins",
    id="city-of-mesa-parks-drone-designated-areas",
    kind="park", scope="jurisdiction", country="US", region="Arizona",
    geo="Mesa, Arizona, United States",
    rules={"drones": "restricted"},
    summary=("City of Mesa park rules prohibit operating drones, helicopters, airplanes or any other remote-controlled device in "
             "City parks, except in designated areas: Basin 114 for drones, helicopters and other rotor-powered aircraft only, and "
             "Basins 115 and 116 for electric-powered fixed wing aircraft and gliders only. The designated areas are first-come, "
             "first-served with no reservations, operators must follow FAA and AMA safety rules and pilot from the bottom of the "
             "basin, and spectators must stay outside the flight areas. The rules cite Mesa City Code Chapter X, Section 6-10-4(N)."),
    lifecycle_note=("Official text (City of Mesa, Park Rules, read 2026-12-24): 'The operation of drones, helicopters, airplanes, or "
                    "any other remote-controlled device is prohibited, except in the following non-exclusive designated areas: Basin "
                    "114 (drones, helicopters, and other rotor-powered aircraft only)'."),
    source="https://www.mesaaz.gov/Activities-Culture/Parks-Recreation-and-Community-Facilities/Park-Rules",
    publisher="City of Mesa",
)

add(
    name="Arizona State University campuses: commercial filming and photography approval",
    id="arizona-state-university-commercial-filming-and-photography-approval",
    kind="university", scope="organization", country="US", region="Arizona",
    geo="Arizona State University, Tempe, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("Arizona State University says individuals may take photographs, film video and record written and spoken statements "
             "on any campus for personal, noncommercial use without permission, but such recordings may not be broadcast or used "
             "for commercial purposes, and private recordings may be prohibited in certain locations or at select events. Filming "
             "on campus, which includes photo, video, livestreaming and recorded statements, requires advance approval by ASU for "
             "people not affiliated with the university, outside organizations, news organizations, and students filming for class "
             "projects, and applications must be submitted at least 15 business days before the filming date."),
    lifecycle_note=("Official text (Arizona State University, Commercial filming and photography on campus, read 2026-12-24): "
                    "'Individuals may take photographs, film video on any campus, and record written and spoken statements for "
                    "personal, noncommercial use without permission from ASU. However, such recordings may not be broadcast or used "
                    "for commercial purposes.' 'Submit your application to film on campus at least 15 business days prior to your "
                    "requested filming date.'"),
    source="https://brandguide.asu.edu/requests/approvals/commercial-filming-photography",
    publisher="Arizona State University",
)

add(
    name="The Phoenix Theatre Company: photography and recording during performances",
    id="phoenix-theatre-company-photography-and-recording-during-performances",
    kind="venue", scope="venue", country="US", region="Arizona",
    geo="1825 N Central Ave, Phoenix, AZ",
    rules={"recording": "prohibited"},
    summary=("The Phoenix Theatre Company's patron code of conduct says photography, video recording and audio recording are "
             "prohibited unless expressly permitted. Patrons are also asked to refrain from texting, phone calls or using lighted "
             "screens during performances, and to step out to the lobby if they need to use an electronic device."),
    lifecycle_note=("Official text (The Phoenix Theatre Company, Patron Code of Conduct, read 2026-12-24): 'Photography, video "
                    "recording, and audio recording are prohibited unless expressly permitted.'"),
    source="https://phoenixtheatre.com/plan-your-visit/patron-code-of-conduct/",
    publisher="The Phoenix Theatre Company",
)

# ---------------- Austin (6) ----------------

add(
    name="Travis County Civil and Family Courts (Austin): recording and photographing court proceedings",
    id="travis-county-civil-and-family-courts-austin-recording-and-photographing",
    kind="court", scope="venue", country="US", region="Texas",
    geo="Travis County Civil and Family Courts Facility",
    rules={"recording": "restricted", "ai_capture": "restricted"},
    summary=("The Travis County Local Rules of Civil Procedure and Rules of Decorum, effective November 1, 2026, say the recording, "
             "broadcasting or photographing of any person, object or proceeding inside the courtroom is not permitted unless "
             "previously authorized by the court. Anyone who violates this rule may be punished by contempt and removed from the "
             "Civil and Family Courts Facility. The rules define recording, broadcasting or photographing to include any visual, "
             "audio or transcription recording by any equipment or means, including any artificial intelligence program."),
    lifecycle_note=("Official text (Travis County, Local Rules of Civil Procedure and Rules of Decorum, effective November 1, 2026, "
                    "read 2026-12-24): 'The recording, broadcasting, or photographing of any person, object, or proceeding inside "
                    "the courtroom is not permitted unless previously authorized by the court.' 'Recording, Broadcasting, or "
                    "Photographing means any visual, audio, or transcription recording, broadcasting, or photographing by any "
                    "equipment, any means, and any individual or entity, including any Artificial Intelligence program.'"),
    source="https://www.traviscountytx.gov/images/courts/Docs/20261028-10232026_Local_Rules_of_Civil_Procedure_and_Rules_of_Decorum_-_Effective_11012026.pdf",
    publisher="Travis County District Courts",
    date="2026-11-01",
    effective_from="2026-11-01",
)

add(
    name="Moody Center (Austin): professional cameras and recording equipment prohibited",
    id="moody-center-austin-cameras-and-recording-equipment-prohibited",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Moody Center, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Moody Center's arena guidelines list professional cameras, detachable lenses or external flash units, and recording "
             "equipment for audio, image or video recording, aside from smartphones, among the items prohibited for use, possession "
             "or display at the arena. Laptops and tablets are also prohibited."),
    lifecycle_note=("Official text (Moody Center, Arena Guidelines, Prohibited Items, read 2026-12-24): 'Professional Cameras, "
                    "detachable lenses or external flash units, or recording equipment (aside from smartphones) for audio, image, or "
                    "video recording purposes'."),
    source="https://moodycenteratx.com/arena-guidelines/",
    publisher="Moody Center",
)

add(
    name="Austin Public Library: filming and professional photography requests",
    id="austin-public-library-filming-and-professional-photography-requests",
    kind="venue", scope="organization", country="US", region="Texas",
    geo="Austin Central Library, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Austin Public Library asks anyone who wants to use the library as a filming or photography location to submit a "
             "request at least 14 calendar days ahead, and filming and photography must not interfere with the public's regular use "
             "of the facility. Professional photography sessions require a $73 fee, where professional means being paid or taking "
             "images for promotional purposes, and includes posed sessions with props or equipment such as tripods and lights. "
             "Insurance is required, and anyone without an approved application or badge may be asked to stop production."),
    lifecycle_note=("Official text (Austin Public Library, Film and Photography, read 2026-12-24): 'Requests must be submitted at "
                    "least 14 calendar days prior to the film/photo date.' 'Professional photography sessions require a $73.00 fee.' "
                    "'Anyone without an approved application or badge may be asked to stop production and return with the proper "
                    "documentation.'"),
    source="https://library.austintexas.gov/node/1734949",
    publisher="Austin Public Library",
)

add(
    name="Zilker Botanical Garden (Austin): photography session fee and commercial filming permits",
    id="zilker-botanical-garden-austin-photography-session-fee-and-filming-permits",
    kind="park", scope="venue", country="US", region="Texas",
    geo="Zilker Botanical Garden, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Zilker Botanical Garden, run by Austin Parks and Recreation, says photography sessions are allowed and charge a $50 "
             "photography session fee, with no advance scheduling required; the fee is paid when buying tickets. Filming permits "
             "are required for commercial filming. The garden has no dressing room space, and restrooms may not be used for that "
             "purpose."),
    lifecycle_note=("Official text (Austin Parks and Recreation, Zilker Botanical Garden, read 2026-12-24): 'Photography Session fee "
                    "$50. Photography sessions are allowed. No advance scheduling is required; please pay the photography permit "
                    "when you purchase your tickets.' 'Filming permits are required for commercial filming.'"),
    source="https://www.austintexas.gov/parks/locations/zilker-botanical-garden",
    publisher="City of Austin, Austin Parks and Recreation",
)

add(
    name="Austin-Bergstrom International Airport (AUS): commercial photography, filming and videotaping rules",
    id="austin-bergstrom-international-airport-commercial-filming-rules",
    kind="airport", scope="venue", country="US", region="Texas",
    geo="Austin-Bergstrom International Airport, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The City of Austin Department of Aviation's rules for photography, filming and videotaping at Austin-Bergstrom "
             "International Airport set guidelines for requests to take still or motion pictures or video for commercial use, "
             "public exhibition, publication or display, or to film motion pictures, television programs or commercials on airport "
             "property. The rules do not apply to pictures or video taken by airport users for personal non-commercial purposes, "
             "or by the press covering newsworthy events. The airport's business page says the AUS commercial filming program and "
             "application process is suspended until further notice because of high daily passenger volumes."),
    lifecycle_note=("Official text (City of Austin Department of Aviation, Rules: Photography, Filming, and Videotaping at Airport, "
                    "read 2026-12-24): 'These rules are not applicable to taking of still or motion pictures or video taping (a) by "
                    "Airport Users for personal non-commercial purposes, or (b) by the press or news media in covering newsworthy "
                    "events at the Airport.' Airport page (flyaustin.com, Doing Business at AUS): 'the AUS commercial filming program "
                    "and application process is suspended until further notice.'"),
    source="https://austin.widen.net/content/dvfnjy3xrg/original/PhotoFilmRules-(002).pdf?download=true",
    publisher="City of Austin Department of Aviation",
)

add(
    name="Austin Convention Center: drone and UAV operations at events",
    id="austin-convention-center-drone-and-uav-operations-at-events",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Austin Convention Center, Austin, Texas, United States",
    rules={"drones": "restricted"},
    summary=("The Austin Convention Center operational policy says all events with drone or unmanned aerial vehicle (UAV) "
             "operations require written approval and compliance with current policies, and directs clients to contact their event "
             "coordinator for more information."),
    lifecycle_note=("Official text (Austin Convention Center, Operational Policy 2024-2025, Section 19, read 2026-12-24): "
                    "'Drones/UAV - All events with Drones and unmanned aerial vehicles (UAV) operations require written approval and "
                    "compliance with current policies.'"),
    source="https://assets.austinconventioncenter.com/2024/ACC-Operational-Policy-2024-2025.pdf",
    publisher="Austin Convention Center Department",
)

# ---------------- Dallas-Fort Worth (6) ----------------

add(
    name="Dallas Love Field Airport: commercial filming and photography activity permit",
    id="dallas-love-field-airport-commercial-filming-and-photography-permit",
    kind="airport", scope="venue", country="US", region="Texas",
    geo="Dallas Love Field, Dallas, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Dallas Love Field Airport asks anyone planning commercial filming or photography, or in-terminal activations, to "
             "complete the airport's activity permit application and email it to the airport's activity permits office. The airport "
             "notes that many tenants operating at the airport do not fall under the City of Dallas Department of Aviation, so "
             "media or business inquiries specific to those organizations go to their own spokespeople."),
    lifecycle_note=("Official text (Dallas Love Field Airport, Special Activities and Filming, read 2026-12-24): 'For commercial "
                    "filming/photography or for in-terminal activations, please complete the activity permit application linked "
                    "below and email the completed application to AVIActivityPermits@dallas.gov.'"),
    source="https://www.dallas-lovefield.com/business-info/special-activities-and-filming",
    publisher="City of Dallas, Dallas Love Field Airport",
)

add(
    name="Fort Worth Botanic Garden: photography passes, drones and commercial photography",
    id="fort-worth-botanic-garden-photography-passes-and-drones",
    kind="park", scope="venue", country="US", region="Texas",
    geo="Fort Worth Botanic Garden, Fort Worth, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Fort Worth Botanic Garden welcomes casual photos for personal use, and asks those visitors not to bring tripods, "
             "additional outfits or other equipment and to stay on designated pathways. Using the garden as a backdrop for "
             "portraits such as bridal, engagement or family photos requires a $30 photography fee per two hours plus admission. "
             "Photos or video for commercial use cost $2,500 per day and need management approval, professional photography is not "
             "permitted in the Rainforest Conservatory, and drones or any other form of UAV are not permitted in the garden."),
    lifecycle_note=("Official text (Fort Worth Botanic Garden, Photography, read 2026-12-24): 'We welcome guests to take casual "
                    "photos for their personal use'. 'Photos or Video for Commercial Use $2,500 for eight hours'. 'Drones or any "
                    "other form of UAV are not permitted in the Garden.'"),
    source="https://fwbg.org/plan-a-visit/photography/",
    publisher="Fort Worth Botanic Garden",
)

add(
    name="Nasher Sculpture Center (Dallas): photoshoots, influencer content and drones",
    id="nasher-sculpture-center-dallas-photoshoots-and-drones",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Nasher Sculpture Center, Dallas, Texas, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("The Nasher Sculpture Center treats commercial and personal photography and filming that involves costumes, formal "
             "wear, outfit changes or anything larger than hand-held equipment as a photoshoot that needs an appointment through "
             "Private Events, and charges fees for portrait, commercial and filming sessions. No social media influencer may "
             "photograph, film or create content at the Nasher without express permission from the Nasher social media staff. "
             "Drones may not be used for photography or filming without a written permission agreement from Nasher staff, and "
             "selfie sticks are not allowed."),
    lifecycle_note=("Official text (Nasher Sculpture Center, Photography and Filming, read 2026-12-24): 'No social media influencer "
                    "is permitted to photograph, film or otherwise create content at the Nasher Sculpture Center without express "
                    "permission from the Nasher social media staff.' 'The use of drones for photography or filming is not permitted "
                    "without a written permission agreement from Nasher staff.' 'We do not allow the use of selfie sticks.'"),
    source="https://www.nashersculpturecenter.org/reserve-venue/photography-filming",
    publisher="Nasher Sculpture Center",
)

add(
    name="AT&T Stadium (Arlington): camera restrictions and drone prohibition",
    id="att-stadium-arlington-camera-restrictions-and-drone-prohibition",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="AT&T Stadium, Arlington, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("AT&T Stadium's A to Z guide says compact still cameras are permitted inside as long as their use does not interfere "
             "with the event or other guests, while video cameras, tripods, monopods, selfie sticks and cameras with a lens longer "
             "than 3 inches are prohibited. The use of unmanned and remote controlled aircraft systems such as drones at AT&T "
             "Stadium, including its surrounding parking areas, is prohibited."),
    lifecycle_note=("Official text (AT&T Stadium, A-Z Guide, read 2026-12-24): 'Compact Cameras (still only) are permitted inside "
                    "AT&T Stadium as long as their use does not interfere with the event or other guests' enjoyment of the event. "
                    "Video Cameras, tripods, monopods, selfie-sticks and cameras with a lens longer than 3 inches (detachable or "
                    "non-detachable) are prohibited inside AT&T Stadium.' 'Use of unmanned and remote controlled aircraft systems "
                    "(e.g., drones) at AT&T Stadium, including its surrounding parking areas, is prohibited.'"),
    source="https://attstadium.com/stadium-info/a-to-z-guide/",
    publisher="AT&T Stadium (Dallas Cowboys)",
)

add(
    name="Modern Art Museum of Fort Worth: visitor photography, portraits and commercial shoots",
    id="modern-art-museum-of-fort-worth-photography-policies",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Modern Art Museum of Fort Worth, Fort Worth, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Modern Art Museum of Fort Worth encourages personal photography in most exhibitions and its permanent "
             "collection, but does not allow disruptive photography, tripods, camera extension devices, special equipment or flash, "
             "and artworks marked on the label or at the exhibition entrance may not be photographed. Posed portrait photography, "
             "personal or professional, is not allowed in the galleries or inside the museum, while pre-approved non-commercial "
             "portrait photography is allowed outside on the grounds during non-operating hours. Commercial-use photography of any "
             "kind requires special approval, must take place on a Monday when the museum is closed, and needs insurance and a "
             "request at least 21 days ahead."),
    lifecycle_note=("Official text (Modern Art Museum of Fort Worth, Photography Policies and Information, read 2026-12-24): 'We "
                    "encourage personal photography in most exhibitions and in our permanent collection.' 'We also do not allow "
                    "tripods, camera extension devices, special equipment, and/or flash photography.' 'Commercial-use photography "
                    "of any kind requires special approval'."),
    source="https://www.themodern.org/photography-policies-and-information",
    publisher="Modern Art Museum of Fort Worth",
)

add(
    name="Globe Life Field (Arlington): prohibited camera equipment and drones",
    id="globe-life-field-arlington-camera-equipment-and-drones-prohibited",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="Globe Life Field, Arlington, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Texas Rangers' Globe Life Field ballpark guide lists camera lenses longer than 8 inches, camera bags or cases, "
             "tripods, monopods and selfie sticks, and drones or other unmanned and remote-controlled aircraft systems among the "
             "items not allowed into the ballpark. Photography or video recording is not allowed in the First Aid rooms."),
    lifecycle_note=("Official text (Texas Rangers, Globe Life Field Policies and Procedures, read 2026-12-24), prohibited items "
                    "include: 'Camera Lenses longer than 8 inches', 'Tripods, monopods, and selfie sticks', 'Drones or other "
                    "unmanned and remote-controlled aircraft systems.' 'Photography or video recording is not allowed in the First "
                    "Aid rooms.'"),
    source="https://www.mlb.com/rangers/ballpark/guide",
    publisher="Texas Rangers (Globe Life Field)",
)

# ---------------- Miami (6) ----------------

add(
    name="PortMiami: commercial filming and photography permit requirements",
    id="portmiami-commercial-filming-and-photography-permit",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Port of Miami",
    rules={"recording": "restricted"},
    summary=("PortMiami is owned and operated by Miami-Dade County, which requires a permit for all commercial filming, still "
             "photography and educational films on county property there. Proposed shoots must fill out a PortMiami Request to Film "
             "form, a site visit with port personnel, Port Security and Miami-Dade Police is required at least 48 hours before "
             "production, no filming is allowed during high volume travel times or holidays, and approval can take up to 14 days. "
             "Shoots in the cargo area or near gantry cranes must be submitted at least five business days ahead."),
    lifecycle_note=("Official text (Miami-Dade County Office of Film and Entertainment, PortMiami Permit Requirements, read "
                    "2026-12-24): 'The County requires a permit for all commercial filming, still photography, educational films, "
                    "etc., utilizing County property.' 'No filming is allowed during high volume travel times or holidays.' 'Please "
                    "note that it may take up to 14 days to receive approval to film at PortMiami.'"),
    source="https://www.filmiami.org/permits_PortMiami.asp",
    publisher="Miami-Dade County Office of Film and Entertainment (PortMiami)",
)

add(
    name="Miami-Dade Transit (Metrorail, Metromover and Metrobus): filming and photography permit rules",
    id="miami-dade-transit-metrorail-filming-and-photography-permit-rules",
    kind="transit", scope="organization", country="US", region="Florida",
    geo="Government Center station, Miami, Florida, United States",
    rules={"recording": "restricted"},
    summary=("The Miami-Dade County Office of Film and Entertainment says all film or photography permit requests for Department "
             "of Transportation and Public Works property, including Metrorail, Metromover and Metrobus, must start and end with "
             "that office. Requests must be presented to the Federal Government through the county for approval, which can take up "
             "to 30 days, and the department charges a $300 transit fee for filming and a $140 transit fee for still photography on "
             "its property, including buses, trains, transit parking garages and lots, and the plaza on the east side of Government "
             "Center."),
    lifecycle_note=("Official text (Miami-Dade County Office of Film and Entertainment, Regulations for Filming or Photographing on "
                    "Miami-Dade County Transit Property, read 2026-12-24): 'All film or photography permit requests for Miami-Dade "
                    "County Department of Transit and Public Works (DTPW) property including the MetroRail, MetroMover or MetroBus, "
                    "must start and end with the Miami-Dade County Office of Film & Entertainment.' 'DTPW is now required to "
                    "administer a $300.00 Transit fee for filming and a $140.00 Transit fee for still photography on all DTPW "
                    "property.'"),
    source="https://www.filmiami.org/transit_regulations.asp",
    publisher="Miami-Dade County Office of Film and Entertainment",
)

add(
    name="Perez Art Museum Miami (PAMM): visitor photography and video rules",
    id="perez-art-museum-miami-visitor-photography-and-video-rules",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="Perez Art Museum Miami, Miami, Florida, United States",
    rules={"recording": "restricted"},
    summary=("Perez Art Museum Miami permits still photography and videography without flash, including cellphone cameras, for "
             "personal, non-commercial use only, unless otherwise noted, and photos and videos taken at PAMM cannot be sold, "
             "published or otherwise commercially exploited. Hand-held personal or professional cameras are allowed in the "
             "galleries for personal use as long as only the camera is brought in; large camera bags, tripods, camera extension "
             "poles and multiple lenses are not permitted. Commercial photography and videography must be pre-arranged through the "
             "museum."),
    lifecycle_note=("Official text (Perez Art Museum Miami, Visitor Policies, Cameras, read 2026-12-24): 'Still photography and "
                    "videography, without the use of flash, including use of cellphone cameras, is permitted at PAMM for personal, "
                    "non-commercial use only, unless otherwise noted.' 'No large camera bags, tripods, camera extension poles, "
                    "multiple lenses, or other camera equipment that would lend to an impression of commercial use are permitted.'"),
    source="https://www.pamm.org/en/visitor-policies/",
    publisher="Perez Art Museum Miami",
)

add(
    name="Miami Dade College campuses: unmanned aircraft systems (drone) policy",
    id="miami-dade-college-unmanned-aircraft-systems-drone-policy",
    kind="university", scope="organization", country="US", region="Florida",
    geo="Miami Dade College Wolfson Campus",
    rules={"drones": "restricted"},
    summary=("Miami Dade College policy says specific authorization to operate a drone or other unmanned aircraft system on or "
             "above any College property must be granted by the appropriate Campus President or designee and Risk Management "
             "before the operation is permitted, and operators must provide proof of FAA approval and a certificate of insurance "
             "of at least $1,000,000 per occurrence. Drones may not be used to monitor, photograph or record leased residential "
             "apartments or the insides or playground area of campus daycare facilities."),
    lifecycle_note=("Official text (Miami Dade College, Policy on Unmanned Aircraft Systems Operation, read 2026-12-24): 'Specific "
                    "authorization to operate a UAS on or above any College property, must be granted by the appropriate Campus "
                    "President or designee, and Risk Management before such operation is permitted.'"),
    source="https://www.mdc.edu/policy/Chapter5/05-V-50.pdf",
    publisher="Miami Dade College",
)

add(
    name="Zoo Miami: personal photography and commercial filming permits",
    id="zoo-miami-personal-photography-and-commercial-filming-permits",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Zoo Miami, Miami, Florida, United States",
    rules={"recording": "restricted"},
    summary=("Zoo Miami's FAQ says no permits are required for taking pictures for personal, non-promotional use, and visitors "
             "only need to purchase admission. Permission for filming or a professional photo shoot that will be used for "
             "promotional or commercial use is arranged through the Zoo Miami Foundation, which explains the permits, insurance, "
             "waivers and costs needed."),
    lifecycle_note=("Official text (Zoo Miami, FAQ, read 2026-12-24): 'If taking pictures for your own personal non-promotional "
                    "use, no permits are required. You will only have to purchase admission. To get permission to film or have a "
                    "professional photo shoot that will be used for promotional/commercial use at Zoo Miami, please contact Zoo "
                    "Miami Foundation's Director of Marketing'."),
    source="https://www.zoomiami.org/faq",
    publisher="Zoo Miami (Miami-Dade County)",
)

add(
    name="Lowe Art Museum (University of Miami): gallery photography and video rules",
    id="lowe-art-museum-university-of-miami-gallery-photography-rules",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="Lowe Art Museum, Coral Gables, Florida, United States",
    rules={"recording": "restricted"},
    summary=("The Lowe Art Museum at the University of Miami says gallery visitors may take non-flash photographs for personal "
             "enjoyment, while photography for commercial use, wedding photography and formal distribution are prohibited. Where "
             "permitted, photography and video are subject to the same conditions, and videography and the use of monopods, tripods "
             "and selfie sticks are not permitted. Professional photo shoots and press or educational requests go through the "
             "museum's Communications and Marketing office."),
    lifecycle_note=("Official text (Lowe Art Museum, Know Before You Go, read 2026-12-24): 'Gallery visitors may take non-flash "
                    "photographs for personal enjoyment in service to their museum experience. Photography made for commercial use, "
                    "wedding photography, and formal distribution are prohibited.' 'Videography, and the use of monopods, tripods "
                    "and selfie-sticks are not permitted.'"),
    source="https://www.lowe.miami.edu/visit-about/know-before-you-go/index.html",
    publisher="Lowe Art Museum, University of Miami",
)

# ---------------- Tokyo (7) ----------------

add(
    name="JR East stations and trains: photography and recording manners",
    id="jr-east-stations-and-trains-photography-and-recording-manners",
    kind="transit", scope="organization", country="JP", region="Tokyo",
    geo="Tokyo Station, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("JR East asks people not to photograph or record other passengers or staff without permission in its facilities and "
             "trains, not to lean out past platform gates, platform doors or tactile paving to shoot, not to stop or leave luggage "
             "on tactile paving, and not to use tripods, stepladders or step stools on platforms. It also asks people not to use "
             "flash or lighting to photograph moving trains, not to make loud noise while shooting, and not to enter tracks or "
             "restricted areas, which can be punished under the Railway Business Act. Staff may restrict photography for safety, "
             "and JR East may stop particularly malicious shooting and take legal action."),
    lifecycle_note=("Official text (JR East, Request regarding recording and photography manners in our facilities, read "
                    "2026-12-24): JR East asks passengers to refrain from photographing or recording other customers or staff "
                    "without permission in its facilities and trains, from using tripods or stepladders on platforms, and from using "
                    "flash or lighting to photograph trains in operation. '特に悪質と判断される際には、撮影・録音行為を中止いただき、法的措置をとらせていただく場合もございます。'"),
    source="https://www.jreast.co.jp/en/picture_manners/",
    publisher="East Japan Railway Company (JR East)",
)

add(
    name="Mori Art Museum (Roppongi Hills, Tokyo): gallery photography rules",
    id="mori-art-museum-roppongi-tokyo-gallery-photography-rules",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Mori Art Museum",
    rules={"recording": "restricted"},
    summary=("Mori Art Museum says photography is not usually permitted in its galleries, although photo spots may be available "
             "at some exhibitions, and asks visitors to check announcements on the museum website or sign panels at the gallery "
             "entrance. Its gallery rules list unauthorized photo shooting and video filming among the things visitors must not "
             "do. At Tokyo City View on the 52nd floor, tripods and monopods are prohibited."),
    lifecycle_note=("Official text (Mori Art Museum, FAQ, read 2026-12-24): 'Photography is not usually permitted in the galleries, "
                    "however photo spots may be available at some exhibitions. Please check for announcements on the Museum website "
                    "/ sign panels at the gallery entrance.' Gallery rules: 'No unauthorized photo shooting and video filming.'"),
    source="https://www.mori.art.museum/en/info/faq/index.html",
    publisher="Mori Art Museum",
)

add(
    name="The National Art Center, Tokyo: photography of exhibited works, tripods and drones",
    id="national-art-center-tokyo-photography-tripods-and-drones",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="National Art Center Tokyo",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The National Art Center, Tokyo says photographing the exhibited works is generally prohibited because of contracts "
             "between lenders, artists and the Center, and photography with tripods, monopods or drones, inside or outside the "
             "building, is also prohibited. Photography and video recording for commercial purposes are prohibited, while "
             "photography is permitted for private use only."),
    lifecycle_note=("Official text (The National Art Center, Tokyo, FAQ, read 2026-12-24): 'Photographing the exhibited works is "
                    "generally prohibited due to the contract between lenders, artist and the NACT. Furthermore, photography with "
                    "tripods, monopods, or drones, inside or outside the NACT is also prohibited.' 'Photography and video recording "
                    "for commercial purposes, whether by an individual or an organization, are prohibited. Photography is permitted "
                    "for private use only'."),
    source="https://www.nact.jp/english/information/qa/",
    publisher="The National Art Center, Tokyo",
)

add(
    name="Sumida Hokusai Museum (Tokyo): areas where photography is permitted",
    id="sumida-hokusai-museum-tokyo-photography-permitted-areas",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Sumida Hokusai Museum, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("The Sumida Hokusai Museum permits photography only in the B1F and 1F entrance (excluding the Museum Shop), the 3F "
             "and 4F observation lounges, and the 4F Education Room 'Discover Hokusai'. In the Education Room, items marked with a "
             "no photography sign cannot be photographed, photography without flash is otherwise permitted, and video recording is "
             "not allowed. Monopods, tripods, selfie sticks and external lighting are prohibited throughout the museum."),
    lifecycle_note=("Official text (Sumida Hokusai Museum, Requests to Visitors, read 2026-12-24): 'Photography is permitted only "
                    "in the following areas: B1F, 1F Entrance (excluding the Museum Shop), 3F/4F Observation Lounges, and the 4F "
                    "Education Room.' 'The use of monopods, tripods, selfie sticks, and external lighting is prohibited throughout "
                    "the museum.'"),
    source="https://hokusai-museum.jp/modules/Page/pages/view/111?lang=en",
    publisher="Sumida Hokusai Museum",
)

add(
    name="Tokyo Photographic Art Museum: photography, video and recording in exhibition rooms",
    id="tokyo-photographic-art-museum-exhibition-room-photography-rules",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo Photographic Art Museum",
    rules={"recording": "restricted"},
    summary=("The Tokyo Photographic Art Museum asks visitors to refrain from taking photos or videos, copying artworks or making "
             "recordings in the exhibition rooms and the first floor hall, noting that this may differ by exhibition and will be "
             "posted at the venue. Visitors are asked to use pencils for writing in the exhibition rooms to protect the works."),
    lifecycle_note=("Official text (Tokyo Photographic Art Museum, Requests when viewing, read 2026-12-24): "
                    "'展示室内および1階ホールでの写真・動画撮影、模写や録音はご遠慮ください（展覧会により異なる場合は、会場に表示します）。' "
                    "(Please refrain from photo and video shooting, copying and recording in the exhibition rooms and the 1st floor "
                    "hall; if this differs by exhibition, it will be indicated at the venue.)"),
    source="https://topmuseum.jp/notice/",
    publisher="Tokyo Photographic Art Museum",
)

add(
    name="Shibuya City parks (Tokyo): permission for commercial photography and filming",
    id="shibuya-city-parks-tokyo-commercial-filming-permission",
    kind="park", scope="organization", country="JP", region="Tokyo",
    geo="Shibuya City Office, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("Shibuya City says that using city parks for photography as a business requires prior permission under Article 11 of "
             "the Shibuya City Urban Park Ordinance. Commercial filming is not permitted in some parks, including Ebisu Shinbashi "
             "Park, Uguisu Park, Harajuku 1-chome Park and Udagawa Park, and is limited on certain days or in certain areas in "
             "others. Permitted filming hours run from 9:00 to 20:00, each permit is limited to 3 hours, applications are accepted "
             "from one month to 5 days before the date, and the fee is 46,125 yen per hour."),
    lifecycle_note=("Official text (Shibuya City, Filming in city parks, updated April 1, 2025, read 2026-12-24): "
                    "'生業としての撮影で区立公園を使用する場合は、渋谷区都市公園条例第11条の規定により、事前に許可を受けることが必要です。' "
                    "(Using city parks for photography as a business requires prior permission under Article 11 of the Shibuya City "
                    "Urban Park Ordinance.)"),
    source="https://www.city.shibuya.tokyo.jp/jigyosha/shuzai/satsuei/park_siyo.html",
    publisher="Shibuya City",
)

add(
    name="Kyu-Furukawa Gardens (Tokyo): photography rules and seasonal limits on tripods",
    id="kyu-furukawa-gardens-tokyo-photography-rules",
    kind="park", scope="venue", country="JP", region="Tokyo",
    geo="Kyu-Furukawa Gardens, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("Kyu-Furukawa Gardens says ordinary snapshots are fine, but cosplay or prop photography is not allowed anywhere in "
             "the garden, and model photo sessions with several photographers for one subject are not allowed at any time of year "
             "because the paths are narrow. Commercial photography and photography for commercial use must be declared in advance "
             "so the garden can decide whether to allow it. In 2026, commercial photography, photography using tripods, monopods or "
             "selfie sticks, and sketching are prohibited on weekends and holidays in March and April and from September 1 to "
             "December 10."),
    lifecycle_note=("Official text (Tokyo Metropolitan Park Association, Kyu-Furukawa Gardens, updated April 13, 2026, read "
                    "2026-12-24): '普通のスナップ写真は特に問題ございません。' (Ordinary snapshots are not a problem.) 'ただし、コスプレや小道具を使用しての撮影は、"
                    "バラ園・日本庭園問わずお断りしております。' (Photography using cosplay or props is refused in both the rose garden and the "
                    "Japanese garden.)"),
    source="https://www.tokyo-park.or.jp/park/kyu-furukawa/news/2025/2026.html",
    publisher="Tokyo Metropolitan Park Association (Kyu-Furukawa Gardens)",
)
