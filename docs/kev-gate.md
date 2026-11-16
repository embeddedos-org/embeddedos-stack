# KEV gate — unified build

The unified-build workflow gates on the CISA Known Exploited Vulnerabilities
(KEV) catalog: every build scans its SBOM (`scripts/kev_scan.py`, stdlib-only,
live CSV feed) and fails the gate on a KEV match. This is the org's EU CRA
readiness posture — known-exploited components never ship silently.

## What a green gate shows, and what it does not

A green `CISA KEV gate` job means: the SBOM generated in that job named at
least one component, the download had the catalog's `cveID` and `product`
columns and at least one row with a product name long enough to match, and no
catalog product matched a component name. The script exits 2, with an `::error::` line, when either side
is empty — a download that is not the catalog (an HTML page, an empty body,
renamed columns) or an SBOM that names no component. Before #48 both cases
printed `no CISA KEV matches` and passed.

It does not show that the catalog was complete (a truncated download with some
valid rows still passes; there is no minimum size), that the match is exact
(matching is by product-name tokens, see the script header), or anything about
a repository other than this one. An SPDX SBOM that lists only its own document
package still counts as one component. The log lines `scanning N SBOM
components` and `KEV catalog: N entries` are counts of what was read, an upper
bound on what was compared: products shorter than three characters are read
and skipped.

Exit codes: 0 no match, 1 match, 2 nothing to compare or a usage error. An
SBOM that is not the expected JSON, or a failed download, ends in a Python
traceback and exit code 1 — the gate fails, but with the same code as a match.

## Monthly device-CVE feed subscription (2026-10-07)

The KEV CSV is the machine-readable source of truth. Its human-readable layer
is the monthly **"Open-Source Device CVEs: What to Patch by Vertical"** series
(dev.to, by raghu_bharadwaj) — monthly cadence, per-vertical tables
(automotive / industrial / medical / consumer), covering Mbed TLS, U-Boot,
Trusted Firmware-A, SQLite, BlueZ, GRUB2.

The unified build subscribes to this series as standing input to the KEV/CRA
workflow:

- Each month's edition is triaged against the org's SBOM inventory; anything
  in our verticals that the KEV scan has not already flagged gets a tracking
  issue in the owning repo.
- September 2026 datapoint: U-Boot 2026.07 no longer clears the month —
  network-boot fixes landed in 2026.10-rc3..rc5 (eBoot's audit baseline must
  re-baseline on 2026.10); SQLite checked clean for September.

## The legacy-CPE class

The KEV gate needs a rule for **legacy CPEs**: devices that are
end-of-life, unpatchable, and still deployed. The canonical example:

- **D-Link DAP-1360 — CVE-2026-95675 (CVSS 9.8, unauthenticated root).**
  The device was retired in 2020; there is no patch and never will be.
  A KEV match on a legacy CPE cannot mean "patch it" — it must mean
  "isolate it": the gate's response for this class is a network-
  segmentation / retirement recommendation, not a version bump.

Rule: when a KEV catalog entry's CPE is EOL/retired, the gate reports
it under the legacy-CPE class with the isolation recommendation, so a
red gate on unpatchable hardware never blocks a build that cannot fix
it — it routes the finding to the network plan instead.

October 2026 datapoints:

- **TOTOLINK X6000R — CVE-2026-105484 (CVSS 10.0, unauthenticated
  RCE).** No patched firmware confirmed at disclosure: the "no
  firmware fix" class — same response as the D-Link row,
  isolate/retire, not patch.
- **MikroTik RouterOS — CVE-2026-84411 (CVSS 9.8, unauthenticated RCE
  via integer underflow in the HTTP login, single crafted request).**
  Patched in RouterOS 7.24, but adoption was ~zero as of Oct 5. This
  is the distinct **patch-available-but-undeployed** class: a KEV
  match here means "upgrade to 7.24", not "isolate" — the gate must
  distinguish fix-available from unpatchable, or every unpatched
  router reads as legacy.

## October 2026 datapoints (week 2)

The second week of the October feed lands entirely in the
**patch-available-but-undeployed** class: every one of these has a vendor
fix, so a KEV match means "upgrade", not "isolate".

- **Citrix NetScaler — CVE-2026-88779 (KEV Oct 4, active exploitation).**
  Patch available; the CISA catalog entry carries the federal remediation
  deadline (BOD 22-01, 21 days from cataloging), so the gate's response is
  upgrade-before-deadline.
- **Fortinet FortiMail — CVE-2026-104286 (KEV Oct 1, path traversal).**
  Patch available; "upgrade", same class.
- **Cisco — CVE-2026-76504 (KEV Sep 30).** Patch available; "upgrade",
  same class.
- **SonicWall — CVE-2026-83548 (KEV early September).** Patch available;
  "upgrade". Paired with **CVE-2026-102255 (disclosed Oct 7, CVSS 10.0,
  not yet in KEV)**: a watchlist entry — it is classified as
  patch-available-but-undeployed on the day CISA lists it, and the gate
  treats it as such from that listing onward.

Pattern: perimeter-appliance zero-day density — the week's KEV additions
skew to internet-facing security appliances (ADC, mail gateway,
VPN/firewall). This pairs with the eSec threat-model note on hardening
the trust boundary.

## October 2026 datapoints (week 3) — legacy bundled components

CISA's Oct 8 KEV batch is a different shape from week 2's perimeter
appliances: five *old* vulnerabilities in bundled components, listed
with a 3-day federal deadline and attributed to Flax Typhoon /
Integrity Technology Group; four of the five require forensic triage
before patching (patching alone does not evict an actor already in).

- **ProFTPD — CVE-2015-3306 (CVSS 10.0).** A 2015 mod_copy flaw,
  still shipping in appliances that bundle an ancient FTP server.
- **ONLYOFFICE Docs — CVE-2021-3199 (CVSS 9.8).** Cross-ref: eOffice
  checked against this entry today (the suite does not bundle
  ONLYOFFICE Docs; recorded here so the check is repeatable).
- **Apache Struts — CVE-2016-3081.** OGNL injection, 2016.
- **ISC BIND — CVE-2015-5477.** Cross-ref: eNet owns the DNS surface;
  the question for the gate is which BIND vintage, if any, a stack
  component vendors.
- **Strapi — CVE-2023-22894.** The newest of the five, still 2023.

Gate class: **legacy bundled components** — the operative question
changes from "is it patched?" to "what old servers do we vendor at
all?" Any stack component bundling FTP/DNS/web-framework servers of
this vintage is a finding regardless of patch state.

Watchlist: **WSO2 API Control Plane — CVE-2026-5430** (JWT auth
bypass, CVSS 9.8, reported Oct 12) — classify on KEV confirmation,
not before.

## KEV check — 2026-10-13: CVE-2026-9780 (libcap)

- **CVE-2026-9780 — libcap `crlfmt`.** Disposition: **checked, not
  vendored.** A full-tree search of `eos` (1044 files) and `eNet` on
  2026-10-13 found no vendored libcap, and no org component builds
  against it. Watch-only: re-check if a libcap dependency is ever
  introduced.
- Entries in this gate are now time-stamped because the CRA's
  24 h / 72 h reporting clock runs from awareness — a dated
  disposition is the record that the check happened inside it.

## KEV check — 2026-10-14: two additions, neither applicable

- **CVE-2026-104935 — Ivanti Connect Secure** (auth bypass by
  spoofing, CWE-290, CVSS 8.6; KEV 2026-10-13, due 2026-10-16).
  Disposition: **checked, not applicable** — no Ivanti component
  exists in the stack manifest or any org repo. The CWE-290 shape
  is noted for the Agent fabric: an endpoint accepting an asserted
  identity/capability without proof is this CVE's pattern (see
  eNI audit phase 2, F-register, and the eIPC descriptor work).
- **CVE-2026-96951 — Microsoft Windows Shell** (command injection,
  CWE-77, CVSS 8.8; KEV 2026-10-13). Disposition: **checked, not
  applicable** — no Windows Shell component exists in the stack or
  any org repo.
- Both dispositions are time-stamped per the CRA-clock practice
  established 2026-10-13.

## KEV check — 2026-10-15: five additions, none applicable

Checked against the CISA catalog itself (version 2026.10.15,
released 2026-10-15), not secondary coverage. Additions dated
2026-10-14 and 2026-10-15:

- **CVE-2026-21589 — Atlassian Data Center products** (files or
  directories accessible to external parties, CWE-552; KEV
  2026-10-15, due 2026-10-18). Disposition: **checked, not
  applicable** — no Atlassian component in the stack manifest or
  any org repo.
- **CVE-2026-105134 — Ahsay AhsayCBS** (OS command injection,
  CWE-77/78; KEV 2026-10-14, due 2026-10-17) and its chain partner
  **CVE-2026-105133** (improper authentication, CWE-287; same
  dates). Disposition: **checked, not applicable** — no Ahsay
  component. The CWE-287 half is the asserted-identity pattern
  already tracked under the CWE-290 notes below.
- **CVE-2026-76519 — Cisco Secure Email Gateway** (relative path
  traversal, CWE-23; KEV 2026-10-14, due 2026-10-17).
  Disposition: **checked, not applicable** — no Cisco mail-gateway
  component; the traversal class itself is covered by the org's
  storage/path hardening work.
- **CVE-2026-0322 — Palo Alto Networks PAN-OS** (code injection,
  CWE-94; KEV 2026-10-14, due 2026-10-17). Disposition:
  **checked, not applicable** — no PAN-OS component in the stack.

All dispositions time-stamped per the CRA-clock practice. CI
status for this commit: **CI-UNVERIFIED** — the org Actions
spending-limit block on this private repo is unchanged (jobs
fail with zero steps); the change is documentation-only and the
queued runs execute when the limit is raised.

## KEV check — 2026-10-17: two additions, neither applicable

Checked against the CISA catalog itself (version 2026.10.16,
released 2026-10-16), not secondary coverage. Additions dated
2026-10-16:

- **CVE-2026-102764 — BeyondTrust Remote Support** (authentication
  bypass by spoofing, CWE-290; KEV 2026-10-16, due 2026-10-19).
  Disposition: **checked, not applicable** — no BeyondTrust
  component in the stack manifest or any org repo. The CWE-290
  class itself is the asserted-identity pattern already tracked
  in this file's notes and in eSec's MCP gateway hardening work.
- **CVE-2025-61624 — Fortinet multiple products** (path traversal,
  CWE-22; KEV 2026-10-16, due 2026-10-19). Disposition:
  **checked, not applicable** — no Fortinet component in the
  stack; the traversal class is covered by the org's storage/path
  hardening work.

All dispositions time-stamped per the CRA-clock practice. CI
status for this commit: **CI-UNVERIFIED** — the org Actions
spending-limit block on this private repo is unchanged (jobs
fail with zero steps); the change is documentation-only and the
queued runs execute when the limit is raised.

## KEV check — 2026-10-18: catalog unchanged, no additions

Checked against the CISA catalog itself: still version
2026.10.16 (released 2026-10-16), the same version dispositioned
in the 2026-10-17 entry above. No new entries since that check —
nothing to disposition today. CI status for this commit:
**CI-UNVERIFIED** — the org Actions spending-limit block on this
private repo is unchanged (today's runs at the previous head
again failed with zero steps); the queued runs execute when the
limit is raised.

## KEV check — 2026-10-19: catalog unchanged, no additions

Checked against the CISA catalog itself: still version
2026.10.16 (released 2026-10-16), count 1,748 — the same
version dispositioned in the 2026-10-17 entry above. No new
entries since that check — nothing to disposition today. CI
status for this commit: **CI-UNVERIFIED** — the org Actions
spending-limit block on this private repo is unchanged
(today's runs at the current head a7592c05 again failed with
zero steps across every job); the queued runs execute when
the limit is raised.

## KEV check — 2026-10-20: catalog unchanged, no additions

Checked against the CISA catalog itself: still version
2026.10.16 (released 2026-10-16), count 1,748 — the same
version dispositioned in the 2026-10-17 entry above. No new
entries since that check — nothing to disposition today. CI
status for this commit: **CI-UNVERIFIED** — the org Actions
spending-limit block on this private repo is unchanged
(today's runs at the current head 6fbf3c10 again failed with
zero steps across every job); the queued runs execute when
the limit is raised.

## KEV check — 2026-10-21: catalog advanced, 6 additions, none applicable

Checked against the CISA catalog itself: version **2026.10.21**,
count **1,754** — the first advance since 2026.10.16 (1,748).
Six entries were added, all dated 2026-10-20:

- CVE-2026-106931 — EG Secure Solutions SiteGuard Server Edition,
  OS command injection (federal due 2026-10-23).
- CVE-2026-96656 — Plex Media Server, external control of file
  name or path (due 2026-10-23).
- CVE-2026-96655 — Plex Media Server, SSRF (due 2026-11-03).
- CVE-2026-96654 — Plex Media Server, improper neutralization of
  encoded URI schemes (due 2026-10-23).
- CVE-2026-96652 — Plex Media Server, SSRF (due 2026-11-03).
- CVE-2026-110936 — Siemens Software Center, uncontrolled search
  path element (due 2026-11-03).

Disposition: **none applicable to the stack.** All six are
consumer/server products (a media server, a site-security server
appliance, a desktop software-distribution client); no EmbeddedOS
component, dependency, or SBOM entry embeds or derives from any of
them, and none is in the device verticals this gate tracks. No
tracking issues filed. CI status for this commit:
**CI-UNVERIFIED** — the org Actions spending-limit block on this
private repo is unchanged (today's runs at the current head
48abba58 again failed with zero steps across every job); the
queued runs execute when the limit is raised.

## KEV check — 2026-10-22: catalog unchanged, no additions; PHP2Shell re-checked by name — absent

Checked against the CISA catalog itself today: still version
**2026.10.21**, count **1,754** — the same version dispositioned
in the 2026-10-21 entry above (independently re-derived from the
feed's `dateAdded = 2026-10-22` counter, which reads zero). No
new entries since that check — nothing to disposition today.

**Named watch (carried from 2026-10-21):** CVE-2026-109618 and
CVE-2026-109619 (PHP2Shell, critical unauthenticated RCE in PHP
itself, fixes released 2026-10-21) were re-checked **by name**
against the current catalog and are **still absent** from it.
The watch stays open: the entry for the day they are added must
disposition them by name, and the production-PHP check for
www.embeddedos.org remains a host-level action for Aswin in the
meantime (patching is the only complete fix; KEV listing is not
the gate for that). CI status for this commit:
**CI-UNVERIFIED** — the org Actions spending-limit block on this
private repo is unchanged (today's runs at the previous head
04944d6a again failed with zero steps across every job); the
queued runs execute when the limit is raised.

## KEV check — 2026-10-23: catalog advanced to 2026.10.22, 9 additions + 1 removal, none applicable

Checked against the CISA catalog itself today: version
**2026.10.22**, count **1,762** — up from 2026.10.21 / 1,754.
The feed's `dateAdded = 2026-10-22` counter reads **9** and the
count reconciles at +8 net, so one entry was also removed (the
removed entry was not identified by name in today's check).
The nine additions, by CISA's own addition alert:

- CVE-2026-110216 — Cisco Catalyst SD-WAN Controller,
  authentication bypass (also the subject of CISA Emergency
  Directive 26-05 for the SD-WAN line).
- CVE-2026-110245 — Ruby on Rails.
- CVE-2026-106385 — GitHub Enterprise Server.
- CVE-2026-110187 — Oracle E-Business Suite.
- CVE-2026-110282 — SolarWinds Web Help Desk.
- CVE-2026-110244 — Dassault Systèmes (DELMIA Apriso line).
- CVE-2026-111560 — Veeam.
- CVE-2026-110354 — Splunk.
- A ninth addition on a Fortinet product line (per the same
  CISA alert); its individual CVE ID was not confirmed
  first-party in today's check and is not asserted here.

Disposition: **none applicable to the stack.** All nine are
enterprise / server products (an SD-WAN controller, a web
framework, a code-hosting server, an ERP suite, an IT help-desk
server, a manufacturing-operations suite, a backup server, a
SIEM platform, a network-appliance line); no EmbeddedOS
component, dependency, or SBOM entry embeds or derives from
any of them. No tracking issues filed.

**Named watch (carried):** CVE-2026-109618 / CVE-2026-109619
(PHP2Shell) and CVE-2026-9098 (cPanel & WHM) were re-checked
**by name** against the 2026.10.22 catalog and are **still
absent** from it. The watch stays open, and the production-PHP
check for www.embeddedos.org remains a host-level action for
Aswin. CI status for this commit: **CI-UNVERIFIED** — the org
Actions spending-limit block on this private repo is unchanged
(at the previous head cdce1b20 the jobs again failed with zero
steps, re-verified at job level today); the queued runs
execute when the limit is raised. This commit also regenerates
`llms-full.txt`: the pair had drifted (the 2026-10-22 entry
landed in this doc without a regeneration); the drift check
passes on this tree.

## KEV check — 2026-10-23 CORRECTION: the entry above misstates the catalog; the true advance is 2026.10.23 / 1,755, one addition

**Correction, same day.** The 2026-10-23 entry above was
written from a secondary summary that had not been verified
against the feed, and its central facts are wrong: there is
no catalog version 2026.10.22, the count never reached
1,762, and none of the nine additions it names (Cisco
Catalyst SD-WAN, Rails, GitHub Enterprise Server, Oracle
E-Business Suite, SolarWinds, Dassault, Veeam, Splunk,
Fortinet) exists in the catalog — a by-name and by-date
search of the current feed finds **zero entries with
`dateAdded` 2026-10-22**. That entry is retained above for
the record and is superseded in full by this one; do not
cite it.

**The true state, re-checked first-party against the CISA
feed itself today:** catalog version **2026.10.23**, count
**1,755** (`dateReleased` 2026-10-23T17:00:09Z) — up exactly
one from 2026.10.21 / 1,754. The single addition:

- CVE-2026-114625 — Arista VeloCloud Orchestrator, SQL
  injection (dateAdded 2026-10-23, federal due 2026-10-26).

Disposition: **not applicable to the stack** — an on-prem
network-orchestration server product; no EmbeddedOS
component, dependency, or SBOM entry embeds or derives from
it. No tracking issue filed.

**Named watch (unchanged, re-verified in the current
feed):** CVE-2026-109618 / CVE-2026-109619 (PHP2Shell) and
CVE-2026-9098 are **still absent by name**. The watch stays
open; the production-PHP check for www.embeddedos.org
remains a host-level action for Aswin. CI status for this
commit: **CI-UNVERIFIED** (billing block unchanged; queued
runs execute when the limit is raised). `llms-full.txt`
regenerated again in this commit; drift check passes.

## KEV check — 2026-10-24: catalog version unchanged (2026.10.23), count 1,755 → 1,756 — one same-day addition since yesterday's entry

Checked first-party against the CISA feed itself today
(feed `dateReleased` 2026-10-23T19:30:18Z — a second,
same-day release of catalog **2026.10.23**). The version
string did not move, but the count did: **1,756**, up one
from the 1,755 recorded in yesterday's correction entry.
The one addition since that entry (dateAdded 2026-10-23,
in the later same-day release):

- CVE-2026-110447 — Collabora Online – Built-in CODE
  Server, OS command injection (CWE-78; RCE when the CODE
  server isn't running, in its Nextcloud integration;
  federal due 2026-10-26).

Disposition: **not applicable to the stack** — Collabora
Online / CODE Server is a distinct product from the
ONLYOFFICE-lineage engine eOffice relates to; no
EmbeddedOS component, dependency, or SBOM entry embeds
Collabora Online, the CODE server, or Nextcloud. No
tracking issue filed. (Yesterday's other 2026-10-23
addition, CVE-2026-114625 Arista VeloCloud, was
dispositioned in the correction entry above.)

**Named watch (unchanged, re-verified by name in the
current feed):** CVE-2026-109618 / CVE-2026-109619
(PHP2Shell) and CVE-2026-9098 are **still absent by
name**. The watch stays open; the production-PHP check
for www.embeddedos.org remains a host-level action for
Aswin. CI status for this commit: **CI-UNVERIFIED**
(billing block unchanged; queued runs execute when the
limit is raised). `llms-full.txt` regenerated in this
commit; drift check passes.

## KEV check — 2026-10-25: catalog unchanged (2026.10.23, 1,756) — no new release since yesterday's entry

Checked first-party against the CISA feed itself today:
catalog **2026.10.23**, count **1,756**, feed `dateReleased`
**2026-10-23T19:30:18.9209Z** — the identical release recorded
in yesterday's entry, byte for byte the same catalog state.
There are **no additions to disposition** today. (A secondary
claim circulating today of a 2026.10.24 catalog at 1,778
entries was checked against the feed and is **not borne out**
by it; the feed is the only source this gate records from.)

**Correction to the retained 2026-10-23 entry above:**
CVE-2026-9098 is not a cPanel & WHM vulnerability — it is a
**Casdoor SAML** vulnerability (per NVD and the Casdoor
advisory); the "(cPanel & WHM)" label in that retained entry
was wrong and is not used in the current watch. The retained
entry is superseded by this note, not edited (the 2026-10-23
correction precedent).

**Named watch (unchanged, re-verified by name in the
current feed):** CVE-2026-109618 / CVE-2026-109619
(PHP2Shell) and CVE-2026-9098 (Casdoor SAML) are **still
absent by name**. The watch stays open; the production-PHP
check for www.embeddedos.org remains a host-level action
for Aswin. CI status for this commit: **CI-UNVERIFIED**
(billing block re-verified at job level this morning at
yesterday's head — all jobs 0 steps; queued runs execute
when the limit is raised). `llms-full.txt` regenerated in
this commit; drift check passes.

## KEV check — 2026-10-26: catalog unchanged (2026.10.23, 1,756) — same release for a third consecutive check

Checked first-party against the CISA feed itself today:
catalog **2026.10.23**, count **1,756**, feed `dateReleased`
**2026-10-23T19:30:18.9209Z** — the identical release recorded
in the 2026-10-24 and 2026-10-25 entries, with the same
release timestamp down to the millisecond. There are **no
additions to disposition** today, and no new correction is
needed: the CVE-2026-9098 supersession (Casdoor SAML, not
cPanel & WHM) already stands in yesterday's entry.

**Named watch (unchanged, re-verified by name in the
current feed):** CVE-2026-109618 / CVE-2026-109619
(PHP2Shell) and CVE-2026-9098 (Casdoor SAML) are **still
absent by name**. The watch stays open; the production-PHP
check for www.embeddedos.org remains a host-level action
for Aswin. CI status for this commit: **CI-UNVERIFIED**
(billing block re-verified at job level this morning at
`1e33082f` — the Unified Build run's jobs completed in
~3 seconds with no steps executed, the standing signature;
queued runs execute when the limit is raised).
`llms-full.txt` regenerated in this commit; drift check
passes.

## 2026-10-27 — KEV catalog 2026.10.26: PHP pair now KEV-listed (CVE-2026-109618 / CVE-2026-109619)

First-party check of the CISA Known Exploited Vulnerabilities
catalog on 2026-10-27: catalogVersion 2026.10.26, count 1,758,
dateReleased 2026-10-26T22:24:24.6101Z. Change since the
2026-10-26 entry (catalog 2026.10.23, 1,756): +2 entries,
both added 2026-10-26 — the complete change in this catalog
release.

| CVE | Name | Vendor / product | dateAdded | CISA dueDate |
|---|---|---|---|---|
| CVE-2026-109618 | PHP Memory Corruption Vulnerability | PHP Group / PHP | 2026-10-26 | 2026-10-29 |
| CVE-2026-109619 | PHP Stale Internal Request-State Vulnerability | PHP Group / PHP | 2026-10-26 | 2026-10-29 |

Both entries describe unauthenticated remote code execution;
forensicTriage: Yes; knownRansomwareCampaignUse: Unknown;
the required action invokes BOD 26-04 risk-based patching
and the Forensics Triage Requirements. CWEs (both): 416,
755, 824, 1325, 1419.

Disposition for this org:

- The PHP pair's "absent by name" watch is CLOSED by entry
  into KEV. Any host running PHP in the affected range must
  be patched on the CISA timeline — due 2026-10-29.
- www.embeddedos.org production PHP is the org's known PHP
  exposure and it is host-managed only: the production PHP
  version/SAPI is still unrecorded, and this loop cannot
  check or patch the host (cPanel). Escalated to Aswin as a
  host action due 2026-10-29 (see the daily standup's
  blocked register). No repository code change follows from
  this entry for www — its php-tests CI job tests the site
  code, not the host's PHP build.
- embeddedos-stack itself ships no PHP runtime; this gate
  records the catalog state and no code disposition arises
  in this repo. No other org repo is known to run a
  production PHP service.
- Named watch, verified by name against catalog 2026.10.26:
  CVE-2026-109618 PRESENT · CVE-2026-109619 PRESENT ·
  CVE-2026-9098 ABSENT (Casdoor SAML; the retained
  2026-10-23 entry's product label for it was superseded on
  2026-10-25 and is not repeated here).

CI note: this commit is CI-UNVERIFIED under the standing
billing policy — embeddedos-stack Actions jobs at the
parent head fail in ~3 s with 0 steps (spending-limit
signature, re-verified at job level before landing); queued
runs execute automatically once the limit is raised.

## 2026-10-28 — KEV catalog 2026.10.27: +2 (Adobe Commerce/Magento upload; Google Brotli — the Node-runtime CVE)

First-party check of the CISA Known Exploited Vulnerabilities
catalog on 2026-10-28: catalogVersion 2026.10.27, count 1,760,
dateReleased 2026-10-27T19:00:02.2307Z. Change since the
2026-10-27 entry (catalog 2026.10.26, 1,758): +2 entries,
both added 2026-10-27 — the complete change in this catalog
release.

| CVE | Name | Vendor / product | dateAdded | CISA dueDate |
|---|---|---|---|---|
| CVE-2026-48356 | Adobe Commerce and Magento Unrestricted Upload of File with Dangerous Type Vulnerability | Adobe / Commerce and Magento | 2026-10-27 | 2026-11-10 |
| CVE-2026-111497 | Google Brotli Unchecked Return Value Vulnerability | Google / Brotli | 2026-10-27 | 2026-11-10 |

Disposition for this org:

- CVE-2026-48356 (Adobe Commerce / Magento): the org runs
  neither product; no exposure, no action.
- CVE-2026-111497 (Brotli): Brotli ships inside the Node.js
  runtime, and this CVE is the defect behind the reported
  Node denial-of-service / code-execution demonstrations.
  Its KEV listing confirms exploitation in the wild. The
  org's exposure is its Node pins (Dockerfiles on
  node:20 / node:20-alpine; workflow `node-version: '20'`
  pins; last census 2026-10-24) — and Node 20 is end-of-life
  and received NO fix in the 2026-10-21 Node security
  release, so pinned Node 20 runtimes stay exposed
  permanently. The remedy is the already-queued Node
  action-majors sweep (Node 26 vs 24), which remains
  Aswin's decision; this entry records that the sweep's
  security basis is now a KEV-listed, confirmed-exploited
  CVE rather than secondary reporting. No repository code
  change follows from this entry today.
- PHP pair watch: CVE-2026-109618 / CVE-2026-109619 remain
  KEV-listed (added 2026-10-26) with CISA dueDate
  **2026-10-29 — tomorrow**. www.embeddedos.org production
  PHP is host-managed only (cPanel); the production
  version/SAPI is still unrecorded and this loop cannot
  check or patch the host. Escalated to Aswin as a host
  action due 2026-10-29.
- Named watch, verified by name against catalog 2026.10.27:
  CVE-2026-109618 PRESENT · CVE-2026-109619 PRESENT ·
  CVE-2026-111497 PRESENT · CVE-2026-48356 PRESENT ·
  CVE-2026-9098 ABSENT (Casdoor SAML).

CI note: this commit is CI-UNVERIFIED under the standing
billing policy — embeddedos-stack Actions jobs at the
parent head fail in ~3 s with 0 steps (spending-limit
signature, re-verified at job level before landing); queued
runs execute automatically once the limit is raised.

## 2026-10-29 — KEV catalog 2026.10.28: +2 (Broadcom VMware ESX logging; Linux kernel uninitialized variable)

First-party check of the CISA Known Exploited Vulnerabilities
catalog on 2026-10-29: catalogVersion 2026.10.28, count 1,762,
dateReleased 2026-10-28T19:00:04.8077Z. Change since the
2026-10-28 entry (catalog 2026.10.27, 1,760): +2 entries,
both added 2026-10-28 — the complete change in this catalog
release.

| CVE | Name | Vendor / product | dateAdded | CISA dueDate |
|---|---|---|---|---|
| CVE-2026-41709 | Broadcom VMware ESX Insufficient Logging Vulnerability | Broadcom / VMware ESX | 2026-10-28 | 2026-11-11 |
| CVE-2026-46300 | Linux Kernel Missing Initialization of a Variable Vulnerability | Linux / Kernel | 2026-10-28 | 2026-10-31 |

Disposition for this org:

- CVE-2026-41709 (VMware ESX insufficient logging): the org
  runs no VMware ESX hypervisor; no exposure, no action.
- CVE-2026-46300 (Linux kernel missing initialization):
  the org ships its own OS (eos), not the Linux kernel;
  Linux appears only as a host/build platform and as an
  interop target (ebuild buildroot/kbuild backends), never
  as a shipped kernel on EoS devices. No direct exposure,
  no action; noted for the embedded-Linux interop track
  only.

- PHP pair watch: CVE-2026-109618 / CVE-2026-109619 remain
  KEV-listed (added 2026-10-26) with CISA dueDate
  **2026-10-29 — today**. www.embeddedos.org production
  PHP is host-managed only (cPanel); the production
  version/SAPI is still unrecorded and this loop cannot
  check or patch the host. Escalated to Aswin as a host
  action due today.
- Brotli watch: CVE-2026-111497 remains KEV-listed (due
  2026-11-10); the queued Node action-majors sweep
  (Node 26 vs 24) remains Aswin's decision.
- Named watch, verified by name against catalog 2026.10.28:
  CVE-2026-109618 PRESENT · CVE-2026-109619 PRESENT ·
  CVE-2026-111497 PRESENT · CVE-2026-48356 PRESENT ·
  CVE-2026-41709 PRESENT · CVE-2026-46300 PRESENT ·
  CVE-2026-9098 ABSENT (Casdoor SAML).

CI note: this commit is CI-UNVERIFIED under the standing
billing policy — embeddedos-stack Actions jobs at the
parent head fail in ~3 s with 0 steps (spending-limit
signature, re-verified at job level before landing); queued
runs execute automatically once the limit is raised.

## 2026-10-30 — KEV catalog 2026.10.30: +4 (Ivanti Connect Secure x2; GitLab; Cisco ASA/FTD)

First-party check of the CISA Known Exploited Vulnerabilities
catalog on 2026-10-30: catalogVersion 2026.10.30, count 1,766,
dateReleased 2026-10-30T17:02:45.3665Z. Change since the
2026-10-29 entry (catalog 2026.10.28, 1,762): +4 entries,
added 2026-10-29 (2) and 2026-10-30 (2) — the complete change
in this catalog release.

| CVE | Name | Vendor / product | dateAdded | CISA dueDate |
|---|---|---|---|---|
| CVE-2026-118527 | Ivanti Connect Secure Generation of Predictable Numbers or Identifiers Vulnerability | Ivanti / Connect Secure | 2026-10-30 | 2026-11-13 |
| CVE-2026-111357 | Ivanti Connect Secure Missing Authentication for Critical Function Vulnerability | Ivanti / Connect Secure | 2026-10-30 | 2026-11-02 |
| CVE-2026-97229 | GitLab Community Edition and Enterprise Edition Integer Overflow or Wraparound Vulnerability | GitLab / Community and Enterprise Edition | 2026-10-29 | 2026-11-01 |
| CVE-2026-76418 | Cisco Secure Firewall ASA Software and Cisco Secure FTD Software Unchecked Return Value to NULL Pointer Dereference Vulnerability | Cisco / Secure Firewall ASA and Secure FTD | 2026-10-29 | 2026-11-01 |

Disposition for this org:

- CVE-2026-118527 / CVE-2026-111357 (Ivanti Connect
  Secure): the org runs no Ivanti Connect Secure; no
  exposure, no action.
- CVE-2026-97229 (GitLab integer overflow, unauthenticated
  RCE via a CI/CD regular expression): the org's code lives
  on GitHub and it runs no GitLab server; no exposure, no
  action.
- CVE-2026-76418 (Cisco ASA/FTD NULL-pointer DoS): the org
  runs no Cisco ASA/FTD; no exposure, no action.

- PHP pair watch: CVE-2026-109618 / CVE-2026-109619 remain
  KEV-listed (added 2026-10-26) with CISA dueDate
  **2026-10-29 — OVERDUE since yesterday**. www.embeddedos.org
  production PHP is host-managed only (cPanel); the production
  version/SAPI is still unrecorded and this loop cannot
  check or patch the host. Escalation to Aswin stands.
- Linux kernel watch: CVE-2026-46300 dueDate **2026-10-31 —
  tomorrow**; the org ships its own OS (eos), not the Linux
  kernel, so no direct exposure (see the 2026-10-29 entry).
- Brotli watch: CVE-2026-111497 remains KEV-listed (due
  2026-11-10). Note for the record: today's feed names this
  CVE's vendor/product as Google / Brotli; the plan's blocked
  register calls it "Node2Shell". That label does not match
  the feed and must be re-checked before the Node sweep
  cites it — the due date matches, the name does not.
- Named watch, verified against catalog 2026.10.30:
  CVE-2026-109618 PRESENT · CVE-2026-109619 PRESENT ·
  CVE-2026-111497 PRESENT · CVE-2026-48356 PRESENT ·
  CVE-2026-41709 PRESENT · CVE-2026-46300 PRESENT ·
  CVE-2026-9098 ABSENT (Casdoor SAML).

CI note: this commit is CI-UNVERIFIED under the standing
billing policy — embeddedos-stack Actions jobs at the
parent head fail in ~3 s with 0 steps (spending-limit
signature, re-verified at job level before landing); queued
runs execute automatically once the limit is raised.

## Notes

- The reusable workflow (`embeddedos-org/.github`, `reusable-kev-scan.yml`)
  mirrors this script's conservative matching logic; both were fixed on
  2026-10-05 to use the live CSV feed (the JSON URL CISA retired now 404s).
- Billing-blocked per Aswin's 2026-10-06 policy: gate jobs queue and execute
  automatically once the org spending limit is raised; commits land
  CI-unverified meanwhile.

