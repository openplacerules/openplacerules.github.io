"""Phase 48 (2026-12-30): Daily registry growth batch, SF Bay Area, London and NYC corridors.
Adds official sources: SF Bay Area hospitals, courts and university; London railways and universities; NYC hospitals,
colleges and transit.
Every URL was fetched live and read on 2026-12-30. Summaries say only what the official source says."""

E = []


def add(**kw):
    kw.setdefault("retrieved", "2026-12-30")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

add(
    name='San Mateo Medical Center (San Mateo): recording in private and confidential areas needs permission',
    id='san-mateo-medical-center-visitor-recording-private-areas',
    kind='hospital',
    scope='venue',
    country='US',
    region='California',
    geo='225 37th Avenue, San Mateo, California',
    rules={'recording': 'restricted'},
    summary="San Mateo Medical Center's visitor information says photography, video, or audio recording is not allowed without permission in private and confidential areas.",
    lifecycle_note='Official text (San Mateo County Health, Visitor Information, read 2026-12-30): "Photography, video, or audio recording is not allowed without permission in private and confidential areas."',
    source='https://smchealth.org/medical-center/san-mateo-medical-center/locations/visitor-information/',
    publisher='San Mateo County Health',
)

add(
    name='MarinHealth Medical Center (Greenbrae): patient consent for recordings or filming',
    id='marinhealth-medical-center-greenbrae-patient-consent-recordings-filming',
    kind='hospital',
    scope='venue',
    country='US',
    region='California',
    geo='Marin General Hospital, Greenbrae',
    rules={'recording': 'restricted'},
    summary="MarinHealth's patient rights state that patients have the right to have their consent obtained for recordings or filming made for purposes other than identification, diagnosis, or treatment.",
    lifecycle_note='Official text (MarinHealth, Patient Rights, read 2026-12-30): "Have consent obtained for recordings or filming made for purposes other than the identification, diagnosis, or treatment."',
    source='https://www.mymarinhealth.org/patients-visitors/medical-center-patients-visitors/your-hospital-stay/patient-rights/',
    publisher='MarinHealth',
)

add(
    name='Stanford Medicine hospital and clinics (Palo Alto): journalists need prior permission to film or photograph',
    id='stanford-medicine-hospital-clinics-palo-alto-media-filming-photography',
    kind='hospital',
    scope='venue',
    country='US',
    region='California',
    geo='Stanford Hospital, Palo Alto',
    rules={'recording': 'restricted'},
    summary='Stanford Medicine says filming and photography on Stanford-owned lands, including the hospital and clinics, are restricted, and most filming and photography require advance permission. Journalists must notify the Office of Communications to obtain permission to come onto Stanford Medicine property and must obtain prior permission to film or photograph in any interior spaces at the medical school and hospital, including clinical spaces. No one at Stanford can be filmed without their permission, except at public events to which the public and media have been invited.',
    lifecycle_note='Official text (Stanford Medicine, For Media, read 2026-12-30): "Journalists must obtain prior permission in order to film or photograph in any interior spaces at the medical school and hospital." "No one at Stanford can be filmed without their permission, except at public events to which the public and media have been invited."',
    source='https://med.stanford.edu/mednews/media',
    publisher='Stanford Medicine',
)

add(
    name='Superior Court of California, County of Sonoma (Santa Rosa): photographing and recording in courthouses limited',
    id='sonoma-county-superior-court-santa-rosa-cameras-recording',
    kind='court',
    scope='venue',
    country='US',
    region='California',
    geo='3055 Cleveland Avenue, Santa Rosa, California',
    rules={'recording': 'restricted'},
    summary="The Sonoma County Superior Court's June 2, 2025 general order says no one except authorized court and court security personnel may photograph, record, broadcast, or activate a camera, microphone, recorder, or broadcasting device in any courtroom or courthouse where the court conducts business. This includes entrances, exits, hallways, escalators, elevators, and adjacent or subterranean court parking areas, except as permitted by local rule 19.3, California Rules of Court rule 1.150, or a court order.",
    lifecycle_note='Official text (Superior Court of California, County of Sonoma, General Order re Cameras in The Courthouse, read 2026-12-30): "may engage in photographing, recording, or broadcasting, or activating any camera, microphone, recorder, or broadcasting device in any courtroom or courthouse in the County where the Court conducts business"',
    source='https://sonoma.courts.ca.gov/news/general-order-re-cameras-courthouse',
    publisher='Superior Court of California, County of Sonoma',
)

add(
    name='Superior Court of California, County of Solano (Fairfield): photography and recording require a court order',
    id='solano-county-superior-court-fairfield-photography-recording-court-order',
    kind='court',
    scope='venue',
    country='US',
    region='California',
    geo='600 Union Avenue, Fairfield, California',
    rules={'recording': 'restricted'},
    summary='Solano County Superior Court local rule 17.1 says photography, filming, videotaping, or electronic recording by the media and general public is not permitted in any part of any courthouse unless by written order of the Presiding Judge. Recording devices may be brought in but must be turned off while being transported, and recording features on phones or watches may not be used. Recording a courtroom or proceeding through courtroom windows or doors is prohibited.',
    lifecycle_note='Official text (Superior Court of California, County of Solano, Local Rule 17.1, July 2026, read 2026-12-30): "photography, filming, videotaping, or electronic recording by the media and general public is not permitted in any part of any courthouse, including but not limited to, entrances, exits, stairways, hallways, elevators, offices, or any other public area within the courthouse, unless by written order of the Presiding Judge."',
    source='https://solano.courts.ca.gov/system/files/general/rule_17_july_2026.pdf',
    publisher='Superior Court of California, County of Solano',
)

add(
    name='Sonoma State University (Rohnert Park): drone operations require prior campus approval',
    id='sonoma-state-university-rohnert-park-drone-prior-campus-approval',
    kind='university',
    scope='venue',
    country='US',
    region='California',
    geo='Sonoma State University, Rohnert Park',
    rules={'drones': 'restricted'},
    summary="Sonoma State University's application for purchase and use of unoccupied aerial systems says all drone operations must be conducted after prior campus approval and in accordance with FAA Part 107 regulations.",
    lifecycle_note='Official text (Sonoma State University, Application for Purchase and Use of Unoccupied Aerial Systems, read 2026-12-30): "All UAS/sUAV (drone) operations must be conducted after prior campus approval and in accordance with FAA Part 107 regulations."',
    source='https://orsp.sonoma.edu/sites/orsp/files/uav_application_form_template_jan._2023.pdf',
    publisher='Sonoma State University',
)

add(
    name='Chiltern Railways (London Marylebone railway station): no flash photography or photos of security equipment at stations',
    id='chiltern-railways-london-marylebone-station-photography',
    kind='transit',
    scope='organization',
    country='GB',
    region='England',
    geo='London Marylebone railway station',
    rules={'recording': 'restricted'},
    summary='Chiltern Railways, which serves London Marylebone, welcomes rail enthusiasts and non commercial photographers at its stations and asks them to advise a member of staff on arrival. Photographers must not use flash photography or take photographs of security related equipment such as CCTV cameras. Tripods must be kept away from the platform edge and behind the yellow line, and staff may ask photographers not to use a tripod at busy times.',
    lifecycle_note='Official text (Chiltern Railways, Photography at Stations, read 2026-12-30): "Do not use flash photography as it can distract train drivers and train despatch staff." "Do not take photographs of security related equipment such as CCTV cameras."',
    source='https://www.chilternrailways.co.uk/customer-service/photography-stations',
    publisher='Chiltern Railways',
)

add(
    name='Thameslink railway (London): filming on trains or at stations needs advance permission',
    id='thameslink-railway-london-filming-advance-permission',
    kind='transit',
    scope='organization',
    country='GB',
    region='England',
    geo='London Bridge station',
    rules={'recording': 'restricted'},
    summary='Thameslink says anyone who would like to film on its trains or at one of its stations needs to get permission in advance. Commercial projects and news and current affairs filming or photography have separate contacts.',
    lifecycle_note='Official text (Thameslink, Media Centre, read 2026-12-30): "If you’d like to film on our trains or at one of our stations, you’ll need to get permission in advance."',
    source='https://www.thameslinkrailway.com/media-centre',
    publisher='Thameslink',
)

add(
    name="Greater Anglia railway (London Liverpool Street): filming requires press office permission and seven days' notice",
    id='greater-anglia-railway-london-liverpool-street-filming-permission',
    kind='transit',
    scope='organization',
    country='GB',
    region='England',
    geo='Liverpool Street station, London',
    rules={'recording': 'restricted'},
    summary="Greater Anglia, which serves London Liverpool Street, says anyone wanting to film on its trains, at its stations or anywhere on its network must have permission from the press office. It requires at least seven days' notice for all filming applications, except for breaking news.",
    lifecycle_note='Official text (Greater Anglia, Filming Request, read 2026-12-30): "Anyone wanting to film on our trains, at our stations or anywhere on the Greater Anglia network must have permission from the press office." "We require at least seven days\' notice for all filming applications with the exception of breaking news."',
    source='https://www.greateranglia.co.uk/form/filming-request',
    publisher='Greater Anglia',
)

add(
    name='Southeastern railway (London): filming requests for trains and stations currently not accepted',
    id='southeastern-railway-london-filming-requests-currently-not-accepted',
    kind='transit',
    scope='organization',
    country='GB',
    region='England',
    geo='London Charing Cross railway station',
    rules={'recording': 'prohibited'},
    summary='Southeastern, the railway serving south east London and Kent, says it is currently unable to accept filming requests on its trains or at its stations and asks people to check back soon.',
    lifecycle_note='Official text (Southeastern, Working with us, read 2026-12-30): "We are currently unable to accept filming requests on our trains or at our stations."',
    source='https://www.southeasternrailway.co.uk/get-in-touch/working-with-us',
    publisher='Southeastern',
)

add(
    name='SOAS University of London library: filming and photography must be pre-authorised',
    id='soas-university-of-london-library-photography-filming',
    kind='university',
    scope='venue',
    country='GB',
    region='England',
    geo='SOAS University of London',
    rules={'recording': 'restricted'},
    summary='SOAS Library allows users to use a phone or camera to copy extracts from library materials as an alternative to photocopying, subject to specific rules in the Special Collections Reading Room. All other filming and photography must be pre-authorised. In the Special Collections Reading Room, self-service photography of archives and similar material is allowed with permission from the supervisor on duty.',
    lifecycle_note='Official text (SOAS University of London, SOAS Library Rules, read 2026-12-30): "All other filming and photography must be pre-authorised."',
    source='https://soas.ac.uk/sites/default/files/2025-07/LIB-092-01%20SOAS%20Library%20Rules.pdf',
    publisher='SOAS University of London',
)

add(
    name="Birkbeck, University of London: recording teaching sessions requires the teacher's consent",
    id='birkbeck-university-of-london-recording-teaching-sessions',
    kind='university',
    scope='venue',
    country='GB',
    region='England',
    geo='Birkbeck, University of London, Malet Street',
    rules={'recording': 'restricted'},
    summary='Birkbeck students may only record teaching sessions where the teacher responsible for the session has given verbal or written consent. Requests should be made before the recording. Covert recording of lectures is not permitted and is treated as a disciplinary offence.',
    lifecycle_note='Official text (Birkbeck, University of London, Recording of lectures and other teaching sessions, read 2026-12-30): "Students may only record teaching sessions where the teacher responsible for the session has given their consent (verbally or in writing, e.g. by email) and recordings of teaching sessions may not be made by students, unless this consent has been given." "Covert recording of lectures is not permitted and will be treated as a disciplinary offence."',
    source='https://www.bbk.ac.uk/professional-services/registry-services/student-policies-2026-27/recording-of-lectures-and-other-teaching-sessions',
    publisher='Birkbeck, University of London',
)

add(
    name='University of Greenwich (London) libraries: filming requires Library Manager permission',
    id='university-of-greenwich-london-libraries-filming-permission',
    kind='university',
    scope='venue',
    country='GB',
    region='England',
    geo='University of Greenwich, London',
    rules={'recording': 'restricted'},
    summary='University of Greenwich libraries ask visitors to apply for permission before visiting a library to film or take photographs. Filming is only permitted with the permission of the Library Manager or their designated representative. Applications must normally be submitted at least five working days before the proposed filming date.',
    lifecycle_note='Official text (University of Greenwich, Filming Guidelines, read 2026-12-30): "Filming is only permitted with the permission of the Library Manager or their designated representative at the specific library you wish to visit." "Applications for filming and photography must normally be submitted at least five working days before the proposed filming date."',
    source='https://libguides.gre.ac.uk/filming',
    publisher='University of Greenwich',
)

add(
    name='Royal Academy of Music (London): no unauthorised photography or recording in performance venues',
    id='royal-academy-of-music-london-performance-venues-recording',
    kind='university',
    scope='venue',
    country='GB',
    region='England',
    geo='Royal Academy of Music, London',
    rules={'recording': 'restricted'},
    summary="The Royal Academy of Music in London says no unauthorised photography, video filming, or audio recording is permitted inside its performance venues. Many of its events are filmed or photographed for the Academy's historical archive and promotional purposes.",
    lifecycle_note='Official text (Royal Academy of Music, Your visit, read 2026-12-30): "No unauthorised photography, video filming, or audio recording is permitted inside our performance venues."',
    source='https://www.ram.ac.uk/your-visit',
    publisher='Royal Academy of Music',
)

add(
    name='VA New York Harbor Health Care (New York City): cameras prohibited except for authorized official business',
    id='va-new-york-harbor-health-care-visitation-policy-cameras',
    kind='hospital',
    scope='venue',
    country='US',
    region='New York',
    geo='423 East 23rd Street, Manhattan, New York',
    rules={'recording': 'restricted'},
    summary="VA New York Harbor Health Care's visitation policy says visitors are not allowed to bring weapons, cameras, or other prohibited items into the medical center, except when conducting official business authorized by the Director or their designee.",
    lifecycle_note='Official text (VA New York Harbor Health Care, Policies, read 2026-12-30): "You\'re not allowed to bring weapons, cameras, or other prohibited items into the medical center, except when you\'re conducting official business authorized by the Director or their designee."',
    source='https://www.va.gov/new-york-harbor-health-care/policies/',
    publisher='VA New York Harbor Health Care',
)

add(
    name='VA Bronx Health Care (James J. Peters VA Medical Center, New York City): cameras prohibited except for authorized official business',
    id='va-bronx-health-care-visitation-policy-cameras',
    kind='hospital',
    scope='venue',
    country='US',
    region='New York',
    geo='130 West Kingsbridge Road, Bronx, New York',
    rules={'recording': 'restricted'},
    summary="VA Bronx Health Care's visitation policy says visitors are not allowed to bring weapons, cameras, or other prohibited items into the medical center, except when conducting official business authorized by the Director or their designee.",
    lifecycle_note='Official text (VA Bronx Health Care, Policies, read 2026-12-30): "You\'re not allowed to bring weapons, cameras, or other prohibited items into the medical center, except when you\'re conducting official business authorized by the Director or their designee."',
    source='https://www.va.gov/bronx-health-care/policies/',
    publisher='VA Bronx Health Care',
)

add(
    name='Queens College (Flushing, New York City): classroom photography and recording need written instructor permission',
    id='queens-college-new-york-city-classroom-photography-recording',
    kind='university',
    scope='venue',
    country='US',
    region='New York',
    geo='65-30 Kissena Boulevard, Queens, New York',
    rules={'recording': 'restricted'},
    summary='Queens College says no photographs or audio or video recordings of all or parts of classes may be made without written permission from the course instructor. The policy applies to students and visitors. Students and visitors are not authorized to copy, download, or disseminate authorized recordings and photographs to others.',
    lifecycle_note='Official text (65-30 Kissena Boulevard, Queens, New York, Classroom Photography and Recording Policy, read 2026-12-30): "Neither photographs nor recordings (audio or video) of all or parts of classes at Queens College may be made without written permission from the course instructor(s)." "Students and visitors are not authorized to copy, download, or disseminate authorized recordings and photographs to others."',
    source='https://www.qc.cuny.edu/cetll/photography-recording-policy/',
    publisher='65-30 Kissena Boulevard, Queens, New York',
)

add(
    name='Pratt Institute Libraries (Brooklyn): filming and still images require a permission form',
    id='pratt-institute-brooklyn-libraries-filming-permission',
    kind='university',
    scope='venue',
    country='US',
    region='New York',
    geo='Pratt Institute, Brooklyn',
    rules={'recording': 'restricted'},
    summary='Pratt Institute Libraries require any Pratt student, faculty or staff member interested in filming or taking still images inside the Libraries to fill out a permission form. All shoots must be course-related.',
    lifecycle_note='Official text (Pratt Institute, Filming in the Libraries, read 2026-12-30): "Any Pratt Institute student, faculty or staff member interested in filming or taking still images inside the Libraries is required to fill out a permission form." "All shoots must be course-related."',
    source='https://libguides.pratt.edu/policies/filming-in-the-libraries',
    publisher='Pratt Institute',
)

add(
    name='The Juilliard School (New York City): recording and photography by outside parties prohibited',
    id='juilliard-school-new-york-city-outside-parties-photography-recording',
    kind='university',
    scope='venue',
    country='US',
    region='New York',
    geo='Juilliard School, New York',
    rules={'recording': 'prohibited'},
    summary='The Juilliard School says photography, audio recording, and video recording on campus by outside parties is strictly prohibited. Absent prior authorization, cameras and recording equipment are not permitted inside performance spaces, classrooms, practice rooms, corridors, the library, the lobby, the dining hall, the residential hall, and other interior spaces.',
    lifecycle_note='Official text (The Juilliard School, Photography and Recording on Campus Policy, read 2026-12-30): "photography, audio recording, and video recording on campus by outside parties is strictly prohibited." "Absent prior authorization, cameras and recording equipment are not permitted inside performance spaces, classrooms, practice rooms, corridors, the library, the lobby, the dining hall, the residential hall, and other interior spaces of Juilliard’s campus."',
    source='https://www.juilliard.edu/sites/default/files/Photography_and_Recording_on_Campus_Policy.pdf',
    publisher='The Juilliard School',
)

add(
    name='Kingsborough Community College (Brooklyn): film productions need consent and pre-approval for drones',
    id='kingsborough-community-college-brooklyn-film-productions-drones',
    kind='university',
    scope='venue',
    country='US',
    region='New York',
    geo='Kingsborough Community College, Brooklyn',
    rules={'recording': 'restricted', 'drones': 'restricted'},
    summary="Kingsborough Community College's film information packet says film productions must not disrupt classes or offices and that filming students or faculty requires prior consent. Crew size, drones, generators, heavy lighting, and large-scale grip equipment must be pre-approved.",
    lifecycle_note='Official text (Kingsborough Community College, CUNY, Film Informational Packet, read 2026-12-30): "filming students/faculty requires prior consent." "Crew size, drones, generators, heavy lighting, and large-scale grip must be pre-approved."',
    source='https://www.kbcc.cuny.edu/administration/financeandadministration/EventsManagement/documents/Film-Informational-Packet.pdf',
    publisher='Kingsborough Community College, CUNY',
)

add(
    name='LaGuardia Community College (Queens): filming classrooms and other indoor areas needs approval',
    id='laguardia-community-college-queens-photography-video-guidelines',
    kind='university',
    scope='venue',
    country='US',
    region='New York',
    geo='LaGuardia Community College, Queens',
    rules={'recording': 'restricted'},
    summary='LaGuardia Community College does not require a permit for incidental, unobtrusive non-commercial filming or photography by visitors or tourists. Filming and photography of classrooms, offices, restrooms, locker rooms, the recreation center, and swimming pool must be approved and coordinated with the Communications and External Affairs Division.',
    lifecycle_note='Official text (LaGuardia Community College, CUNY, Guidelines on the Use of Photography and Video on Campus, read 2026-12-30): "filming and photography of classrooms, offices, restrooms, locker rooms, recreation center, and swimming pool, must be approved and coordinated in collaboration with the CEA Division."',
    source='https://www.laguardia.edu/about/divisions-and-departments/communications-and-external-affairs/guidelines-on-the-use-of-photography-and-video-on-campus',
    publisher='LaGuardia Community College, CUNY',
)

add(
    name='Grand Central Terminal railway station (New York City): permit required for small film and photography shoots',
    id='grand-central-terminal-new-york-city-film-photography-permit',
    kind='transit',
    scope='venue',
    country='US',
    region='New York',
    geo='Grand Central Terminal, Manhattan',
    rules={'recording': 'restricted'},
    summary='The MTA and Metro-North Railroad allow external parties to temporarily use Grand Central Terminal for small and self-contained film and photography shoots upon execution of the Grand Central Terminal Still Photography/Film Permit Application. The permit fee is $450 for commercial usage and $250 for non-commercial usage.',
    lifecycle_note='Official text (MTA and Metro-North Railroad, Filming and Photography, read 2026-12-30): "The MTA and Metro-North Railroad allow external parties to temporarily use Grand Central Terminal for small and self-contained film and photography shoots upon execution of the Grand Central Terminal Still Photography/Film Permit Application"',
    source='https://grandcentralterminal.com/filming-photography/',
    publisher='MTA and Metro-North Railroad',
)
