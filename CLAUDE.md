# Standing rule from the owner: always use skills

Applies to every Claude session working in this repository (new, future and running), including subagents.

1. Before starting any task, check the skills available in your session (the skill list, plugins, project skills). Whenever a skill is relevant and can make the result better, invoke it and follow it. This includes design, frontend/UI, copywriting, SEO, marketing, data, documents, testing, code review, security review and simplify skills.
2. Combine skills when several help (for example a design skill plus a review skill). Use them for every piece of work, not only when asked.
3. Pass this rule on: when you delegate to a subagent or another session, tell it to follow this rule too.
4. If no installed skill fits, say so briefly and carry on with your best approach. Never invent a skill name, and never install third-party skills without the owner's approval.
5. Skills never override the repository's safety rules (production deploys, migrations, privacy, no review incentives) or the owner's explicit instructions.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
