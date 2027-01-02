// OpenPlaceRules.swift: single-file, dependency-free Swift helper for the OpenPlaceRules static JSON API (v1).
// Copy this file into your iOS / iPadOS / macOS app (iOS 15+, Swift 5.9+). No package, no key, no sign-up.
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
// Unknown never means allowed, and it says why. lookup() returns a LookupResult: `unknown` is true when no entry
// applies at the point, and then `reason` is one of
//   "tile_not_listed"   the index (near/index.json) loaded and does not list the point's tile; indexVersion and
//                       indexGeneratedAt say which index. Not retryable.
//   "lookup_error"      a file needed could not be read after 3 tries (network, 5xx, bad JSON, or a listed tile that
//                       answers 404); retryable is true, `error` says what failed.
//   "no_matching_rule"  the tile loaded and no in-force entry applies at the point.
// The index is read first and only tiles it lists are requested; if it cannot be read, no tile is requested at all.
// check() keeps returning the list of rules (an empty list is NOT "allowed": use lookup() to see why) and throws
// OpenPlaceRulesError.lookupFailed on a lookup_error.
//
// Advisory only. Information only, not legal advice or permission. An activity that is not listed is
// unspecified and never means allowed. Local law and signs on site come first. The wearer stays in control.
// Code: MIT (The OpenPlaceRules contributors). Data: ODbL-1.0, credit "OpenPlaceRules" and keep source links.

import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking // URLSession on Linux
#endif

/// One registry entry near (or covering) the queried point.
public struct PlaceRule: Sendable, Equatable {
    public let id: String
    public let name: String
    /// "allowed", "restricted", "prohibited", or nil when the source says nothing about it (unspecified, not allowed).
    public let cameraGlasses: String?
    public let recording: String?
    public let aiCapture: String?
    /// The public source the rule was taken from (keep this link when you show the rule).
    public let sourceURL: URL?
    /// Distance in metres to the entry's map point (or to the matched listed site). 0 when inside a mapped polygon.
    public let distanceMeters: Double
    /// True when the queried point is inside the entry's area, reach or a listed site: the entry applies here.
    public let appliesHere: Bool
    /// How it matched: "polygon", "circle", "near_point", "site", "site_outline", or "nearby" (within radiusMeters only).
    public let match: String
    /// Name of the listed site that matched, for chains and operators.
    public let siteName: String?
    /// All activities in the entry (also robots and drones).
    public let rules: [String: String]
    public let status: String
    public let ownerVerified: Bool
    public let summary: String?
    /// The entry's page on openplacerules.org.
    public let pageURL: URL?
}

public enum OpenPlaceRulesError: Error, Sendable {
    case invalidCoordinate
    case httpStatus(Int, URL)
    /// The registry could not be read after retries (what failed is in the message). Returned by `check`; `lookup` reports it as reason "lookup_error".
    case lookupFailed(String)
}

/// Result of `OpenPlaceRules.lookup`. When `unknown` is true, `reason` says why; it is never "allowed".
public struct LookupResult: Sendable, Equatable {
    /// Entries that apply at the point, plus nearby context (see `PlaceRule.appliesHere`). Empty when the lookup failed.
    public let rules: [PlaceRule]
    /// True when no in-force entry applies at the point. Not the same as allowed.
    public let unknown: Bool
    /// nil when an entry applies; else "tile_not_listed", "lookup_error" or "no_matching_rule".
    public let reason: String?
    /// True for "lookup_error": the same call may succeed later.
    public let retryable: Bool
    /// The point's own 1°×1° tile key, "floor(lat)/floor(lon)".
    public let tile: String
    /// Version and generation time of near/index.json as read; nil when the index could not be read.
    public let indexVersion: String?
    public let indexGeneratedAt: String?
    /// What failed, for "lookup_error".
    public let error: String?
    public let disclaimer: String = OpenPlaceRules.disclaimer
}

public enum OpenPlaceRules {
    public static let baseURL = URL(string: "https://openplacerules.org/api/v1")!
    public static let disclaimer = "Information only, not legal advice or permission. Reported entries come from public sources and are unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: https://openplacerules.org/terms.html"

    /// Place rules near a point, nearest / most relevant first.
    ///
    /// - Returns: entries that apply at the point (`appliesHere == true`), plus entries whose map point or
    ///   listed site is within `radiusMeters` of it (`appliesHere == false`).
    public static func check(lat: Double, lon: Double, radiusMeters: Double = 150) async throws -> [PlaceRule] {
        try await shared.check(lat: lat, lon: lon, radiusMeters: radiusMeters)
    }

    /// Like `check`, but never throws on a failed lookup and always says why nothing applies: see `LookupResult`.
    public static func lookup(lat: Double, lon: Double, radiusMeters: Double = 150) async throws -> LookupResult {
        try await shared.lookup(lat: lat, lon: lon, radiusMeters: radiusMeters)
    }

    /// A client with its own in-memory cache (tiles and place files) and URLSession.
    public static let shared = Client()

    public final class Client: @unchecked Sendable {
        private let base: URL
        private let session: URLSession
        private let lock = NSLock()
        private var tiles: [String: [TileRecord]] = [:]
        private var places: [String: PlaceDetail] = [:]
        private var index: TileIndex?
        private let retryDelays: [TimeInterval]

        /// `retryDelays`: seconds to wait after a failed try (3 tries: now, then 0.5 s, then 1.5 s). Transient 5xx, network errors and bad JSON are retried.
        public init(baseURL: URL = OpenPlaceRules.baseURL, session: URLSession = .shared, retryDelays: [TimeInterval] = [0.5, 1.5]) {
            self.base = baseURL
            self.session = session
            self.retryDelays = retryDelays
        }

        /// Drops cached tiles and place files (the site asks clients to cache; data changes at most a few times a day).
        public func clearCache() {
            lock.lock(); defer { lock.unlock() }
            tiles.removeAll(); places.removeAll(); index = nil
        }

        /// Place rules near a point. An empty list is not "allowed": call `lookup` to see why nothing applies.
        /// Throws `OpenPlaceRulesError.lookupFailed` when the registry could not be read.
        public func check(lat: Double, lon: Double, radiusMeters: Double = 150) async throws -> [PlaceRule] {
            let r = try await lookup(lat: lat, lon: lon, radiusMeters: radiusMeters)
            if r.reason == "lookup_error" { throw OpenPlaceRulesError.lookupFailed(r.error ?? "lookup failed") }
            return r.rules
        }

        /// Reads near/index.json first and requests only the tiles it lists. Never throws on a failed lookup (it returns reason "lookup_error").
        public func lookup(lat: Double, lon: Double, radiusMeters: Double = 150) async throws -> LookupResult {
            guard lat.isFinite, lon.isFinite, abs(lat) <= 90, abs(lon) <= 180 else { throw OpenPlaceRulesError.invalidCoordinate }
            let radius = max(0, radiusMeters.isFinite ? radiusMeters : 0)
            let own = "\(min(89, Int(floor(lat))))/\(Self.wrapLng(Int(floor(lon))))"
            var idx: TileIndex?
            var out: [PlaceRule] = []
            do {
                // 0. The index first: only tiles it lists are ever requested. If it cannot be read, nothing else is.
                let i = try await readIndex()
                idx = i

                // 1. Tile records from the listed tiles covering the point ± radius (at least the tile and its 8 neighbours).
                var records: [TileRecord] = []
                for key in Self.tileKeys(lat: lat, lon: lon, radiusMeters: radius) where i.tiles.contains(key) {
                    records += try await tile(key)
                }

                // 2. Distance from the query point to each record's map point (or listed site point).
                var best: [String: (record: TileRecord, distance: Double)] = [:]
                for r in records where r.appliesAt != "own_sites" || r.match == "site" {
                    guard let plat = r.lat, let plon = r.lng else { continue }
                    let d = Self.haversine(lat, lon, plat, plon)
                    if let prev = best[r.id], prev.distance <= d { continue }
                    best[r.id] = (r, d)
                }

                // 3. Full record of each candidate (geometry, listed sites, reach, source link). There are few:
                //    median 1, at most about 30 ids in the 3x3 tiles around any published tile.
                let candidates = best.values.sorted { $0.distance < $1.distance }
                for c in candidates {
                    let p = try await place(c.record.id)
                    if let rule = Self.evaluate(p, lat: lat, lon: lon, radius: radius, today: Self.today()) { out.append(rule) }
                }
            } catch let e as LookupFailed {
                return LookupResult(rules: [], unknown: true, reason: "lookup_error", retryable: true, tile: own,
                                    indexVersion: idx?.version, indexGeneratedAt: idx?.generatedAt, error: e.message)
            }
            // Entries that apply here first; among them, those with a camera-glasses / recording / AI-capture
            // rule before drone- or robot-only entries; then by distance.
            out.sort { a, b in
                if a.appliesHere != b.appliesHere { return a.appliesHere }
                let ga = Self.glassesRelevant(a), gb = Self.glassesRelevant(b)
                if ga != gb { return ga }
                if a.distanceMeters != b.distanceMeters { return a.distanceMeters < b.distanceMeters }
                return a.name < b.name
            }
            let applies = out.contains { $0.appliesHere }
            let reason: String? = applies ? nil : (idx!.tiles.contains(own) ? "no_matching_rule" : "tile_not_listed")
            return LookupResult(rules: out, unknown: !applies, reason: reason, retryable: false, tile: own,
                                indexVersion: idx!.version, indexGeneratedAt: idx!.generatedAt, error: nil)
        }

        // MARK: - Fetching

        /// A file the answer depends on could not be read (after retries). Never turned into "allowed".
        private struct LookupFailed: Error { let message: String }

        private struct TileIndex { let version: String?; let generatedAt: String?; let tiles: Set<String> }

        private struct IndexFile: Decodable {
            let version: String?
            let generatedAt: String?
            let tiles: [String]?
            enum CodingKeys: String, CodingKey { case version, generatedAt = "generated_at", tiles }
        }

        private func getOnce(_ url: URL) async throws -> Data? {
            var req = URLRequest(url: url)
            req.setValue("OpenPlaceRules-swift-example", forHTTPHeaderField: "User-Agent")
            let (data, response) = try await session.data(for: req)
            let code = (response as? HTTPURLResponse)?.statusCode ?? 0
            if code == 404 { return nil } // empty tiles are not published
            guard (200..<300).contains(code) else { throw OpenPlaceRulesError.httpStatus(code, url) }
            return data
        }

        /// GET + decode. nil for 404. Retries transient 5xx, network errors and undecodable bodies; other HTTP errors throw at once.
        private func getDecoded<T: Decodable>(_ type: T.Type, _ url: URL) async throws -> T? {
            let delays = [0] + retryDelays
            var last: Error = OpenPlaceRulesError.httpStatus(0, url)
            for (i, wait) in delays.enumerated() {
                if wait > 0 { try? await Task.sleep(nanoseconds: UInt64(wait * 1_000_000_000)) }
                do {
                    guard let data = try await getOnce(url) else { return nil }
                    return try JSONDecoder().decode(T.self, from: data)
                } catch OpenPlaceRulesError.httpStatus(let code, let u) {
                    if ![500, 502, 503, 504].contains(code) { throw OpenPlaceRulesError.httpStatus(code, u) }
                    last = OpenPlaceRulesError.httpStatus(code, u)
                } catch {
                    last = error
                }
                if i == delays.count - 1 { break }
            }
            throw last
        }

        /// A file that must exist: 404, network, 5xx and decode failures become LookupFailed.
        private func load<T: Decodable>(_ type: T.Type, _ url: URL, _ what: String) async throws -> T {
            do {
                guard let v = try await getDecoded(type, url) else { throw LookupFailed(message: "\(what): HTTP 404") }
                return v
            } catch let e as LookupFailed {
                throw e
            } catch OpenPlaceRulesError.httpStatus(let code, _) {
                throw LookupFailed(message: "\(what): HTTP \(code)")
            } catch {
                throw LookupFailed(message: "\(what): \(error.localizedDescription)")
            }
        }

        private func readIndex() async throws -> TileIndex {
            if let cached = locked({ index }) { return cached }
            let f = try await load(IndexFile.self, base.appendingPathComponent("near/index.json"), "near/index.json")
            guard let list = f.tiles else { throw LookupFailed(message: "near/index.json: no tiles list") }
            let idx = TileIndex(version: f.version, generatedAt: f.generatedAt, tiles: Set(list))
            locked { index = idx }
            return idx
        }

        private func tile(_ key: String) async throws -> [TileRecord] {
            if let cached = locked({ tiles[key] }) { return cached }
            let parts = key.split(separator: "/")
            let url = base.appendingPathComponent("near/\(parts[0])/\(parts[1]).json")
            // The tile's separate "operators" list (chains without listed sites) is never used to decide.
            let records = try await load(Tile.self, url, "near/\(key).json (listed in the index)").places ?? []
            locked { tiles[key] = records }
            return records
        }

        private func place(_ id: String) async throws -> PlaceDetail {
            if let cached = locked({ places[id] }) { return cached }
            let safe = id.addingPercentEncoding(withAllowedCharacters: .urlPathAllowed) ?? id
            let p = try await load(PlaceFile.self, base.appendingPathComponent("places/\(safe).json"), "places/\(id).json").place
            locked { places[id] = p }
            return p
        }

        private func locked<T>(_ body: () -> T) -> T {
            lock.lock(); defer { lock.unlock() }
            return body()
        }

        // MARK: - Tiles

        static func wrapLng(_ x: Int) -> Int { ((x + 180) % 360 + 360) % 360 - 180 }

        static func tileKeys(lat: Double, lon: Double, radiusMeters: Double) -> [String] {
            let degLat = radiusMeters / 110_574.0
            let degLon = radiusMeters / max(111_320.0 * cos(lat * .pi / 180), 1.0)
            let y0 = max(-90, Int(floor(lat - degLat)) - 1), y1 = min(89, Int(floor(lat + degLat)) + 1)
            let x0 = Int(floor(lon - degLon)) - 1, x1 = Int(floor(lon + degLon)) + 1
            var keys: [String] = []
            var seen = Set<String>()
            guard y0 <= y1 else { return keys }
            for y in y0...y1 {
                let xs: [Int] = (x1 - x0 >= 359) ? Array(-180...179) : Array(x0...x1)
                for x in xs {
                    let k = "\(y)/\(wrapLng(x))"
                    if seen.insert(k).inserted { keys.append(k) }
                }
            }
            return keys
        }

        // MARK: - Geometry (same rules as lib/core.js)

        static func haversine(_ lat1: Double, _ lon1: Double, _ lat2: Double, _ lon2: Double) -> Double {
            let r = Double.pi / 180
            let dLat = (lat2 - lat1) * r, dLon = (lon2 - lon1) * r
            let a = pow(sin(dLat / 2), 2) + cos(lat1 * r) * cos(lat2 * r) * pow(sin(dLon / 2), 2)
            return 2 * 6_371_000 * asin(min(1, sqrt(a)))
        }

        /// Ray casting on a GeoJSON ring of [lon, lat].
        static func inRing(_ lat: Double, _ lon: Double, _ ring: [[Double]]) -> Bool {
            var inside = false
            var j = ring.count - 1
            for i in ring.indices {
                guard ring[i].count >= 2, ring[j].count >= 2 else { j = i; continue }
                let xi = ring[i][0], yi = ring[i][1], xj = ring[j][0], yj = ring[j][1]
                if (yi > lat) != (yj > lat), lon < (xj - xi) * (lat - yi) / (yj - yi) + xi { inside.toggle() }
                j = i
            }
            return inside
        }

        static func inPolygon(_ lat: Double, _ lon: Double, _ rings: [[[Double]]]) -> Bool {
            guard let outer = rings.first, inRing(lat, lon, outer) else { return false }
            return !rings.dropFirst().contains { inRing(lat, lon, $0) }
        }

        /// (hit, distance to centre or 0, method) for a circle / polygon / multipolygon.
        static func geometryHit(_ g: Geometry?, _ lat: Double, _ lon: Double) -> (hit: Bool, distance: Double, method: String)? {
            guard let g else { return nil }
            switch g {
            case .circle(let cLat, let cLon, let radius):
                let d = haversine(lat, lon, cLat, cLon)
                return (d <= radius, d, "circle")
            case .polygon(let rings):
                return (inPolygon(lat, lon, rings), 0, "polygon")
            case .multiPolygon(let polys):
                return (polys.contains { inPolygon(lat, lon, $0) }, 0, "polygon")
            case .unknown:
                return nil
            }
        }

        static func reachOf(_ p: PlaceDetail) -> Double {
            let L = p.location
            if p.scope == "venue" || p.scope == "zones" {
                if let reach = L?.reachM, reach > 0, let src = L?.reachSource, !src.isEmpty { return reach }
                return 150
            }
            if let r = L?.radiusM, r > 0 { return r }
            return p.scope == "jurisdiction" ? -1 : 0 // Jurisdictions need a mapped boundary.
        }

        static func glassesRelevant(_ r: PlaceRule) -> Bool {
            [r.cameraGlasses, r.recording, r.aiCapture].contains { $0 != nil && $0 != "allowed" }
        }

        static func today() -> String {
            let f = DateFormatter()
            f.calendar = Calendar(identifier: .gregorian)
            f.locale = Locale(identifier: "en_US_POSIX")
            f.timeZone = TimeZone(identifier: "UTC")
            f.dateFormat = "yyyy-MM-dd"
            return f.string(from: Date())
        }

        static func isLive(_ p: PlaceDetail, today: String) -> Bool {
            if p.status == "proposed" { return false }
            if let e = p.expires, e < today { return false }
            if let s = p.effectiveFrom, s > today { return false }
            if p.status == "starts_soon" && (p.effectiveFrom == nil || p.effectiveFrom! > today) { return false }
            return true
        }

        static func evaluate(_ p: PlaceDetail, lat: Double, lon: Double, radius: Double, today: String) -> PlaceRule? {
            guard isLive(p, today: today) else { return nil }
            var applies = false
            var method = "nearby"
            var distance: Double? = nil
            var siteName: String? = nil

            if let g = geometryHit(p.geometry, lat, lon) {
                applies = g.hit
                if g.hit { method = g.method; distance = g.distance }
            } else if p.appliesAt == "own_sites" {
                // Chains and operators count only at listed sites, never by radius from a representative point.
                var bestD: Double? = nil
                for s in p.sites ?? [] {
                    guard let sLat = s.lat, let sLon = s.lng else { continue }
                    let d = haversine(lat, lon, sLat, sLon)
                    var hit = false
                    var m = "site"
                    if let sg = s.geometry, !sg.isUnknown {
                        if geometryHit(sg, lat, lon)?.hit == true { hit = true; m = "site_outline" }
                    } else {
                        hit = d <= 150
                    }
                    if hit && (bestD == nil || d < bestD!) { bestD = d; method = m; siteName = s.name }
                }
                if let b = bestD { applies = true; distance = b }
            } else if let pLat = p.location?.lat, let pLon = p.location?.lng {
                let d = haversine(lat, lon, pLat, pLon)
                if d <= reachOf(p) { applies = true; method = "near_point"; distance = d }
            }

            // Entries that do not apply here are only "nearby" context. A chain or operator that did not match a
            // listed site is never reported from its representative point.
            if !applies && p.appliesAt == "own_sites" { return nil }
            // Distance to report: 0 inside a mapped polygon; otherwise to the matched site or the entry's map point.
            if method == "polygon" {
                distance = 0
            } else if distance == nil, let pLat = p.location?.lat, let pLon = p.location?.lng {
                distance = Self.haversine(lat, lon, pLat, pLon)
            }
            guard let dist = distance else { return nil } // no map point and no area: cannot be placed
            if !applies && dist > radius { return nil }
            if !applies { method = "nearby" }

            return PlaceRule(
                id: p.id, name: p.name,
                cameraGlasses: p.rules?["camera_glasses"], recording: p.rules?["recording"], aiCapture: p.rules?["ai_capture"],
                sourceURL: p.source?.url.flatMap(URL.init(string:)),
                distanceMeters: dist.rounded(),
                appliesHere: applies, match: method, siteName: siteName,
                rules: p.rules ?? [:], status: p.status ?? "in_force", ownerVerified: p.ownerVerified ?? false,
                summary: p.summary, pageURL: p.page.flatMap(URL.init(string:)))
        }
    }
}

// MARK: - JSON shapes (only the fields the helper uses; unknown fields are ignored)

private struct Tile: Decodable {
    let places: [TileRecord]?
}

private struct TileRecord: Decodable {
    let id: String
    let lat: Double?
    let lng: Double?
    let match: String?
    let appliesAt: String?
    let geometryType: String?
    enum CodingKeys: String, CodingKey {
        case id, lat, lng, match
        case appliesAt = "applies_at"
        case geometryType = "geometry_type"
    }
}

private struct PlaceFile: Decodable {
    let place: PlaceDetail
}

struct PlaceDetail: Decodable {
    let id: String
    let name: String
    let scope: String?
    let appliesAt: String?
    let location: Location?
    let geometry: Geometry?
    let sites: [Site]?
    let rules: [String: String]?
    let status: String?
    let expires: String?
    let effectiveFrom: String?
    let source: Source?
    let summary: String?
    let page: String?
    let ownerVerified: Bool?

    struct Location: Decodable {
        let lat: Double?
        let lng: Double?
        let radiusM: Double?
        let reachM: Double?
        let reachSource: String?
        enum CodingKeys: String, CodingKey {
            case lat, lng
            case radiusM = "radius_m"
            case reachM = "reach_m"
            case reachSource = "reach_source"
        }
    }
    struct Site: Decodable {
        let name: String?
        let lat: Double?
        let lng: Double?
        let geometry: Geometry?
    }
    struct Source: Decodable {
        let url: String?
    }
    enum CodingKeys: String, CodingKey {
        case id, name, scope, location, geometry, sites, rules, status, expires, source, summary, page
        case appliesAt = "applies_at"
        case effectiveFrom = "effective_from"
        case ownerVerified = "owner_verified"
    }
}

/// Circle centres are [lat, lon] in this API; polygon rings are GeoJSON [lon, lat].
enum Geometry: Decodable {
    case circle(lat: Double, lon: Double, radius: Double)
    case polygon(rings: [[[Double]]])
    case multiPolygon(polys: [[[[Double]]]])
    case unknown

    var isUnknown: Bool { if case .unknown = self { return true } else { return false } }

    private enum CodingKeys: String, CodingKey { case type, center, radiusM = "radius_m", coordinates }

    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: CodingKeys.self)
        switch try c.decodeIfPresent(String.self, forKey: .type) {
        case "circle":
            let center = try c.decode([Double].self, forKey: .center)
            let radius = try c.decode(Double.self, forKey: .radiusM)
            self = center.count >= 2 ? .circle(lat: center[0], lon: center[1], radius: radius) : .unknown
        case "Polygon":
            self = .polygon(rings: try c.decode([[[Double]]].self, forKey: .coordinates))
        case "MultiPolygon":
            self = .multiPolygon(polys: try c.decode([[[[Double]]]].self, forKey: .coordinates))
        default:
            self = .unknown
        }
    }
}
