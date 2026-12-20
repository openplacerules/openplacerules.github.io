"""Phase 35 (2026-12-20): depth-first corridor coverage across San Francisco Bay Area, London, and New York City.
18 officially sourced entries closing major category gaps (SF Bay Area airports, transit, hospitals, stadiums, courts,
universities, parks/drones; London transit and NHS hospitals; NYC federal courthouses and hospitals).
Every URL was fetched live and verified on 2026-12-20. Summaries say only what the source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-20")
    E.append(kw)

# --- San Francisco Bay Area (10 entries) ---

add(
    name="San Francisco International Airport (SFO): filming, videography and photography policy",
    id="san-francisco-international-airport-sfo-filming-policy",
    kind="airport", scope="venue", country="US", region="California",
    geo="San Francisco International Airport, San Mateo County, California, United States",
    rules={"recording": "restricted"},
    summary=("San Francisco International Airport's filming policy says all commercial filming, videography and photography requests must be reviewed "
             "and approved by SFO, with a minimum of three weeks required for review and a Use Agreement Fee of at least $2,000 per day of filming "
             "on airport property. Members of the press must be credentialed."),
    date="2025-06-06", status="in_force",
    lifecycle_note=("Official text (San Francisco International Airport, Filming at SFO, read 2026-12-20): 'Members of the press must be credentialed. "
                    "... All commercial filming, videography and photography requests must be reviewed and approved by San Francisco International "
                    "Airport. A minimum of three weeks is required for this process. A Use Agreement Fee is charged for each day of filming. A minimum "
                    "of $2,000 is charged for filming anywhere on airport property.'"),
    source="https://www.flysfo.com/media/filming-at-sfo",
    publisher="San Francisco International Airport",
    source_type="official",
)

add(
    name="Oakland International Airport (OAK): filming, videography and photography permit requirements",
    id="oakland-international-airport-oak-filming-requirements",
    kind="airport", scope="venue", country="US", region="California",
    geo="Oakland International Airport, Oakland, California, United States",
    rules={"recording": "restricted"},
    summary=("The Port of Oakland's filming permit packet for Oakland International Airport says all filming, videography and photography requests "
             "must be reviewed and approved by airport management, with a completed Filming Permit Application submitted to the Landside Operations "
             "Administrative Office no later than two weeks before the planned start date, alongside a signed Location Agreement."),
    date="2024-02-01", status="in_force",
    lifecycle_note=("Official text (Port of Oakland, Oakland International Airport Film Permit Application PDF, read 2026-12-20): 'All filming, "
                    "videography and photography requests must be reviewed and approved by airport management. Please complete and return the attached "
                    "Filming Permit Application to the Landside Operations Administrative Office as soon as possible, but no later than two (2) weeks "
                    "prior to your planned start date.'"),
    source="https://www.oaklandairport.com/wp-content/uploads/2024/02/filming_requirements-basic.pdf",
    publisher="Port of Oakland / Oakland International Airport",
    source_type="official",
)

add(
    name="San Jose Mineta International Airport (SJC): drone airspace authorization policy",
    id="san-jose-mineta-international-airport-sjc-drone-policy",
    kind="airport", scope="venue", country="US", region="California",
    geo="San Jose Mineta International Airport, San Jose, California, United States",
    rules={"drones": "restricted"},
    summary=("San Jose Mineta International Airport's drone operator guidance says drone operators must register with the FAA before requesting to "
             "operate inside SJC airspace (within 5 nautical miles of the airport) and obtain authorization through LAANC, FAA DroneZone, or a "
             "written FAA agreement for fixed flying sites. The local SJC FAA Control Tower cannot authorize drone flights by phone."),
    date=None, status="in_force",
    lifecycle_note=("Official text (San Jose Mineta International Airport, Drone Operators, read 2026-12-20): 'Drone operators should register with "
                    "the FAA prior to making requests to operate inside SJC airspace (within 5nm of San Jose Mineta International Airport). Once "
                    "registered, you can obtain authorization in three ways: 1. LAANC 2. DroneZone 3. A written agreement with the FAA for fixed "
                    "flying sites. ... The local SJC FAA Control Tower is unable to authorize drone flights over the phone.'"),
    source="https://www.flysanjose.com/business/sjc-general-aviation/drone",
    publisher="San Jose Mineta International Airport",
    source_type="official",
)

add(
    name="Bay Area Rapid Transit (BART), San Francisco Bay Area: photography and videography policy",
    id="bart-san-francisco-bay-area-photography-and-videography-policy",
    kind="venue", scope="organization", country="US", region="California",
    geo="Embarcadero Station, Market Street, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("BART's photography and videography permit policy says passengers in publicly accessible areas who are travelling the system may "
             "capture handheld images and video without a permit provided they do not appear to be a security threat, are not involved in commercial "
             "activity or film production, and are not harassing other riders. Professional equipment including booms, discrete lighting, dollies, "
             "or cameras larger than a handheld device are prohibited without a film permit; commercial, educational, and non-profit shoots require "
             "a permit, proof of insurance, and fees."),
    date="2026-12-16", status="in_force",
    lifecycle_note=("Official text (Bay Area Rapid Transit, Permits for Photos and Videography, read 2026-12-20): 'If you are in areas accessible "
                    "to the public and you are travelling our system going from one place to another, you are free to capture images and video "
                    "provided you do not appear to be a security threat, are not involved in a commercial activity/film production, and are not "
                    "harassing other riders. ... Using professional equipment including but not limited to booms, discrete lighting, dollys, or any "
                    "cameras larger than a handheld device are prohibited without a film permit.'"),
    source="https://www.bart.gov/about/business/permits/photopermits",
    publisher="Bay Area Rapid Transit (BART)",
    source_type="official",
)

add(
    name="San Francisco Municipal Transportation Agency (SFMTA / Muni): filming and photography guidelines",
    id="sfmta-muni-san-francisco-filming-and-photography-guidelines",
    kind="venue", scope="organization", country="US", region="California",
    geo="1 South Van Ness Avenue, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("SFMTA's filming and photography guidelines allow the general public to use personal, handheld photography and videography equipment "
             "on in-service Muni transit vehicles and publicly accessible SFMTA property including Muni stations, provided it does not interfere with "
             "safe vehicle operation or passenger movement or block stairways, escalators, doors, or aisles. Large cameras, lighting, tripods, and "
             "cables are prohibited, and photographing or taking video in non-public areas of the transit system is prohibited. Commercial shoots "
             "are coordinated through the San Francisco Film Commission."),
    date=None, status="in_force",
    lifecycle_note=("Official text (SFMTA, Filming & Photography, read 2026-12-20): 'The general public is allowed use personal, handheld photography "
                    "and videography equipment on all Muni in-service transit vehicles and on publicly-accessible SFMTA property, including Muni "
                    "stations, as long as such activities do not interfere with transit operations. ... Large cameras, photo or video equipment or "
                    "ancillary equipment such as lighting, tripods, cables, etc. are prohibited. All photographers and videographers are prohibited "
                    "from entering, photographing, or taking video in non-public areas of the SFMTA's transit system.'"),
    source="https://www.sfmta.com/filming-photography",
    publisher="San Francisco Municipal Transportation Agency (SFMTA)",
    source_type="official",
)

add(
    name="San Francisco Department of Public Health (Zuckerberg San Francisco General Hospital and DPH care facilities): recording policy (C.13.1)",
    id="sf-dph-zuckerberg-sfgh-personal-and-care-related-recording-policy",
    kind="hospital", scope="organization", country="US", region="California",
    geo="Zuckerberg San Francisco General Hospital, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("San Francisco Department of Public Health Policy C.13.1 (revised 30 January 2026) designates all DPH-operated care facilities "
             "(including Zuckerberg San Francisco General Hospital and Laguna Honda Hospital) and telehealth visits as privacy zones where "
             "creating photos, videos, or audio recordings is prohibited except as expressly allowed under the policy, such as care-related "
             "recordings of treatment or medication instructions made with the treatment provider's agreement or recordings with the consent of "
             "all those involved."),
    date="2026-01-30", status="in_force",
    lifecycle_note=("Official text (San Francisco Department of Public Health, Policy & Procedure C.13.1 Personal and Care-Related Recording at DPH "
                    "Facilities, revised 1/30/2026, read 2026-12-20): 'DPH-operated facilities are privacy zones where all recording is prohibited "
                    "except as allowed under this policy. ... No Recording may be created by anyone within a Privacy Zone or during a telehealth "
                    "visit unless expressly allowed by this policy or by another DPH or DPH Care Facility policy.'"),
    source="https://media.api.sf.gov/documents/C.13.1_Personal_and_Care-Related_Recording_at_DPH_Facilities_2026.01.30.pdf",
    publisher="San Francisco Department of Public Health",
    source_type="official",
)

add(
    name="Levi's Stadium, Santa Clara: guest prohibited items on cameras and drones",
    id="levis-stadium-santa-clara-cameras-and-drones",
    kind="venue", scope="venue", country="US", region="California",
    geo="Levi's Stadium, Santa Clara, California, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Levi's Stadium's permitted and prohibited items list allows cameras with lenses 3 inches or shorter without lights, tripods, "
             "selfie-sticks, or monopods, and prohibits cameras with lenses larger than 3 inches, lights, tripods, selfie-sticks, monopods, poles, "
             "and UAVs (unmanned aerial vehicles)."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Levi's Stadium, Permitted & Prohibited List, read 2026-12-20): Permitted: 'Cameras with 3-inch lenses or shorter "
                    "(no lights, tripods, selfie-sticks or monopods)'. Not permitted: 'Cameras with lenses larger than 3-inches', 'Lights, tripods, "
                    "selfie-sticks, monopods and poles', 'UAVs (unmanned aerial vehicles)'."),
    source="https://levisstadium.com/guest-services/permitted-prohibited-list/",
    publisher="Levi's Stadium",
    source_type="official",
)

add(
    name="Superior Court of California, County of San Francisco: courtroom conduct on cameras and recording",
    id="san-francisco-superior-court-courtroom-conduct-recording",
    kind="court", scope="venue", country="US", region="California",
    geo="400 McAllister Street, San Francisco, California, United States",
    rules={"recording": "prohibited"},
    summary=("The Superior Court of California, County of San Francisco courtroom conduct rules state that California Rules of Court 1.150 "
             "prohibits the use of recording devices or cameras, including cell phone cameras, in any courtroom without express written permission "
             "from the sitting judge in that department, and state that members of the jury must never be photographed under any circumstances."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Superior Court of California, County of San Francisco, Courtroom Conduct PDF, read 2026-12-20): 'California "
                    "Rules of Court 1.150 prohibits use of recording devices or cameras, including cell phone cameras, in any courtroom without "
                    "express written permission from the sitting Judge in that Department. ... Never photograph members of the Jury under any "
                    "circumstances.'"),
    source="https://sf.courts.ca.gov/system/files/courtroom-conduct.pdf",
    publisher="Superior Court of California, County of San Francisco",
    source_type="official",
)

add(
    name="University of California, Berkeley: Unmanned Aircraft System (Drone) Policy",
    id="uc-berkeley-unmanned-aircraft-system-drone-policy",
    kind="university", scope="venue", country="US", region="California",
    geo="University of California, Berkeley, Berkeley, California, United States",
    rules={"drones": "restricted"},
    summary=("UC Berkeley's Unmanned Aircraft System (Drone) Policy requires anyone operating a drone on campus property to comply with the "
             "University of California UAS policy and FAA registration rules, file a UAS Flight Request Form with UC Berkeley Police Department "
             "(UCPD) and Risk Services (or the Systemwide Designated UAS Authority) at least seven business days before any outdoor campus flight, "
             "maintain liability insurance, and submit a post-flight report within three business days."),
    date="2018-05-15", status="in_force",
    lifecycle_note=("Official text (UC Berkeley Office of Ethics, Risk, and Compliance Services, Unmanned Aircraft System (Drone) Policy, effective "
                    "5/15/2018, read 2026-12-20): 'File a UAS Flight Request Form with the University of California, Berkeley Police Department (UCPD) "
                    "and Risk Services, or with the Systemwide Designated UAS Authority, at least seven business days in advance of any on-campus "
                    "outdoor flight ... Within three business days of the flight, provide a post-flight report to the UCPD or to the Systemwide "
                    "Designated UAS Authority.'"),
    source="https://oercs.berkeley.edu/policies/campus-policy-library/unmanned-aircraft-system-drone-policy",
    publisher="University of California, Berkeley",
    source_type="official",
)

add(
    name="East Bay Regional Park District, San Francisco Bay Area: park prohibition on drones",
    id="east-bay-regional-park-district-drone-prohibition",
    kind="park", scope="organization", country="US", region="California",
    geo="2950 Peralta Oaks Court, Oakland, California, United States",
    rules={"drones": "prohibited"},
    summary=("The East Bay Regional Park District states that drones (motorized, remote-controlled aircraft) are illegal in all parks and open "
             "space areas across the District, citing aviation safety hazards near East Bay airports and hospital helipads as well as disturbance "
             "to wildlife and nesting birds."),
    date="2015-12-23", status="in_force",
    lifecycle_note=("Official text (East Bay Regional Park District, 'Enjoy Your New Drones, Just Not in the Parks', read 2026-12-20): 'The East "
                    "Bay Regional Park District reminds park visitors that drones - motorized, remote-controlled aircraft - are illegal in all parks "
                    "and open space areas in the District.'"),
    source="https://www.ebparks.org/about-us/whats-new/news/enjoy-your-new-drones-just-not-parks-0",
    publisher="East Bay Regional Park District",
    source_type="official",
)

# --- London (4 entries) ---

add(
    name="Network Rail managed railway stations, London: station photography and filming guidelines",
    id="network-rail-london-stations-photography-and-filming-guidelines",
    kind="venue", scope="organization", country="GB", region="England",
    geo="London Waterloo station, London, England",
    rules={"recording": "restricted"},
    summary=("Network Rail's station photography guidelines allow rail enthusiasts and passengers to take personal, non-commercial photos and film "
             "at Network Rail managed stations (including major London termini) without selling them commercially. Photographing security-related "
             "equipment such as CCTV cameras is not allowed, flash photography is not allowed at any time, tripods should be avoided unless cleared "
             "with station staff, and visitors are asked to notify the Network Rail Reception Desk before going onto platforms."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Network Rail, Guidelines for taking photos at stations, read 2026-12-20): 'You can take photographs at stations "
                    "provided you do not sell them on to a company or stock image agency. That is considered commercial photography. ... You are not "
                    "allowed to take photographs of security related equipment, such as CCTV cameras. Flash photography is not allowed at any time. "
                    "... Tripods should be avoided where possible. If you need to use a tripod you must speak to our station staff to ensure you are "
                    "in a safe area.'"),
    source="https://www.networkrail.co.uk/who-we-are/railway-enthusiasts/guidelines-for-taking-photos-at-stations/",
    publisher="Network Rail",
    source_type="official",
)

add(
    name="Guy's and St Thomas' NHS Foundation Trust, London: filming and photography guidance",
    id="guys-and-st-thomas-nhs-london-filming-and-photography-guidance",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="St Thomas' Hospital, Westminster Bridge Road, London, England",
    rules={"recording": "restricted"},
    summary=("Guy's and St Thomas' NHS Foundation Trust's filming and photography guidance (updated January 2026) says photography and filming are "
             "not allowed in some areas to protect patient confidentiality, and anyone found filming or photographing without permission from the "
             "communications team will be asked to leave immediately and footage or photographs may be confiscated. Approved crews must be "
             "accompanied by a staff member at all times, and no patients or staff may be filmed without proper consent."),
    date="2026-01-01", status="in_force",
    lifecycle_note=("Official text (Guy's and St Thomas' NHS Foundation Trust, Filming and photography guidance, last updated January 2026, read "
                    "2026-12-20): 'We have a duty to protect the confidentiality of our patients, so photography and filming is not allowed in some "
                    "areas. Anyone found filming or photographing without the permission of our communications team will be asked to leave "
                    "immediately and footage and photographs may be confiscated. ... No patients or staff should be filmed without obtaining proper "
                    "consent.'"),
    source="https://www.guysandstthomas.nhs.uk/news/filming-and-photography-guidance",
    publisher="Guy's and St Thomas' NHS Foundation Trust",
    source_type="official",
)

add(
    name="King's College Hospital NHS Foundation Trust, London: filming and photography policy",
    id="kings-college-hospital-nhs-london-filming-and-photography",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="King's College Hospital, Denmark Hill, London, England",
    rules={"recording": "restricted"},
    summary=("King's College Hospital NHS Foundation Trust's filming and photography guidance says the Trust reserves the right to decline filming "
             "and photography requests that interfere with hospital operations or patient and staff confidentiality. Approved film crews and "
             "photographers must be accompanied by a member of King's staff at all times, and any patients or staff who agree to be filmed must "
             "provide signed consent."),
    date=None, status="in_force",
    lifecycle_note=("Official text (King's College Hospital NHS Foundation Trust, Filming and photography, read 2026-12-20): 'Film crews and "
                    "photographers must be accompanied by a member of King's staff at all times. Infection control procedures must be adhered to and "
                    "filming personnel must be kept to a minimum to avoid interference with clinical work. Any patients or staff who agree to be "
                    "filmed must provide signed consent.'"),
    source="https://www.kch.nhs.uk/news/filming-and-photography/",
    publisher="King's College Hospital NHS Foundation Trust",
    source_type="official",
)

add(
    name="Barts Health NHS Trust, London: filming and photography at hospitals",
    id="barts-health-nhs-trust-london-filming-and-photography",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="The Royal London Hospital, Whitechapel Road, London, England",
    rules={"recording": "restricted"},
    summary=("Barts Health NHS Trust's guidance on filming and photography at its London hospitals says any filming or photography at its hospitals "
             "must be directed to the Press Office first and should not be carried out without approval. Filming or photography that may obstruct "
             "patient care is not permitted, and no patients or staff should be filmed or photographed without proper consent, even from outside "
             "the hospitals."),
    date="2020-05-29", status="in_force",
    lifecycle_note=("Official text (Barts Health NHS Trust, Filming and photography at our hospitals, read 2026-12-20): 'All requests for interviews "
                    "with patients or staff, and any filming or photography at our hospitals need to be directed to the Press Office in the first "
                    "instance, and should not be carried out without our approval. ... No patients or staff should be filmed or photographed without "
                    "the proper consent, even if done from the outside of our hospitals.'"),
    source="https://www.bartshealth.nhs.uk/news/filming-and-photography-at-our-hospitals-8372/",
    publisher="Barts Health NHS Trust",
    source_type="official",
)

# --- New York City (4 entries) ---

add(
    name="U.S. District Court for the Southern District of New York (SDNY): Local Civil Rule 1.8 on electronic equipment and recording",
    id="us-district-court-sdny-local-civil-rule-1-8-recording",
    kind="court", scope="venue", country="US", region="New York",
    geo="Daniel Patrick Moynihan United States Courthouse, 500 Pearl Street, New York, New York, United States",
    rules={"recording": "prohibited"},
    summary=("Joint Local Civil Rule 1.8 of the Southern and Eastern Districts of New York (as amended effective 2 January 2026) prohibits anyone "
             "other than court officials conducting court business, unless authorized by administrative or standing order, from bringing any camera, "
             "transmitter, receiver, recording device, cellular telephone, computer, or other electronic device into a courthouse, or taking a "
             "photograph or making an audio or video recording of any proceeding or court communication. Broadcasting or streaming proceedings is "
             "prohibited unless authorized by the presiding judge."),
    date="2026-01-02", status="in_force",
    lifecycle_note=("Official text (EDNY and SDNY Joint Local Rules As Amended, effective 2026-01-02, Local Civil Rule 1.8, read 2026-12-20): "
                    "'Unless authorized to do so by an administrative or standing order of the court, the clerk, or the district executive, no one "
                    "other than court officials engaged in the conduct of court business shall: (1) bring any camera, transmitter, receiver, "
                    "recording device, cellular telephone, computer or other electronic device into any courthouse; or (2) take a photograph or make "
                    "an audio or video recording of any proceeding or communication with the court, an employee of the court, or any person acting "
                    "at the direction of the court, including a mediator.'"),
    source="https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf",
    publisher="U.S. District Court for the Southern District of New York",
    source_type="official",
)

add(
    name="U.S. District Court for the Eastern District of New York (EDNY), Brooklyn: Local Civil Rule 1.8 on electronic equipment and recording",
    id="us-district-court-edny-brooklyn-local-civil-rule-1-8-recording",
    kind="court", scope="venue", country="US", region="New York",
    geo="Theodore Roosevelt United States Courthouse, 225 Cadman Plaza East, Brooklyn, New York, United States",
    rules={"recording": "prohibited"},
    summary=("Joint Local Civil Rule 1.8 of the Eastern and Southern Districts of New York (as amended effective 2 January 2026) prohibits anyone "
             "other than court officials conducting court business, unless authorized by administrative or standing order, from bringing any camera, "
             "transmitter, receiver, recording device, cellular telephone, computer, or other electronic device into a courthouse, or taking a "
             "photograph or making an audio or video recording of any proceeding or court communication. Broadcasting or streaming proceedings is "
             "prohibited unless authorized by the presiding judge."),
    date="2026-01-02", status="in_force",
    lifecycle_note=("Official text (EDNY and SDNY Joint Local Rules As Amended, effective 2026-01-02, Local Civil Rule 1.8, read 2026-12-20): "
                    "'Unless authorized to do so by an administrative or standing order of the court, the clerk, or the district executive, no one "
                    "other than court officials engaged in the conduct of court business shall: (1) bring any camera, transmitter, receiver, "
                    "recording device, cellular telephone, computer or other electronic device into any courthouse; or (2) take a photograph or make "
                    "an audio or video recording of any proceeding or communication with the court, an employee of the court, or any person acting "
                    "at the direction of the court, including a mediator.'"),
    source="https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf",
    publisher="U.S. District Court for the Eastern District of New York",
    source_type="official",
)

add(
    name="NewYork-Presbyterian Hospital, New York City: Patient and Visitor Conduct Protocol on filming and recording",
    id="newyork-presbyterian-hospital-new-york-filming-and-recording",
    kind="hospital", scope="organization", country="US", region="New York",
    geo="NewYork-Presbyterian / Weill Cornell Medical Center, 525 East 68th Street, New York, New York, United States",
    rules={"recording": "prohibited"},
    summary=("NewYork-Presbyterian's Patient and Visitor Conduct Protocol prohibits patients and visitors using electronic devices from recording "
             "or streaming sounds, video, or images of staff, other patients, or visitors while on hospital grounds, citing federal and state "
             "privacy restrictions. Recording any care or treatment is not permitted for personal or commercial use or social media posting, with "
             "special guidance available from the care team for Labor & Delivery patients."),
    date=None, status="in_force",
    lifecycle_note=("Official text (NewYork-Presbyterian, Patient and Visitor Conduct Protocol, read 2026-12-20): 'Due to federal and state privacy "
                    "restrictions, patients/visitors using electronic devices are prohibited from recording and/or streaming sounds, video, or images "
                    "of NewYork-Presbyterian staff, other patients, or visitors while on Hospital grounds. Recording of any care or treatment is not "
                    "permitted by patients, their family, and visitors. This includes, but is not limited to, filming for personal or commercial use "
                    "or posting on social media.'"),
    source="https://www.nyp.org/patients-visitors/patient-protocol",
    publisher="NewYork-Presbyterian Hospital",
    source_type="official",
)

add(
    name="NYU Langone Health, New York City: Statement of Patient and Visitor Responsibilities on photography and recording",
    id="nyu-langone-health-new-york-photography-and-recording",
    kind="hospital", scope="organization", country="US", region="New York",
    geo="550 First Avenue, Manhattan, New York, United States",
    rules={"recording": "prohibited"},
    summary=("NYU Langone Health's Statement of Patient and Visitor Responsibilities instructs visitors not to take pictures of patients, staff, "
             "or equipment, and states that livestreaming or recording (audio or video) of any medical service or care is not allowed."),
    date=None, status="in_force",
    lifecycle_note=("Official text (NYU Langone Health, Statement of Patient and Visitor Responsibilities PDF, read 2026-12-20): '12. Please do not "
                    "take pictures of patients, staff or equipment. Livestreaming or recording (audio or video) of any medical service or care is not "
                    "allowed.'"),
    source="https://nyulangone.org/files/statement-of-patient-responsibilities.pdf",
    publisher="NYU Langone Health",
    source_type="official",
)
