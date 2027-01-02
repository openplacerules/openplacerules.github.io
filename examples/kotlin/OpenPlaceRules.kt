// OpenPlaceRules.kt: single-file Kotlin helper for the OpenPlaceRules static JSON API (v1).
// Copy this file into your Android app (or any JVM project). HTTP uses java.net.HttpURLConnection
// (no OkHttp needed). JSON uses org.json, which is built into Android; on a plain JVM add
// org.json:json (e.g. implementation("org.json:json:20240303")). No key, no sign-up.
//
// What it does: given a position, it reads the public 1°×1° "near" tiles around it
// (https://openplacerules.org/api/v1/near/{floor(lat)}/{floor(lon)}.json, empty tiles are 404), then the
// full record of each candidate (https://openplacerules.org/api/v1/places/{id}.json) for its geometry,
// listed sites, reach and source link. It then applies the same point rules as the registry's own
// lookup (lib/core.js, used by the MCP tool check_place_rules):
//   - a mapped circle or polygon counts when the point is inside it;
//   - a venue point with no mapped area counts within 150 m (or its own sourced location.reach_m);
//   - chains and operators ("applies_at": "own_sites") count only at their listed sites
//     (within 150 m of the site point, or inside the site's mapped outline);
//   - only in-force entries decide (proposed, starts_soon and expired entries are ignored).
// `radiusMeters` widens the search: entries whose map point (or listed site) is within that distance
// are returned too, with `appliesHere == false`, as "nearby" context.
//
// Blocking network calls: run check() / lookup() off the main thread (e.g. Dispatchers.IO).
//
// Unknown never means allowed, and it says why. lookup() returns a LookupResult: `unknown` is true when no entry
// applies at the point, and then `reason` is one of
//   "tile_not_listed"   the index (near/index.json) loaded and does not list the point's tile; indexVersion and
//                       indexGeneratedAt say which index. Not retryable.
//   "lookup_error"      a file needed could not be read after 3 tries (network, 5xx, bad JSON, or a listed tile that
//                       answers 404); retryable = true, `error` says what failed.
//   "no_matching_rule"  the tile loaded and no in-force entry applies at the point.
// The index is read first and only tiles it lists are requested; if it cannot be read, no tile is requested at all.
// check() keeps returning the list of rules (an empty list is NOT "allowed": use lookup() to see why) and throws
// OpenPlaceRulesException on a lookup_error.
//
// Advisory only. Information only, not legal advice or permission. An activity that is not listed is
// unspecified and never means allowed. Local law and signs on site come first. The wearer stays in control.
// Code: MIT (The OpenPlaceRules contributors). Data: ODbL-1.0, credit "OpenPlaceRules" and keep source links.

package org.openplacerules

import org.json.JSONArray
import org.json.JSONException
import org.json.JSONObject
import java.io.IOException
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone
import kotlin.math.abs
import kotlin.math.asin
import kotlin.math.cos
import kotlin.math.floor
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sin
import kotlin.math.sqrt

/** One registry entry near (or covering) the queried point. */
data class PlaceRule(
    val id: String,
    val name: String,
    /** "allowed", "restricted", "prohibited", or null when the source says nothing about it (unspecified, not allowed). */
    val cameraGlasses: String?,
    val recording: String?,
    val aiCapture: String?,
    /** The public source the rule was taken from (keep this link when you show the rule). */
    val sourceUrl: String?,
    /** Distance in metres to the entry's map point (or to the matched listed site). 0 when inside a mapped polygon. */
    val distanceMeters: Double,
    /** True when the queried point is inside the entry's area, reach or a listed site: the entry applies here. */
    val appliesHere: Boolean,
    /** How it matched: "polygon", "circle", "near_point", "site", "site_outline", or "nearby" (within radiusMeters only). */
    val match: String,
    /** Name of the listed site that matched, for chains and operators. */
    val siteName: String?,
    /** All activities in the entry (also robots and drones). */
    val rules: Map<String, String>,
    val status: String,
    val ownerVerified: Boolean,
    val summary: String?,
    /** The entry's page on openplacerules.org. */
    val pageUrl: String?,
)

class OpenPlaceRulesException(message: String, val httpStatus: Int = 0) : IOException(message)

/**
 * Result of [OpenPlaceRules.lookup]. When [unknown] is true, [reason] says why; it is never "allowed".
 */
data class LookupResult(
    /** Entries that apply at the point, plus nearby context (see [PlaceRule.appliesHere]). Empty when the lookup failed. */
    val rules: List<PlaceRule>,
    /** True when no in-force entry applies at the point. Not the same as allowed. */
    val unknown: Boolean,
    /** null when an entry applies; else "tile_not_listed", "lookup_error" or "no_matching_rule". */
    val reason: String?,
    /** True for "lookup_error": the same call may succeed later. */
    val retryable: Boolean,
    /** The point's own 1°×1° tile key, "floor(lat)/floor(lon)". */
    val tile: String,
    /** Version and generation time of near/index.json as read; null when the index could not be read. */
    val indexVersion: String?,
    val indexGeneratedAt: String?,
    /** What failed, for "lookup_error". */
    val error: String?,
    val disclaimer: String = OpenPlaceRules.DISCLAIMER,
)

/**
 * Client with an in-memory cache of tiles and place files.
 * The site asks clients to cache: the data changes at most a few times a day.
 */
object OpenPlaceRules {
    /** Override only for testing against a mirror. */
    var baseUrl: String = "https://openplacerules.org/api/v1"
    var timeoutMs: Int = 15_000

    /** Waits in ms after a failed try: 3 tries, then 0.5 s, then 1.5 s. Transient 5xx, network errors and bad JSON are retried. */
    @JvmField var retryDelaysMs: LongArray = longArrayOf(500, 1500)

    const val DISCLAIMER = "Information only, not legal advice or permission. Reported entries come from public sources and are unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: https://openplacerules.org/terms.html"

    private val tiles = HashMap<String, List<TileRecord>>()
    private val places = HashMap<String, JSONObject>()
    private val indexes = HashMap<String, TileIndex>()

    fun clearCache() = synchronized(this) { tiles.clear(); places.clear(); indexes.clear() }

    /**
     * Place rules near a point, most relevant first. Blocking network call.
     * Returns entries that apply at the point (appliesHere = true), plus entries whose map point or
     * listed site is within radiusMeters of it (appliesHere = false).
     * An empty list is not "allowed": call [lookup] to see why nothing applies.
     * @throws OpenPlaceRulesException when the registry could not be read (a lookup_error).
     */
    @JvmStatic
    @JvmOverloads
    fun check(lat: Double, lon: Double, radiusMeters: Double = 150.0): List<PlaceRule> {
        val r = lookup(lat, lon, radiusMeters)
        if (r.reason == "lookup_error") throw OpenPlaceRulesException(r.error ?: "lookup failed")
        return r.rules
    }

    /**
     * Like [check], but never throws on a failed lookup and always says why nothing applies: see [LookupResult].
     * Reads near/index.json first and requests only the tiles it lists.
     */
    @JvmStatic
    @JvmOverloads
    fun lookup(lat: Double, lon: Double, radiusMeters: Double = 150.0): LookupResult {
        require(lat.isFinite() && lon.isFinite() && abs(lat) <= 90 && abs(lon) <= 180) { "invalid coordinate" }
        val radius = if (radiusMeters.isFinite()) max(0.0, radiusMeters) else 0.0
        val own = "${min(89, floor(lat).toInt())}/${Math.floorMod(floor(lon).toInt() + 180, 360) - 180}"
        var index: TileIndex? = null
        val out = ArrayList<PlaceRule>()
        try {
            // 0. The index first: only tiles it lists are ever requested. If it cannot be read, nothing else is.
            val idx = readIndex()
            index = idx

            // 1. Tile records from the listed tiles covering the point ± radius (at least the tile and its 8 neighbours).
            val records = ArrayList<TileRecord>()
            for (key in tileKeys(lat, lon, radius)) if (key in idx.tiles) records += tile(key)

            // 2. Distance from the query point to each record's map point (or listed site point).
            val best = LinkedHashMap<String, Pair<TileRecord, Double>>()
            for (r in records) {
                if (r.appliesAt == "own_sites" && r.match != "site") continue
                val pLat = r.lat ?: continue
                val pLon = r.lng ?: continue
                val d = haversine(lat, lon, pLat, pLon)
                val prev = best[r.id]
                if (prev != null && prev.second <= d) continue
                best[r.id] = r to d
            }

            // 3. Full record of each candidate (geometry, listed sites, reach, source link). Few per lookup.
            val today = today()
            for ((c, _) in best.values.sortedBy { it.second }) {
                val p = place(c.id)
                evaluate(p, lat, lon, radius, today)?.let { out += it }
            }
        } catch (e: LookupFailed) {
            return LookupResult(emptyList(), true, "lookup_error", true, own, index?.version, index?.generatedAt, e.message)
        }
        // Entries that apply here first; among them, those with a camera-glasses / recording / AI-capture
        // rule before drone- or robot-only entries; then by distance.
        val sorted = out.sortedWith(compareByDescending<PlaceRule> { it.appliesHere }
            .thenByDescending { glassesRelevant(it) }.thenBy { it.distanceMeters }.thenBy { it.name })
        val applies = sorted.any { it.appliesHere }
        val reason = if (applies) null else if (own in index.tiles) "no_matching_rule" else "tile_not_listed"
        return LookupResult(sorted, !applies, reason, false, own, index.version, index.generatedAt, null)
    }

    // ---- Fetching ----

    /** A file the answer depends on could not be read (after retries). Never turned into "allowed". */
    private class LookupFailed(message: String) : Exception(message)

    private class TileIndex(val version: String?, val generatedAt: String?, val tiles: Set<String>)

    private fun getOnce(url: String): String? {
        val conn = java.net.URI(url).toURL().openConnection() as HttpURLConnection
        try {
            conn.connectTimeout = timeoutMs
            conn.readTimeout = timeoutMs
            conn.setRequestProperty("User-Agent", "OpenPlaceRules-kotlin-example")
            conn.setRequestProperty("Accept", "application/json")
            val code = conn.responseCode
            if (code == 404) return null // empty tiles are not published
            if (code !in 200..299) throw OpenPlaceRulesException("HTTP $code for $url", code)
            return conn.inputStream.bufferedReader(Charsets.UTF_8).use { it.readText() }
        } finally {
            conn.disconnect()
        }
    }

    /** GET + parse. null for 404. Retries transient 5xx, network errors and unparseable bodies; other HTTP errors throw at once. */
    private fun getJson(url: String): JSONObject? {
        val delays = listOf(0L) + retryDelaysMs.toList()
        var last: Exception? = null
        for ((i, wait) in delays.withIndex()) {
            if (wait > 0) Thread.sleep(wait)
            try {
                val body = getOnce(url) ?: return null
                return JSONObject(body)
            } catch (e: OpenPlaceRulesException) {
                if (e.httpStatus !in listOf(500, 502, 503, 504)) throw e
                last = e
            } catch (e: IOException) {
                last = e
            } catch (e: JSONException) {
                last = e
            }
            if (i == delays.size - 1) break
        }
        throw last!!
    }

    /** A file that must exist: 404, network, 5xx and parse failures become LookupFailed. */
    private fun load(url: String, what: String): JSONObject =
        try { getJson(url) ?: throw LookupFailed("$what: HTTP 404") }
        catch (e: LookupFailed) { throw e }
        catch (e: Exception) { throw LookupFailed("$what: ${e.message}") }

    private class TileRecord(val id: String, val lat: Double?, val lng: Double?, val match: String?, val appliesAt: String?)

    /** near/index.json: {"version", "generated_at", "tiles": ["lat/lng", ...]}. */
    private fun readIndex(): TileIndex {
        synchronized(this) { indexes[baseUrl]?.let { return it } }
        val o = load("$baseUrl/near/index.json", "near/index.json")
        val arr = o.optJSONArray("tiles") ?: throw LookupFailed("near/index.json: no tiles list")
        val set = HashSet<String>()
        for (i in 0 until arr.length()) set += arr.optString(i)
        val idx = TileIndex(o.optStringOrNull("version"), o.optStringOrNull("generated_at"), set)
        synchronized(this) { indexes[baseUrl] = idx }
        return idx
    }

    private fun tile(key: String): List<TileRecord> {
        synchronized(this) { tiles[key]?.let { return it } }
        val o = load("$baseUrl/near/$key.json", "near/$key.json (listed in the index)")
        val list = ArrayList<TileRecord>()
        // The tile's separate "operators" list (chains without listed sites) is never used to decide.
        val arr = o.optJSONArray("places") ?: JSONArray()
        for (i in 0 until arr.length()) {
            val p = arr.getJSONObject(i)
            list += TileRecord(p.getString("id"), p.optDoubleOrNull("lat"), p.optDoubleOrNull("lng"),
                p.optStringOrNull("match"), p.optStringOrNull("applies_at"))
        }
        synchronized(this) { tiles[key] = list }
        return list
    }

    private fun place(id: String): JSONObject {
        synchronized(this) { places[id]?.let { return it } }
        val o = load("$baseUrl/places/${URLEncoder.encode(id, "UTF-8")}.json", "places/$id.json")
        val p = o.optJSONObject("place") ?: throw LookupFailed("places/$id.json: no place")
        synchronized(this) { places[id] = p }
        return p
    }

    // ---- Tiles ----

    private fun tileKeys(lat: Double, lon: Double, radiusMeters: Double): List<String> {
        val degLat = radiusMeters / 110_574.0
        val degLon = radiusMeters / max(111_320.0 * cos(Math.toRadians(lat)), 1.0)
        val y0 = max(-90, floor(lat - degLat).toInt() - 1)
        val y1 = min(89, floor(lat + degLat).toInt() + 1)
        val x0 = floor(lon - degLon).toInt() - 1
        val x1 = floor(lon + degLon).toInt() + 1
        val keys = LinkedHashSet<String>()
        if (y0 > y1) return emptyList()
        for (y in y0..y1) {
            val xs = if (x1 - x0 >= 359) (-180..179).toList() else (x0..x1).toList()
            for (x in xs) keys += "$y/${Math.floorMod(x + 180, 360) - 180}"
        }
        return keys.toList()
    }

    // ---- Geometry (same rules as lib/core.js) ----

    private fun haversine(lat1: Double, lon1: Double, lat2: Double, lon2: Double): Double {
        val r = Math.PI / 180
        val dLat = (lat2 - lat1) * r
        val dLon = (lon2 - lon1) * r
        val a = sin(dLat / 2) * sin(dLat / 2) + cos(lat1 * r) * cos(lat2 * r) * sin(dLon / 2) * sin(dLon / 2)
        return 2 * 6_371_000 * asin(min(1.0, sqrt(a)))
    }

    /** Ray casting on a GeoJSON ring of [lon, lat]. */
    private fun inRing(lat: Double, lon: Double, ring: JSONArray): Boolean {
        var inside = false
        var j = ring.length() - 1
        for (i in 0 until ring.length()) {
            val pi = ring.getJSONArray(i)
            val pj = ring.getJSONArray(j)
            val xi = pi.getDouble(0); val yi = pi.getDouble(1)
            val xj = pj.getDouble(0); val yj = pj.getDouble(1)
            if ((yi > lat) != (yj > lat) && lon < (xj - xi) * (lat - yi) / (yj - yi) + xi) inside = !inside
            j = i
        }
        return inside
    }

    private fun inPolygon(lat: Double, lon: Double, rings: JSONArray): Boolean {
        if (rings.length() == 0 || !inRing(lat, lon, rings.getJSONArray(0))) return false
        for (k in 1 until rings.length()) if (inRing(lat, lon, rings.getJSONArray(k))) return false
        return true
    }

    private class Hit(val hit: Boolean, val distance: Double, val method: String)

    /** Circle centres are [lat, lon] in this API; polygon rings are GeoJSON [lon, lat]. */
    private fun geometryHit(g: JSONObject?, lat: Double, lon: Double): Hit? {
        if (g == null) return null
        return when (g.optString("type")) {
            "circle" -> {
                val c = g.getJSONArray("center")
                val d = haversine(lat, lon, c.getDouble(0), c.getDouble(1))
                Hit(d <= g.getDouble("radius_m"), d, "circle")
            }
            "Polygon" -> Hit(inPolygon(lat, lon, g.getJSONArray("coordinates")), 0.0, "polygon")
            "MultiPolygon" -> {
                val polys = g.getJSONArray("coordinates")
                var hit = false
                for (i in 0 until polys.length()) if (inPolygon(lat, lon, polys.getJSONArray(i))) { hit = true; break }
                Hit(hit, 0.0, "polygon")
            }
            else -> null
        }
    }

    private fun reachOf(p: JSONObject): Double {
        val l = p.optJSONObject("location")
        val scope = p.optStringOrNull("scope")
        if (scope == "venue" || scope == "zones") {
            val reach = l?.optDoubleOrNull("reach_m")
            val src = l?.optStringOrNull("reach_source")
            return if (reach != null && reach > 0 && !src.isNullOrEmpty()) reach else 150.0
        }
        val r = l?.optDoubleOrNull("radius_m")
        if (r != null && r > 0) return r
        return if (scope == "jurisdiction") -1.0 else 0.0 // Jurisdictions need a mapped boundary.
    }

    private fun glassesRelevant(r: PlaceRule): Boolean =
        listOf(r.cameraGlasses, r.recording, r.aiCapture).any { it != null && it != "allowed" }

    private fun today(): String {
        val f = SimpleDateFormat("yyyy-MM-dd", Locale.US)
        f.timeZone = TimeZone.getTimeZone("UTC")
        return f.format(Date())
    }

    private fun isLive(p: JSONObject, today: String): Boolean {
        val status = p.optStringOrNull("status")
        if (status == "proposed") return false
        val expires = p.optStringOrNull("expires")
        if (expires != null && expires < today) return false
        val from = p.optStringOrNull("effective_from")
        if (from != null && from > today) return false
        if (status == "starts_soon" && (from == null || from > today)) return false
        return true
    }

    private fun evaluate(p: JSONObject, lat: Double, lon: Double, radius: Double, today: String): PlaceRule? {
        if (!isLive(p, today)) return null
        val ownSites = p.optStringOrNull("applies_at") == "own_sites"
        val loc = p.optJSONObject("location")
        var applies = false
        var method = "nearby"
        var distance: Double? = null
        var siteName: String? = null

        val g = geometryHit(p.optJSONObject("geometry"), lat, lon)
        if (g != null) {
            applies = g.hit
            if (g.hit) { method = g.method; distance = g.distance }
        } else if (ownSites) {
            // Chains and operators count only at listed sites, never by radius from a representative point.
            val sites = p.optJSONArray("sites") ?: JSONArray()
            var bestD: Double? = null
            for (i in 0 until sites.length()) {
                val s = sites.getJSONObject(i)
                val sLat = s.optDoubleOrNull("lat") ?: continue
                val sLon = s.optDoubleOrNull("lng") ?: continue
                val d = haversine(lat, lon, sLat, sLon)
                val sg = geometryHit(s.optJSONObject("geometry"), lat, lon)
                val hit: Boolean
                val m: String
                if (sg != null) { hit = sg.hit; m = "site_outline" } else { hit = d <= 150; m = "site" }
                if (hit && (bestD == null || d < bestD)) { bestD = d; method = m; siteName = s.optStringOrNull("name") }
            }
            if (bestD != null) { applies = true; distance = bestD }
        } else {
            val pLat = loc?.optDoubleOrNull("lat")
            val pLon = loc?.optDoubleOrNull("lng")
            if (pLat != null && pLon != null) {
                val d = haversine(lat, lon, pLat, pLon)
                if (d <= reachOf(p)) { applies = true; method = "near_point"; distance = d }
            }
        }

        // Entries that do not apply here are only "nearby" context. A chain or operator that did not match a
        // listed site is never reported from its representative point.
        if (!applies && ownSites) return null
        // Distance to report: 0 inside a mapped polygon; otherwise to the matched site or the entry's map point.
        if (method == "polygon") {
            distance = 0.0
        } else if (distance == null) {
            val pLat = loc?.optDoubleOrNull("lat")
            val pLon = loc?.optDoubleOrNull("lng")
            if (pLat != null && pLon != null) distance = haversine(lat, lon, pLat, pLon)
        }
        val dist = distance ?: return null // no map point and no area: cannot be placed
        if (!applies && dist > radius) return null
        if (!applies) method = "nearby"

        val rules = LinkedHashMap<String, String>()
        p.optJSONObject("rules")?.let { r -> for (k in r.keys()) rules[k] = r.getString(k) }
        return PlaceRule(
            id = p.getString("id"),
            name = p.getString("name"),
            cameraGlasses = rules["camera_glasses"],
            recording = rules["recording"],
            aiCapture = rules["ai_capture"],
            sourceUrl = p.optJSONObject("source")?.optStringOrNull("url"),
            distanceMeters = Math.round(dist).toDouble(),
            appliesHere = applies,
            match = method,
            siteName = siteName,
            rules = rules,
            status = p.optStringOrNull("status") ?: "in_force",
            ownerVerified = p.optBoolean("owner_verified", false),
            summary = p.optStringOrNull("summary"),
            pageUrl = p.optStringOrNull("page"),
        )
    }
}

private fun JSONObject.optDoubleOrNull(key: String): Double? =
    if (isNull(key)) null else optDouble(key).takeIf { !it.isNaN() }

private fun JSONObject.optStringOrNull(key: String): String? =
    if (isNull(key)) null else optString(key)
