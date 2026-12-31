"""Phase 49 (2026-12-31): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Every URL was fetched live and read on 2026-12-31. Summaries say only what the official source says."""

E = []


def add(**kw):
    kw.setdefault("retrieved", "2026-12-31")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)


def entry(region, slug, name, kind, scope, geo, rules, summary, source, publisher, title, quotes):
    country = "GB" if region == "England" else "US"
    note = "Official text (" + publisher + ", " + title + ", read 2026-12-31): " + " ".join('"' + q + '"' for q in quotes)
    add(name=name, id=slug, kind=kind, scope=scope, country=country, region=region, geo=geo,
        rules=rules, summary=summary, lifecycle_note=note, source=source, publisher=publisher)


R = {"recording": "restricted"}
D = {"drones": "restricted"}
CA, NY, EN = "California", "New York", "England"

add(
    name="San Francisco Bay airspace near Sausalito: temporary drone flight restriction, 31 December 2026 (FAA TFR FDC 6/5496)",
    id="san-francisco-bay-sausalito-drone-tfr-fdc-6-5496",
    kind="airspace", scope="radius", country="US", region=CA,
    lat=round(37 + 48 / 60 + 37 / 3600, 6), lng=round(-(122 + 23 / 60 + 7 / 3600), 6),
    radius_m=2778,
    coord_source="FAA NOTAM (SAUSALITO VOR/DME (SAU) 095 degree radial at 7.1 NM, 37 48 37N / 122 23 07W)",
    rules={"drones": "prohibited"},
    summary="FAA NOTAM FDC 6/5496, a temporary flight restriction for Special Security Reasons under 14 CFR 99.7, authorizes no drone (UAS) operations except as described, within 1.5 nautical miles of 37 deg 48 min 37 sec N, 122 deg 23 min 07 sec W, from the surface up to and including 1,000 ft AGL. It applies from 31 December 2026 at 2100 PST (1 January 2027 at 0500 UTC) to 1 January 2027 at 0100 PST (0900 UTC). The listed exceptions are UAS operations directly supporting active national defense, homeland security, law enforcement, firefighting, search and rescue or disaster response missions; UAS operations supporting event operations; and commercial UAS operations with a valid statement of work. Those operations require an approved Special Governmental Interest airspace waiver and compliance with all other applicable federal aviation regulations.",
    date="2026-12-30", status="starts_soon", effective_from="2027-01-01", expires="2027-01-01", temporary=True,
    lifecycle_note='Official text (FAA TFR detail, NOTAM FDC 6/5496, issued 2026-12-30 at 1445 UTC, read 2026-12-31): "No UAS operations are authorized in the areas covered by this NOTAM (except as described)." "From January 01, 2027 at 0500 UTC (December 31, 2026 at 2100 PST)" "To January 01, 2027 at 0900 UTC (January 01, 2027 at 0100 PST)". The registry start and end dates are the NOTAM dates in UTC. Check tfr.faa.gov for changes before flying.',
    source="https://tfr.faa.gov/tfr3/?page=detail_6_5496",
    publisher="Federal Aviation Administration (TFR)",
)

# San Francisco Bay Area
entry(CA, "santa-clara-county-parks-drones-commercial-photography-permits",
 "Santa Clara County Parks (California): drones and commercial photography require permits",
 "park", "organization", "Santa Clara County, California",
 {"drones": "restricted", "recording": "restricted"},
 "Santa Clara County Parks allows drones only with a permit approved by the Parks Department director. Launching or landing drones, aircraft, or personal air vehicles is not allowed without a permit. Commercial photography or videography requires a permit.",
 "https://parks.santaclaracounty.gov/plan-your-visit/park-rules", "Santa Clara County Parks", "Park rules",
 ["Drones are allowed only with a permit approved by the Parks Department director.", "Commercial photography or videography requires a permit."])

entry(CA, "marin-county-open-space-district-drones-prohibited",
 "Marin County Open Space District (San Francisco Bay Area): drones and model airplanes prohibited",
 "park", "organization", "Marin County, California", {"drones": "prohibited"},
 "Marin County Parks says no model airplanes, drones, or any self-propelled craft are allowed on Marin County Open Space District lands.",
 "https://parks.marincounty.gov/parkspreserves/rules-and-regulations", "Marin County Parks", "Rules & Regulations",
 ["No model airplanes, drones, or any self-propelled crafts are allowed on District lands."])

entry(CA, "sonoma-county-regional-parks-drones-commercial-photography",
 "Sonoma County Regional Parks (San Francisco Bay Area): drones prohibited, commercial photography needs special use permit",
 "park", "organization", "Sonoma County, California", {"drones": "prohibited", "recording": "restricted"},
 "Sonoma County Regional Parks does not allow the use of drones or model airplanes, boats and cars. Special Use Permits are required for events beyond routine park use, including commercial photography.",
 "https://parks.sonomacounty.ca.gov/visit/park-policies", "Sonoma County Regional Parks", "Park Policies",
 ["Drone/UAV/Remote Control - The use of drones, model airplanes, boats and cars are not allowed.", "Special Use Permits are required for events that go beyond the scope of routine park use, including weddings, cultural or religious ceremonies, commercial photography, educational or scientific research."])

entry(CA, "palo-alto-open-space-parks-photography-film-drones",
 "Palo Alto open space and parks (California): film permits and no drones",
 "park", "organization", "Palo Alto, California", {"drones": "prohibited", "recording": "restricted"},
 "The City of Palo Alto's photography and film policy for its open space and parks says personal photography and film meeting the policy's conditions do not need permits, low-impact photography and film need permits, and high-impact photography and film are not permissible. The use of drones is not permitted. Permit applicants should allow at least two weeks for approval and processing.",
 "https://www.paloalto.gov/files/assets/public/v/2/community-services/parks-and-open-space/park-open-space-regulations/open-space-film-policy-2022.pdf",
 "City of Palo Alto", "Open Space and Parks Photography and Film Policy",
 ["The use of drones is not permitted", "Permits are required for low-impact photography and film"])

entry(CA, "skyline-college-san-bruno-drones-prohibited",
 "Skyline College (San Bruno): hobby, recreational and commercial drones prohibited unless authorized",
 "university", "venue", "3300 College Drive, San Bruno, California", {"drones": "prohibited"},
 "Skyline College cites San Mateo County Community College District Board Policy 8.49: the use of drones for hobby, recreational, commercial or business use on District property is prohibited except for District educational or research uses, or uses authorized by the District.",
 "https://skylinecollege.edu/generalinformation/photography.php", "Skyline College", "Photography & Drone Policies",
 ["the use of drones for hobby, recreational, commercial or business use on District property is prohibited except for District educational, research or uses authorized by the District."])

entry(CA, "san-francisco-law-library-photography-filming",
 "San Francisco Law Library: photography and filming need permission",
 "government", "venue", "1145 Market Street, San Francisco, California",
 R,
 "The San Francisco Law Library prohibits professional or unauthorized photography or filming of the library facility, staff or patrons without expressed permission of Library management. Photographing any patron without permission is prohibited. Amateur photography recording a visit is generally permitted if it avoids capturing identifiable people without permission and does not cause a nuisance.",
 "https://www.sf.gov/information--photography-and-filming-san-francisco-law-library", "San Francisco Law Library", "Photography and filming in the San Francisco Law Library",
 ["Professional or unauthorized photography or filming of the library facility, staff or patrons without expressed permission of Library management is prohibited."])

entry(CA, "filoli-woodside-photography-drones",
 "Filoli (Woodside): handheld visitor photography allowed, drones prohibited during photography sessions",
 "heritage", "venue", "Filoli, Woodside, California", {"recording": "restricted", "drones": "prohibited"},
 "Filoli welcomes guests to take photos during a regular visit using a phone or handheld camera, and permits personal video recording. During any photography session, flash photography and tripods or stands inside the House are not permitted, and neither are drones or any aerial photography or videography.",
 "https://filoli.org/visit/photography/", "Filoli", "Photography & Filming Policy",
 ["Guests are welcome to take photos during their regular visit using a phone or handheld personal or professional camera.", "No drones or any aerial photography or videography"])

entry(CA, "san-jose-city-film-permits-public-property",
 "City of San José (California): film permits for filming on public property",
 "local_government", "venue", "200 East Santa Clara Street, San Jose, California", R,
 "The City of San José Office of Cultural Affairs requires a film permit when filming involves public property such as sidewalks, plazas, streets and buildings, private commercial parking lots used for active production, film equipment that may block or impact access, or supported activities such as drones and stunts. Drone documentation must be submitted with the application if applicable.",
 "https://www.sanjoseca.gov/your-government/departments-offices/cultural-affairs/special-events/film-permit-application",
 "City of San José", "Film Permit Application",
 ["A City of San José Office of Cultural Affairs Film Permit is required when filming involves:", "Supported activities such as drones, stunts, night shoots, SFX lighting, or production vehicles"])

# London
entry(EN, "east-london-nhs-foundation-trust-filming-recording-prohibited",
 "East London NHS Foundation Trust (London): filming or recording on premises not permitted",
 "hospital", "organization", "East London NHS Foundation Trust", {"recording": "prohibited"},
 "East London NHS Foundation Trust's visitor information says filming or recording on ELFT premises is not permitted.",
 "https://www.elft.nhs.uk/service-users-and-carers/information-visitors", "East London NHS Foundation Trust", "Information for Visitors",
 ["Filming or recording on ELFT premises is not permitted."])

entry(EN, "london-north-west-university-healthcare-nhs-media-filming-permission",
 "London North West University Healthcare NHS Trust: media filming and photography need press office permission",
 "hospital", "organization", "Northwick Park Hospital, Harrow, London", R,
 "London North West University Healthcare NHS Trust's press office says filming and photography cannot take place without permission from the press office. Anyone found filming or taking photographs on its property without permission will be asked to leave.",
 "https://www.lnwh.nhs.uk/press", "London North West University Healthcare NHS Trust", "Press office",
 ["Under no circumstances can filming and photography take place without permission from the press office."])

entry(EN, "london-heliport-battersea-drone-flight-restricted-zone",
 "London Heliport (Battersea): drone flights in restricted zone need permission",
 "airport", "venue", "London Heliport, London", D,
 "London Heliport is a protected aerodrome. Drones may not be flown within its flight restricted zone without permission. The zone is active at all times and applies to all small unmanned aircraft, even small toys. Permission must come from the air traffic control officer on duty from 07:00 to 23:00 local time, and from the aerodrome operator outside those hours. Drone flight requests must be submitted 48 hours in advance.",
 "https://londonheliport.co.uk/drone-restrictions-around-heliport/", "London Heliport", "Drone Restrictions Around the Heliport",
 ["You must not fly a SUA within the flight restricted zone of a protected aerodrome without obtaining permission.", "The London Heliport is a protected aerodrome."])

entry(EN, "excel-london-filming-photography-permits",
 "ExCeL London: filming and photography permits outside licensed event spaces",
 "venue", "venue", "ExCeL London", R,
 "ExCeL London requires a permit issued by ExCeL London for any filming or photography outside licensed event spaces, including the boulevard, external estate and other shared spaces. Event organisers manage filming and photography within their licensed event spaces. Casual non-commercial use of personal devices is generally permitted.",
 "https://www.excel.london/visitor/venue-guide/filming-photography-permits", "ExCeL London", "Filming & photography permits",
 ["Any filming or photography outside of licensed event spaces - including the boulevard, external estate, and other shared spaces - requires a permit issued by Excel London."])

entry(EN, "canary-wharf-estate-london-filming-photography-permits",
 "Canary Wharf Estate (London): permits for professional and some other filming and photography",
 "venue", "venue", "Canary Wharf, London", R,
 "Canary Wharf requires a permit for filming or photography on the estate if it is for professional use, sale, commercial gain or media reproduction including social media, may cause disruption or harm, takes place indoors in common areas of buildings, or covers building entrances, shop fronts or security arrangements. Solely amateur outdoor photography with minimal equipment does not necessarily require a permit if the stated conditions are met.",
 "https://group.canarywharf.com/media/filming-photography-permits/", "Canary Wharf Group", "Filming & Photography Permits",
 ["The filming and photography is for professional use, sale, commercial gain or media reproduction including social media; and/or"])

entry(EN, "goldsmiths-university-london-student-recording-teaching",
 "Goldsmiths, University of London: limits on student recording of live teaching",
 "university", "venue", "Goldsmiths, University of London", R,
 "Goldsmiths permits students and support workers to make their own audio recordings of live teaching activities when the School does not make recordings available. Students may not record live teaching that contains confidential information which cannot be anonymised or is subject to confidentiality rules of an external professional body. Personal recordings must not be shared or reused, with an exception for the students the activities were originally intended for.",
 "https://www.gold.ac.uk/media/docs/it/Digital-Recording-of-Educational-Activities-Policy.pdf", "Goldsmiths, University of London", "Digital Recording of Educational Activities Policy",
 ["Students are not permitted to record 'live' teaching activities when the content of the activity contains confidential information which cannot be anonymised or is subject to confidentiality rules set by an external professional body validating the programme."])

entry(EN, "university-of-westminster-london-student-class-recording-consent",
 "University of Westminster (London): student recording of classes needs prior consent",
 "university", "venue", "University of Westminster, Regent Street, London", R,
 "The University of Westminster requires prior consent from the staff member managing a class or session before a student records it, unless the University specifically requires the recording under a programme of study or research. Consent is given only in exceptional circumstances, and consented recordings may be used only for private study.",
 "https://www.westminster.ac.uk/sites/default/public-files/general-documents/policy-on-the-use-of-recording-for-educational-purposes.pdf",
 "University of Westminster", "Policy on the Use of Recording for Educational Purposes",
 ["Unless students are specifically required by the University under a programme of study or research to make recordings, prior consent by the member of University staff managing a class or session will be required before a student recording of the class or session may be made."])

# New York City
entry(NY, "brooklyn-college-library-new-york-city-filming-photography",
 "Brooklyn College Library (New York City): filming and photography need permission",
 "university", "venue", "Brooklyn College, New York", R,
 "Brooklyn College Library requires students filming for course assignments to seek permission before any filming. Students and other visitors filming or photographing for other reasons must receive permission from library administration. The Kimmich Room, LaGuardia Room and Library Science Room are not available for filming.",
 "https://libguides.brooklyn.cuny.edu/publicpolicies/filming", "Brooklyn College Library, CUNY", "Filming|Photography",
 ["Students and other visitors wishing to film or photograph in the library for reasons other than a class assignment, must receive permission from library administration (see contact information below)."])

entry(NY, "hunter-college-new-york-city-film-media-student-filming",
 "Hunter College (New York City): Film & Media student filming restrictions",
 "university", "venue", "Hunter College, Park Avenue, Manhattan", R,
 "Hunter College's Film & Media Department says journalism and documentary students do not need permission to film on campus and should carry press passes. Students may not film in the cafeteria kitchen, boiler rooms, pool, dorms, labs or roof. Filming in the library needs approval of the director of the library.",
 "https://fm.hunter.cuny.edu/resources/filming-on-campus/", "Hunter College, CUNY", "Filming on Campus",
 ["Students may not film in these locations: cafeteria kitchen, boiler rooms, pool, dorms, labs, roof.", "Filming in the library needs approval of the director of the library."])

entry(NY, "bronx-community-college-library-new-york-city-photography-filming",
 "Bronx Community College Library (New York City): photography and filming generally prohibited without advance authorization",
 "university", "venue", "Bronx Community College, New York", R,
 "Photography, filming and other media production in the Bronx Community College Library are generally prohibited. They are permitted only when explicitly authorized in advance by the BCC Communications and Marketing Office, the Office of the Provost and Vice President for Academic Affairs, and the Chief Librarian. Requests must be submitted at least two weeks in advance.",
 "https://www.bcc.cuny.edu/wp-content/uploads/2025/06/filming-photo-policy.pdf", "Bronx Community College, CUNY", "Library filming and photo policy memorandum",
 ["Photography, filming, and other types of media production in the BCC Library are generally prohibited."])

entry(NY, "brooklyn-public-library-new-york-city-photography-filming",
 "Brooklyn Public Library (New York City): casual photography allowed, commercial and media filming need permission",
 "government", "organization", "10 Grand Army Plaza, Brooklyn, New York", R,
 "Brooklyn Public Library allows casual amateur photography and filming as a remembrance of a visit if it does not interfere with Library operations or capture identifiable people without permission. Except as permitted by applicable law, commercial or media photography or filming in Library facilities requires prior written permission from BPL management.",
 "https://www.bklynlibrary.org/use-the-library/policy/photography-filming-videography", "Brooklyn Public Library", "Photography, Filming and Videography Policy",
 ["Except as permitted by applicable law, no commercial or media photography or filming may occur in Library facilities without the prior written permission and approval of BPL management."])

entry(NY, "battery-park-city-parks-new-york-city-commercial-filming-permits",
 "Battery Park City parks (New York City): advance permits for commercial film and photography",
 "park", "organization", "Battery Park City, Manhattan", R,
 "Battery Park City Authority requires advance permits for certain activities in Battery Park City parks, including wedding ceremonies and wedding photography and commercial film, television, or still photography.",
 "https://bpca.ny.gov/apply/permits/", "Battery Park City Authority", "Permits",
 ["These include, but are not limited to: group use of parks and ball fields; organized gatherings or athletic events; wedding ceremonies and wedding photography; commercial film, television, or still photography."])

entry(NY, "randalls-island-park-new-york-city-film-photo-permits",
 "Randall's Island Park (New York City): permit required for film, video and photo shoots",
 "park", "venue", "Randall's Island Park, New York", R,
 "Randall's Island's permits page says a permit is required for all film, video and photo shoots on Randall's Island. Many shoots will also require a separate city filming permit, a certificate of insurance, a production fee and other documentation.",
 "https://randallsisland.org/programs/permits", "Randall's Island", "Permits",
 ["A permit is required for all film, video and photo shoots on Randall's Island."])

entry(NY, "brooklyn-cyclones-maimonides-park-stadium-cameras",
 "Brooklyn Cyclones Maimonides Park stadium (New York City): small still cameras permitted without interfering with other fans",
 "stadium", "venue", "Maimonides Park, Brooklyn", {"recording": "allowed"},
 "The Brooklyn Cyclones ballpark policies permit small film or digital still cameras inside the stadium. Fans taking pictures are not permitted to interfere with other fans' enjoyment of the game.",
 "https://www.milb.com/brooklyn/ballpark/policies", "Brooklyn Cyclones", "Ballpark policies",
 ["Small film or digital still cameras are permitted inside the stadium. However, fans taking pictures will not be permitted to interfere with other fans' enjoyment of the game."])
