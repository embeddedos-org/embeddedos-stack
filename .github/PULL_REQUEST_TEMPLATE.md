## Closing issue

<!-- Required for human-authored pull requests. Use a GitHub closing keyword and an issue in THIS repository. Cross-repository links, plain mentions, and placeholders do not satisfy policy. -->

Fixes #<same-repository issue number>

> Replace the placeholder above with a real issue number before requesting review. The exact trusted automation identities maintained by embeddedos-org are exempt.

## Summary

<!-- Explain what changed and why. For manifest changes, name the tier/repo entries touched in `ecosystem.json`. -->

## Validation

<!-- List the commands or manual checks you ran, and their results. -->

- [ ] `pytest tests/` (or the relevant subset: `tests/unit/`, `tests/functional/`, `tests/performance/`, `tests/simulation/`) passes.
- [ ] `npm test` (manifest schema validation + stats) passes for manifest changes.
- [ ] `ruff` / `mypy` findings reviewed for Python changes.
- [ ] `manifests/*.yml` version pins still use immutable tags (no `rev: master`).
- [ ] No secrets, credentials, internal hostnames, or production data are included.
- [ ] User-facing or operational documentation is updated when behavior changes.

## Risk and rollout

<!-- Describe compatibility concerns, rollout steps, and rollback options. Write "None" only when genuinely not applicable. -->
