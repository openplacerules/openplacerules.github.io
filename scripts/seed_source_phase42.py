"""Phase 42 (2026-12-25): Sprint Batch #4, Tier 2 hardware cities.
33 official entries: Singapore (11), Tokyo (5), Los Angeles (4), Austin (3), Phoenix (2), Dallas-Fort Worth (5), Miami (3).
London and NYC "Delivery robots and sidewalks" gaps: re-checked on 2026-12-25. No official London borough, TfL or UK
statutory delivery-robot rule specific to London was found (DfT pavement robot trials are policy development, not a rule),
and no official NYC DOT or NYC Administrative Code delivery-robot rule was found (NY State bills A10766 / S9950 are still
pending), so neither gap was filled with a non-rule or unofficial source.
Every URL was fetched live (HTTP 200) and read on 2026-12-25. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-25")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- Singapore (11) ----------------

add(
    name="Parliament House (Singapore): photography not allowed",
    id="parliament-house-singapore-photography-not-allowed",
    kind="legislature", scope="venue", country="SG", region="Singapore",
    geo="Parliament House, Singapore",
    rules={"recording": "prohibited"},
    summary=("Parliament of Singapore tells visitors that photography is not allowed throughout Parliament House. Visitors "
             "go through security screening, must show photo identification, and are asked to leave belongings and electronic "
             "devices in the lockers at the Public Entrance before entering Parliament House."),
    lifecycle_note=("Official text (Parliament of Singapore, Visiting, read 2026-12-25): 'Visitors are to safekeep their "
                    "belongings and electronic devices at the lockers available at the Public Entrance before entering "
                    "Parliament House. Photography is not allowed throughout Parliament House.'"),
    source="https://parliament.gov.sg/visit-learn/visiting",
    publisher="Parliament of Singapore",
)

add(
    name="Singapore Botanic Gardens: drones and model aircraft not allowed",
    id="singapore-botanic-gardens-drones-and-model-aircraft-not-allowed",
    kind="park", scope="venue", country="SG", region="Singapore",
    geo="Singapore Botanic Gardens, Singapore",
    rules={"drones": "prohibited"},
    summary=("Singapore Botanic Gardens lists its visitor rules, which it ties to the Parks and Trees Regulations. Visitors "
             "must not fly model aircraft, drones or kites in the Gardens, and must not cycle, scooter, skate or skateboard, "
             "play ball, or conduct business unless prior approval has been obtained."),
    lifecycle_note=("Official text (National Parks Board, Singapore Botanic Gardens, Visitor Information, read 2026-12-25): "
                    "'Do not play ball. Racquet games, frisbees, fly model aircraft/drones or kites'."),
    source="https://sbg.nparks.gov.sg/visit/general-info/",
    publisher="National Parks Board (Singapore Botanic Gardens)",
)

add(
    name="Changi Airport (Singapore): filming, photography and live streaming permits",
    id="changi-airport-singapore-filming-and-photography-permits",
    kind="airport", scope="venue", country="SG", region="Singapore",
    geo="Singapore Changi Airport",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("Changi Airport Group says Changi Airport and Seletar Airport are protected infrastructure under the "
             "Infrastructure Protection Act 2017, and that unauthorised photography, filming or live streaming within and "
             "around the airport is strictly prohibited. Anyone who wishes to film, photograph or live stream at Changi or "
             "Seletar Airport must apply for a permit from Changi Airport Group, and media titles are asked to send requests "
             "at least 24 hours before. Fees are charged per day and per application. Using drones for filming and photography "
             "within the vicinity of Changi or Seletar Airport requires a UA permit."),
    lifecycle_note=("Official text (Changi Airport Group, Filming & Photography Permits, read 2026-12-25): 'Under this Act, "
                    "unauthorised photography, filming and/or live streaming within and around the airport, is strictly "
                    "prohibited.' 'All parties who wish to carry out filming, photography and/or live streaming at Changi "
                    "Airport or Seletar Airport are required need to apply for a permit from Changi Airport Group (Singapore) "
                    "Pte Ltd (CAG).'"),
    source="https://www.changiairport.com/en/corporate/resources/forms-and-manuals/filming-and-photography.html",
    publisher="Changi Airport Group (Singapore)",
)

add(
    name="National Stadium (Singapore): photography, videography and live streaming conditions of entry",
    id="national-stadium-singapore-photography-and-videography-conditions-of-entry",
    kind="stadium", scope="venue", country="SG", region="Singapore",
    geo="National Stadium, Kallang, Singapore",
    rules={"recording": "restricted"},
    summary=("The Conditions for Entry into the National Stadium, issued 2 July 2026, set an audio, photography and "
             "videography policy: no professional photo or video cameras are allowed, selfie sticks, gimbals, tripods and "
             "monopods are not allowed, and live streaming of an event is prohibited. For venues declared an Enhanced Security "
             "Special Event, the additional prohibited items include unmanned aerial systems, whether flying or on the ground, "
             "including accessories and payloads."),
    lifecycle_note=("Official text (Conditions for Entry into the National Stadium and Prohibited Items, Date of Issue 2 Jul "
                    "2026, read 2026-12-25): 'No professional photo or video cameras allowed.' 'No selfie sticks, gimbals, "
                    "tripods and monopods.' 'Live streaming of event is prohibited.'"),
    source="https://isomer-user-content.by.gov.sg/84/8b143c57-514a-4d28-9c3f-7595ac021402/Conditions%20for%20Entry%20into%20the%20National%20Stadium%20and%20Prohibited%20Items.pdf",
    publisher="National Stadium, Singapore (Conditions for Entry, 2 July 2026)",
)

add(
    name="Sengkang General Hospital (Singapore): photography and recording of patients or staff not allowed",
    id="sengkang-general-hospital-singapore-photography-and-recording-of-patients-or-staff",
    kind="hospital", scope="venue", country="SG", region="Singapore",
    geo="Sengkang General Hospital, Singapore",
    rules={"recording": "prohibited"},
    summary=("Sengkang General Hospital's ward visiting information says that, to protect the privacy of patients and staff, "
             "photography, video recording or audio recording of patients or staff is not allowed. The hospital reserves the "
             "right to ask for such recordings to be deleted."),
    lifecycle_note=("Official text (Sengkang General Hospital, Visiting A Patient In Our Wards, read 2026-12-25): 'To protect "
                    "the privacy of our patients and staff, photography, video recording or audio recording of our patients or "
                    "staff is not allowed. SKH reserves the right to request for such recordings to be deleted.'"),
    source="https://www.skh.com.sg/patient-services/visiting-information/visiting-a-patient-in-our-wards",
    publisher="Sengkang General Hospital",
)

add(
    name="Jurong Community Hospital (Singapore): photography and video recording prohibited in wards",
    id="jurong-community-hospital-singapore-ward-photography-and-video-recording-prohibited",
    kind="hospital", scope="venue", country="SG", region="Singapore",
    geo="Jurong Community Hospital, Singapore",
    rules={"recording": "prohibited"},
    summary=("Jurong Community Hospital's ward visitor policy says photography and video recording are prohibited, to respect "
             "the privacy of patients, visitors and staff. NUHS reserves the right to ask for such recordings to be deleted."),
    lifecycle_note=("Official text (Jurong Community Hospital, Ward Visitor Policy, read 2026-12-25): 'Photography and video "
                    "recording are prohibited. This is to respect the privacy of our patients, visitors and staff. NUHS "
                    "reserves the right to request for such recordings to be deleted.'"),
    source="https://www.jch.com.sg/for-patients-and-visitors/ward-visitor-policy",
    publisher="Jurong Community Hospital (NUHS)",
)

add(
    name="Sentosa (Singapore): filming and commercial photography need prior written approval",
    id="sentosa-singapore-filming-and-commercial-photography-prior-approval",
    kind="park", scope="jurisdiction", country="SG", region="Singapore",
    geo="Sentosa, Singapore",
    rules={"recording": "restricted"},
    summary=("Under the Sentosa Development Corporation Regulations, no person in Sentosa or the other islands may, without "
             "the prior written approval of the Corporation, use any part of Sentosa or the other islands as a location for "
             "shooting a film or setting a play, or reproduce by photograph, drawing, painting or any other means the likeness "
             "of exhibits or scenes from Sentosa or the other islands with a view to their sale or distribution. Approval may "
             "be subject to conditions, including payment of a fee."),
    lifecycle_note=("Official text (Singapore Statutes Online, Sentosa Development Corporation Regulations, section 8(1), "
                    "current version as at 25 Dec 2026, read 2026-12-25): 'No person in Sentosa or the other islands shall, "
                    "without the prior approval in writing of the Corporation (f) use any part of Sentosa or the other islands "
                    "as a location for the shooting of a film or the setting of a play; (i) reproduce by means of photograph, "
                    "drawing, painting or in any way whatsoever the likeness of exhibits or scenes from Sentosa or the other "
                    "islands with a view to their sale or distribution'."),
    source="https://sso.agc.gov.sg/SL/SDCA1972-RG1?ProvIds=pr8-",
    publisher="Singapore Statutes Online (Attorney-General's Chambers), Sentosa Development Corporation Regulations",
)

add(
    name="NTU Library (Singapore): filming, photoshoots and audio recordings need prior approval",
    id="ntu-library-singapore-filming-photoshoots-and-audio-recording-permit",
    kind="university", scope="venue", country="SG", region="Singapore",
    geo="Nanyang Technological University, Singapore",
    rules={"recording": "restricted"},
    summary=("NTU Library says anyone filming, doing photoshoots or making audio recordings on NTU Library premises must "
             "follow the NTU Library Use of Spaces Policy and get prior approval. A storyboard, script or concept of the shoot "
             "must be provided for assessment, and a written permit is still needed even if a library facility has been booked. "
             "Permit requests should be emailed at least 4 weeks in advance, and the Library may withdraw approval at any time."),
    lifecycle_note=("Official text (NTU Library, Ask A Librarian FAQ, read 2026-12-25): 'You will need to abide by NTU Library "
                    "Use of Spaces Policy (Programmes) and get prior approval before you proceed with any filming, photoshoots "
                    "or audio recordings on NTU Library's premises.' 'To request for permit, email at least 4 weeks in advance "
                    "to library@ntu.edu.sg'."),
    source="https://libfaq.ntu.edu.sg/faq/261596",
    publisher="Nanyang Technological University Library",
)

add(
    name="Peranakan Museum (Singapore): flash-free photography and commercial use permission",
    id="peranakan-museum-singapore-photography-and-filming-rules",
    kind="museum", scope="venue", country="SG", region="Singapore",
    geo="Peranakan Museum, Singapore",
    rules={"recording": "restricted"},
    summary=("The Peranakan Museum says photography without flash and videography are permitted in the galleries. No images "
             "of the museum or its collection may be reproduced for commercial use without permission from the Peranakan "
             "Museum."),
    lifecycle_note=("Official text (Peranakan Museum, Museum Etiquette, read 2026-12-25): 'Photography without flash and "
                    "videography are permitted in the galleries. No images of the museum or its collection may be reproduced "
                    "for commercial use without permission from the Peranakan Museum.'"),
    source="https://www.nhb.gov.sg/peranakanmuseum/visit/museum-etiquette",
    publisher="Peranakan Museum (National Heritage Board)",
)

add(
    name="Singapore Art Museum: personal photography rules and approved shoots outside the galleries",
    id="singapore-art-museum-photography-and-filming-guidelines",
    kind="museum", scope="venue", country="SG", region="Singapore",
    geo="Tanjong Pagar Distripark, Singapore",
    rules={"recording": "restricted"},
    summary=("Singapore Art Museum permits still photography and video for personal, non-commercial use only unless otherwise "
             "noted, and does not allow flash, tripods or camera extension poles. Commercial and personal professional film and "
             "photo shoot requests must be approved by the Marketing and Communications department, and permitted shoot areas "
             "include the museum lobby and the level 1 corridor, while the exhibition galleries are not permitted areas. "
             "Wedding and family portraits can be arranged for a fee, and applications should be emailed at least 14 working "
             "days before the shoot."),
    lifecycle_note=("Official text (Singapore Art Museum, Visit, Photography and Filming Guidelines, read 2026-12-25): 'Still "
                    "photography and video are permitted at Singapore Art Museum for personal, non-commercial use only unless "
                    "otherwise noted. Flash, tripods, and camera extension poles are not allowed.' 'Non permitted areas include "
                    "all the exhibition galleries within and part of SAM.'"),
    source="https://www.singaporeartmuseum.sg/visit",
    publisher="Singapore Art Museum",
)

add(
    name="Singapore parks and nature reserves (NParks): permit for filming and commercial photography",
    id="singapore-nparks-parks-and-nature-reserves-filming-and-commercial-photography-permit",
    kind="park", scope="organization", country="SG", region="Singapore",
    geo="Singapore",
    rules={"recording": "restricted"},
    summary=("The National Parks Board says a permit is required for all filming and commercial photography in its parks and "
             "nature reserves, and the type of permit depends on the nature of the project. Applications should be made at "
             "least 1 month before the proposed dates, online through the relevant application forms, and no application fee "
             "is required."),
    lifecycle_note=("Official text (National Parks Board, Apply for on-location filming permit, read 2026-12-25): 'A permit is "
                    "required for all filming and commercial photography in our parks and nature reserves.' 'At least 1 month "
                    "before the proposed filming or photography dates.'"),
    source="https://www.nparks.gov.sg/services/apply-on-location-filming-permit",
    publisher="National Parks Board (Singapore)",
)

# ---------------- Tokyo (5) ----------------

add(
    name="Tokyo Metro stations and trains: personal photography rules, tripods, flash and live streaming",
    id="tokyo-metro-stations-and-trains-personal-photography-rules",
    kind="transit", scope="organization", country="JP", region="Tokyo",
    geo="Tokyo Metro, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("Tokyo Metro's FAQ on photography in stations and trains asks personal users not to use flash or lighting, and "
             "not to use stepladders, tripods, monopods or selfie sticks, because these interfere with safe train operation "
             "and inconvenience other passengers. It asks people not to photograph surrounding passengers or staff without "
             "permission, for privacy reasons. Photography that leads to commercial activity, such as monetised social media "
             "posts, is generally refused unless Tokyo Metro permits it, and live streaming by personal users is refused for "
             "any purpose."),
    lifecycle_note=("Official text (Tokyo Metro, FAQ OpenFAQ-000249, updated 2025/07/29, read 2026-12-25): "
                    "'フラッシュや照明の使用は、列車の安全運行の妨げとなりますのでおやめください。' (Please refrain from using flash or lighting, as it "
                    "interferes with safe train operation.) 'いかなる目的においても、個人のお客様によるライブ配信等の撮影はお断りいたします。' (Filming "
                    "such as live streaming by personal customers is refused for any purpose.)"),
    source="https://ssl.tokyometro.jp/support/faq_answer?lang=ja&faqno=OpenFAQ-000249",
    publisher="Tokyo Metro Co., Ltd.",
)

add(
    name="Toei Subway, Toei buses and Toden (Tokyo): filming at stations and on vehicles by application",
    id="toei-transportation-tokyo-station-and-vehicle-filming-permission",
    kind="transit", scope="organization", country="JP", region="Tokyo",
    geo="Toei Subway, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("The Tokyo Metropolitan Bureau of Transportation says drama, commercial and magazine shoots can use its station "
             "facilities, and applications take about 2 weeks. Filming inside Toei Subway trains is refused. Station filming "
             "excludes early morning, late night, morning and evening rush hours and other crowded times, and carries a "
             "facility fee of 30,000 yen per hour plus an attendance fee of 5,000 yen per hour on weekdays, before tax. Bus, "
             "Toden streetcar and Nippori-Toneri Liner vehicles can be used for filming only as charters, and filming that "
             "inconveniences passengers, involves dangerous acts or hinders operations is refused."),
    lifecycle_note=("Official text (Tokyo Metropolitan Bureau of Transportation, Filming using bureau facilities, read "
                    "2026-12-25): '都営地下鉄車内での撮影はお断りしています。' (Filming inside Toei Subway trains is refused.) '時間帯：早朝、深夜、"
                    "朝夕ラッシュ時、その他の混雑時等を除く。' (Times: excluding early morning, late night, morning and evening rush hours and "
                    "other crowded times.)"),
    source="https://www.kotsu.metro.tokyo.jp/other/shooting/",
    publisher="Tokyo Metropolitan Bureau of Transportation (Toei Transportation)",
)

add(
    name="Tokyo Metropolitan Teien Art Museum: no photography in the galleries",
    id="tokyo-metropolitan-teien-art-museum-no-photography-in-galleries",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo Metropolitan Teien Art Museum, Tokyo, Japan",
    rules={"recording": "prohibited"},
    summary=("The Tokyo Metropolitan Teien Art Museum asks visitors not to take photographs in the galleries, noting that "
             "exceptions may be made for some exhibitions. Visitors are also asked not to eat, drink or make telephone calls "
             "inside the museum."),
    lifecycle_note=("Official text (Tokyo Metropolitan Teien Art Museum, During Your Visit, read 2026-12-25): 'Do not take "
                    "photographs in the galleries. (Exceptions may be made for some exhibitions.)'"),
    source="https://www.teien-art-museum.ne.jp/en/attention/",
    publisher="Tokyo Metropolitan Teien Art Museum",
)

add(
    name="Tokyo Metropolitan Police: notification for remotely operated small vehicles (delivery robots)",
    id="tokyo-metropolitan-police-remote-operated-small-vehicle-delivery-robot-notification",
    kind="jurisdiction", scope="jurisdiction", country="JP", region="Tokyo",
    geo="Tokyo, Japan",
    rules={"robots": "restricted"},
    summary=("The Tokyo Metropolitan Police Department explains the notification procedure for remotely operated small "
             "vehicles, the category used for automated delivery robots. The notification must be filed, with the required "
             "attachments, at least one week before the vehicle starts operating, and changes to notified details must also be "
             "filed at least one week before. Notifications can be made online through e-Gov or at the Metropolitan Police "
             "headquarters or the police station with jurisdiction over the place of operation, and people planning to notify "
             "are asked to consult the Traffic Division beforehand."),
    lifecycle_note=("Official text (Tokyo Metropolitan Police Department, Notification procedure for passage of remotely "
                    "operated small vehicles, updated 2025-12-15, read 2026-12-25): '遠隔操作型小型車の通行の届出は、その通行を開始しようとする日の"
                    "1週間前までに、届出書と添付書類を提出してください。' (Submit the notification form and attachments at least one week before "
                    "the day the remotely operated small vehicle is to start operating.)"),
    source="https://www.keishicho.metro.tokyo.lg.jp/tetsuzuki/kotsu/application/enkaku_sousa.html",
    publisher="Tokyo Metropolitan Police Department",
)

add(
    name="Tokyo Metropolitan Hospitals: location filming permission and fees",
    id="tokyo-metropolitan-hospitals-location-filming-permission",
    kind="hospital", scope="organization", country="JP", region="Tokyo",
    geo="Tokyo Metropolitan Hiroo Hospital, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("The Tokyo Metropolitan Hospital Organization says productions that want to use a Tokyo metropolitan hospital as "
             "a location for films, TV dramas, magazines or advertisements must apply with a filming permission application "
             "form. Filming is in principle possible on Saturdays, Sundays and public holidays, excluding the year-end and New "
             "Year period, from 9 am to 9 pm. The fee is 20,000 yen per hour for still photography and 40,000 yen per hour for "
             "video production, tax included. Applications with materials showing the content are due at least 4 weeks before "
             "the shoot, and filming must not interfere with medical care."),
    lifecycle_note=("Official text (Tokyo Metropolitan Hospital Organization, For those who wish to film at metropolitan "
                    "hospitals, read 2026-12-25): '映画・テレビドラマ、雑誌、広告の撮影等のロケ地として都立病院をご利用される場合については、以下の内容をご確認の上、"
                    "『撮影許可申請書』にてお申込みください。' (If you wish to use a metropolitan hospital as a location for films, TV dramas, "
                    "magazines, advertisements and similar shoots, please check the following and apply using the filming "
                    "permission application form.)"),
    source="https://www.tmhp.jp/kikou/disclosure/media/location.html",
    publisher="Tokyo Metropolitan Hospital Organization",
)

# ---------------- Los Angeles (4) ----------------

add(
    name="BMO Stadium (Los Angeles): camera, video recording and flash rules",
    id="bmo-stadium-los-angeles-camera-and-video-recording-policy",
    kind="stadium", scope="venue", country="US", region="California",
    geo="BMO Stadium, Los Angeles, California, United States",
    rules={"recording": "restricted"},
    summary=("BMO Stadium permits non-professional, non-flash still photography at most events, but says cameras of any type "
             "may be prohibited at some events at the request of the artist or performer. Video and audio recording devices, "
             "GoPro cameras, monopods, selfie sticks, tripods, and cameras with telephoto or interchangeable lenses are not "
             "permitted inside at any time, and video recording on any device and flash photography are always prohibited."),
    lifecycle_note=("Official text (BMO Stadium, Stadium Guide, Cameras, read 2026-12-25): 'Non-professional, non-flash still "
                    "photography is permitted at most events.' 'Video recording on any device and/or flash photography are "
                    "always prohibited.'"),
    source="https://bmostadium.com/stadium-guide/cameras/",
    publisher="BMO Stadium",
)

add(
    name="GRAMMY Museum (Los Angeles): personal photography and professional recording rules",
    id="grammy-museum-los-angeles-photography-and-recording-rules",
    kind="museum", scope="venue", country="US", region="California",
    geo="Grammy Museum, Los Angeles, California, United States",
    rules={"recording": "restricted"},
    summary=("The GRAMMY Museum says visitors are welcome to take non-flash, personal-use photography except where noted, and "
             "encourages social sharing. Professional photography, video and audio recording are prohibited in all museum "
             "galleries."),
    lifecycle_note=("Official text (GRAMMY Museum, FAQ, read 2026-12-25): 'Visitors are welcome to take non-flash, personal-use "
                    "photography except where noted.' 'Professional photography, video and audio recording are prohibited in "
                    "all Museum galleries.'"),
    source="https://grammymuseum.org/visit/faq/",
    publisher="GRAMMY Museum",
)

add(
    name="Cal State LA (Los Angeles): unmanned aerial systems guidelines and approval",
    id="cal-state-la-los-angeles-unmanned-aerial-systems-drone-guidelines",
    kind="university", scope="organization", country="US", region="California",
    geo="California State University, Los Angeles, California, United States",
    rules={"drones": "restricted"},
    summary=("Cal State LA's UAS guidelines require a UAS Use Application to be submitted to Risk Management and Environmental "
             "Health and Safety for review and approval by the Cal State LA UAS Review Committee, and indoor use is also "
             "subject to that review and approval. The guidelines say general hobby or recreational use of all unmanned "
             "aircraft is prohibited on campus."),
    lifecycle_note=("Official text (Cal State LA, UAS Guidelines, read 2026-12-25): 'a UAS Use Application must be completed "
                    "and submitted to Risk Management-Environmental, Health, & Safety (RMEHS) for review and Cal State LA UAS "
                    "Review Committee (see Section V) approval.' 'General Hobby or recreational use of all unmanned aircraft "
                    "is prohibited on campus.'"),
    source="https://www.calstatela.edu/sites/default/files/cal_state_la_uas-guidelines_final.pdf",
    publisher="California State University, Los Angeles (Risk Management and Environmental Health & Safety)",
)

add(
    name="Los Angeles County Health Services hospitals: patient consent and filming requests",
    id="los-angeles-county-health-services-hospitals-media-and-filming-rules",
    kind="hospital", scope="organization", country="US", region="California",
    geo="Los Angeles General Medical Center, Los Angeles, California, United States",
    rules={"recording": "restricted"},
    summary=("The Los Angeles County Department of Health Services says reporters must be escorted by communications staff "
             "when reporting from inside any Health Services hospital or clinic, after advance notice and clearance. Any "
             "patient interviewed, videotaped or photographed within a Health Services hospital or clinic must first sign an "
             "approved, HIPAA-compliant consent form. Commercial and documentary filming requests require advance planning, "
             "and location agreements, liability forms, permits and other documentation must be reviewed and authorized before "
             "filming starts."),
    lifecycle_note=("Official text (Los Angeles County Department of Health Services, Public & Media Relations, Rules and "
                    "Guidelines, read 2026-12-25): 'Any patient interviewed, videotaped, or photographed within a Health "
                    "Services hospital or clinic must first sign a Health Services-approved, HIPAA-compliant consent form.' "
                    "'All filming requests require advance planning as location agreements, liability forms, permits, and other "
                    "required documentation need to be reviewed and authorized prior to the start of any filming.'"),
    source="https://dhs.lacounty.gov/public-and-media-relations/home/rules-and-guidelines/",
    publisher="Los Angeles County Department of Health Services",
)

# ---------------- Austin (3) ----------------

add(
    name="Austin Municipal Court: photographs and recordings in the courtroom",
    id="austin-municipal-court-courtroom-photographs-and-recordings-prohibited",
    kind="court", scope="venue", country="US", region="Texas",
    geo="Austin Municipal Court, Austin, Texas, United States",
    rules={"recording": "prohibited"},
    summary=("The Austin Municipal Court rules say taking photographs, audio or video recordings in the courtroom is strictly "
             "prohibited unless expressly permitted by the presiding judge. A violation can result in a reprimand, expulsion "
             "from the courtroom, or a contempt citation. Electronic devices must be turned off or in silent mode."),
    lifecycle_note=("Official text (City of Austin, Rules of Municipal Court, rule 3.8, read 2026-12-25): 'Taking photographs, "
                    "audio or video recordings in the courtroom is strictly prohibited unless expressly permitted by the judge "
                    "presiding. Violation of this rule will result in a reprimand, expulsion from the courtroom, or a contempt "
                    "citation.'"),
    source="https://www.austintexas.gov/municipal-court/rules-municipal-court",
    publisher="City of Austin (Austin Municipal Court)",
)

add(
    name="Texas Performing Arts (Austin): photo and video policy set by each artist",
    id="texas-performing-arts-austin-photo-and-video-policy",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Bass Concert Hall, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Texas Performing Arts says its photo and video policy is set by each artist or production, and asks guests to "
             "check the signage or ask an usher at their event. Professional photo and video equipment is not allowed."),
    lifecycle_note=("Official text (Texas Performing Arts, Help & FAQs, read 2026-12-25): 'The photo/video policy is set by "
                    "each artist or production. Please check the signage or ask an usher at your event. Professional "
                    "photo/video equipment is not allowed.'"),
    source="https://texasperformingarts.org/plan-your-visit/help-faqs/",
    publisher="Texas Performing Arts (The University of Texas at Austin)",
)

add(
    name="Harry Ransom Center (Austin): camera use policy for researchers",
    id="harry-ransom-center-austin-camera-use-policy",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Harry Ransom Center, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Harry Ransom Center lets researchers photographing collection items in the Reading Room use only cameras, "
             "cell phones or related hand-held devices, and asks them not to photograph the Reading Room, other researchers "
             "or staff, to protect privacy. It cannot accommodate tripods, camera flash, laptop cameras, desktop scanners, "
             "videography or special lighting."),
    lifecycle_note=("Official text (Harry Ransom Center, Camera Use Policy, read 2026-12-25): 'Use only cameras, cell phones "
                    "or related hand-held photographic devices.' 'We are unable to accommodate tripods, camera flash, laptop "
                    "cameras, desktop scanners, videography, or special lighting.'"),
    source="https://www.hrc.utexas.edu/policies/camera/",
    publisher="Harry Ransom Center, The University of Texas at Austin",
)

# ---------------- Phoenix (2) ----------------

add(
    name="State Farm Stadium (Glendale, Phoenix area): prohibited cameras, tripods and drones",
    id="state-farm-stadium-glendale-prohibited-cameras-and-drones",
    kind="stadium", scope="venue", country="US", region="Arizona",
    geo="State Farm Stadium, Glendale, Arizona, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("State Farm Stadium's prohibited items list includes cameras with professional photo lenses, GoPro cameras, "
             "monopods or tripods, and poles or sticks of any kind, including selfie sticks. Drones are also on the "
             "prohibited items list."),
    lifecycle_note=("Official text (State Farm Stadium, Prohibited Items, read 2026-12-25): the list includes 'Cameras with "
                    "professional photo lenses', 'Drones', 'GoPro cameras', 'Mono/tripods' and 'Poles or sticks of any kind "
                    "(including Selfie-Sticks)'."),
    source="https://wsos-cdn.s3.us-west-2.amazonaws.com/uploads/sites/107/State-Farm-Stadium-Prohibited-Items.pdf",
    publisher="State Farm Stadium",
)

add(
    name="Phoenix Children's: photos, recordings and videos of staff or other patient families prohibited",
    id="phoenix-childrens-hospital-visitor-photography-and-recording-prohibited",
    kind="hospital", scope="venue", country="US", region="Arizona",
    geo="Phoenix Children's Hospital, Phoenix, Arizona, United States",
    rules={"recording": "prohibited"},
    summary=("Phoenix Children's visitor protocol says that taking photos, recordings or videos of staff, equipment or other "
             "patient families, anywhere within a Phoenix Children's location, or taking video calls where these areas are "
             "visible, is strictly prohibited. Staff may ask patients and visitors to stop recording if it affects their work "
             "or privacy."),
    lifecycle_note=("Official text (Phoenix Children's, Visitor Protocol, read 2026-12-25): 'Taking photos, recordings or "
                    "videos of staff, equipment or other patient-families, anywhere within a Phoenix Children's location, or "
                    "taking video calls where these same areas are visible, is strictly prohibited.'"),
    source="https://phoenixchildrens.org/visitors",
    publisher="Phoenix Children's",
)

# ---------------- Dallas-Fort Worth (5) ----------------

add(
    name="City of Dallas: commercial filming permit on public property",
    id="city-of-dallas-commercial-filming-permit-public-property",
    kind="local_government", scope="jurisdiction", country="US", region="Texas",
    geo="Dallas City Hall, Dallas, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The City of Dallas Office of Special Events says a commercial filming permit is needed for filming or related "
             "activities on public property, buildings, facilities and public space, covering still photography, commercials, "
             "documentaries, feature films, television, music videos, student films and corporate shoots. A permit is also "
             "needed when filming uses city streets or alleys, blocks public sidewalks, films city personnel or city insignia, "
             "shoots B-roll of city property such as City parks, Dealey Plaza or City Hall Plaza, or uses city-owned "
             "facilities."),
    lifecycle_note=("Official text (City of Dallas, Office of Special Events, Commercial Filming, read 2026-12-25): 'When is a "
                    "commercial filming permit needed? For any filming or related activities on public property, building, "
                    "facilities, public space and tangible property.'"),
    source="https://dallascityhall.com/departments/office-special-events/Pages/Commercial-Filming.aspx",
    publisher="City of Dallas, Office of Special Events",
)

add(
    name="University of North Texas (Denton, Dallas-Fort Worth): unmanned aircraft system policy",
    id="university-of-north-texas-denton-unmanned-aircraft-system-policy",
    kind="university", scope="organization", country="US", region="Texas",
    geo="University of North Texas, Denton, Texas, United States",
    rules={"drones": "restricted"},
    summary=("University of North Texas policy 15.016 applies to employees, students, visitors and anyone operating a drone "
             "on UNT property. It says personal recreational operation of a drone is not permitted on UNT property unless it "
             "is part of a UNT-sponsored event and has prior review and approval from Risk Management Services. Educational "
             "use as part of coursework and indoor use are permitted with approval from Risk Management Services."),
    lifecycle_note=("Official text (University of North Texas, Policy 15.016 Unmanned Aircraft System, read 2026-12-25): "
                    "'Personal recreational operation of a UAS is not permitted on UNT property, unless UAS operations are in "
                    "conjunction with a UNT-sponsored event, and prior review and approval from RMS has been obtained'."),
    source="https://policy.unt.edu/sites/policy.unt.edu/files/15.016%20Unmanned%20Aircraft%20System_0.pdf",
    publisher="University of North Texas, University Policy Office",
)

add(
    name="Klyde Warren Park (Dallas): drone use and commercial filming permits",
    id="klyde-warren-park-dallas-drone-use-and-commercial-filming-permits",
    kind="park", scope="venue", country="US", region="Texas",
    geo="Klyde Warren Park, Dallas, Texas, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("Klyde Warren Park says drone usage is currently not permitted in the park unless the operator has a Part 107 "
             "license. Commercial filming or photography, and drone operation and photography, are among the activities that "
             "require a permit."),
    lifecycle_note=("Official text (Klyde Warren Park, Park Rules, read 2026-12-25): 'Drone usage is currently not permitted "
                    "in the Park, unless the operator is in possession of a Part 107 license.' Permit required: 'Commercial "
                    "filming or photography', 'Drone operation & photography'."),
    source="https://www.klydewarrenpark.org/klyde-warren-park-rules",
    publisher="Klyde Warren Park",
)

add(
    name="Fort Worth Stockyards: commercial photography and filming permission",
    id="fort-worth-stockyards-commercial-photography-and-filming-permission",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Fort Worth Stockyards, Fort Worth, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Fort Worth Stockyards code of conduct says commercial photography or filming is not allowed without prior "
             "written permission from Fort Worth Stockyards Management."),
    lifecycle_note=("Official text (Fort Worth Stockyards, Code of Conduct, read 2026-12-25): 'Commercial photography or "
                    "filming is not allowed without prior written permission from Fort Worth Stockyards Management.'"),
    source="https://fortworthstockyards.com/code-of-conduct/",
    publisher="Fort Worth Stockyards (Stockyards Heritage Development Co.)",
)

add(
    name="Ariat Arena (formerly Dickies Arena, Fort Worth): camera, recording and drone rules",
    id="ariat-arena-fort-worth-camera-recording-and-drone-rules",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="Ariat Arena, Fort Worth, Texas",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Ariat Arena A-Z Guest Guide, on the site that dickiesarena.com now redirects to, permits still, non-flash "
             "cameras with a lens smaller than four inches. Cameras with telephoto or interchangeable lenses and other "
             "professional equipment are not permitted, and video or audio recording devices, GoPro cameras, monopods, "
             "tripods and selfie sticks are prohibited, as are video recording on any device and flash photography. Some "
             "events may use a modified camera policy. Drones on arena property, including parking lots and the Plaza, are "
             "strictly prohibited without management consent."),
    lifecycle_note=("Official text (Ariat Arena, A-Z Guest Guide, read 2026-12-25): 'Still, non-flash cameras with a lens "
                    "smaller than four (4) inches will be permitted.' 'Video recording on any device and/or flash photography "
                    "is prohibited.' 'The use of drones on Ariat Arena property, including parking lots and/or on the Plaza, "
                    "is strictly prohibited without consent of management.'"),
    source="https://ariatarena.com/event-policies-and-faqs/",
    publisher="Ariat Arena (Fort Worth)",
)

# ---------------- Miami (3) ----------------

add(
    name="Patricia and Phillip Frost Art Museum, FIU (Miami): visitor photography and video rules",
    id="frost-art-museum-fiu-miami-visitor-photography-and-video-rules",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="Frost Art Museum, Miami, Florida",
    rules={"recording": "restricted"},
    summary=("The Frost Art Museum at FIU permits handheld photography for personal, non-distributional, noncommercial use in "
             "its exhibitions unless otherwise posted. Media, formal portraits, event photography and other commissioned "
             "photography need prior written permission, and tripods or monopods may be used in the galleries only with prior "
             "permission, requested at least 2 weeks ahead. Flash photography, videotaping, and selfie sticks are listed among "
             "the items and activities not permitted."),
    lifecycle_note=("Official text (Patricia & Phillip Frost Art Museum, Visitor Guidelines, read 2026-12-25): 'The Frost Art "
                    "Museum-FIU permits handheld photography for personal, non-distributional, noncommercial use in its "
                    "exhibitions unless otherwise posted.'"),
    source="https://frost.fiu.edu/visit/visitor-guidelines/index.html",
    publisher="Patricia & Phillip Frost Art Museum, Florida International University",
)

add(
    name="Miami Beach Botanical Garden: personal photo shoots and commercial filming reservations",
    id="miami-beach-botanical-garden-photo-shoots-and-commercial-filming",
    kind="park", scope="venue", country="US", region="Florida",
    geo="Miami Beach Botanical Garden, Miami Beach, Florida, United States",
    rules={"recording": "restricted"},
    summary=("Miami Beach Botanical Garden lists personal photo shoots for 1 to 6 people at $150 per hour, with reservations "
             "encouraged but not required. Commercial photography and filming with 7 or more people requires a reservation, "
             "with case-by-case pricing, and City of Miami Beach permits may apply. Major film and TV productions also "
             "require reservations, and additional city permits may apply."),
    lifecycle_note=("Official text (Miami Beach Botanical Garden, Visit, Tips and Etiquette, read 2026-12-25): 'Personal Photo "
                    "Shoots (1-6 people) $150/hour for up to 6 people Reservations encouraged, not required.' 'Commercial "
                    "Photography & Filming (7+ people) Reservations required Pricing is case-by-case; City of Miami Beach "
                    "permits may apply.'"),
    source="https://www.mbgarden.org/visit",
    publisher="Miami Beach Botanical Garden",
)

add(
    name="UHealth and Miller School of Medicine (Miami): filming and photography on campus need prior approval",
    id="uhealth-miller-school-miami-filming-and-photography-prior-approval",
    kind="hospital", scope="organization", country="US", region="Florida",
    geo="University of Miami Hospital, Miami, Florida, United States",
    rules={"recording": "restricted"},
    summary=("The University of Miami Health System and Miller School media guidelines say any filming and photography on "
             "campus requires prior approval, arranged through Media Relations. Media visits should be scheduled in advance, "
             "and filming or interviewing patients without their explicit written consent is strictly prohibited."),
    lifecycle_note=("Official text (UHealth / Miller School Newsroom, Media Guidelines, read 2026-12-25): 'Any filming and "
                    "photography on campus requires prior approval. Please contact a member of the Media Relations team to "
                    "arrange a visit to any of our facilities.'"),
    source="https://newsroom.umiamihealth.org/media-guidelines/",
    publisher="University of Miami Health System and Miller School of Medicine",
)
