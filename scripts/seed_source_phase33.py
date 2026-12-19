"""Phase 33 (2026-12-19): fresh officially sourced batch.
New Year drone prohibitions announced by Taiwan county and city governments and posted on the Civil Aviation
Administration drone system (Hsinchu County 2027 New Year's Eve party; Taichung 2027 New Year's Eve party at
Central Park; Taichung 1 January 2027 flag-raising ceremony; Miaoli County 1 January 2027 flag-raising ceremony;
New Taipei Christmasland 2026, 13 Nov to 27 Dec 2026; New Taipei 2027 '1314' cross-river fireworks, 31 Dec 2026);
Hoboken (NJ) delivery-robot pilot and personal delivery device rules; Delhi Police order banning drones and other
unmanned aircraft in the IGI Airport police sub-division, 18 Nov 2026 to 16 Jan 2027; NTNU (Norway) guideline that
bans wearing or using smart glasses on its campuses; Radboud University (Nijmegen) camera-glasses ban on campus.
Each read from its official source on 2026-12-19. Polygon corners are the coordinates printed in each official
attachment, converted from degrees-minutes-seconds where needed. Summaries say only what the source says."""
E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-19")
    E.append(kw)

def poly(pts):
    ring = [[lng, lat] for lat, lng in pts]
    if ring[0] != ring[-1]:
        ring.append(ring[0])
    return [ring]

def centre(pts):
    return round(sum(p[0] for p in pts) / len(pts), 6), round(sum(p[1] for p in pts) / len(pts), 6)

CAA = "Civil Aviation Administration, Ministry of Transportation and Communications (drone management system), notice from "

# ---------------- Hsinchu County NYE ----------------
_hs = [(24.82925, 121.011111), (24.828694, 121.016861), (24.823056, 121.014028), (24.825611, 121.008889)]
_lat, _lng = centre(_hs)
add(
    name="Hsinchu County 2027 Greater Hsinchu New Year's Eve Party: drone prohibition zone (Hsinchu County Government area, Zhubei)",
    id="hsinchu-county-2027-new-years-eve-party-drone-prohibition",
    kind="airspace", scope="zones", country="TW", region="Hsinchu County",
    lat=_lat, lng=_lng, polygon=poly(_hs),
    coord_source="Hsinchu County Government announcement attachment (four-corner area; corners 244945.3N 1210040.0E, 244943.3N 1210100.7E, 244923.0N 1210050.5E, 244932.2N 1210032.0E)",
    rules={"drones": "prohibited"},
    summary=(
        "The Hsinchu County Government announced (notice dated 10 December 2026, document no. 1155313724, under Article 99-13(2) of the "
        "Civil Aviation Act) a new area where remote-controlled drone flying is prohibited for the '2027 Greater Hsinchu New Year's Eve "
        "Party', to keep the event running smoothly and the crowds at the venue safe. The attached map marks the prohibited area as a "
        "four-cornered zone around the Hsinchu County Government in Zhubei. The prohibition runs from 18:00 on 31 December 2026 to 12:00 "
        "on 1 January 2027 Taiwan time (UTC+8). Owners or operators who break the notice face a ban on the activity and a fine of up to "
        "NT$300,000 under Article 118-2 of the Civil Aviation Act; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-12-10", status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True,
    lifecycle_note=(
        "Official text (Hsinchu County Government announcement, 10 December 2026, posted on the CAA drone system on 17 December 2026, read "
        "2026-12-19; Republic of China years, 115 = 2026): the prohibition time is 'from 18:00 on 31 December 115 to 12:00 on 1 January 116'. "
        "Times are Taiwan time (UTC+8): 18:00 on 31 December is 10:00 UTC, and 12:00 on 1 January is 04:00 UTC. Registry dates are calendar "
        "dates, 31 December 2026 to 1 January 2027."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10269",
    publisher=CAA + "Hsinchu County Government",
    source_type="official",
)

# ---------------- Taichung NYE ----------------
_tc = [(24.178111, 120.655333), (24.188306, 120.656583), (24.186944, 120.65), (24.178111, 120.650306)]
_lat, _lng = centre(_tc)
add(
    name="Taichung 2027 New Year's Eve Party at Central Park (Shuinan): drone prohibition zone",
    id="taichung-2027-new-years-eve-party-central-park-drone-prohibition",
    kind="airspace", scope="zones", country="TW", region="Taichung City",
    lat=_lat, lng=_lng, polygon=poly(_tc),
    coord_source="Taichung City Government announcement attachment (corners 24 10'41.2N 120 39'19.2E, 24 11'17.9N 120 39'23.7E, 24 11'13.0N 120 39'00.0E, 24 10'41.2N 120 39'01.1E)",
    rules={"drones": "prohibited"},
    summary=(
        "The Taichung City Government announced (notice dated 7 December 2026, document no. 1150430488, under Article 99-13(2) of the Civil "
        "Aviation Act) the area and time where remote-controlled drone flying is prohibited for the '2027 Taichung City New Year's Eve Party', "
        "a large crowd event. The new prohibition covers the area up to 200 feet above the ground; the attachment shows the prohibited area as "
        "a rectangle around Central Park (Shuinan) in Taichung. It runs from 15:00 on 31 December 2026 to 02:00 on 1 January 2027 Taiwan time "
        "(UTC+8). Government bodies, schools and legal persons doing official work in the area must apply under Article 99-13(4) of the Act and "
        "Article 31 of the drone management rules. Owners or operators who break the notice face a ban on the activity and a fine of NT$30,000 "
        "to NT$300,000 under Article 118-2; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-12-07", status="starts_soon", effective_from="2026-12-31", expires="2026-12-31", temporary=True,
    lifecycle_note=(
        "Official text (Taichung City Government announcement, 7 December 2026, posted on the CAA drone system on 17 December 2026, read "
        "2026-12-19): the prohibition time is 'from 15:00 on 31 December 115 to 02:00 on 1 January 116'. Times are Taiwan time (UTC+8): "
        "15:00 on 31 December is 07:00 UTC, and 02:00 on 1 January is 18:00 UTC on 31 December, so the whole window falls on 31 December 2026 "
        "in UTC; the registry uses that UTC date for both ends. The attachment lists four corners; the map numbers them so the rectangle runs "
        "corner 1, 2, 4, 3, and the polygon follows that order."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10267",
    publisher=CAA + "Taichung City Government",
    source_type="official",
)

# ---------------- Taichung flag ceremony ----------------
_tf = [(24.165692, 120.643503), (24.162511, 120.649275), (24.158097, 120.646592), (24.161453, 120.640639)]
_lat, _lng = centre(_tf)
add(
    name="Taichung New Year's Day flag-raising ceremony 2027: drone prohibition zone",
    id="taichung-2027-new-years-day-flag-raising-drone-prohibition",
    kind="airspace", scope="zones", country="TW", region="Taichung City",
    lat=_lat, lng=_lng, polygon=poly(_tf),
    coord_source="Taichung City Government announcement attachment (corners 24 09'56.49N 120 38'36.61E, 24 09'45.04N 120 38'57.39E, 24 09'29.15N 120 38'47.73E, 24 09'41.23N 120 38'26.30E)",
    rules={"drones": "prohibited"},
    summary=(
        "The Taichung City Government announced (notice dated 10 December 2026, document no. 1150433320, under Article 99-13(2) of the Civil "
        "Aviation Act) the area and time where remote-controlled drone flying is prohibited for the 'Republic of China year 116 Taichung City "
        "New Year's Day flag-raising ceremony', a large crowd event. The new prohibition covers the area up to 200 feet above the ground; the "
        "attachment lists four corners and shows the area on a map. It runs from 05:00 to 10:00 on 1 January 2027 Taiwan time (UTC+8). "
        "Government bodies, schools and legal persons doing official work in the area must apply under Article 99-13(4) of the Act and "
        "Article 31 of the drone management rules. Owners or operators who break the notice face a ban on the activity and a fine of NT$30,000 "
        "to NT$300,000 under Article 118-2; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-12-10", status="starts_soon", effective_from="2026-12-31", expires="2027-01-01", temporary=True,
    lifecycle_note=(
        "Official text (Taichung City Government announcement, 10 December 2026, posted on the CAA drone system on 17 December 2026, read "
        "2026-12-19): the prohibition time is 'from 05:00 to 10:00 on 1 January 116'. Times are Taiwan time (UTC+8): 05:00 is 21:00 UTC on "
        "31 December 2026 and 10:00 is 02:00 UTC on 1 January 2027, so effective_from is 31 December 2026 and expires is "
        "1 January 2027."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10266",
    publisher=CAA + "Taichung City Government",
    source_type="official",
)

# ---------------- Miaoli flag ceremony ----------------
_ml = [(24.565108, 120.821617), (24.564597, 120.821733), (24.564033, 120.821644), (24.563597, 120.820458), (24.564436, 120.819578), (24.565533, 120.819842), (24.565583, 120.820814)]
_lat, _lng = centre(_ml)
add(
    name="Miaoli County New Year's Day flag-raising ceremony 2027: drone prohibition zone (around Miaoli County Government)",
    id="miaoli-county-2027-new-years-day-flag-raising-drone-prohibition",
    kind="airspace", scope="zones", country="TW", region="Miaoli County",
    lat=_lat, lng=_lng, polygon=poly(_ml),
    coord_source="Miaoli County Government announcement attachment (seven points around the Miaoli County Government first office building)",
    rules={"drones": "prohibited"},
    summary=(
        "The Miaoli County Government announced (notice dated 10 December 2026, document no. 1150278879B, under Article 99-13(2) of the Civil "
        "Aviation Act) the area and time where remote-controlled drone flying is prohibited for the 'Miaoli County year 116 New Year's Day "
        "flag-raising ceremony', a crowd gathering. The new prohibition covers the area up to 400 feet above the ground; the attachment gives "
        "seven points around the Miaoli County Government first office building. The prohibition runs from 00:00 on 31 December 2026 to 24:00 "
        "on 1 January 2027 Taiwan time (UTC+8). Government bodies, schools and legal persons doing official work in the area must apply under "
        "Article 99-13(4) of the Act and Article 31 of the drone management rules. Owners or operators who break the notice face a ban on the "
        "activity and a fine of up to NT$300,000 under Article 118-2; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-12-10", status="starts_soon", effective_from="2026-12-30", expires="2027-01-01", temporary=True,
    lifecycle_note=(
        "Official text (Miaoli County Government announcement, 10 December 2026, posted on the CAA drone system on 17 December 2026, read "
        "2026-12-19): the prohibition time is 'from 00:00 on 31 December 115 to 24:00 on 1 January 116'. Times are Taiwan time (UTC+8): "
        "00:00 on 31 December is 16:00 UTC on 30 December, and 24:00 on 1 January is 16:00 UTC on 1 January, so effective_from is the UTC "
        "date 30 December 2026 and expires is 1 January 2027."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10268",
    publisher=CAA + "Miaoli County Government",
    source_type="official",
)

# ---------------- New Taipei Christmasland ----------------
_cl = [(25.017734, 121.463962), (25.016496, 121.465646), (25.013114, 121.468438), (25.01075, 121.462828), (25.012804, 121.460073)]
_lat, _lng = centre(_cl)
add(
    name="New Taipei Christmasland 2026 (Banqiao): drone prohibition zone, 13 November to 27 December 2026",
    id="new-taipei-christmasland-2026-drone-prohibition",
    kind="airspace", scope="zones", country="TW", region="New Taipei City",
    lat=_lat, lng=_lng, polygon=poly(_cl),
    coord_source="New Taipei City Government announcement attachment (points 1-5)",
    rules={"drones": "prohibited"},
    summary=(
        "The New Taipei City Government announced (notice dated 2 November 2026, document no. 1152158629, under Article 99-13(2) of the Civil "
        "Aviation Act) the area and time where remote-controlled drone flying is prohibited for the '2026 New Taipei Christmasland' event, a "
        "crowd gathering. Outside prohibited and restricted areas and the areas around airports and airfields, the prohibition covers the area "
        "up to 400 feet above the ground; the attachment lists five points and shows the area around Banqiao station and the New Taipei City "
        "Government. The prohibition dates are 13 November to 27 December 2026. Government bodies, schools and legal persons doing official "
        "work in the area must apply for the city's consent. Owners or operators who break the notice face a ban on the activity and a fine of "
        "up to NT$300,000 under Article 118-2; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-11-02", status="in_force_temporary", effective_from="2026-11-13", expires="2026-12-27", temporary=True,
    lifecycle_note=(
        "Official text (New Taipei City Government announcement, 2 November 2026, posted on the CAA drone system on 6 November 2026, read "
        "2026-12-19): 'the prohibition time is 13 November 115 to 27 December 115'. The notice gives dates only, not times of day."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10260",
    publisher=CAA + "New Taipei City Government",
    source_type="official",
)

# ---------------- New Taipei 1314 fireworks ----------------
_fw = [(25.21715, 121.40685), (25.17956, 121.4841), (25.1289, 121.45063), (25.1474, 121.39432), (25.15812, 121.40531), (25.17909, 121.37973)]
_lat, _lng = centre(_fw)
add(
    name="New Taipei 2027 '1314' cross-river fireworks, 31 December 2026: drone control zone",
    id="new-taipei-2027-1314-cross-river-fireworks-drone-control-zone",
    kind="airspace", scope="zones", country="TW", region="New Taipei City",
    lat=_lat, lng=_lng, polygon=poly(_fw),
    coord_source="New Taipei City Government announcement attachment (six points of the drone aerial photography control area)",
    rules={"drones": "prohibited"},
    summary=(
        "The New Taipei City Government announced (notice dated 30 October 2026, document no. 1152129039, under Article 99-13(2) of the Civil "
        "Aviation Act) the area and time where remote-controlled drone flying is prohibited for the '2027 Shining New Taipei 1314 cross-river "
        "fireworks' event, a crowd gathering. Outside prohibited and restricted areas and the areas around airports and airfields, the "
        "prohibition covers the area up to 400 feet above the ground; the attachment lists six points of the drone aerial photography control "
        "area and shows it on a map along the river. The prohibition date is 31 December 2026. Government bodies, schools and legal persons "
        "doing official work in the area must apply for the city's consent. Owners or operators who break the notice face a ban on the "
        "activity and a fine of up to NT$300,000 under Article 118-2; in serious cases the drone may be confiscated. The announcement is in Chinese."
    ),
    date="2026-10-30", status="starts_soon", effective_from="2026-12-31", expires="2026-12-31", temporary=True,
    lifecycle_note=(
        "Official text (New Taipei City Government announcement, 30 October 2026, posted on the CAA drone system on 6 November 2026, read "
        "2026-12-19): 'the prohibition time is 31 December 115'. The notice gives the date only, not times of day."
    ),
    source="https://drone.caa.gov.tw/Default/DataDetail1/10261",
    publisher=CAA + "New Taipei City Government",
    source_type="official",
)

# ---------------- Hoboken ----------------
add(
    name="Hoboken (NJ) delivery robot pilot (personal delivery devices)",
    id="hoboken-delivery-robot-pilot-personal-delivery-devices",
    kind="jurisdiction", scope="jurisdiction", country="US", region="New Jersey",
    boundary="Hoboken, New Jersey, United States", threshold=0.005,
    rules={"robots": "restricted"},
    summary=(
        "On 28 August 2026 the City of Hoboken announced a 12-month pilot program for delivery robots (personal delivery devices) with Coco "
        "Robotics and Avride, approved by the Hoboken City Council. The pilot starts with 20 robots, 10 from each company, and may only "
        "increase with the City's approval. The robots operate in designated areas, beginning with a small zone in the First Ward before "
        "expanding to other areas, and operations are subject to no-go zones, including parks and other locations. The robots have a maximum "
        "speed of 6 mph and are designed to yield to pedestrians and other sidewalk users. The City Council adopted Ordinance J-62 on "
        "12 August 2026, amending Chapter 190 (Vehicles and Traffic) to establish regulations for personal delivery devices."
    ),
    date="2026-08-28", status="in_force",
    lifecycle_note=(
        "Official text (City of Hoboken news, 28 August 2026, read 2026-12-19): 'The limited pilot will start with 20 robots - 10 from Coco and "
        "10 from Avride - and may only increase with the City's approval. They will operate in designated areas, beginning with a small zone "
        "within the First Ward before expanding to other areas of the city.' 'Operations will be limited and subject to no-go zones, including "
        "parks and other locations.' The pilot is described as 12 months, anticipated to launch on 3 September 2026; no end date is given. The "
        "city notice of second readings passed on 12 August 2026 lists Ordinance J-62 'amending chapter 190 entitled vehicles and traffic to "
        "establish regulations for personal delivery devices (PDDs) and related devices'. The text of Ordinance J-62 itself was not read."
    ),
    source="https://www.hobokennj.gov/news/delivery-robots",
    publisher="City of Hoboken",
    via="https://hobokennj.gov/opportunity/2nd-readings-passed-at-august-12-2026-city-council-meeting---ordinances-j-58-through-j-64",
    source_type="official",
)

# ---------------- Delhi IGI ----------------
add(
    name="Delhi Police Sub-Division Palam (IGI Airport): ban on drones and other unmanned aircraft, 18 November 2026 to 16 January 2027",
    id="delhi-igi-airport-sub-division-drone-ban-nov-2026-jan-2027",
    kind="airspace", scope="venue", country="IN", region="Delhi",
    geo="Indira Gandhi International Airport, New Delhi, India",
    rules={"drones": "prohibited"},
    summary=(
        "An order of the Assistant Commissioner of Police, Sub-Division Palam (IGI) Airport, New Delhi, under section 163 of the Bharatiya "
        "Nagarik Suraksha Sanhita, 2023, orders the general public in the jurisdiction of the IGI Airport sub-division not to operate any "
        "unmanned aircraft system, including drones, para-gliders, aero-models and similar devices, because of terrorist threat and aviation "
        "safety concerns. The order comes into force on 18 November 2026 and stays in force for 60 days, up to 16 January 2027 (both days "
        "inclusive). Operators who break it are liable to punishment under section 223 of the Bharatiya Nyaya Sanhita."
    ),
    date="2026-11", status="in_force_temporary", effective_from="2026-11-18", expires="2027-01-16", temporary=True,
    lifecycle_note=(
        "Official text (Delhi Police order, scanned PDF on delhipolice.gov.in, read 2026-12-19): 'Not operate any Unmanned Aircraft System "
        "(UAS) including drones, Para-gliders, Aero models etc.' 'This order shall come into force with effect from 18.11.2026 and shall remain "
        "in force for a period of 60 Days i.e. upto 16.01.2027 (both days inclusive).' The order applies in 'the jurisdiction of Sub-Division, "
        "IGI Airport, New Delhi'; the map point is the airport as a representative point, not the sub-division boundary. The signature date on "
        "the scan is not fully legible, so the reported date is given as November 2026."
    ),
    source="https://delhipolice.gov.in/images/notification/16478_Order%20163%20BNSS%20%20Sub%20Div%20Palam%20IGIA.pdf",
    publisher="Delhi Police (Assistant Commissioner of Police, Sub-Division Palam (IGI) Airport)",
    source_type="official",
)

# ---------------- NTNU ----------------
add(
    name="NTNU (Norwegian University of Science and Technology) campuses: smart glasses guideline",
    id="ntnu-campuses-smart-glasses-guideline",
    kind="university", scope="multi_site", country="NO", region=None,
    geo="NTNU, Trondheim, Norway",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "NTNU's guideline on hidden audio, image and video recordings and the carrying of smart glasses says hidden audio, image or video "
        "recordings are not permitted within its scope, and that wearing and using smart glasses is not permitted within its scope. The "
        "guideline covers everyone on NTNU's campuses, staff working for NTNU regardless of location, NTNU events, placements, and others "
        "carrying out assignments on the campuses. Hidden audio recording is allowed in conversations one takes part in that are purely "
        "personal. Students and staff can apply for an exemption from the smart glasses rule, assessed case by case, for example as an "
        "accommodation, and exceptions can be made for student or research projects. People who break the guideline may be asked to leave "
        "NTNU's premises or campus. The guideline is in Norwegian."
    ),
    date="2026-11-17", status="in_force",
    lifecycle_note=(
        "Official text (NTNU knowledge base, guideline page, read 2026-12-19): 'B\u00e6ring og bruk av smartbriller er ikke tillatt innenfor "
        "virkeomr\u00e5det av denne retningslinje.' (Wearing and use of smart glasses is not permitted within the scope of this guideline.) "
        "The page shows the date '2026-17-11' as printed. News reports date the ban's effect from 16 December 2026; that date is not on the "
        "guideline page."
    ),
    source="https://i.ntnu.no/wiki/-/wiki/Norsk/Bruk+av+skjulte+lyd-+bilde-+og+videoopptak+og+b%C3%A6ring+av+smartbriller+-+retningslinje",
    publisher="NTNU (Norwegian University of Science and Technology)",
    source_type="official",
)

# ---------------- Radboud ----------------
add(
    name="Radboud University campus, Nijmegen: camera glasses ban",
    id="radboud-university-campus-camera-glasses-ban",
    kind="university", scope="venue", country="NL", region=None,
    geo="Radboud University, Nijmegen, Netherlands",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "Radboud University said on 14 December 2026 that the use of camera glasses and similar wearable devices that can make unnoticed video "
        "or audio recordings is already prohibited on the Radboud University campus under existing rules, and that it will explicitly include "
        "this ban in the Internal regulations of Radboud University. When drawing up exceptions, the university takes into account the use of "
        "camera glasses as an aid, for example for people who are visually or hearing impaired; the process for assessing exceptions is being "
        "finalised."
    ),
    date="2026-12-14", status="in_force",
    lifecycle_note=(
        "Official text (Radboud University news, 14 December 2026, read 2026-12-19): 'The use of camera glasses and similar wearable devices "
        "capable of making unnoticed video or audio recordings is already prohibited on the Radboud University campus under existing rules. "
        "The university will explicitly include this ban in the Internal regulations of Radboud University'."
    ),
    source="https://www.ru.nl/en/about-us/news/radboud-university-clarifies-ban-on-camera-glasses-on-campus",
    publisher="Radboud University",
    source_type="official",
)
