# RFC 0182: Knowledge warnings cover active artifacts only

- **Status:** accepted
- **Accepted:** 2026-12-19 by Juan G. Carmona
- **Author(s):** Juan G. Carmona
- **Created:** 2026-12-19
- **Issue:** <https://github.com/product-definition-as-code/spec/issues/178>
- **PR:** [#182](https://github.com/product-definition-as-code/spec/pull/182)
- **Class:** change (alters four warning populations; removes warnings, adds none)
- **Proposed target:** PDaC specification 0.5.0 (0.4.0 stays reserved for the concluded formal-verification research, which released nothing), serialization `v1alpha2`; no schema change
- **Related:** [#106](https://github.com/product-definition-as-code/spec/issues/106) questions the `PRODUCT103` reachability edge set; both decide what the knowledge warnings cover

## Problem

Four warnings flag knowledge that looks incomplete: `PRODUCT103` (requirement not reachable from any actor), `PRODUCT105` (business rule with no consumers), `PRODUCT106` (domain term unused) and `PRODUCT107` (bounded context with no owned language) ([Validation → Warning codes](../spec/validation.md#warning-codes)). Their populations are inconsistent:

| Code | Population today |
| --- | --- |
| `PRODUCT103` | every requirement, whatever its status |
| `PRODUCT105` | every non-retired Business Rule |
| `PRODUCT106` | every non-retired Domain Term |
| `PRODUCT107` | every bounded context, whatever its status |
| `PRODUCT112`, `PRODUCT113` | active Domain Lifecycles only |

So a `draft` artifact is warned about as if it were part of the accepted Product Definition, which it is not ([Artifacts → Artifact lifecycle](../spec/artifacts.md#artifact-lifecycle)). Drafts are expected to be incomplete, and brownfield recovery produces many of them; low-confidence ones already reach human review through `PRODUCT111`. A repository that sets `validation.warnings-as-errors` cannot hold an unconnected draft at all.

`PRODUCT103` and `PRODUCT107` go further and warn about `retired` artifacts, which are kept only for traceability. `deprecated` artifacts, scheduled for removal, are warned about by all four.

The lifecycle warnings already take the position this RFC generalises: "Draft, deprecated and retired lifecycles are outside both warning populations" ([Validation → Lifecycle diagnostic prerequisites](../spec/validation.md#lifecycle-diagnostic-prerequisites)).

## Proposal

Replace the population rules in [Validation](../spec/validation.md) with:

> The `PRODUCT103`, `PRODUCT105`, `PRODUCT106` and `PRODUCT107` warning populations contain `active` artifacts only. A `draft`, `deprecated` or `retired` artifact MUST NOT receive any of these warnings.

and keep, unchanged, which relationships count:

> An artifact outside a warning population still counts as the source of a relationship that makes another artifact reachable, consumed or used, under the rules in [Relationships → Reachability](../spec/relationships.md#reachability) and [Relationships → Knowledge warning relationship sets](../spec/relationships.md#knowledge-warning-relationship-sets).

The second rule leaves today's behaviour for sources untouched. A non-retired source still counts for `PRODUCT105` and `PRODUCT106`, and reachability still runs over the whole product graph. An active Business Rule consumed only by a draft Use Case therefore remains consumed. Changing that would add warnings to repositories that are valid today, and is left out of scope.

Update the warning-table wording so each condition names its population, for example "Active requirement not reachable from any actor", and replace the paragraph on retired Business Rules and Domain Terms with the general rule. `PRODUCT008` is unaffected: an active artifact that references a retired one is still an error.

This proposal adds no diagnostic, schema field or relationship.

### Version selection

Specifications 0.3.0 and 0.5.0 both use serialization `v1alpha2`, so the serialization alone no longer identifies the specification version, and a `v1alpha2` repository cannot record which one it follows. This RFC settles how the two are told apart, without changing the serialization:

- **Selection and default.** A tool supporting both versions selects the specification version explicitly. An invocation that selects none keeps the pair the tool applied before it supported 0.5.0, and the tool reports the pair it applied. This extends the existing rule that absence of a selection MUST NOT silently migrate an invocation ([Configuration](../spec/configuration.md)).
- **No repository pin in 0.5.0.** Recording the specification version in `.product/config.yaml` would change the closed `v1alpha2` configuration schema. A tool MAY read its own setting under `extensions`. The cost is accepted: the same repository can receive different warnings under different selections, and the reported pair says which applied. A portable pin is left to the next serialization.
- **Conformance claims.** The case format does not change. A claim names the specification revision it ran against: 0.3.0 qualifies against its released revision, 0.5.0 against its own. The seven absence cases bind 0.5.0 claims only.

## Impact

- **On existing conformant repositories:** no change is required. Warnings disappear for draft, deprecated and, where they applied, retired artifacts; no repository gains a warning. A repository using `warnings-as-errors` may move from failure to success.
- **On existing implementations:** filter the four populations by `status: active`. No parser, graph or schema change.
- **On the conformance tests:** `PRODUCT103` and `PRODUCT107` are "not yet covered" in the [diagnostic coverage table](../conformance/README.md#diagnostic-coverage). Add, for each of the four codes:
  - a positive case: an `active` artifact that meets the condition, expecting the warning;
  - a negative case: the same artifact as `draft`, expecting no warning;
  - for `PRODUCT103` and `PRODUCT107`, a `deprecated` or `retired` negative case.

  Keep the existing `PRODUCT105` and `PRODUCT106` cases; their retired-target assertions still hold.

## Alternatives considered

- **Exclude only drafts.** This was the starting point in #178. It fixes the reported problem but keeps the inconsistency for deprecated and retired artifacts, and needs three different population rules instead of one.
- **Also stop counting non-active sources.** Arguably more faithful ("no accepted consumer"), but it adds warnings to repositories that are valid today. Any such change needs its own RFC.
- **Exclude only low-confidence drafts.** This couples `PRODUCT111` with four unrelated warnings, and greenfield drafts would stay noisy.
- **Leave the warnings as they are.** Repositories then have to choose between `warnings-as-errors` and holding drafts.

## Decision

Accepted with the "active only" population. Excluding drafts alone would fix the reported problem but keep three different population rules, and `PRODUCT103` and `PRODUCT107` would still warn about retired artifacts. One rule, already used by `PRODUCT112` and `PRODUCT113`, is simpler to state, implement and test. The change only removes warnings.

Version selection, with the default kept on the previous pair, was added before merge after implementation review found that two specification versions now share one serialization.

#106 remains a separate question about the `PRODUCT103` reachability edge set and is not decided here.
