// Offline fixture test for the Kotlin helper: every unknown carries a reason. Run via unknown_reason.sh.
// A local HTTP server plays the API: the same coordinate and the same 404 tile response in every case, only the index
// changes (unknown_reason_fixtures.json is shared with the Python, TypeScript and Swift tests).
import com.sun.net.httpserver.HttpServer
import org.json.JSONArray
import org.json.JSONObject
import org.openplacerules.OpenPlaceRules
import java.io.File
import java.net.InetSocketAddress

var failed = 0
fun check(name: String, ok: Boolean, detail: String = "") {
    if (ok) println("ok   $name") else { failed++; println("FAIL $name $detail") }
}

fun main(args: Array<String>) {
    val fix = JSONObject(File(args[0]).readText())
    val cases = fix.getJSONArray("cases")
    val point = fix.getJSONObject("point")
    val lat = point.getDouble("lat"); val lng = point.getDouble("lng")
    val tile404 = fix.getJSONObject("tile_404")

    var current: JSONObject = cases.getJSONObject(0)
    val requests = ArrayList<String>()
    val server = HttpServer.create(InetSocketAddress("127.0.0.1", 0), 0)
    server.createContext("/") { ex ->
        val path = ex.requestURI.path.removePrefix("/api/v1")
        synchronized(requests) { requests += path }
        val spec = when {
            path == "/near/index.json" -> current.getJSONObject("index")
            Regex("^/near/-?\\d+/-?\\d+\\.json$").matches(path) -> current.optJSONObject("tile") ?: tile404
            else -> JSONObject().put("status", 404)
        }
        val status = spec.getInt("status")
        val body = (if (spec.has("raw")) spec.getString("raw") else if (spec.has("body")) spec.getJSONObject("body").toString() else "{}").toByteArray()
        ex.responseHeaders.add("Content-Type", "application/json")
        ex.sendResponseHeaders(status, if (status == 200) body.size.toLong() else -1)
        if (status == 200) ex.responseBody.use { it.write(body) } else ex.close()
    }
    server.start()
    OpenPlaceRules.baseUrl = "http://127.0.0.1:${server.address.port}/api/v1"
    OpenPlaceRules.retryDelaysMs = longArrayOf(0, 0)

    fun run(c: JSONObject): org.openplacerules.LookupResult {
        current = c
        synchronized(requests) { requests.clear() }
        OpenPlaceRules.clearCache()
        return OpenPlaceRules.lookup(lat, lng)
    }
    fun tilesRequested() = synchronized(requests) {
        requests.filter { it != "/near/index.json" }.map { it.removePrefix("/near/").removeSuffix(".json") }.sorted()
    }

    for (i in 0 until cases.length()) {
        val c = cases.getJSONObject(i)
        val x = c.getJSONObject("expect")
        val r = run(c)
        val wantTiles = (0 until x.getJSONArray("tiles_requested").length()).map { x.getJSONArray("tiles_requested").getString(it) }
        val wantVersion = if (x.isNull("index_version")) null else x.getString("index_version")
        val wantGen = if (x.isNull("index_generated_at")) null else x.getString("index_generated_at")
        val ok = r.unknown && r.reason == x.getString("reason") && r.retryable == x.getBoolean("retryable") &&
            tilesRequested() == wantTiles && r.indexVersion == wantVersion && r.indexGeneratedAt == wantGen &&
            r.tile == fix.getString("own_tile") && r.rules.isEmpty() &&
            (if (x.getString("reason") == "lookup_error") !r.error.isNullOrEmpty() else r.error == null) &&
            r.disclaimer.contains("not legal advice")
        check(c.getString("name"), ok, "got reason=${r.reason} retryable=${r.retryable} tiles=${tilesRequested()} index=${r.indexVersion}/${r.indexGeneratedAt} error=${r.error}")
    }

    val a = run(cases.getJSONObject(0)).reason; val b = run(cases.getJSONObject(1)).reason
    check("same 404 tile: the reason follows the index (lists it -> lookup_error, does not -> tile_not_listed)", a == "lookup_error" && b == "tile_not_listed", "$a / $b")

    val c503 = (0 until cases.length()).map { cases.getJSONObject(it) }.first { it.getString("name").endsWith("HTTP 503 on every try") }
    run(c503)
    check("unreadable index: retried 3 times, then no tile is requested", synchronized(requests) { requests.toList() } == List(3) { "/near/index.json" }, requests.toString())

    // check() keeps its contract: a list, and an exception (never an empty list) when the registry could not be read.
    current = c503; OpenPlaceRules.clearCache()
    val threw = try { OpenPlaceRules.check(lat, lng); false } catch (e: org.openplacerules.OpenPlaceRulesException) { true }
    check("check() throws on a lookup_error instead of returning an empty list", threw)
    current = cases.getJSONObject(1); OpenPlaceRules.clearCache()
    check("check() returns an empty list for tile_not_listed (use lookup() for the reason)", OpenPlaceRules.check(lat, lng).isEmpty())

    server.stop(0)
    if (failed > 0) { println("$failed FAILED"); kotlin.system.exitProcess(1) } else println("ALL CHECKS PASSED")
}
