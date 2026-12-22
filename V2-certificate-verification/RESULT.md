# V2 — Certificate verification

## Prompt / AI response

The AI guidance was to validate fields, verify the CA signature over `str(certificate)` with `verify_with_ecdsa()`, and store only after success.

## Verification command

`python run_version_tests.py V2-certificate-verification test_01_import_certificate test_06_invalid_certificates_are_rejected`

## Actual result

2 tests passed; output is in `test-output.txt`.

## Evaluation / next step

Certificate creation and verification work in the supplied focused tests. Next implement one encrypted message plus its government key copy.
