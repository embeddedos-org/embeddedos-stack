# Token-scope runbook: EOS_GITHUB_TOKEN vs private eVera

**Status:** decision-support (2026-10-08). Frames issue #26 for Aswin's
call. This doc does not fix anything; it records how to detect the
problem, what the options are, and what each costs.

## The problem (#26)

Five unified-build jobs (now in `ci.yml`) fail every scheduled run at the checkout
step:

- Build Python -- eVera
- Build Mobile -- eVera
- Build Browser Extension -- eVera
- Build VS Code Extension -- eVera
- Build Electron Desktop -- eVera

with `fatal: repository 'https://github.com/embeddedos-org/eVera/' not found`.

## How to detect it

The signature is specific: **404 on clone, not an auth error.**
`EOS_GITHUB_TOKEN` can read every public repo in the matrix; for the
private `eVera` it gets the "not found" response GitHub returns when a
token lacks read access (GitHub deliberately does not distinguish
"no access" from "does not exist"). If the failure were an expired or
malformed token, the public-repo checkouts in the same matrix would
fail too -- they don't.

## Root cause

The token was never granted read access to `eVera` (or it expired / was
rescoped after being granted). `eVera` is the only private repo in the
unified-build matrices, so it is the only one affected.

## Options for Aswin's call

| Option | What changes | Cost |
|---|---|---|
| **A. Grant the token read access to eVera** | Org/repo settings: give the token's identity `read` on `embeddedos-org/eVera` | Keeps the unified build whole; the token's blast radius grows by one private repo (read-only) |
| **B. Trim eVera from the unified-build matrix** | Remove the five eVera jobs from the unified build in `ci.yml` | eVera builds only in its own repo CI; the "unified" build is no longer unified |

Option A is recommended: the unified build's value is covering the
whole org in one run, and read-only access to one private repo is the
minimum scope that preserves it.

## Note on the billing block

eVera's own CI is currently billing-blocked (private-repo minutes
exhausted), so even with the token fixed, the eVera jobs will queue
until the spending limit is raised. Fix the token scope and the billing
limit together; either alone leaves the jobs red.
