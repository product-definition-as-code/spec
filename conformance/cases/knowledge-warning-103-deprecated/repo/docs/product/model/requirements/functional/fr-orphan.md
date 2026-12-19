---
id: FR-ORPHAN
type: functional-requirement
title: Report unresolved references
status: deprecated
derived-from:
  - BR-LINKED
verification:
  - scenario: An unresolved reference is reported with the referring artifact and the missing ID.
---

## Requirement

The product MUST report every reference to an ID that does not exist.

## Rationale

Derived from the rule that every reference resolves.
