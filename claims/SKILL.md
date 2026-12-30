---
name: sprintloop-claims
description: "Re-read every number and capability a README claims from the repo at head, and mark each one holds or stale. Use for: check the claims, is this README true, before anything goes public."
triggers:
  - check the claims
  - is this readme true
  - truth check
  - before this goes public
---

# Claims

A README is a promise about code. You check each promise against the code, at head, today.

## Hard rules

- Every number in the README gets a row: the number, the line, how you re-read it, and the verdict.
- A count is re-read from the tree, not remembered. A count that came from a run on an older commit is stale until re-read.
- "Deployed", "production", "users" are capability claims and get the same treatment: a live URL that answers, or the claim is not made.
- No verdict of "holds" without the command that shows it.
- If something cannot be re-read here (a paid API, a private dataset), the verdict is "unverifiable here" and the row says why.

## 1. Extract the claims

```bash
python3 bin/sprint.py claims <repo-path>
```

It prints every line of the README that carries a number, a URL or a capability word, with its line number.

## 2. Re-read each one

- Test counts: count the test functions at head, and say which commit.
- Endpoint counts: count the route decorators.
- Live URLs: probe them and record the status.
- Benchmarks: name the dataset, the method and the producing commit, or mark it unverifiable.
- "Built" vs "deployed": the code existing and the thing answering are two different claims.

## 3. Write the table

```
| Claim | Line | Re-read how | Verdict |
|---|---|---|---|
| 82 test functions | 107 | grep -c 'def test_' at 2af6f60 | holds |
| CI green at e51b639 | 5 | run on a commit that is no longer head | stale, replaced with a date |
```

## 4. Fix or report

A stale number gets corrected to what the tree says, with the date it was counted. A capability the code does not have is deleted, not softened. Where the fix is a product claim rather than a fact, it goes to the owner.

`/ship` is the last command.
