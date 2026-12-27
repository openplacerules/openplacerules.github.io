"""Official place-rule entries for phase 11: high-traffic theme parks, stadiums, landmarks, towers, museums and an airport.
Each source URL was fetched and reviewed on 2026-11-30; summaries say only what that page says, and anything else is "not stated"."""
E = []

def add(**kw):
    E.append(kw)

# --- Theme parks ---

add(name="Walt Disney World Resort (property rules)",
    kind="theme_park", scope="venue", country="US", region="Florida",
    geo="Magic Kingdom, Bay Lake, Florida",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Walt Disney World's property rules list recreational devices such as drones among items not allowed. Selfie sticks and hand-held extension poles for cameras or phones are not allowed in any theme park or water park, nor are tripods or monopods that cannot fit in a standard backpack or extend over 6 ft (182 cm). Photography, videotaping or recording of any kind for unapproved commercial purposes is not allowed. Personal photos are not restricted by these rules. Smart glasses are not stated.",
    status="in_force",
    source="https://disneyworld.disney.go.com/park-rules/",
    publisher="Walt Disney World Resort")

add(name="Disneyland Resort, Anaheim (property rules)",
    kind="theme_park", scope="venue", country="US", region="California",
    geo="Disneyland Resort, Anaheim, California, United States",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Disneyland Resort's property rules list recreational devices such as drones among items not allowed. Selfie sticks and hand-held extension poles for cameras or phones are not allowed in any theme park, nor are tripods or monopods that cannot fit in a standard backpack or extend over 6 ft (182 cm). Photography, videotaping or recording of any kind for unapproved commercial purposes is not allowed. Smart glasses are not stated.",
    status="in_force",
    source="https://disneyland.disney.go.com/park-rules/",
    publisher="Disneyland Resort")

add(name="Hong Kong Disneyland",
    kind="theme_park", scope="venue", country="HK", region=None,
    geo="Hong Kong Disneyland",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Hong Kong Disneyland's park rules do not allow drones, remote-controlled flying devices or kites to be brought in or flown, large tripods, or the use of handheld camera or phone extension poles such as selfie sticks. Photography, videotaping or recording of any kind is not allowed except for personal use. Smart glasses are not stated.",
    status="in_force",
    source="https://www.hongkongdisneyland.com/park-rules/",
    publisher="Hong Kong Disneyland Resort")

add(name="Shanghai Disneyland",
    kind="theme_park", scope="venue", country="CN", region="Shanghai",
    geo="Shanghai Disneyland, Pudong, Shanghai, China",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Shanghai Disneyland's rules and regulations do not allow kites or remote-controlled devices such as drones and remote-controlled toys, or professional photo and video equipment, including all tripods, extendable selfie sticks and stabilisers. Without the park's permission, using handheld camera or phone extension poles such as selfie sticks, and photography, videotaping, recording or live broadcasting of any kind other than for personal, non-commercial purposes, are not allowed. Smart glasses are not stated.",
    status="in_force",
    source="https://www.shanghaidisneyresort.com/en/legal/park-rules/",
    publisher="Shanghai Disney Resort")

add(name="Tokyo Disneyland and Tokyo DisneySea",
    kind="theme_park", scope="multi_site", country="JP", region="Chiba",
    geo="Tokyo Disney Resort, Urayasu, Chiba, Japan",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Tokyo Disney Resort's Theme Park Terms of Use prohibit photography or filming for commercial purposes, public transmission or recording that may disturb other guests, and the use of unipods, tripods, selfie sticks or other equipment for photography (hand-size grips are allowed). Photos and video taken in the parks are for private use only. A separate notice says drones and other remote-controlled devices are strictly prohibited at Tokyo Disney Resort, whether or not the operator is in the park, and may not be brought in. Smart glasses are not stated.",
    lifecycle_note="The drone rule is from Tokyo Disney Resort's separate drone notice: https://www.tokyodisneyresort.jp/en/topics/info/drone.html",
    status="in_force",
    source="https://www.tokyodisneyresort.jp/en/theme_park_terms_of_use.html",
    publisher="Oriental Land Co. (Tokyo Disney Resort)")

add(name="Universal Studios Japan",
    kind="theme_park", scope="venue", country="JP", region="Osaka",
    geo="Universal Studios Japan, Konohana-ku, Osaka, Japan",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Universal Studios Japan's park entry rules prohibit bringing in or using monopods, tripods and selfie sticks; a non-extendable selfie stick may be used only if it fits in the palm, is used with one hand and does not go above the head. Transceivers, unmanned aerial vehicles such as drones, and radio-controlled devices including self-propelled robots are not allowed; flying a drone in the park breaks aviation law (fine up to 500,000 yen). Smart glasses are not stated.",
    status="in_force",
    source="https://www.usj.co.jp/web/en/us/service-guide/park-entry",
    publisher="USJ LLC (Universal Studios Japan)")

add(name="Ocean Park Hong Kong",
    kind="theme_park", scope="venue", country="HK", region=None,
    geo="Ocean Park Hong Kong",
    rules={"recording": "restricted"},
    summary="Ocean Park's park rules say photographs and video may be taken for personal use; commercial photography is strictly prohibited without prior permission. Drones and smart glasses are not stated on this page.",
    status="in_force",
    source="https://www.oceanpark.com.hk/en/park-rules-and-regulations",
    publisher="Ocean Park Corporation")

add(name="teamLab Planets TOKYO",
    kind="museum", scope="venue", country="JP", region="Tokyo",
    geo="teamLab Planets TOKYO",
    rules={"recording": "restricted"},
    summary="teamLab Planets allows photos and videos as long as they do not inconvenience other visitors. Flash is not allowed, and monopods, tripods, selfie sticks and other photographic aids of 30 cm or more are prohibited. Filming or photography for commercial purposes needs prior consent. Drones and smart glasses are not stated.",
    status="in_force",
    source="https://www.teamlab.art/e/planets/",
    publisher="teamLab")

# --- Stadiums and sports events ---

add(name="Allianz Arena, Munich",
    kind="venue", scope="venue", country="DE", region="Bavaria",
    geo="Allianz Arena, Munich, Germany",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="The Allianz Arena ground regulations prohibit taking off, flying and landing unmanned aerial vehicles (drones) across the entire Allianz Arena site, and strictly forbid producing photo, audio, video or other media material for commercial use without the express prior permission of the stadium company or the event organiser. Smart glasses are not stated.",
    status="in_force",
    source="https://allianz-arena.com/en/arena/stadium-by-laws",
    publisher="Allianz Arena München Stadion GmbH")

add(name="Anfield, Liverpool",
    kind="venue", scope="venue", country="GB", region="England",
    geo="Anfield, Liverpool, United Kingdom",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Liverpool FC's ground regulations list drones among items that may not be brought into the ground; anyone with one is refused entry. Phones and other mobile devices may be used for personal and private use only: material captured on them may not be used commercially or published. Apart from licensed media, visitors may not bring or use equipment capable of capturing, recording or transmitting material relating to the match, players or ground (beyond that private phone use). Smart glasses are not named.",
    status="in_force",
    source="https://www.liverpoolfc.com/legal/terms-and-conditions/ground-regulations",
    publisher="Liverpool Football Club")

add(name="Lambeau Field, Green Bay",
    kind="venue", scope="venue", country="US", region="Wisconsin",
    geo="Lambeau Field, Green Bay, Wisconsin, United States",
    rules={"recording": "restricted"},
    summary="The Packers' gameday information says video cameras and still cameras with lenses over 12 inches are not allowed in the stadium; still cameras with shorter lenses are welcome for personal enjoyment, and commercial use of audio or video recordings of the game breaks NFL rules. Selfie sticks are prohibited under the carry-in policy. Drones and smart glasses are not stated.",
    status="in_force",
    source="https://www.packers.com/lambeau-field/gameday-information",
    publisher="Green Bay Packers")

add(name="Madison Square Garden, New York",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Madison Square Garden, New York, United States",
    rules={"recording": "restricted"},
    summary="Madison Square Garden's FAQ says video cameras, monopods, tripods, selfie sticks, audio recording devices and professional cameras (including those with telephoto or zoom lenses) are not permitted inside the Garden. Some events are device-free, with phones and other devices locked in pouches; check the event page. Drones and smart glasses are not stated.",
    status="in_force",
    source="https://www.msg.com/madison-square-garden/faqs",
    publisher="Madison Square Garden")

add(name="The Championships, Wimbledon (All England Club)",
    kind="event", scope="venue", country="GB", region="England",
    geo="Centre Court, Church Road, Wimbledon, London",  # "All England Club, Wimbledon" geocoded to the club's Raynes Park sports ground
    rules={"recording": "restricted"},
    summary="Wimbledon's security page says photographic equipment must not inconvenience others, flash photography from the stands is strictly forbidden, and camera lenses over 300 mm when extended, tripods and monopods may not be brought in. Photos, film and video recorded in the Grounds may not be sold or used commercially unless the AELTC authorises it. The Club tracks drones flying near the Grounds and shares details with the Metropolitan Police; a drone rule for visitors is not stated. Smart glasses are not stated.",
    status="in_force",
    source="https://www.wimbledon.com/en_GB/visit/prohibited_items",
    publisher="AELTC (The Championships, Wimbledon)")

add(name="Augusta National Golf Club (the Masters)",
    kind="event", scope="venue", country="US", region="Georgia",
    geo="Augusta National Golf Club, Augusta, Georgia, United States",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary="The Masters ticket policies list electronic devices (phones, laptops, tablets, drones and other electronics) among prohibited items; fitness bands and electronic watches are allowed. Using any device for calls, email, texts or to record or transmit voice, video or data is strictly prohibited. Cameras are strictly prohibited on tournament days (Thursday to Sunday) and allowed on practice days (Monday to Wednesday) for still, personal photography only, with one lens up to 8 inches. Tripods, monopods and selfie sticks are prohibited. Smart glasses are not named.",
    status="in_force",
    source="https://tickets.masters.com/patron/ticketsPolicies",
    publisher="Augusta National Golf Club")

# --- Landmarks, towers and observation decks ---

add(name="Sydney Opera House",
    kind="venue", scope="venue", country="AU", region="New South Wales",
    geo="Sydney Opera House, Sydney, Australia",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Sydney Opera House encourages visitors to photograph or film their visit for personal use, and personal photos may be shared on personal social media without permission. All commercial filming and photography on the site, inside or outside, needs prior written approval. Its safety and security page lists professional cameras or recording devices and drones or unmanned aerial vehicles (UAVs) among prohibited items. Smart glasses are not stated.",
    lifecycle_note="The personal and commercial photo rules are from the Opera House's Brand use requests page: https://www.sydneyoperahouse.com/brand-use-requests",
    status="in_force",
    source="https://www.sydneyoperahouse.com/visit/safety-and-security",
    publisher="Sydney Opera House Trust")

add(name="Sydney Harbour BridgeClimb",
    kind="venue", scope="venue", country="AU", region="New South Wales",
    geo="Sydney Harbour Bridge, Sydney, Australia",
    rules={"camera_glasses": "prohibited", "recording": "prohibited"},
    summary="BridgeClimb's health and safety page says guests may not take personal items on the Bridge other than glasses or sunglasses, and smart glasses are not permitted. For safety and security reasons, cameras, video technology and mobile devices are prohibited on the Bridge; BridgeClimb provides lockers, and guides take photos. Its FAQ says this is due to government security requirements for the Sydney Harbour Bridge. Drones are not stated.",
    lifecycle_note='The security reason is from the BridgeClimb FAQ: https://www.bridgeclimb.com/faqs',
    status="in_force",
    source="https://www.bridgeclimb.com/plan-your-visit/climber-health-and-safety",
    publisher="BridgeClimb Sydney")

add(name="Empire State Building observation decks",
    kind="venue", scope="venue", country="US", region="New York",
    geo="Empire State Building, New York, United States",
    rules={"recording": "restricted"},
    summary="The Empire State Building's FAQ lists professional camera equipment and stands (tripods, monopods, bipods) among prohibited items. Personal photography is not restricted on this page. Drones and smart glasses are not stated.",
    status="in_force",
    source="https://www.esbnyc.com/visit/faq",
    publisher="Empire State Realty Trust (Empire State Building)")

add(name="CN Tower, Toronto",
    kind="venue", scope="venue", country="CA", region="Ontario",
    geo="CN Tower, Toronto, Ontario, Canada",
    rules={"recording": "restricted"},
    zones=[{"zone": "EdgeWalk", "recording": "prohibited"}],
    summary="The CN Tower encourages visitors to bring cameras, phones and tablets, and tripods are allowed if they do not disrupt other guests. Personal recording devices of any kind are not permitted during EdgeWalk (guides film and photograph walkers). Its live streaming policy allows personal, non-commercial streaming by smartphone on the Main and Lower Observation Levels and Tower Square only, not in the security building, during EdgeWalk or in 360 Restaurant; media and commercial filming need prior approval. Drones and smart glasses are not stated.",
    lifecycle_note="The live streaming and commercial filming rules are from the CN Tower's media page: https://www.cntower.ca/media-information-and-requests",
    status="in_force",
    source="https://www.cntower.ca/plan-your-visit/at-the-tower/common-questions",
    publisher="CN Tower (Canada Lands Company)")

add(name="Space Needle, Seattle",
    kind="venue", scope="venue", country="US", region="Washington",
    geo="Space Needle, Seattle, Washington, United States",
    rules={"recording": "restricted"},
    summary="The Space Needle FAQ welcomes cameras and video cameras, and tripods are allowed if they do not block pathways or views. Photo and video recording for anything other than personal use (professional equipment, professional photo shoots) must be approved by its Public Relations Department. Drones and smart glasses are not stated.",
    status="in_force",
    source="https://www.spaceneedle.com/faq",
    publisher="Space Needle")

add(name="Golden Gate Bridge",
    kind="monument", scope="venue", country="US", region="California",
    geo="Golden Gate Bridge, San Francisco, California, United States",
    rules={"drones": "prohibited"},
    summary="The Golden Gate Bridge, Highway and Transportation District says drones are banned from flying over or near the Bridge and other District property for safety and security reasons. Drones found flying near the Bridge are tracked, the operator identified, the aircraft may be confiscated and the operator prosecuted. Drones are also banned from the National Park Service land around both ends. Photography and smart glasses are not stated.",
    status="in_force",
    source="https://www.goldengate.org/bridge/bridge-operations/",
    publisher="Golden Gate Bridge, Highway and Transportation District")

add(name="Christ the Redeemer sanctuary (Corcovado), Rio de Janeiro",
    kind="monument", scope="venue", country="BR", region="Rio de Janeiro",
    geo="Cristo Redentor, Rio de Janeiro, Brazil",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="The Christ the Redeemer Sanctuary says it is forbidden to use drones during a visit, including for personal photos and videos, and that recreational drone flights on Corcovado are prohibited at any time, including small drones and flights before opening or after closing. The earlier drone page said operations linked to previously authorised celebrations could be submitted for review outside visiting hours; that review path is no longer stated. Visitors may photograph their visit respectfully; organised shoots, pre-wedding sessions, campaigns, filming and broadcasts must be submitted in advance. Commercial use of the monument's image needs separate approval. Smart glasses are not stated.",
    status="in_force",
    source="https://www.santuariocristoredentor.com.br/uso-de-drones",
    publisher="Santuário Cristo Redentor (Archdiocese of Rio de Janeiro)")

add(name="Table Mountain Aerial Cableway, Cape Town",
    kind="venue", scope="venue", country="ZA", region="Western Cape",
    geo="Table Mountain Aerial Cableway, Cape Town, South Africa",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Table Mountain Aerial Cableway says no drone filming is allowed at the Cableway, on its pathways or on the summit of Table Mountain, as it operates in a National Park. Journalists and photographers need its permission (and a SANParks permit for filming outside the Cableway's area). Personal photos are not restricted on this page. Smart glasses are not stated.",
    status="in_force",
    source="https://www.tablemountain.net/about-us/media-and-permits",
    publisher="Table Mountain Aerial Cableway Company")

add(name="Petra Archaeological Park",
    kind="heritage", scope="venue", country="JO", region="Ma'an",
    geo="Petra, Wadi Musa, Jordan",
    rules={"drones": "restricted", "recording": "restricted"},
    summary="Under the Petra Development and Tourism Region Authority's visitor terms (section on professional photography, drone recording and surveys), professional photography, filming and radio or TV recording need advance written permission from the Authority, and written permits must be shown at all site controls. Professional audio or visual recordings of staff and the public need the agreement of both the Authority and the people concerned. Personal photos and smart glasses are not stated.",
    status="in_force",
    source="https://petrapass.pdtra.gov.jo/",
    publisher="Petra Development and Tourism Region Authority")

# --- Cathedrals ---

add(name="Cologne Cathedral",
    kind="place_of_worship", scope="venue", country="DE", region="North Rhine-Westphalia",
    geo="Kölner Dom, Cologne, Germany",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="Cologne Cathedral's visitor rules allow photos (without flash) and video without extra equipment for private purposes outside services; during services only from your seat, and without photographing other visitors disrespectfully. Private photo shoots are prohibited, tripods need the Provost's permission, and flying model aircraft or drones is prohibited inside the Cathedral and in its outdoor area. Publishing photos or video for non-private purposes, including commercial use, needs prior permission. Smart glasses are not stated.",
    status="in_force",
    source="https://www.koelner-dom.de/besuchen/wichtige-hinweise",
    publisher="Metropolitankapitel der Hohen Domkirche Köln")

add(name="Milan Cathedral (Duomo di Milano) complex",
    kind="place_of_worship", scope="venue", country="IT", region="Lombardy",
    geo="Duomo di Milano, Milan, Italy",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="The Veneranda Fabbrica del Duomo's rules of conduct (July 2025) bar bringing in extendable selfie sticks, and drones, their remote controls or any connected devices. Bringing professional recording, photo or video equipment without authorisation, and taking photos, audio or video of the complex that are not strictly for personal use, are not allowed; unauthorised commercial transmission or recording by phone is also barred. Filming in the baptisteries needs the heritage superintendency's permission. Smart glasses are not stated.",
    date="2025-07", status="in_force",
    source="https://www.duomomilano.it/wp-content/uploads/2025/07/Norme-di-comportamento-e-Regolamento-di-Accesso-al-Complesso-%E2%80%A2-Luglio-2025-1.pdf",
    publisher="Veneranda Fabbrica del Duomo di Milano")

add(name="Piazza dei Miracoli monuments, Pisa (Leaning Tower and Cathedral)",
    kind="monument", scope="venue", country="IT", region="Tuscany",
    geo="Piazza dei Miracoli, Pisa, Italy",
    rules={"recording": "restricted"},
    summary="Opera della Primaziale Pisana's FAQ says visitors can take photos and videos anywhere for private use only; professionals need authorisation requested in advance. Drones and smart glasses are not stated on this page.",
    status="in_force",
    source="https://www.opapisa.it/en/informations/faq/",
    publisher="Opera della Primaziale Pisana")

# --- Museums ---

add(name="Grand Egyptian Museum, Giza",
    kind="museum", scope="venue", country="EG", region="Giza",
    geo="Grand Egyptian Museum, Giza, Egypt",
    rules={"drones": "prohibited", "recording": "restricted"},
    summary="The Grand Egyptian Museum's visitor rules allow personal, non-commercial photography and video. Tripods, monopods, selfie sticks, drones, external lighting and live-streaming devices are prohibited, flash is not permitted, and live streaming is not permitted in the galleries. Visitors should not photograph other visitors or staff without consent. Only mobile phone photography is allowed in camera-restricted areas, and commercial photography or filming needs prior written approval and fees. Smart glasses are not stated.",
    status="in_force",
    source="https://gem.eg/visit/plan-your-visit/visitor-tips/",
    publisher="Grand Egyptian Museum")

# --- Airports ---

add(name="Heathrow Airport flight restriction zone",
    kind="airport", scope="venue", country="GB", region="England",
    geo="Heathrow Airport, London, United Kingdom",
    rules={"drones": "restricted"},
    summary="Heathrow says it is illegal to fly a drone in the airport's flight restriction zone without permission from the airport and the CAA. The zone combines the aerodrome traffic zone with runway protection zones 5 km long and 1 km wide from each runway end, up to 2,000 ft above the airfield. Flying there needs an Off-Airfield Drone Permit applied for through the NATS portal at least 14 days ahead, and endangering an aircraft can carry up to five years in prison. Photography and smart glasses are not stated.",
    status="in_force",
    source="https://www.heathrow.com/company/local-community/noise/drone-operations",
    publisher="Heathrow Airport Limited")
