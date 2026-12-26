# V1 — Certificate generation

## Change

Implemented client identity-key generation and certificate creation; certificate reception and messaging remain unimplemented in this snapshot.

## AI response summary

The private identity keypair stays on the client, while the returned certificate includes username and public key only.

## Experiments and commands

- Direct field check (project root): exact PowerShell command is recorded in `PROMPT.md`; output is `direct-check.txt` and reports PASS.
- Supplied combined test attempt (project root): `python run_version_tests.py V1-certificate-generation test_01_import_certificate`. It fails later at `receive_certificate()` because V1 intentionally leaves reception unfinished; output is `test-output.txt`.

## Evaluation / next step

The supplied full suite has 18 errors at this partial version, as expected while reception and messaging remain unfinished. It cannot isolate generation alone, so the direct field check is supplemental. Next implement CA signature verification and rerun the same full suite.
