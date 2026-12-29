import unittest

from offline_verifier import verify_offer_offline


class TestOfflineVerifier(unittest.TestCase):
    def test_high_risk_scam_offer(self) -> None:
        verdict = verify_offer_offline(
            "Urgent job! Tourist visa, no contract needed, pay today.",
            country="Malaysia",
            monthly_salary_bdt=25000,
            upfront_fee_bdt=450000,
        )
        self.assertEqual(verdict.risk_level, "HIGH")
        self.assertGreaterEqual(verdict.risk_score, 80)
        self.assertTrue(verdict.findings)
        self.assertTrue(verdict.verdict_bn)

    def test_clean_offer_low_risk(self) -> None:
        verdict = verify_offer_offline(
            "Employer: ABC Corp. Salary: 60000 BDT. Working hours: 8/day. "
            "Accommodation: provided. Medical: insured. Return ticket: included.",
            country="UAE",
            monthly_salary_bdt=60000,
            upfront_fee_bdt=120000,
        )
        self.assertEqual(verdict.risk_level, "LOW")
        self.assertEqual(verdict.missing_clauses, [])


if __name__ == "__main__":
    unittest.main()
