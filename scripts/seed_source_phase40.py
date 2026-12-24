"""Phase 40 (2026-12-24): Sprint Batch #2, Tier 2 hardware cities.
Official entries across Tokyo, Los Angeles, Phoenix, Austin, Dallas-Fort Worth, Miami and Singapore,
covering airports, transit, museums, parks and gardens, universities, courts, stadiums and concert venues.
Every URL was fetched live (HTTP 200) and read on 2026-12-24. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-24")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- Tokyo ----------------

add(
    name="Tokyo Haneda Airport Terminals 1, 2 and 3: photography and filming by passengers",
    id="tokyo-haneda-airport-terminals-photography-and-filming",
    kind="airport", scope="venue", country="JP", region="Tokyo",
    geo="Haneda Airport Terminal 1, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("Tokyo International Air Terminal Corporation, which runs Haneda Airport's terminals, says passengers may post photos "
             "and videos taken for personal enjoyment, such as travel snapshots inside the terminals, on social media. "
             "Photography or filming that involves monetization, and live streaming, requires an application to the terminal "
             "operator at least 3 business days before the shooting date and its approval."),
    lifecycle_note=("Official text (Tokyo International Air Terminal Corporation, Haneda Airport FAQ, read 2026-12-24): "
                    "'SNS等で収益化を伴う撮影やライブ配信をされる場合は、撮影日の3営業日前までに、事前に弊社へ申請いただき、承認を受けていただますようお願いいたします。' "
                    "(Photography or live streaming that involves monetization on social media requires an application and approval "
                    "at least 3 business days before the shooting date.)"),
    source="https://www.tokyo-haneda.com/faq/other.html",
    publisher="Tokyo International Air Terminal Corporation (Haneda Airport)",
)

add(
    name="Narita International Airport: photography and filming rules inside the airport",
    id="narita-international-airport-photography-and-filming-rules",
    kind="airport", scope="venue", country="JP", region="Chiba",
    geo="Narita International Airport, Chiba, Japan",
    rules={"recording": "restricted"},
    summary=("Narita International Airport Corporation prohibits photography and filming of security screening checkpoints, "
             "including security equipment and security inspectors, for security reasons. Unauthorized photography or filming of "
             "airport staff, including airline staff, is not allowed, and shooting in areas managed by the government (such as "
             "immigration and customs), shops, lounges and check-in counters needs permission from the company or business that "
             "manages the facility. Photography and video shooting with stepladders, tripods or large equipment are prohibited on "
             "the elevated section of the observation deck (Mountain Deck), and visitors are asked not to film on roads or in "
             "parking areas or while walking."),
    lifecycle_note=("Official text (Narita International Airport, FAQ, read 2026-12-24): 'From the viewpoint of security, the "
                    "photography and filming of security screening checkpoints (including security equipment and security inspectors) "
                    "are prohibited.' 'Unauthorized photography and filming of airport staff (including the staff of airline companies) "
                    "is not allowed.' 'Photography and video shooting using stepladders, tripods, or large equipment are prohibited on "
                    "the elevated section of the observation deck (Mountain Deck).'"),
    source="https://www.narita-airport.jp/en/faq/other/",
    publisher="Narita International Airport Corporation",
)

add(
    name="Shinjuku Gyoen National Garden (Tokyo): drones prohibited and professional photography rules",
    id="shinjuku-gyoen-national-garden-tokyo-drones-and-photography",
    kind="park", scope="venue", country="JP", region="Tokyo",
    geo="Shinjuku Gyoen National Garden, Tokyo, Japan",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The Ministry of the Environment lists drones among the items prohibited in Shinjuku Gyoen National Garden. "
             "Non-commercial photography for personal use needs no procedure, but during busy periods such as the cherry blossom "
             "season and the Chrysanthemum Exhibition, bringing in tripods, reflectors or other professional camera equipment that "
             "may block passage to photograph specific people is prohibited. Photography or filming for payment is also restricted "
             "under the garden rules."),
    lifecycle_note=("Official text (Ministry of the Environment, Shinjuku Gyoen Garden Rules, English, read 2026-12-24): "
                    "'The following items are prohibited in the garden ... Drones'. Photography page: 'during periods when an especially "
                    "large number of visitors is expected, such as the cherry blossom season and Chrysanthemum Bed Exhibition period, it "
                    "is prohibited to bring in tripods, board reflectors, or other professional camera equipment'."),
    source="https://policies.env.go.jp/national-garden/shinjukugyoen/english/guide/rule/",
    publisher="Ministry of the Environment, Government of Japan (Shinjuku Gyoen National Garden)",
)

add(
    name="National Museum of Western Art, Tokyo: visitor photography rules",
    id="national-museum-of-western-art-tokyo-photography-rules",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="National Museum of Western Art, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("The National Museum of Western Art allows visitors to photograph the collection in the permanent exhibitions, but "
             "strobes and tripods are prohibited, detailed copying is not allowed, and all photography and videography are forbidden "
             "when the galleries are crowded. Works on loan from other museums cannot be photographed."),
    lifecycle_note=("Official text (National Museum of Western Art, FAQs, read 2026-12-24): 'Detailed copying is not allowed, while "
                    "taking photos of the collection at the permanent exhibitions is allowed. However, strobe lights and tripods are "
                    "prohibited. All photography and videography is forbidden when the galleries are crowded. Works on loan from other "
                    "museums cannot be photographed.'"),
    source="https://www.nmwa.go.jp/en/visit/faqs.html",
    publisher="National Museum of Western Art, Tokyo",
)

add(
    name="Edo-Tokyo Museum: photography rules in exhibition rooms",
    id="edo-tokyo-museum-photography-rules",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Edo-Tokyo Museum, Tokyo, Japan",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Edo-Tokyo Museum generally permits photography in its permanent exhibition rooms, limited to personal enjoyment, "
             "while restrictions in the special exhibition room vary by exhibition. Monopods, tripods and lighting are not permitted, "
             "and photography equipment such as selfie sticks, stabilizers, gimbals and drones is not permitted. Flash photography is "
             "generally prohibited except in designated areas."),
    lifecycle_note=("Official text (Edo-Tokyo Museum, Guidelines, read 2026-12-24): 'Photography is generally permitted in the permanent "
                    "exhibition rooms (5th and 6th floors).' 'Photography is limited to personal enjoyment only.' 'The use of monopods, "
                    "tripods and lighting are not permitted. Photography equipment (selfie sticks, stabilizers, gimbals, drones, etc.) are "
                    "not permitted. Flash photography is generally prohibited, but permitted only in designated areas.'"),
    source="https://www.edo-tokyo-museum.or.jp/en/information/guidelines/",
    publisher="Edo-Tokyo Museum",
)

add(
    name="Imperial Palace East Gardens (Tokyo): photography and filming rules, drone filming not permitted",
    id="imperial-palace-east-gardens-tokyo-photography-and-filming-rules",
    kind="park", scope="venue", country="JP", region="Tokyo",
    geo="皇居東御苑",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Imperial Household Agency allows individuals to photograph the Imperial Palace East Gardens for personal use, such "
             "as scenery and commemorative photos, without an application. Other photography or filming, including news and media "
             "coverage that introduces the gardens, needs prior permission applied for about two weeks in advance. Filming with drones, "
             "filming that uses reporters, models or animals, filming that promotes specific people, groups or products, and filming for "
             "profit (including live streams and videos posted to YouTube or similar sites) are in principle not permitted."),
    lifecycle_note=("Official text (Imperial Household Agency, photography and filming in the Imperial Palace East Gardens, read "
                    "2026-12-24): permission is not needed only for '個人が自己用に撮影する場合' (individuals photographing for personal use). "
                    "In principle not permitted: 'ドローンを用いた撮影' (filming using drones) and '収益をあげることを目的とした撮影（LIVE配信やそれに準じた撮影、YouTubeなど"
                    "動画サイトへ投稿目的での撮影も含みます。）' (filming for profit, including live streams and filming to post on video sites such as YouTube)."),
    source="https://www.kunaicho.go.jp/visit/higashigyoen/gyoen-satsuei.html",
    publisher="Imperial Household Agency (Kunaicho)",
)

add(
    name="Hama-rikyu Gardens (Tokyo): drones and radio-controlled devices prohibited, photography rules",
    id="hama-rikyu-gardens-tokyo-drones-and-photography-rules",
    kind="park", scope="venue", country="JP", region="Tokyo",
    geo="Hama-rikyu Gardens, Tokyo, Japan",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Hama-rikyu Gardens, a Tokyo metropolitan garden managed by the Tokyo Metropolitan Park Association, lists using "
             "radio-controlled devices such as drones and radio-controlled toy cars among the things visitors cannot do. Visitors may "
             "take informal souvenir snapshots or videos with smartphones or small hand-held cameras, while photography beyond souvenir "
             "or commemorative purposes, such as photography with models, wedding photography and making movies or documentaries, "
             "requires a prior application, and photo sessions are not allowed."),
    lifecycle_note=("Official text (Tokyo Metropolitan Park Association, Hama-rikyu Gardens Rules and Regulations, English, read "
                    "2026-12-24): 'Things you CANNOT do in the garden ... using radio-controlled devices such as drones, radio-controlled "
                    "toy cars, etc.' 'Visitors are only allowed to take informal souvenir snapshots or videos, with their smartphones or "
                    "small hand-held cameras.' 'Prior application is required for photography or shooting other than for souvenir or "
                    "commemorative purposes'."),
    source="https://www.tokyo-park.or.jp/park/hama-rikyu/news/2026/rules_and_regulations_information_on_pho.html",
    publisher="Tokyo Metropolitan Park Association (Hama-rikyu Gardens)",
)

add(
    name="teamLab Borderless, Azabudai Hills (Tokyo): photography and filming rules",
    id="teamlab-borderless-azabudai-hills-tokyo-photography-rules",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="teamLab Borderless, Azabudai Hills, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("teamLab Borderless allows visitors to take photos and videos and post them on social media, but prohibits the use of "
             "monopods, tripods, selfie sticks or other photographic aids of 30 cm or more, flash photography, and filming or "
             "photography for commercial purposes without prior consent."),
    lifecycle_note=("Official text (teamLab, teamLab Borderless FAQ, read 2026-12-24): 'Taking photos and videos, as well as posting "
                    "them on social media, are allowed. However, the following are prohibited: Use of monopods, tripods, selfie sticks, or "
                    "other photographic aids of 30 cm or more; Flash photography; Filming or photography for commercial purposes without "
                    "prior consent'."),
    source="https://www.teamlab.art/e/tokyo/",
    publisher="teamLab",
)

add(
    name="Tokyo Tower: commercial filming permission and personal live streaming",
    id="tokyo-tower-commercial-filming-and-live-streaming",
    kind="monument", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo Tower, Japan",
    rules={"recording": "restricted"},
    summary=("TOKYO TOWER Co., Ltd. requires prior permission for filming or interviews for business purposes on the Tokyo Tower "
             "grounds, and asks that personal live streaming of any kind not be done."),
    lifecycle_note=("Official text (Tokyo Tower, filming and interviews, read 2026-12-24): '東京タワー敷地内で業務目的による撮影・取材などを行う場合は、事前に"
                    "株式会社TOKYO TOWERの許可が必要となります。' (Filming or interviews for business purposes on the Tokyo Tower grounds require prior "
                    "permission from TOKYO TOWER Co., Ltd.) 'なお、個人における各種ライブ配信・生配信については、一切ご遠慮いただいております' (personal live streaming of "
                    "any kind is asked to be refrained from)."),
    source="https://www.tokyotower.co.jp/inquiry/interview/",
    publisher="TOKYO TOWER Co., Ltd.",
)

add(
    name="Tokyo Metropolitan Art Museum: photography, video and recording in exhibition rooms",
    id="tokyo-metropolitan-art-museum-exhibition-room-photography",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo Metropolitan Art Museum, Tokyo, Japan",
    rules={"recording": "restricted"},
    summary=("The Tokyo Metropolitan Art Museum asks visitors to refrain from taking photos or videos, copying works, or recording "
             "sound in the exhibition rooms, noting that rules may differ by exhibition and are posted at the venue."),
    lifecycle_note=("Official text (Tokyo Metropolitan Art Museum, visitor requests, read 2026-12-24): '展示室内での写真・動画撮影、模写や録音はご遠慮ください"
                    "（展覧会により異なる場合は、会場に表示します）。' (Please refrain from photography, video recording, copying and sound recording in the "
                    "exhibition rooms; where this differs by exhibition, it is posted at the venue.)"),
    source="https://www.tobikan.jp/guide/request.html",
    publisher="Tokyo Metropolitan Art Museum",
)

# ---------------- Los Angeles ----------------

add(
    name="Los Angeles International Airport (LAX): commercial filming and photography through the LAX Film Office",
    id="los-angeles-international-airport-lax-film-office-filming-and-photography",
    kind="airport", scope="venue", country="US", region="California",
    geo="Los Angeles International Airport, California, United States",
    rules={"recording": "restricted"},
    summary=("Los Angeles World Airports runs the LAX Film Office, which coordinates commercial filming at LAX, from feature "
             "productions to small still photo shoots, including tenant and student projects. Filming beyond TSA screening checkpoints "
             "needs additional security procedures and is approved case by case, areas leased by airport tenants need the tenant's "
             "prior written approval, and filming any government agency activity, procedures, personnel, equipment or content is "
             "strictly prohibited."),
    lifecycle_note=("Official text (Los Angeles World Airports, LAX Film Office, read 2026-12-24): 'The LAX Film Office coordinates all "
                    "commercial filming ventures from large scale full feature motion picture production to small still photographic "
                    "shoots'. 'Due to security regulations, filming activities beyond the Transportation Security Administration (TSA) "
                    "screening checkpoints require additional security procedures and are approved on a case by case basis'. 'Filming of "
                    "any government agency activity, procedures, personnel, equipment or content is strictly prohibited'."),
    source="https://www.lawa.org/groups-and-divisions/airport-operations/programs/film-desk",
    publisher="Los Angeles World Airports",
)

add(
    name="Hollywood Burbank Airport (BUR): filming in public areas of the airport",
    id="hollywood-burbank-airport-bur-filming-public-areas",
    kind="airport", scope="venue", country="US", region="California",
    geo="Hollywood Burbank Airport, California, United States",
    rules={"recording": "restricted"},
    summary=("Hollywood Burbank Airport lists filming opportunities such as hangars, baggage claim areas, curbside and ramp space, but "
             "states that for the safety and protection of passengers and staff, filming is not authorized in the public areas of the "
             "airport, and asks productions to check back for updates."),
    lifecycle_note=("Official text (Hollywood Burbank Airport, Filming, read 2026-12-24): 'For the safety and protection of our "
                    "passengers and staff, filming is not authorized in the public areas of the airport. Please check back later for "
                    "further updates.'"),
    source="https://www.hollywoodburbankairport.com/pages/filming",
    publisher="Burbank-Glendale-Pasadena Airport Authority (Hollywood Burbank Airport)",
)

add(
    name="Long Beach Airport (LGB): commercial filming and photography protocol",
    id="long-beach-airport-lgb-commercial-filming-protocol",
    kind="airport", scope="venue", country="US", region="California",
    geo="Long Beach Airport, California, United States",
    rules={"recording": "restricted"},
    summary=("Long Beach Airport defines filming as any photographic or video production on airport property for commercial purposes. "
             "Leaseholders must notify the Manager of Safety and Security of filming requests, the organizer provides cast and crew "
             "lists, a site layout and scene descriptions seven days in advance, and the airport develops an event security plan that "
             "may require a permit through the Long Beach Special Events and Filming office and TSA review."),
    lifecycle_note=("Official text (City of Long Beach, Long Beach Airport Filming & Special Events, read 2026-12-24): 'Filming refers "
                    "to any photographic or video production on Airport property for commercial purposes.' 'For filming, the Event Organizer "
                    "will provide the following information seven days in advance of the proposed filming date'."),
    source="https://www.longbeach.gov/lgb/community-information/filming-special-events/",
    publisher="City of Long Beach (Long Beach Airport)",
)

add(
    name="LA Metro (Los Angeles): photography and filming guidelines on Metro property",
    id="la-metro-los-angeles-photography-and-filming-guidelines",
    kind="transit", scope="organization", country="US", region="California",
    geo="Los Angeles County Metropolitan Transportation Authority headquarters",
    rules={"recording": "restricted"},
    summary=("LA Metro allows photography only in public areas, with proof of fare required in fare-required areas such as rail "
             "station platforms. Commercial photography needs Metro's prior authorization and consent, only handheld equipment is "
             "allowed with no tripods, photography inside moving trains is not allowed for privacy and safety reasons, and flash "
             "photography is not allowed, especially into oncoming trains or buses. Photography must not interfere with passenger "
             "safety or movement."),
    lifecycle_note=("Official text (LA Metro, Advertising, Sponsorships & Filming, read 2026-12-24): 'Photography Guidelines Only "
                    "permissible in public areas, proof of fare required in marked fare required areas (station platforms of all rail "
                    "stations and the Metro Orange Line). No commercial photography without prior authorization and consent from Metro. "
                    "Handheld equipment only, no tripods are permitted. No photography inside moving trains for privacy and safety reasons. "
                    "No flash photography, especially into oncoming transit vehicles (rail or bus).'"),
    source="https://www.metro.net/about/advertising-sponsorships-filming/",
    publisher="Los Angeles County Metropolitan Transportation Authority (LA Metro)",
)

add(
    name="University of California, Los Angeles (UCLA): drone procedures and approval",
    id="ucla-los-angeles-drone-procedures",
    kind="university", scope="venue", country="US", region="California",
    geo="University of California, Los Angeles, United States",
    rules={"drones": "restricted"},
    summary=("UCLA requires every drone flight plan on campus to be submitted to the UCLA Drone Committee, its designated local "
             "authority, at least two weeks in advance. Approved flights must stay within visual line of sight, below 200 feet above "
             "ground, have a visual observer and Remote ID, fly only in daylight, and not fly over people, buildings, parking lots or "
             "roads without added safety measures, or near the medical center and housing. UCLA does not permit recreational drone "
             "operation on campus except by Registered Campus Organizations in two designated locations."),
    lifecycle_note=("Official text (UCLA Events Office, UCLA Drone Procedures, read 2026-12-24): 'All flight plans on the UCLA campus "
                    "must be submitted at least two weeks in advance for consideration.' 'UCLA does not permit the operation of drones for "
                    "recreational purposes on its campus except by Registered Campus Organizations.'"),
    source="https://events.ucla.edu/ucla-drone-procedures",
    publisher="University of California, Los Angeles (UCLA Events Office)",
)

add(
    name="University of Southern California (USC): unmanned aerial systems (drone) policy",
    id="usc-los-angeles-unmanned-aerial-systems-drone-policy",
    kind="university", scope="venue", country="US", region="California",
    geo="University of Southern California, Los Angeles, United States",
    rules={"drones": "prohibited"},
    summary=("USC generally prohibits operating drones on or above USC property, or in connection with USC-sanctioned or affiliated "
             "events, including commercial, recreational, hobbyist and other uses, because of safety, security and privacy risks. "
             "Exceptions are considered case by case by the USC UAS Review Board after an exemption request and drone operating plan "
             "are submitted."),
    lifecycle_note=("Official text (University of Southern California, Unmanned Aerial Systems (Drones) policy, read 2026-12-24): "
                    "'USC generally prohibits operations of Unmanned Aerial Systems (\"UAS\", or commonly known as a \"drone\") on or above "
                    "USC property or in connection with USC-sanctioned or affiliated events or activities to include commercial, "
                    "recreational, hobbyist, or other uses.' 'Exceptions to this policy will be considered on a case-by-case basis by the "
                    "USC UAS Review Board.'"),
    source="https://policy.usc.edu/unmanned-aerial-systems-drones/",
    publisher="University of Southern California",
)

add(
    name="Superior Court of California, County of Los Angeles: cameras, recording and broadcasting in courthouses",
    id="los-angeles-county-superior-court-cameras-and-recording-general-order",
    kind="court", scope="organization", country="US", region="California",
    geo="Stanley Mosk Courthouse, Los Angeles, California, United States",
    rules={"recording": "prohibited", "camera_glasses": "restricted"},
    summary=("Under General Order 2025-GEN-003-00 (filed January 2, 2025) and Local Rule 2.17, no one except authorized court and "
             "court security personnel may photograph, record or broadcast, or activate any camera, microphone or recorder, in any Los "
             "Angeles County courtroom or courthouse where the court does business, including entrances, hallways, elevators and "
             "adjacent or underground court parking, unless permitted by rule or court order. Except for media representatives, no "
             "person may bring a camera or wearable camera into a courthouse, and personal electronic devices such as smartphones may "
             "be carried but their photo, video or recording features may not be used except as the rules allow. The order defines "
             "cameras to include miniaturized or wearable cameras."),
    date="2025-01-02",
    lifecycle_note=("Official text (Superior Court of California, County of Los Angeles, General Order re Use of Cameras in the "
                    "Courthouse, 2025-GEN-003-00, read 2026-12-24): 'No one except authorized Superior Court of California, County of Los "
                    "Angeles (Court) and court security personnel may engage in photographing, recording, or broadcasting, or activating any "
                    "camera, microphone, recorder, or broadcasting device in any courtroom or courthouse in the County where the Court "
                    "conducts business'. 'Except for representatives of media or media agencies ... no person shall bring into any courthouse "
                    "a Camera, Wearable Electronic Device, or Wearable Camera'. Local Rule 2.17 (effective January 1, 2026): 'The term "
                    "\"camera\" includes miniaturized or wearable cameras.'"),
    source="https://www.lacourt.org/newsmedia/uploads/14202513095132GeneralOrderreUseofCamerasinCourthouse.pdf",
    publisher="Superior Court of California, County of Los Angeles",
)

add(
    name="Hollywood Bowl (Los Angeles): cameras, recording devices and drones",
    id="hollywood-bowl-los-angeles-cameras-recording-and-drones",
    kind="venue", scope="venue", country="US", region="California",
    geo="Hollywood Bowl, Los Angeles, California, United States",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary=("The Hollywood Bowl house rules prohibit cameras with detachable or extended lenses, camera stands including monopods, "
             "selfie sticks, audio and video recording devices, GoPros and drones."),
    lifecycle_note=("Official text (Hollywood Bowl, House Rules, read 2026-12-24): 'No cameras with detachable or extended lenses. No "
                    "forms of camera stands (including monopods). No selfie sticks. No audio/video recording devices. No GoPros. No drones.'"),
    source="https://www.hollywoodbowl.com/visit/house-rules",
    publisher="Hollywood Bowl / Los Angeles Philharmonic",
)

add(
    name="Walt Disney Concert Hall (Los Angeles): photography and recording policy",
    id="walt-disney-concert-hall-los-angeles-photography-and-recording",
    kind="venue", scope="venue", country="US", region="California",
    geo="Walt Disney Concert Hall, Los Angeles, California, United States",
    rules={"recording": "prohibited"},
    summary=("The LA Phil venue policies state that, for the safety of artists and the enjoyment of concertgoers, photography and "
             "sound or video recording are prohibited at Walt Disney Concert Hall without advance written permission, and offenders may "
             "be ejected and liable for damages."),
    lifecycle_note=("Official text (Los Angeles Philharmonic, Venue Policies, read 2026-12-24): 'For the safety of artists and enjoyment "
                    "of all concertgoers, photography and sound or video recording is prohibited without advance written permission. "
                    "Offenders may be ejected and liable for damages.'"),
    source="https://www.laphil.com/visit/venue-policies",
    publisher="Los Angeles Philharmonic Association",
)

add(
    name="Museum of Contemporary Art (MOCA), Los Angeles: photography and video rules",
    id="moca-los-angeles-photography-and-video-rules",
    kind="museum", scope="venue", country="US", region="California",
    geo="Museum of Contemporary Art, Los Angeles, California, United States",
    rules={"recording": "restricted"},
    summary=("MOCA permits still photography and video for personal, non-commercial use unless otherwise noted, and does not allow "
             "flash, tripods or camera extension poles. Tripods, monopods and selfie sticks are not permitted on museum property, and "
             "visitors are asked not to photograph or film security equipment, emergency exits, or staff without their consent."),
    lifecycle_note=("Official text (MOCA, FAQs, read 2026-12-24): 'Still photography and video are permitted for personal, "
                    "non-commercial use only unless otherwise noted. Flash, tripods, and camera extension poles are not allowed.' "
                    "'The following items are not permitted on Museum property: tripods, monopods, selfie sticks'."),
    source="https://www.moca.org/faqs",
    publisher="The Museum of Contemporary Art, Los Angeles (MOCA)",
)

# ---------------- Phoenix ----------------

add(
    name="Phoenix Art Museum: photography and videography guidelines",
    id="phoenix-art-museum-photography-and-videography-guidelines",
    kind="museum", scope="venue", country="US", region="Arizona",
    geo="Phoenix Art Museum, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("Phoenix Art Museum permits photography for personal, non-commercial use unless otherwise indicated, and may permit "
             "videography using smartphones only. Flash, tripods, monopods, selfie sticks, home video recorders and professional "
             "movie or video filming equipment are strictly prohibited, and press or commercial photography or filming needs advance "
             "permission."),
    lifecycle_note=("Official text (Phoenix Art Museum, Museum Guidelines, read 2026-12-24): 'Photography is permitted for personal, "
                    "non-commercial use, unless otherwise indicated. Videography using smartphones only may be permitted. Use of a flash, "
                    "tripod, monopod, selfie stick, home video recorder, or professional movie/video filming equipment is strictly "
                    "prohibited.'"),
    source="https://phxart.org/visit/museum-guidelines/",
    publisher="Phoenix Art Museum",
)

add(
    name="Desert Botanical Garden (Phoenix): photo and video shoot approval",
    id="desert-botanical-garden-phoenix-photo-and-video-shoots",
    kind="park", scope="venue", country="US", region="Arizona",
    geo="Desert Botanical Garden, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The Desert Botanical Garden requires advance approval for photo and video shoots, which are subject to a site fee, "
             "through a Photo Shoot Request Form submitted at least two weeks before the requested date. Visitors who want to use "
             "tripods or other photography equipment are asked to complete the photoshoot form at least two weeks ahead."),
    lifecycle_note=("Official text (Desert Botanical Garden, FAQs, read 2026-12-24): 'Photo and video shoots require advance approval "
                    "and are subject to a predetermined site fee. Please submit a Photo Shoot Request Form at least two weeks before your "
                    "requested date.' 'Are tripods or other photography equipment permitted? Please complete our photoshoot form below at "
                    "least two weeks prior to your requested date.'"),
    source="https://dbg.org/visit/faqs/",
    publisher="Desert Botanical Garden",
)

# ---------------- Austin ----------------

add(
    name="Bullock Texas State History Museum (Austin): photo and video policy",
    id="bullock-texas-state-history-museum-austin-photo-and-video-policy",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Bullock Texas State History Museum, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Bullock Museum permits personal, non-commercial, non-flash photography with small hand-held cameras in exhibition "
             "galleries and public spaces, except the IMAX Theatre and Texas Spirit Theater. Selfie sticks, tripods, monopods, camera "
             "rigs, gimbals and other external camera equipment are prohibited unless arranged and approved in advance, images may not "
             "be used commercially, and professional or personal photoshoots and commercial filming need pre-approval."),
    lifecycle_note=("Official text (Bullock Texas State History Museum, Photo and Video Policy, read 2026-12-24): 'Personal, "
                    "non-commercial, non-flash photography with small hand-held cameras is permitted in all exhibition galleries and public "
                    "spaces with the exception of the IMAX Theatre and Texas Spirit Theater.' 'the Bullock Museum prohibits the use of selfie "
                    "sticks, tripods, monopods, camera rigs and gimbals, and other external camera equipment on Museum grounds, unless "
                    "previously arranged and approved.'"),
    source="https://www.thestoryoftexas.com/visit/photo-and-video-policy/",
    publisher="Bullock Texas State History Museum",
)

add(
    name="LBJ Presidential Library (Austin): photography and video rules",
    id="lbj-presidential-library-austin-photography-and-video",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Lyndon Baines Johnson Library and Museum, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The LBJ Presidential Library, a National Archives facility, allows photography and videography but asks visitors not "
             "to use flash, and does not allow additional lighting, monopods or tripods, or selfie sticks."),
    lifecycle_note=("Official text (LBJ Presidential Library, Know Before You Go, read 2026-12-24): 'Photography and videography are "
                    "allowed. Please no flash. Additional lighting, monopods/tripods, or selfie sticks are not allowed.'"),
    source="https://www.lbjlibrary.org/visit/know-before-you-go",
    publisher="LBJ Presidential Library (National Archives and Records Administration)",
)

add(
    name="Blanton Museum of Art (Austin): photography and video guidelines",
    id="blanton-museum-of-art-austin-photography-and-video-guidelines",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Blanton Museum of Art, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Blanton Museum of Art welcomes casual photography with handheld devices unless signage or staff indicate "
             "otherwise. Flash photography, tripods, monopods, selfie sticks and wardrobe changes are not allowed inside museum "
             "buildings, photoshoots of any kind are not allowed inside, and the museum may restrict photography and filming at any time."),
    lifecycle_note=("Official text (Blanton Museum of Art, Comprehensive Visitor Guidelines, August 2026, read 2026-12-24): 'Casual "
                    "photography with handheld devices is welcome unless signage or staff indicate otherwise.' 'Flash photography, tripods, "
                    "monopods, selfie sticks, and wardrobe changes are not allowed inside museum buildings.' 'Photoshoots of any kind are "
                    "not allowed inside museum buildings.'"),
    source="https://blantonmuseum.b-cdn.net/app/uploads/2026/08/Blanton-Museum-Comprehensive-Visitor-Guidelines-Aug-2026.pdf",
    publisher="Blanton Museum of Art, The University of Texas at Austin",
)

add(
    name="Circuit of The Americas (Austin): camera equipment and drone policy",
    id="circuit-of-the-americas-austin-cameras-and-drones",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="Circuit of the Americas, Austin, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Circuit of The Americas permits personal camera equipment for Formula 1 and MotoGP events but does not permit "
             "tripods, bipods, monopods or detachable telephoto lenses within the gates; at the Germania Insurance Amphitheater the "
             "camera policy is set show by show. The use of unmanned aircraft systems, radio-controlled model aircraft and other drones "
             "on Circuit of The Americas property, including parking lots, is strictly prohibited."),
    lifecycle_note=("Official text (Circuit of The Americas, Venue Policies, read 2026-12-24): 'For Formula 1 / MotoGP: Personal camera "
                    "equipment ... are permitted at The Circuit. Tripods, bipods, monopods, and detachable telephoto lenses will not be "
                    "permitted within gates.' 'The use of any unmanned aircraft systems, radio-controlled model aircraft, and other devices "
                    "that can be operated in airspace (i.e., drones) on Circuit of The Americas property, including parking lots, is "
                    "strictly prohibited.'"),
    source="https://circuitoftheamericas.com/venue-policies/",
    publisher="Circuit of The Americas",
)

# ---------------- Dallas-Fort Worth ----------------

add(
    name="Dallas Museum of Art: visitor photography guidelines",
    id="dallas-museum-of-art-visitor-photography-guidelines",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Dallas Museum of Art, Dallas, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Dallas Museum of Art permits non-flash photography for personal, non-commercial purposes unless otherwise "
             "indicated, and does not permit selfie sticks, tripods or monopods."),
    lifecycle_note=("Official text (Dallas Museum of Art, Visitor Guidelines, read 2026-12-24): 'Non-flash photography for personal, "
                    "non-commercial purposes is permitted unless otherwise indicated.' 'Selfie sticks, tripods, and monopods are not "
                    "permitted.'"),
    source="https://files.dma.org/cms/production/s3fs-public/2024-11/2024_VisitorGuidelines_P2.pdf",
    publisher="Dallas Museum of Art",
)

add(
    name="Amon Carter Museum of American Art (Fort Worth): photo and video policy",
    id="amon-carter-museum-fort-worth-photo-and-video-policy",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Amon Carter Museum",
    rules={"recording": "restricted"},
    summary=("The Amon Carter Museum of American Art permits photography for personal, noncommercial use only with small handheld "
             "cameras or devices. Flash photography, tripods, monopods, gimbals and camera extensions such as selfie sticks are not "
             "permitted, some works may be marked no-photography, photography of restricted areas is never permitted, and staged "
             "photography such as portraits or weddings is not permitted."),
    lifecycle_note=("Official text (Amon Carter Museum of American Art, Photo and Video Policy, read 2026-12-24): 'Photography is "
                    "permitted for personal, noncommercial use only with small handheld cameras/devices. Flash photography is not permitted. "
                    "Tripods, monopods, Gimbals, and other camera extensions such as selfie sticks are not permitted.'"),
    source="https://www.cartermuseum.org/museum-policies/photo-and-video-policy",
    publisher="Amon Carter Museum of American Art",
)

add(
    name="Dallas Arboretum and Botanical Garden: drones prohibited and photography guidelines",
    id="dallas-arboretum-and-botanical-garden-drones-and-photography",
    kind="park", scope="venue", country="US", region="Texas",
    geo="Dallas Arboretum and Botanical Garden, Dallas, Texas, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The Dallas Arboretum and Botanical Garden states that no drones are allowed on the Arboretum grounds under any "
             "circumstances. Professional photography using more than a handheld camera, including tripods and lighting, is allowed "
             "only between 3 pm and 5 pm daily, no professional photography is allowed before 9 am, commercial photography carries an "
             "additional fee, and all photographers must have admission or membership."),
    lifecycle_note=("Official text (Dallas Arboretum and Botanical Garden, Photography Guidelines, read 2026-12-24): 'No drones are "
                    "allowed on the Arboretum grounds under any circumstances.' 'Professional photography using more than a handheld camera "
                    "is allowed only between 3pm and 5pm daily. This includes tripods, lighting umbrellas, etc.'"),
    source="https://www.dallasarboretum.org/visitor-information/planning-your-visit/photography-policies/",
    publisher="Dallas Arboretum and Botanical Garden",
)

add(
    name="Dallas Zoo: drones not allowed and commercial photography rules",
    id="dallas-zoo-drones-and-commercial-photography",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Dallas Zoo, Dallas, Texas, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("The Dallas Zoo does not allow drones in the zoo, for the safety of guests and animals. Commercial use of photos, "
             "videos or films taken during a visit is prohibited without the zoo's written consent, and commercial photo or video "
             "shoots require a written request to the marketing department at least two weeks in advance."),
    lifecycle_note=("Official text (Dallas Zoo, General Information, read 2026-12-24): 'Neither drones or stand-up scooters are allowed "
                    "in the zoo, for the safety of guests and animals.' 'The commercial use of photos, videos, or films you take during your "
                    "visit is prohibited without written consent from the Dallas Zoo.'"),
    source="https://www.dallaszoo.com/plan-your-visit/general-information/",
    publisher="Dallas Zoo",
)

# ---------------- Miami ----------------

add(
    name="Phillip and Patricia Frost Museum of Science (Miami): photography and videography policy",
    id="frost-science-museum-miami-photography-and-videography",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="Frost Science Museum",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("Frost Science permits photography and videography for personal, non-commercial use with handheld cameras and mobile "
             "devices, except where signage says otherwise. Professional or organized photoshoots need prior written approval and fees, "
             "and tripods, monopods, selfie sticks, drones, lighting, backdrops and flash photography are not permitted without advance "
             "authorization."),
    lifecycle_note=("Official text (Phillip and Patricia Frost Museum of Science, Guest Policies, read 2026-12-24): 'Photography and "
                    "videography for personal, non-commercial use is permitted during museum visits.' 'Tripods, monopods, selfie sticks, "
                    "drones, lighting, backdrops, wardrobe changes, flash photography, and other professional photography or videography "
                    "equipment are not permitted without advance authorization.'"),
    source="https://www.frostscience.org/guest-policies/",
    publisher="Phillip and Patricia Frost Museum of Science",
)

add(
    name="HistoryMiami Museum (Museum of Miami): visitor photography, video and drones",
    id="historymiami-museum-miami-visitor-photography-video-and-drones",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="HistoryMiami Museum, Miami, Florida, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("HistoryMiami Museum, now presented as the Museum of Miami, allows non-flash photography and video for personal use in "
             "most galleries unless otherwise noted, and filming of guided tours is at the guide's discretion and limited to five "
             "minutes. Selfie sticks, tripods, monopods, drones and professional video equipment are not allowed unless arranged and "
             "approved in advance, live-streaming from the galleries is not permitted without prior written authorization, and "
             "unauthorized photoshoots and staged photography are not permitted."),
    lifecycle_note=("Official text (The Museum of Miami, Visitor and Group Guidelines, read 2026-12-24): 'Non-flash photography and "
                    "video for personal use is allowed in most galleries unless otherwise noted or authorized in writing by the museum.' "
                    "'Selfie sticks, tripods, monopods, drones, and professional video equipment, unless previously arranged and approved by "
                    "the Marketing Department.' 'Live-streaming from within the museum galleries is not permitted at any time without prior "
                    "written authorization'."),
    source="https://museumofmiami.org/visitor-guidelines/",
    publisher="HistoryMiami Museum (The Museum of Miami)",
)

add(
    name="Fairchild Tropical Botanic Garden (Miami): filming and photography permits",
    id="fairchild-tropical-botanic-garden-miami-filming-and-photography",
    kind="park", scope="venue", country="US", region="Florida",
    geo="Fairchild Tropical Botanic Garden, Coral Gables, Florida, United States",
    rules={"recording": "restricted"},
    summary=("Fairchild Tropical Botanic Garden encourages visitors to take photos and videos for personal use, which may not be "
             "used commercially, and does not permit flash photography inside the Wings of the Tropics exhibit because it is harmful "
             "to hummingbirds. Portrait sessions such as engagements, graduations and other life events need a permit from the "
             "admissions counter, and commercial filming or photography must be arranged in advance with the Special Events Department."),
    lifecycle_note=("Official text (Fairchild Tropical Botanic Garden, Filming & Photography, read 2026-12-24): 'Visitors to Fairchild "
                    "are encouraged to take photographs and shoot videos for personal use. Personal photographs and videos are not to be "
                    "used for commercial purposes. Please note that flash photography is not permitted inside the Wings of the Tropics "
                    "exhibit as it is harmful to hummingbirds.' 'Professional or amateur photographers taking photos for engagements, "
                    "maternity, quinces, graduation and other life events must obtain a permit'."),
    source="https://fairchildgarden.org/rentals/filming-photography/",
    publisher="Fairchild Tropical Botanic Garden",
)

add(
    name="Miami International Airport (MIA): film and photo permit requirements",
    id="miami-international-airport-mia-film-and-photo-permit",
    kind="airport", scope="venue", country="US", region="Florida",
    geo="Miami International Airport, Florida, United States",
    rules={"recording": "restricted"},
    summary=("The Miami-Dade County Film & Entertainment Office says filming or photography at Miami International Airport requires "
             "a film/photo permit, which can take up to fourteen days to process. All filming at the county airports requires "
             "Miami-Dade police, and at MIA also a K-9 sweep, and last-minute requests made 2 to 3 days before the requested date are "
             "not processed."),
    lifecycle_note=("Official text (Miami-Dade County Film & Entertainment Office, Aviation regulations, read 2026-12-24): 'What's "
                    "required: Apply for a film/photo permit.' 'Please note that it can take up to fourteen (14) days to process and receive "
                    "approval to film'. 'All filming at our airports requires Miami Dade police.'"),
    source="https://www.filmiami.org/aviation_regulations.asp",
    publisher="Miami-Dade County Film & Entertainment Office",
)

# ---------------- Singapore ----------------

add(
    name="Singapore public transport nodes (MRT stations, trains and bus interchanges): photography and videography guidelines",
    id="singapore-public-transport-photography-and-videography-guidelines-lta",
    kind="transit", scope="jurisdiction", country="SG", region="Singapore",
    geo="Singapore",
    rules={"recording": "restricted"},
    summary=("Singapore's Land Transport Authority says photography and videography are generally allowed at public transport nodes "
             "such as MRT stations, trains and bus interchanges, as long as they do not interfere with operations, inconvenience others "
             "or violate commuters' privacy. Where there are operational and security concerns, transit staff may stop the activity "
             "and request deletion of photos and videos, and photos or videos for commercial or other non-personal use need prior "
             "written approval from the public transport operators."),
    date="2024-08-05",
    lifecycle_note=("Official text (Land Transport Authority, media reply, 5 August 2024, read 2026-12-24): 'Photography and "
                    "videography are generally allowed at public transport nodes, such as at MRT stations, trains, and bus interchanges.' "
                    "'Where there are operational and security concerns, our transit staff may stop these activities and request the deletion "
                    "of photographs and video recordings.' 'For photographs or videos intended for commercial or other non-personal use, "
                    "prior written approval must be sought from the PTOs.'"),
    source="https://www.lta.gov.sg/content/ltagov/en/newsroom/2024/8/media-replies/operators-reminded-of-guidelines-on-photography--videography.html",
    publisher="Land Transport Authority (Singapore)",
)

add(
    name="Singapore National Parks Board (NParks): drone flying in parks, nature reserves and nature parks",
    id="singapore-nparks-drone-flying-parks-and-nature-reserves",
    kind="park", scope="jurisdiction", country="SG", region="Singapore",
    geo="Singapore",
    rules={"drones": "restricted"},
    summary=("NParks says drones may be flown in parks that do not have a no-flying sign, but drone flying is not allowed in all "
             "nature reserves and nature parks, or in Bukit Batok Town Park, Fort Canning Park, Jurong Lake Gardens, Kranji Marshes, "
             "Kranji Reservoir Park, Lower Peirce Reservoir Park, Pasir Panjang Nursery, Pulau Ubin, the Rail Corridor, Singapore "
             "Botanic Gardens, Upper Peirce Reservoir Park, Upper Seletar Reservoir Park and War Memorial Park. Drone use at the "
             "HortLawn, Hort Centre or Silver Garden in HortPark needs an application at least 2 weeks ahead."),
    lifecycle_note=("Official text (National Parks Board, Park etiquette, last updated 16 June 2026, read 2026-12-24): 'You may fly "
                    "your drones in parks that do not have a \"no flying\" sign. The flying of drones is not allowed in all nature reserves, "
                    "nature parks as well as the following parks: Bukit Batok Town Park Fort Canning Park Jurong Lake Gardens ... Singapore "
                    "Botanic Gardens ... War Memorial Park'."),
    source="https://www.nparks.gov.sg/visit/when-visiting-parks/etiquette",
    publisher="National Parks Board (Singapore)",
)

add(
    name="National Museum of Singapore: personal filming and photography rules",
    id="national-museum-of-singapore-filming-and-photography-rules",
    kind="museum", scope="venue", country="SG", region="Singapore",
    geo="National Museum of Singapore, Singapore",
    rules={"recording": "restricted"},
    summary=("The National Museum of Singapore allows still photography for private, non-commercial use by visitors. In the "
             "galleries, flash photography and selfie sticks are not allowed, videography is not allowed, and tripods, selfie sticks "
             "and bulky items such as large backpacks, cabin bags and trolleys are not allowed."),
    lifecycle_note=("Official text (National Museum of Singapore, Filming & Photography, read 2026-12-24): 'Still photography for "
                    "private, non-commercial use as a visitor to the Museum is allowed.' 'No flash photography or selfie sticks in the "
                    "galleries.' 'No videography in the galleries.' 'Tripods, selfie sticks, large backpacks, cabin bags, trolleys and other "
                    "bulky items are not allowed in the galleries.'"),
    source="https://www.nationalmuseum.nhb.gov.sg/contact-us/filming-and-photography",
    publisher="National Museum of Singapore (National Heritage Board)",
)

add(
    name="Mandai Wildlife Reserve (Singapore Zoo and sister parks): drones prohibited and flash photography rules",
    id="mandai-wildlife-reserve-singapore-drones-and-flash-photography",
    kind="theme_park", scope="venue", country="SG", region="Singapore",
    geo="Singapore Zoo, Singapore",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Mandai Wildlife Group prohibits flying model aircraft, including drones, remote-controlled aerial cameras and similar "
             "devices in the Mandai Wildlife Reserve, which includes Singapore Zoo, to ensure visitor safety and protect the "
             "environment. Flash photography and flashlights are prohibited to avoid disturbing wildlife and other visitors, and "
             "commercial filming and photography need prior approval."),
    lifecycle_note=("Official text (Mandai Wildlife Group, Parks Rules and Conditions, read 2026-12-24): 'Flying of any model aircrafts "
                    "(including drones), remote-controlled aerial cameras, or other similar devices is prohibited in the MWR to ensure "
                    "visitor safety and protection of our environment.' 'Flash photography or flashlights are prohibited to prevent "
                    "disturbance or annoyance to wildlife, our animals and other visitors.' 'Prior approval is required for any commercial "
                    "filming and photography.'"),
    source="https://www.mandai.com/en/plan-your-visit/parks-rules-conditions.html",
    publisher="Mandai Wildlife Group",
)

add(
    name="Marina Bay public spaces (Urban Redevelopment Authority, Singapore): commercial filming and photography permit",
    id="marina-bay-singapore-ura-commercial-filming-and-photography-permit",
    kind="park", scope="venue", country="SG", region="Singapore",
    geo="The Promontory @ Marina Bay, Singapore",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("Singapore's Urban Redevelopment Authority requires an application for filming or photography in Marina Bay public "
             "spaces it manages, including The Promontory, The Lawn, Event Square, the waterfront promenade, Bayfront Event Space and "
             "the lower boardwalk, when it is for commercial or corporate purposes or needs equipment or supporting structures, and "
             "applications should be submitted at least 14 working days ahead. For drone filming, URA points to the Civil Aviation "
             "Authority of Singapore and names The Promontory and the lower boardwalk as designated drone take-off areas in Marina Bay."),
    lifecycle_note=("Official text (Urban Redevelopment Authority, Marina Bay Filming and Photography Application, last updated 29 "
                    "June 2026, read 2026-12-24): 'This application is required only for filming and photography intended for commercial "
                    "and corporate purposes or those requiring set up of equipment and supporting structures.' 'The designated area for "
                    "drones to take off in Marina Bay will be The Promontory at Marina Bay or Marina Bay lower boardwalk.'"),
    source="https://www.ura.gov.sg/place-management/placemaking/marina-bay/filming-and-photography-application/",
    publisher="Urban Redevelopment Authority (Singapore)",
)

add(
    name="Esplanade Theatres on the Bay (Singapore): photography and video recording at performances",
    id="esplanade-theatres-on-the-bay-singapore-photography-and-recording",
    kind="venue", scope="venue", country="SG", region="Singapore",
    geo="Esplanade - Theatres on the Bay, Singapore",
    rules={"recording": "restricted"},
    summary=("Esplanade says photography and video recording are generally not allowed during indoor performances unless the "
             "promoters or artists state otherwise, while at performances in public spaces such as the Concourse and DBS Foundation "
             "Outdoor Theatre, photography and casual video recording are generally allowed for personal use without flash or "
             "disturbing others. Recording equipment and bulky cameras are not allowed into performance venues unless stated otherwise."),
    lifecycle_note=("Official text (Esplanade, Visitor Guide FAQs, read 2026-12-24): 'For indoor performances, photography and video "
                    "recording are generally not allowed during the show unless stated otherwise by the promoters or artists.' 'For "
                    "performances at public spaces, such as those at the Concourse and DBS Foundation Outdoor Theatre, photography and "
                    "casual video recording are generally allowed for personal use.' 'No, recording equipment and bulky cameras are not "
                    "allowed into the performance venue, unless stated otherwise.'"),
    source="https://www.esplanade.com/visit/visitor-guide/faqs",
    publisher="Esplanade Co Ltd (Esplanade Theatres on the Bay)",
)
