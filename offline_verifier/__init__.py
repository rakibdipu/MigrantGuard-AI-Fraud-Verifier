"""Offline deterministic job-offer fraud verifier (no LLM API key required)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

# Illustrative monthly salary floors (BDT equivalent) by destination country.
SALARY_FLOORS_BDT: dict[str, int] = {
    "ksa": 35000,
    "saudi arabia": 35000,
    "uae": 40000,
    "dubai": 40000,
    "qatar": 40000,
    "oman": 35000,
    "kuwait": 40000,
    "malaysia": 42000,
    "singapore": 65000,
}

MANDATORY_CLAUSES: tuple[str, ...] = (
    "salary",
    "working hours",
    "accommodation",
    "medical",
    "return ticket",
    "employer",
)

SCAM_PHRASES: dict[str, tuple[int, str]] = {
    "tourist visa": (35, "Offers employment on a tourist/visit visa (illegal for work)."),
    "visit visa": (35, "Offers employment on a visit visa instead of a work permit."),
    "no contract": (30, "Explicitly refuses to provide a written contract."),
    "pay today": (20, "High-pressure urgent payment demand."),
    "urgent deposit": (20, "Demands urgent upfront deposit before verification."),
    "guaranteed visa": (15, "Unrealistic 'guaranteed visa' claim."),
    "keep passport": (30, "Mentions withholding the worker's passport."),
}


@dataclass(frozen=True)
class FraudVerdict:
    """Structured offline risk verdict with English and Bangla summaries."""

    risk_score: int
    risk_level: str
    verdict_en: str
    verdict_bn: str
    findings: list[str]
    missing_clauses: list[str]
    questions_to_ask: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def verify_offer_offline(
    offer_text: str,
    country: str = "",
    monthly_salary_bdt: int | None = None,
    upfront_fee_bdt: int | None = None,
    max_legal_fee_bdt: int = 160000,
) -> FraudVerdict:
    """Score a job offer text deterministically without calling external APIs."""
    text = offer_text.lower()
    score = 0
    findings: list[str] = []
    missing_clauses: list[str] = []
    questions: list[str] = []

    for phrase, (weight, reason) in SCAM_PHRASES.items():
        if phrase in text:
            score += weight
            findings.append(f"[+{weight}] {reason}")

    for clause in MANDATORY_CLAUSES:
        if clause not in text:
            missing_clauses.append(clause)
            score += 6
            questions.append(f"Please confirm in writing: {clause} terms.")

    if missing_clauses:
        findings.append(f"Missing contract clauses: {', '.join(missing_clauses)}.")

    c_key = country.strip().lower()
    if monthly_salary_bdt is not None and c_key in SALARY_FLOORS_BDT:
        floor = SALARY_FLOORS_BDT[c_key]
        if monthly_salary_bdt < floor:
            score += 20
            findings.append(
                f"[+20] Offered salary ({monthly_salary_bdt:,} BDT) is below "
                f"typical floor ({floor:,} BDT) for {country}."
            )
            questions.append("Why is the salary lower than the standard destination wage?")

    if upfront_fee_bdt is not None and upfront_fee_bdt > max_legal_fee_bdt:
        score += 30
        findings.append(
            f"[+30] Upfront fee ({upfront_fee_bdt:,} BDT) exceeds safe cap "
            f"({max_legal_fee_bdt:,} BDT)."
        )
        questions.append("Can you provide a BMET-approved itemized fee receipt?")

    score = min(100, score)
    if score >= 60:
        level = "HIGH"
        verdict_en = "High fraud risk. Do not pay or surrender your passport before BMET verification."
        verdict_bn = "উচ্চ প্রতারণার ঝুঁকি! BMET যাচাই ছাড়া কোনো টাকা বা পাসপোর্ট দেবেন না।"
    elif score >= 30:
        level = "MEDIUM"
        verdict_en = "Suspicious / incomplete offer. Verify missing clauses and recruiting license."
        verdict_bn = "সন্দেহজনক বা অসম্পূর্ণ অফার। বাদ পড়া শর্ত ও রিক্রুটিং লাইসেন্স যাচাই করুন।"
    else:
        level = "LOW"
        verdict_en = "Low risk based on offline checks. Still verify license via official channels."
        verdict_bn = "অফলাইন যাচাইয়ে কম ঝুঁকি পাওয়া গেছে। তবুও সরকারি মাধ্যমে লাইসেন্স নিশ্চিত করুন।"

    return FraudVerdict(
        risk_score=score,
        risk_level=level,
        verdict_en=verdict_en,
        verdict_bn=verdict_bn,
        findings=findings,
        missing_clauses=missing_clauses,
        questions_to_ask=questions,
    )
