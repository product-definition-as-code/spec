# Case: knowledge-warning-draft-source-counts

**Verifies:** an `active` Business Rule whose only consumer is a `draft` Functional Requirement receives no `PRODUCT105`, because a source outside the warning population still counts. The draft requirement itself receives no `PRODUCT103`.

**Spec references:**

- [Relationships](../../../spec/relationships.md#knowledge-warning-relationship-sets) - which relationships count as consumption; non-retired sources count.
- [Validation](../../../spec/validation.md#warning-codes) - the knowledge warning populations contain active artifacts only (RFC 0182).

## Expected

No diagnostics.
