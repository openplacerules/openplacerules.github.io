// swift-tools-version:5.9
// Local SwiftPM manifest for building and testing the helper on a Mac or Linux.
// SwiftPM only finds a Package.swift at the root of a repository, so this subfolder manifest cannot be
// used as a remote dependency by URL. In an app, copy OpenPlaceRules.swift into the project instead.
import PackageDescription

let package = Package(
    name: "OpenPlaceRules",
    platforms: [.iOS(.v15), .macOS(.v12)],
    products: [.library(name: "OpenPlaceRules", targets: ["OpenPlaceRules"])],
    targets: [
        .target(name: "OpenPlaceRules", path: ".", exclude: ["README.md", "BeforeRecording.swift"], sources: ["OpenPlaceRules.swift"]),
    ]
)
