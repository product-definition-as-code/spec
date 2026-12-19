# Case: knowledge-warning-107-active

**Verifies:** an `active` Bounded Context that owns no Domain Term receives `PRODUCT107`.

**Spec references:**

- [Validation](../../../spec/validation.md#warning-codes) - `PRODUCT107` applies to active bounded contexts.

## Expected

Exactly one `PRODUCT107` warning against `BC-EMPTY`.
