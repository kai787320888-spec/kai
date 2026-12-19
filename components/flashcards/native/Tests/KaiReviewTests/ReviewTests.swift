import XCTest
import KaiReview
import FSRS

final class ReviewTests: XCTestCase {
    func testReview() throws {
        let scheduler = makeReviewScheduler()
        let card = FSRSDefaults().createEmptyCard()
        let now = Date()
        let preview = try scheduler.repeat(card: card, now: now)
        XCTAssertNotNil(preview[.again])
        XCTAssertNotNil(preview[.hard])
        XCTAssertNotNil(preview[.good])
        XCTAssertNotNil(preview[.easy])
        let next = try scheduler.next(card: card, now: now, grade: .good).card
        XCTAssertGreaterThan(next.due, now)
        let retry = try scheduler.next(card: next, now: next.due, grade: .again).card
        XCTAssertGreaterThan(retry.due, next.due)
    }
}
