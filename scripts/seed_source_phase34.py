"""Phase 34 (2026-12-19, second batch): officially sourced entries.
Revised city-wide lists of prohibited or restricted drone areas announced by six Taiwan city governments, all taking effect
22 December 2026 (Taipei, New Taipei, Taoyuan, Taichung, Tainan, Kaohsiung), each read from the city government's own
announcement and attachment on 2026-12-19. Plus venue and campus rules on smart glasses: QPAC (Brisbane) conditions of
entry, Ensemble Arts Philly audience guidelines, Stanford guidance on smart devices during assessments, and the University
of Chicago SDS Testing Center exam proctoring policy. Summaries say only what the source says."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-19")
    E.append(kw)

COMMON = ("Outside prohibited and restricted areas and the areas around airports and airfields, the listed areas up to 400 feet above "
          "the ground are prohibited or restricted for remote-controlled drone flying. Government bodies, schools and legal persons doing "
          "official work in those areas must apply to the city government for consent. The announcement is in Chinese.")

add(
    name="Taipei City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="taipei-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Taipei City",
    boundary="Taipei City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Taipei City Government announced on 30 November 2026 (document no. 11501557482, under Article 99-13(2) of the Civil Aviation Act) "
             "a revised version of Taipei's 'areas, times and other management matters for remote-controlled drone flying activities', taking effect "
             "on 22 December 2026. " + COMMON + " The attached list names areas such as weather stations, and the areas in the list say drone flying "
             "is prohibited there."),
    date="2026-11-30", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Taipei City Government announcement, 30 November 2026, PDF linked from gov.taipei news, read 2026-12-19): "
                    "'修正臺北市遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效' (revises Taipei City's areas, times and other management "
                    "matters for drone flying, taking effect 22 December 2026). The attached area list marks its rows '本區禁止遙控無人機飛航活動' "
                    "(drone flying is prohibited in this area). Earlier Taipei lists are replaced by this one from that date."),
    source="https://www.gov.taipei/News_Content.aspx?n=D0042A87C2F0270A&s=F0EE78B37A76D079&sms=78D644F2755ACCAA",
    publisher="Taipei City Government",
    source_type="official",
)

add(
    name="New Taipei City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="new-taipei-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="New Taipei City",
    boundary="New Taipei City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The New Taipei City Government announced on 8 December 2026 (document no. 1152357175, under Article 99-13(2) of the Civil Aviation Act) "
             "revised 'areas, times and other management matters for remote-controlled drone flying activities', taking effect on 22 December 2026. "
             + COMMON + " The attached spreadsheet lists areas such as universities, radar stations and telecom sites; some rows prohibit drone "
             "activity, and others allow it only with the consent of the managing body."),
    date="2026-12-08", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (New Taipei City Government announcement, 8 December 2026, PDF on newtaipei.travel, New Taipei City Government "
                    "Tourism and Travel Department, read 2026-12-19): '修正遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效' (revises the areas, times "
                    "and other management matters for drone flying, taking effect 22 December 2026). The attached spreadsheet '縣市政府限制使用範圍' lists "
                    "the areas with coordinates."),
    source="https://newtaipei.travel/administration/zh-tw/event/newsdetail/822",
    publisher="New Taipei City Government (posted by the New Taipei City Government Tourism and Travel Department)",
    source_type="official",
)

add(
    name="Taoyuan City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="taoyuan-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Taoyuan City",
    boundary="Taoyuan City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Taoyuan City Government announced on 2 December 2026 (document no. 11503389842, under Article 99-13(2) of the Civil Aviation Act) "
             "a revised version of Taoyuan's 'prohibited or restricted areas, times and other management matters for remote-controlled drone flying "
             "activities', taking effect on 22 December 2026. " + COMMON + " The announcement also sets out how drone activity can be approved in "
             "emergencies such as disaster relief and search and rescue."),
    date="2026-12-02", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Taoyuan City Government announcement, 2 December 2026, PDF attached to the Taoyuan scenic area administration "
                    "news page, read 2026-12-19): '修正本市禁止或限制遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效' (revises the city's prohibited or "
                    "restricted drone areas, times and other management matters, taking effect 22 December 2026). The zone list itself is referred to "
                    "as an attachment and was not counted here."),
    source="https://www.scenic.tycg.gov.tw/News_Content.aspx?n=9476&s=2017000",
    publisher="Taoyuan City Government (posted by the Taoyuan City Government Scenic Area Administration)",
    source_type="official",
)

add(
    name="Taichung City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="taichung-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Taichung City",
    boundary="Taichung City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Taichung City Government announced on 3 December 2026 (document no. 1150415916, under Article 99-13(2) of the Civil Aviation Act) "
             "revised 'areas, times and other management matters for remote-controlled drone flying activities', taking effect on 22 December 2026, "
             "and issued a correction to the announcement and its attachment on 18 December 2026 (document no. 1150437069). " + COMMON + " The "
             "attachment lists areas such as highways, railways, high-speed rail, the metro and wetlands, with coordinates."),
    date="2026-12-03", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Taichung City Government announcements of 3 December and 18 December 2026, PDFs on the Taichung City Government "
                    "Transportation Bureau drone page, read 2026-12-19): '公告修正遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效' and '更正本府115年12月3日公告之"
                    "遙控無人機飛航活動之區域、時間及其他管理事項附件，並自115年12月22日起生效'. Owners or operators who break the rules face a ban on the activity and a "
                    "fine of up to NT$300,000; in serious cases the drone may be confiscated."),
    source="https://www.traffic.taichung.gov.tw/form/index-1.asp?Parser=2,7,523,52,,,6891",
    publisher="Taichung City Government (Transportation Bureau drone page)",
    source_type="official",
)

add(
    name="Tainan City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="tainan-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Tainan City",
    boundary="Tainan City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Tainan City Government announced on 17 December 2026 (document no. 1151753991A, under Article 99-13(2) of the Civil Aviation Act) "
             "revised 'areas, times and other management matters for remote-controlled drone flying activities', taking effect on 22 December 2026. "
             "The announcement says this revision adds 14 areas, deletes 2 and amends 18 compared with the previous list, bringing the total to 304 "
             "prohibited or restricted drone areas. " + COMMON),
    date="2026-12-17", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Tainan City Government announcement, 17 December 2026, PDF on tainan.gov.tw, read 2026-12-19): '公告修正本市"
                    "「遙控無人機飛航活動之區域、時間及其他管理事項」，並自115年12月22日起生效'; '修正後共計304筆（原本府115年6月11日府交經字第1150907411A號公告292筆，本次新增"
                    "14筆、刪除2筆，另有18筆修正部分資訊）'."),
    source="https://www.tainan.gov.tw/News_Content.aspx?n=4977&s=8852072",
    publisher="Tainan City Government",
    source_type="official",
)

add(
    name="Kaohsiung City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="kaohsiung-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Kaohsiung City",
    boundary="Kaohsiung City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Kaohsiung City Government announced on 3 December 2026 (document no. 11551970601, under Article 99-13(2) of the Civil Aviation Act) "
             "a revised version of Kaohsiung's 'prohibited or restricted areas for remote-controlled drone flying activities', taking effect on "
             "22 December 2026. " + COMMON + " The attached list includes highways, railways, high-speed rail, refineries and sports venues; some "
             "rows prohibit drone activity, and others allow it only with the consent of the managing agency. Drone flying for emergency medical "
             "response or drills may be exempt from the prohibitions or restrictions."),
    date="2026-12-03", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Kaohsiung City Government announcement, 3 December 2026, PDF on the Kaohsiung Transportation Bureau drone page, "
                    "read 2026-12-19): '公告修正本市「禁止或限制遙控無人機飛航活動區域」，並自115年12月22日起生效'. The transportation bureau lists the announcement as "
                    "published 3 December 2026 and effective 22 December 2026. A district office notice says the earlier 25 June 2026 announcement is "
                    "repealed."),
    source="https://www.tbkc.gov.tw/Service/TrafficPlan/Drone?id=abd4ffe6-8711-4a43-80bb-87278a13b196",
    publisher="Kaohsiung City Government (Transportation Bureau drone page)",
    source_type="official",
)

add(
    name="Queensland Performing Arts Centre (QPAC), Brisbane: conditions of entry",
    id="queensland-performing-arts-centre-qpac-conditions-of-entry",
    kind="venue", scope="venue", country="AU", region="Queensland",
    geo="Queensland Performing Arts Centre, Brisbane, Australia",
    rules={"camera_glasses": "restricted", "recording": "prohibited"},
    summary=("QPAC's Terms and Conditions of Entry say that, unless the device is used as an accessibility aid, visitors must turn off and keep "
             "turned off all electronic devices while in any performance location. Electronic devices include mobile telephones and watches, cameras "
             "and video recorders, tape recorders, smart glasses, paging devices and any other digital or audio recording, broadcast or communications "
             "device. Visitors may not photograph, record, livestream or otherwise capture material in the performance location unless QPAC expressly "
             "permits it; anyone who does not follow staff directions to stop and delete unauthorised material will be required to leave."),
    date=None, status="in_force",
    lifecycle_note=("Official text (QPAC Terms and Conditions of Entry, paragraphs 27 to 29, read 2026-12-19): 'Unless an Electronic Device is being "
                    "used as an Accessibility Aid ... you must turn off, and keep turned off, all Electronic Devices while in any Performance Location.' "
                    "'Electronic Devices include: (a) mobile telephones and watches; (b) cameras and video recorders; (c) tape recorders; (d) smart "
                    "glasses ...' 'You are not permitted to photograph, record, livestream or otherwise capture material in the Performance Location, "
                    "unless expressly permitted by QPAC.'"),
    source="https://qpac.com.au/about/corporate-information/conditions-of-entry",
    publisher="Queensland Performing Arts Centre (QPAC)",
    source_type="official",
)

add(
    name="Ensemble Arts Philly venues, Philadelphia: audience guidelines",
    id="ensemble-arts-philly-venues-audience-guidelines",
    kind="venue", scope="organization", country="US", region="Pennsylvania",
    geo="Kimmel Center for the Performing Arts, Philadelphia, Pennsylvania, United States",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary=("Ensemble Arts Philly's guidelines and policies for audience members ask them to comply with all performance-specific regulations, "
             "including the use of photography, the use of audio or video recording equipment, and silencing cell phones. They say prohibited use of "
             "audio or video recording equipment includes wearable devices such as smart watches and smart glasses (for example Apple Watches and "
             "Ray-Ban Meta glasses). Audience members are also asked to follow staff directions and not bring prohibited items."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Ensemble Arts Philly, Guidelines & Policies, read 2026-12-19): 'Comply with all performance-specific regulations, "
                    "including, but not limited to, the use of photography, the use of audio and/or video recording equipment, and the silencing of cell "
                    "phones. Prohibited use of audio and/or video recording equipment is inclusive of wearable devices such as smart watches and smart "
                    "glasses (i.e., Apple watches, Ray Bans Meta glasses, etc.).' The rules are described as performance-specific."),
    source="https://www.ensembleartsphilly.org/plan-your-visit/guidelines-and-policies",
    publisher="Ensemble Arts Philly",
    source_type="official",
)

add(
    name="Stanford University assessments: smart devices and smart glasses guidance",
    id="stanford-university-assessments-smart-glasses-guidance",
    kind="university", scope="venue", country="US", region="California",
    geo="Stanford University, Stanford, California, United States",
    rules={"camera_glasses": "prohibited"},
    summary=("Stanford's Academic Integrity Working Group guidance on smart devices and generative AI says smart devices, including cell phones, "
             "tablets, smart watches, smart glasses and other internet-capable devices, are not permitted during quizzes, exams or other assessments "
             "unless explicitly authorized by the instructor. Devices should be turned completely off and stored away in a backpack or bag, not kept "
             "on a person's body, before assessments begin. People who wear prescription smart glasses must have regular, non-technology-enabled "
             "glasses for quizzes, exams and similar academic activities, as smart glasses are not permitted to be worn during assessments."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Stanford University Student Affairs, AIWG guidance, read 2026-12-19): 'Smart devices, including but not limited to "
                    "cell phones, tablets, smart watches, smart glasses, and other internet-capable devices, are not permitted during quizzes, exams, or "
                    "other assessments unless explicitly authorized by the instructor.' The page presents this as guidance from the Academic Integrity "
                    "Working Group."),
    source="https://studentaffairs.stanford.edu/AIWG",
    publisher="Stanford University (Student Affairs, Academic Integrity Working Group)",
    source_type="official",
)

add(
    name="University of Chicago SDS Testing Center: exam proctoring policy",
    id="university-of-chicago-sds-testing-center-smart-glasses",
    kind="university", scope="venue", country="US", region="Illinois",
    geo="University of Chicago, Chicago, Illinois, United States",
    rules={"camera_glasses": "prohibited"},
    summary=("The University of Chicago Student Disability Services exam proctoring policies say AI-enabled smart glasses and other wearable devices "
             "capable of recording, transmitting, receiving, storing or displaying information are not permitted in the SDS Testing Center. The "
             "prohibition includes prescription smart glasses; students who need prescription eyewear must bring non-smart prescription glasses. "
             "Students wearing AI-enabled smart glasses will be required to remove them before entering the testing room, and failure to comply may "
             "mean the student cannot test with SDS."),
    date=None, status="in_force",
    lifecycle_note=("Official text (University of Chicago SDS Exam Proctoring Policies, read 2026-12-19): 'AI-enabled smart glasses and other wearable "
                    "devices capable of recording, transmitting, receiving, storing, or displaying information are not permitted in the SDS Testing "
                    "Center. This prohibition includes prescription smart glasses.' The map point is the university campus as a representative point."),
    source="https://disabilities.uchicago.edu/students-2/policies/exam-proctoring-policies/",
    publisher="University of Chicago Student Disability Services",
    source_type="official",
)
