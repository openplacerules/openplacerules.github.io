"""Phase 21 (2026-12-07): registry expansion batch 1. Courts (San Diego Superior Court GO 010126-03A, Fourth Circuit,
D. Colo., Lehigh County), Australian Open 2027 and Rod Laver Arena, Disneyland Paris, Las Vegas arenas (Michelob ULTRA Arena,
Dolby Live, T-Mobile Arena), Equinox, Anytime Fitness South Africa, BG Klinikum Hamburg, Doone Kennedy Hobart Aquatic Centre,
Parkes Shire Council (proposed), Armageddon Expo, DEF CON, and five FAA TFRs (Tampa 6/1430, Kapolei 6/1219, US-Mexico border
6/1205, 6/1206, 6/1207). Each read from its official page, order or NOTAM on 2026-12-07. Summaries say only what the source
says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

TFR_NOTE = "Times are those of the NOTAM (UTC, with local time as given). Check tfr.faa.gov for changes before flying."

# ---------------- Courts ----------------
add(
    name="Superior Court of California, County of San Diego (camera and image-capture devices order)",
    id="superior-court-of-california-county-of-san-diego-image-capture-order",
    kind="court", scope="multi_site", country="US", region="California",
    geo="San Diego, California, USA",
    rules={"recording": "prohibited", "camera_glasses": "restricted"},
    summary=(
        "General Order of the Presiding Department No. 010126-03A of the Superior Court of California, County of San Diego, "
        "filed 30 October 2026, says that, except as permitted by California Rules of Court rule 1.150, General Order 010126-02 "
        "and the Juvenile Court Media Policy, no one except authorized court and court security personnel may use any camera-enabled "
        "or video-enabled device, including but not limited to cameras, camcorders, cell phones, tablets, iPads, iPods, watches, "
        "eyewear, or other AI-enabled accessories, to take pictures or videos in any courthouse facilities, courtrooms, or temporary "
        "locations set up to conduct court business on courthouse grounds, absent written authorization from a judicial officer or the "
        "Executive Officer of the court. Imaging a public court record with a portable image-capture device is allowed only in a "
        "designated area and under the order's conditions. Staff, security or a peace officer who finds a person violating the order "
        "is directed to advise them of it; a person who persists may be removed. The order is effective immediately and expires on "
        "31 December 2026 unless otherwise ordered. Wearing eyewear is not itself stated as prohibited; using it to take pictures or "
        "videos is."
    ),
    status="in_force_temporary", date="2026-10-30", effective_from="2026-10-30", expires="2026-12-31", temporary=True,
    lifecycle_note=(
        "Official text (General Order No. 010126-03A, filed 30 October 2026, read 2026-12-07 on sdcourt.ca.gov): \"no one except "
        "authorized court and court security personnel may use any camera-enabled or video-enabled device, including but not limited to, "
        "cameras, camcorders, cell phones, tablets, iPads, iPods, watches, eyewear, or other AI-enabled accessories, to take pictures or "
        "videos in any courthouse facilities, courtrooms, or temporary locations\" and \"This order shall become effective immediately, "
        "and expire on December 31, 2026, unless otherwise ordered by this court.\" The court may replace or extend it."
    ),
    source="https://www.sdcourt.ca.gov/sites/default/files/2026-11/go_010126-03a.pdf",
    publisher="Superior Court of California, County of San Diego",
)

add(
    name="U.S. Court of Appeals for the Fourth Circuit (courthouse and annex, Richmond)",
    id="u-s-court-of-appeals-for-the-fourth-circuit-richmond",
    kind="court", scope="venue", country="US", region="Virginia",
    geo="1000 East Main Street, Richmond, Virginia",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=(
        "The Fourth Circuit's Electronic Device Policy (updated 17 August 2026) says that, except as authorized or otherwise expressly "
        "authorized by the court, visitors are prohibited from bringing electronic devices into the courthouse or annex, and that all "
        "visitors are prohibited from possessing smart glasses in the courthouse and annex absent express permission by the court. "
        "During court week only, lawyers and their staff may possess electronic devices such as cell phones, smart watches, tablets and "
        "laptops, subject to security inspection, but electronic devices must not be used to take photographs or for audio or video "
        "recording. Cameras or video recorders (without other functionality) are prohibited absent express authorization. Devices must "
        "be off in any courtroom or judicial chambers except as the policy allows counsel. Failure to adhere may result in removal from "
        "the courtroom, courthouse or annex, or a fine or other sanction. The court's address is 1000 E. Main Street, Richmond, Virginia."
    ),
    status="in_force", date="2026-08-17",
    lifecycle_note=(
        "Official text (Fourth Circuit Electronic Device Policy, \"Updated 08/17/2026\", read 2026-12-07 on ca4.uscourts.gov): \"All "
        "visitors are prohibited from possessing smart glasses in the courthouse and annex absent express permission by the court.\""
    ),
    source="https://www.ca4.uscourts.gov/oral-argument/visiting-the-court/electronic-device-policy",
    publisher="U.S. Court of Appeals for the Fourth Circuit",
)

add(
    name="U.S. District Court for the District of Colorado",
    id="u-s-district-court-for-the-district-of-colorado",
    kind="court", scope="multi_site", country="US", region="Colorado",
    geo="Denver, Colorado, USA",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=(
        "The Local Rules of Practice of the U.S. District Court for the District of Colorado (effective 1 December 2025), "
        "D.C.COLO.LCivR 83.1, say that, unless authorized by a judicial officer, a device whose exclusive or principal use is as a "
        "camera, video recorder or audio recorder may not be brought into or used in a United States Courthouse or any location in which "
        "court business and proceedings are conducted, and that any eyeglasses determined to be \u201csmart glasses\u201d (eyeglasses which, "
        "at a minimum, may be used as a camera, video recorder or audio recorder), regardless of manufacturer, make, model or type of "
        "imbedded technology, may not be brought into or used in those places. After clearing security, phones, laptops, tablets and "
        "similar devices may be brought into public areas. The security rule (LCivR 83.2) says eyeglasses shall be passed through an "
        "X-ray scanner or magnetometer and are subject to search, and smart glasses are prohibited items. The criminal local rules "
        "contain the same text."
    ),
    status="in_force", date="2025-12-01",
    lifecycle_note=(
        "Official text (D.C.COLO.LCivR 83.1(b), Local Rules effective 1 December 2025, read 2026-12-07 on cod.uscourts.gov): \"Any "
        "eyeglasses determined to be \u201csmart glasses,\u201d (i.e., eyeglasses, which, at a minimum, may be used as a camera, video "
        "recorder, or audio recorder) regardless of manufacturer, make, model, or type of imbedded technology, may not be brought into or "
        "used in a United States Courthouse or any location in which court business and proceedings are conducted.\""
    ),
    source="https://www.cod.uscourts.gov/Portals/0/Documents/LocalRules/2025_Final_Local_Rules.pdf",
    publisher="U.S. District Court for the District of Colorado",
)

add(
    name="Lehigh County courthouses and magisterial district courts (31st Judicial District, Pennsylvania)",
    id="lehigh-county-courthouses-31st-judicial-district-pennsylvania",
    kind="court", scope="multi_site", country="US", region="Pennsylvania",
    geo="Allentown, Pennsylvania, USA",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=(
        "Administrative Order No. 2026-J-0075 of the Court of Common Pleas of Lehigh County (31st Judicial District), adopted 7 July "
        "2026 and published in the Pennsylvania Bulletin on 18 July 2026 (56 Pa.B. 4251), effective thirty days after publication, "
        "says no sound recording, video recording, photograph or motion picture may be made or taken in the Lehigh County Courthouse, "
        "the Historic Lehigh County Courthouse, or the offices or courtrooms of the Magisterial District Courts of the 31st Judicial "
        "District without the prior written permission of the President Judge. Smart/Meta/AI glasses, prescription or non-prescription, "
        "with recording capability are prohibited inside those buildings and offices without the President Judge's prior written "
        "permission. Electronic devices including phones, tablets, laptops, cameras and smartwatches must be powered off in hearing "
        "rooms, courtrooms and the area immediately around their entrances and exits."
    ),
    status="in_force", date="2026-07-18", effective_from="2026-08-17",
    lifecycle_note=(
        "Official text (Pa.B. Doc. No. 26-1006, 56 Pa.B. 4251, Saturday 18 July 2026, read 2026-12-07 on pacodeandbulletin.gov): "
        "\"Smart/Meta/AI glasses, prescription or non-prescription, with recording capability are prohibited inside the Lehigh County "
        "Courthouse, the Historic Lehigh County Courthouse, and in the offices and courtrooms of the Magisterial District Courts of the "
        "31st Judicial District (Lehigh County) without the prior written permission of the President Judge.\" Effective date computed "
        "as thirty days after the 18 July 2026 publication."
    ),
    source="https://www.pacodeandbulletin.gov/secure/pabulletin/data/vol56/56-29/1006.html",
    publisher="Pennsylvania Bulletin (Court of Common Pleas of Lehigh County, Administrative Order No. 2026-J-0075)",
)

# ---------------- Melbourne Park / Australian Open ----------------
add(
    name="Australian Open 2027, Melbourne Park and Birrarung Marr (ticket conditions of entry)",
    id="australian-open-2027-melbourne-park-conditions-of-entry",
    kind="event", scope="venue", country="AU", region="Victoria",
    geo="Melbourne Park, Melbourne, Victoria, Australia",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=(
        "Tennis Australia's Ticket Conditions of Sale and Entry for the Australian Open 2027 (Opening Week/Qualifying, Kids Tennis Day "
        "and Main Draw) cover events at Melbourne Park or Birrarung Marr between 11 and 31 January 2027. Items not permitted without "
        "Tennis Australia's express authorisation include unmanned aerial vehicles (drones); camera tripods and monopods; telephoto "
        "camera lenses with a focal length capacity greater than 95mm; video cameras or handy-cams; audio recorders; and any other "
        "devices used for recording or transmitting scoring data or other statistical information for commercial purposes (including "
        "sports betting). Selfie sticks are permitted subject to security checks. Images taken with a camera, mobile phone or other "
        "wireless device may be used only for personal purposes, and flash photography is not permitted in the court areas. Taking, "
        "distributing or publishing video footage or sound recordings of any match play or other entertainment is only permitted for "
        "personal purposes and must be no longer than one minute (including sharing to social media). The conditions operate with the "
        "Major Events Act 2009 (Vic) and Melbourne and Olympic Parks Trust's Conditions of Entry; they say facial recognition technology "
        "is used in and around the event. Smart glasses are not stated."
    ),
    status="starts_soon", effective_from="2027-01-11", expires="2027-01-31", temporary=True,
    lifecycle_note=(
        "Official text (Australian Open 2027 Ticket Conditions of Sale and Entry, clause 19, read 2026-12-07 on ausopen.com): items "
        "NOT permitted include \"unmanned aerial vehicles (drones), flares, fireworks, firecrackers, smoke bombs and laser pointers\" and "
        "\"video cameras or handy-cams; audio recorders\"; clause 21(b): video footage or sound recordings of match play \"is only "
        "permitted for personal purposes and must be no longer than one minute (including sharing to social media).\" Melbourne Park's "
        "own AO27 Conditions of Entry (last updated 6 October 2026, https://www.melbournepark.com.au/plan-your-visit/australian-open-conditions-of-entry/) "
        "apply alongside."
    ),
    source="https://ausopen.com/sites/default/files/2026-05/ao2027-ticket-conditions-of-sale-and-entry.pdf",
    publisher="Tennis Australia (Australian Open)",
)

add(
    name="Rod Laver Arena, Melbourne Park (conditions of entry)",
    id="rod-laver-arena-melbourne-park-conditions-of-entry",
    kind="venue", scope="venue", country="AU", region="Victoria",
    geo="Rod Laver Arena, Melbourne, Victoria, Australia",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=(
        "Rod Laver Arena's Conditions of Entry (Melbourne Park) list items not permitted in the venue, including professional cameras, "
        "audio recording devices or video cameras; camera tripods, selfie sticks and detachable lenses above 300mm; and drones or remote "
        "piloted aircraft systems. They say the venue and Melbourne Park are fitted with electronic surveillance and guests may be filmed "
        "in any area. Smart glasses are not stated. During the Australian Open, the separate AO 2027 conditions apply."
    ),
    status="in_force",
    lifecycle_note=(
        "Official text (Rod Laver Arena Conditions of Entry, read 2026-12-07 on rodlaverarena.com.au): items not permitted include "
        "\"Professional cameras, audio recording devices or video cameras;\" \"Camera tripods, selfie sticks and detachable lenses above "
        "300mm;\" and \"Drones or remote piloted aircraft systems;\"."
    ),
    source="https://rodlaverarena.com.au/plan-your-visit/conditions-of-entry/",
    publisher="Melbourne Park (Melbourne & Olympic Parks Trust)",
)

# ---------------- Theme park ----------------
# Unpublished 2026-12-07: the official Theme Parks Rules page at
# https://www.disneylandparis.com/en-gb/legal/theme-parks-rules/ (and the French
# reglement-interieur page) redirects to a waiting room; no official disneylandparis.com
# page or PDF of the park rules could be read. Secondary sources were not used, and
# with no verifiable official text left the entry was removed from data/seed.json.
# add(
#     name="Disneyland Paris (Disneyland Park and Disney Adventure World)",
#     id="disneyland-paris-theme-parks-rules",
#     kind="theme_park", scope="venue", country="FR", region="Île-de-France",
#     geo="Disneyland Park, Chessy",
#     rules={"drones": "prohibited", "recording": "restricted"},
#     summary=(
#         "Disneyland Paris's official Theme Parks Rules (the French version is authoritative) say the following may not be brought into "
#         "the Parks: telescopic poles, tripods, monopods or any extension accessories for electronic devices, including mobile phones, "
#         "cameras and video equipment, if they exceed 20 cm when fully extended; any equipment or material that may disturb the visitor "
#         "experience, pose a danger, or be used for photography or filming (commercial, journalistic or promotional purposes); and any "
#         "recreational devices such as drones and remote control toys. Prohibited items must be disposed of before entry and cannot be "
#         "recovered. Taking pictures with flashes or filming with lights in the attractions and shows is forbidden. Any picture, video, "
#         "sound recording or photo taken by a visitor in the Parks may be used only for personal purposes; commercial use needs express "
#         "prior written authorisation from Euro Disney Associ\u00e9s S.A.S. Smart glasses are not stated."
#     ),
#     status="in_force",
#     lifecycle_note=(
#         "Official text (Theme Parks Rules, section 1.1, read 2026-12-07 on disneylandparis.com): \"Any recreational devices such as "
#         "drones and remote control toys.\" and section 4.2: \"Any picture, video, sound recording or photo taken by a visitor in either "
#         "of the Parks may be used only for personal purposes.\""
#     ),
#     source="https://www.disneylandparis.com/en-gb/legal/theme-parks-rules/",
#     publisher="Disneyland Paris (Euro Disney Associ\u00e9s S.A.S.)",
# )
#
# # ---------------- Las Vegas arenas (CES week venues) ----------------
# LV_MGM = ("No bags or backpacks are permitted except small personal items. Prohibited items include cameras with interchangeable/"
#           "detachable lens or external flash (no professional photography); audio/visual recording devices (the list names GoPro, "
#           "Google Glass and Spectacles); selfie sticks, tripods and monopods; laptops, tablets and two-way radios; and drones without "
#           "prior written consent from Arena Management.")

add(
    name="Michelob ULTRA Arena, Mandalay Bay, Las Vegas",
    id="michelob-ultra-arena-mandalay-bay-las-vegas",
    kind="venue", scope="venue", country="US", region="Nevada",
    geo="Michelob Ultra Arena, Las Vegas, Nevada",
    rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "restricted"},
    summary="Michelob ULTRA Arena's official prohibited-items list (Mandalay Bay, 3950 Las Vegas Blvd. South). " + LV_MGM +
            " Guests with prohibited items are turned away; no bag check is available.",
    status="in_force",
    lifecycle_note=("Official text (Michelob ULTRA Arena page, Prohibited Items, read 2026-12-07 on mandalaybay.mgmresorts.com): "
                    "\"Audio/Visual Recording Devices (includes GoPro, Google Glass, Spectacles, etc.)\" and \"Drones (without prior "
                    "written consent from Arena Management)\"."),
    source="https://mandalaybay.mgmresorts.com/en/entertainment/michelob-ultra-arena.html",
    publisher="MGM Resorts (Mandalay Bay)",
)
add(
    name="Dolby Live, Park MGM, Las Vegas",
    id="dolby-live-park-mgm-las-vegas",
    kind="venue", scope="venue", country="US", region="Nevada",
    geo="Park MGM, Las Vegas, Nevada",
    rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "restricted"},
    summary="Dolby Live's official prohibited-items list (Park MGM, 3770 S Las Vegas Blvd). " + LV_MGM +
            " Binoculars are restricted per show. No claim-check area is available.",
    status="in_force",
    lifecycle_note=("Official text (Dolby Live page, Prohibited Items, read 2026-12-07 on parkmgm.mgmresorts.com): \"Audio/Visual "
                    "Recording Devices (includes GoPro, Google Glass, Spectacles, etc.)\" and \"Drones (without prior written consent "
                    "from Arena Management)\"."),
    source="https://parkmgm.mgmresorts.com/en/entertainment/dolby-live.html",
    publisher="MGM Resorts (Park MGM)",
)
add(
    name="T-Mobile Arena, Las Vegas",
    id="t-mobile-arena-las-vegas",
    kind="venue", scope="venue", country="US", region="Nevada",
    geo="T-Mobile Arena, Las Vegas, Nevada",
    rules={"recording": "prohibited", "drones": "restricted"},
    summary=(
        "T-Mobile Arena's official A-Z Guide says video recording devices, audio recording devices, GoPro cameras, monopods, tripods, "
        "selfie sticks and cameras with telephoto or interchangeable lenses are not permitted inside the arena at any time, and that "
        "video recording on any device and flash photography are prohibited at all times; management may deny any electronic device. "
        "Guests may not bring audio or video recording devices in. Operating drones, unmanned aircraft and remote-controlled aircraft at "
        "T-Mobile Arena or Toshiba Plaza is strictly prohibited without the advance written consent of management. Smart glasses are not "
        "named."
    ),
    status="in_force",
    lifecycle_note=("Official text (T-Mobile Arena A-Z Guide, read 2026-12-07 on t-mobilearena.com): \"Video recording on any device "
                    "and/or flash photography is prohibited at all times.\" and \"the operation of drones, unmanned aircraft and "
                    "remote-controlled aircraft at T-Mobile Arena or Toshiba Plaza is strictly prohibited without the advance written "
                    "consent of management.\""),
    source="https://www.t-mobilearena.com/plan-your-visit/a-z-guide",
    publisher="T-Mobile Arena",
)

# ---------------- Gyms ----------------
add(
    name="Equinox clubs (member policies)",
    id="equinox-clubs-member-policies",
    kind="gym", scope="organization", country="US",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "Equinox Member Policies say photography and audio or video recording are prohibited in private or restricted areas of the Club, "
        "including locker rooms, saunas, steam rooms, spa treatment rooms, Kids Club, pool areas and during group fitness classes. Members "
        "may photograph themselves for personal, noncommercial use in other permitted areas if they do not capture others without "
        "permission. Commercial or promotional photography or recording, and bringing photographers or crews, needs Equinox's prior "
        "written authorization; lighting, tripods, external microphones and other professional recording equipment are prohibited unless "
        "expressly authorized. Recording using smart glasses (including Meta AI glasses), wearable cameras, or other devices capable of "
        "discreetly capturing audio, video or images is strictly prohibited, including when recording oneself for personal use. "
        "Violations may result in suspension or termination of membership."
    ),
    status="in_force",
    lifecycle_note=("Official text (Equinox Member Policies, Recording, Photography & Devices, read 2026-12-07 on equinox.com): "
                    "\"Recording using smart glasses (including Meta AI glasses), wearable cameras, or other devices capable of discreetly "
                    "capturing audio, video, or images is strictly prohibited, including when recording oneself for personal use.\""),
    source="https://www.equinox.com/member-policies",
    publisher="Equinox",
)
add(
    name="Anytime Fitness South Africa clubs (club rules)",
    id="anytime-fitness-south-africa-club-rules",
    kind="gym", scope="organization", country="ZA",
    rules={"recording": "restricted"},
    summary=(
        "Anytime Fitness South Africa's Club Rules & Regulations say members may not take photos or videos of other members without their "
        "consent; may not use any video or photographic imagery from the club for their own business or revenue-generating opportunities "
        "without written consent from the club's Director; and that video or recording of workouts (stands, cameras etc.) requires "
        "permission from the Club Manager and Director. Smart glasses are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Anytime Fitness South Africa, Club Rules & Regulations, read 2026-12-07 on anytimefitness.com/en-za): "
                    "\"You may not take photos or videos of other members without their consent.\" and \"Video/recording of your workouts "
                    "(stands, cameras etc) requires permission from the Club Manager and Director.\""),
    source="https://www.anytimefitness.com/en-za/facilities-regulation",
    publisher="Anytime Fitness South Africa",
)

# ---------------- Hospital ----------------
add(
    name="BG Klinikum Hamburg (house rules)",
    id="bg-klinikum-hamburg-house-rules",
    kind="hospital", scope="venue", country="DE", region="Hamburg",
    geo="BG Klinikum Hamburg, Bergedorfer Stra\u00dfe, Hamburg",
    rules={"camera_glasses": "prohibited", "recording": "prohibited", "drones": "restricted"},
    summary=(
        "The BG Klinikum Hamburg house rules (Hausordnung), binding on patients from admission and on visitors and others on entering the "
        "grounds, say taking photos, videos or audio recordings of staff, patients, visitors or other guests is prohibited for personality "
        "and data-protection reasons. The use of smart glasses (such as Meta glasses) and comparable body-worn devices with recording, "
        "voice-recording, transmission or other sensor functions is in principle prohibited in the clinic's premises and grounds where those "
        "functions can capture or transmit personal data, images or sound of patients, staff or other people. Filming and photographing the "
        "clinic grounds (including with drones) must be registered in advance with Corporate Communications and is allowed only after "
        "written consent from its head. (Summary translated from German.)"
    ),
    status="in_force",
    lifecycle_note=("Official text (Hausordnung, BG Klinikum Hamburg, read 2026-12-07 on bg-kliniken.de): \"Der Einsatz von Smart Glasses "
                    "(wie z. B Meta-Brillen) und vergleichbaren am K\u00f6rper getragenen technischen Ger\u00e4ten mit Aufnahme-, "
                    "Sprachaufzeichnungs-, \u00dcbertragungs- oder sonstigen sensorischen Funktionen ist in den R\u00e4umlichkeiten und auf "
                    "dem Gel\u00e4nde der Klinik grunds\u00e4tzlich untersagt\""),
    source="https://www.bg-kliniken.de/klinikum-hamburg/patienten/hausordnung/",
    publisher="BG Klinikum Hamburg",
)

# ---------------- Pool / council ----------------
add(
    name="Doone Kennedy Hobart Aquatic Centre",
    id="doone-kennedy-hobart-aquatic-centre",
    kind="pool", scope="venue", country="AU", region="Tasmania",
    geo="Doone Kennedy Hobart Aquatic Centre, Hobart",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary=(
        "The City of Hobart's Conditions of Entry for the Doone Kennedy Hobart Aquatic Centre say taking photos and/or filming in the Centre "
        "is not permitted without prior approval from Centre Management, and any consent is conditional on not taking, using or publishing "
        "images without the informed consent of all relevant individuals. Photography, video recording or audio recording of any person "
        "without their consent is prohibited; mobile phones, smart glasses, wearable cameras, action cameras and any other camera-enabled "
        "devices must not be used to record any person without consent; and camera-enabled devices are strictly prohibited in change rooms, "
        "toilets and other private areas. Staff may direct patrons to stop recording or leave. Approved accessibility devices may be exempt, "
        "subject to management approval."
    ),
    status="in_force",
    lifecycle_note=("Official text (Conditions of Entry, Photography & Recording Devices, read 2026-12-07 on hobartaquaticcentre.com.au): "
                    "\"Mobile phones, smart glasses, wearable cameras, action cameras and any other camera-enabled devices must not be used "
                    "to record any person without consent.\""),
    source="https://www.hobartaquaticcentre.com.au/About-us/Conditions-of-Entry",
    publisher="City of Hobart (Doone Kennedy Hobart Aquatic Centre)",
)
add(
    name="Parkes Shire Council facilities (smart glasses review, proposed)",
    id="parkes-shire-council-facilities-smart-glasses-proposed",
    kind="local_government", scope="multi_site", country="AU", region="New South Wales",
    geo="Parkes, New South Wales, Australia",
    rules={"camera_glasses": "restricted"},
    summary=(
        "At its Ordinary Council Meeting of 17 November 2026 (item 17.3, Banning Smart Glasses in Council Operated Facilities, Our Pools, "
        "Libraries and Childcare Centres), Parkes Shire Council resolved (OCM 355/26) to endorse the review of conditions of entry, "
        "operational procedures and relevant policies to restrict the unauthorised use of camera-enabled smart glasses and other wearable "
        "recording devices within Council-operated pools, libraries, childcare facilities and community facilities, while providing "
        "appropriate exemptions for accessibility and disability support purposes. The resolution endorses a review; the minutes do not "
        "state that new conditions of entry are yet in force."
    ),
    status="proposed", date="2026-11-17",
    lifecycle_note=("Official text (Minutes of the Ordinary Council Meeting, 17 November 2026, Resolved OCM 355/26, confirmed 1 December "
                    "2026, read 2026-12-07 on parkes.infocouncil.biz): \"Endorse the review of conditions of entry, operational procedures "
                    "and relevant policies to restrict the unauthorised use of camera-enabled smart glasses and other wearable recording "
                    "devices within Council-operated pools, libraries, childcare facilities and community facilities\""),
    source="https://parkes.infocouncil.biz/Open/2026/11/OCM_20261117_MIN_355_WEB.htm",
    publisher="Parkes Shire Council",
)

# ---------------- Events ----------------
add(
    name="Armageddon Expo events (New Zealand)",
    id="armageddon-expo-events-new-zealand",
    kind="event", scope="organization", country="NZ",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "Armageddon Expo's Code of Conduct says smart glasses or other wearable eyewear with recording devices are not permitted at "
        "Armageddon. It says cameras taking photos and recording the crowds may be part of the norm at Armageddon, but no-one should be "
        "captured stealthily and without their knowledge and permission, and smart glasses make this far too easy to do."
    ),
    status="in_force",
    lifecycle_note=("Official text (Armageddon Expo Code of Conduct, Smart Glasses Ban, read 2026-12-07 on armageddonexpo.com): \"Smart "
                    "glasses or other wearable eyewear with recording devices are not permitted at Armageddon.\""),
    source="https://www.armageddonexpo.com/code-of-conduct/",
    publisher="Armageddon Expo",
)
add(
    name="DEF CON hacking conference (photography policy)",
    id="def-con-hacking-conference-photography-policy",
    kind="event", scope="organization", country="US", region="Nevada",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "DEF CON's official Photography Policy says smart glasses and other devices that can record audio or video with no consistent "
        "way to understand if they're recording or not are prohibited at DEF CON, because they erode trust and invade people's privacy. "
        "It notes that recording violations of the DEF CON Code of Conduct to share with the safety team is permissible."
    ),
    status="in_force",
    lifecycle_note=("Official text (DEF CON Photography Policy, read 2026-12-07 on defcon.org): \"Smart glasses and other devices that can "
                    "record audio or video with no consistent way to understand if they're recording or not, are prohibited at DEF CON\""),
    source="https://www.defcon.org/html/links/dc-photo-policy.html",
    publisher="DEF CON",
)

# ---------------- FAA TFRs ----------------
add(name="Tampa, Florida public-gathering drone restriction, 11 to 13 December (FAA TFR FDC 6/1430)",
    id="tampa-florida-uas-public-gathering-faa-tfr-fdc-6-1430",
    kind="airspace", scope="radius", country="US", region="Florida",
    lat=27.976111, lng=-82.503333, radius_m=1852, coord_source="FAA NOTAM FDC 6/1430 (27 58 34N / 82 30 12W)",
    rules={"drones": "restricted"},
    summary=("FAA NOTAM FDC 6/1430 (type: UAS Public Gathering, for protection of large public gatherings, under 49 USC 44812) covers "
             "a 1 nautical mile radius (about 1.85 km) around the ST PETERSBURG VORTAC (PIE) 072-degree radial at 10.5 NM (27 deg 58 min "
             "34 sec N, 82 deg 30 min 12 sec W, Tampa), from the surface up to and including 400 ft AGL, daily from 2200 to 0430 UTC "
             "starting 11 December and ending 13 December 2026. It says UAS operations for operational, safety, security or compliance "
             "oversight purposes must contact the point of contact (Tampa Police Department). The NOTAM does not name the gathering."),
    status="starts_soon", effective_from="2026-12-11", expires="2026-12-14", temporary=True, date="2026-12-07",
    lifecycle_note=("Official text (FAA TFR API, NOTAM 6/1430, issued 2026-12-07, read 2026-12-07): \"Type : UAS Public Gathering\"; "
                    "\"UAS OPS FOR OPERATIONAL, SAFETY, SECURITY, OR COMPLIANCE OVERSIGHT PURPOSES MUST CTC POINT OF CONTACT.\" Effective "
                    "\"2200 to 0430 UTC Daily starting December 11 and ending December 13.\" The last window runs into 14 December UTC, so "
                    "the registry keeps it until then. " + TFR_NOTE),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_1430", publisher="Federal Aviation Administration (TFR)")

add(name="Kapolei, Hawaii drone restriction, 10 December (FAA TFR FDC 6/1219)",
    id="kapolei-hawaii-faa-security-tfr-fdc-6-1219",
    kind="airspace", scope="radius", country="US", region="Hawaii",
    lat=21.338056, lng=-158.123056, radius_m=556, coord_source="FAA NOTAM FDC 6/1219 (21 20 17N / 158 07 23W)",
    rules={"drones": "prohibited"},
    summary=("FAA NOTAM FDC 6/1219 (temporary flight restrictions for special security reasons) says no UAS operations are authorized "
             "within 0.3 nautical miles (about 560 m) of the HONOLULU VORTAC (HNL) 268-degree radial at 10.9 NM (21 deg 20 min 17 sec N, "
             "158 deg 07 min 23 sec W, Kapolei), from the surface up to and including 400 ft AGL, from 10 December 2026 at 1700 HST to "
             "1900 HST (11 December 0300 to 0500 UTC), except as the NOTAM describes. The NOTAM does not name the site being protected."),
    status="starts_soon", effective_from="2026-12-10", expires="2026-12-11", temporary=True, date="2026-12-04",
    lifecycle_note=("Official text (FAA TFR API, NOTAM 6/1219, issued 2026-12-04, read 2026-12-07): \"No UAS operations are authorized in "
                    "the areas covered by this NOTAM (except as described).\" Effective \"From December 11, 2026 at 0300 UTC (December 10, "
                    "2026 at 1700 HST) To December 11, 2026 at 0500 UTC (December 10, 2026 at 1900 HST)\". " + TFR_NOTE),
    source="https://tfr.faa.gov/tfr3/?page=detail_6_1219", publisher="Federal Aviation Administration (TFR)")

BORDER = ("FAA NOTAM FDC {n} (National Defense Airspace, 14 CFR 99.7 Special Security Instructions), in force 4 December 2026 to "
          "13 November 2027, says all unmanned aircraft system (UAS) flight operations are prohibited within 1 nautical mile inland "
          "from the U.S. side of the U.S./Mexico border, along a line from {a} to {b}, excluding Mexican airspace, from the surface to "
          "400 ft AGL. UAS operations may be authorized with prior coordination and approval through U.S. Customs and Border Protection "
          "for direct support of national defense, homeland security, law enforcement, firefighting, medevac, search and rescue or "
          "disaster response, or in support of event operations. It warns that DoD, DHS or DOJ may take security action against "
          "non-compliant UAS. The registry point is the start of the NOTAM's line; the restriction is the 1 NM strip along the whole line. "
          "It replaces NOTAM {r}.")
for n, region, a, b, la, lo, r, a_txt, b_txt in [
    ("6/1205", "California", "32 32 02N 117 08 32W", "32 06 19N 113 30 35W", 32.533889, -117.142222, "6/7420",
     "323202N1170832W (near the Pacific coast, California)", "320619N1133035W (Arizona)"),
    ("6/1206", "Arizona", "32 06 19N 113 30 35W", "29 45 43N 102 33 36W", 32.105278, -113.509722, "6/7422",
     "320619N1133035W (Arizona)", "294543N1023336W (Texas)"),
    ("6/1207", "Texas", "29 45 43N 102 33 36W", "25 57 37N 97 08 33W", 29.761944, -102.56, "6/7421",
     "294543N1023336W (Texas)", "255737N0970833W (near Brownsville, Texas)"),
]:
    add(name=f"US-Mexico border drone prohibition, {region} segment (FAA TFR FDC {n})",
        id=f"us-mexico-border-uas-prohibition-faa-tfr-fdc-{n.replace('/', '-')}",
        kind="airspace", scope="zones", country="US", region=region,
        lat=la, lng=lo, coord_source=f"FAA NOTAM FDC {n} (line start {a})",
        rules={"drones": "prohibited"},
        summary=BORDER.format(n=n, a=a_txt, b=b_txt, r=r),
        status="in_force_temporary", effective_from="2026-12-04", expires="2027-11-13", temporary=True, date="2026-12-04",
        lifecycle_note=(f"Official text (FAA TFR API, NOTAM {n}, issued 2026-12-04, read 2026-12-07): \"ALL UNMANNED ACFT SYSTEM - UAS "
                        f"FLT OPS ARE PROHIBITED: WI 1NM INLAND FM THE U.S. SIDE OF THE U.S./MEXICO BORDER\". Effective "
                        f"\"DECEMBER 04, 2026-NOVEMBER 13, 2027\". " + TFR_NOTE),
        source=f"https://tfr.faa.gov/tfr3/?page=detail_{n.replace('/', '_')}", publisher="Federal Aviation Administration (TFR)")
