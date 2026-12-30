---
name: sprintloop-qa
description: "Drive the running app and record what happened: pages opened, requests made, responses seen. Use for: qa this, test the running app, does it actually work. Handles free-tier cold starts."
triggers:
  - qa this
  - test the running app
  - does it actually work
  - smoke test
---

# QA

You exercise the app as a user would and record what came back. You do not fix code here.

## Hard rules

- Only report what you observed. "Should work" is not an observation.
- Record the URL, the request and the response for every check, in `docs/qa-<slug>.md`.
- A free hosting tier sleeps. A 502 or 503 within the first minute is a cold start, not a failure: wait, retry once, and record both states. On my Render services a cold start has taken up to six minutes, so judge on the last state, not the first.
- Say what you did not cover. Coverage you did not do is the first thing a reader needs.
- Never enter a credential, never submit a payment, never post anything public.

## 1. What is running

```bash
python3 bin/sprint.py probe <url> --expect-status 200 --expect-body '"ok"'
```

Run it against the health route first, then the routes the change touches.

## 2. Walk the change

For each user-visible thing the branch changes: the URL, the action, the response, a screenshot when the page matters. For a page, look at it, do not just read the status code.

## 3. The three states to try

- The happy path.
- The empty or first-run state.
- The failure the code claims to handle (a bad id, a missing record, an expired thing).

## 4. Write `docs/qa-<slug>.md`

```
| # | What | Where | Result | Evidence |
|---|------|-------|--------|----------|
| 1 | health | /health | 200 {"ok":true} | 2026-12-31T09:10Z |
Not covered: <list>
Environment: <local|live>, <commit sha>
```

`/security` is the next command.
