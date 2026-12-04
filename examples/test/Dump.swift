// Test runner: prints the helper's results for test/points.json as JSON (compare.py checks them).
import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

struct Point: Decodable { let name: String; let lat: Double; let lon: Double
    init(from d: Decoder) throws { var c = try d.unkeyedContainer(); name = try c.decode(String.self); lat = try c.decode(Double.self); lon = try c.decode(Double.self) } }

@main struct Dump {
    static func main() async throws {
        let pts = try JSONDecoder().decode([Point].self, from: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1])))
        var out: [String: Any] = [:]
        for p in pts {
            var byRadius: [String: Any] = [:]
            for r in [150.0, 300.0] {
                let t = Date()
                let res = try await OpenPlaceRules.check(lat: p.lat, lon: p.lon, radiusMeters: r)
                byRadius[String(Int(r))] = [
                    "seconds": Date().timeIntervalSince(t),
                    "results": res.map { x -> [String: Any] in [
                        "id": x.id, "name": x.name, "applies_here": x.appliesHere, "match": x.match,
                        "distance_m": x.distanceMeters, "camera_glasses": x.cameraGlasses ?? NSNull(),
                        "recording": x.recording ?? NSNull(), "ai_capture": x.aiCapture ?? NSNull(),
                        "source": x.sourceURL?.absoluteString ?? NSNull(), "site": x.siteName ?? NSNull()] },
                ]
            }
            out[p.name] = byRadius
        }
        let data = try JSONSerialization.data(withJSONObject: out, options: [.prettyPrinted, .sortedKeys])
        print(String(data: data, encoding: .utf8)!)
    }
}
