# Cyber Bonus — Double Ratchet Lab

## Final submission — `FINAL_SUBMISSION/`
This is the only current hand-in folder. It contains final `messenger.py`, `Answers.pdf`, `Members.txt`, optional-project `slides.pdf`, and editable `slides.pptx`.

## Version history — `V0-starter/` through `V6-transactional-authentication/`
Each folder contains one complete `messenger.py` snapshot, that step's prompt/AI response/result, and the full `test_messenger.py` output. The AI responses are reconstructed on 2026-12-26/27, not the original historical transcripts; see `RND_EVIDENCE/A1-response-provenance.md`.

## R&D evidence — `RND_EVIDENCE/`
Plan, A1/A2/A3 index, dated Git log, test runner, tamper/demo scripts and test/experiment outputs.

## Starter support — `starter_support/`
Original provided `lib.py`, `test_messenger.py`, and `requirements.txt`.

## Archive — `archive/`
Superseded drafts and old duplicate layouts. They are not current deliverables.

## How to use this repository

### Read the version journey

1. Start at `V0-starter/` to see the untouched starter and baseline failure.
2. Open each version folder in order, V1 through V6. Each folder has:
   - `messenger.py`: the complete code snapshot at that stage.
   - `PROMPT.md`: the small implementation request.
   - `AI_RESPONSE.md`: the AI answer/code for that request. These responses were reconstructed later and are clearly labelled; they are not historical transcripts.
   - `RESULT.md`: what changed, the observed result, and the next step.
   - `test_messenger-output.txt`: full output from the same supplied test suite.
3. V6 is the final required implementation. V5 already passes all 18 supplied tests; V6 adds transactional handling and explicit tamper/replay checks.

### Run tests on a version

From the repository root, make sure the supplied dependencies are available (see `starter_support/requirements.txt`), then run:

```powershell
python RND_EVIDENCE/run_version_tests.py V0-starter
python RND_EVIDENCE/run_version_tests.py V1-certificate-generation
python RND_EVIDENCE/run_version_tests.py V2-certificate-verification
python RND_EVIDENCE/run_version_tests.py V3-first-message
python RND_EVIDENCE/run_version_tests.py V4-symmetric-ratchet
python RND_EVIDENCE/run_version_tests.py V5-dh-ratchet
python RND_EVIDENCE/run_version_tests.py V6-transactional-authentication
```

Each command runs the whole original `test_messenger.py` suite against that folder's `messenger.py`. Early versions are expected to fail some tests because those methods/features have not been implemented yet; compare the real output with that version's `RESULT.md`. On Windows the runner disables only timeout wrapping because the provided timeout decorator uses `SIGALRM`; assertions are unchanged, but timeout enforcement is not tested.

For extra checks on V6, run:

```powershell
python RND_EVIDENCE/tamper_check.py
python RND_EVIDENCE/demo_conversation.py
```

These check one tampered-header/replay scenario and show a short Alice/Bob exchange. Full plans and evidence index are in `RND_EVIDENCE/RND_PLAN.md` and `RND_EVIDENCE/evidence_index.md`. The written lab questions are answered separately in `FINAL_SUBMISSION/Answers.pdf`; fill in actual group names/IDs in `FINAL_SUBMISSION/Members.txt` before submitting.
