"""Phase 22 (2026-12-07): registry expansion batch 2. Edinburgh's Hogmanay Street Party 2026,
Wageningen cultural sector smart-glasses ban (joint announcement of 16 October 2026, in force 1 November 2026) with nine of its
venues, Atlantic International Film Festival, blu Potsdam, Radar Aarhus and the Forsyth County (NC) courthouse device order.
Each read from its official page or order on 2026-12-07. Summaries say only what the source says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

# ---------------- New Year's Eve 2026 ----------------
add(
    name="Edinburgh's Hogmanay Street Party 2026 (Princes Street)",
    id="edinburghs-hogmanay-street-party-2026",
    kind="event", scope="venue", country="GB", region="Scotland",
    geo="Princes Street, Edinburgh",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=(
        "Edinburgh's Hogmanay official Street Party information (31 December 2026; gates open 20:00, last entry 23:00, event ends about "
        "00:50) says the event has a strict NO-DRONE policy. Prohibited items also include glass, flares and smoke canisters, Chinese "
        "lanterns, portable laser equipment or pens, pyrotechnics, umbrellas, and unauthorised professional film or camera equipment; "
        "cameras for personal use are welcome. Entry gates are on Princes Street (East and West) and Bank Street / top of The Mound "
        "(South). Smart glasses are not stated."
    ),
    status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True,
    lifecycle_note=(
        "Official text (Edinburgh's Hogmanay, Street Party Information, read 2026-12-07 on edwinterfest.com): \"This event has a strict "
        "NO-DRONE policy\" and \"No unauthorised professional film or camera equipment. Cameras for personal use are welcome\". The event "
        "ends after midnight, so the registry keeps it in force through 1 January 2027."
    ),
    source="https://edwinterfest.com/hogmanay/street-party-information",
    publisher="Edinburgh's Hogmanay (official website)",
)

# ---------------- Wageningen cultural sector ----------------
W_SRC = "https://uitinwageningen.nl/uitgelicht/ook-wageningen-zegt-nee-tegen-de-gluurbril/"
W_PUB = "UIT in Wageningen (joint announcement of fifteen Wageningen cultural organisations)"
W_NOTE = ("Official text (UIT in Wageningen announcement dated 16 October 2026, read 2026-12-07): \"Op locaties en bij evenementen van "
          "deze organisaties blijft de camerabril van Meta (en alle andere camerabrillen met filmfunctie) vanaf 1 november buiten de "
          "deur.\" and \"Het verbod geldt voor alle camerabrillen, met als enige uitzondering gebruik door zeer slechtzienden die slimme "
          "camerabrillen gebruiken om te kunnen functioneren.\"")
add(
    name="Wageningen cultural sector (camera-glasses ban)",
    id="wageningen-cultural-sector-camera-glasses-ban",
    kind="venue", scope="organization", country="NL", region="Gelderland",
    geo="Wageningen, Netherlands",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "A joint announcement dated 16 October 2026 says fifteen Wageningen cultural organisations are banning camera glasses: from "
        "1 November 2026, Meta's camera glasses and all other camera glasses with a filming function stay outside their locations and "
        "events. The only exception is use by people with severe visual impairment who use smart camera glasses to function. Signatories: "
        "Beeldengalerij Het Depot, Belmonte Arboretum, De bblthk / De Cultuurwerkplaats, Grote Kerk Wageningen, Heerenstraat Theater, "
        "Jazz in Wageningen, Junushoff, Loburg, Movie W, Popcultuur Wageningen, popUPop, Stadsmuseum de Casteelse Poort, Theater Wilde "
        "Wereld, Visum Mundi and Wageningen Culture Collective. (Summary translated from Dutch.)"
    ),
    status="in_force", date="2026-10-16", effective_from="2026-11-01",
    lifecycle_note=W_NOTE, source=W_SRC, publisher=W_PUB,
)
for name, kind, geo in [
    ("Junushoff (Wageningen)", "venue", "Junushoff, Wageningen"),
    ("Heerenstraat Theater (Wageningen)", "venue", "Heerenstraat Theater, Wageningen"),
    ("Stadsmuseum de Casteelse Poort (Wageningen)", "museum", "Casteelse Poort, Wageningen"),
    ("Grote Kerk Wageningen", "place_of_worship", "Grote Kerk, Wageningen"),
    ("Movie W (Wageningen)", "venue", "Movie W, Wageningen"),
    ("Loburg (Wageningen)", "venue", "Loburg, Wageningen"),
    ("Belmonte Arboretum (Wageningen)", "park", "Belmonte Arboretum, Wageningen"),
    ("Beeldengalerij Het Depot (Wageningen)", "museum", "Het Depot, Wageningen"),
    ("De bblthk Wageningen (library)", "venue", "bblthk, Wageningen"),
]:
    add(
        name=name, kind=kind, scope="venue", country="NL", region="Gelderland", geo=geo,
        rules={"camera_glasses": "prohibited"},
        summary=(
            "This organisation is one of fifteen Wageningen cultural organisations listed in the joint announcement of 16 October 2026: "
            "from 1 November 2026, Meta's camera glasses and all other camera glasses with a filming function stay outside their "
            "locations and events. The only exception is use by people with severe visual impairment who use smart camera glasses to "
            "function. (Summary translated from Dutch.)"
        ),
        status="in_force", date="2026-10-16", effective_from="2026-11-01",
        lifecycle_note=W_NOTE, source=W_SRC, publisher=W_PUB,
    )

# ---------------- Festival / pools / music venue ----------------
add(
    name="Atlantic International Film Festival (Halifax) screenings and events",
    id="atlantic-international-film-festival-recording-device-policy",
    kind="event", scope="organization", country="CA", region="Nova Scotia",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "The Atlantic International Film Festival's Recording Device Policy prohibits the use of smart glasses and other wearable devices "
        "capable of recording, photographing, livestreaming or otherwise capturing audio or visual content at festival events. Unless "
        "expressly authorized by AIFF, attendees may not wear or use glasses, eyewear or other wearable devices that contain or may contain "
        "cameras or video-recording, audio-recording, livestreaming or image-capture capabilities, or AI features that can record, store, "
        "transmit or analyze audio or visual content; this includes Meta smart glasses and similar camera-enabled smart eyewear, and applies "
        "whether or not the recording function is in use. Camera-enabled wearable devices are strictly prohibited during film screenings "
        "unless specifically authorized. The policy covers all screenings, events, venues, receptions, industry activities, workshops, talks "
        "and panels and all attendees, including staff, media and sponsors. AIFF may refuse entry or remove anyone who does not comply; "
        "people who need a device for accessibility are encouraged to contact AIFF in advance."
    ),
    status="in_force",
    lifecycle_note=("Official text (AIFF Recording Device Policy, read 2026-12-07 on atlanticfilmfestival.ca): \"AIFF prohibits the use of "
                    "smart glasses and other wearable devices capable of recording, photographing, livestreaming or otherwise capturing "
                    "audio or visual content at festival events.\""),
    source="https://atlanticfilmfestival.ca/recording-policy",
    publisher="Atlantic International Film Festival",
)
add(
    name="blu Sport- und Freizeitbad Potsdam (house and pool rules)",
    id="blu-sport-und-freizeitbad-potsdam",
    kind="pool", scope="venue", country="DE", region="Brandenburg",
    geo="blu Sport- und Freizeitbad, Potsdam",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "The house, pool and sauna rules of Potsdam's blu pool (Stadtwerke Potsdam) say bringing smart glasses (all glasses with an "
        "integrated camera) and devices with comparable functions into the pool is expressly prohibited; they must be kept in the locker or "
        "valuables locker. Photographing and filming other people and groups is not permitted, and photography for commercial purposes or "
        "media reporting needs permission. The rules restrict camera devices (cameras, mobile phones, tablets) in the pool, shower and toilet "
        "areas, and in the sauna electronic media devices are allowed only with the camera visibly taped over. (Summary translated from German.)"
    ),
    status="in_force",
    lifecycle_note=("Official text (Haus-, Bade- und Saunaordnung blu, read 2026-12-07 on swp-potsdam.de): \"Das Mitbringen von Smart Glasses "
                    "(alle Brillen mit integrierter Kamera) und Ger\u00e4ten mit vergleichbaren Funktionen ins Bad ist ausdr\u00fccklich verboten.\""),
    source="https://www.swp-potsdam.de/content/baeder/pdf_2/blp_blu_hausordnung.pdf",
    publisher="Stadtwerke Potsdam (B\u00e4der Potsdam)",
)
add(
    name="Radar (music venue, Aarhus)",
    id="radar-music-venue-aarhus",
    kind="venue", scope="venue", country="DK", region="Central Denmark",
    geo="Radar, Aarhus",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "In a September 2026 post on its own website, Aarhus music venue Radar says it is choosing to ban smart glasses (Meta and Ray-Ban "
        "glasses with built-in camera and microphone connected to AI) to protect its volunteers and keep the venue a safe space. Guests "
        "wearing them will be politely asked to put the glasses back in their bag when visiting the venue. (Summary translated from Danish.)"
    ),
    status="in_force", date="2026-09-01",
    lifecycle_note=("Official text (Radar blog, \"Derfor forbyder vi Meta-brillen\", September 2026, read 2026-12-07 on radarlive.dk): "
                    "\"Det er én af grundene til, at vi vælger at forbyde smartbriller hos os. Gæster, der har dem på, vil pænt blive bedt om "
                    "at lægge brillen tilbage i tasken, når de besøger vores spillested.\" The post is dated September 2026; the day is not stated."),
    source="https://radarlive.dk/blog/2026/september/derfor-forbyder-vi-meta-brillen/",
    publisher="Radar (Aarhus)",
)

# ---------------- Court ----------------
add(
    name="Forsyth County Courthouses, North Carolina (electronic devices order)",
    id="forsyth-county-courthouses-north-carolina-electronic-devices",
    kind="court", scope="multi_site", country="US", region="North Carolina",
    geo="Forsyth County Hall of Justice, Winston-Salem",
    rules={"recording": "prohibited"},
    summary=(
        "A revised Administrative Order (In re: Cell Phones and Other Electronic Devices in Courthouse), filed 16 November 2026 by the "
        "Senior Resident Superior Court Judge and Chief District Court Judge for Judicial District 31, says that, except as otherwise "
        "authorized, all cell phones, computers, electronic tablets, cameras or other electronic devices capable of recording or transmitting "
        "sound or images are prohibited in the Forsyth County Courthouse and the Kernersville courtroom. Exceptions cover authorized persons "
        "(courthouse staff, licensed attorneys, law enforcement and others), holders of a Day Pass, jurors in the jury assembly room, medical "
        "necessity, hardship (devices in a Secured Bag), bail bondsmen and guardians ad litem. Using cameras or any device capable of "
        "recording or transmitting sound or images in any hearing or trial is prohibited unless specifically authorized by the presiding "
        "judge, and no one, including authorized persons, may photograph or record in court sessions without that authorization. "
        "Violations may be punished by sanctions, including contempt. Smart glasses are not named."
    ),
    status="in_force", date="2026-11-16",
    lifecycle_note=("Official text (Administrative Order, Forsyth County, filed November 16, 2026, read 2026-12-07 on forsyth.cc, linked from "
                    "Forsyth County's announcement of the same date at https://www.forsythcountync.gov/article.aspx?NewsID=29304): \"Except as "
                    "otherwise authorized, all cell phones, computers, electronic tablets, cameras, or other electronic devices capable of "
                    "recording or transmitting sound or images (\"electronic devices\") are prohibited in the Forsyth County Courthouses.\""),
    source="https://forsyth.cc/assets/documents/Administrative_Order-Electronic_Devices.pdf",
    publisher="Forsyth County Superior and District Courts (Judicial District 31), via Forsyth County, North Carolina",
)
