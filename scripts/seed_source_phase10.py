"""Official place-rule entries for phase 10 (Inner West Council, Sydney). Each source URL was fetched and reviewed on 2026-11-29."""
E = []

def add(**kw):
    E.append(kw)

IWC = "Inner West Council, New South Wales, Australia"

add(name="Inner West Council premises",
    kind="local_government", scope="multi_site", country="AU", region="New South Wales",
    geo=IWC,
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    zones=[{"zone": "toilets, change rooms, showers and other areas signed as no-recording areas", "camera_glasses": "prohibited", "recording": "prohibited"}],
    summary="Inner West Council's Filming and Recording on Council Premises Policy covers Council buildings, libraries, customer service centres, community facilities, aquatic centres and other Council-managed premises. Wearable recording devices, including AI smart glasses, are prohibited unless the device is used as an accessibility device, Council has authorised it, or the law requires it. Ordinary personal photos and video of your own family, friends or children are allowed with their consent. Recording other people needs their consent, and recording Council staff at work or for commercial, media or organisational purposes needs Council approval. All recording is prohibited in toilets, change rooms, showers and signed no-recording areas. Staff can direct a person to stop recording or to leave. Drones are not stated.",
    date="2026-11-10", status="in_force",
    lifecycle_note="Council adopted the policy on 10 November 2026 and put it on public exhibition. Comments close 20 December 2026, and Council may amend the policy if feedback requires it. The policy document is linked from the source page.",
    source="https://yoursay.innerwest.nsw.gov.au/recording-and-filming-council-premises-policy",
    publisher="Inner West Council (Your Say Inner West)")

add(name="Inner West Council aquatic and recreation centres",
    kind="pool", scope="multi_site", country="AU", region="New South Wales",
    geo=IWC,
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="Under the conditions of entry for Inner West aquatic and recreation facilities (including Annette Kellerman, Ashfield, Leichhardt Park and Fanny Durack aquatic centres and Dawn Fraser Baths), recording devices are prohibited. That covers cameras of any kind, mobile phones used for recording, video equipment and wearable recording devices such as smart glasses. Council may confiscate equipment and ask patrons to leave. Photography and filming are also prohibited in the pool area during Learn to Swim lessons, though there is a photo banner for families. Drones are not stated.",
    date="2026-11-16", status="in_force",
    source="https://www.innerwest.nsw.gov.au/aquatics/frequently-asked-questions",
    publisher="Inner West Council")

add(name="Inner West Council area: filming and photography permits",
    kind="jurisdiction", scope="jurisdiction", country="AU", region="New South Wales",
    boundary=IWC, threshold=0.001,
    rules={"recording": "restricted", "drones": "restricted"},
    summary="A Council permit is needed to film or take still photographs on or affecting Council-owned property, or in open spaces and outdoor areas such as footpaths, roads and parks in the Inner West Council area. Applications must be lodged at least 7 working days ahead. Low-key 'No Impact' filming may not need approval if it meets set criteria: six people or fewer, no sets, daylight in open space, no blocked pedestrians and no drones. All drone filming must follow CASA rules. Taking off or landing on Council land needs pilot accreditation, $20 million public liability insurance, a flight-path map and a marked 30 m buffer zone, submitted with the application. This is about productions and commercial shoots. Smart glasses are not stated.",
    date="2026-11-17", status="in_force",
    source="https://www.innerwest.nsw.gov.au/venues-hire/filming-and-photography",
    publisher="Inner West Council")

add(name="Inner West Council parks: drones and model aircraft",
    kind="park", scope="jurisdiction", country="AU", region="New South Wales",
    boundary=IWC, threshold=0.001,
    rules={"drones": "restricted"},
    summary="Inner West Council's Events in Parks Policy lists flying drones or model aircraft, and filming, among the activities that need Council approval and may not be done as casual use of Council parks, reserves and sporting grounds. CASA rules also apply. The policy does not cover the State-managed Callan Park and Ballast Point Park. Smart glasses and personal photography are not stated.",
    date="2018-11-27", status="in_force",
    lifecycle_note="The policy was adopted on 27 November 2018 (next review date listed as November 2020) and is still published on Council's website.",
    source="https://www.innerwest.nsw.gov.au/sites/default/files/2026-01/Events%20in%20parks%20policy_1.pdf",
    publisher="Inner West Council")
