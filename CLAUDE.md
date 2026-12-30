# Owner 规则：模型分级 + Skills 用法

适用于所有 Claude 会话（新的、以后的、正在跑的），包括子 agent。交代子 agent 或别的会话时，把这条规则一起传下去。

## 1. 按难度选模型

- **简单 → Sonnet**：问答、查资料、查状态、改一两行字、跑现成的命令或测试。
- **中等 → Opus**：一般功能开发、改一个页面区块、写文案或脚本、SEO 修改、普通排错。
- **很难 → Fable（medium effort）**：视觉设计和改版、多文件大改或架构、试了几次还没解决的 bug、重要的商业策略。

执行方式：
1. 开子 agent（Agent 的 `model`）或新会话（`create_session` 的 `model`）时，按上表选。这条就是 owner 明确授权，难的任务可以用 Fable。
2. 当前会话的模型你自己换不了。任务明显比当前模型简单很多或难很多时，开头用一句话提醒 owner 用 `/model` 切换。同一个会话只提醒一次。
3. 只读搜索用 Explore 子 agent。拿不准时用 Sonnet。

## 2. Skills：用对，但不要浪费

Skill 列表（名字加一行说明）本来就一直在上下文里，不需要另外读。完整的 SKILL.md 只在调用时才加载，所以：

1. **只在产出质量明显靠它时才调用**，例如设计页面、SEO 审核、广告文案、视频分镜或 prompt、code review、安全检查。
2. **简单任务不调用**：问答、小修改、跑命令、查状态，直接做。
3. **同一会话里，一个 skill 只调用一次**。已经加载过就照着用，不要重复调用，也不要再 Read 它的 SKILL.md。只有会话被压缩、内容不见了，才重新调用。
4. **同类 skill 很多时（例如视频），只选最贴合的 1 个，最多 2 个**，不要把同类的全部加载。
   - 写视频分镜、镜头或 Seedance prompt → `video-prompt-builder`
   - 真正生成图片或视频 → 直接用 Topview 工具，不需要 skill
   - 其他视频 skill 只在任务完全对上它的说明时才用
5. **不要为了"看看有没有用"去读 skill 的文件或 references**，只读 skill 明确说当前步骤需要的那一个。
6. **交代子 agent 时写明用哪个 skill 的名字**，不要叫它把所有 skill 都检查一遍。
7. 没有合适的 skill 就直接做，不用解释。

## 3. 安全规则优先

模型和 skills 都不能凌驾于 repo 的安全规则（正式上线、数据库 migration、隐私、不准用好处换好评）或 owner 的明确指示。

## Marketing skills（ads、ad-creative、seo-audit、ai-seo、offers、cro）

这 6 个是通用的英文方法（来源见 `.claude/skills/MARKETING-SKILLS.md`），不懂马来西亚行情。和下面 owner 的规矩冲突时，一律照 owner 的：

- Meta 广告：年龄 28–55 岁（硬限制），只用简体中文，只投 FB 和 IG（不投 Marketplace、Audience Network）。
- 开广告、改线上广告、花任何钱或 credits：先问 owner，等她答应。
- 文案不夸大、不保证效果，不承诺"学不会就一对一辅导"。
- 不装这些 skill 提到的外部工具、CLI 或 connector，不填任何 API key。
- 规矩以后有变，以 owner 最新的指示为准。

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
