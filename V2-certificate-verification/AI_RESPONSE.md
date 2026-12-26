# AI response — A1 reconstruction

**Generated:** 2026-12-26T23:58:12+07:00[Asia/Bangkok]
**Provenance:** Newly generated answer to the recorded prompt; not the original historical coding-session completion and not a verbatim transcript.

Validate that the certificate has a non-empty string username and a byte public key. Verify the CA signature with the supplied `verify_with_ecdsa()` helper over `str(certificate)`, matching the lab's test helper. If validation fails or the signature is invalid, raise an exception; only after successful verification copy the certificate into the contact map. Leave message methods untouched in this step.
