// Offline fixture test for the Swift helper: every unknown carries a reason. Run via unknown_reason.sh.
// A URLProtocol plays the API: the same coordinate and the same 404 tile response in every case, only the index
// changes (unknown_reason_fixtures.json is shared with the Python, TypeScript and Kotlin tests).
import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

typealias J = [String: Any]

final class FixtureProtocol: URLProtocol {
    nonisolated(unsafe) static var current: J = [:]
    nonisolated(unsafe) static var tile404: J = [:]
    nonisolated(unsafe) static var requests: [String] = []
    static let lock = NSLock()
    static func reset() { lock.lock(); requests = []; lock.unlock() }
    static func snapshot() -> [String] { lock.lock(); defer { lock.unlock() }; return requests }

    override class func canInit(with request: URLRequest) -> Bool { true }
    override class func canonicalRequest(for request: URLRequest) -> URLRequest { request }
    override func stopLoading() {}
    override func startLoading() {
        let url = request.url!
        let path = url.path.replacingOccurrences(of: "/api/v1", with: "")
        Self.lock.lock(); Self.requests.append(path); Self.lock.unlock()
        let spec: J
        if path == "/near/index.json" { spec = Self.current["index"] as! J }
        else if path.range(of: #"^/near/-?\d+/-?\d+\.json$"#, options: .regularExpression) != nil { spec = (Self.current["tile"] as? J) ?? Self.tile404 }
        else { spec = ["status": 404] }
        let status = spec["status"] as! Int
        var body = Data("{}".utf8)
        if let raw = spec["raw"] as? String { body = Data(raw.utf8) }
        else if let b = spec["body"] { body = try! JSONSerialization.data(withJSONObject: b) }
        let resp = HTTPURLResponse(url: url, statusCode: status, httpVersion: "HTTP/1.1", headerFields: ["Content-Type": "application/json"])!
        client?.urlProtocol(self, didReceive: resp, cacheStoragePolicy: .notAllowed)
        if status == 200 { client?.urlProtocol(self, didLoad: body) }
        client?.urlProtocolDidFinishLoading(self)
    }
}

nonisolated(unsafe) var failed = 0
func check(_ name: String, _ ok: Bool, _ detail: @autoclosure () -> String = "") {
    if ok { print("ok   \(name)") } else { failed += 1; print("FAIL \(name) \(detail())") }
}

@main struct UnknownReasonTest {
    static func main() async throws {
        let fix = try JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))) as! J
        let cases = fix["cases"] as! [J]
        let point = fix["point"] as! J
        let lat = point["lat"] as! Double, lng = point["lng"] as! Double
        FixtureProtocol.tile404 = fix["tile_404"] as! J

        let cfg = URLSessionConfiguration.ephemeral
        cfg.protocolClasses = [FixtureProtocol.self]
        let session = URLSession(configuration: cfg)
        // A fresh client per case (own cache); retries without waiting.
        func client() -> OpenPlaceRules.Client {
            OpenPlaceRules.Client(baseURL: URL(string: "https://example.test/api/v1")!, session: session, retryDelays: [0, 0])
        }
        func tilesRequested() -> [String] {
            return FixtureProtocol.snapshot().filter { $0 != "/near/index.json" }
                .map { String($0.dropFirst("/near/".count).dropLast(".json".count)) }.sorted()
        }
        func run(_ c: J) async throws -> LookupResult {
            FixtureProtocol.current = c
            FixtureProtocol.reset()
            return try await client().lookup(lat: lat, lon: lng)
        }

        for c in cases {
            let x = c["expect"] as! J
            let r = try await run(c)
            let wantTiles = x["tiles_requested"] as! [String]
            let wantVersion = x["index_version"] as? String, wantGen = x["index_generated_at"] as? String
            let reason = x["reason"] as! String
            let ok = r.unknown && r.reason == reason && r.retryable == (x["retryable"] as! Bool) && tilesRequested() == wantTiles &&
                r.indexVersion == wantVersion && r.indexGeneratedAt == wantGen && r.tile == (fix["own_tile"] as! String) && r.rules.isEmpty &&
                (reason == "lookup_error" ? !(r.error ?? "").isEmpty : r.error == nil) && r.disclaimer.contains("not legal advice")
            check(c["name"] as! String, ok, "got reason=\(r.reason ?? "nil") retryable=\(r.retryable) tiles=\(tilesRequested()) index=\(r.indexVersion ?? "nil")/\(r.indexGeneratedAt ?? "nil") error=\(r.error ?? "nil")")
        }

        let a = try await run(cases[0]).reason, b = try await run(cases[1]).reason
        check("same 404 tile: the reason follows the index (lists it -> lookup_error, does not -> tile_not_listed)", a == "lookup_error" && b == "tile_not_listed", "\(a ?? "nil") / \(b ?? "nil")")

        let c503 = cases.first { ($0["name"] as! String).hasSuffix("HTTP 503 on every try") }!
        _ = try await run(c503)
        let reqs = FixtureProtocol.snapshot()
        check("unreadable index: retried 3 times, then no tile is requested", reqs == Array(repeating: "/near/index.json", count: 3), "\(reqs)")

        // check() keeps its contract: a list, and an error (never an empty list) when the registry could not be read.
        FixtureProtocol.current = c503
        var threw = false
        do { _ = try await client().check(lat: lat, lon: lng) } catch OpenPlaceRulesError.lookupFailed { threw = true }
        check("check() throws on a lookup_error instead of returning an empty list", threw)
        FixtureProtocol.current = cases[1]
        check("check() returns an empty list for tile_not_listed (use lookup() for the reason)", try await client().check(lat: lat, lon: lng).isEmpty)

        if failed > 0 { print("\(failed) FAILED"); exit(1) } else { print("ALL CHECKS PASSED") }
    }
}
