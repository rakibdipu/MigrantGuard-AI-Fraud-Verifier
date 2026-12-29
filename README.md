<p align="center">
  <img src="assets/banner.svg" alt="MigrantGuard AI Fraud Verifier Banner" width="100%">
</p>

<h1 align="center">MigrantGuard — AI Fraud Verifier</h1>

<p align="center">
  <strong>Mobile-first AI job-offer, contract &amp; recruiter-chat verification for Bangladeshi overseas migrant workers — extended with a zero-dependency offline deterministic fraud rule engine.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Stack-FastAPI%20%2B%20Vision--LLM%20%2B%20RAG-0EA5E9" alt="Stack">
  <img src="https://img.shields.io/badge/Extension%20Tests-2%2F2%20passing-10B981" alt="Tests Passing">
</p>

---

## Attribution

Based on the original open-source project [**afradd/Mig_Guard**](https://github.com/afradd/Mig_Guard) by Afrad Ali Ahim (`@afradd`) and the Mig_Guard Team. All original FastAPI, Vision-LLM, RAG, frontend, and deployment files are preserved intact.

## New Extensions Added

- **Offline Deterministic Fraud Verifier** (`offline_verifier/`):
  - Works with **zero API keys / zero network calls**.
  - Detects high-risk scam patterns (`tourist visa`, `no contract`, `pay today`, `keep passport`, etc.).
  - Checks destination-country salary floors (`KSA`, `UAE`, `Qatar`, `Oman`, `Kuwait`, `Malaysia`, `Singapore`) and safe upfront fee caps.
  - Flags missing mandatory contract clauses (`salary`, `working hours`, `accommodation`, `medical`, `return ticket`, `employer`).
  - Outputs bilingual **English + Bangla** risk verdicts (`LOW` / `MEDIUM` / `HIGH`) with evidence and questions to ask.
- **Automated Unit Tests**: `tests/test_offline_verifier.py`.

## Quick Usage (Offline Verifier)

```python
from offline_verifier import verify_offer_offline

verdict = verify_offer_offline(
    "Urgent job! Tourist visa, no contract needed, pay today.",
    country="Malaysia",
    monthly_salary_bdt=25000,
    upfront_fee_bdt=450000,
)
print(verdict.risk_level, verdict.risk_score)
print(verdict.verdict_bn)
```

## Running Extension Tests

```bash
python3 -m unittest tests/test_offline_verifier.py -v
```
