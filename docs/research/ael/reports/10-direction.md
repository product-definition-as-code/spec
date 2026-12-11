# Direction after the owner's clarification

2026-12-11. Non-normative follow-up to [initiative #159](https://github.com/product-definition-as-code/spec/issues/159). The owner asked whether recent writing skills, a cleaner ProductShape Explorer, relational improvements and possible AEL collaboration are worthwhile. The initial research remains evidence, not a decision against further language research.

## Recommended order

1. **Explore a cleaner presentation of the existing ProductShape Explorer.** The owner says it already works well and prefers the calm appearance of AEL's examples. Start with hierarchy, typography, spacing, surfaces and dividers over the same compiled data and interactions. Preserve useful density, kind icons/tokens, navigation, search, Business Lens, keyboard behavior and offline operation. This is separate from adding lifecycle views or changing PDaC. [ProductShape #339](https://github.com/juangcarmona/productshape/issues/339), [visual experiment](11-visual-cleanup.md).
2. **Apply the user's writing skills to specific passages and labels.** Use editorial judgment for public explanations and controlled language for instructions, rules and evidence status. A blanket rewrite would create needless review work: the current home copy already states its limits clearly, and [spec67](https://github.com/product-definition-as-code/spec/issues/67) completed a controlled editorial pass. Start with actual ambiguous phrases, including Business Lens proof wording in [338](https://github.com/juangcarmona/productshape/issues/338).
3. **Investigate precise product questions before redesigning relationships.** PDaC already defines typed artifacts, directed relationships, reference rules, impact polarity and versioned schemas. Some newer mechanisms are absent from ProductShape's older example/self models. Compare missing presentation, adoption of existing semantics, missing author knowledge and a genuine representation gap. [Research #170](https://github.com/product-definition-as-code/spec/issues/170), [relational analysis](12-relational-language.md).
4. **Prepare a focused conversation with AEL's contributors.** There is a concrete common question about readable authoring over a typed model. A shared product example is a better opening than asking them to adopt PDaC or build a universal ontology. The draft below is not sent.

## Writing skills: inspected source and use

Both skills were read from [juangcarmona/skills at a759761f1ce17328a7b46e1836cfe2cec3510365](https://github.com/juangcarmona/skills/tree/a759761f1ce17328a7b46e1836cfe2cec3510365), current GitHub main checked today. Their metadata versions are 0.1.2 and licenses MIT. The older local checkout at /srv/repos/juangcarmona/skills does not establish current published content. The skills.sh page could not be retrieved with the web tool; repository access succeeded. No global installation or retired toolkit material was required.

- [write-like-human](https://github.com/juangcarmona/skills/blob/a759761f1ce17328a7b46e1836cfe2cec3510365/skills/write-like-human/SKILL.md) preserves facts, voice, uncertainty and protected literals while improving relevance and paragraph flow. Suitable for first-contact explanations and guides.
- [write-for-llms](https://github.com/juangcarmona/skills/blob/a759761f1ce17328a7b46e1836cfe2cec3510365/skills/write-for-llms/SKILL.md) uses controlled technical language inspired by aircraft-maintenance ASD-STE100. It prioritizes semantic fidelity and the local glossary, not fixed synonyms, certification or a universal dictionary. Suitable for requirements, procedures, diagnostics and evidence labels.

The two methods can review the same passage. Natural prose need not be vague, and precise prose need not be unnatural. Neither skill proves semantic equivalence or makes an arbitrary natural-language rule executable. Preserve normative keyword strength, scope, conditions, IDs, field names, citations and existing canonical definition wording. A detected ambiguity that changes behavior needs a semantic decision, not a stylistic guess.

A small editorial candidate, not an approved website edit, uses the actual [English home intro](https://github.com/juangcarmona/productshape/blob/73206cd3f530ead361e73221e17f50f5126f1cce/src/public-site/content/en.json):

> ProductShape helps teams define product knowledge in versioned Markdown, connect delivery work to the accepted definition, and see when that definition changes.

Candidate: ProductShape helps teams define product knowledge in versioned Markdown. It also helps them connect delivery work to the accepted definition and see when that definition changes.

The candidate retains the three capabilities and the qualified claim that the tool helps. It is not necessarily better: the original is already readable. For the Business Lens, replacing proof language with a label such as "Specified examples" is a substantive accuracy proposal that must be reconciled with its accepted product wording. Neither revision permits claiming that examples were executed.

## What a formal product language could mean

Separate four questions: which records and relationships are valid; which product concepts they mean; whether selected behavior can be evaluated mathematically; and whether the model faithfully expresses what people intend. Existing PDaC handles much of the first two through schemas and normative prose. AEL adds typed engineering semantics and source checks, but its free-text statements are not proved. Better wording helps interpretation without supplying missing execution semantics.

An explicit metamodel could make vocabulary, relations and constraints more coherent and reusable across validators, tools and views. It could also duplicate existing schemas and create migration and maintenance costs. A shared core is useful only where meanings genuinely coincide. Product actors and code components must not become aliases to fit that core. The existing wrong-association experiment remains a counterexample to treating valid types as shared meaning.

The smallest useful research step is one refund/lifecycle slice: retain accepted product meaning, identify the questions existing structure can answer, and compare a better projection with one optional typed condition. Record timing, authority, uncertainty and deliberately wrong-but-valid representations. Consider a broader metamodel when it demonstrates a repeated semantic gap, or a worthwhile simplification or coherence benefit over existing schemas and tooling. This preserves the PDD conclusion without treating it as a permanent rejection of formal methods.

## Possible AEL conversation

Official [AEL issue #2](https://github.com/0xff-ai/ael/issues/2), authored by raulk, is open with zero comments at inspection. It proposes an optional human-readable surface lowering losslessly to KCL, conditional on a small grammar and justified maintenance cost. It does not propose a product ontology or establish interest in collaboration. No standalone AEL paper or private contact route is inferred.

Unsent draft:

> Hi, I maintain Product Definition as Code and ProductShape. We model accepted product knowledge with typed relationships, explicit changes and content-bound citations. We have been studying AEL, including your prose-first syntax proposal, and running small experiments against its implementation.
>
> Would you be interested in comparing one shared refund or order-lifecycle example? I would like to explore readable authoring over explicit semantics, and whether a small common metamodel is useful or whether separate product and engineering models linked by citations are simpler. We found that valid citations and entity keys can still connect different meanings, so I would start with that limitation rather than assume interoperability.
>
> I can share a compact example, the executable evidence and our conclusions. There is no proposed integration or expectation that either project adopts the other's vocabulary.

Sending this is a separate external communication; the owner's current request asks whether it is worthwhile. No message was sent.

## Local changes and cleanup

Read-only inspection found a uniquely edited SDD article with editorial proposals, reviews and delivery exports in the retained personal-site checkout, along with modified/deleted files in historical ProductShape worktrees. The isolated research checkout and current release checkout are clean. A deleted tracked file is itself an uncommitted change; resetting it can restore a deliberately removed skill or workflow.

No inspected item was shown to be a valueless abandoned Explorer experiment. Conditional permission to discard work with no value therefore did not justify discarding the article, reverting old checkouts or restoring removed instructions. Nothing was deleted, cleaned or reset. This does not prevent later targeted removal of an identified disposable output. Private editorial/client content is not reproduced here.

## Additional visual verification

The coordinator did not author the visual CSS. An [independent replay](../experiments/explorer-clean/independent-review.mjs) checked baseline and variant at 390, 820, 900, 901, 1024, 1180 and 1440px: [14 viewport checks](../experiments/explorer-clean/independent-review-receipt.json), no outer overflow or page errors, visible header controls within the viewport, and exact removal of the appended style reconstructing the baseline. Visual inspection confirms calmer framing; the increased Reader spacing also reduces the facts visible at once. This is a trade-off to assess, not evidence of lower cognitive load.

## Status

Research and visual prototypes remain authorized. Production Explorer changes, new normative contracts, a universal metamodel and external outreach have not been accepted. The proposed priority is visual clarity and precise language now, a bounded relational/semantic experiment in parallel, and a concrete collaboration conversation if the owner chooses to send it. Sources, prototypes and observed limitations remain inspectable through the initiative.
