---
name: diagram-style
description: Create, edit or review a technical illustration, visual architecture diagram or diagram prompt when requested, including style and palette choices. Skip ordinary explanations, general images and simple Mermaid or ASCII diagrams.
---

# Technical diagrams

A request for technical artwork or a named diagram style is enough. For example, “给这篇技术文章配一张架构图” and “用 Graphite 画一下” both qualify. For a plain explanation or a text diagram, answer in the requested format. Choose the operation below.

- **Explore** — Show styles or [palettes](references/palettes.md). Confirm sample content and count before generating examples.
- **Prompt only** — Return the assembled [prompt](references/prompt-structure.md) without generating an image.
- **Edit** — Inspect the target. A specific correction already authorizes that edit. State what to preserve, then recheck nearby areas.
- **Create or redraw** — Confirm the brief below.

## Style and palette

Accept names, aliases and IDs. Read only the selected style. Clarify ambiguous references such as “the previous one” when the image is unavailable.

| Style and ID | Chinese aliases | Appearance, default colors, and best use |
| --- | --- | --- |
| [Graphite Light](references/graphite-light.md) · `graphite-light` | 浅底 Graphite、浅色工程图 | Fine graphite lines on warm white with teal and clay orange. Dense architecture diagrams and print. |
| [Graphite Dark](references/graphite-dark.md) · `graphite-dark` | 深底 Graphite、黑色工程图 | Fine steel lines on graphite black with yellow-green and peach paths. Dark presentations. |
| [Soft Dimension](references/soft-dimension.md) · `soft-dimension` | 柔和立体、柔和立体插画 | Small matte objects with soft shadows in apricot, sage, and dusty blue. Technical overviews. |
| [Field Notes](references/field-notes.md) · `field-notes` | 手绘笔记、手绘技术笔记 | Hand-drawn graphite, warm paper, legible text, and sparse vermilion. Lessons and explanations. |
| [Editorial Tonal](references/editorial-tonal.md) · `editorial-tonal` | 编辑无框色块、Anthropic 技术博客风 | Borderless Flexoki Light blocks, a vertical title accent, and color-matched right-angle connectors. Main paths and decision flows. |

Keep each style's default colors unless the user specifies a palette or override. Apply overrides to generation and verification. Keep one-off adjustments local to the image.

## Confirm the brief

Inspect input images. Mark each as content, visual reference, or edit target. Borrow only visual traits from style examples. Verify or omit unknown facts.

Combine unresolved choices in one short proposal. Cover audience and purpose, exact labels, scope, connections, reading order, style, palette, count, language, aspect ratio, display size, transparency, format and editability. For architecture, check each `source → destination | label | direction`.

Wait for approval unless the user already supplied a complete brief and asked to proceed, approved it, or delegated the choices. Reconfirm only material changes such as extra images, altered scope, connections, style, palette or medium.

## Generate and verify

Use the host's authorized image tools and requested medium. Explain raster limitations before promising editable output. If generation is unavailable, supply the prompt and reference roles without installing or switching services. Save separately unless replacement was requested.

Inspect the actual result at display size. Check exact text, nodes, arrow endpoints, directions, boundaries and legend, then legibility, spacing, linework, materials and final palette. Fix defects locally. If a defect persists, explain the limitation before expanding the run.

Show the result, file and reusable prompt. State unchecked details and remaining defects. Only change saved presets on explicit request.
