# Record known gaps in a draft Product Change

Non-normative guidance for PDaC **v0.3.0**, serialization **v1alpha2**. It changes no rule; it shows how to use what the specification already allows. Background: [#176](https://github.com/product-definition-as-code/spec/issues/176).

A team often knows something is missing from its Product Definition before it can write the artifact. It may be a feature whose kind is still unclear, an edge case nobody has worked through, or a requirement waiting for a decision. Kept in an issue tracker or a prose TODO, such a gap sits outside review and outside the repository that holds the definition.

You can record these gaps in a draft Product Change whose `## Open Questions` section lists them, one list item per gap.

## The pattern

Create an ordinary Product Change under `docs/product/changes/active/`, in status `draft`, with empty operation lists. It needs a resolvable `base-revision` like any other change.

```markdown
---
id: CHG-KNOWN-GAPS
type: product-change
title: Known gaps in the checkout product
status: draft
base-revision: '<a commit on the canonical branch>'
operations:
  add: []
  modify: []
  remove: []
---

## Problem

Some product knowledge is known to be missing but cannot be authored yet.

## Intended Product Outcome

Each gap below becomes a Product Change that authors it, or is removed.

## Rationale

Recording gaps here keeps them reviewed and versioned next to the definition.

## Affected Product Areas

Checkout and refunds.

## Open Questions

- Export order history as CSV: is this a use case or a requirement?
- Refund when the payment was only partly captured: which rule applies?

## Product Acceptance

Not applicable while the change only records gaps.

## Out of Scope

Authoring the artifacts themselves.
```

The change validates cleanly:

- The `v1alpha2` Product Change schema permits empty `add`, `modify` and `remove` lists ([schema](../../schemas/v1alpha2/product-change.schema.json)).
- With no operations there is no proposed artifact to check, so overlay validation has nothing to report.
- `PRODUCT108` warns about unresolved questions only when a change is `approved` ([Product Changes → Lifecycle](../../spec/product-changes.md#lifecycle)), so a `draft` change with open questions produces no warning, even with `validation.warnings-as-errors`.

ProductShape 0.26.1, the version qualified for v0.3.0, accepts such a change with zero errors and zero warnings, and reports `PRODUCT108` once the same change is set to `approved`.

## How a gap leaves the list

A gap is resolved by removing its list item, never by marking it, because `## Open Questions` counts every list item as unresolved whatever it says:

- **The gap becomes knowledge.** Open a Product Change that authors the artifact, in this change or a new one, and remove the item.
- **The gap was not real.** Remove the item, and say why in the commit or the pull request.

When the list is empty, keep the change open for the next gap, or close it: `superseded` when the changes that authored its gaps replaced it, `rejected` when none of them proved real. Either status archives it. Never set a change to `approved` only to make it disappear: approval authorises apply.

## When a draft artifact is better

Use a `draft` artifact instead when you already know the gap's kind and can write its required fields and sections. A draft artifact is part of the graph: other artifacts can reference it and tools can follow it. A list item cannot be referenced, validated or linked by impact analysis. That is the main limit of this pattern.

## Keep it small

One change per product area keeps review readable and avoids one long list that nobody owns. Several such changes can be active at once; changes with no operations never overlap (`PRODUCT025`).
