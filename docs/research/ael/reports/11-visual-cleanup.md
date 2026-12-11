# Cleaner appearance for the existing Product Explorer

2026-12-11. Experimental visual direction for [ProductShape #339](https://github.com/juangcarmona/productshape/issues/339). This responds to the owner's clarified priority: **Product Explorer is part of ProductShape and already works well; explore a cleaner visual appearance inspired by the clarity of AEL's demonstrations.** It is independent of lifecycle views, model semantics, methodology changes or new functionality.

## Review the actual variant

- [Side-by-side comparison gallery](../experiments/explorer-clean/index.html)
- [Working visual variant](../experiments/explorer-clean/variant.html#/artifacts/UC-CHECKOUT?a=light)
- [Working released baseline](../experiments/explorer-clean/baseline.html#/artifacts/UC-CHECKOUT?a=light)
- Reader: [baseline desktop](../experiments/explorer-clean/baseline-reader-1440-light.png), [variant desktop](../experiments/explorer-clean/variant-reader-1440-light.png), [variant phone](../experiments/explorer-clean/variant-reader-390-light.png)
- Overview: [baseline dark](../experiments/explorer-clean/baseline-overview-1440-dark.png), [variant dark](../experiments/explorer-clean/variant-overview-1440-dark.png), [variant phone dark](../experiments/explorer-clean/variant-overview-390-dark.png)

These are actual renders of the same compiled Shop model: **39 artifacts and 105 authored relationships**, preserved from ProductShape source `73206cd3f530ead361e73221e17f50f5126f1cce` and CLI `0.26.1`. The experiment keeps ProductShape's identity, system fonts, semantic kind/status colors, icons, artifact tokens and existing information architecture. It copies no AEL CSS, source, visual assets or branding.

## Visual direction

The candidate reduces repeated framing and makes title, metadata and authored prose more distinct:

| Area | CSS-only treatment | Intended visual effect / trade-off |
| --- | --- | --- |
| Reader identity | Slightly stronger artifact title and product name; revision loses its badge border | Clearer hierarchy without changing the displayed identity or revision information |
| Metadata | Replace tinted enclosing panel with two thin horizontal rules; remove nested reference borders at rest | Less box-within-box repetition. Reference links remain native links, keep kind markers and regain borders on hover; discoverability still needs owner review |
| Catalog | Lighter group weights, quieter dividers and neutral selected-row surface | Reduce competing emphasis; selected state retains its accent rule, bold label and existing state attributes |
| Relationship groups | Flatten enclosing rounded outlines into row separators | More like a compact reading instrument; disclosure controls, labels, counts and member lists remain present |
| Maps | Neutral canvas, solid quiet group outlines and neutral secondary node borders | Reduce the visual competition between kind regions and nodes while preserving kind-colored left strokes and all kind labels/icons |
| Attention state | Retain a crisp kind-colored outline and existing selection/focus signals; remove decorative neon blur | Quieter attention treatment. This is a visual preference to assess, not a claim that the current permitted neon treatment is defective |
| Shared controls | Softer framing; existing dimensions, names and actions | Keep search, Lens, navigation, appearance and keyboard help available |

The basis was ProductShape's actual `src/public-site/design-system.md`, `CON-BRAND`, `QR-PRESENTATION` and current Explorer stylesheet, together with the installed interface-design skill's web/verification guidance. The direction stays compact, neutral, text-first and low-radius. It does not import AEL's identity or require a CSS framework, web font or runtime resource.

## What remained identical

`build.mjs` takes the preserved generated HTML and appends one `style` block. Removing that block reconstructs the original file exactly. [Build receipt](../experiments/explorer-clean/build-receipt.json) preserves baseline/variant/CSS hashes and identical inline-script hashes.

- Embedded compiled data, source content, JavaScript and body markup are byte-identical.
- Overview, Focus, Columns, Catalog/Reader, ranked search, Business Lens, deep links, mobile navigation, appearance controls and keyboard help use the existing implementation.
- No model, source production code, generated compiler contract or navigation logic was edited.
- Map font sizes, line heights, icon sizes, node dimensions and computed coordinates were not changed. The override changes map decoration only; it does not guess new typography around fixed geometry.
- Existing light/dark/system behavior, URL state and offline self-contained execution remain unchanged.

The copied baseline is 230,887 bytes; the variant is 233,214 bytes, including the 2,327-byte appended style block. This is an experimental generated output, not a new distribution or approved feature.

## Executed verification

[Verification receipt](../experiments/explorer-clean/verification-receipt.json) records:

- **16 matched screenshots:** Reader and Overview × baseline/variant × 1440×1000/390×844 × light/dark. Both candidates use the same routes, selected artifact and appearance state.
- **12 graph comparisons with materialized content:** Overview, Focus and Columns at both sizes/themes have identical computed font metrics, inline geometry, rendered positions and bounds. Each comparison includes 53/67/120 graph elements respectively. Four additional Reader comparisons have no materialized map yet; they are not counted as graph evidence.
- Control/state inventories match between candidates across all sixteen route/size/theme comparisons. Existing icons, labels, links, visibility and selection/expansion state remain intact. The CSS adds no `display:none`, hidden control or omitted meaning.
- Actual offline exact-ID search returns `UC-CHECKOUT` as the single result; Escape dismisses its dialog. Business Lens still exposes the governing payment rule, and navigation reaches Columns through the existing control.
- Actual keyboard focus retains a solid 2px outline. On the phone, the menu still exposes views and appearance controls; selecting dark appearance works. Reduced-motion preference was active during verification.
- No page errors or external requests were observed. Document width remains 1440 or 390px in the captured states; existing map pan/zoom affordances remain available.

[Additional receipt](../experiments/explorer-clean/contrast-and-header-receipt.json) checks representative Reader and Overview text against their actual backgrounds in both themes. Lowest sampled ratios are 7.50:1/7.38:1 in the Reader and 5.41:1/6.98:1 in Overview (light/dark). The palette itself is unchanged. Visible desktop header controls remain within the 1440px viewport. This is sample coverage, **not** a full WCAG certification or proof of every interaction path.

The first verification attempt incorrectly waited for an Overview map while opening Reader, where maps are lazily materialized. That test timed out; the wait was removed and the final run checks actual view content instead. It was a harness assumption, not a working Explorer failure.

## Decision still open

This establishes a working CSS-only direction with preserved behavior in the exercised states. It does not demonstrate improved comprehension, usability or preference. The owner should judge whether the quieter framing and hierarchy match the intended visual direction, especially reference-link affordance and crisp attention versus neon. Any accepted production styling would then receive representative self-model/large-model, keyboard, touch and accessibility checks before a ProductShape change ships. No PDaC normative change or new Explorer functionality is needed to explore this appearance.
