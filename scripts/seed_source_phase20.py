"""Phase 20 (2026-12-07): C.D. Cal. General Order 26-14 (smart glasses) and NYC Parks aviation / model-aircraft rules.
Each read from its official page or order on 2026-12-07. Summaries say only what the source says; anything else is "not stated"."""
E = []

def add(**kw):
    E.append(kw)

add(
    name="U.S. District Court for the Central District of California",
    id="u-s-district-court-for-the-central-district-of-california",
    kind="court",
    scope="multi_site",
    country="US",
    region="California",
    geo="Los Angeles, California, USA",
    rules={"camera_glasses": "prohibited"},
    summary=(
        "General Order No. 26-14 of the U.S. District Court for the Central District of California, "
        "approved and filed 4 December 2026 and signed by Chief Judge Dolly M. Gee, supersedes General Order No. 06-06. "
        "It prohibits smart glasses and other wearable devices designed or configured for discreet audio or video recording "
        "from all courthouses and other locations in which court business and proceedings are conducted, except as expressly "
        "authorized by the Court. For purposes of the Order, “smart glasses” means eyeglasses or other eyewear equipped with "
        "technology capable of capturing photographs, recording video, or recording audio, regardless of the manufacturer, "
        "make, model, or type of embedded technology. The prohibition applies regardless of whether the recording or "
        "transmission capabilities of the device are activated or in use. The Order also requires wireless communication "
        "devices (including mobile phones, laptop computers and tablets, smart watches, and other wearable electronic devices "
        "that are capable of sending or receiving text or pictures, or of recording or transmitting sounds, images, or movies) "
        "to be turned off while in any courtroom or during any jury deliberation, unless the judge presiding otherwise orders; "
        "individual judges may elect to bar all wireless communication devices from their courtrooms. The Order supplements "
        "Local Rule 83-6 and is not to be construed to limit that rule or a judge’s authority to impose additional restrictions "
        "in the judge’s courtroom. At the direction of a Court Security Officer conducting security screening, a person seeking "
        "entry may be required to submit eyeglasses or other wearable electronic devices for screening; any device determined "
        "to be prohibited under the Order shall not be permitted into the courthouse, and any device found in violation may be "
        "confiscated or rendered inaccessible to the user while inside the courthouse. The United States Marshal for the Central "
        "District of California is authorized to enforce the Order. A person found to have violated it may be held in contempt "
        "of Court, cited, and/or expelled from the courthouse; a person whose courthouse access has been restricted may petition "
        "the Chief Judge for reinstatement of access, subject to such conditions as the Court may impose."
    ),
    status="in_force",
    date="2026-12-04",
    lifecycle_note=(
        "Official text (General Order No. 26-14, Date of Approval by the Court and Date of Filing by the Clerk 4 December 2026, "
        "signed by the Chief United States District Judge, read 2026-12-07 on cacd.uscourts.gov): \"Notwithstanding the foregoing, "
        "smart glasses and other wearable devices designed or configured for discreet audio or video recording are prohibited from "
        "all courthouses and other locations in which court business and proceedings are conducted, except as expressly authorized "
        "by the Court. For purposes of this Order, “smart glasses” means eyeglasses or other eyewear equipped with technology "
        "capable of capturing photographs, recording video, or recording audio, regardless of the manufacturer, make, model, or "
        "type of embedded technology. The prohibition applies regardless of whether the recording or transmission capabilities of "
        "the device are activated or in use.\""
    ),
    source="https://www.cacd.uscourts.gov/sites/default/files/documents/GO-26-14.pdf",
    publisher="U.S. District Court, Central District of California",
)

add(
    name="New York City Parks (aviation and model aircraft)",
    id="new-york-city-parks-aviation-and-model-aircraft",
    kind="park",
    scope="organization",
    country="US",
    region="New York",
    rules={"drones": "restricted"},
    summary=(
        "New York City Department of Parks and Recreation rules (56 RCNY) prohibit a person from voluntarily bringing, landing "
        "or causing to alight within or upon any park any airplane, hot air balloon, parachute, hang glider, or other aerial "
        "craft or device, except that certain areas may be designated appropriate landing places for medical evacuation "
        "helicopters (56 RCNY section 1-04(e)(2)). Doing so with an aerial craft or device that endangers any person or property "
        "is a misdemeanor (section 1-04(e)(1)). For this subdivision, “voluntarily” means anything other than a forced landing "
        "caused by mechanical or structural failure of the aircraft or other aerial device (section 1-04(e)(3)). Separately, "
        "no person shall engage in any toy or model aviation, model boating, model automobiling, or activity involving other "
        "similar devices except at such times and at such places designated or maintained for such purposes; a violation of that "
        "paragraph is a misdemeanor (56 RCNY section 1-05(r)(2)). The rules do not use the word “drone”. Recording and camera "
        "glasses are not stated. NYC Parks’ official Model Aircraft Fields page "
        "(https://www.nycgovparks.org/facilities/modelaircraftfields), read the same day, lists five designated fields: "
        "Calvert Vaux Park (26th Avenue and Cropsey Avenue); Marine Park (Gerritsen Avenue between Seba and Lois avenues, "
        "behind the Seba Playground/skate park); Flushing Meadows Corona Park (Van Wyck Expressway by Meadow Lake); "
        "Forest Park (Jackie Robinson Parkway and Forest Parkway); and La Tourette Park (Marsh Avenue off Richmond Avenue)."
    ),
    status="in_force",
    lifecycle_note=(
        "Official text (56 RCNY section 1-04(e), Prohibited Uses, and section 1-05(r)(2), Area use restrictions, read 2026-12-07 "
        "on nycgovparks.org): \"No person shall voluntarily bring, land or cause to alight within or upon any park, any airplane, "
        "hot air balloon, parachute, hang glider, or other aerial craft or device, except that certain areas may be designated "
        "appropriate landing places for medical evacuation helicopters.\" and \"No person shall engage in any toy or model aviation, "
        "model boating, model automobiling, or activity involving other similar devices except at such times and at such places "
        "designated or maintained for such purposes. Violation of this paragraph constitutes a misdemeanor.\" The Model Aircraft "
        "Fields list is from https://www.nycgovparks.org/facilities/modelaircraftfields, also read 2026-12-07."
    ),
    source="https://www.nycgovparks.org/rules/section-1-04",
    publisher="New York City Department of Parks and Recreation",
)
