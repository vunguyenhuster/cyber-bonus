# R&D evidence index

## A1 — Prompt and AI response

Each version folder `V0-starter/` through `V6-transactional-authentication/` contains a `PROMPT.md` and an `AI_RESPONSE.md`. The response files contain actual AI-generated answers to those recorded prompts, written on 2026-12-22 for the A1 appendix.

**Important provenance:** These responses were generated now to answer the prompts. They are **not** the original historical assistant completions from when each code snapshot was produced. Do not present them as historical verbatim transcripts. If the instructor requires the exact original responses, an exported chat transcript is still needed.

## A2 — Experiments and actual output

Commands run from the repository root in PowerShell using Python 3.12.6 and the local test runner:

```powershell
python run_version_tests.py V0-starter
python run_version_tests.py V1-certificate-generation
python run_version_tests.py V2-certificate-verification
python run_version_tests.py V3-first-message
python run_version_tests.py V4-symmetric-ratchet
python run_version_tests.py V5-dh-ratchet
python run_version_tests.py V6-transactional-authentication
python V6-transactional-authentication/tamper_check.py
python demo_conversation.py
```

Full `test_messenger.py` outputs are saved in each version folder as `test_messenger-output.txt`. Results: V0 18 errors, V1 18 errors, V2 15 errors, V3 7 errors, V4 5 errors, V5 all 18 pass, V6 all 18 pass. Focused test outputs are saved separately as `test-output.txt` where applicable. Tamper output is in V6; demo output is `demo-output.txt`.

On Windows the runner replaces only the provided SIGALRM timeout decorator with an identity decorator. Original test methods/assertions are unchanged; timeout enforcement is not verified. `starter_support/` contains original `lib.py`, `test_messenger.py`, and `requirements.txt` from the starter project.

## A3 — Git provenance

`A3-git-log.txt` contains the dated commit history and tags. Reproduce the log with:

```powershell
git log --reverse --format="%h %ad %s" --date=iso-strict
git tag --list
```

There is one clear commit per V0–V6 plus follow-up commits for demo, A1/A2/A3 notes, and Answers. Annotated `lab-v0-*` through `lab-v6-*` tags point at the version commits. Tag creation timestamps are current evidence-record dates, not claims about when implementation originally occurred.
