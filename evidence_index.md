# R&D evidence index

## A1 — Prompts and AI responses

Each `V0-starter/` through `V6-transactional-authentication/` folder contains:
- `PROMPT.md`: the small task prompt for that version and an AI implementation-response summary.
- `RESULT.md`: what changed, verification, observed outcome, and next step.

**Provenance note:** The prompts and AI-response notes were prepared as concise summaries for this R&D record. They are not claimed to be exact historical chat transcripts. If an instructor requires word-for-word transcripts, use exported conversation logs; do not relabel these summaries as verbatim.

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

The output of each full `test_messenger.py` run is saved as `Vn-*/test_messenger-output.txt`. These show the progression: V0 18 errors, V1 18 errors, V2 15 errors, V3 7 errors, V4 5 errors, V5 all 18 pass, and V6 all 18 pass. The tamper experiment and conversation demo outputs are saved beside the V6 code / at `demo-output.txt`.

On Windows the runner replaces only the provided SIGALRM timeout decorator with an identity decorator; the original test methods/assertions are unchanged. The timeout limit itself is therefore not verified. `starter_support/` contains the original lab `lib.py`, `test_messenger.py`, and requirements file.

## A3 — Git provenance

Run from the repository root:

```powershell
git log --reverse --format="%h %ad %s" --date=iso-strict
git tag --list
```

The commit history is organized with one commit per version, then later evidence/documentation commits. Annotated `lab-v0-*` through `lab-v6-*` tags now point to the corresponding version commits. Their tag creation dates are current record dates, not claims about when coding originally occurred. See `A3-git-log.txt` for the exact dated commit/tag output.
