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
