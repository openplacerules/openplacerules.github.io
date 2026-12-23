"""Phase 38 (2026-12-23): depth-first corridor coverage across San Francisco Bay Area, London, and New York City.
21 officially sourced entries deepening the three core hardware corridors (crossing 900 total registry entries):
- San Francisco Bay Area (6): Superior Court of California County of Alameda (media and recording rules),
  San Jose State University (drones and UAS compliance), City and County of San Francisco / Film SF (drone filming
  permit requirements), City of Oakland (filming with drones on city property), Oakland Arena and Oakland-Alameda
  County Coliseum (drones, cameras and video recording), and PayPal Park (cameras, audio/video recording and drones).
- London (7): London City Airport (5 km drone flight restriction zone and NATS approval), London Luton Airport
  (filming and photography permits, completing all five London airports), Emirates Stadium / Arsenal FC (2026-27
  ground regulations on drones and mobile recording), Hampstead Heath / City of London Corporation (filming,
  photography and recreational drone ban), Great Ormond Street Hospital NHS Foundation Trust (GOSH), Imperial College
  Healthcare NHS Trust (St Mary's, Charing Cross, Hammersmith, Queen Charlotte's, Western Eye), and Queen Mary
  University of London (QMUL drones guidance).
- New York City (8): Northwell Health (Policy 800.22 audiovisual recording of patients and premises, effective 2026),
  Montefiore Medical Center / Montefiore Einstein (Bronx media photography and filming consent), New York University
  (campus filming, photography and residence halls policy), Staten Island Ferry / NYC DOT (filming and photography
  permits), NYC Mayor's Office of Media and Entertainment (MOME exterior filming and photography permits), Brooklyn
  Museum (private film and photo shoots), Carnegie Hall (concert photography and recording prohibition), and New York
  State Unified Court System (22 NYCRR Part 29 section 29.1 courthouse recording ban without prior judicial permission).
Every URL was fetched live and verified on 2026-12-23. Summaries say only what the source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-23")
    E.append(kw)

# --- San Francisco Bay Area (6 entries) ---

add(
    name="Superior Court of California, County of Alameda: media, photography and recording rules",
    id="alameda-county-superior-court-media-and-recording-rules",
    kind="court", scope="venue", country="US", region="California",
    geo="1225 Fallon Street, Oakland, California, United States",
    rules={"recording": "restricted"},
    summary=("The Superior Court of California, County of Alameda states that neither court facilities nor court proceedings may be "
             "photographed, recorded, or broadcast except as provided in California Rules of Court, rule 1.150, and Local Rule 1.7. "
             "To photograph or film inside a courtroom, visitors or media must obtain written permission from the judicial officer "
             "assigned to the proceeding by submitting Judicial Council forms MC-500 and MC-510 with the clerk in that courtroom. "
             "Requests to film empty courtrooms or any other location within a courthouse or court facility must be directed to the "
             "Supervising Judge of the proposed courthouse or Department 1 of the Rene C. Davidson Courthouse."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Superior Court of California, County of Alameda, Media Information, read 2026-12-23): "
                    "'Neither court facilities nor court proceedings may be photographed, recorded, or broadcast except as provided "
                    "in California Rule of Court, rule 1.150, and Local Rule 1.7.' 'To photograph or film inside a courtroom, you "
                    "must obtain written permission from the judicial officer assigned to the proceeding.'"),
    source="https://www.alameda.courts.ca.gov/general-information/media-information",
    publisher="Superior Court of California, County of Alameda",
    source_type="official",
)

add(
    name="San Jose State University (SJSU): drones and unmanned aircraft systems compliance",
    id="san-jose-state-university-sjsu-drones-compliance",
    kind="university", scope="venue", country="US", region="California",
    geo="San Jose State University, San Jose, California, United States",
    rules={"drones": "restricted"},
    summary=("San Jose State University's Research Foundation compliance guidance states that all manned or unmanned aircraft are "
             "subject to Federal Aviation Administration (FAA) rules and regulations, and FAA approval is required for any use of "
             "an unmanned aircraft system (UAS). Use of drones in SJSU research projects requires prior approval from the Office of "
             "Research, and public universities intending to operate a UAS for non-commercial governmental research functions must "
             "apply for an FAA Certificate of Authorization (COA), whereas educational or training uses are treated as commercial "
             "and are not eligible for public-use COAs."),
    date=None, status="in_force",
    lifecycle_note=("Official text (San Jose State University Research Foundation, Drones Compliance, read 2026-12-23): "
                    "'FAA approval is required for any use of an unmanned aircraft system (UAS). Violations are subject to severe "
                    "federal penalties. Use of drones in SJSU research projects require prior approval from the Office of Research.'"),
    source="https://sjsu.edu/researchfoundation/about/osp/pre-award/submitting-proposals/compliance/drones.php",
    publisher="San Jose State University Research Foundation",
    source_type="official",
)

add(
    name="City and County of San Francisco (Film SF): filming with drones on, from, within and over city streets",
    id="san-francisco-film-sf-drone-filming-permit-requirements",
    kind="airspace", scope="jurisdiction", country="US", region="California",
    geo="San Francisco City Hall, San Francisco, California, United States",
    rules={"drones": "restricted"},
    summary=("Film SF (San Francisco Film Commission) states that permits are required to shoot with a drone on, from, within, and "
             "over City of San Francisco streets, and all drone requests are reviewed on a case-by-case basis. Applicants must "
             "submit a detailed flight plan (including flight dates, times, and a 1 nautical mile location map), hold FAA Part 107 "
             "Remote Pilot certification and FAA drone registration, and carry separate Unmanned Aircraft Systems (UAS) insurance "
             "of at least $2,000,000 aggregate naming the City and County of San Francisco and the Port of San Francisco as "
             "additional insured."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Film SF / SF.gov, Use a drone for your film shoot and Requirements to film with a drone, read "
                    "2026-12-23): 'Permits are required to shoot with a drone on, from, within, and over City of San Francisco "
                    "streets.' 'We review all drone requests on a case-by-case basis.' 'The UAS insurance must have at minimum: "
                    "$2,000,000 aggregate with coverage for damage to person and property.'"),
    source="https://www.sf.gov/use-drone-your-film-shoot",
    publisher="City and County of San Francisco (Film SF)",
    source_type="official",
)

add(
    name="City of Oakland (Oakland Film Office): filming with drones on, from, within and over city property",
    id="city-of-oakland-filming-with-drones-permit-policy",
    kind="airspace", scope="jurisdiction", country="US", region="California",
    geo="1 Frank H. Ogawa Plaza, Oakland, California, United States",
    rules={"drones": "restricted"},
    summary=("The City of Oakland Film Office requires permits for all drone flight on, from, within, and over City property. "
             "Unmanned Aircraft System (drone) film permitting is reviewed on a case-by-case basis, and applicants must submit a "
             "permit application along with a detailed flight plan, drone insurance, a Pilot's License or Remote Pilot Certificate, "
             "and a Drone Registration Certificate."),
    date=None, status="in_force",
    lifecycle_note=("Official text (City of Oakland Film Office, Filming with Drones in Oakland, read 2026-12-23): "
                    "'Unmanned Aircraft System (Drones) Film Permitting will be reviewed on a case-by-case basis. Permits are "
                    "required for all drone flight on, from, within, and over City property.'"),
    source="https://www.oaklandca.gov/Business/Oakland-Economic-Development/Film-Office/Film-Office-Production-Planner-Check-List/Filming-with-Drones-in-Oakland",
    publisher="City of Oakland",
    source_type="official",
)

add(
    name="Oakland Arena and Oakland-Alameda County Coliseum: drones, cameras and video recording policy",
    id="oakland-arena-and-coliseum-drones-and-cameras-policy",
    kind="venue", scope="venue", country="US", region="California",
    geo="Oakland Arena, Oakland, California, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Oakland Arena and Oakland-Alameda County Coliseum strictly prohibit the operation of drones, unmanned aircraft, and "
             "remote-controlled aircraft anywhere on, around, or over the premises without advance written consent, noting that "
             "violators may be subject to civil and criminal penalties. The prohibited items list also bans drones, video cameras, "
             "and still cameras with lenses longer than 3 inches (while extended); still cameras with lenses shorter than 3 inches "
             "are subject to event-specific camera policies."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Oakland Arena, Prohibited Items, read 2026-12-23): 'The operation of drones, unmanned aircraft "
                    "and remote controlled aircraft anywhere on, around or over the premises is strictly prohibited without the "
                    "advanced written consent of Oakland Arena & Oakland-Alameda County Coliseum. Violators may be subject to civil "
                    "and criminal penalties.' Prohibited items include 'Drones', 'Video Cameras', and 'Still Cameras With Lenses "
                    "Longer Than 3\" (While Extended)'."),
    source="https://www.theoaklandarena.com/plan/prohibited-items",
    publisher="Oakland Arena & Oakland-Alameda County Coliseum",
    source_type="official",
)

add(
    name="PayPal Park stadium (San Jose): cameras, audio and video recording, and drones policy",
    id="paypal-park-san-jose-cameras-recording-and-drones",
    kind="venue", scope="venue", country="US", region="California",
    geo="PayPal Park, San Jose, California, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("PayPal Park's A-Z Guide (published by Bay FC) permits personal photography inside the stadium provided guests do not "
             "stand in aisles or walkways or obstruct others, but states that any audio and/or video recording violates NWSL "
             "policies and is not permitted. Professional and commercial-grade cameras, tripods, photographic support tools, "
             "professional lenses longer than 8 inches, and remote-controlled and unmanned aircraft systems (drones) are prohibited "
             "at the stadium."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Bay FC, PayPal Park A-Z Guide, read 2026-12-23): 'Personal photography is permitted at PayPal "
                    "Park. Professional and commercial-grade cameras are not allowed. Any audio and/or video recording violates "
                    "NWSL policies and is not permitted.' Prohibited/Restricted Items include 'Remote-controlled and unmanned "
                    "aircraft systems (drones)'."),
    source="https://bayfc.com/paypal-park/a-z/",
    publisher="Bay FC (PayPal Park)",
    source_type="official",
)

# --- London (7 entries) ---

add(
    name="London City Airport (LCY): 5 km drone flight restriction zone and NATS approval",
    id="london-city-airport-lcy-5km-drone-flight-restriction-zone",
    kind="airport", scope="radius", country="GB", region="England",
    geo="London City Airport, London, United Kingdom",
    radius_m=5000,
    rules={"drones": "restricted"},
    summary=("London City Airport states that a 5 km flight restriction zone (FRZ) surrounds the airport, stretching from Canary "
             "Wharf in the west to Thamesmead in the east and from Woolwich in the south to East Ham in the north. Any unmanned "
             "aerial vehicle (UAV) or UAS used within London City Airport aerodrome space, whether commercial or privately owned, "
             "must be documented and approved by LCY and NATS. Drone pilots inside the FRZ must apply for NATS Non-Standard Flight "
             "(NSF) approval at least 21 days before the flight (applications under 7 days may not be processed), including for "
             "flights outside LCY operating hours."),
    date=None, status="in_force",
    lifecycle_note=("Official text (London City Airport, Drone Safety, read 2026-12-23): 'Any unmanned aerial vehicle (UAV) or "
                    "system (UAS) used within London City Airport aerodrome space - for commercial reasons or privately owned - "
                    "must be documented and approved by LCY and NATS.' 'There is a 5km flight restriction zone (FRZ) around London "
                    "City Airport.' 'Drone pilots within the flight restriction zone (FRZ) must apply for NATS Non-Standard Flight "
                    "(NSF) approval a minimum of 21 days before the flight.'"),
    source="https://www.londoncityairport.com/corporate/environment/safeguarding/drone-safety",
    publisher="London City Airport",
    source_type="official",
)

add(
    name="London Luton Airport (LLA): filming and photography permits",
    id="london-luton-airport-lla-filming-and-photography-permits",
    kind="airport", scope="venue", country="GB", region="England",
    geo="London Luton Airport, Luton, United Kingdom",
    rules={"recording": "restricted"},
    summary=("London Luton Airport requires a filming and photography permit application through its Media Centre for filming or "
             "photography across airport areas such as the check-in hall, departures lounge, gate areas, runway views, retail "
             "units, or car parks. Filming permission is subject to airport operational requirements and approval of the permit, "
             "and filming on the airfield requires an additional permit from the Airside Safety Department."),
    date=None, status="in_force",
    lifecycle_note=("Official text (London Luton Airport Media Centre, Filming and Photography, read 2026-12-23): 'Filming on the "
                    "airfield will take longer to arrange and requires an additional permit from the Airside Safety Department.' "
                    "'I understand that filming permission is subject to airport operational requirements and approval of this "
                    "permit.'"),
    source="https://mediahub.london-luton.co.uk/filming-and-photography",
    publisher="London Luton Airport",
    source_type="official",
)

add(
    name="Emirates Stadium (Arsenal FC, London): 2026-27 ground regulations on drones and mobile recording",
    id="emirates-stadium-arsenal-ground-regulations-drones-and-recording",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Emirates Stadium, London, United Kingdom",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Arsenal FC's 2026-27 Emirates Stadium Ground Regulations list drones and selfie sticks among prohibited items whose "
             "possession may result in refusal of entry or ejection. Under Condition 17, mobile telephones and other mobile "
             "devices are permitted only for personal and private use, excluding any commercial capture, recording, or "
             "transmission and prohibiting publishing or making captured material available to third parties including via social "
             "networking sites. Under Condition 18, bringing or using other equipment or technology capable of capturing, "
             "recording, or transmitting match or ground material is prohibited and subject to confiscation."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Arsenal FC, Ground Regulations 2026-27 PDF, read 2026-12-23): Prohibited items list includes "
                    "'selfie sticks' and 'drones'. Condition 17: 'Mobile telephones and other mobile devices are permitted within "
                    "the Ground PROVIDED THAT (a) they are used for personal and private use only... and (b) no Material that is "
                    "captured, logged, recorded, transmitted, played, issued, shown or otherwise communicated by a mobile "
                    "telephone or other mobile device may be published or otherwise made available to any third parties including, "
                    "without limitation, via social networking sites.'"),
    source="https://assets.arsenal.com/prod/files/file/gm-af9d6ccd-6b99-4cf1-bbaa-4aeffcca3191-ground-regulations-26-27-clean.pdf",
    publisher="The Arsenal Football Club Limited",
    source_type="official",
)

add(
    name="Hampstead Heath (City of London Corporation): filming, photography and recreational drone ban",
    id="hampstead-heath-london-filming-photography-and-drones",
    kind="park", scope="venue", country="GB", region="England",
    geo="Hampstead Heath, London, United Kingdom",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The City of London Corporation states (updated 29 July 2026) that recreational drone flying is not permitted on "
             "Hampstead Heath in order to protect wildlife, visitors' privacy, and the tranquillity of the Heath. Commercial, "
             "student, wedding, engagement, and portrait filming or photography shoots require permission and a licence from the "
             "Hampstead Heath Team, with at least £5 million Public Liability Insurance and a 14-working-day response window."),
    date="2026-07-29", status="in_force",
    lifecycle_note=("Official text (City of London Corporation, Filming and photography in Hampstead Heath, updated 2026-07-29, "
                    "read 2026-12-23): 'To protect wildlife, visitors' privacy and the tranquillity of the Heath, recreational "
                    "drone flying is not permitted on Hampstead Heath.' 'you need permission to film or take photos so please "
                    "apply for a permit below.'"),
    source="https://www.cityoflondon.gov.uk/things-to-do/green-spaces/hampstead-heath/filming-and-photography-at-hampstead-heath",
    publisher="City of London Corporation",
    source_type="official",
)

add(
    name="Great Ormond Street Hospital for Children NHS Foundation Trust (GOSH, London): filming and photography policy",
    id="great-ormond-street-hospital-gosh-london-filming-and-photography",
    kind="hospital", scope="venue", country="GB", region="England",
    geo="Great Ormond Street Hospital, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Great Ormond Street Hospital for Children NHS Foundation Trust states that no filming or photography may take place "
             "within the hospital without the direct consent of the press office. Approved crews and photographers must be "
             "accompanied at all times by a member of the press team while on site, all patients and families must give written "
             "consent to be part of any filming or photography, and the hospital does not accommodate general location filming or "
             "student filming."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Great Ormond Street Hospital for Children NHS Foundation Trust, Press office, read 2026-12-23): "
                    "'No filming or photography can take place within the hospital without the direct consent of the press office. "
                    "Crews and photographers must be accompanied at all times by a member of the press team whilst on site.' "
                    "'All patients and families must give written consent to be part of any filming or photography.'"),
    source="https://www.gosh.nhs.uk/press-office/",
    publisher="Great Ormond Street Hospital for Children NHS Foundation Trust",
    source_type="official",
)

add(
    name="Imperial College Healthcare NHS Trust (London): filming and photography permission policy",
    id="imperial-college-healthcare-nhs-trust-london-filming-and-photography",
    kind="hospital", scope="organization", country="GB", region="England",
    geo="St Mary's Hospital, Praed Street, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Imperial College Healthcare NHS Trust (operating London hospitals including St Mary's, Charing Cross, Hammersmith, "
             "Queen Charlotte's and Chelsea, and Western Eye) requires anyone wishing to film or take photographs at one of its "
             "hospitals to obtain prior permission from the press office in order to protect patient confidentiality. Filming and "
             "photography are subject to strict patient consent, confidentiality, and infection control protocols, general "
             "location or student filming is not accommodated, and anyone found filming or taking photographs without permission "
             "will be asked to leave immediately and footage or photographs may be confiscated."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Imperial College Healthcare NHS Trust, Press office, read 2026-12-23): 'If you would like to "
                    "film or take photographs at one of our hospitals you must obtain permission from our press office. This is in "
                    "order to protect patient confidentiality.' 'Anyone who is found filming or taking photographs at our hospitals "
                    "without permission will be asked to leave immediately, and footage and photographs may be confiscated.'"),
    source="https://www.imperial.nhs.uk/contact-and-find-us/press-office",
    publisher="Imperial College Healthcare NHS Trust",
    source_type="official",
)

add(
    name="Queen Mary University of London (QMUL): drones and unmanned aircraft health and safety guidance",
    id="queen-mary-university-of-london-qmul-drones-guidance",
    kind="university", scope="venue", country="GB", region="England",
    geo="Queen Mary University of London, Mile End Road, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("Queen Mary University of London's Health and Safety Directorate governs the use of drones for Queen Mary activities, "
             "whether carried out directly by university staff or students or by external contractors acting on the university's "
             "behalf. Operations must follow the Queen Mary Guidance for the Use of Drones and complete a site-specific risk "
             "assessment adapted from the university's Drones Risk Assessment Template."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Queen Mary University of London, Health and Safety Directorate - Drones, read 2026-12-23): "
                    "'The following health and safety guidance has been developed for the use of drones in relation to Queen Mary "
                    "activities. In addition, there is a generic risk assessment that can be used and adapted to suit the activity "
                    "for which it is being used.'"),
    source="https://www.qmul.ac.uk/hsd/a-z/drones/Drones",
    publisher="Queen Mary University of London",
    source_type="official",
)

# --- New York City (8 entries) ---

add(
    name="Northwell Health (New York City and NY): Policy 800.22 audiovisual recording of patients and premises",
    id="northwell-health-new-york-policy-800-22-audiovisual-recording",
    kind="hospital", scope="zones", country="US", region="New York",
    geo="Lenox Hill Hospital, New York, New York, United States",
    rules={"recording": "restricted"},
    zones=[
        {"name": "Clinical care settings", "rules": {"recording": "restricted"}},
        {"name": "Non-clinical care settings", "rules": {"recording": "restricted"}},
    ],
    summary=("Northwell Health System Policy #800.22 (Audiovisual Recording of Patients and Premises for Non-Treatment Purposes, "
             "approved 19 March 2026 and implemented 6 May 2026, covering NYC facilities including Lenox Hill Hospital, Staten "
             "Island University Hospital, and Long Island Jewish Medical Center) permits still photography by a patient or a "
             "patient's family or visitor for personal use in clinical care settings only with provider permission, and prohibits "
             "all audiovisual recording or live streaming in any clinical care setting without written consent. In non-clinical "
             "care settings, still photography is permitted only if no other patients, employees, or visitors are captured. "
             "Recordings may never interfere with patient care or compromise patient privacy."),
    date="2026-05-06", status="in_force",
    lifecycle_note=("Official text (Northwell Health System Policy #800.22, approved 2026-03-19, implemented 2026-05-06, read "
                    "2026-12-23): 'Still photography by the patient, or patient's family/visitor, is permitted for their own "
                    "personal use in clinical care settings upon provider permission; however, there shall be no audiovisual "
                    "recording or live streaming in any clinical care setting without written consent. Still photography is "
                    "permissible in non-clinical care settings so long as no other patients, employees or visitors are captured in "
                    "the photograph.'"),
    source="https://www.northwell.edu/sites/northwell.edu/files/2026-04/800.22-audiovisual-recording-of-patients-and-premises-04-30-2026.pdf",
    publisher="Northwell Health",
    source_type="official",
)

add(
    name="Montefiore Medical Center / Montefiore Einstein (Bronx, New York City): media photography and filming consent policy",
    id="montefiore-medical-center-bronx-nyc-media-photography-policy",
    kind="hospital", scope="venue", country="US", region="New York",
    geo="111 East 210th Street, Bronx, New York, United States",
    rules={"recording": "restricted"},
    summary=("Montefiore Medical Center (Montefiore Einstein) in the Bronx requires permission on a Montefiore Legal "
             "Department-approved media consent form before any questions are asked or film, videotape, or still cameras are used "
             "with any patient. Media photography of a patient may be permitted by Montefiore PR only if the doctor considers that "
             "the patient's condition will not be jeopardized and the patient (or parent or legal guardian for a minor) gives "
             "written consent on a Montefiore consent form."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Montefiore Einstein, Media Policy, read 2026-12-23): 'For all patients, permission to "
                    "interview or photograph must be given by using the Montefiore Legal Department-approved media consent form "
                    "before any questions are asked or film, videotape or still cameras are used.'"),
    source="https://www.montefiore.org/news/media-policy",
    publisher="Montefiore Einstein",
    source_type="official",
)

add(
    name="New York University (NYU): campus filming, photography and residence halls policy",
    id="new-york-university-nyu-campus-filming-and-photography",
    kind="university", scope="zones", country="US", region="New York",
    geo="70 Washington Square South, New York, NY 10012, United States",
    rules={"recording": "restricted"},
    zones=[
        {"name": "University residence halls", "rules": {"recording": "prohibited"}},
        {"name": "Exterior and interior campus locations", "rules": {"recording": "restricted"}},
    ],
    summary=("New York University's Locations and Licensing FAQ states that filming or still photography on NYU campus locations "
             "requires an NYU-issued location agreement and proof of insurance naming NYU as additional insured (including at "
             "least $3,000,000 per occurrence Commercial General Liability coverage) prior to filming. To protect student safety "
             "and privacy, filming is generally not permitted in any NYU residence hall unless express advance permission has been "
             "granted by the Office of Residential Life and Housing Services."),
    date=None, status="in_force",
    lifecycle_note=("Official text (New York University, Locations and Licensing: FAQ, read 2026-12-23): 'NYU requires that the "
                    "University be named as an additional insured on your policy, and that proof of coverage be provided prior to "
                    "filming.' 'To protect the safety and privacy of our students, filming is generally not permitted in any of our "
                    "residence halls unless express permission from the Office of Residential Life and Housing Service has been "
                    "granted in advance.'"),
    source="https://www.nyu.edu/about/leadership-university-administration/organization-directory/public-affairs/locations-and-licensing/locations-and-licensing--frequently-asked-questions.html",
    publisher="New York University",
    source_type="official",
)

add(
    name="Staten Island Ferry (NYC DOT transit): filming and photography permits on ferries and in terminals",
    id="staten-island-ferry-nyc-dot-filming-and-photography-permits",
    kind="transit", scope="venue", country="US", region="New York",
    geo="Whitehall Ferry Terminal, New York, New York, United States",
    rules={"recording": "restricted"},
    summary=("The New York City Department of Transportation (NYC DOT) requires permits for film or photo shoots on the Staten "
             "Island Ferry or inside the Whitehall and St. George Terminals. Permit applications take three to five business days "
             "to process, a select number of permits are issued on a first-come, first-served basis, and approval is not "
             "guaranteed."),
    date=None, status="in_force",
    lifecycle_note=("Official text (NYC DOT, Staten Island Ferry Advertising & Permits, read 2026-12-23): 'Permits are required "
                    "for film or photo shoots in the terminals or on the ferry. Application processing takes three to five business "
                    "days.' 'A select number of permits are issued on a first-come, first-served basis. Approval is not guaranteed.'"),
    source="https://www.nyc.gov/html/dot/html/ferrybus/sif-advertise-permits.shtml",
    publisher="New York City Department of Transportation",
    source_type="official",
)

add(
    name="New York City Mayor's Office of Media and Entertainment (MOME): exterior filming and photography permit rules",
    id="nyc-mome-exterior-filming-and-photography-permit-rules",
    kind="local_government", scope="jurisdiction", country="US", region="New York",
    geo="New York City Hall, New York, New York, United States",
    rules={"recording": "restricted"},
    summary=("Under Sections 9-01 and 9-02 of New York City's film permit rules administered by the Mayor's Office of Media and "
             "Entertainment (MOME), permits are generally not required for casual photographers, tourists, credentialed media, or "
             "shoots using only a hand-held camera, a camera on a tripod, and hand-held equipment on a City sidewalk, bridge "
             "walkway, or park without asserting exclusive use of City property, using prop weapons/vehicles/stunts/police "
             "uniforms, or requesting production parking. Productions exceeding those limits require a Film Office permit."),
    date=None, status="in_force",
    lifecycle_note=("Official text (NYC Mayor's Office of Media and Entertainment, When a Permit is Required, read 2026-12-23): "
                    "'Generally, permits are not required for casual photographers, tourists or credentialed members of the media.' "
                    "'Standing on a City sidewalk, walkway of a City bridge or within a City park while using a hand-held camera "
                    "and not otherwise asserting exclusive use of City property is NOT an activity that requires a permit.'"),
    source="https://www.nyc.gov/site/mome/permits/when-permit-required.page",
    publisher="New York City Mayor's Office of Media and Entertainment",
    source_type="official",
)

add(
    name="Brooklyn Museum (New York City): private film and photo shoots",
    id="brooklyn-museum-new-york-film-and-photo-shoots",
    kind="museum", scope="venue", country="US", region="New York",
    geo="Brooklyn Museum, Brooklyn, New York, United States",
    rules={"recording": "restricted"},
    summary=("The Brooklyn Museum requires professional location managers and scouts to arrange on-site film and photo shoots "
             "in advance through the Museum (filmshoots@brooklynmuseum.org) with details of project scope, dates, locations, "
             "and crew size. Private on-site film and photo shoots may be scheduled only on days and times when the Museum is "
             "closed to the public."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Brooklyn Museum, Film and photo shoots, read 2026-12-23): 'Film and photo shoots can be held "
                    "on days and times that the Museum is closed to the public.'"),
    source="https://www.brooklynmuseum.org/film-photo-shoots",
    publisher="Brooklyn Museum",
    source_type="official",
)

add(
    name="Carnegie Hall (New York City): concert photography and recording prohibition",
    id="carnegie-hall-new-york-photography-and-recording-policy",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Carnegie Hall, New York, New York, United States",
    rules={"recording": "restricted"},
    summary=("Carnegie Hall's visitor FAQs state that photos may only be taken with handheld devices when a performance is not in "
             "progress. Photographic, sound, or video recording of any performance without the written permission of Carnegie Hall "
             "is strictly prohibited, and unauthorized photographs, video, or other recordings may be deleted at Carnegie Hall's "
             "discretion."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Carnegie Hall, Carnegie Hall FAQs, read 2026-12-23): 'photos can only be taken with handheld "
                    "devices when the performance isn't in progress. Photographic, sound, or video recording of any performance "
                    "without the written permission of Carnegie Hall is strictly prohibited. Unauthorized photographs, video, or "
                    "other recordings may be deleted at Carnegie Hall's discretion.'"),
    source="https://www.carnegiehall.org/Visit/Carnegie-Hall-FAQs",
    publisher="Carnegie Hall",
    source_type="official",
)

add(
    name="New York State Unified Court System (22 NYCRR section 29.1): photographing, recording and broadcasting in courthouses",
    id="new-york-state-courts-22-nycrr-29-1-courthouse-recording",
    kind="court", scope="jurisdiction", country="US", region="New York",
    geo="60 Centre Street, New York, New York, United States",
    rules={"recording": "prohibited"},
    summary=("Under New York's Rules of the Chief Judge (22 NYCRR section 29.1(a)), taking photographs, films, or videotapes, or "
             "audiotaping, broadcasting, or telecasting in any New York State courthouse (including any courtroom, office, or "
             "hallway), at any time or on any occasion, whether or not the court is in session, is forbidden unless prior "
             "permission is obtained from the Chief Administrator of the Courts (or designee), or from the Chief Judge of the "
             "Court of Appeals or the presiding justice of an Appellate Division for their respective courts."),
    date=None, status="in_force",
    lifecycle_note=("Official regulation (22 NYCRR section 29.1(a), read via Cornell LII 2026-12-23): 'Taking photographs, films "
                    "or videotapes, or audiotaping, broadcasting or telecasting, in a courthouse including any courtroom, office "
                    "or hallway thereof, at any time or on any occasion, whether or not the court is in session, is forbidden, "
                    "unless permission of the Chief Administrator of the Courts or a designee of the Chief Administrator is first "
                    "obtained'."),
    source="https://www.law.cornell.edu/regulations/new-york/22-NYCRR-29.1",
    publisher="New York State Unified Court System (via Cornell LII)",
    source_type="official",
)
