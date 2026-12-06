"""Phase 18 (2026-12-06): Australian and German venues, councils and campuses, and SI 2023/1101 prison zones (Schedule rows 34-65).
Each read from its official page on 2026-12-06."""
from uk_prisons_si_2023_1101 import add_prisons
E = []

def add(**kw):
    E.append(kw)

add(name="Millerntor-Stadion (FC St. Pauli, Hamburg)", id="millerntor-stadion-fc-st-pauli-hamburg", kind="venue", scope="venue", country="DE", region="Hamburg",
    geo="Millerntor-Stadion, Hamburg, Germany", rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary="FC St. Pauli's Stadionordnung for the Millerntor-Stadion lists, among items visitors may not bring, glasses with an integrated camera or sound-recording function (smart glasses) and comparable body-worn devices with that function, except aids where there is a justified need, and smartphones, which are expressly exempt. Video cameras without permission are also prohibited. The club's announcement says the change responds to the possibility of recording people unnoticed and without consent, and was discussed beforehand with fan and inclusion groups. Drones are not stated in the lines read.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (fcstpauli.com, Stadionordnung, read 2026-12-06): \"l) Brillen mit integrierter Kamera- oder Tonaufnahmefunktion (sog. Smart Glasses) sowie vergleichbare am Körper tragbare Geräte mit entsprechender Funktion (mit Ausnahme von Hilfsmitteln bei begründetem Bedarf und Smartphones)\" and \"j) Videokameras ohne entsprechende Genehmigung\". The announcement 'Der FC St. Pauli untersagt Smart Glasses am Millerntor' does not give a start date in the text read.",
    source="https://www.fcstpauli.com/millerntor/stadion/stadionordnung", publisher="FC St. Pauli",
    via="https://www.fcstpauli.com/news/der-fc-st-pauli-untersagt-smart-glasses-am-millerntor")

add(name="Marvel Stadium (Melbourne)", kind="venue", scope="venue", country="AU", region="Victoria",
    geo="Marvel Stadium, Docklands, Melbourne, Australia", rules={"drones": "prohibited", "recording": "restricted"},
    summary="Marvel Stadium's conditions of entry say the carriage and operation of drones (or any such aircraft) or other remote-controlled vehicles is strictly prohibited. The stadium may inspect bags for prohibited items, which include professional cameras, audio recording equipment, video cameras and tripods. Camera glasses are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (marvelstadium.com.au conditions of entry, read 2026-12-06): \"The carriage and operation of drones (or any such aircraft) or other remote controlled vehicles is strictly prohibited.\" Prohibited items include \"professional cameras, audio recording equipment, video cameras or tripods\".",
    source="https://www.marvelstadium.com.au/conditions-of-entry", publisher="Marvel Stadium (Melbourne Stadiums Ltd)")

add(name="University of Melbourne (wearable devices)", kind="university", scope="venue", country="AU", region="Victoria",
    geo="University of Melbourne, Parkville, Australia", rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="The University of Melbourne's guidance 'Student Use of Wearable Devices' names smart eyewear such as Meta Glasses among wearables. It says the Student Code of Conduct (MPF1324) sets rules on students taking photographs, videos or audio recordings of meetings, lectures, tutorials, rehearsals, performances or practical classes, requiring permission from the supervising staff member and from identifiable individuals, and the Student Academic Integrity Policy (MPF1310) prohibits using wearables to gain an unfair advantage in assessment; a wearable's presence can breach assessment rules whether or not it was used. Wearables may be used under an academic adjustment plan or alternative exam arrangement. Drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (academicintegrity.unimelb.edu.au, read 2026-12-06): the Student Code of Conduct \"sets rules on students taking photographs, videos, or audio recordings of meetings, lectures, tutorials, rehearsals, performances, or practical classes. It requires that the staff member supervising the activity give permission, as well as any identifiable individuals\".",
    source="https://academicintegrity.unimelb.edu.au/student-use-of-wearable-devices", publisher="University of Melbourne")

add(name="University of Queensland (recording of teaching)", kind="university", scope="venue", country="AU", region="Queensland",
    geo="University of Queensland, St Lucia, Brisbane, Australia", rules={"recording": "restricted"},
    summary="The University of Queensland's Recording of Teaching Procedure says students are not permitted to record teaching in any venue, or online, without the permission of the Course Coordinator; where permission is given, students must not share the recording, and recording or sharing without permission may amount to misconduct. Camera glasses and drones are not stated.",
    status="in_force", date="2026-12-06",
    lifecycle_note="Official text (UQ Policy and Procedure Library, Recording of Teaching Procedure, read 2026-12-06): \"Students are not permitted to record teaching in any venue, or online, without the permission of the Course Coordinator.\"",
    source="https://policies.uq.edu.au/document/view-current.php?id=240", publisher="University of Queensland")

add(name="Sutherland Shire Council facilities (smart glasses and recording)", id="sutherland-shire-council-facilities-smart-glasses", kind="local_government", scope="organization", country="AU", region="New South Wales",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="Sutherland Shire Council's media release of 13 October 2026 says Council unanimously endorsed new measures at its 12 October 2026 meeting: updated conditions of entry across Council leisure centres, libraries, Hazelhurst Arts Centre, early education centres and corporate customer service spaces, restricting the use of smart glasses and other camera-enabled or recording-capable eyewear and prohibiting unauthorised filming, photography and audio or video recording without prior approval from Council. Exemptions will be available for people who rely on wearable technology for accessibility, medical, communication or disability support. Listed as proposed because the release describes changes that 'will' be introduced; it does not show the updated conditions in force. Drones are not stated.",
    status="proposed", date="2026-10-12",
    lifecycle_note="Official text (Sutherland Shire Council media release, 13 October 2026, read 2026-12-06): \"The changes will see updated conditions of entry introduced across Council leisure centres, libraries, Hazelhurst Arts Centre, early education centres and corporate customer service spaces, restricting the use of smart glasses and other camera-enabled or recording-capable eyewear, and prohibiting unauthorised filming, photography and audio or video recording without prior approval from Council.\" The council's site refused the registry's fetcher; the text was read through a public fetch of the same page.",
    source="https://www.sutherlandshire.nsw.gov.au/your-council/news-and-publications/council-news/sutherland-shire-council-unanimously-backs-new-privacy-measures-for-smart-glasses-and-wearable-devices",
    publisher="Sutherland Shire Council")

add(name="Balranald Shire Council facilities (Smart Glasses and Recording Devices Policy)", id="balranald-shire-council-smart-glasses-and-recording-policy", kind="local_government", scope="organization", country="AU", region="New South Wales",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary="Balranald Shire Council's Smart Glasses and Recording Devices Policy (adopted October 2026) treats smart glasses and other wearable cameras as recording devices and applies at Council-controlled buildings, workplaces, facilities, programs, events and services, not as a blanket ban on lawful photography in streets or open reserves. Its standard signage says smart glasses and wearable cameras must not be used to record without approval in controlled facilities; in high-privacy areas there is no photography, video, audio recording or livestreaming and smart glasses must be removed, stored or have recording switched off; at Balranald Swimming Pool there is no recording in toilets, showers or change rooms, and recording with smart glasses or wearable cameras is not permitted. Reasonable adjustments are considered for people with disability. Drones are not stated.",
    status="in_force", date="2026-10-01",
    lifecycle_note="Official text (Balranald Shire Council policy register, Smart Glasses and Recording Devices Policy, Appendix A, read 2026-12-06): \"Smart glasses and wearable cameras must not be used to record without approval.\" and, for the swimming pool, \"Recording with smart glasses or wearable cameras is not permitted.\" The document's minute number and adoption date fields are blank; it says 'Policy adopted: October 2026'.",
    source="https://balranald.nsw.gov.au/wp-content/uploads/2026/11/Policy-Smart-Glasses-and-Recording-Devices-2026.pdf",
    publisher="Balranald Shire Council")

add_prisons(E, 34, 66)
