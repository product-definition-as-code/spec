# Relational structure and a product-definition language

2026-12-11 · [Research #170](https://github.com/product-definition-as-code/spec/issues/170). Bounded follow-up using the actual public Shop model, current PDaC contracts and pinned AEL ontology. **Improving artifact and relationship semantics deserves investigation. A new syntax or universal ontology is not yet a demonstrated solution.** PDaC already has a typed product vocabulary, closed schemas, identity, relationship direction/polarity, lifecycle and change/citation semantics. A language initiative would extend or clarify that foundation, rather than start from an unstructured collection of Markdown.

## Five different levels of precision

| Level | Current position | What it does not establish |
| --- | --- | --- |
| Machine-checkable structure | PDaC validates typed references, local lifecycle endpoints, change overlays and content bindings; AEL KCL also checks its typed engineering graph | Meaning of arbitrary clauses, complete dependencies or desired policy |
| Controlled natural prose | Consistent vocabulary, explicit actor/condition/outcome, preserved modality and exceptions | A parser, logical equivalence or executable semantics |
| Defined behavior semantics | Specify what dates, guards, effects, quantifiers and failure outcomes mean in a selected domain | That the encoding faithfully represents owner intent |
| Executable verification | Run tests or check stated properties against an explicit model/implementation | Correctness outside the selected assumptions, properties and execution boundary |
| Product truth/acceptance | Accountable decisions, grounded evidence and continuing revision | Something syntax, schemas or a passing solver can establish alone |

The current [`write-for-llms` at `a759761`](https://github.com/juangcarmona/skills/tree/a759761f1ce17328a7b46e1836cfe2cec3510365/skills/write-for-llms) prioritizes semantic fidelity, technical correctness, logic and local terminology before concision. Its checker cannot establish equivalence. This is relevant authoring guidance, inspected as source material, not a formal language or permission to replace a glossary. [Completed editorial issue #67](https://github.com/product-definition-as-code/spec/issues/67) already rejected the exaggerated premise that the specification needed rescuing; preserve that work rather than restart an indiscriminate rewrite.

## Three refund questions

Inputs: ProductShape `73206cd3f530ead361e73221e17f50f5126f1cce`; copied `examples/shop`, **v1alpha1**, 39 artifacts/105 edges. [Extracted graph evidence](../experiments/relations/refund-evidence.json) retains paths/digests and the source graph hash. Current normative comparison is PDaC 0.3/v1alpha2; these version pairs must not be conflated.

**1. Which actors and rules participate in requesting and approving a refund?** Existing authored fields already answer:

```yaml
# UC-REQUEST-REFUND
primary-actor: ACT-CUSTOMER
governed-by: [BR-REFUND-001]
bounded-context: BC-PAYMENTS
# UC-APPROVE-REFUND
primary-actor: ACT-SUPPORT-AGENT
supporting-actors: [ACT-PAYMENT-SERVICE]
governed-by: [BR-REFUND-001]
```

A query/projection can expose these facts now. They do not prove permissions, separation of duties or enforcement. The Shop also authors BR→UC `applies-to`; [RFC 0116](../../../../rfcs/0116-domain-behaviour-and-verification-evidence.md) already removes that duplicate association in v1alpha2, retaining UC→BR governance. This is a concrete simplification already designed. Inspecting examples/self-model and reviewing any migration is an implementation/adoption task, not automatic migration or a new normative mechanism.

**2. Is every refund request within thirty days accepted?** The rule says refunds are accepted within thirty days of delivery; `SB-REFUND-001` accepts March 31 after March 1 delivery, while `SB-REFUND-002` rejects April 1. Those are identifiable string clauses with typed source links, not a general date predicate. `CON-ORDER-OWNERSHIP` also requires the requester to own the order: thirty days alone is not sufficient. The machine can find that constraint but cannot evaluate its prose against a requester/order. Calendar days versus elapsed hours, time zone and changed delivery dates also remain undefined computationally. Precise prose can expose/resolve these questions; it cannot execute them.

A small external interpretation could define `calendar_day_difference(request, delivery) <= 30` only under an explicit `request_date >= delivery_date` precondition, if the owner confirms that proposed input domain. Ownership remains a separate requirement. It would also define inclusivity and time-zone policy, cite the rule, and test supplied examples plus boundary negatives, including pre-delivery requests. Those choices require review: this expression is **not** an established translation of the current rule. AEL can encode the policy as a scoped `Constraint(category="policy")`, but its `statement`, Operation `pre`/`post` and transition `condition` are also prose. Moving the sentence into typed KCL alone supplies no date semantics. The [companion experiment](06-companion.md) already shows a fresh, structurally valid mapping changing the clock origin from delivery to payment without detecting that semantic mismatch. [Pinned AEL ontology](https://github.com/0xff-ai/ael/tree/c230c4346063c68baf0f4cee3f8fd1d8e255ac48/ontology/ael).

**3. After the request, what can happen before money is returned?** `JRN-REFUND.steps` orders history → request → approval; its narrative allows rejection. UC approval's goal says money is returned, but its postcondition merely says the outcome is visible. The generic compiled graph drops step order; parsed frontmatter retains it. A better projection can restore that existing information. It cannot infer payment settlement, retries or permitted intermediate states. PDaC already supports optional [Domain Lifecycle](../../../../spec/artifacts.md#domain-lifecycle-domain-lifecycle-lc-) states/transitions and example coverage, but the Shop authors none. First resolve missing product decisions and try that vocabulary; lack of authored knowledge is not evidence that the language cannot represent it.

## Compare the smallest alternatives

| Direction | Test before accepting it |
| --- | --- |
| Guidance and semantic editing | Can precise clauses resolve ambiguity while preserving the agreed policy? Keep unknown decisions visible. |
| Better projection/query | Can typed existing data answer the task without new canonical fields? Preserve order, authored/derived distinctions and missing values. |
| External typed predicate | Does one reviewed interpretation make a recurring question executable without duplicating authority? Test wrong source mappings, stale assumptions and excluded cases. |
| Normative extension | Is reusable identity, composition or behavior meaning genuinely missing after those alternatives? Specify semantics, migration, impact polarity and conformance/review evidence before proposing a version. |

[OMG MOF 2.5.1](https://www.omg.org/spec/MOF/2.5.1/PDF), clauses 6–8, supplies metamodel definition, reflection and model-family concepts. It is prior art for separating a model from its metamodel and concrete representation, not a ready-made product ontology. [W3C SHACL](https://www.w3.org/TR/shacl/) defines constraints over RDF graphs, including types, cardinalities and property paths. It could express structural rules over an RDF projection; it would add mapping/shape maintenance and would not make unspecified refund policy true. Neither framework was implemented or selected here.

## Concrete AEL collaboration opportunity

Official [AEL issue #2](https://github.com/0xff-ai/ael/issues/2), opened by `raulk` December 9 and still open with zero comments when fetched, proposes a small optional prose-first surface lowering losslessly to KCL. It is a prospective authoring mechanism, not a shared product ontology or delivered feature.

A useful joint exercise would take this refund slice through human prose, a typed semantic representation and source-linked views, recording preserved meaning, unresolved decisions and failed round trips. First compare abstract structure and semantic obligations; then ask whether compatible surface conventions or adapters earn their maintenance cost. PDaC product actors, accepted policy and citations need not become AEL components or implementation contracts. This could reveal common abstractions or reasons to remain complementary. No outreach was sent, framework selected, normative extension justified or closed PDD experiment repeated.
