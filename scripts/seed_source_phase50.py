"""Phase 50 (2027-01-01): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Every URL was fetched live and read on 2027-01-01. Summaries say only what the official source says."""

E = []


def add(**kw):
    kw.setdefault("retrieved", "2027-01-01")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)


def entry(region, slug, name, kind, scope, geo, rules, summary, source, publisher, title, quotes):
    country = "GB" if region == "England" else "US"
    note = "Official text (" + publisher + ", " + title + ", read 2027-01-01): " + " ".join('"' + q + '"' for q in quotes)
    add(name=name, id=slug, kind=kind, scope=scope, country=country, region=region, geo=geo,
        rules=rules, summary=summary, lifecycle_note=note, source=source, publisher=publisher)


R = {"recording": "restricted"}
D = {"drones": "restricted"}
DP = {"drones": "prohibited"}
CA, NY, EN = "California", "New York", "England"

# San Francisco Bay Area
entry(CA, "napa-county-superior-court-smart-glasses-recording",
 "Superior Court of California, County of Napa: audio and video recording, including with smart glasses, forbidden in courthouses unless authorized",
 "court", "multi_site", "Napa County, California",
 {"recording": "restricted", "camera_glasses": "restricted"},
 "Under Napa County Superior Court Local Rule 2.15, revised effective 1 January 2027, audio and video recording and transmission are permitted only inside a courtroom and only when authorized by the presiding judicial officer. Recording or transmitting by any means, including mobile phones and smart glasses, is forbidden elsewhere in any courthouse, including lobbies, common areas, entrances and exits, unless the Presiding Judge authorizes it in writing. Sworn law enforcement personnel acting within the course and scope of their duties are exempt.",
 "https://www.napa.courts.ca.gov/system/files/general/rem-final-local-rules-eff-jan-1-2027.pdf",
 "Superior Court of California, County of Napa", "Local Rules, effective January 1, 2027",
 ["Audio and video recording and transmission is permitted only inside a courtroom, and only when authorized by the judicial officer presiding in that courtroom.",
  "Audio and video recording and transmission by any means (to include mobile phones, smart glasses, and other devices) is forbidden anywhere else within any courthouse (including all lobbies, common areas, entrances, and exits), unless authorized in writing by the Presiding Judge."])

entry(CA, "contra-costa-county-superior-court-filming-photography-recording",
 "Superior Court of California, County of Contra Costa: no filming, photography or electronic recording in courthouses except as permitted",
 "court", "multi_site", "Bray Courthouse, Martinez, California", R,
 "Contra Costa County Superior Court Local Rule 1.20 does not permit filming, photography or electronic recording in its courthouses except as permitted consistent with California Rules of Court, Rule 1.150 and the local rule. Violations may lead to termination of media coverage, removal of equipment, contempt proceedings or monetary sanctions. Under Rule 1.21, requests for video, still photography or audio coverage must be submitted to the assigned judicial officer on Judicial Council Form MC-500.",
 "https://contracosta.courts.ca.gov/system/files/general/january-2027-local-rules-final.pdf",
 "Superior Court of California, County of Contra Costa", "Local Rules Effective January 1, 2027",
 ["No filming, photography or electronic recording is permitted in the courthouses except as permitted in the courthouse or the courtroom consistent with California Rules of Court, Rule 1.150 and this Local Court Rule.",
  "Requests for any type of video, still photography, or audio coverage, including pool cameras, must be made in compliance with California Rules of Court, Rule 1.150(e)(1)"])


entry(CA, "fremont-ca-city-parks-drones-prohibited",
 "City of Fremont, California parks and recreation areas: launching, landing or operating a drone prohibited except for emergency landings",
 "park", "jurisdiction", "Fremont, Alameda County, California", DP,
 "Fremont Municipal Code section 12.20.060(y) prohibits launching, landing or operating a drone within any public park or recreation area of the city. Emergency landings are excepted, and the drone owner or operator must show the community services director that a real emergency justified the landing.",
 "https://www.codepublishing.com/CA/Fremont/html/Fremont12/Fremont1220.html",
 "City of Fremont", "Fremont Municipal Code, Chapter 12.20",
 ["Within the limits of any public park or recreation area of the city of Fremont, no person shall:",
  "(y) Launch, land, or operate a drone within any park or recreation area. This subsection shall not apply to an emergency landing by a drone within any park or recreation area."])

entry(CA, "eugene-oneill-national-historic-site-danville-drones-prohibited",
 "Eugene O'Neill National Historic Site (Danville, California): unmanned aircraft prohibited unless approved by the Superintendent",
 "park", "venue", "Danville, Contra Costa County, California", DP,
 "The National Park Service prohibits launching, landing or operating an unmanned aircraft from or on its lands and waters within Eugene O'Neill National Historic Site, unless the Superintendent approves in writing.",
 "https://www.nps.gov/euon/learn/management/lawsandpolicies.htm",
 "U.S. National Park Service", "Laws & Policies, Eugene O'Neill National Historic Site",
 ["The launching, landing or operating or an unmanned aircraft from or on lands and waters administered by the National Park Service within the boundaries of Eugene O’Neill National Historic Site is prohibited except as approved in writing by the Superintendent."])

entry(CA, "john-muir-national-historic-site-martinez-drones-filming",
 "John Muir National Historic Site (Martinez, California): drones prohibited and filming or photography permits required in listed cases",
 "park", "venue", "John Muir National Historic Site, Martinez, California",
 {"drones": "prohibited", "recording": "restricted"},
 "The National Park Service prohibits launching, landing or operating an unmanned aircraft from or on its lands and waters within John Muir National Historic Site unless the Superintendent approves in writing. Filming, still photography and audio recording require a permit, subject to listed exceptions, when they take place in closed areas, require exclusive use of a site, involve more staging equipment than handheld equipment such as a tripod, or involve more than eight individuals.",
 "https://www.nps.gov/jomu/learn/management/lawsandpolicies.htm",
 "U.S. National Park Service", "Laws & Policies, John Muir National Historic Site",
 ["Launching, landing, or operating an unmanned aircraft from or on lands and waters administered by the National Park Service within the boundaries of John Muir NHS is prohibited except as approved in writing by the Superintendent.",
  "Filming, still photography, and audio recording activity may require a permit, consistent with 54 U.S.C. 100905."])

entry(CA, "oakland-seaport-port-of-oakland-drones-written-permission",
 "Oakland Seaport (Port of Oakland): drone and aircraft takeoff and landing require prior written permission",
 "park", "multi_site", "Port of Oakland, 530 Water Street, Oakland, California", D,
 "Port of Oakland Tariff 2-A, as published by the Oakland Seaport, says no person may land or take off with an aircraft, model aircraft or civil unmanned aircraft system in the Port Area, including water areas, without prior written permission from the Port's Director of Maritime or a designee. Careless or reckless operation and dropping objects from a small unmanned aircraft are also prohibited.",
 "https://www.oaklandseaport.com/resources/drone-uas",
 "Port of Oakland", "Oakland Seaport, Drone - UAS",
 ["No person shall land or take off in any aircraft (including without limitation helicopters, seaplanes, and ultralight vehicles) nor land or takeoff any model aircraft or civil unmanned aircraft system (UAS), as those terms are defined in Public Law 112-95, Sections 331 (9) and 336, and 14 CFR Part 107, in the Port Area (including water areas) without having obtained prior written permission from the Port’s Director of Maritime or designee",
  "No person shall operate a model aircraft or UAS in the Port Area in a careless or reckless manner that may endanger the life or property of another or allow an object to be dropped from a small UAS."])

entry(CA, "berkeley-ca-shared-e-scooters-sidewalk-riding-prohibited",
 "City of Berkeley, California: shared e-scooter riding on sidewalks prohibited",
 "jurisdiction", "jurisdiction", "Berkeley, Alameda County, California", {"robots": "prohibited"},
 "The City of Berkeley's rules for riding and parking shared bikes and scooters say e-scooters must follow the rules of the road and that sidewalk riding is prohibited at all times. Parked devices must leave the sidewalk clear. This is an e-scooter rule; the page does not set a delivery-robot rule.",
 "https://berkeleyca.gov/city-services/getting-around/shared-bikes-and-scooters",
 "City of Berkeley", "Shared Bikes and Scooters",
 ["E-scooters must follow the rules of the road.", "Sidewalk riding is prohibited at all times."])

entry(CA, "san-francisco-sfmta-electric-scooters-sidewalk-riding-illegal",
 "San Francisco (SFMTA): riding an electric scooter on the sidewalk is illegal",
 "jurisdiction", "jurisdiction", "San Francisco, California, USA", {"robots": "prohibited"},
 "The San Francisco Municipal Transportation Agency says it is illegal to ride an electric scooter on the sidewalk in San Francisco. Its 2023 scooter safety campaign, covering permitted shared scooters and privately operated scooters, also says riding over 15 miles per hour is illegal. This is an electric scooter rule; the page does not set a delivery-robot rule.",
 "https://www.sfmta.com/scooter-safety-campaign-2023",
 "San Francisco Municipal Transportation Agency", "Scooter Safety Campaign 2023",
 ["Sidewalk riding has been a major concern for pedestrians in San Francisco, and it's illegal to ride an electric scooter on the sidewalk.",
  "riding over 15 miles per hour is illegal"])

# London
entry(EN, "fulham-fc-craven-cottage-london-drones-cameras-prohibited",
 "Fulham FC, Craven Cottage stadium (London): unauthorised drones and professional cameras and recording devices prohibited",
 "stadium", "venue", "Craven Cottage, Fulham, London",
 {"drones": "prohibited", "recording": "restricted"},
 "Fulham FC's matchday list of prohibited items at Craven Cottage includes unauthorised fliers and drones, and large bodied cameras, professional cameras and recording devices, which applies to cameras with interchangeable lenses.",
 "https://www.fulhamfc.com/visit/matchday-at-the-cottage",
 "Fulham FC", "Matchday at the Cottage",
 ["Unauthorised fliers & drones",
  "Large bodied cameras, Professional cameras & recording devices (this applies to cameras that have interchangeable lenses)"])

entry(EN, "brentford-fc-gtech-community-stadium-london-drones-prohibited",
 "Brentford FC, Gtech Community Stadium (London): drones must not be brought into the ground",
 "stadium", "venue", "Gtech Community Stadium, Brentford, London", DP,
 "Brentford FC's ground regulations list drones among the items that must not be brought within the ground. Anyone in possession of such items is refused entry.",
 "https://www.brentfordfc.com/en/policies-and-regulations",
 "Brentford FC", "Policies and Regulations, ground regulations",
 ["must not be brought within the Ground - knives, Illegal Substances, fireworks, smoke canisters, air-horns, flares, weapons, dangerous or hazardous items, laser devices, bottles, glass vessels, cans, poles, drones and any article that might be used as a weapon and/or compromise public safety. Any person in possession of such items will be refused entry to the Ground."])

entry(EN, "charlton-athletic-the-valley-london-drones-prohibited",
 "Charlton Athletic, The Valley stadium (London): drones must not be brought into the ground",
 "stadium", "venue", "The Valley, Charlton, London", DP,
 "Charlton Athletic's ground regulations list drones among the items that must not be brought within the ground. Anyone in possession of such items is refused entry.",
 "https://www.cafc.co.uk/policies/ground-regulations",
 "Charlton Athletic Football Club", "Ground Regulations",
 ["must not be brought within the Ground - knives, Illegal Substances, fireworks, smoke canisters, air-horns, flares, weapons, dangerous or hazardous items, laser devices, bottles, glass vessels, cans, poles, drones and any article that might be used as a weapon and/or compromise public safety. Any person in possession of such items will be refused entry to the Ground."])

entry(EN, "nelft-nhs-foundation-trust-london-media-filming-requests",
 "NELFT NHS Foundation Trust (North East London): media filming on Trust premises must be requested and is considered individually",
 "hospital", "multi_site", "Goodmayes Hospital, Ilford, London", R,
 "NELFT NHS Foundation Trust asks anyone who wants to film on any of its premises to call or email a request with details of the production. The Trust considers all proposals individually.",
 "https://www.nelft.nhs.uk/filming-at-nelft/",
 "NELFT NHS Foundation Trust", "Media filming at NELFT",
 ["We consider all proposals on an individual basis and will try to accommodate proposals where possible.",
  "If you want to film on any of the Trust's premises please call us or email your request"])

entry(EN, "croydon-health-services-nhs-london-photography-recording-consent",
 "Croydon Health Services NHS Trust, Croydon University Hospital (London): photographs and recordings must not capture other people without explicit consent",
 "hospital", "venue", "Croydon University Hospital, London", R,
 "Croydon Health Services NHS Trust says photographs and recordings made on the hospital site should not capture other patients, visitors or staff without their explicit consent. If staff believe inappropriate images or recordings were made without consent, the Trust may ask to check devices and ask for deletion.",
 "https://www.croydonhealthservices.nhs.uk/your-stay-at-hospital/",
 "Croydon Health Services NHS Trust", "Your stay at hospital",
 ["Photographs and recordings made on the hospital site should not capture other patients, visitors or staff, unless you have their explicit consent."])

entry(EN, "raf-northolt-london-drone-flight-restriction-zone",
 "RAF Northolt (London): drone flights in the flight restriction zone require a request with 21 working days notice",
 "airport", "venue", "RAF Northolt, London", D,
 "RAF Northolt requires a request, with a minimum of 21 working days notice, for any drone flight within the RAF Northolt Flight Restriction Zone. A permit covers a single drone flight on a specific date and time unless otherwise stated, and operators must have valid liability insurance.",
 "https://www.raf.mod.uk/our-organisation/stations/raf-northolt/flying-info/",
 "Royal Air Force", "Flying Info, RAF Northolt",
 ["A minimum 21 working days notice is required via this form . The request is to be submitted for any drone flight within the RAF Northolt Flight Restriction Zone (FRZ).",
  "A permit, once issued, will be for a single drone flight on a specific date and time (unless otherwise stated)."])

entry(EN, "westminster-city-council-london-drone-filming-applications",
 "Westminster City Council (London): commercial and hobbyist drone pilots may need to apply before operating in the City of Westminster",
 "local_government", "jurisdiction", "City of Westminster, London", D,
 "Westminster City Council says commercial or hobbyist drone pilots who wish to operate in the City of Westminster may need to go through its application process. The council says it will likely request a flight plan and information on the lowest height flown and the take-off and landing point.",
 "https://www.westminster.gov.uk/licensing/city-promotions-events-and-filming/filming-and-photography-westminster/filming-drone",
 "Westminster City Council", "Filming with a drone",
 ["Any commercial, or hobbyist, drone pilots who wish to operate in the City of Westminster may need to go through our application process."])

entry(EN, "avanti-west-coast-london-euston-train-photography",
 "Avanti West Coast railway stations, including London Euston: train photography allowed without flash or tripods, commercial use needs permission",
 "transit", "multi_site", "Euston railway station, London", R,
 "Avanti West Coast, which lists London Euston among its stations, says train photography is allowed but commercial use requires its permission. Flash must never be used, tripods are not permitted at Avanti West Coast stations, and photographing CCTV or security equipment is not allowed.",
 "https://www.avantiwestcoast.co.uk/about-our-trains/railfans/code-of-conduct",
 "Avanti West Coast", "Rail Safety for Train Enthusiasts",
 ["Ask for permission from Avanti West Coast if it’s for commercial use Never use a flash",
  "The use of tripods is not permitted at Avanti West Coast stations",
  "Remember taking photographs of CCTV or security equipment is not allowed"])

# New York City
entry(NY, "world-trade-center-new-york-city-film-photo-permits",
 "World Trade Center campus (Manhattan, New York City): filming and photography projects require a permit or media approval",
 "monument", "venue", "World Trade Center, Manhattan, New York", R,
 "The World Trade Center says media filming in public areas of its campus requires written approval from the Port Authority Press Office. Other filming and photography projects require submission of a photo permit, with a 10 business day review process, and permit holders must remain in approved areas. Listed prohibited areas include back-of-house areas, elevators, escalators, stairs and ramps.",
 "https://www.explorewtc.com/en/local/learn-about-wtc/doing-business/film-and-photoshoot-guidelines.html",
 "World Trade Center", "Film and Photoshoot Guidelines",
 ["Media inquiries and filming in public areas of the World Trade Center campus require written approval from the Port Authority Press Office.",
  "Permit holders must follow World Trade Center campus Rules & Regulations and remain in approved areas only. Those who do not follow this process will be flagged by security and not allowed to shoot at World Trade Center campus."])

entry(NY, "hospital-for-special-surgery-hss-new-york-city-photos-videos",
 "Hospital for Special Surgery (HSS), New York City: no photos, videos or video calls in patient rooms and recovery areas",
 "hospital", "venue", "Hospital for Special Surgery, 535 East 70th Street, New York",
 {"recording": "prohibited"},
 "Hospital for Special Surgery asks visitors not to take photos or videos or make video calls, to respect privacy. The hospital rules containing this instruction apply in every patient room and recovery area.",
 "https://www.hss.edu/patient-care/patients-visitors",
 "Hospital for Special Surgery", "Patient and Visitor Information",
 ["The rules shown below apply in every patient room and recovery area.",
  "Please no photos, videos or video calls to respect privacy."])

entry(NY, "gateway-national-recreation-area-new-york-city-drones-prohibited",
 "Gateway National Recreation Area (Jamaica Bay, Brooklyn and Queens, and Staten Island, New York City): drones not permitted",
 "park", "multi_site", "Jamaica Bay Wildlife Refuge, Queens, New York", DP,
 "The National Park Service says launching, landing or operating an unmanned aircraft (drone) from or on the lands and waters of Gateway National Recreation Area is not permitted.",
 "https://www.nps.gov/gate/learn/management/lawsandpolicies.htm",
 "U.S. National Park Service", "Laws & Policies, Gateway National Recreation Area",
 ["Launching, landing, or operating an unmanned aircraft (drone) from or on the lands and waters of Gateway is not permitted."])

entry(NY, "pace-university-new-york-city-video-audio-recording-authorization",
 "Pace University (New York City): video and audio recording requires prior authorization",
 "university", "multi_site", "1 Pace Plaza, Manhattan, New York", R,
 "Pace University's student handbook says video and audio recording devices, including cell phones, tape recorders and any other devices, may not be used without appropriate prior authorization.",
 "https://www.pace.edu/student-handbook/university-policies-disciplinary-and-grievance-procedures/guiding-principles-of-conduct",
 "Pace University", "Student Handbook, Guiding Principles of Conduct",
 ["H. Recordings: Video recording/audio recording, including, but not limited to, cell phones, tape recorders or any other devices may not be used without appropriate prior authorization."])

entry(NY, "richmond-university-medical-center-staten-island-media-photography",
 "Richmond University Medical Center (Staten Island, New York City): media photography requires clearance and a staff escort",
 "hospital", "venue", "355 Bard Avenue, Staten Island, New York", R,
 "Richmond University Medical Center requires media interviews or photography sessions with its patients, administrators, physicians and employees to be cleared through its Public Relations and Marketing Department. Media must be accompanied by a staff member when conducting interviews or taking photos at its facilities.",
 "https://rumcsi.org/about/for-the-media/",
 "Richmond University Medical Center", "For The Media",
 ["Media interviews or photography sessions with Richmond University Medical Center patients, administrators, physicians and employees must be cleared through the Public Relations and Marketing Department.",
  "Media must be accompanied by an RUMC staff member when conducting interviews or taking photos at an RUMC facility."])

entry(NY, "staten-island-zoo-new-york-city-professional-photography-filming",
 "Staten Island Zoo (New York City): professional photography and filming only by prior arrangement",
 "venue", "venue", "Staten Island Zoo, Staten Island, New York", R,
 "The Staten Island Zoo permits professional photography and filming, including commercial photography and media work, only by prior arrangement with its External Affairs team.",
 "https://www.statenislandzoo.org/plan-your-visit",
 "Staten Island Zoo", "Plan Your Visit",
 ["Professional (including commercial) photography and filming, including all media and commercial organizations, is only permitted by prior arrangement with our External Afairs team."])

entry(NY, "bryant-park-new-york-city-film-photography-permits",
 "Bryant Park (Manhattan, New York City): film and photo shoots require a permit; souvenir photos allowed",
 "park", "venue", "Bryant Park, Manhattan, New York", R,
 "Bryant Park Corporation requires a permit for film and photo shooting throughout Bryant Park, including stairs, entrances and surrounding sidewalks. New York Public Library permission is necessary if that building's facade, marble steps or lions are included in a shot. Bryant Park's rules allow souvenir photos, while commercial photography is by permit only.",
 "https://bryantpark.org/about-us/film-photography",
 "Bryant Park Corporation", "How to Hold a Film or Photo Shoot in Bryant Park NYC",
 ["A Bryant Park permit is required for shooting throughout the park, including stairs, entrances, sidewalks surrounding the park (Fifth Avenue, Sixth Avenue, 42nd Street, and 40th Street), and the terrace in front of the New York Public Library.",
  "Permission from the New York Public Library is necessary if the building facade, marble steps, or lions are included in a shot."])
