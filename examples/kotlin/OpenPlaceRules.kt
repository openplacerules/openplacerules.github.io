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
// Blocking network calls: run check() off the main thread (e.g. Dispatchers.IO).
//
// Advisory only. Information only, not legal advice or permission. An activity that is not listed is
// unspecified and never means allowed. Local law and signs on site come first. The wearer stays in control.
// Code: MIT (The OpenPlaceRules contributors). Data: ODbL-1.0, credit "OpenPlaceRules" and keep source links.

package org.openplacerules

import org.json.JSONArray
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

class OpenPlaceRulesException(message: String) : IOException(message)

/**
 * Client with an in-memory cache of tiles and place files.
 * The site asks clients to cache: the data changes at most a few times a day.
 */
object OpenPlaceRules {
    /** Override only for testing against a mirror. */
    var baseUrl: String = "https://openplacerules.org/api/v1"
    var timeoutMs: Int = 15_000

    const val DISCLAIMER = "Information only, not legal advice or permission. Reported entries come from public sources and are unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: https://openplacerules.org/terms.html"

    private val tiles = HashMap<String, List<TileRecord>>()
    private val places = HashMap<String, JSONObject>()

    fun clearCache() = synchronized(this) { tiles.clear(); places.clear() }

    /**
     * Place rules near a point, most relevant first. Blocking network call.
     * Returns entries that apply at the point (appliesHere = true), plus entries whose map point or
     * listed site is within radiusMeters of it (appliesHere = false).
     */
    @JvmStatic
    @JvmOverloads
    fun check(lat: Double, lon: Double, radiusMeters: Double = 150.0): List<PlaceRule> {
        require(lat.isFinite() && lon.isFinite() && abs(lat) <= 90 && abs(lon) <= 180) { "invalid coordinate" }
        val radius = if (radiusMeters.isFinite()) max(0.0, radiusMeters) else 0.0

        // 1. Tile records from the tiles covering the point ± radius (at least the tile and its 8 neighbours).
        val records = ArrayList<TileRecord>()
        for (key in tileKeys(lat, lon, radius)) records += tile(key)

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
        val out = ArrayList<PlaceRule>()
        for ((c, _) in best.values.sortedBy { it.second }) {
            val p = place(c.id) ?: continue
            evaluate(p, lat, lon, radius, today)?.let { out += it }
        }
        // Entries that apply here first, then by distance, then by name.
        // Entries that apply here first; among them, those with a camera-glasses / recording / AI-capture
        // rule before drone- or robot-only entries; then by distance.
        return out.sortedWith(compareByDescending<PlaceRule> { it.appliesHere }
            .thenByDescending { glassesRelevant(it) }.thenBy { it.distanceMeters }.thenBy { it.name })
    }

    // ---- Fetching ----

    private fun get(url: String): String? {
        val conn = java.net.URI(url).toURL().openConnection() as HttpURLConnection
        try {
            conn.connectTimeout = timeoutMs
            conn.readTimeout = timeoutMs
            conn.setRequestProperty("User-Agent", "OpenPlaceRules-kotlin-example")
            conn.setRequestProperty("Accept", "application/json")
            val code = conn.responseCode
            if (code == 404) return null // empty tiles are not published
            if (code !in 200..299) throw OpenPlaceRulesException("HTTP $code for $url")
            return conn.inputStream.bufferedReader(Charsets.UTF_8).use { it.readText() }
        } finally {
            conn.disconnect()
        }
    }

    private class TileRecord(val id: String, val lat: Double?, val lng: Double?, val match: String?, val appliesAt: String?)

    private fun tile(key: String): List<TileRecord> {
        synchronized(this) { tiles[key]?.let { return it } }
        val body = get("$baseUrl/near/$key.json")
        val list = ArrayList<TileRecord>()
        if (body != null) {
            // The tile's separate "operators" list (chains without listed sites) is never used to decide.
            val arr = JSONObject(body).optJSONArray("places") ?: JSONArray()
            for (i in 0 until arr.length()) {
                val o = arr.getJSONObject(i)
                list += TileRecord(o.getString("id"), o.optDoubleOrNull("lat"), o.optDoubleOrNull("lng"),
                    o.optStringOrNull("match"), o.optStringOrNull("applies_at"))
            }
        }
        synchronized(this) { tiles[key] = list }
        return list
    }

    private fun place(id: String): JSONObject? {
        synchronized(this) { places[id]?.let { return it } }
        val body = get("$baseUrl/places/${URLEncoder.encode(id, "UTF-8")}.json") ?: return null
        val p = JSONObject(body).getJSONObject("place")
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
        return if (scope == "jurisdiction") 40_000.0 else 0.0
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
