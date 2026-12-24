"""Phase 39 (2026-12-24): official delivery-robot law additions and Tier 2 hardware-city sprint.
28 officially sourced new entries (plus live official statute refreshes for Washington, D.C. and North Carolina):
- Official delivery-robot and AMR rules (4): Singapore LTA (Active Mobility Act / RTA exemption for autonomous mobile
  robots on public paths), City of Coral Gables Ordinance No. 2026-18 (City Code Ch. 74 Art. X, Personal Delivery
  Devices and Mobile Carriers), City of Foster City (autonomous delivery robots / PDD pilot program), and City of
  Austin Resolution No. 20170810-012 (Personal Delivery robotic Devices pilot authorization).
- Austin, TX (6): City of Austin Film Production City Permits, CapMetro Media Safety Guidelines, University of Texas
  at Austin (EHS Unmanned Aerial Vehicles and campus filming), Texas State Capitol / State Preservation Board Drone
  Policy (revised 11/2026), Texas State Capitol / State Preservation Board Production Policy, and Q2 Stadium
  (Austin FC cameras, recording, and drones).
- Miami, FL (3): Kaseya Center (cameras, recording devices, and drones), Florida International University (Interim
  Policy #500.001 Unmanned Aircraft Systems/Drones), and Vizcaya Museum and Gardens (photography and filming permits).
- Phoenix, AZ (3): Phoenix Sky Harbor International Airport (drones), Arizona State University (Unmanned Aircraft
  Systems policy), and Phoenix Zoo (personal vs commercial photography and video).
- Dallas-Fort Worth, TX (7): Dallas Fort Worth International Airport (filming and photography permits), Dallas Area
  Rapid Transit / DART (commercial photography and filming), University of Texas at Dallas (UTDPP1128 Unmanned
  Aircraft Systems Policy), Southern Methodist University (drone safety rules), American Airlines Center (cameras
  and recording devices), Perot Museum of Nature and Science (cameras, tripods, drones, and selfie sticks), and
  Fort Worth Zoo (photography and video policy).
- Houston, TX (1): University of Houston System (SAM 01.F.02 Unmanned Aircraft Systems policy).
- Singapore (1): National University of Singapore (campus filming and photography policy).
- Los Angeles, CA (3): Intuit Dome (camera and video policy), Griffith Observatory and Griffith Park (photography
  and no-drone-flights rule), and Los Angeles County Department of Parks and Recreation (drones in County parks).
Every URL was fetched live and verified on 2026-12-24. Summaries say only what the official source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-24")
    E.append(kw)

# --- Official delivery-robot and AMR queue (4 entries) ---

add(
    name="Singapore Land Transport Authority (LTA): autonomous mobile robots on public paths",
    id="singapore-lta-autonomous-mobile-robots-public-paths",
    kind="jurisdiction", scope="jurisdiction", country="SG", region="Singapore",
    geo="Singapore", lat=1.35208, lng=103.81984, precision="representative_point",
    rules={"robots": "restricted"},
    summary=("Under Singapore's Active Mobility Act (AMA) and Section 5A of the Road Traffic Act (RTA), agencies and "
             "organisations that wish to deploy autonomous mobile robots (AMRs) or autonomous vehicles on public paths "
             "for events, trials, or permanently must seek prior approval from the Ministry of Transport (MOT) and the "
             "Land Transport Authority (LTA) and obtain a corresponding exemption from the Minister for Transport via "
             "an LTA exemption request."),
    date="2018-05-01", status="in_force",
    lifecycle_note=("Official text (Land Transport Authority Singapore, Exemption Request for Active Mobility Devices, "
                    "read 2026-12-24): 'Agencies/organisations who wish to use AM devices and/or motor vehicles that do "
                    "not comply with AM rules and/or RTA rules for events/trials; or permanently, are required to seek "
                    "prior approval from MOT/LTA and the corresponding exemption from the Minister for Transport via an "
                    "exemption request. This also includes the deployment of autonomous mobile robots or autonomous "
                    "vehicles on public paths.'"),
    source="https://www.lta.gov.sg/content/ltagov/en/industry_innovations/industry_matters/regulations_licensing/active_mobility/exemption_request_for_active_mobility_devices.html",
    publisher="Land Transport Authority (Singapore)",
    source_type="official",
)

add(
    name="City of Coral Gables (Florida): personal delivery devices and mobile carriers (Ordinance No. 2026-18)",
    id="coral-gables-personal-delivery-devices-ordinance-2026-18",
    kind="local_government", scope="jurisdiction", country="US", region="Florida",
    geo="Coral Gables, Florida, United States", lat=25.72149, lng=-80.26838, precision="representative_point",
    rules={"robots": "restricted"},
    summary=("Coral Gables Ordinance No. 2026-18 (passed and adopted June 2, 2026) amends Chapter 74 of the City Code "
             "to create Article X (Personal Delivery Devices and Mobile Carriers, sections 74-392 onward), consistent "
             "with Section 316.2071, Florida Statutes. The ordinance incorporates ADA sidewalk accessibility requirements "
             "and imposes local safety and operational rules for personal delivery devices and mobile carriers, "
             "including enhanced visibility measures, active monitoring, sufficient insurance coverage, and operator "
             "documentation."),
    date="2026-06-02", status="in_force",
    lifecycle_note=("Official ordinance (City of Coral Gables Ordinance No. 2026-18, adopted 2026-06-02, read 2026-12-24): "
                    "'amending Chapter 74, Traffic and Vehicles, to create Article X - Personal Delivery Devices and "
                    "Mobile Carriers to impose certain safety and operational requirements for personal delivery devices "
                    "and mobile carriers consistent with state law'."),
    source="https://coralgables.legistar1.com/coralgables/attachments/92f75492-c473-4c98-8da4-4e17e68402c8.pdf",
    publisher="City of Coral Gables, Florida",
    source_type="official",
)

add(
    name="City of Foster City (California): autonomous delivery robots (Personal Delivery Devices) pilot",
    id="foster-city-autonomous-delivery-robots-pilot",
    kind="local_government", scope="jurisdiction", country="US", region="California",
    geo="Foster City, California, United States", lat=37.55855, lng=-122.27108, precision="representative_point",
    rules={"robots": "restricted"},
    summary=("The City of Foster City approved a pilot program permitting autonomous delivery robots (Personal Delivery "
             "Devices) operated by Starship Technologies, Inc. on City sidewalks and streets to deliver goods such as "
             "restaurant meals and groceries. Under the City's published pilot parameters, devices weigh 20 kg (45 lbs) "
             "empty, carry up to 10 kg, operate primarily on sidewalks, and are initially speed-limited to 4 mph (6 km/h)."),
    date=None, status="in_force",
    lifecycle_note=("Official text (City of Foster City, Sustainable Foster City - Autonomous Robots, read 2026-12-24): "
                    "'The City of Foster City approved a pilot program to allow the use of autonomous robots, also known "
                    "as Personal Delivery Devices (PDD). The City will permit Starship Technologies, Inc. to use their "
                    "robots on City sidewalks and streets'."),
    source="https://sustainable.fostercity.org/autonomous-robots/",
    publisher="City of Foster City, California",
    source_type="official",
)

add(
    name="City of Austin (Texas): Personal Delivery robotic Devices pilot program (Resolution No. 20170810-012)",
    id="austin-personal-delivery-devices-pilot-resolution-20170810-012",
    kind="local_government", scope="jurisdiction", country="US", region="Texas",
    geo="Austin, Texas, United States", lat=30.26715, lng=-97.74306, precision="representative_point",
    rules={"robots": "restricted"},
    summary=("City of Austin Resolution No. 20170810-012 authorizes a pilot program for electric-powered Personal "
             "Delivery robotic Devices (PDDs) on City sidewalks, pedestrian ways, and crosswalks. The resolution "
             "authorizes the City Traffic Engineer (Director of the Austin Transportation Department) to evaluate "
             "unsolicited operator proposals and City-led requests for interest for pilot deployments. Texas state "
             "personal delivery device statutes also apply statewide."),
    date="2017-08-10", status="in_force",
    lifecycle_note=("Official text (City of Austin Resolution No. 20170810-012, read 2026-12-24): 'this action "
                    "authorizes a pilot program for use of electric powered Personal Delivery robotic Devices (PDD) on "
                    "City sidewalks, pedestrian ways and crosswalks'."),
    source="https://services.austintexas.gov/edims/document.cfm?id=282589",
    publisher="City of Austin, Texas",
    source_type="official",
)

# --- Austin, TX (6 entries) ---

add(
    name="City of Austin: film production and City property filming permits",
    id="city-of-austin-film-production-city-permits",
    kind="local_government", scope="jurisdiction", country="US", region="Texas",
    geo="Austin City Hall, Austin, Texas, United States", lat=30.26498, lng=-97.74660, precision="representative_point",
    rules={"recording": "restricted"},
    summary=("The City of Austin's Office of Arts, Culture, Music and Entertainment directs commercial film productions "
             "on City streets and public rights-of-way to obtain permits through Austin Transportation and Public Works' "
             "Office of Special Events (tpwfilmpermits@austintexas.gov), and directs filming at City parks to obtain "
             "permitting through Austin Parks and Recreation."),
    date=None, status="in_force",
    lifecycle_note=("Official text (City of Austin, Filming in Austin - City Permits, read 2026-12-24): 'To learn more, "
                    "visit the Austin Transportation and Public Works Office of Special Events page or contact "
                    "tpwfilmpermits@austintexas.gov. To film at City parks, permitting inquiries must be made through "
                    "Austin Parks and Recreation.'"),
    source="https://www.austintexas.gov/department/film-production-austin-city-permits",
    publisher="City of Austin, Texas",
    source_type="official",
)

add(
    name="CapMetro (Austin): rail right-of-way photography and videotaping safety rules",
    id="capmetro-austin-rail-media-photography-safety-guidelines",
    kind="transit", scope="venue", country="US", region="Texas",
    geo="Downtown Station, Austin, Texas, United States", lat=30.26485, lng=-97.73851, precision="landmark",
    rules={"recording": "restricted"},
    summary=("Capital Metropolitan Transportation Authority (CapMetro) media safety guidelines state that standing on "
             "or near railroad tracks while reporting, photographing, or videotaping is illegal and dangerous. The "
             "CapMetro rail right-of-way extends 25 feet on each side of the tracks from downtown Austin to the Gracy "
             "Farms crossing, and 50 feet on either side of the tracks from north of Gracy Farms to Leander."),
    date=None, status="in_force",
    lifecycle_note=("Official text (CapMetro, Media Safety Guidelines, read 2026-12-24): 'You should never stand on or "
                    "near the tracks while reporting, photographing or videotaping. It is illegal and very dangerous.'"),
    source="https://www.capmetro.org/mediasafety",
    publisher="Capital Metropolitan Transportation Authority (CapMetro)",
    source_type="official",
)

add(
    name="University of Texas at Austin (UT Austin): Unmanned Aerial Vehicles and campus filming policy",
    id="university-of-texas-at-austin-uav-and-filming-policy",
    kind="university", scope="venue", country="US", region="Texas",
    geo="University of Texas at Austin, Austin, Texas, United States", lat=30.28492, lng=-97.73406, precision="landmark",
    rules={"drones": "restricted", "recording": "restricted"},
    summary=("Under UT Austin's Handbook of Operating Procedures (HOP 8-1070, Unmanned Aerial Vehicles) administered "
             "by Environmental Health and Safety, drone operations require prior flight request approval; non-UT "
             "personnel, contractors, and vendors must also submit a drone agreement and required insurance "
             "documentation. Filming and photography on UT property require approval through University Marketing and "
             "Communications, with non-UT affiliate requests due at least six weeks in advance."),
    date=None, status="in_force",
    lifecycle_note=("Official text (UT Austin Environmental Health and Safety, Unmanned Aerial Vehicles, read "
                    "2026-12-24): 'Non-UT personnel, contractors and vendors in addition to a flight request are "
                    "required to: Submit a drone agreement, Provide required insurance documentation. Filming and "
                    "photography on UT property require approval through University Marketing and Communications.'"),
    source="https://ehs.utexas.edu/working-safely/equipment-safety/unmanned-aerial-vehicles",
    publisher="University of Texas at Austin",
    source_type="official",
)

add(
    name="Texas State Capitol Grounds (State Preservation Board): Drone Policy",
    id="texas-state-capitol-grounds-spb-drone-policy",
    kind="government", scope="venue", country="US", region="Texas",
    geo="Texas State Capitol, Austin, Texas, United States", lat=30.27467, lng=-97.74035, precision="landmark",
    rules={"drones": "prohibited"},
    summary=("Under the Texas State Preservation Board (SPB) Drone Policy (revised November 2026), launching, landing, "
             "or operating any unmanned aircraft from or on lands within the boundaries of the State Capitol grounds "
             "is prohibited, except for emergency law enforcement and fire response, health/safety or environmental "
             "emergency response, national defense, or activities necessary for the care of the grounds or of "
             "significant historic or public interest with advance written approval from the Executive Director."),
    date="2026-11", status="in_force",
    lifecycle_note=("Official text (Texas State Preservation Board, Drone Policy, revised 11/2026, read 2026-12-24): "
                    "'Launching, landing, or operating any unmanned aircraft from or on lands within the boundaries of "
                    "the State Capitol grounds is prohibited by the State Preservation Board (SPB) except for the "
                    "limited uses listed below'."),
    source="https://tspb.texas.gov/spb/policies/doc/Drone_Policy.pdf",
    publisher="Texas State Preservation Board",
    source_type="official",
)

add(
    name="Texas State Capitol (State Preservation Board): commercial filming and production policy",
    id="texas-state-capitol-spb-production-policy",
    kind="government", scope="venue", country="US", region="Texas",
    geo="Texas State Capitol, Austin, Texas, United States", lat=30.27467, lng=-97.74035, precision="landmark",
    rules={"recording": "restricted"},
    summary=("The Texas State Preservation Board Production Policy (revised June 2024) requires prior approval and "
             "authorization to film for commercial productions at State Preservation Board managed Capitol facilities "
             "and grounds, with scheduling, security, and site-visit requirements. The policy explicitly notes that "
             "it does not apply to news-gathering by the press."),
    date="2024-06", status="in_force",
    lifecycle_note=("Official text (Texas State Preservation Board, Production Policy, revised 06/2024, read "
                    "2026-12-24): 'This production policy does not apply to news-gathering by the press.' Covers "
                    "approval, scheduling, use of SPB managed facilities, security, and authorization to film."),
    source="https://tspb.texas.gov/plan/events/forms/productionpolicy.html",
    publisher="Texas State Preservation Board",
    source_type="official",
)

add(
    name="Q2 Stadium (Austin FC): cameras, commercial recording and drones policy",
    id="q2-stadium-austin-cameras-and-drones-policy",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="Q2 Stadium, Austin, Texas, United States", lat=30.38770, lng=-97.71950, precision="landmark",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Q2 Stadium's A-Z Guide states that photos and videos taken at any Q2 Stadium event may never be used "
             "for commercial purposes without written approval from Austin FC. Prohibited items include cameras with "
             "professional or removable lenses, camera cases, monopods, tripods, selfie sticks, and drones."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Austin FC, Q2 Stadium A-Z Guide, read 2026-12-24): 'Photos and/or videos taken at "
                    "any Q2 Stadium event should never be used for commercial purposes unless granted written approval "
                    "by Austin FC. The following items are prohibited: Cameras with professional and/or removable "
                    "lenses... Monopods and tripods, Selfie sticks, Drones'."),
    source="https://www.austinfc.com/stadium/az-guide",
    publisher="Austin FC / Q2 Stadium",
    source_type="official",
)

# --- Miami, FL (3 entries) ---

add(
    name="Kaseya Center (Miami): cameras, recording devices and drones prohibition",
    id="kaseya-center-miami-cameras-recording-and-drones",
    kind="stadium", scope="venue", country="US", region="Florida",
    geo="Kaseya Center, Miami, Florida, United States", lat=25.78140, lng=-80.18700, precision="landmark",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("Kaseya Center's Guest Services FAQs prohibit guests from entering with cameras with an extended lens "
             "larger than 6 inches, recording devices, tripods, professional camera auxiliary lenses, drones, "
             "selfie sticks, computers, and laptops."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Kaseya Center, Guest Services FAQs, read 2026-12-24): 'Prohibited items include: "
                    "Cameras with an extended lens larger than 6 inches, Recording devices, tripods, and professional "
                    "camera auxiliary lenses... Drones, Selfie Sticks'."),
    source="https://www.kaseyacenter.com/guest-services/faqs",
    publisher="Kaseya Center (Miami)",
    source_type="official",
)

add(
    name="Florida International University (FIU): Unmanned Aircraft Systems and drones policy (#500.001)",
    id="florida-international-university-fiu-uas-drone-policy",
    kind="university", scope="venue", country="US", region="Florida",
    geo="Florida International University, Miami, Florida, United States", lat=25.75620, lng=-80.37550, precision="landmark",
    rules={"drones": "restricted"},
    summary=("Florida International University Interim Policy #500.001 (effective February 20, 2025), overseen by the "
             "FIU Drone Assessment Team, strictly prohibits operating a UAS or drone on University property, or "
             "acquiring or using a UAS for University business, without prior written authorization from the "
             "University. Invitees must submit an Application for Authorization signed by the sponsoring University "
             "department."),
    date="2025-02-20", status="in_force",
    lifecycle_note=("Official text (Florida International University, Interim Policy #500.001, effective 2025-02-20, "
                    "read 2026-12-24): operation of a UAS/Drone on University property 'is strictly prohibited without "
                    "prior written authorization by the University'."),
    source="https://policies.fiu.edu/files/948.pdf",
    publisher="Florida International University",
    source_type="official",
)

add(
    name="Vizcaya Museum and Gardens (Miami): photography and filming permits",
    id="vizcaya-museum-and-gardens-miami-photography-and-filming",
    kind="museum", scope="venue", country="US", region="Florida",
    geo="Vizcaya Museum and Gardens, Miami, Florida, United States", lat=25.74439, lng=-80.21049, precision="landmark",
    rules={"recording": "restricted"},
    summary=("Vizcaya Museum and Gardens requires a paid photography or filming permit (Daytime Photo Permit, "
             "Commercial Still Photography, or Movie, Television and Video Filming Permit) whenever visitors meet "
             "two or more listed criteria, such as visiting to use Vizcaya as a photo backdrop, bringing a designated "
             "amateur or professional photographer, bringing photography equipment (lights, reflectors, camera lenses, "
             "tripods), bringing props/makeup, changing outfits, or wearing special-occasion attire. Holiday blackout "
             "dates apply when photo permits are not issued."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Vizcaya Museum and Gardens, Photography and Filming at Vizcaya, read 2026-12-24): "
                    "'A photography permit is required if visitors meet 2 of the following conditions: Intent... A "
                    "photographer... Photography equipment & accessories: Lights, reflectors, camera lenses, tripods.'"),
    source="https://vizcaya.org/plan-your-visit/photography-and-filming/",
    publisher="Vizcaya Museum and Gardens",
    source_type="official",
)

# --- Phoenix, AZ (3 entries) ---

add(
    name="Phoenix Sky Harbor International Airport (PHX): drone and UAS guidance",
    id="phoenix-sky-harbor-airport-phx-drones",
    kind="airport", scope="venue", country="US", region="Arizona",
    geo="Phoenix Sky Harbor International Airport, Phoenix, Arizona, United States", lat=33.43428, lng=-112.01158, precision="landmark",
    rules={"drones": "restricted"},
    summary=("The City of Phoenix Aviation Department's drones page for Phoenix Sky Harbor International Airport "
             "(PHX), Goodyear Airport, and Deer Valley Airport states that drone operators are responsible for "
             "abiding by Federal Aviation Administration (FAA) rules for recreational fliers and commercial or "
             "institutional operators in airport-controlled airspace."),
    date=None, status="in_force",
    lifecycle_note=("Official text (City of Phoenix Aviation Department, Drones, read 2026-12-24): 'When you fly a "
                    "drone in the United States, it is your responsibility to understand and abide by the rules' under "
                    "FAA recreational and commercial operator requirements."),
    source="https://www.skyharbor.com/airport-business/phx-information/drones/",
    publisher="City of Phoenix Aviation Department",
    source_type="official",
)

add(
    name="Arizona State University (ASU): Unmanned Aircraft Systems (drones) policy",
    id="arizona-state-university-asu-uas-policy",
    kind="university", scope="venue", country="US", region="Arizona",
    geo="Arizona State University, Tempe, Arizona, United States", lat=33.42424, lng=-111.92805, precision="landmark",
    rules={"drones": "restricted"},
    summary=("Arizona State University's Unmanned Aircraft Systems policy applies to all ASU students, faculty, staff, "
             "and guests operating a UAS, drone, or model aircraft on or above university property, third-party "
             "contractors hired by ASU units, and university personnel operating a UAS anywhere as part of university "
             "employment, activities, or special events. Operators must submit an access request for prior approval."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Arizona State University, Unmanned Aircraft Systems, read 2026-12-24): 'The "
                    "Unmanned Aircraft Systems policy applies to all Arizona State University students, faculty, staff "
                    "and guests who plan to operate a UAS or drone. This includes... Any person operating a UAS on or "
                    "above university property.'"),
    source="https://cfo.asu.edu/unmanned-aircraft-systems",
    publisher="Arizona State University",
    source_type="official",
)

add(
    name="Phoenix Zoo: personal vs commercial photography and video policy",
    id="phoenix-zoo-photography-and-video-policy",
    kind="venue", scope="venue", country="US", region="Arizona",
    geo="Phoenix Zoo, Phoenix, Arizona, United States", lat=33.45050, lng=-111.94720, precision="landmark",
    rules={"recording": "restricted"},
    summary=("The Phoenix Zoo encourages guests to take still photographs and video free of charge for personal, "
             "non-commercial purposes from designated guest viewing areas. Commercial use is not covered under "
             "general admission, and the Phoenix Zoo reserves the right to withhold or withdraw consent to photograph, "
             "record video, or reproduce images."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Phoenix Zoo, Know Before You Go, read 2026-12-24): 'All images and videos taken by "
                    "guests and patrons are allowed free of charge so long as the images are used for personal, "
                    "non-commercial purposes.'"),
    source="https://www.phoenixzoo.org/visit/know-before-you-go/",
    publisher="Phoenix Zoo",
    source_type="official",
)

# --- Dallas-Fort Worth, TX (7 entries) ---

add(
    name="Dallas Fort Worth International Airport (DFW): filming and photography permit policy",
    id="dfw-international-airport-filming-and-photography-permit",
    kind="airport", scope="venue", country="US", region="Texas",
    geo="Dallas Fort Worth International Airport, Texas, United States", lat=32.89981, lng=-97.04034, precision="landmark",
    rules={"recording": "restricted"},
    summary=("DFW International Airport's Still and Motion Picture Filming Policy requires a permit from DFW Airport's "
             "Communications and Marketing Department for any still or motion photography on Airport property for "
             "commercial use, public exhibition, publication, or display, or for production of any motion picture, "
             "television program, or commercial advertisement."),
    date=None, status="in_force",
    lifecycle_note=("Official text (DFW International Airport, Filming/Photography Permit, read 2026-12-24): 'A permit "
                    "is needed for any still and motion photography for commercial use or public exhibition, "
                    "publication, or display, or production of any motion picture, television program or commercial "
                    "advertisement on Airport property.'"),
    source="https://www.dfwairport.com/dfwnewsroom/filmingphotography-permit/",
    publisher="Dallas Fort Worth International Airport",
    source_type="official",
)

add(
    name="Dallas Area Rapid Transit (DART): commercial photography and filming policy",
    id="dart-dallas-commercial-photography-and-filming-policy",
    kind="transit", scope="venue", country="US", region="Texas",
    geo="DART Headquarters, Dallas, Texas, United States", lat=32.78118, lng=-96.80183, precision="landmark",
    rules={"recording": "restricted"},
    summary=("Dallas Area Rapid Transit (DART) allows transit passengers to take hand-held still photographs or films "
             "for their own personal enjoyment and use while following all other rules, but requires obtaining a "
             "permit from the DART communications office before taking pictures, videos, or creating artwork on the "
             "DART system for any commercial use."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Dallas Area Rapid Transit, Commercial Photography and Filming on the DART System, "
                    "read 2026-12-24): 'transit passengers are permitted to take hand-held still photographs or films "
                    "for their own enjoyment and use. However, obtaining a permit from the DART communications office "
                    "is necessary before taking pictures, videos, or creating artwork for any commercial use.'"),
    source="https://www.dart.org/about/doing-business/commercial-photography-and-filming-on-the-dart-system",
    publisher="Dallas Area Rapid Transit (DART)",
    source_type="official",
)

add(
    name="University of Texas at Dallas (UTD): Unmanned Aircraft Systems Policy (UTDPP1128)",
    id="ut-dallas-utdpp1128-unmanned-aircraft-systems-policy",
    kind="university", scope="venue", country="US", region="Texas",
    geo="University of Texas at Dallas, Richardson, Texas, United States", lat=32.98576, lng=-96.75010, precision="landmark",
    rules={"drones": "prohibited"},
    summary=("Under University of Texas at Dallas Policy UTDPP1128, UTD prohibits the use of Unmanned Aerial Vehicles "
             "(UAVs) on University property and off campus when conducting university-sponsored activities, except as "
             "required by law or pursuant to UTD's formal authorization process. Any approved UAV operation must "
             "comply with all FAA regulations."),
    date=None, status="in_force",
    lifecycle_note=("Official text (University of Texas at Dallas, UTDPP1128 Unmanned Aircraft Systems Policy, read "
                    "2026-12-24): 'UTD prohibits the use of UAV on University property and off campus when conducting "
                    "university-sponsored activities, except as required by law or pursuant to the authorization "
                    "process provided by this policy.'"),
    source="https://policy.utdallas.edu/utdpp1128",
    publisher="University of Texas at Dallas",
    source_type="official",
)

add(
    name="Southern Methodist University (SMU): campus drone safety rules",
    id="smu-dallas-drone-basic-safety-rules",
    kind="university", scope="venue", country="US", region="Texas",
    geo="Southern Methodist University, Dallas, Texas, United States", lat=32.84122, lng=-96.78452, precision="landmark",
    rules={"drones": "restricted"},
    summary=("Southern Methodist University's Risk Management Unmanned Aerial System Program requires campus drone "
             "operations to follow basic safety rules including maintaining visual line of sight, operating only "
             "during daylight hours, and not flying in inclement weather, alongside applicable FAA and university "
             "requirements."),
    date=None, status="in_force",
    lifecycle_note=("Official text (SMU Risk Management, Drone Basic Safety Rules, read 2026-12-24): 'The drone shall "
                    "be within line of sight of the operator. The drone will only be operated in daylight hours. The "
                    "drone will not be flown in inclement weather.'"),
    source="https://www.smu.edu/businessfinance/risk-management/environmental-health-safety/campus-safety/unmanned-aerial-system-program---drones/drone-basic-safety-rules",
    publisher="Southern Methodist University",
    source_type="official",
)

add(
    name="American Airlines Center (Dallas): cameras and recording devices policy",
    id="american-airlines-center-dallas-cameras-and-recording",
    kind="stadium", scope="venue", country="US", region="Texas",
    geo="American Airlines Center, Dallas, Texas, United States", lat=32.79051, lng=-96.81036, precision="landmark",
    rules={"recording": "restricted"},
    summary=("American Airlines Center's Arena Policies allow non-professional, non-flash still photography at most "
             "events (cell phones or cameras without interchangeable or telephoto lenses), though events may prohibit "
             "cameras of any type at artist or team request. Video cameras, iPads, selfie sticks, audio recording "
             "devices, monopods, tripods, GoPros, and cameras with telephoto or interchangeable lenses are never "
             "permitted inside, and video recording on any device and flash photography are prohibited at all times."),
    date=None, status="in_force",
    lifecycle_note=("Official text (American Airlines Center, Arena Policies, read 2026-12-24): 'Video cameras, iPads, "
                    "selfie sticks, audio recording devices, monopods, tripods, Go-Pros, and cameras with telephoto or "
                    "interchangeable lenses (professional photography equipment) are not permitted inside at any time. "
                    "Video recording on any device and/or flash photography is prohibited at all times.'"),
    source="https://www.americanairlinescenter.com/arena-policies",
    publisher="American Airlines Center",
    source_type="official",
)

add(
    name="Perot Museum of Nature and Science (Dallas): cameras, tripods and drones policy",
    id="perot-museum-dallas-cameras-and-drones-policy",
    kind="museum", scope="venue", country="US", region="Texas",
    geo="Perot Museum of Nature and Science, Dallas, Texas, United States", lat=32.78687, lng=-96.80673, precision="landmark",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Perot Museum of Nature and Science permits handheld cameras inside the museum, but prohibits "
             "extension devices including lights, tripods, monopods, drones, and selfie sticks."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Perot Museum of Nature and Science, Visit, read 2026-12-24): 'Cameras (Extension "
                    "devices, such as lights, tripods, monopods, drones and selfie sticks, are not allowed)'."),
    source="https://www.perotmuseum.org/visit/",
    publisher="Perot Museum of Nature and Science",
    source_type="official",
)

add(
    name="Fort Worth Zoo: commercial photography and video restriction",
    id="fort-worth-zoo-photography-and-video-policy",
    kind="venue", scope="venue", country="US", region="Texas",
    geo="Fort Worth Zoo, Fort Worth, Texas, United States", lat=32.72191, lng=-97.35638, precision="landmark",
    rules={"recording": "restricted"},
    summary=("Under the Fort Worth Zoo's visitor photography and video policy, visitors agree not to commercially use "
             "any photography or reproduction in any form taken during visits to the Fort Worth Zoo."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Fort Worth Zoo, Plan a Visit, read 2026-12-24): 'Visitor agrees not to commercially "
                    "use any photography or reproduction in any form taken during any visits to the Fort Worth Zoo'."),
    source="https://www.fortworthzoo.org/plan-a-visit",
    publisher="Fort Worth Zoo",
    source_type="official",
)

# --- Houston, TX (1 entry) ---

add(
    name="University of Houston System: Unmanned Aircraft Systems (drones) policy (SAM 01.F.02)",
    id="university-of-houston-system-uas-drone-policy",
    kind="university", scope="venue", country="US", region="Texas",
    geo="University of Houston, Houston, Texas, United States", lat=29.71995, lng=-95.34223, precision="landmark",
    rules={"drones": "restricted"},
    summary=("Under University of Houston System Administrative Memorandum SAM 01.F.02, any individual seeking to "
             "operate a drone on University of Houston System property, at a System-sponsored event or activity, or "
             "using a drone acquired with System resources must obtain advance approval and comply with all FAA "
             "regulations, federal, state, and local laws, and University policies."),
    date=None, status="in_force",
    lifecycle_note=("Official text (University of Houston Police Department, Unmanned Aircraft Systems, read "
                    "2026-12-24): 'Any individual seeking to operate a drone on a University of Houston System property, "
                    "at a System-sponsored event or activity, or using a drone acquired with System resources must "
                    "obtain advance approval in accordance with SAM 01.F.02.'"),
    source="https://www.uh.edu/police/community-services/drones/",
    publisher="University of Houston",
    source_type="official",
)

# --- Singapore (1 entry) ---

add(
    name="National University of Singapore (NUS): campus filming and photography approval policy",
    id="national-university-of-singapore-nus-filming-and-photography",
    kind="university", scope="venue", country="SG", region="Singapore",
    geo="National University of Singapore, Singapore", lat=1.29664, lng=103.77639, precision="landmark",
    rules={"recording": "restricted"},
    summary=("All news, digital-platform, and commercial-related filming and still photography on National University "
             "of Singapore (NUS) campuses is subject to prior approval from the NUS Office of University "
             "Communications via a written Filming Request form detailing the proposed project."),
    date=None, status="in_force",
    lifecycle_note=("Official text (National University of Singapore, Filming and Photography on NUS Campuses, read "
                    "2026-12-24): 'All news, digital platforms and commercial-related filming and photography on our "
                    "campuses is subject to the approval of the NUS Office of University Communications.'"),
    source="https://news.nus.edu.sg/filming-and-photography-on-nus-campuses",
    publisher="National University of Singapore",
    source_type="official",
)

# --- Los Angeles, CA (3 entries) ---

add(
    name="Intuit Dome (Inglewood / Los Angeles): camera and video policy",
    id="intuit-dome-inglewood-camera-and-video-policy",
    kind="stadium", scope="venue", country="US", region="California",
    geo="Intuit Dome, Inglewood, California, United States", lat=33.94490, lng=-118.34260, precision="landmark",
    rules={"recording": "restricted"},
    summary=("Intuit Dome's A-Z Guide prohibits professional cameras with interchangeable lenses, GoPros, monopods, "
             "tripods, selfie sticks, and interchangeable flash equipment inside the arena."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Intuit Dome, A-Z Guide, read 2026-12-24): 'Professional cameras with "
                    "interchangeable lenses will not be permitted, nor will GoPros, monopods, tripods, selfie sticks "
                    "or interchangeable flash.'"),
    source="https://intuitdome.com/plan-your-visit/a-z-guide",
    publisher="Intuit Dome",
    source_type="official",
)

add(
    name="Griffith Observatory and Griffith Park (Los Angeles): photography and no-drone-flights rule",
    id="griffith-observatory-los-angeles-photography-and-drones",
    kind="park", scope="venue", country="US", region="California",
    geo="Griffith Observatory, Los Angeles, California, United States", lat=34.11843, lng=-118.30039, precision="landmark",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary=("Griffith Observatory allows photography for personal use inside and outside the building (including by "
             "professional photographers for personal use), and notes that flying a drone is prohibited in all City "
             "of Los Angeles parks, including throughout Griffith Park and at Griffith Observatory."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Griffith Observatory, Visit, read 2026-12-24): 'The Observatory allows photography "
                    "for personal use inside and outside the building... No Drone Flights: Flying a drone is prohibited "
                    "in all City parks, including in Griffith Park and at the Observatory.'"),
    source="https://griffithobservatory.org/visit/",
    publisher="Griffith Observatory / City of Los Angeles",
    source_type="official",
)

add(
    name="Los Angeles County Department of Parks and Recreation: drone prohibition in County parks",
    id="los-angeles-county-parks-drones-prohibited",
    kind="park", scope="jurisdiction", country="US", region="California",
    geo="Los Angeles County, California, United States", lat=34.05223, lng=-118.24368, precision="representative_point",
    rules={"drones": "restricted"},
    summary=("The Los Angeles County Department of Parks and Recreation treats drones under the County's policy on "
             "powered model vehicles (Los Angeles County Code sections 17.04.630, 17.12.425, and 12.08.290), "
             "prohibiting general drone flights across County parks while designating two specific locations where "
             "drones may be flown: Santa Fe Dam State Recreation Area and Whittier Narrows Community Regional Park."),
    date=None, status="in_force",
    lifecycle_note=("Official text (LA County Department of Parks and Recreation, FAQs, read 2026-12-24): 'The "
                    "Department policy on drones is the same as the County policy on traditional powered model "
                    "vehicles... referenced in County Code sections 17.04.630, 17.12.425, and 12.08.290. There are, "
                    "however, two designated locations to fly drones located at Santa Fe Dam State Recreation Area "
                    "and Whittier Narrows Community Regional Park.'"),
    source="https://parks.lacounty.gov/frequently-asked-questions/",
    publisher="Los Angeles County Department of Parks and Recreation",
    source_type="official",
)
