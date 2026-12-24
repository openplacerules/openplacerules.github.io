"""Official place-rule entries for phase 9. Each source URL was fetched and reviewed."""
E = []

def add(**kw):
    E.append(kw)

# --- Batch A: exam boards (smart glasses) ---

add(name="National 5, Higher and Advanced Higher exam rooms (Qualifications Scotland)",
    kind="exam", scope="jurisdiction", country="GB", region="Scotland",
    geo="Edinburgh, Scotland, United Kingdom",
    rules={"camera_glasses": "prohibited"},
    summary="Qualifications Scotland (which took over from SQA on 1 February 2026) lists prohibited items that candidates must not have at their seat or desk unless approved as part of an assessment arrangement. They include mobile phones (even if switched off) and electronic devices such as tablets, earbuds, smartwatches or any device that stores information or connects to the internet, including devices with AI software such as smart glasses. Prohibited items must be left in the school's or college's designated storage place; taking one to the desk could lead to the exam entry being cancelled or a lower grade.",
    date="2026", status="in_force",
    source="https://www.sqa.org.uk/sqa/files_ccc/your-exams-2026-school-edition.pdf",
    publisher="Qualifications Scotland (SQA)")

add(name="HKDSE examination rooms (HKEAA)",
    kind="exam", scope="jurisdiction", country="HK", region=None,
    geo="Wan Chai, Hong Kong",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="For the HKDSE, candidates must switch off mobile phones and other electronic devices, including smart watches, wireless earphones, smart glasses and tablets, after self check-in or before entering a classroom, special room or special centre, and keep them off with alarms and auto-restart disabled. Candidates must not take photographs (including screenshots of barcode stickers) or make audio or video recordings in the examination room before, during or after the examination; breaches lead to mark deductions or a lower grade.",
    date="2026", status="in_force",
    source="https://blog.hkeaa.edu.hk/blog/DSE-2026-%E6%96%87%E6%86%91%E8%A9%A6-%E8%80%83%E8%A9%A6%E8%A6%8F%E5%89%87",
    publisher="Hong Kong Examinations and Assessment Authority")

add(name="HSC exam rooms (NESA, New South Wales)",
    kind="exam", scope="jurisdiction", country="AU", region="New South Wales",
    geo="Sydney, New South Wales, Australia",
    rules={"camera_glasses": "prohibited"},
    summary="NESA's HSC exam equipment list says students are not allowed to bring mobile phones, smart glasses, programmable watches (for example smart watches) or other electronic devices into the exam room, apart from an approved calculator or wired headphones where permitted. Equipment may be inspected, and breaking HSC exam rules can lead to reduced marks, zero marks or cancellation of the course.",
    status="in_force",
    source="https://www.nsw.gov.au/education-and-training/nesa/hsc/2027-rules-and-procedures/exam-equipment-list",
    publisher="NSW Education Standards Authority (NESA)")

add(name="GRE test centres (ETS)",
    kind="exam", scope="organization", country="US", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="The GRE Information Bulletin for the 2026–27 testing year says personal items other than ID documents are not allowed in the testing room, including phones, tablets, all wearable technology, all watches, smart glasses and any other electronic, recording, listening, scanning or photographic devices. Test takers may be asked to remove their eyeglasses for close visual inspection, and devices seen in use may be inspected or confiscated.",
    date="2026-07-01", status="in_force",
    source="https://www.ets.org/pdfs/gre/gre-info-bulletin.pdf",
    publisher="ETS")

add(name="PreACT and PreACT 8/9 test rooms (ACT)",
    kind="exam", scope="organization", country="US", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="ACT's 2026–2027 PreACT test administration manual tells staff to announce that cell phones, smart watches, smart glasses, fitness bands and any other devices with recording, Wi-Fi, internet or communication capabilities are prohibited. Examinees may not use such devices at any time, including during the break; all devices must be powered off and stored out of sight until the examinee leaves the test site.",
    date="2026", status="in_force",
    source="https://www.act.org/content/dam/act/unsecured/documents/AdministrationManual-PreACT.pdf",
    publisher="ACT")

add(name="LSAT test centres (LSAC)",
    kind="exam", scope="organization", country="US", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="LSAC says candidates may not wear Meta or other smart glasses to take the LSAT, even with prescription lenses: all electronic devices are prohibited in Prometric testing centres and during the remotely proctored LSAT. Glasses are inspected before the test, and if electronics are found the candidate must remove the glasses and put them away. Smart glasses are also on LSAC's list of prohibited electronic devices.",
    status="in_force",
    source="https://www.lsac.org/lsat/frequently-asked-questions-about-lsat",
    publisher="Law School Admission Council")

add(name="PSLE examination venues (SEAB, Singapore)",
    kind="exam", scope="jurisdiction", country="SG", region=None,
    geo="Singapore Examinations and Assessment Board, 298 Jalan Bukit Ho Swee, Singapore",
    rules={"camera_glasses": "prohibited"},
    summary="SEAB's PSLE rules and regulations require candidates to check their belongings so that no unauthorised electronic device is brought into the examination venue (examination room or hall, quarantine room, waiting room). Listed examples include mobile phones, smart watches, earbuds, cameras, audio recorders and smart glasses. Unauthorised devices brought into the room must be surrendered to the invigilator; there is no penalty if this is done before the examination begins.",
    status="in_force",
    source="https://file.go.gov.sg/seab-rulesandregulations-psle.pdf",
    publisher="Singapore Examinations and Assessment Board")

add(name="GMAT test centres (GMAC)",
    kind="exam", scope="organization", country="US", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="GMAC's GMAT Exam Policies and Procedures (October 2026) allow eyeglasses without the case in the testing room; they may have tinted lenses but must not include any smart technology, and all eyeglasses are inspected by the test administrator before testing begins.",
    date="2026-10-20", status="in_force",
    source="https://www.mba.com/-/media/files/mba2/the-gmat-exam/files/register/gmat-policies-and-procedures-final-20oct26.pdf",
    publisher="Graduate Management Admission Council")

add(name="CFA Program exam testing rooms (CFA Institute)",
    kind="exam", scope="organization", country="US", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="CFA Institute's personal belongings policy says prescription smart glasses are strictly prohibited in the testing room. Candidates may wear standard prescription eyeglasses (without a case), but eyewear with integrated technology such as cameras, Bluetooth or display capabilities is not allowed; if identified, it must be stored in the personal belongings area and cannot be accessed during the exam.",
    status="in_force",
    source="https://www.cfainstitute.org/about/governance/policies/cfa-personal-belongings-policy",
    publisher="CFA Institute")

add(name="Cambridge International exam rooms",
    kind="exam", scope="organization", country="GB", region=None,
    rules={"camera_glasses": "prohibited"},
    summary="Cambridge International's information for candidates says candidates must not have any unauthorised materials such as watches, mobile phones, earphones, smart glasses and notes in their possession in the exam room.",
    status="in_force",
    source="https://www.cambridgeinternational.org/images/86457-information-for-candidates.pdf",
    publisher="Cambridge International Education")

add(name="Common Test for University Admissions exam rooms (DNC, Japan)",
    kind="exam", scope="jurisdiction", country="JP", region=None,
    geo="National Center for University Entrance Examinations, Meguro, Tokyo, Japan",
    rules={"camera_glasses": "prohibited"},
    summary="The National Center for University Entrance Examinations says that during the Reiwa 9 (2027) Common Test candidates must not use mobile phones, smartphones, wearable devices such as smart watches and smart glasses, tablets, IC recorders, earphones or similar electronic devices. Electronic devices with a communication function, including smart glasses, count as being used, and so as cheating, if they are not put away in a bag, even when switched off (for example in a clothing pocket, on the desk or chair, or in a drawer).",
    date="2026", status="in_force",
    source="https://www.dnc.ac.jp/albums/2115/abm00017504.pdf",
    publisher="National Center for University Entrance Examinations (DNC)")

# --- Batch A: school districts (smart glasses) ---

add(name="Prince William County Public Schools",
    kind="school", scope="multi_site", country="US", region="Virginia",
    geo="Prince William County, Virginia, USA",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="PWCS guidance of 25 March 2026 treats AI-enabled glasses as cell phones or personal electronic communication devices under Policy 729 (Cell Phone-Free Education). In elementary and combination K-8 schools they may not be worn or used at any time during the school day and must be turned off and stored from arrival to dismissal; in middle and high schools they must be turned off and stored from bell to bell. On school property, buses and at school events, recording students, staff or visitors without explicit permission, use in restrooms, locker rooms or changing areas, and livestreaming or AI analysis of people are always prohibited.",
    date="2026-03-25", status="in_force",
    source="https://www.pwcs.edu/news/2026/03/pwcs_ai_enabled_glasses_guidance",
    publisher="Prince William County Public Schools")

add(name="Boulder Valley School District",
    kind="school", scope="multi_site", country="US", region="Colorado",
    geo="6500 Arapahoe Road, Boulder, Colorado, USA",
    rules={"camera_glasses": "restricted"},
    summary="BVSD guidance of 14 September 2026 says Board Policy JRCT classifies smart glasses (such as Meta glasses) and other connected wearables as personal technology devices. Elementary and middle school students must keep them turned off and put away for the entire school day, and high school students during school hours on campus, unless directed otherwise by a school employee. Staff are also prohibited from using these devices. Students whose IEP or 504 plan requires a device keep access as specified in the plan.",
    date="2026-09-14", status="in_force",
    source="https://www.bvsd.org/about/news/news-article/~board/district-news/post/personal-technology-and-smart-glasses-in-our-classrooms",
    publisher="Boulder Valley School District")

# --- Batch B: courts ---

add(name="Singapore court buildings (Judiciary)",
    kind="court", scope="multi_site", country="SG", region=None,
    geo="Supreme Court of Singapore",
    rules={"recording": "prohibited"},
    summary="The Singapore Courts' guide to attending court says recording devices such as cameras, video cameras and voice recorders are not allowed into the court buildings and must be left at the security counter on entry. In the courtroom, people must not take photos, video recordings or audio recordings; all unauthorised recordings will be deleted, and the judge may order anyone who fails to comply to leave.",
    status="in_force",
    source="https://www.judiciary.gov.sg/attending-court/guide-to-attending-court",
    publisher="Singapore Courts (Judiciary)")

add(name="Federal Court of Australia (court premises)",
    kind="court", scope="multi_site", country="AU", region=None,
    geo="Queens Square, Sydney, Australia",
    rules={"recording": "prohibited"},
    summary="On Federal Court of Australia premises, audio and video recording and transmission, and the use of cameras, mobile phones, tablets or other equipment to take photographs, are prohibited without express approval. During a hearing, devices must not cause a disturbance, and recording the hearing (including to make a transcript) is strictly prohibited. Unauthorised photographs or recordings may be deleted and the device confiscated while on Court premises (Federal Court Rules 2011 r 6.11; Court Security Act 2013 s 17).",
    status="in_force",
    source="https://www.fedcourt.gov.au/law-and-practice/communication-devices",
    publisher="Federal Court of Australia")

add(name="Hong Kong court premises (Judiciary)",
    kind="court", scope="multi_site", country="HK", region=None,
    geo="High Court Building, 38 Queensway, Admiralty, Hong Kong",
    rules={"recording": "prohibited"},
    summary="The Hong Kong Judiciary's House Rules for the Maintenance of Order and Security on Court Premises say no one shall record any court premises or any person on court premises, or publish such a recording, and no one shall record or publish a court proceeding broadcast outside a courtroom (including in the court lobby).",
    status="in_force",
    source="https://www.judiciary.hk/en/court_services_facilities/cs_house_rule.html",
    publisher="Hong Kong Judiciary")

add(name="Ontario Superior Court of Justice courthouses",
    kind="court", scope="multi_site", country="CA", region="Ontario",
    geo="361 University Avenue, Toronto, Ontario, Canada",
    rules={"camera_glasses": "restricted", "recording": "prohibited"},
    summary="The Ontario Superior Court of Justice's rules on electronic devices define them to include smart glasses as well as phones, smartwatches, cameras and laptops. Members of the public observing a hearing may not use electronic devices in a courtroom; devices must be turned off and kept out of sight. The public may not take photographs or make video or audio recordings inside a courtroom, whether or not a hearing is under way (an offence under s. 136 of the Courts of Justice Act), and no one may photograph or record elsewhere in the courthouse without authorisation from the Regional Senior Justice. Counsel, parties and media may use devices discreetly in silent mode unless the judge orders otherwise.",
    status="in_force",
    source="https://www.ontariocourts.ca/scj/guides-and-service-resources/rules-about-use-of-electronic-devices-in-court/",
    publisher="Ontario Superior Court of Justice")

add(name="Scottish courts and tribunals (SCTS)",
    kind="court", scope="multi_site", country="GB", region="Scotland",
    geo="Parliament House, Edinburgh, United Kingdom",
    rules={"recording": "prohibited"},
    summary="The Scottish Courts and Tribunals Service's guidance on coming to court tells court users not to make audio or video recordings or take photographs in the courtroom unless they have the court's authority to do so, and to switch off mobile phones before entering the courtroom.",
    status="in_force",
    source="https://www.scotcourts.gov.uk/coming-to-court/general-information-for-attending-court/guidance-on-coming-to-court/",
    publisher="Scottish Courts and Tribunals Service")

add(name="Montgomery County judicial facilities (Pennsylvania)",
    kind="court", scope="multi_site", country="US", region="Pennsylvania",
    geo="Montgomery County Courthouse, Norristown, Pennsylvania, USA",
    rules={"camera_glasses": "prohibited"},
    summary="Montgomery County Administrative Order 2026-00001 (27 April 2026, published in the Pennsylvania Bulletin on 9 May 2026) prohibits smart, Meta or AI glasses with recording capability, prescription or non-prescription, inside any Montgomery County judicial facility without the Court's express written permission. No one wearing or possessing these glasses will be permitted in, and violations may be treated as contempt of court. This is in addition to the existing recording prohibitions in Pennsylvania law and court rules.",
    date="2026-04-27", status="in_force",
    source="https://www.pacodeandbulletin.gov/secure/pabulletin/data/vol56/56-19/651.html",
    publisher="Pennsylvania Bulletin (Montgomery County court order)")

add(name="Adams County judicial facilities (Pennsylvania)",
    kind="court", scope="multi_site", country="US", region="Pennsylvania",
    geo="Adams County Courthouse, Gettysburg, Pennsylvania, USA",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="Adams County Rule of Judicial Administration 1910, replaced by Administrative Order No. 10 of 2026 (27 August 2026, published in the Pennsylvania Bulletin on 12 September 2026), prohibits activating or using any device that can capture, record, transmit or broadcast photographs, video or audio within a judicial facility and its environs unless the rule permits it. Smart, Meta or AI glasses with recording capability are prohibited inside the Adams County Courthouse, the Historic Adams County Courthouse, the Human Services Building and the Magisterial District Courts of the 51st Judicial District without prior written permission of the President Judge.",
    date="2026-08-27", status="in_force",
    source="https://www.pacodeandbulletin.gov/secure/pabulletin/data/vol56/56-37/1315.html",
    publisher="Pennsylvania Bulletin (Adams County court order)")

add(name="Illinois state courthouses",
    kind="court", scope="jurisdiction", country="US", region="Illinois",
    geo="Springfield, Illinois, USA",
    rules={"camera_glasses": "restricted", "recording": "prohibited"},
    summary="The Illinois Supreme Court Policy on Portable Electronic Devices, amended in September 2026 to add smart eyewear to the list of portable electronic devices, requires every courthouse in Illinois to publish a court order, standing order or local rule on device use. Devices must stay in silent mode in courtrooms, and taking photographs or audio and video recordings is generally prohibited without prior approval of a judge or as governed by Supreme Court Rule 44.",
    date="2026-09", status="in_force",
    source="https://ilcourtsaudio.blob.core.windows.net/antilles-resources/resources/820255d5-f4d8-46bc-a1b6-7d93fb7be02d/Illinois%20Supreme%20Court%20Policy%20on%20Portable%20Electronic%20Devices.pdf",
    publisher="Illinois Supreme Court",
    via="https://www.illinoiscourts.gov/News/1801/Supreme-Court-updates-Policy-on-Portable-Electronic-Devices-to-include-smart-glasses/news-detail/")

# --- Batch B: hospitals ---

add(name="Asklepios hospitals",
    kind="hospital", scope="multi_site", country="DE", region="Hamburg",
    geo="Asklepios Klinik St. Georg, Hamburg, Germany",
    rules={"camera_glasses": "prohibited"},
    summary="The Asklepios Group's house rules, amended in August 2026, prohibit the use of operable smart glasses with camera, photo, video or audio recording functions (for example Ray-Ban Meta or Oakley Meta) in all of its facilities, to protect patients, staff and visitors from unnoticed recordings. The group announced the ban on 27 November 2026.",
    date="2026-11-27", status="in_force",
    source="https://www.asklepios.com/konzern/unternehmen/aktuelles/meldungen/meldung/20261127-schutz-der-privatsphaere-im-krankenhaus-asklepios-verbietet-smart-glasses-per-hausordnung",
    publisher="Asklepios Kliniken")

add(name="Mayo Clinic",
    kind="hospital", scope="multi_site", country="US", region="Minnesota",
    geo="Mayo Clinic, Rochester, Minnesota, USA",
    rules={"recording": "restricted"},
    summary="Mayo Clinic's expectations for patient and visitor behaviour, which apply to everyone using Mayo Clinic property, say patients and visitors are not allowed to record audio or video or take photos in any clinical area, or in non-clinical areas where staff or patients may be captured, without their explicit consent.",
    status="in_force",
    source="https://mcforms.mayo.edu/mc6100-mc6199/mc6184-95.pdf",
    publisher="Mayo Clinic")

add(name="NHS University Hospitals of Liverpool Group",
    kind="hospital", scope="multi_site", country="GB", region="Merseyside",
    geo="Royal Liverpool University Hospital, Liverpool, United Kingdom",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="The group's guidance asks patients and visitors not to photograph, film or record other patients, visitors or staff without their permission, and not to share such material on social media without consent. Mobile phones, tablets, smart glasses and other recording devices should be used responsibly, particularly in clinical areas, and anyone wishing to record a consultation should discuss it with the healthcare professional first. Staff may ask people to stop photographing, filming or recording if it could affect privacy, dignity, safety or care.",
    status="in_force",
    source="https://www.uhliverpool.nhs.uk/patients-and-visitors/taking-photographs-filming-and-recording-our-hospitals",
    publisher="NHS University Hospitals of Liverpool Group")

# --- Batch B: stadiums ---

add(name="Melbourne Cricket Ground (MCG)",
    kind="venue", scope="venue", country="AU", region="Victoria",
    geo="Melbourne Cricket Ground, Melbourne, Australia",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary="The MCG's conditions of entry list drones among items not permitted into the ground and say the carriage and operation of drones (or any such aircraft) is prohibited. Audio recording equipment, video cameras and radio scanners are also not permitted, except that audio-visual equipment may be allowed for parents of children in the Auskick/Little League competition.",
    status="in_force",
    source="https://www.mcg.org.au/plan-a-visit/conditions-of-entry",
    publisher="Melbourne Cricket Club (MCG)")

add(name="Tokyo Dome City",
    kind="venue", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo Dome, Bunkyo, Tokyo, Japan",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary="Tokyo Dome City's requests to visitors prohibit bringing in or using radio-controlled devices, including drones, and filming or streaming for commercial purposes or in ways that disturb others, anywhere on the site.",
    status="in_force",
    source="https://www.tokyo-dome.co.jp/guest/caution",
    publisher="Tokyo Dome Corporation")

add(name="Johan Cruijff ArenA",
    kind="venue", scope="venue", country="NL", region="North Holland",
    geo="Johan Cruijff ArenA, Amsterdam, Netherlands",
    rules={"recording": "restricted"},
    summary="Article 9 of the Johan Cruijff ArenA house rules prohibits making, or helping to make, image or sound recordings of the event or of visitors and others present for any purpose other than private use, except for persons authorised by Stadion Amsterdam.",
    status="in_force",
    source="https://www.johancruijffarena.nl/huisregels/",
    publisher="Stadion Amsterdam")

add(name="Pride Park Stadium (Derby County)",
    kind="venue", scope="venue", country="GB", region="Derbyshire",
    geo="Pride Park Stadium, Derby, United Kingdom",
    rules={"recording": "restricted"},
    summary="Derby County's 2026/2027 Ground Regulations allow mobile phones and other mobile devices in the ground only for personal and private use (not capturing, recording, transmitting or otherwise communicating match material for commercial purposes), and material captured on them may not be published or made available to third parties, including on social networking sites.",
    date="2026", status="in_force",
    source="https://www.dcfc.co.uk/media/get/2026-2027_-_Ground_Regulations.pdf",
    publisher="Derby County Football Club")

# --- Batch C: national drone rules near airports (EU and Asia) ---

add(name="Germany (drones near airfields and airports)",
    kind="jurisdiction", scope="jurisdiction", country="DE", region=None,
    boundary="Germany",
    rules={"drones": "restricted"},
    summary="Under § 21h of the German Air Traffic Regulations (LuftVO), drone operation within 1.5 km of the boundary of an airfield that is not an airport is allowed only in the specific category or with the consent of the air supervision, flight control or airfield operator. Within 1,000 m of the boundary of an airport, and within 1,000 m either side of the runway centrelines extended 5 km in both approach and departure directions, operation is allowed only in the specific category.",
    status="in_force",
    source="https://www.gesetze-im-internet.de/luftvo_2015/__21h.html",
    publisher="German Federal Ministry of Justice (gesetze-im-internet.de)")

add(name="Austria (drones near airfields and heliports)",
    kind="jurisdiction", scope="jurisdiction", country="AT", region=None,
    boundary="Austria",
    rules={"drones": "restricted"},
    summary="Austro Control's Dronespace says that since 15 May 2025 UAS operations within the radius defined in Annex E of the Austrian Aviation Rules 2014 (LVR 2014) around the aerodrome reference point of an airfield or heliport are generally only permitted outside the aerodrome's operational hours, which operators must check (for example in the AIP or NOTAMs) before flying. Airports have their own UAS geographical zones.",
    effective_from="2025-05-15", status="in_force",
    source="https://dronespace.at/jart/prj3/dronespace/main.jart?content-id=1726777315501&rel=en&reserve-mode=active",
    publisher="Austro Control (Dronespace)")

add(name="Switzerland (drones near aerodromes)",
    kind="jurisdiction", scope="jurisdiction", country="CH", region=None,
    boundary="Switzerland",
    rules={"drones": "restricted"},
    summary="The Federal Office of Civil Aviation (FOCA) says the restrictions shown on its drone map and in the Swiss Daily Airspace Bulletin (DABS) apply, and that flying a drone weighing more than 250 g in the 5 km zone around an aerodrome requires authorisation, for which aerodromes may charge.",
    status="in_force",
    source="https://www.bazl.admin.ch/en/faq-drones-en",
    publisher="Federal Office of Civil Aviation (FOCA)")

add(name="Netherlands (drone no-fly zones)",
    kind="jurisdiction", scope="jurisdiction", country="NL", region=None,
    boundary="Netherlands",
    rules={"drones": "restricted"},
    summary="The Dutch government says drones cannot be flown at all above palaces and other Royal House buildings, protected nature conservation areas or the Wadden Sea. In the open category they also cannot be flown above areas around airports, government buildings, military sites, events, roads with a limit of 80 km/h or more, railways, hospital helipads, large sea ports and other listed areas, except that A1 drones up to 250 g and A2 drones up to 4 kg may fly there at a maximum of 30 m above the ground. Maps show the no-fly zones.",
    status="in_force",
    source="https://www.government.nl/documents/question-and-answer/aviation/where-can-i-fly-a-drone",
    publisher="Government of the Netherlands")

add(name="Denmark (drones near airfields)",
    kind="jurisdiction", scope="jurisdiction", country="DK", region=None,
    boundary="Denmark",
    rules={"drones": "restricted"},
    summary="Since the Danish drone rules changed in July 2025, drones may not fly closer than 8 km to publicly approved airfields used for instrument flights (IMC) and 4 km to airfields used only for visual flights (VMC), unless the remote pilot holds an A2 certificate of competency. Even then there is no flying within 2 km without permission, and height limits apply in the outer bands (for IMC airfields 30 m at 2–3 km, 40 m at 3–6 km and up to 100–120 m at 6–8 km above runway level). Thisted airfield has a 6 km zone.",
    date="2025-07", status="in_force",
    source="https://www.trafikstyrelsen.dk/nyheder/2025/jul/aendringer-til-dronereglerne-er-traadt-i-kraft",
    publisher="Danish Civil Aviation and Railway Authority (Trafikstyrelsen)")

add(name="Sweden (drones near airports)",
    kind="jurisdiction", scope="jurisdiction", country="SE", region=None,
    boundary="Sweden",
    rules={"drones": "restricted"},
    summary="The Swedish Transport Agency says controlled airspace surrounds many airports and flying a drone there often requires permission. In the open category a drone may fly without permission inside a control zone only if it flies slowly (under 25 m/s or 90 km/h), at least 5 km from the airport's runways, and below 50 m above the ground (below 10 m in military airports' control zones); the 50 m limit also applies in flight information zones (FIZ).",
    status="in_force",
    source="https://www.transportstyrelsen.se/sv/luftfart/luftfartyg-och-luftvardighet/dronare/flyga-dronare-i-luftrummet/",
    publisher="Swedish Transport Agency (Transportstyrelsen)")

add(name="Italy (drone UAS geographical zones near airports)",
    kind="jurisdiction", scope="jurisdiction", country="IT", region=None,
    boundary="Italy",
    rules={"drones": "restricted"},
    summary="ENAC says UAS geographical zones set up for safety reasons, including around airports, are shown on d-flight in coloured sectors that start at different heights (for example red from 0 m, orange from 25 m), and open-category UAS flights are prohibited inside them. Operations there must instead be conducted in the specific category under ENAC's rules, and some red zones set up for other reasons allow open-category flights only with clearance from the body that requested the zone.",
    status="in_force",
    source="https://www.enac.gov.it/sicurezza-aerea/droni/zone-geografiche-space/voli-con-droni-uas-limitazioni-riserve-dello/",
    publisher="Ente Nazionale per l'Aviazione Civile (ENAC)")

add(name="Finland (drones near airports)",
    kind="jurisdiction", scope="jurisdiction", country="FI", region=None,
    boundary="Finland",
    rules={"drones": "restricted"},
    summary="Fintraffic, Finland's air navigation service provider, says drone pilots near controlled airports must check whether a flight needs permission from air traffic services. A separate notification and permission is needed, for example, to fly closer than 1 km to the edge of the runways, within 1–3 km of the runways higher than 15 m above a nearby obstacle, or higher than the published limits in an airport's CTR, FIZ or RMZ. Flights near Jyväskylä and Utti must always be agreed separately, and the limits still apply when the airport is closed.",
    status="in_force",
    source="https://www.fintraffic.fi/en/ans/ans-services/flying-drones-near-airports-and-controlled-airspace",
    publisher="Fintraffic Air Navigation Services")

add(name="Norway (drones near airports)",
    kind="jurisdiction", scope="jurisdiction", country="NO", region=None,
    boundary="Norway",
    rules={"drones": "restricted"},
    summary="The Civil Aviation Authority of Norway says it is not permitted to fly a drone closer than 5 km to an airport without permission from the air traffic service (the airport tower); most airports use the NinoxDrone2 app for permits. Other restricted areas include restricted airspace, ongoing emergency operations, some nature conservation areas, prisons, embassies and military areas.",
    status="in_force",
    source="https://www.luftfartstilsynet.no/en/drones/no-drone-zones/",
    publisher="Civil Aviation Authority of Norway (Luftfartstilsynet)")

add(name="Portugal (drones near aerodromes)",
    kind="jurisdiction", scope="jurisdiction", country="PT", region=None,
    boundary="Portugal",
    rules={"drones": "restricted"},
    summary="ANAC says open-category drones may not fly in the prohibited zones or operational restriction zones of airports and heliports (Article 11 and Annex of ANAC Regulation 1093/2016), must stay below 120 m above the terrain, and may operate at civil aerodromes and heliports without a CTR (or with an ATZ/TRMZ in uncontrolled airspace) up to 120 m only with the aerodrome director's authorisation.",
    status="in_force",
    source="https://www.anac.pt/vPT/Generico/drones/categoria_aberta/Paginas/CategoriaAberta.aspx",
    publisher="Autoridade Nacional da Aviação Civil (ANAC)")

add(name="Poland (drone geographical zones around airports)",
    kind="jurisdiction", scope="jurisdiction", country="PL", region=None,
    boundary="Poland",
    rules={"drones": "restricted"},
    summary="PANSA, Poland's air navigation services agency, designates UAS geographical zones under ULC guidelines: in DRA-P zones drone operations may not be carried out (apart from listed state operations), and in DRA-R zones around controlled aerodromes (CTR) PANSA's approval is required, usually by filing a flight plan in the KISD Mission Creator, apart from the listed exceptions. Zones are shown in the DroneTower app.",
    status="in_force",
    source="https://www.pansa.pl/strefy-geograficzne/",
    publisher="Polish Air Navigation Services Agency (PANSA)")

add(name="China (drone controlled airspace around airports)",
    kind="jurisdiction", scope="jurisdiction", country="CN", region=None,
    boundary="China",
    holes=["Hong Kong", "Macau"],
    rules={"drones": "restricted"},
    summary="Mainland China's Interim Regulations on the Flight Management of Unmanned Aircraft (the map area excludes Hong Kong and Macao, which have their own rules), in force since 1 January 2024, designate airspace above airports and a surrounding area as unmanned-aircraft controlled airspace, together with airspace above 120 m, restricted and prohibited areas, border areas, military sites and key infrastructure (Article 19). Unless an exemption applies, flights require an application to the air traffic management authority by 12:00 the day before (Article 26).",
    effective_from="2024-01-01", status="in_force",
    source="https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm",
    publisher="State Council of China policy library, text of State Council and Central Military Commission Order 761")

add(name="Indonesia (drones near airports)",
    kind="jurisdiction", scope="jurisdiction", country="ID", region=None,
    boundary="Indonesia",
    rules={"drones": "restricted"},
    summary="Indonesia's Directorate General of Civil Aviation says drones must be registered in SIDOPI GO, flown by a pilot with a Remote Pilot Certificate, kept to a maximum of 120 m (400 ft) above ground in uncontrolled airspace, and flown outside airports' flight operation safety areas (KKOP). Flying in an airport KKOP, military installations or national vital objects is prohibited without official permission (PM 37/2020 and PM 63/2021).",
    status="in_force",
    source="https://hubud.kemenhub.go.id/faq",
    publisher="Directorate General of Civil Aviation, Ministry of Transportation (Indonesia)")

add(name="South Korea (drone flight approval areas)",
    kind="jurisdiction", scope="jurisdiction", country="KR", region=None,
    boundary="South Korea",
    rules={"drones": "restricted"},
    summary="Korea's Ministry of Land, Infrastructure and Transport says that, regardless of a drone's weight or purpose, permission is required before flying in an airfield control zone (9.3 km radius), in no-fly zones (northern Seoul, near the armistice line and around nuclear power plants), or above 150 m. Control zones around airports and areas around nuclear plants require flight approval and are monitored by drone detection systems.",
    status="in_force",
    source="https://drone.onestop.go.kr/introduce/systemintro1",
    publisher="Ministry of Land, Infrastructure and Transport (Drone One-Stop)")
