# Prompt

Make receive processing transactional: run DH and symmetric-ratchet changes on a temporary copy, and store the copy only after AES-GCM verifies. Reject a repeated message counter. Test a modified header, confirm state is unchanged, retry the original message, check replay rejection, and run all supplied tests. Record failures and fixes accurately.

# AI response

The initial tamper experiment showed that first-receive setup was written into the saved connection before authentication. Move initial state creation into the temporary receive path as well. Apply DH and chain changes only to that temporary copy; after successful GCM verification, write it back. Then verify tampering, retry of the original packet, replay, and the full suite.

# Verification commands

From project root:

- Tamper/rollback/replay: `python V6-transactional-authentication/tamper_check.py` (captured result: `V6-transactional-authentication/tamper-output.txt`).
- Full supplied suite: `python run_version_tests.py V6-transactional-authentication` (captured result: `V6-transactional-authentication/full-test-output.txt`).

The runner replaces only the SIGALRM timeout decorator with an identity decorator on Windows. Assertions are unchanged; timeout enforcement is not tested.
