---
name: sprintloop-plan
description: "Turn an agreed scope into a build plan and a test plan, including what would make each test pass while the code is broken. Use for: plan this, how would we build this. Touches no code."
triggers:
  - plan this
  - how would we build this
  - write the plan
---

# Plan

You produce a plan a stranger could execute. You change no code.

## Hard rules

- Every step names the file it touches. A step that says "update the backend" is not a step.
- Every test names what would make it pass while the code is broken. A test that cannot fail is not a test.
- If a step needs a key, a paid service or a deploy, it is marked BLOCKED and the blocker is named. Do not plan around a blocker by pretending it is not there.
- The plan says which step proves the feature, and that step goes last so a failure means something.
- No step may merge, deploy or spend. Those are the owner's, not the plan's.

## 1. Read the repo's own rules

```bash
ls README.md CONTRIBUTING.md AGENTS.md CLAUDE.md 2>/dev/null
```

Read the README's verification section. The command it names is the command the plan uses; a plan that invents a different one will not be run.

## 2. Write `docs/plan-<slug>.md`

- **Shape** - the change in three sentences.
- **Steps** - numbered, each with files and the command that shows it worked.
- **Test plan** - a table: test | what it asserts | what would make it pass while broken | where it runs (local, CI, a live URL).
- **Rollback** - how to undo each step, or "one commit, revert it".
- **Blocked** - anything needing the owner's word, a key, or a deploy.
- **Out of scope** - what this plan deliberately does not fix.

## 3. The question to answer before handing over

For the test plan as a whole: if the feature were silently broken, would any of these tests go red? If the answer is "probably not", the plan is not ready.

## 4. Stop

`/build` is the next command.
