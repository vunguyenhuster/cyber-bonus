# V2 — Certificate verification

## Prompt / AI response

The AI guidance was to validate fields, verify the CA signature over `str(certificate)` with `verify_with_ecdsa()`, and store only after success.

## Verification command

`python run_version_tests.py V2-certificate-verification test_01_import_certificate test_06_invalid_certificates_are_rejected`

## Actual result

The same full suite ran 18 tests and reported 15 errors at this partial version; see `test_messenger-output.txt`. The focused certificate check also passed 2 tests; see `test-output.txt`.

## Evaluation / next step

Certificate creation and verification work in the focused tests, while the full suite still has 15 errors because message methods are unfinished. Next implement one encrypted message plus its government key copy.
