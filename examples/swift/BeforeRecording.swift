// Before you start recording: an advisory check that warns the wearer and leaves the choice to them.
func beforeRecording(lat: Double, lon: Double, warn: (String) -> Void) async {
    let rules = (try? await OpenPlaceRules.check(lat: lat, lon: lon, radiusMeters: 150)) ?? []
    func flagged(_ v: String?) -> Bool { v == "prohibited" || v == "restricted" }
    let hits = rules.filter { $0.appliesHere && (flagged($0.cameraGlasses) || flagged($0.recording) || flagged($0.aiCapture)) }
    for r in hits {
        warn("Heads-up: \(r.name) lists camera glasses \(r.cameraGlasses ?? "unspecified"), recording \(r.recording ?? "unspecified"). Source: \(r.sourceURL?.absoluteString ?? "n/a")")
    }
    // No match, or a failed lookup, never means allowed: signs and local law still apply. The wearer decides.
}
