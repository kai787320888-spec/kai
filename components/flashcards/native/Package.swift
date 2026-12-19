// swift-tools-version: 5.9
import PackageDescription
let package = Package(
    name: "KaiReview",
    platforms: [.iOS(.v14), .macOS(.v12)],
    products: [.library(name: "KaiReview", targets: ["KaiReview"])],
    dependencies: [.package(url: "https://github.com/open-spaced-repetition/swift-fsrs.git", revision: "74cb02977ba94dd505aa2a13149238b5f5d48a1b")],
    targets: [
        .target(name: "KaiReview", dependencies: [.product(name: "FSRS", package: "swift-fsrs")]),
        .testTarget(name: "KaiReviewTests", dependencies: ["KaiReview"])
    ]
)
