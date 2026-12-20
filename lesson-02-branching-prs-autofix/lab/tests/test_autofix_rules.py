"""Matrix unit tests for Lesson 2 (classifier, severity, scrubber, Gate 1 & Gate 2).

Notice how every rule is covered by fast, deterministic tests — zero AI needed!
"""

import sys
import unittest
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent.parent
if str(LAB_ROOT) not in sys.path:
    sys.path.insert(0, str(LAB_ROOT))

from app import classifier, pr_guard, scrubber


class TestClassifierAndSeverity(unittest.TestCase):
    def test_known_and_unknown_types(self) -> None:
        self.assertEqual(classifier.classify("TypeError"), "defect")
        self.assertEqual(classifier.classify("DeployErrorSpike"), "regression")
        self.assertEqual(classifier.classify("PasswordAccountCreatedInProd"), "security")
        self.assertEqual(classifier.classify("BrandNewMysteryAlert"), "unclassified")

    def test_severity_matrix(self) -> None:
        # Security is ALWAYS SEV1 (even in dev!)
        self.assertEqual(
            classifier.severity(env="dev", incident_type="security", users_affected=1, failing_share=0.01),
            "SEV1",
        )
        # Non-security in dev is capped at SEV3
        self.assertEqual(
            classifier.severity(env="dev", incident_type="defect", users_affected=500, failing_share=0.9),
            "SEV3",
        )
        # Prod with high impact is SEV1
        self.assertEqual(
            classifier.severity(env="prod", incident_type="defect", users_affected=80, failing_share=0.6),
            "SEV1",
        )
        # Noise is always SEV4
        self.assertEqual(
            classifier.severity(env="prod", incident_type="noise", users_affected=100, failing_share=0.5),
            "SEV4",
        )

    def test_only_defect_and_regression_use_r1(self) -> None:
        self.assertIn("R1", classifier.response_lane("defect", "SEV2"))
        self.assertIn("R1", classifier.response_lane("regression", "SEV1"))
        self.assertNotIn("R1", classifier.response_lane("security", "SEV1"))
        self.assertNotIn("R1", classifier.response_lane("data", "SEV2"))

    def test_gate1_blocks_non_eligible_and_low_persistence(self) -> None:
        allowed, _ = classifier.gate1_auto_fire(
            {"alert_name": "TypeError", "env": "dev", "events": 2, "users_affected": 1, "unique_ips": 1, "minutes_since_first_seen": 2}
        )
        self.assertFalse(allowed)

        allowed_sec, _ = classifier.gate1_auto_fire(
            {"alert_name": "PasswordAccountCreatedInProd", "env": "dev", "events": 10, "users_affected": 5, "unique_ips": 5, "minutes_since_first_seen": 20}
        )
        self.assertFalse(allowed_sec)

        allowed_ok, _ = classifier.gate1_auto_fire(
            {"alert_name": "TypeError", "env": "dev", "events": 6, "users_affected": 3, "unique_ips": 3, "minutes_since_first_seen": 15}
        )
        self.assertTrue(allowed_ok)


class TestScrubber(unittest.TestCase):
    def test_redacts_pii_and_drops_forbidden_keys(self) -> None:
        raw = {
            "error": "TypeError for student@example.com from 192.168.1.55",
            "log": "Bearer secretToken12345 user_id=u-9988 phone +855 12 345 678",
            "cookies": "session=supersecret",
            "request_body": {"password": "do-not-include"},
        }
        cleaned = scrubber.scrub_bundle(raw)
        self.assertNotIn("student@example.com", cleaned)
        self.assertNotIn("192.168.1.55", cleaned)
        self.assertNotIn("secretToken12345", cleaned)
        self.assertNotIn("u-9988", cleaned)
        self.assertNotIn("supersecret", cleaned)
        self.assertNotIn("do-not-include", cleaned)
        self.assertIn("UNTRUSTED_DATA_START", cleaned)


class TestPrGuard(unittest.TestCase):
    def test_allows_small_safe_diff(self) -> None:
        diff = "+++ b/app/orders.py\n+if order is None:\n+    return 0\n"
        ok, violations = pr_guard.check_pr_diff(diff)
        self.assertTrue(ok)
        self.assertEqual(violations, [])

    def test_blocks_workflow_and_payment_paths(self) -> None:
        diff = (
            "+++ b/.github/workflows/deploy.yml\n+run: echo oops\n"
            "+++ b/payments/stripe.py\n+amount = 0\n"
        )
        ok, violations = pr_guard.check_pr_diff(diff)
        self.assertFalse(ok)
        self.assertGreaterEqual(len(violations), 2)

    # --- TRY IT #3 (Red-then-green regression test demo!) ---
    # Uncomment the test below to simulate a bug report's failing test first,
    # run: python3 scripts/run_lesson2_checks.py
    # Expected: RED (FAIL) — proving the bug exists before writing the fix!
    # def test_regression_example_missing_guard(self) -> None:
    #     self.assertEqual(classifier.classify("NewPaymentWebhookError"), "dependency")


if __name__ == "__main__":
    unittest.main()
