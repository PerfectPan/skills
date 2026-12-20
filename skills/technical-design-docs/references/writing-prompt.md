# Chinese writing and review rules

Use these rules with the current [terminology dictionary](jargon-dictionary.yaml). Its Chinese entries give context, exceptions, and examples for individual expressions.

## Writing

- Lead with the decision and its evidence. State who acts, what they do, the inputs and outputs, and the result. Give each paragraph one subject and use complete sentences with explicit actors. Use lists for parallel items.
- Keep the tone factual. Remove emotional reactions, rhetorical questions, conversational prompts, particles, and filler. Watch for adverbs such as 「自然」「果然」「怪不得」 when used for emphasis.
- Give each number a source, unit, and measurement basis. Mark estimates 「估算」, use 「约」 for approximate amounts, and label unverified claims 「未验证」. Remove unsupported numbers or flag the missing evidence. Use 「必须」 or 「应当」 for real constraints and avoid emphatic 「千万」.
- Use descriptive headings. Remove slogans, verdicts such as 「难的不是 X，是 Y」, and repeated conclusions. Explanatory comparisons in body text may stay.
- Define each concept once and use the same term throughout. Reserve English for actual identifiers and established terms. Use 「接口定义」 for requests, responses, and fields, 「调用约定」 for how the two sides interact, and 「约束」 for rules. Keep 「契约测试」.
- Replace jargon, metaphors, colloquial verbs, and literal translations with the concrete action or technical meaning. For example, use 「实际耗时」 for elapsed time, 「超时检测」 for timeout detection, and 「补偿扫描」 for a compensation scan.

## Dictionary scan

1. Scan one `category` at a time across the agreed scope, including headings, HTML comments, table cells, and text in diagrams or SVG `text` elements. Match `source` in context. Treat X and Y in heading patterns as placeholders. Apply heading rules only to headings.
2. Check `false_positives` at each occurrence before taking action. Preserve words such as 「酒吧」「呢喃」「喇嘛」, established terms such as 「测试夹具」「内存对齐」「字节对齐」「PID 补偿器」「灰度门禁」, and identifiers containing incidental matches. Distinguish 「pp」 as a unit from the letters in `app`.
3. Read `note` and the before/after `examples` when needed. For `action: replace`, choose the `target` whose `context` fits. For `delete`, remove the expression and restore a grammatical sentence. For `context_dependent`, determine the intended meaning first. Preserve uncertain wording and flag it 「待确认」.
4. After editing, repeat the category scan until no applicable violations remain. Recheck replacements that introduce another match. Report unresolved cases or inaccessible diagram text instead of claiming a clean scan.

## Review only

Check each paragraph against the writing rules and run the same dictionary scan without editing. List issues in document order. For each, give the page, paragraph, or line, the issue type (tone, terminology, or sentence structure), the original wording, the reason, and a suggested revision. Mark uncertain suggestions 「待确认」.
