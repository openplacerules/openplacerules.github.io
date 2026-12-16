"""Phase 32 (2026-12-16): sidewalk delivery-robot rules for cities and countries where Serve Robotics and Starship Technologies
operate, for the delivery-robot outreach pack. Chicago's personal delivery device pilot (Emerging Business Permit; pilot rules
self-repeal on 31 May 2027, Journal of the Proceedings 21 May 2025); Alexandria, Virginia (city page: state law governs, robots
will not operate on King Street or in certain areas of Old Town); Finland's national rules for delivery robots (Traficom);
Estonia's national rules for self-driving delivery robots (Road Traffic Act, 6 km/h); Barnsley delivery-robot trials permitted by
the council (FOI response); and the proposed Miami-Dade County delivery-device ordinance (agenda item 7(C), 17 Nov 2026, not
adopted in the agenda text). Each read from its official source on 2026-12-16. Summaries say only what the source says. No sourced
rule found is not permission: entries leave out any activity the source does not mention."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-16")
    E.append(kw)

# ---------------- Chicago ----------------
add(
    name="Chicago sidewalks personal delivery device pilot",
    id="chicago-sidewalks-personal-delivery-device-pilot",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Illinois",
    boundary="Chicago, Illinois, United States", threshold=0.005,
    rules={"robots": "restricted"},
    summary=(
        "Chicago's personal delivery device (PDD) pilot lets delivery robots operate on sidewalks and crosswalks only under an "
        "Emerging Business Permit from the Department of Business Affairs and Consumer Protection, in zones set by the permit rules "
        "(ordinance O2022-2365, passed 21 Sep 2022). Ordinance O2025-0016747 (passed and signed 21 May 2025) let the Commissioner renew "
        "the Emerging Business Permit issued to Cyan Robotics, Inc. on 18 Nov 2024 for an additional two years, and changed the date "
        "on which the pilot's PDD provisions (Sections 2 and 3 of O2022-2365) self-repeal from 31 May 2025 to 31 May 2027. It also "
        "lets the Commissioner set standards for commercial advertising on personal delivery devices, and sets fines of not less than "
        "$500 and not more than $10,000 for each violation, with each day a separate offence; a device may be impounded from the public way."
    ),
    date="2025-05-21", status="in_force_temporary", temporary=True, expires="2027-05-31",
    lifecycle_note=(
        "Official text (Journal of the Proceedings of the City Council of Chicago, 21 May 2025, Vol. II, O2025-0016747, read 2026-12-16): "
        "\"the Commissioner of Business Affairs and Consumer Protection is authorized to renew the emerging business permit issued to Cyan "
        "Robotics, Inc. on November 18, 2024, to operate a personal delivery device ... for an additional two years.\"; \"Sections 2 and 3 of "
        "this ordinance shall self-repeal on May 31, 2025 May 31, 2027.\" The City's 2022 press release says the code amendment forbids "
        "operating PDDs \"unless the operator has received a permit allowing PDDs to be operated on the public way and within geographic "
        "zones as specified in the permit rules\". Illinois has no statewide delivery-robot law, so Chicago's rules are set by the city."
    ),
    source="https://chicityclerk.s3.us-west-2.amazonaws.com/s3fs-public-1/reports/2025_05_21%20Journal%20of%20the%20Proceedings%20Vol.%20II.pdf",
    publisher="City of Chicago, Office of the City Clerk (Journal of the Proceedings, 21 May 2025, Vol. II, ordinance O2025-0016747)",
    via="https://www.chicago.gov/city/en/depts/mayor/press_room/press_releases/2022/september/PersonalDeliveryDevicePDDPilotProgramPasses.html",
    source_type="official",
)

# ---------------- Alexandria, Virginia ----------------
add(
    name="Alexandria (VA) personal delivery devices",
    id="alexandria-va-personal-delivery-devices",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Virginia",
    boundary="Alexandria, Virginia, United States", threshold=0.005,
    rules={"robots": "restricted"},
    summary=(
        "The City of Alexandria's Personal Delivery Devices page says PDDs (small, autonomous sidewalk robots) are largely regulated by "
        "Virginia Code 46.2-904 and 46.2-908.1:1, which authorises companies to deploy them there, and that the City will work with the "
        "operators to ensure they operate safely. It says \"PDDs will not operate on King Street or in certain areas of Old Town.\" "
        "It names Serve Robotics as the current operator, launched in December 2025, and asks residents to report malfunctioning or "
        "obstructive PDDs via Alex311. Virginia's state law limits PDDs to 10 mph on sidewalks and crosswalks."
    ),
    date="2025-12-12", status="in_force",
    lifecycle_note=(
        "Official text (City of Alexandria, \"Personal Delivery Devices\", page updated 12 Dec 2025, read 2026-12-16): \"Personal Delivery "
        "Devices are largely regulated by Virginia code 46.2-904 and 46.2-908.1:1, which authorizes companies to deploy them here.\"; "
        "\"PDDs will not operate on King Street or in certain areas of Old Town.\"; \"Serve Robotics launched operations in Alexandria in "
        "December 2025.\" The page does not say which areas of Old Town, or whether the King Street and Old Town limit is a city rule or an "
        "operating arrangement."
    ),
    source="https://www.alexandriava.gov/mobility/personal-delivery-devices",
    publisher="City of Alexandria, Virginia (Personal Delivery Devices page)",
    via="https://law.lis.virginia.gov/vacode/title46.2/chapter8/section46.2-908.1:1/",
    source_type="official",
)

# ---------------- Finland ----------------
add(
    name="Finland sidewalks (delivery robots)",
    id="finland-sidewalks-delivery-robots",
    kind="jurisdiction", scope="jurisdiction", country="FI", region=None,
    boundary="Finland",
    rules={"robots": "restricted"},
    summary=(
        "The Finnish Transport and Communications Agency Traficom explains that, under section 52 of the Road Traffic Act, a delivery "
        "robot (kuljetusrobotti) may drive on the sidewalk, must give pedestrians unobstructed passage, must be driven with special care "
        "on the sidewalk, and must keep a speed that causes no harm or danger to pedestrians. Under the Vehicles Act section 29a, a light "
        "automatic goods carrier may have a design speed of at most 15 km/h and motors of at most 1.00 kW combined rated power. Traficom's "
        "technical requirements in force since 1 Jan 2024 list a maximum height of 80 cm, width of 65 cm and length of 80 cm, and a mass of "
        "70 kg if the design speed is 6 km/h or less, or 35 kg if it is over 6 km/h (a flexible pole for a flag, reflectors or lights is not "
        "counted in the dimensions), plus lights, reflectors, a horn and brakes."
    ),
    date="2024-01-01", status="in_force",
    lifecycle_note=(
        "Official text (Traficom, \"Ajoneuvoluokat\", section \"Kevyt automaattinen tavarankuljetin\", read 2026-12-16): \"Tieliikennelain "
        "mukaan kuljetusrobotilla saa ajaa jalkakäytävällä; jalankulkijalle on annettava esteetön kulku; jalkakäytävällä ajettaessa on "
        "noudatettava erityistä varovaisuutta; nopeus on sovitettava sellaiseksi, ettei siitä ei aiheudu haittaa tai vaaraa jalankulkijalle\"; "
        "\"Rakenteellinen nopeus enintään 15 km/h\"; \"Korkeus 80 cm, leveys 65cm ja pituus 80 cm\"; \"70 kg kun rakenteellinen nopeus 6 km/h "
        "tai alle; 35 kg kun rakenteellinen nopeus yli 6 km/h\". Traficom issued an updated technical regulation on 29 Sep 2026 "
        "(TRAFICOM/893577/03.04.03.00/2025) covering light automatic goods carriers; its dimension and mass limits were not compared line by "
        "line with the page above."
    ),
    source="https://www.traficom.fi/fi/autoilijat/vinkkeja-liikenteeseen/ajoneuvoluokat",
    publisher="Traficom, Finnish Transport and Communications Agency (vehicle classes page)",
    source_type="official",
)

# ---------------- Estonia ----------------
add(
    name="Estonia sidewalks (self-driving delivery robots)",
    id="estonia-sidewalks-self-driving-delivery-robots",
    kind="jurisdiction", scope="jurisdiction", country="EE", region=None,
    boundary="Estonia",
    rules={"robots": "restricted"},
    summary=(
        "Estonia's Road Traffic Act (Liiklusseadus) defines a self-driving delivery robot as a partially or fully automated or remotely "
        "controlled vehicle on wheels or another chassis, able to move partially or fully without a driver. The Act lists pavements, "
        "footpaths and cycle and pedestrian tracks as places designated for self-driving delivery robots as well as pedestrians, and "
        "sets a maximum speed of six kilometres per hour for self-driving delivery robots (section 15(1) point 12-1). Pedestrian traffic "
        "lights also regulate self-driving delivery robots."
    ),
    date="2017-07-14", status="in_force",
    lifecycle_note=(
        "Official text (Riigi Teataja, Road Traffic Act, English translation, act 527072026001, read 2026-12-16): \"12 1) six kilometres per "
        "hour for self-driving delivery robots; [RT I, 04.07.2017, 7 - entry into force 14.07.2017]\"; \"pavement means a part of the "
        "carriageway designated for pedestrian, self-driving delivery robot and personal light electric vehicle traffic\"; \"footpath means a "
        "separate road designated for pedestrians, self-driving delivery robots and personal light electric vehicles\". The Act's Chapter 7-1 "
        "(sections 151-1 to 151-5) sets further requirements and traffic rules for self-driving delivery robots; those sections were not "
        "read in full for this entry."
    ),
    source="https://www.riigiteataja.ee/en/akt/527072026001",
    publisher="Riigi Teataja (Estonian State Gazette), Road Traffic Act, English translation",
    source_type="official",
)

# ---------------- Barnsley ----------------
add(
    name="Barnsley delivery robot trials",
    id="barnsley-delivery-robot-trials",
    kind="jurisdiction", scope="jurisdiction", country="GB", region="England",
    boundary="Barnsley, England, United Kingdom", threshold=0.005,
    rules={"robots": "restricted"},
    summary=(
        "Barnsley Metropolitan Borough Council, answering a freedom of information request, said delivery robots operate in the borough "
        "in two trials that \"have been permitted by the council\": an Evri trial that began in February 2026 in the S75 2 postcode area, and "
        "a Just Eat trial, using Starship Technologies equipment, that began on 8 April 2026 and covers Carlton, Monk Bretton, Athersley "
        "North/South and Lundwood. The council said it did not know the number of robots and had received no complaints."
    ),
    date="2026-04-08", status="in_force",
    lifecycle_note=(
        "Official text (Barnsley MBC FOI response FOI6206, read 2026-12-16): \"There are currently two trials within Barnsley, the Evri trial "
        "began in February 2026 and operates in the S75 2 postcode area and the Just Eat trial began 8th April 2026 and covers Carlton, Monk "
        "Bretton, Athersley North/South and Lundwood. The trials have been permitted by the council.\" The response does not give an end date "
        "or the permit conditions. The Department for Transport told Parliament on 16 Oct 2026 that there is currently no specific legislative "
        "framework governing pavement delivery robot services in the UK."
    ),
    source="https://www.barnsley.gov.uk/media/hoan2vxi/foi6206-delivery-robots.pdf",
    publisher="Barnsley Metropolitan Borough Council (FOI response FOI6206)",
    via="https://questions-statements.parliament.uk/written-questions/detail/2026-09-14/29823",
    source_type="official",
)

# ---------------- Miami-Dade County (proposed) ----------------
add(
    name="Miami-Dade County personal delivery devices ordinance (proposed)",
    id="miami-dade-county-personal-delivery-devices-ordinance-proposed",
    kind="jurisdiction", scope="jurisdiction", country="US", region="Florida",
    boundary="Miami-Dade County, Florida, United States", threshold=0.005,
    rules={"robots": "restricted"},
    summary=(
        "Proposed in the official record. Miami-Dade County agenda item 7(C) for 17 Nov 2026 is an ordinance that would create Chapter 31, "
        "Article VIII of the County Code for personal delivery devices and mobile carriers in the incorporated and unincorporated areas. "
        "As drafted, no one could operate a delivery device without a permit, from the County in unincorporated areas or from the "
        "municipality inside city limits; permits could last up to one year. Maximum speeds would be 8 mph on sidewalks, 6 mph in designated "
        "high-pedestrian areas and 10 mph in crosswalks, with a full stop before entering a crosswalk. Devices could not stay idle on a "
        "sidewalk more than 30 minutes unless actively delivering, and could not operate in school zones during school-zone enforcement "
        "times. Civil penalties would be $500 for operating without a permit or required insurance, and $250 then $500 for other violations. "
        "The adoption block in the agenda text is blank."
    ),
    date="2026-11-17", status="proposed",
    lifecycle_note=(
        "Status proposed (2026-12-16): the official agenda PDF for item 7(C), 17 Nov 2026, shows \"PASSED AND ADOPTED:\" with no date, so the "
        "registry does not treat the ordinance as in force. Local reporting says the item was deferred on 17 Nov 2026; that was not confirmed "
        "on a county page. Until adopted, Florida's state law (s. 316.2071) applies, which lets counties and cities adopt their own regulations "
        "for safe operation."
    ),
    source="https://www.miamidade.gov/apps/BOCC/GovAction/download/2026/261932.pdf",
    publisher="Miami-Dade County Board of County Commissioners (agenda item 7(C), 17 Nov 2026, file 261932)",
    source_type="official",
)
