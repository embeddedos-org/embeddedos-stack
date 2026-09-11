# Getting Started

## Repository purpose

EmbeddedOS Unified Build, Test & Release Manifest

## First steps

1. Read the [README](https://github.com/embeddedos-org/embeddedos-stack/blob/master/README.md) for the project's supported setup and usage path.
2. Clone the repository and enter its directory:

```bash
git clone https://github.com/embeddedos-org/embeddedos-stack.git
cd embeddedos-stack
```

3. Check the root project inputs below before installing dependencies or selecting a build tool.
4. Review [Development](Development) before changing code, and [Security](Security) before reporting a vulnerability.

## Root project inputs

- `Dockerfile`: Container build definition.
- `package.json`: Node.js package manifest.
- `pyproject.toml`: Python project manifest.

## Scope note

The default branch inspected for this page was `master` at [`666292d5406d`](https://github.com/embeddedos-org/embeddedos-stack/commit/666292d5406d4cdd8545ea7251945b37f2cebf04). This page intentionally does not invent a universal build command when the repository's own documentation does not provide one.
