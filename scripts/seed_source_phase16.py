"""Phase 16 (2026-12-06): US state drone laws, state parks, campus rules (US and UK), and UK venues.
Each read from its official page on 2026-12-06. Summaries say only what the page says; anything else is "not stated".
Statewide drone statutes that only apply near particular facilities are list-only (no map geometry)."""
E = []

def add(**kw):
    E.append(kw)

add(name="United States sporting events drone restriction (FAA FDC NOTAM 4/3621)", id="united-states-sporting-events-drone-restriction-faa-fdc-4-3621",
    kind="airspace", scope="jurisdiction", country="US", region=None,
    rules={"drones": "prohibited"},
    summary="FAA FDC NOTAM 4/3621 (special security instructions under 14 CFR 99.7, airspace classified as national defense airspace) prohibits all aircraft operations, including unmanned and remote-controlled aircraft and parachute jumping, within 3 nautical miles and up to and including 3,000 ft above ground level of any stadium with seating for 30,000 or more people where a regular or post-season Major League Baseball, National Football League or NCAA Division One football game is occurring, from one hour before the scheduled time of the event until one hour after it ends. It also applies to NASCAR Sprint Cup, Indy Car and Champ Series races (not qualifying or pre-race events). Flights for the event's or venue's operational purposes and broadcast coverage for the rights holder need an approved FAA airspace waiver. The restriction does not apply to aircraft authorized by and in contact with ATC, Department of Defense, law enforcement or air ambulance flights. Listed without a map area because it applies at qualifying stadiums only during events.",
    status="in_force", date="2014-10-27",
    lifecycle_note="Official text (FDC NOTAM 4/3621, as published by the FAA Safety Team on faasafety.gov, read 2026-12-06): \"ALL AIRCRAFT OPERATIONS; INCLUDING PARACHUTE JUMPING, UNMANNED AIRCRAFT AND REMOTE CONTROLLED AIRCRAFT, ARE PROHIBITED WITHIN A 3 NMR UP TO AND INCLUDING 3000 FT AGL OF ANY STADIUM HAVING A SEATING CAPACITY OF 30,000 OR MORE PEOPLE WHERE EITHER A REGULAR OR POST SEASON MAJOR LEAGUE BASEBALL, NATIONAL FOOTBALL LEAGUE, OR NCAA DIVISION ONE FOOTBALL GAME IS OCCURRING.\" The NOTAM is marked permanent (1410271420-PERM). faa.gov's stadium page refused the registry's fetcher; check it and tfr.faa.gov before flying.",
    source="https://www.faasafety.gov/files/notices/2014/Oct/NEW_Sporting_Event_4-3621.pdf",
    publisher="Federal Aviation Administration (FAA Safety Team)")

add(name="Florida: drones over critical infrastructure and schools (s. 330.41, F.S.)", id="florida-drones-critical-infrastructure-and-schools-s-330-41",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Florida",
    rules={"drones": "restricted"},
    summary="Section 330.41 of the Florida Statutes (Protection of Critical Infrastructure Facilities) says a person may not knowingly or willfully operate a drone over a critical infrastructure facility (unless for a commercial purpose authorized by and in compliance with FAA regulations), let a drone contact such a facility, or let it come close enough to interfere with or disturb its operations; this is a third-degree felony. Critical infrastructure facilities include power generation or transmission facilities and substations and other listed sites, if fenced or signed against entry. A person also may not knowingly or willfully operate a drone over a public or private school serving students from voluntary prekindergarten through grade 12, or let a drone contact a school (a second-degree misdemeanor for a first offense). The section also bars using drones to harass on private property, state wildlife management lands and shooting ranges, and has rules for agricultural lands. Exceptions include government entities, law enforcement complying with s. 934.50, and facility owners or people with their written consent. Listed without a map area because it applies only at the facilities it names.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (s. 330.41(4)(a) and (5)(a), Florida Statutes 2026, read 2026-12-06 on flsenate.gov): \"A person may not knowingly or willfully: 1. Operate a drone over a critical infrastructure facility, unless the operation is for a commercial purpose and is authorized by and in compliance with Federal Aviation Administration regulations\" and \"A person may not knowingly or willfully: 1. Operate a drone over a public or private school serving students in any grade from voluntary prekindergarten through grade 12\". Subsection (3) reserves drone regulation to the state, so cities and counties may not adopt their own drone operation ordinances except as the statute allows.",
    source="https://www.flsenate.gov/Laws/Statutes/2026/330.41",
    publisher="Florida Legislature (Florida Statutes)")

add(name="Arizona: unlawful drone operation near critical facilities, ticketed events and schools (A.R.S. 13-3729)", id="arizona-unlawful-drone-operation-a-r-s-13-3729",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Arizona",
    rules={"drones": "restricted"},
    summary="Arizona Revised Statutes 13-3729 makes it unlawful to operate a model or civil unmanned aircraft in a way prohibited by federal aviation law or that interferes with law enforcement, firefighter or emergency services operations; to use a drone to intentionally photograph or loiter over or near a critical facility (refineries, chemical plants, water and wastewater facilities including dams, power plants and substations, high-voltage lines, communication towers, gas facilities and others) in furtherance of a crime; to intentionally operate a civil (non-hobby) drone within 5,280 feet of, or 5,280 feet above, a ticketed entertainment event without written consent from whoever has legal authority over the event (with listed exceptions); and, for hobby or recreational flyers, to intentionally photograph or loiter 200 feet or less above a non-residential K-12 school property after posted notice and a request to leave. FAA-authorized operations that comply with their authorization and first responders acting officially are exempt. Listed without a map area because it applies only at the places it names.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (A.R.S. 13-3729(C), read 2026-12-06 on azleg.gov): \"It is unlawful for a person to intentionally operate a civil unmanned aircraft within five thousand two hundred eighty feet of or within five thousand two hundred eighty feet above a ticketed entertainment event unless the person: 1. Obtains written consent from another person with legal authority over the ticketed entertainment event.\" Violations of (A) or (C) are class 1 misdemeanors; (B) is a class 6 felony.",
    source="https://www.azleg.gov/ars/13/03729.htm",
    publisher="Arizona State Legislature (Arizona Revised Statutes)")

add(name="Delaware: unlawful use of drones over large events and critical infrastructure (11 Del. C. 1334)", id="delaware-unlawful-use-of-drones-11-del-c-1334",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Delaware",
    rules={"drones": "restricted"},
    summary="Title 11, section 1334 of the Delaware Code says no person shall knowingly operate, direct or program an unmanned aircraft system to fly over any sporting event, concert, automobile race, festival or other event with more than 1,500 people in attendance; over any critical infrastructure (refineries, chemical and fuel storage, electric substations and power plants, military facilities, ports, rail yards, drinking water facilities, correctional facilities, government buildings and public safety buildings); over any incident where first responders are actively engaged; or to harass or invade the privacy of a person on private property, or breach a protective order. Exemptions cover law enforcement, flights over property with the owner's or occupier's written permission, higher-education flights complying with FAA rules, and commercial or other operators authorized by the FAA. A first offense is an unclassified misdemeanor. Listed without a map area because it applies only at the events and sites it names.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (11 Del. C. § 1334(b), read 2026-12-06 on delcode.delaware.gov): \"Except as provided in this section, no person shall knowingly operate, direct, or program an unmanned aircraft system to fly: (1) Over any sporting event, concert, automobile race, festival, or other event at which more than 1500 people are in attendance; or (2) Over any critical infrastructure\". Subsection (e) reserves drone regulation to the state.",
    source="https://delcode.delaware.gov/title11/c005/sc07/index.html",
    publisher="Delaware General Assembly (Delaware Code)")

add(name="Nevada: drones near critical facilities and within 5 miles of an airport (NRS 493.109)", id="nevada-drones-critical-facilities-and-airports-nrs-493-109",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Nevada",
    rules={"drones": "restricted"},
    summary="NRS 493.109 says a person shall not operate an unmanned aerial vehicle within a horizontal distance of 500 feet or a vertical distance of 250 feet from a critical facility without the written consent of its owner, or within 5 miles of an airport unless the person has the consent of the airport authority or operator or an FAA waiver, exemption or other authorization, and carries documentation of it while flying. 'Airport' here means a public-use airport owned or operated by or for a city, county, town, municipal corporation or airport authority. A violation is a misdemeanor. Listed without a map area because it applies near particular facilities and airports.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (NRS 493.109(1), read 2026-12-06 on leg.state.nv.us): \"A person shall not operate an unmanned aerial vehicle within: (a) A horizontal distance of 500 feet or a vertical distance of 250 feet from a critical facility without the written consent of the owner of the critical facility. (b) Except as otherwise provided in subsection 2, 5 miles of an airport.\"",
    source="https://www.leg.state.nv.us/NRS/NRS-493.html",
    publisher="Nevada Legislature (Nevada Revised Statutes)")

add(name="Oregon State Parks and ocean shore (drone operations)", id="oregon-state-parks-and-ocean-shore-drones",
    kind="park", scope="organization", country="US", region="Oregon",
    rules={"drones": "restricted"},
    summary="Oregon Parks and Recreation Department says Oregon state park properties and the ocean shore are closed to drone (UAS) operations unless approved by permit. From 8 August 2026 a published list of properties is open to drone use without a permit (among them Sumpter Valley Dredge, Ontario State Recreation Site, LL Stub Stewart State Park for day use, Sunset Beach, Manhattan Beach, Bob Straub State Park and Seven Devils State Recreation Site), and even there operation is only allowed within designated UAS operation areas. OPRD adopted its drone rules effective 1 May 2026; FAA rules also apply. Recording and camera glasses are not stated.",
    status="in_force", date="2026-05-01", effective_from="2026-05-01",
    lifecycle_note="Official text (stateparks.oregon.gov, 'Drone operations in state parks', read 2026-12-06): \"Oregon State Park properties and the ocean shore are closed to drone (UAS) operations, unless approved by permit. Beginning August 8, 2026 the properties listed above will be open for drone use without a permit.\" and \"UAS operation is only allowed within designated UAS Operation Areas published by OPRD.\" OPRD says more properties may open, listed 30 days in advance.",
    source="https://stateparks.oregon.gov/index.cfm?do=v.page&id=97",
    publisher="Oregon Parks and Recreation Department")

add(name="Maine State Parks and Historic Sites (drones)", id="maine-state-parks-and-historic-sites-drones",
    kind="park", scope="organization", country="US", region="Maine",
    rules={"drones": "prohibited"},
    summary="The Maine Bureau of Parks and Lands' drone policy says the general use of drones (UAS) is prohibited in Maine State Parks, Historic Sites and DACF boat launches without direct oversight and guidance of an approved law enforcement agency or a Special Activity Permit, and commercial use of drones is prohibited. Special Activity Permits may be issued in rare circumstances through the park's regional office, with liability insurance naming the State. Law enforcement may oversee drone use for search and rescue missions or training. Recording and camera glasses are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (Maine State Park Policy, 'Drones, Unmanned Aircraft System (UAS)', read 2026-12-06 on maine.gov): \"The general use of drones (UAS) is prohibited in Maine State Parks, Historic Sites, or DACF Boat Launches without direct oversight and guidance of an approved law enforcement agency or by the issue of a Special Activity Permit.\" and \"Commercial use of drones (UAS) is prohibited.\" The policy is undated.",
    source="https://www.maine.gov/dacf/parks/docs/Drone-UAS-%20Policy.pdf",
    publisher="Maine Department of Agriculture, Conservation and Forestry, Bureau of Parks and Lands")

add(name="Vermont State Parks and Forests (drones)", id="vermont-state-parks-and-forests-drones",
    kind="park", scope="organization", country="US", region="Vermont",
    rules={"drones": "restricted"},
    summary="The Vermont Department of Forests, Parks and Recreation procedure 'Drone Usage on FPR State Lands' (29 January 2025) says drones and other aircraft are not allowed in State Parks and Forests facilities without the written approval of the Commissioner of Forests, Parks and Recreation, except in an emergency, under FPR Rule CVR 12-020-009, I.17. The prohibition specifically covers launching and landing a drone from FPR state lands; flying in FAA-regulated airspace over the lands is not covered by the procedure but is subject to state and federal law (20 V.S.A. 4623 and 14 CFR Part 107). Recording and camera glasses are not stated.",
    status="in_force", date="2025-01-29",
    lifecycle_note="Official text (FPR procedure, 29 January 2025, read 2026-12-06 on anr.vermont.gov): \"Drones (and other aircraft) are not allowed in State Parks and Forests facilities without the written approval of the Commissioner of Forests, Parks and Recreation, except in an emergency.\" and \"The prohibition on the use of drones in State Parks and Forests Facilities without written approval specifically covers launching and landing a drone from FPR state lands.\"",
    source="https://anr.vermont.gov/sites/anr/files/documents/Drones_on_State_Lands_Procedure_REVISED_FINAL.pdf",
    publisher="Vermont Agency of Natural Resources, Department of Forests, Parks and Recreation")

add(name="New York State Parks and Historic Sites (aviation and model aircraft permits)", id="new-york-state-parks-and-historic-sites-aircraft-permits",
    kind="park", scope="organization", country="US", region="New York",
    rules={"drones": "restricted", "recording": "restricted"},
    summary="New York's Office of Parks, Recreation and Historic Preservation regulations (9 NYCRR section 372.7, 'Activities requiring a permit') list 'Aviation': the voluntary introduction, launch, takeoff or landing of any aircraft, parachute, hang glider, ultra-light, balloon or other device designed for flight other than in an emergency; and 'Toy or model rockets or aircraft': their use or operation. Both need a permit. The same section requires a permit for commercial activities, including taking moving pictures or photographs for commercial or publicity purposes. Personal photography and camera glasses are not stated.",
    status="in_force", date="2025-11-01",
    lifecycle_note="Official text (OPRHP Regulations, 9 NYCRR Title 9 Subtitle I, section 372.7, read 2026-12-06 on parks.ny.gov): \"The following activities shall require a permit: ... Aviation. The voluntary introduction, launch, takeoff or landing or any aircraft, parachute, hang glider, ultra-light, balloon or other weight-carrying machine or device designed for flight in or navigation of the air other than in an emergency. ... Toy or model rockets or aircraft. The use or operation of toy or model rockets or aircraft.\" The compilation PDF is dated November 2025 in its path.",
    source="https://parks.ny.gov/sites/default/files/2025-11/OPRHPRegulations9NYCRRSubtitleI.pdf",
    publisher="New York State Office of Parks, Recreation and Historic Preservation")

# ---- US campuses ----
add(name="University of Oklahoma (drones on university property)", kind="university", scope="venue", country="US", region="Oklahoma",
    geo="University of Oklahoma, Norman, Oklahoma, United States", rules={"drones": "restricted"},
    summary="The University of Oklahoma's Unmanned Aircraft Systems Policy prohibits the unauthorized operation of drones on University property; flights need approval through the University's UAS Review Committee process. UAS operations are prohibited on home football game days and special event days such as commencement (the committee may consider exceptions). Flights over property belonging to others need the owners' or occupants' written permission, and UAS may not be used for surveillance, eavesdropping or monitoring any person without their express written knowledge and consent. Camera glasses are not stated.",
    status="in_force", date="2026-10-01",
    lifecycle_note="Official text (OU 'Unmanned Aircraft Systems Policy', retrieved 10/2026 copy, read 2026-12-06): \"General Prohibition. The University prohibits the unauthorized operation of unmanned aircraft systems ('UAS,' commonly 'drones') on University property.\" and \"UAS operations are prohibited on home football game days and special event days (e.g., commencement).\" The official copy is at oupolicy.policystat.com/policy/21004077/.",
    source="https://www.ou.edu/content/dam/campussafety/documents/Unmanned%20Aircraft%20Systems%20Policy%20-%202026.pdf",
    publisher="University of Oklahoma")

add(name="Tulane University (drones on university property)", kind="university", scope="venue", country="US", region="Louisiana",
    geo="Tulane University, New Orleans, Louisiana, United States", rules={"drones": "restricted"},
    summary="Tulane University's drone (sUAS) administrative policy says any unauthorized use of sUAS on Tulane property is strictly prohibited, including official university activity or recreational activity. Members of the Tulane community must comply with FAA regulations, state, local and federal laws and university policies, and remote pilots must notify Tulane University Police of any accident. Recording and camera glasses are not stated.",
    status="in_force", date="2026-04-20",
    lifecycle_note="Official text (Tulane 'Drone Policy', file dated 20 April 2026, effective date shown 5/15/23, read 2026-12-06): \"Any unauthorized use of sUAS on TU property is strictly prohibited, including official TU activity or recreational activity.\"",
    source="https://policy.tulane.edu/sites/default/files/policies/Drone%20Policy%20Final%2004202026_0.pdf",
    publisher="Tulane University")

add(name="University of the Incarnate Word (drones on university property)", kind="university", scope="venue", country="US", region="Texas",
    geo="University of the Incarnate Word, San Antonio, Texas, United States", rules={"drones": "prohibited", "recording": "restricted"},
    summary="The University of the Incarnate Word's Unmanned Aircraft Systems Policy (effective 27 January 2026) prohibits operating a UAS on or above University property without appropriate approvals and says private or hobbyist use of small UAS and model aircraft for personal use on or above University property is not permitted. No UAS may record, monitor or photograph spaces where people have a reasonable expectation of privacy, including residence halls, residential lounges, locker rooms and restrooms. Camera glasses are not stated.",
    status="in_force", date="2026-01-27", effective_from="2026-01-27",
    lifecycle_note="Official text (UIW 'Unmanned Aircraft Systems Policy', section IV, read 2026-12-06): \"The following is prohibited for UAS usage or operation on or above University Property: Operation of a UAS on or above University Property without appropriate approvals. ... Private or Hobbyist use of sUAS' and model aircrafts for personal use on or above University Property is not permitted.\"",
    source="https://www.uiw.edu/policy/public-safety/unmanned-aircraft-policy/unmanned-aircraft-systems-policy.pdf",
    publisher="University of the Incarnate Word")

add(name="East Tennessee State University (drone operations)", kind="university", scope="venue", country="US", region="Tennessee",
    geo="East Tennessee State University, Johnson City, Tennessee, United States", rules={"drones": "restricted"},
    summary="East Tennessee State University's UAS / Drone Operations Policy (effective 14 September 2026) requires prior written authorization from the ETSU Police Department before anyone launches, lands or operates a UAS from University property, operates an ETSU-owned or leased UAS, or flies on behalf of ETSU; requests are due at least 10 business days ahead. UAS operations from University property or on behalf of ETSU are prohibited during intercollegiate athletic events and practices unless approved in writing by Athletics and the ETSU Police Department. All operations must follow federal and state law, including Remote ID and temporary flight restrictions. Recording and camera glasses are not stated.",
    status="in_force", date="2026-09-14", effective_from="2026-09-14",
    lifecycle_note="Official text (ETSU policy, read 2026-12-06): \"Prior written authorization from the ETSU Police Department is required before a person may (1) launch, land, or operate a UAS from University Property\" and \"UAS operations from University Property or on behalf of ETSU are prohibited during intercollegiate athletic events and practices unless specifically approved in writing by Athletics and the ETSU Police Department.\"",
    source="https://www.etsu.edu/policies/documents/etsu-uas-drone-operations-policy.pdf",
    publisher="East Tennessee State University")

add(name="University of Chicago Graham School classrooms", kind="university", scope="organization", country="US", region="Illinois",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="The University of Chicago Graham School's recording policy says audio or video recording of Graham School courses by students, including for personal use, is prohibited, and the use of Meta smart glasses or any wearable device capable of recording audio, video or images is prohibited in Graham School classrooms. Students who wish to record any part of a class must petition the University through the Dean of Students. Drones are not stated. Listed without a map point because Graham School classes meet in more than one place.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (Graham School, 'Non-Degree Seeking Students', Graham School Recording Policy, read 2026-12-06): \"Audio or video recording of Graham School courses by students, including for personal use, is prohibited. The use of Meta smart glasses or any wearable device capable of recording audio, video, or images is prohibited in Graham School classrooms.\"",
    source="https://graham.uchicago.edu/student-resources/non-degree-seeking-students/",
    publisher="University of Chicago Graham School")

# ---- UK campuses ----
add(name="London School of Economics (teaching rooms)", kind="university", scope="venue", country="GB", region="England",
    geo="London School of Economics, Houghton Street, London, United Kingdom", rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="LSE's guidance 'Use of smart glasses and other wearable recording devices in teaching rooms' says students must not use smart glasses or other wearable devices to make audio or video recordings of teaching sessions, openly or covertly, unless they have explicit permission in advance from the teacher and, where appropriate, other participants; this applies whether the recording is for personal study, sharing or use with AI systems. Approved disability-related adjustments that involve recording continue through normal channels. Unauthorised recording is treated as a breach of the Conditions of Registration and Enrolment under the student Disciplinary Procedure. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (LSE current students article, read 2026-12-06): \"Students must not use smart glasses or other wearable devices to make audio or video recordings of teaching sessions, whether openly or covertly, unless they have received explicit permission in advance from the teacher and, where appropriate, from other participants.\" The page does not state a start date.",
    source="https://info.lse.ac.uk/current-students/Assets/Articles/use-of-smart-glasses-and-other-wearable-recording-devices-in-teaching-rooms",
    publisher="London School of Economics and Political Science")

add(name="University of St Andrews (learning environments)", kind="university", scope="venue", country="GB", region="Scotland",
    geo="University of St Andrews, St Andrews, United Kingdom", rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="The University of St Andrews' Policy on the Use of Generative AI in teaching says staff and students are not permitted to use apparel that enables covert audio or video capture, such as smart glasses, in learning environments unless expressly approved by the Head of School or as an approved reasonable adjustment for a disabled student. Where generative AI tools are used to record lectures attended by other students, all students must be told the session is to be recorded and asked for consent. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (St Andrews 'Policy on the Use of Generative AI in Learning and Teaching', 5.2.3, read 2026-12-06): \"Staff and students are not permitted to use apparel that enables covert audio or video capture (such as smart glasses) in learning environments unless this has been expressly approved by the Head of School or as an approved reasonable adjustment for a disabled student.\"",
    source="https://www.st-andrews.ac.uk/policy/academic-policies-learning-and-teaching/ai-teaching.pdf",
    publisher="University of St Andrews")

add(name="University of Glasgow (recording of teaching)", kind="university", scope="venue", country="GB", region="Scotland",
    geo="University of Glasgow, Glasgow, United Kingdom", rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="The University of Glasgow's Recording of Teaching Policy covers personal devices and wearable technologies such as smart glasses where they capture, transmit or process audio or video from teaching. 'Recording' includes any device or service that captures live speech or images from teaching, generates transcripts, captions, summaries or translations, or transmits audio or video for processing, including smart glasses. Students should normally be able to record lectures for personal study where official recordings are not available, but recordings of tutorials, seminars, workshops and teaching-related meetings are generally prohibited unless the lecturer permits it. The University's 2026-27 update says covert recording is prohibited and student recordings are for personal study only. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (University of Glasgow, Recording of Teaching Policy, read 2026-12-06): \"'Recording' includes the use of any device, application, or service that captures live speech or images from teaching for later playback ... This includes wearable devices such as smart glasses.\" The Learning & Teaching news item 'Recording of Teaching Policy: Changes for 2026-27' adds: \"Covert recording is prohibited, and student recordings are for personal study use only.\"",
    source="https://www.gla.ac.uk/myglasgow/policy/recording-teaching/",
    publisher="University of Glasgow",
    via="https://www.gla.ac.uk/myglasgow/learningandteaching/news/headline_1289844_en.html")

add(name="Hartpury University and College (teaching and recording)", kind="university", scope="venue", country="GB", region="England",
    geo="Hartpury College", rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="Hartpury's Teaching & Recording Policy says wearable devices capable of capturing audio, images or video (including smart glasses, Meta/Ray-Ban glasses, smart earbuds and smart watches) used to record teaching, staff, students or learning activities are subject to the same requirements as any other recording device, and must not be used to make recordings without the lecturer's prior permission and compliance with the policy. Using, modifying or distributing recordings without permission is a misconduct offence, and site permission is required for recordings on campus that involve onsite activity. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (Hartpury 'Teaching & Recording Policy', read 2026-12-06): \"The use of wearable devices capable of capturing audio, images or video (including, but not limited to, smart glasses, Meta/Ray-Ban glasses, smart earbuds, smart watches and similar technologies) for the purpose of recording teaching, staff, students or learning activities is subject to the same requirements as any other recording device. Such devices and any emerging technologies, must not be used to make recordings without the prior permission of the lecturer and compliance with this policy.\"",
    source="https://www.hartpury.ac.uk/media/sz4dejke/teaching-recording-policy.pdf",
    publisher="Hartpury University and Hartpury College")

add(name="University of Aberdeen (drones on university grounds)", kind="university", scope="venue", country="GB", region="Scotland",
    geo="University of Aberdeen, Aberdeen, United Kingdom", rules={"drones": "restricted"},
    summary="The University of Aberdeen's health and safety guidance on vehicles and equipment says no drone operations are permitted on University grounds until a Permit to Fly has been issued; staff and non-staff can request permits. Recording and camera glasses are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (University of Aberdeen StaffNet, 'Vehicles and Equipment', read 2026-12-06): \"No drone operations are permitted to take place on University grounds until a Permit to Fly has been issued.\"",
    source="https://www.abdn.ac.uk/staffnet/working-here/health-safety/vehicles-and-equipment/",
    publisher="University of Aberdeen")

# ---- UK venues ----
add(name="@sohoplace theatre (London)", id="sohoplace-theatre-london", kind="venue", scope="venue", country="GB", region="England",
    geo="Soho Place, London", rules={"camera_glasses": "prohibited"},
    summary="@sohoplace's FAQs say smart glasses are not permitted in the theatre, and anyone who needs prescription eyewear should bring a standard, non-smart pair to ensure entry. Recording and drones are not stated on this page.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (sohoplace.org FAQs, read 2026-12-06): \"Smart glasses are not permitted in the theatre; if you need prescription eyewear, please bring a standard, non-smart pair to ensure entry.\"",
    source="https://sohoplace.org/faqs/", publisher="@sohoplace (Nimax Theatres)")

add(name="Middlesbrough Theatre", kind="venue", scope="venue", country="GB", region="England",
    geo="Middlesbrough Theatre", rules={"camera_glasses": "restricted"},
    summary="Middlesbrough Theatre's FAQs (Middlesbrough Council box office) ask visitors to leave smart glasses such as Ray-Ban Meta at home, or make sure they are completely powered off before entering the auditorium. Recording and drones are not stated on this page.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (Middlesbrough Box Office, 'FAQs about Middlesbrough Theatre', read 2026-12-06): \"Please leave smart glasses (such as Ray-Ban Meta) at home, or ensure they are completely powered off before entering the auditorium.\"",
    source="https://boxoffice.middlesbrough.gov.uk/middlesbrough-theatre/your-visit-to-middlesbrough-theatre/faqs-about-middlesbrough-theatre/",
    publisher="Middlesbrough Council (Middlesbrough Box Office)")

add(name="Assembly Festival and Assembly Theatre venues", kind="venue", scope="organization", country="GB", region="Scotland",
    rules={"camera_glasses": "restricted", "recording": "prohibited"},
    summary="Assembly Festival's terms and conditions say all mobile phones, smart watches, smart glasses, camera glasses and other wearable or portable digital devices must be switched off during performances, and devices capable of recording, filming, photographing, live-streaming or transmitting audio or video must not be worn or used inside the auditorium or performance space unless Assembly authorises it in advance. Customers may not use any recording, filming, photography, live-streaming or copying equipment in the auditorium without prior written permission; this includes smart glasses, Meta/Ray-Ban Meta glasses, Google Glass-style devices and body-worn cameras, which must be switched off and kept in a bag, pocket or case. Drones are not stated. Listed without a map point because the terms cover several Assembly venues.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (assemblyfestival.com terms and conditions, clauses 3.4 and 3.5, read 2026-12-06): \"Devices capable of recording, filming, photographing, live-streaming or transmitting audio, images or video must not be worn or used inside the auditorium or performance space, unless expressly authorised by Assembly Festival in advance.\"",
    source="https://assemblyfestival.com/terms-conditions", publisher="Assembly Festival")

add(name="Knot Springs (Portland, Oregon)", kind="venue", scope="venue", country="US", region="Oregon",
    geo="Knot Springs, Portland, Oregon, United States", rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="Knot Springs' FAQs say the springs are a phone-free space: phones and tablets should be left in lockers, photography and video recording are not permitted, and smart glasses are also prohibited. E-readers are allowed. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (knotsprings.com FAQs, read 2026-12-06): \"Phones and tablets should be left in your locker, and photography and video recording are not permitted. Smart glasses are also prohibited.\"",
    source="https://www.knotsprings.com/faqs", publisher="Knot Springs")
