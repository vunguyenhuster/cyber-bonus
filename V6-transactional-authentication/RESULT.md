# V6 — Authenticated receive and rollback

## Prompt / AI response

The task was to do DH/chain changes on a temporary state and save only after AES-GCM succeeds. AI's response summary identified that first-receive initialization must also happen on the temporary path.

## Verification commands

- Tamper/replay (from project root): `python V6-transactional-authentication/tamper_check.py`; output `V6-transactional-authentication/tamper-output.txt`.
- Full supplied suite (from project root): `python run_version_tests.py V6-transactional-authentication`; output `V6-transactional-authentication/full-test-output.txt`.
- Visible conversation (from project root): `python demo_conversation.py`; output `demo-output.txt`.

## Actual result and fix

The first tamper run rejected a changed header but reported that state had changed. Cause: first-receive setup was saved before the temporary copy existed. After moving initialization into the temporary path, the rerun reported: modified header rejected, state unchanged, original packet still decrypted, replay rejected.

Fresh rerun on 2026-12-26: the full suite reported 18 tests passed in 0.946 seconds (`test_messenger-output.txt`). The tamper/replay experiment reported modified header rejected, state unchanged, original decrypts, replay rejected (`tamper-output.txt`). The demo printed both Alice-to-Bob and Bob-to-Alice plaintexts correctly (`demo-output.txt`).

## Evaluation

The observed tamper/replay cases and supplied tests pass. The Windows runner bypasses only timeout wrapping because the supplied decorator uses SIGALRM; timeout enforcement was not tested. This is lab test evidence, not an independent cryptographic audit.
