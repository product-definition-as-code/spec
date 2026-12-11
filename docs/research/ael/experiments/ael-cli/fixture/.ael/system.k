import ael
import ael.impl
import ael.ref

ael.Component("core") {
    title = "Calculation core"
    statement = "Computes a stable result without depending on the delivery adapter."
    forbids = [ael.Forbid(ref.component("adapter")) { per = [ref.decision("core_independent")] }]
    preserves = [ref.invariant("answer_is_two")]
}
ael.Component("adapter") {
    title = "Delivery adapter"
    statement = "Adapts calculation requests into the public delivery boundary."
    uses = [ael.Use(ref.component("core")) { purpose = "Delegates calculation to the independent core." }]
}
ael.Operation(ref.component("core"), "answer") {
    title = "Compute answer"
    statement = "Returns exactly two for each invocation without external side effects."
    post = ["The returned numeric value is exactly two."]
    preserves = [ref.invariant("answer_is_two")]
    effects = { forbids = ["io", "blocking"] }
}
ael.Invariant("answer_is_two") {
    title = "Answer is two"
    statement = "Every successful calculation returns exactly the numeric value two."
    scope = [ref.component("core")]
    category = "consistency"
}
ael.Decision("core_independent") {
    title = "Independent core"
    statement = "Keep delivery dependencies outside the pure calculation core."
    rationale = "The core can be reused without delivery infrastructure."
    governs = [ref.component("core")]
    rejected_alternatives = { core_calls_adapter = "Creates an inversion that makes core reuse depend on delivery." }
}
impl.Bind(ref.component("core")) { owns = [impl.glob("src/core.js")] }
impl.Bind(ref.component("adapter")) { owns = [impl.glob("src/adapter.js")] }
impl.Bind(ref.component("adapter")) { code = [impl.label("delivery")] }
impl.Bind(ref.component("core").operation("answer")) { code = [impl.symbol("answer", "src/core.js")] }
impl.Bind(ref.invariant("answer_is_two")) { verified_by = [impl.file("tests/answer.test.mjs")] }
