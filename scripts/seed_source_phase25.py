"""Phase 25 (2026-12-07): registry expansion batch 5. Parliaments and courts whose own visitor rules state camera, recording or
electronic-device rules: Bundestag, Assemblee nationale (names connected glasses), European Parliament, Tweede Kamer, Congreso de los
Diputados, Riksdag, Austrian Parliament, Oireachtas, Scottish Parliament, Swiss Parliament, House of Commons of Canada, and the Court of
Justice of the EU, European Court of Human Rights, ICC, ICJ, UK Supreme Court and US Supreme Court. Each read from its official page on
2026-12-07. Summaries say only what the source says; anything else is not stated."""
E = []

def add(**kw):
    E.append(kw)

# ---------------- Parliaments ----------------
add(
    name="German Bundestag (visitors at sittings and in the buildings)",
    id="german-bundestag-house-rules",
    kind="legislature", scope="venue", country="DE", region="Berlin",
    geo="Reichstag building, Berlin",
    rules={"recording": "restricted"},
    summary=(
        "The Bundestag's House Rules (Hausordnung des Deutschen Bundestages, 24 February 2025) say, in section 5, that visitors to sittings must "
        "hand in at the cloakrooms, before entering, coats, umbrellas, cases and bags as well as devices for recording, transmitting or playing "
        "back image and sound, binoculars and similar items (exceptions may be allowed on days without sittings). Section 6 says such devices "
        "may be used only with the Bundestag President's consent and under the media-reporting rules; image and sound recordings of public "
        "sittings may be made only from the designated places; recordings for commercial purposes, in particular advertising, are prohibited; "
        "recordings for private purposes are permitted as long as parliamentary operations and the personal rights of people in the building "
        "are not affected, in meeting rooms only outside sitting times. Smart glasses are not named."
    ),
    status="in_force", date="2025-02-24",
    lifecycle_note=("Official text (BTHausO 2025, sections 5(1) and 6, read 2026-12-07 on gesetze-im-internet.de): visitors must hand in "
                    "\"Ger\u00e4te zur Aufzeichnung, \u00dcbermittlung, \u00dcbertragung oder Wiedergabe von Bild und Ton\" at the cloakrooms; "
                    "\u00a7 6(3): private recordings are permitted \"in Sitzungss\u00e4len und -r\u00e4umen nur w\u00e4hrend sitzungsfreier Zeiten\"."),
    source="https://www.gesetze-im-internet.de/bthauso_2025/__5.html",
    publisher="Deutscher Bundestag (Hausordnung, via Bundesministerium der Justiz)",
)
add(
    name="Assembl\u00e9e nationale (public attending debates)",
    id="assemblee-nationale-public-attending-debates",
    kind="legislature", scope="venue", country="FR", region="Paris",
    geo="Palais Bourbon, Paris",
    rules={"camera_glasses": "prohibited", "recording": "restricted"},
    summary=(
        "The Assembl\u00e9e nationale's page 'Quelles sont les obligations \u00e0 respecter ?' for the public attending debates says a mandatory, free "
        "cloakroom is provided for personal effects: handbags, small backpacks, satchels, coats, connected objects (glasses, watch, etc.), mobile "
        "phones, cameras, computers and tablets. Dangerous objects and luggage are not allowed. The public in the chamber must stay silent and "
        "show no sign of approval or disapproval. The page says nothing "
        "more specific about recording by visitors in the galleries."
    ),
    status="in_force",
    lifecycle_note=("Official text (Assembl\u00e9e nationale, Assister aux d\u00e9bats, obligations, read 2026-12-07): \"Un vestiaire, obligatoire et "
                    "gratuit, pour les effets personnels : sac \u00e0 main, petit sac \u00e0 dos, sacoche, manteau, objets connect\u00e9s (lunettes, "
                    "montre, etc.), t\u00e9l\u00e9phone portable, appareil photo, ordinateur et tablette informatique\". The rule covers people "
                    "attending sittings in the chamber."),
    source="https://www.assemblee-nationale.fr/dyn/assister-aux-debats/obligations",
    publisher="Assembl\u00e9e nationale",
)
add(
    name="European Parliament (Hemicycle visitors' gallery, Brussels and Strasbourg)",
    id="european-parliament-hemicycle-visitors",
    kind="legislature", scope="venue", country="BE", region="Brussels",
    geo="European Parliament, Brussels",
    rules={"recording": "restricted"},
    summary=(
        "The European Parliament's visiting pages (last update June 2025) say photography and filming are permitted inside the visitor area, but "
        "are prohibited in the security area and in the Hemicycle gallery during plenary sessions, as well as in restaurants and bars. The "
        "Brussels Hemicycle page and the Strasbourg plenary-session page carry the same wording. Recording by media representatives is separately "
        "governed by the Parliament's Rules Governing Recordings, which prohibit recording in restaurants and bars and where security equipment "
        "is installed. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (European Parliament, Visiting, The European Parliament Hemicycle, Security, read 2026-12-07): \"Photography "
                    "and filming are permitted inside the visitor area, but are prohibited in the security area and in the Hemicycle gallery "
                    "during plenary sessions as well as in restaurants and bars.\""),
    source="https://visiting.europarl.europa.eu/en/visitor-offer/brussels/hemicycle",
    publisher="European Parliament",
    via="https://visiting.europarl.europa.eu/en/visitor-offer/strasbourg/hemicycle-during-plenary-session",
)
add(
    name="Tweede Kamer (public gallery and house rules, The Hague)",
    id="tweede-kamer-house-rules",
    kind="legislature", scope="venue", country="NL", region="South Holland",
    geo="Tweede Kamer, The Hague",
    rules={"recording": "prohibited"},
    summary=(
        "The Tweede Kamer's House Rules (Huisregels) say that in the meeting rooms visitors to the public gallery store their luggage in lockers, "
        "may not wear sunglasses, head coverings (except religious headwear), political symbols or demonstration clothing, and must switch "
        "mobile phones off or to silent. Taking photos or making recordings from the public gallery is not permitted, and neither is photographing "
        "or recording the work surfaces of the furniture in the meeting rooms. It is also not permitted to record security measures such as the "
        "scanner lane at the visitor entrance, or in the restaurant (Statenlokaal). The Tweede Kamer records its debates, and visitors in the "
        "gallery may appear in the footage. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Tweede Kamer, Huisregels, Regels in de vergaderzalen, read 2026-12-07): \"Het is niet toegestaan om foto's te "
                    "nemen of opnamen te maken vanaf de publieke tribune.\""),
    source="https://www.tweedekamer.nl/huisregels",
    publisher="Tweede Kamer der Staten-Generaal",
)
add(
    name="Congreso de los Diputados (public galleries, Madrid)",
    id="congreso-de-los-diputados-public-galleries",
    kind="legislature", scope="venue", country="ES", region="Madrid",
    geo="Congreso de los Diputados, Madrid",
    rules={"recording": "prohibited"},
    summary=(
        "The Congreso de los Diputados' Reglamento (Art. 98.4) provides that nobody may make graphic or sound recordings "
        "(\"grabaciones gráficas o sonoras\") inside the Chamber's premises without the corresponding credential, and that "
        "recordings of sittings of parliamentary bodies also need the authorisation of the body's President. The Chamber's "
        "page on access to the public galleries (Acceso a las tribunas de público), in its instructions for groups attending "
        "plenary sessions, likewise says that once they are in the parliamentary building they must refrain from taking "
        "photographs or making recordings (\"se abstendrán de tomar fotografías o de realizar grabaciones\"). Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Reglamento del Congreso, Art. 98.4, read 2026-12-07 on congreso.es/es/cem/tit4 and in the official PDF "
                    "at congreso.es/webpublica/ficherosportal/reglam_congreso.pdf): \"Nadie podrá, sin la correspondiente credencial, realizar "
                    "grabaciones gráficas o sonoras dentro de las dependencias de la Cámara.\" Official text (Acceso a las tribunas de público, "
                    "read 2026-12-07): \"UNA VEZ SE ENCUENTREN EN SEDE PARLAMENTARIA SE ABSTENDRÁN DE TOMAR FOTOGRAFÍAS O DE REALIZAR GRABACIONES\"."),
    source="https://www.congreso.es/es/cem/tit4",
    publisher="Congreso de los Diputados",
    via="https://www.congreso.es/es/cem/tribunas",
)

add(
    name="Sveriges riksdag (photography rules in the Riksdag's premises)",
    id="sveriges-riksdag-photography-rules",
    kind="legislature", scope="venue", country="SE", region="Stockholm",
    geo="Riksdag, Stockholm",
    rules={"recording": "restricted"},
    summary=(
        "The Riksdag's regulation on photography in its premises (RFS 2006:5, as amended to 2021) defines photography as still images and also "
        "recording or transmitting moving images. In the plenary chamber photography may take place from specially designated places, otherwise "
        "only by agreement with the Speaker; flash is not allowed; notes and documents on members' desks may not be photographed; equipment may "
        "not be placed outside the photo windows or railings of the public gallery, press gallery and balconies. Photography is not allowed "
        "through the glass doors of the chamber office corridor, nor in the caf\u00e9, restaurants and children's activity rooms, and photography "
        "for feature films, advertising and other non-news production is not allowed. The Speaker may allow other cases or add limits for security reasons. "
        "Committee rooms are covered by other rules. Smart glasses are not named."
    ),
    status="in_force", date="2021-06-04",
    lifecycle_note=("Official text (Riksdagsf\u00f6rvaltningen, F\u00f6reskrift om fotografering m.m. i riksdagens lokaler, RFS 2006:5, amended to RFS 2021:1, "
                    "read 2026-12-07), 4 \u00a7: \"Fotografering f\u00e5r ske fr\u00e5n s\u00e4rskilt anvisade platser.\" and 13 \u00a7: \"I kaf\u00e9et, "
                    "restaurangerna och barnverksamhetens lokaler f\u00e5r fotografering inte ske.\""),
    source=("https://www.riksdagen.se/sv/dokument-och-lagar/dokument/foreskrifter-i-riksdagsforvaltningens-forfattningssamling/"
            "foreskrift-om-fotografering-m-m-i-riksdagens_gud45f294/"),
    publisher="Sveriges riksdag (Riksdagsf\u00f6rvaltningen)",
)
add(
    name="Austrian Parliament, Vienna (Internal Rules for the Parliament Buildings)",
    id="austrian-parliament-internal-rules",
    kind="legislature", scope="venue", country="AT", region="Vienna",
    geo="Austrian Parliament Building, Vienna",
    rules={"recording": "restricted"},
    summary=(
        "The Austrian Parliament's Internal Rules for the Parliament Buildings (Hausordnung) say the President of the National Council authorises "
        "sound and image recordings during sittings, or issues guidelines instead. The guidelines allow such recordings at National Council and "
        "Federal Assembly sittings if the dignity of the bodies is preserved, parliamentary business is not disturbed, calm and order on the "
        "balcony and gallery are kept, legal requirements (copyright, personality rights, data protection) are met and the contents of personal "
        "documents and screens are not recorded legibly; the presiding President can restrict or prohibit recordings at any time. In the "
        "generally accessible rooms of the buildings recordings are allowed under similar conditions. Telephone calls during sittings are "
        "permitted only as needed for parliamentary business. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Parlament \u00d6sterreich, Richtlinien betreffend Ton- und Bildaufnahmen im Rahmen von Sitzungen, read 2026-12-07): "
                    "\"Der vorsitzf\u00fchrende Pr\u00e4sident bzw. die vorsitzf\u00fchrende Pr\u00e4sidentin kann Ton- und Bildaufnahmen jederzeit "
                    "einschr\u00e4nken oder untersagen.\" The Internal Rules (sections 21 and 23) are on the linked page."),
    source="https://www.parlament.gv.at/en/explore/making-laws/legal-bases/internal-rules-for-the-parliament-buildings/index.html",
    publisher="Parlament \u00d6sterreich",
    via="https://www.parlament.gv.at/verstehen/nationalrat/rechtsgrundlagen/richtlinien-ton-bild-sitzungen/index.html",
)
add(
    name="Houses of the Oireachtas, Leinster House (mobile phones and photography)",
    id="oireachtas-leinster-house-phone-photography-rules",
    kind="legislature", scope="venue", country="IE", region="Dublin",
    geo="Leinster House, Dublin",
    rules={"recording": "prohibited"},
    summary=(
        "The Dail Procedure Guide's Parliamentary Decorum page says the use of mobile phones for taking photographs within the buildings of "
        "Leinster House is strictly prohibited, and that photographing Members on Leinster Lawn and in the Kildare Street courtyard is prohibited "
        "unless the Members approve in advance. Use of mobile phones is strictly prohibited in the Dail and Seanad Chambers, in committee rooms when a committee is "
        "sitting and in the Library Reading Room, and elsewhere persons other than Members may use them only in silent mode in listed areas. Electronic devices may only be "
        "used in silent mode and, where possible, switched off in the Chamber. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Houses of the Oireachtas, Procedure Guide, Parliamentary Decorum, read 2026-12-07): \"The use of mobile phones "
                    "for the taking of photographs within the buildings of Leinster House is strictly prohibited.\""),
    source="https://www.oireachtas.ie/en/procedure-guide-dail/rules-and-decorum/parliamentary-decorum/",
    publisher="Houses of the Oireachtas",
)
add(
    name="Scottish Parliament, Holyrood (visitor behaviour policy)",
    id="scottish-parliament-visitor-behaviour-policy",
    kind="legislature", scope="venue", country="GB", region="Scotland",
    geo="Scottish Parliament, Holyrood, Edinburgh",
    rules={"recording": "prohibited"},
    summary=(
        "The Scottish Parliament's visitor behaviour policy (last updated October 2025) says that, for visits to see parliamentary business, "
        "visitors must switch all electronic devices off and secure them as instructed by parliamentary staff, and must not take photos, videos "
        "or recordings during meetings. Prior permission is needed to paint, sketch or draw. Visitors who breach the policy can be removed and "
        "excluded from the public galleries for a period. Smart glasses are not named."
    ),
    status="in_force", date="2025-10-01",
    lifecycle_note=("Official text (Scottish Parliament, Plan your visit, Visitor behaviour policy, last updated October 2025, read 2026-12-07): "
                    "\"switch all electronic devices off, and secure them as instructed by parliamentary staff\" and \"do not take photos, videos "
                    "or recordings during meetings\". The date is the page's own 'last updated' month."),
    source="https://www.parliament.scot/visit/plan-your-visit?tab=Visitor+behaviour+policy",
    publisher="Scottish Parliament",
)
add(
    name="Swiss Parliament, Bundeshaus Bern (visitors and galleries)",
    id="swiss-parliament-bundeshaus-visitors",
    kind="legislature", scope="venue", country="CH", region="Bern",
    geo="Bundeshaus, Bern",
    rules={"recording": "restricted"},
    summary=(
        "The Swiss Parliament's visitor information says that in the Bundeshaus photography is allowed without flash but filming is not, and that "
        "from the galleries (Tribunen) of the National Council and Council of States neither photographing nor filming is allowed. Mobile phones "
        "must be set to silent. Only a small handbag (maximum 21 x 15 cm) is allowed on the galleries, and lockers are available at the visitor "
        "entrance. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Parlament.ch, Wichtige Informationen f\u00fcr Besuche w\u00e4hrend der Sessionen, read 2026-12-07): \"Im "
                    "Geb\u00e4ude darf fotografiert (ohne Blitz) werden, filmen ist nicht erlaubt. Von den Tribünen aus ist Fotografieren und "
                    "Filmen nicht erlaubt.\""),
    source="https://www.parlament.ch/de/services/besuch-im-bundeshaus/wichtige-informationen-besuche-waehrend-sessionen",
    publisher="Das Schweizer Parlament",
    via="https://www.parlament.ch/centers/documents/de/Regeln%20f%c3%bcr%20den%20Zutritt_DE.pdf",
)
add(
    name="Parliament of Canada (public galleries of the House of Commons and Senate)",
    id="parliament-of-canada-public-galleries",
    kind="legislature", scope="venue", country="CA", region="Ontario",
    geo="Parliament Hill, Ottawa",
    rules={"recording": "prohibited"},
    summary=(
        "Visit Canada's Parliament says that some items are not permitted in the public galleries, including cameras, recording devices, "
        "binoculars, umbrellas, overcoats, bags and parcels, and points to the Parliamentary Protective Service for the full list of restricted "
        "items. Visitors must pass security screening, may bring one bag smaller than 35.5 x 30.5 x 19 cm, and may not read, write or speak "
        "during debates. For the House of Commons at West Block the visit page adds that photography and videos are permitted for personal use only, "
        "and that flash photography, large filming equipment and professional-grade cameras are prohibited. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (Visit Canada's Parliament, Attend Debates and Committees, Visitor Guidelines, read 2026-12-07): \"Some items are "
                    "not permitted in the public galleries, including cameras, recording devices, binoculars, umbrellas, overcoats, bags and "
                    "parcels.\""),
    source="http://visit.parl.ca/en/visit/debatesandcommittees",
    publisher="Library of Parliament (Visit Canada's Parliament)",
    via="https://visit.parl.ca/en/hoc",
)

# ---------------- Courts ----------------
add(
    name="Court of Justice of the European Union, Luxembourg (visitors' rules)",
    id="court-of-justice-of-the-european-union-visitors",
    kind="court", scope="venue", country="LU", region="Luxembourg",
    geo="Court of Justice of the European Union, Kirchberg, Luxembourg",
    rules={"recording": "prohibited"},
    summary=(
        "The Court of Justice of the European Union's security rules and rules of conduct for visitors say that in courtrooms visitors must be "
        "seated before a public hearing starts, remain silent during oral arguments, and not eat or drink; that photography and recording of "
        "the proceedings are prohibited; and that mobile phones must be switched off to avoid interference with the interpretation equipment. All "
        "bags are checked on arrival and visitors wear identification badges and may only enter the areas in their visit programme. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (CURIA, Security rules and rules of conduct, Courtroom etiquette, read 2026-12-07): \"Photography and recording "
                    "of the proceedings are prohibited.\""),
    source="https://curia.europa.eu/site/jcms/qua2_6314/en/security-rules-and-rules-of-conduct",
    publisher="Court of Justice of the European Union",
)
add(
    name="European Court of Human Rights, Strasbourg (public hearings)",
    id="european-court-of-human-rights-public-hearings",
    kind="court", scope="venue", country="FR", region="Grand Est",
    geo="European Court of Human Rights, Strasbourg",
    rules={"recording": "prohibited"},
    summary=(
        "The European Court of Human Rights' Rules of security and conduct at the public hearing say that no telephones or laptop computers may "
        "be used during the hearing and that photography or recording of the hearing is prohibited. Entry to the courtroom after the start of "
        "oral submissions is not permitted, persons in the courtroom must remain seated and silent, no food or drink may be brought in, and "
        "the building has no cloakroom or left-luggage facilities. The President may order the removal of anyone disturbing the proceedings. "
        "Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (ECHR, Rules of security and conduct at the public hearing, read 2026-12-07): \"No telephones or laptop "
                    "computers may be used during the hearing; photography or recording of the hearing is prohibited.\""),
    source="https://www.echr.coe.int/documents/d/echr/Hearing_Rules_security_conduct_ENG",
    publisher="European Court of Human Rights (Council of Europe)",
    via="https://www.echr.coe.int/visitors",
)
add(
    name="International Criminal Court, The Hague (visitors and courtroom gallery)",
    id="international-criminal-court-visitors",
    kind="court", scope="venue", country="NL", region="South Holland",
    geo="International Criminal Court, The Hague",
    rules={"recording": "prohibited"},
    summary=(
        "The International Criminal Court's Rules of Decorum for visitors say that audio recording, filming or photographing is prohibited within "
        "the Court's building, and that coats, bags and all types of electronic devices are not allowed in the Courtroom Gallery and must be "
        "stored in lockers. Visitors must dress appropriately, wear their visitor badge visibly, and follow directions given by the Chamber for "
        "the gallery. People under 16 are not allowed in the gallery while Court is in session without prior written authorisation of the "
        "relevant Chamber. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (ICC, Rules of Decorum, read 2026-12-07): \"Audio recording, filming, or photographing is prohibited within the "
                    "Court's building.\" and \"Coats, bags and all type of electronic devices are not allowed in the Courtroom Gallery.\""),
    source="https://www.icc-cpi.int/visit/rules-of-decorum",
    publisher="International Criminal Court",
)
add(
    name="International Court of Justice, Peace Palace (attending a hearing)",
    id="international-court-of-justice-attending-a-hearing",
    kind="court", scope="venue", country="NL", region="South Holland",
    geo="Peace Palace, The Hague",
    rules={"recording": "prohibited"},
    summary=(
        "The International Court of Justice's page on attending a hearing says photography is strictly prohibited, and that large bags, "
        "backpacks and electronic equipment are not permitted. Entry to the Peace Palace is allowed only to attend the hearing, not for a tour, and "
        "visitors must leave immediately after the sitting. Security staff may refuse access without giving reasons. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (ICJ, Attending a hearing/sitting, read 2026-12-07): \"Photography is strictly prohibited.\" and \"Large bags, "
                    "backpacks and electronic equipment are not permitted.\""),
    source="https://www.icj-cij.org/attending-a-hearing",
    publisher="International Court of Justice",
)
add(
    name="Supreme Court of the United Kingdom (visitors and courtrooms)",
    id="supreme-court-of-the-united-kingdom-visitors",
    kind="court", scope="venue", country="GB", region="England",
    geo="Supreme Court of the United Kingdom, Parliament Square, London",
    rules={"recording": "restricted"},
    summary=(
        "The UK Supreme Court's Plan your visit page says visitors may take photos in the public areas and in the exhibition area, but may not "
        "take any photos or recordings in the courtroom while a hearing is taking place; security officers may ask visitors to delete photos "
        "before leaving. Visitors may text or use text-based communication from a courtroom, with devices on silent. Laptops are not permitted and mobile "
        "devices may not be used to make or receive calls. The Court says it is exempt from the statutory broadcasting and photography "
        "prohibitions that apply elsewhere in England and Wales, and live-broadcasts its hearings. Smart glasses are not named."
    ),
    status="in_force",
    lifecycle_note=("Official text (UK Supreme Court, Plan your visit, read 2026-12-07): \"you are not permitted to take any photos or recordings in the "
                    "courtroom while a hearing is taking place.\""),
    source="https://supremecourt.uk/visit-the-court/plan-your-visit",
    publisher="The Supreme Court of the United Kingdom",
)
add(
    name="Supreme Court of the United States (courtroom and grounds)",
    id="supreme-court-of-the-united-states-visitors",
    kind="court", scope="venue", country="US", region="District of Columbia",
    geo="Supreme Court of the United States, Washington, D.C.",
    rules={"recording": "prohibited", "drones": "prohibited"},
    summary=(
        "The Supreme Court's Prohibited Items page says electronic devices of any kind (laptops, cameras, video recorders, cell phones, tablets, "
        "smart watches, etc.) are strictly prohibited in the Courtroom while Court is in session, along with food and drink, bags, hats, "
        "overcoats and sunglasses. Its visitor guidelines say visitors may take non-flash photographs and videos for personal use in the public "
        "portions of the ground and first floors, that photography and audio/video recording is not permitted inside the Courtroom at any "
        "time, and that the use of drones or other unmanned aerial devices is prohibited on the grounds of the Supreme Court Building. "
        "Smart glasses are not named; electronic devices of any kind are covered."
    ),
    status="in_force",
    lifecycle_note=("Official text (Supreme Court of the United States, Visitor Guidelines and Prohibited Items, read 2026-12-07): \"Photography and "
                    "audio/video recording is not permitted inside the Courtroom at any time.\" and \"The use of drones or other unmanned aerial "
                    "devices is prohibited on the grounds of the Supreme Court Building.\""),
    source="https://www.supremecourt.gov/visiting/visitorguidelines.aspx",
    publisher="Supreme Court of the United States",
    via="https://www.supremecourt.gov/visiting/prohibited-items.aspx",
)
