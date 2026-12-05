# Variant kits

Most brands have one kit, and nothing here applies to them. A **variant** is a second, complete kit for the same brand in the other mode: a light kit for a brand whose site is dark, or a dark kit for a brand whose site is light. It has its own tokens, rules, surfaces and guardrails, and shares the brand's fonts, logos and icons.

## When a variant is the right tool

- The brand makes documents in a mode its website does not show (a dark site, light decks and proposals).
- The other mode changes the rules, not only the colors: where a glow is allowed, what the primary button is, which surfaces a document alternates, how much of a view is dark.

When the two modes are the same design with the colors swapped (a site that honours `prefers-color-scheme`), use the theme pair in one kit instead: `render.tokensDark` / `render.tokensLight` in [the capture workflow](capture-workflow.md). A variant is never invented: with no evidence of the other mode, the brand has one kit.

## What makes a kit a variant

- `manifest.variant` is `light` or `dark`. A kit without the field is the brand's only kit or its default one.
- `manifest.derivedFrom` names the kit it took fonts, logos and icons from and the documents its design was read from.
- `canonicalDomain` and `workspaceOId` are the brand's own, the same as on its other kit.
- Everything else is a normal kit: `tokens.css`, `manifest.json` with the full `render` block, `brand-kit.md`, `components.html`, fonts, logos, `icons.json`. It passes the same validation, pre-gate and lint.

## Which kit a document uses

The workspace's default kit, always, unless the person or the run asks for the other one by name ("the light kit", "dark version"). A skill never picks a variant by the kind of document it is making; that choice belongs to the workspace and the person. When a variant is asked for and the brand has none, use the default kit and say so in one line.

- Local cache: `brand_cache.py canonical <domain> --workspace <id> --variant light` prints the variant's cache root, `<base>/<workspace>/<domain>/variants/light`. `brand_cache.py status <cache-root>` lists the variants a brand's root holds.
- Workspace: `brand_kit_get_default` returns the default kit. When the tool accepts a `variant` argument, pass the one asked for; when it does not, list the workspace's `brand-kit` assets and read each manifest's `variant`.

## Capturing a variant from the brand's own documents

A website capture produces the kit the site is. The other mode comes from the brand's own material: decks, proposals, PDFs or HTML documents the person supplies. They are the evidence, the way the crawled pages are for a site capture.

1. **Start from the brand's existing kit.** Resolve it (cache, then workspace). Copy its `fonts/`, logo files, mark and `icons.json` into a new staging directory. No kit yet: capture the site first.
2. **Read the documents.** Render each to images (`render.py --file <doc.html> --out <png>`, or the page images of a PDF) and view them. For HTML, read its stylesheet: the custom properties, the type rules and the component classes are the measured values. Embedded base64 assets are stripped before reading, never pasted into context.
3. **Derive the design the documents show.** The same roles as a site capture (surfaces, ink, accent, type, shape, depth), then what only documents show: composition, label colors, patterns, diagrams, format sizes, motion, co-branding. Record what the documents do, including what they never do. A partner's or prospect's colors and logos in a co-branded document are content, not the brand: leave them out of the tokens and name no partner in the kit.
4. **Write the kit** as the author agent does: `tokens.css`, `manifest.json` with `variant`, `derivedFrom`, the full `render` block and the surfaces of this mode, and `brand-kit.md` with the document sections filled from evidence. Values the documents do not show (a button, when no document has one) are derived from the brand's other kit and listed under assumptions.
5. **Render, check and lint**: `render_gallery.py <kit>`, `kit_validation.py <kit>`, `gate_check.py <kit>/components.html`, `check_adherence.py`. Fix until all pass.
6. **Test it blind.** The gallery shows web components; a variant made for documents is judged on a document. Give a fresh agent only the kit folder and the words of one or two pages of a supplied document (what each says, never how it is laid out, and never the document itself), have it build those pages, and put its render beside the original. What it guessed or got wrong is what the kit failed to say: add the rule or token, and repeat once. This replaces the site fidelity judge, which has no site to compare against.
7. **Promote and host.** `brand_cache.py promote <staging> --domain <d> --workspace <w> --write-checksums` reads `variant` from the manifest and writes the variant's own cache root, leaving the brand's kit untouched; `mark-ready` on that root. Host it as `<slug>-brand-kit-<variant>` with category `brand-kit`. Hosting a variant does not make it the workspace default; that is a workspace setting the owner changes.
