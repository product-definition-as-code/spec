# AEL rules index

Use `ael doc <category|rule-slug>` (or `ael doc rules --full`) for fix and escalation guidance.

| Rule | Category | Severity | Waivable | Statement |
| --- | --- | --- | --- | --- |
| `model/import-isolation` | `model` | `error` | no | Fires when a `.ael/` file imports a sibling subsystem, a root file imports a subsystem, a live file imports `changes/`, or a relative import leaves `.ael/`; `ext`, `kcl.mod` dependencies and the KCL packages `base64`, `math`, `net`, `regex` and `units` may always be imported. |
| `model/unresolved-ref` | `model` | `error` | no | Fires when a reference names an entity that does not exist: an entity field, the target of an `impl.Bind` or `security.Bind`, a `sanitizes` entry, or a `Change`'s `motivated_by`, `deprecates` or waiver `scope`. |
| `model/duplicate-id` | `model` | `error` | no | Fires when two entities of one kind share an `id`, when an alias repeats an `id` or another alias of that kind, or when two active `Change`s share an `id`. |
| `model/invalid-bind` | `model` | `error` | no | Fires when a binding does not fit its target: `owns` on an external component, `packages` on an internal one, `sanitizes` on an invariant that is not `security` or `safety`, or two `security.Bind`s giving one entity different `privilege`, `integrity` or `confidentiality`. |
| `model/invalid-waiver` | `model` | `error` | no | Fires when a `Change` waiver does not name exactly one waivable rule slug, or its `scope` is empty. |
| `model/config-gate` | `model` | `error` | no | Fires when a `when` gate's `any_of` lists a value missing from the target `Config`'s `values`; a `Config` with no `values` accepts any value. |
| `model/schema` | `model` | `error` | no | Fires when a `.ael/` file fails to parse, fails KCL type checking, or breaks a schema's `check:` block. |
| `model/invalid-dependency` | `model` | `error` | no | Fires when a component names one target twice in `uses` or `forbids`, uses a target `via` an interface that the target's subtree does not implement, or lists `parts` that the target's subtree does not own. |
| `model/readonly-spec` | `model` | `error` | no | Fires when a file under `.ael/` (outside `.ael/.gen/`) differs from a base that contains `.ael/`, or is untracked there, and the change was not accepted with `ael check --yes`, the pre-commit prompt, or a human-launched Claude Code hook session with `AEL_ARCHITECT=1`. |
| `arch/visibility` | `arch` | `error` | yes | Fires when an entity outside an `internal` component's parent subtree reaches that component or its descendants through `uses`, `uses` parts, `calls`, `reads`, `writes` or `derived_from`. |
| `arch/forbidden-dep` | `arch` | `error` | yes | Fires when a component, one of its operations, or a source file it owns depends on a component that it or an ancestor `forbids`, or on a descendant of one, through `uses`, `calls`, `reads`, `writes` or an import. |
| `arch/undeclared-call` | `arch` | `error` | yes | Fires when an operation calls an operation of another component that its own component does not list in `uses`; an import added since the base revision that reaches such a component is a warning when `uses` is not empty. |
| `arch/state-access` | `arch` | `error` | yes | Fires when an operation of another component reads `owner_only` state or writes state that is not `shared_write`, or when a component lists another component's `owner_only` state in `uses` parts. |
| `security/taint` | `security` | `error` | yes | Fires when `[ael] packs` enables `security` and untrusted input reaches a privileged operation or is written to `validated` or `trusted` state, or an untrusted component reaches `secret` state or interfaces, without passing an operation that `sanitizes` an in-scope `security` or `safety` invariant. |
| `arch/forbidden-effect` | `arch` | `error` | yes | Fires when an operation or flow lists an effect in `effects.forbids` and something it runs has that effect, through `calls`, flow `steps`, nested flows or `on_error` handlers. |
| `arch/invariant-coverage` | `arch` | `error` | yes | Fires when an invariant declares a `scope` but no in-scope component, interface, state, operation or flow lists it in `preserves`, and no in-scope operation `sanitizes` it. |
| `arch/deprecated-caller` | `arch` | `error` | no | Fires when the spec adds a reference to an entity that an active `Change` lists in `deprecates`, compared with that `Change`'s `base`, or when that `base` fails to compile. |
| `bind/unowned-file` | `bind` | `error` | no | Fires when a source file that `[ael] ignore` does not exclude matches no component's `owns` glob. |
| `bind/broken-anchor` | `bind` | `error` | yes | Fires when an `owns` glob matches no source file, or a `code` anchor (`impl.symbol`, `impl.file` or `impl.label`) matches nothing in the owning component's files or, for a symbol, more than one declaration. |
| `bind/missing-verifier` | `bind` | `error` | yes | Fires when a `verified_by` entry (`impl.symbol`, `impl.label` or `impl.file`) matches no test, label or file, or a symbol matches more than one declaration. |
| `drift/signature-changed` | `drift` | `error` | yes | Fires when the signature of a symbol anchored in `code` differs from `.ael/ael.lock`, or, for a symbol the lock does not record, from the base revision; it is an error until an architect runs `ael lock`. |
| `drift/label-modified` | `drift` | `error` | no | Fires when code inside a bound `@ael-label` section differs from `.ael/ael.lock` or the base revision, loses its scope, or has fewer occurrences; it is an error and cannot be waived. |
| `drift/verifier-modified` | `drift` | `error` | no | Fires when a verifier (a test or file bound in `verified_by`) was edited, moved or removed since `.ael/ael.lock` or the base revision without a matching `ael lock`; it is an error and cannot be waived. |
| `drift/needs-lock` | `drift` | `warning` | no | Fires when `.ael/ael.lock` is missing, when a bound code signature, verifier, or label is not in the lock, when a locked code symbol moved to another file, or when the lock records a binding the spec no longer has; it is a warning and cannot be waived. |
| `drift/invariant-changed` | `drift` | `warning` | yes | Fires when lines changed since the base revision fall inside code anchored to an entity that `preserves` or `sanitizes` an invariant, so that invariant's verifiers should be rerun. |
| `lint/orphan-requirement` | `lint` | `warning` | yes | Fires when no component, operation or flow lists a `Requirement` in `satisfies`. |
| `lint/unverified-invariant` | `lint` | `warning` | yes | Fires when a `safety` or `security` invariant has no `verified_by` entry in any `impl.Bind`. |
| `lint/unverified-measure` | `lint` | `warning` | yes | Fires when a `Measure` that a quantitative bound refers to has no `verified_by` entry in any `impl.Bind`. |
| `lint/challenged-assumption` | `lint` | `warning` | yes | Fires when an `Assumption` has status `challenged` and no active `Change` lists it in `motivated_by`. |
| `lint/external-aliases-without-packages` | `lint` | `warning` | yes | Fires when an external component declares `aliases` but no `impl.Bind` `packages`, because `aliases` never match external imports. |

## Depth advisories

`ael check --depth` reports these advisories. They never fail a check, even with `--strict`.

- `depth/no-transitions`: Reported when a `State` declares `phases` but no `transitions`.
- `depth/isolated-phase`: Reported when a `State` has `transitions` but one of its `phases` is neither the `from` nor the `to` of any of them.
- `depth/catchall-component`: Reported when a top-level internal component owns a catch-all glob such as `*`, `**` or `src/**` while another component owns narrower paths beneath it.
