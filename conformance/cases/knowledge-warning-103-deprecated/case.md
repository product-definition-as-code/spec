# Case: knowledge-warning-103-deprecated

**Verifies:** a `deprecated` Functional Requirement that no Actor reaches receives no `PRODUCT103`. The active Business Rule stays consumed, because a non-retired source still counts for `PRODUCT105`.

**Spec references:**

- [Validation](../../../spec/validation.md#warning-codes) - the knowledge warning populations contain active artifacts only (RFC 0182).
- [Relationships](../../../spec/relationships.md#knowledge-warning-relationship-sets) - sources outside the population still count.

## Expected

No diagnostics.
