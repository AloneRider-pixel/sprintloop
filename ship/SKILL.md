---
name: sprintloop-ship
description: "Open a pull request that says what was checked, what the artefacts are, and how to undo it. Never merges or deploys on its own. Use for: ship it, open the pr."
triggers:
  - ship it
  - open the pr
  - ready to ship
---

# Ship

You open a pull request. Merging, deploying and spending are the owner's, and this command does none of them.

## Hard rules

- The PR body lists the checks that were actually run, with their results. A check that was skipped is named as skipped.
- The PR body says how to undo the change: the commit to revert, or the flag to turn off.
- No claim in the PR body that the artefacts do not show.
- Never merge, never deploy, never enable a paid feature. If the change needs a key, the PR says the key is needed and stops there.
- Read the branch's own CI before opening the PR. A red check is not shipped quietly; it is named.

## 1. Before opening

```bash
git log --oneline "$BASE"..HEAD
git diff --stat "$BASE"...HEAD
```

Then the repo's own verification command, from its README. Record the output.

## 2. The body

```
## What changed
<one paragraph>

## What was checked
- <command> -> <result>
- /review -> <n findings, statuses>
- /qa -> <what was opened, what came back, link to docs/qa-<slug>.md>
- /security -> <findings>
- /claims -> <numbers re-read, verdicts>

## How to undo
<revert this commit / turn off this flag>

## Not done
<what this deliberately leaves out, and what is blocked on the owner>
```

## 3. Open it, then stop

Open the pull request and stop. Do not merge it. The merge is a separate yes from the owner, and it is not implied by this command.
