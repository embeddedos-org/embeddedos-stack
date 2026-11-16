#!/usr/bin/env python3
"""Scan a CycloneDX/SPDX SBOM against the CISA Known Exploited
Vulnerabilities (KEV) catalog.

Stdlib-only. Mirrors the matching logic of the org's reusable workflow
(embeddedos-org/.github `reusable-kev-scan.yml`); kept as a repo script so
the unified-build KEV gate can scan a freshly generated SBOM in the same
job instead of requiring a committed one.

NOTE (2026-10-05): the JSON catalog URL the reusable workflow uses
(.../json/known_exploited_vulnerabilities.json) currently 404s on
cisa.gov; the CSV feed (.../csv/known_exploited_vulnerabilities.csv) is
live and current. This script uses the CSV feed. The reusable workflow
needs the same fix.

Usage: python3 scripts/kev_scan.py <sbom.cyclonedx.json | sbom.spdx.json>
Exit 0 when no KEV matches, 1 with the CVE IDs when matches are found,
2 on usage/IO errors and when there was nothing to compare: the download
was not the catalog (no `cveID`/`product` columns, or no row with a
product name that can be matched), or the SBOM names no component. An empty side cannot produce a match, so it
is reported as an error instead of as "no CISA KEV matches" (#48).

Matching is intentionally conservative (a KEV product's word tokens
appearing contiguously in a dependency's tokens, or vice versa); false
positives are possible and should be triaged, not silenced. Raw character
substrings are not used: they matched this repo's own `efab` package to
"Brocade Fabric OS" (brocad-efab-ricos) and `actions/github-script` to
"Git" on every run.
"""
import csv
import io
import json
import os
import re
import sys
import urllib.request

KEV_URL = (
    "https://www.cisa.gov/sites/default/files/"
    "csv/known_exploited_vulnerabilities.csv"
)

REQUIRED_COLUMNS = ("cveID", "product")


class ScanError(Exception):
    """The scan had nothing to compare; the gate must not pass on it."""


def tokens(s):
    return tuple(re.findall(r"[a-z0-9]+", s.lower()))


def contains_run(haystack, needle):
    n = len(needle)
    return any(haystack[i:i + n] == needle for i in range(len(haystack) - n + 1))


def comparable_product(product):
    """Product tokens, or () when find_hits() would skip the product."""
    pt = tokens(product)
    return pt if len("".join(pt)) >= 3 else ()


def find_hits(entries, deps):
    toks = {d: tokens(d) for d in deps}
    hits = []
    for cve, product in entries:
        pt = comparable_product(product)
        if not pt:
            continue
        for dep, dt in toks.items():
            if dt and (contains_run(dt, pt) or contains_run(pt, dt)):
                hits.append((cve, product, dep))
                break
    return hits


def component_names(sbom_path):
    with open(sbom_path, encoding="utf-8") as f:
        data = json.load(f)
    names = set()
    # CycloneDX: {"components": [{"name": ...}]}
    for c in data.get("components", []) or []:
        n = c.get("name")
        if n:
            names.add(str(n))
    # SPDX: {"packages": [{"name": ...}]}, skip the DESCRIBES doc package
    for p in data.get("packages", []) or []:
        n = p.get("name")
        if n and n != "NOASSERTION":
            names.add(str(n))
    return names


def kev_entries():
    req = urllib.request.Request(KEV_URL, headers={"User-Agent": "embeddedos-kev-scan"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        # utf-8-sig: a byte-order mark would otherwise become part of the
        # first column name and the catalog would be refused as "no cveID".
        text = resp.read().decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
    if missing:
        raise ScanError(
            "KEV download is not the catalog: no column "
            + ", ".join(repr(c) for c in missing)
            + f" in the header of {KEV_URL}"
        )
    entries = []
    for row in reader:
        cve = (row.get("cveID") or "").strip()
        product = (row.get("product") or "").strip()
        if cve and product:
            entries.append((cve, product))
    if not any(comparable_product(product) for _, product in entries):
        raise ScanError(
            f"KEV catalog has no row with a product name that can be matched ({KEV_URL})"
        )
    return entries


def main(sbom_path):
    if not os.path.isfile(sbom_path):
        print(f"::error::SBOM not found: {sbom_path}")
        return 2
    deps = component_names(sbom_path)
    if not any(tokens(d) for d in deps):
        print(f"::error::SBOM names no component, nothing to scan: {sbom_path}")
        return 2
    print(f"scanning {len(deps)} SBOM components")

    try:
        entries = kev_entries()
    except ScanError as exc:
        print(f"::error::{exc}")
        return 2
    print(f"KEV catalog: {len(entries)} entries")

    hits = find_hits(entries, deps)
    if hits:
        print("::error::CISA KEV matches found:")
        for cve, product, dep in sorted(set(hits)):
            print(f"::error::  {cve}: KEV product {product!r} matches dependency {dep!r}")
        return 1
    print("no CISA KEV matches")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <sbom.json>")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
