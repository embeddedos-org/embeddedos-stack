# EmbeddedOS Component Manifest v1

Implements the component contract in §10.1 of the v2.0 master design.

§10 states the rule this format exists to serve:

> Repositories should not be the dependency API.

A component is the unit of dependency. It is not a repository, and several
components may live in one repository — `eos` alone owns the kernel, `net/`,
`services/crypto/` and the filesystem, each of which is separately consumable.

## The eight fields

§10.1 names eight facets of the contract. Each maps to a top-level key:

| §10.1 facet | key | required |
|---|---|---|
| Identity | `metadata` — name, version, namespace, publisher | yes |
| Compatibility | `compatibility` — API/ABI, arch, SoC, target constraints | yes |
| Dependencies | `dependencies` — components and version ranges | no |
| Capabilities | `capabilities` — features exported | no |
| Permissions | `permissions` — hardware/security/network requested | no |
| Resources | `resources` — flash/RAM/storage budgets | no |
| Integrity | `integrity` — hashes, signatures, provenance | for publication |
| Compliance | `compliance` — license, SBOM, security metadata | for publication |

`metadata` and `compatibility` are required for any manifest to be meaningful:
without identity there is nothing to depend on, and without compatibility a
resolver cannot tell whether a component fits the target.

`integrity` and `compliance` are required only to publish to the registry. A
component being developed locally has neither a signature nor an SBOM yet, and
demanding them early would push people to write placeholder values — which is
worse than absence, because a placeholder looks like a satisfied requirement.

## Permissions are a closed set

`permissions` accepts only names from a fixed vocabulary. An open set cannot be
enforced: if a manifest may request `permissions: [banana]`, nothing downstream
can decide whether to grant it, and the field becomes documentation rather than
a control.

The vocabulary is deliberately small and grows by amendment to this schema, so
adding a permission is a visible change rather than a spelling choice in one
manifest.

## Resource budgets are byte counts

`flash_max` and `ram_max` accept `2MB`, `512KB`, `1048576`. All normalise to
bytes. The suffix forms exist because §10's own example uses them; the byte
value is what a build can compare a linker map against.

The units are binary — `1KB` is 1024 bytes — because that is what every linker
and every datasheet in this domain means by it.

## What this does not do

It validates shape, not truth. A manifest may declare `flash_max: 2MB` and the
component may not fit; that comparison belongs to the build, which has the
linker output. Enforcing it needs `ebuild`'s footprint measurement, which is
still in review (embeddedos-org/ebuild#71, #74).

Nothing here resolves dependencies or fetches anything. Resolution is the
registry's job (§11) and does not exist yet.
