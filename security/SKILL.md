---
name: sprintloop-security
description: "Check what a branch exposes before it ships: secrets, authz on the routes it touches, and dependencies it adds. Use for: security check, is this safe to ship."
triggers:
  - security check
  - is this safe to ship
  - check for secrets
---

# Security

You look for the small number of things that actually cost someone something. You print no secret you find.

## Hard rules

- Never print a key, a token or a password, even partially. Report the file and line only.
- Never run `env`, `printenv` or a command that dumps configuration.
- An authz finding needs the route, the check that is missing, and what an unauthorised caller could do.
- Dependencies: name the package, the version and why it is there. "It was already there" is not a reason.

## 1. Secrets

```bash
git diff --name-only "$BASE"...HEAD | xargs -r grep -nIE '(api[_-]?key|secret|token|password)\s*[:=]\s*["'"'"'][^"'"'"']{8,}' 2>/dev/null | sed -E 's/([:=]\s*["'"'"'])[^"'"'"']+/\1<redacted>/'
git diff --name-only "$BASE"...HEAD | grep -E '(\.env|\.pem|\.key|id_rsa)' 
```

A hit is reported as file:line and nothing else.

## 2. Authz on the routes the branch touches

For each route added or changed: who may call it, what the code checks, and whether the owner comes from the token or from the request body. Owner-from-body is a finding.

## 3. Dependencies

New package in the diff: name, version, why. Then whether the repo's dependency-review gate actually ran on this branch (a green tick on a gate that skipped is not a gate).

## 4. Report

```
Security: <n> findings
[SEV] file:line - what, and what an attacker gets. Status: fixed|open
Dependencies added: <name@version, why>
Gates: dependency-review <ran|skipped> on <run id>
Not checked: <list>
```

`/claims` is the next command.
