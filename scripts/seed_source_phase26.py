"""Phase 26 (2026-12-07/08): registry expansion batch 6. NSW and Victorian councils and leisure centres that have debated or adopted
smart-glasses or recording rules (Waverley, Bayside NSW, Frankston, Glen Eira Leisure, WynActive in Wyndham), the Sydney Cricket Ground,
two events of the turn of the year (Times Square New Year's Eve, NRF Retail's Big Show 2027 at the Javits Center) and UK heritage and
garden sites that sit next to the English Heritage and National Trust entries (Hampton Court Palace, Kensington Palace, National Trust
photography and filming policy, Kew Gardens, Cadw). Each read from its official page or minutes on 2026-12-07. Summaries say only what
the source says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

# ---------------- NSW and Victorian councils ----------------
add(
    name="Waverley Council (smart glasses in Council facilities, beaches and parks)",
    id="waverley-council-smart-glasses-resolution",
    kind="local_government", scope="multi_site", country="AU", region="New South Wales",
    geo="Waverley Council, Bondi Junction, New South Wales, Australia",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "On 17 November 2026 Waverley Council carried item CM/8.3/26.11 (Smart Glasses Ban, moved by Cr Nemesh). The resolution "
        "'Prohibits the use of smart glasses within Council facilities, beaches and parks'. It also asks officers to prepare a policy on "
        "enforcing the prohibition (requesting removal of the device, confiscating devices for non-compliance, removing individuals, "
        "and exclusion notices for repeated non-compliance) and asks that the restrictions include reasonable exemptions for disability, "
        "accessibility, medical and other legitimate purposes. An amendment to delete the prohibition lapsed. The minutes give no start date "
        "and do not show the enforcement policy or updated conditions of entry yet; the list of facilities is not given."
    ),
    status="in_force", date="2026-11-17",
    lifecycle_note=("Official text (Waverley Council, Minutes of Council, 17 November 2026, item CM/8.3/26.11, read 2026-12-07): "
                    "\"Prohibits the use of smart glasses within Council facilities, beaches and parks.\" and \"Officers prepare a policy on "
                    "enforcing prohibition\". Listed as in force because the resolution itself prohibits the use; the enforcement policy was still "
                    "to be prepared, so on-the-ground enforcement and signage may lag the resolution."),
    source="https://waverley.infocouncil.biz/Open/2026/11/CM_20261117_MIN_881.PDF",
    publisher="Waverley Council (Minutes of Council, 17 November 2026, item CM/8.3/26.11)",
)
add(
    name="Bayside Council NSW (smart glasses review: aquatic centre, children's services, libraries, youth centre)",
    id="bayside-council-nsw-smart-glasses-review",
    kind="local_government", scope="multi_site", country="AU", region="New South Wales",
    geo="Rockdale, New South Wales, Australia",
    rules={"camera_glasses": "restricted"},
    summary=(
        "Proposed, not in force. On 28 October 2026 Bayside Council (NSW) resolved on a Mayoral Minute (Minute No. 2026/200, Cr Curry) to review "
        "the conditions of entry, customer codes of conduct, procedures and policies of the Angelo Anestis Aquatic Centre, Council-operated "
        "children's services and early education centres, libraries and the Arncliffe Youth Centre so that smart glasses and other wearable "
        "recording devices are specifically addressed, and to investigate provisions that prohibit their unauthorised use there. The "
        "investigated exceptions are consent from the people or staff concerned, use required for accessibility, disability support or other "
        "legitimate purposes approved by Council, or use otherwise authorised by law. The resolution also asks for signage and community "
        "education options. No adopted ban is shown."
    ),
    status="proposed", date="2026-10-28",
    lifecycle_note=("Official text (Bayside Council, Minutes of Council Meeting, 28 October 2026, Mayoral Minute 9.1, Minute No. 2026/200, read "
                    "2026-12-07): \"That Council investigates the introduction of provisions that prohibit the unauthorised use of smart glasses "
                    "and other wearable recording devices within the above facilities\". The resolution orders a review and an investigation; "
                    "it does not itself change the conditions of entry."),
    source="https://infoweb.bayside.nsw.gov.au/Open/2026/10/CO_28102026_MIN_5123.PDF",
    publisher="Bayside Council NSW (Minutes of Council Meeting, 28 October 2026, Mayoral Minute 9.1)",
)
add(
    name="Frankston City Council (smart glasses review: leisure facilities, childcare centres)",
    id="frankston-city-council-smart-glasses-review",
    kind="local_government", scope="multi_site", country="AU", region="Victoria",
    geo="Frankston, Victoria, Australia",
    rules={"camera_glasses": "restricted"},
    summary=(
        "Proposed, not in force. Frankston City Council's media release of 6 October 2026 says that at its meeting the night before, Council "
        "resolved to investigate further restrictions on the use of smart glasses at Council-managed facilities and Council-run childcare "
        "centres, on a motion from Cr Emily Green. A report on how conditions of entry and other policies could be updated, with signage, "
        "communications and exemptions for people who use smart glasses as assistive technology, is due before the end of 2026. The release "
        "says existing conditions at Council childcare and maternal and child health centres already bar photography or filming without "
        "permission, and that Peninsula Leisure (Peninsula Aquatic Recreation Centre, Pines Forest Aquatic Centre, Frankston Skate Park, "
        "Centenary Park Golf Course) already has conditions on filming and photography. Council also resolved to advocate for Privacy Act "
        "changes and a temporary restriction on smart glasses imports."
    ),
    status="proposed", date="2026-10-05",
    lifecycle_note=("Official text (Frankston City Council, 'Council moves early on privacy risks from smart glasses', published 6 October 2026, "
                    "read 2026-12-07): \"Council resolved to investigate further restrictions on the use of smart glasses at Council-managed "
                    "facilities and Council-run childcare centres\" and \"The report on Council's potential restrictions, accessibility "
                    "considerations, communications, and signage will be provided before the end of 2026.\" The release says 'last night', "
                    "so the meeting date is taken as 5 October 2026."),
    source="https://www.frankston.vic.gov.au/Council/News-and-media/Latest-News/Council-moves-early-on-privacy-risks-from-smart-glasses",
    publisher="Frankston City Council",
)
add(
    name="Glen Eira Leisure (GESAC, Caulfield Recreation Centre, Carnegie Memorial Swimming Pool)",
    id="glen-eira-leisure-centre-rules",
    kind="pool", scope="multi_site", country="AU", region="Victoria",
    geo="Glen Eira Sports and Aquatic Centre",
    rules={"camera_glasses": "restricted", "recording": "restricted"},
    summary=(
        "Glen Eira Leisure, part of Glen Eira City Council, publishes Centre rules for the Glen Eira Sports and Aquatic Centre, Caulfield "
        "Recreation Centre and Carnegie Memorial Swimming Pool. They list as unacceptable behaviour 'photographing or filming without prior "
        "consent of management; this includes the use of any device with recording capabilities, such as smart glasses'. They also say "
        "that using mobile phones or any other image-recording device for photos, video calling or live streaming is prohibited within the "
        "Centre without written permission from management, that mobile phones may not be used in change rooms, and that CCTV is in use. "
        "Drones are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Glen Eira Leisure, Centre Rules, PDF file named 'updated Dec 2025', read 2026-12-07): \"photographing or "
                    "filming without prior consent of management; this includes the use of any device with recording capabilities, such as "
                    "smart glasses.\" The document carries no other date."),
    source="https://www.geleisure.com.au/media/emygi3n1/glen-eira-leisure-centre-rules-updated-dec2025.pdf",
    publisher="Glen Eira Leisure (Glen Eira City Council)",
)
add(
    name="WynActive (AquaPulse, Eagle Stadium and Werribee Outdoor Pool, Wyndham)",
    id="wynactive-wyndham-conditions-of-entry",
    kind="pool", scope="multi_site", country="AU", region="Victoria",
    geo="Werribee Outdoor Pool",
    rules={"camera_glasses": "restricted", "recording": "restricted", "drones": "restricted"},
    summary=(
        "WynActive's Conditions of Entry (the leisure centres run for Wyndham City Council: AquaPulse, Eagle Stadium and Werribee Outdoor "
        "Pool) say photography, filming, audio recording, livestreaming or any other image or sound capture is prohibited within the Centre "
        "without prior approval from Management and the consent of all individuals who may be captured. The page says this includes mobile "
        "phones, cameras, action cameras, smart glasses, wearable cameras, drones (where applicable) and any other recording-capable devices. "
        "Recording of children or other patrons without consent is strictly prohibited, and photography, filming, recording, livestreaming and "
        "recording-capable devices are strictly prohibited in changerooms, toilets and shower areas. Breaches can lead to being told to stop, "
        "to delete unauthorised recordings where permitted by law, to leave, or to suspension of access."
    ),
    status="in_force",
    lifecycle_note=("Official text (WynActive, Conditions of Entry, 'Photography, filming and recording', read 2026-12-07): \"This includes the use "
                    "of mobile phones, cameras, action cameras, smart glasses, wearable cameras, drones (where applicable), and any other "
                    "recording-capable devices.\" The page is undated."),
    source="https://wynactive.com.au/general-terms-and-conditions/conditions-of-entry/",
    publisher="WynActive (Wyndham City Council leisure centres)",
)

# ---------------- Sydney Cricket Ground ----------------
add(
    name="Sydney Cricket Ground (Venues NSW conditions of entry)",
    id="sydney-cricket-ground-conditions-of-entry",
    kind="venue", scope="venue", country="AU", region="New South Wales",
    geo="Sydney Cricket Ground, Moore Park, New South Wales, Australia",
    rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "restricted"},
    summary=(
        "The Sydney Cricket Ground's conditions of entry (the standard Venues NSW list) bar all patrons, including accredited media, from "
        "using smart glasses or similar wearable recording devices in and around sensitive areas, including change rooms, toilets, "
        "back-of-house areas, prayer rooms, parents' rooms and sensory rooms (the ban is limited to those areas; elsewhere in the ground "
        "the page does not say). Prohibited items also include drones or the operation of drones on Venues NSW land without prior written "
        "consent, cameras with detachable lenses larger than 200 mm (accredited media excepted), and video cameras and equipment including "
        "tripods and sound equipment (accredited media excepted). The page says specific events may add restrictions, and to check the event "
        "page and pre-event emails."
    ),
    status="in_force",
    lifecycle_note=("Official text (Sydney Cricket Ground, Conditions of Entry, read 2026-12-07): \"Smart Glasses: All patrons (including accredited "
                    "media) are prohibited from wearing smart glasses or similar wearable recording devices in and around sensitive areas, "
                    "including change rooms, toilets, back-of-house areas, prayer rooms, parents' rooms, and sensory rooms.\" and \"Drones or "
                    "operation of drones on Venues NSW land without prior written consent.\" The list is described as the standard restricted "
                    "items for Venues NSW venues and is subject to change without notice. Camera glasses are marked prohibited with the scope "
                    "stated, as for other area-limited bans."),
    source="https://www.sydneycricketground.com.au/venue_entry_conditions",
    publisher="Venues NSW (Sydney Cricket Ground)",
)

# ---------------- Events at the turn of the year ----------------
add(
    name="Times Square New Year's Eve (31 December 2026 viewing areas)",
    id="times-square-new-years-eve-viewing-areas-dec-2026",
    kind="event", scope="venue", country="US", region="New York",
    geo="Times Square, New York, New York",
    rules={"drones": "prohibited"},
    summary=(
        "The Times Square NYC New Year's Eve FAQ (Times Square Alliance) lists items that are not permitted in the viewing areas: backpacks, "
        "large bags, umbrellas, lawn chairs or other folding chairs, picnic blankets, large coolers, alcohol, drones, weapons and other large "
        "items that could obstruct someone's view. All bags are searched. Viewing areas open at 3 pm, with access points at 45th, 49th, 52nd and "
        "56th Streets on 6th and 8th Avenues, and close street by street as the police decide. The page does not state rules on cameras, "
        "recording or camera glasses."
    ),
    status="starts_soon", date="2026-12-07", effective_from="2026-12-31", expires="2027-01-01", temporary=True,
    lifecycle_note=("Official text (Times Square NYC, NYE FAQ, read 2026-12-07): \"Items that are NOT permitted: Backpacks, Large bags, Umbrellas, "
                    "Lawn chairs or other folding chairs, Picnic blankets, Large coolers, Alcohol, Drones, Weapons\". The page's own year "
                    "labels are mixed ('As we approach New Year's Eve 2027' and 'the NYE 2026 celebration', online from 6 pm on 31 December), "
                    "so the entry covers the 31 December 2026 celebration that ends in the early hours of 1 January 2027 and lapses after it."),
    source="https://www.timessquarenyc.org/nye/nye-faq",
    publisher="Times Square Alliance (Times Square NYC)",
    source_type="official",
)
add(
    name="NRF 2027: Retail's Big Show (Javits Center, 10 to 12 January 2027)",
    id="nrf-2027-retails-big-show-javits-rules",
    kind="event", scope="venue", country="US", region="New York",
    geo="Jacob K. Javits Convention Center, New York, New York",
    rules={"recording": "restricted"},
    summary=(
        "NRF's Rules & Regulations for NRF 2027: Retail's Big Show (10 to 12 January 2027, Jacob K. Javits Convention Center, New York) list "
        "under disruptive behaviour: 'Photographing, videotaping, or transmission of the Event or any part of it is prohibited without NRF's "
        "written approval.' NRF may remove people who violate the rules and confiscate badges. The same page says NRF itself may photograph "
        "and record events and use participants' likeness, and that smoking is prohibited inside the Javits Center. Camera glasses and "
        "drones are not named."
    ),
    status="starts_soon", date="2026-12-07", effective_from="2027-01-10", expires="2027-01-12", temporary=True,
    lifecycle_note=("Official text (NRF 2027 Big Show, Rules & Regulations, read 2026-12-07): \"Photographing, videotaping, or transmission of the "
                    "Event or any part of it is prohibited without NRF's written approval.\" Dates from the NRF 2027 home page: \"January 10-12, "
                    "2027 | Jacob K. Javits Convention Center, NYC\" (opening party 9 January 2027 at the Marriott Marquis, Times Square). "
                    "The entry lapses after the show."),
    source="https://nrfbigshow.nrf.com/register/rules-and-regulations",
    publisher="National Retail Federation (NRF 2027: Retail's Big Show)",
    via="https://nrfbigshow.nrf.com/",
)

# ---------------- UK heritage and gardens ----------------
add(
    name="Hampton Court Palace (photography, filming and drones)",
    id="hampton-court-palace-photography-and-drones",
    kind="monument", scope="venue", country="GB", region="Surrey",
    geo="Hampton Court Palace",
    rules={"recording": "restricted", "drones": "restricted"},
    summary=(
        "Historic Royal Palaces' Hampton Court Palace facilities page says visitors are welcome to take photographs within most areas of the "
        "palace. For religious and copyright reasons photography is not permitted in the Chapel Royal and Royal Pew, the Cumberland Art "
        "Gallery or any temporary exhibitions, and photographing some individual items may not be allowed because of loan arrangements. "
        "Tripods, monopods, selfie sticks (interiors) and gimbals may not be used unless arranged in advance with the Media and PR or "
        "Conservation teams, and commercial or media photography and filming must be requested in advance. Staff may ask visitors to "
        "refrain from filming or photographing other visitors, because Historic Royal Palaces is a safeguarding organisation. Drones are "
        "not permitted to take off from or land on Historic Royal Palaces land, which includes Hampton Court Green and Barge Walk. Camera "
        "glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Historic Royal Palaces, Hampton Court Palace, Palace Facilities, Photography and filming, read 2026-12-07): "
                    "\"Drones are not permitted to take off from or land on Historic Royal Palaces land. This includes Hampton Court Green and "
                    "Barge Walk.\" and \"We may sometimes ask therefore that visitors refrain from filming or photographing other visitors.\" "
                    "The drone rule is about take-off and landing, as in the English Heritage entry."),
    source="https://www.hrp.org.uk/hampton-court-palace/visit/facilities/",
    publisher="Historic Royal Palaces",
)
add(
    name="Kensington Palace (photography and filming)",
    id="kensington-palace-photography-and-filming",
    kind="monument", scope="venue", country="GB", region="London",
    geo="Kensington Palace, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=(
        "Historic Royal Palaces' Kensington Palace facilities page says visitors are welcome to take photographs without flash within the "
        "palace, and that filming and panoramic photography are also permitted. Photographing some individual items may not be allowed because "
        "of loan arrangements. Tripods, monopods, selfie sticks (interiors) and gimbals may not be used unless arranged in advance with the "
        "Media and PR or Conservation teams, and commercial or media photography, filming and sketching must be requested in advance. Staff "
        "may ask visitors to refrain from filming or photographing other visitors. Drones and camera glasses are not named on the page."
    ),
    status="in_force",
    lifecycle_note=("Official text (Historic Royal Palaces, Kensington Palace, Palace Facilities, Photography, read 2026-12-07): \"Visitors are "
                    "welcome to take photographs without flash within Kensington Palace. Filming and panoramic photography is also permitted.\" "
                    "and \"We may sometimes ask therefore that visitors refrain from filming or photographing other visitors.\""),
    source="https://www.hrp.org.uk/kensington-palace/visit/facilities/",
    publisher="Historic Royal Palaces",
)
add(
    name="National Trust (photography and filming at its places)",
    id="national-trust-photography-and-filming-policy",
    kind="heritage", scope="organization", country="GB", region=None,
    rules={"recording": "restricted"},
    summary=(
        "The National Trust's photography and filming page says taking photographs or filming for private, non-commercial use is welcome at "
        "most of the places in its care, and that visitors are welcome to photograph or film outdoors. Indoors it depends on the property, so "
        "visitors should check with staff or volunteers first; using a flash or tripod indoors is not permitted. Commercial photography or "
        "filming, including paid or gifted content by influencers, social media auditors and citizen journalists, cannot be done without a "
        "contract signed with the Trust's Filming and Locations Office, and content captured without permission will be reported to social media "
        "companies for removal. The same page says the Trust does not allow unauthorised drone operation on its land, properties or places "
        "(see the separate National Trust drones entry). Camera glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (National Trust, Photography and filming at the places we care for, read 2026-12-07): \"Taking photographs or "
                    "filming for private, non-commercial use is welcome at most of the places in our care.\" and \"Using a flash or tripod "
                    "indoors is not permitted.\" Individual properties can set their own indoor rules."),
    source="https://www.nationaltrust.org.uk/who-we-are/about-us/photography-and-filming-at-the-places-we-care-for",
    publisher="National Trust",
)
add(
    name="Royal Botanic Gardens, Kew (Kew Gardens visitor rules)",
    id="kew-gardens-visitor-rules-drones-and-cameras",
    kind="park", scope="venue", country="GB", region="London",
    geo="Royal Botanic Gardens, Kew, Richmond, London, United Kingdom",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=(
        "Kew's 'Dos & don'ts at Kew Gardens' page says: 'Leave the flying to the birds - drones and other remotely controlled aircraft are not "
        "allowed.' Its prohibited-items list includes drones and professional camera equipment without a valid permit, and commercial "
        "photography and filming need Kew's agreement (enquiries to commercialmedia@kew.org; press filming to press@kew.org). The page does "
        "not state rules on personal photography, other recording or camera glasses."
    ),
    status="in_force",
    lifecycle_note=("Official text (Kew, Dos & don'ts at Kew Gardens, read 2026-12-07): \"Leave the flying to the birds - drones and other remotely "
                    "controlled aircraft are not allowed.\" and, under Prohibited items, \"Drones\" and \"Professional camera equipment without a "
                    "valid permit\". The page is undated."),
    source="https://www.kew.org/kew-gardens/visit-kew-gardens/dos-and-donts",
    publisher="Royal Botanic Gardens, Kew",
)
add(
    name="Cadw (drones at scheduled monuments in Wales)",
    id="cadw-scheduled-monuments-drone-policy",
    kind="heritage", scope="organization", country="GB", region="Wales",
    rules={"drones": "restricted"},
    summary=(
        "Cadw's drone policy says operators are requested to fly over scheduled monuments in accordance with the UK Drone Code, and that "
        "drones may not take off or land on private land without the landowner's permission. It says 'Cadw does not currently allow "
        "recreational drones to take off or land on Cadw property.' Operators must check CAA airspace restrictions themselves, and Cadw asks "
        "that imagery of scheduled monuments be kept for personal use where possible and not published on third-party platforms; if it will "
        "be shared publicly or used to make money or publicity, Cadw asks to be informed. Flights that are a nuisance or cause a safety "
        "incident or heritage crime will be reported to the police, the CAA or the Welsh Government. Camera glasses and other recording are "
        "not stated on this page."
    ),
    status="in_force",
    lifecycle_note=("Official text (Cadw, Cadw Drone Policy, read 2026-12-07): \"It should be noted that Cadw does not currently allow recreational "
                    "drones to take off or land on Cadw property.\" and \"drone operators adhering to the UK Drone Code may fly over Cadw "
                    "monuments\". Overflight is allowed under the Drone Code, so this is coded restricted, as for English Heritage."),
    source="https://cadw.gov.wales/visit/venue-hire/filming-photography/cadw-drone-policy",
    publisher="Cadw (Welsh Government)",
)
