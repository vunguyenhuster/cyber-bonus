# Double Ratchet lab — incremental checkpoints

Each version folder contains a code snapshot, a small implementation prompt, an AI response/implementation summary, and the actual focused test output and next-step assessment. The notes are written in English and avoid claiming that unrun checks passed.

- V0: original starter and baseline failure.
- V1: identity-key generation and certificate output.
- V2: trusted CA signature verification and storage.
- V3: first encrypted message and government message-key copy.
- V4: symmetric chain evolution across multiple sends.
- V5: DH ratchet and two-way in-order conversation.
- V6: transactional receive, tamper/replay checks, and full supplied test suite.

The original starter support files are in `starter_support/`: `lib.py`, `test_messenger.py`, and `requirements.txt`. These are copied from the starter zip; all test versions call the supplied test methods unchanged. The final code snapshot is `V6-transactional-authentication/messenger.py`. Run the supplied suite with `python run_version_tests.py V6-transactional-authentication` from the project root. The Windows runner disables only the SIGALRM-based timeout decorator; timeout enforcement is not checked.

For a visible two-way example, run `python demo_conversation.py`; `demo-output.txt` records one successful run.
