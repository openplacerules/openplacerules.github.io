"""Phase 36 (2026-12-21): depth-first corridor coverage across New York City, San Francisco Bay Area, and London.
22 officially sourced entries closing corridor category gaps: NYC airports (JFK, LaGuardia, Newark Liberty), transit (PATH,
NYC Ferry), drone take-off/landing permits (NYPD), Brooklyn Bridge Park drones, universities (Columbia, Fordham) and the Second Circuit; SF Bay Area
hospitals (San Francisco VA, UCSF Health), Caltrain, Chase Center, Fine Arts Museums of San Francisco, University of San
Francisco, First District Court of Appeal and Golden Gate National Recreation Area; London transit (TfL Conditions of
Carriage, Uber Boat by Thames Clippers) and universities (UCL, King's College London).
Every URL was fetched live and verified on 2026-12-21. Summaries say only what the source says."""

E = []

def add(**kw):
    kw.setdefault("retrieved", "2026-12-21")
    E.append(kw)

PANYNJ_MEDIA = "https://www.panynj.gov/port-authority/en/press-room/media-access.html"
PANYNJ_COMMON = ("The Port Authority reserves the right to restrict videotaping and photography at its airports. Videotaping and "
                 "photographing at security checkpoint areas operated by the U.S. Transportation Security Administration is prohibited "
                 "without the consent of the TSA. Videotaping and photographing in areas controlled by individual airlines, such as "
                 "check-in or gate areas, is prohibited without the consent of the airline.")

# --- New York City (10 entries) ---

add(
    name="John F. Kennedy International Airport (JFK), New York: Port Authority media access rules for filming and photography",
    id="john-f-kennedy-international-airport-jfk-media-filming-and-photography",
    kind="airport", scope="venue", country="US", region="New York",
    geo="John F. Kennedy International Airport, Queens, New York, United States",
    rules={"recording": "restricted"},
    summary=("The Port Authority of New York and New Jersey's media access page says the Port Authority reserves the right to restrict "
             "videotaping and photography at its airports. Videotaping and photographing at TSA security checkpoint areas is prohibited "
             "without the consent of the TSA, and videotaping and photographing in areas controlled by individual airlines, such as check-in "
             "or gate areas, is prohibited without the consent of the airline. At JFK, the Port Authority can grant media access to film or "
             "take photographs in the Red Garage (adjacent to Terminal 8 via the outer arrivals roadway); media may film from the ground "
             "level but cannot film from the sidewalk in front of or inside Terminal 8, and filming inside any JFK terminal must be "
             "requested through the private operator of that terminal."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Port Authority of New York and New Jersey, Media Access, read 2026-12-21): 'The Port Authority reserves "
                    "the right to restrict videotaping and photography at its airports. Videotaping and photographing at security checkpoint "
                    "areas operated by the U.S. Transportation Security Administration is prohibited without the consent of the TSA. "
                    "Videotaping and photographing in areas controlled by individual airlines, such as check-in or gate areas, is prohibited "
                    "without the consent of the airline.' 'At John F. Kennedy International Airport (JFK): Red Garage (adjacent to Terminal 8 "
                    "via the outer arrivals roadway) at JFK. Media may film from the ground level, but cannot film from the sidewalk in front "
                    "of or inside Terminal 8. To film inside of any JFK terminal, you must request access through a request to the private "
                    "operator of the terminal.'"),
    source=PANYNJ_MEDIA,
    publisher="Port Authority of New York and New Jersey",
    source_type="official",
)

add(
    name="LaGuardia Airport (LGA), New York: Port Authority media access rules for filming and photography",
    id="laguardia-airport-lga-media-filming-and-photography",
    kind="airport", scope="venue", country="US", region="New York",
    geo="LaGuardia Airport, Queens, New York, United States",
    rules={"recording": "restricted"},
    summary=("The Port Authority of New York and New Jersey's media access page says the Port Authority reserves the right to restrict "
             "videotaping and photography at its airports. Videotaping and photographing at TSA security checkpoint areas is prohibited "
             "without the consent of the TSA, and videotaping and photographing in areas controlled by individual airlines, such as check-in "
             "or gate areas, is prohibited without the consent of the airline. At LaGuardia, the Port Authority can grant media access to "
             "the LaGuardia Airport Atrium Business & Conference Center, adjacent to Terminal B, for interior filming, or the frontage of "
             "the Atrium for exterior filming, with media parking in the Terminal B garage. Filming or photography in Terminal B is arranged "
             "through LaGuardia Gateway Partners and in Terminal C through Delta Air Lines."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Port Authority of New York and New Jersey, Media Access, read 2026-12-21): '" + PANYNJ_COMMON + "' "
                    "'At LaGuardia Airport (LGA): The LaGuardia Airport Atrium Business & Conference Center, which is adjacent to Terminal B "
                    "for interior filming, or the frontage of the Atrium for exterior filming, for media parking: Terminal B garage.' The page "
                    "lists Terminal B (LaGuardia Gateway Partner) and Terminal C (Delta Air Lines) as areas controlled by airport partners "
                    "where the Port Authority cannot grant media access."),
    source=PANYNJ_MEDIA,
    publisher="Port Authority of New York and New Jersey",
    source_type="official",
)

add(
    name="Newark Liberty International Airport (EWR): Port Authority media access rules for filming and photography",
    id="newark-liberty-international-airport-ewr-media-filming-and-photography",
    kind="airport", scope="venue", country="US", region="New Jersey",
    geo="Newark Liberty International Airport, Newark, New Jersey, United States",
    rules={"recording": "restricted"},
    summary=("The Port Authority of New York and New Jersey's media access page says the Port Authority reserves the right to restrict "
             "videotaping and photography at its airports. Videotaping and photographing at TSA security checkpoint areas is prohibited "
             "without the consent of the TSA, and videotaping and photographing in areas controlled by individual airlines, such as check-in "
             "or gate areas, is prohibited without the consent of the airline. For Newark Liberty, the page lists parking lots and garages "
             "among the areas where the Port Authority can grant media access to film or take photographs. The Port Authority's April 2021 "
             "Newark media guidelines say filming is only permitted in the public areas, pre-security, in Terminal B, and is not permitted "
             "at or near TSA checkpoints or airline check-in counters."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Port Authority of New York and New Jersey, Media Access, read 2026-12-21): '" + PANYNJ_COMMON + "' "
                    "'Newark Liberty International Airport (EWR) Parking lots and garages'. Official text (Port Authority, Newark Liberty "
                    "International Airport Media Guidelines for On-Site Reporting, updated April 2021, "
                    "https://www.panynj.gov/content/dam/port-authority/press-room/media-access/EWR_Media%20Guidelines_April%202021.pdf, read "
                    "2026-12-21): 'Filming is only permitted in the public areas, pre-security, in Terminal B. Filming is not permitted at or "
                    "near TSA checkpoints or airline check-in counters.'"),
    source=PANYNJ_MEDIA,
    publisher="Port Authority of New York and New Jersey",
    source_type="official",
)

add(
    name="PATH train (Port Authority Trans-Hudson), New York and New Jersey: photography, filming and video recording rules",
    id="path-train-port-authority-trans-hudson-photography-and-filming-rules",
    kind="venue", scope="venue", country="US", region="New York",
    geo="World Trade Center station, New York, United States",
    rules={"recording": "restricted"},
    summary=("The Rules and Regulations of the PATH rail system (effective 20 December 2015) say the taking or making of photographs of any "
             "portion of the PATH system is prohibited except as provided in the rules, and films, video recordings and other visual "
             "depictions are subject to the same prohibitions, restrictions and procedures. No person may take a photograph of any portion "
             "of the PATH system unless accompanied by a representative of PATH, and no person may take any photograph within PATH unless "
             "issued a permit by PATH. Permit applications must be submitted in writing no later than 36 hours, and no earlier than seven "
             "days, before the activity. Photography involving exclusive use of an area or railcar, exclusion of the public or staff, or "
             "equipment other than handheld equipment with self-contained power sources must also comply with the Extended Photography "
             "Policy and Procedures."),
    date="2015-12-20", status="in_force",
    lifecycle_note=("Official text (Rules and Regulations of the Port Authority Trans-Hudson (PATH) Rail System, Effective December 20, 2015, "
                    "section IX, read 2026-12-21): 'A. The taking or making of photographs of any portion of the PATH system is prohibited "
                    "except as provided herein.' 'D. 1. No person may take a photograph of any portion of the PATH system unless he or she is "
                    "accompanied by a representative of PATH.' 'E. No person may take any photograph within PATH unless he or she has been "
                    "issued a permit therefore by PATH as set forth herein.'"),
    source="https://www.panynj.gov/content/dam/path/documents/path-rules-regulations.pdf",
    publisher="Port Authority Trans-Hudson (PATH) / Port Authority of New York and New Jersey",
    source_type="official",
)

add(
    name="NYC Ferry, New York City transit: onboard filming and photo shoot requests",
    id="nyc-ferry-new-york-city-transit-onboard-filming-requests",
    kind="venue", scope="organization", country="US", region="New York",
    geo="Pier 11/Wall Street, New York, United States",
    rules={"recording": "restricted"},
    summary=("NYC Ferry's filming page says productions both large and small have filmed aboard NYC Ferry, and asks that a filming request "
             "inquiry be submitted at least one month before the anticipated date. Filming fees are determined by the length of the film "
             "shoot and the size of the production. The page offers an onboard filming kit and an application form. It does not state rules "
             "for passengers taking personal photos."),
    date=None, status="in_force",
    lifecycle_note=("Official text (NYC Ferry, Filming on NYC Ferry, read 2026-12-21): 'Productions both large and small have enjoyed filming "
                    "aboard NYC Ferry.' 'Please submit a filming request inquiry at least 1 month before the anticipated date.' 'Filming Fees "
                    "are determined by the length of the film shoot and the size of the production.'"),
    source="https://www.ferry.nyc/advertising/filming/",
    publisher="NYC Ferry (operated by City Experiences)",
    source_type="official",
)

add(
    name="New York City drone take-off and landing permits (NYPD unmanned aircraft permits)",
    id="new-york-city-drone-take-off-and-landing-permits-nypd",
    kind="airspace", scope="jurisdiction", country="US", region="New York",
    geo="New York City Hall, Manhattan, New York, United States",
    rules={"drones": "restricted"},
    summary=("The New York City Police Department says that as of July 2023 members of the public may apply for permits authorizing "
             "take-offs and landings of unmanned aircraft (UA), or drones, throughout New York City. The NYPD, in partnership with the "
             "Department of Transportation, reviews the applications, and a permit is required in order to take off or land any "
             "FAA-registered, FAA-compliant UA lawfully within the City. Take-offs and landings within designated Model Aircraft Fields do "
             "not require permitting under these rules, and applicants may also need permits from other City agencies such as the "
             "Department of Parks and Recreation or the Office of Media and Entertainment."),
    date="2023-07", status="in_force",
    lifecycle_note=("Official text (NYPD, Unmanned Aircraft (UA) Permits, read 2026-12-21): 'As of July 2023, members of the public may apply "
                    "for permits authorizing take-offs and landings of unmanned aircraft (UA), or drones, throughout New York City. The NYPD, "
                    "in partnership with the Department of Transportation (DOT), reviews these permit applications and either approves or "
                    "disapproves them. A permit is required in order to take-off or land any FAA-registered, FAA-compliant UA lawfully within "
                    "the City.' 'Take-offs and landings within designated Model Aircraft Fields do not require permitting under these rules.'"),
    source="https://www.nyc.gov/DronePermits",
    publisher="New York City Police Department",
    source_type="official",
)

add(
    name="Columbia University, New York City: use of unmanned aircraft systems (drones) on campus and property",
    id="columbia-university-new-york-city-unmanned-aircraft-systems-policy",
    kind="university", scope="venue", country="US", region="New York",
    geo="Columbia University, Manhattan, New York, United States",
    rules={"drones": "restricted"},
    summary=("Columbia University's policy says any use of a UAS (drone) from or over the campus or inside a campus building is strictly "
             "prohibited except under listed circumstances, and it governs all faculty, employees, students, contractors, volunteers and "
             "the general public on Columbia property. Educational or research use needs prior approval from the Department of Public "
             "Safety at least 48 hours before use. Hobby or recreational drone use on Columbia University property is not permitted. "
             "Commercially owned drones are permitted only for educational or research purposes, unless otherwise authorized by Facilities "
             "and Operations for facade inspection, maintenance and repair, or other facilities-related purposes. The policy notes that "
             "NYC restricts the flying of drones and requires a special permitting process."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Columbia University Policies, Use of Unmanned Aircraft Systems on University Campus and Property, read "
                    "2026-12-21): 'Any use of a UAS from or over the campus or inside a campus building is strictly prohibited except under "
                    "the following circumstances.' 'The use of drones for hobby or recreational use on Columbia University property is not "
                    "permitted.' 'The use of commercially owned Unmanned Aircraft Systems a/k/a Drones (for hire or otherwise) is permitted "
                    "only for educational or research purposes, unless otherwise authorized by Facilities & Operations for facade inspection, "
                    "maintenance and repair, or other facilities-related purposes.'"),
    source="https://universitypolicies.columbia.edu/content/use-unmanned-aircraft-systems-university-campus-and-property",
    publisher="Columbia University",
    source_type="official",
)

add(
    name="Fordham University, New York City: drones and use of unmanned aircraft systems (student handbook)",
    id="fordham-university-new-york-city-drones-unmanned-aircraft-systems",
    kind="university", scope="venue", country="US", region="New York",
    geo="Fordham University, Bronx, New York, United States",
    rules={"drones": "restricted"},
    summary=("Fordham University's student handbook says any use of a UAS/drone in, from, or above Fordham University's buildings, campuses, "
             "or properties is strictly prohibited except under listed circumstances. Commercially owned drones are permitted only for "
             "educational or research purposes, and commercial, contract or University owned UAS must comply with FAA, New York State and "
             "New York City laws and obtain permission from the Department of Public Safety at least 48 hours in advance, among other "
             "conditions. Any hobby or recreational use is not permitted."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Fordham University Student Handbook, Drones-Use of Unmanned Aircraft Systems, read 2026-12-21): 'Any use "
                    "of a UAS/DRONE in, from, or above Fordham University's buildings, campuses, or properties is strictly prohibited except "
                    "under the following circumstances: Commercial or Official institutional use. The use of commercially owned drones is "
                    "permitted only for educational or research purposes.' 'Must obtain permission from the Department of Public Safety, at "
                    "least 48 hours in advance' 'Any hobby or recreational use is not permitted.'"),
    source="https://www.fordham.edu/student-life/deans-of-students-and-student-life/student-handbook/university-regulations/a---z-listing/drones/",
    publisher="Fordham University",
    source_type="official",
)

add(
    name="U.S. Court of Appeals for the Second Circuit, New York City: cameras in the courtroom guidelines",
    id="us-court-of-appeals-second-circuit-new-york-cameras-in-the-courtroom",
    kind="court", scope="venue", country="US", region="New York",
    geo="Thurgood Marshall United States Courthouse, 40 Centre Street, New York, New York, United States",
    rules={"recording": "restricted"},
    summary=("The Second Circuit's cameras in the courtroom guidelines (adopted 27 March 1996, updated 1 October 2019) allow proceedings "
             "conducted in open court to be covered by the media using a television camera, sound recording equipment and a still camera, "
             "subject to the guidelines. Camera coverage is allowed for all proceedings conducted in open court except criminal matters, "
             "and is not permitted for pro se matters, whether criminal or civil. Coverage is permitted by news media, and the Court may "
             "also authorize coverage by educational institutions. News media must notify the calendar clerk no later than noon two days "
             "before the proceeding, and the panel may prohibit camera coverage of any proceeding."),
    date="2019-10-01", status="in_force",
    lifecycle_note=("Official text (United States Court of Appeals for the Second Circuit, Cameras in the Courtroom Guidelines, read "
                    "2026-12-21): 'proceedings of the Court conducted in open court may be covered by the media using a television camera, "
                    "sound recording equipment, and a still camera (hereafter referred to a \"camera coverage\"), subject to these Guidelines.' "
                    "'Camera coverage is allowed for all proceedings conducted in open court, except for criminal matters.' 'Camera coverage "
                    "is not permitted for pro se matters, whether criminal or civil.' 'Adopted March 27, 1996 Updated October 1, 2019'."),
    source="https://www.ca2.uscourts.gov/docs/CE/Cameras.pdf",
    publisher="United States Court of Appeals for the Second Circuit",
    source_type="official",
)

add(
    name="Brooklyn Bridge Park, New York City: drone permits not issued",
    id="brooklyn-bridge-park-new-york-city-drone-permits-not-issued",
    kind="park", scope="venue", country="US", region="New York",
    geo="Brooklyn Bridge Park, Brooklyn, New York, United States",
    rules={"drones": "prohibited"},
    summary=("Brooklyn Bridge Park's permit page says Brooklyn Bridge Park does not issue permits involving drones, and applications "
             "that involve drones will be denied."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Brooklyn Bridge Park, Get a Permit, Park Rules and Regulations, read 2026-12-21): 'Brooklyn Bridge Park "
                    "does not issue permits involving drones ; applications that involve drones will be denied.'"),
    source="https://brooklynbridgepark.org/plan-your-visit/get-a-permit/",
    publisher="Brooklyn Bridge Park",
    source_type="official",
)

# --- San Francisco Bay Area (8 entries) ---

add(
    name="San Francisco VA Medical Center: visitation policy prohibited items (cameras)",
    id="san-francisco-va-medical-center-visitation-policy-cameras",
    kind="hospital", scope="venue", country="US", region="California",
    geo="San Francisco VA Medical Center, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("The VA San Francisco Health Care policies page says that, under its visitation policy, visitors are not allowed to bring "
             "weapons, cameras, or other prohibited items into the medical center, except when conducting official business authorized by "
             "the Director or their designee."),
    date=None, status="in_force",
    lifecycle_note=("Official text (VA San Francisco Health Care, Policies, visitation policy, page last updated 14 September 2023, read "
                    "2026-12-21): 'Prohibited items You're not allowed to bring weapons, cameras, or other prohibited items into the medical "
                    "center, except when you're conducting official business authorized by the Director or their designee.'"),
    source="https://www.va.gov/san-francisco-health-care/policies/",
    publisher="U.S. Department of Veterans Affairs, VA San Francisco Health Care",
    source_type="official",
)

add(
    name="UCSF Health hospitals, San Francisco: hospital policies on taking pictures",
    id="ucsf-health-hospitals-san-francisco-taking-pictures-policy",
    kind="hospital", scope="organization", country="US", region="California",
    geo="UCSF Medical Center, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("UCSF Health's hospital policies page says that, to protect the privacy of others, you may not use phones or other devices to "
             "take pictures within the hospital without the consent of those being photographed."),
    date=None, status="in_force",
    lifecycle_note=("Official text (UCSF Health, Hospital Policies, Your Hospital Stay, read 2026-12-21): 'To protect the privacy of others, "
                    "you may not use phones or other devices to take pictures within the hospital without the consent of those being "
                    "photographed.'"),
    source="https://www.ucsfhealth.org/patients-visitors/your-hospital-stay/hospital-policies",
    publisher="UCSF Health",
    source_type="official",
)

add(
    name="Caltrain, San Francisco Bay Area: filming permit requirements",
    id="caltrain-san-francisco-bay-area-filming-permit-requirements",
    kind="venue", scope="organization", country="US", region="California",
    geo="San Francisco Caltrain Station, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("Caltrain's filming permit request form says the requester must obtain a signed film permit to shoot at any Caltrain location. "
             "The requester must provide a Certificate of Insurance and meet Caltrain's minimum insurance requirements, and film permits "
             "generally take 2 weeks to process. The film permit must be present during the shoot and shown at the request of any Caltrain "
             "representative or peace officer, and is good only for the dates and times indicated. Listed fees are $500 to $1,000 per "
             "permit, plus a station usage fee of $150 per hour."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Caltrain, Caltrain Filming Permit Request Form, read 2026-12-21): 'The requester must provide a Certificate "
                    "of Insurance and must meet Caltrain's minimum insurance requirements in order to be issued a film permit. Film permits "
                    "generally take 2 weeks to process. The requester must obtain a signed film permit to shoot at any Caltrain location. The "
                    "film permit must be present during the shoot and shown at the request of any Caltrain representative or peace officer. "
                    "The permit is good only for the date(s) and time(s) indicated. Fees: $500-$1,000 per permit (includes admin. fees and "
                    "Caltrain location rep.) Station usage fee @ $150 per hour.'"),
    source="https://www.caltrain.com/about-caltrain/doing-business/filming/caltrain-filming-permit-request-form",
    publisher="Caltrain (Peninsula Corridor Joint Powers Board)",
    source_type="official",
)

add(
    name="Chase Center, San Francisco: camera and video policy",
    id="chase-center-san-francisco-camera-and-video-policy",
    kind="venue", scope="venue", country="US", region="California",
    geo="Chase Center, San Francisco, California, United States",
    rules={"recording": "restricted"},
    summary=("Chase Center's A-Z Guide says Chase Center reserves the right to examine and prohibit the use of any camera that conflicts "
             "with event policies. Cameras with telephoto or interchangeable/detachable lenses, and external flashes (professional "
             "photography equipment), are not permitted inside Chase Center at any time, and non-professional cameras with lenses longer "
             "than 3 inches when fully extended are also prohibited. Video recording devices, audio recording devices, monopods, bipods "
             "and tripods are strictly forbidden. Some artists prefer to perform in a phone-free environment, meaning cellphones, "
             "smartwatches, cameras and recording devices will be prohibited."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Chase Center, A-Z Guide, Camera / Video Policy, read 2026-12-21): 'Chase Center reserves the right to "
                    "examine and prohibit the use of any camera that conflicts with event policies. Cameras with telephoto or "
                    "interchangeable/detachable lenses, as well as external flashes (professional photography equipment), are not permitted "
                    "inside Chase Center at any time. Non-professional cameras with lenses longer than 3 inches when fully extended are also "
                    "prohibited. Video recording devices, audio recording devices, monopods, bipods, and tripods are strictly forbidden. "
                    "Additionally, some artists prefer to perform in a phone-free environment, meaning cellphones, smartwatches, cameras, and "
                    "recording devices will be prohibited.'"),
    source="https://chasecenter.com/plan-your-visit/a-to-z-guide/",
    publisher="Chase Center",
    source_type="official",
)

add(
    name="Fine Arts Museums of San Francisco (de Young and Legion of Honor): photography and drone policies",
    id="fine-arts-museums-of-san-francisco-de-young-legion-of-honor-photography-and-drones",
    kind="museum", scope="organization", country="US", region="California",
    geo="de Young Museum, San Francisco, California, United States",
    rules={"recording": "restricted", "drones": "prohibited"},
    summary=("The Fine Arts Museums of San Francisco (de Young and Legion of Honor) say still photography and short videos with smartphones "
             "or small handheld cameras for personal use are generally allowed in the open spaces and permanent collection galleries, with "
             "exceptions noted near the title of each work. Large cameras, tripods, selfie sticks, flash photography and long-form videos "
             "are not allowed, and professional photography, including wedding and engagement photography, is not allowed inside museum "
             "galleries. Commercial photo or video shoots need advanced approval and contracting. The operation or use of any drones, "
             "unmanned aircraft/flying systems and remotely controlled or radio-controlled flying machines at any time in the vicinity of "
             "or on museum property is prohibited."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Fine Arts Museums of San Francisco, Museum policies, read 2026-12-21): 'The capture of still photography "
                    "and short videos with smartphones or small handheld cameras for personal use is generally allowed in the open spaces and "
                    "permanent collection galleries (exceptions are noted near the title of each work). Large cameras, tripods, selfie sticks, "
                    "flash photography, and long-form videos are not allowed. Professional photography (including wedding and engagement "
                    "photography) is not allowed inside museum galleries.' 'Drones The operation or use of any drones, unmanned aircraft/flying "
                    "systems, and remotely controlled or radio-controlled flying machines (whether or not motorized) of all types, shapes, and "
                    "sizes at any time in the vicinity of or on museum property is prohibited.'"),
    source="https://www.famsf.org/visit/museum-policies",
    publisher="Fine Arts Museums of San Francisco",
    source_type="official",
)

add(
    name="University of San Francisco: unmanned aircraft systems (drone) policy",
    id="university-of-san-francisco-unmanned-aircraft-systems-drone-policy",
    kind="university", scope="venue", country="US", region="California",
    geo="University of San Francisco, San Francisco, California, United States",
    rules={"drones": "restricted"},
    summary=("The University of San Francisco prohibits the operation of unmanned aircraft systems (UAS), or aerial drones, on campus by the "
             "general public, including recreational users and hobbyists, without prior written authorization from the University. The "
             "prohibition includes drones for filming or videotaping and drone use by media or journalists above University property, "
             "including drones launched off site. Any university employee, student or third party who seeks to operate a UAS on or above "
             "University property or at a University-sponsored event must obtain advance approval from the Department of Public Safety and "
             "the Department of Risk Management, and any operation not approved in advance is prohibited."),
    date=None, status="in_force",
    lifecycle_note=("Official text (University of San Francisco, Risk Management, Unmanned Aircraft Systems (Drone) Policy, read 2026-12-21): "
                    "'the University of San Francisco (\"University\") prohibits the operation of unmanned aircraft systems (UAS), or aerial "
                    "drones, on campus by the general public, including recreational users and hobbyists, without prior written authorization "
                    "from the University. This prohibition includes drones for filming or videotaping, as well as any drone use by media or "
                    "journalists operating above University of San Francisco property, including any drone launched off site and subsequently "
                    "flown above University property.' 'Any operation that is not approved in advance is prohibited.'"),
    source="https://myusf.usfca.edu/risk/drone",
    publisher="University of San Francisco",
    source_type="official",
)

add(
    name="Court of Appeal, First Appellate District, San Francisco: public use of electronic devices in the courtroom",
    id="california-court-of-appeal-first-appellate-district-san-francisco-electronic-devices",
    kind="court", scope="venue", country="US", region="California",
    geo="350 McAllister Street, San Francisco, California, United States",
    rules={"recording": "prohibited"},
    summary=("The Court of Appeal, First Appellate District (State of California) policy on public use of electronic devices in the "
             "courtroom, adopted effective 16 March 2015, allows only counsel and self-represented litigants to use laptop computers and "
             "electronic tablets in the courtroom, only as an aid in presenting oral argument. No cellular telephones or other electronic "
             "devices are permitted in the courtroom, except assisted listening devices. No audio or video recording or photography is "
             "permitted in the courtroom, except in compliance with California Rules of Court, rule 1.150."),
    date="2015-03-16", status="in_force",
    lifecycle_note=("Official text (Policy of the Court of Appeal, First Appellate District, State of California on Public Use of Electronic "
                    "Devices in the Courtroom, PDF linked from the court's page, read 2026-12-21): 'Only counsel and self-represented litigants "
                    "may use laptop computers and electronic tablets in the courtroom.' 'No cellular telephones or other electronic devices are "
                    "permitted in the courtroom, except for assisted listening devices. No audio or video recording or photography is permitted "
                    "in the courtroom, except in compliance with California Rules of Court, rule 1.150.' '(Adopted effective March 16, 2015)'."),
    source="https://appellate.courts.ca.gov/sites/default/files/appellate/default/2023-09/1dca-e-devices-policy.pdf",
    publisher="Court of Appeal of the State of California, First Appellate District",
    source_type="official",
)

add(
    name="Golden Gate National Recreation Area, San Francisco and Marin: no drone zone",
    id="golden-gate-national-recreation-area-san-francisco-no-drone-zone",
    kind="park", scope="venue", country="US", region="California",
    geo="Golden Gate National Recreation Area, San Francisco, California, United States",
    rules={"drones": "prohibited"},
    summary=("The National Park Service says launching, landing, or operating an unmanned aircraft from or on lands and waters administered "
             "by the National Park Service within the boundaries of Golden Gate National Recreation Area is prohibited except as approved "
             "in writing by the Regional Director. The only areas open to unmanned aircraft are a coast side shoulder and bench area on "
             "Shoreline Highway north of Muir Beach Overlook (closed February 1 to July 31 to protect nesting raptors) and Fort Funston in "
             "San Francisco (when hang gliders or paragliders are not in the air). Drone users are subject to a citation of $125 plus fees."),
    date="2025-08-27", status="in_force",
    lifecycle_note=("Official text (NPS, GGNRA is a No Drone Zone, last updated 27 August 2025, read 2026-12-21): 'Launching, landing, or "
                    "operating an unmanned aircraft from or on lands and waters administered by the National Park Service within the boundaries "
                    "of Golden Gate National Recreation Area is prohibited except as approved in writing by the Regional Director.' 'The "
                    "following are the ONLY areas open to unmanned aircraft flight and operations' 'Drone users are subject to a citation of "
                    "$125 plus fees.'"),
    source="https://www.nps.gov/goga/learn/news/no-drone-zone.htm",
    publisher="U.S. National Park Service, Golden Gate National Recreation Area",
    source_type="official",
)

# --- London (4 entries) ---

add(
    name="Transport for London (TfL): Conditions of Carriage photography and filming rules for Tube, bus, tram, DLR, Overground and Elizabeth line",
    id="transport-for-london-tfl-conditions-of-carriage-photography-and-filming",
    kind="venue", scope="organization", country="GB", region="England",
    geo="King's Cross St Pancras, London, United Kingdom",
    rules={"recording": "restricted"},
    summary=("Transport for London's Conditions of Carriage for Bus, Tube, Tram, DLR, London Overground and Elizabeth line Services (in "
             "force from 24 September 2026 until further notice) say that on buses, trams and trains, in bus and rail stations and on tram "
             "platforms you must not take flash photographs and/or use a tripod or other camera support equipment, and must not undertake "
             "filming or photography for commercial purposes without the express permission of TfL."),
    date="2026-09-24", status="in_force", effective_from="2026-09-24",
    lifecycle_note=("Official text (Transport for London, Conditions of Carriage for Bus, Tube, Tram, DLR, London Overground and Elizabeth "
                    "line Services, 24 September 2026 until further notice, section 2.4, read 2026-12-21): 'On our buses, trams and trains, in "
                    "our bus and rail stations and on tram platforms you must not: ... take flash photographs and/or use a tripod or other "
                    "camera support equipment. You must not undertake filming or photography for commercial purposes without the express "
                    "permission of TfL.'"),
    source="https://content.tfl.gov.uk/tfl-conditions-of-carriage.pdf",
    publisher="Transport for London",
    source_type="official",
)

add(
    name="Uber Boat by Thames Clippers, London river transit: filming and photoshoot enquiries",
    id="uber-boat-by-thames-clippers-london-transit-filming-enquiries",
    kind="venue", scope="organization", country="GB", region="England",
    geo="Tower Millennium Pier, London, England",
    rules={"recording": "restricted"},
    summary=("Uber Boat by Thames Clippers says it welcomes filming enquiries on its vessels and the piers it owns, and asks that requests "
             "be made at least 15 working days before the filming or photoshoot date so that its Marketing, Legal and Operations teams have "
             "time to review. A standard filming release form or agreement must be uploaded with the enquiry, and the company cannot "
             "guarantee the filming date if it is not sent. For any filming on the River Thames, permission is also needed from the Port of "
             "London Authority."),
    date=None, status="in_force",
    lifecycle_note=("Official text (Uber Boat by Thames Clippers, Filming enquiries, read 2026-12-21): 'Please ensure requests are made at "
                    "least 15 working days before filming/photoshoot date to allow sufficient time to be processed.' 'We welcome filming "
                    "enquiries on our vessels and the piers we own.' 'Be advised that for any filming on the River Thames you will also need to "
                    "seek permission from the Port of London Authority (PLA).'"),
    source="https://www.thamesclippers.com/info/contact-us/filming-enquiries",
    publisher="Uber Boat by Thames Clippers (Collins River Enterprises Limited)",
    source_type="official",
)

add(
    name="University College London (UCL): drones and unmanned aircraft flying on the UCL Estate",
    id="university-college-london-ucl-drones-and-unmanned-aircraft-flying",
    kind="university", scope="venue", country="GB", region="England",
    geo="University College London, London, United Kingdom",
    rules={"drones": "restricted"},
    summary=("UCL Estates says you are prohibited from flying your drone on the UCL Estate, whether for academic, commercial or fun "
             "purposes, unless you have been authorised by UCL Estates. Authorised operators must be able to demonstrate, among other "
             "things, that the drone operator holds CAA authorisation to fly within a congested area and has a suitable and specific "
             "insurance policy with a minimum of £1m third party cover per claim. UCL notes that the Air Navigation Order's definition of a "
             "congested area applies to almost all of the UCL Estate."),
    date=None, status="in_force",
    lifecycle_note=("Official text (UCL Estates, Drones and Unmanned Aircraft Flying, read 2026-12-21): 'You are prohibited from flying your "
                    "drone on the UCL Estate, whether for academic, commercial or fun purposes, unless you have been authorised by the UCL "
                    "Estate.' 'unless you have been authorised by UCL Estates and can demonstrate: The drone operator holds CAA authorisation "
                    "to fly within a congested area. The drone operator has a suitable and specific insurance policy with a minimum of £1m "
                    "Third Party cover per claim.'"),
    source="https://www.ucl.ac.uk/estates/policies/2026/feb/drones-and-unmanned-aircraft-flying",
    publisher="University College London (UCL Estates)",
    source_type="official",
)

add(
    name="King's College London: filming policy and procedure for university premises and grounds",
    id="kings-college-london-filming-policy-and-procedure",
    kind="university", scope="venue", country="GB", region="England",
    geo="King's College London, Strand, London, England",
    rules={"recording": "restricted"},
    summary=("King's College London's filming policy says prior permission must be obtained for filming at any university premises or "
             "grounds, including all internal and external areas. PR enquiries are referred to the PR team and commercial requests to "
             "King's Venues, and the university reserves the right to refuse permission for any event for any reason. Filming requests are "
             "generally not accepted during peak periods including enrolment, start of session, examinations and graduation, and permission "
             "will not normally be given for filming in sensitive areas such as laboratories. Filming of individuals may not take place "
             "without their express permission, so general filming in public space within the university premises or grounds is restricted."),
    date=None, status="in_force",
    lifecycle_note=("Official text (King's College London, As a Location for Filming Policy & Procedure PDF, read 2026-12-21): 'prior "
                    "permission must be obtained for filming at any university premises or grounds including all internal and external areas, "
                    "whether centrally timetabled or falling within departmental space.' 'The university reserves the right to refuse "
                    "permission for any Event for any reason.' 'Filming of individuals may not take place without their express permission; "
                    "therefore, general filming in public space within the university premises or grounds is restricted.'"),
    source="https://www.kcl.ac.uk/assets/policyzone/external-relations/filming-policy.pdf",
    publisher="King's College London",
    source_type="official",
)
