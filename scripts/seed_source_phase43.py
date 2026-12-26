"""Phase 43 (2026-12-26): Sprint Batch #5, Tier 2 hardware cities.
27 official entries: Austin (5), Phoenix (6), Dallas-Fort Worth (8), Miami (2), Los Angeles (1), Singapore (3), Tokyo (2).
London and NYC "Delivery robots and sidewalks" gaps: re-checked on 2026-12-26. NY Senate bill S9950 (same as A10766,
personal delivery devices) is still in the Senate Transportation Committee (only action: referred Apr 17, 2026).
No official London borough, TfL or UK statutory delivery-robot rule specific to London was found, so neither gap was
filled with a non-rule or unofficial source.
Every URL was fetched live and read on 2026-12-26. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-26")
    kw.setdefault("status", "in_force")
    kw.setdefault("date", None)
    kw.setdefault("source_type", "official")
    E.append(kw)

# ---------------- Austin (5) ----------------

add(
    name="Long Center for the Performing Arts (Austin): photography and recording devices restricted in the theatre",
    id="long-center-austin-photography-and-recording-devices-restricted",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Long Center for the Performing Arts, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Long Center FAQ says that, due to copyright laws and in consideration of the performers, the use of "
             "photographic or recording devices inside the theatre is restricted, and guests can ask a volunteer usher to "
             "confirm the photo policy for a specific event. Commercial filming and photography must be arranged through "
             "the Long Center in advance, with commercial licensing rates and labor costs. Personal photos are allowed at "
             "no cost but not when the Center is hosting an event or performance, and no professional photography or "
             "filming sessions may take place on the lawn without prior permission."),
    lifecycle_note=("Official text (Long Center for the Performing Arts, Frequently Asked Questions, read 2026-12-26): "
                    "'due to copyright laws and in consideration of the performers, the use of photographic or recording "
                    "devices inside the theatre is restricted.' 'Commercial filming and photography must be arranged "
                    "through the Long Center in advance and depends upon calendar availability.'"),
    source="https://thelongcenter.org/frequently-asked-questions/",
    publisher="Long Center for the Performing Arts (Austin)",
)

add(
    name="Lady Bird Johnson Wildflower Center (Austin): formal photography appointments, no commercial shoots, drones need permission",
    id="lady-bird-johnson-wildflower-center-austin-photo-video-and-drone-policies",
    kind="park", scope="venue", country="US", region="Texas",
    geo="Wildflower Center, Austin",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("The Lady Bird Johnson Wildflower Center, part of The University of Texas at Austin, lets guests take photos "
             "for themselves, but formal photography such as portraits must be scheduled and paid for. No commercial "
             "photography or videography, such as advertisements, catalogs or commercials, is allowed, and under "
             "University of Texas System rules the Center cannot be used by external organizations for commercial "
             "purposes. The use of drones on Wildflower Center property is prohibited by The University of Texas at "
             "Austin without explicit permission. TV, film and video requests are handled by the university filming office."),
    lifecycle_note=("Official text (Lady Bird Johnson Wildflower Center, Photo & Video Policies, read 2026-12-26): "
                    "'Drones: The use of drones on Wildflower Center property is prohibited by The University of Texas at "
                    "Austin without explicit permission.' 'No commercial photography or videography (for advertisements, "
                    "catalogs, commercials, etc.) is allowed at the Wildflower Center'."),
    source="https://www.wildflower.org/photo-video-policies",
    publisher="Lady Bird Johnson Wildflower Center, The University of Texas at Austin",
)

add(
    name="ACL Live at the Moody Theater (Austin): professional cameras, recording devices and drones prohibited",
    id="acl-live-moody-theater-austin-cameras-recording-devices-and-drones-prohibited",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Moody Theater, Austin, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("ACL Live's show FAQ lists prohibited items, including video cameras, monopods, tripods, audio recording "
             "devices unless special permission is granted, drones, selfie sticks and cameras with telephoto or zoom "
             "lenses. No professional photography equipment or audio/video recording equipment is allowed into the venue. "
             "Only cameras without detachable lenses that are smaller than a shirt pocket are allowed."),
    lifecycle_note=("Official text (ACL Live, Frequently Asked Questions, read 2026-12-26): 'Prohibited items include ... "
                    "video cameras, monopods, tripods, audio recording devices (unless special permission is granted), "
                    "drones, selfie sticks and cameras with telephoto or zoom lenses.' 'No professional photography "
                    "equipment or audio/video recording equipment will be allowed into the venue.'"),
    source="https://www.acllive.com/frequently-asked-questions",
    publisher="ACL Live at the Moody Theater (Austin)",
)

add(
    name="St. David's HealthCare hospitals (Austin): media interviews, photos and video need approval",
    id="st-davids-healthcare-austin-media-interviews-photos-and-video-approval",
    kind="hospital", scope="organization", country="US", region="Texas",
    geo="St. David's Medical Center, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("St. David's HealthCare says all requests for interviews and photographs with patients, physicians or "
             "employees at a St. David's HealthCare facility must be approved by a representative at ECPR Texas before "
             "scheduling. This covers its Central Texas facilities, including St. David's Medical Center and Heart "
             "Hospital of Austin. Requests for permission to obtain photos or video footage at an area facility go to "
             "ECPR Texas, which must accompany news media at all times on St. David's HealthCare property. News media "
             "should not set up cameras in an emergency department ambulance driveway or anywhere that blocks patient "
             "access to an emergency department entrance."),
    lifecycle_note=("Official text (St. David's HealthCare, Media Inquiries, read 2026-12-26): 'All requests for interviews "
                    "and photographs with patients, physicians or employees at a St. David's HealthCare facility must be "
                    "approved by a representative at ECPR Texas prior to scheduling.'"),
    source="https://www.stdavids.com/about-us/media-inquiries",
    publisher="St. David's HealthCare",
)

add(
    name="The Contemporary Austin at Laguna Gloria: photoshoot bookings and commercial shoot approval",
    id="contemporary-austin-laguna-gloria-photoshoot-bookings-and-commercial-approval",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Laguna Gloria, Austin, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Contemporary Austin's professional photography guidelines for Laguna Gloria say photography sessions "
             "are for small-scale personal shoots only, such as engagement, bridal or small family portraits. All "
             "photography sessions, including proposals, must be scheduled at least 72 hours in advance, with a fee of "
             "$150 per hour. Commercial, fashion, editorial, styled or large group shoots do not qualify as a standard "
             "portrait session and require separate approval and pricing. Only one photography session is permitted on "
             "the grounds at a time."),
    lifecycle_note=("Official text (The Contemporary Austin, Professional Photography, rev 2025, read 2026-12-26): 'All "
                    "photography sessions, including proposals, must be scheduled at least 72 hours in advance and are "
                    "subject to availability.' 'Commercial, Fashion, Editorial, Styled, or Group/Large Photo Sessions: "
                    "Does not qualify as a standard portrait session and requires separate approval and pricing.'"),
    source="https://thecontemporaryaustin.org/wp-content/uploads/2025/08/TheContemporary_Photography_rev2025.pdf",
    publisher="The Contemporary Austin",
)

# ---------------- Phoenix (6) ----------------

add(
    name="Valley Metro (Phoenix): personal filming allowed, commercial filming needs prior approval",
    id="valley-metro-phoenix-filming-and-photography-guidelines",
    kind="transit", scope="organization", country="US", region="Arizona",
    geo="Valley Metro Rail, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("Valley Metro's filming and photography guidelines say passengers and members of the public may take photos "
             "and record videos for personal or amateur use aboard Valley Metro vehicles and in publicly accessible areas, "
             "including transit stations, without prior approval, as long as they follow the Respect the Ride Code of "
             "Conduct. They must not interfere with transit operations, block doors, aisles or platforms, or harass other "
             "passengers. Commercial productions that need coordinated use of Valley Metro property, vehicles, facilities "
             "or operational resources must receive prior approval."),
    lifecycle_note=("Official text (Valley Metro, Filming & Photography, read 2026-12-26): 'Personal, amateur and routine "
                    "news media photography and filming are permitted on Valley Metro vehicles and in publicly accessible "
                    "areas without prior approval'. 'Commercial productions requiring special access, equipment or "
                    "operational coordination must receive prior approval.'"),
    source="https://www.valleymetro.org/contact/filming-photography",
    publisher="Valley Metro (Phoenix)",
)

add(
    name="Heard Museum (Phoenix): personal photography allowed, commercial and editorial filming need approval",
    id="heard-museum-phoenix-photography-and-filming-policy",
    kind="museum", scope="venue", country="US", region="Arizona",
    geo="Heard Museum, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The Heard Museum photography and filming policy, dated 11/10/26, welcomes handheld photography and "
             "short-form video for personal, non-commercial use in most public areas. Flash and setup equipment, including "
             "tripods, monopods, gimbals, lighting and external audio gear, are not permitted in exhibition spaces unless "
             "approved in writing, and some exhibitions, artworks or performances may prohibit photography. Editorial "
             "photography and filming require advance approval, and commercial photography and filming are not permitted "
             "without advance written permission. The museum reserves the right to restrict photography or filming at any "
             "time."),
    lifecycle_note=("Official text (Heard Museum, Photography & Filming Policy, 11/10/26, read 2026-12-26): 'Flash and "
                    "setup equipment, including tripods, monopods, gimbals, lighting, and external audio gear, are not "
                    "permitted in exhibition spaces unless approved in writing.' 'Commercial photography and filming are "
                    "not permitted without advance written permission from the Heard Museum.'"),
    source="https://heard.org/wp-content/uploads/2026/11/Photo_Film-Regulations-HeardMuseum.pdf",
    publisher="Heard Museum (Phoenix)",
)

add(
    name="Phoenix Sky Harbor International Airport (PHX): commercial and media filming permit",
    id="phoenix-sky-harbor-airport-phx-commercial-and-media-filming-permit",
    kind="airport", scope="venue", country="US", region="Arizona",
    geo="Phoenix Sky Harbor International Airport, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("City of Phoenix Aviation Department Rule and Regulation 05-03 covers commercial and media filming on "
             "airport property at Phoenix Sky Harbor International Airport, Phoenix Deer Valley Airport and Phoenix "
             "Goodyear Airport. Any person or company that wishes to commercially film on airport property must first "
             "submit an application through the City of Phoenix Film Office, which the Aviation Director or a designee "
             "reviews. After approval, a Phoenix Film and Digital Media Permit is issued, and Aviation Department escorts "
             "for commercial filming are charged at $125 per hour, subject to exceptions."),
    lifecycle_note=("Official text (City of Phoenix Aviation Department, R&R 05-03, Commercial and Media Filming on "
                    "Airport Property, read 2026-12-26): 'Any person or company that wishes to Commercially Film on "
                    "Airport property must first submit an application through the City of Phoenix Film Office.'"),
    source="https://www.skyharbor.com/media/ri3p25dq/rr-05-03-pr-commercial-media-filming-on-airport-property.pdf",
    publisher="City of Phoenix Aviation Department",
)

add(
    name="Global Credit Union Arena (Phoenix): flash photography and detachable-lens cameras not permitted",
    id="global-credit-union-arena-phoenix-camera-policy",
    kind="stadium", scope="venue", country="US", region="Arizona",
    geo="GCU Arena, Phoenix",
    rules={"recording": "restricted"},
    summary=("Global Credit Union Arena at Grand Canyon University in Phoenix says it does not permit flash photography "
             "or cameras with detachable lenses. The camera policy may occasionally be adjusted for a particular event, "
             "in which case the modified policy is posted at the arena entrance."),
    lifecycle_note=("Official text (Global Credit Union Arena, Frequently Asked Questions, read 2026-12-26): 'Global "
                    "Credit Union Arena does not permit flash photography or cameras with detachable lenses. This camera "
                    "policy may occasionally be adjusted to suit a particular event'."),
    source="https://www.gcuarena.com/frequently-asked-questions/",
    publisher="Global Credit Union Arena, Grand Canyon University",
)

add(
    name="Mesa Arts Center (Phoenix area): professional cameras and recording devices not allowed in theaters",
    id="mesa-arts-center-professional-cameras-and-recording-devices-theater-policy",
    kind="venue", scope="venue", country="US", region="Arizona",
    geo="Mesa Arts Center, Mesa, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("Mesa Arts Center lists professional cameras and audio recording devices among prohibited items. No "
             "professional cameras, flash cameras or recording devices are allowed in the theaters, and additional "
             "restrictions may apply. Professional cameras include DSLR or mirrorless cameras, cameras with detachable or "
             "extended lenses, cameras with external flashes, tripods, monopods and stabilizers. Family photos on campus "
             "are welcomed without prior notice, but professional photo shoots or filming need prior approval from Event "
             "Services. Some events strictly forbid any recording devices."),
    lifecycle_note=("Official text (Mesa Arts Center, Safety Policies and Visitor Guidelines, read 2026-12-26): 'No "
                    "professional cameras, flash cameras, or recording devices are allowed in the theaters.' 'any "
                    "professional photo shoots or filming activities require prior approval from our Event Services "
                    "team.'"),
    source="https://www.mesaartscenter.com/mesa-arts-center-policies",
    publisher="Mesa Arts Center",
)

add(
    name="Phoenix Convention Center and Venues: filming and commercial shoots need authorization",
    id="phoenix-convention-center-filming-and-commercial-photography-authorization",
    kind="venue", scope="venue", country="US", region="Arizona",
    geo="Phoenix Convention Center, Phoenix, Arizona, United States",
    rules={"recording": "restricted"},
    summary=("The Phoenix Convention Center FAQ says the Phoenix Convention Center and Venues try to accommodate "
             "commercial, non-commercial and amateur photography and videography requests. Cell phone cameras, small "
             "tablets, small point and shoot cameras, monopods, tripods and selfie sticks are permitted. All "
             "non-commercial filming and requests for commercial shoots, news stories and similar work must contact the "
             "department's Public Information Officer for authorization. The Phoenix Convention Center and Venues and the "
             "City of Phoenix do not sign location releases."),
    lifecycle_note=("Official text (Phoenix Convention Center, FAQ, read 2026-12-26): 'Cell phone cameras, small tablets, "
                    "or small point & shoot cameras, mono/tripods and selfie sticks are permitted. All non-commercial "
                    "filming and requests, for commercial shoots, news stories, etc., are required to contact the "
                    "department's Public Information Officer (PIO) at 602-534-7633, for authorization.'"),
    source="https://www.phoenixconventioncenter.com/faq",
    publisher="Phoenix Convention Center & Venues",
)

# ---------------- Dallas-Fort Worth (8) ----------------

add(
    name="Dallas Medical Center (Farmers Branch): visitors asked to refrain from photographs or videos",
    id="dallas-medical-center-farmers-branch-visitors-refrain-from-photographs-or-videos",
    kind="hospital", scope="venue", country="US", region="Texas",
    geo="Dallas Medical Center, Farmers Branch, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Dallas Medical Center's visitor information asks visitors to follow infection control precautions, keep "
             "noise to a minimum, refrain from taking photographs or videos, and comply with restrictions on smoking, "
             "alcohol and illegal substances, to protect the health, safety and privacy of patients."),
    lifecycle_note=("Official text (Dallas Medical Center, Visitor Information, read 2026-12-26): 'Visitors must follow "
                    "infection control precautions, keep noise to a minimum, refrain from taking photographs or videos, "
                    "and comply with restrictions on smoking, alcohol and illegal substances.'"),
    source="https://dallasmedcenter.com/patients-visitors/visitor-information/",
    publisher="Dallas Medical Center",
)

add(
    name="Baylor Scott & White Health facilities (Dallas-Fort Worth): media interviews and photographs need approval",
    id="baylor-scott-white-health-dallas-media-interviews-and-photographs-approval",
    kind="hospital", scope="organization", country="US", region="Texas",
    geo="Baylor University Medical Center, Dallas, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Baylor Scott & White Health media policies say Media Relations must approve requests for interviews and "
             "photographs with patients, physicians or employees at Baylor Scott & White facilities before scheduling. "
             "News media must have a media relations escort while on Baylor Scott & White property. News media should not "
             "set up cameras in an emergency department ambulance driveway or anywhere that blocks access to an emergency "
             "department entrance, and permission is needed in advance to tape on a Baylor heliport."),
    lifecycle_note=("Official text (Baylor Scott & White Health Online Newsroom, Media Policies, read 2026-12-26): 'Media "
                    "Relations must approve requests for interviews and photographs with patients, physicians or "
                    "employees at Baylor Scott & White facilities before scheduling.'"),
    source="https://news.bswhealth.com/pages/requests",
    publisher="Baylor Scott & White Health",
)

add(
    name="Texas Motor Speedway (Fort Worth area): drones prohibited, camera policy",
    id="texas-motor-speedway-drones-prohibited-and-camera-policy",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="Texas Motor Speedway, Fort Worth, Texas, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Texas Motor Speedway's track policies list prohibited items that include selfie sticks, tripods and "
             "monopods, and unmanned aerial vehicles (UAVs), also known as drones. Its camera policy says guests can "
             "bring cameras with detachable lenses, and all items must be in a bag no larger than 18 by 18 by 14 inches."),
    lifecycle_note=("Official text (Texas Motor Speedway, Track Policies, read 2026-12-26), prohibited items include: "
                    "'Selfie Sticks Tripods and monopods' and 'Unmanned aerial vehicles (UAVs), also known as drones'. "
                    "'Camera Policy Yes, you can bring cameras with detachable lenses'."),
    source="https://texasmotorspeedway.com/events/track-policies/",
    publisher="Texas Motor Speedway",
)

add(
    name="The Sixth Floor Museum at Dealey Plaza (Dallas): filming and photography sessions, drones prohibited outside",
    id="sixth-floor-museum-dealey-plaza-dallas-filming-photography-and-drone-rules",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="The Sixth Floor Museum, Dallas",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Sixth Floor Museum at Dealey Plaza production guidelines, updated November 2026, say all filming and "
             "photography sessions must be coordinated and supervised by a senior Museum staff member, and fees may be "
             "charged for sessions such as commercial photography and documentaries. The use of drones to film or "
             "photograph Dealey Plaza or the exterior of the Museum is prohibited. Because of copyright restrictions, "
             "filming or photography of individual photographs on the exhibit panels or of the exhibit films is strictly "
             "prohibited, while in-context wide shots of the exhibits are allowed."),
    lifecycle_note=("Official text (The Sixth Floor Museum at Dealey Plaza, Production Guidelines for Filming / "
                    "Photography, updated November 2026, read 2026-12-26): 'The use of drones to film or photograph "
                    "Dealey Plaza or the exterior of The Sixth Floor Museum at Dealey Plaza is prohibited.' 'Due to "
                    "copyright restrictions, filming or photography of individual photographs on the exhibit panels or of "
                    "the exhibit films is strictly prohibited.'"),
    source="https://www.jfk.org/wp-content/uploads/TSFM_Production_Guidelines_2026.pdf",
    publisher="The Sixth Floor Museum at Dealey Plaza",
)

add(
    name="Frontiers of Flight Museum (Dallas): personal photos allowed, other photography needs written approval",
    id="frontiers-of-flight-museum-dallas-photography-and-videography-approval",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Frontiers of Flight Museum, Dallas, Texas, United States",
    rules={"recording": "restricted"},
    summary=("The Frontiers of Flight Museum at Dallas Love Field says photos for personal use are absolutely allowed. "
             "Photography or videography for any other use must be requested in advance and written approval received."),
    lifecycle_note=("Official text (Frontiers of Flight Museum, Visit, read 2026-12-26): 'Is photography allowed? Yes! "
                    "Photos for personal use are absolutely allowed. Photography or videography for any other use must be "
                    "requested in advance and written approval received.'"),
    source="https://flightmuseum.com/visit/",
    publisher="Frontiers of Flight Museum",
)

add(
    name="Texas Christian University (Fort Worth): commercial filming approval and drone approval",
    id="texas-christian-university-fort-worth-filming-drones-and-photography-policy",
    kind="university", scope="organization", country="US", region="Texas",
    geo="Texas Christian University, Fort Worth, Texas, United States",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=("TCU's filming, drones and photography policy says amateur still photography, filming and videotaping will "
             "not be prohibited unless the recording affects University operations or policies. Commercial photography "
             "and filming are reviewed by the Office of Marketing and Communication, outside groups need a location "
             "request and contract, a location fee is required, and a TCU employee must be present during the shoot. Any "
             "request to operate drones on TCU's campus must be reviewed and approved by Risk Management."),
    lifecycle_note=("Official text (Texas Christian University, Filming, Drones & Photography Policy, read 2026-12-26): "
                    "'amateur still photography and filming and videotaping will not be prohibited unless the recording "
                    "affects University operations or policies.' 'any request to operate drones on TCU's campus must be "
                    "reviewed and approved by Risk Management.'"),
    source="https://events.tcu.edu/planning-resources/policy-index/filming-drones-and-photography-policy.php",
    publisher="Texas Christian University",
)

add(
    name="Trinity Metro (Fort Worth): commercial filming on property or vehicles needs advance approval",
    id="trinity-metro-fort-worth-commercial-filming-advance-approval",
    kind="transit", scope="organization", country="US", region="Texas",
    geo="Fort Worth Central Station, Fort Worth, Texas, United States",
    rules={"recording": "restricted"},
    summary=("Trinity Metro's rider guidelines say filming for commercial purposes on Trinity Metro property or on any "
             "Trinity Metro vehicle must be approved in advance. Anyone planning to produce video for a media outlet or "
             "for commercial purposes is asked to contact Trinity Metro marketing in advance."),
    lifecycle_note=("Official text (Trinity Metro, Rider Guidelines, October 2026, read 2026-12-26): 'Filming for "
                    "commercial purposes on Trinity Metro property or on any Trinity Metro vehicle must be approved in "
                    "advance.'"),
    source="https://ridetrinitymetro.org/wp-content/uploads/2026/10/Rider-Guidelines-October-2026.pdf",
    publisher="Trinity Metro (Fort Worth)",
)

add(
    name="Dallas County civil courts (Dallas): rules for recording and broadcasting court proceedings",
    id="dallas-county-civil-courts-recording-and-broadcasting-rules",
    kind="court", scope="organization", country="US", region="Texas",
    geo="Dallas County courthouse, Dallas, Texas",
    rules={"recording": "restricted"},
    summary=("The Supreme Court of Texas adopted rules, requested by the civil courts of Dallas County, governing the "
             "recording and broadcasting of civil proceedings in Dallas County district courts, county courts at law, "
             "probate courts and justice of the peace courts whose dockets are primarily non-criminal. Electronic media "
             "coverage is allowed in the courtroom only as permitted by Texas Rule of Civil Procedure 18c and these "
             "rules, and generally only after written notice filed with the clerk and served on the parties no later than "
             "the day before the proceeding. The court may allow, deny, limit or terminate coverage. Coverage of "
             "proceedings held in chambers, proceedings closed to the public and jury selection is prohibited, and "
             "filming, photographing or recording jurors in the courtroom or jury deliberation room is prohibited."),
    lifecycle_note=("Official text (Supreme Court of Texas order adopting Rules Governing the Recording and Broadcasting "
                    "of Court Proceedings in the Civil Courts of Dallas County, posted by Dallas County, read "
                    "2026-12-26): 'Electronic media coverage is allowed in the courtroom only as permitted by Rule 18c of "
                    "the Texas Rules of Civil Procedure and these rules.' 'Filming, photographing or recording jurors or "
                    "alternate jurors in the courtroom or in the jury deliberation room is prohibited.'"),
    source="https://www.dallascounty.org/Assets/uploads/docs/district-clerk/media_rules.pdf",
    publisher="Supreme Court of Texas / Dallas County civil courts",
)

# ---------------- Miami (2) ----------------

add(
    name="Baptist Health South Florida (Miami): recording devices, including camera glasses, prohibited",
    id="baptist-health-south-florida-miami-recording-devices-including-glasses-prohibited",
    kind="hospital", scope="organization", country="US", region="Florida",
    geo="Baptist Hospital of Miami, Miami, Florida, United States",
    rules={"recording": "prohibited", "camera_glasses": "prohibited"},
    summary=("Baptist Health South Florida visitor guidelines say that, to protect the privacy of patients and staff, the "
             "use of recording devices, including cell phone cameras and wearable recording devices such as glasses, is "
             "prohibited at its facilities."),
    lifecycle_note=("Official text (Baptist Health South Florida, Visitor Guidelines, read 2026-12-26): 'To protect the "
                    "privacy of our patients and staff, the use of recording devices, including cell phone cameras and "
                    "wearable recording devices such as glasses, is prohibited at our facilities.'"),
    source="https://baptisthealth.net/patient-resources/visitor-guidelines",
    publisher="Baptist Health South Florida",
)

add(
    name="Adrienne Arsht Center (Miami): photography, filming and recording strictly prohibited",
    id="adrienne-arsht-center-miami-photography-filming-and-recording-prohibited",
    kind="venue", scope="venue", country="US", region="Florida",
    geo="Adrienne Arsht Center for the Performing Arts, Miami, Florida, United States",
    rules={"recording": "prohibited"},
    summary=("The Adrienne Arsht Center FAQ says all audio, visual and audio/visual devices and photography, filming, "
             "recording and taping are strictly prohibited. The Arsht reserves the right to deny entry to, or remove, any "
             "guest who refuses to comply."),
    lifecycle_note=("Official text (Adrienne Arsht Center, FAQs, read 2026-12-26): 'All audio, visual and audio/visual "
                    "devices and photography, filming, recording and taping is strictly prohibited.'"),
    source="https://www.arshtcenter.org/plan-your-visit/faqs/",
    publisher="Adrienne Arsht Center for the Performing Arts (Miami)",
)

# ---------------- Los Angeles (1) ----------------

add(
    name="Kia Forum (Inglewood): video cameras, recording devices and professional lenses not permitted",
    id="kia-forum-inglewood-camera-and-recording-policy",
    kind="stadium", scope="venue", country="US", region="California",
    geo="Kia Forum, Inglewood, California, United States",
    rules={"recording": "restricted"},
    summary=("The Kia Forum venue policies say video cameras, monopods, tripods, audio recording devices and cameras with "
             "professional telephoto or zoom lenses are not permitted inside the Kia Forum. Non-professional or "
             "disposable cameras may be brought in, but for some events photography may be completely prohibited. The "
             "prohibited items list also includes recording devices and GoPros."),
    lifecycle_note=("Official text (Kia Forum, Venue Policies, read 2026-12-26): 'Video cameras, monopods, tripods, audio "
                    "recording devices and cameras with professional telephoto or zoom lenses are NOT permitted inside "
                    "the Kia Forum.' 'for some events, photography may be completely prohibited.'"),
    source="https://thekiaforum.com/venue-policies/",
    publisher="Kia Forum (Inglewood)",
)

# ---------------- Singapore (3) ----------------

add(
    name="KK Women's and Children's Hospital (Singapore): unauthorised photography and recording prohibited",
    id="kk-womens-and-childrens-hospital-singapore-unauthorised-photography-and-recording-prohibited",
    kind="hospital", scope="venue", country="SG", region="Singapore",
    geo="KK Women's and Children's Hospital, Singapore",
    rules={"recording": "prohibited"},
    summary=("KK Women's and Children's Hospital visitor registration information says unauthorised photography and/or "
             "audio/video recording using any device is prohibited within KKH premises."),
    lifecycle_note=("Official text (KK Women's and Children's Hospital, Visitor Registration, read 2026-12-26): "
                    "'Unauthorised photography and/or audio/video recording using any device is prohibited within KKH "
                    "premises.'"),
    source="https://www.kkh.com.sg/patient-services/clinic-services/visitor-registration",
    publisher="KK Women's and Children's Hospital (Singapore)",
)

add(
    name="National University Hospital (Singapore): photography and video recording prohibited",
    id="national-university-hospital-singapore-photography-and-video-recording-prohibited",
    kind="hospital", scope="venue", country="SG", region="Singapore",
    geo="National University Hospital, Singapore",
    rules={"recording": "prohibited"},
    summary=("National University Hospital's visiting policy says photography and video recording are prohibited, to "
             "respect the privacy of patients, visitors and staff. NUH reserves the right to request that such recordings "
             "be deleted."),
    lifecycle_note=("Official text (National University Hospital, Visiting Policy & Registration, read 2026-12-26): "
                    "'Photography and video recording are prohibited. This is to respect the privacy of our patients, "
                    "visitors and staff. NUH reserves the right to request for such recordings to be deleted.'"),
    source="https://www.nuh.com.sg/care-at-nuh/visiting-policy-and-registration",
    publisher="National University Hospital (Singapore)",
)

add(
    name="Singapore Indoor Stadium: recording equipment restrictions and drones not permitted",
    id="singapore-indoor-stadium-photography-recording-and-drone-conditions-of-entry",
    kind="stadium", scope="venue", country="SG", region="Singapore",
    geo="Singapore Indoor Stadium, Kallang, Singapore",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Conditions of Entry for Events at the Singapore Indoor Stadium list tripods, monopods and selfie "
             "sticks, and remote control cars, drones or unmanned aerial vehicles, among items not allowed. Video "
             "cameras, monopods, tripods, selfie sticks, audio recording devices and professional cameras with telephoto "
             "or zoom lenses are not permitted for Events. Some Events, at the promoter's request, may prohibit any "
             "devices for photography, video and audio recording, including live streaming. Using recordings or images "
             "taken within the venue for commercial gain without the Company's consent is prohibited."),
    lifecycle_note=("Official text (The Kallang Group, Conditions of Entry for Events at the Singapore Indoor Stadium, "
                    "read 2026-12-26): 'video cameras, monopods, tripods,selfie sticks, audio recording devices and "
                    "professional cameras (those including telephoto or zoom lenses) are not permitted for Events.' "
                    "Prohibited items include 'remote control cars, drones or unmanned aerial vehicles'."),
    source="https://www.sportshub.com.sg/coe/singapore-indoor-stadium",
    publisher="The Kallang Group (Singapore Indoor Stadium)",
)

# ---------------- Tokyo (2) ----------------

add(
    name="Tokyo District Court: photography and recording not allowed on court premises",
    id="tokyo-district-court-photography-and-recording-not-allowed-on-premises",
    kind="court", scope="venue", country="JP", region="Tokyo",
    geo="Tokyo District Court, Chiyoda, Tokyo, Japan",
    rules={"recording": "prohibited"},
    summary=("The Tokyo District Court's guidance for people attending trials says that on court premises, including not "
             "only courtrooms but also corridors inside the building and the front garden outside, photography, recording "
             "and similar acts are not allowed, while note-taking is free. Visitors are asked to turn off mobile phones "
             "before entering a courtroom."),
    lifecycle_note=("Official text (Tokyo District Court, individual trial observation guidance, read 2026-12-26): "
                    "'裁判所敷地内（法廷内だけでなく、庁舎内廊下・庁舎外の前庭などを含む）では、写真撮影、録音等はできません（メモは自由です。）' "
                    "(On court premises, including not only inside courtrooms but also corridors in the building and the "
                    "front garden outside, photography, audio recording and the like are not allowed; notes are free.)"),
    source="https://www.courts.go.jp/tokyo/kengaku/kozin_boutyou/",
    publisher="Tokyo District Court (Courts of Japan)",
)

add(
    name="Tokyo D Tower Hospital: photography and recording without permission prohibited",
    id="tokyo-d-tower-hospital-photography-and-recording-without-permission-prohibited",
    kind="hospital", scope="venue", country="JP", region="Tokyo",
    geo="Dタワー豊洲",
    rules={"recording": "prohibited"},
    summary=("Tokyo D Tower Hospital in Toyosu says that, to protect the privacy and personal information of patients and "
             "staff, photography (photos, video and similar) and audio recording inside the hospital without permission "
             "are prohibited, and data may be deleted if unpermitted recording is found. People who wish to photograph or "
             "record are asked to speak to staff and submit a photography and recording application form. Posting photos, "
             "videos or recordings to social media without permission is also prohibited."),
    lifecycle_note=("Official text (Tokyo D Tower Hospital, notice on photography and recording, read 2026-12-26): "
                    "'当院では、患者さんや職員のプライバシー及び個人情報を保護するため、院内で許可なく撮影（写真、録画等）および録音等を行うことを禁止しています。' "
                    "(To protect the privacy and personal information of patients and staff, photography and audio "
                    "recording inside the hospital without permission are prohibited.)"),
    source="https://www.tdhospital.jp/no-photography/",
    publisher="Tokyo D Tower Hospital",
)
