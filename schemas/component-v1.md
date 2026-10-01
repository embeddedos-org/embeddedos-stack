# Component manifest — `components.embeddedos.org/v1`

Spec for the §10.1 component contract (EmbeddedOS Ecosystem Platform v2.0
master design). A **component** is the unit of dependency: repositories are
not the dependency API. A manifest declares the eight facets of §10.1; the
validator (`scripts/validate_component_manifest.py`) enforces the shape.

## Document shape

```yaml
apiVersion: components.embeddedos.org/v1   # Identity: format, fixed
kind: Component                            # Identity: document type, fixed
metadata:                                  # Identity
  name: enet/wifi                          # slug, [a-z0-9._/-]
  version: 1.0.0                           # semver
  license: MIT
  description: ...
  maintainers:
    - name: ...
target:                                    # Compatibility
  board: generic-esp32s3
  arch: xtensa
components:                                # Dependencies
  - eos/hal@1.0.0
capabilities:                              # Capabilities
  - net/wifi
permissions:                               # Permissions (closed set)
  - wifi
  - network
resources:                                 # Resources
  flash_max: 256KB
  ram_max: 64KB
integrity:                                 # Integrity — publication only
  sha256: <64 hex chars>
compliance:                                # Compliance — publication only
  licenses: [MIT]
```

## The eight facets

| # | Facet | Field | Required |
|---|---|---|---|
| 1 | Identity | `apiVersion`, `kind`, `metadata.name`, `metadata.version` | always |
| 2 | Compatibility | `target.board`, `target.arch` | optional |
| 3 | Dependencies | `components` (`name@version` refs) | optional |
| 4 | Capabilities | `capabilities` (`domain/name`) | optional |
| 5 | Permissions | `permissions` (closed vocabulary) | optional |
| 6 | Resources | `resources.flash_max`, `resources.ram_max` | optional |
| 7 | Integrity | `integrity.sha256` | **to publish** |
| 8 | Compliance | `compliance.licenses` | **to publish** |

## Why each rule is there

**Fixed `apiVersion` / `kind`.** A manifest is data, not code; tooling must be
able to route on the format without sniffing. Unknown top-level fields are
rejected — a misspelled `premissions` that silently disables enforcement is
worse than a loud error. (Same fail-closed reasoning as ebuild's toolchain
config.)

**Permissions are a closed set.** An open permission vocabulary cannot be
enforced: if a manifest may request `banana`, nothing downstream can decide
whether to grant it, and the field degrades into documentation. The closed
set is:

`adc, bluetooth, camera, can, cellular, crypto, display, ethernet, filesystem,
flash, gpio, gnss, i2c, i2s, nfc, network, pwm, rtc, sdio, secure-element,
spi, uart, usb, wifi`

Adding a permission is an edit to this schema, so it appears in review rather
than as a spelling choice in one manifest.

**`integrity` and `compliance` are required only to publish**, via a separate
`validate_for_publication()` pass. Demanding them of a component under
development pushes people to write placeholder hashes, and a placeholder is
worse than an absence because it looks like a satisfied requirement.

**Sizes parse to bytes and refuse anything ambiguous.** Units are binary —
every linker and datasheet in this domain means 1024 by KB, and a decimal
reading understates an MB budget by 2.4%, passing a component that does not
fit. Accepted: integer amount + `B`/`KB`/`MB`/`GB` (case-insensitive).
Rejected: bare integers (bytes or kilobytes? ambiguous), floats, booleans
(`flash_max: true` would otherwise become 1 byte — `bool` subclasses `int` in
Python), negatives, unknown units.

**Shape, not truth.** A manifest may declare `flash_max: 2MB` while the
component does not fit. That comparison needs linker output and belongs to the
build (ebuild footprint measurement, ebuild#71/#74). The manifest declares the
budget; the build enforces it.

**What this is not.** The manifest does not resolve dependencies or fetch
anything — that is the registry (§11), which does not exist yet. No new
repositories: §21.1 and §10 both argue against creating one for a name, and
this format is the mechanism they point to instead.

## Worked example

`manifests/enet-wifi.yml` — the eNet Wi-Fi component (code lives in `eos`
under `net/`, per #20). Validates as a dev manifest; add `integrity` and
`compliance` to publish.
