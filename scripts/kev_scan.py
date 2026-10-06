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
2 on usage/IO errors.

Matching is intentionally conservative (normalized substring in either
direction); false positives are possible and should be triaged, not
silenced.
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


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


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
        text = resp.read().decode("utf-8", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    entries = []
    for row in reader:
        cve = (row.get("cveID") or "").strip()
        product = (row.get("product") or "").strip()
        if cve and product:
            entries.append((cve, product))
    return entries


def main(sbom_path):
    if not os.path.isfile(sbom_path):
        print(f"::error::SBOM not found: {sbom_path}")
        return 2
    deps = component_names(sbom_path)
    print(f"scanning {len(deps)} SBOM components")

    entries = kev_entries()
    print(f"KEV catalog: {len(entries)} entries")

    normed = {d: norm(d) for d in deps}
    hits = []
    for cve, product in entries:
        pn = norm(product)
        if not pn or len(pn) < 3:
            continue
        for dep, dn in normed.items():
            if pn in dn or dn in pn:
                hits.append((cve, product, dep))
                break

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
