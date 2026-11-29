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
