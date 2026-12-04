// Test runner: prints the helper's results for test/points.json as JSON (compare.py checks them).
import org.json.JSONArray
import org.json.JSONObject
import org.openplacerules.OpenPlaceRules
import java.io.File

fun main(args: Array<String>) {
    val pts = JSONArray(File(args[0]).readText())
    val out = JSONObject()
    for (i in 0 until pts.length()) {
        val p = pts.getJSONArray(i)
        val byRadius = JSONObject()
        for (r in listOf(150.0, 300.0)) {
            val t = System.nanoTime()
            val res = OpenPlaceRules.check(p.getDouble(1), p.getDouble(2), r)
            val arr = JSONArray()
            for (x in res) arr.put(JSONObject()
                .put("id", x.id).put("name", x.name).put("applies_here", x.appliesHere).put("match", x.match)
                .put("distance_m", x.distanceMeters).put("camera_glasses", x.cameraGlasses ?: JSONObject.NULL)
                .put("recording", x.recording ?: JSONObject.NULL).put("ai_capture", x.aiCapture ?: JSONObject.NULL)
                .put("source", x.sourceUrl ?: JSONObject.NULL).put("site", x.siteName ?: JSONObject.NULL))
            byRadius.put(r.toInt().toString(), JSONObject().put("seconds", (System.nanoTime() - t) / 1e9).put("results", arr))
        }
        out.put(p.getString(0), byRadius)
    }
    println(out.toString(1))
}
