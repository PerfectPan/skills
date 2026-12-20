# Prompt templates

Use only the fields the task needs. Resolve missing facts or leave them out. Never invent components, decoration, or business rules to fill a template. Apply any [palette override](palettes.md) before combining the prompt.

## New diagram

```text
Audience and purpose: <where readers will see the diagram and what they should learn>
Scope: <include and omit>
Content: <subjects, components or steps, and responsibilities>
Connections: <source → destination | label | direction, with machine, process, or data boundaries where relevant>
Layout: <overview, flow, sequence, or comparison, with reading order, groups, and emphasis>
Exact text: <verbatim titles, identifiers, labels, and annotations>
Style: <strokes, material, type, depth, background brightness, neutrals, and approved adjustments>
Final palette: <colors and their assigned meanings>
Input images: <role of each image and visual traits to borrow>
Output: <count, aspect ratio, language, display size, transparency, format, and editable source needs>
Checks: <critical links, legibility, style, and final palette>
```

Verify dimensions, transparency, and editability against the tool's actual output. A requested property in the prompt is only a goal.

## Local edit

```text
Edit target: <the current image>
Scope: <region, object, or label>
Change: <old → new, with exact replacement text>
Preserve: <unaffected text, layout, nodes, arrow endpoints, boundaries, and colors>
Visual reference: <optional image and the specific traits it supplies>
Output: <original specifications or approved changes>
Checks: <requested change and nearby areas to inspect for regressions>
```

For a color change, specify the final assignments and preserve relationships, text, layout, and style. Recheck text and fine-line contrast. For a text correction, preserve everything else. If the user also requested a new layout, follow the approved redraw scope.

When seeking confirmation, summarize the brief in natural language. Ask only about undecided choices that affect the result. Skip the form when the user has already approved the work.
