import FSRS

/// Share an FSRS-6 scheduler with the same learning steps as the web component.
public func makeReviewScheduler() -> FSRS {
    FSRS(parameters: .init(w: FSRSDefaults.defaultWv6,
                           learningSteps: ["1m", "10m"], relearningSteps: ["10m"]))
}
