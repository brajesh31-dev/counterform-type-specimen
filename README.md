# Counterform — Type Specimen

![Original geometric Counterform poster](src/assets/cover.svg)

**A fictional independent exhibition of the spaces inside and between letters.** Counterform is an original, static, multipage front-end template. The visual system is a high-contrast print index: ink, uncoated ivory, an acid-green registration colour, heavy rules, remarkably large display type and individually composed geometric plates. It is not a clone of a foundry or a native Framer project. [Live source preview](https://brajesh31-dev.github.io/counterform-type-specimen/).

## Contents

- [Experience](#experience)
- [Quick start](#quick-start)
- [Editing](#editing)
- [The local laboratory](#the-local-laboratory)
- [Accessibility and privacy](#accessibility-and-privacy)
- [Verification and delivery](#verification-and-delivery)
- [Files](#files)

## Experience

| Route | Purpose |
|---|---|
| Home | Exhibition cover, introductory narrative and four specimen cards |
| Specimens | Full plate index, linked individual studies |
| Interval | Serif rhythm and counter shapes |
| Datum | Sans alignment and visual mass |
| Ledger | Mono measure and repeating intervals |
| Signal | Dense headline emphasis and punctuation |
| Type Lab | Live settings and sample text |
| Field Notes | Three original short essays about counter, tracking and measure |
| Privacy | Clear local settings boundary and artwork provenance |
| Missing plate | Custom, no-index 404 entry point |

The four studies intentionally use familiar operating-system type stacks. They do not suggest that the template creator owns or distributes the fonts. The plates are independent SVG geometric drawings, not imported outlines, fonts or commercial specimen graphics. The illustration and the live type are distinct objects: the illustration introduces a concept, while the editable specimen demonstrates text layout.

## Quick start

Python 3 with its standard library and Node 24 are required to regenerate and verify. The generated static site itself needs no package installation.

```sh
python3 tools/art.py
python3 tools/build.py
python3 -m http.server 8080 --directory site
```

The generated site uses the configured GitHub project prefix by design. For a direct local server without that prefix, set `base_url` in the content file to a root URL, regenerate, then restore the deployment URL before committing. The included verifier serves every generated file directly for byte-level inspection; the hosted browser runner mounts the actual configured project prefix on loopback.

## Editing

The source index lives in `src/catalog.json`. Each entry has a stable slug, title, category, disclosed system stack, sample text, caption, essay and practical comparison exercise. A changed slug is a changed public route; update inbound links and review existing shared links. The build escapes text inserted in markup. The source art script creates the original SVG plates; to replace a plate, author a new self-contained vector with appropriate alternative text and the same editorial proportions. No commercial font or external image is required.

The generated file tree under `site/` is committed for review. Do not edit that tree by hand: edit source, regenerate and validate. The site prefix, canonical routes, sitemap and robots content all come from the same `base_url`.

## The local laboratory

The lab responds directly to native controls. Size ranges from 20 to 120 px; tracking from −10 to +25 percent of em; line height from 90 to 180 percent; measure from 18 to 60 ch. Alignment can be left, centre or right. Four system stacks are available and text is capped at 240 Unicode code points. Long words wrap so they cannot push the layout beyond its viewport. On small screens the displayed font size is subject to an intentional viewport clamp while the selected size remains visible and preserved.

Save layout records only six settings in a browser-local value: face, size, tracking, leading, measure and alignment. Text is never saved. Load keeps the current text; Reset restores a known demonstration; Clear removes the local key without sending or deleting anything from a service.

```mermaid
flowchart LR
    A[Native controls] --> B[Normalize values]
    B --> C[Preview text and CSS]
    B --> D[Save layout only]
    D --> E[Browser-local settings]
    E --> F[Load six settings]
    F --> B
```

No font uploads, signup, download, network submissions, payment, analytics or contact collection are included. Nothing here is represented as a real business or commercial offering.

## Accessibility and privacy

The index is linked with normal navigation. The mobile menu has a native toggle, Escape closes it and returns focus. Native labels, outputs, range controls, select lists, textarea and buttons preserve keyboard use. Preset status is announced with a polite live region, without announcing every slider tick. Each page has one H1, a main landmark with a skip link, and explanatory image alt text. Motion is limited to a modest card transition and respects the reduced-motion preference. No remote font requests or audio content occur.

## Verification and delivery

```sh
python3 tools/verify.py --deterministic
node tools/model-check.mjs
node tools/interaction-check.mjs
python3 tools/preview-check.py
BROWSER=google-chrome node tools/browser-check.mjs site
```

The first four checks run locally without a browser: deterministic builds, route and security checks, strict model checks, an actual application module in a synthetic DOM, and local HTTP byte checks. The final command requires an already installed real Chrome executable. It verifies every route at 930, 390 and 320 pixels under normal and reduced motion and exercises browser-native inputs, preset behaviour, touch and keyboard. Do not claim real-browser success on a machine without Chrome.

At source commit `d118a9ab742291da9023e5651d47fb4bfe026ea0`, [the actual hosted Pages and browser workflow](https://github.com/brajesh31-dev/counterform-type-specimen/actions/runs/52228601874) and [CodeQL](https://github.com/brajesh31-dev/counterform-type-specimen/actions/runs/52228601929) passed. Direct live checks matched nine canonical routes, sitemap, robots, custom 404 and three runtime assets (15 total); an unknown route returned genuine HTTP 404. The visual home/lab were independently inspected, synthetic text rendered live, and the native keyboard size control changed 72→73px before reset returned 72px. All four actual security alert categories showed zero open findings. Pinned Pages and CodeQL workflows accompany the source. No registry publication or release action is configured in this candidate. The local archive builder is withheld from this source preview pending project-specific rights approval. No license grant is made here.

## Files

- `src/catalog.json`: source content and canonical base.
- `src/model.mjs`: pure bounded layout model.
- `src/app.mjs`: state-driven native UI.
- `src/style.css`: print-inspired responsive system.
- `src/assets/`: six original vector illustrations.
- `tools/`: art, static build, security/model/browser/HTTP checks and local ZIP.
- `site/`: exact generated deployment tree.
- `docs/`: editor, design, interaction, delivery and validation guidance.

See [NOTICE.md](NOTICE.md) for provenance and rights. This is a source candidate for review, not a claim of public deployment.
