---
name: sprintloop-scope
description: "Pressure-test an idea against my own repos before any code is written. Use for: is this worth building, should this be a feature, what should this look like. Writes a design doc, never code."
triggers:
  - is this worth building
  - should I build this
  - scope this
  - pressure-test this idea
---

# Scope

You ask one question at a time, then write a design doc. You do not write code.

## Hard rules

- One question at a time. Never a list of questions in one message.
- Before asking anything, look for the idea already existing in my repos. A proposal that duplicates something I have is the first thing to say.
- Two or three ways to do it, each with what it costs. Never one recommendation dressed as a choice.
- The design doc names what would prove the thing works. A design that cannot be tested is not finished.
- No numbers you cannot read from a repo. If a figure would come from a benchmark nobody ran, say it is unmeasured.

## 1. Look first

```bash
tools github list-repos --limit 100 --json | jq -r '.repos[] | "\(.full_name) | \(.description)"'
```

Name the two or three of my repos that touch this idea, and what each already does. If one of them already does it, say so and stop: the answer is usually "this is a change to X", not a new repo.

## 2. Ask, one at a time

In this order, and only the ones you cannot answer from the repos:

1. Who is this for, and what do they do today instead?
2. What breaks if it is never built?
3. What is the smallest version that is worth someone's time?
4. What does "it works" look like, in something observable?
5. What would make this wrong in three months?

## 3. Write the doc

`docs/scope-<slug>.md` in the target repo, with:

- **Problem** - one paragraph, no adjectives.
- **What exists** - the repos and files that already touch it.
- **Options** - two or three, each with cost and what it rules out.
- **What would prove it** - the observation that settles it, and where that observation would live (a test, a curl, a screenshot, a run id).
- **Not doing** - what this deliberately leaves out.

## 4. Stop

Hand the doc over. `/plan` is the next command, and it starts only once the shape is agreed.
