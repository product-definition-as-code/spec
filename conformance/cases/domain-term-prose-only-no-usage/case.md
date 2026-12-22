# Case: domain-term-prose-only-no-usage

**Verifies:** a Domain Term named only in body prose, and in no `uses-terms` list, still produces `PRODUCT106`.

**Spec references:**

- [Relationships](../../../spec/relationships.md#knowledge-warning-relationship-sets) - a prose occurrence does not count as term usage.

## Expected

The active Domain Term emits exactly one `PRODUCT106` warning.
