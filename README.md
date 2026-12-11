# AI-assisted security code review: fixing broken access control

A small, synthetic caregiver-records service showing a real class of bug (OWASP A01: Broken Access Control), how I found it with an AI-assisted review, and how I proved the fix with tests.

[![tests](https://github.com/quintoncolemantech-dev/secure-code-review-demo/actions/workflows/tests.yml/badge.svg)](https://github.com/quintoncolemantech-dev/secure-code-review-demo/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

![The access-control fix and the 5 tests that prove it](docs/demo.gif)

*The access-control fix and the 5 tests that prove it. Recorded from real runs of this code.*

## The problem
In a caregiver health app, any signed-in caregiver could read any patient's record by changing the record ID. Access-control bugs like this are easy to miss in manual review.

## Tools used
- Python and pytest
- Claude and GitHub Copilot for the first-pass review
- GitHub Actions to run the tests on every push

## My process
1. Gave the AI only the relevant code with fake data and asked it to trace who can read which records.
2. Wrote a test that reproduces the bug before fixing anything (`test_vulnerable_version_leaks_other_patients_record`).
3. Added a consent check, then tests for the allowed case, the blocked case and an unknown user.

## Result
```diff
- record = RECORDS[record_id]
+ record = RECORDS.get(record_id)
+ if (user_id, record["patient_id"]) not in CONSENTS:
+     raise Forbidden("No active consent for this patient")
```
All tests pass, and the bug cannot quietly come back.

## What I verified by hand
- I ran the reproduction test before and after the fix.
- I treat AI findings as leads, not facts: any issue it flags gets ruled in or out by running the code.

## How to run it
```bash
git clone https://github.com/quintoncolemantech-dev/secure-code-review-demo.git
cd secure-code-review-demo
pip install pytest
pytest -v
```

## Data and safety
Synthetic data only. No real patients, PHI, passwords or API keys. This is a public rebuild of the kind of defect I found and fixed in my UMGC capstone; the capstone code itself lives in the team's repository.

## AI use disclosure
AI did the first-pass review. I wrote the reproduction test and the fix, and verified every result.

Quinton Coleman · quinton.coleman.tech@gmail.com · [LinkedIn](https://www.linkedin.com/in/quinton-coleman-swe)
