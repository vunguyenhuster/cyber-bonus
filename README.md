# Double Ratchet Lab repository map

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

Run the final suite from the project root with `python RND_EVIDENCE/run_version_tests.py V6-transactional-authentication`. On Windows only timeout wrapping is disabled; assertions are unchanged and timeout enforcement is untested.
