// Before you start recording: an advisory check that warns the wearer and leaves the choice to them.
// Call from a background thread (e.g. withContext(Dispatchers.IO)).
fun beforeRecording(lat: Double, lon: Double, warn: (String) -> Unit) {
    val result = OpenPlaceRules.lookup(lat, lon, 150.0)
    val flagged = result.rules.filter { it.appliesHere && listOf(it.cameraGlasses, it.recording, it.aiCapture).any { v -> v == "prohibited" || v == "restricted" } }
    for (r in flagged) {
        warn("Heads-up: ${r.name} lists camera glasses ${r.cameraGlasses ?: "unspecified"}, recording ${r.recording ?: "unspecified"}. Source: ${r.sourceUrl ?: "n/a"}")
    }
    // result.unknown says why nothing applies: "lookup_error" (could not check: retry), "tile_not_listed" or "no_matching_rule".
    if (result.reason == "lookup_error") warn("Could not check the published rules here (try again). That does not mean it is allowed.")
    // No match, or a failed lookup, never means allowed: signs and local law still apply. The wearer decides.
}
