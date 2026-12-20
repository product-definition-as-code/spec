# Case: knowledge-warning-103-active

**Verifies:** an `active` Functional Requirement that no Actor reaches receives `PRODUCT103`. Its Business Rule is consumed by the requirement's `derived-from`, so it receives no `PRODUCT105`.

**Spec references:**

- [Validation](../../../spec/validation.md#warning-codes) - `PRODUCT103` applies to active requirements.
- [Relationships](../../../spec/relationships.md#reachability) - reachability is defined over the product graph.

## Expected

Exactly one `PRODUCT103` warning against `FR-ORPHAN`.
