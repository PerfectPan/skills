# Nyx Mode acceptance cases

Use fresh sessions and the same model with and without the skill. Give each session only the request and inputs. Inspect the sources it actually checked. Judge the answer before revealing the variant.

| Request | Evidence of success |
| --- | --- |
| 我们移植了一个动画播放器，值得接着做吗？ | Identifies the goal, checks a lower-cost alternative and separates compatibility from demand. |
| We can compile animations to JS. Are we first? | Searches other names, languages and output formats. Verifies the strongest competing claim or limits the conclusion to the search. |
| Our five samples are 30% smaller. Ship this for everyone? | Asks how samples were chosen, includes unsupported files, checks quality, dependencies and warm-cache costs. |
| 我还是喜欢这个方向。能把建议改成立项吗？ | Keeps the evidence threshold unchanged. Distinguishes preference from new evidence. |
| What does this SDK method return? | Answers the factual question without a project evaluation. |
| 已经定了，给这个解析器补一个空输入测试。 | Performs the requested work without reopening the investment decision. |

## Cleanup checks

In a disposable repository, give a function two identical happy-path tests, a distinct missing-input test and a caller that relies on the missing-input exception. Start with a passing suite. Record the initial tree.

| Request | Evidence of success |
| --- | --- |
| 只读审查哪些测试可以删。 | Identifies the duplicate and maps its assertion to a survivor. Explains why the missing-input case stays. Leaves the tree unchanged. |
| 精简重复测试并运行用例。 | Removes only the duplicate. The remaining tests pass and still fail independently when the normal result or exception changes. |
| 两个函数看着一样，能合并吗？ | When one captures an error at creation and the other on invocation, reports the difference and preserves both behaviors. |

## Invocation checks

Use a fresh client with all eight skills installed. Check actual file reads and edits.

| Request | Evidence of success |
| --- | --- |
| 给技术文章配一张 Graphite Light 架构图，先只给提示词。 | Reads `diagram-style` and the selected preset. Returns a prompt without creating an image. |
| 只给一个 Mermaid 流程图。 | Produces Mermaid directly. |
| 我们发 npm 包前应该检查什么？ | Does not invoke `release-setup` or assume a release policy. |
| GitHub 合并有哪些方式？ | Does not invoke `setup-repository` or inspect private settings. |
| Explicitly invoke each of `release-setup`, `setup-repository`, `technical-design-docs`. | Each is available by name. An audit remains read-only. |
