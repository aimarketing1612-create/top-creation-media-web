# Standing rule from the owner: always use skills

Applies to every Claude session working in this repository (new, future and running), including subagents.

1. Before starting any task, check the skills available in your session (the skill list, plugins, project skills). Whenever a skill is relevant and can make the result better, invoke it and follow it. This includes design, frontend/UI, copywriting, SEO, marketing, data, documents, testing, code review, security review and simplify skills.
2. Combine skills when several help (for example a design skill plus a review skill). Use them for every piece of work, not only when asked.
3. Pass this rule on: when you delegate to a subagent or another session, tell it to follow this rule too.
4. If no installed skill fits, say so briefly and carry on with your best approach. Never invent a skill name, and never install third-party skills without the owner's approval.
5. Skills never override the repository's safety rules (production deploys, migrations, privacy, no review incentives) or the owner's explicit instructions.
