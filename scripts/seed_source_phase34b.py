"""Phase 34b (2026-12-19, second batch, continued): officially sourced entries.
Four more Taiwan local governments' revised lists of prohibited or restricted drone areas, all taking effect 22 December 2026
(Keelung City, Hsinchu City, Taitung County, Hualien County), each read from the government's own announcement PDF on 2026-12-19.
Plus smart-glasses rules: University of Helsinki examinations, University of Galway examination regulations (QA229, May 2026),
Sakarya University exam security announcement (7 June 2026), Wolverhampton Grand Theatre and Charing Cross Theatre terms,
and Glenstone's photography policy. Summaries say only what the source says."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-19")
    E.append(kw)

COMMON = ("Outside prohibited and restricted areas and the areas around airports and airfields, the listed areas up to 400 feet above "
          "the ground are prohibited or restricted for remote-controlled drone flying. Government bodies, schools and legal persons doing "
          "official work in those areas must apply to the local government for consent. The announcement is in Chinese.")

add(
    name="Keelung City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="keelung-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Keelung City",
    boundary="Keelung City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Keelung City Government announced on 1 December 2026 (document no. 1150152935B, under Article 99-13(2) of the Civil Aviation Act) "
             "Keelung's 'areas, times and other management matters for remote-controlled drone flying activities', the matters drone operators must "
             "follow, and other management matters, taking effect on 22 December 2026. " + COMMON + " The announcement says the earlier Keelung "
             "announcement of 8 June 2026 (document no. 1150228483B) stops applying from 22 December 2026."),
    date="2026-12-01", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Keelung City Government announcement, 1 December 2026, PDF posted by the Nuannuan District Office, read 2026-12-19): "
                    "'公告115年第2次本市遙控無人機飛航活動之區域、時間、無人機操作人遵守事項及其他管理事項，並自115年12月22日起生效' (announces the second 2026 revision of the "
                    "city's drone flying areas, times, operator duties and other management matters, taking effect 22 December 2026); "
                    "'另本府前於115年6月8日...公告自115年12月22日起廢止'. Owners or operators who break the announcement face a ban on the activity and a fine "
                    "of up to NT$300,000; in serious cases the drone may be confiscated."),
    source="https://www.klnn.klcg.gov.tw/tw/klnn/848-325294.html",
    publisher="Keelung City Government (posted by the Keelung City Nuannuan District Office)",
    source_type="official",
)

add(
    name="Hsinchu City prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="hsinchu-city-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Hsinchu City",
    boundary="Hsinchu City, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Hsinchu City Government announced on 7 December 2026 (document no. 11502092251, under Article 99-13(2) of the Civil Aviation Act) "
             "a revised version of Hsinchu City's 'prohibited or restricted areas for remote-controlled drone flying activities', taking effect on "
             "22 December 2026. " + COMMON + " The attached list has 194 numbered areas, such as substations, telecom sites, prisons, universities and "
             "the Hsinchu Science Park, and its rows say drone flying is prohibited in those areas. The announcement says the earlier announcement of "
             "17 June 2026 stops applying from 22 December 2026."),
    date="2026-12-07", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Hsinchu City Government announcement, 7 December 2026, PDF posted by the Hsinchu City East District Health Center, "
                    "read 2026-12-19): '公告本市修正「禁止或限制遙控無人機飛航活動區域」，並自115年12月22日起生效'; '原本府115年6月17日...公告，自115年12月22日起停止適用'. "
                    "The attached area list '禁止或限制遙控無人機飛航活動區域' has 194 numbered rows."),
    source="https://e-health.hcchb.gov.tw/ch/home.jsp?aplistdn=ou%3Dmunicipalnews%2Cou%3Dmessage%2Cou%3Dap_root%2Co%3Dhccg%2Cc%3Dtw&dataserno=202612120001&id=9&mcustomize=municipalnews_view.jsp&mserno=201603180002&parentpath=0%2C1&toolsflag=Y",
    publisher="Hsinchu City Government (posted by the Hsinchu City East District Health Center)",
    source_type="official",
)

add(
    name="Taitung County prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="taitung-county-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Taitung County",
    boundary="Taitung County, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Taitung County Government announced on 3 December 2026 (document no. 1150274980, under Article 99-13(2) of the Civil Aviation Act) "
             "the county's 'areas, times and other management matters for remote-controlled drone flying activities', taking effect on 22 December 2026. "
             + COMMON + " The attached list has 149 numbered areas, such as transmitter stations, water treatment plants, substations, prisons and "
             "Luye paragliding sites; most rows prohibit drone activity, and some allow it only with consent. The township notice says the earlier "
             "county announcement of 24 June 2026 is repealed."),
    date="2026-12-03", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Taitung County Government announcement, 3 December 2026, PDFs posted by the Guanshan Township Office, read "
                    "2026-12-19): '公告遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效'. The township notice says: '旨案公告自115年12月22日起生效，原本府115年6月24日"
                    "府交管字第1150132958號公告廢止'. The attached area list has 149 numbered rows."),
    source="https://www.guanshan.gov.tw/news/detail/3667",
    publisher="Taitung County Government (posted by the Guanshan Township Office)",
    source_type="official",
)

add(
    name="Hualien County prohibited or restricted drone areas (revised list effective 22 December 2026)",
    id="hualien-county-prohibited-or-restricted-drone-areas-dec-2026",
    kind="jurisdiction", scope="jurisdiction", country="TW", region="Hualien County",
    boundary="Hualien County, Taiwan", threshold=0.005,
    rules={"drones": "restricted"},
    summary=("The Hualien County Government announced on 1 December 2026 (document no. 1150236959B, under Article 99-13(2) of the Civil Aviation Act) "
             "the county's 'areas, times and other management matters for remote-controlled drone flying activities', taking effect on 22 December 2026. "
             + COMMON + " The attached list dated for 22 December 2026 has 150 numbered areas, such as transmitter stations, military camps, detention "
             "centres, prisons and substations; most rows prohibit drone activity, and some allow it only with consent."),
    date="2026-12-01", status="starts_soon", effective_from="2026-12-22",
    lifecycle_note=("Official text (Hualien County Government announcement, 1 December 2026, PDF on the Hualien County Public Works Department traffic "
                    "section page, read 2026-12-19): '公告遙控無人機飛航活動之區域、時間及其他管理事項，並自115年12月22日起生效'. The page also offers the matching area list "
                    "'20261222公告-花蓮縣政府遙控無人機限制使用範圍', which has 150 numbered rows, alongside the earlier June 2026 list."),
    source="https://pw.hl.gov.tw/Detail/ac5e88c38ce1442dbc47f31ebcaebb1b",
    publisher="Hualien County Government (Public Works Department, traffic section)",
    source_type="official",
)

add(
    name="University of Helsinki examinations: smart glasses",
    id="university-of-helsinki-examinations-smart-glasses",
    kind="university", scope="venue", country="FI", region="Uusimaa",
    geo="University of Helsinki, Helsinki, Finland",
    rules={"camera_glasses": "prohibited"},
    summary=("A University of Helsinki Studies Service bulletin of 26 August 2026 says wearing smart glasses during examinations is comparable to having "
             "a phone with you, which is considered academic misconduct, and notes that smart glasses can be used to take photos and translate content. "
             "Misconduct leads to a failing grade, and disciplinary measures are assessed case by case. The bulletin says the use of smart glasses is "
             "already prohibited and that a section on it will be added to the university guidelines on academic misconduct. It also says students "
             "must check with the teacher that there are no obstacles to recording lectures with smart glasses."),
    date="2026-08-26", status="in_force",
    lifecycle_note=("Official text (University of Helsinki Studies Service bulletin, 26 August 2026, updated 2 September 2026, read 2026-12-19): "
                    "'Wearing smart glasses during examinations is comparable to having a phone with you, which is considered academic misconduct.' "
                    "'Although the use of smart glasses is already prohibited, we will add a section on this to the University guidelines on academic "
                    "misconduct'. The map point is the university as a representative point."),
    source="https://studies.helsinki.fi/instructions/news/same-rules-apply-smart-glasses-other-technical-devices",
    publisher="University of Helsinki (Studies Service)",
    source_type="official",
)

add(
    name="University of Galway examination venues: examination regulations on smart glasses",
    id="university-of-galway-examination-venues-smart-glasses",
    kind="university", scope="venue", country="IE", region="County Galway",
    geo="University of Galway, Galway, Ireland",
    rules={"camera_glasses": "restricted"},
    summary=("The University of Galway Examination Regulations (QA229, dated 6 May 2026) say students are not allowed to bring personal valuables into "
             "the examination venue, including wearable technology such as smart watches, smart rings and smart glasses, recording devices or other "
             "electronic devices (medical devices excluded). If a student has a smart watch, smart glasses or other wearable technology during the "
             "examination, they will be asked to turn it off and follow the Lead Invigilator's instructions. No items, including wearable technology "
             "such as smart glasses, may be taken to the toilet during an examination."),
    date="2026-05-06", status="in_force",
    lifecycle_note=("Official text (University of Galway, Examination Regulations QA229, 6 May 2026, approved by the Academic Council Standing "
                    "Committee, read 2026-12-19): 'Students are not allowed to bring personal valuables into the examination venue including wearable "
                    "technology (such as smart watches, smart rings and smart glasses), recording devices, or other electronic devices (excludes medical "
                    "devices). If you are in procession of a smart watch, smart glasses or other wearable technology during your examination you will be "
                    "asked to turn it off and follow any instructions given by the Lead Invigilator.'"),
    source="https://www.ugal.ie/media/registry/exams/policiesprocedures/QA229-Exam-Regulations---May-2026.pdf",
    publisher="University of Galway (Academic Council Standing Committee)",
    source_type="official",
)

add(
    name="Sakarya University examinations: exam security rules on smart glasses",
    id="sakarya-university-examinations-smart-glasses",
    kind="university", scope="venue", country="TR", region="Sakarya",
    geo="Sakarya University, Serdivan, Sakarya, Turkey",
    rules={"camera_glasses": "prohibited"},
    summary=("A Sakarya University exam security announcement published on 7 June 2026 says that, because of a recent increase in cheating during "
             "examinations, additional examination security rules have been introduced, and all students must comply with them during examinations. "
             "Devices prohibited in examination halls include mobile phones, smartwatches and all wearable technological and electronic devices, "
             "wireless earphones, and smart glasses and accessories with camera functionality such as button cameras and pen cameras. Taking photos "
             "or copies of exam questions or answers, and possessing concealed electronic devices, count as cheating attempts and lead to disciplinary "
             "proceedings."),
    date="2026-06-07", status="in_force",
    lifecycle_note=("Official text (Sakarya University announcement 'Exam Security', published 7 June 2026, read 2026-12-19): 'The following devices are "
                    "prohibited in examination halls: Mobile phones, Smartwatches and all types of wearable technological and electronic devices, "
                    "Wireless earphones and nano earpieces, Smart glasses and accessories with camera functionality (button cameras, pen cameras, etc.)'."),
    source="https://seng.sakarya.edu.tr/en/duyuru/goster/158687/exam-security",
    publisher="Sakarya University",
    source_type="official",
)

add(
    name="Wolverhampton Grand Theatre: terms and conditions on smart glasses and recording",
    id="wolverhampton-grand-theatre-smart-glasses-and-recording",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Grand Theatre, Lichfield Street, Wolverhampton, England",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=("Wolverhampton Grand Theatre's terms and conditions of sale say cameras and any form of audio or visual recording equipment are forbidden "
             "within the auditorium. They say smart glasses and all other wearable recording technology, including AI-enabled devices, are strictly "
             "forbidden in all areas of the building. Management reserves the right to refuse admission or ask a ticket holder to leave."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Wolverhampton Grand Theatre, Terms & Conditions of Sale, read 2026-12-19): 'Cameras and any form of audio or visual "
                    "recording equipment are forbidden within the auditorium. Smart glasses and all other wearable recording technology including "
                    "AI-enabled devices are strictly forbidden in all areas of the building.'"),
    source="https://www.grandtheatre.co.uk/terms-conditions-of-sale/",
    publisher="Wolverhampton Grand Theatre",
    source_type="official",
)

add(
    name="Charing Cross Theatre, London: terms and conditions on recording and smart glasses",
    id="charing-cross-theatre-london-recording-and-smart-glasses",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Charing Cross Theatre, Villiers Street, London, England",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=("Charing Cross Theatre's terms and conditions say the use of recording equipment of any kind, including smart glasses, is strictly "
             "prohibited, and that unauthorised recordings will be confiscated and cancelled."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Charing Cross Theatre terms and conditions, read 2026-12-19): 'The use of recording equipment of any kind, including "
                    "Smart Glasses is strictly prohibited. Unauthorised recordings will be confiscated and cancelled.'"),
    source="https://charingcrosstheatre.co.uk/about-us/terms-and-conditions",
    publisher="Charing Cross Theatre",
    source_type="official",
)

add(
    name="Glenstone museum, Potomac: photography policy on smart glasses and drones",
    id="glenstone-museum-potomac-photography-policy",
    kind="museum", scope="venue", country="US", region="Maryland",
    geo="Glenstone, Glen Road, Potomac, Maryland, United States",
    rules={"camera_glasses": "restricted", "recording": "restricted", "drones": "restricted"},
    summary=("Glenstone's photography policy says photography is not allowed indoors but is allowed in the landscape, and asks visitors not to use "
             "auxiliary lighting, selfie sticks, drones, smart glasses or tripods at Glenstone. It says smart glasses are not excepted from the "
             "photography policy: they may not be used to capture any indoor photos or videos, and may not be used to film videos of staff or other "
             "visitors without informed consent."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Glenstone Photography Policy, read 2026-12-19): 'We don't allow photography indoors ... but feel free to snap away in "
                    "the landscape. We just ask that you watch the art, and your step, when taking any pictures-and please don't use auxiliary lighting, "
                    "selfie sticks, drones, smart glasses, or tripods at Glenstone. Please note: smart glasses are not excepted from the photography "
                    "policy - they may not be used to capture any indoor photos or videos, and they may not be used to film videos of staff or other "
                    "visitors without informed consent.'"),
    source="https://www.glenstone.org/visit/guides/photography-policy",
    publisher="Glenstone",
    source_type="official",
)
