# sprintloop

**A sprint order for coding agents, pointed at my repos.** Nine commands. One of them, `find`, takes a repo and produces a verified finding: a defect with a line, a reproduction, and a test that fails before the fix. The other eight run in sequence: pressure-test an idea, plan it with its test plan, build it, review it for provable bugs, run the app and look at it, check what it exposes, check what it claims, then open a pull request that says what was checked and how to undo it.

Markdown skills plus one small Python helper. No paid keys, no network calls except the ones a command names, nothing that merges or deploys on its own.

## Why this exists

Built after reading [gstack](https://github.com/garrytan/gstack) (MIT, by Garry Tan). The shape is gstack's: a sprint order of slash commands for a coding agent, each one with hard rules about what it may not do. The words here are written for my repos and my stack, not copied from it.

What came from gstack: the loop itself (scope, plan, build, review, qa, security, ship), the rule that a review only fixes what it can prove, the rule that a review never commits or pushes, the rule that a pull request says what was checked and how to undo it, and the habit of naming what a skill has not proven.

What is mine: `claims` (a gate that re-reads every number in a README from the repo at head, because my resume rules are the same rule), `qa`'s cold-start handling for a free hosting tier, and the per-repo command table in each skill, which names my actual repos and their actual test commands.

## The loop

| Command | When | What it produces | What it may not do |
|---|---|---|---|
| `/find` | on any repo, before anything else | a finding record: commit, file:line, the failing test and its output, the smallest fix, the nearest tests re-run, and what was not run | report a finding it has not reproduced |
| `/scope` | before building | `docs/scope-<slug>.md`: the problem, what already exists in my repos, two or three ways to do it, what would prove it works | write code |
| `/plan` | once the shape is agreed | `docs/plan-<slug>.md`: steps, files, the test plan, and what would make each test pass while broken | touch code |
| `/build` | to implement | the change, with a test that fails first when the change is a fix | merge, push, deploy |
| `/review` | on a branch with work | findings with file:line, trigger and consequence; serious vs informational; fixes only for what it can prove | commit, push, merge |
| `/qa` | against something running | `docs/qa-<slug>.md`: what was opened, what came back, what was not covered | call it covered if it was not |
| `/security` | before shipping | secrets scan, authz check, dependency review, and a list of what it could not check | print a key |
| `/claims` | before anything public | every number in the README re-read from the repo at head, each one marked holds or stale | leave a number it could not re-read |
| `/ship` | to open the PR | a pull request that lists the checks run, the artefacts, and how to undo it | merge, deploy, or spend |

## Install

Skills are directories with a `SKILL.md`. Copy or symlink the ones you want into your agent's skills folder:

```bash
for s in find scope plan build review qa security claims ship; do
  ln -s "$PWD/$s" ~/.claude/skills/sprintloop-$s
done
```

The helper is Python 3, standard library only:

```bash
python3 bin/sprint.py --help
```

## What it has and has not proven

Filled in by the run recorded in [docs/run-2026-12-31.md](docs/run-2026-12-31.md). Until that file exists, assume nothing here has been run end to end.

## Licence

MIT. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
