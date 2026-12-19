# RFC 0183: Evidence coverage by verification entry

- **Status:** accepted
- **Accepted:** 2026-12-19 by Juan G. Carmona
- **Author(s):** Juan G. Carmona
- **Created:** 2026-12-19
- **Issue:** <https://github.com/product-definition-as-code/spec/issues/179>
- **PR:** [#183](https://github.com/product-definition-as-code/spec/pull/183)
- **Class:** determination (fills a gap the specification left open; binds only implementations that offer an evidence coverage view, and none does today)
- **Proposed target:** PDaC specification 0.5.0 (0.4.0 stays reserved for the concluded formal-verification research, which released nothing), serialization `v1alpha2`; no schema or evidence-envelope change

## Problem

The [Verification Evidence](../spec/verification-evidence.md#citation-evaluation) chapter already allows "optional coverage views" and sets two rules for them: verification level stays separate from outcome, and a passed result whose citation is stale is a claim about earlier intent, not evidence of current verification. It does not say how an evidence result relates to one entry in a requirement's `verification` list.

A requirement can carry several entries: inline scenarios with or without a stable `id`, and `scenario-ref` entries naming a Structured Behaviour. Two implementations building a coverage view from the same files can therefore disagree about which entries have evidence. The undefined cases are:

1. an inline scenario with an `id`, cited with that anchor;
2. an inline scenario without an `id`;
3. an unanchored citation of a requirement with several entries;
4. a `scenario-ref` entry, whose evidence naturally cites the Structured Behaviour rather than the requirement;
5. a current passed result and a current failed result for the same entry.

The need is concrete. ProductShape plans a derived implementation-status view (implemented, partial, not started), which is a coverage view in this sense.

## Proposal

Add a section **Coverage views** to [Verification Evidence](../spec/verification-evidence.md):

> A coverage view is an optional report that relates evidence results to the verification entries of Functional Requirements, Quality Requirements and Structured Behaviours. An implementation that provides one MUST follow this section. Providing one is never required.

> **Entries.** Each `verification` entry of a Functional or Quality Requirement is one entry, identified by its one-based position and, when present, its `id` or `scenario-ref`. A Structured Behaviour has exactly one implicit entry: itself.

> **Support.** Only evidence results from the live evidence population count, and only through citations that pass the citation evaluation in this chapter. A result citation supports an entry as follows:
>
> - an inline entry with an `id`: a citation of that requirement whose `anchor` equals the `id`;
> - an inline entry without an `id`: a citation of that requirement with no `anchor`;
> - a `scenario-ref` entry: a citation of the referenced Structured Behaviour;
> - a Structured Behaviour's implicit entry: a citation of that Structured Behaviour.
>
> No other citation supports an entry. In particular, an unanchored citation of a requirement does not support its anchored entries or its `scenario-ref` entries, and support is never inferred through relationships to or from other artifacts.

> **Report.** For each entry, the view MUST report the supporting results whose citation status is `current`, counted by outcome and by level, and separately the number whose status is `stale`. It MUST NOT combine outcomes, levels or entries into a single score, percentage or verdict. A `failed` or `inconclusive` current result MUST be reported even when a `passed` current result supports the same entry; evidence records a revision, not a time order, so no result supersedes another.

> **Unanchored requirement citations.** A citation of a requirement with no `anchor` supports that requirement's inline entries without an `id`. When the requirement has no such entry, the citation supports no entry; the view MUST still report it, as a requirement-level result.

> **Determinism.** Identical repository content, configuration and selected evidence documents MUST produce identical views. Entries are ordered by artifact ID in Unicode code-point order, then by entry position.

> A coverage view records which external claims exist. It MUST NOT be presented as proof that a test ran, that behaviour is implemented, or that intent is correctly verified.

The rule for `scenario-ref` follows the Citation Contract: "Citing the parent Requirement alone records reliance on the obligation, not on the referenced behaviour" ([Citation Contract → Structured Behaviour reliance and projections](../spec/citation-contract.md#structured-behaviour-reliance-and-projections)). Evidence about referenced behaviour therefore cites the behaviour.

The rule for unanchored citations is deliberately conservative. Anchors exist to "make partial dependency scope expressible" ([Citation Contract → Anchors](../spec/citation-contract.md#anchors)). If one unanchored citation counted for every scenario, a single test citing the requirement would make every entry look supported. Reporting it at requirement level keeps the claim visible without overstating it.

## Impact

- **On existing conformant repositories:** none.
- **On existing implementations:** none until an implementation offers a coverage view. ProductShape would be the first.
- **On the evidence envelope and schemas:** none. Results already carry standard citation records with an optional `anchor`.
- **On the conformance tests:** add cases, executed only for implementations that claim a coverage view:
  - an anchored entry supported by an anchored result, and its unsupported sibling;
  - an inline entry without `id` supported by an unanchored result;
  - an unanchored result on a requirement with only anchored entries, reported at requirement level;
  - a `scenario-ref` entry supported by a Structured Behaviour result and not by a requirement result;
  - a current passed and a current failed result on one entry, both reported;
  - a stale passed result counted as stale, not current.

  The runner has no report-capable case format yet; RFC 0115 faced the same gap for apply, and these cases need the same kind of extension.

## Alternatives considered

- **Leave the mapping to implementations.** Tools would disagree about the same files, and every coverage figure would need its tool's definition alongside it.
- **Let an unanchored citation support every inline entry.** Simpler, and closer to "no anchor means the whole artifact", but it lets one broad test mark everything supported. It remains the main open question.
- **Latest result wins.** Evidence has no defined time order, and a revision order would need Git ancestry, so the result would depend on history rather than on the selected documents.
- **Infer support through relationships** (from a requirement to its Use Case, or from a Structured Behaviour to the requirements that reference it). That turns structure into a verification claim; out of scope.

## Decision

Accepted with the conservative rule: an unanchored citation of a requirement supports only its inline entries without an `id`, and is otherwise reported at requirement level. Anchors exist to express partial scope; counting one broad citation for every scenario would let a single test make every entry look supported.

Roll-ups, for example from requirements to Use Cases, stay a presentation choice for implementations over the per-entry data.
