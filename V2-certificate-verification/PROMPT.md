# Prompt

Implement only `receive_certificate()`. Validate that the certificate contains a non-empty username and byte public key. Verify the CA signature using `verify_with_ecdsa()` over `str(certificate)`. Store the certificate only when verification succeeds; otherwise raise an exception. Leave messaging unfinished.

# AI response

Check the certificate fields first. Call the provided ECDSA verification helper with the CA public key and the same `str(certificate)` representation used by the lab tests. If validation fails, raise an exception; only copy the certificate into the peer map after successful verification.

# Verification command

From the project root: `python run_version_tests.py V2-certificate-verification test_01_import_certificate test_06_invalid_certificates_are_rejected`.
