#!/usr/bin/env python3
"""Lesson 2 Pipeline Simulator: Alert -> Plain Code -> Gate 1 -> Scrub -> Gate 2.

Mirrors the 'From Alert to Auto-Fix' (CODE-C 2026) architecture using 100%
plain local Python code so you can experiment safely with zero cloud cost.
"""

import json
import subprocess
import sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

from app import classifier, pr_guard, scrubber

SAMPLE_INCIDENT = LAB_ROOT / "sample_payloads" / "sample_incident.json"
SAMPLE_DIFF = LAB_ROOT / "sample_payloads" / "sample_pr_diff.txt"

# --- TRY IT #5 (Simulate auto-fire kill switch!) ---
# Uncomment the line below to turn off Gate 1 auto-fire and watch it stop safely!
AUTOFIRE_MODE = "dev"
# AUTOFIRE_MODE = "off"


def banner(title: str) -> None:
    print()
    print("=" * 64)
    print(f"  {title}")
    print("=" * 64)


def main() -> int:
    banner("LESSON 2 PIPELINE: ALERT -> GATE 1 -> SCRUB -> GATE 2")

    # Stage 1: Load & classify incident (plain code, zero AI!)
    incident = json.loads(SAMPLE_INCIDENT.read_text(encoding="utf-8"))
    itype = classifier.classify(incident["alert_name"])
    sev = classifier.severity(
        env=incident["env"],
        incident_type=itype,
        users_affected=incident["users_affected"],
        failing_share=incident["failing_share"],
    )
    lane = classifier.response_lane(itype, sev)
    print("\n>>> STAGE 1: Classify & Rank (Plain Code — No AI)")
    print(f"    Alert   : {incident['alert_name']} ({incident['env']})")
    print(f"    Type    : {itype}")
    print(f"    Severity: {sev}")
    print(f"    Lane    : {lane}")

    # Stage 2: Gate 1 check (may AI start?)
    allowed, reason = classifier.gate1_auto_fire(incident, autofire_mode=AUTOFIRE_MODE)
    print("\n>>> STAGE 2: Gate 1 Policy (Start Check)")
    print(f"    Allowed : {allowed}")
    print(f"    Reason  : {reason}")
    if not allowed:
        print("\n[SAFE STOP] Gate 1 stopped the pipeline before any AI call or cost!")
        return 0

    # Stage 3: Scrub evidence bundle before leaving prod
    cleaned = scrubber.scrub_bundle(incident)
    print("\n>>> STAGE 3: Scrub Evidence Bundle (<= 60 KB, PII stripped)")
    print(cleaned)

    # Stage 4: Gate 2 PR Guard (physical boundary on diff!)
    diff_text = SAMPLE_DIFF.read_text(encoding="utf-8")
    files, lines_changed = pr_guard.parse_diff_stats(diff_text)
    ok, violations = pr_guard.check_pr_diff(diff_text)
    print("\n>>> STAGE 4: Gate 2 PR Guard (Deny-list + Size Caps)")
    print(f"    Files   : {files} ({len(files)}/{pr_guard.MAX_FILES})")
    print(f"    Lines   : {lines_changed}/{pr_guard.MAX_LINES_CHANGED}")
    if not ok:
        banner("GATE 2: PR BLOCKED [X]")
        for v in violations:
            print(f"  - {v}")
        return 1

    # Stage 5: Run matrix unit tests
    print("\n>>> STAGE 5: Automated Matrix Unit Tests")
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=str(LAB_ROOT),
    )
    if res.returncode != 0:
        banner("GATE 2: TESTS FAILED — MERGE BLOCKED [X]")
        return 1

    banner("GATE 2: READY FOR HUMAN REVIEW [OK]")
    print("Plain code passed. Draft PR may now be reviewed & merged by a human!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
