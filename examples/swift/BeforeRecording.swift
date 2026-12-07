// Before you start recording: an advisory check that warns the wearer and leaves the choice to them.
func beforeRecording(lat: Double, lon: Double, warn: (String) -> Void) async {
    guard let result = try? await OpenPlaceRules.lookup(lat: lat, lon: lon, radiusMeters: 150) else { return } // invalid coordinate
    func flagged(_ v: String?) -> Bool { v == "prohibited" || v == "restricted" }
    let hits = result.rules.filter { $0.appliesHere && (flagged($0.cameraGlasses) || flagged($0.recording) || flagged($0.aiCapture)) }
    for r in hits {
        warn("Heads-up: \(r.name) lists camera glasses \(r.cameraGlasses ?? "unspecified"), recording \(r.recording ?? "unspecified"). Source: \(r.sourceURL?.absoluteString ?? "n/a")")
    }
    // result.unknown says why nothing applies: "lookup_error" (could not check: retry), "tile_not_listed" or "no_matching_rule".
    if result.reason == "lookup_error" { warn("Could not check the published rules here (try again). That does not mean it is allowed.") }
    // No match, or a failed lookup, never means allowed: signs and local law still apply. The wearer decides.
}
