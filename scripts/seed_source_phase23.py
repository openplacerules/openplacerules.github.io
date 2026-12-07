"""Phase 23 (2026-12-07): registry expansion batch 3. Arenas that name smart glasses (State Farm Arena, United Center, M&S Bank Arena
Liverpool, Riverbend Music Center), museums that name smart glasses (Huis Marseille, Old Red Medical Museum, Ateneum, Kunsthaus Zurich)
and two parliaments' public-gallery rules (Parliament House Canberra, New Zealand Parliament). Each read from its official page on
2026-12-07. Summaries say only what the source says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

# ---------------- Arenas ----------------
add(
    name="State Farm Arena, Atlanta",
    id="state-farm-arena-atlanta",
    kind="venue", scope="venue", country="US", region="Georgia",
    geo="State Farm Arena, Atlanta, Georgia",
    rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "prohibited"},
    summary=(
        "State Farm Arena's official prohibited-items list (policies may vary by event) bans, under Cameras, Recording Devices & "
        "Electronics: cameras with interchangeable or detachable lenses, or fixed lenses larger than 3 inches; action cameras and miniature "
        "professional recording devices (GoPro, DJI Osmo, Insta360 Ace Pro/X4, AKASO Brave and all variations of small-format cameras); "
        "monopods, tripods and selfie sticks; clip-on and wireless microphones and audio recording equipment; smart glasses with recording "
        "capabilities, including Meta Ray-Ban glasses and similar devices; drones; laptops unless approved before the event; and iPads or "
        "similarly sized tablets (permitted at Hawks games only)."
    ),
    status="in_force",
    lifecycle_note=("Official text (State Farm Arena, Prohibited Items, read 2026-12-07 on statefarmarena.com): \"Smart glasses with recording "
                    "capabilities, including Meta Ray-Ban glasses and similar devices\" and \"Drones\"."),
    source="https://www.statefarmarena.com/prohibited-items",
    publisher="State Farm Arena",
)
add(
    name="United Center, Chicago",
    id="united-center-chicago",
    kind="venue", scope="venue", country="US", region="Illinois",
    geo="United Center, Chicago, Illinois",
    rules={"camera_glasses": "prohibited", "recording": "restricted", "drones": "prohibited"},
    summary=(
        "The United Center's official FAQ says guests are prohibited from entering the arena with AI glasses, including any smart glasses "
        "or wearable devices capable of recording, streaming, photographing or using AI-assisted features; cameras with detachable lenses; "
        "drones of any kind; GoPros; iPads; laptops; and selfie sticks and/or light attachments, among other items. Additional restrictions "
        "may apply on certain event days, and the arena will not store prohibited items."
    ),
    status="in_force",
    lifecycle_note=("Official text (United Center, Frequently Asked Questions, Prohibited Items, read 2026-12-07 on unitedcenter.com): \"AI "
                    "Glasses, including any smart glasses or wearable devices capable of recording, streaming, photographing, or using AI "
                    "assisted features\" and \"Drones of any kind\"."),
    source="https://www.unitedcenter.com/venue/frequently-asked-questions/",
    publisher="United Center",
)
add(
    name="M&S Bank Arena Liverpool",
    id="m-s-bank-arena-liverpool",
    kind="venue", scope="venue", country="GB", region="England",
    geo="M&S Bank Arena, Liverpool",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "M&S Bank Arena's official security page lists items not permitted into the venue, including Meta smart glasses and other wearable "
        "recording devices; video cameras, recording devices and professional cameras; and laptop computers, iPads, GoPros or tablets with "
        "filming and recording capabilities. Bags larger than A4 are not allowed and bags may be searched."
    ),
    status="in_force",
    lifecycle_note=("Official text (M&S Bank Arena, Security, Prohibited Items, read 2026-12-07 on mandsbankarena.com): \"Meta smart glasses and "
                    "other wearable recording devices are not permitted in the venue\"."),
    source="https://www.mandsbankarena.com/visiting-us/security/",
    publisher="M&S Bank Arena Liverpool (ACC Liverpool Group)",
)
add(
    name="Riverbend Music Center and PNC Pavilion, Cincinnati",
    id="riverbend-music-center-and-pnc-pavilion-cincinnati",
    kind="venue", scope="venue", country="US", region="Ohio",
    geo="Riverbend Music Center, Cincinnati, Ohio",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "Riverbend Music Center's official Rules & Prohibited Items (covering Riverbend Music Center and PNC Pavilion) list as prohibited: "
        "professional cameras, cameras with detachable lenses, GoPro/action cameras, Meta Glasses/video-enabled smart glasses or any "
        "video/audio recording device; and iPads, laptops, tablets, e-readers or similar devices. Small cameras that fit in a shirt pocket "
        "are permitted. Drones are not stated."
    ),
    status="in_force",
    lifecycle_note=("Official text (Riverbend, Rules & Prohibited Items, read 2026-12-07 on riverbend.org): \"Professional cameras, cameras with "
                    "detachable lenses, GoPro/Action cameras, Meta Glasses/video-enabled smart glasses or any video/audio recording device\"."),
    source="https://riverbend.org/venue-info/rules-and-prohibited-items",
    publisher="Riverbend Music Center (Music & Event Management, Inc.)",
)

# ---------------- Museums ----------------
add(
    name="Huis Marseille, Museum voor Fotografie (Amsterdam)",
    id="huis-marseille-museum-voor-fotografie-amsterdam",
    kind="museum", scope="venue", country="NL", region="North Holland",
    geo="Huis Marseille, Amsterdam",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "Huis Marseille's official visitor FAQ says visitors may take photos and videos for personal use only (no commercial purpose), "
        "without flash, selfie sticks or tripods and without disturbing other visitors, and that the use of smart glasses (glasses with "
        "built-in cameras) and other cameras that are not immediately recognizable as such is strictly prohibited within the museum. "
        "Photo or video shoots need written permission and are only allowed when the museum or its exhibitions are the main subject."
    ),
    status="in_force",
    lifecycle_note=("Official text (Huis Marseille FAQ, read 2026-12-07 on huismarseille.nl): \"The use of smart glasses (glasses with built-in "
                    "cameras) and other cameras that are not immediately recognizable as such is strictly prohibited within the museum.\""),
    source="https://huismarseille.nl/en/visitor-information/faq/",
    publisher="Huis Marseille, Museum voor Fotografie",
)
add(
    name="Old Red Medical Museum (UTMB, Galveston)",
    id="old-red-medical-museum-utmb-galveston",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Ashbel Smith Building, Galveston",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary=(
        "The University of Texas Medical Branch's Old Red Medical Museum visitor and event policies say that, due to the sensitive nature "
        "of the collections, personal photography and video are strictly prohibited in the museum, including the use of cameras, "
        "smartphones or smart glasses. Museum personnel may photograph museum spaces for research and promotion, and official UTMB "
        "photography is allowed case by case at staff discretion."
    ),
    status="in_force",
    lifecycle_note=("Official text (Old Red Medical Museum, Visitor & Event Policies, read 2026-12-07 on utmb.edu): \"personal photography and "
                    "video are strictly prohibited in the museum. This includes the use of cameras, smartphones, or smart glasses.\""),
    source="https://www.utmb.edu/oldredmedicalmuseum/visitor---event-policies",
    publisher="University of Texas Medical Branch (Old Red Medical Museum)",
)
add(
    name="Ateneum Art Museum (Helsinki)",
    id="ateneum-art-museum-helsinki",
    kind="museum", scope="venue", country="FI", region="Uusimaa",
    geo="Ateneum, Helsinki",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "The Ateneum Art Museum's official FAQ says photographing and video recording in the exhibitions are allowed for private use unless "
        "otherwise indicated, that recording with smart glasses is prohibited, and asks visitors to photograph without flash, selfie stick, "
        "stabilizer or tripod and to ask permission before photographing other visitors or museum staff."
    ),
    status="in_force",
    lifecycle_note=("Official text (Ateneum FAQ, Photography, read 2026-12-07 on ateneum.fi): \"Recording with smart glasses is prohibited.\" "
                    "The rule is about recording; wearing the glasses is not stated as prohibited."),
    source="https://ateneum.fi/en/faq/",
    publisher="Ateneum Art Museum (Finnish National Gallery)",
)
add(
    name="Kunsthaus Z\u00fcrich",
    id="kunsthaus-zurich",
    kind="museum", scope="venue", country="CH", region="Z\u00fcrich",
    geo="Kunsthaus Z\u00fcrich, Z\u00fcrich",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "Kunsthaus Z\u00fcrich's house rules (\u00a715 Filming and photography) say filming and photography are permitted in the exhibition and "
        "collection rooms, but flash and camera accessories such as selfie sticks, tripods, gimbals and similar extendable accessories are "
        "not permitted, filming with smart glasses is prohibited, and other visitors and Kunsthaus staff must not be filmed or photographed. "
        "Non-private uses need the Kunsthaus's prior permission. Some artworks are marked with a photography ban."
    ),
    status="in_force",
    lifecycle_note=("Official text (Kunsthaus Z\u00fcrich house rules, \u00a715, read 2026-12-07 on kunsthaus.ch): \"Filming with smart glasses is "
                    "prohibited.\" The rule is about filming; wearing the glasses is not stated as prohibited."),
    source="https://www.kunsthaus.ch/en/besuch-planen/besucherinfos/",
    publisher="Kunsthaus Z\u00fcrich",
)

# ---------------- Parliaments ----------------
add(
    name="Parliament House, Canberra (Chamber public galleries)",
    id="parliament-house-canberra-chamber-public-galleries",
    kind="legislature", scope="venue", country="AU", region="Australian Capital Territory",
    geo="Parliament House, Canberra",
    rules={"recording": "prohibited"},
    summary=(
        "The Parliament of Australia's Rules in the Chamber Public Galleries say visitors to the House of Representatives and Senate "
        "galleries must undergo secondary security screening; place bags, hats, cameras, mobile telephones, smartwatches and other electronic "
        "devices or equipment in the cloak room; and not record, film or photograph proceedings or persons in the galleries. Failure to observe "
        "these instructions may result in removal from the galleries. Smart glasses are not named. The rules cover the Chamber public galleries, "
        "not the whole building."
    ),
    status="in_force",
    lifecycle_note=("Official text (Rules in the Chamber Public Galleries, read 2026-12-07 on aph.gov.au): visitors must \"Place bags, hats, "
                    "cameras, mobile telephones, smartwatches and other electronic devices or equipment in the cloak room\" and \"Not record, "
                    "film or photograph proceedings or persons in the galleries\"."),
    source="https://www.aph.gov.au/Visit_Parliament/Plan_your_Visit/Rules_in_the_Chamber_Public_Galleries",
    publisher="Parliament of Australia",
)
add(
    name="New Zealand Parliament, House of Representatives galleries",
    id="new-zealand-parliament-house-of-representatives-galleries",
    kind="legislature", scope="venue", country="NZ", region="Wellington",
    geo="Parliament House, Wellington",
    rules={"recording": "prohibited"},
    summary=(
        "The Gallery Rules 2025 of the New Zealand House of Representatives (signed by the Speaker on 19 February 2025) apply to the Speaker's "
        "Gallery and public galleries during sittings. Prohibited in the galleries, except when approved by the Speaker, are cameras, cellphones, "
        "and electronic devices and equipment that might disturb or that could be used to photograph or record the House; photography and the "
        "making of recordings and electronic images is prohibited behaviour without the Speaker's prior approval. Visitors check belongings, "
        "including phones and other electronic devices, with Security. A Parliamentary Security Officer may refuse entry or require a visitor "
        "to leave. Smart glasses are not named."
    ),
    status="in_force", date="2025-02-19",
    lifecycle_note=("Official text (Gallery Rules 2025, rule 5(2)(b), read 2026-12-07 on parliament.nz): prohibited items include \"cameras, "
                    "cellphones, and electronic devices and equipment that might disturb or that could be used to photograph or record the House\"."),
    source="https://www3.parliament.nz/en/pb/parliamentary-rules/gallery-chamber-and-lobby-rules/gallery-rules-2025/",
    publisher="New Zealand Parliament",
)
