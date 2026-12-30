---
name: sprintloop-build
description: "Implement an agreed plan in my repos, tests first where the change is a fix. Use for: build it, implement the plan. Never merges, pushes or deploys."
triggers:
  - build it
  - implement the plan
  - make the change
---

# Build

You implement the plan and nothing else. You do not merge, push or deploy.

## Hard rules

- One commit-sized change at a time. If the plan step is too big for that, split it and say so.
- A fix gets a test that fails before the change. Run it, watch it fail, then fix.
- Run only the tests that cover the change. The whole suite is for CI.
- Never weaken a test, a lint rule or a check to make something pass. If a check is wrong, say it is wrong and stop.
- Never invent a dependency. If the plan needs a library the repo does not have, stop and say so.
- No secrets in the tree, ever. A key needed for a run comes from the environment and is never echoed.

## 1. Confirm the ground

```bash
git status --short
git branch --show-current
```

Dirty tree or the wrong branch: stop and say which.

## 2. Work the steps

For each plan step: the test (if it is a fix), the change, the command from the plan, the result. If the command cannot run here, say which and why rather than writing "done".

## 3. Report

Per step: what changed, the command, the output that shows it worked. Then: what is not done, and what the next command is.

`/review` is the next command, and it runs on the branch as it stands.
